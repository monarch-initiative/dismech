---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T08:12:57.809930'
end_time: '2026-12-26T08:17:06.903433'
duration_seconds: 249.09
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Hearing Loss Autosomal Recessive 122
  mondo_id: MONDO:0958228
  category: Mendelian
  causal_genes: TMTC4
  omim_id: OMIM:620714
  synonyms: DFNB122; deafness, autosomal recessive 122; autosomal recessive nonsyndromic
    deafness 122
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
  web_search_requests: 2
  num_turns: 13
  total_cost_usd: 0.955712465
  session_id: 9f89deb9-c69b-4928-955b-a47d2030a4c9
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 96
  retrieval_calls: 94
  assistant_text_blocks: 1
citation_count: 15
reference_validation:
  total_references: 10
  verified: 8
  not_found: 0
  unverifiable: 2
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 4
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:37943620
  relevance_assessed: 8
  on_topic: 4
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 47
  verified: 42
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 39
  labels_matching: 38
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0958228
    reported_labels:
    - if available
    - hearing loss, autosomal recessive 122
    ontology_label: hearing loss, autosomal recessive 122
  not_configured: 4
  not_configured_terms:
  - OMIM:620714
  - DOID:0070669
  - MGI:1921050
  - MGI:8210905
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hearing Loss Autosomal Recessive 122
- **MONDO ID:** MONDO:0958228 (if available)
- **Causal gene(s):** TMTC4
- **OMIM:** OMIM:620714
- **Synonyms:** DFNB122; deafness, autosomal recessive 122; autosomal recessive nonsyndromic deafness 122
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hearing Loss Autosomal Recessive 122** covering all of the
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

# Hearing Loss, Autosomal Recessive 122 (DFNB122; caused by *TMTC4*): Research Report

**How I read the request.** This report covers MONDO:0958228 (hearing loss, autosomal recessive 122), which is OMIM:620714. Its causal gene is ***TMTC4***, HGNC:25904 (*TMTC4*). The gene is at 13q32.3 and its NCBI Gene ID is 84899. All gene, disease and variant facts below refer to *TMTC4*.

**Retrieval limits.**
- I could not read OMIM (HTTP 403), NCBI Gene, the ClinVar web pages, ZFIN, or gnomAD (CAPTCHA or bot checks).
- Some figure and table data in the two main papers could not be read: audiogram values, gnomAD and REVEL numbers.
- Wherever this left a section without retrieved evidence, I say so.
- The whole evidence base is one human family and two mouse papers from the same group.

---

## 1. Disease Information

