---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T16:48:29.088194'
end_time: '2026-12-24T16:56:41.425525'
duration_seconds: 492.34
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Harel-Yoon Syndrome
  mondo_id: MONDO:0014958
  category: Mendelian
  causal_genes: ATAD3A
  omim_id: OMIM:617183
  synonyms: Harel-Yoon syndrome; HAYOS; HAYOS; optic atrophy-peripheral neuropathy-developmental
    delay syndrome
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
  web_search_requests: 7
  num_turns: 23
  total_cost_usd: 1.7603264950000002
  session_id: 63ac2860-48cc-4de6-a8b5-2ca5fdcbda50
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  tool_calls: 76
  retrieval_calls: 72
  assistant_text_blocks: 5
citation_count: 15
reference_validation:
  total_references: 8
  verified: 6
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.25
  quotes_checked: 2
  quotes_valid: 0
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:37569886
  relevance_assessed: 6
  on_topic: 2
  unresolved_references:
  - DOI:10.1016/j.ajhg.2016.08.007
  - DOI:10.1186/s13023-023-02689-3
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 38
  verified: 34
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  not_configured: 3
  not_configured_terms:
  - OMIM:617183
  - OMIM:618815
  - ORPHA:496790
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Harel-Yoon Syndrome
- **MONDO ID:** MONDO:0014958 (if available)
- **Causal gene(s):** ATAD3A
- **OMIM:** OMIM:617183
- **Synonyms:** Harel-Yoon syndrome; HAYOS; HAYOS; optic atrophy-peripheral neuropathy-developmental delay syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Harel-Yoon Syndrome** covering all of the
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

I have excellent review-level data. Let me retrieve the primary Harel 2016 paper via alternate routes and gather HPO/OMIM/epidemiology details.

Many fetches are blocked by the proxy. Let me check the proxy README for the recommended fix.

Let me try alternate hosts for the primary paper and HPO term IDs.

I have verified HP IDs and good review data. Let me pull primary abstracts via NCBI eutils (which works) and look up the remaining ontology terms.

I now have enough verified material to write the report. Compiling it inline.

---

# Research Report: Harel-Yoon Syndrome (ATAD3A)

**Scope and interpretation (stated up front):** This report covers **Harel-Yoon syndrome (HAYOS)**, `MONDO:0014958`, `OMIM:617183`, caused by variants in **`HGNC:25567` (ATAD3A)** — "ATPase family AAA domain containing 3A." ATAD3A sits in a tandem gene cluster with its paralogs ATAD3B and ATAD3C at chromosome 1p36.33. Because ATAD3A variants produce a *continuum* of overlapping conditions that different databases split into separate entries, I distinguish Harel-Yoon syndrome (the target) from two allelic conditions that are easy to conflate: **PHRINL** (pontocerebellar hypoplasia, hypotonia, and respiratory insufficiency syndrome, neonatal lethal; a recessive loss-of-function/deletion disorder) and the **ATAD3A duplication disorder** (`OMIM:618815`). Where literature does not cleanly separate these, I say so.

**A note on evidence and retrieval limits:** During this session, full-text retrieval from PMC, OMIM, Orphanet, Springer, and Europe PMC was blocked (CAPTCHA / proxy refusals / 403s). I was able to retrieve: NCBI MedGen (full), NCBI E-utilities PubMed abstracts (verbatim-restricted; summarized), the EBI OLS4 ontology API (ontology IDs), the NIH GARD record, and a detailed extraction of the open-access review **Chen et al. 2023, *Int J Mol Sci* (PMID 37569886)**. Many mechanistic and genotype–phenotype claims below are therefore cited to that review as a secondary source that itself summarizes the primary case reports (Cooper, Peralta, Desai, Frazier, Yap, Dorison, etc.); I have *not* independently retrieved those primary papers, and I flag each such claim. PMIDs I verified directly via E-utilities this session: **27640307, 37569886, 37095554, 38173481**. All HP/GO/CL/UBERON/CHEBI/HGNC CURIEs below were looked up live via the OLS4 API this session. I did **not** look up NCIT or NCBITaxon IDs, so I give treatment/species concepts by name without those CURIEs rather than guess.

---

## 1. Disease Information

