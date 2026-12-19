---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5
cached: false
start_time: '2026-12-04T12:05:34.588494'
end_time: '2026-12-04T12:13:04.029076'
duration_seconds: 449.44
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Costeff Syndrome
  mondo_id: MONDO:0009787
  category: Mendelian
  causal_genes: OPA3
  omim_id: OMIM:258501
  synonyms: 3-methylglutaconic aciduria caused by mutation in OPA3; Costeff optic
    atrophy syndrome; MGA3; OPA3 3-methylglutaconic aciduria; autosomal recessive
    optic atrophy plus syndrome; autosomal recessive optic atrophy type 3; infantile
    optic atrophy with chorea and spastic paraplegia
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
  - claude-fable-5-2
  - claude-haiku-5-5
  web_search_requests: 7
  num_turns: 22
  total_cost_usd: 2.9992290049999997
  session_id: e361999b-fcdb-4ab4-b176-b6303e86a561
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 75
  retrieval_calls: 73
  assistant_text_blocks: 3
citation_count: 7
reference_validation:
  total_references: 38
  verified: 38
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 31
  quotes_valid: 30
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:7510656
  quotes_not_checkable: 1
  relevance_assessed: 38
  on_topic: 30
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 20
  verified: 16
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 4
  labels_matching: 2
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: DOID:0110004
    reported_labels:
    - DOID
    ontology_label: 3-methylglutaconic aciduria type 3
  labels_variant: 1
  unresolvable_prefixes:
  - OMIM
  - MGI
  - RGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Costeff Syndrome
- **MONDO ID:** MONDO:0009787 (if available)
- **Causal gene(s):** OPA3
- **OMIM:** OMIM:258501
- **Synonyms:** 3-methylglutaconic aciduria caused by mutation in OPA3; Costeff optic atrophy syndrome; MGA3; OPA3 3-methylglutaconic aciduria; autosomal recessive optic atrophy plus syndrome; autosomal recessive optic atrophy type 3; infantile optic atrophy with chorea and spastic paraplegia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Costeff Syndrome** covering all of the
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

Direct PubMed pages are blocked by bot checks, so I'm pulling the abstracts through the NCBI E-utilities API instead.

Research is nearly complete; one last fetch of a GeneReviews mirror for clinical frequencies and management detail, then I'll write the report.

# Costeff Syndrome (OPA3-related 3-methylglutaconic aciduria, MGA3): Disease Characteristics Report

**Scope.** This report covers the autosomal recessive disorder MONDO:0009787 / OMIM:258501, caused by biallelic variants in **OPA3**. It does not cover the allelic dominant disorder (autosomal dominant optic atrophy and cataract, ADOAC), which is mentioned only for contrast.

**Retrieval limits (read first).**
- NCBI Bookshelf, PubMed and PMC web pages, OMIM and Orphanet all blocked automated access in this session.
- PubMed abstracts were retrieved through NCBI E-utilities. Quotes are short verbatim fragments (under about 120 characters, whitespace normalised) relayed by a fetch tool, so check them against the record before database entry.
- GeneReviews chapter content beyond its PubMed abstract comes from an abridged third-party copy (FindZebra, retrieved 2021-01-18), not the current NBK1473 text.
- Ontology IDs are given only where retrieved (the HPO annotation set, MONDO cross-references, HGNC, Alliance). For GO, CL, UBERON, CHEBI and NCIT I give labels only; the IDs still need lookup.

---

## 1. Disease Information

**Overview.** Costeff syndrome is an autosomal recessive neuro-ophthalmologic disorder caused by biallelic loss-of-function variants in **OPA3** (HGNC:8142, 19q13.32). It combines early-onset bilateral optic atrophy, a choreoathetoid movement disorder, later spastic paraparesis, mild ataxia and occasional mild cognitive deficit, with mildly raised urinary 3-methylglutaconic and 3-methylglutaric acids.

- MONDO defines it as "an organic aciduria characterized by the association of optic atrophy and choreoathetosis with 3-methylglutaconic aciduria" ([OLS MONDO:0009787](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0009787)).
- The original description (Costeff 1989, PMID 2494568) reported "19 cases of a familial syndrome", almost all in Iraqi Jews.
- The organic aciduria was added in 1993: "All 18 showed abnormally elevated excretion of 3-methylglutaconic acid in their urine" (PMID 8494328).
- The gene was identified in 2001 (Anikster et al., PMID 11668429).
- Current nomenclature places it among "mitochondrial membrane associated disorders (OPA3 defect or Costeff syndrome" within secondary 3-methylglutaconic acidurias (Wortmann 2013, PMID 23296368).

**Identifiers** (from the MONDO record unless stated):

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0009787 (label "3-methylglutaconic aciduria type 3") |
| OMIM (phenotype) | 258501 |
| OMIM (gene) | 606580 (via HGNC) |
| Orphanet | 67047 |
| MeSH | C535311 |
| DOID | DOID:0110004 |
| GARD | 0005663 |
| UMLS / MedGen | C0574084 / 108273 |
| SNOMED CT | 297232009 |
| NANDO | 1200992 |
| ICD-11 foundation | 535412248 |
| ICD-10 | No mapping in the MONDO record; not confirmed in this session |

