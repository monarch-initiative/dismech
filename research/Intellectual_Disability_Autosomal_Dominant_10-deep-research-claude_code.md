---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:33:34.041415'
end_time: '2026-12-24T08:40:00.107183'
duration_seconds: 386.07
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Intellectual Disability, Autosomal Dominant 10
  mondo_id: MONDO:0013657
  category: Mendelian
  causal_genes: CACNG2
  omim_id: OMIM:614256
  synonyms: autosomal dominant intellectual disability 10; intellectual disability,
    autosomal dominant type 10; CACNG2 autosomal dominant non-syndromic intellectual
    disability; MRD10; autosomal dominant non-syndromic intellectual disability caused
    by mutation in CACNG2; mental retardation, autosomal dominant type 10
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
  web_search_requests: 14
  num_turns: 22
  total_cost_usd: 1.3976926300000003
  session_id: a7834ef6-9c1a-4ef7-8be8-4433b40ad59a
  stop_reason: end_turn
  tool_calls: 39
  retrieval_calls: 39
  assistant_text_blocks: 1
citation_count: 20
reference_validation:
  total_references: 7
  verified: 7
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 7
  on_topic: 5
  validator_version: 0.8.0
term_validation:
  total_terms: 26
  verified: 22
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 1
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: NCBITaxon:10090
    reported_labels:
    - standard identifier, not separately verified this session
    - Mus musculus
    ontology_label: Mus musculus
  not_configured: 3
  not_configured_terms:
  - OMIM:614256
  - NC_000022.11:36
  - MGI:1856548
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Intellectual Disability, Autosomal Dominant 10
- **MONDO ID:** MONDO:0013657 (if available)
- **Causal gene(s):** CACNG2
- **OMIM:** OMIM:614256
- **Synonyms:** autosomal dominant intellectual disability 10; intellectual disability, autosomal dominant type 10; CACNG2 autosomal dominant non-syndromic intellectual disability; MRD10; autosomal dominant non-syndromic intellectual disability caused by mutation in CACNG2; mental retardation, autosomal dominant type 10
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Intellectual Disability, Autosomal Dominant 10** covering all of the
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

**Scope note / interpretation:** This report covers **Intellectual disability, autosomal dominant 10** (MRD10; also styled "intellectual developmental disorder, autosomal dominant 10"), the disorder indexed as `MONDO:0013657` / OMIM 614256 and attributed to the **CACNG2** gene (`HGNC:1406`, encoding the AMPA-receptor auxiliary subunit stargazin/TARP γ-2). The serial number "10" is not gene-specific, so all content below is anchored to CACNG2 and these identifiers. A hard constraint shaped this report: OMIM, Orphanet, the publisher pages of the two key papers, and the gnomAD browser were all unreachable from this environment (HTTP 403 / proxy refusal / bot interstitials). I retrieved the primary Hamdan 2011 paper in full from PMC, the Caldeira 2022 record from the Europe PMC API, and the remaining facts from secondary databases (ClinVar Miner/LOVD, GeneBe mirroring gnomAD, MGI, GeneCards/SFARI, a UCL-hosted conference poster). Where a claim rests only on a secondary source or an abstract, I say so. This is an ultra-rare, minimally characterized disorder: for many template sections there is **no disease-specific published evidence**, and I mark those explicitly rather than filling them from general knowledge.