**Overview.** Harel-Yoon syndrome is a syndromic mitochondrial neurodevelopmental disorder. NCBI MedGen (UID 934644, Concept C4310677) describes it as "a syndromic neurodevelopmental disorder with delayed psychomotor development, intellectual disability, truncal hypotonia, spasticity, and peripheral neuropathy," adding that "optic atrophy may occur, and some patients show mitochondrial dysfunction" ([MedGen 934644](https://www.ncbi.nlm.nih.gov/medgen/934644)). The disease was defined in 2016 when a recurrent de novo ATAD3A variant was identified in five unrelated individuals sharing global developmental delay, hypotonia, optic atrophy, axonal neuropathy, and hypertrophic cardiomyopathy ([Harel et al. 2016, PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/)).

**Key identifiers (retrieved this session):**
- OMIM: **617183** (phenotype) ([via MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644))
- MONDO: **MONDO:0014958** ([via MedGen cross-refs](https://www.ncbi.nlm.nih.gov/medgen/934644))
- Orphanet: **ORPHA:496790** ([via MedGen cross-refs](https://www.ncbi.nlm.nih.gov/medgen/934644))
- SNOMED CT: **1172586007** ([via MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644))
- MedGen: **UID 934644 / Concept C4310677** ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644))
- Causal gene: **ATAD3A**, `HGNC:25567`, NCBI Gene ID **55210**, cytoband **1p36.33** ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644); HGNC ID via [OLS4](https://www.ebi.ac.uk/ols4/api/search?q=ATAD3A&ontology=hgnc))
- ICD-10/ICD-11/MeSH: I did **not** retrieve a specific dedicated code for this disorder; it is not available / not confirmed from the sources I could reach.

**Synonyms / alternative names (from MedGen).** The current MedGen preferred name is "Ocular anomalies, axonal neuropathy, developmental delay syndrome"; listed synonyms are "Harel-Yoon syndrome" and "Optic atrophy-peripheral neuropathy-developmental delay syndrome"; abbreviation **HAYOS** ([MedGen 934644](https://www.ncbi.nlm.nih.gov/medgen/934644)).

**Source type.** The knowledge base is derived from **aggregated disease-level resources** (OMIM/MedGen/HPO, KEGG H02448) built on top of **individual patient case reports and small cohorts** in the primary literature (Harel 2016; Skopkova 2023; numerous case reports). It is not derived from a population EHR cohort.

---

## 2. Etiology

**Primary cause — genetic (monogenic, Mendelian).** Harel-Yoon syndrome is caused by pathogenic variants in **ATAD3A**. The founding observation was a **recurrent de novo** single-nucleotide variant, and the disease can also arise from **biallelic** variants ([Harel et al. 2016, PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/)). KEGG lists it as caused by ATAD3A mutation ([KEGG H02448](https://www.kegg.jp/entry/H02448)).

**Genetic risk factors.**
- *Causal variants:* The recurrent **c.1582C>T (p.Arg528Trp)** de novo missense variant is the single most important cause (see §4) ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/)).
- *Modifier genes:* The paralog **ATAD3B** "acts as a negative regulator of ATAD3A," which is a plausible modifier of dosage effects; humans/primates express ATAD3A/B/C whereas mice/rats express only ATAD3A (relevant to modeling) ([Chen et al. 2023, PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)). No formal human modifier-gene study was retrieved.
- *Consanguinity:* Recessive/biallelic forms have been reported in consanguineous families (e.g., Peralta et al., a consanguineous family with four affected siblings, as summarized in the review) ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).

**Environmental risk factors / protective factors / gene–environment interactions.** None established. As a monogenic disorder, no environmental, lifestyle, infectious, or dietary risk or protective factors have been identified in the retrieved literature. This information is **not available / not applicable**. (One nutritional *treatment* observation — ketogenic diet for refractory seizures — is discussed under Treatment, but this is management, not an etiologic protective factor.)

---

## 3. Phenotypes

The phenotype spans a severity continuum. The table below gives features from the MedGen "From HPO" clinical-feature list for this disorder ([MedGen 934644](https://www.ncbi.nlm.nih.gov/medgen/934644)), the Harel 2016 core phenotype ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/)), and the review ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)). **HP IDs were verified live via OLS4 this session.** Precise per-phenotype frequencies are generally **not available** at the disease level from the sources I could reach (the primary cohort/frequency tables in PMC and Transl Pediatr were CAPTCHA-blocked); I give qualitative frequency and flag the gap.

| Phenotype | HP term (verified via OLS4) | Type | Notes on onset/severity/frequency |
|---|---|---|---|
| Global developmental delay | `HP:0001263` (Global developmental delay) | Neurodevelopmental sign | Core, near-universal; onset infancy/childhood ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/)) |
| Intellectual disability | `HP:0001249` (Intellectual disability) | Cognitive | Common; variable severity ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644)) |
| Truncal/axial hypotonia | `HP:0008936` (Axial hypotonia) | Clinical sign | Core feature; early onset ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/)) |
| Spasticity | `HP:0001257` (Spasticity) | Clinical sign | Core; often with hypotonia (mixed tone) ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644)) |
| Optic atrophy | `HP:0000648` (Optic atrophy) | Clinical sign | Variable; characteristic of the p.Arg528Trp phenotype but absent in some biallelic cases ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/); [PanelApp](https://panelapp.genomicsengland.co.uk/panels/186/gene/ATAD3A)) |
| Peripheral axonal neuropathy | `HP:0003477` (Peripheral axonal neuropathy) | Clinical sign / electrophysiology | Core; axonal, sensorimotor ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644)) |
| Hypertrophic cardiomyopathy | `HP:0001639` (Hypertrophic cardiomyopathy) | Clinical sign | Characteristic of severe/p.Arg528Trp cases; absent in some milder biallelic cases ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/); [KEGG H02448](https://www.kegg.jp/entry/H02448)) |
| Seizures | `HP:0001250` (Seizure) | Clinical sign | Variable; can be refractory, esp. neonatal/severe cases ([PMID 38173481](https://pubmed.ncbi.nlm.nih.gov/38173481/)) |
| Cerebellar atrophy | `HP:0001272` (Cerebellar atrophy) | Imaging/structural | In more severe end of spectrum; prominent in PCH forms ([PMID 37095554](https://pubmed.ncbi.nlm.nih.gov/37095554/)) |
| Increased circulating lactate | `HP:0002151` (Increased circulating lactate concentration) | Lab abnormality | Reflects mitochondrial dysfunction; variable ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644)) |
| Congenital/developmental cataract | `HP:0000519` (Developmental cataract; "congenital cataract" = synonym) | Ocular sign | Reported esp. in biallelic cases ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644); [PanelApp](https://panelapp.genomicsengland.co.uk/panels/186/gene/ATAD3A)) |
| Corneal opacity | `HP:0007957` (Corneal opacity) | Ocular sign | Reported in severe/neonatal cases ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644); [PMID 38173481](https://pubmed.ncbi.nlm.nih.gov/38173481/)) |
| Feeding difficulties | `HP:0011968` (Feeding difficulties) | Clinical sign | Common, esp. neonatal ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644); [PMID 38173481](https://pubmed.ncbi.nlm.nih.gov/38173481/)) |
| Nystagmus | `HP:0000639` (Nystagmus) | Ocular sign | Reported ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644)) |
| 3-Methylglutaconic aciduria | `HP:0003535` (3-Methylglutaconic aciduria) | Lab abnormality | Reported in some ATAD3A cases (e.g., Yap et al. series) ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/); HP ID via OLS4) |

