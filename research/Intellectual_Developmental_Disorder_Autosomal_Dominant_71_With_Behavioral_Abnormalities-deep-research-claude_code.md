---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:33:04.957945'
end_time: '2026-12-24T08:45:33.098124'
duration_seconds: 748.14
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Intellectual Developmental Disorder, Autosomal Dominant 71, With Behavioral
    Abnormalities
  mondo_id: MONDO:0957228
  category: Mendelian
  causal_genes: RFX7
  omim_id: OMIM:620330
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
  web_search_requests: 4
  num_turns: 30
  total_cost_usd: 2.236993675
  session_id: 9cfb14ef-5324-4d23-aaf1-59b930847910
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Read
  tool_calls: 89
  retrieval_calls: 84
  assistant_text_blocks: 14
citation_count: 13
reference_validation:
  total_references: 11
  verified: 10
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.091
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:33658631
  relevance_assessed: 10
  on_topic: 3
  unresolved_references:
  - DOI:10.1093/nar/gkab575
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 23
  verified: 20
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0957228
    reported_labels:
    - Monarch
    ontology_label: intellectual developmental disorder, autosomal dominant 71, with
      behavioral abnormalities
  not_configured: 2
  not_configured_terms:
  - DOID:0061044
  - MGI:2442675
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Intellectual Developmental Disorder, Autosomal Dominant 71, With Behavioral Abnormalities
- **MONDO ID:** MONDO:0957228 (if available)
- **Causal gene(s):** RFX7
- **OMIM:** OMIM:620330
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Intellectual Developmental Disorder, Autosomal Dominant 71, With Behavioral Abnormalities** covering all of the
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

I'll research this disease. Let me start by loading the search tools and running initial queries.

Let me retrieve the primary sources in parallel.

WebFetch is hitting bot-checks. Let me check the proxy README and try API-based retrieval instead.

Let me use the web-fetch agent on API endpoints that typically aren't bot-protected.

Good — I have citations and abstracts. Now let me get HPO phenotype annotations, gene details, and variant data via APIs.

I have gene data. Now let me get the Harris paper full text (variants + phenotype breakdown) and resolve HPO term IDs.

Let me retry the Harris full text and get the allelic variants from a ClinVar summary.

Let me try the open-access medRxiv preprint and ClinVar variant summaries.

Let me get the pathogenic RFX7 variant spectrum from ClinVar and make one more attempt at the Harris full text.

I have a solid variant spectrum. Let me round out mechanism and model-organism data with two targeted searches.

Let me get mouse model details and the multi-omics neuronal-processes paper.

Let me get precise PMIDs for the mechanism papers and the mouse ortholog ID.

Let me resolve the HGNC and Ensembl IDs via mygene.info to complete the gene annotations.

I now have enough well-sourced material to write the report. Here it is.

---

# Research Report: Intellectual Developmental Disorder, Autosomal Dominant 71, With Behavioral Abnormalities (MRD71)

**Interpretation note / scope statement:** This report concerns the disorder defined by **OMIM #620330** and **MONDO:0957228**, caused by heterozygous variants in **`RFX7` (regulatory factor X7; HGNC:25777; NCBI Gene 64864; OMIM gene entry 612660)**. The serial name ("autosomal dominant 71") is uninformative about the gene, so all findings below are anchored to those identifiers and to the `RFX7`-specific literature. Note that `RFX7` sits within the large RFX-family literature; sibling genes `RFX3` and `RFX4` cause clinically overlapping but genetically distinct disorders, and some primary reports pool all three — where that occurs I have isolated the `RFX7` subset.

**A note on evidence and retrieval:** MRD71 is a very recently defined, ultra-rare Mendelian disorder. The entire clinical literature consists of one core cohort paper, isolated case reports, and database curation (ClinVar/OMIM/MedGen); there are no trials, registries, prevalence studies, or treatment studies. During this session several primary hosts (OMIM full text, GeneCards, Monarch, the journal full texts, and the PMC/medRxiv full text of the main paper) were blocked by the fetch proxy or returned bot-challenges, so some sections rest on structured database APIs (NCBI E-utilities, Europe PMC, EBI OLS4, MedGen) and on indexed abstracts rather than full article text. Where I could not retrieve a fact, I say so in that section rather than supplying it from memory. Direct quotes are necessarily short (≤125 characters) because the sources are not pre-approved for longer quotation.

---

## 1. Disease Information

**Overview.** MRD71 is an autosomal dominant neurodevelopmental disorder caused by heterozygous (usually *de novo*) variants in the transcription-factor gene `RFX7`. The MedGen record (NCBI MedGen UID 1841073) summarizes it as a neurodevelopmental disorder with **global developmental delay, hypotonia, speech delay, and variably impaired cognition**, with most affected individuals showing **behavioral features such as autism spectrum disorder (ASD), ADHD, sensory hypersensitivity, and aggression**, and many having **dysmorphic features without a common gestalt** (MedGen UID 1841073, esummary via NCBI E-utilities; definition sourced from OMIM).