A second, overarching caveat: the CACNG2–ID association is **provisional**. OMIM flags the gene-phenotype relationship with a question mark ("?Intellectual developmental disorder, autosomal dominant 10"), and gene-curation resources describe only "limited evidence" for the relationship ([GeneBe CACNG2](https://genebe.net/gene/hg38/CACNG2); [MedGen C1969562](https://ncbi.nlm.nih.gov/medgen/C1969562)). Read the entire report against that uncertainty.

---

## 1. Disease Information

**Overview.** MRD10 is a rare, presumed autosomal dominant neurodevelopmental disorder in which a heterozygous mutation in *CACNG2* is hypothesized to cause non-syndromic intellectual disability. The disease concept originates from a single patient in a 2011 de novo mutation study of sporadic non-syndromic intellectual disability (NSID), in which a de novo *CACNG2* missense variant was found and shown to impair protein function in cell culture ([Hamdan et al. 2011, Am J Hum Genet 88:306–316, PMID 21376300, PMC3059427](https://pmc.ncbi.nlm.nih.gov/articles/PMC3059427/)). "Non-syndromic" means intellectual disability without consistent accompanying dysmorphism or malformation; the cohort inclusion criteria required absence of specific dysmorphic features, normal birth weight/head circumference, negative karyotype and FMR1 testing, and normal brain imaging (Hamdan et al. 2011).

**Key identifiers (as retrieved):**
- `MONDO:0013657` (intellectual disability, autosomal dominant 10) — [confirmed via DrugMap/Helmholtz PhenoDis records](https://iegext02.helmholtz-munich.de/phenodis/disease/show/11824)
- OMIM 614256 (phenotype; provisional, "?") — indexed by [JAX/MGI OMIM:614256](https://www.informatics.jax.org/disease/OMIM:614256)
- OMIM 602911 (CACNG2 gene)
- `HGNC:1406` (CACNG2) — [confirmed, NCBI Gene 10369](https://www.ncbi.nlm.nih.gov/gene/10369)
- UMLS C3280284; MedGen 481914 (per secondary DB listing; a related MedGen concept C1969562 also appears) — [MedGen C1969562](https://ncbi.nlm.nih.gov/medgen/C1969562)
- ICD-10 / ICD-11 / MeSH / Orphanet: **no disease-specific code retrieved.** A PhenoDis page states its general information is "adopted from Orphanet" but lists no ORPHA number; I could not confirm an Orphanet code, and this disorder may map only to a generic "non-syndromic intellectual disability" Orphanet concept.

**Synonyms (retrieved):** mental retardation, autosomal dominant 10 (MRD10); intellectual developmental disorder, autosomal dominant 10; CACNG2 autosomal dominant non-syndromic intellectual disability ([DrugMap DISZM91M](https://drugmap.idrblab.net/data/disease/details/DISZM91M); [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/11824)).

**Source type.** The entry is derived from **individual patient reports aggregated at the disease level** (one index patient in Hamdan 2011, plus a small international case series assembled via GeneMatcher — see §9), not from EHR/registry data.

---

## 2. Etiology

**Primary cause (genetic).** A heterozygous, de novo missense variant in *CACNG2*. The index variant is **c.427G>C, p.Val143Leu (V143L)**, arising de novo (paternity/maternity confirmed with six microsatellite markers), predicted "damaging" by SIFT, PolyPhen and Panther, and located in transmembrane domain 3 (TM3) of stargazin (Hamdan et al. 2011, PMC3059427). The variant is catalogued as OMIM allelic variant 602911.0001.

**Genetic risk factors.**
- *Causal variant:* V143L (`rs1935124757`), classified pathogenic in LOVD, origin de novo ([LOVD CACNG2 variant #0000046857](https://databases.lovd.nl/shared/variants/0000046857); [ClinVar Miner, condition MONDO 13657](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/13657/gene/CACNG2)).
- *Constraint context:* *CACNG2* is strongly **intolerant of loss-of-function** (gnomAD v4.1.1 via GeneBe: pLI = 1, LOEUF ≈ 0.3, LoF observed/expected ≈ 0.08) but **not significantly constrained for missense** (missense Z ≈ 1.88) ([GeneBe CACNG2](https://genebe.net/gene/hg38/CACNG2)). The low missense constraint is a reason for caution in attributing a missense change like V143L to disease.
- *Susceptibility/modifier loci:* None established.

**Environmental risk factors / protective factors / gene–environment interactions:** **No data.** No environmental, lifestyle, dietary, occupational, or protective factors have been reported for this Mendelian disorder, and no GxE analyses exist. Not applicable in any evidence-based sense.

---

## 3. Phenotypes

The phenotype spectrum rests on very few individuals. Two evidence tiers exist: (a) the single index patient with the functionally validated V143L variant (Hamdan 2011), and (b) a broader, **unpublished conference-poster** case series of 9 individuals with assorted *CACNG2* variants ascertained via GeneMatcher ([Cabet/Lesca et al., ESHG poster P10.048.D, UCL Discovery](https://discovery.ucl.ac.uk/10189006/1/P10.048.D_CACNG2_Lesca.pdf)). Poster data are unreviewed and should be treated as preliminary.

| Phenotype | Type | Onset / severity / frequency | Evidence | Suggested term |
|---|---|---|---|---|
| Intellectual disability | cognitive/behavioral | index patient: **moderate**; series: 6/9 affected, "mostly mild"; childhood onset | Hamdan 2011; Cabet poster | `HP:0001249` (Intellectual disability) |
| (In young children, delay presents as) global developmental delay | developmental | childhood | inferred, standard for ID | `HP:0001263` (Global developmental delay) |
| Autism spectrum / autistic behavior | behavioral | 4/9 in series | Cabet poster; [SFARI gene](https://gene.sfari.org/database/human-gene/CACNG2) | `HP:0000729` (Autistic behavior) |
| Seizures | clinical sign | 4/9 in series (1 atypical rolandic, 2 drug-resistant); **absent** in index patient | Cabet poster; Hamdan 2011 (Patient 11: epilepsy "absent") | `HP:0001250` (Seizure) |
| ADHD | behavioral | reported in series | Cabet poster | (no verified HP term looked up) |

**Phenotype characteristics.** The index patient (male, 8 years) had moderate ID, **no epilepsy, normal neurological examination, and normal brain MRI** (Hamdan 2011, Table 3, Patient 11). Across the small series, severity is variable (mild to moderate ID) and the picture is **non-syndromic** (no consistent dysmorphism/malformation). Progression and frequency data are not quantifiable from such small numbers. Related seizure subtypes that could apply if seizures occur: `HP:0002197` (Generalized-onset seizure), `HP:0002121` (Absence seizure), `HP:0002384` (Focal impaired awareness seizure) — ([HPO IDs confirmed via HPO annotation mirrors](https://ncbi.nlm.nih.gov/medgen/C0270834)).

**Quality-of-life impact.** No disease-specific QoL instrument data (EQ-5D/SF-36/PROMIS) retrieved. Generic expectation for mild–moderate ID (support needs in learning, adaptive function) applies but is not documented for this entity.

---

## 4. Genetic / Molecular Information

**Causal gene.** *CACNG2* (`HGNC:1406`; NCBI Gene 10369; Ensembl ENSG00000166862; OMIM 602911), chromosome **22q12.3**, GRCh38 NC_000022.11:36,560,857–36,703,752 (complement) ([NCBI Gene 10369](https://www.ncbi.nlm.nih.gov/gene/10369); [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000166862-CACNG2/summary/gene)). Note: older linkage literature placed CACNG2 at 22q13; current databases use 22q12.3.

**Pathogenic variants.**
- **c.427G>C, p.Val143Leu (V143L)**, `rs1935124757`, transcript NM_006078; the OMIM allelic variant 602911.0001; de novo; classified **pathogenic** in LOVD with functional support; located in TM3 of stargazin ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/13657/gene/CACNG2); [LOVD](https://databases.lovd.nl/shared/variants/0000046857); Hamdan 2011). I could **not** confirm a current ClinVar expert/germline classification (LOVD entries date to ~2014); treat the "pathogenic" label as needing re-verification on ClinVar.
- *Variant type/class:* missense (single-nucleotide substitution).
- *Allele frequency:* V143L is absent from control panels in the original report (0/285 controls; Hamdan 2011); exact gnomAD population frequency not retrieved (browser unreachable).
- *Origin:* germline, de novo (no somatic involvement; this is not a cancer gene in this context).
- *Functional consequence:* The data support **loss/reduction of function with respect to AMPA-receptor interaction** — V143L reduces stargazin binding to AMPA-receptor subunits and lowers surface GluR1 (see §6). Whether the heterozygous mechanism is haploinsufficiency vs. dominant-negative was not resolved; the AD inheritance with LoF intolerance (pLI = 1) is compatible with a dosage-sensitive mechanism (Hamdan 2011; GeneBe).

**Modifier genes / epigenetics / chromosomal abnormalities:** No data specific to this disorder. The γ-subunit family (e.g., *CACNG4*) can partially compensate in mouse models (see §14), which is a plausible but unproven modifier concept in humans. No methylation-episignature or structural-variant findings retrieved.

Suggested gene/protein-level terms: `HGNC:1406` (CACNG2); protein = stargazin / TARP γ-2.

---

## 5. Environmental Information

**No environmental, lifestyle, or infectious factors are implicated.** This is a monogenic disorder caused by a de novo germline mutation. Not applicable.

---

## 6. Mechanism / Pathophysiology

**Causal chain (ordered; "demonstrated" vs "inferred" flagged):**

1. A de novo heterozygous missense substitution **c.427G>C (p.Val143Leu)** occurs in *CACNG2*, in TM3 of stargazin (TARP γ-2). *(Demonstrated — sequencing, Hamdan 2011.)*
2. The V143L substitution **weakens the AMPA-receptor:stargazin complex interface** (molecular-dynamics prediction). *(Computational — Caldeira et al. 2022, [PMID 35256745](https://europepmc.org/article/MED/35256745).)* → leads to
3. **Reduced binding of mutant stargazin to AMPA-receptor subunits GluR1/GluR2** (co-immunoprecipitation in HEK293). *(Demonstrated in vitro — Hamdan 2011: "CoIP studies showed that p.Val143Leu significantly decreases stargazin's ability to bind to GluR1 or GluR2.")* → results in
4. **Reduced surface and total GluR1** at the cell membrane. *(Demonstrated in vitro — Hamdan 2011, Fig 4B: "Stg-V143L results in reduced surface and total GluR1.")* → results in
5. **Decreased glutamatergic (AMPA-mediated) synaptic transmission** — lower mEPSC amplitude and frequency. *(Demonstrated in vitro, neurons — Hamdan 2011, Fig 4C: "Expression of Stg-V143L mutant decreases both mEPSC amplitude and frequency.")* → in vivo (mouse) branch:
6. In V143L knock-in mice, **CA1 hippocampal neurons show impaired dendritic-spine maturation, abnormal basal synaptic transmission and impaired LTP specifically in basal dendrites, plus synaptic ultrastructural defects and aberrant stargazin phosphorylation.** *(Demonstrated in model organism — Caldeira et al. 2022.)* → leads to
7. **Cognitive and social behavioral deficits** in knock-in mice; by extension, **intellectual disability** in humans. *(Behavioral phenotype demonstrated in mice; human causal inference — Caldeira 2022: "Knock-in mice harboring the V143L stargazin mutation manifest cognitive and social deficits.")*

**Molecular pathway / cellular process.** Stargazin is an AMPA-receptor auxiliary subunit (TARP) that governs AMPA-receptor trafficking to the surface, synaptic trapping (via PSD-95 interaction and lateral diffusion), and channel gating ([PMC3010179](https://pmc.ncbi.nlm.nih.gov/articles/PMC3010179); [MIT Affinage CACNG2](https://affinage.wi.mit.edu/api/gene/CACNG2)). The defect is **upstream at the receptor-trafficking/synaptic level** (regulation of AMPA-receptor activity and excitatory synaptic transmission); the downstream consequence is impaired synaptic plasticity (LTP) and altered circuit function underlying cognition/sociability.

- Suggested GO biological process: `GO:2000311` (regulation of AMPA receptor activity); `GO:2000969` (positive regulation of AMPA receptor activity).
- Suggested GO cellular component: `GO:0032281` (AMPA glutamate receptor complex); `GO:0045211` (postsynaptic membrane); `GO:0014069` (postsynaptic density).

**Protein dysfunction.** Loss/reduction of stargazin's AMPAR-binding function (not aggregation/misfolding per se) — a destabilized AMPAR:TARP interface (Caldeira 2022; Hamdan 2011). **Metabolic, immune, fibrotic/necrotic, and omics (transcriptomic/proteomic/metabolomic/lipidomic/single-cell/spatial) profiling:** no disease-specific data retrieved — not studied for this entity beyond the targeted experiments above.

Involved cell types/processes: excitatory glutamatergic neurons, especially hippocampal pyramidal neurons (`CL:1001571`, hippocampal pyramidal neuron).

---

## 7. Anatomical Structures Affected

- **Organ/system:** central nervous system; cognitive and social-behavioral circuits. No extra-CNS organ involvement reported (non-syndromic).
- **Primary region (from the model):** **hippocampus** — `UBERON:0002421` (hippocampal formation); Ammon's horn `UBERON:0001954`; CA1 pyramidal layer `UBERON:0014548`; hippocampal pyramidal layer `UBERON:0002313`. CA1 pyramidal neurons show the spine, transmission, and LTP defects (Caldeira 2022).
- **Cell level:** hippocampal pyramidal neurons (`CL:1001571`). Stargazin is also highly expressed in cerebellar granule cells (`CL:0001031`; `UBERON:0002956` cerebellar granular layer) — central to the mouse *stargazer* phenotype (§14), though cerebellar signs are not a feature of the human ID disorder.
- **Subcellular:** glutamatergic synapse — postsynaptic density/membrane and dendritic spines (`GO:0014069`, `GO:0045211`; AMPAR complex `GO:0032281`).
- **Lateralization:** not applicable (diffuse CNS/synaptic). Index patient had normal MRI (no focal lesion).

---

## 8. Temporal Development

- **Onset:** childhood (developmental); the index patient presented in childhood (identified at age 8). Insidious/developmental, not acute (Hamdan 2011).
- **Progression:** intellectual disability is by nature a **stable, lifelong, non-progressive** developmental condition rather than neurodegenerative; no natural-history study exists for this entity, so this is the standard ID expectation, not disorder-specific evidence.
- **Course / remission / critical periods:** no data. For ID generally, early developmental intervention windows apply, but nothing disorder-specific is published.

---

## 9. Inheritance and Population

- **Epidemiology:** **No prevalence or incidence data.** Ultra-rare; the published human experience is one functionally validated index case (Hamdan 2011) plus a 9-patient GeneMatcher series reported only as a conference poster (Cabet/Lesca et al.; ages 3–28 years), which notes *CACNG2* had been "previously reported only twice in humans" (one NSID, one seizures) before that cohort ([UCL poster](https://discovery.ucl.ac.uk/10189006/1/P10.048.D_CACNG2_Lesca.pdf)).
- **Inheritance:** autosomal dominant (OMIM; PhenoDis: "Autosomal dominant inheritance [Omim]"); the index and several series cases are **de novo**.
- **Penetrance / expressivity:** not formally established; the series suggests **variable expressivity** (ID severity mild–moderate; variable autism/seizures/ADHD).
- **Anticipation / germline mosaicism / founder effect / consanguinity / carrier frequency:** no data; not expected to apply (de novo dominant, not a repeat expansion).
- **Demographics:** no ethnic predilection, geographic clustering, sex ratio, or age distribution established. The index patient was male; the series spans both sexes and a wide age range. gnomAD shows strong LoF constraint on the gene but no disease allele frequency retrieved.

---

## 10. Diagnostics

- **Genetic testing is the diagnostic modality.** There is no biochemical biomarker, imaging finding (index MRI normal), or electrophysiologic test specific to this disorder. Diagnosis is by sequencing: **trio exome (WES) or genome (WGS) sequencing** is the standard approach for undiagnosed non-syndromic ID and is how all reported cases were found (de novo detection requires parental samples) — Hamdan used targeted sequencing of 197 synaptic genes; current practice uses broad NDD/ID gene panels or trio WES/WGS. Single-gene *CACNG2* testing is not a typical first-line approach.
- **Variant interpretation:** per ACMG/AMP, V143L carries de novo (PS2), functional (PS3-level in-vitro data), and absent-in-controls evidence, but the gene's low missense constraint tempers confidence — consistent with OMIM's provisional "?" designation.
- **Chromosomal microarray/karyotype/FISH/mtDNA/repeat testing:** not relevant (point mutation).
- **Clinical criteria / differential diagnosis:** diagnosis of intellectual disability follows standard DSM-5/ICD criteria (not disorder-specific). Differential = the large set of other monogenic non-syndromic ID genes (e.g., *SYNGAP1*, *STXBP1*, *SHANK3*, *GRIN1*, *KIF1A* — the other genes implicated in the same Hamdan cohort); distinguishing feature is the *CACNG2* variant itself.
- **Omics-based diagnostics / liquid biopsy:** not applicable.

---

## 11. Outcome / Prognosis

**No disorder-specific survival, mortality, morbidity, QoL, or prognostic-factor data exist.** Intellectual disability is not itself fatal; life expectancy and functional outcome would be expected to track the severity of the cognitive/behavioral phenotype and any comorbid epilepsy, but this is general ID reasoning, not evidence for MRD10. The published cases describe mild-to-moderate ID with variable autism/seizures/ADHD (Cabet/Lesca poster), implying a spectrum from relatively independent functioning to needing substantial support. Prognostic biomarkers: none.

---

## 12. Treatment

**No disease-modifying or disorder-specific therapy exists, and none has been studied.** Management is **symptomatic and supportive**, as for non-syndromic intellectual disability generally:
- Developmental/educational support, special education, speech, occupational and physical therapy, behavioral therapy for autism features (general ID/ASD care; no CACNG2-specific evidence).
- Antiseizure medication for the subset with epilepsy (note: 2/9 in the series had **drug-resistant** seizures — Cabet/Lesca poster); specific regimens not reported.
- No pharmacotherapy targets stargazin/AMPAR dysfunction in humans; no gene, cell, or RNA-based therapy; no clinical trials (no NCT identifiers) retrieved for this disorder.
- Pharmacogenomics: not applicable.

Suggested intervention concept (generic): supportive/rehabilitative care, antiseizure pharmacotherapy — no verified NCIT CURIE looked up this session, so none asserted.

---

## 13. Prevention

- **Primary prevention:** none (de novo mutations are not preventable).
- **Secondary:** early developmental screening/intervention as for any ID (general, not disorder-specific).
- **Genetic counseling:** appropriate once a causal *CACNG2* variant is identified. For a de novo variant, recurrence risk to siblings is low but non-zero due to possible parental gonadal mosaicism; an affected individual who reproduces would have ~50% transmission risk (autosomal dominant). Prenatal/preimplantation testing is technically possible for a known familial variant. (Standard AD counseling principles; no disorder-specific guideline retrieved.)
- **Immunization / public-health / environmental / prophylaxis:** not applicable.

---

## 14. Other Species / Natural Disease

The mouse ortholog *Cacng2* has a well-known spontaneous mutant, **stargazer**, which is informative for gene biology though it models a different (ataxia/epilepsy) phenotype than human ID:
- **Species/gene:** mouse (*Mus musculus*; NCBITaxon:10090 — standard identifier, not separately verified this session); *Cacng2* ortholog; allele *Cacng2^stg^*, MGI allele record `MGI:1856548` ([MGI allele](https://www.informatics.jax.org/allele/MGI:1856548)).
- **Natural/mutant disease:** the stargazer phenotype arises from an Early transposon (ETn) insertion in intron 2 of *Cacng2*, disrupting expression; mice show **absence-like spike-wave seizures, cerebellar gait ataxia, and vestibular dysfunction** ([Letts et al. 1998 Nature Genetics, identifying Cacng2/stargazin](https://mouseion.jax.org/stfb1990_1999/1107); [review PMC548574](https://pmc.ncbi.nlm.nih.gov/articles/PMC548574)).
- **Allelic series:** *stg/stg* is most severe; *stg3J* is mildest (ataxia but no absence seizures) — ataxia is common to all alleles.
- **Mechanism parallel:** cerebellar granule cells in stargazer lack functional AMPA receptors — consistent with stargazin's role in AMPAR trafficking, linking the mouse to the human synaptic mechanism.
- **Compensation:** a *Cacng4* knockout is phenotypically normal, suggesting γ-subunit family members can compensate — relevant to interpreting dosage effects.
- **Zoonosis / cross-species transmission:** not applicable (genetic disorder).

No naturally occurring companion-animal/wildlife disease (OMIA) was retrieved for this entity.

---

## 15. Model Organisms

- **Mouse knock-in of the human variant (the disease-specific model):** a **heterozygous/knock-in V143L stargazin mouse** was engineered to model the human ID variant (Caldeira et al. 2022, Mol Psychiatry 27(5):2457–2469, [PMID 35256745, PMC9135633](https://europepmc.org/articles/PMC9135633)).
  - **Phenotype recapitulation:** reproduces cognitive and social deficits analogous to human ID/autism features, with CA1 hippocampal impaired spine maturation, abnormal basal-dendrite synaptic transmission, impaired basal-dendrite LTP, synaptic ultrastructural defects, and aberrant stargazin phosphorylation — a strong functional and behavioral recapitulation of the proposed mechanism (Caldeira 2022).
  - **Applications:** mechanistic dissection of AMPAR trafficking, synaptic plasticity, and cognition/sociability; a platform for candidate synaptic therapeutics.
  - **Limitations:** models a single variant (V143L); the parallel spontaneous *stargazer* mouse (loss of expression) shows ataxia/absence epilepsy not seen in the human ID index case, so cross-model phenotype divergence reflects allele-specific effects and must be interpreted carefully.
- **Spontaneous mouse allele:** *stargazer* (`MGI:1856548`; see §14) — long-standing model of *Cacng2* dysfunction (AMPAR trafficking, absence epilepsy, ataxia).
- **In vitro:** HEK293 cells and cultured hippocampal neurons used for the co-IP, surface-expression, and mEPSC assays (Hamdan 2011).
- Model databases: MGI (`MGI:1856548`).
- Suggested terms: NCBITaxon:10090 (*Mus musculus*), NCBITaxon:9606 (*Homo sapiens*) — canonical identifiers, not separately looked up this session.

---

## Evidence summary & key quotes

- **Hamdan et al., 2011, Am J Hum Genet 88(3):306–316, PMID 21376300, PMC3059427** (human + in vitro). Verbatim: *"CoIP studies showed that p.Val143Leu significantly decreases stargazin's ability to bind to GluR1 or GluR2"*; Fig 4B: *"Stg-V143L results in reduced surface and total GluR1"*; Fig 4C: *"Expression of Stg-V143L mutant decreases both mEPSC amplitude and frequency."* Abstract: *"Functional studies showed that all these missense mutations affect protein function in cell culture systems, suggesting that they may be pathogenic."* Note the cautious framing for missense variants vs. "likely pathogenic" for the cohort's truncating variants.
- **Caldeira et al., 2022, Mol Psychiatry 27(5):2457–2469, PMID 35256745, PMC9135633, DOI 10.1038/s41380-022-01487-w** (model organism + computational). Abstract quote: *"Knock-in mice harboring the V143L stargazin mutation manifest cognitive and social deficits."* Molecular dynamics predicted V143L weakens the AMPAR:stargazin complex. (Full abstract not quotable verbatim beyond this; summarized from the Europe PMC core record.)
- **Cabet/Lesca et al., ESHG conference poster P10.048.D (UCL Discovery)** — 9-patient GeneMatcher cohort; **unpublished/unreviewed**, treat as preliminary.
- Database/constraint sources: [ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/13657/gene/CACNG2), [LOVD](https://databases.lovd.nl/shared/variants/0000046857), [GeneBe (gnomAD v4.1.1)](https://genebe.net/gene/hg38/CACNG2), [NCBI Gene 10369](https://www.ncbi.nlm.nih.gov/gene/10369), [MGI allele MGI:1856548](https://www.informatics.jax.org/allele/MGI:1856548), [SFARI CACNG2](https://gene.sfari.org/database/human-gene/CACNG2).

**Principal gaps (no evidence retrieved / not applicable):** epidemiology (prevalence, incidence, sex ratio, geography), penetrance/expressivity quantification, natural history and prognosis, QoL metrics, any pharmacologic/advanced therapy or clinical trial, prevention beyond counseling, environmental/infectious factors, omics profiling, and ICD/Orphanet/MeSH codes. OMIM, Orphanet, publisher full-text, and the gnomAD browser were unreachable this session; the two secondary caveats above (provisional gene-disease status; low missense constraint) should accompany any use of this entry.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 7 |
| On topic | 5 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 26 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 2 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCBITaxon:10090` (2 mentions) - the report calls it "standard identifier, not separately verified this session", "Mus musculus"; NCBITaxon calls it **Mus musculus**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCBITaxon:10090` - called "standard identifier, not separately verified this session", "Mus musculus"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:614256` (3 mentions)
- `NC_000022.11:36` (1 mention)
- `MGI:1856548` (7 mentions)