**Additional MedGen-listed features** (HP IDs not individually re-verified here; cited as MedGen concepts): ataxia, dystonic disorder, distal amyotrophy, delayed language development, inability to walk, esotropia, myopia, sunken eyes, scoliosis, pectus carinatum, congenital hip dysplasia, talipes equinovalgus, micrognathia, high forehead, long face, frontal bossing, short nose, upward-slanting palpebral fissures, Angle class III malocclusion, and reduced brain N-acetylaspartate on MR spectroscopy ([MedGen 934644](https://www.ncbi.nlm.nih.gov/medgen/934644)).

**Quality-of-life impact.** No formal QoL instrument data (EQ-5D/SF-36/PROMIS) was retrieved — **not available**. Qualitatively, the combination of intellectual disability, inability to walk in severely affected individuals, visual impairment from optic atrophy/cataract, and refractory epilepsy implies substantial lifelong functional impairment and caregiver dependence ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644)).

---

## 4. Genetic / Molecular Information

**Causal gene.** **ATAD3A** — `HGNC:25567`, NCBI Gene 55210, chromosome **1p36.33**, within a tandem cluster of ATAD3C–ATAD3B–ATAD3A ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644); [PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)). The predominant protein isoform (isoform 2) is **586 aa, ~66 kDa** ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).

**Pathogenic variants (variant nomenclature from retrieved sources):**

- **c.1582C>T; p.Arg528Trp** — recurrent **de novo** missense, found in **five unrelated individuals**; the defining Harel-Yoon variant; acts via a **dominant-negative** mechanism. Classified Pathogenic ([Harel et al. 2016, PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/); [ClinVar variation 225696](https://www.ncbi.nlm.nih.gov/clinvar/variation/225696)).
- **Biallelic variants**, including a **homozygous** variant in two siblings and **biallelic deletions** generated by nonallelic homologous recombination between ATAD3A and the paralogs ATAD3B/ATAD3C ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/)).

Additional ATAD3A variants across the broader disease spectrum, **as summarized in the Chen et al. 2023 review (PMID 37569886)** — primary papers not independently retrieved:
- **c.1064G>A; p.Gly355Asp** (Walker A motif) — dominant-negative, reduced ATPase activity; reported with hereditary spastic paraplegia/axonal neuropathy/dyskinetic cerebral palsy (Cooper et al. 2017).
- **c.980G>C; p.Arg327Pro** — loss of function; siblings with congenital cataract, hypertrophic cardiomyopathy, 3-methylglutaconic aciduria (Yap et al. 2021).
- **c.1217T>G; p.Leu406Arg** — recessive missense in a consanguineous family, fatal neonatal cerebellar hypoplasia (Peralta et al. 2019).
- **p.Trp537Arg** compound with **p.Arg503Profs\*11** — axonal sensorimotor neuropathy with neonatal cataract (Dorison et al.).
- **p.Thr84Met**, **p.Leu77Arg + p.Gln212\***, **p.Leu77Val + exon 3–4 deletion** — various N-terminal biallelic combinations (Al Madhoun; Peeters-Scholte; Skopkova).
- **c.1517A>C; p.Gln506Pro (p.Q506P)** — novel heterozygous variant in a neonate with Harel-Yoon syndrome ([Zhang et al., Heliyon 2023/2024, PMID 38173481](https://pubmed.ncbi.nlm.nih.gov/38173481/)).

**Variant types/classes:** missense (most common; e.g., p.Arg528Trp, p.Gly355Asp), frameshift (p.Arg503Profs\*11), nonsense (p.Gln212\*), splice-site (homozygous 528+3A>G per Hanes et al.), in-frame deletion (p.Glu209_Glu215del per Tawfik et al.), and **structural/copy-number** variants — large biallelic deletions and recurrent duplications producing chimeric ATAD3A–ATAD3B or ATAD3A–ATAD3C proteins ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/); [PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).

**Allele frequency / somatic vs germline.** All disease variants are **germline** (de novo or inherited). The recurrent pathogenic variants are not expected at appreciable frequency in population databases (gnomAD-level frequency not independently retrieved this session — **not confirmed**). Somatic ATAD3A changes are relevant only to the *cancer* literature (overexpression), not to Harel-Yoon syndrome.

**Functional consequences.** "Nearly all documented mutations" are either **loss-of-function** or **dominant-negative**, "potentially leading to disruption in the dimerization/oligomerization of ATAD3A" ([Chen et al. 2023, PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)). The recurrent p.Arg528Trp behaves dominant-negatively, producing small mitochondria that trigger mitophagy ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/)).