**Key identifiers** (all retrieved this session):
- **OMIM:** #620330 (phenotype; "INTELLECTUAL DEVELOPMENTAL DISORDER, AUTOSOMAL DOMINANT 71, WITH BEHAVIORAL ABNORMALITIES; MRD71"); gene entry *612660 (`RFX7`).
- **MONDO:** `MONDO:0957228` (intellectual developmental disorder, autosomal dominant 71, with behavioral abnormalities) — confirmed via EBI OLS4.
- **MedGen:** C5830437 / UID 1841073.
- **UMLS:** C5830437 (OLS4 xref).
- **DOID:** DOID:0061044 (OLS4 xref).
- **MeSH / ICD-10 / ICD-11:** No specific code retrieved for this entity; MeSH indexes only the component phenotypes (e.g., Intellectual Disability, Autism Spectrum Disorder). A disease-specific ICD code was not found.
- **Orphanet:** **No Orphanet cross-reference was present** in the MONDO record (OLS4). I could not confirm an Orphanet entry exists.

**Synonyms / alternative names:** MRD71 (abbreviation). The OMIM gene entry and NCBI Gene list `RFX7` aliases **MRD71** and **RFXDC2** ("regulatory factor X domain containing 2"). The MONDO record listed **no synonyms**. Informally the literature refers to an "RFX-related neurodevelopmental disorder."

**Source type:** Disease-level knowledge here is **aggregated** from curated resources (OMIM/MedGen/ClinVar) that are themselves built from **individual patient reports** in the primary literature (Harris et al. 2021; Ledger et al. 2023). It is not EHR-derived.

Ontology terms: `MONDO:0957228` (intellectual developmental disorder, autosomal dominant 71, with behavioral abnormalities); `HGNC:25777` (RFX7).

