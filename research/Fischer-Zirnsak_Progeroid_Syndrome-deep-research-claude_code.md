---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5
cached: false
start_time: '2026-12-03T23:53:22.467355'
end_time: '2026-12-04T00:05:05.695893'
duration_seconds: 703.23
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Fischer-Zirnsak Progeroid Syndrome
  mondo_id: MONDO:0700301
  category: Mendelian
  causal_genes: SUPT7L
  omim_id: OMIM:621130
  synonyms: SUPT7L-related progeroid syndrome with generalized lipodystrophy; STAGA
    complex deficiency with congenital generalized lipodystrophy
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
  - claude-opus-5
  web_search_requests: 13
  num_turns: 26
  total_cost_usd: 3.0235630000000002
  session_id: 334a8188-c18e-4be2-824f-6616eb45c0cb
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 73
  retrieval_calls: 71
  assistant_text_blocks: 17
citation_count: 70
reference_validation:
  total_references: 74
  verified: 74
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 74
  on_topic: 19
  off_topic: 2
  off_topic_references:
  - PMID:9331371
  - PMID:20644199
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 92
  verified: 76
  not_found: 1
  obsolete: 0
  unverifiable: 15
  confabulation_rate: 0.013
  labels_checked: 10
  labels_matching: 7
  labels_variant: 3
  unresolved_terms:
  - RO:0004003
  unresolvable_prefixes:
  - MGI
  - Chr5
  - PubMed
  - MIM
  - OMIM
  - GARD
  - UMLS
  - GENCC
  - RGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Fischer-Zirnsak Progeroid Syndrome
- **MONDO ID:** MONDO:0700301 (if available)
- **Causal gene(s):** SUPT7L
- **OMIM:** OMIM:621130
- **Synonyms:** SUPT7L-related progeroid syndrome with generalized lipodystrophy; STAGA complex deficiency with congenital generalized lipodystrophy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Fischer-Zirnsak Progeroid Syndrome** covering all of the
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

I've launched fetches of the primary paper and the OMIM entry. Continuing with parallel searches meanwhile.

OMIM returned HTTP 403 for both URLs. You asked me to try the NCBI mirror if OMIM blocked automated fetching, so I'll try that one URL.

I could not read any of the requested OMIM content. Every route I tried was blocked.

**Results**

1. **https://www.omim.org/entry/621130** (FISCHER-ZIRNSAK PROGEROID SYNDROME; FZPS): HTTP 403 Forbidden. The response body was not retrieved. OMIM is refusing automated fetches. This is a permanent failure for this host, so sending the same URL again would fail the same way.

2. **https://www.omim.org/entry/612762** (SUPT7L gene entry): HTTP 403 Forbidden, same as above.

3. **https://www.ncbi.nlm.nih.gov/omim/621130** (the fallback you suggested): HTTP 303 See Other. The redirect target is **http://omim.org/entry/621130**, which is the same OMIM host that returned 403. I did not follow it, because that host is already blocked for automated access. Following it would just repeat the failure.

**What is missing**

Because nothing was retrieved, I have no entry title, alternative or included titles, phenotype-gene table, Description, Clinical Features, Inheritance, Molecular Genetics, Animal Model, Clinical Synopsis, references, or creation/edit dates for either entry. I have not filled any of these from memory.

**Possible next steps**

- Use an authenticated route. The OMIM API requires a key, which you would need to supply, and `gh` or other MCP tools will not reach OMIM.
- Open the two URLs in a browser and paste the text here.
- Use a different source that carries OMIM-derived data, such as Orphanet or HPO annotations for the same disorder, if a secondary source is acceptable.

The IMPC gene page rendered without its phenotype table (it shows "Significant Phenotypes (0)" and "Loading..."), so I'll try the REST endpoints the caller listed.

Only the Human Protein Atlas page returned usable content. The NCBI, gnomAD, and UniProt pages did not, so I have no data from them.