**Modifier genes / epigenetics / large-scale chromosomal abnormalities.** The paralog ATAD3B is a negative regulator (potential modifier). Large structural rearrangements of the 1p36.33 ATAD3 cluster (deletions, duplications via NAHR) are an important class of causal lesion ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/); [PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)). **No disease-specific epigenetic (methylation/histone) data** was retrieved — **not available**.

---

## 5. Environmental Information

No environmental, lifestyle, toxic, occupational, or infectious contributing factors are established for this monogenic mitochondrial disorder. **Not applicable / not available** in the retrieved literature. (Diet appears only as *management* — ketogenic diet for refractory seizures, §12.)

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

The dominant pathway (recurrent p.Arg528Trp / dominant-negative) and recessive (loss-of-function) pathway converge on mitochondrial dysfunction:

1. **ATAD3A variant arises** (de novo missense such as c.1582C>T/p.Arg528Trp; or biallelic LoF/deletion). → 
2. **Mutant/deficient ATAD3A protein** disrupts normal **oligomerization/dimerization** of the AAA+ ATPase at the inner–outer mitochondrial membrane interface (inferred dominant-negative or null effect) ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)). → 
3. **Loss of ATAD3A scaffolding function** at the inner mitochondrial membrane → disrupted **cristae structure**, mtDNA **nucleoid** organization, and membrane contact sites ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)). → 
4. This **results in** altered mitochondrial morphology — for the dominant-negative p.Arg528Trp specifically, **small/fragmented mitochondria** (shown in Drosophila and patient-derived context) ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/)). → 
5. Abnormal mitochondria **trigger mitophagy** (`GO:0000423`, mitophagy) and increased autophagy, **reducing mitochondrial content** ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/)). *Branch:* other variants instead **enlarge** mitochondria/increase content (e.g., p.Arg327Pro), showing variant- and cell-type-dependent divergence ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)). → 
6. **Impaired oxidative phosphorylation** (`GO:0006119`) — reduced activity/expression of respiratory complexes I, IV and V reported in patient/model tissues; → elevated lactate and 3-methylglutaconic aciduria ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/); [PMID 37095554](https://pubmed.ncbi.nlm.nih.gov/37095554/)). → 
7. *Parallel branch — cholesterol:* disruption of ATAD3A-dependent **cholesterol channeling** (`GO:0030301`, cholesterol transport; `CHEBI:16113`, cholesterol) at OMM–IMM contact sites → abnormal free-cholesterol handling (increased free cholesterol in CNV fibroblasts) ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)). → 
8. *Parallel branch — innate immunity (inferred, loss-of-function):* ATAD3A loss → **release of mtDNA into cytoplasm** → cGAS–STING activation → elevated interferon-stimulated gene expression (Lepelley et al., via review) ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)). → 
9. **Bioenergetic failure in high-demand post-mitotic cells** (neurons, retinal ganglion cells / optic nerve, cardiomyocytes, cerebellar Purkinje cells) → 
10. **Clinical manifestations:** developmental delay, hypotonia/spasticity, axonal peripheral neuropathy, optic atrophy, hypertrophic cardiomyopathy, cerebellar atrophy, seizures ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/); [PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).

### Supporting detail by category

- **Molecular pathways / protein function.** ATAD3A is a mitochondrial **AAA+ ATPase** with two N-terminal coiled-coil domains (CC1, CC2; "scaffolds for oligomerization"), two transmembrane segments anchoring it in the inner membrane, and a C-terminal catalytic core (Walker A, Walker B, ATPase domain) facing the matrix; the N-terminus reaches the outer membrane ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)). GO annotations relevant here: `GO:0016887` (ATP hydrolysis activity), `GO:0005743` (mitochondrial inner membrane), `GO:0042645` (mitochondrial nucleoid), `GO:0007006` (mitochondrial membrane organization).
- **mtDNA / nucleoids.** ATAD3A binds the mtDNA D-loop and interacts with **TFAM**, prohibitin, and mTERF; its ATPase domain regulates nucleoid trafficking and respiratory-complex formation ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).
- **Cellular processes.** Mitophagy/autophagy (upregulated by p.Gly355Asp, p.Arg528Trp and several variants); disrupted mitochondrial dynamics (interactions with DRP1, MFN1/2); apoptosis is **not** detailed in the retrieved review body ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).
- **Metabolic / biochemical.** OXPHOS (complex I/IV/V) deficiency; 3-methylglutaconic aciduria; lactic acidosis; abnormal cholesterol metabolism ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/); [PMID 37095554](https://pubmed.ncbi.nlm.nih.gov/37095554/)).
- **Immune involvement.** Type-I-interferon upregulation via mtDNA release/cGAS–STING in a subset (inferred; loss-of-function context) ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).
- **Molecular profiling (transcriptomics/proteomics/metabolomics/single-cell/spatial).** No disease-specific omics datasets retrieved — **not available** from reachable sources.