**Overview.** DFNB122 is an autosomal recessive, nonsyndromic, progressive sensorineural hearing loss. It is caused by biallelic (compound heterozygous) variants in *TMTC4*. The gene encodes an endoplasmic reticulum (ER) protein O-mannosyltransferase that also regulates the unfolded protein response (UPR).
- MedGen, drawing on OMIM, describes "postnatal onset of nonsyndromic sensorineural hearing loss, leading to deafness by the second or third decade". It notes variable severity, high frequencies affected first, and that noise exposure may speed progression ([MedGen C5935576](https://www.ncbi.nlm.nih.gov/medgen/C5935576)).
- UniProt Q5T4D3 describes the disease as "adult-onset progressive, sensorineural hearing loss", citing PMID 37943620 ([UniProt](https://rest.uniprot.org/uniprotkb/search?query=gene:TMTC4+AND+organism_id:9606)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0958228 (hearing loss, autosomal recessive 122). Parent grouping: MONDO:0019497 (nonsyndromic genetic hearing loss) |
| OMIM (phenotype) | 620714 |
| OMIM (gene) | 618203, per [Alliance](https://www.alliancegenome.org/api/gene/HGNC:25904) |
| MedGen | C5935576 |
| Disease Ontology | DOID:0070669, "autosomal recessive nonsyndromic deafness 122" ([MGI disease page](https://www.informatics.jax.org/disease/OMIM:620714)) |
| Orphanet, ICD-10, ICD-11, MeSH | No DFNB122-specific code retrieved. It would fall under generic codes for nonsyndromic/sensorineural hearing loss. |

**Synonyms:** DFNB122; deafness, autosomal recessive 122; autosomal recessive nonsyndromic deafness 122.

**Source of the information:** The disease-level resources (OMIM, MedGen, UniProt, DOID) are all built from a single published family. That family's two affected siblings are described individually in PMID 37943620.

## 2. Etiology

**Causal factors**
- The cause is genetic: biallelic loss or dysfunction of *TMTC4*. The DOID definition reads "...has_material_basis_in compound heterozygous mutation in the TMTC4 gene on chromosome 13q32" ([MGI/DOID](https://www.informatics.jax.org/disease/OMIM:620714)).
- The mechanism is ER Ca²⁺ dysregulation leading to a heightened UPR and apoptosis in cochlear hair cells. This is shown in mice; in human cells there is supporting evidence only (Section 6).

**Genetic risk factors**
- The known risk factors are the compound heterozygous *TMTC4* variants c.547G>A (p.Glu183Lys) and c.575C>T (p.Ala192Val), found in a Korean family (Li et al. 2023, JCI Insight, PMID 37943620, doi:10.1172/jci.insight.172665).
- There are no GWAS or modifier-locus data.

**Environmental risk factor: noise**
- The more severely affected brother "had greater noise-exposure history, working for a large amusement park as a field worker". The authors propose "a synergistic effect" between noise and UPR hypersensitivity (PMID 37943620).
- Both patients' audiograms show a "noise-induced notch at 2 kHz".
- In wild-type mice, noise itself activates the cochlear UPR. Chop, S-XBP1, BiP and caspase 3 mRNA all rose 2 h after noise exposure (Li et al. 2018, J Clin Invest, PMID 30188326, doi:10.1172/JCI97498).

**Protective factors**
- No genetic protective factors are known.
- Experimental only, in mice: the integrated stress response inhibitor ISRIB, CHEBI:232338 (ISRIB), reduced noise-induced hearing loss in wild-type mice. Genetic deletion of *Chop* (*Ddit3*) partly rescued hearing in *Tmtc4*-KO mice (PMID 30188326).
- Avoiding noise is a plausible protective measure, but it has not been tested in patients.

**Gene–environment interaction**
- The proposed interaction is that *TMTC4* deficiency makes cells hypersensitive to UPR activation, and noise is a UPR-inducing stressor.
- In humans this is an inference from one patient's history (PMID 37943620). The noise–UPR link itself is demonstrated in mice (PMID 30188326).
- No CTD or other GxE database entries were retrieved.

## 3. Phenotypes

| Phenotype | HPO term | Details and evidence |
|---|---|---|
| Sensorineural hearing loss (core feature) | HP:0000407 (Sensorineural hearing impairment) | Present in 2 of 2 affected individuals (100%). Nonsyndromic (PMID 37943620; MedGen). |
| Progressive course | HP:0000408 (Progressive sensorineural hearing impairment) | Both siblings had "progressive sensorineural hearing loss… to different degrees" (PMID 37943620). |
| Bilateral involvement | HP:0008619 (Bilateral sensorineural hearing impairment) | The proband "presented with bilateral profound SNHL, while his older sister (F/28) had bilateral moderate midfrequency SNHL" (PMID 37943620). |
| High-frequency-predominant loss | No exact HPO term found in OLS | Audiograms show "high-frequency–predominant sensorineural hearing loss" (PMID 37943620). Per MedGen, high frequencies are affected first and loss then spreads to all frequencies. |
| Mid-frequency loss / 2-kHz notch | HP:0012781 (Mid-frequency hearing loss) | The sister had moderate mid-frequency SNHL, and both siblings had a 2-kHz notch. |
| Severity range | HP:0012715 (Profound hearing impairment) in the brother; HP:0012713 (Moderate hearing impairment) in the sister | Expressivity varies within the family: HP:0003828 (Variable expressivity). |
| Onset | HP:0003581 (Adult onset), per the abstract and UniProt | MedGen/OMIM say "postnatal" onset with deafness by the 2nd–3rd decade, which also fits HP:0003621 (Juvenile onset). Exact onset ages are not reported. The siblings were 25 and 28 years old at study. |

- **Not reported:** vestibular symptoms, tinnitus, and syndromic features were not described in the text I could read.
- **Laboratory finding (research only):** patient lymphoblastoid cells show a raised CHOP/S-XBP1 mRNA ratio after thapsigargin, CHEBI:9516 (thapsigargin). This is not a clinical test.
- **Quality of life:** no disease-specific data. Progressive hearing loss in adulthood would be expected to affect communication and work, but this has not been measured for DFNB122.

## 4. Genetic and Molecular Information

**Causal gene:** *TMTC4*, HGNC:25904 (*TMTC4*).
- Name: transmembrane O-mannosyltransferase targeting cadherins 4. Previous name: transmembrane and tetratricopeptide repeat containing 4. Aliases: FLJ14624, FLJ22153, DFNB122.
- Location: 13q32.3 (GRCh38 chr13:100,603,625–100,675,633, minus strand). Ensembl ENSG00000125247.
- Mouse ortholog: MGI:1921050.
- Sources: [HGNC](https://rest.genenames.org/fetch/symbol/TMTC4), [Alliance](https://www.alliancegenome.org/api/gene/HGNC:25904).

**Protein:** UniProt Q5T4D3, "Protein O-mannosyl-transferase TMTC4 (EC 2.4.1.109)", 741 amino acids.
- It is a multi-pass membrane protein of the ER.
- It "transfers mannosyl residues to the hydroxyl group of serine or threonine residues", citing PMID 28973932.
- GO annotations: GO:0005783 (endoplasmic reticulum), GO:0004169 (dolichyl-phosphate-mannose-protein mannosyltransferase activity), GO:0035269 (protein O-linked glycosylation via mannose), GO:0030968 (endoplasmic reticulum unfolded protein response), GO:0051117 (ATPase binding).

**Pathogenic variants (germline, compound heterozygous)**

| Variant | Type | CADD phred | Notes |
|---|---|---|---|
| c.547G>A, p.Glu183Lys (E183K) | Missense | 27.00 | Segregates with disease |
| c.575C>T, p.Ala192Val (A192V) | Missense | 31.00 | Segregates with disease. The paper has an "A192K" typo in places. |

- Source: PMID 37943620. The reference transcript is not named in the readable text.
- **ACMG/AMP:** the authors call both variants "likely pathogenic" using REVEL and CADD.
- **Gene–disease validity:** the authors' own ClinGen SOP v9 score is "moderate". They state that "additional families… would need to be identified".
- **ClinVar:** I could not retrieve a ClinVar classification for either variant. The only pathogenic ClinVar records found that span *TMTC4* are large 13q deletions, which are not specific to this disease.
- **Allele frequency:** the variants passed an exome filter of MAF < 0.005, but the exact gnomAD values sit in Table 1, which was not readable. dbSNP did not return a record for E183K.
- **Functional consequence:** both variants raised the baseline CHOP/S-XBP1 ratio when knocked in homozygously in HEK cells (P < 0.001). After thapsigargin, E183K increased the ratio further while A192V decreased it, so "each variant affected thapsigargin-induced UPR activation in different ways" (PMID 37943620). The mouse KO phenotype supports loss of function, but no direct enzymatic assay of the variants was reported.

**Not reported:** modifier genes, epigenetic data, or disease-specific chromosomal abnormalities. Large 13q31–q34 deletions in ClinVar include *TMTC4* but are not linked to DFNB122.

**Related genes:**
- The TMTC1–4 family is "imperative for cdh and pcdh O-Man glycosylation" (Larsen et al. 2017, PNAS, PMID 28973932).
- *TMTC3* deficiency causes cobblestone lissencephaly (same paper).
- TMTC3 contributes to E-cadherin O-mannosylation (Graham et al. 2020, Mol Biol Cell, PMID 31851597).
- A *TMTC2* missense variant has been linked to SNHL, as cited within PMID 30188326.

## 5. Environmental Information

- **Noise exposure** is the only environmental factor with evidence (Section 2). No toxins, ototoxic drugs, or infectious agents have been linked specifically to DFNB122.
- **Lifestyle factors** beyond noise have no data.
- **Infectious agents:** not applicable.

## 6. Mechanism and Pathophysiology

**Causal chain** (M = shown in mice or cells; H = human evidence; I = inference)

1. Biallelic *TMTC4* missense variants (H) or deletion (M) **lead to** loss or alteration of TMTC4 function in the ER. TMTC4 is an ER-resident O-mannosyltransferase (PMIDs 28973932, 33436046).
2. **Branch A, Ca²⁺ handling (M):** TMTC4 binds SERCA2B and calnexin. Its loss **results in** impaired ER Ca²⁺ reuptake in cochlear cultures: spontaneous Ca²⁺ transients become more frequent, larger, and slower to decay, a thapsigargin-like effect (PMID 30188326).
   **Branch B, glycosylation (I):** loss of cadherin/protocadherin O-mannosylation, possibly including the tip-link protein CDH23, may compromise hair cell maintenance. The authors propose this but have not shown it in the cochlea (PMIDs 37943620, 30188326).
3. ER Ca²⁺ dysregulation **leads to** an exaggerated UPR across all three arms (M; supported in human cells). In KO fibroblasts and cochlear explants, thapsigargin induced more Chop (PERK arm), S-XBP1 (IRE1 arm) and BiP (ATF6 arm). At baseline, 29.9% of KO fibroblasts were Chop-high versus 0.5% of wild-type (PMID 30188326). Patient lymphoblastoid cells show a raised CHOP/S-XBP1 ratio, which correlated with pure-tone average (R² = 0.94, but n = 4) (PMID 37943620).
4. Pro-apoptotic UPR signaling **leads to** hair cell apoptosis (M). Markers: Chop, DR5, cleaved caspase 8 and caspase 3. *Chop* deletion partly rescues hearing (PMID 30188326).
5. Hair cell dysfunction and loss **result in** progressive SNHL (M, H):
   - Constitutive KO: outer hair cells (OHCs) are lost first, then inner hair cells (IHCs), starting at the cochlear base, followed by supporting cell and spiral ganglion degeneration.
   - Hair-cell-specific KO: DPOAEs and ABRs are lost first, while hair cells survive until P30 and are only partly lost by P45. Function therefore fails before the cells die (PMID 37943620).
6. Noise acts as an additional UPR trigger and **probably speeds** progression (I in humans; noise-induced UPR shown in mice).

**Pathways and processes** (GO terms):
- GO:0030968 (endoplasmic reticulum unfolded protein response)
- GO:0036499 (PERK-mediated unfolded protein response)
- GO:0070059 (intrinsic apoptotic signaling pathway in response to endoplasmic reticulum stress)
- GO:0032469 (endoplasmic reticulum calcium ion homeostasis)
- GO:0140467 (integrated stress response signaling)
- GO:0035269 (protein O-linked glycosylation via mannose)
- GO:0007605 (sensory perception of sound)

**Upstream vs downstream:** loss of TMTC4 and ER Ca²⁺ imbalance are upstream. UPR/CHOP-driven apoptosis and hair cell loss are downstream.

**Cell types:**
- CL:0000855 (sensory hair cell), the primary and cell-autonomous site: a Myo15-Cre conditional KO is sufficient to cause deafness, while a supporting-cell (Prox1-CreER) KO had no effect by P45 (PMID 37943620).
- CL:0000601 (cochlear outer hair cell)
- CL:0000589 (cochlear inner hair cell)
- CL:0000630 (supporting cell), CL:0011113 (spiral ganglion neuron): secondary degeneration in the constitutive KO.

**Immune, metabolic, omics, and single-cell data:** none reported for this disease. Compensatory upregulation of *Tmtc1–3* mRNA was seen in KO cochleae (PMID 30188326).

## 7. Anatomical Structures Affected

- **Organs:** UBERON:0001846 (internal ear) and UBERON:0001844 (cochlea). The disease is nonsyndromic, affecting only the auditory system.
- **Tissue:** UBERON:0002227 (spiral organ of cochlea).
  - Tmtc4 expression is highest in the stria vascularis, UBERON:0002282 (stria vascularis of cochlear duct), the spiral ligament, UBERON:0006725 (spiral ligament), and the organ of Corti.
  - Expression is lower in the spiral ganglion, UBERON:0000395 (cochlear ganglion) (PMID 30188326, mouse β-gal reporter).
- **Cells:** hair cells (OHCs and IHCs) and supporting cells (Section 6).
- **Subcellular:** ER, GO:0005783 (endoplasmic reticulum). TMTC4-Myc overlaps SERCA2B by 89% and GRP94 by 87%, but the Golgi marker GM130 by only 29% (PMID 30188326).
- **Lateralization:** bilateral in both patients. In mice, cochlear involvement goes from base to apex.

## 8. Temporal Development

- **Onset:** postnatal. OMIM/MedGen give deafness by the 2nd–3rd decade, while the paper's abstract says "adult-onset". Onset is insidious.
- **Progression:** progressive. The brother reached profound loss by age 25 and the sister had moderate loss at 28. No staging system or longitudinal natural-history data exist.
- **Mouse course:** hearing is normal at P13, followed by rapid loss and profound deafness by P23–26, in both the constitutive and conditional KO (PMIDs 30188326, 37943620).
- **Remission:** none reported.
- **Possible treatment window (inference from mice):** in the conditional KO, hair cells survive after function is lost, which leaves a window between dysfunction and cell death in which a UPR-targeting therapy might work. Noise avoidance throughout life is also a reasonable precaution (inference).

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance). The "three-generation pedigree [is] consistent with autosomal recessive inheritance pattern". Each parent and the unaffected sibling carries one variant (PMID 37943620).
- **Penetrance:** both compound heterozygotes are affected, but n = 2 is too few to estimate penetrance. Heterozygous carriers were unaffected.
- **Expressivity:** variable (moderate vs profound), possibly modified by noise.
- **Anticipation and mosaicism:** not applicable or not reported.
- **Founder effects and consanguinity:** not reported. The family is non-consanguineous with compound heterozygous variants.
- **Epidemiology:** one family (Korean, recruited at Seoul National University Bundang Hospital) with 2 affected siblings, 1 male and 1 female. Prevalence, incidence, and carrier frequency are unknown.
- A large 2025 PNAS cohort from the Maghreb and Jordan (PMID 41359850, 450 patients) did not mention *TMTC4* in its abstract.

## 10. Diagnostics

- **Clinical tests:**
  - Pure-tone audiometry, NCIT:C38036 (Audiometric Test). Expect bilateral, high-frequency-predominant SNHL, possibly with a 2-kHz notch.
  - ABR and OAE testing (DPOAEs fail early in mice).
  - Imaging was not reported. In nonsyndromic SNHL, CT or MRI is mainly used to exclude other causes.
- **Genetic testing:**
  - Exome sequencing, NCIT:C101295 (Whole Exome Sequencing), identified the variants. In the proband, 92,080 variants were filtered to 8 candidates in 4 genes (*TMTC4, ATAD3A, MCM3AP, MDGA1*), and only *TMTC4* survived segregation (PMID 37943620).
  - NCBI GTR lists sequencing, deletion/duplication, and targeted-variant tests for this condition ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5935576)).
  - I could not confirm whether *TMTC4* is on commercial hearing-loss panels. Exome or genome sequencing is the most reliable way to capture it.
  - CMA, karyotype, FISH, mtDNA, and repeat testing are not relevant except to rule out other causes.
- **Research biomarker:** the CHOP/S-XBP1 ratio in lymphoblastoid cells after thapsigargin. This is not clinically validated.
- **Differential diagnosis:**
  - Other progressive autosomal recessive and dominant nonsyndromic hearing loss genes.
  - Noise-induced hearing loss.
  - Age-related hearing loss.
  - Syndromic hearing loss, such as Usher syndrome (look for retinal involvement).
- **Screening:** newborn hearing screening is likely normal because onset is postnatal (inference from mouse and clinical onset data). Carrier and cascade testing are possible once the familial variants are known.

## 11. Outcome and Prognosis

- **Life expectancy:** no effect is expected, since the disease is nonsyndromic. There are no mortality data.
- **Morbidity:** progressive hearing loss, which can reach profound loss by the 2nd–3rd decade (MedGen).
- **Prognostic factors:** noise exposure (proposed). Recovery of lost hearing is not expected.
- **Biomarkers and quality-of-life data:** none validated.

## 12. Treatment

- **No disease-specific therapy exists.** Management is the same as for other progressive SNHL (standard practice, not studied in DFNB122):
  - Hearing aids, NCIT:C183182 (Hearing Aid).
  - Cochlear implant for severe-to-profound loss, NCIT:C157820 (Cochlear Implant). Implants might work well because the primary lesion is in hair cells rather than the nerve. This is an inference; spiral ganglion degeneration did occur in the constitutive KO mouse.
  - Speech and communication rehabilitation.
- **Experimental (mouse only):**
  - ISRIB (CHEBI:232338) given intraperitoneally before noise reduced ABR threshold shifts at days 1, 7, and 14 and reduced OHC loss in wild-type mice (PMID 30188326). It was not tested in *Tmtc4*-KO mice.
  - *Chop* knockout partly rescued *Tmtc4*-KO hearing.
  - The authors propose the conditional KO for "subsequent rescue by targeting the UPR in hair cells" (PMID 37943620).
  - Disclosure: two of the authors co-own Jacaranda Biosciences and hold a hearing-loss treatment patent (PCT/US2016/058348).
- **Gene, cell, or RNA therapy:** none.
- **Clinical trials:** I found no NCT trials for DFNB122.
- **Pharmacogenomics:** not applicable.

## 13. Prevention

- **Primary prevention:** genetic counseling, NCIT:C15240 (Genetic Counseling), with a 25% recurrence risk for sibs of an affected person. Carrier testing for relatives; prenatal or preimplantation testing is possible once variants are known.
- **Secondary prevention:** periodic audiometry for at-risk biallelic sibs, given postnatal onset (inference).
- **Tertiary prevention:** noise avoidance and hearing protection, suggested by the noise–UPR interaction (inference, not tested). Early amplification.
- **Not applicable:** vaccines and prophylactic drugs.

## 14. Other Species and Natural Disease

- No naturally occurring disease in animals was found; OMIA was not searched successfully.
- Ortholog: mouse *Tmtc4*, MGI:1921050, in NCBITaxon:10090 (Mus musculus). The human gene is in NCBITaxon:9606 (Homo sapiens).
- Zebrafish, fly, and worm orthologs could not be retrieved (ZFIN blocked; Alliance returned no ortholog list).
- The TMTC family is conserved within the GT-C/PMT glycosyltransferase clan (Eisenhaber et al. 2021, Biol Direct, PMID 33436046).
- Zoonotic potential: not applicable.

## 15. Model Organisms

| Model | Description | Phenotype |
|---|---|---|
| Constitutive *Tmtc4* KO (KOMP allele; exons 1–3 replaced by β-gal/neo; B6, backcrossed to FVB for 10 generations) | Li et al. 2018, PMID 30188326 | Normal ABR at P13; "nearly completely deaf" by P23 and profoundly deaf by P26; DPOAEs absent. OHCs, then IHCs, lost from the base, with later supporting cell and spiral ganglion degeneration. Exaggerated UPR. |
| *Tmtc4*/*Chop* double KO | PMID 30188326 | Less hearing loss than *Tmtc4* KO alone (partial rescue) |
| Conditional *Tmtc4*^em1Dkc^ (floxed exon 3) × Myo15-Cre (hair-cell-specific) | Li et al. 2023, PMID 37943620; MGI:8210905 | Normal at P13, progressive loss from P15 and "complete deafness by P26". Hair cells intact at P30, partly lost by P45. |
| Floxed × Atoh1-Cre (hair cells and supporting cells) | PMID 37943620 | Profound hearing loss |
| Floxed × Prox1-CreER (supporting cells only, tamoxifen at P16) | PMID 37943620 | No hearing effect by P45 |
| IMPC *Tmtc4* line | [IMPC MGI:1921050](https://www.mousephenotype.org/data/genes/MGI:1921050) | Significant phenotypes listed in the hearing/vestibular/ear, nervous system, behavior, and homeostasis systems. The details did not render. |
| Cell models | KO mouse fibroblasts, cochlear explants, patient lymphoblastoid lines, CRISPR knock-in HEK cells (E183K, A192V) | UPR hypersensitivity |
| Glycosylation models | HEK293 cells lacking TMTC1–4 | Loss of cadherin O-mannosylation (PMID 28973932) |

- **How well the mice recapitulate the human disease:** both mouse and human disease are postnatal, progressive, and sensorineural.
- **Limitations:**
  - Mice progress much faster (weeks rather than decades).
  - The mice carry null alleles, while the patients carry missense variants.
  - The *ahl* hearing-loss allele in the B6 background needed control.
  - Vestibular phenotypes were not reported.
- **Resources:** MGI, IMPC, and the Jackson Laboratory *Chop* line *Ddit3*^tm2.1Dron^ (JAX 005530, as reported in the paper summary).

---

## Key Evidence Items

- **PMID 37943620** (Li J et al., JCI Insight 2023, "TMTC4 is a hair cell-specific human deafness gene"). Defines the disease. Quotes: "provide evidence that TMTC4 is a deafness gene in humans"; "adult-onset progressive hearing loss".
- **PMID 30188326** (Li J et al., J Clin Invest 2018). Mouse KO and UPR mechanism. Quote: "caused acquired hearing loss in mice".
- **PMID 28973932** (Larsen ISB et al., PNAS 2017). TMTC1–4 are "imperative for cdh and pcdh O-Man glycosylation".
- **PMID 33436046** (Eisenhaber B et al., Biol Direct 2021). "TMTCs are actually sugar-transferring enzymes belonging to the GT-C/PMT superfamily".
- **PMID 31851597** (Graham JB et al., Mol Biol Cell 2020). TMTC3 and E-cadherin O-mannosylation.

## Sources
- [MedGen C5935576](https://www.ncbi.nlm.nih.gov/medgen/C5935576)
- [PMC10807715, Li et al. 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10807715/)
- [PMC6205388, Li et al. 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6205388/)
- [UniProt Q5T4D3](https://rest.uniprot.org/uniprotkb/search?query=gene:TMTC4+AND+organism_id:9606)
- [HGNC TMTC4](https://rest.genenames.org/fetch/symbol/TMTC4)
- [Alliance HGNC:25904](https://alliancegenome.org/gene/HGNC:25904)
- [MGI disease OMIM:620714](https://www.informatics.jax.org/disease/OMIM:620714)
- [IMPC Tmtc4](https://www.mousephenotype.org/data/genes/MGI:1921050)
- [NCBI GTR TMTC4](https://ncbi.nlm.nih.gov/gtr/genes/84899)
- [Disease Ontology DOID:0070669](https://disease-ontology.org/term/DOID:0070669)
- [KEGG H00605](https://www.kegg.jp/entry/H00605)
- [JCI figure page](https://token.jci.org/articles/view/172665/figure/6)
- [eScholarship copy of Li et al. 2018](https://escholarship.org/content/qt67f076bz/qt67f076bz.pdf?t=rv3din)
- Ontology IDs were checked against [EBI OLS4](https://www.ebi.ac.uk/ols4/).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 2 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 8 |
| On topic | 4 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:37943620`: "progressive sensorineural hearing loss… to different degrees"
  - closest text in source: "Two affected individuals in a Korean family — each with history of progressive sensorineural hearing loss (SNHL) over their lives, albeit to different degrees — were found on whole-exome sequencing to be compound heterozygous for 2 candidate pathogenic missense variants in TMTC4 (c.547 G>A: p.Glu183Lys [p.E183K; Combined Annotation Dependent Depletion (CADD) phred 27.00] and c.575 C>T: p.Ala192Val [p.A192V; CADD phred 31.00]), while the parents and the unaffected sibling each only carried one of these variants (Figure 5)"
- `PMID:37943620`: "high-frequency–predominant sensorineural hearing loss"
  - Text part not found as substring: 'high-frequency–predominant sensorineural hearing loss'

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 47 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 39 |
| Terms named correctly | 38 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0958228` (3 mentions) - the report calls it "if available", "hearing loss, autosomal recessive 122"; MONDO calls it **hearing loss, autosomal recessive 122**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0958228` - called "if available", "hearing loss, autosomal recessive 122"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620714` (6 mentions)
- `DOID:0070669` (3 mentions)
- `MGI:1921050` (5 mentions)
- `MGI:8210905` (1 mention)
