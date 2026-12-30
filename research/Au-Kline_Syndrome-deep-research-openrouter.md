---
provider: openrouter
model: amazon/ergo-1.0
cached: false
start_time: '2026-12-15T17:18:58.923302'
end_time: '2026-12-15T17:23:41.759128'
duration_seconds: 282.84
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Au-Kline Syndrome
  mondo_id: MONDO:0014700
  category: Mendelian
  causal_genes: HNRNPK
  omim_id: OMIM:604916, OMIM:616580
  synonyms: AUKS; Okamoto syndrome; hydronephrosis, congenital, with cleft palate,
    characteristic facies, hypotonia, and intellectual disability; hydronephrosis,
    congenital, with cleft palate, characteristic facies, hypotonia, and mental retardation;
    neurodevelopmental disorder-craniofacial dysmorphism-cardiac defect-hip dysplasia
    syndrome due to a point mutation
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    blocked_domains: []
provider_job_id: gen-1797373140-ypRosG2scxrjbiRCEPKK
run_metadata:
  web_search: true
  upstream_provider: Amazon Bedrock
  usage:
    prompt_tokens: 328822
    completion_tokens: 55422
    total_tokens: 384244
    cost: 1.09686425
    is_byok: false
    prompt_tokens_details:
      cached_tokens: 0
      cache_write_tokens: 7105
      audio_tokens: 0
      video_tokens: 0
    cost_details:
      upstream_inference_cost: 1.09686425
      upstream_inference_prompt_cost: 0.33059825
      upstream_inference_completions_cost: 0.166266
    completion_tokens_details:
      reasoning_tokens: 35024
      image_tokens: 0
      audio_tokens: 0
    server_tool_use_details:
      web_search_requests: 50
citation_count: 27
reference_validation:
  total_references: 27
  verified: 27
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 27
  on_topic: 12
  off_topic: 4
  off_topic_references:
  - PMID:24990929
  - PMID:26638989
  - PMC:PMC6608249
  - PMC:PMC4671015
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 112
  verified: 103
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 34
  labels_matching: 33
  labels_variant: 1
  not_configured: 8
  not_configured_terms:
  - OMIM:616580
  - OMIM:604916
  - OMIM:600712
  - ORPHA:453504
  - ORPHA:352665
  - ORPHA:453499
  - MGI:99894
  - RGD:71058
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Au-Kline Syndrome
- **MONDO ID:** MONDO:0014700 (if available)
- **Causal gene(s):** HNRNPK
- **OMIM:** OMIM:604916, OMIM:616580
- **Synonyms:** AUKS; Okamoto syndrome; hydronephrosis, congenital, with cleft palate, characteristic facies, hypotonia, and intellectual disability; hydronephrosis, congenital, with cleft palate, characteristic facies, hypotonia, and mental retardation; neurodevelopmental disorder-craniofacial dysmorphism-cardiac defect-hip dysplasia syndrome due to a point mutation
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Au-Kline Syndrome** covering all of the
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

# Au–Kline Syndrome (HNRNPK-Related Neurodevelopmental Disorder): Disease Characteristics Research Report

## 1. Disease information

**Au–Kline syndrome (AUKS/AKS)** is an autosomal-dominant neurodevelopmental and multiple congenital malformation disorder caused by heterozygous pathogenic variants in **HNRNPK**—*heterogeneous nuclear ribonucleoprotein K*—at chromosome 9q21.32. The disorder is therefore also called **HNRNPK-related neurodevelopmental disorder**. Its cardinal features are congenital hypotonia, global developmental delay/intellectual disability, a characteristic facial gestalt, and variable cardiac, urinary-tract, skeletal, palatal, dental, and autonomic manifestations.[1–4]

The original report stated: **“We report a new syndrome due to loss of function variants in the heterogeneous nuclear ribonucleoprotein K gene (HNRNPK).”**[1] The original evidence comprised two de novo variants and patient-fibroblast protein data; subsequent cohorts established the wider phenotypic and variant spectrum.[1–3]

### Key identifiers

| Resource | Identifier and interpretation |
|---|---|
| MONDO | **MONDO:0014700 (Au-Kline syndrome)** |
| OMIM phenotype | **OMIM:616580 — Au–Kline syndrome; AUKS** |
| Historical OMIM phenotype | **OMIM:604916 — Okamoto syndrome**. Molecular reports support that Okamoto syndrome and AUKS are the same condition rather than disorders caused by different genes.[3,5,6] |
| Causal gene | **HNRNPK**, OMIM:600712; **HGNC:5044 (HNRNPK)**; NCBI Gene 3190; Ensembl ENSG00000165119; UniProt P61978 |
| Orphanet | **ORPHA:453504**, point-mutation subtype; **ORPHA:352665**, 9q21.3-microdeletion subtype; **ORPHA:453499**, parent disorder encompassing the HNRNPK-related syndrome |
| SNOMED CT | **1222710008**, neurodevelopmental disorder, craniofacial dysmorphism, cardiac defect, skeletal anomalies syndrome; also mapped to “Au Kline syndrome” and “Okamoto syndrome” in MedGen |
| MedGen/UMLS | MedGen UID 900671, concept **C4225274**; the point-mutation Orphanet record also carries UMLS C5848390 |
| ICD-10 | **Q87.8**, “Other specified congenital malformation syndromes, not elsewhere classified”—a broad mapping, not an AUKS-specific code |
| ICD-11 | **LD2F.1Y**, “Other specified syndromes with multiple structural anomalies, not of environmental origin”—also a residual/broad category rather than a unique AUKS code |
| GeneReviews | NBK540283; PMID:30998304; created 2019-04-18, updated **2024-02-01** |
| MeSH | No standalone AUKS-specific MeSH descriptor was verified in the sources consulted |

