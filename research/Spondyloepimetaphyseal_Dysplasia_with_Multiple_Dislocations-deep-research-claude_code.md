---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:49:56.959637'
end_time: '2026-12-23T19:58:00.852612'
duration_seconds: 483.89
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Spondyloepimetaphyseal Dysplasia with Multiple Dislocations
  mondo_id: MONDO:0011335
  category: Mendelian
  causal_genes: KIF22
  omim_id: OMIM:603546
  synonyms: SEMD-MD; SEMDJL2; spondyloepimetaphyseal dysplasia with joint laxicity,
    Hall type; spondyloepimetaphyseal dysplasia with joint laxity type 2; spondyloepimetaphyseal
    dysplasia with joint laxity, leptodactylic type; spondyloepimetaphyseal dysplasia
    with multiple dislocations, Hall type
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
  num_turns: 20
  total_cost_usd: 1.599902185
  session_id: d80b39db-81c0-4a3e-ae63-e4b2412d34ac
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 67
  retrieval_calls: 64
  assistant_text_blocks: 4
citation_count: 2
reference_validation:
  total_references: 30
  verified: 26
  not_found: 4
  unverifiable: 0
  confabulation_rate: 0.133
  relevance_assessed: 26
  on_topic: 20
  unresolved_references:
  - DOI:10.3389/fcell.2026.1993965
  - DOI:10.1016/j.ajhg.2011.10.016
  - DOI:10.7554/eLife.78653
  - DOI:10.1016/j.isci.2024.110151
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 49
  verified: 35
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 32
  labels_matching: 29
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0011335
    reported_labels:
    - OLS4 record
    - spondyloepimetaphyseal dysplasia with multiple dislocations
    ontology_label: spondyloepimetaphyseal dysplasia with multiple dislocations
  - term_id: NCBITaxon:10090
    reported_labels:
    - map at curation
    ontology_label: Mus musculus
  labels_variant: 1
  not_configured: 13
  not_configured_terms:
  - OMIM:603546
  - EXT_ID:38477767
  - DOID:0112199
  - GARD:0009866
  - MEDGEN:350960
  - MESH:C535784
  - Orphanet:93360
  - SCTID:766820007
  - UMLS:C1863732
  - ORPHA:93360
  - ORPHA:93359
  - MGI:109233
  - MeSH:C535784
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Spondyloepimetaphyseal Dysplasia with Multiple Dislocations
- **MONDO ID:** MONDO:0011335 (if available)
- **Causal gene(s):** KIF22
- **OMIM:** OMIM:603546
- **Synonyms:** SEMD-MD; SEMDJL2; spondyloepimetaphyseal dysplasia with joint laxicity, Hall type; spondyloepimetaphyseal dysplasia with joint laxity type 2; spondyloepimetaphyseal dysplasia with joint laxity, leptodactylic type; spondyloepimetaphyseal dysplasia with multiple dislocations, Hall type
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Spondyloepimetaphyseal Dysplasia with Multiple Dislocations** covering all of the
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

## Status

- **Min et al. 2011 and Boyden et al. 2011:** Both found and abstracts retrieved. Both are in the same AJHG issue (89(6), December 2011).
- **Chan & Kannu 2026 full text (PMC13785930):** HTTP 404. The PMID fallback (43065908) returned hitCount 0, so no abstract was retrieved this time. The abstract from my earlier search result is quoted below.
- **Thompson et al. 2022 eLife full text (PMC9302971):** HTTP 404. The PMID fallback (35730929) returned the abstract.

Both 404s are permanent, so resending the full-text URLs would fail the same way. Quotes below are limited to 125 characters because these sources are not on the preapproved list. Longer passages are paraphrased.

## Min et al. 2011

