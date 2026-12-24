---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:50:47.917093'
end_time: '2026-12-23T19:59:19.060563'
duration_seconds: 511.14
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: PURA-Related Severe Neonatal Hypotonia-Seizures-Encephalopathy Syndrome
    Due To A Point Mutation
  mondo_id: MONDO:0014512
  category: Mendelian
  causal_genes: PURA
  omim_id: OMIM:616158
  synonyms: autosomal dominant intellectual disability 31; intellectual disability,
    autosomal dominant type 31; MRD31; PURA syndrome; mental retardation, autosomal
    dominant type 31; neurodevelopmental disorder with neonatal respiratory insufficiency,
    hypotonia, and feeding difficulties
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
  num_turns: 20
  total_cost_usd: 1.7193961249999998
  session_id: 2038c441-f6c4-45a4-98c1-e61a4258a221
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  - Read
  tool_calls: 81
  retrieval_calls: 79
  assistant_text_blocks: 8
citation_count: 9
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 2
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:36376392
  - PMID:34790866
  - PMID:33777106
  relevance_assessed: 14
  on_topic: 12
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 45
  verified: 43
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 25
  labels_matching: 24
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - ORPHA:438216
  - MGI:103079
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** PURA-Related Severe Neonatal Hypotonia-Seizures-Encephalopathy Syndrome Due To A Point Mutation
- **MONDO ID:** MONDO:0014512 (if available)
- **Causal gene(s):** PURA
- **OMIM:** OMIM:616158
- **Synonyms:** autosomal dominant intellectual disability 31; intellectual disability, autosomal dominant type 31; MRD31; PURA syndrome; mental retardation, autosomal dominant type 31; neurodevelopmental disorder with neonatal respiratory insufficiency, hypotonia, and feeding difficulties
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **PURA-Related Severe Neonatal Hypotonia-Seizures-Encephalopathy Syndrome Due To A Point Mutation** covering all of the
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

I'll research this disease. Let me start by loading the search tool and gathering sources.

Let me fetch the key sources in detail.

WebFetch is being blocked. Let me use NCBI E-utilities directly via the API.

Let me try Europe PMC (open API, no bot-check) and the Frontiers journal site directly.

Europe PMC works. Let me pull precise abstracts by PMID and the full-text of the molecular review.

I have rich data. Now let me gather ontology IDs and remaining details (Orphanet/OMIM, prevalence, mouse ortholog).

Let me get the mouse ortholog and check clinical trials/natural history.

I now have enough well-sourced material to write the report. Here it is.

---

# Comprehensive Research Report: PURA-Related Severe Neonatal Hypotonia-Seizures-Encephalopathy Syndrome Due to a Point Mutation (PURA syndrome)

**MONDO:0014512** · **Causal gene: PURA** (`hgnc:9701 (PURA)`) · **OMIM phenotype 616158** (OMIM gene 600473)