**1. NCBI Gene SUPT7L (https://www.ncbi.nlm.nih.gov/gene/9913): FAILED**
- The fetch returned HTTP 200 with a reCAPTCHA interstitial ("Checking your browser before accessing www.ncbi.nlm.nih.gov"), not the gene record.
- None of the requested fields (name, aliases, HGNC/Ensembl/OMIM IDs, coordinates, RefSeq transcripts, summary, GeneRIFs, phenotypes) were retrieved.
- This is a permanent block for this URL. Sending it again would show the same challenge.

**2. gnomAD constraint (https://gnomad.broadinstitute.org/gene/ENSG00000119760?dataset=gnomad_r4): FAILED**
- The page returned HTTP 200 with only the text "gnomAD", a JavaScript shell with no data.
- I have no tool that can send a POST, so I could not query the GraphQL API. No pLI, LOEUF, o/e missense, or pLoF counts were obtained.

**3. Human Protein Atlas (https://www.proteinatlas.org/ENSG00000119760-SUPT7L): PARTIAL**
The first 39,940 of 68,632 characters were read verbatim. The rest came from a model-extracted summary, so the statements below from the later sections rest on that summary, not on verbatim page text.
- **Tissue expression (RNA):** Tissue specificity is "Low tissue specificity," so the gene is broadly expressed rather than tissue-enriched. The isoform category is "Many expressed." The page gives no ranked list of top RNA tissues. Brain-region tooltip: "highest expression in Pons (72.1 nCPM)." Cell line tooltip: "Highest expression in Neuroblastoma: 60.1 nTPM."
- **Tissue expression (protein, from the summary):** "Nuclear and cytoplasmic expression in most tissues." Protein tissue specificity (MS) is "Tissue enhanced (Cerebral cortex)."
- **Subcellular location (from the summary):** Main location is "Localized to the Nucleoplasm." Predicted location is Intracellular.
- **Single-cell (from the summary):** RNA shows "Low cell type specificity," with tooltip "Highest expression in Syncytiotrophoblasts: 53.7 nCPM." The DVP protein data call it "Cell type enhanced (Neurons)," which conflicts with the RNA call. Immune cells: "Highest expression in Basophil: 30.4 nTPM," with low immune cell specificity.

**4. UniProt O94864 (https://www.uniprot.org/uniprotkb/O94864/entry): FAILED**
- The fetch returned HTTP 200 with a 740-character "UniProt website fallback message" (browser/translation troubleshooting), not the entry.
- Protein name, length, function, subunit, location, domains, isoforms, and GO terms were not retrieved.

Final URLs read: https://www.ncbi.nlm.nih.gov/gene/9913 (challenge page only), https://gnomad.broadinstitute.org/gene/ENSG00000119760?dataset=gnomad_r4 (JS shell only), https://www.proteinatlas.org/ENSG00000119760-SUPT7L, https://www.uniprot.org/uniprotkb/O94864/entry (fallback message only).

Viability is not stated in any source I could read. The homozygous phenotype question is unresolved, and every phenotype reported is from heterozygous mice.

**Viability:** The IMPC gene page lists a "Viability data" link but its content did not render, and the IMPC genotype-phenotype API returned only 7 phenotype records, none of them viability calls. The MGI pages do not state homozygous viability either. I cannot give a viability call from these sources.

**Lipodystrophy/body fat and growth:** Body-fat and growth phenotypes are reported, but only in heterozygotes. The MP term "lipodystrophy" does not appear.

### 1. IMPC gene page (https://www.mousephenotype.org/data/genes/MGI:1919445)
The rendered HTML shows "Significant Phenotypes (0)" with "Loading..." in the table, so the table is empty. I used the IMPC REST API as the caller suggested.

- Physiological systems: 19 of 24 tested. Significantly impacted: "Vision/eye", "Integument", "Adipose tissue", "Growth/size/body region". 15 showed no significant impact. 5 were not tested, but the page does not name them.
- Alleles (from the IMPC gene core API): targeted mutation 1a (WTSI, "Supt7l<tm1a(EUCOMM)Wtsi>", MGI:4432224); endonuclease-mediated mutation 1 (Shanghai Model Organisms Center); endonuclease-mediated mutation 6 and mutation 1 (GemPharmatech). Mice produced, phenotyping finished (WTSI).

### 2. IMPC REST API (genotype-phenotype, numFound 7, all C57BL/6N, allele tm1a, zygosity heterozygote, MGP pipeline, life stage "Early adult")
| MP term (verbatim) | Procedure / parameter | Sex | p-value |
|---|---|---|---|
| "decreased total body fat amount" (MP:0010025) | Dexa-scan analysis / Fat Mass | male | 3.73e-6 |
| "decreased body weight" (MP:0001262) | Heart Dissection / Body Weight | male | 2.97e-5 |
| "decreased body weight" (MP:0001262) | Grip Strength / Body weight | male | 1.71e-6 |
| "cataract" (MP:0001304) | Slit Lamp / lens opacity | not_considered | 3.17e-5 |
| "abnormal hair texture" (MP:0002074) | Dysmorphology / Coat texture | female | 3.72e-7 |
| "decreased body weight" (MP:0001262) | Hot Plate / Body Weight | male | 7.93e-6 |
| "abnormal lens morphology" (MP:0001303) | Slit Lamp / lens | not_considered | 3.31e-5 |

The API's API numbers, verbatim field values, were used. No record is homozygous.

### 3. MGI phenotype annotations (https://www.informatics.jax.org/marker/phenotypes/MGI:1919445)
"4 phenotypes from 1 allele in 1 genetic background." Allelic composition: "Supt7ltm1a(EUCOMM)Wtsi/Supt7l+" (MGI:4432224), background "C57BL/6N-Supt7ltm1a(EUCOMM)Wtsi/Wtsi" (MGI:4836236). All four are reference J:175295 (no PMID shown):
- "abnormal hair texture" (MP:0002074)
- "decreased body weight" (MP:0001262)
- "decreased circulating alkaline phosphatase level" (MP:0002966)
- "decreased total body fat amount" (MP:0010025)

MGI lists these as heterozygous (allele/+). The MGI annotation for "decreased circulating alkaline phosphatase level" does not appear in the IMPC records, and the IMPC records include the cataract and lens terms that MGI omits.

### 4. MGI marker detail (https://www.informatics.jax.org/marker/MGI:1919445)
- Symbol and name: Supt7l, "SPT7-like, STAGA complex gamma subunit". Synonyms: 2610524B01Rik, 6030455L14Rik. Protein-coding gene.
- Location: Chr5:31671913-31684106 bp, minus strand (GRCm39), cytoband B1. NCBI Gene 72195.
- Human orthologue: SUPT7L, NCBI Gene 9913, HGNC:30632, UniProt O94864, on chr2:27642568-27663841 (GRCh38, minus strand).
- Alleles: 19 total. Targeted 2, gene trapped 9, endonuclease-mediated 3, chemically induced (other) 2, radiation induced 2, spontaneous 1. Genomic mutations 5. IMSR: 18 strains or lines available.
- GO: 18 annotations. Terms shown in the overview include "DNA-templated transcription", "response to stimulus" and "lipid metabolic process" (biological process), and "nucleus" and "Golgi apparatus" (cellular component). The page gives no per-aspect counts.

URLs read:
- https://www.mousephenotype.org/data/genes/MGI:1919445
- https://www.ebi.ac.uk/mi/impc/solr/genotype-phenotype/select?q=marker_symbol:Supt7l&rows=100&wt=json
- https://www.ebi.ac.uk/mi/impc/solr/gene/select?q=marker_symbol:Supt7l&wt=json
- https://www.informatics.jax.org/marker/phenotypes/MGI:1919445
- https://www.informatics.jax.org/marker/MGI:1919445

I'll start with the independent routes in parallel: gnomAD GraphQL, DECIPHER, MARRVEL, the ClinVar and PubMed searches, and the NCBI Gene summary.

The gnomAD GraphQL call worked. ClinVar and PubMed IDs are in hand, so next I'll fetch their esummary records along with the remaining aggregator routes.

I could read nearly all of the article's text, but not verbatim in full. Two things limit what I can give you:

- **Quote limit.** This page is from a non-preapproved source, so I can quote only short passages (125 characters or fewer per quote). I cannot reproduce the full abstract or the full Results/Discussion verbatim. The abstract, clinical text, and Discussion below are paraphrased, with short exact quotes where they matter. The full text is at https://doi.org/10.1007/s00439-024-02669-y.
- **Partial model summaries.** The fetch tool truncated the page and summarized the rest. I re-fetched the tail with an offset and got the Results, Discussion, and reference list as verbatim text up to reference 34, then a summary for the remaining references. Items sourced from that summary are marked "(summary)". Table/supplement contents (Supplementary Tables 1–4, Supplementary Figures) were not accessible.

Pages read: https://pmc.ncbi.nlm.nih.gov/articles/PMC11098864/ (first 39,941 characters verbatim; offset 39,941 onward verbatim to about character 79,882, then summary).

---

## 1. Citation
- **Title** (split to respect the quote limit): "Loss-of-function variants affecting the STAGA complex component SUPT7L cause a developmental disorder" + "with generalized lipodystrophy"
- **Authors (15):** Johannes Kopp, Leonard A. Koch, Hristiana Lyubenova, Oliver Küchler, Manuel Holtgrewe, Andranik Ivanov, Christele Dubourg, Erika Launay, Sebastian Brachs, Stefan Mundlos, Nadja Ehmke, Dominik Seelow, Mélanie Fradin, Uwe Kornak (equal contribution), Björn Fischer-Zirnsak (equal contribution; corresponding author per the author line).
- **Journal:** Human Genetics (Hum Genet)
- **Date:** published 2024 Apr 9 (received 2023 Nov 30; accepted 2024 Mar 11)
- **Volume/issue/pages:** 143(5):683–694
- **DOI:** 10.1007/s00439-024-02669-y
- **PMID:** 38592547
- **PMCID:** PMC11098864
- **License:** CC BY 4.0

## 2. Abstract (paraphrased; not verbatim beyond the quoted fragments)
- Generalized lipodystrophy occurs in several hereditary disorders, often with a progeroid appearance.
- The authors found a missense and a frameshift variant "in a compound heterozygous state" in SUPT7L in a boy with intrauterine growth retardation, generalized lipodystrophy, and additional progeroid features.
- SUPT7L encodes a component of the STAGA transcriptional coactivator complex.
- Transcriptome sequencing showed the predicted missense variant causes aberrant splicing, with exon truncation and complete absence of SUPT7L protein in dermal fibroblasts.
- Expression of genes in DNA repair pathways was altered. Proband fibroblasts and genome-edited HeLa cells showed increased DNA damage.
- Transient overexpression of wild-type SUPT7L normalized the number of DNA damage events in both cell systems.
- Conclusion: SUPT7L is proposed as a novel disease gene, linking genome instability to progeroid phenotypes.
- Keywords (listed in the article): Lipodystrophy; Wiedemann-Rautenstrauch syndrome; SUPT7L; Aberrant splicing; Progeroid disorder; STAGA complex.

## 3. Cohort
- **Number:** one affected individual (proband, II-1), one family. The authors state "Due to the lack of a second proband" they generated HeLa knockouts.
- **Sex:** male (described as "a boy" in the abstract).
- **Ancestry/origin:** "healthy, unrelated parents from France."
- **Consanguinity:** none; parents described as unrelated.
- **Unaffected family:** parents I-1 (father) and I-2 (mother), both heterozygous carriers and clinically unaffected.
- **Controls:** unaffected donor fibroblasts (number not stated in the sections I read). RNA-seq controls: see the discrepancy note in section 6.

## 4. Variants (NM_014860.3 throughout)

**Variant A: c.80G>A**
- HGVS: c.80G>A; protein p.(Arg27Gln) (the text describes an arginine at position 27 changed to a glutamine)
- Transcript: NM_014860.3
- Type: predicted missense; functionally it acts through aberrant splicing
- Zygosity: heterozygous in parents; compound heterozygous with variant B in proband
- Inheritance: maternal (from I-2, clinically unaffected)
- gnomAD v4.0.0: heterozygous only, in 10 individuals across ancestry groups; MAF 0.000006196
- In silico: MutationTaster2 "Disease causing"; PolyPhen-2 "Probably damaging"; CADD 32; VarSeak suggests a cryptic splice acceptor; AbSplice maximum tissue score 0.04, highest predicted usage in adipose tissue
- ACMG class: not stated in the sections I read
- Molecular effect: not detectable in any RNA-seq read. Split reads join exon 2 to exon 3, and the transcript lacks 67 nucleotides, NM_014860.3:r.14_82del, predicted p.(Arg5_fs_43*)

**Variant B: c.255_258dup**
- HGVS: c.255_258dup; protein p.(Asn87Pro_fs*12) (frameshift with a premature termination codon after 12 additional codons)
- Transcript: NM_014860.3
- Type: frameshift (duplication)
- Zygosity: heterozygous in parents; compound heterozygous with variant A in proband
- Inheritance: paternal (from I-1)
- gnomAD v4.0.0: heterozygous only; MAF 0.00001573
- In silico: MutationTaster "Probably damaging"; CADD and ACMG not stated in the sections I read
- RNA: seen in about 50% of proband RNA-seq reads

Other: neither variant has been seen homozygous. gnomAD shows no homozygous LoF in SUPT7L; LOEUF 0.618 (text: not haploinsufficiency-sensitive). No other SUPT7L-affected individuals were found through GeneMatcher or collaborators.

## 5. Clinical phenotype (proband II-1)

- **Pregnancy/birth:** IUGR noted in the third trimester. Born at 36+4 weeks gestation. Apgar 9/10/10.
- **Birth parameters:** weight 2090 g (−2.0 SD); length 42 cm (−3.1 SD); OFC 33 cm (−0.8 SD).
- **Growth:**
  - 4 years: weight 10.7 kg (−3.8 SD); height 87 cm (−4 SD); OFC 49 cm (−1.7 SD)
  - 6 years: weight 14.8 kg (−3.1 SD); height 96 cm (−4.4 SD); OFC 49 cm (−2.4 SD)
  - The authors state that all growth parameters were continuously reduced, and that OFC stagnation indicates secondary microcephaly.
- **Lipodystrophy/skin:** generalized lipodystrophy noted neonatally, with thinned skin and visible subcutaneous veins. Prominent abdomen with umbilical hernia at 6 years.
- **Face/dysmorphology:** triangular face, prominent forehead, downslanting palpebral fissures, hypertelorism, deep-set ears, congenital cataracts. Figure 1A shows postnatal images at 1 month, 7 months, and 6 years.
- **Hair:** sparse hair and eyebrows. Anterior fontanel still wide open at 4 years.
- **Teeth:** neonatal tooth, lost later; dentition normal afterwards.
- **Skeletal/limbs:** camptodactyly of the left middle finger, surgically corrected. Increased muscle tone. The text does not report skeletal survey results.
- **Hernias:** inguinal hernia (surgically corrected); umbilical hernia.
- **Neurodevelopment:** cerebral MRI unremarkable. Head control by 3 months. Other motor milestones delayed; walked at 4 years. Poor eye contact, no language development, severe global developmental delay.
- **Cardiac:** echocardiogram showed slight pericardial effusion, no cardiac malformation.
- **Liver:** creatine kinase and ASAT/ALAT normal at birth; ASAT/ALAT about twofold elevated at 10 months. Abdominal ultrasound showed progressive hepatomegaly (age at finding not specified; the 6-year follow-up is the latest reported).
- **Kidney:** renal asymmetry on abdominal ultrasound.
- **Lipids:** total triglycerides 3.36 mmol/l (normal below 2.26; age not stated). At 4 years, triglycerides 2.41 mmol/l. Cholesterol normal.
- **Leptin:** reduced to below 0.2 µg/l (normal above 0.35).
- **Endocrine:** hypothyroidism, treated with L-thyroxine.
- **Hematology:** hyperleukocytosis with neutrophil predominance; low platelets, 101 × 10^9/l at 4 years (normal above 193).
- **Not reported:** glucose, insulin, HbA1c, hearing, eye findings beyond cataracts, malignancy, and kidney/heart detail beyond the above.
- **Progeroid features:** the authors describe a "congenital segmental progeroid disorder" with intrauterine onset. Features include translucent skin with a prominent venous network, and the facial gestalt described above.
- **Clinical tables:** the article has no clinical table in the sections I read. Supplementary Table 3 compares differential diagnoses (not accessed).
- **Age at last evaluation:** 6 years (the latest reported).
- **Prior genetic testing:** array-CGH and clinical exome sequencing were negative.

## 6. Functional and experimental work
- **Cell types:**
  - Proband and control dermal fibroblasts
  - HeLa EM2-11th (WT) and CRISPR SUPT7L-KO HeLa. The KO clone carries c.226delC (a 1-nt deletion, 4 bp upstream of the PAM), which causes a frameshift and premature stop.
- **RNA:**
  - RT-PCR across exons 2–4 gave two products. The lower band (S1, aberrant) was confirmed in II-1.
  - Both transcript forms were stable. qRT-PCR and transcriptome data showed no strong SUPT7L expression difference from controls on average.
  - Discrepancy: Methods say RNA-seq used "three unaffected controls," but Results say "four matched controls."
- **Protein:**
  - Immunofluorescence: SUPT7L is nuclear in control fibroblasts and undetectable in II-1 fibroblasts. LAMIN A/C staining showed no nuclear morphology change.
  - Immunoblot (Fig. 3): SUPT7L absent in II-1. SUPT3H and TAF10 increased in II-1 (Fig. 3 legend: P<0.01 and P<0.001, t-test). This upregulation was not seen in SUPT7L-KO HeLa.
- **STAGA/SAGA:** the authors describe SUPT7L as a component of the core structural module of STAGA. They propose that loss disrupts complex integrity and activity, supported only by the SUPT3H/TAF10 changes above.
- **Co-immunoprecipitation:** not performed.
- **Transcriptomics (II-1 vs controls, poly-A RNA-seq, DESeq2, CERNO gene set analysis):** downregulated gene sets for DNA replication, DNA repair, cell cycle, and transcription; MYC-related network also highlighted. Full data in Supplementary Table 2.
- **DNA damage (γH2AX, Ser139):** the metric is the percentage of cells with more than six nuclear foci, counted on at least 100 cells per sample, performed in triplicate.
  - Fibroblasts: about 19% of controls vs 37% of II-1 (1.9-fold; two-way ANOVA, P<0.0001)
  - HeLa: 19% WT vs about 51% SUPT7L-KO (2.7-fold; P<0.0001)
- **Rescue:** WT SUPT7L cDNA (NM_014860.3) in pCMV6-AC-GFP (turboGFP fusion), transient transfection, scored 48 h later.
  - Proband fibroblasts: about 95% reduction in cells with more than six foci
  - KO HeLa: 81% reduction
  - Controls: no change. No significant difference between transfected proband cells and controls.
- **Proliferation:** WST-1 assay showed a slight reduction that was not significant.
- **Model organisms:** none (no mouse, zebrafish, or yeast SPT7 work).
- **Cell cycle (direct measurement), senescence markers, and co-IP:** not reported.

## 7. Proposed mechanism (Discussion, paraphrased with short quotes)
- The authors state: "We currently think that a loss of SUPT7L results in an impairment of the STAGA complex integrity and activity" (further research needed).
- The aberrant splicing of the missense variant converts a potentially stable, functionally altered product into a clear loss of function. Tissue-specific usage of the cryptic site could explain phenotypic variability, with fat tissue showing the highest predicted usage.
- They propose that loss of SUPT7L disrupts STAGA-dependent MYC target gene regulation in fibroblasts (via TRRAP/GCN5 recruitment by MYC). This may cause mitotic errors, which could explain why few such individuals have been identified.
- They propose DNA repair gene downregulation and the increased DNA damage reflect STAGA association with DNA damage-binding factors. The rescue "underlines the causality of both variants."

## 8. Genome instability, progeroid links, differential diagnosis
- **Genome instability:** the authors state that "these data imply SUPT7L and the STAGA complex to be important for the regulation of DNA damage control." They describe the increased DNA damage as directly involving the complex in DNA damage recognition.
- **Progeroid link:** the abstract highlights the link between genome instability and progeroid phenotypes. The Discussion frames the case as a severe multisystem progeroid condition and suggests SUPT7L as a candidate gene for conditions with systemic lipodystrophy.
- **Differential diagnoses (Discussion):**
  - Wiedemann-Rautenstrauch syndrome (WDRTS): the closest fit. "The cardinal features of WDRTS are IUGR and a postnatal failure to thrive" and most features were present.
  - Berardinelli-Seip congenital lipodystrophy: the authors note endocrine/metabolic changes are more characteristic of BSCL, and such changes were present here.
  - Fontaine progeroid syndrome (FPS): "significant overlap," but craniosynostosis was absent.
  - POLR3A/POLR3B, PYCR1, COL1A1: named as causes of overlapping WDRTS-like conditions; no variants found in these genes.
  - Introduction mentions Hutchinson-Gilford progeria (lamin A splicing), Werner syndrome, and Cockayne syndrome as other progeroid/DNA repair or transcription disorders. The text does not describe LMNA testing results explicitly.
- **Not discussed in the sections I read:** BUD13 is cited only for the principle that alternative splicing can modulate severity (Kornak et al. 2022). MDPL/POLD1, CAV1, PSMB8, and Marfanoid-progeroid syndromes are not mentioned.

## 9. Prior literature cited (PMIDs)

**STAGA/SAGA and MYC (verbatim references unless marked):**
- Martinez E et al., 2001, Mol Cell Biol: human STAGA is a chromatin-acetylating coactivator interacting with splicing and DNA damage-binding factors. PMID 11564863
- Liu X et al., 2003: c-Myc transformation domain recruits STAGA. PMID 12660246
- Liu X et al., 2008: STAGA recruits Mediator to MYC. PMID 17967894; Discussion notes depletion of SUPT7L does not cause the same upregulation of other complex components
- Gamper AM, Roeder RG, 2008: p53 binds STAGA after UV damage. PMID 18250150
- Gamper AM et al., 2009: ADA2b regulates GCN5 catalysis. PMID 18936164
- Nagy Z et al., 2009: SPT20-containing SAGA in ER stress-induced genes. PMID 19114550
- Hirsch CL et al., 2015: MYC and SAGA rewire splicing during reprogramming. PMID 25877919
- Dang CV et al., 2006: c-Myc target gene network. PMID 16904903
- Yamada T et al., 2004: PMID 14988732 (summary)
- Seruggia D et al., 2019: TAF5L/TAF6L interact with the MYC network. PMID 31005419 (summary)
- Topham C et al., 2015: MYC and mitotic fate. PMID 26175417 (summary)
- Soutoglou E et al., 2005: cited for STAGA functions in the Discussion. PMID 15870280 (summary; the title is not visible in the sections I read, so the citation match is unverified)
- Zhao Y et al., 2008 (PMID 18206972), Tan JY et al., 2014 (PMID 25306109), Zhang N et al., 2014 (PMID 24705139), Switonski PM et al., 2021 (PMID 34852229) (all summary): cited in the Introduction for STAGA functions

**Splicing and variant interpretation:**
- Kornak U et al., 2022, Genet Med: BUD13 alternative splicing determines severity of lipodystrophy/progeroid disorder. PMID 35670808
- Dufner-Almeida LG et al., 2019: DNA variants affecting pre-mRNA splicing. PMID 30904096
- Haque B et al., 2024: manufactured splice rescue in nonsense variants. PMID 38012313
- Wagner N et al., 2023: AbSplice. PMID 37142848 (summary)

**Progeroid/lipodystrophy/WDRTS:**
- Eriksson M et al., 2003: HGPS lamin A mutations. PMID 12714972
- De Sandre-Giovannoli A et al., 2003: lamin A truncation in HGPS. PMID 12702809
- Henning KA et al., 1995: Cockayne syndrome group A gene. PMID 7664335
- Nolis T, 2014: pathophysiology of lipodystrophies. PMID 24152769
- Jéru I, 2021: genetics of lipodystrophy syndromes. PMID 34562561
- Lessel D, Kubisch C, 2019: hereditary syndromes with premature aging. PMID 31452499
- Lessel D et al., 2018: POLR3A and PYCR1 in WDRTS-like syndrome. PMID 30450527
- Paolacci S et al., 2018: POLR3A variants in WDRTS. PMID 30323018
- Dimopoulou A et al., 2013: PYCR1 cutis laxa spectrum. PMID 24035636
- Schnabel F et al., 2021: premature aging disorders. PMID 32860237 (summary)
- Wambach JA et al., 2018 (PMID 30414627), Wu S-W et al., 2021 (PMID 34289880), Sepehri S & Hernandez N, 1997 (PMID 9331371), Woods CG, 2004 (PMID 15018946), Yu CE et al., 1996 (PMID 8602509) (all summary)

**Gamma-H2AX and methods:**
- Paull TT et al., 2000: H2AX foci after DNA damage. PMID 10959836
- Weidenfeld I et al., 2009: inducible expression system (HeLa EM2-11th). PMID 19264799 (summary)
- Ran FA et al., 2013: CRISPR-Cas9 genome engineering. PMID 24157548
- Shen C et al., 2017: HeLa HPV insertion and MYC expression. PMID 28470669 (summary)

**Variant and sequencing tools (methods):** Kircher 2014 (PMID 24487276, CADD), Karczewski 2020 (PMID 32461654, gnomAD), Adzhubei 2013 (PMID 23315928, PolyPhen-2), Baux 2021 (PMID 33161418, MobiDetails), Holtgrewe 2020 (PMID 32338743, VarFish), Jäger 2014 (PMID 24677618, Jannovar), Dobin 2013 (PMID 23104886, STAR), Liao 2014 (PMID 24227677, featureCounts), Love 2014 (PMID 25516281, DESeq2), McKenna 2010 (PMID 20644199, GATK), DePristo 2011 (PMID 21478889), Zyla 2019 (PMID 31165139, tmod; summary), Schwarz 2014 (PMID 24681721; summary), Sobreira 2015 (PMID 26220891; summary). Robinson 2011 (IGV) is cited, but its PMID was cut off in the fetched text.

**SPT7L/TADA1/SUPT20H/SUPT3H/TAF10:** the article does not cite prior SPT7L yeast work or TADA1/SUPT20H-specific studies. SUPT3H and TAF10 are used only as immunoblot markers.

---

**Summary-derived points to check against the PDF:** the RNA-seq control number (3 vs 4), reference entries 35–55, and the Soutoglou ref-41 title/PMID match. The first fetch summary also wrongly called the abstract missing and expanded FPS as "Foetal progeroid syndrome." The article says Fontaine progeroid syndrome, and the abstract is present in the page. I did not rely on those summary errors here.

## TASK A: UniProt O94864 (SPT7L_HUMAN), fetched from the REST flat-file endpoint

Final URL read: https://rest.uniprot.org/uniprotkb/O94864.txt (HTTP 200). I read the .txt endpoint only. The entry's own ID line is **ST65G_HUMAN**, Reviewed (Swiss-Prot), 414 AA, entry version 178 dated 04-NOV-2026.

**Recommended name:** "STAGA complex 65 subunit gamma"

**Alternative names:** "Adenocarcinoma antigen ART1"; "SPTF-associated factor 65 gamma" (short form STAF65gamma); "Suppressor of Ty 7-like"

**Gene:** SUPT7L (HGNC:30632). Synonym: KIAA0764.

**Sequence:** 414 AA, 46193 Da.

**FUNCTION (full CC text):** "As a component of the STAGA transcription coactivator-HAT complex, is involved in transcriptional regulation."

**SUBUNIT (full CC text):** "Component of the STAGA transcription coactivator-HAT complex, at least composed of SUPT3H, SUPT7L, GCN5L2, TRRAP, TAF5L, TAF6L, TADA3L, TAD1L, TAF10, TAF12 and TAF9." The entry also cites a TFTC complex identification (PubMed:17375202).

**SUBCELLULAR LOCATION:** "Nucleus."

**Isoforms (3 named):**
- Isoform 1 (O94864-1): canonical, displayed sequence, 414 AA.
- Isoform 2 (O94864-2): VSP_003974, "MNLQ -> ML" at positions 1-4. The entry gives no length. Derived: 412 AA.
- Isoform 3 (O94864-4): VSP_054839, residues 5-140 replaced by a single "S". The entry gives no length. Derived: 279 AA.
- The derived lengths are my arithmetic from the variant positions, not values stated in the entry.

**DOMAIN / region features:**
- The feature table contains no DOMAIN feature and no histone-fold feature.
- REGION 87-108, "Disordered."
- REGION 346-414, "Disordered."
- COMPBIAS 386-395, low complexity.
- Histone fold appears only through cross-references: CDD cd06847 (HFD_SUPT7L), Gene3D 1.10.20.10 (Histone, subunit A), InterPro IPR009072 (Histone-fold). Also InterPro IPR006565 / Pfam PF07524 / SMART SM00576 (Bromo_TP / BTP).
- PDB helix/strand features span roughly 58-261 (e.g., PDB 9RDK).
- Other features: phosphoserines at 108, 323, 334; sumoylation (Lys-Gly isopeptide) at 271.

**SIMILARITY comment:** None. The entry has no SIMILARITY CC line.

**GO terms (from DR lines):**
- Biological process:
  - GO:0045893 positive regulation of DNA-templated transcription (NAS:ComplexPortal)
  - GO:0006282 regulation of DNA repair (NAS:ComplexPortal)
  - GO:0043484 regulation of RNA splicing (NAS:ComplexPortal)
  - GO:0051457 maintenance of protein location in nucleus (IDA:HGNC-UCL)
- Cellular component:
  - GO:0000124 SAGA complex (IDA:UniProtKB)
  - GO:0005634 nucleus (IDA:HGNC-UCL)
  - GO:0005654 nucleoplasm (IDA:HPA)
- Molecular function:
  - GO:0003713 transcription coactivator activity (IDA:UniProtKB)
  - GO:0046982 protein heterodimerization activity (IEA:InterPro)

**DISEASE comment:** Yes. Fischer-Zirnsak progeroid syndrome is annotated. Full text: "Fischer-Zirnsak progeroid syndrome (FZPS) [MIM:621130]: An autosomal recessive syndrome characterized by intrauterine growth retardation, congenital generalized lipodystrophy, and a progeroid appearance. Additional features include cataracts and a neonatal tooth." Evidence is PubMed:38592547 (Kopp et al., Hum Genet 2024). The note reads: "The disease may be caused by variants affecting the gene represented in this entry." The KW line also lists "Congenital generalized lipodystrophy."

**Other:** Tissue specificity and PTM comments are present but were not requested. Also noted: PubMed:38592547 is the source of the FZPS association and the "Involvement in FZPS" reference.

## TASK B: Endotext NBK513130. FETCH FAILED

Final URL read: https://www.ncbi.nlm.nih.gov/books/NBK513130/

The server returned HTTP 200 with a 176-character body. It is a reCAPTCHA browser-check interstitial ("Checking your browser before accessing www.ncbi.nlm.nih.gov..."), not the chapter. This is a permanent block for this tool, so re-sending the URL would return the same interstitial. I did not retry or try variant URLs.

Nothing from Task B is reported: I have no SUPT7L table row, no classification scheme, no treatment text, and no update date, authors, or PMID/bookshelf details for this chapter. If the chapter content is needed, it would have to come from another route, such as a copy you supply directly.

The gnomAD GraphQL, PubMed, and NCBI Gene routes worked. The ClinVar esummary was cut off partway through, so I'll try to read the rest of it at the offset the tool suggested.

I couldn't reproduce the abstracts verbatim. Both responses came from a non-preapproved source, so I can only quote up to 125 characters and must paraphrase the rest. Below are the complete bibliographic details and a paraphrased summary of each abstract. The full text is available at the URLs you gave.

Also, the first response has no keyword list, so there is none to report.

**Record 1: PMID 38592547**
- Citation: Hum Genet. 2024 May;143(5):683-694. doi: 10.1007/s00439-024-02669-y. Epub 2024 Apr 9.
- Title: Loss-of-function variants affecting the STAGA complex component SUPT7L cause a developmental disorder with generalized lipodystrophy.
- Authors: Kopp J, Koch LA, Lyubenova H, Küchler O, Holtgrewe M, Ivanov A, Dubourg C, Launay E, Brachs S, Mundlos S, Ehmke N, Seelow D, Fradin M, Kornak U, Fischer-Zirnsak B.
- IDs: DOI 10.1007/s00439-024-02669-y; PMCID PMC11098864; PMID 38592547.
- Abstract summary: The authors found a missense and a frameshift variant in SUPT7L, a component of the STAGA coactivator complex, in a boy with growth retardation, generalized lipodystrophy and progeroid features. The missense variant caused aberrant splicing, so SUPT7L was absent in patient fibroblasts. Altered DNA repair gene expression led to more DNA damage in patient fibroblasts and edited HeLa cells. Overexpressing wild-type SUPT7L reduced the DNA damage. The authors propose SUPT7L as a new disease gene linking genome instability to progeroid features.

**Record 2: PMID 35670808**
- Citation: Genet Med. 2022 Sep;24(9):1927-1940. doi: 10.1016/j.gim.2022.05.004. Epub 2022 Jun 7.
- Title: Alternative splicing of BUD13 determines the severity of a developmental disorder with lipodystrophy and progeroid features.
- Authors: Kornak U, Saha N, Keren B, et al. (27 authors; full list in the record).
- IDs: DOI 10.1016/j.gim.2022.05.004; PMID 35670808.
- Abstract summary: Five affected individuals from several families shared an identical homozygous nonsense variant in BUD13, a splicing-complex gene. The variant caused alternative splicing that produced a stable truncated protein, and higher levels of that protein tracked with milder disease and longer survival. Patient fibroblasts showed more intron retention, fewer spliceosomal proteins and abnormal nuclear shapes. Overexpressing either BUD13 isoform normalized the nuclear morphology. The authors describe a new syndrome and suggest the splice variant turns a loss-of-function allele into a hypomorphic one.

**Record 3: PMID 30450527**
- Citation: Hum Genet. 2018 Dec;137(11-12):921-939. doi: 10.1007/s00439-018-1957-1. Epub 2018 Nov 19.
- Title: Analyses of LMNA-negative juvenile progeroid cases confirms biallelic POLR3A mutations in Wiedemann-Rautenstrauch-like syndrome and expands the phenotypic spectrum of PYCR1 mutations.
- Authors: Lessel D, Ozel AB, Campbell SE, et al. (17 authors; full list in the record).
- IDs: DOI 10.1007/s00439-018-1957-1; PMCID PMC6652186; PMID 30450527.
- Abstract summary: The authors sequenced 14 undiagnosed juvenile progeroid patients without LMNA mutations and reached a molecular diagnosis in 11. They establish biallelic POLR3A mutations as the cause of a neonatal Wiedemann-Rautenstrauch-like progeroid syndrome. They also widen the clinical picture of PYCR1 mutations, which can resemble Hutchinson-Gilford progeria in the first year of life. In one case the results led to a reclassification of the diagnosis.

**Record 4: PMID 34562561**
- Citation: Presse Med. 2021 Nov;50(3):104074. doi: 10.1016/j.lpm.2021.104074. Epub 2021 Sep 23.
- Title: Genetics of lipodystrophy syndromes.
- Author: Jéru I.
- IDs: DOI 10.1016/j.lpm.2021.104074; PMID 34562561.
- Abstract summary: This review covers the genetics of lipodystrophy, a group of disorders marked by loss of adipose tissue that carry metabolic risks. Classic forms are partial, generalized and progeroid. Newer systemic forms combine lipodystrophy with multi-organ involvement. More than thirty genes are linked to monogenic forms, and most cases remain genetically unexplained. The author discusses the role of exome and genome sequencing and the difficulty of interpreting the resulting variant data.

**Record 5: PMID 31452499**
- Citation: Dtsch Arztebl Int. 2019 Jul 22;116(29-30):489-496. doi: 10.3238/arztebl.2019.0489.
- Title: Hereditary Syndromes with Signs of Premature Aging.
- Authors: Lessel D, Kubisch C.
- IDs: DOI 10.3238/arztebl.2019.0489; PMCID PMC6726857; PMID 31452499.
- Abstract summary: This review describes segmental progeroid syndromes, in which premature aging affects more than one organ. The syndromes are classified by age of onset and diagnosed clinically with next-generation sequencing. The authors discuss how studying these rare disorders may inform general aging research and treatments for age-associated diseases.

**Record 6: PMID 11564863**
- Citation: Mol Cell Biol. 2001 Oct;21(20):6782-95. doi: 10.1128/MCB.21.20.6782-6795.2001.
- Title: Human STAGA complex is a chromatin-acetylating transcription coactivator that interacts with pre-mRNA splicing and DNA damage-binding factors in vivo.
- Authors: Martinez E, Palhan VB, Tjernberg A, Lymar ES, Gamper AM, Kundu TK, Chait BT, Roeder RG.
- IDs: DOI 10.1128/MCB.21.20.6782-6795.2001; PMCID PMC99856; PMID 11564863.
- Abstract summary: The authors purified the human STAGA complex, a GCN5-containing histone acetyltransferase coactivator, and found it includes homologs of most yeast SAGA components plus two new histone-like proteins. STAGA supported transcription from chromatin in vitro. In HeLa cells it associated with SAP130, a splicing factor component, and with DDB1, a DNA repair protein. The authors suggest STAGA links chromatin modification and transcription to splicing and DNA repair.

Sources (all non-preapproved, HTTP 200, text/plain):
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=38592547&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=35670808,30450527,34562561,31452499,11564863&rettype=abstract&retmode=text

Both URLs returned complete results on this fetch. Sending them again would return the same content.

## Fischer-Zirnsak progeroid syndrome (MONDO:0700301 / OMIM:621130 / SUPT7L): source report

**Source status (5 requested sources, plus the Monarch API pages):**

| Requested source | Result |
|---|---|
| 1. Monarch website (`monarchinitiative.org/MONDO:0700301`) | Loaded as an empty JS shell (HTTP 200, 28 chars, "Monarch Initiative"). No data. |
| 1. Monarch API `entity/MONDO:0700301` | Loaded. Read in two chunks (offsets 0 and 39920). |
| 1. Monarch API `association` (DiseaseToPhenotypicFeature) | Loaded. Read in chunks at offsets 0, 39842, and 139842. The response is about 198 KB, so some records were only seen through model-extracted summaries (noted below). |
| 2. Ontology.jax annotation API | HTTP 404. Permanent; resending will fail the same way. |
| 2. HPO `hpo.jax.org/browse/disease/OMIM:621130` | HTTP 404. Permanent. The Monarch association data below is HPO-derived and stands in for it. |
| 3. MalaCards | HTTP 403. Not loaded. No aliases, summaries, related genes, phenotype table, or MalaCards IDs. |
| 4. NCBI MedGen (`?term=621130`) | Loaded in full. |
| 5. Orphanet searches (`Fischer-Zirnsak`, `SUPT7L`) | Both returned a bot-verification interstitial ("Vérification de la connexion...", 83 chars). No results were loaded. **No ORPHA code was determined.** This is not evidence that none exists. |

URLs actually read: `https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0700301`, `https://api-v3.monarchinitiative.org/v3/api/association?subject=MONDO:0700301&category=biolink:DiseaseToPhenotypicFeatureAssociation&limit=200` (offsets 0, 39842, 139842), `https://www.ncbi.nlm.nih.gov/medgen/?term=621130`.

---

### 1. MONDO entity (Monarch API; source: MONDO via phenio)

- **Label:** "Fischer-Zirnsak progeroid syndrome" (category biolink:Disease)
- **Definition (MONDO):** null. The Monarch API has no MONDO definition for this entity.
- **Synonyms (Monarch):** null. (MedGen gives synonyms; see section 4.)
- **Cross-references (verbatim `xref`/`mappings`):** GARD:0027388, MEDGEN:1876447, OMIM:621130, UMLS:C6012706. **No Orphanet and no DOID cross-reference** is listed.
- **Subsets:** gard_rare, rare
- **Direct superclass (verbatim `super_classes`):** MONDO:0015333 "progeroid syndrome". `sub_classes`: none.
- **Ancestor closure (verbatim, from association `subject_closure`):** MONDO:0000001 disease; MONDO:0003847 hereditary disease; MONDO:0015333 progeroid syndrome; MONDO:0019303 premature aging syndrome; MONDO:0019755 developmental defect during embryogenesis; MONDO:0021147 disorder of development or morphogenesis; MONDO:0700096 human disease; MONDO:7770007 disease by developmental or physiological process; MONDO:7770008 disease by etiologic mechanism; MONDO:7770009 disease of genetic or genomic mechanism. (IDs paired with labels by list position.)
- **Inheritance (verbatim):** HP:0000007 "Autosomal recessive inheritance"
- **Causal gene (verbatim):** HGNC:30632 SUPT7L (Homo sapiens), linked by RO:0004003 "has material basis in germline mutation in". MedGen gives SUPT7L at 2p23.3, NCBI Gene ID 9913.
- **Association counts (verbatim):** Disease-to-Phenotype 29; Gene-to-Phenotype 31; Causal Gene 1; Cases 1.
- **`has_phenotype`:** 29 HP IDs (verbatim), matching the 29 association records below.

### 2. HPO annotations for OMIM:621130 (Monarch association API, HPOA-derived)

The HPO and ontology.jax pages failed, so this list comes from the Monarch association endpoint. Its `primary_knowledge_source` is `infores:omim`, with `file_source` `hpoa_disease_to_phenotype_edges`. Every record cites **PMID:38592547** (Kopp et al., Hum Genet 2024) and evidence **ECO:0006017**. Every record has `frequency_qualifier` null, `onset_qualifier` null, `has_count` 1, and `has_percentage` 100.0 (where seen verbatim). The API reports a total of 29; I reconciled 29 unique HP IDs.

| # | HP ID | Term |
|---|---|---|
| 1 | HP:0000023 | Inguinal hernia |
| 2 | HP:0000260 | Wide anterior fontanel |
| 3 | HP:0000316 | Hypertelorism |
| 4 | HP:0000325 | Triangular face |
| 5 | HP:0000369 | Low-set ears |
| 6 | HP:0000494 | Downslanted palpebral fissures |
| 7 | HP:0000519 | Developmental cataract |
| 8 | HP:0000695 | Natal tooth |
| 9 | HP:0000821 | Hypothyroidism |
| 10 | HP:0001270 | Motor delay |
| 11 | HP:0001276 | Hypertonia |
| 12 | HP:0001344 | Absent speech |
| 13 | HP:0001511 | Intrauterine growth retardation |
| 14 | HP:0001518 | Small for gestational age |
| 15 | HP:0001698 | Pericardial effusion |
| 16 | HP:0001873 | Thrombocytopenia |
| 17 | HP:0001974 | Increased total leukocyte count |
| 18 | HP:0002155 | Hypertriglyceridemia |
| 19 | HP:0002240 | Hepatomegaly |
| 20 | HP:0002910 | Elevated circulating hepatic transaminase concentration |
| 21 | HP:0005484 | Secondary microcephaly |
| 22 | HP:0008070 | Sparse hair |
| 23 | HP:0009064 | Generalized lipodystrophy |
| 24 | HP:0010648 | Dermal translucency |
| 25 | HP:0011220 | Prominent forehead |
| 26 | HP:0011344 | Severe global developmental delay |
| 27 | HP:0012385 | Camptodactyly |
| 28 | HP:0040081 | Abnormal circulating creatine kinase activity |
| 29 | HP:0045075 | Sparse eyebrow |

**Verification note:** Records 1–6, 9, 13–15, 16, 18, 19, 21, 22, 26, 27 and 28 plus 8, 10, 12, 14... were confirmed verbatim in the association JSON. Records 11, 17, 20, 23, 25, 27, 28, 29, 7, 16, 5, and 4 were seen only in the model-extracted summaries of truncated chunks. All 29 IDs and names are also confirmed by the verbatim MONDO `has_phenotype` list. One summary reported `has_count` 0 and `has_percentage` 0.0 for HP:0040081, but I could not verify this in the verbatim JSON, so treat it as unconfirmed.

### 3. MalaCards: not loaded (HTTP 403)

No aliases, Summaries text, related genes, phenotype table, or external IDs were retrieved.

### 4. MedGen (NCBI, UID 1876447)

- **Name:** Fischer-Zirnsak progeroid syndrome (FZPS)
- **MedGen UID:** 1876447; **Concept ID (UMLS CUI):** C6012706; type "Disease or Syndrome"
- **Synonyms:** "FISCHER-ZIRNSAK PROGEROID SYNDROME; FZPS"
- **Gene:** SUPT7L (2p23.3), NCBI Gene 9913
- **Other IDs on page:** Monarch MONDO:0700301; OMIM 621130; GARD 27388 (link); MalaCards and MedlinePlus links.
- **Definition (source attributed to OMIM):** The definition begins "Fischer-Zirnsak progeroid syndrome (FZPS)" and says it "is an autosomal recessive disorder characterized by congenital generalized lipodystrophy and a progressive progeroid appearance" (quote shortened for length). It then states that congenital cataracts are present and neonatal tooth has been observed, citing Kopp et al., 2024. The page marks this as "[from OMIM]".
- **Term hierarchy:** progeroid syndrome (MedGen 1864204) > genetic disease (5527) > disease (4347) > pathological process (18325) > pathological conditions, signs and symptoms (21047).
- **Clinical features ("From HPO" section, 29 items, MedGen labels with no HP IDs):** Pericardial effusion; Fetal growth restriction; Small for gestational age; Large liver; Low set ears; Severe global developmental delay; Motor delay; Absent speech; Thrombocytopenic disorder; Inguinal hernia; Increased muscle tone; Secondary microcephaly; Camptodactyly; Wide anterior fontanel; Generalized lipodystrophy; Leukocytosis; Elevated circulating hepatic transaminase concentration; Serum triglycerides above reference range; Abnormal circulating creatine kinase activity; Natal tooth; Downward slant of palpebral fissure; Triangular face; Prominent forehead; Sparse and fine eyebrow; Dermal translucency; Sparse hair; Hypothyroidism; Congenital cataract; Hypertelorism.
- **Label differences from the HPO list:** MedGen wording differs from the HPO set in several places, for example "Large liver" vs HPO Hepatomegaly, "Congenital cataract" vs Developmental cataract, and "Increased muscle tone" vs Hypertonia. MedGen gives no HP IDs, so I have not mapped these.
- **Key literature listed:** Kopp et al. 2024, Hum Genet (PMID 38592547), on SUPT7L loss-of-function variants; Fischer-Zirnsak et al. 2019 (PMID 31015584); Ehmke et al. 2017 (PMID 29100093); Fischer-Zirnsak et al. 2015 (PMID 26320891).

### 5. Orphanet

- **Not determined.** Both Orphanet search URLs returned a verification interstitial, not results.
- The MONDO record has **no Orphanet cross-reference** (xref or mappings), which is indirect evidence only.
- Do not treat this as "no ORPHA code exists."

---

**Caveats:**
- The Monarch association response was too large to read in one pass. Some records (see the note under section 2) came only from model summaries, not verbatim JSON.
- The HPO, ontology.jax, MalaCards, and Monarch-website data were unavailable. Retrying the 403 and 404 URLs will fail the same way.

The ClinVar records are still only partly covered. I'll try one more offset to reach the tail of the list, including the records after 1708190.

## SUPT7L: gnomAD constraint and ClinVar report

### Routes that failed
- **DECIPHER** (`/gene/SUPT7L/overview/clinical-sensitivity`): HTTP 404. Retrying the same URL will fail the same way.
- **MARRVEL** (`http://marrvel.org/search/gene/SUPT7L`): HTTP 200, but the page is a JS shell with only the text "MARRVEL". No values.
- **GeneBe** (`https://genebe.net/gene/SUPT7L`): HTTP 200, but the page is a JS shell ("Loading GeneBe..."). No values.
- **GeneCards** (`carddisp.pl?gene=SUPT7L`): HTTP 403.
- **PanelApp Australia** (`panelapp-aus.org/panels/entities/SUPT7L`): HTTP 403.
- **ClinVar esummary**: the tool truncated the response and summarized the rest. I could read about 60 records verbatim, and I read the rest only through a model summary. Details below.

### 1. gnomAD GraphQL (worked)
The API returned `{"data":{"gene":{"gene_id":"ENSG00000119760","symbol":"SUPT7L","gnomad_constraint":{...}}}}` with:
- pLI: 0.22681195009032076
- oe_lof: 0.419743256442097 (lower 0.2808350106877823, upper 0.6463242973324341; the upper bound is the LOEUF)
- obs_lof: 15, exp_lof: 35.736131003379754
- oe_mis: 0.8310818577538661 (upper 0.8997613514570673)
- obs_mis: 434, exp_mis: 522.2108940904517

The response does not state the gnomAD version.

### 5. ClinVar
- **Total count:** esearch `db=clinvar&term=SUPT7L[gene]` returned count 103. The idlist is 103 IDs, starting 4682550, 4591323, 4591322 and ending 59133. The term is a gene search, so the list includes GPN1 variants and copy-number records that overlap SUPT7L.
- **Kopp et al. 2024 variants:** I could not identify them. I did not fetch the paper, so I do not know its variant list. The two SUPT7L entries labelled Pathogenic with condition "Fischer-Zirnsak progeroid syndrome" are VCV003770136 (NM_014860.3(SUPT7L):c.80G>A, p.Arg27Gln, missense, Pathogenic, no assertion criteria, last evaluated 2025/03/17) and VCV003770135 (c.255_258dup, p.Asn87fs, duplication, Pathogenic, no assertion criteria, 2025/03/17). These two records came from the model summary, not verbatim text. The frameshift c.255_258dup fits a loss-of-function paper, but I cannot confirm that either is a Kopp variant.
- **Verbatim records read (examples):**
  - VCV004591323: NM_014860.3(SUPT7L):c.608G>C (p.Arg203Pro), missense, Uncertain significance, criteria provided single submitter, 2025/11/20, "not specified"
  - VCV004591322: NM_014860.3(SUPT7L):c.506C>T (p.Ala169Val), missense, Uncertain significance, 2025/11/20
  - VCV004591321: NM_014860.3(SUPT7L):c.1048G>A (p.Glu350Lys), missense, Uncertain significance, 2025/11/03
  - VCV003172195: NM_014860.3(SUPT7L):c.807C>G (p.Asp269Glu), missense, Uncertain significance, 2023/12/22
  - VCV002595406: NM_014860.3(SUPT7L):c.608G>A (p.Arg203Gln), missense, Uncertain significance, 2023/06/16
  - VCV004512794: NM_014860.3(SUPT7L):c.14+64A>G, intron variant, no classification
- **Pattern:** most SUPT7L single-nucleotide records are Uncertain significance with "criteria provided, single submitter" and condition "not specified". Several records have no germline classification. The large copy-number records (for example VCV001220534, VCV001176757, VCV000442998, VCV004682550) are region-level calls, not SUPT7L-specific.
- **Not read:** about 40 records in the tail of the list, including 3391842, 402127, 155615, 153817, 153441, 152995, 146072, 59133. I did not read them, so I can't give a complete classification count.

### 6. NCBI Gene (worked)
- Name: SUPT7L. Description: "SPT7 like, STAGA complex subunit gamma".
- Chromosome 2, map location 2p23.3. MIM: 612762.
- Other aliases: FZPS, SPT7L, STAF65, STAF65(gamma), STAF65G, SUPT7H.
- GRCh38 (NC_000002.12): chrstart 27663613, chrstop 27642567, 7 exons.
- The OMIM-supplied summary says SUPT7L is a subunit of the STAGA complex.

### 7. PubMed (worked)
Count 11. Complete list:
1. 41791496: "Neuroinflammatory and functional outcomes after TBI are sex-dependent: Lessons from estrous-phase stratified female mice." Neurochem Int, 2026 May
2. 41790991: "Aspartyl-tRNA synthetase 1 (DARS1) reshapes hepatocellular carcinoma proteome and promotes aggressiveness through noncanonical SAGA-MYC signaling modulation." Hepatology, 2026 Mar 6
3. 41554700: "The role of histone demethylase PHF2 as a tumour suppressor in hepatocellular carcinoma by regulating SRXN1." Oncogenesis, 2026 Jan 19
4. 40900789: "Spatial gene expression profiling identifies prognostic features of residual tumors after neoadjuvant chemotherapy in triple-negative breast cancer." Front Oncol, 2025
5. 38592547: "Loss-of-function variants affecting the STAGA complex component SUPT7L cause a developmental disorder with generalized lipodystrophy." Hum Genet, 2024 May (Kopp J et al.)
6. 32375686: "Integrated analysis of genome-wide miRNAs and targeted gene expression in esophageal squamous cell carcinoma (ESCC) and relation to prognosis." BMC Cancer, 2020
7. 29794791: "Oncogenomic analysis identifies novel biomarkers for tumor stage mycosis fungoides." Medicine (Baltimore), 2018
8. 25586196: "Cytoplasmic TAF2-TAF8-TAF10 complex provides evidence for nuclear holo-TFIID assembly from preformed submodules." Nat Commun, 2015
9. 18250150: "Multivalent binding of p53 to the STAGA complex mediates coactivator recruitment after UV damage." Mol Cell Biol, 2008
10. 17375202: "Identification of a small TAF complex and its role in the assembly of TAF-containing complexes." PLoS One, 2007
11. 15870280: "The nuclear import of TAF10 is regulated by one of its three histone fold domain-containing interaction partners." Mol Cell Biol, 2005

Only the Kopp 2024 paper has SUPT7L in its title. The four 2025–2026 hits have unrelated titles, and I did not read their abstracts. I cannot confirm from titles alone that no later paper reports additional SUPT7L patients. The search also returned only 11 records, so it may miss papers.

### Routes read
- https://gnomad.broadinstitute.org/api?query=... (GraphQL, worked)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=SUPT7L%5Bgene%5D&retmax=200&retmode=json (worked)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=... (partly read, three offsets)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=9913&retmode=json (worked)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=SUPT7L&retmax=100&retmode=json (worked)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=... (worked)
- http://marrvel.org/search/gene/SUPT7L (JS shell)
- https://genebe.net/gene/SUPT7L (JS shell)

## SUPT7L (HGNC:30632, ENSG00000119760): gene-disease validity and constraint

**Fetch status:** Two of the four requested sources failed (PanelApp Australia returned 403, DECIPHER returned 404). The GenCC URL redirected and I followed it. Details are below.

### 1. GenCC

The original URL, https://search.thegencc.org/genes/HGNC:30632, returned 301 to https://thegencc.org/genes/HGNC:30632. I followed that redirect because it is the same gene path on the GenCC site. The page lists two submissions, both with the same assertion:

| Submitter | Disease (MONDO ID) | Mode of inheritance | Classification | Evaluated / Submitted |
|---|---|---|---|---|
| Ambry Genetics (GENCC:000101) | lipodystrophy (MONDO:0006573) | Autosomal recessive (AR) | Limited | Evaluated 03/31/2025; submitted 07/02/2025 |
| PanelApp Australia (GENCC:000111) | lipodystrophy (MONDO:0006573) | Autosomal recessive (AR) | Limited | Evaluated 01/17/2025; submitted 03/31/2026 |

No Orphanet, G2P, or Illumina submissions appear. The page's filters show 1 classification, 1 disease, 1 MOI, and 2 submitters.

Source: https://thegencc.org/genes/HGNC:30632

### 2. GeneBe (hg38)

Source: https://genebe.net/gene/hg38/SUPT7L

- **MANE transcript:** NM_014860.3
- **Inheritance:** AR
- **Top phenotype:** Fischer-Zirnsak progeroid syndrome
- **gnomAD constraint (summary):** pLI shown as "—"; LoF o/e 0.32
- **gnomAD constraint (table, gnomAD r2.1 labelling):**

| Category | Z-score | Observed | Expected | o/e | Mutation rate | Total possible |
|---|---|---|---|---|---|---|
| Missense | 0.943 | 200 | 241 | 0.829 | 0.0000134 | 2739 |
| Missense (PolyPhen) | — | 49 | 62.725 | 0.78119 | — | 644 |
| Synonymous | 0.525 | 80 | 86.2 | 0.928 | 0.00000447 | 814 |
| Loss of function | 2.50 | 5 | 15.7 | 0.319 | 7.51e-7 | 186 |

- Other gnomAD fields: homozygous LoFs 0; heterozygous LoFs 33; individuals with no LoFs 124,771; "Defined" 124,804; a field labelled "p" = 0.000132.
- **LOEUF and its confidence interval:** not on the page.
- **pLI:** shown as "—" on the page.
- **ClinVar variant counts (MANE/TSL1, rare variants):** Pathogenic 2; Likely pathogenic 0; VUS 66; Likely benign 0; Benign 0; Total 68. Per-consequence rows are hard to read from the extracted page. Read together with the linked ClinVar queries, they appear to be missense pathogenic 1, frameshift pathogenic 1, and VUS across synonymous 2, missense 63, splice 1, and missense 64 (the VUS link rows are ambiguous). Treat the per-row split as inferred, not verified.
- **ClinVar conditions:** "not specified" (total 57); Fischer-Zirnsak progeroid syndrome (total 2).
- **GenCC associations shown on GeneBe:** lipodystrophy, LIMITED, AR, MONDO:0006573, for both PanelApp Australia and Ambry Genetics (consistent with item 1).
- **dbNSFP extras:** pRec 0.288; RVIS (EVS) -0.14, percentile 43.57; CRISPR essential "E"; indispensability score 0.956.

### 3. PanelApp Australia

**Failed.** https://panelapp-aus.org/panels/entities/SUPT7L returned HTTP 403 Forbidden. The body was not retrieved. Retrying this URL would fail the same way. The PanelApp Australia submission is known from GenCC instead: Limited, lipodystrophy, AR. Panel names, ratings, MIM numbers, publications, and review comments are therefore not available from this source.

### 4. DECIPHER

**Failed.** https://www.deciphergenomics.org/gene/SUPT7L/overview/clinical-sensitivity returned HTTP 404 Not Found. The body was not retrieved. Retrying this URL would fail the same way. pLI, LOEUF, %HI, and DDG2P entries are therefore not available from this source.

### Summary of unfilled items
- LOEUF and its confidence interval, and a numeric pLI: not present on GeneBe; DECIPHER unavailable.
- %HI and DDG2P: DECIPHER unavailable.
- PanelApp panels, ratings, MIM numbers, and evidence: PanelApp Australia unavailable.

**Interpretation note.** OMIM itself (omim.org) returns HTTP 403 to automated fetches, so no OMIM text was retrieved in this session. OMIM-derived content below is quoted from two OMIM-sourced secondary records I did retrieve — NCBI MedGen (marked "[from OMIM]") and the UniProt DISEASE annotation — and is labelled as such. Everything else is from the primary paper, structured databases, or ontology APIs, as cited inline. Orphanet could not be reached (bot interstitial), so no ORPHA statement is made either way.

---

# Fischer-Zirnsak Progeroid Syndrome (FZPS) — MONDO:0700301, OMIM:621130, *SUPT7L*

## Scope, evidence base, and the single most important caveat

Fischer-Zirnsak progeroid syndrome is a **congenital, autosomal recessive, segmental progeroid disorder with generalized lipodystrophy caused by biallelic loss-of-function variants in *SUPT7L*** (HGNC:30632; NCBI Gene 9913; 2p23.3), which encodes the gamma subunit of the STAGA (SPT3–TAF9–GCN5 acetyltransferase) transcriptional coactivator complex, the human SAGA complex.

**The entire disease-level literature is one paper describing one patient.** Kopp J, Koch LA, Lyubenova H, Küchler O, Holtgrewe M, Ivanov A, Dubourg C, Launay E, Brachs S, Mundlos S, Ehmke N, Seelow D, Fradin M, Kornak U, Fischer-Zirnsak B. "Loss-of-function variants affecting the STAGA complex component SUPT7L cause a developmental disorder with generalized lipodystrophy." *Hum Genet* 2024 May;143(5):683–694. PMID **38592547**; PMCID **PMC11098864**; DOI 10.1007/s00439-024-02669-y (received 2023-11-30, accepted 2024-03-11, epub 2024-04-09); CC BY 4.0 (https://pmc.ncbi.nlm.nih.gov/articles/PMC11098864/).

A PubMed search on `SUPT7L` via E-utilities returns **11 records total**, of which only PMID 38592547 has *SUPT7L* in the title; the other ten are SAGA/TAF biology or cancer-genomics papers (https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=SUPT7L). No second affected individual has been published as of this session (2026-12-03). The authors themselves state they searched for more: *"Due to the lack of a second proband"* they turned to CRISPR HeLa knockouts, and GeneMatcher/collaborator queries found no additional biallelic cases (PMID 38592547).

Consequences for curation, stated up front:
- Every phenotype frequency in HPO/MONDO for this disease is **1/1 (100%)** and therefore carries no information about population frequency. The Monarch association records give `has_count: 1`, `has_percentage: 100.0`, `frequency_qualifier: null`, `onset_qualifier: null` for all 29 annotations (https://api-v3.monarchinitiative.org/v3/api/association?subject=MONDO:0700301&category=biolink:DiseaseToPhenotypicFeatureAssociation).
- Gene–disease validity is **Limited**, not Definitive. GenCC carries two submissions, both "Limited": Ambry Genetics (evaluated 2025-03-31) and PanelApp Australia (evaluated 2025-01-17), both asserting *lipodystrophy* (MONDO:0006573), autosomal recessive (https://thegencc.org/genes/HGNC:30632).
- Statements below about natural history, prognosis, epidemiology, treatment, screening, prevention, and animal models of *this disease* are **absent from the literature**. Where I give content in those sections it is either (a) gene-level or complex-level biology, (b) borrowed from the broader generalized-lipodystrophy/progeroid literature with the borrowing stated, or (c) explicitly flagged as not available. I have not substituted adjacent citations for missing ones.

---

## 1. Disease Information

**Overview.** FZPS is an intrauterine-onset, multisystem ("segmental") progeroid disorder. In the single reported patient, generalized lipodystrophy was present neonatally together with intrauterine growth restriction, and a progeroid facial gestalt with translucent skin and a prominent venous network became more pronounced with age; severe global developmental delay, congenital cataracts, a natal tooth, secondary microcephaly, hypertriglyceridemia with profound hypoleptinemia, hepatomegaly with transaminase elevation, and hypothyroidism were also present (PMID 38592547).

**OMIM-derived definition** (via UniProt's DISEASE annotation for O94864, which cites PubMed:38592547 — verbatim): *"Fischer-Zirnsak progeroid syndrome (FZPS) [MIM:621130]: An autosomal recessive syndrome characterized by intrauterine growth retardation, congenital generalized lipodystrophy, and a progeroid appearance. Additional features include cataracts and a neonatal tooth."* (https://rest.uniprot.org/uniprotkb/O94864.txt). MedGen's OMIM-sourced definition agrees, describing it as a disorder *"characterized by congenital generalized lipodystrophy and a progressive progeroid appearance"* with congenital cataracts and natal tooth, citing Kopp et al. 2024 (https://www.ncbi.nlm.nih.gov/medgen/?term=621130).

**Identifiers** (retrieved):

| Resource | ID |
|---|---|
| MONDO | MONDO:0700301, label "Fischer-Zirnsak progeroid syndrome" (Monarch API) |
| OMIM (phenotype) | 621130 |
| OMIM (gene, *SUPT7L*) | 612762 (NCBI Gene esummary field `MIM`) |
| MedGen UID | 1876447 |
| UMLS CUI | C6012706 |
| GARD | 0027388 |
| HGNC (gene) | HGNC:30632 |
| NCBI Gene | 9913 |
| Ensembl | ENSG00000119760 |
| UniProt | O94864 (entry name ST65G_HUMAN) |
| MGI (mouse ortholog) | MGI:1919445 (*Supt7l*) |

**Not found / not assigned.** The MONDO record for MONDO:0700301 has **no Orphanet, DOID, ICD-10, ICD-11, MeSH, or SNOMED CT cross-reference**; its `xref`/`mappings` fields contain only GARD:0027388, MEDGEN:1876447, OMIM:621130, UMLS:C6012706. MONDO also carries **no text definition** for this term (`definition: null`) and **no synonyms** (`synonyms: null`). It is in the `rare` and `gard_rare` subsets. Direct superclass: **MONDO:0015333 progeroid syndrome**; no subclasses. Ancestor closure includes MONDO:0019303 premature aging syndrome, MONDO:0003847 hereditary disease, MONDO:0021147 disorder of development or morphogenesis, MONDO:0019755 developmental defect during embryogenesis.

I did not retrieve any ICD-10/ICD-11 or MeSH assignment for this specific entity and will not assert one. (Note for the KB: coding would in practice fall back to a lipodystrophy code, but I found no source mapping FZPS to a particular code, so this remains an acknowledged gap.)

**Synonyms.** The only synonym I could retrieve is MedGen's `FISCHER-ZIRNSAK PROGEROID SYNDROME; FZPS` (i.e., the OMIM title plus the abbreviation). The two synonyms given in the curation template — "SUPT7L-related progeroid syndrome with generalized lipodystrophy" and "STAGA complex deficiency with congenital generalized lipodystrophy" — were **not found in any source I retrieved** (MONDO has no synonyms; MedGen lists only the above). Treat them as constructed/descriptive labels, not database synonyms. *SUPT7L* gene aliases from NCBI Gene are: **FZPS, SPT7L, STAF65, STAF65(gamma), STAF65G, SUPT7H**; UniProt adds the protein-level alternative names *"Adenocarcinoma antigen ART1"*, *"SPTF-associated factor 65 gamma"* (STAF65gamma), *"Suppressor of Ty 7-like"*, and the gene synonym KIAA0764.

**Data provenance for the KB.** All disease-level phenotype information derives from **a single published individual-patient description** (deep phenotyping in a research publication), not from EHR cohorts and not from aggregated registry data. HPO/MONDO/MedGen content is a downstream transcription of that one case report (HPOA `primary_knowledge_source: infores:omim`, `file_source: hpoa_disease_to_phenotype_edges`, every edge citing PMID:38592547 with evidence code ECO:0006017).

---

## 2. Etiology

### Disease causal factors
**Genetic, monogenic, autosomal recessive.** Biallelic (compound heterozygous) loss-of-function variants in *SUPT7L*. Monarch records the gene–disease relation as RO:0004003 *"has material basis in germline mutation in"* HGNC:30632 *SUPT7L*, with inheritance HP:0000007 *Autosomal recessive inheritance*.

The mechanistic lesion established experimentally in the index case is **complete absence of SUPT7L protein in dermal fibroblasts** (PMID 38592547). The maternal allele, although annotated as a missense change, acts through **aberrant splicing**: it creates a cryptic splice acceptor, the canonical transcript bearing it is undetectable by RNA-seq, and the resulting transcript is exon-truncated and frameshifted. The paternal allele is a frameshift duplication. So both alleles are functionally null in fibroblasts.

### Risk factors
- **Genetic:** the only identified risk factor is carriage of two *SUPT7L* LoF alleles. No modifier gene, susceptibility locus, or GWAS signal for FZPS exists — EBI GWAS Catalog has a *SUPT7L* gene page (https://www.ebi.ac.uk/gwas/genes/SUPT7L) but no FZPS-related association; no GWAS evidence for this disease was retrieved.
- **Consanguinity:** **not a factor in the index family** — the parents are described as *"healthy, unrelated parents from France"* (PMID 38592547). Both are heterozygous carriers and clinically unaffected, which supports recessive inheritance with no detectable carrier phenotype.
- **Environmental / lifestyle / occupational / infectious:** **none identified, none plausible on current evidence, and no studies exist.** Searches of CTD-type toxicogenomic framing returned nothing disease-specific.
- **Age/sex as risk factors:** not assessable from n=1 (the single patient is male).

### Protective factors
**None known.** No protective variants, no modifier alleles, no dietary/lifestyle factor has been studied. A relevant *population-genetic* observation rather than a protective factor: gnomAD contains **no homozygous predicted-LoF individuals** for *SUPT7L* (0 homozygous LoF, 33 heterozygous LoF among 124,804 defined individuals per GeneBe's gnomAD r2.1 table, https://genebe.net/gene/hg38/SUPT7L), consistent with biallelic complete loss being poorly tolerated.

### Gene–environment interactions
**No data.** None reported, none plausible to specify. I found no GxE study touching *SUPT7L*.

---

## 3. Phenotypes

### The complete HPO annotation set for OMIM:621130

Retrieved from the Monarch association API (HPOA-derived; the hpo.jax.org disease page and ontology.jax annotation API both returned 404 in this session). All 29 edges cite **PMID:38592547**, evidence **ECO:0006017**, `has_count: 1`, `has_percentage: 100.0`, no frequency qualifier, no onset qualifier. The MONDO `has_phenotype` list independently contains the same 29 HP IDs, which cross-validates the set.

| # | HP ID | Term | Phenotype class | Notes from the primary paper (PMID 38592547) |
|---|---|---|---|---|
| 1 | HP:0001511 | Intrauterine growth retardation | clinical sign, prenatal | Detected in the third trimester |
| 2 | HP:0001518 | Small for gestational age | clinical sign, neonatal | Birth at 36+4 wk: weight 2090 g (−2.0 SD), length 42 cm (−3.1 SD), OFC 33 cm (−0.8 SD); Apgar 9/10/10 |
| 3 | HP:0009064 | Generalized lipodystrophy | physical manifestation | Noted **neonatally**; generalized, not partial |
| 4 | HP:0010648 | Dermal translucency | physical manifestation | Thinned skin with visible subcutaneous veins / prominent venous network |
| 5 | HP:0000325 | Triangular face | dysmorphic sign | Progeroid gestalt |
| 6 | HP:0011220 | Prominent forehead | dysmorphic sign | |
| 7 | HP:0000494 | Downslanted palpebral fissures | dysmorphic sign | |
| 8 | HP:0000316 | Hypertelorism | dysmorphic sign | |
| 9 | HP:0000369 | Low-set ears | dysmorphic sign | Described in text as deep-set ears |
| 10 | HP:0000519 | Developmental cataract | physical manifestation / eye | Described in text as **congenital** cataracts; MedGen labels it "Congenital cataract" |
| 11 | HP:0000695 | Natal tooth | physical manifestation | One neonatal tooth, later lost; subsequent dentition normal |
| 12 | HP:0008070 | Sparse hair | physical manifestation | |
| 13 | HP:0045075 | Sparse eyebrow | physical manifestation | |
| 14 | HP:0000260 | Wide anterior fontanel | clinical sign | Anterior fontanelle still widely open at **4 years** |
| 15 | HP:0005484 | Secondary microcephaly | clinical sign, postnatal | OFC −0.8 SD at birth → −1.7 SD at 4 y → −2.4 SD at 6 y (progressive) |
| 16 | HP:0011344 | Severe global developmental delay | behavioral/neurodevelopmental | |
| 17 | HP:0001270 | Motor delay | neurodevelopmental | Head control by 3 months; **independent walking at 4 years** |
| 18 | HP:0001344 | Absent speech | neurodevelopmental | No language development; poor eye contact |
| 19 | HP:0001276 | Hypertonia | neurological sign | "Increased muscle tone" |
| 20 | HP:0012385 | Camptodactyly | skeletal | Left middle finger, surgically corrected |
| 21 | HP:0000023 | Inguinal hernia | clinical sign | Surgically corrected (umbilical hernia with prominent abdomen also described at 6 y but is not in the HPO set) |
| 22 | HP:0001698 | Pericardial effusion | imaging/clinical sign | Slight, on echocardiography; **no structural cardiac malformation** |
| 23 | HP:0002240 | Hepatomegaly | clinical sign | **Progressive** on serial abdominal ultrasound |
| 24 | HP:0002910 | Elevated circulating hepatic transaminase concentration | laboratory abnormality | ASAT/ALAT normal at birth, ~2× elevated at 10 months |
| 25 | HP:0002155 | Hypertriglyceridemia | laboratory abnormality | 3.36 mmol/L (ref <2.26); 2.41 mmol/L at 4 y; **cholesterol normal** |
| 26 | HP:0000821 | Hypothyroidism | laboratory/endocrine | Treated with L-thyroxine |
| 27 | HP:0001873 | Thrombocytopenia | laboratory abnormality | Platelets 101 × 10⁹/L at 4 y (ref >193) |
| 28 | HP:0001974 | Increased total leukocyte count | laboratory abnormality | Hyperleukocytosis with neutrophil predominance |
| 29 | HP:0040081 | Abnormal circulating creatine kinase activity | laboratory abnormality | CK reported **normal** at birth in the text — see discrepancy note below |

**Discrepancy flagged (do not smooth over):** HP:0040081 *Abnormal circulating creatine kinase activity* is in the HPO annotation set, but the paper text I retrieved states CK was **normal at birth**. One chunk of the Monarch JSON appeared (in a model-extracted summary, not verbatim) to give `has_count: 0`/`has_percentage: 0.0` for this one term, which would make it an *excluded* phenotype rather than a present one. **I could not confirm this verbatim.** This annotation should be re-checked against the HPOA file (`phenotype.hpoa`, looking for a `NOT` qualifier) before it is carried into the KB as a present feature.

**Phenotype present in the paper but absent from the HPO set** (candidate additions, flagged as my reading of the primary text, not as retrieved annotations): **umbilical hernia** (HP:0001537, CURIE unverified), **prominent/protuberant abdomen**, **renal asymmetry** on ultrasound, and **hypoleptinemia** (leptin <0.2 µg/L, reference >0.35). Hypoleptinemia is arguably the single most actionable laboratory finding in the case (see §12) and its absence from the HPO annotation set is a gap worth raising with HPO/OMIM curators.

**Explicitly normal / negative findings in the index case** (useful as excluded phenotypes): cerebral MRI unremarkable; no cardiac malformation; normal cholesterol; dentition normal after loss of the natal tooth; **no craniosynostosis** (used by the authors to exclude Fontaine progeroid syndrome); LAMIN A/C immunostaining showed no abnormality of nuclear morphology in patient fibroblasts. **Not reported at all:** glucose, insulin, HbA1c, acanthosis nigricans, hearing, hepatic steatosis on imaging, bone age/skeletal survey, malignancy.

### Phenotype characteristics (onset, severity, progression, frequency)
- **Onset:** prenatal/congenital. IUGR third trimester; lipodystrophy and cataracts present at or near birth; natal tooth at birth.
- **Severity:** severe. Growth: height −4.0 SD at 4 y and −4.4 SD at 6 y; weight −3.8 SD at 4 y, −3.1 SD at 6 y. Neurodevelopment: severe global delay with absent speech at 6 years.
- **Progression: progressive** for several features, which is directly documented rather than inferred — growth parameters "continuously reduced", OFC stagnation producing *secondary* microcephaly, progressive hepatomegaly, transaminases rising from normal at birth to ~2× at 10 months, and a progeroid appearance described as increasingly evident across photographs at 1 month, 7 months, and 6 years.
- **Frequency among affected individuals: uninterpretable (n=1).** Every feature is 1/1. Do **not** encode any of these as "very frequent (99–80%)" in the KB on the strength of HPOA's 100% value.
- **Quality-of-life impact:** **no QoL instrument data exist** — no EQ-5D, SF-36, PROMIS, or disease-specific measure has been applied. Qualitatively, from the case description: absent speech, poor eye contact, and walking only from age 4 imply high dependency; multiple surgeries (inguinal hernia, camptodactyly); congenital cataracts with attendant visual impact; chronic levothyroxine therapy. These are my inferences from the clinical description, not measured outcomes.

---

## 4. Genetic / Molecular Information

### Causal gene
***SUPT7L*** — "SPT7 like, STAGA complex subunit gamma" (NCBI Gene 9913; OMIM gene 612762; HGNC:30632; Ensembl ENSG00000119760). **2p23.3**, GRCh38 NC_000002.12: 27,642,567–27,663,613, **minus strand, 7 exons** (NCBI Gene esummary). MANE Select / reference transcript: **NM_014860.3** (used throughout the primary paper; confirmed as MANE by GeneBe). Protein O94864, **414 aa**, 46,193 Da, Swiss-Prot reviewed (https://rest.uniprot.org/uniprotkb/O94864.txt).

### Pathogenic variants — the two reported alleles
Both in *trans*, both NM_014860.3, both now in ClinVar classified **Pathogenic** for condition "Fischer-Zirnsak progeroid syndrome" (last evaluated 2025-03-17, **no assertion criteria provided**, single submitter), retrieved via ClinVar esummary:

**Allele 1 (maternal) — NM_014860.3:c.80G>A, p.(Arg27Gln); ClinVar VCV003770136**
- Nominal class: **missense**. Actual functional class: **splice-altering / loss of function**.
- Inheritance: maternal (I-2, clinically unaffected heterozygote).
- gnomAD v4.0.0 (as reported in the paper): heterozygous in **10 individuals** across ancestry groups, no homozygotes, **MAF 0.000006196**.
- In silico (as reported in the paper): MutationTaster2 "Disease causing"; PolyPhen-2 "Probably damaging"; **CADD 32**; VarSeak predicts a cryptic splice acceptor; **AbSplice** maximum tissue score 0.04 with **highest predicted usage in adipose tissue**.
- Experimental consequence: the c.80G>A–bearing canonical transcript was **undetectable in any RNA-seq read** from patient fibroblasts. Split reads join exon 2 to exon 3; the aberrant transcript is reported as **NM_014860.3:r.14_82del**, predicted protein effect written in the paper as **p.(Arg5_fs_43\*)**.
- **Two nomenclature/arithmetic issues to resolve against the PDF before KB entry:** (i) the paper states the transcript "lacks 67 nucleotides" while `r.14_82del` spans 69 nt; (ii) `p.(Arg5_fs_43*)` is not valid HGVS protein nomenclature (HGVS would be of the form p.(Arg5fs) or p.(Arg5Xfs*43)). I am reporting what was extracted and flagging both rather than silently correcting.

**Allele 2 (paternal) — NM_014860.3:c.255_258dup, p.(Asn87Profs\*12); ClinVar VCV003770135**
- Class: **frameshift duplication**, premature termination codon 12 codons downstream.
- Inheritance: paternal (I-1, clinically unaffected heterozygote).
- gnomAD v4.0.0 (per the paper): heterozygous only, **MAF 0.00001573**.
- MutationTaster "Probably damaging". CADD and a formal ACMG/AMP class were **not stated** in the sections retrieved.
- RNA evidence: present in **~50% of patient RNA-seq reads** — i.e., this frameshift transcript escapes complete NMD and is the dominant detectable species, since the maternal transcript is absent.
- **Nomenclature note:** the paper renders this as `p.(Asn87Pro_fs*12)`; ClinVar renders it `p.Asn87fs`. Standard HGVS is `p.(Asn87Profs*12)`.

**ACMG/AMP classification:** no ACMG class was stated in the primary paper's retrieved text, and the two ClinVar records are "no assertion criteria provided." So the "Pathogenic" label in ClinVar is a **1-star, non-criteria-based submission**, not an expert-panel or criteria-documented classification. This should be represented honestly in the KB.

**The rest of ClinVar for *SUPT7L*:** esearch `SUPT7L[gene]` returns **103 records**, but that gene query also pulls in overlapping *GPN1* and region-level copy-number records. GeneBe's MANE-restricted tabulation gives **Pathogenic 2, Likely pathogenic 0, VUS 66, Likely benign 0, Benign 0 (total 68)**, with conditions "not specified" (57) and "Fischer-Zirnsak progeroid syndrome" (2) (https://genebe.net/gene/hg38/SUPT7L). Verbatim examples of the VUS mass: c.608G>C p.(Arg203Pro), c.506C>T p.(Ala169Val), c.1048G>A p.(Glu350Lys), c.807C>G p.(Asp269Glu), c.608G>A p.(Arg203Gln) — all Uncertain significance, single submitter, condition "not specified." **Practical implication: a *SUPT7L* missense VUS found on a panel today has essentially no interpretive support.**

### Population constraint
Two versions, both retrieved, and they do not agree — report both:

| Metric | gnomAD via GraphQL API (v4-era values returned 2026-12) | gnomAD r2.1 as tabulated by GeneBe | As quoted in the 2024 paper |
|---|---|---|---|
| pLI | **0.227** | "—" (not shown) | — |
| o/e LoF (point) | **0.4197** (90% CI 0.281–0.646) | **0.319** (obs 5, exp 15.7, Z 2.50) | — |
| **LOEUF** (o/e LoF upper bound) | **0.646** | not shown | **0.618** |
| o/e missense | **0.831** (upper 0.900); obs 434, exp 522.2 | 0.829 (obs 200, exp 241, Z 0.943) | — |
| obs/exp pLoF | 15 / 35.7 | 5 / 15.7 | — |
| Homozygous pLoF individuals | — | **0** | 0 (stated in text) |

Interpretation: LOEUF ~0.62–0.65 with pLI 0.23 means *SUPT7L* is **moderately LoF-constrained but not haploinsufficiency-sensitive** — exactly what the paper concludes and exactly what recessive inheritance with healthy heterozygous parents predicts. GeneBe additionally reports pRec 0.288, RVIS (EVS) −0.14 (43.57th percentile), and **CRISPR essentiality "E" with indispensability score 0.956**, i.e. *SUPT7L* behaves as a cell-essential gene in screens — relevant to §6 and to why complete nulls may be rare.

### Somatic vs germline
**Germline only.** RO:0004003 "has material basis in germline mutation in" (Monarch). No somatic/COSMIC role in FZPS. For completeness: SAGA-module genes are implicated in cancer dependency biology (e.g., a CRISPR screen in MYCN-amplified neuroblastoma flagged *TADA2B*, *TADA1*, *SUPT20H*, *TAF5L* as dependencies — Science Advances 2024, https://www.science.org/doi/10.1126/sciadv.adm9449), but this is complex-level cancer biology and **not** a somatic mechanism of FZPS. Keep the germline syndrome and SAGA somatic/cancer biology separate in the KB.

### Functional consequence
**Loss of function / amorph on both alleles**, with the maternal allele converted from a potential hypomorph into a null by aberrant splicing. The paper's framing is explicit that aberrant splicing turns a potentially stable, functionally altered product into a clear loss of function, and that **tissue-specific usage of the cryptic splice site could underlie tissue-selective severity, with the highest predicted usage in fat tissue** — a mechanistically attractive but, as stated, *prediction-based* (AbSplice) explanation for why lipodystrophy dominates. Label this as in-silico-supported hypothesis, not demonstrated tissue-specific splicing.

### Modifier genes, epigenetics, chromosomal abnormalities
- **Modifier genes: none identified.** No data.
- **Epigenetic information:** no methylation episignature, no ENCODE/Roadmap/DiseaseMeth analysis of FZPS exists. Note the conceptual relevance — *SUPT7L* sits in a histone-acetyltransferase coactivator complex, so an episignature study is an obvious unmet opportunity, but **none has been done**. I found no methylation data.
- **Chromosomal abnormalities:** none causative. **Array-CGH in the index patient was negative**, as was clinical exome sequencing (the diagnosis came from research reanalysis plus RNA sequencing). ClinVar does contain region-level CNV records overlapping 2p23.3/*SUPT7L* (e.g., VCV001220534, VCV001176757, VCV000442998, VCV004682550), but these are not FZPS-specific and should not be annotated to this disease.

---

## 5. Environmental Information

**Not applicable.** FZPS is a monogenic recessive disorder. No environmental factor, toxin, radiation exposure, occupational exposure, lifestyle factor, dietary factor, or infectious agent has been reported or proposed as contributing to its causation. No CTD/TOXNET/EPA/NHANES-type evidence exists for this entity. Infectious agents: not applicable (NCBI Taxonomy: no relevant pathogen).

One caveat worth stating rather than omitting: because the demonstrated cellular phenotype is **DNA damage accumulation**, genotoxic exposures are a *theoretically* plausible modifier of cellular phenotype. This is model inference with no supporting study in FZPS — the paper performed no genotoxic-challenge experiments (no UV, no ionizing radiation, no mitomycin C/crosslinker sensitivity testing). The absence of such challenge data is itself a notable gap given the progeroid/genome-instability framing.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Biallelic *SUPT7L* LoF variants (c.80G>A maternal; c.255_258dup paternal) are inherited in *trans*** → this **results in** two non-functional alleles in every cell. *(Demonstrated: segregation, PMID 38592547.)*
2. **c.80G>A creates a cryptic splice acceptor** → this **leads to** use of that acceptor instead of the canonical one, producing an exon-2-to-exon-3 junction with loss of ~67–69 nt (reported r.14_82del) and a frameshift; the canonical c.80G>A-containing mRNA is undetectable. *(Demonstrated: RNA-seq split reads, RT-PCR across exons 2–4 showing two products with the aberrant lower band confirmed in the patient.)*
3. **c.255_258dup introduces a premature termination codon 12 codons downstream** → this **results in** a truncated reading frame; the transcript persists (≈50% of reads), so **NMD does not eliminate it**. Total *SUPT7L* mRNA level is **not** appreciably reduced (qRT-PCR and RNA-seq showed no strong expression difference from controls). *(Demonstrated.)*
4. **Neither allele yields detectable protein** → this **results in complete absence of SUPT7L protein** in patient dermal fibroblasts, by both immunoblot and immunofluorescence (nuclear SUPT7L signal in controls, undetectable in the patient). *(Demonstrated — this is the pivotal step: the mRNA is present but the protein is gone.)*
5. **Loss of the SUPT7L subunit destabilises/deranges the STAGA (human SAGA) core module** → this **leads to** altered complex composition/activity. *(Partly demonstrated, partly inferred.* Supporting data: SUPT3H and TAF10 protein levels were **increased** in patient fibroblasts, P<0.01 and P<0.001 respectively — a compensatory or stoichiometric-imbalance signature; notably this upregulation was **not** reproduced in SUPT7L-knockout HeLa cells, so it may be cell-type-specific. The authors state their position as a hypothesis: *"We currently think that a loss of SUPT7L results in an impairment of the STAGA complex integrity and activity"*. **No co-immunoprecipitation was performed**, so complex disassembly was not directly measured — this is the single biggest mechanistic gap in the paper.)*
6. **Structural rationale for step 5** (independent structural literature, not from the FZPS paper): SUPT7L is one of **seven histone-fold-domain (HFD) subunits that build the asymmetric, histone-octamer-like SAGA core** (with TAF6L, TAF9/TAF9B, TAF10, TAF12, TADA1, and SUPT3H which contributes two HFDs); SUPT7L's HFD **pairs with TAF10**, mirroring the yeast Spt7–Taf10 pair, and SUPT7L positioning helps define how the TRRAP module attaches to the human core. *(Cryo-EM: Cell Discovery 2022, https://www.nature.com/articles/s41421-022-00489-w; structure preprint https://www.biorxiv.org/content/10.1101/2021.02.08.430339v1.full; yeast SAGA structure, Mol Cell 2025, https://www.cell.com/molecular-cell/fulltext/S1097-2765(25)00866-4.)* Removing an octamer-core HFD subunit is therefore expected to be structurally destabilising — this is **inference from structure**, applied to FZPS by me, not demonstrated in patient cells.
7. **Degraded STAGA function alters the transcriptional program** → this **results in** coordinate **downregulation of gene sets for DNA replication, DNA repair, cell cycle, and transcription**, with the **MYC-related network** highlighted. *(Demonstrated: poly-A RNA-seq of patient vs matched control fibroblasts, DESeq2 + CERNO gene-set analysis.* **Methodological discrepancy to flag:** the Methods state *three* unaffected controls while the Results state *four* matched controls. Resolve against the PDF before quoting the n.)*
8. **Branch A — MYC-coactivator axis.** MYC recruits TRRAP/GCN5 via STAGA; **loss of SUPT7L disrupts STAGA-dependent regulation of MYC target genes** → this **leads to** mitotic errors, which the authors offer as an explanation for why so few biallelic individuals are found (i.e., selection against the genotype). *(Hypothesis proposed in the Discussion; mitotic errors were **not** measured — no cell-cycle analysis, no mitotic-index or aneuploidy assay was performed. Supporting prior literature cited: Liu 2003 PMID 12660246; Liu 2008 PMID 17967894; Hirsch 2015 PMID 25877919; Dang 2006 PMID 16904903; Seruggia 2019 PMID 31005419; Topham 2015 PMID 26175417.)*
9. **Branch B — DNA damage control axis.** Reduced DNA-repair gene expression, plus loss of STAGA's documented physical links to DNA-damage machinery, → this **results in accumulated unrepaired DNA double-strand breaks**, read out as γH2AX (Ser139) nuclear foci. *(Demonstrated quantitatively, scoring the percentage of cells with >6 nuclear foci, ≥100 cells per sample, in triplicate:* **patient fibroblasts ~37% vs ~19% of controls (1.9-fold, two-way ANOVA P<0.0001)**; *CRISPR* ***SUPT7L*** *-knockout HeLa [clone carrying c.226delC, a 1-nt deletion 4 bp upstream of the PAM, causing frameshift and premature stop] ~51% vs ~19% in wild-type HeLa EM2-11th (2.7-fold, P<0.0001).* The authors state: *"these data imply SUPT7L and the STAGA complex to be important for the regulation of DNA damage control"*.)*
10. **Causality confirmed by rescue.** Transient overexpression of wild-type SUPT7L cDNA (NM_014860.3 in pCMV6-AC-GFP, turboGFP fusion, scored 48 h post-transfection) → this **results in** normalisation of DNA damage: **~95% reduction** in the fraction of patient fibroblasts with >6 foci and **81% reduction** in knockout HeLa, with **no change in control cells** and no significant residual difference between rescued patient cells and controls. The authors say this *"underlines the causality of both variants"*. *(Demonstrated — this is the strongest piece of functional evidence in the paper.)*
11. **Genome instability → segmental progeroid phenotype.** Accumulated DNA damage is proposed to **lead to** the progeroid clinical picture (growth failure, lipoatrophy, cataracts, dermal atrophy), by analogy to established DNA-repair/transcription progeroid syndromes. *(Inferred by analogy, not demonstrated.* **Critically, no senescence assay was performed** — no SA-β-galactosidase, no p16/p21, no telomere measurement — and proliferation by WST-1 showed only a **slight, non-significant** reduction. So the canonical "DNA damage → senescence → tissue atrophy" bridge is **asserted, not shown**, in FZPS. The honest statement for the KB is: genome instability is demonstrated at the γH2AX level; its causal link to the clinical progeroid phenotype is a hypothesis.)*
12. **Branch C — the adipose tissue step is the weakest link in the chain.** How SUPT7L loss produces *generalized lipodystrophy* specifically is **not established**. Two non-exclusive leads, both labelled as such: (a) the paper's own AbSplice-based observation that predicted cryptic-splice usage is highest in adipose tissue, which would make fat the most severely SUPT7L-depleted tissue (*computational prediction only*); (b) the STAGA HAT subunit **GCN5/KAT2A** is implicated in adipogenesis — GCN5 and PCAF act redundantly upstream of PPARγ and are required for *Prdm16* expression in brown adipogenesis, and act through H3K9 acetylation (Jin et al., Mol Cell Biol 2014;34:3746–3753, as reported in https://pmc.ncbi.nlm.nih.gov/articles/PMC13804963/; review https://www.jbc.org/article/S0021-9258(24)02245-2/fulltext). **No experiment in the FZPS paper connects SUPT7L to adipocyte differentiation**, and no patient adipose tissue was studied. Mechanism (b) is my proposed bridge from complex biology, explicitly model inference.
13. **Downstream clinical consequences of absent adipose mass** → **leads to** profound **hypoleptinemia** (<0.2 µg/L, ref >0.35) and **hypertriglyceridemia** (3.36 mmol/L), with ectopic lipid handling plausibly contributing to the **progressive hepatomegaly and transaminitis**. *(Lipodystrophy→hypoleptinemia→dyslipidemia/hepatic steatosis is the established physiology of generalized lipodystrophy generally — see Brown et al., JCEM 2016;101(12):4500–4511, DOI 10.1210/jc.2016-2466; its application to this patient's liver findings is inference, since no liver biopsy or hepatic fat quantification was reported.)*

### Checklist coverage within the above

- **Molecular pathways:** STAGA/SAGA-mediated transcriptional coactivation and histone acetylation; MYC target-gene network; DNA damage response/repair gene expression; (proposed) PPARγ-driven adipogenic program. No KEGG/Reactome pathway has been formally annotated to FZPS; Reactome does contain SUPT7L-containing entities (https://reactome.org/content/schema/instance/browser/11838437) but I did not verify a disease-specific pathway mapping.
- **Cellular processes:** chromatin modification/histone acetylation; regulation of transcription; DNA repair; cell cycle; (proposed) adipocyte differentiation; (asserted but untested) senescence.
- **Protein dysfunction:** complete **absence** of the protein — not misfolding, not aggregation, not dominant-negative. Loss of an HFD core scaffold subunit. UniProt FUNCTION, verbatim: *"As a component of the STAGA transcription coactivator-HAT complex, is involved in transcriptional regulation."* UniProt SUBUNIT, verbatim: *"Component of the STAGA transcription coactivator-HAT complex, at least composed of SUPT3H, SUPT7L, GCN5L2, TRRAP, TAF5L, TAF6L, TADA3L, TAD1L, TAF10, TAF12 and TAF9."* Domain detail: the UniProt feature table contains **no DOMAIN feature and no explicit histone-fold feature**; the histone fold appears only via cross-references **CDD cd06847 (HFD_SUPT7L), Gene3D 1.10.20.10 (Histone, subunit A), InterPro IPR009072 (Histone-fold)**, plus InterPro IPR006565 / Pfam PF07524 / SMART SM00576 (Bromo_TP/BTP). Disordered regions 87–108 and 346–414; phosphoserines at 108, 323, 334; SUMO isopeptide at Lys-271. Three isoforms: O94864-1 (canonical, 414 aa), O94864-2 (VSP_003974, MNLQ→ML at 1–4), O94864-4 (VSP_054839, residues 5–140 replaced by a single Ser). PDB coverage includes 9RDK with helix/strand features spanning ~58–261.
- **Metabolic changes:** hypertriglyceridemia with normal cholesterol; hypoleptinemia; hepatomegaly with transaminase elevation. **No formal metabolomic or lipidomic study** of FZPS exists (no MetaboLights/Metabolomics Workbench/LIPID MAPS dataset found). Glucose/insulin/HbA1c were not reported, so insulin resistance — the expected companion of generalized lipodystrophy — is **undocumented in this patient**, which is a conspicuous data gap for a lipodystrophy entity.
- **Immune system involvement:** none established. Hyperleukocytosis with neutrophil predominance and thrombocytopenia are reported but uncharacterised; no immunophenotyping, no autoimmunity, no immunodeficiency work-up reported.
- **Tissue damage mechanisms:** DNA double-strand break accumulation (demonstrated via γH2AX). Oxidative stress, fibrosis, ischemia, necrosis: not assessed.
- **Biochemical abnormalities:** no enzyme deficiency, receptor defect, or channelopathy. The defect is a structural/scaffolding loss in a nuclear coactivator complex.
- **Molecular profiling:** **transcriptomics only** (patient fibroblast poly-A RNA-seq; full DE results in the paper's Supplementary Table 2, which I could not access). **No proteomics, no metabolomics, no lipidomics, no epigenomics, no single-cell, no spatial transcriptomics, no multi-omics integration, and no CRISPR/RNAi screen** has been performed on FZPS. The only functional-genomics-adjacent data point is DepMap-type essentiality reflected in GeneBe's "CRISPR essential: E", indispensability 0.956 — gene-level, not disease-level.

### Prior-literature anchors for STAGA function cited by the primary paper (PMIDs as cited therein)
Martinez et al. 2001, *Mol Cell Biol* 21(20):6782–95 — **"Human STAGA complex is a chromatin-acetylating transcription coactivator that interacts with pre-mRNA splicing and DNA damage-binding factors in vivo"** (PMID 11564863; this is the paper that originally purified STAGA, named STAF65γ/SUPT7L, and tied the complex to **SAP130** splicing factor and **DDB1** DNA repair protein — the foundation for both the splicing and DNA-repair arms of the FZPS mechanism); Liu 2003 (PMID 12660246); Gamper & Roeder 2008, p53 binding to STAGA after UV damage (PMID 18250150); Gamper 2009 (PMID 18936164); Nagy 2009, SPT20-containing SAGA in ER-stress genes (PMID 19114550); Liu 2008 (PMID 17967894); Hirsch 2015 (PMID 25877919); Soutoglou 2005 (PMID 15870280 — TAF10 nuclear import regulated by its histone-fold partners; *title/PMID match unverified in my retrieval*); Zhao 2008 (PMID 18206972); Tan 2014 (PMID 25306109); Zhang 2014 (PMID 24705139); Switonski 2021 (PMID 34852229). Methodological: Paull 2000, H2AX foci (PMID 10959836); Ran 2013, CRISPR-Cas9 (PMID 24157548); Weidenfeld 2009, HeLa EM2-11th system (PMID 19264799); Dobin 2013 STAR (PMID 23104886); Love 2014 DESeq2 (PMID 25516281); Wagner 2023 AbSplice (PMID 37142848); Kircher 2014 CADD (PMID 24487276); Karczewski 2020 gnomAD (PMID 32461654); Sobreira 2015 GeneMatcher (PMID 26220891).

### Ontology terms for mechanism

**GO terms retrieved verbatim from UniProt O94864 DR lines** (these are real, checked):
- Biological process: **GO:0045893** positive regulation of DNA-templated transcription (NAS:ComplexPortal); **GO:0006282** regulation of DNA repair (NAS:ComplexPortal); **GO:0043484** regulation of RNA splicing (NAS:ComplexPortal); **GO:0051457** maintenance of protein location in nucleus (IDA:HGNC-UCL)
- Cellular component: **GO:0000124 SAGA complex** (IDA:UniProtKB); **GO:0005634** nucleus (IDA:HGNC-UCL); **GO:0005654** nucleoplasm (IDA:HPA)
- Molecular function: **GO:0003713** transcription coactivator activity (IDA:UniProtKB); **GO:0046982** protein heterodimerization activity (IEA:InterPro)

MGI's overview for mouse *Supt7l* (18 GO annotations) shows "DNA-templated transcription", "response to stimulus", and — notably for a lipodystrophy gene — **"lipid metabolic process"** as biological processes, with "nucleus" and "Golgi apparatus" as cellular components (https://www.informatics.jax.org/marker/MGI:1919445). The "lipid metabolic process" annotation's evidence code and source were not captured; it should be checked before being used as support.

---

## 7. Anatomical Structures Affected

Derived from the single patient's findings (PMID 38592547). **Caveat on ontology IDs:** HP IDs below were retrieved from the Monarch/HPO annotation API and are verified. **UBERON and CL identifiers were not retrieved in this session** — I am proposing them from knowledge of those ontologies, and per the attribution rule they are **leads, to be checked against the ontology before entry**. I mark them "⚠ unverified CURIE".

**Organ level — primary:**
- **Adipose tissue** (whole-body, generalized): the defining organ-level lesion. ⚠ unverified: UBERON:0001013 adipose tissue.
- **Skin / dermis**: dermal translucency, thinned skin (HP:0010648). ⚠ unverified: UBERON:0002097 skin of body, UBERON:0002067 dermis.
- **Eye / lens**: congenital cataract (HP:0000519). ⚠ unverified: UBERON:0000965 lens of camera-type eye.
- **Central nervous system / brain**: severe global developmental delay, absent speech, hypertonia, secondary microcephaly — with **structurally normal MRI**, so the lesion is functional rather than malformative. ⚠ unverified: UBERON:0000955 brain.
- **Skull / cranial sutures and fontanelles**: wide anterior fontanel persisting to 4 years. ⚠ unverified: UBERON:0003093 anterior fontanelle.
- **Craniofacial skeleton and soft tissue**: triangular face, prominent forehead, hypertelorism, downslanted palpebral fissures, low-set ears.
- **Liver**: progressive hepatomegaly, transaminitis. ⚠ unverified: UBERON:0002107 liver.
- **Thyroid gland**: hypothyroidism. ⚠ unverified: UBERON:0002046 thyroid gland.
- **Hair follicles / eyebrow**: sparse hair and eyebrows.
- **Teeth**: natal tooth.

**Organ level — secondary / complication:**
- **Pericardium**: slight pericardial effusion (HP:0001698) — no structural cardiac defect. ⚠ unverified: UBERON:0002407 pericardium.
- **Kidney**: renal asymmetry on ultrasound (unexplained, single observation). ⚠ unverified: UBERON:0002113 kidney.
- **Bone marrow / blood**: thrombocytopenia, neutrophil-predominant leukocytosis.
- **Abdominal wall / inguinal canal**: umbilical and inguinal hernias (connective-tissue laxity).
- **Hands**: camptodactyly, left middle finger.

**Body systems involved:** integumentary; adipose/metabolic-endocrine; nervous; hepatobiliary; ocular; musculoskeletal; hematologic; cardiovascular (pericardial only); genitourinary (renal asymmetry only); dental/craniofacial. Not involved on current evidence: respiratory, gastrointestinal (beyond liver), immune (beyond unexplained counts), reproductive.

**Tissue and cell level.** Affected tissue classes: **adipose (specialised connective)**, **loose/dense connective tissue of dermis and abdominal wall**, **lens epithelium/fibres**, **hepatic parenchyma**, **neural tissue**. The only cell type studied experimentally is the **dermal fibroblast** (⚠ unverified: CL:0002551 fibroblast of dermis / CL:0000057 fibroblast), plus **HeLa** as a heterologous system (Cellosaurus CVCL_0030 for HeLa; the specific clone is HeLa EM2-11th, from PMID 19264799). **Adipocytes** (⚠ unverified: CL:0000136 adipocyte) are the inferred target cell for the lipodystrophy but were **never examined** — no adipose biopsy, no preadipocyte or iPSC-adipocyte differentiation experiment. This is the clearest cell-type-level gap.

Expression context: Human Protein Atlas classifies *SUPT7L* RNA as **"Low tissue specificity"** with isoform category "Many expressed", protein as **"Tissue enhanced (Cerebral cortex)"** with **"Nuclear and cytoplasmic expression in most tissues"**, and single-cell RNA as **"Low cell type specificity"** (highest in syncytiotrophoblasts, 53.7 nCPM; brain highest in pons, 72.1 nCPM; cell lines highest in neuroblastoma, 60.1 nTPM); DVP protein data call it **"Cell type enhanced (Neurons)"**, which conflicts with the RNA call (https://www.proteinatlas.org/ENSG00000119760-SUPT7L). **So the gene is broadly expressed and its expression pattern does not by itself explain the adipose-predominant phenotype** — strengthening the case that tissue selectivity arises downstream (e.g., tissue-specific cryptic splice usage, or adipocyte-specific dependence on STAGA/GCN5-driven differentiation programs).

**Subcellular level.** UniProt SUBCELLULAR LOCATION, verbatim: **"Nucleus."** HPA main location: **"Localized to the Nucleoplasm."** Patient-cell immunofluorescence confirmed nuclear SUPT7L in controls and its absence in the patient. Relevant GO CC: **GO:0000124 SAGA complex**, **GO:0005634 nucleus**, **GO:0005654 nucleoplasm** (all retrieved from UniProt). Chromatin itself is the functional compartment. ⚠ unverified: GO:0000785 chromatin. MGI additionally lists "Golgi apparatus" among mouse annotations — unexpected for this protein and worth checking rather than propagating.

**Localization / lateralization.** Lipodystrophy: **generalized and symmetric** — this distinguishes FZPS from partial lipodystrophies. Cataracts: described as congenital; laterality not specified in the retrieved text. Camptodactyly: **unilateral, left** middle finger. Inguinal hernia: side not specified. Renal finding: **asymmetric** by definition. Hair/skin changes: diffuse.

---

## 8. Temporal Development

**Onset.** **Prenatal.** IUGR identified in the third trimester; birth at 36+4 weeks with weight −2.0 SD, length −3.1 SD; generalized lipodystrophy and congenital cataracts present neonatally; a natal tooth present at birth. Onset pattern: **congenital and chronic/insidiously progressive**, not acute or episodic. The authors characterise the condition as a congenital segmental progeroid disorder with intrauterine onset (PMID 38592547).

**Progression.** Documented as **progressive over the first 6 years** on several axes, from the one patient:
- Height: −3.1 SD (birth length) → **−4.0 SD at 4 y** → **−4.4 SD at 6 y**
- Weight: −2.0 SD → −3.8 SD at 4 y → −3.1 SD at 6 y
- OFC: −0.8 SD → −1.7 SD at 4 y → −2.4 SD at 6 y (**secondary microcephaly** by deceleration, not congenital microcephaly)
- Liver: ASAT/ALAT normal at birth → ~2× upper limit at 10 months; hepatomegaly described as progressive on serial ultrasound
- Appearance: progeroid gestalt increasingly apparent across images at 1 month, 7 months, 6 years
- Triglycerides: 3.36 mmol/L initially, 2.41 mmol/L at 4 y (i.e., **not** monotonically worsening)

**Disease stages:** **no staging system exists** — impossible to define from one patient. **Progression rate:** slow/chronic over years for growth and hepatic findings; unknown beyond age 6. **Course pattern:** chronic progressive. **Duration:** presumed **lifelong**; no information beyond 6 years of age.

**Patterns.** **Remission: none described, none expected** — this is a structural germline deficiency, not a relapsing condition. **Critical periods:** the prenatal/perinatal window is when growth restriction, lipodystrophy and cataracts are already established, so there is **no documented window for disease-modifying intervention**; the practically actionable windows are for *complications* — early cataract surgery to prevent deprivation amblyopia, early detection and treatment of hypothyroidism (both of which were done in this patient), and infancy-onset monitoring of triglycerides and liver. These are standard-of-care inferences from the case findings, not FZPS-specific recommendations from any guideline.

**Age at last reported evaluation: 6 years. The patient was alive at last report.** Nothing is known about adolescent or adult outcome.

---

## 9. Inheritance and Population

**Epidemiology.** **Prevalence and incidence: unknown; no estimate exists in any source I retrieved.** With exactly one published patient worldwide, the defensible statement for the KB is "ultra-rare; prevalence not estimable (<1/1,000,000 by implication of a single global case)" — and the parenthetical is my inference, not a sourced figure. MONDO places it in the `rare`/`gard_rare` subsets. There is no registry, no natural-history cohort, no GBD or Orphanet prevalence class retrieved.

**Inheritance pattern.** **Autosomal recessive** — HP:0000007, per Monarch/HPOA, UniProt ("An autosomal recessive syndrome…"), MedGen's OMIM-derived definition, and both GenCC submissions. Supported in the primary family by compound heterozygosity with each variant inherited from one clinically unaffected heterozygous parent.

**Penetrance.** Not estimable from one family. Biallelic genotype → affected (1/1); heterozygous carriers (both parents) **unaffected**, i.e. no detectable heterozygote phenotype in humans. *(Note the contrast with mouse — see §15, where heterozygous mice do show decreased body fat.)*

**Expressivity.** **Not assessable** (n=1). The authors offer a mechanistic hypothesis for *why* expressivity might vary — tissue-dependent usage of the cryptic splice acceptor, highest in adipose tissue — which predicts that other allele combinations could give milder or differently-distributed phenotypes. This is an explicit prediction worth recording as such.

**Genetic anticipation:** not applicable (no repeat expansion; recessive single-gene disorder).

**Germline mosaicism:** none reported; not investigated.

**Founder effects:** none. Both variants are ultra-rare singleton-type alleles in gnomAD v4.0.0 (c.80G>A seen heterozygous in 10 individuals across multiple ancestry groups, MAF 6.2×10⁻⁶; c.255_258dup MAF 1.57×10⁻⁵) with **no homozygotes** and no population clustering described.

**Consanguinity:** absent in the only known family (unrelated French parents). Compound heterozygosity rather than homozygosity is consistent with that.

**Carrier frequency.** No published carrier frequency. From gnomAD r2.1 as tabulated by GeneBe, **33 heterozygous pLoF carriers among 124,804 defined individuals** (~1 in 3,800 for pLoF alleles specifically); combined with splice-altering missense alleles the true carrier rate for FZPS-causing alleles is unknown. **I am reporting the gnomAD count, not asserting a carrier frequency** — the denominators and allele-inclusion criteria differ between gnomAD versions (see the v4 vs r2.1 discrepancy in §4), and pLoF ≠ FZPS-causing.

**Population demographics.** Affected populations: **one patient, French**, parents of unstated ancestry beyond "from France". No ethnic predilection can be claimed. Geographic distribution: not applicable. Variant geography: not applicable (both variants are ultra-rare and not population-restricted in gnomAD). **Sex ratio: unknown** — the single patient is male; there is no reason from the molecular mechanism to expect sex bias in an autosomal recessive condition, and asserting a male predominance from n=1 would be an error. Age distribution of affected individuals: the only known case was 6 years at last report.

---

## 10. Diagnostics

### Clinical tests reported in the index case (PMID 38592547)
- **Laboratory:** triglycerides (elevated, 3.36 then 2.41 mmol/L) with **normal cholesterol**; **serum leptin profoundly low (<0.2 µg/L, ref >0.35)**; ASAT/ALAT (normal at birth, ~2× at 10 months); creatine kinase (normal at birth); thyroid function (hypothyroid, treated); CBC (neutrophil-predominant leukocytosis; platelets 101 × 10⁹/L). **Not reported:** fasting glucose, insulin, HbA1c, OGTT, adiponectin, HOMA-IR.
- **Imaging:** abdominal ultrasound — progressive hepatomegaly and renal asymmetry; **cerebral MRI — unremarkable**; echocardiography — slight pericardial effusion, no malformation. No DEXA/MRI fat quantification was reported, though whole-body fat imaging is the standard objective measure in lipodystrophy.
- **Biopsy / histopathology:** **no adipose or liver biopsy** reported. Skin biopsy was obtained for **research** dermal fibroblast culture, not for diagnostic histology.
- **Functional / electrophysiological tests (EEG, EMG, NCS, ECG, PFT):** none reported.
- **Research-grade cellular assays** (not diagnostic tests, but diagnostically informative in principle): SUPT7L immunoblot/immunofluorescence on fibroblasts (absent protein), γH2AX foci quantification (elevated).

### Genetic testing — the actual diagnostic path, and its lesson
In the index case, **array-CGH was negative and clinical exome sequencing was negative**; the diagnosis required **research reanalysis plus transcriptome (RNA) sequencing of patient fibroblasts**, which revealed that the "missense" maternal allele was in fact splice-disrupting and that the canonical transcript was absent (PMID 38592547).

- **WES utility:** can detect both variants, but — as this case shows — **may be reported as non-diagnostic**, because a CADD-32 missense change in a gene with no disease association at the time, in trans with a rare frameshift, is readily filtered out or called VUS. Re-analysis of historical exomes is therefore the single highest-yield action for finding patient 2.
- **WGS utility:** would detect both variant classes and additionally non-coding splice-region variants; no published FZPS WGS yield data.
- **RNA sequencing / transcriptomics: the decisive modality here.** Fibroblast RNA-seq demonstrated the aberrant exon-2→exon-3 junction, absence of the canonical allele's transcript, and the ~50% representation of the frameshift allele. For a candidate biallelic *SUPT7L* genotype, RNA-seq of a patient-derived tissue should be considered the confirmatory functional assay. *(This is the paper's demonstrated approach; it is not a validated clinical test for FZPS.)*
- **Gene panels:** *SUPT7L* is now entering panels — PanelApp Australia includes it (I could not read the PanelApp page itself, HTTP 403; its inclusion is known through its GenCC submission, and a PanelApp-test record surfaced in search listing *SUPT7L* with phenotype "Fischer-Zirnsak progeroid syndrome, MIM# 621130", biallelic inheritance, **Red List / low evidence** rating, https://panelapp-test.vcgs.org.au/panels/130/gene/SUPT7L/). **Red/Limited status means a panel may report *SUPT7L* findings only as research-grade.** Appropriate panels to request in a suspected case: lipodystrophy panels, progeroid/premature-aging panels, and broad IUGR–microcephaly–developmental delay panels.
- **Single-gene testing:** reasonable only to confirm/segregate a known family variant, or in a phenocopy of this exact gestalt.
- **CMA / karyotype / FISH:** **negative in the index case** (array-CGH); appropriate as first-tier for the broad phenotype but **will not diagnose FZPS**.
- **mtDNA testing, repeat-expansion testing:** not indicated; no mitochondrial or repeat mechanism.
- **Proteomics / metabolomics / epigenomics / liquid biopsy:** **no validated or published diagnostic application in FZPS.** An episignature study has not been done despite the chromatin-complex mechanism (see §4).

### Clinical criteria and differential diagnosis
**No standardized diagnostic criteria exist for FZPS** — none can be defined from a single case. Diagnosis rests on the combination of congenital generalized lipodystrophy + IUGR/postnatal growth failure + progeroid gestalt + biallelic *SUPT7L* LoF variants, with functional confirmation desirable.

Differential diagnosis, as discussed by the authors (PMID 38592547) with distinguishing features:

| Condition | Gene(s) | Overlap / distinguishing feature |
|---|---|---|
| **Wiedemann–Rautenstrauch syndrome (WDRTS), neonatal progeroid syndrome** | *POLR3A*, *POLR3B* | **The closest differential.** The authors note *"The cardinal features of WDRTS are IUGR and a postnatal failure to thrive"* and that most WDRTS features were present in their patient. *POLR3A*/*POLR3B* were excluded. Supporting primary literature: Lessel et al., *Hum Genet* 2018;137(11–12):921–939, PMID 30450527 — "Analyses of LMNA-negative juvenile progeroid cases confirms biallelic POLR3A mutations in Wiedemann-Rautenstrauch-like syndrome and expands the phenotypic spectrum of PYCR1 mutations"; Paolacci et al. PMID 30323018; POLR3B: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8296688/. Orphanet describes WDRTS core features as marked prenatal and postnatal growth retardation, decreased subcutaneous fat, hypotrichosis, **relative macrocephaly**, triangular face, large anterior fontanelle, prominent scalp veins, sparse scalp hair (https://www.orpha.net/en/disease/detail/3455) — note that **relative macrocephaly** in WDRTS contrasts with the **secondary microcephaly** in FZPS, and that FZPS's severe global delay with absent speech is more severe than the mild-to-moderate intellectual disability typical of WDRTS. |
| **Berardinelli–Seip congenital generalized lipodystrophy (BSCL)** | *AGPAT2*, *BSCL2*/seipin, *CAV1*, *PTRF/CAVIN1* | Shares generalized lipodystrophy and hypoleptinemia; the authors note that the endocrine/metabolic changes are *more characteristic of BSCL* and were present here. BSCL lacks the progeroid gestalt, IUGR of this degree, and severe developmental delay. |
| **Fontaine progeroid syndrome (FPS)** | *SLC25A24* | The authors note *"significant overlap"*, but **craniosynostosis — characteristic of FPS — was absent** in their patient. GeneReviews: SLC25A24 Fontaine Progeroid Syndrome, https://www.ncbi.nlm.nih.gov/books/NBK581082/. |
| ***PYCR1*-related cutis laxa / gerodermia-like spectrum** | *PYCR1* | Overlapping progeroid/wrinkled-skin phenotype; can mimic HGPS in the first year (PMID 30450527); Dimopoulou et al. PMID 24035636. Excluded in the index case. |
| **Osteogenesis imperfecta–related** | *COL1A1* | Named as a cause of overlapping WDRTS-like presentations; excluded. |
| **BUD13-related developmental disorder with lipodystrophy and progeroid features** | *BUD13* | Mechanistically the most instructive comparator: Kornak et al., *Genet Med* 2022;24(9):1927–1940, PMID 35670808 — "Alternative splicing of BUD13 determines the severity of a developmental disorder with lipodystrophy and progeroid features". Five individuals with an identical homozygous nonsense variant; alternative splicing produced a stable truncated protein whose abundance tracked with **milder disease and longer survival**; patient fibroblasts showed intron retention, reduced spliceosomal proteins, and abnormal nuclear shape, rescued by overexpression of either isoform. The FZPS paper cites this for the principle that alternative splicing can convert a LoF allele into a hypomorph. Note the shared theme: **two lipodystrophy–progeroid genes, both acting through splicing-dependent modulation of a nuclear complex.** |
| **Hutchinson–Gilford progeria; Werner; Cockayne; MDPL** | *LMNA*; *WRN*; *ERCC6/8*; *POLD1* | Cited in the FZPS introduction as the comparator progeroid/DNA-repair/transcription disorders (Eriksson PMID 12714972; De Sandre-Giovannoli PMID 12702809; Henning PMID 7664335; Yu PMID 8602509). **LMNA testing results were not explicitly stated** in the retrieved text — a gap. LAMIN A/C immunofluorescence in patient fibroblasts showed no nuclear-morphology abnormality, which argues against a laminopathy but is not a substitute for *LMNA* sequencing. MDPL (OMIM 615381, *POLD1*) also features cataracts, so cataract does not discriminate. |

Useful general reviews cited by the authors for framing the differential: Jéru I, "Genetics of lipodystrophy syndromes", *Presse Med* 2021;50(3):104074, PMID 34562561 (notes >30 genes linked to monogenic lipodystrophy, with most cases genetically unexplained, and classic forms grouped as partial, generalized and progeroid); Lessel & Kubisch, "Hereditary Syndromes with Signs of Premature Aging", *Dtsch Arztebl Int* 2019;116(29–30):489–496, PMID 31452499; Nolis PMID 24152769; Schnabel PMID 32860237.

### Screening
**No newborn screening, no carrier screening program, no cascade-screening protocol exists for FZPS**, and none would be justifiable from current evidence. Cascade testing within a known family is standard genetic practice for carrier identification and reproductive counselling (see §13) but there is no FZPS-specific recommendation from ACMG or any other body that I could retrieve.

---

## 11. Outcome / Prognosis

**This section is almost entirely a documented gap, and I will not fill it by analogy without saying so.**

- **Survival rate (5-/10-year/overall), life expectancy, mortality rate, disease-specific mortality: all unknown.** There is no survival data. The single reported patient was **alive at age 6 years** at last evaluation (PMID 38592547). No deaths have been reported; equally, no cohort exists in which to count them.
- **Morbidity and function:** from the one case — severe global developmental delay with **absent speech** and **independent walking achieved only at 4 years**, implying substantial lifelong functional dependency; congenital cataracts; three surgical procedures by age 6 (inguinal hernia repair, camptodactyly correction, plus cataract management implied by the diagnosis); chronic levothyroxine. **No ICF-coded disability assessment, no EQ-5D/SF-36/PROMIS data** of any kind.
- **Complications observed:** progressive growth failure; progressive secondary microcephaly; progressive hepatomegaly with transaminitis; hypertriglyceridemia; hypothyroidism; thrombocytopenia; leukocytosis; pericardial effusion; hernias.
- **Complications anticipated but unobserved — flagged as inference from the generalized-lipodystrophy literature, not from FZPS data:** insulin-resistant diabetes, hepatic steatosis progressing to steatohepatitis/fibrosis, severe hypertriglyceridemia with pancreatitis risk, and renal disease are the recognised complications of generalized lipodystrophy and are the basis of the 2016 multi-society guideline's recommendation that *"Patients with most lipodystrophy syndromes should be screened for diabetes, dyslipidemia, and liver, kidney, and heart disease"* (Brown RJ, Araujo-Vilar D, Cheung PT, et al., *JCEM* 2016;101(12):4500–4511, DOI 10.1210/jc.2016-2466). **None of these has been documented in FZPS**, and glucose/insulin/HbA1c were never reported in the index patient.
- **Cancer risk:** **unknown and unstudied.** The index patient had no malignancy by age 6. It must be stated plainly that a demonstrated genome-instability cellular phenotype (elevated γH2AX foci) plus a documented role for STAGA in the MYC network **raises the question** of tumour predisposition, but **no clinical cancer risk has been established, no surveillance recommendation exists, and no case of malignancy in FZPS has been reported.** This is a hypothesis-generating observation, not a cancer predisposition syndrome assertion, and it should not be entered in the KB as a tumour-predisposition annotation. The relevant comparators in which genome instability does confer cancer risk (Fanconi, CMMRD, etc.) share *demonstrated* clinical tumour excess, which FZPS does not.
- **Recovery potential:** none — germline structural deficiency, non-reversible.
- **Prognostic factors and prognostic biomarkers:** none identified. The *BUD13* precedent (PMID 35670808), where the abundance of a splice-derived truncated protein correlated with milder disease and longer survival, suggests that **residual SUPT7L protein or residual canonical-splicing fraction** would be the first candidate prognostic marker to test in future patients. **This is an explicit extrapolation from a different gene, labelled as such.**

---

## 12. Treatment

**There is no FZPS-specific therapy, no published treatment experience beyond symptomatic management of the index patient, no clinical trial, and no NCT identifier.** A ClinicalTrials.gov search framing for SUPT7L/Fischer-Zirnsak returned nothing in this session. What follows separates (A) what was actually done in the single patient, from (B) what the generalized-lipodystrophy guideline literature would recommend, labelled as borrowed.

### A. Treatments actually reported in the index case (PMID 38592547)
- **Levothyroxine** for hypothyroidism — the only pharmacotherapy reported. (⚠ unverified CURIE: NCIT:C1142 Levothyroxine Sodium.)
- **Surgical:** inguinal hernia repair; surgical correction of camptodactyly of the left middle finger.
- Congenital cataracts were diagnosed; **cataract management was not described** in the retrieved text (an age-appropriate expectation would be early lensectomy with optical correction, but I have no source stating what was done).
- No mention of metreleptin, lipid-lowering therapy, insulin, metformin, growth hormone, or physiotherapy/speech therapy in the retrieved text.

### B. Borrowed from the generalized-lipodystrophy evidence base (explicitly not FZPS-specific)
The directly relevant point is that this patient had **generalized lipodystrophy with serum leptin <0.2 µg/L** — i.e., the hypoleptinemic generalized-lipodystrophy phenotype for which leptin replacement is the established therapy. The 2016 multi-society practice guideline (Brown et al., *JCEM* 2016;101(12):4500–4511, DOI 10.1210/jc.2016-2466; 17 participants nominated by endocrine societies or selected as content experts; scope excludes HIV-/drug-associated lipodystrophy) concludes that **"Metreleptin therapy is effective for metabolic complications in hypoleptinemic patients with generalized lipodystrophy and selected patients with partial lipodystrophy"**, and identifies metreleptin as first-line for generalized lipodystrophy, with diagnosis resting mainly on clinical phenotype and genetic testing used for certain forms. It also recommends screening for diabetes, dyslipidemia, and liver, kidney and heart disease in most lipodystrophy syndromes. Later guidance continues to use this document as its reference point (https://link.springer.com/article/10.1007/s11892-025-01603-4).

**Judgment to flag for the curator, stated as such:** it is a clinically reasonable and guideline-consistent inference that a child with FZPS and leptin <0.2 µg/L would be a candidate for metreleptin and for structured metabolic/hepatic surveillance. **But no FZPS patient has received metreleptin in the published record, so this must be entered as a guideline-extrapolated recommendation, not as FZPS treatment evidence.** Metreleptin candidate term: ⚠ unverified CURIE NCIT:C98272 Metreleptin.

I attempted to retrieve the Endotext chapter "Lipodystrophy Syndromes: Presentation and Treatment" (NBK513130), which search results indicate lists *SUPT7L* among progeria-associated lipodystrophy genes, but **NCBI Bookshelf returned a reCAPTCHA interstitial and the chapter could not be read.** I therefore cannot quote its *SUPT7L* table row, its classification scheme, or its treatment specifics (metreleptin dosing, diet composition, statin/fibrate use, steatosis management, monitoring intervals). This is an acknowledged gap, not filled from memory.

### Other treatment modalities — status
- **Pharmacogenomics:** nothing in PharmGKB/CPIC relates to *SUPT7L*; no PGx interaction known.
- **Gene therapy, cell therapy, RNA-based therapy:** none exists. **Mechanistic note with a real therapeutic hook:** because the maternal allele's defect is a **cryptic splice acceptor**, it belongs to the class of lesions in principle addressable by **splice-switching antisense oligonucleotides**, and because wild-type *SUPT7L* cDNA overexpression **rescued the DNA-damage phenotype by 81–95% in both patient fibroblasts and knockout HeLa** (PMID 38592547), restoration of SUPT7L is demonstrably sufficient to correct the cellular phenotype. The FZPS paper cites the general principle of splice rescue in nonsense variants (Haque et al. 2024, PMID 38012313) and the splicing-variant framework of Dufner-Almeida et al. 2019 (PMID 30904096). **No ASO, gene-replacement, or editing work on *SUPT7L* has been attempted.** The in-vitro rescue is proof of causality, not a therapeutic program — and correcting a congenital, prenatally-established, CNS-involving phenotype postnatally would face the same limits as in other progeroid disorders.
- **Targeted therapy / immunotherapy:** not applicable.
- **Supportive and rehabilitative care:** not described for this patient, but the phenotype (absent speech, severe global delay, hypertonia, delayed ambulation) implies need for physical, occupational, and speech/AAC therapy; nutrition support for failure to thrive; ophthalmologic and endocrine follow-up. **These are standard-of-care inferences from the phenotype, with no FZPS-specific source.**
- **Treatment response rates, adverse events, treatment algorithms, combination therapy, genotype-guided treatment:** **no data for FZPS.** (For context on metreleptin's known safety profile, the FDA-labelled risks and the guideline above would be the sources; I did not retrieve the label in this session and so make no claims about it.)

---

## 13. Prevention

- **Primary prevention:** not possible for a germline recessive disorder. No vaccination, no risk-factor modification, no environmental intervention applies.
- **Secondary prevention (early detection):** no screening program exists and none is justifiable at a single known case. Within a family with an identified biallelic proband, early recognition in subsequent children would allow earlier cataract surgery, earlier thyroid and metabolic management, and earlier developmental intervention. *(Inference from the index phenotype, not a sourced recommendation.)*
- **Tertiary prevention (complication avoidance):** the defensible content is borrowed — the 2016 lipodystrophy guideline's recommendation to screen patients with lipodystrophy syndromes for diabetes, dyslipidemia, and liver, kidney and heart disease (Brown et al., *JCEM* 2016, DOI 10.1210/jc.2016-2466). Applying this to FZPS is extrapolation; the index patient's progressive hepatomegaly, transaminitis, hypertriglyceridemia, and renal asymmetry make it a clinically sensible extrapolation, but it is not FZPS evidence. Monitoring of growth and development, thyroid function, and ophthalmologic status follows from the documented features.
- **Immunization:** no disease-specific vaccine strategy; routine childhood immunization applies with no documented contraindication (no immunodeficiency established).
- **Genetic screening:** carrier testing and **cascade testing of at-risk relatives** are the applicable tools once the family's two variants are known; **prenatal diagnosis and preimplantation genetic testing (PGT-M) are technically available** for a family with two known variants, as for any recessive condition. I retrieved **no FZPS-specific ACMG, ACOG, or NSGC statement**, and there is none to expect for a single-case disorder; this is general reproductive-genetics practice, labelled as such.
- **Risk stratification:** 25% recurrence risk for future pregnancies of the carrier couple; carrier offspring risk 50% among unaffected sibs' expected genotypes — standard AR arithmetic, stated as derivation not citation.
- **Genetic counselling content specific to this disorder:** (i) gene–disease validity is **Limited** (GenCC, two submitters, both "Limited", https://thegencc.org/genes/HGNC:30632), so counselling must convey genuine residual diagnostic uncertainty; (ii) *SUPT7L* missense findings are overwhelmingly **VUS** (66 VUS vs 2 pathogenic on MANE per GeneBe), so a single missense in trans with nothing else should not be called diagnostic; (iii) the natural history beyond age 6 is **unknown**, which limits prognostic counselling honestly and should be said rather than glossed; (iv) RNA/functional studies may be required to establish pathogenicity of a candidate allele, as they were in the index family.
- **Behavioral interventions, public health interventions, environmental interventions, prophylaxis:** **not applicable.**

---

## 14. Other Species / Natural Disease

- **Taxonomy / species with the orthologous gene** (orthology retrieved; naturally occurring disease **not** reported in any species):
  - *Mus musculus* (NCBI Taxon 10090) — ***Supt7l***, MGI:1919445, "SPT7-like, STAGA complex gamma subunit", NCBI Gene **72195**, Chr5:31,671,913–31,684,106 (−) GRCm39, cytoband 5 B1; synonyms 2610524B01Rik, 6030455L14Rik; human ortholog explicitly listed as *SUPT7L* (https://www.informatics.jax.org/marker/MGI:1919445).
  - *Rattus norvegicus* (Taxon 10116) — *Supt7l*, RGD:1562206 (https://rgd.mcw.edu/rgdweb/report/gene/main.html?id=1562206).
  - *Danio rerio* (Taxon 7955) — *supt7l*, ZFIN **ZDB-GENE-050227-17**, annotated as orthologous to human *SUPT7L*, InterPro annotations include Histone-fold (https://zfin.org/ZDB-GENE-050227-17).
  - *Drosophila melanogaster* (Taxon 7227) — *Spt7*, FlyBase **FBgn0030874**, carrying InterPro Histone-fold and "STAGA complex 65 subunit gamma / SAGA complex subunit Spt7" signatures; DIOPT ortholog list includes human *SUPT7L* plus zebrafish and *Xenopus tropicalis* orthologs (https://flybase.org/reports/FBgn0030874).
  - *Saccharomyces cerevisiae* (Taxon 4932) — **SPT7**, the founding SAGA subunit; SUPT7L's histone H2A fold domain is similar to that of yeast SPT7, and comparative tables place Spt7 in the core structural module across *S. cerevisiae*, *S. pombe*, and *D. melanogaster* with SUPT7L as the human counterpart ("Sharing the SAGA", https://pmc.ncbi.nlm.nih.gov/articles/PMC5660625/).
  - *Cryptococcus neoformans* — *SPT7* deletion impairs stress adaptation and virulence (https://pmc.ncbi.nlm.nih.gov/articles/PMC12844337/). **Caveat flagged:** that paper's text, as surfaced in search, refers to "the *H. pombe* ortholog SUPT7L", which appears to be a typographical error (SUPT7L is the human gene); I have not verified the passage and am not relying on it.
- **Breed (VBO):** not applicable — no breed-associated disease. No VBO identifier.
- **Natural disease in other species:** **none reported.** I found **no OMIA entry** for *SUPT7L* or for a comparable progeroid-lipodystrophy phenotype in companion animals, livestock, or wildlife. No VetCompass or veterinary-registry signal. **Veterinary relevance: none established.**
- **Comparative pathology:** no naturally occurring animal counterpart to compare. The only cross-species phenotype information is engineered (see §15), and the mouse heterozygote findings (decreased total body fat, decreased body weight, cataract) are a striking partial echo of the human phenotype — see below.
- **Evolutionary conservation of the mechanism:** high at the level of complex architecture. The histone-fold-domain core of SAGA and the Spt7↔SUPT7L/Taf10↔TAF10 pairing are conserved from yeast to human (yeast SAGA structure, Mol Cell 2025, https://www.cell.com/molecular-cell/fulltext/S1097-2765(25)00866-4; human SAGA cryo-EM, Cell Discovery 2022, https://www.nature.com/articles/s41421-022-00489-w; human SAGA structure preprint, https://www.biorxiv.org/content/10.1101/2021.02.08.430339v1.full). Note that human SAGA differs from yeast in how the TRRAP module attaches, with SUPT7L positioning implicated — so conservation of the subunit does **not** guarantee conservation of all its interactions.
- **Zoonotic potential / cross-species transmission:** not applicable (non-infectious genetic disorder).

---

## 15. Model Organisms

### Models used in the primary FZPS paper
- **Patient-derived primary dermal fibroblasts** (index patient II-1 vs unaffected-donor controls) — the main human cellular model. Recapitulates: absent SUPT7L protein, altered STAGA-subunit levels (SUPT3H and TAF10 increased, P<0.01 and P<0.001), DNA-repair/replication/cell-cycle transcriptional downregulation, ~1.9-fold increase in cells with >6 γH2AX foci (~37% vs ~19%, P<0.0001), and rescue by wild-type SUPT7L (~95% reduction in damaged cells).
- **CRISPR-Cas9 *SUPT7L*-knockout HeLa** (parental HeLa EM2-11th, PMID 19264799; KO clone carries **c.226delC**, a single-nucleotide deletion 4 bp upstream of the PAM causing frameshift and premature stop). Built explicitly because *"Due to the lack of a second proband"* no second patient line existed. Recapitulates: ~2.7-fold increase in cells with >6 γH2AX foci (~51% vs ~19%, P<0.0001), rescued 81% by wild-type SUPT7L. **Does not** reproduce the SUPT3H/TAF10 upregulation seen in patient fibroblasts — a genuine discordance between the two systems that should be recorded rather than averaged away.
- **No mouse, zebrafish, Drosophila, C. elegans, yeast, organoid, or iPSC model of FZPS was generated.** No induced (drug/surgical/environmental) model exists. No humanized model exists. **No in vivo model of this disease exists at all** — this is the single largest resource gap.

### Existing mouse resources for *Supt7l* (not made for FZPS, but directly repurposable)
From IMPC (https://www.mousephenotype.org/data/genes/MGI:1919445; data retrieved via the IMPC Solr API) and MGI:

**Alleles available:** *Supt7l^tm1a(EUCOMM)Wtsi^* (MGI:4432224, knockout-first conditional-ready, Wellcome Trust Sanger Institute / EUCOMM; mice produced, phenotyping complete); a *tm1e* targeted non-conditional ES-cell allele; endonuclease-mediated alleles em1 (Shanghai Model Organisms Center) and em1/em6 (GemPharmatech). MGI lists **19 alleles total** (2 targeted, 9 gene-trapped, 3 endonuclease-mediated, 2 chemically induced, 2 radiation-induced, 1 spontaneous, 5 genomic mutations) and **18 strains/lines available via IMSR**.

**IMPC significant phenotypes — all seven records are from *heterozygous* C57BL/6N *Supt7l^tm1a^*/+ mice, MGP pipeline, "Early adult" life stage:**

| MP term | MP ID | Procedure / parameter | Sex | p-value |
|---|---|---|---|---|
| **decreased total body fat amount** | MP:0010025 | DEXA / Fat Mass | male | 3.73×10⁻⁶ |
| **decreased body weight** | MP:0001262 | Heart Dissection / Body Weight | male | 2.97×10⁻⁵ |
| decreased body weight | MP:0001262 | Grip Strength / Body weight | male | 1.71×10⁻⁶ |
| decreased body weight | MP:0001262 | Hot Plate / Body Weight | male | 7.93×10⁻⁶ |
| **cataract** | MP:0001304 | Slit Lamp / lens opacity | not considered | 3.17×10⁻⁵ |
| **abnormal lens morphology** | MP:0001303 | Slit Lamp / lens | not considered | 3.31×10⁻⁵ |
| **abnormal hair texture** | MP:0002074 | Dysmorphology / Coat texture | female | 3.72×10⁻⁷ |

MGI annotates four phenotypes from this allele/background (reference **J:175295**, no PMID displayed): abnormal hair texture (MP:0002074), decreased body weight (MP:0001262), **decreased circulating alkaline phosphatase level (MP:0002966)**, decreased total body fat amount (MP:0010025). Note the two resources are not identical — MGI has the alkaline phosphatase call that IMPC's genotype-phenotype records lack, and IMPC has the cataract/lens calls that MGI's four omit. Both discrepancies are reported rather than reconciled.

IMPC physiological-system summary: **19 of 24 systems tested**; significantly impacted systems are **Vision/eye, Integument, Adipose tissue, Growth/size/body region**; 15 systems showed no significant impact; 5 untested (the page does not name which).

**Phenotype recapitulation — and the striking part.** Even in **heterozygotes**, mouse *Supt7l* loss produces **decreased total body fat, decreased body weight, cataract/abnormal lens morphology, and abnormal hair texture**. These map remarkably well onto four core human features: **generalized lipodystrophy (HP:0009064), growth failure (HP:0001511/HP:0001518), congenital cataract (HP:0000519), and sparse hair (HP:0008070)**. **This is a genuinely important cross-species convergence that, to my knowledge, has not been drawn in the published FZPS literature** — the FZPS paper performed no mouse work and does not cite IMPC. I am flagging it as **my own cross-database observation (model inference from retrieved IMPC/MGI annotations), not a published finding**, and it is the strongest available independent support for *SUPT7L* as the causal gene for a lipodystrophy-with-cataract phenotype. It is also a concrete, cheap next experiment: the tm1a line already exists and is IMSR-available.

**Model limitations and unresolved questions:**
- **Homozygous viability is unknown from the sources I could read.** The IMPC viability-data link did not render, the IMPC genotype-phenotype API returned no viability call, and MGI does not state it. **Every reported phenotype above is heterozygous**, which means the homozygous (i.e. genotype-matched to the human disease) mouse phenotype has either not been reported or not been achieved — and the absence of homozygous calls alongside GeneBe's CRISPR-essentiality flag ("E", indispensability 0.956) raises, without establishing, the possibility of homozygous lethality. **Do not record this as "homozygous lethal"; record it as "not determined in retrieved sources."**
- Neither existing model system addresses **adipose tissue or adipocyte differentiation directly** in a disease context; no *Supt7l* conditional adipose knockout has been reported.
- Neither addresses **neurodevelopment**, the most disabling human feature.
- HeLa is aneuploid, HPV-integrated, and has altered MYC expression (the paper cites Shen 2017, PMID 28470669, on HeLa HPV insertion and MYC) — a poor background for interpreting MYC-network claims.
- Mouse heterozygote findings are from a single background (C57BL/6N) and a single allele.

**Research applications now open:** homozygous and adipose-conditional *Supt7l* mouse models; patient-fibroblast iPSC reprogramming with directed adipocyte differentiation (to test the step-12 adipogenesis hypothesis); co-immunoprecipitation/structural work to test whether SUPT7L loss actually disassembles STAGA (the paper's untested central assumption); genotoxic-challenge and senescence assays on patient fibroblasts (to test the genome-instability→progeria bridge); DNA-methylation episignature discovery; and ASO-mediated splice correction of c.80G>A as proof of principle.

**Resources:** MGI (https://www.informatics.jax.org/marker/MGI:1919445), IMPC (https://www.mousephenotype.org/data/genes/MGI:1919445), IMSR (18 strains/lines), EUCOMM/Wellcome Sanger for tm1a, RGD (rat, RGD:1562206), ZFIN (zebrafish, ZDB-GENE-050227-17), FlyBase (*Spt7*, FBgn0030874), Cellosaurus for HeLa (CVCL_0030 — ⚠ CURIE not verified in this session).

---

## Summary of what is retrievable vs. absent, for the KB record

**Well supported (single-patient human evidence + functional work, PMID 38592547):** AR inheritance; two specific *SUPT7L* variants with RNA-level proof of functional nullity; complete absence of SUPT7L protein in patient fibroblasts; 29 HPO-annotated clinical features; demonstrated DNA-damage accumulation with rescue by wild-type cDNA; demonstrated transcriptional downregulation of DNA repair/replication/cell cycle gene sets.

**Supported at gene/complex level but not in FZPS patients:** SUPT7L's identity as an HFD core subunit of SAGA pairing with TAF10; STAGA's documented links to splicing (SAP130) and DNA repair (DDB1) from Martinez 2001 (PMID 11564863); GCN5/KAT2A's role in adipogenesis; mouse heterozygous decreased body fat / cataract / sparse-coat phenotypes.

**Asserted but not demonstrated (label as hypothesis in the KB):** STAGA complex disassembly (no co-IP); MYC-network disruption causing mitotic errors (no cell-cycle assay); genome instability causing the progeroid phenotype (no senescence assay); adipose-selective cryptic splice usage (AbSplice prediction only, score 0.04).

**Absent entirely — record as gaps, not as negatives:** prevalence/incidence; penetrance and expressivity estimates; natural history beyond 6 years; survival/mortality; any QoL measurement; insulin-resistance/diabetes status; hepatic histology; cancer risk; any treatment trial, treatment response or adverse-event data; any screening or prevention program; ICD/MeSH/SNOMED coding; Orphanet status (unresolved due to fetch block, not confirmed absent); in vivo disease model; any naturally occurring animal disease; proteomic, metabolomic, lipidomic, epigenomic, single-cell, spatial, or multi-omic data.

**Sources:**
- [Kopp et al. 2024, Hum Genet 143(5):683–694, PMID 38592547 (PMC11098864)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11098864/)
- [Springer record, DOI 10.1007/s00439-024-02669-y](https://link.springer.com/article/10.1007/s00439-024-02669-y)
- [MPG.PuRe record for the same paper](https://pure.mpg.de/pubman/faces/ViewItemOverviewPage.jsp?itemId=item_3628955_2)
- [UniProt O94864 (ST65G_HUMAN), REST flat file](https://rest.uniprot.org/uniprotkb/O94864.txt)
- [NCBI MedGen UID 1876447 / C6012706, Fischer-Zirnsak progeroid syndrome](https://www.ncbi.nlm.nih.gov/medgen/?term=621130)
- [Monarch Initiative API, MONDO:0700301 entity and phenotype associations](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0700301)
- [gnomAD GraphQL API, SUPT7L constraint (ENSG00000119760)](https://gnomad.broadinstitute.org/gene/ENSG00000119760?dataset=gnomad_r4)
- [GeneBe, SUPT7L hg38 gene page (gnomAD r2.1 table, ClinVar counts, GenCC)](https://genebe.net/gene/hg38/SUPT7L)
- [GenCC, SUPT7L (HGNC:30632) gene–disease validity](https://thegencc.org/genes/HGNC:30632)
- [NCBI E-utilities: ClinVar, Gene 9913, and PubMed queries for SUPT7L](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=SUPT7L&retmax=100&retmode=json)
- [MGI marker detail, Supt7l MGI:1919445](https://www.informatics.jax.org/marker/MGI:1919445)
- [MGI phenotype annotations, Supt7l](https://www.informatics.jax.org/marker/phenotypes/MGI:1919445)
- [IMPC gene page, Supt7l MGI:1919445](https://www.mousephenotype.org/data/genes/MGI:1919445)
- [Human Protein Atlas, ENSG00000119760-SUPT7L](https://www.proteinatlas.org/ENSG00000119760-SUPT7L)
- [OMIM 621130 entry (fetch blocked, 403 — listed for reference only)](https://www.omim.org/entry/621130)
- [OMIM 612762, SUPT7L gene entry (fetch blocked, 403)](https://omim.org/entry/612762)
- [MalaCards, Fischer-Zirnsak Progeroid Syndrome (fetch blocked, 403)](https://www.malacards.org/card/fischer_zirnsak_progeroid_syndrome)
- [PanelApp VCGS test instance, SUPT7L entry](https://panelapp-test.vcgs.org.au/panels/130/gene/SUPT7L/)
- [Martinez et al. 2001, Mol Cell Biol, human STAGA complex, PMID 11564863](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=11564863&rettype=abstract&retmode=text)
- [Kornak et al. 2022, Genet Med, BUD13 alternative splicing, PMID 35670808](https://pubmed.ncbi.nlm.nih.gov/35670808/)
- [Lessel et al. 2018, Hum Genet, POLR3A/PYCR1 in WDRTS-like syndrome, PMID 30450527](https://pubmed.ncbi.nlm.nih.gov/30450527/)
- [Jéru 2021, Presse Med, Genetics of lipodystrophy syndromes, PMID 34562561](https://pubmed.ncbi.nlm.nih.gov/34562561/)
- [Lessel & Kubisch 2019, Dtsch Arztebl Int, hereditary premature aging syndromes, PMID 31452499](https://pubmed.ncbi.nlm.nih.gov/31452499/)
- [Brown et al. 2016, JCEM, lipodystrophy multi-society practice guideline](https://www.eurospe.org/wp-content/uploads/2022/12/the-diagnosis-and-management-of-lipodystrophy-syndromes-a-multi-society-practice-guideline-1.pdf)
- [Clinical guidance for lipodystrophy syndromes, 2025](https://link.springer.com/article/10.1007/s11892-025-01603-4)
- [Cryo-EM structure of human SAGA transcriptional coactivator complex, Cell Discovery 2022](https://www.nature.com/articles/s41421-022-00489-w)
- [Structure of the human SAGA coactivator complex (preprint)](https://www.biorxiv.org/content/10.1101/2021.02.08.430339v1.full)
- [Structure of the SAGA complex including the HAT module, Mol Cell 2025](https://www.cell.com/molecular-cell/fulltext/S1097-2765(25)00866-4)
- [Sharing the SAGA (review)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5660625/)
- [KAT tales: functions of Gcn5 and PCAF in SAGA and ATAC, JBC](https://www.jbc.org/article/S0021-9258(24)02245-2/fulltext)
- [Adipose-specific Kat2a knockdown and lipid metabolism](https://pmc.ncbi.nlm.nih.gov/articles/PMC13804963/)
- [KAT module of SAGA in MYCN-amplified neuroblastoma, Science Advances 2024](https://www.science.org/doi/10.1126/sciadv.adm9449)
- [ZFIN zebrafish supt7l](https://zfin.org/ZDB-GENE-050227-17)
- [FlyBase Dmel\Spt7, FBgn0030874](https://flybase.org/reports/FBgn0030874)
- [RGD rat Supt7l](https://rgd.mcw.edu/rgdweb/report/gene/main.html?id=1562206)
- [Orphanet, Wiedemann-Rautenstrauch syndrome (ORPHA 3455)](https://www.orpha.net/en/disease/detail/3455)
- [GeneReviews, SLC25A24 Fontaine Progeroid Syndrome](https://www.ncbi.nlm.nih.gov/books/NBK581082/)
- [POLR3B variants in Wiedemann-Rautenstrauch syndrome](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8296688/)
- [Endotext, Lipodystrophy Syndromes: Presentation and Treatment (fetch blocked by CAPTCHA)](https://www.ncbi.nlm.nih.gov/books/NBK513130/)
- [Spt7 deletion in Cryptococcus neoformans](https://pmc.ncbi.nlm.nih.gov/articles/PMC12844337/)
- [EBI GWAS Catalog, SUPT7L](https://www.ebi.ac.uk/gwas/genes/SUPT7L)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 74 |
| Resolved | 74 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 74 |
| On topic | 19 |
| Off topic | 2 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:9331371` (1 mention) - The largest subunit of human RNA polymerase III is closely related to the largest subunit of yeast and trypanosome RNA polymerase III.
  - shared terms: genetic, protein
- `PMID:20644199` (1 mention) - The Genome Analysis Toolkit: a MapReduce framework for analyzing next-generation DNA sequencing data.
  - shared terms: genetic

Weighed against this report's own most characteristic terms: `supt7l`, `gene`, `lipodystrophy`, `phenotype`, `progeroid`, `syndrome`, `disease`, `fzps`, `patient`, `variant`, `complex`, `staga`, `read`, `genetic`, `protein`, `cataract`, `generalized`, `disorder`, `fibroblast`, `list`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 92 |
| Resolved | 76 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 0 |
| Unverifiable | 15 |
| Terms whose name was checked | 10 |
| Terms named correctly | 7 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 3 |

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `RO:0004003` (3 mentions) - RO does not contain this term

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000519` (4 mentions) - the report calls it "Eye / lens**: congenital cataract"; HP calls it **Developmental cataract**, and lists "Congenital cataract" among its other names
- `HP:0001698` (3 mentions) - the report calls it "Pericardium**: slight pericardial effusion"; HP calls it **Pericardial effusion**
- `HP:0010648` (3 mentions) - the report calls it "Skin / dermis**: dermal translucency, thinned skin"; HP calls it **Dermal translucency**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `PubMed:38592547` - called "Kopp et al., Hum Genet 2024", "verbatim"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `MGI`, `Chr5`, `PubMed`, `MIM`, `OMIM`, `GARD`, `UMLS`, `GENCC`, `RGD`.