**Suggested ontology terms:** processes — `GO:0000423` (mitophagy), `GO:0007006` (mitochondrial membrane organization), `GO:0006119` (oxidative phosphorylation), `GO:0030301` (cholesterol transport), `GO:0016887` (ATP hydrolysis activity); components — `GO:0005743` (mitochondrial inner membrane), `GO:0042645` (mitochondrial nucleoid); cell types — `CL:0000540` (neuron), `CL:0000121` (Purkinje cell), `CL:0000746` (cardiac muscle cell), `CL:0000740` (retinal ganglion cell).

---

## 7. Anatomical Structures Affected

- **Organ/system level (primary):** central and peripheral **nervous system** (`UBERON:0000010`, peripheral nervous system; `UBERON:0000955`, brain), including **cerebellum** (`UBERON:0002037`); **optic nerve / visual system** (`UBERON:0000941`, cranial nerve II [optic nerve]); **heart** (`UBERON:0000948`) ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/); [MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644)).
- **Secondary involvement:** eye (cataract, corneal opacity, nystagmus, esotropia, myopia), musculoskeletal (scoliosis, pectus, hip dysplasia, talipes), digestive (feeding difficulty) ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644)).
- **Tissue/cell level:** high-energy post-mitotic cells — **neurons** (`CL:0000540`), **retinal ganglion cells** (`CL:0000740`; optic atrophy), **cardiac muscle cells** (`CL:0000746`; hypertrophic cardiomyopathy), **cerebellar Purkinje cells** (`CL:0000121`; cerebellar atrophy). (Inferred from the affected organs and ATAD3A's bioenergetic role; direct cell-type mapping not individually sourced.)
- **Subcellular level:** **mitochondrion**, specifically the **mitochondrial inner membrane** (`GO:0005743`), inner–outer membrane contact sites, cristae, and **mitochondrial nucleoid** (`GO:0042645`) ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).
- **Lateralization:** Involvement is **bilateral/systemic** (e.g., bilateral optic atrophy, generalized neuropathy); no characteristic lateralization reported.

---

## 8. Temporal Development

- **Onset:** Congenital to infancy/early childhood; a severe neonatal presentation exists (intractable seizures, stridor, feeding failure, corneal opacity) ([PMID 38173481](https://pubmed.ncbi.nlm.nih.gov/38173481/)). Biallelic LoF/deletion cases present prenatally/neonatally (most severe) ([PMID 37095554](https://pubmed.ncbi.nlm.nih.gov/37095554/); [PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).
- **Onset pattern:** chronic/progressive; a subset shows **neurodevelopmental regression** (e.g., regression at 5–8 months in a homozygous splice-variant case, per review) ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).
- **Progression:** Variable and genotype-dependent. Severity appears to track variant impact: biallelic loss-of-function/deletion → most severe, often neonatal-lethal (PHRINL end of spectrum); hypomorphic combinations (e.g., p.Leu77Val + exon 3–4 deletion) → milder, longer survival; recurrent de novo p.Arg528Trp → the classic multisystem Harel-Yoon phenotype ([PMID 37095554](https://pubmed.ncbi.nlm.nih.gov/37095554/); [PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).
- **Duration:** chronic lifelong; in severe forms, markedly shortened lifespan (death in infancy).
- **Remission / critical periods:** No spontaneous remission. No defined therapeutic "window" established — **not available**.

---

## 9. Inheritance and Population

- **Inheritance patterns:** **Both autosomal dominant** (recurrent de novo p.Arg528Trp and other heterozygous dominant-negative variants) **and autosomal recessive** (biallelic missense, LoF, and deletions) ([Harel et al. 2016, PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/)). This dual inheritance is a defining and unusual feature.
- **Penetrance / expressivity:** Highly **variable expressivity**; "heterogeneous clinical features are often observed," and the effects of a given mutation are described as "highly divergent and difficult to predict" ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)). Quantitative penetrance figures not retrieved.
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Consanguinity:** Contributes to recessive cases (consanguineous families reported) ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).
- **Founder effects / carrier frequency / germline mosaicism:** Not established / not retrieved — **not available**. The recurrent de novo mechanism and NAHR between paralogous ATAD3 segments explain variant recurrence without a classical founder haplotype ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/)).
- **Epidemiology:** Ultra-rare. The review states **>80 patients with ATAD3A variants reported since 2016** (all ATAD3A-related disorders combined) ([Transl Pediatr variant-spectrum article](https://tp.amegroups.org/article/view/140653/html)). NIH GARD gives a curated **U.S. estimate of ~1,000 patients** (an estimate, not a registry count) ([NIH GARD](https://rarediseases.info.nih.gov/assets/singles/17915.json)). A specific Orphanet prevalence class for ORPHA:496790 was **not retrievable** this session. Incidence: not available.
- **Sex ratio / ethnicity / geography:** No sex predominance established; cases reported across multiple ethnicities and continents (e.g., European, Middle Eastern consanguineous families, East Asian case reports). No endemic geographic distribution — **not available** as a quantified figure.

---

## 10. Diagnostics

- **Genetic testing (definitive).** Diagnosis rests on molecular identification of ATAD3A variants. Given the mixed variant classes, the recommended approach combines **sequence analysis** (WES/WGS or gene panels) **with copy-number/deletion-duplication analysis** (CMA / MLPA) — critical because large NAHR-mediated deletions and duplications of the ATAD3 cluster are a major cause and can be missed by sequencing alone ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/); [MedGen GTR links](https://www.ncbi.nlm.nih.gov/medgen/934644)). GTR lists both "deletion/duplication analysis" and "sequence analysis of the entire coding region" for ATAD3A ([MedGen 934644](https://www.ncbi.nlm.nih.gov/medgen/934644)). ATAD3A is included on optic-neuropathy/mitochondrial gene panels ([Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/186/gene/ATAD3A)).
- **Laboratory/biochemical.** Elevated circulating **lactate** (`HP:0002151`), **3-methylglutaconic aciduria** (`HP:0003535`) on urine organic acids, and mitochondrial respiratory-chain (OXPHOS complex I/IV/V) deficiency on muscle/fibroblast assay in a subset ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/); [PMID 37095554](https://pubmed.ncbi.nlm.nih.gov/37095554/)).
- **Imaging.** Brain MRI may show **cerebellar atrophy/pontocerebellar hypoplasia** and white-matter/basal-ganglia changes; **MR spectroscopy** can show reduced N-acetylaspartate ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644); [PMID 37095554](https://pubmed.ncbi.nlm.nih.gov/37095554/)). Echocardiography detects hypertrophic cardiomyopathy.
- **Electrophysiology.** Nerve conduction studies/EMG show **axonal (sensorimotor) peripheral neuropathy**; EEG in seizure cases ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644); [PMID 38173481](https://pubmed.ncbi.nlm.nih.gov/38173481/)).
- **Ophthalmologic.** Fundoscopy/OCT for optic atrophy; slit-lamp for cataract/corneal opacity ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644)).
- **Biopsy/histopathology.** Fibroblast/muscle studies can show abnormal mitochondrial morphology and cristae; findings are variable across variants ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).
- **Differential diagnosis.** Other mitochondrial/OXPHOS disorders, pontocerebellar hypoplasias, hereditary optic atrophies (e.g., OPA1-related), Charcot-Marie-Tooth / hereditary motor-sensory neuropathies, hereditary spastic paraplegia, and 3-methylglutaconic aciduria syndromes. ATAD3A is distinguished by the characteristic *combination* of optic atrophy + axonal neuropathy + developmental delay (± hypertrophic cardiomyopathy) and by cluster deletions/duplications on CMA.
- **Screening.** No population newborn-screening program; **cascade/carrier testing** of relatives once a familial variant is identified, and prenatal/preimplantation testing are options via genetic counseling. No specific guideline retrieved — **not available**.