Sources: [OMIM 620330](https://omim.org/entry/620330); [MONDO:0957228 (Monarch)](https://monarchinitiative.org/MONDO:0957228); EBI OLS4 MONDO record; NCBI MedGen UID 1841073; [NCBI Gene 64864](https://www.ncbi.nlm.nih.gov/gene/64864).

---

## 2. Etiology

**Primary cause — genetic.** MRD71 is a monogenic Mendelian disorder caused by **heterozygous pathogenic variants in `RFX7`**, the great majority arising ***de novo*** (not inherited). The disorder was established by Harris et al. 2021, who identified **14 individuals bearing *de novo* loss-of-function variants in `RFX7`** within a broader RFX-family cohort (Harris et al., *Genet Med* 2021, PMID 33658631; via Europe PMC core record). There is no environmental, infectious, or multifactorial etiology; this is a fully penetrant-appearing dominant genetic condition in the reported cases, though formal penetrance is undefined.

**Genetic risk factors.** The causal event is the `RFX7` variant itself (see §4). `RFX7` is a predicted **loss-of-function–intolerant, haploinsufficient** gene — the dominant mechanism inferred from the strong enrichment of truncating *de novo* variants (nonsense/frameshift) reported in affected individuals (Harris et al. 2021; ClinVar variant spectrum below). No susceptibility loci or modifier genes have been established for MRD71 specifically. Before OMIM assigned the #620330 phenotype, `RFX7` had been linked more loosely to ID, autism, and ADHD (Genomics England PanelApp curation).

**Environmental risk factors / protective factors / gene–environment interactions:** **None reported.** As a *de novo* dominant disorder, no environmental, lifestyle, dietary, occupational, or protective factors have been identified, and no gene–environment interaction data exist. Advanced paternal age is a general correlate of *de novo* mutation but has not been specifically studied here.

Sources: [Harris et al. 2021, PMID 33658631](https://pubmed.ncbi.nlm.nih.gov/33658631/); [Genomics England PanelApp – RFX7](https://panelapp.genomicsengland.co.uk/panels/285/gene/RFX7/); ClinVar (NCBI E-utilities).

---

## 3. Phenotypes

The phenotype combines a **neurodevelopmental core** (developmental delay, intellectual disability, speech/motor delay, hypotonia) with **behavioral/psychiatric abnormalities** (ASD, ADHD, aggression, sensory hypersensitivity, sleep disturbance). Harris et al. characterized the shared RFX-family phenotype as autism, intellectual disability, and/or ADHD, "plus hypersensitivity to sensory stimuli and sleep problems" (Europe PMC abstract summary of PMID 33658631). The HPO/clinical-synopsis feature set below is drawn from the NCBI MedGen clinical-feature list for UID 1841073 and HPO term lookups via EBI OLS4.

| Phenotype | HPO term (retrieved) | Type | Notes on characteristics |
|---|---|---|---|
| Intellectual disability / impaired cognition | `HP:0001249` (Intellectual disability) | Cognitive/behavioral | Variable severity; core feature; childhood onset |
| Global developmental delay | `HP:0001263` (Global developmental delay) | Developmental | Core; apparent in infancy/early childhood |
| Delayed speech and language development | `HP:0000750` (Delayed speech and language development) | Developmental sign | Frequently prominent; can be "significant"/severe (Ledger 2023) |
| Motor delay | `HP:0001270` (Motor delay) | Developmental sign | Common |
| Autistic behavior / autism | `HP:0000729` (Autistic behavior); `HP:0000717` (Autism) | Behavioral | Present in a subset; see RFX3/4/7 comparison below |
| ADHD | `HP:0007018` (Attention deficit hyperactivity disorder) | Behavioral | Present in a subset |
| Hypotonia (decreased muscle tone) | `HP:0001252` (Hypotonia) | Clinical sign | Core feature per MedGen definition |
| Sleep disturbance | `HP:0002360` (Sleep disturbance) | Behavioral/clinical | Part of shared RFX phenotype |
| Sensory hypersensitivity / sensory seeking | `HP:5200058` (Sensory hypersensitivity); `HP:4000079` (Sensory seeking) | Behavioral | Part of shared RFX phenotype |
| Aggressive behavior | `HP:0000718` (Aggressive behavior) | Behavioral | Listed in clinical synopsis |
| Microcephaly | `HP:0000252` (Microcephaly) | Physical | Reported (e.g., Ledger 2023); macrocephaly also listed |
| Macrocephaly | `HP:0000256` (Macrocephaly) | Physical | Listed (variable head-size findings) |
| Seizures (tonic-clonic) | `HP:0002069` (Bilateral tonic-clonic seizure) and `HP:0001250` (Seizure) | Clinical sign | Reported in a subset |
| Dyskinesia / dystonic movements | `HP:0100660` (Dyskinesia); `HP:0001332` (Dystonia) | Clinical sign | Reported (Ledger 2023 — dyskinetic movements) |
| Failure to thrive | `HP:0001508` (Failure to thrive) | Clinical sign | First reported by Ledger 2023 |
| Dysmorphic features | (not a single retrieved term) | Physical | "Many... dysmorphic features without a common gestalt" (MedGen/OMIM) |

**Phenotype characteristics.**
- **Age of onset:** Neonatal/infantile–early childhood (developmental delay, hypotonia evident in infancy; Ledger's case presented by 19 months).
- **Severity:** **Variable** (MedGen: "variably impaired cognition"). Ledger 2023 documents a **severe** end of the spectrum.
- **Progression:** Largely a static developmental disorder, but Ledger 2023 reported **progressive CNS involvement on serial brain imaging**, indicating that at least some individuals have a progressive neurological component (Europe PMC abstract summary, PMID 36334883).
- **Frequency among affected individuals:** Precise per-phenotype percentages were not retrievable (full text of the cohort paper was inaccessible). Developmental delay/ID, speech delay, and hypotonia appear to be near-core; ASD and ADHD are present in subsets.

**Quality-of-life impact:** No disease-specific QoL instrument (EQ-5D/SF-36/PROMIS) data exist. Impact is inferred from the phenotype: intellectual disability, communication impairment, behavioral dysregulation, and (in severe cases) feeding failure and motor disorder imply substantial impact on daily functioning and need for lifelong support. **No formal data available.**

Sources: NCBI MedGen UID 1841073; EBI OLS4 (HPO term resolution); [Harris et al. 2021, PMID 33658631](https://pubmed.ncbi.nlm.nih.gov/33658631/); [Ledger et al. 2023, PMID 36334883](https://pubmed.ncbi.nlm.nih.gov/36334883/).

---

## 4. Genetic / Molecular Information

**Causal gene.** `RFX7` — regulatory factor X7 (`HGNC:25777`; NCBI Gene **64864**; Ensembl **ENSG00000181827**; OMIM *612660*). Reference transcript **NM_022841.7** (used by ClinVar). Location **15q21.3**, minus strand, GRCh38 NC_000015.10 approx. 56,087,279–56,245,081, 16 exons (NCBI Gene esummary; NCBI efetch gene XML; Ensembl ID confirmed via NCBI dbxrefs). Protein: "DNA-binding protein RFX7," a member of the RFX family of winged-helix transcription factors (NCBI Gene summary: "RFX7 is a member of the regulatory factor X (RFX) family of transcription factors," citing Aftab et al. 2008, PMID 18673564).

**Pathogenic variants (ClinVar, gene `RFX7`, transcript NM_022841.7).** ClinVar holds 434 `RFX7` records overall; of the Pathogenic/Likely-pathogenic single-gene variants retrieved, nearly all are **truncating (frameshift or nonsense)**, consistent with a loss-of-function/haploinsufficiency mechanism:

| HGVS (NM_022841.7) | Protein | Type | Classification | Condition (ClinVar) |
|---|---|---|---|---|
| c.2727_2730del | p.Cys909fs | Frameshift (del) | **Pathogenic** | MRD71 (OMIM 620330) |
| c.2331del | p.Phe777fs | Frameshift (del) | Likely pathogenic | MRD71 |
| c.2236C>T | p.Gln746Ter | Nonsense | Likely pathogenic | MRD71 |
| c.2680_2681dup | p.Met894fs | Frameshift (dup) | Likely pathogenic | MRD71 |
| c.45_55del | p.His16fs | Frameshift (del) | Likely pathogenic | MRD71 |
| c.100dup | p.Val34fs | Frameshift (dup) | Likely pathogenic | MRD71 |
| c.1287C>A | p.Tyr429Ter | Nonsense | Likely pathogenic | not specified |
| c.3043C>T | p.Pro1015Ser | Missense | Likely pathogenic | not specified |

Additional variants carrying the MRD71 trait but currently **Uncertain significance** include c.2281del (p.Glu761fs, frameshift) and in-frame changes such as c.2491_2505dup (p.Leu835_His836ins...). The large majority of the remaining ClinVar records are **missense VUS**. (All from NCBI ClinVar esummary via E-utilities.)

- **Variant classes:** predominantly nonsense and frameshift (loss-of-function); some missense (mostly VUS, occasionally LP, e.g., p.Pro1015Ser). Harris et al. 2021 reported the affected `RFX7` individuals as carrying ***de novo* loss-of-function variants** (Europe PMC core record of PMID 33658631).
- **Origin:** Germline, overwhelmingly ***de novo***. No somatic role in this disease (COSMIC/somatic data not applicable to the neurodevelopmental phenotype).
- **Functional consequence:** **Loss of function / haploinsufficiency** — the inferred mechanism (see §6). Harris et al. framed `RFX7` among genes whose deleterious variation drives monogenic ID/ADHD/ASD.
- **Allele frequency:** These pathogenic truncating variants are *de novo* and absent/ultra-rare in population databases. I was unable to retrieve a gnomAD constraint (pLI/LOEUF) value this session (gnomAD GraphQL and mygene.info were inaccessible); the haploinsufficiency inference rests on the *de novo* LOF enrichment reported by Harris et al. rather than a retrieved pLI score. **Constraint score not independently retrieved.**

**Modifier genes / epigenetic information / chromosomal abnormalities:** No MRD71-specific modifier genes or disease-specific epigenetic signatures were found. Note: large 15q contiguous deletions spanning many genes (e.g., 15q15–q22 losses) appear in ClinVar as pathogenic CNVs that *include* `RFX7`, but these are multigene syndromes, not `RFX7`-specific MRD71.

Ontology terms: `HGNC:25777` (RFX7).

Sources: [NCBI Gene 64864](https://www.ncbi.nlm.nih.gov/gene/64864); NCBI ClinVar (E-utilities esummary); NCBI efetch gene XML (HGNC/Ensembl xrefs); [Harris et al. 2021, PMID 33658631](https://pubmed.ncbi.nlm.nih.gov/33658631/).

---

## 5. Environmental Information

**Not applicable.** MRD71 is a monogenic *de novo* dominant disorder with no established environmental, lifestyle, toxic, occupational, or infectious contributors. No CTD/TOXNET or exposure associations were found. (No data available.)

---

## 6. Mechanism / Pathophysiology

**Causal chain (ordered; "inferred" marks steps not directly demonstrated in MRD71 patients):**

1. A **heterozygous *de novo* loss-of-function variant** (nonsense/frameshift) arises in one `RFX7` allele (demonstrated — ClinVar; Harris et al. 2021). →
2. This **leads to** reduced functional RFX7 protein, i.e., **haploinsufficiency** (inferred from the truncating-variant enrichment; nonsense/frameshift transcripts presumably degraded by nonsense-mediated decay or yielding non-functional protein). →
3. Reduced RFX7 **results in** diminished RFX7-dependent transcriptional regulation. RFX7 is a winged-helix transcription factor that binds **X-box DNA motifs**, acting as a master transcriptional regulator (demonstrated for RFX family generally; Aftab et al. 2008, PMID 18673564; RFX family review context). →
4. Loss of RFX7 activity **dysregulates its target gene network**. In well-characterized (non-neural) systems, RFX7 sits downstream of **p53**: p53 activation (by MDM2 inhibition, DNA damage, or ribosomal stress) induces RFX7, which in turn upregulates tumor-suppressor/effector genes — ABAT, CCNG2, IP6K2, OTUD5, REV3L, PDCD4, PIK3IP1, MXD4, PNRC1, with ANKRA2 as a cofactor (Coronel et al. 2021, *NAR* 49:7437–7456, PMID 34197623; cofactor: ANKRA2). Multi-omics work shows RFX7 targets span **tumor suppression *and* neuronal processes** (Schwab et al. 2023, *Cell Death Discov* 9:80, PMID 36864036). The link from this target network to the neurodevelopmental phenotype is **inferred**, not demonstrated in patient neurons. →
5. In the nervous system, reduced RFX7 **is thought to impair CNS developmental transcriptional programs**. Harris et al. note the RFX genes act as regulators of **central nervous system development and ciliogenesis**, are **strongly expressed in developing and adult human brain** (short quote: "RFX3, RFX4, and RFX7 are strongly expressed in developing and adult human brain"), and that **RFX binding motifs are enriched near known ASD risk genes** — suggesting RFX7 loss perturbs a neurodevelopmental gene-regulatory network (Harris et al. 2021, PMID 33658631). →
6. Branch A (neurodevelopmental): disrupted neurodevelopmental transcription **leads to** impaired neuronal/cortical development → **global developmental delay, intellectual disability, speech and motor delay, hypotonia** (clinical, demonstrated as outcome). Branch B (behavioral): altered regulation of neurodevelopmental circuits **leads to** **ASD, ADHD, sensory hypersensitivity, sleep disturbance, aggression** (clinical). Branch C (progressive, in severe cases): Ledger 2023 documents **progressive CNS changes on serial MRI**, implying an ongoing neurodegenerative/maldevelopmental component in at least some patients (inferred mechanism; imaging demonstrated).

**Checklist coverage:**
- **Molecular pathways:** p53–RFX7 transcriptional axis (Coronel 2021); RFX/X-box transcriptional regulation. No classical Wnt/MAPK/mTOR pathway has been specifically tied to the neuro phenotype.
- **Cellular processes:** transcriptional regulation; in cancer models, tumor-suppressor induction and stress response; proposed roles in CNS development and **ciliogenesis** (RFX family hallmark).
- **Protein dysfunction:** truncation/haploinsufficiency of a DNA-binding transcription factor (loss of DNA-binding/winged-helix function). No gain-of-function or dominant-negative mechanism established; most evidence favors simple LOF.
- **Immune system:** not implicated in human disease; interestingly, mouse *Rfx7* knockouts show NK-cell abnormalities (see §15), but no immune phenotype is reported in patients.
- **Metabolic / biochemical:** no specific enzyme/metabolite defect; some RFX7 targets (e.g., IP6K2, ABAT) are metabolic enzymes, but relevance to MRD71 is unestablished.
- **Epigenetic / molecular profiling:** multi-omics target mapping exists for RFX7 (Schwab 2023) but not in a patient/disease context; no transcriptomic/proteomic/metabolomic signature specific to MRD71 patients was found.

**Suggested biological-process / cell-type / compartment concepts** (described in prose; I did not independently retrieve GO/CL/UBERON IDs this session, so I am **not** asserting specific CURIEs to avoid guessing): biological processes — "regulation of transcription by RNA polymerase II," "central nervous system development," "cilium assembly/ciliogenesis"; subcellular compartment — nucleus (RFX7 is a nuclear transcription factor); cell types — neurons and neural progenitors of the developing cortex. GO/CL/UBERON identifiers **not retrieved**.

Sources: [Coronel et al. 2021, PMID 34197623](https://pubmed.ncbi.nlm.nih.gov/34197623/) (DOI 10.1093/nar/gkab575); [Schwab et al. 2023, PMID 36864036](https://pubmed.ncbi.nlm.nih.gov/36864036/) (DOI 10.1038/s41420-023-01378-1); [ANKRA2 cofactor, PMC11344851](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11344851/); [Harris et al. 2021, PMID 33658631](https://pubmed.ncbi.nlm.nih.gov/33658631/); NCBI Gene 64864 (Aftab et al. 2008, PMID 18673564).

---

## 7. Anatomical Structures Affected

- **Organ/system level:** Primary — **central nervous system / brain** (nervous system). Secondary — growth/feeding (failure to thrive, Ledger 2023) and musculoskeletal tone (hypotonia). Ledger 2023 reported structural **brain MRI abnormalities with progressive CNS involvement**.
- **Tissue/cell level:** Neural tissue; neurons and neural progenitor cells of the developing brain are the presumed affected population (RFX7 strongly expressed in developing/adult brain; Harris 2021). Specific cell populations in MRD71 have not been experimentally defined.
- **Subcellular level:** RFX7 is a **nuclear** transcription factor (site of action, the nucleus). RFX-family proteins are also linked to **cilia** biology.
- **Localization / lateralization:** CNS involvement is **bilateral/diffuse** (developmental). No focal or lateralized pattern reported.

Ontology terms: GO cellular-component (nucleus), UBERON (brain), CL (neuron) concepts apply but specific **CURIEs were not retrieved** this session and are therefore not asserted.

Sources: [Harris et al. 2021, PMID 33658631](https://pubmed.ncbi.nlm.nih.gov/33658631/); [Ledger et al. 2023, PMID 36334883](https://pubmed.ncbi.nlm.nih.gov/36334883/).

---

## 8. Temporal Development

- **Onset:** Congenital/infantile — developmental delay and hypotonia are apparent in infancy/early childhood; behavioral features (ASD/ADHD) manifest in childhood. Ledger's severe case presented by **19 months**.
- **Onset pattern:** Insidious/chronic (developmental), though a subset shows a progressive neurological course.
- **Progression:** Predominantly a **static developmental** disorder, but **progressive CNS involvement on serial imaging** is documented in a severe case (Ledger 2023), so the course can be progressive in some.
- **Duration:** Chronic, lifelong.
- **Remission / critical periods:** No spontaneous remission; no defined therapeutic window (early developmental intervention is standard of care for ID/ASD generally but untested specifically here). **No disease-specific natural-history study exists.**

Sources: [Ledger et al. 2023, PMID 36334883](https://pubmed.ncbi.nlm.nih.gov/36334883/); NCBI MedGen UID 1841073.

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal dominant** (OMIM #620330), overwhelmingly **de novo** heterozygous variants.
- **Penetrance / expressivity:** Appears high in reported *de novo* cases; **variable expressivity** (severity ranges from milder ID with behavioral features to severe GDD with microcephaly, dyskinesia, and failure to thrive). Formal penetrance/expressivity figures **not established**.
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism / inherited cases:** The ERN-ITHACA research call and the title of the primary literature reference "de novo and inherited variants," suggesting rare inherited/transmitted cases may exist, but I could not retrieve confirmed transmission or mosaicism data. **Not firmly established.**
- **Founder effects / consanguinity / carrier frequency:** Not applicable to a *de novo* dominant disorder; no founder variant or carrier-frequency data.
- **Epidemiology — prevalence/incidence:** **No prevalence or incidence data exist.** This is an ultra-rare, recently delineated disorder. Harris et al. 2021 reported 14 `RFX7` individuals; Ledger 2023 noted roughly **~15 individuals** described in the literature at that time. No Orphanet prevalence estimate was retrieved.
- **Population demographics / geographic distribution / sex ratio / age distribution:** No ethnic predilection, geographic clustering, or sex bias has been reported; cohorts are too small to assess. **No data available.**

Sources: [OMIM 620330](https://omim.org/entry/620330); [Harris et al. 2021, PMID 33658631](https://pubmed.ncbi.nlm.nih.gov/33658631/); [Ledger et al. 2023, PMID 36334883](https://pubmed.ncbi.nlm.nih.gov/36334883/); [ERN-ITHACA research call](https://ern-ithaca.eu/).

---

## 10. Diagnostics

**Diagnosis is molecular.** There is no specific biomarker, laboratory assay, or imaging finding diagnostic of MRD71; diagnosis rests on identifying a pathogenic `RFX7` variant in a child with a compatible neurodevelopmental/behavioral phenotype.

- **Genetic testing (the diagnostic cornerstone):**
  - **Exome sequencing (WES)** and **genome sequencing (WGS)** are the primary diagnostic routes — all reported cases were ascertained through trio/exome-based *de novo* variant discovery (Harris et al. 2021). Trio testing (proband + parents) is important to establish *de novo* status.
  - **Multigene neurodevelopmental/intellectual-disability panels** that include `RFX7` are an alternative (Genomics England PanelApp lists `RFX7` on its Intellectual disability panel, rated **green/high-evidence**).
  - **Chromosomal microarray (CMA)/karyotype/FISH** are relevant only for the distinct large 15q deletion CNVs that encompass `RFX7`, not for point variants.
  - Single-gene `RFX7` testing is available (NIH GTR lists `RFX7`).
  - Mitochondrial/repeat-expansion testing: **not applicable.**
- **Supporting clinical workup (not disease-specific):** developmental/cognitive assessment; brain MRI (Ledger 2023 found structural, progressive abnormalities — MRI is useful for characterizing severe cases); EEG if seizures occur.
- **Omics-based diagnostics:** None validated for this disorder.
- **Clinical criteria / differential diagnosis:** No formal diagnostic criteria. Differential diagnosis is the broad category of monogenic ID/ASD/ADHD, including the clinically overlapping **RFX3- and RFX4-related** neurodevelopmental disorders — distinguished only by the gene involved (and, per Harris et al., by somewhat different ASD propensity/severity).
- **Screening:** No newborn or population screening. Cascade/parental testing is used to confirm *de novo* status and for recurrence-risk counseling.

Ontology terms: diagnostic intervention concepts (e.g., exome/genome sequencing) — NCIT CURIEs **not retrieved** this session.

Sources: [Genomics England PanelApp – RFX7](https://panelapp.genomicsengland.co.uk/panels/285/gene/RFX7/); [NIH GTR – RFX7](https://www.ncbi.nlm.nih.gov/gtr/genes/64864/); [Harris et al. 2021, PMID 33658631](https://pubmed.ncbi.nlm.nih.gov/33658631/); [Ledger et al. 2023, PMID 36334883](https://pubmed.ncbi.nlm.nih.gov/36334883/).

---

## 11. Outcome / Prognosis

**Limited data.** No survival, mortality, or formal prognostic studies exist.
- **Survival/mortality:** Not systematically reported; the disorder is a neurodevelopmental condition rather than an inherently lethal one, but the severe end (microcephaly, dyskinesia, failure to thrive, progressive CNS disease; Ledger 2023) implies significant morbidity and potential for feeding/neurological complications.
- **Morbidity/function:** Lifelong intellectual disability, communication impairment, and behavioral dysregulation are expected; degree of disability is **variable**.
- **Complications:** Seizures (subset), feeding failure/failure to thrive, movement disorder (dyskinesia/dystonia) in severe cases.
- **Prognostic factors:** Not formally defined. Severity may correlate with variant and with presence of microcephaly/progressive imaging changes, but this is anecdotal (single severe case). **No validated prognostic biomarkers.**

Sources: [Ledger et al. 2023, PMID 36334883](https://pubmed.ncbi.nlm.nih.gov/36334883/); NCBI MedGen UID 1841073.

---

## 12. Treatment

**No disease-specific or disease-modifying therapy exists.** Management is **symptomatic and supportive**, following general standards for neurodevelopmental disorders:
- **Pharmacotherapy:** No `RFX7`-targeted drug. Symptomatic agents used for comorbidities per general practice — e.g., stimulants/other agents for ADHD, antiseizure medication for epilepsy, agents for sleep and for behavioral dysregulation/aggression. None validated specifically in MRD71; no pharmacogenomic guidance specific to this gene.
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** None; no trials.
- **Surgical/interventional:** None specific; feeding support (e.g., for failure to thrive) as clinically needed.
- **Supportive/rehabilitative:** Early intervention, **speech/language therapy, occupational therapy, physical therapy**, special education, behavioral therapy for ASD/ADHD, nutritional support.
- **Experimental trials:** No ClinicalTrials.gov entries specific to MRD71/`RFX7` were identified this session.
- **Treatment outcomes/adverse events:** No disease-specific data.

Ontology terms: supportive-care/therapy NCIT CURIEs **not retrieved**; identifiers not asserted.

Sources: general management inference; no disease-specific treatment literature was retrievable (consistent with the ultra-rare, recently defined status).

---

## 13. Prevention

- **Primary prevention:** Not possible — a *de novo* genetic disorder.
- **Secondary prevention:** Early developmental screening and intervention to optimize function (general ID/ASD standard; not specific to MRD71).
- **Genetic counseling:** Relevant for families — confirming *de novo* status conveys **low recurrence risk** for the parents' future pregnancies (with a residual risk from possible gonadal mosaicism). An affected individual, as an autosomal dominant case, would have a theoretical 50% transmission risk. **Prenatal/preimplantation testing** is technically feasible once a familial variant is known.
- **Immunization / public health / environmental / prophylaxis:** Not applicable.

Sources: standard autosomal dominant / *de novo* genetic-counseling principles; [OMIM 620330](https://omim.org/entry/620330).

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** `RFX7` is conserved across vertebrates. **Mouse ortholog `Rfx7`** (NCBI Gene **319758**, chromosome 9, map 9 40.08 cM; MGI marker MGI:2442675). A **zebrafish ortholog `rfx7a`** exists (ZFIN gene ZDB-GENE-100309-3, from search results). (Species NCBITaxon CURIEs not independently retrieved, so not asserted.)
- **Natural disease in other species:** No naturally occurring `RFX7` disease in companion animals or wildlife was found (no OMIA entry retrieved). **No data.**
- **Comparative biology / zoonosis:** Not applicable (genetic developmental disorder; no transmission). RFX family and X-box regulation are evolutionarily conserved, supporting cross-species mechanistic study.

Sources: NCBI Gene 319758 (mouse Rfx7, E-utilities); [ZFIN rfx7a](https://zfin.org/ZDB-GENE-100309-3); MGI:2442675.

---

## 15. Model Organisms

- **Mouse (`Mus musculus`, `Rfx7`, MGI:2442675; NCBI Gene 319758, chr 9):** Per Mouse Genome Informatics annotations (via web search of the MGI phenotype page), **homozygous `Rfx7` knockouts show preweaning lethality with incomplete penetrance** (alleles *tm1.2Ggaur* and *tm2b(EUCOMM)Hmgu*) — i.e., death before weaning, not specifically embryonic lethality. **Heterozygotes** show **decreased locomotor activity** (a behaviorally relevant phenotype) and there are also reported **abnormal NK-cell morphology** phenotypes. The heterozygous locomotor phenotype is of interest as a possible correlate of the human haploinsufficiency behavioral phenotype, though direct neurodevelopmental modeling of MRD71 has not been reported.
- **Zebrafish:** A `rfx7a` ortholog is annotated in ZFIN, but **no published `rfx7` mutant/morphant neurodevelopmental phenotype was found** this session.
- **Other models (Drosophila, C. elegans, cell/organoid/iPSC):** No MRD71-specific models identified. The RFX7 target-network and p53-axis mechanistic work (Coronel 2021; Schwab 2023) was done largely in **human cell lines**, providing in-vitro functional context rather than a disease model.
- **Model characteristics / limitations:** The mouse het locomotor phenotype offers partial face validity; no model has been shown to recapitulate the full human ID/ASD/ADHD spectrum. **Phenotype-recapitulation data are limited.**

Sources: [MGI Rfx7 phenotypes (MGI:2442675)](https://www.informatics.jax.org/marker/phenotypes/MGI:2442675) (via web search); NCBI Gene 319758; [ZFIN rfx7a](https://zfin.org/ZDB-GENE-100309-3); [Coronel et al. 2021, PMID 34197623](https://pubmed.ncbi.nlm.nih.gov/34197623/); [Schwab et al. 2023, PMID 36864036](https://pubmed.ncbi.nlm.nih.gov/36864036/).

---

## Key References

1. **Harris HK, Nakayama T, Lai J, … Yu TW.** *Disruption of RFX family transcription factors causes autism, attention-deficit/hyperactivity disorder, intellectual disability, and dysregulated behavior.* **Genet Med. 2021 Jun;23(6):1028–1040.** PMID **33658631**; PMC9472083; DOI 10.1038/s41436-021-01114-z. *(Core cohort; 38 individuals / 33 families with de novo RFX3/RFX4/RFX7 variants, incl. 14 RFX7 LOF carriers; establishes RFX genes in monogenic ID/ADHD/ASD; brain expression; X-box motif enrichment near ASD risk genes.)*
2. **Ledger ML, Kaare M, Mailo JA, Jain-Ghai S.** *Phenotype expansion and neurological manifestations of neurobehavioural disease caused by a variant in RFX7.* **Eur J Med Genet. 2023 Jan;66(1):104657.** PMID **36334883**; DOI 10.1016/j.ejmg.2022.104657. *(19-month-old, de novo missense RFX7; severe GDD, speech delay, microcephaly, dyskinetic movements, failure to thrive; first FTT association; progressive CNS imaging changes.)*
3. **Coronel L, … Fischer M.** *Transcription factor RFX7 governs a tumor suppressor network in response to p53 and stress.* **Nucleic Acids Res. 2021 Jul 21;49(13):7437–7456.** PMID **34197623**; DOI 10.1093/nar/gkab575.
4. **Schwab K, … Fischer M.** *Multi-omics analysis identifies RFX7 targets involved in tumor suppression and neuronal processes.* **Cell Death Discov. 2023 Mar 3;9(1):80.** PMID **36864036**; DOI 10.1038/s41420-023-01378-1.
5. **OMIM #620330** (phenotype) and ***612660** (`RFX7` gene); **MONDO:0957228**; **NCBI Gene 64864 / MedGen UID 1841073 / ClinVar**; **Genomics England PanelApp**; **MGI:2442675**.

---

### Data gaps and caveats (for the knowledge-base curator)
- **Could not retrieve this session:** full text of Harris et al. 2021 and Ledger et al. 2023 (hosts blocked/bot-challenged), so **per-phenotype frequency percentages and the complete patient-level RFX7 variant table are incomplete**; the gnomAD **pLI/LOEUF constraint value** for RFX7; OMIM's own allelic-variant list and clinical synopsis verbatim (substituted with MedGen-derived synopsis); any **Orphanet entry/prevalence**.
- **Ontology IDs asserted** are limited to those actually looked up: HPO terms (via OLS4/MedGen), `MONDO:0957228`, `HGNC:25777`. **GO, CL, UBERON, CHEBI, NCIT, and NCBITaxon CURIEs were not retrieved and are deliberately not asserted** — the relevant concepts are described in prose instead so a curator can map them.
- The p53/tumor-suppressor mechanistic literature (refs 3–4) is robust but was generated in **cancer/cell-line** contexts; its application to the MRD71 neurodevelopmental mechanism is a **reasonable but unproven inference**, flagged as such in §6.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 10 |
| On topic | 3 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1093/nar/gkab575` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:33658631`: "plus hypersensitivity to sensory stimuli and sleep problems"
  - closest text in source: "RESULTS: These individuals share neurobehavioral features including ASD, intellectual disability, and/or ADHD; other frequent features include hypersensitivity to sensory stimuli and sleep problems"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 23 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0957228` (8 mentions) - the report calls it "Monarch"; MONDO calls it **intellectual developmental disorder, autosomal dominant 71, with behavioral abnormalities**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0061044` (1 mention), reported as "OLS4 xref"
- `MGI:2442675` (7 mentions)