Sources: [MedGen](https://www.ncbi.nlm.nih.gov/medgen/900671), [Orphanet ORPHA:453504](http://www.orpha.net/consor/cgi-bin/OC_Exp.php?Expert=453504&lng=EN), [Orphanet ORPHA:453499](http://www.orpha.net/consor/cgi-bin/OC_Exp.php?Expert=453499&lng=en), and [UniProt P61978](https://www.uniprot.org/uniprotkb/P61978/entry).

### Synonyms and alternative names

- AUKS; AKS
- Au–Kline–Okamoto syndrome
- Okamoto syndrome
- HNRNPK-related neurodevelopmental disorder
- Neurodevelopmental disorder–craniofacial dysmorphism–cardiac defect–skeletal anomalies syndrome
- Neurodevelopmental disorder–craniofacial dysmorphism–cardiac defect–hip dysplasia syndrome due to a point mutation
- Congenital hydronephrosis with cleft palate, characteristic facies, hypotonia, and intellectual disability/mental retardation
- Historically, some cases were described as “Kabuki-like syndrome” or “atypical Kabuki syndrome”; these are historical clinical descriptions, not evidence that KMT2D or KDM6A is the causal gene.[2,5,7]

### Evidence provenance

This report is based on **aggregated disease-level resources**—GeneReviews, OMIM/MedGen, and Orphanet—and on **published human case reports, case series, and research cohorts**, not on a new EHR analysis. The principal clinical sources are the original two-patient report,[1] a 12-patient review,[2] and a 32-person molecularly characterized cohort.[3] Model-organism and in-vitro findings are explicitly distinguished from human clinical evidence below.

---

## 2. Etiology

### Primary causal factors

The initiating lesion is a **heterozygous germline HNRNPK pathogenic variant**, usually arising **de novo**. Variant classes include:

- Nonsense and frameshift variants
- Canonical and noncanonical splice-site variants
- Deep intronic variants affecting splicing
- Missense variants, including recurrent p.Glu85Lys
- Small in-frame insertions/deletions
- Heterozygous 9q21.3 deletions encompassing HNRNPK and, in some cases, neighboring genes[1–4,12]

Loss-of-function variants support **HNRNPK haploinsufficiency** as the principal mechanism. In the original fibroblast experiment, hnRNP K expression in one proband was **48.5% of control levels** (p<0.01), consistent with reduced dosage rather than a simple dominant-negative effect.[1] Some missense and intronic variants instead appear to produce **partial loss of function**, helping explain milder presentations.[3,12]

Larger 9q21.3 deletions can produce an overlapping but potentially more extensive phenotype because additional genes are deleted; this is a contiguous-gene mechanism, not evidence for another AUKS causal gene.[2]

### Genetic risk factors and genotype–phenotype relationships

- **Variant class is the best-established modifier of disease burden.** In the 2024 GeneReviews synthesis:
  - Congenital heart defects occurred in approximately **86% of loss-of-function cases versus 23% of missense cases**.
  - Cleft palate had been reported only with loss-of-function/splice variants.
  - Microcephaly had been observed only with loss-of-function variants.
  - Craniosynostosis occurred predominantly with loss-of-function variants.
  - Scoliosis was reported in more than two-thirds of loss-of-function cases versus approximately 15% of missense cases.
  - High pain tolerance occurred in about two-thirds of loss-of-function cases versus about one-fifth of missense cases.
  - Loss-of-function variants generally produced moderate-to-severe intellectual disability; outcomes with missense variants could be milder.[4]
- These are **probabilistic cohort associations**, not deterministic predictions for an individual. Variable expressivity has been observed even with recurrent missense variants such as p.Glu85Lys.[3]
- A historical ExAC analysis reported **pLI = 1.0**, supporting loss-of-function intolerance.[2] ClinGen dosage curation, displayed by NCBI and last evaluated 2023-08-23, lists **“sufficient evidence for dosage pathogenicity” for haploinsufficiency**, with no evidence available for triplosensitivity.[17]
- No validated modifier gene, common susceptibility locus, protective allele, or founder allele has been established.

### Environmental and other risk factors

No environmental toxin, occupational exposure, nutritional factor, infection, or lifestyle exposure has been shown to cause AUKS or materially modify its penetrance. Most affected children have unaffected parents and no relevant family history because the variant is de novo. Advanced parental age, sex-specific susceptibility, and gene–environment interactions have not been adequately studied and should not be presented as established risk factors.[1–4]

### Protective factors

No genetic or environmental protective factor has been demonstrated. Early diagnosis and surveillance may reduce preventable complications, but this is **tertiary prevention**, not protection against occurrence of the syndrome.

---

## 3. Phenotypes

### Frequency, onset, and severity

The frequencies below are from the 2024 GeneReviews synthesis of a well-characterized research cohort; they are **not population prevalence estimates**, and denominators vary because not every feature was assessed in every participant.[3,4]

| Domain | Clinical characteristics and reported frequency | HPO mappings and course |
|---|---|---|
| Core neurodevelopment | **Hypotonia 32/32 (100%)**; developmental delay/intellectual disability **32/32 (100%)**. Hypotonia is congenital and may persist into adulthood. Loss-of-function variants usually cause moderate-to-severe ID; some missense cases are milder. | **HP:0001252 (Hypotonia)**; **HP:0001263 (Global developmental delay)**; **HP:0001249 (Intellectual disability)** |
| Facial gestalt | **26/31 (84%)** met five of six proposed diagnostic facial features. Features include long face, shallow orbits, long palpebral fissures, broad nasal ridge/thick alae nasi, exaggerated Cupid’s bow, and large/bifid or deeply grooved tongue. Ptosis, downturned mouth, coarse features, open mouth, and prominent/simplified ears are also common. The face may be rounder in infancy and elongate with age. | **HP:0000276 (Long face)**; **HP:0000586 (Shallow orbits)**; **HP:0000637 (Long palpebral fissure)**; **HP:0000508 (Ptosis)**; **HP:0000431 (Wide nasal bridge)**; **HP:0000430 (Underdeveloped nasal alae)**; **HP:0002263 (Exaggerated cupid's bow)**; **HP:0002714 (Downturned corners of mouth)**; **HP:0002711 (Exaggerated median tongue furrow)**; **HP:0000158 (Macroglossia)**; **HP:0000194 (Open mouth)** |
| CNS structure and seizures | Broadly defined CNS imaging abnormalities were reported in **15/30 (50%)**, generally nonspecific. More characteristic findings include corpus-callosum hypoplasia, gray-matter heterotopia, delayed myelination/hypomyelination, and spinal syrinx. Epilepsy is uncommon: approximately **3%**. | **HP:0002079 (Hypoplasia of the corpus callosum)**; **HP:0002282 (Gray matter heterotopia)**; **HP:0012448 (Delayed myelination)**; **HP:0003396 (Syringomyelia)**; **HP:0001250 (Seizure)** |
| Craniofacial, palate, and dental | **Craniosynostosis 7/31 (23%)**, usually metopic/sagittal, with metopic ridging also common. **Cleft palate 8/21 (38%)**; high/narrow palate and bifid uvula also occur. Malocclusion/open bite, oligodontia, and bruxism are frequent. | **HP:0001363 (Craniosynostosis)**; **HP:0000175 (Cleft palate)**; **HP:0000218 (High palate)**; **HP:0000193 (Bifid uvula)**; **HP:0000689 (Dental malocclusion)**; **HP:0010807 (Open bite)**; **HP:0000677 (Oligodontia)**; **HP:0003763 (Bruxism)** |
| Cardiovascular | **Congenital heart defects 20/32 (63%)**. Ventricular septal defect is most common; atrial septal defect, bicuspid aortic valve, atrioventricular septal defect, and complex lesions occur. Three individuals had aortic dilatation; two had left-ventricular noncompaction cardiomyopathy. | **HP:0001627 (Abnormal heart morphology)**; **HP:0001629 (Ventricular septal defect)**; **HP:0001631 (Atrial septal defect)**; **HP:0001647 (Bicuspid aortic valve)** |
| Genitourinary | **Hydronephrosis 16/31 (52%)**, often prenatal and associated with vesicoureteral reflux or obstructive uropathy. Neurogenic bladder, recurrent urinary infection, and severe obstructive disease can occur. **Cryptorchidism 13/17 males (76%)**. | **HP:0000126 (Hydronephrosis)**; **HP:0000076 (Vesicoureteral reflux)**; **HP:0000028 (Cryptorchidism)** |
| Skeletal and growth | **Scoliosis 12/31 (39%)**; congenital hip dysplasia in about one-third; vertebral segmentation defects, talipes equinovarus, pes planus, hypermobility, and occasional contractures or polydactyly. **Growth deficiency approximately 30%**. Microcephaly has been reported mainly with loss-of-function variants. | **HP:0002650 (Scoliosis)**; **HP:0001385 (Hip dysplasia)**; **HP:0003422 (Vertebral segmentation defect)**; **HP:0001762 (Talipes equinovarus)**; **HP:0001763 (Pes planus)**; **HP:0001382 (Joint hypermobility)**; **HP:0001510 (Growth delay)**; **HP:0000252 (Microcephaly)** |
| Feeding, gastrointestinal, and muscle | **Feeding difficulties approximately 40%**; constipation is common, with gastroesophageal reflux, delayed gastric emptying, recurrent vomiting, gastroparesis, and occasionally intestinal pseudo-obstruction. Long-term gastrostomy support is uncommon but reported. **Muscle weakness approximately 40%**, sometimes with fatigability. | **HP:0008872 (Feeding difficulties in infancy)**; **HP:0002019 (Constipation)**; **HP:0002020 (Gastroesophageal reflux)**; **HP:0002579 (Gastrointestinal dysmotility)**; **HP:0002578 (Gastroparesis)**; **HP:0001324 (Muscle weakness)**; **HP:0003388 (Easy fatigability)** |
| Hearing and vision | **Hearing loss 5/22 (23%)**, conductive from middle-ear disease and/or sensorineural. Myopia, hyperopia, optic-nerve hypoplasia, and coloboma are reported. | **HP:0000365 (Hearing impairment)**; **HP:0000407 (Sensorineural hearing impairment)**; **HP:0000405 (Conductive hearing impairment)**; **HP:0000545 (Myopia)**; **HP:0000540 (Hypermetropia)**; **HP:0000609 (Optic nerve hypoplasia)**; **HP:0000589 (Coloboma)** |
| Autonomic and other neurologic features | **Hyporeflexia/areflexia 12/31 (39%)**; **high pain tolerance 11/30 (37%)**. GeneReviews describes autonomic dysfunction in more than one-third, including abnormal sweating, heat intolerance, recurrent fevers, and gastrointestinal dysmotility. | **HP:0001315 (Reduced tendon reflexes)**; **HP:0001284 (Areflexia)**; **HP:0007328 (Impaired pain sensation)**; **HP:0012332 (Abnormal autonomic nervous system physiology)**; **HP:0002046 (Heat intolerance)**; **HP:0001954 (Recurrent fever)** |
| Endocrine, bone, skin, and respiratory | Osteopenia and fractures, hypothyroidism, skin laxity, inverted or supernumerary nipples, and occasional nocturnal hypoventilation/obstructive sleep apnea have been reported. These are variable, not universal, features. | **HP:0000938 (Osteopenia)**; **HP:0000821 (Hypothyroidism)**; **HP:0003186 (Inverted nipples)**; **HP:0002558 (Supernumerary nipple)**; **HP:0002877 (Nocturnal hypoventilation)** |
| Prenatal presentation | Increased nuchal translucency, cystic hygroma/hydrops, hydronephrosis, congenital heart disease, and occasional callosal or other brain findings may be detected prenatally. | **HP:0010880 (Increased nuchal translucency)**; **HP:0000476 (Cystic hygroma)** |

Clinical sources: [2–4]; HPO mappings: [Orphanet ORPHA:453504](https://www.orpha.net/en/disease/sign/453504) and [ORPHA:453499](https://www.orpha.net/en/disease/sign/453499).

### Behavioral and psychiatric phenotype

Behavioral data are sparse. In the small subsets with available information, GeneReviews lists autism spectrum disorder in **2/13**, ADHD in **2/14**, anxiety in **2/14**, obsessive-compulsive disorder in **1/14**, and impulse-control problems in **1/14**. Autism appears uncommon relative to the universal developmental phenotype, but these small denominators should not be converted into population rates.[4]

### Functional and quality-of-life impact

- **Communication:** In older individuals with loss-of-function variants, 9/12 used some verbal communication, but only 3/12 used phrases; 8/11 used signs or communication devices. Early augmentative and alternative communication is therefore important.[4]
- **Mobility:** Independent ambulation was achieved by **5/11** older loss-of-function cases, compared with **8/9** individuals with missense variants; 6/9 missense cases walked before age three.[4]
- **Daily living:** Many individuals need long-term educational, communication, mobility, feeding, and caregiver support. Hypotonia, skeletal deformity, sensory impairment, bowel dysmotility, and recurrent medical procedures can compound the effect of intellectual disability.
- **Measurement gap:** No AUKS-specific EQ-5D, SF-36, PROMIS, or disease-specific quality-of-life study was identified. Functional outcomes should be captured separately from medical malformation counts.

---

## 4. Genetic and molecular information

### Gene and protein

- **Gene:** HNRNPK, 9q21.32
- **Identifiers:** HGNC:5044; OMIM:600712; NCBI Gene 3190; Ensembl ENSG00000165119
- **Protein:** hnRNP K, UniProt P61978; canonical sequence 463 amino acids
- **Structure:** Three K-homology nucleic-acid-binding domains—KH1, KH2, and KH3—plus regions mediating protein interactions and nuclear/cytoplasmic shuttling
- **Normal localization:** Nucleus/nucleoplasm and cytoplasm, with context-dependent association with chromatin, spliceosomal complexes, and RNA granules
- **Normal functions:** DNA/RNA binding, transcriptional activation/repression, chromatin regulation, RNA processing and splicing, mRNA stability, translation, and signal-transduction integration.[1,11,13,18]

Transcript nomenclature matters: older AUKS literature generally uses **NM_002140.3 or NM_002140.4**, whereas current ClinVar records display **NM_031263.4 as MANE Select**. Variant records should always retain the transcript version and genome build.[1,3,15,16]

### Representative pathogenic variants and variant classes

| Variant example | Class and evidence |
|---|---|
| **NM_002140.3:c.953+1dupG** | One of the original de novo variants; predicted splice/frameshift loss of function. ClinVar variation **212775** contains pathogenic AUKS assertions.[1,15] |
| **NM_002140.3:c.257G>A** | Original de novo splice-donor variant. Patient fibroblasts showed hnRNP K expression at 48.5% of control, supporting haploinsufficiency.[1] |
| **NM_031263.4:c.859C>T (p.Arg287Ter)** | Nonsense variant; ClinVar **VCV000503603.5** displays a pathogenic assertion, with the review-status limitations shown in ClinVar.[16] |
| **NM_002140.4:c.998dupA / c.999C>A (p.Tyr333Ter)** and other truncating variants | Frameshift/nonsense loss-of-function examples in human cohorts.[2,3] |
| **NM_002140.4:c.253G>A (p.Glu85Lys)** | Recurrent de novo missense variant. Several carriers had an **intermediate** AUKS DNA-methylation signature and relatively mild disease, supporting pathogenicity with residual function rather than complete absence of protein.[3] |
| **NM_002140.4:c.214-77G>A** | Deep intronic candidate variant associated with a positive AUKS episignature in the 2022 study.[3] |
| **NM_002140.4:c.1192-3C>A (p.Leu398ValfsTer21)** | Intronic splice variant studied in 2025. Minigene experiments demonstrated abnormal splicing; the mutant protein retained partial function and the patient had an intermediate episignature and mild AUKS.[12] |
| **arr[hg19] 9q21.32(86,328,837_86,592,487)x1 dn** | De novo 264-kb deletion encompassing HNRNPK and three neighboring genes plus a microRNA; illustrates that chromosomal microarray can identify a subset of cases.[2] |

ClinVar classifications and review status can change; current records should be consulted before using an individual variant for clinical decision-making.

### Detection yield and functional interpretation

In the GeneReviews testing table, sequence analysis accounted for **70/75** reported cases and deletion/duplication analysis for **5/75**. These are case-series proportions, not population-based test sensitivity. Five known deep intronic variants required genome-level detection and could be missed by exome-based platforms.[4]

- **Loss of function:** Haploinsufficiency is best established for truncating and canonical splice variants.
- **Partial loss of function:** Supported for selected missense and intronic variants by functional assays and intermediate episignatures.[3,12]
- **Dominant-negative or gain-of-function mechanism:** Not established for AUKS.
- **Germline versus somatic:** AUKS is a constitutional germline disorder. Somatic HNRNPK alterations in myeloid malignancy are a separate cancer-biology context and should not be coded as AUKS.[10]
- **Population frequency:** Reported disease variants are generally rare de novo events. Exact gnomAD/TOPMed frequencies must be assessed variant by variant; no common AUKS susceptibility allele or meaningful population carrier frequency has been established.
- **Pseudogene caution:** HNRNPKP2/HNRNPKP4 homology can complicate cDNA and protein studies in blood or buccal samples, potentially obscuring abnormal splicing.[12]

### Modifier genes and contiguous deletions

No modifier gene for HNRNPK point-variant cases has been validated. In deletion cases, neighboring genes such as **GKAP1, C9ORF64, KIF27, MIR7-1**, and, in larger deletions, **NTRK2**, may contribute additional features. These are contiguous-gene effects rather than proven modifiers of point-variant AUKS.[1,2]

### Epigenetic information

A 2022 study identified a blood-derived AUKS DNA-methylation signature comprising **429 signature CpGs**, distinct from controls and from the KMT2D-related Kabuki syndrome signature. Discovery used six loss-of-function cases and 16 matched controls, with three additional validation cases and a larger testing cohort.[3]

The authors concluded: **“Some individuals with missense variants have an ‘intermediate’ DNAm signature that parallels their milder clinical presentation, suggesting the presence of an epi-genotype phenotype correlation.”**[3]

The episignature is a useful variant-interpretation and clinical-delineation tool, but it should not be interpreted as proof that methylation changes are the upstream cause of AUKS; they may be downstream biomarkers of HNRNPK dysfunction. Larger independent validation remains desirable.

---

## 5. Environmental information

- **Environmental causes:** None established.
- **Lifestyle factors:** No demonstrated effect on disease occurrence.
- **Infectious agents:** AUKS is not an infectious disease, and no pathogen has been shown to trigger it.
- **Relevant secondary exposures:** Urinary infection can complicate reflux/obstructive uropathy; aspiration and postoperative respiratory complications can occur in severely affected individuals. These are complications, not environmental causes.[2,4]
- **Gene–environment interaction:** No specific interaction has been demonstrated. Variable expressivity is currently better explained by variant class and unknown genetic/developmental factors than by a documented environmental exposure.

---

## 6. Mechanism / pathophysiology

### Ordered causal chain

The following chain separates demonstrated findings from inference:

1. **A germline heterozygous HNRNPK variant leads to reduced HNRNPK dosage or altered hnRNP K function.**  
   Demonstrated for a splice variant by reduced fibroblast protein; inferred for many other variants from variant class and cohort data.[1]

2. **Reduced functional hnRNP K leads to altered DNA/RNA binding and protein–nucleic-acid complex formation in nucleus and cytoplasm.**  
   This follows from the protein’s normal functions; the precise affected targets in each AUKS tissue are not fully mapped.[1,11,13,18]

3. **Altered nucleic-acid regulation leads to abnormal transcription, chromatin regulation, pre-mRNA splicing, RNA stability, and translation.**  
   These are established hnRNP K functions, but their relative contributions to AUKS are not quantitatively established.[1,11,13]

4. **Disrupted developmental gene-expression programs lead to abnormal development of multiple organs.**  
   This step is biologically plausible and supported by the multisystem phenotype, but no single downstream pathway explains all AUKS features.

5. **Neural branch:** HNRNPK dysfunction in developing neural cells is inferred to impair neuronal differentiation, connectivity, and synaptic function, leading to corpus-callosum/white-matter abnormalities, hypotonia, developmental delay, intellectual disability, and speech/motor impairment.  
   A direct neuronal mechanism is supported only by a model: in rat hippocampal neurons, hnRNP K knockdown reduced dendritic-spine density and impaired ERK1/2-dependent long-term potentiation.[9]

6. **Craniofacial/skeletal/connective-tissue branch:** HNRNPK dysfunction in developmental mesenchymal, osteogenic, chondrogenic, and related cell populations is inferred to cause craniosynostosis, vertebral segmentation defects, hip dysplasia, scoliosis, palatal/tongue anomalies, and variable bone-density abnormalities.  
   hnRNP K is necessary for osteoclast differentiation in cellular models, but the direction and tissue specificity of skeletal dysregulation in AUKS are not established.[11,19]

7. **Cardiac/renal/urogenital branch:** HNRNPK dysfunction during organogenesis is inferred to produce congenital heart defects, vesicoureteral reflux/obstruction with hydronephrosis, and cryptorchidism.  
   These associations are clinically demonstrated, but the upstream tissue-specific pathways remain largely unknown.[2–4]

8. **Variant class modifies residual function, which results in different malformation burdens and DNA-methylation patterns.**  
   Supported by human cohorts: complete/severe loss of function generally produces the classic syndrome, whereas selected missense/intronic variants produce partial loss, intermediate episignatures, and milder phenotypes.[3,4,12]

9. **Primary developmental defects lead to secondary complications**, including renal scarring/infection, feeding failure, progressive scoliosis, respiratory compromise, and functional disability.  
   This downstream clinical sequence is observed in patients; autonomic dysfunction may also represent a primary neurologic component rather than solely a secondary complication.[2,4]

### Molecular pathways and cellular processes

| Pathway/process | Evidence and relevance to AUKS |
|---|---|
| **ERK1/2–GluA1 synaptic-plasticity pathway** | In embryonic rat hippocampal neurons, hnRNP K was required for ERK1/2 activation, GluA1-S845 phosphorylation/surface delivery, dendritic-spine maintenance, and long-term potentiation. The authors state that **“hnRNP K knockdown prevents ERK cascade activation and GluA1-S845 phosphorylation and surface delivery, which are essential steps for LTP.”** This is model-organism/in-vitro evidence, not direct proof in AUKS brain.[9] |
| **PI3K/Akt–GSK3β–ERK and NF-κB/NFATc1 signaling** | In osteoclast precursor models, hnRNP K translocates to the cytoplasm and is required for RANKL-induced osteoclast differentiation. This provides a plausible skeletal-biology link but does not establish that excessive or deficient osteoclast activity explains any particular AUKS skeletal feature.[19] |
| **CDKN1A/p21 mRNA regulation in muscle progenitors** | A 2023 mouse study found that hnRNP K binds Cdkn1a mRNA and influences its stability; depletion increased Cdkn1a expression, promoted premature cell-cycle exit/differentiation, and impaired muscle regeneration.[8] |
| **p53/p21, C/EBP, and STAT3 pathways** | Hnrnpk-haploinsufficient mice developed hematopoietic abnormalities and tumors with reduced p21 activation, altered C/EBP levels, and STAT3 activation. This is primarily a cancer-model result and should not be treated as the established mechanism of human AUKS or as proof of an AUKS cancer-risk indication.[10] |
| **Autophagy, metabolism, inflammation, immunity** | No consistent AUKS-specific autophagy defect, primary metabolic signature, autoimmune process, or immunodeficiency has been established. Reported abnormal muscle biopsies are heterogeneous and do not justify classifying AUKS as a mitochondrial disease.[2,4] |

### Ontology suggestions for normal HNRNPK biology

These terms are appropriate **candidate annotations for HNRNPK function**, but not every term has been experimentally shown to be perturbed in AUKS tissue:

- **Molecular functions:** **GO:0003723 (RNA binding)**; **GO:0003677 (DNA binding)**; **GO:0003682 (chromatin binding)**; **GO:0003729 (mRNA binding)**
- **Biological processes:** **GO:0006338 (chromatin remodeling)**; **GO:0006357 (regulation of transcription by RNA polymerase II)**; **GO:0008380 (RNA splicing)**; **GO:0048255 (mRNA stabilization)**; **GO:0006412 (translation)**; **GO:0007165 (signal transduction)**
- **Cellular components:** **GO:0005634 (nucleus)**; **GO:0005654 (nucleoplasm)**; **GO:0005737 (cytoplasm)**; **GO:0000785 (chromatin)**; **GO:0071013 (catalytic step 2 spliceosome)**

Sources for normal protein functions/localization: UniProt P61978 and reviews.[11,13,18]

### Molecular profiling and advanced technologies

- **Epigenomics:** The 429-CpG blood episignature is the best-developed AUKS-specific molecular classifier.[3]
- **Transcriptomics:** A single 2022 case report using peripheral-blood RNA sequencing reported **42 aberrantly expressed genes and 86 aberrantly spliced genes** (p<0.01), with enrichment in protein binding, transcriptional regulation, and nervous-system functions. This is hypothesis-generating evidence from one patient, not a validated diagnostic transcriptome signature.[7]
- **Proteomics, metabolomics, and lipidomics:** No validated AUKS-specific signature was identified.
- **Single-cell/spatial transcriptomics:** No AUKS-patient single-cell or spatial-transcriptomic study was identified. A 2024 hnRNP review compiles human and mouse brain expression resources, but these are normal-expression datasets rather than AUKS disease maps.[13]
- **Functional genomics:** Patient fibroblasts, minigene splicing assays, luciferase assays, siRNA neuronal models, and engineered mouse cells provide functional evidence, but no comprehensive CRISPR screen has defined the AUKS developmental pathway.[1,8,9,12]

---

## 7. Anatomical structures affected

### Organ and system level

Principal clinically affected structures include:

- **Brain and spinal cord:** **UBERON:0000955 (brain)** and **UBERON:0001130 (vertebral column)**. Manifestations include developmental delay/ID, corpus-callosum and white-matter abnormalities, heterotopia, hypotonia, and spinal syrinx.
- **Heart:** **UBERON:0000948 (heart)**—septal defects, conotruncal/complex lesions, aortic dilatation, and occasional cardiomyopathy.
- **Kidney and urinary tract:** **UBERON:0002113 (kidney)**—hydronephrosis, reflux/obstructive uropathy, recurrent infection, and potential secondary renal impairment.
- **Tongue and craniofacial structures:** **UBERON:0001723 (tongue)**—macroglossia, deep median furrow/bifid tongue; palate, teeth, cranial sutures, orbits, ears, and facial skeleton are also affected.
- **Testis:** **UBERON:0000473 (testis)**—cryptorchidism reflects abnormal testicular descent rather than a demonstrated primary endocrine defect.
- Additional involvement includes skeletal muscle and autonomic nerves, gastrointestinal tract, eye, auditory system, thyroid, bone, and skin.[2–4]

### Tissue and cell level

- **CL:0000057 (fibroblast):** Patient fibroblasts provided direct evidence of reduced hnRNP K expression for one variant, although fibroblasts are not necessarily the principal disease-relevant cell type.[1]
- **CL:0000540 (neuron):** Rat neuronal cultures support a role in dendritic spines and synaptic plasticity.[9]
- **CL:0000092 (osteoclast):** Cellular experiments demonstrate a requirement for hnRNP K in osteoclast differentiation; relevance to individual AUKS skeletal findings remains inferential.[19]
- Neural progenitors, cardiac precursors, renal/urinary-tract progenitors, chondrocytes, osteoblasts, and skeletal-muscle progenitors are plausible developmental targets, but AUKS-specific human cell-type mapping is not yet available.

### Subcellular level

Relevant compartments are **GO:0005634 (nucleus)**, **GO:0005654 (nucleoplasm)**, **GO:0005737 (cytoplasm)**, **GO:0000785 (chromatin)**, and **GO:0071013 (catalytic step 2 spliceosome)**. No primary mitochondrial, lysosomal, or peroxisomal compartment defect has been established.

### Lateralization

There is **no fixed lateralization**. Ptosis can be asymmetric; renal, testicular, cardiac, and skeletal findings may be unilateral or bilateral. Laterality should be recorded per individual rather than assigned at disease level.[2,4]

---

## 8. Temporal development

- **Typical onset:** Prenatal or neonatal. Orphanet lists antenatal, neonatal, and infancy onset. Prenatal clues include increased nuchal translucency, cystic hygroma/hydrops, hydronephrosis, and some cardiac or brain anomalies.[2,14]
- **Early childhood:** Hypotonia, feeding difficulty, developmental delay, dysmorphism, and organ malformations become clinically apparent. Craniosynostosis requires surveillance during early infancy.[4]
- **Progression pattern:** AUKS is best conceptualized as a **chronic developmental disorder**, not a relentlessly neurodegenerative one. The genetic lesion is static, but scoliosis, growth restriction, dental problems, endocrine issues, aortic findings, and renal complications can emerge or evolve.
- **Developmental trajectory:** Motor skills can continue improving into late childhood and adolescence, although many individuals remain dependent for communication and daily activities.[2,4]
- **Stages/remission:** No formal disease stages, spontaneous remission, or treatment-induced remission of the underlying disorder exists. Individual manifestations may resolve or improve with development or standard treatment.
- **Critical intervention windows:** Prenatal/neonatal diagnosis, early baseline organ assessment, infant craniosynostosis surveillance, early developmental intervention, timely cardiac/urologic/orthopedic treatment, and monitoring of scoliosis until skeletal maturity.

---

## 9. Inheritance and population

| Feature | Current understanding |
|---|---|
| Inheritance | Autosomal dominant; **HGNC:5044 (HNRNPK)** is on an autosome |
| Typical origin | De novo heterozygous pathogenic variant. GeneReviews states that all probands reported to date had AUKS due to a de novo variant.[4] |
| Risk to offspring | Each child of an affected individual has a theoretical **50%** risk of inheriting the variant |
| Risk to siblings | If the variant is absent from both parents’ leukocyte DNA, GeneReviews estimates approximately **1%** recurrence risk, allowing for germline/somatic mosaicism; this is a general counseling estimate, not an AUKS-specific measured rate |
| Germline mosaicism | Biologically possible; parental leukocyte testing can miss low-level somatic or germline-only mosaicism. No robust AUKS-specific mosaicism frequency has been established |
| Penetrance | Not formally quantified. Loss-of-function cases appear highly penetrant in ascertained cohorts; mild missense cases may be underascertained |
| Expressivity | Markedly variable, including within recurrent variant classes |
| Anticipation | Not expected; AUKS is not a repeat-expansion disorder, and anticipation has not been demonstrated |
| Consanguinity | Not expected to be a major factor for a typically de novo autosomal-dominant disorder |
| Prevalence | **Unknown as a measured population prevalence.** Orphanet lists **<1/1,000,000**. GeneReviews states: **“Prevalence is currently unknown.”** The authors were aware of **more than 75 affected individuals worldwide**, with more than 40 formally reported.[4,14] |
| Incidence | Unknown |
| Carrier frequency | Not meaningfully established; most cases are de novo rather than inherited from unaffected carriers |
| Sex ratio | Both males and females are affected; no reliable sex skew has been demonstrated |
| Geography/ethnicity | Cases have been reported across North America, Europe, Asia, the Middle East, Australia, and South America. No endemic population or founder effect is established; apparent distribution is strongly influenced by access to sequencing |
| Founder variants | None established. Recurrent variants such as p.Glu85Lys have generally occurred de novo rather than as a demonstrated population founder allele |

---

## 10. Diagnostics

### Clinical diagnostic criteria

The 2022 criteria require **all three major criteria** for a clinical diagnosis:[3]

1. **Global developmental delay or intellectual disability**, with DQ or IQ below 70
2. **Congenital hypotonia**
3. **At least five of six facial features:**
   - Long face
   - Shallow orbits
   - Apparently increased palpebral-fissure length
   - Broad nasal ridge and/or thick alae nasi with narrow nares
   - Exaggerated, widened M-shaped Cupid’s bow
   - Large or bifid tongue and/or deep midline groove

Developmental delay plus hypotonia and four facial features can be considered **possible AUKS**. Ptosis and a downturned mouth are common supportive features but are not among the six scored features. Molecular confirmation remains necessary even when the clinical phenotype is highly suggestive.[3,4]

### Establishing the molecular diagnosis

Diagnosis is established by identifying a **heterozygous pathogenic or likely pathogenic HNRNPK variant**.[4]

1. **If AUKS is clinically suspected:**  
   - Perform HNRNPK sequence analysis first.  
   - If negative, perform gene-targeted deletion/duplication analysis.  
   - A multigene panel including HNRNPK and differential-diagnosis genes is often efficient; verify that the panel includes deletion/duplication analysis and actually includes HNRNPK.[4]

2. **If the phenotype is atypical, mild, or not recognized:**  
   - Trio exome sequencing is a common route to diagnosis and can establish de novo inheritance.  
   - Genome sequencing is an alternative and is particularly useful when a deep intronic variant is suspected or exome sequencing is negative.[3,4]

3. **If a variant of uncertain significance is found:**  
   - Assess phenotype, inheritance, variant class, RNA splicing evidence, and current ClinVar/ClinGen information.  
   - Consider the AUKS DNA-methylation episignature as an adjunct, especially for missense/intronic variants.[3,4,12]  
   - RNA studies can help but may be falsely reassuring because of HNRNPK pseudogene homology or tissue-specific expression; a minigene assay may be required.[12]

4. **Chromosomal microarray:** Useful for 9q21.3 microdeletions encompassing HNRNPK, but not for ordinary sequence variants. Karyotyping is usually normal, and FISH is useful only for a specifically targeted structural lesion.[1,2,4]

5. **Not routinely indicated:** Mitochondrial DNA testing or repeat-expansion testing does not address the established AUKS mechanism.

### Baseline clinical evaluation

Recommended evaluations after molecular diagnosis include:[4]

- Growth parameters, nutritional status, and developmental/speech-language assessment
- Neurologic assessment for seizures and dysautonomia; EEG only if clinically indicated
- Brain MRI when neurologic symptoms warrant it; spine MRI if syrinx is a concern
- Clinical craniosynostosis assessment and ENT/craniofacial evaluation
- **Echocardiography** for structural defects, aortic dimensions, and cardiomyopathy
- **Renal ultrasound**, with voiding cystourethrography when reflux/obstruction is suspected
- Testicular examination
- Feeding/gastrointestinal assessment and swallow study when indicated
- Spine radiographs, hip imaging, and orthopedic assessment
- Audiology and ophthalmology evaluations
- Dental/orthodontic assessment
- TSH/free T4 consideration and bone densitometry when fracture history or osteopenia is relevant
- Sleep assessment/polysomnography if symptoms suggest apnea or hypoventilation

There is **no diagnostic blood, urine, enzyme, or metabolic biomarker**. Routine laboratory testing is used to assess complications rather than establish AUKS. Muscle biopsy is not routinely required; reported findings such as type-1 fiber atrophy or mitochondrial complex-I deficiency are inconsistent and nonspecific.[2,4]

### Differential diagnosis

| Disorder | Helpful distinctions |
|---|---|
| **Kabuki syndrome — KMT2D/KDM6A** | Most important overlap. Kabuki more typically has arched/broad eyebrows, short columella with depressed nasal tip, prominent lower lateral lid eversion, lip pits, and immunodeficiency; craniosynostosis is rare. AUKS is favored by long face, shallow orbits, macroglossia/deep median tongue groove, broad nasal ridge, severe ID, and craniosynostosis.[2–4] |
| **Noonan-spectrum disorders** | Share ptosis, short stature, cryptorchidism, and prenatal nuchal findings. Noonan is favored by its own facial gestalt, hypertrophic cardiomyopathy, coagulation abnormalities, or myelodysplasia rather than the AUKS tongue/facial pattern.[4] |
| **Shprintzen–Goldberg syndrome — SKI** | Shares craniosynostosis, shallow orbits, palate anomalies, and skeletal findings; marfanoid habitus, arachnodactyly, and camptodactyly favor SKI-related disease.[4] |
| **Simpson–Golabi–Behmel syndrome — GPC3/GPC4** | Shares coarse features, macroglossia, polydactyly, and supernumerary nipples; X-linked inheritance, male predominance, overgrowth, polyhydramnios, and macrostomia favor SGBS.[4] |
| **9q21.3 microdeletion syndrome** | Phenotypically overlapping but may have additional features attributable to neighboring genes; distinguished by chromosomal microarray/genome sequencing. |
| **Okamoto syndrome** | A historical synonym, not a separate differential diagnosis once an HNRNPK variant is identified.[3,5,6] |

### Screening

- No population newborn-screening program or general carrier-screening program is recommended.
- Prenatal ultrasound findings are nonspecific; molecular testing is diagnostic rather than screening.
- After a familial variant is known, targeted prenatal testing and preimplantation genetic testing are technically possible through genetic counseling.
- Routine parental testing is recommended to confirm de novo status and refine recurrence counseling.[4]

---

## 11. Outcome and prognosis

### Survival and mortality

There is **no reliable 5-year/10-year survival rate, mortality rate, or life-expectancy estimate**. GeneReviews states: **“It is unknown whether life span in individuals with AKS is abnormal.”** At the time of that review, one individual was alive at age 40 by author communication and the oldest published individual was 36, demonstrating survival into adulthood.[4]

Early lethality appears uncommon but can occur from severe complications. The 2018 review described one child with a larger 9q21 deletion who died at 14 months with aspiration pneumonia and another child with severe renal disease who died at 15 months after urosepsis and multiorgan failure. These cases highlight renal and respiratory morbidity but cannot be used to calculate population mortality.[2]

### Morbidity and functional outcome

- Intellectual disability, communication impairment, and variable mobility limitations are the principal long-term sources of disability.
- Renal obstruction/reflux, recurrent infection, and chronic kidney disease can cause disproportionate morbidity.
- Cardiac defects, cardiomyopathy, aortic dilatation, scoliosis, hip disease, feeding dysfunction, sensory impairment, and sleep-disordered breathing require individualized surveillance.[2,4]
- Developmental gains are possible, particularly with early intervention, but there is no cure for the underlying genetic disorder and no validated AUKS-specific treatment response rate.

### Prognostic factors

- **Variant class:** Loss-of-function variants generally predict a higher major-malformation burden and more severe cognitive impairment than missense variants.[3,4]
- **DNA-methylation pattern:** Positive versus intermediate episignature correlates broadly with classic versus milder presentation, but it is not yet a stand-alone prognostic biomarker.[3]
- **Organ involvement:** Severe renal, cardiac, or respiratory disease is likely to drive short-term prognosis more than facial features.
- No validated prognostic score, survival biomarker, or treatment-response biomarker exists.

---

## 12. Treatment

### Treatment principles

**“There is no cure for AKS.”** Management is multidisciplinary, supportive, and manifestation-specific; no clinical practice guideline or HNRNPK-targeted therapy has been published.[4]

| Manifestation | Recommended management |
|---|---|
| Developmental delay/ID | Early intervention, developmental preschool/individualized education plan, physical/occupational/speech therapy, and transition planning |
| Communication impairment | Speech-language evaluation and augmentative/alternative communication; AAC does not prevent speech development |
| Hypotonia/motor dysfunction | Physical therapy, positioning/adaptive equipment, and orthopedic management to reduce contractures and support mobility |
| Behavior/psychiatric concerns | Behavioral psychology or psychiatry; standard ADHD/anxiety treatment when appropriate |
| Feeding difficulty/poor growth | Feeding therapy and swallow assessment; NG or gastrostomy support when necessary |
| Constipation/dysmotility | Gastroenterology input; stool softeners, osmotic agents, laxatives, or prokinetics as clinically appropriate |
| Epilepsy | Standard anti-seizure medication under neurology; no AUKS-specific drug has demonstrated superiority |
| Craniosynostosis | Neurosurgical assessment; standard correction when indicated, but surgery is not always necessary |
| Cleft palate/dental disease | Craniofacial/ENT management, dental/orthodontic care at least every six months |
| Congenital heart disease/aortic dilatation/cardiomyopathy | Standard cardiology management and individualized echocardiographic surveillance |
| Hydronephrosis/reflux/obstruction | Nephrology/urology assessment, renal-function monitoring, infection management, and surgical repair when indicated |
| Cryptorchidism | Standard urologic management |
| Scoliosis/hip dysplasia/talipes/contractures | Orthopedic surveillance, bracing or surgery when indicated |
| Hearing/vision problems | Standard audiology, hearing aids, and ophthalmologic treatment |
| Osteopenia with recurrent fractures | Consider bisphosphonate treatment in selected cases; not routine treatment for every individual with low bone density |
| Hypothyroidism | Standard endocrinology treatment, including levothyroxine when indicated—**CHEBI:18332 (levothyroxine)** |
| Autonomic dysfunction | Neurology referral; practical management of heat intolerance, sweating abnormalities, and gastrointestinal symptoms |
| Hypoventilation/obstructive sleep apnea | Sleep-medicine/ENT assessment and standard positive-airway-pressure or other indicated treatment |

Source for recommendations: GeneReviews, updated 2024.[4]

### Anesthesia and perioperative care

A preoperative anesthesia consultation is advised because malocclusion/macroglossia can complicate airway management, and prolonged postoperative intubation/ventilation has been reported. This is a precaution based on limited case experience, not a quantified anesthetic-risk estimate.[2,4]

### Pharmacogenomics and advanced therapeutics

- No AUKS-specific pharmacogenomic rule, drug-metabolism profile, or genotype-guided drug selection algorithm exists.
- No HNRNPK gene-replacement therapy, gene-editing treatment, antisense oligonucleotide, siRNA therapy, mRNA therapy, cell therapy, or targeted molecular therapy has entered established AUKS clinical care.
- No AUKS-specific interventional clinical trial was identified in the ClinicalTrials.gov searches for this report. **NCT05782985** concerns HNRNPK expression in myeloproliferative neoplasms and is **not** an AUKS treatment trial.
- Treatment outcomes generally follow the expected outcomes of the standard intervention; AUKS-specific response rates and adverse-event rates are unavailable.

### NCIT mapping suggestions

Broad knowledge-base anchors, to be refined with specific procedure concepts in the current NCIt browser:

- **NCIT:C49236 (Therapeutic Procedure)**
- **NCIT:C18020 (Diagnostic Procedure)**
- **NCIT:C15419 (Disease Screening)**
- **NCIT:C61256 (Monitoring)**
- **NCIT:C61547 (Counseling)**

---

## 13. Prevention

### Primary prevention

There is no established way to prevent a de novo HNRNPK variant, and no environmental exposure has been identified for risk-factor modification. Vaccination, diet, and lifestyle measures do not prevent AUKS occurrence.

### Secondary prevention and early detection

- Prenatal ultrasound can identify nonspecific structural clues but cannot confirm AUKS.
- When a parent carries a known HNRNPK pathogenic variant, targeted prenatal diagnosis and preimplantation genetic testing are options through genetic counseling.
- After birth, early molecular diagnosis allows timely cardiac, renal, airway, feeding, and developmental intervention.
- There is no evidence-based general newborn genetic-screening program for HNRNPK.

### Tertiary prevention and surveillance

Recommended surveillance from GeneReviews includes:[4]

- Growth, nutrition, development, and educational needs at every visit
- Behavioral and seizure/dysautonomia review at least annually
- Infant craniosynostosis checks during the first months of life
- Scoliosis examination at least annually until skeletal maturity
- Echocardiography at a cardiologist-determined frequency, including assessment for aortic dilatation/cardiomyopathy
- Audiology annually or as indicated
- Ophthalmology at an ophthalmologist-determined frequency
- Dental/orthodontic evaluation at least every six months
- Annual TSH and free T4
- Bone densitometry based on osteopenia severity and fracture history
- Sleep-apnea symptom review at each visit
- Ongoing social-work, respite, care-coordination, and genetic-counseling support

Other standard preventive care—immunizations, infection treatment, nutrition, and dental hygiene—should follow general pediatric and adult guidelines; none is AUKS-specific.

---

## 14. Other species and natural disease

- **Naturally occurring veterinary disease:** No well-documented naturally occurring HNRNPK-associated veterinary counterpart to AUKS was identified in the OMIA/PubMed searches performed for this report. This should be recorded as **“not reported/unknown,”** not proof that it cannot occur. No breed-specific VBO association is available.
- **Zoonotic potential:** None; AUKS is a human germline genetic disorder.
- **Orthologs and comparative resources:**

| Species | Ortholog/resource | Relevance |
|---|---|---|
| **NCBITaxon:9606 (Homo sapiens)** | HNRNPK, NCBI Gene 3190; UniProt P61978 | Human disease gene |
| **NCBITaxon:10090 (Mus musculus)** | Hnrnpk, NCBI Gene 15387; MGI:99894; mouse chromosome 13 | Engineered knockout and conditional models |
| **NCBITaxon:10116 (Rattus norvegicus)** | Hnrnpk, RGD:71058; rat chromosome 17p14 | Ortholog resource; rat neuronal cultures used for mechanistic studies |

The strong conservation of HNRNPK supports comparative mechanistic research, but engineered animal phenotypes should not be equated with naturally occurring veterinary AUKS.

---

## 15. Model organisms and experimental systems

| Model | What it demonstrates | Limitations |
|---|---|---|
| **Hnrnpk heterozygous knockout mouse** | Gallardo et al. generated an Hnrnpk knockout allele and reported that haploinsufficiency caused reduced survival, increased tumor formation, genomic instability, and transplantable hematopoietic neoplasms with myeloproliferation.[10] It demonstrates dosage-sensitive biological functions in mammals. | Primarily a hematopoietic/cancer model; it does not fully recapitulate the human facial, renal, cardiac, and neurodevelopmental syndrome. Mouse tumor susceptibility does not establish an AUKS cancer-surveillance indication. |
| **Hnrnpk-null mouse** | Xu et al. summarize that homozygous Hnrnpk knockout is embryonic lethal, indicating an essential developmental role.[8] | Lethality limits study of postnatal organ phenotypes. |
| **Pax7CreER-driven skeletal-muscle satellite-cell conditional knockout** | In **HnrnpkLoxP/LoxP; Pax7CreER** mice, induced satellite-cell depletion impaired cardiotoxin-injured muscle regeneration. RNA sequencing and RNA-stability experiments implicated Cdkn1a/p21 regulation.[8] | An injury-induced, tissue-specific muscle model, not a whole-syndrome AUKS model. |
| **Rat hippocampal-neuron hnRNP K knockdown** | Demonstrates reduced dendritic-spine density and impaired ERK1/2-dependent synaptic plasticity.[9] | In-vitro neuronal mechanism; does not establish that this pathway explains human cognitive impairment. |
| **Patient fibroblasts** | Demonstrated reduced hnRNP K expression for the original c.257G>A variant.[1] | Limited to selected variants and does not identify the affected developmental cell types. |
| **HeLa minigene/protein-function assays** | Demonstrated abnormal splicing and partial loss of function for c.1192-3C>A.[12] | Heterologous cell system; does not model organ development. |
| **Osteoclast precursor models** | Show that hnRNP K is required for normal osteoclast differentiation through PI3K/Akt–GSK3β–ERK-related signaling.[19] | Not an AUKS-specific skeletal model; direction of effect in patients is unresolved. |

No validated AUKS patient-derived iPSC, organoid, humanized-mouse, zebrafish, Drosophila, or C. elegans model was identified. Useful starting resources are **MGI:99894**, NCBI Gene **15387**, RGD **71058**, and current allele searches in IMSR/MMRRC.

---

## 16. Research milestones and remaining gaps

- **2015:** Two de novo HNRNPK loss-of-function variants established the syndrome through GeneMatcher-enabled collaboration.[1]
- **2018:** A 12-person review delineated cardiac, renal, skeletal, autonomic, prenatal, and surveillance features and supported haploinsufficiency.[2]
- **2022:** A 32-person study proposed clinical diagnostic criteria, expanded the phenotype to mild missense cases, and discovered the AUKS DNA-methylation episignature.[3]
- **2023–2024:** A conditional mouse study linked Hnrnpk to skeletal-muscle regeneration through Cdkn1a mRNA regulation,[8] and the 2024 GeneReviews update consolidated management and genotype–phenotype correlations for at least 75 known individuals.[4]
- **2025 functional update:** Integrated splicing, protein, and methylation studies demonstrated partial loss of function for an intronic KH3-domain variant and highlighted pseudogene-related diagnostic pitfalls.[12]

**Major knowledge gaps** are population prevalence and incidence, adult natural history, penetrance, mortality, cancer risk, tissue-specific downstream targets, validated cell-type maps, larger independent episignature validation, and an animal or organoid model that faithfully recapitulates the human craniofacial, cardiac, renal, and neurodevelopmental phenotype.

---

## References

1. Au PYB, You J, Caluseriu O, et al. **GeneMatcher aids in the identification of a new malformation syndrome with intellectual disability, unique facial dysmorphisms, and skeletal and connective tissue abnormalities caused by de novo variants in HNRNPK.** *Human Mutation.* 2015;36(10):1009–1014. Published online 2015-08-06. doi:10.1002/humu.22837. [PMID:26173930](https://pubmed.ncbi.nlm.nih.gov/26173930/) · [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC4589226/)

2. Au PYB, Goedhart C, Ferguson M, et al. **Phenotypic spectrum of Au–Kline syndrome: a report of six new cases and review of the literature.** *European Journal of Human Genetics.* 2018;26:1272–1281. Published online 2018-06-14. doi:10.1038/s41431-018-0187-2. [PMID:29904177](https://pubmed.ncbi.nlm.nih.gov/29904177/) · [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC6117294/)

3. Choufani S, McNiven V, Cytrynbaum C, et al. **An HNRNPK-specific DNA methylation signature makes sense of missense variants and expands the phenotypic spectrum of Au-Kline syndrome.** *American Journal of Human Genetics.* 2022;109(10):1867–1884. Published online 2022-09-20. doi:10.1016/j.ajhg.2022.08.014. [PMID:36130591](https://pubmed.ncbi.nlm.nih.gov/36130591/) · [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC9606382/)

4. Au PYB, McNiven V, Phillips L, Innes AM, Kline AD. **Au-Kline Syndrome.** *GeneReviews.* Created 2019-04-18; updated **2024-02-01**. [PMID:30998304](https://pubmed.ncbi.nlm.nih.gov/30998304/) · [Bookshelf](https://www.ncbi.nlm.nih.gov/books/NBK540283/)

5. Okamoto N. **Okamoto syndrome has features overlapping with Au-Kline syndrome and is caused by HNRNPK mutation.** *American Journal of Medical Genetics A.* 2019;179(5):822–826. Published online 2019-02-21. [PMID:30793470](https://pubmed.ncbi.nlm.nih.gov/30793470/)

6. Maystadt I, Deprez M, Moortgat S, Benoît V, Karadurmus D. **A second case of Okamoto syndrome caused by HNRNPK mutation.** *American Journal of Medical Genetics A.* 2020;182(6):1537–1539. Published online 2020-03-28. [PMID:32222014](https://pubmed.ncbi.nlm.nih.gov/32222014/)

7. Pan X, Liu S, Liu L, Zhang X, Yao H, Tan B. **Case Report: Exome and RNA sequencing identify a novel de novo missense variant in HNRNPK in a Chinese patient with Au-Kline syndrome.** *Frontiers in Genetics.* 2022-03-29;13:853028. [PMID:35422839](https://pubmed.ncbi.nlm.nih.gov/35422839/) · [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC9001983/)

8. Xu Y, Xu H, Cheng X, et al. **Deletion of heterogeneous nuclear ribonucleoprotein K in satellite cells leads to inhibited skeletal muscle regeneration in mice.** *Genes & Diseases.* Published online 2023-08-17;11(4):101062. [PMID:38510474](https://pubmed.ncbi.nlm.nih.gov/38510474/) · [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC10950818/)

9. Folci A, Mapelli L, Sassone J, et al. **Loss of hnRNP K impairs synaptic plasticity in hippocampal neurons.** *Journal of Neuroscience.* 2014;34(28):9088–9095. [PMID:24990929](https://pubmed.ncbi.nlm.nih.gov/24990929/) · [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC6608249/)

10. Gallardo M, Lee HJ, Zhang X, et al. **HnRNP K is a haploinsufficient tumor suppressor that regulates proliferation and differentiation programs in hematologic malignancies.** *Cancer Cell.* 2015;28(4):486–499. [PMID:26412324](https://pubmed.ncbi.nlm.nih.gov/26412324/) · [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC4652598/)

11. Wang Z, Qiu H, He J, et al. **The emerging roles of hnRNPK.** *Journal of Cellular Physiology.* 2020;235(3):1995–2008. Published online 2019-09-19. [PMID:31538344](https://pubmed.ncbi.nlm.nih.gov/31538344/)

12. Mingoia M, Meloni A, Sedda S, et al. **A novel intronic variant in the KH3 domain of HNRNPK leads to a mild form of Au-Kline syndrome.** *Clinical Genetics.* 2025;108(5):576–581. Published online 2025-04-30. [PMID:40304117](https://pubmed.ncbi.nlm.nih.gov/40304117/) · [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12501752/)

13. Tilliole P, Fix S, Godin JD. **hnRNPs: roles in neurodevelopment and implication for brain disorders.** *Frontiers in Molecular Neuroscience.* 2024-07-17;17:1411639. [PMID:39086926](https://pubmed.ncbi.nlm.nih.gov/39086926/) · [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11288931/)

14. Orphanet. **ORPHA:453504** and **ORPHA:453499**, including HPO annotations, prevalence, inheritance, onset, and ICD mappings. Accessed 2026-12-15. [Subtype record](http://www.orpha.net/consor/cgi-bin/OC_Exp.php?Expert=453504&lng=EN) · [Parent record](http://www.orpha.net/consor/cgi-bin/OC_Exp.php?Expert=453499&lng=en) · [HPO annotations](https://www.orpha.net/en/disease/sign/453504)

15. ClinVar. **HNRNPK c.953+1dupG**, Variation ID 212775. [VCV000212775.1](https://www.ncbi.nlm.nih.gov/clinvar/variation/212775/)

16. ClinVar. **NM_031263.4(HNRNPK):c.859C>T (p.Arg287Ter)**, Variation ID 503603. [VCV000503603.5](https://www.ncbi.nlm.nih.gov/clinvar/variation/VCV000503603.5/)

17. NCBI GTR/ClinGen. **HNRNPK gene dosage curation**, including sufficient evidence for haploinsufficiency/dosage pathogenicity, last evaluated 2023-08-23. [NCBI Gene/GTR resource](https://www.ncbi.nlm.nih.gov/gtr/genes/3190)

18. UniProt Consortium. **P61978 — Heterogeneous nuclear ribonucleoprotein K.** [UniProtKB entry](https://www.uniprot.org/uniprotkb/P61978/entry)

19. Fan X, Xiong H, Wei J, et al. **Cytoplasmic hnRNPK interacts with GSK3β and is essential for the osteoclast differentiation.** *Scientific Reports.* 2015-12-07;5:17732. [PMID:26638989](https://pubmed.ncbi.nlm.nih.gov/26638989/) · [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC4671015/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 27 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 27 |
| On topic | 12 |
| Off topic | 4 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:24990929` (2 mentions) - Loss of hnRNP K impairs synaptic plasticity in hippocampal neurons.
  - shared terms: gene
- `PMID:26638989` (3 mentions) - Cytoplasmic hnRNPK interacts with GSK3β and is essential for the osteoclast differentiation.
  - shared terms: hnrnpk
- `PMC:PMC6608249` (2 mentions) - Loss of hnRNP K impairs synaptic plasticity in hippocampal neurons.
  - shared terms: gene
- `PMC:PMC4671015` (2 mentions) - Cytoplasmic hnRNPK interacts with GSK3β and is essential for the osteoclast differentiation.
  - shared terms: hnrnpk

Weighed against this report's own most characteristic terms: `auks`, `variant`, `hnrnpk`, `disease`, `gene`, `skeletal`, `developmental`, `established`, `missense`, `individual`, `syndrome`, `disorder`, `clinical`, `phenotype`, `cardiac`, `renal`, `molecular`, `feature`, `novo`, `auks-specific`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 112 |
| Resolved | 103 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 8 |
| Terms whose name was checked | 34 |
| Terms named correctly | 33 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CHEBI:18332` (1 mention) - the report calls it "levothyroxine"; CHEBI calls it **L-thyroxine**, and lists "levothyroxine" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:616580` (1 mention), reported as "Au–Kline syndrome"
- `OMIM:604916` (1 mention), reported as "Okamoto syndrome"
- `OMIM:600712` (2 mentions)
- `ORPHA:453504` (4 mentions)
- `ORPHA:352665` (1 mention)
- `ORPHA:453499` (4 mentions)
- `MGI:99894` (2 mentions)
- `RGD:71058` (1 mention)

103 of 112 terms resolved to a current term; the rest could not be looked up either way.