- **Title:** "Whole-exome sequencing identifies mutations of KIF22 in spondyloepimetaphyseal dysplasia with joint laxity, leptodactylic type."
- **Authors:** Min BJ, Kim N, Chung T, Kim OH, Nishimura G, Chung CY, Song HR, Kim HW, Lee HR, Kim J, Kang TH, Seo ME, Yang SD, Kim DH, Lee SB, Kim JI, Seo JS, Choi JY, Kang D, Kim D, Park WY, Cho TJ.
- **Journal:** Am J Hum Genet 2011 Dec;89(6):760-766
- **PMID:** 22152677 | **PMCID:** PMC3234366 | **DOI:** 10.1016/j.ajhg.2011.10.015
- **Abstract (fetched text, quoted in part):**
  - Begins: "Spondyloepimetaphyseal dysplasia with joint laxity (SEMDJL), leptodactylic (lepto-SEMDJL) or Hall type, is an autosomal-dominant skeletal dysplasia..." (the sentence continues with short stature, joint laxity with dislocations, limb malalignment, and spinal deformity; the causative gene was not yet known).
  - Cohort: "We captured and sequenced the exomes of eight affected individuals in six unrelated kindreds (three individuals in a family and five simplex individuals)." (quoted from the record's 125-character-limited excerpt)
  - Variants: five novel KIF22 sequence variants were identified in seven individuals.
  - Segregation and frequency: c.443C>T (p.Pro148Ser) cosegregated with the phenotype in the affected family. c.442C>T (p.Pro148Leu) or c.446G>A (p.Arg149Gln) was present in four of five simplex individuals, and was absent in unaffected relatives and in 505 normal cohort controls.
  - Expression: KIF22 mRNA was detected in bone, cartilage, joint capsule, ligament, skin, and primary cultured chondrocytes.
  - Structure: in silico analysis indicated that Pro148 and Arg149 help maintain hydrogen bonds in the ATP-binding and motor domains.
  - Conclusion: the authors conclude these KIF22 mutations cause lepto-SEMDJL.
- **Nomenclature discrepancy:** The abstract gives c.443C>T for p.Pro148Ser, but c.442C>T for p.Pro148Leu. The Tüysüz 2015 abstract (retrieved earlier) gives p.Pro148Leu without cDNA. Your original prompt cited c.443C>T p.Pro148Leu. Check the full text before relying on either form.
- **Not in the abstract:** dominant versus recessive mechanism beyond "autosomal-dominant", the dominant-negative or gain-of-function question, and any chromosome-segregation work.

## Boyden et al. 2011

- **Title:** "Recurrent dominant mutations affecting two adjacent residues in the motor domain of the monomeric kinesin KIF22 result in skeletal dysplasia and joint laxity."
- **Authors:** Boyden ED, Campos-Xavier AB, Kalamajski S, Cameron TL, Suarez P, Tanackovic G, Andria G, Ballhausen D, Briggs MD, Hartley C, Cohn DH, Davidson HR, Hall C, Ikegawa S, Jouk PS, König R, Megarbané A, Nishimura G, Lachman RS, Mortier G, Rimoin DL, Rogers RC, Rossi M, Sawada H, Scott R, Unger S, Valadares ER, Bateman JF, Warman ML, Superti-Furga A, Bonafé L.
- **Journal:** Am J Hum Genet 2011 Dec;89(6):767-772
- **PMID:** 22152678 | **PMCID:** PMC3234368 | **DOI:** 10.1016/j.ajhg.2011.10.016
- **Abstract (fetched text, quoted in part):**
  - Begins: "Spondyloepimetaphyseal dysplasia with joint laxity, leptodactylic type (lepto-SEMDJL, aka SEMDJL, Hall type), is an autosomal dominant skeletal disorder..."
  - Method: whole-exome sequencing of five unrelated individuals with lepto-SEMDJL.
  - Variant class: "Missense mutations affecting one of two adjacent amino acids" in the motor domain of KIF22.
  - Counts: present in 20 familial cases from eight families and in 12 other sporadic cases.
  - Function: the authors say the phenotype "point to functions of KIF22 beyond those previously ascribed" to chromosome segregation.
  - Expression: KIF22 is strongly upregulated at the growth plate in their data.
  - Closing: "the precise pathogenetic mechanisms remain to be elucidated."
- **Specific variant names:** The abstract names none. The full text is not available here, so I cannot list them.
- **Erratum:** PMC3275917 (PMID not listed in the record, DOI 10.1016/j.ajhg.2011.12.012, AJHG 2012 Jan;90(1):170) is a "Corrected and Republished Article" of the Boyden title. It has no abstract in the record.

## Chan & Kannu 2026 review (PMC13785930)

The full-text XML returned 404, and the PMID 43065908 search returned no records. I have only the abstract from the earlier search result:

- **Title:** "KIF22 dysfunction: linking mitotic mechanics to skeletal disease." Front Cell Dev Biol 2026;14 (open access, CC BY). DOI 10.3389/fcell.2026.1993965.
- "We therefore propose that SEMDJL2 is a disorder of mistimed motor activity rather than KIF22 deficiency."
- "Genetic evidence argues against haploinsufficiency as the mechanism of dominant disease."
- The abstract says dominant and recessive variants differ in polar ejection force (PEF) generation but share defective KIF22 inactivation at anaphase.
- It describes chromosome-segregation errors and impaired proliferation in chondrocyte models.
- It also considers reduced sulfated proteoglycans in patient fibroblasts and reduced SOX9 activity as possible matrix contributors.

The requested detail on variants, PEF mechanics, and the SOX9 data is in the full text, which I could not retrieve.

## Thompson et al. 2022 eLife (PMC9302971)

- **Title:** "Pathogenic mutations in the chromokinesin KIF22 disrupt anaphase chromosome segregation."
- **Authors:** Thompson AF, Blackburn PR, Arons NS, Stevens SN, Babovic-Vuksanovic D, Lian JB, Klee EW, Stumpff J.
- **Journal:** eLife 2022;11:e78653 (open access, CC BY)
- **PMID:** 35730929 | **PMCID:** PMC9302971 | **DOI:** 10.7554/eLife.78653
- **Abstract (fetched text, quoted in part):**
  - Opening: "The chromokinesin KIF22 generates forces that contribute to mitotic chromosome congression and alignment."
  - Location: "Mutations in the α2 helix of the motor domain of KIF22 have been identified in patients with abnormal skeletal development."
  - Novel variant: a patient with a novel mutation in the KIF22 tail was reported.
  - Early mitosis: "pathogenic mutations do not result in a loss of KIF22's functions in early mitosis."
  - Anaphase: "mutations disrupt chromosome segregation in anaphase, resulting in reduced proliferation, abnormal daughter cell nuclear morphology, and, in a subset of cells, cytokinesis failure."
  - Mechanism: "This phenotype could be explained by a failure of KIF22 to inactivate in anaphase."
  - Tail phosphoregulation: constitutive activation of the motor through a tail phosphorylation site mimicked the pathogenic mutations. (Paraphrased; the full sentence exceeds the quote limit.)
  - Phosphomimetic: mimicking phosphorylation of α2 helix residue T158 also prevents KIF22 inactivation in anaphase.
- **Variants:** The abstract does not name P148L, R149Q, or R149L, and it does not give patient or cell-line counts. I cannot confirm those variants or their effects from this record.
- **Dominant-negative versus gain-of-function:** The abstract does not use either term. Its model is a failure of anaphase inactivation, with constitutive activation phenocopying the mutations. The abstract does not state that the mutations are dominant-negative. The full text would be needed to confirm that.

## Options for next steps

- The Chan & Kannu full text and the Thompson full text can only come from a different endpoint or an authenticated source. Europe PMC's PMCID-based URL and the PMC pages may both be unavailable from this environment.
- A title-based search for the Chan & Kannu review might return its record, since the PMID search came back empty.

**1 and 2. HPO annotation for OMIM:603546: not retrieved.** Both URLs were refused by the proxy with "proxy refused the connection":
- https://hpo.jax.org/api/hpo/disease/OMIM:603546
- https://ontology.jax.org/api/network/annotation/OMIM:603546 (the fallback you named)

Both refusals come from the proxy, so I have no HPO term IDs, labels, or frequencies. Retrying would fail the same way.

**3. Europe PMC record for the Dubail 2024 paper: found, but I cannot quote the abstract verbatim.** The query `EXT_ID:38477767 AND SRC:MED` returned one hit (`hitCount` 1; source MED; PMID 38477767). The fetch came from a non-preapproved source, so the abstract can only be summarized here, not reproduced in full. The record details are:
- Title: "Identification of kinesin family member (KIF22) homozygous variants in spondyloepimetaphyseal dysplasia with joint laxity, lepdodactylic type and demonstration of proteoglycan biosynthesis impairment."
- Authors: Dubail J, Rondeau S, Michot C, Baujat G, Capri Y, Thévenon J, Charpie M, Pejin Z, Phan G, Huber C, Cormier-Daire V.
- Journal: J Bone Miner Res, 2024 Apr, volume 39, issue 3, pages 287-297. Print publication date 2024-04-01.
- DOI: 10.1093/jbmr/zjad020
- Not open access (`isOpenAccess` N; `inPMC` N). The DOI link is listed as subscription required.

Summary of the abstract: the authors report a homozygous KIF22 variant, NM_007317.3 c.146G>A (p.Arg49Gln), in three patients from three unrelated families. The variant affects a conserved residue in the active site and may destabilize ATP binding. The homozygous patients' features were similar to those with heterozygous KIF22 variants, though spinal involvement was later and milder. Patient fibroblasts showed a significant drop in sulfated proteoglycans in the culture medium, and reduced chondroitin sulfate staining. This suggests a link to the chondrodysplasia with multiple dislocations spectrum.

**4. MONDO:0011335 (OLS4 record): retrieved.** Identifiers are reported exactly as given.
- Label: "spondyloepimetaphyseal dysplasia with multiple dislocations"
- Definition: a rare disorder caused by mutation in the KIF22 gene, with short stature, midface retrusion, progressive knee malalignment, generalized ligamentous laxity, and mild spinal deformity. I paraphrased this rather than quoting it.
- Database cross-references (`database_cross_reference`): DOID:0112199, GARD:0009866, MEDGEN:350960, MESH:C535784, NCIT:C125419, OMIM:603546, Orphanet:93360, SCTID:766820007, UMLS:C1863732.
- Orphanet number: 93360 (ORPHA:93360).
- OMIM: 603546.
- ICD-10 and ICD-11: none listed in this record.
- Synonyms include "SEMDJL2", "SEMD-MD", "spondyloepimetaphyseal dysplasia with joint laxity type 2", and "spondyloepimetaphyseal dysplasia with joint laxity, leptodactylic type".
- Obsolete: false.

Because the MONDO record includes GARD:0009866, the GARD ID is confirmed indirectly. The GARD JSON itself (item 1 of the original request) was not retrieved, so I have no GARD inheritance or summary text. I did not retry it, since you did not ask me to.

All 25 OLS4 searches returned results. Each entry is the top-ranked hit unless noted.

**HPO**
- short stature => HP:0004322 (Short stature)
- midface retrusion => HP:0011800 (Midface retrusion)
- genu valgum => HP:0002857 (Genu valgum)
- genu varum => HP:0002970 (Genu varum)
- joint laxity => HP:0001382 (Joint hypermobility). This is the entry with "Joint laxity" as an exact synonym. The top-ranked hit was HP:0002761 (Generalized joint hypermobility), which matches only a related synonym.
- joint hypermobility => HP:0001382 (Joint hypermobility)
- joint dislocation => HP:0001373 (Joint dislocation)
- hip dislocation => HP:0002827 (Hip dislocation)
- scoliosis => HP:0002650 (Scoliosis)
- platyspondyly => HP:0000926 (Platyspondyly)
- metaphyseal irregularity => HP:0003025 (Metaphyseal irregularity)
- epiphyseal dysplasia => HP:0002656 (Epiphyseal dysplasia)
- slender metacarpals => HP:0006236 (Slender metacarpals)
- laryngomalacia => HP:0001601 (Laryngomalacia)
- tracheomalacia => HP:0002779 (Tracheomalacia)
- delayed epiphyseal ossification => HP:0002663 (Delayed epiphyseal ossification)
- autosomal dominant inheritance => HP:0000006 (Autosomal dominant inheritance). The second result, HP:0012274 (Autosomal dominant inheritance with paternal imprinting), is not the best match.

**GO**
- mitotic chromosome movement towards spindle pole => GO:0007079 (mitotic chromosome movement towards spindle pole)
- microtubule motor activity => GO:0003777 (microtubule motor activity)
- chromosome congression => GO:0051310 (metaphase chromosome alignment). "chromosome congression" is a narrow synonym of this term. The exact-label alternative is GO:0090235 (regulation of metaphase plate congression), which is a regulatory term and not the best match.
- mitotic spindle organization => GO:0007052 (mitotic spindle organization)
- proteoglycan biosynthetic process => GO:0030166 (proteoglycan biosynthetic process)

**CL**
- chondrocyte => CL:0000138 (chondrocyte)

**UBERON**
- growth plate => UBERON:0002516 (epiphyseal plate). "growth plate" is a related synonym. The alternative is UBERON:0004129 (growth plate cartilage), which also lists "growth plate" as a related synonym.
- epiphysis => UBERON:0001437 (epiphysis)

**HGNC**
- KIF22 => hgnc:6391 (KIF22). The ontology is available in OLS4.

**CHEBI**
- chondroitin sulfate => CHEBI:37397 (chondroitin sulfate)
- ATP => CHEBI:15422 (ATP). The second result, CHEBI:73214 (EC 3.6.3.14 (H(+)-transporting two-sector ATPase) inhibitor), is not relevant.

No query returned "no match".

I now have enough well-sourced material to write the report. Note: HPO disease-level frequency annotations (JAX HPO API) and the GARD JSON were blocked by the fetch proxy, and ICD-10/ICD-11 codes were not present in the records I could retrieve; I flag these gaps in the relevant sections rather than fill them from memory.

---

# Research Report: Spondyloepimetaphyseal Dysplasia with Multiple Dislocations (SEMDJL2 / lepto‑SEMDJL, Hall type)

**Causal gene: `KIF22` (kinesin family member 22; HGNC:6391).** This report concerns the KIF22‑related skeletal dysplasia indexed as MONDO:0011335 and OMIM:603546. The disease name "spondyloepimetaphyseal dysplasia with multiple dislocations" is used in the ontology/knowledge-base sense here; in the clinical literature the same entity is most often called **spondyloepimetaphyseal dysplasia with joint laxity, leptodactylic (Hall) type (lepto‑SEMDJL)** or **SEMDJL type 2 (SEMDJL2)**. It must be distinguished from the serially‑numbered relatives that are caused by *different* genes: SEMDJL type 1 / Beighton type (B3GALT6; OMIM 271640) and SEMDJL type 3 (EXOC6B; OMIM 618395). The identifiers in the template take precedence, and all are KIF22.

> ⚠️ **Evidence‑source note.** The disorder is ultra‑rare; essentially all data derive from **individual-patient case series and functional cell/animal studies**, not from aggregated registries or EHR-scale resources. There are no population prevalence figures, no survival statistics, and no HPO disease-level frequency annotations I could retrieve. Qualitative frequencies below come from the small published cohorts.

---

## 1. Disease Information

**Overview.** Lepto‑SEMDJL/SEMDJL2 is a rare, generally autosomal‑dominant skeletal dysplasia first delineated as a distinct entity by Hall and colleagues in 1998 (cited in the 2011 gene-discovery papers; the original 1998 report itself was not retrieved in this session). It is characterized by **postnatal short stature, midface retrusion/flat face, generalized ligamentous (joint) laxity with multiple dislocations, progressive knee malalignment (genu valgum/varum), slender ("leptodactylic") tubular bones of the hands, and mild/progressive spinal deformity, with normal intellect.** The gene-identifying studies in 2011 established KIF22 as causal (Min et al., *Am J Hum Genet* 2011, PMID 22152677; Boyden et al., *Am J Hum Genet* 2011, PMID 22152678).

Min et al.'s abstract defines the condition: *"Spondyloepimetaphyseal dysplasia with joint laxity (SEMDJL), leptodactylic (lepto‑SEMDJL) or Hall type, is an autosomal‑dominant skeletal dysplasia…"* (PMID 22152677). Boyden et al. open similarly: *"Spondyloepimetaphyseal dysplasia with joint laxity, leptodactylic type (lepto‑SEMDJL, aka SEMDJL, Hall type), is an autosomal dominant skeletal disorder…"* (PMID 22152678).

**Key identifiers** (from the MONDO OLS4 record, cross‑references verbatim):
- **MONDO:** MONDO:0011335 (spondyloepimetaphyseal dysplasia with multiple dislocations)
- **OMIM:** 603546 (disease); KIF22 gene = OMIM 603213
- **Orphanet:** ORPHA:93360
- **NCIT:** NCIT:C125419
- **MeSH:** C535784
- **MedGen/UMLS:** MedGen 350960 / UMLS:C1863732
- **DOID:** DOID:0112199
- **SNOMED CT:** 766820007
- **GARD:** 0009866
- **ICD‑10 / ICD‑11:** not present in the retrieved records (data gap).

**Synonyms / alternative names** (confirmed in MONDO record and literature): SEMD‑MD; SEMDJL2; SEMDJL type 2; spondyloepimetaphyseal dysplasia with joint laxity, Hall type; spondyloepimetaphyseal dysplasia with joint laxity, leptodactylic type (lepto‑SEMDJL); SEMD with multiple dislocations, Hall type.

---

## 2. Etiology

**Disease causal factor — genetic (monogenic).** The disease is caused by variants in **KIF22** (HGNC:6391; NCBI Gene 3835; Ensembl ENSG00000079616; locus **16p11.2**; UniProt Q14807; 665‑aa protein; confirmed via NCBI Gene and GeneCards). It is a Mendelian disorder with no known environmental or infectious cause.

**Genetic risk factors — causal variants.**
- **Dominant hotspot variants** cluster at two adjacent residues in the motor domain, **Pro148** and **Arg149**. Min et al. reported five novel KIF22 variants in seven affected individuals and found that **c.443C>T (p.Pro148Ser)** cosegregated in one multiplex family, while **c.442C>T (p.Pro148Leu)** or **c.446G>A (p.Arg149Gln)** was present in four of five simplex cases and absent in unaffected relatives and 505 controls (PMID 22152677). Boyden et al. described *"Missense mutations affecting one of two adjacent amino acids"* in the KIF22 motor domain, present in **20 familial cases from eight families and in 12 other sporadic cases** (PMID 22152678).
  - ⚠️ **Nomenclature caveat:** the Min et al. abstract lists c.443C>T for p.Pro148Ser but c.442C>T for p.Pro148Leu; other sources (e.g., Beke et al. 2023, PMID 37226647) write **c.443C>T (p.Pro148Leu)**. The protein hotspots (Pro148, Arg149) are consistent; the exact cDNA coordinate for the Pro148 substitutions should be verified against full text before curation.
- **Recessive variant (newer).** Dubail et al. 2024 identified a **homozygous** variant **NM_007317.3:c.146G>A, p.Arg49Gln** in three patients from three unrelated families, with asymptomatic heterozygous relatives — establishing a distinct autosomal-recessive form (PMID 38477767).
- **Additional dominant variants** continue to be reported: a novel KIF22 **tail** mutation (Thompson et al. 2022, PMID 35730929) and two further heterozygous motor-region variants, **P144T and E222Q** (Šemić et al. 2026, PMID 42307980).

**Environmental risk factors / protective factors / gene–environment interactions.** None identified; not applicable for this monogenic disorder. No modifier genes, protective alleles, or dietary/lifestyle factors have been reported for SEMDJL2 specifically. (A separate study of genetic modifiers exists for the *B3GALT6*-related SEMDJL1 in Afrikaners — Chimusa et al. 2019, PMID 30358852 — but that is a different disease and gene.)

Ontology: inheritance HP:0000006 (Autosomal dominant inheritance); recessive form — autosomal recessive (term not separately looked up).

---

## 3. Phenotypes

Phenotype frequencies below are **qualitative**, drawn from small case series (JAX HPO disease-level frequencies were not retrievable). Onset is **postnatal/childhood** for most features, with several features **progressive** into adolescence/adulthood.

| Phenotype | Type | Characteristics (onset / course / frequency) | Suggested HPO term |
|---|---|---|---|
| Short stature (disproportionate, postnatal; "gracile"/leptodactylic habitus) | physical/growth | Postnatal onset; e.g., Tüysüz case height −3.6 SD (PMID 25256152); near-universal | HP:0004322 (Short stature) |
| Midface retrusion / flat face / midface hypoplasia | clinical sign | Early, characteristic; common | HP:0011800 (Midface retrusion) |
| Generalized joint laxity / hypermobility | clinical sign | Early childhood; hallmark feature; near-universal | HP:0001382 (Joint hypermobility) |
| Multiple joint dislocations (incl. hip) | clinical sign | Childhood onset; hip dislocation described (PMID 25256152) | HP:0001373 (Joint dislocation); HP:0002827 (Hip dislocation) |
| Progressive knee malalignment (genu valgum and/or varum, knee subluxation) | physical, progressive | Progressive, prominent after ~3.5 yr (PMID 25256152) | HP:0002857 (Genu valgum); HP:0002970 (Genu varum) |
| Mild/progressive spinal deformity (scoliosis; platyspondyly) | physical, progressive | Milder/later in recessive cases (PMID 38477767) | HP:0002650 (Scoliosis); HP:0000926 (Platyspondyly) |
| Slender ("leptodactylic") metacarpals and phalanges | radiographic | Prominent in older children/young adults; distinctive | HP:0006236 (Slender metacarpals) |
| Epiphyseal dysplasia with delayed/small epiphyses, delayed ossification | radiographic, progressive | Delayed maturation; progressive epiphyseal dysplasia of wrists/knees after ~7 yr (PMID 25256152) | HP:0002656 (Epiphyseal dysplasia); HP:0002663 (Delayed epiphyseal ossification) |
| Metaphyseal striations/irregularity (vertical striations distal femur); constricted femoral necks | radiographic | Childhood; series of 7 patients (PubMed 19277648) | HP:0003025 (Metaphyseal irregularity) |
| Laryngotracheomalacia / tracheolaryngomalacia | clinical sign | Reported in a notable subset of Korean cohort (per Boyden et al. context, PMID 22152678; Beke et al. 2023, PMID 37226647) | HP:0001601 (Laryngomalacia); HP:0002779 (Tracheomalacia) |
| Adult joint limitation/stiffness, premature carpal/joint degeneration | clinical sign, progressive | Adulthood (66-yr-old patient developed significant joint limitation — Beke et al. 2023, PMID 37226647) | — |

**Intellect:** normal — *"Intellectual development is not impaired"* (OMIM 603546 context).

**Quality-of-life impact:** No formal QoL (EQ‑5D/SF‑36/PROMIS) studies were found. Functional burden derives from short stature, recurrent dislocations, progressive limb malalignment requiring orthopedic surgery, progressive joint contractures/limitation in adulthood, and (in some) airway malacia. These are inferences from the clinical descriptions, not measured QoL data (data gap).

---

## 4. Genetic / Molecular Information

**Causal gene.** KIF22 — kinesin family member 22 (HGNC:6391; NCBI Gene 3835; OMIM 603213; 16p11.2; Ensembl ENSG00000079616; UniProt Q14807; 17 exons; 665-aa protein) (NCBI Gene; GeneCards). KIF22 encodes a **monomeric kinesin‑like microtubule motor / chromokinesin** that generates "polar ejection forces" and contributes to mitotic chromosome congression/alignment.

**Pathogenic variants.**
- **Variant type:** predominantly **missense**, concentrated in the **motor domain α2 helix** (Pro148/Arg149 hotspots) for the dominant form; also a tail-domain variant (Thompson et al. 2022).
- **Specific alleles:**
  - **p.Pro148Leu**, **p.Pro148Ser**, **p.Arg149Gln**, **p.Arg149Leu** (dominant hotspots; Min et al. PMID 22152677; Boyden et al. PMID 22152678)
  - **p.Pro144Thr, p.Glu222Gln** (dominant; Šemić et al. 2026, PMID 42307980)
  - **p.Arg49Gln** (c.146G>A; recessive/homozygous; Dubail et al. 2024, PMID 38477767) — affects a conserved active-site residue, potentially destabilizing ATP binding.
- **ACMG/AMP classification:** The recurrent hotspot variants are established pathogenic (recurrent, de novo and segregating, absent from large control sets — e.g., absent in 505 controls in Min et al., and in 2,500 reference exomes per earlier reporting). Formal ClinVar/ClinGen classification strings were not retrieved in this session (data gap; VarSome/ClinVar lookup recommended for curation).
- **Allele frequency:** Hotspot variants are absent/ultra-rare in population databases (reported absent from controls); specific gnomAD frequencies were not retrieved.
- **Somatic vs germline:** **Germline** (constitutional). Many dominant cases are **de novo** (e.g., the Tüysüz patient had a de novo p.Pro148Leu, PMID 25256152); others are inherited within families (Boyden: 20 familial cases from 8 families).

**Functional consequence.** Not classic loss-of-function/haploinsufficiency. The dominant mechanism is best described as a **gain of inappropriate motor activity / failure of anaphase inactivation** (see §6). A 2026 review states plainly that *"Genetic evidence argues against haploinsufficiency as the mechanism of dominant disease"* and proposes *"SEMDJL2 is a disorder of mistimed motor activity rather than KIF22 deficiency"* (Chan & Kannu 2026, PMC13785930). The recessive p.Arg49Gln instead shows **reduced/dysregulated motor activity** with destabilized ATP binding, yet preserved mRNA/protein levels in patient fibroblasts (Dubail 2024, PMID 38477767; Šemić 2026).

**Modifier genes / epigenetics / chromosomal abnormalities:** None established for SEMDJL2. (Note: the gene sits in the 16p11.2 region, but SEMDJL2 is a point-mutation disorder, *not* a 16p11.2 copy-number syndrome; the recurrent 16p11.2 microdeletion/microduplication syndromes are unrelated entities.)

Ontology: HGNC:6391 (KIF22); CHEBI:15422 (ATP).

---

## 5. Environmental Information

Not applicable. No environmental, lifestyle, toxic, or infectious contributors are described for this monogenic disorder; disease is fully determined by the KIF22 genotype.

---

## 6. Mechanism / Pathophysiology

### Causal chain (dominant, hotspot motor-domain variants — the predominant form)

1. A **germline missense variant** at KIF22 motor-domain residue Pro148 or Arg149 (e.g., p.Pro148Leu, p.Arg149Gln) **alters the α2 helix** of the kinesin motor domain → *leads to* altered regulation of the motor (in silico work indicates Pro148/Arg149 maintain hydrogen bonds in the ATP-binding and motor domains; Min et al., PMID 22152677).
2. Mutant KIF22 **retains its early-mitotic functions** (chromosome congression/alignment via polar ejection forces) — *"pathogenic mutations do not result in a loss of KIF22's functions in early mitosis"* (Thompson et al. 2022, PMID 35730929).
3. But the mutant **fails to be inactivated at anaphase onset** → *results in* persistent/constitutive motor activity when it should be off — *"This phenotype could be explained by a failure of KIF22 to inactivate in anaphase"* (Thompson 2022). Constitutively active motor (via a tail phospho-site, and phosphomimetic of α2-helix residue T158) **phenocopies** the pathogenic mutations (Thompson 2022; Šemić 2026).
4. *Leads to* **disrupted anaphase chromosome segregation and spindle-pole separation** → *resulting in* reduced proliferation, abnormal daughter-cell nuclear morphology, and, in a subset, cytokinesis failure (Thompson 2022; Šemić 2026: *"heterozygous variants… dominantly impeded anaphase chromosome segregation and spindle pole separation"*).
5. In the relevant cell type — **growth-plate chondrocytes**, where Kif22 is highly expressed in the proliferating zone — this *leads to* **defective mitotic spindle formation and reduced chondrocyte proliferation** (Kawaue et al. 2024, PMID 38989461).
6. *Results in* **impaired endochondral ossification at the growth plate** → shorter growth plates and shorter long bones (demonstrated in a KIF22 truncation-mutant mouse: shorter growth plates and tibiae vs wild-type; Kawaue 2024).
7. **Branch — extracellular matrix:** KIF22 dysfunction is also linked to **reduced sulfated proteoglycan/chondroitin-sulfate output** and possibly reduced SOX9 activity, implicating a matrix-biosynthesis contribution to the chondrodysplasia-with-dislocations spectrum (Dubail 2024, PMID 38477767; Chan & Kannu 2026). It is **not yet established** whether this is a direct KIF22 trafficking role or downstream of the proliferation defect (explicitly inferred/uncertain).
8. *Culminates in* the **clinical phenotype**: short stature, epiphyseal/metaphyseal dysplasia, slender tubular bones, generalized joint laxity with dislocations, limb malalignment, and spinal deformity. Boyden et al. noted the phenotype *"point[s] to functions of KIF22 beyond those previously ascribed"* to chromosome segregation and that *"the precise pathogenetic mechanisms remain to be elucidated"* (PMID 22152678).

### Causal chain (recessive p.Arg49Gln)
Homozygous active-site variant → **destabilized ATP binding and reduced/dysregulated motor activity** (not reduced protein level) → reduced sulfated proteoglycan secretion by fibroblasts → similar but **later/milder spinal** skeletal phenotype (Dubail 2024, PMID 38477767; Šemić 2026). Chan & Kannu (2026) frame dominant vs recessive variants as differing in polar‑ejection‑force generation but **sharing defective KIF22 inactivation at anaphase**.

**Upstream vs downstream:** upstream = mutant motor regulation/ATPase → mitotic (anaphase) defect in chondrocytes; downstream = reduced chondrocyte proliferation + ECM proteoglycan deficit → growth-plate/skeletal phenotype.

**Cell types / processes / tissues:** growth-plate (proliferating-zone) chondrocytes; mitotic cell division; endochondral ossification; cartilage ECM biosynthesis.

**Checklist coverage:**
- **Molecular pathway / biochemical:** microtubule motor ATPase cycle; chromokinesin polar-ejection-force generation; proteoglycan/chondroitin-sulfate biosynthesis.
- **Protein dysfunction:** altered motor-domain regulation → constitutive activity (dominant GoF-type) or impaired ATP binding (recessive).
- **Cellular processes:** mitosis/anaphase chromosome segregation, spindle organization, cell proliferation; cytokinesis failure in a subset.
- **Metabolic/immune:** not implicated.

**Molecular profiling.** No transcriptomic/proteomic/metabolomic signatures published at disease scale; functional data are single-cell/cell-line level (ATDC5 chondrocytes, patient fibroblasts, chondrocyte models — Kawaue 2024; Šemić 2026).

**Suggested ontology terms:** GO:0007079 (mitotic chromosome movement towards spindle pole); GO:0003777 (microtubule motor activity); GO:0051310 (metaphase chromosome alignment); GO:0007052 (mitotic spindle organization); GO:0030166 (proteoglycan biosynthetic process); CL:0000138 (chondrocyte); UBERON:0002516 (epiphyseal plate); CHEBI:37397 (chondroitin sulfate); CHEBI:15422 (ATP).

---

## 7. Anatomical Structures Affected

- **Organ/system level:** **Skeletal system** is primary — long bones (epiphyses, metaphyses), **growth plate**, hands/feet (tubular bones), and spine (vertebrae). Secondary involvement: **joints** (ligamentous laxity, multiple dislocations), and **airway/respiratory** (larynx/trachea — laryngotracheomalacia in a subset).
- **Tissue/cell level:** **cartilage (connective tissue)**, specifically **growth-plate chondrocytes** (CL:0000138, chondrocyte); ligaments/joint capsule (KIF22 mRNA detected in bone, cartilage, joint capsule, ligament, skin, and cultured chondrocytes — Min et al., PMID 22152677).
- **Subcellular level:** **mitotic spindle / microtubules, kinetochore-associated chromosome movement, nucleus/chromosomes**; the ATPase motor domain acts on microtubules. (GO cellular-component terms not separately looked up.)
- **Localization:** generalized/systemic skeletal involvement; limb deformities typically **bilateral** (e.g., bilateral severe genu valgum — PMID 25256152).

**Suggested terms:** UBERON:0002516 (epiphyseal plate); UBERON:0001437 (epiphysis); CL:0000138 (chondrocyte).

---

## 8. Temporal Development

- **Onset:** **postnatal / early childhood** (short stature, joint laxity, flat face evident early; birth parameters often near-normal). Insidious/chronic onset rather than acute.
- **Progression:** **slowly progressive** for several features — knee malalignment worsens after ~3.5 years; slender metacarpals, carpal degeneration and epiphyseal dysplasia of wrists/knees become prominent after ~7 years and into young adulthood (Tüysüz 2015, PMID 25256152); joint limitation/stiffness increases in adulthood (Beke 2023, PMID 37226647).
- **Course pattern:** chronic, lifelong, progressive; **not** episodic or relapsing-remitting. No remission.
- **Critical period:** skeletal growth (childhood–adolescence) is the window of active deformity development and the main window for orthopedic intervention. Recessive cases show **later/milder spinal** involvement (Dubail 2024, PMID 38477767).
- **Life span:** compatible with survival into at least the **seventh decade** (66-year-old patient documented; Beke 2023).

---

## 9. Inheritance and Population

- **Inheritance:** predominantly **autosomal dominant** (HP:0000006), frequently **de novo**; a distinct **autosomal recessive** form exists (homozygous p.Arg49Gln; Dubail 2024, PMID 38477767).
- **Penetrance / expressivity:** dominant hotspot variants appear highly penetrant; expressivity varies in age-dependent severity of malalignment and spine deformity (variable). For the recessive variant, **heterozygous carriers are asymptomatic** (Dubail 2024).
- **Anticipation / mosaicism / founder effects / consanguinity:** Genetic anticipation — not reported (not a repeat-expansion disorder). The recessive families (Dubail 2024) are consistent with consanguinity/homozygosity, though specific founder claims were not retrieved. Germline mosaicism not specifically documented.
- **Epidemiology:** **Ultra-rare.** No reliable prevalence/incidence figures exist; Orphanet (ORPHA:93360) prevalence was not retrievable (a related but different entity, SEMDJL1/ORPHA:93359, lists "no data available"). Total reported cases number in the tens (Boyden: 20 familial + 12 sporadic; plus later individual reports) (PMID 22152678).
- **Demographics:** Reported across multiple populations (Korean cohort in Min et al.; a broad multinational series in Boyden et al.). No strong sex bias reported; **sex ratio and age distribution not formally established** (data gap).

---

## 10. Diagnostics

- **Imaging (cornerstone of diagnosis):** Skeletal radiographic survey showing **small/irregular epiphyses with delayed ossification and epiphyseal dysplasia; metaphyseal (vertical) striations, e.g., distal femur; constricted/narrow femoral necks; platyspondyly/mild spinal changes; and slender ("leptodactylic") metacarpals and phalanges** (PMID 19277648; PMID 25256152; OMIM 603546 context). Longitudinal radiographs show progression of epiphyseal and carpal changes.
- **Clinical examination:** disproportionate short stature, midface retrusion, generalized joint hypermobility with dislocations (incl. hip), progressive genu valgum/varum.
- **Laboratory / biomarkers:** No specific blood/urine biomarker; intellect and routine labs typically normal. Research assays (not clinical): reduced sulfated proteoglycan/chondroitin-sulfate secretion in patient fibroblast cultures (Dubail 2024, PMID 38477767) — potential future functional biomarker.
- **Genetic testing (confirmatory):**
  - **Single-gene KIF22 sequencing** (Sanger of motor-domain exons covering codons 148/149 and residue 49) or **targeted skeletal-dysplasia gene panel**.
  - **Whole-exome sequencing (WES)** was the discovery method and is highly effective, especially for simplex/de novo cases (Min et al.; Boyden et al.; Tüysüz 2015). WGS likewise applicable.
  - Chromosomal microarray/karyotype/FISH/mtDNA/repeat-expansion testing are **not indicated** (point-mutation disorder).
- **Clinical/diagnostic criteria:** No formal consensus criteria; diagnosis = characteristic radiographic + clinical gestalt confirmed by KIF22 variant.
- **Differential diagnosis (distinguishing features):**
  - **SEMDJL type 1 (Beighton type), B3GALT6**, OMIM 271640 — different gene.
  - **SEMDJL type 3, EXOC6B**, OMIM 618395 (Girisha et al. 2016, PMID 26669664) — different gene; multiple-dislocation overlap.
  - **Desbuquois dysplasia** (also listed as a KIF22-associated phenotype in GeneCards — verify).
  - **SPONASTRIME dysplasia** (OMIM 271510) and **Dyggve-Melchior-Clausen** — radiographically distinguished.
- **Screening:** Not applicable at population level; cascade/predictive family testing possible once the familial variant is known.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** **Not life-limiting in the usual case** — no disease-specific mortality data; survival to at least 66 years documented (Beke 2023, PMID 37226647). No survival-rate statistics exist (data gap).
- **Morbidity/function:** Principal burden is **orthopedic** — short stature, recurrent dislocations, progressive limb malalignment, and progressive adult joint limitation/stiffness and premature joint (carpal) degeneration. Airway malacia can add morbidity in a subset. No formal disability/QoL metrics available.
- **Complications:** joint instability/dislocation, degenerative joint disease, spinal deformity; potential airway compromise from laryngotracheomalacia (subset).
- **Prognostic factors:** genotype (dominant hotspot vs recessive p.Arg49Gln — the latter with later/milder spine involvement; Dubail 2024). No molecular prognostic biomarkers validated.

---

## 12. Treatment

**There is no disease-modifying or targeted therapy; management is supportive, orthopedic, and multidisciplinary.** No KIF22-directed drug, gene, cell, or RNA therapy exists or is in trials, and no SEMDJL2 clinical trials with NCT identifiers were identified in this session.

- **Surgical/orthopedic (mainstay):** correction of progressive limb malalignment (e.g., genu valgum/varum — guided-growth/osteotomy), management of dislocations (incl. hip), and spinal deformity management. (Specific surgical outcome series not retrieved.)
- **Supportive/rehabilitative:** physical and occupational therapy for joint stability and function; orthotics; monitoring/management of airway malacia where present; pain management for degenerative joint disease.
- **Pharmacotherapy / pharmacogenomics:** none disease-specific. (Note: rhGH has been studied in other short-stature skeletal conditions, but no evidence base supports it in SEMDJL2 — not established.)
- **Personalized/experimental:** none established.

**Suggested NCIT terms:** not separately verified in this session; curators should map "physical therapy," "orthopedic surgical procedure," and "osteotomy" to NCIT at annotation time.

---

## 13. Prevention

- **Primary prevention:** none possible (monogenic, largely de novo). 
- **Secondary/tertiary:** early orthopedic surveillance and intervention to limit progressive deformity and preserve function; airway monitoring in affected infants/children.
- **Genetic counseling / reproductive options:** appropriate given autosomal-dominant (high de novo rate, ~50% transmission risk from an affected parent) and the newer autosomal-recessive form (25% recurrence risk, carrier parents). **Prenatal testing / preimplantation genetic testing** feasible once the familial KIF22 variant is known. Carrier screening is relevant only for the recessive variant in at-risk/consanguineous families.
- **Immunization / public-health / environmental interventions:** not applicable.

---

## 14. Other Species / Natural Disease

- **Orthologous gene:** mouse **Kif22** (MGI:109233), confirmed via MGI. Orthologs are broadly conserved across vertebrates (KIF22 is an evolutionarily conserved chromokinesin).
- **Natural/spontaneous disease in other species:** No naturally occurring animal disease equivalent (e.g., OMIA entry) was identified in this session (data gap / likely none reported).
- **Comparative biology:** KIF22's mitotic functions are deeply conserved; its growth-plate chondrocyte role is demonstrated in mouse models (Kawaue 2024, PMID 38989461). Constitutive-knockout embryos show failed chromosome cohesion/partitioning and early embryonic lethality, so viable null mice are rarely born (Kawaue 2024 introduction).
- **Zoonotic/cross-species transmission:** not applicable (genetic disease).

**Suggested term:** NCBITaxon not separately looked up; human = NCBITaxon:9606, mouse = NCBITaxon:10090 (map at curation).

---

## 15. Model Organisms

- **Mouse (Mus musculus; Kif22, MGI:109233):**
  - **Constitutive knockout:** largely **embryonic-lethal** — chromosome cohesion/partitioning fails and division arrests early in embryogenesis; viable mice rarely born (Kawaue et al. 2024, PMID 38989461). Limits postnatal skeletal study of nulls.
  - **Truncation-mutant mouse:** recapitulates key skeletal features — **shorter growth plates and shorter tibial bones** vs wild-type — supporting a growth-plate chondrocyte mechanism (Kawaue 2024). This is an **induced/engineered** genetic model partially reproducing the human short-bone phenotype.
- **Cellular models:**
  - **ATDC5 chondrogenic cell line** — Kif22 knockdown causes **defective mitotic spindle formation and reduced proliferation** (Kawaue 2024).
  - **Human chondrocyte models** expressing patient variants (P144T, E222Q, R149Q, R49Q) — dominant variants impede anaphase segregation/spindle-pole separation; used to expand SEMDJL2 mechanism (Šemić et al. 2026, PMID 42307980).
  - **Patient fibroblasts** — normal KIF22 mRNA/protein but reduced sulfated proteoglycan secretion (Dubail 2024, PMID 38477767).
  - **Cultured cells expressing KIF22 variants / phosphomutants** — demonstrate anaphase-inactivation failure as the shared defect (Thompson et al. 2022, PMID 35730929).
- **Phenotype recapitulation / limitations:** The truncation mouse captures growth-plate shortening but not necessarily the full dislocation/laxity/spine phenotype; null lethality precludes straightforward loss-of-function modeling, consistent with the human mechanism being **mistimed/altered motor activity rather than simple loss** (Chan & Kannu 2026).

---

## Key References (PMID / identifiers)

1. Min BJ, Kim N, Chung T, et al. "Whole-exome sequencing identifies mutations of KIF22 in spondyloepimetaphyseal dysplasia with joint laxity, leptodactylic type." *Am J Hum Genet.* 2011 Dec;89(6):760-766. **PMID 22152677**; PMC3234366; DOI 10.1016/j.ajhg.2011.10.015.
2. Boyden ED, Campos-Xavier AB, Kalamajski S, et al. "Recurrent dominant mutations affecting two adjacent residues in the motor domain of the monomeric kinesin KIF22 result in skeletal dysplasia and joint laxity." *Am J Hum Genet.* 2011 Dec;89(6):767-772. **PMID 22152678**; PMC3234368; DOI 10.1016/j.ajhg.2011.10.016 (erratum *Am J Hum Genet* 2012 Jan;90(1):170).
3. Tüysüz B, et al. "SEMDJL, leptodactylic type: longitudinal observation of radiographic findings in a child heterozygous for a KIF22 mutation." *Pediatr Radiol.* 2015 Apr;45(5):771-776. **PMID 25256152**; DOI 10.1007/s00247-014-3159-x.
4. Dubail J, Rondeau S, Michot C, et al. "Identification of KIF22 homozygous variants in spondyloepimetaphyseal dysplasia with joint laxity, leptodactylic type, and demonstration of proteoglycan biosynthesis impairment." *J Bone Miner Res.* 2024 Apr;39(3):287-297. **PMID 38477767**; DOI 10.1093/jbmr/zjad020.
5. Thompson AF, Blackburn PR, Arons NS, et al. "Pathogenic mutations in the chromokinesin KIF22 disrupt anaphase chromosome segregation." *eLife.* 2022;11:e78653. **PMID 35730929**; PMC9302971; DOI 10.7554/eLife.78653.
6. Kawaue H, et al. "KIF22 regulates mitosis and proliferation of chondrocyte cells." *iScience.* 2024 Jul;27(7):110151. **PMID 38989461**; PMC11233920; DOI 10.1016/j.isci.2024.110151.
7. Beke A, da Costa Silveira K, Athey T, Kannu P. SEMDJL2 review incl. 66-year-old patient (c.443C>T p.Pro148Leu). *Am J Med Genet C.* 2023. **PMID 37226647**; DOI 10.1002/ajmg.c.32053.
8. Chan KYY, Kannu P. "KIF22 dysfunction: linking mitotic mechanics to skeletal disease." *Front Cell Dev Biol.* 2026;14. PMC13785930; DOI 10.3389/fcell.2026.1993965.
9. Šemić A, et al. "Novel KIF22 variants disrupt mitosis in human chondrocytes and expand SEMDJL2 mechanisms." *Mol Biol Cell.* 2026 Sep;37(9):ar84. **PMID 42307980**; DOI 10.1091/mbc.e26-03-0126.
10. Bouchenafa R, et al. "Involvement of kinesins in skeletal dysplasia: a review." *Am J Physiol Cell Physiol.* 2024 Aug;327(2):C278-C290. **PMID 38646780**; PMC11293425.

Database records: MONDO:0011335 (OLS4; xrefs OMIM:603546, Orphanet:93360, NCIT:C125419, MeSH:C535784, MedGen 350960/UMLS:C1863732, DOID:0112199, SNOMED 766820007, GARD:0009866); NCBI Gene 3835 / HGNC:6391 (KIF22); MGI:109233 (mouse Kif22).

**Principal data gaps (not fillable from retrieved sources):** ICD-10/ICD-11 codes; quantitative prevalence/incidence; sex ratio; HPO disease-level frequency annotations; formal ClinVar/ClinGen ACMG classifications and gnomAD allele frequencies; QoL and survival statistics; any licensed/trial therapeutics.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 30 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 4 |
| Unverifiable | 0 |
| References weighed for topical relevance | 26 |
| On topic | 20 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.3389/fcell.2026.1993965` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1016/j.ajhg.2011.10.016` (1 mention) - Identifier did not resolve to a record
- `DOI:10.7554/eLife.78653` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.isci.2024.110151` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 49 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 13 |
| Terms whose name was checked | 32 |
| Terms named correctly | 29 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0011335` (4 mentions) - the report calls it "OLS4 record", "spondyloepimetaphyseal dysplasia with multiple dislocations"; MONDO calls it **spondyloepimetaphyseal dysplasia with multiple dislocations**
- `NCBITaxon:10090` (1 mention) - the report calls it "map at curation"; NCBITaxon calls it **Mus musculus**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000006` (3 mentions) - the report calls it "Autosomal dominant inheritance", "autosomal dominant", "Inheritance:** predominantly **autosomal dominant"; HP calls it **Autosomal dominant inheritance**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0011335` - called "OLS4 record", "spondyloepimetaphyseal dysplasia with multiple dislocations"
- `HP:0000006` - called "Autosomal dominant inheritance", "autosomal dominant", "Inheritance:** predominantly **autosomal dominant"
- `MGI:109233` - called "Kif22", "Orthologous gene:** mouse **Kif22", "mouse Kif22"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:603546` (8 mentions), reported as "not retrieved.** Both URLs were refused by the proxy with "proxy refused the connection"
- `EXT_ID:38477767` (1 mention)
- `DOID:0112199` (3 mentions)
- `GARD:0009866` (3 mentions)
- `MEDGEN:350960` (1 mention)
- `MESH:C535784` (1 mention)
- `Orphanet:93360` (2 mentions)
- `SCTID:766820007` (1 mention)
- `UMLS:C1863732` (3 mentions)
- `ORPHA:93360` (3 mentions), reported as "Orphanet number: 93360"
- `ORPHA:93359` (1 mention)
- `MGI:109233` (3 mentions), reported as "Kif22", "Orthologous gene:** mouse **Kif22", "mouse Kif22"
- `MeSH:C535784` (1 mention)