> **Interpretation note.** The identifiers in the template are internally consistent and all point to the same entity: the autosomal-dominant neurodevelopmental disorder caused by heterozygous point (sequence) variants in **PURA** (purine-rich element binding protein A), on chromosome **5q31.3**. The name is one of several MONDO sibling terms that split "PURA syndrome" by mechanism (point mutation vs. the overlapping 5q31.3 deletion). The clinical literature almost always treats these together under "PURA syndrome" or "PURA-related neurodevelopmental disorders (PURA-NDDs)," so this report draws on that combined literature but flags deletion-specific data where relevant. OMIM 616158 is the phenotype entry (NEDRIHF: neurodevelopmental disorder with neonatal respiratory insufficiency, hypotonia, and feeding difficulties); OMIM 600473 is the gene entry. Sources: [OMIM 616158 / 600473](https://www.ncbi.nlm.nih.gov/gene/5813), [MedlinePlus PURA syndrome](https://medlineplus.gov/genetics/condition/pura-syndrome).

A methodological caveat applies throughout: NCBI/PubMed and several publisher pages blocked automated fetching in this session (bot-check interstitials). I therefore retrieved primary content via the **Europe PMC REST API** (abstracts and the open-access full text of the Molitor 2021 review) and the **EBI OLS4 API** (ontology accessions), supplemented by indexed search snippets of GeneReviews, MedlinePlus, OMIM and Orphanet. Where only an abstract or a secondary snippet could be retrieved, claims are largely paraphrased and I say so. I did not have direct access to the full text of the GeneReviews chapter or the two large cohort papers beyond their abstracts.

---

## 1. Disease Information

**Overview.** PURA syndrome is a rare, congenital-onset neurodevelopmental and (in the majority) epileptic encephalopathy caused by heterozygous loss-of-function point variants in *PURA*. It presents from the neonatal period with profound hypotonia, feeding difficulties, respiratory insufficiency/apnea, hypersomnolence, hypothermia, abnormal non-epileptic movements, and later moderate-to-severe global developmental delay/intellectual disability with severely impaired or absent speech, and epilepsy in roughly half to 60% of individuals (PMID 28448108; PMID 29097605; PMID 34790866). It belongs to the "PURA-related neurodevelopmental disorders" (PURA-NDDs), which also include the contiguous **5q31.3 (micro)deletion syndrome** that removes all or part of *PURA* (PMID 28448108; PMID 36376392).

**Key identifiers.**
- **MONDO:** MONDO:0014512 (PURA-related severe neonatal hypotonia-seizures-encephalopathy syndrome due to a point mutation); parent `MONDO:1060108` (PURA-related severe neonatal hypotonia-seizures-encephalopathy syndrome). Verified via OLS4.
- **OMIM:** 616158 (phenotype, NEDRIHF); gene 600473.
- **Orphanet:** ORPHA:438216 ("PURA-related severe neonatal hypotonia-seizures-encephalopathy syndrome due to a point mutation") — per indexed Orphanet/GARD snippet; I could not independently open the Orphanet page.
- **Gene:** `hgnc:9701 (PURA)`; NCBI Gene 5813; UniProt (human Pur-alpha) Q00577 — note the search returned mouse UniProt P42669, so treat the human accession as not independently verified here.
- **MedGen:** C4708498 / CN (per search snippet).
- **ICD-10/ICD-11, MeSH:** No specific code was retrieved; PURA syndrome has no dedicated ICD-10 code and is typically coded under generic categories for congenital malformation syndromes / intellectual disability. Not independently verified — treat as unavailable.

**Synonyms / alternative names.** PURA syndrome; autosomal dominant intellectual disability 31 (MRD31); neurodevelopmental disorder with neonatal respiratory insufficiency, hypotonia, and feeding difficulties (NEDRIHF); PURA-related neurodevelopmental disorder (PURA-NDD) (MedlinePlus; OMIM 616158).

**Source type.** The evidence base is aggregated from individual patient reports pooled into case series and foundation-driven cohorts (e.g., the PURA Syndrome Foundation contributed unpublished + published cases to the 142-patient cohort), not from population EHR datasets (PMID 34790866; PMID 29097605). `MONDO:0014512`.

---

## 2. Etiology

**Primary cause (genetic).** PURA syndrome is a monogenic, autosomal-dominant disorder caused by heterozygous pathogenic **point/sequence variants in *PURA***; nearly all are **de novo** (PMID 28448108; PMID 29097605). The original delineation came from identifying *PURA* point mutations in patients who phenocopied the 5q31.3 microdeletion syndrome — "Mutations in PURA cause profound neonatal hypotonia, seizures, and encephalopathy in 5q31.3 microdeletion syndrome" (Lalani et al., PMID 25439098). Within PURA-NDDs, PURA syndrome (point variant) accounts for **~93%** of individuals and the 5q31.3 deletion for **~7%** (GeneReviews abstract, PMID 28448108).

**Genetic risk factors.** The causal variant is itself the risk factor; there are no established susceptibility loci or modifier genes. No strong genotype–phenotype correlation has been found across cohorts (PMID 29097605; PMID 34790866; Molitor 2021 review, PMID 33777106).

**Environmental risk factors.** None established. Because the pathogenic variant is overwhelmingly de novo, the only demographic correlate plausibly relevant is **advanced parental age** (a general correlate of de novo mutation rate); this was not specifically demonstrated for *PURA* in the retrieved sources and should be treated as a general inference, not a disease-specific finding.

**Protective factors.** None identified (genetic or environmental). Not applicable for a dominant de novo monogenic disorder.

**Gene–environment interactions.** No data retrieved; not applicable in the classic GxE sense for this disorder.

---

## 3. Phenotypes

The phenotype is multisystem and neonatal-onset. Frequencies below are primarily from the Reijnders 2018 cohort of 32 individuals (PMID 29097605), the Johannesen 2021 cohort of 142 (PMID 34790866), and the GeneReviews/early-feature counts (PMID 28448108). Where a GeneReviews-style "n/71" figure appears it is from indexed snippets of the GeneReviews clinical description.

| Phenotype | Type | Frequency | Onset / course | HPO term |
|---|---|---|---|---|
| Hypotonia (generalized/neonatal) | Clinical sign | **96%** (PMID 29097605) | Neonatal; often persists | `HP:0001290 (Generalized hypotonia)`, `HP:0001319 (Neonatal hypotonia)` |
| Moderate–severe intellectual disability / global developmental delay | Behavioral/cognitive | **~100%** (all reported); expressive language most affected, most non-verbal (PMID 28448108; PMID 29097605) | Apparent in infancy; stable non-progressive deficit | `HP:0001263 (Global developmental delay)`, `HP:0010864 (Severe intellectual disability)` |
| Absent/severely impaired speech | Behavioral | Majority non-speaking (PMID 28448108) | Childhood | `HP:0001344 (Absent speech)` |
| Feeding difficulties / GERD / dysphagia | Clinical sign | **77%** feeding difficulties; **69%** GI problems (PMID 29097605); dysphagia may persist lifelong (MedlinePlus) | Neonatal onset | `HP:0011968 (Feeding difficulties)`, `HP:0002020 (Gastroesophageal reflux)`, `HP:0002015 (Dysphagia)` |
| Respiratory problems (central & obstructive apnea, hypoventilation) | Clinical sign | **57%** (PMID 29097605); >50% in GeneReviews snippet | Neonatal; often improves | `HP:0002643 (Neonatal respiratory distress)`, `HP:0002871 (Central apnea)` |
| Epilepsy / seizures | Clinical sign | **54%** (PMID 29097605); **60%** developed epilepsy (PMID 34790866) | Variable; often starts with myoclonic jerks; frequently drug-resistant | `HP:0001250 (Seizure)`, `HP:0032794 (Myoclonic seizure)`, `HP:0200134 (Epileptic encephalopathy)` |
| Hypersomnolence | Clinical sign | **66%** (PMID 29097605) | Neonatal/infantile | `HP:0007200 (Episodic hypersomnia)` — closest OLS match; no exact "hypersomnia" term |
| Exaggerated startle response | Clinical sign | **44%** (PMID 29097605) | Neonatal | `HP:0002267 (Exaggerated startle response)` |
| Hypothermia / temperature dysregulation | Clinical sign | **35%** (PMID 29097605) | Neonatal | `HP:0002045 (Hypothermia)` |
| Abnormal non-epileptic movements (dystonia, dyskinesia, dysconjugate eye movements) | Clinical sign | Common (PMID 28448108) | Early | `HP:0001332 (Dystonia)`, `HP:0100660 (Dyskinesia)` |
| Ophthalmologic (strabismus, abnormal vision) | Clinical sign | **51%** (PMID 29097605) | Early | `HP:0000486 (Strabismus)` |
| Endocrine problems (incl. vitamin D deficiency, low bone density) | Lab/clinical | **42%** (PMID 29097605) | Variable | — |
| Skeletal (scoliosis, hip dysplasia) | Clinical sign | Less common; surveillance items (PMID 28448108) | Childhood onset/progressive | `HP:0002650 (Scoliosis)`, `HP:0001385 (Hip dysplasia)` |
| Congenital heart defects, urogenital malformations | Structural | Less common (PMID 28448108) | Congenital | — |
| Delayed/decreased myelination (MRI white-matter dysmaturation) | Imaging/lab | Reported; common on MRI (Molitor 2021 review, PMID 33777106; cites Hunt, Tanaka, Lee) | Infancy | `HP:0012448 (Delayed myelination)` |
| Excessive hiccups | Clinical sign | Reported neonatal feature (PMID 28448108) | Neonatal | — |

**Severity / progression.** Developmental/intellectual disability is typically **moderate-to-severe and static** (not neurodegenerative), while epilepsy, when present, is often **drug-resistant** (PMID 34790866). Neonatal features (apnea, hypothermia, hypersomnolence) tend to improve over the first months, whereas hypotonia, cognitive/speech impairment, and (in many) seizures persist (PMID 28448108).

**Quality-of-life impact.** No disease-specific EQ-5D/SF-36/PROMIS data were retrieved. Qualitatively, the combination of non-ambulation in many, non-verbal status, drug-resistant epilepsy, feeding/respiratory support needs, and lifelong dependency implies a very high care burden and severely reduced functional independence (inferred from PMID 28448108; PMID 29097605). Treat as not formally measured.

---

## 4. Genetic / Molecular Information

**Causal gene.** *PURA* — `hgnc:9701 (PURA)`, NCBI Gene 5813, OMIM gene 600473, chromosome **5q31.3** (OMIM; the Molitor 2021 review places it at 5q31.2–3 and cites band 5q31). *PURA* is **intron-less** (one of the ~3% of human genes without introns) and encodes **Pur-alpha (Pur-α)** (Molitor 2021 review, PMID 33777106).

**Pathogenic variants.**
- **Variant types:** Missense, nonsense, frameshift, in-frame deletions, and splice-affecting changes; whole-gene deletion defines the 5q31.3 deletion subset. The Reijnders in-silico classification used Drosophila Pur-α 3D homology models (PMID 29097605).
- **Classification:** Reported variants are predominantly **pathogenic/likely pathogenic** per ACMG/AMP criteria (de novo occurrence + loss-of-function + established gene–disease relationship); classification is via ClinVar/ClinGen (not independently opened here).
- **Number reported:** **97 pathogenic variants** across 142 patients with "no clear genotype–phenotype associations" (PMID 34790866). Reijnders reported mutations in 32 individuals including 22 previously published (PMID 29097605).
- **Recurrent variants / hotspots:** The most recurrent variant is the in-frame **c.697_699del (p.Phe233del / F233del)**, seen in >12 cases (Molitor 2021 review, PMID 33777106; also reported recurrently, with c.159dup/p.Leu54Alafs*147, in 4 Chinese pedigrees, PMID 36376392). Overall, pathogenic variants are **"spread almost over the entire PURA sequence"** rather than clustering in one repeat; only variants in the unstructured N-/C-terminal regions and some conservative substitutions fail to cause disease (Molitor 2021 review, PMID 33777106).
- **Allele frequency:** Pathogenic variants are absent from population databases (de novo, not in gnomAD); *PURA* is a constrained, haploinsufficient gene. Specific gnomAD constraint metrics were not retrieved.
- **Somatic vs germline:** **Germline**, essentially always **de novo**; rare **gonadal (germline) mosaicism** is the basis for the small recurrence risk to siblings of unaffected parents (PMID 28448108).
- **Functional consequence:** **Loss of function / haploinsufficiency** (see §6). A **dominant-negative** contribution has been proposed but not demonstrated (Molitor 2021 review, PMID 33777106).

**Modifier genes.** None established. In the 5q31.3 deletion, co-deleted neighboring genes (e.g., *IGIP*) may add phenotype; PURA is the critical gene and its haploinsufficiency is "a major contributor to the 5q31.3 microdeletion phenotype, but other genes likely contribute too" (PMID 36376392).

**Epigenetic information.** No PURA-syndrome–specific DNA-methylation "episignature" was retrieved. Not available.

**Chromosomal abnormalities.** The contiguous **5q31.3 microdeletion** (nonrecurrent, de novo) removing all/part of *PURA* produces the overlapping phenotype; a shortest-overlap region containing only *PURA* and *IGIP* has been proposed (PMID 36376392; PMID 28448108).

---

## 5. Environmental Information

Not applicable. PURA syndrome is a monogenic de novo disorder with **no established environmental, lifestyle, toxic, or infectious contributors** (PMID 28448108; MedlinePlus). No relevant CTD/TOXNET or infectious-agent data exist. `CHEBI`/toxicant terms: none applicable.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A **heterozygous de novo point variant** arises in *PURA* (intron-less gene, 5q31.3) → produces a mutant *PURA* allele (PMID 25439098; PMID 29097605).
2. The mutant allele **leads to** a non-functional Pur-α protein; "most likely all of these mutant PURA proteins are non-functional" → the cell is left with only the single wild-type allele's output (**functional haploinsufficiency**) (Molitor 2021 review, PMID 33777106). *[Branch, inferred, not demonstrated]:* a mutant that still dimerizes via PUR repeat III could sequester wild-type Pur-α into inactive dimers, which **would result in** up to ~75% loss of functional Pur-α dimers (a dominant-negative hypothesis proposed in the review).
3. Reduced functional Pur-α **results in** loss of its combined molecular activities: single-stranded DNA/RNA binding, transcriptional regulation, replication-initiation support, and — most importantly in neurons — **cytoplasmic/dendritic mRNA transport and local translation** (Molitor 2021 review, PMID 33777106).
4. In neurons this **leads to** disrupted neuronal transport granules (Pur-α normally partners with Staufen, FMRP, hnRNPU, Myo5a, KIF5/kinesin, BC1 RNA, carrying cargoes such as *MAP2* mRNA) → **reduced dendritic delivery/local translation of target mRNAs (e.g., MAP2)** (Molitor 2021 review, PMID 33777106).
5. This **results in** altered neuronal cytoskeleton, abnormal dendrite/spine maturation, and abnormal Purkinje-cell morphology and synapse formation (demonstrated in *Pura*-knockout mice; MAP2 reduced/misdistributed to somata) (Khalili 2003 and Hokkanen 2012, as reviewed in PMID 33777106).
6. Loss of Pur-α binding at the **myelin basic protein (*MBP*) regulatory region** and dysregulated oligodendrocyte-lineage gene expression **is inferred to contribute to** the white-matter dysmaturation / **delayed and decreased myelination** seen on patient MRI (Molitor 2021 review, PMID 33777106; mechanistic link to MBP from Haas 1993/1995, as cited).
7. The combined failure of postnatal brain development (**Pur-α is "essential for postnatal brain development"**) **manifests clinically** as neonatal hypotonia, feeding/respiratory and autonomic dysfunction (hypothermia, hypersomnolence, apnea), global developmental delay/ID, non-verbal status, and (via disrupted cortical/network excitability) **epileptic encephalopathy** (PMID 33777106; PMID 28448108; PMID 34790866).

**Upstream vs downstream.** Upstream = the point variant → Pur-α haploinsufficiency. Downstream = impaired neuronal RNA transport/local translation and transcriptional targets (MAP2, MBP) → cytoskeletal/dendritic, myelination, and network-excitability defects → the clinical phenotype.

### Supporting detail

- **Molecular pathways / activities.** Pur-α is a PC4-like, single-stranded nucleic-acid-binding protein (paralogs PURB, PURG). Earliest-described role = **transcriptional regulation** (binds ssDNA at promoters incl. CD43, FE65, *MBP*, *Mhc*, VSM-α-actin; candidate c-MYC). It is linked to **DNA replication initiation** (Ma 1994). Its best-supported neuronal role is **cytoplasmic/dendritic mRNA transport and translational control** (`GO:0051028 (mRNA transport)`; `GO:0006355 (regulation of DNA-templated transcription)`; `GO:0006260 (DNA replication)`; `GO:0003697 (single-stranded DNA binding)`; `GO:0003727 (single-stranded RNA binding)`). It also participates in **stress-granule formation** (Daigle 2016) (Molitor 2021 review, PMID 33777106).
- **Protein structure/dysfunction.** Three conserved **PUR repeats (I, II, III)**, each a four-stranded β-sheet + α-helix (β-β-β-β-α). Repeats I+II form an intramolecular "type I" PUR domain whose two β-sheets create a **wedge that intercalates and unwinds double-stranded DNA/RNA without ATP**; repeat III mediates **homodimerization** ("type II" domain). Pathogenic variants impair folding/binding across the protein → loss of function (Molitor 2021 review, PMID 33777106; structural basis also in Weber et al., per the review's citations).
- **Cellular processes.** Dendritic mRNA transport, local translation, dendrite/spine maturation, synaptogenesis, cell proliferation (altered in knockouts), myelination. GO processes: dendrite development, regulation of translation, neuron projection development (terms not individually verified).
- **Immune / metabolic.** No primary immune mechanism. Metabolic note: *Pura*-knockout mice develop lethal tremor/neurological decline and **require glucose injections** to survive, hinting at an energy-metabolism vulnerability in the model (Hokkanen 2012, per PMID 33777106) — a model observation, not shown to drive human disease.
- **Molecular profiling.** No human transcriptomic/proteomic/metabolomic signature retrieved. Model data: reduced dendritic MAP2; altered cerebellar/hippocampal proliferation (directionally discrepant between the two knockout models) (PMID 33777106).

**Cell types / anatomy for annotation:** `CL:0000540 (neuron)`, `CL:0000128 (oligodendrocyte)`; `UBERON:0000955 (brain)`, `UBERON:0000956 (cerebral cortex)`, `UBERON:0002336 (corpus callosum)`.

---

## 7. Anatomical Structures Affected

- **Primary organ/system:** Central nervous system — **brain** (`UBERON:0000955 (brain)`), especially **cerebral cortex** (`UBERON:0000956 (cerebral cortex)`) and cerebral **white matter** (delayed myelination; closest UBERON terms per OLS are "centrum semiovale" UBERON:0008967 / "brain white matter" UBERON:0003544 — no exact "cerebral cortical white matter" term), **corpus callosum** (`UBERON:0002336 (corpus callosum)`), hippocampus and cerebellum (Purkinje cells) based on model data (PMID 33777106; PMID 28448108).
- **Body systems with secondary involvement:** respiratory (central/obstructive apnea, hypoventilation), gastrointestinal (GERD, dysphagia, feeding), musculoskeletal (hypotonia, scoliosis, hip dysplasia), ophthalmologic (strabismus, abnormal vision), endocrine/bone (vitamin D deficiency, low bone density), and less commonly cardiovascular (congenital heart defects) and urogenital (PMID 29097605; PMID 28448108).
- **Tissue/cell level:** nervous tissue — **neurons** (`CL:0000540 (neuron)`) with abnormal dendrites/synapses; **oligodendrocytes** (`CL:0000128 (oligodendrocyte)`) implicated via myelination deficits; skeletal muscle tone is affected downstream (hypotonia is central/neural, not primarily myopathic).
- **Subcellular:** Pur-α localizes predominantly to the **cytoplasm**, within **neuronal transport granules** and **dendrites**, and to **stress granules**; it also acts in the **nucleus** (transcription) and appears in nuclear RNA foci in repeat-expansion disease. GO cellular-component terms (not individually verified): ribonucleoprotein granule, dendrite, nucleus (PMID 33777106).
- **Lateralization:** Bilateral/diffuse CNS involvement; no lateralized pattern.

---

## 8. Temporal Development

- **Onset:** Congenital/**neonatal**; features are "recognizable from the neonatal period" (PMID 34790866). Onset pattern is chronic/congenital rather than acute.
- **Progression:** Cognitive/motor impairment is **static (non-progressive)**; the disorder is a developmental—not degenerative—encephalopathy. Neonatal autonomic/respiratory features (apnea, hypothermia, hypersomnolence, excessive hiccups) typically **improve** over infancy, while hypotonia, developmental disability, and epilepsy persist. Epilepsy, when present, is frequently **drug-resistant** and can evolve into a Lennox-Gastaut–type pattern (PMID 34790866; PMID 28448108).
- **Disease course / duration:** Chronic, lifelong.
- **Remission patterns:** Only **33.3% achieved seizure freedom** in the 142-patient cohort, underscoring refractoriness (PMID 34790866). No spontaneous remission of the core disorder.
- **Critical period:** The neonatal/early-infancy window is the period of greatest medical fragility (apnea, feeding) and the key window for diagnosis and supportive intervention (PMID 28448108).

---

## 9. Inheritance and Population

- **Epidemiology / prevalence:** Ultra-rare. MedlinePlus (likely outdated) described "at least 70 individuals"; the PURA Syndrome Foundation has recognized **>750 patients worldwide (as of 2025)** per Wikipedia; a frequently cited unverified estimate is **~1 in 100,000** (Wikipedia, noting absence of large-scale epidemiological data). PURA syndrome is estimated to account for **<1% of cases of developmental delay** (MedlinePlus). A GARD/NIH entry lists a US estimate of ~1,000 for the ORPHA:438216 term (treat with caution). No validated incidence figure was retrieved.
- **Inheritance pattern:** **Autosomal dominant** (OMIM 616158; PMID 28448108).
- **De novo rate:** Nearly all cases are **de novo**; all reported 5q31.3 deletions have been de novo (PMID 28448108; PMID 29097605).
- **Penetrance / expressivity:** Effectively **complete penetrance** for the neurodevelopmental phenotype in those with a pathogenic variant; **variable expressivity** (even among individuals with identical variants) — "patients with identical mutations show variable penetrance" (Molitor 2021 review, PMID 33777106; PMID 34790866).
- **Recurrence risk / mosaicism:** If a parent is affected/carries the variant, sib risk is **50%**; if neither parent carries it, recurrence risk is presumed **low (<1%)** but above baseline because of possible **gonadal mosaicism** (PMID 28448108).
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Founder effects / consanguinity:** None; de novo dominant mechanism makes founder/consanguinity effects irrelevant. Recurrent variants (F233del, c.159dup) reflect mutational recurrence, not founder haplotypes (PMID 36376392; PMID 33777106).
- **Sex ratio:** No strong sex bias reported (autosomal); not quantified in retrieved sources.
- **Population distribution:** Reported worldwide; cohorts from Europe/North America (PMID 29097605; PMID 34790866) and **Mainland China** (25 patients, 17 novel de novo variants; PMID 36376392). No ethnic predilection established.

---

## 10. Diagnostics

**Diagnostic approach.** Diagnosis rests on **molecular confirmation** of a heterozygous pathogenic *PURA* variant (or 5q31.3 deletion), usually via **genome-wide sequencing**; there are **no consensus clinical diagnostic criteria** (PMID 41978590; PMID 28448108). The clinical "gestalt" (neonatal hypotonia + hypersomnolence + feeding/respiratory difficulty + later ID/epilepsy) is recognizable enough that one case was found by **targeted Sanger sequencing**, supporting clinical recognizability (PMID 29097605).

**Genetic testing modalities.**
- **Whole-exome (WES) / whole-genome sequencing (WGS):** Primary diagnostic route; detects point variants and small indels (PMID 41978590; PMID 29097605).
- **Chromosomal microarray (CMA):** Detects the **5q31.3 deletion** subset (PMID 28448108; PMID 36376392).
- **Multigene epilepsy/ID panels and single-gene *PURA* testing:** Appropriate given the intron-less single-gene architecture.
- **Karyotype/FISH:** Lower yield; FISH can confirm a microdeletion. **Mitochondrial DNA and repeat-expansion testing:** not relevant.
- GeneMatcher-style data sharing enabled cohort assembly (PMID 29097605).

**Supportive clinical tests (not diagnostic but characterizing).**
- **EEG:** generalized, multifocal, or focal epileptic abnormalities; used to characterize epilepsy (PMID 34790866).
- **Brain MRI:** may show white-matter dysmaturation / delayed myelination; higher frequency of abnormal MRI in 5q31.3-deletion patients than point-variant patients (PMID 36376392; PMID 33777106).
- **Metabolic/biomarker work-up:** no specific biomarker exists; metabolic testing is used mainly to exclude differentials. **Vitamin D / bone-density** assessment is part of surveillance (PMID 28448108).

**Omics-based diagnostics:** No validated RNA/proteomic/metabolomic/epigenomic (episignature) diagnostic for PURA syndrome was retrieved. Not available.

**Differential diagnosis.** Other neonatal hypotonia / early-infantile developmental-and-epileptic encephalopathies and Angelman-like/Prader-Willi-like presentations, Rett syndrome (*MECP2* — note MeCP2 appears only as a comparator, not a Pur-α partner), and other causes of neonatal central hypoventilation/hypersomnolence; the 5q31.3 deletion syndrome is the closest phenocopy and is distinguished by CMA (PMID 28448108; PMID 36376392). Specific society differential-diagnosis lists were not retrieved.

**Screening.** No newborn-screening or population carrier-screening program exists (de novo dominant disorder). Cascade testing is generally unnecessary given de novo origin, except to assess rare parental mosaicism (PMID 28448108).

---

## 11. Outcome / Prognosis

- **Survival / mortality:** No formal survival or life-expectancy figures were retrieved. The disorder is compatible with survival into adulthood, but neonatal respiratory/feeding fragility and drug-resistant epilepsy contribute to morbidity and some early mortality; GeneReviews surveillance addresses these risks (PMID 28448108). Treat quantitative survival as **not available**.
- **Morbidity / function:** High. Most individuals have moderate-to-severe ID, are **non-verbal**, and **many cannot walk independently**; lifelong care dependency is typical (PMID 28448108; PMID 29097605). No standardized disability/QoL instrument data retrieved.
- **Disease course / complications:** Drug-resistant epilepsy (only 33.3% seizure-free; PMID 34790866), recurrent aspiration/feeding complications, respiratory events, scoliosis and hip dysplasia, low bone density/vitamin D deficiency, strabismus (PMID 28448108; PMID 29097605).
- **Recovery potential:** The underlying neurodevelopmental deficit is static and not reversible with current care; neonatal autonomic features improve with time.
- **Prognostic factors / biomarkers:** No validated molecular prognostic markers; **no genotype–phenotype correlation** was found, so variant type does not reliably predict severity (PMID 29097605; PMID 34790866; PMID 33777106).

---

## 12. Treatment

There is **no disease-modifying therapy approved**; management is **supportive and multidisciplinary** (PMID 28448108; PMID 41978590).

**Pharmacotherapy (symptomatic).**
- **Anti-seizure medications** for epilepsy, which is frequently refractory; only ~1/3 achieve seizure freedom (PMID 34790866). No single ASM is established as uniquely effective.
- Management of **GERD** (acid suppression), secretions, and symptomatic autonomic features (PMID 28448108).
- **Pharmacogenomics:** none specific to PURA syndrome retrieved.

**Non-pharmacologic epilepsy options (limited evidence).** **Ketogenic diet** (`NCIT:C173168 (Ketogenic Diet)`) and **vagus nerve stimulation** (no exact NCIT match; closest OLS hit `NCIT:C203750 (Transcutaneous Auricular Vagus Nerve Stimulation)`) have **case-based or small-cohort evidence only** (PMID 41978590).

**Supportive / rehabilitative.**
- Feeding support: thickened feeds, NG/gastrostomy for severe dysphagia; nutritional management.
- Respiratory support/monitoring for apnea in infancy.
- **Physical, occupational, and speech/communication therapy** (`NCIT:C15302 (Physical Therapy)`); AAC (augmentative communication) for non-verbal individuals.
- Orthopedic management of scoliosis/hip dysplasia; vitamin D/bone-health management; ophthalmology for strabismus (PMID 28448108; PMID 41978590).
- A review mentions **neuromuscular-junction–modulating agents** reported in case/small-cohort settings (PMID 41978590).

**Advanced / experimental (preclinical).** Disease-modifying strategies under preclinical investigation include **AAV-based gene replacement** (`NCIT:C15238 (Gene Therapy)`), **antisense oligonucleotides** (`NCIT:C1291 (Antisense Oligonucleotides)`), other **RNA-targeted therapies**, and **drug repurposing** — all preclinical, none in approved clinical use (PMID 41978590). No interventional ClinicalTrials.gov entry was found; a **PURA Syndrome Longitudinal Natural History Study** (University of Southampton / PURA Syndrome Foundation) and a global patient registry exist (not ClinicalTrials.gov–registered per this search).

**Treatment outcomes / adverse events / algorithms / combination / personalized medicine:** No PURA-specific response-rate, FAERS, or formal treatment-algorithm data retrieved; care follows general practice for the relevant symptom (epilepsy, feeding, respiratory). Not available as disease-specific data.

---

## 13. Prevention

- **Primary prevention:** None possible for a de novo dominant disorder; no vaccination/risk-factor modification applies.
- **Secondary prevention / early detection:** Early molecular diagnosis (WES/WGS/CMA) enables earlier supportive management (respiratory/feeding) and seizure surveillance; no population screening program exists (PMID 28448108).
- **Tertiary prevention (complication avoidance):** Surveillance per GeneReviews — monitor for **vitamin D deficiency and low bone density**, **hip dysplasia and scoliosis**, feeding/aspiration risk, respiratory events, vision (PMID 28448108).
- **Genetic counseling:** Autosomal dominant; sib recurrence 50% if a parent carries the variant, otherwise <1% (gonadal mosaicism caveat). **Prenatal/preimplantation testing** is possible for families with a known variant (PMID 28448108).
- **Immunization / public health / environmental interventions:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** Human `NCBITaxon:9606 (Homo sapiens)` *PURA* (Gene 5813); mouse `NCBITaxon:10090 (Mus musculus)` ***Pura*** — **NCBI Gene 19290, MGI:103079**, Ensembl ENSMUSG00000043991, RefSeq NM_008989.4 / NP_033015.1, UniProt P42669 (MGI/NCBI). *PURA* is highly conserved across PUR-family proteins (paralogs *PURB*, *PURG*) (Molitor 2021 review, PMID 33777106).
- **Naturally occurring disease in other species:** No OMIA (Online Mendelian Inheritance in Animals) entry or naturally occurring companion-animal/wildlife *PURA* disease was retrieved. Not available / likely none described.
- **Comparative biology / conservation:** Pur-α and the PUR domain are evolutionarily ancient and conserved (Drosophila Pur-α homology models were used to classify human variants; PMID 29097605). Disease modeling relies on engineered animals, not natural disease.
- **Transmission / zoonosis:** Not applicable (genetic disorder).

---

## 15. Model Organisms

Evidence from the Molitor 2021 review (PMID 33777106), which synthesizes the mouse literature:

- **Model type / systems:** **Mouse (*Mus musculus*)** is the principal in-vivo model; invertebrate structural work used **Drosophila** Pur-α. In-vitro structural/biophysical assays characterized nucleic-acid binding/unwinding.
- **Genetic models:**
  - **Khalili et al. 2003 knockout:** deleted 418 nt 3′ of the TSS (129 ES cells). Homozygous mice normal at birth, then from ~2 weeks develop severe progressive tremor, reduced mobility, flaccid tail, abnormal gait, weak hindlimbs, feeding problems, poor weight gain; **seizures reported**; death within ~4 weeks without intervention; reduced proliferation in spleen, thymus, hippocampus, cerebellum.
  - **Hokkanen et al. 2012 knockout:** replaced the entire ORF + 1.8 kb 3′ flank. Similar neurological decline; survival to adolescence (~day 150) **required glucose injections (postnatal days 12–20)**; histology showed **megalencephaly** with enlarged stratum lacunosum and dentate gyrus molecular layer, and increased cerebellar/hippocampal proliferation at some time points; **dendritic MAP2 reduced and misdistributed to somata**.
  - **Barbe et al. 2016 heterozygous *Pura*+/− (Khalili line):** near-normal morphology but reduced neuron/dendrite numbers, higher spontaneous early death, gait abnormalities, **limb and abdominal hypotonia**, reduced escape-to-touch, and **significant memory deficits** — the heterozygous state is the closest genetic analog of human haploinsufficiency.
- **Phenotype recapitulation:** Mouse models reproduce **hypotonia, feeding/weight-gain failure, tremor/movement abnormality, seizures (Khalili), cytoskeletal/dendritic (MAP2) and Purkinje-cell/synaptic abnormalities, and memory/learning deficits (heterozygotes)** — mirroring the human neuromotor and neurodevelopmental phenotype.
- **Limitations:** The two knockouts **disagree on brain size and proliferation** (smaller organs/reduced proliferation vs. megalencephaly/increased proliferation), partly attributed to different constructs and proliferation markers; homozygous lethality limits adult/long-term study; models may not capture the human epileptic-encephalopathy or language/cognitive spectrum fully (PMID 33777106).
- **Applications:** Studying Pur-α's roles in neuronal cytoskeleton, dendrite/synapse development, RNA transport (MAP2), proliferation, and (via heterozygotes) haploinsufficiency-driven behavior/memory.
- **Resources:** Mouse Genome Informatics (MGI:103079); Alliance of Genome Resources. Specific KOMP/IMPC/MMRRC strain availability was not individually verified in this session.

---

## Evidence Sources (primary + key secondary)

- GeneReviews, **PURA-Related Neurodevelopmental Disorders** (Reijnders MRF, Leventer RJ, Lee BH, Baralle D, Selber P, et al.), NBK426063 — **PMID 28448108**. [NBK426063](https://www.ncbi.nlm.nih.gov/books/NBK426063/) (fetched via Europe PMC abstract; full chapter not directly accessed).
- Reijnders MRF, Janowski R, Alvi M, et al. **PURA syndrome: clinical delineation and genotype-phenotype study in 32 individuals…** *J Med Genet* 2018;55(2):104–113 — **PMID 29097605**, PMCID PMC5800346, DOI 10.1136/jmedgenet-2017-104946.
- Johannesen KM, Gardella E, Gjerulfsen CE, et al. (PURA study group). **PURA-Related Developmental and Epileptic Encephalopathy: Phenotypic and Genotypic Spectrum.** *Neurol Genet* 2021;7(6):e613 — **PMID 34790866**, PMCID PMC8592566, DOI 10.1212/NXG.0000000000000613.
- Dai W, Sun Y, Fan Y, et al. **A 25 Mainland Chinese cohort of patients with PURA-related neurodevelopmental disorders…** *Eur J Hum Genet* 2023;31(1):112–121 — **PMID 36376392**, PMCID PMC9822978, DOI 10.1038/s41431-022-01217-4.
- Molitor L, Bacher S, Burczyk S, Niessing D. **The Molecular Function of PURA and Its Implications in Neurological Diseases.** *Front Genet* 2021;12:638217 — **PMID 33777106**, PMCID PMC7990775 (open-access full text read). [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC7990775/)
- Afshar S, Ahmed W, Çelik EÖ, et al. **PURA-Related Neurodevelopmental Disorder: A Comprehensive Clinical Review…** *Cureus* 2026;18(3):e105181 — **PMID 41978590**.
- Lalani SR, et al. **Mutations in PURA cause profound neonatal hypotonia, seizures, and encephalopathy in 5q31.3 microdeletion syndrome.** *Am J Hum Genet* 2014 — **PMID 25439098** (original description; abstract via search). [PubMed](https://pubmed.ncbi.nlm.nih.gov/25439098/)
- Mouse models cited within PMID 33777106: Khalili et al. 2003; Hokkanen et al. 2012; Barbe et al. 2016.
- Reference/identifier sources: [OMIM 616158 & gene 600473 / NCBI Gene 5813](https://www.ncbi.nlm.nih.gov/gene/5813); [MedlinePlus PURA syndrome](https://medlineplus.gov/genetics/condition/pura-syndrome); [MedlinePlus PURA gene](https://medlineplus.gov/genetics/gene/pura); [NORD/GARD PURA syndrome](https://rarediseases.org/gard-rare-disease/pura-syndrome/); [Wikipedia PURA syndrome](https://en.wikipedia.org/wiki/PURA_syndrome); mouse Pura [NCBI Gene 19290](https://www.ncbi.nlm.nih.gov/gene/19290) / MGI:103079; ontology accessions via EBI OLS4.

### Notable gaps / not available
- No formal survival/life-expectancy, incidence, or validated prevalence figure; no disease-specific QoL instrument data; no methylation episignature; no human omics diagnostic signature; no ICD-10/ICD-11 or MeSH code retrieved; no naturally occurring animal disease (OMIA) entry; no interventional ClinicalTrials.gov trial (a UK natural-history study and a patient registry exist). Human UniProt accession for Pur-α was not independently confirmed (search returned the mouse accession P42669). Several primary full texts (GeneReviews chapter, the two cohort papers) were accessible only as abstracts in this session, so some per-feature "n/71" frequencies rest on indexed GeneReviews snippets rather than the opened chapter.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 14 |
| On topic | 12 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

2 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:36376392` *(abstract only)*: "a major contributor to the 5q31.3 microdeletion phenotype, but other genes likely contribute too"
  - closest text in source: "Our findings not only demonstrated that PURA haploinsufficiency was a major contributor to the important phenotypes of 5q31.3 microdeletion, but also implied that additional genes still played a role in the 5q31.3 microdeletion."
- `PMID:34790866`: "recognizable from the neonatal period"
  - closest text in source: "DISCUSSION: The PURA syndrome presents with a developmental and epileptic encephalopathy with characteristics recognizable from neonatal age, which should prompt genetic screening"
- `PMID:33777106` *(abstract only)*: "patients with identical mutations show variable penetrance"
  - closest text in source: "In recent years, genome-wide analyses of patients have resulted in the identification of a number of neurodevelopmental disorders"
- `PMID:34790866`: "patients with identical mutations show variable penetrance"
  - closest text in source: "Genotype-phenotype correlations in PURA syndrome have been inconsistent so far, and even within patients with identical variants, phenotype and severity can vary significantly"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 45 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 25 |
| Terms named correctly | 24 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0003544` (1 mention) - the report calls it "no exact "cerebral cortical white matter" term"; UBERON calls it **brain white matter**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:438216` (2 mentions), reported as "PURA-related severe neonatal hypotonia-seizures-encephalopathy syndrome due to a point mutation"
- `MGI:103079` (3 mentions), reported as "Resources:** Mouse Genome Informatics"

43 of 45 terms resolved to a current term; the rest could not be looked up either way.