**Synonyms** (MONDO): 3-methylglutaconic aciduria type III; MGA3 / MGCA3 / MGA type III; Costeff optic atrophy syndrome; Iraqi Jewish optic atrophy plus; OPA3 defect; OPA3 3-methylglutaconic aciduria; autosomal recessive optic atrophy plus syndrome; autosomal recessive optic atrophy type 3; infantile optic atrophy with chorea and spastic paraplegia.

**Evidence type.** All information is aggregated disease-level data: published case series (n = 19, 11, 36, 28, 16 and 9), single-family reports, GeneReviews, and animal models. No EHR-derived data were found.

---

## 2. Etiology

**Causal factor.** The disorder is monogenic, caused by biallelic germline OPA3 variants.
- MedlinePlus: "OPA3 gene mutations that result in Costeff syndrome lead to a loss of OPA3 protein function" ([MedlinePlus Genetics](https://medlineplus.gov/genetics/condition/costeff-syndrome/)).
- The Iraqi-Jewish founder variant abolishes mRNA expression in patient fibroblasts (PMID 11668429).

**Genetic risk factors.**
- Homozygosity for the founder splice variant c.143-1G>C (IVS1-1G>C): "Iraqi-Jewish patients with type III MGA are homozygous for a splice site founder mutation" (PMID 12126933).
- Parental consanguinity and Iraqi-Jewish ancestry.
- No susceptibility loci or GWAS signals apply.

**Modifiers.** None have been identified. Severity varies even within families sharing the same founder genotype (GeneReviews via [FindZebra copy](https://www.findzebra.com/details/L4vYNqm-costeff-syndrome)), which implies unidentified modifiers; this is an inference.

**Environmental risk and protective factors.**
- No environmental cause or protective factor has been established.
- GeneReviews advises avoiding "Use of tobacco, alcohol, and medications known to impair mitochondrial function" (PMID 20301646). This is expert opinion extrapolated from mitochondrial optic neuropathies.

**Gene–environment interaction.** There are no human data. Zebrafish opa3 mutants are "sensitive to inhibitors of the electron transport chain" despite "normal mitochondrial oxidative phosphorylation profiles" (PMID 20627962), which gives model-organism support for avoiding mitochondrial toxins.

---

## 3. Phenotypes

Frequencies come from Elpeleg 1994 (36 individuals, as summarised in GeneReviews via FindZebra), Yahalom 2014 (28 patients, PMID 25201222), Huna-Baron 2022 (9 patients, PMID 33870938) and the HPO annotation set ([HPO OMIM:258501](https://ontology.jax.org/api/network/annotation/OMIM:258501)).

| Phenotype | HPO term | Type | Onset | Frequency / severity | Course |
|---|---|---|---|---|---|
| Bilateral optic atrophy | HP:0000648 Optic atrophy | Sign | Infancy to early childhood | 10/10 (HPO); most frequent feature (PMID 7510656) | Progressive early, then slow |
| Reduced visual acuity | HP:0007663; HP:0000505 Visual impairment | Symptom | First years | Normal in two 2-year-olds; 6/21 or worse in 14 aged 3–21; 3/60 or worse in 20 aged 5–37; mean 1.4 ± 0.8 logMAR in 9 patients | Deteriorates, not correlated with age |
| Nystagmus (infantile, horizontal) | Label: Horizontal nystagmus | Sign | Infancy | 7/9 | Stable |
| Strabismus | Label: Strabismus (exotropia/esotropia) | Sign | Childhood | 4/9 (3 exotropia, 1 esotropia) | – |
| Dysmetric saccades / gaze apraxia | Label: Saccadic dysmetria | Sign | Childhood | 9/9 | – |
| Visual field defect | Label: Central/cecocentral scotoma | Sign | – | Generalised depression 5/7, cecocentral 2/7 | – |
| Chorea / choreoathetosis | HP:0002072 Chorea; HP:0002071 Abnormality of extrapyramidal motor function | Sign | Infancy to first decade | 32/36; major disability in 17, minor in 12, mild in 3 | Not clearly worsening with age |
| Spasticity / spastic paraparesis | HP:0001257 Spasticity; HP:0001347 Hyperreflexia; HP:0003487 Babinski sign | Sign | Second decade | About half (Costeff 1989); 27/36 had some spasticity, severe disability in 12 | Progressive (r = 0.71 with age) |
| Cerebellar ataxia | HP:0001251 Ataxia | Sign | Childhood | 18/36 ataxia and/or dysarthria, mostly mild | Fairly stable |
| Dysarthria | HP:0001260 Dysarthria | Sign | Childhood | Grouped with ataxia above | – |
| Cognitive deficit | HP:0100543 Cognitive impairment | Sign | Childhood | IQ ≥71 in 19/36, 55–71 in 13/36, 40–54 in 4/36; adult mean verbal IQ 85 | Stable |
| Delayed motor milestones | Label: Motor delay | Sign | Infancy | Presenting feature in the Yahalom cohort | – |
| Seizures / ESES | Label: Seizure; ESES | Sign | Early childhood | "Not typical"; partial seizures in 1; ESES in 2; 2/3 Afghani siblings | – |
| Dystonia, developmental regression (atypical) | Labels: Dystonia; Developmental regression | Sign | 7 months | Single case (PMID 26190011) | – |
| Peripheral neuropathy, migraine-like headache | Labels only | Sign / symptom | – | Afghani family only (PMID 31928268) | – |
| 3-Methylglutaconic aciduria | HP:0003535 | Laboratory | Lifelong | 10/10 (HPO); mild and variable, can overlap controls | Stable; not related to severity |
| 3-Methylglutaric aciduria | HP:0003344 | Laboratory | Lifelong | 10/10 (HPO) | – |
| Retinal nerve fibre layer / ganglion cell thinning on OCT | Label: Retinal nerve fiber layer thinning | Imaging | Second to third decade | Diffuse thinning in 6 examined | Progressive |

Supporting quotes:
- "Optic atrophy is associated with progressive decrease in visual acuity within the first years of life" (PMID 20301646).
- "Most individuals have chorea, often severe enough to restrict ambulation." "Some are confined to a wheelchair from an early age." (PMID 20301646).
- "Ataxia and chorea were the dominant motor features in childhood"; "Pyramidal dysfunction appeared later and progressed with age (r = 0.71, p < 0.001)" (PMID 25201222).
- "Clinical abnormalities in decreasing order of frequency were bilateral optic atrophy, extrapyramidal signs", followed by spasticity, ataxia, dysarthria and cognitive deficit (PMID 7510656).
- "poor vision was the presenting symptom in only 50% of our patients" (PMID 33870938).
- "Adult patients with Costeff syndrome have intact global cognition and learning abilities"; "the working memory index was significantly lower than the general cognitive functioning" (PMID 25657044).

**Negative findings.** The electroretinogram is normal, and no cardiac or structural brain abnormalities have been reported in the main cohorts (GeneReviews via FindZebra). One Afghani sibling had diffuse atrophy on brain MRI (PMID 31928268, full text).

**Quality of life.** No EQ-5D, SF-36 or PROMIS data were found. Functionally, "Spasticity significantly increases over the years and is the most crucial determinant of neurological dysfunction" (PMID 25201222). Visual loss, chorea and spasticity "often caused major disability" (PMID 7510656, paraphrased by the retrieval tool).

---

## 4. Genetic / Molecular Information

**Causal gene.** OPA3, "outer mitochondrial membrane lipid metabolism regulator OPA3" ([HGNC](https://rest.genenames.org/fetch/symbol/OPA3)).

| Field | Value |
|---|---|
| HGNC ID | HGNC:8142 |
| NCBI Gene | 80207 |
| Ensembl | ENSG00000125741 |
| UniProt | Q9H6K4 |
| OMIM gene | 606580 |
| Location | 19q13.32 |
| MANE Select | NM_025136.4 / ENST00000263275.5 |

- "OPA3 consists of two exons and codes for a peptide of 179 amino acids" (PMID 12126933).
- A third alternative exon gives "two gene transcripts, OPA3A and OPA3B", and the data "implicate loss of OPA3A rather than gain of OPA3B in disease etiology" (PMID 20350831).

**Biallelic variants reported in Costeff syndrome** (all germline):

| Variant | Type | Zygosity / ancestry | Source |
|---|---|---|---|
| c.143-1G>C (IVS1-1G>C) | Splice acceptor; abolishes mRNA | Homozygous; Iraqi-Jewish founder; one Syrian-Jewish child | PMID 11668429, 12126933, 26190011 |
| c.320_337del (p.Gln108_Glu113del) | In-frame deletion | Homozygous; Kurdish-Turkish | PMID 12126933 |
| c.415C>T (p.Gln139Ter) | Nonsense ("first nonsense mutation found in OPA3") | Homozygous; reported as Indian origin in a later review | PMID 18985435 |
| c.1A>G (p.Met1Val) + c.142+5G>C | Start-loss + intronic splice | Compound heterozygous; two siblings | PMID 24749080 |
| c.32T>A (p.Leu11Gln) | Missense | Homozygous; consanguineous Pakistani family | PMID 23700088 |
| c.142+2_142+3dupTG | Splice donor | Homozygous; consanguineous Afghani family | PMID 31928268 |

**ClinVar.**
- An E-utilities query returned 50 pathogenic or likely pathogenic OPA3 records, of which 21 are "Pathogenic", out of 687 total OPA3 records.
- Records read directly include c.55del (p.Val19fs), c.39C>G (p.Tyr13Ter), c.103G>T (p.Glu35Ter), c.143-1G>A, c.143-2_143-1delinsCC, c.32T>A (p.Leu11Gln) and two partial-gene deletions, all annotated to "3-Methylglutaconic aciduria type 3".
- The founder variant's own ClinVar record and its ACMG classification could not be read in this session.
- The partial deletions in ClinVar suggest copy-number analysis has some value, although the GeneReviews copy lists deletion/duplication yield as "Unknown".

**Allele frequency.**
- The founder variant "was detected in 8 of 85 anonymous Israeli individuals of Iraqi Jewish origin" (PMID 11668429), about 1 in 10 carriers.
- GeneReviews later revised the carrier rate to 1:20–1:30 (via FindZebra).
- gnomAD frequencies were not retrieved.
- p.Leu11Gln was absent from 342 Pakistani controls (PMID 23700088).

**Functional consequence.**
- Recessive disease is loss of function (null, splice, start-loss).
- Heterozygous carriers of the founder allele are clinically unaffected, according to a review excerpt surfaced by search (PMC3987911).
- The dominant allelic disorder ADOAC is caused by heterozygous missense variants such as p.Gly93Ser and p.Gln105Glu. For these, "OPA3 mutations may cause optic atrophy via a gain-of-function mechanism" (PMID 20372962; also PMID 15342707, 25159689).

**Other categories.**
- Modifier genes: none identified.
- Epigenetics: no data found.
- Chromosomal abnormalities: none characteristic.
- Somatic variants and mosaicism: not reported.

---

## 5. Environmental Information

- **Environmental and lifestyle factors:** none are causal. Tobacco, alcohol and mitochondrial-toxic medications are to be avoided on precautionary grounds (PMID 20301646).
- **Infectious agents:** not applicable.

---

## 6. Mechanism / Pathophysiology

**Causal chain** (D = demonstrated, I = inferred):

1. Biallelic OPA3 loss-of-function variants **lead to** absent or non-functional OPA3A protein. (D, human fibroblasts: mRNA abolished, PMID 11668429; the second allele is degraded in compound heterozygotes, PMID 24749080.)
2. Loss of OPA3, a mitochondrial membrane protein, **results in** abnormal mitochondrial network morphology.
   - D: "Immunofluorescence studies on patient's cells showed fragmented mitochondrial morphology" (PMID 24749080).
   - D: "Opa3(-/-) mice displayed disrupted mitochondrial morphology in the retina" (PMID 21613372).
   - Conflicting in vitro data: knockdown in cultured cells gave elongated mitochondria and overexpression gave fragmentation, so OPA3 "has a crucial role in mitochondrial fission" (PMID 20372962). The direction of the morphological change is therefore context-dependent and unresolved.
3. Disturbed mitochondrial membrane function **leads to** two branches.
   - **3a (metabolic branch).** Mitochondrial acetyl-CoA is diverted through HMG-CoA to 3-methylglutaconyl-CoA, and "hydrolysis of the CoA moiety of 3-methylglutaconyl CoA generates 3MGA", producing 3-MGC and 3-MGA aciduria.
     - I: the route is a proposed hypothesis, described by its authors as "If experimentally confirmed" (PMID 24407466).
     - D in zebrafish: the mutant "demonstrates a requirement for mitochondrial OPA3 to limit HMG-CoA-derived MGC" (PMID 20627962).
     - The aciduria is a biomarker. Its level does not track clinical severity ([MedlinePlus](https://medlineplus.gov/genetics/condition/costeff-syndrome/)), so it is unlikely to be the neurotoxic agent (I).
   - **3b (bioenergetic and stress-vulnerability branch).** Baseline oxidative phosphorylation is largely preserved, but cells are abnormally sensitive to respiratory-chain stress.
     - D in zebrafish: PMID 20627962.
     - D in the dominant OPA3 disease only: a "common coupling defect of oxidative phosphorylation in fibroblasts" of OPA1, OPA3 and LHON patients (PMID 18496845). Extrapolation to Costeff syndrome is inferred.
4. Stress vulnerability in high-energy, long-axon neurons **results in** retinal ganglion cell and optic nerve axon degeneration. (D in mouse: "Visual function is severely reduced, consistent with significant loss of retinal ganglion cells", PMID 18222992. D in human by OCT: PMID 33870938.) This **leads to** optic atrophy and visual loss.
5. In parallel, dysfunction of basal ganglia, cerebellar and corticospinal neurons **leads to** early chorea and ataxia, then length-dependent corticospinal degeneration with progressive spastic paraparesis. (I: no human neuropathology was retrieved. Supported by extrapyramidal dysfunction in the mouse, PMID 18222992, and ataxia and movement disorder in zebrafish, PMID 20627962.)
6. Cumulative neuronal loss **results in** the slowly progressive disability of adulthood, driven mainly by spasticity (D, PMID 25201222).

**Checklist detail.**
- **Protein and subcellular location.** GFP-tagged OPA3 localisation was "predominantly mitochondrial" rather than peroxisomal (PMID 20350831). Ryu et al. assign it to the outer membrane as "an integral MOM protein" (PMID 20372962); earlier predictions placed it in the inner membrane. Suggested GO labels: mitochondrial outer membrane; mitochondrion organization; mitochondrial fission; regulation of lipid metabolic process.
- **Lipid metabolism and thermogenesis (mouse).** Opa3 L122P mice show "A 90% reduction in uncoupling protein 1 (UCP1) expression in interscapular BAT", an 80% fall in IGF-1, expanded brown fat and hepatic steatosis. The study "identified Opa3 as a novel regulator of lipid metabolism" (PMID 22869679). No human correlate is known.
- **Skeleton (mouse).** "Opa3L122P mice showed an 8-fold elevation in tibial marrow adiposity" with cortical strength reduced by 65% (PMID 27106103). No human skeletal phenotype has been reported.
- **Heart.** Cardiomyocyte-specific Opa3 deletion "led to the progressive dilated cardiomyopathy", and "OPA3 forms multimers that are required for its interaction with phospholamban (PLN)" to sustain SERCA2a activity (Geng 2026, PMID 42310006, male mice). L122P mice and OPA3-null cattle also develop dilated cardiomyopathy (PMID 18222992, 20923700). No cardiac abnormality has been reported in human Costeff cohorts, a notable species difference.
- **Apoptosis.** OPA3 overexpression sensitises cells to apoptosis in vitro (PMID 20372962).
- **Immune involvement:** no evidence.
- **Epigenetic changes:** no data.
- **Omics, single-cell, spatial and CRISPR-screen data:** no disease-specific datasets were found.
- **Cell types (labels):** retinal ganglion cell (primary); inferred medium spiny neuron, Purkinje cell and corticospinal upper motor neuron; in models, brown adipocyte and cardiomyocyte.

---

## 7. Anatomical Structures Affected

| Level | Structures (labels; IDs not retrieved) |
|---|---|
| Primary organs | Eye (retina, ganglion cell layer, optic nerve, optic disc); central nervous system |
| CNS regions (inferred from signs) | Basal ganglia / striatum (chorea); cerebellum (ataxia, dysarthria, saccadic dysmetria); corticospinal tract (spastic paraparesis) |
| Secondary | Musculoskeletal: Achilles tendon shortening from spasticity (GeneReviews surveillance item) |
| Body systems | Visual and nervous; metabolic marker in urine |
| Cells | Retinal ganglion cells and their axons |
| Subcellular | Mitochondrion (outer membrane per PMID 20372962) |
| Laterality | Bilateral and usually symmetric; one case with asymmetric optic atrophy (PMID 26190011) |

Not affected in humans: heart, structural brain anatomy, and retinal photoreceptor function (normal ERG).

---

## 8. Temporal Development

- **Onset.** Infancy to early childhood with an insidious course. GeneReviews places onset before age ten (PMID 20301646). Presentation is with delayed motor milestones, chorea, ataxia and visual disturbance (PMID 25201222). Vision can be normal at age 2.
- **Stages.**
  - Early (first decade): optic atrophy, falling acuity, nystagmus, chorea, mild ataxia.
  - Intermediate (second decade): spastic paraparesis appears: "About one-half the patients developed spastic paraparesis during the second decade of life." (PMID 2494568).
  - Late (adulthood): slowly increasing spasticity and gait impairment.
- **Rate and course.** Chronic, lifelong and slowly progressive, described as "relatively stable" in GeneReviews. "The majority of patients could still walk beyond the fifth decade." (PMID 25201222). The course is not episodic and has no remissions.
- **Atypical course.** One child had regression at 7 months and ESES in the second year (PMID 26190011).
- **Critical periods.** None are defined. Early childhood is the window for low-vision and developmental intervention (inference).

---

## 9. Inheritance and Population

- **Inheritance.** Autosomal recessive (HP:0000007), with a 25% recurrence risk for siblings. "Sixteen had similarly affected siblings, but none had affected parents." (PMID 2494568).
- **Penetrance and expressivity.** Penetrance appears complete in homozygotes (no non-penetrant homozygotes reported; inference). Expressivity is variable, including within families.
- **Anticipation and germline mosaicism.** Not applicable and not reported.
- **Prevalence.**
  - Iraqi Jews: "a minimal prevalence rate in this ethnic group of about 1:10,000" (PMID 2494568).
  - MedlinePlus: "an estimated 1 in 10,000 individuals in the Iraqi Jewish population, in which at least 40 cases have been described".
  - Elsewhere the disorder is extremely rare, with roughly 50 patients in the literature by 2022 (PMID 33870938).
  - No Orphanet prevalence figure or incidence data were retrieved.
- **Founder effect.** c.143-1G>C accounts for 100% of pathogenic alleles in Iraqi Jews (GeneReviews). Linkage disequilibrium was shown at 19q13.2–q13.3 with a LOD score of 6.14 (PMID 9097959).
- **Carrier frequency.** About 1:10 from 8 of 85 individuals (PMID 11668429), later revised to 1:20–1:30 (GeneReviews copy).
- **Consanguinity.** Present in the Afghani, Pakistani and Syrian-Jewish families (PMID 31928268, 23700088, 26190011).
- **Geographic and ethnic distribution.** Israel (Iraqi-Jewish community), with single families of Kurdish-Turkish, Indian, Afghani, Pakistani and Syrian-Jewish origin and one compound-heterozygous sibship reported from the US.
- **Sex ratio.** No consistent bias. The 1989 series had 17 of 19 females; the 2014 cohort had 16 of 28 males.
- **Age distribution.** Patients were observed from 0.5 to 68 years, mean 28.6 ± 16.1 years (PMID 25201222).

---

## 10. Diagnostics

**Laboratory.**
- Urine organic acids by GC-MS show mildly raised 3-methylglutaconic and 3-methylglutaric acid.
- "The combined excretion of 3-methylglutaconic and 3-methylglutaric acid ranged between 9 and 187 mmol/mol creatinine." (PMID 7510656).
- Levels are "variable, sometimes even overlapping that of normal controls" (GeneReviews copy), so a normal result does not exclude the diagnosis.
- No other blood biomarkers are established.
- "Leucine Loading Test is Only Discriminative for 3-Methylglutaconic Aciduria Due to AUH Defect" (title of PMID 24757000; abstract not retrieved).

**Ophthalmology and electrophysiology.**
- Fundoscopy shows optic disc pallor.
- VEP latencies are prolonged and the ERG is normal (GeneReviews copy).
- OCT shows diffuse retinal nerve fibre layer and ganglion cell thinning (PMID 33870938).
- Visual fields show generalised depression or cecocentral defects.
- EEG is indicated if seizures or regression occur (ESES reported).

**Imaging.** Brain MRI is usually without structural abnormality, with occasional diffuse atrophy.

**Biopsy and pathology.** Not required for diagnosis. No human histopathology was retrieved.

**Genetic testing.**
- Diagnosis is established by biallelic OPA3 pathogenic variants (PMID 20301646).
- In Iraqi-Jewish probands, targeted testing for c.143-1G>C detects 100% of alleles.
- Otherwise, use OPA3 sequencing or a multigene panel (optic atrophy, 3-MGA-uria, chorea, ataxia, spastic paraplegia), or exome or genome sequencing.
- Exome sequencing has given the diagnosis by "reverse phenotyping": "Investigation of optic atrophy was initiated only after genetic analysis" (PMID 23700088).
- Deletion/duplication analysis is second-line, given the partial deletions in ClinVar.
- Karyotype, FISH, mtDNA testing and repeat-expansion testing are not indicated, except to exclude differentials such as LHON.
- OPA3 screening has low yield in 3-MGA-uria without the Costeff phenotype: mutations were found in only 2 of 13 screened patients, both with the classic phenotype (PMID 15902555).

**Clinical criteria.** There are no formal criteria. The suggestive triad is early bilateral optic atrophy, choreoathetosis and raised urinary 3-MGC/3-MGA.

**Differential diagnosis** (GeneReviews copy; PMID 23296368, 23355087):
- Behr syndrome (OPA1, autosomal recessive): the closest mimic. Ataxia is obligatory in Behr syndrome and there is no 3-MGA-uria.
- Other 3-MGA-uria disorders: AUH defect, Barth syndrome (TAZ), MEGDEL (SERAC1), DCMA (DNAJC19), TMEM70 defect, Sengers syndrome (AGK), CLPB, HTRA2 and TIMM50 defects.
- Dominant OPA3 disease (ADOAC), OPA1 dominant optic atrophy and LHON.
- Complicated hereditary spastic paraplegias and childhood-onset genetic choreas (PMID 29801190).

**Screening.**
- No newborn screening exists. 3-MGA is not a reliable dried-blood-spot analyte for this condition (inference).
- Carrier testing is available for relatives. Population carrier screening for the founder variant in Iraqi Jews is feasible, but its programme status was not retrieved.

---

## 11. Outcome / Prognosis

- **Survival.** No survival curves or mortality rates exist. Adults in the seventh decade are reported, and "life expectancy beyond the seventh decade is unknown" (GeneReviews copy). The disorder does not appear to be life-limiting in childhood.
- **Morbidity.**
  - Severe visual impairment: 3/60 or worse in most adults; "20/150 to counting fingers" in the Afghani family (PMID 31928268).
  - Chorea can restrict walking, with some early wheelchair use.
  - Spasticity is the main driver of adult disability.
  - Cognition is largely preserved (PMID 25657044).
- **Complications.** Gait loss, contractures and Achilles tendon shortening; feeding difficulty in some; rarely epilepsy or ESES.
- **Recovery.** None. Deficits are permanent.
- **Prognostic factors.** Age predicts pyramidal dysfunction. Urinary 3-MGA level does not predict severity. No genotype–phenotype correlation or prognostic biomarker exists.
- **Quality-of-life instruments.** No published data.

---

## 12. Treatment

There is no disease-modifying therapy, and management is supportive and multidisciplinary (PMID 20301646).

| Modality | Detail | Evidence | NCIT label (ID not retrieved) |
|---|---|---|---|
| Spasticity and tone | Options named by GeneReviews: "baclofen, tizanidine, Botox®, anti-parkinsonian medications" | Expert opinion; no Costeff-specific trials | Baclofen; Tizanidine; Botulinum Toxin Type A |
| Chorea | Treated "as in the general population" | Expert opinion | Supportive Care |
| Visual impairment | Low-vision aids and services, educational support | Expert opinion | Low Vision Aid |
| Rehabilitation | Physical, occupational and speech therapy; orthopaedic management of tendon shortening | Expert opinion | Physical Therapy; Occupational Therapy; Speech Therapy |
| Seizures / ESES | Standard anti-seizure management | Case-level | Anticonvulsant Therapy |
| Coenzyme Q10 | **Ineffective.** "Coenzyme Q10 was administered under placebo controlled blinded crossover conditions to six subjects"; "Despite attainment of high plasma levels of coenzyme Q10, no clinical benefit was observed" | Small blinded crossover trial (PMID 9533558) | Coenzyme Q10 |

- **Gene, cell, RNA, targeted and immune therapies:** none exist for OPA3.
- **Preclinical leads.** Cardiomyocyte Opa3 overexpression improved heart-failure models (PMID 42310006), which is not applicable to the neurological phenotype. iPSC work in hereditary optic neuropathies is reviewed in PMID 33477675 (title only retrieved).
- **Clinical trials.** No interventional trial specific to Costeff syndrome was identified. A ClinicalTrials.gov query returned only a generic rare-disease registry (NCT01793168, CoRDS) and an unrelated metabolic screening study (NCT05910151), and the result list was truncated.
- **Pharmacogenomics:** none.
- **Surveillance.** Annual ophthalmological examination (acuity, colour vision, fields), plus periodic neurological, orthopaedic, therapy and feeding review (GeneReviews copy).
- **Avoid.** Tobacco, alcohol and mitochondrial-toxic drugs.

---

## 13. Prevention

- **Primary prevention.** Genetic counselling. Carrier testing is available for at-risk relatives and, potentially, for Iraqi-Jewish couples. GeneReviews notes "carrier testing for at-risk family members, prenatal testing for pregnancies at increased risk" and preimplantation testing once the familial variants are known (PMID 20301646).
- **Secondary prevention.** Early diagnosis in children with optic atrophy and a movement disorder: "We recommend that patients with early optic atrophy, and especially those with motor dysfunction, be examined for this organic aciduria." (PMID 8494328). Affected siblings can be detected early.
- **Tertiary prevention.** Spasticity management, physiotherapy to prevent contractures, low-vision rehabilitation, and avoidance of mitochondrial toxins.
- **Not applicable.** Immunisation, prophylactic drugs, and public-health or environmental interventions.

---

## 14. Other Species / Natural Disease

- **Cattle (*Bos taurus*).** A naturally occurring OPA3 disease exists: "the nonsense mutation c.343C>T in the bovine OPA3 gene causes the late-onset dilated cardiomyopathy" in Red Holstein cattle, and "BDCMP follows an autosomal recessive pattern of inheritance" (PMID 20923700). The same variant was found in all nine affected Holstein-Friesian cows in Japan and none of 12 controls (PMID 25947227).
  - Comparative note: cattle show a cardiac phenotype and humans a neuro-ophthalmic one. Whether affected cattle have optic or neurological disease was not stated in the retrieved abstracts.
  - The OMIA entry, NCBI Taxon IDs and breed (VBO) IDs could not be retrieved.
- **Orthologs** ([Alliance of Genome Resources](https://www.alliancegenome.org/api/gene/HGNC:8142/orthologs?limit=50)):
  - Mouse: Opa3 (MGI:2686271)
  - Rat: Opa3 (RGD:1309147)
  - Zebrafish: opa3 (ZFIN:ZDB-GENE-050210-1)
  - *Drosophila*: CG13601 (FBgn0039126)
  - *C. elegans*: H43I07.1 (WBGene00019274)
  - *Xenopus*: opa3 genes
  - Yeast: none returned
- **Other organisms.** An OPA3-like protein is essential for mitochondrial homeostasis in *Plasmodium falciparum* (PMID 37819580, title only), indicating deep conservation.
- **Zoonotic transmission:** not applicable.

---

## 15. Model Organisms

| Model | Type | Recapitulation | Limitations | Source |
|---|---|---|---|---|
| Mouse B6;C3-Opa3 L122P | ENU missense (c.365T>C, p.L122P); homozygotes affected | Severe visual loss with retinal ganglion cell and optic nerve degeneration; extrapyramidal dysfunction; reduced lifespan ("majority dying before 4 months"); low weight; raised 3-MGA. "All of these defects are synonymous with the phenotypic characteristics of Type III MGA found in humans." | Missense rather than null; dilated cardiomyopathy, early death, fat, thermogenesis and skeletal phenotypes are not seen in patients | PMID 18222992, 21613372, 22869679, 27106103 |
| Mouse Opa3-/- | Knockout | Disrupted retinal mitochondrial morphology | Limited phenotyping in the retrieved abstract | PMID 21613372 |
| Mouse cardiomyocyte-specific Opa3 deletion or overexpression | Conditional | Progressive dilated cardiomyopathy; rescue by overexpression | Cardiac only; male mice | PMID 42310006 |
| Zebrafish opa3 null | "We isolated a zebrafish opa3 null allele" | Raised 3-MGC, optic nerve deficits, ataxia and extrapyramidal movement disorder; sensitive to electron-transport-chain inhibitors | Larval and fish physiology; long-term course not modelled | PMID 20627962 |
| Patient fibroblasts | Cellular | Absent OPA3 mRNA; fragmented mitochondria | Not the affected cell type | PMID 11668429, 24749080 |
| HeLa and other lines (overexpression, RNAi) | In vitro | OPA3 dose controls fission, fusion and apoptosis sensitivity | Overexpression artefacts; findings conflict with patient cells | PMID 20372962 |
| Cattle c.343C>T | Natural large-animal model | Recessive dilated cardiomyopathy | See section 14 | PMID 20923700 |

- **Applications.** Retinal ganglion cell degeneration, the origin of 3-MGA, mitochondrial dynamics, toxin-sensitivity (gene–environment) testing, and cardiac and adipose biology.
- **Gaps.** No patient-derived iPSC retinal ganglion cell or organoid model specific to Costeff syndrome was found.
- **Resources.** MGI (MGI:2686271), ZFIN (ZDB-GENE-050210-1), and IMPC or IMSR for strain availability (not queried).

---

## Key references (all retrieved via PubMed E-utilities unless noted)

- Costeff H, et al. Neurology 1989;39:595-7. PMID 2494568
- Costeff H, et al. Ann Neurol 1993;33:103-4. PMID 8494328
- Elpeleg ON, et al. Dev Med Child Neurol 1994;36:167-72. PMID 7510656
- Nystuen A, et al. Hum Mol Genet 1997;6:563-9. PMID 9097959
- Costeff H, et al. Brain Dev 1998;20:33-5. PMID 9533558
- Anikster Y, et al. Am J Hum Genet 2001;69:1218-24. PMID 11668429
- Kleta R, et al. Mol Genet Metab 2002;76:201-6. PMID 12126933
- Reynier P, et al. J Med Genet 2004;41:e110. PMID 15342707
- Neas K, et al. J Inherit Metab Dis 2005;28:525-32. PMID 15902555
- Anikster Y. Costeff Syndrome. GeneReviews 2006, updated 2020 Apr 30. PMID 20301646 ([NBK1473](https://www.ncbi.nlm.nih.gov/books/NBK1473/); chapter body via the [FindZebra copy](https://www.findzebra.com/details/L4vYNqm-costeff-syndrome))
- Ho G, et al. J Inherit Metab Dis 2008;31 Suppl 2:S419-23. PMID 18985435
- Davies VJ, et al. Brain 2008;131:368-80. PMID 18222992
- Chevrollier A, et al. Ann Neurol 2008;63:794-8. PMID 18496845
- Huizing M, et al. Mol Genet Metab 2010;100:149-54. PMID 20350831
- Ryu SW, et al. Cell Mol Life Sci 2010;67:2839-50. PMID 20372962
- Pei W, et al. Development 2010;137:2587-96. PMID 20627962
- Powell KA, et al. Invest Ophthalmol Vis Sci 2011;52:4369-80. PMID 21613372
- Owczarek-Lipska M, et al. Genomics 2011;97:51-7. PMID 20923700
- Wells T, et al. Hum Mol Genet 2012;21:4836-44. PMID 22869679
- Wortmann SB, et al. J Inherit Metab Dis 2013;36:923-8. PMID 23296368
- Wortmann SB, et al. J Inherit Metab Dis 2013;36:913-21. PMID 23355087
- Arif B, et al. JAMA Neurol 2013;70:783-7. PMID 23700088
- Su B, Ryan RO. J Inherit Metab Dis 2014;37:359-68. PMID 24407466
- Lam C, et al. Mol Genet Metab Rep 2014;1:114-123. PMID 24749080
- Yahalom G, et al. J Neurol 2014;261:2275-82. PMID 25201222
- Sofer S, et al. Am J Med Genet B 2015;168B:197-203. PMID 25657044
- Carmi N, et al. Eur J Paediatr Neurol 2015;19:733-6. PMID 26190011
- Sergouniotis PI, et al. Neurogenetics 2015;16:69-75. PMID 25159689
- Horiuchi N, et al. J Vet Med Sci 2015;77:1281-3. PMID 25947227
- Navein AE, et al. Hum Mol Genet 2016;25:2404-16. PMID 27106103
- Blumkin L, et al. Neuropediatrics 2018;49:246-255. PMID 29801190
- Gaier ED, et al. Ophthalmic Genet 2019;40:570-573. PMID 31928268
- Huna-Baron R, et al. J Neuroophthalmol 2022;42:e147-e152. PMID 33870938
- Geng N, et al. Nat Commun 2026;17:7665. PMID 42310006

Database sources: [MONDO via OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0009787); [HPO annotations](https://ontology.jax.org/api/network/annotation/OMIM:258501); [HGNC](https://rest.genenames.org/fetch/symbol/OPA3); [MedlinePlus Genetics](https://medlineplus.gov/genetics/condition/costeff-syndrome/) (updated 2019-02-01); [Alliance orthologs](https://www.alliancegenome.org/api/gene/HGNC:8142/orthologs?limit=50); ClinVar via E-utilities (queried 2026-12-04).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 38 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 31 |
| Quoted claims found in source | 30 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 38 |
| On topic | 30 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:7510656` *(abstract only)*: "often caused major disability"
  - Text part not found as substring: 'often caused major disability' (note: only abstract available for PMID:7510656, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:15342707`: "OPA3 mutations may cause optic atrophy via a gain-of-function mechanism"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 20 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 4 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0110004` (1 mention) - the report calls it "DOID"; DOID calls it **3-methylglutaconic aciduria type 3**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0009787` (6 mentions) - the report calls it "label "3-methylglutaconic aciduria type 3"; MONDO calls it **3-methylglutaconic aciduria type 3**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`, `RGD`.