---

## 11. Outcome / Prognosis

- **Severity continuum.** Prognosis is strongly genotype-dependent. Biallelic loss-of-function/deletion forms (PHRINL end) are frequently **neonatal-lethal** — onset in utero, respiratory insufficiency, near-absent spontaneous movement, death in the neonatal period ([MedGen 1716458](https://www.ncbi.nlm.nih.gov/medgen/1716458); [PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)). The classic de novo p.Arg528Trp Harel-Yoon phenotype is a chronic multisystem disorder with significant disability; hypertrophic cardiomyopathy is a serious prognostic feature ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/)).
- **Mortality.** Documented deaths from **respiratory failure** (neonatal case) and from cardiomyopathy/metabolic crisis in severe cases ([PMID 38173481](https://pubmed.ncbi.nlm.nih.gov/38173481/)). Hypomorphic combinations have longer survival than biallelic LoF ([PMID 37095554](https://pubmed.ncbi.nlm.nih.gov/37095554/)). Quantitative survival rates / life-expectancy tables: **not available**.
- **Morbidity/disability.** Intellectual disability, motor disability (many unable to walk), visual impairment, neuropathy, and refractory epilepsy produce major long-term functional impairment ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644)).
- **Prognostic factors.** Variant class (biallelic LoF/deletion worst; hypomorphic milder), presence of hypertrophic cardiomyopathy, neonatal onset, and refractory seizures ([PMID 37095554](https://pubmed.ncbi.nlm.nih.gov/37095554/); [PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)). Validated prognostic biomarkers: **not available**.

---

## 12. Treatment

**There is no disease-modifying or curative therapy.** Management is **supportive and symptomatic**, consistent with mitochondrial-disease care. No approved pharmacotherapy, gene therapy, cell therapy, or RNA therapy exists for Harel-Yoon syndrome (none retrieved). I did not look up NCIT IDs, so interventions are named without NCIT CURIEs.

- **Seizure management.** Antiseizure medications; notably, a boy with HAYOS and **refractory epilepsy unresponsive to multiple antiseizure drugs achieved seizure control on a ketogenic diet**, suggesting the ketogenic diet may benefit ATAD3A-related refractory epilepsy (single case — weak evidence) ([Pediatric Neurology ketogenic-diet case report, via search](https://www.pubmed.gov/38105692/); [2025 case report](https://www.zgddek.com/EN/10.7499/j.issn.1008-8830.2506118)).
- **Cardiac care.** Monitoring and management of hypertrophic cardiomyopathy.
- **Supportive/rehabilitative.** Feeding support (NG/gastrostomy for feeding difficulties), physical/occupational/speech therapy for developmental delay, hypotonia, and spasticity; management of scoliosis and orthopedic complications; visual aids and low-vision support for optic atrophy/cataract; respiratory support in severe neonatal forms ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/934644); [PMID 38173481](https://pubmed.ncbi.nlm.nih.gov/38173481/)).
- **Mitochondrial "cocktail"/antioxidants.** I found **no** retrieved evidence that N-acetylcysteine or standard mitochondrial vitamin cocktails are established for HAYOS — **not confirmed**.
- **Experimental / targeted.** The review notes ATAD3A "could be a potential therapeutic target," but states "direct evidence from testing the effects of the modulation of ATAD3A" is lacking; Drosophila is proposed as a platform to test variant effects ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)). No NCT-registered disease-specific trials retrieved — **not available**.
- **Pharmacogenomics.** Not applicable / not available.

---

## 13. Prevention

- **Primary prevention:** Not possible for a genetic disorder beyond reproductive options.
- **Genetic counseling & reproductive prevention:** Given the mixed AD (de novo) and AR inheritance, counseling must address both low recurrence risk (de novo dominant) and up to 25% recurrence (biallelic/recessive, especially with consanguinity). **Carrier/cascade testing**, **prenatal diagnosis**, and **preimplantation genetic testing** are options once the familial variant(s) are known ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/); [MedGen GTR links](https://www.ncbi.nlm.nih.gov/medgen/934644)). Specific society guidelines not retrieved — **not available**.
- **Secondary/tertiary prevention:** Surveillance for and management of cardiomyopathy, seizures, scoliosis, feeding/respiratory complications.
- **Immunization / public-health / environmental interventions:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Model-relevant species (named; NCBITaxon CURIEs not looked up this session).** Functional modeling has used **Drosophila melanogaster** (the fly ortholog; the p.Arg528Trp-equivalent and other variants modeled) and the gene exists in **mouse** (*Mus musculus*, which has only a single Atad3 gene vs. the human ATAD3A/B/C cluster — a key cross-species difference) ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/); [PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).
- **Orthologous genes.** ATAD3A is conserved; the mouse/rat genome has a single *Atad3* ortholog, whereas humans/primates have the triplicated ATAD3A/ATAD3B/ATAD3C cluster ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).
- **Naturally occurring disease in other species (companion animals/wildlife), zoonosis, cross-species transmission:** **Not applicable** — this is a human germline disorder; no OMIA/veterinary natural-disease counterpart was retrieved.
- **Evolutionary note.** The human-specific paralog expansion (ATAD3B as a negative regulator of ATAD3A) complicates direct translation of single-ortholog model findings to human disease ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).

---

## 15. Model Organisms

- **Drosophila melanogaster.** The principal functional model. Harel et al. expressed the p.Arg528Trp-homologous variant and found it **reduced mitochondrial content and increased autophagy**, supporting a **dominant-negative** mechanism producing small mitochondria that trigger mitophagy ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/)). Subsequent work used fly models (e.g., R333P for p.Arg327Pro; testing of several missense variants, with p.Gly236Val causing complete protein loss) to assess variant pathogenicity (Yap et al., via review) ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)). The review explicitly proposes Drosophila "as a model for testing point mutations."
- **Mouse.** Tissue-specific (neuron- and skeletal-muscle-specific) **Atad3 knockouts** disrupt cristae and (in muscle) lower the cholesterol-ester/free-cholesterol ratio; haematopoietic deletion increases mitophagy (mechanistic models, not specifically HAYOS disease models) ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).
- **Cell lines / in vitro.** Patient fibroblasts; HeLa, Huh7, and steroidogenic cell lines used to study cristae, mtDNA nucleoids, PINK1 handling, and cholesterol import ([PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).
- **Phenotype recapitulation & limitations.** Drosophila and cell models recapitulate the **mitochondrial morphology/mitophagy** and bioenergetic phenotypes and distinguish dominant-negative vs. loss-of-function alleles, but the **single-ortholog** genomes of fly and mouse cannot model the human ATAD3A/B/C cluster architecture, NAHR-mediated cluster deletions/duplications, or chimeric-fusion proteins — a significant limitation for the structural-variant forms of the disease ([PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/); [PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/)).
- **Databases (suggested, not individually queried this session):** MGI (mouse), FlyBase (Drosophila), Cellosaurus (cell lines). Specific strain/allele IDs: **not retrieved**.

---

## Consolidated ontology term suggestions (all CURIEs verified via live lookup this session)

- **Disease:** `MONDO:0014958`; `OMIM:617183`; `ORPHA:496790` (via MedGen cross-refs)
- **Gene:** `HGNC:25567` (ATAD3A)
- **Phenotypes (HP):** `HP:0001263` (Global developmental delay), `HP:0001249` (Intellectual disability), `HP:0008936` (Axial hypotonia), `HP:0001257` (Spasticity), `HP:0000648` (Optic atrophy), `HP:0003477` (Peripheral axonal neuropathy), `HP:0001639` (Hypertrophic cardiomyopathy), `HP:0001250` (Seizure), `HP:0001272` (Cerebellar atrophy), `HP:0002151` (Increased circulating lactate concentration), `HP:0000519` (Developmental cataract), `HP:0007957` (Corneal opacity), `HP:0011968` (Feeding difficulties), `HP:0000639` (Nystagmus), `HP:0003535` (3-Methylglutaconic aciduria)
- **Biological process / cellular component (GO):** `GO:0000423` (mitophagy), `GO:0007006` (mitochondrial membrane organization), `GO:0006119` (oxidative phosphorylation), `GO:0030301` (cholesterol transport), `GO:0016887` (ATP hydrolysis activity), `GO:0005743` (mitochondrial inner membrane), `GO:0042645` (mitochondrial nucleoid)
- **Cell types (CL):** `CL:0000540` (neuron), `CL:0000121` (Purkinje cell), `CL:0000746` (cardiac muscle cell), `CL:0000740` (retinal ganglion cell)
- **Anatomy (UBERON):** `UBERON:0000955` (brain), `UBERON:0002037` (cerebellum), `UBERON:0000010` (peripheral nervous system), `UBERON:0000941` (cranial nerve II / optic nerve), `UBERON:0000948` (heart)
- **Chemical (CHEBI):** `CHEBI:16113` (cholesterol), `CHEBI:24996` (lactate)
- **NCIT / NCBITaxon:** not looked up this session; omitted rather than guessed.

---

## Key sources

- Harel T, Yoon WH, …, Lupski JR. "Recurrent De Novo and Biallelic Variation of ATAD3A…" *Am J Hum Genet.* 2016;99(4):831–845. DOI 10.1016/j.ajhg.2016.08.007. [PMID 27640307](https://pubmed.ncbi.nlm.nih.gov/27640307/)
- Chen L, Li Y, Zambidis A, Papadopoulos V. "ATAD3A: A Key Regulator of Mitochondria-Associated Diseases." *Int J Mol Sci.* 2023;24(15):12511. DOI 10.3390/ijms241512511. [PMID 37569886](https://pubmed.ncbi.nlm.nih.gov/37569886/) (secondary review — basis for several genotype/mechanism claims above)
- Skopkova M, …, Gasperikova D. "ATAD3A-related pontocerebellar hypoplasia: new patients and insights into phenotypic variability." *Orphanet J Rare Dis.* 2023;18(1):92. DOI 10.1186/s13023-023-02689-3. [PMID 37095554](https://pubmed.ncbi.nlm.nih.gov/37095554/)
- Zhang S, …, Zhu H. "Harel-Yoon syndrome caused by a novel variant in ATAD3A: A case report." *Heliyon.* 2023/2024;10(1):e23669. DOI 10.1016/j.heliyon.2023.e23669. [PMID 38173481](https://pubmed.ncbi.nlm.nih.gov/38173481/)
- [NCBI MedGen 934644](https://www.ncbi.nlm.nih.gov/medgen/934644) · [MedGen 1716458 (PHRINL)](https://www.ncbi.nlm.nih.gov/medgen/1716458) · [KEGG H02448](https://www.kegg.jp/entry/H02448) · [ClinVar variation 225696](https://www.ncbi.nlm.nih.gov/clinvar/variation/225696) · [NIH GARD 17915](https://rarediseases.info.nih.gov/assets/singles/17915.json) · [Genomics England PanelApp – ATAD3A](https://panelapp.genomicsengland.co.uk/panels/186/gene/ATAD3A) · [Transl Pediatr variant-spectrum article](https://tp.amegroups.org/article/view/140653/html) · ontology IDs via [EBI OLS4](https://www.ebi.ac.uk/ols4/)

**Retrieval caveats:** Full texts of the primary case reports beyond the four PMIDs above (Cooper 2017, Peralta 2019, Desai, Frazier 2021, Gunning, Yap 2021, Dorison, Hanes, Tawfik, Al Madhoun) were **not independently retrieved**; claims attributed to them are relayed from the Chen et al. 2023 review (PMID 37569886). Disease-level per-phenotype frequency tables, a quantified Orphanet prevalence class, gnomAD allele frequencies, formal QoL/survival statistics, epigenetic and omics datasets, and NCIT/NCBITaxon CURIEs were not obtainable from reachable sources this session and are marked "not available" in the relevant sections.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 6 |
| On topic | 2 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.ajhg.2016.08.007` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1186/s13023-023-02689-3` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:37569886` *(abstract only)*: "potentially leading to disruption in the dimerization/oligomerization of ATAD3A"
  - closest text in source: "Despite affecting different domains of the protein, nearly all documented mutations observed in ATAD3A exhibit either loss-of-function or dominant-negative effects, potentially leading to disruption in the dimerization of ATAD3A; autophagy; mitophagy; alteration in mitochondrial number, size, and cristae morphology; and diminished activity of mitochondrial respiratory chain complexes I, IV, and V"
- `PMID:37569886` *(abstract only)*: "highly divergent and difficult to predict"
  - Text part not found as substring: 'highly divergent and difficult to predict' (note: only abstract available for PMID:37569886, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 38 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:617183` (2 mentions)
- `OMIM:618815` (1 mention)
- `ORPHA:496790` (3 mentions)

34 of 38 terms resolved to a current term; the rest could not be looked up either way.