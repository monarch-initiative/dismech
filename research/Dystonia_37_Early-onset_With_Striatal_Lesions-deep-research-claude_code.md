---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-09T20:43:33.062026'
end_time: '2026-12-09T20:50:56.497250'
duration_seconds: 443.44
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Dystonia 37, Early-Onset, With Striatal Lesions
  mondo_id: MONDO:0957385
  category: Mendelian
  causal_genes: NUP54
  omim_id: OMIM:620427
  synonyms: DYT37; dystonia 37; NUP54-related dystonia with striatal lesions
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
  web_search_requests: 5
  num_turns: 17
  total_cost_usd: 0.9937521149999998
  session_id: 644b0814-a7c4-4e37-8b14-b8f9f3a11bce
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 125
  retrieval_calls: 123
  assistant_text_blocks: 3
citation_count: 25
reference_validation:
  total_references: 16
  verified: 11
  not_found: 1
  unverifiable: 4
  confabulation_rate: 0.083
  relevance_assessed: 11
  on_topic: 3
  unresolved_references:
  - DOI:10.1002/ana.26544
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 57
  verified: 47
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 35
  labels_matching: 32
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: HP:0000007
    reported_labels:
    - Autosomal recessive inheritance
    - UniProt; OMIM
    ontology_label: Autosomal recessive inheritance
  - term_id: CL:0000057
    reported_labels:
    - fibroblast; the cell type used for the assay
    ontology_label: fibroblast
  labels_variant: 1
  not_configured: 9
  not_configured_terms:
  - EXT_ID:36426380
  - EXT_ID:39937650
  - EXT_ID:42056597
  - EXT_ID:38383349
  - EXT_ID:40722357
  - EXT_ID:16786527
  - DOID:0060956
  - ORPHA:225154
  - OMIM:620427
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Dystonia 37, Early-Onset, With Striatal Lesions
- **MONDO ID:** MONDO:0957385 (if available)
- **Causal gene(s):** NUP54
- **OMIM:** OMIM:620427
- **Synonyms:** DYT37; dystonia 37; NUP54-related dystonia with striatal lesions
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Dystonia 37, Early-Onset, With Striatal Lesions** covering all of the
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

I'm collecting the primary paper details and related reviews. One background fetch for the reviews is still running.

## Europe PMC report: six PMIDs (NUP54 / nucleoporin focus)

Metadata came from the Europe PMC search API. Full text was read only for the four records that have a PMCID. Quotes are short and kept under the 125-character limit. Several full-text statements come from a model-generated summary of parts of the page that were not read verbatim, and I've marked those.

### 36426380 (Mov Disord comment)
- **Title:** "Nuclear Pore Complex Dysfunction in Dystonia Pathogenesis: Nucleoporins in the Spotlight."
- **Authors:** Di Fonzo A, Zech M.
- **Journal/year:** Mov Disord, 2023 Jan; 38(1):23-24.
- **DOI:** 10.1002/mds.29289. **PMCID:** none (not in PMC).
- **Abstract:** none in the record. It is a comment on Nat Cell Biol 2022 (PMID 36302970). Keywords include "Nup54" and "Torsina."
- **Full text:** not available, so no NUP54 patient or variant details can be reported.

### 39937650 (Brain 2025, dystonia genomics and proteomics)
- **Title:** "Combined genomics and proteomics unveils elusive variants and vast aetiologic heterogeneity in dystonia."
- **Authors:** large multi-centre list; first Zech M, last Winkelmann J.
- **Journal/year:** Brain, 2025 Aug; 148(8):2827-2846.
- **DOI:** 10.1093/brain/awaf059. **PMCID:** PMC12316014 (open access).
- **Abstract, in brief:** the authors re-analysed WES, WGS and fibroblast proteomics from 1,877 families. They report 38 diagnostic-grade findings in 37 of 305 index patients, and a new dystonia gene, PRMT1. Key sentence: "38 (ultra)rare diagnostic-grade findings in 37 of 305 index patients (12.1%)."
- **NUP54, your specific question:** **No NUP54 patients or variants are reported** in the text I could read. NUP54 appears only as a gene name in a list of WES-identified disease genes ("NR4A2, NUP54, OPA1"), per the model summary of the middle section. The summary says that list refers readers to Supplementary Table 2, which I did not fetch.
- **Read coverage:** about 40k characters verbatim at the start, about 97k characters verbatim at the end, and about 100k characters only summarized in between. The NUP54 finding rests on that summary.
- **NUP62, NUP58, IBSN, treatment:** none mentioned in the text I read. The only treatment content is antisense oligonucleotide development for SPG11 and ATM splice variants, which is unrelated to nucleoporins.

### 42056597 (Cell Mol Life Sci 2026, nucleoporin review)
- **Title:** "Pathologies at the gateway: exploring the link between nucleoporins and inherited diseases."
- **Authors:** Braun DA, Jühlen R, Krausel V, Antonin W.
- **Journal/year:** Cell Mol Life Sci, 2026 (83(1):202), epub 2026 Apr 29.
- **DOI:** 10.1007/s00018-026-06220-2. **PMCID:** PMC13137949 (open access, CC BY).
- **Abstract, in brief:** a review of nucleoporin-linked inherited diseases, covering clinical features and genotype-phenotype correlations.
- **NUP54, NUP62 and NUP58 mechanisms (verbatim):** NUP62 "forms the main part of the gel-like matrix within the central NPC channel" together with NUP58 and NUP54. NUP62 also sits in a separate subcomplex at the base of the cytoplasmic filaments with NUP214, NUP98, NUP88, NUP42, RAE1 and GLE1.
- **NUP54 patients and variants (model summary, not verbatim):** the review describes early-onset dystonia with striatal neuron degeneration, and variants clustered in the C-terminal region that binds NUP62. It gives no patient counts or named variants.
- **NUP62 IBSN and treatment (model summary, not verbatim):** the review calls NUP62 variants a progressive neurodegenerative disorder, cites IBSN as MIM #271930, and says the disease course is fatal. Treatment is described only generally, as mainly symptomatic for monogenic disorders.

### 38383349 (Nucleus 2024, nuclear pore review)
- **Title:** "Nuclear pore dysfunction and disease: a complex opportunity."
- **Authors:** Fare CM, Rothstein JD.
- **Journal/year:** Nucleus, 2024 Dec; 15(1):2314297 (online Feb 2024).
- **DOI:** 10.1080/19491034.2024.2314297. **PMCID:** PMC10883112 (open access, CC BY-NC).
- **Abstract, in brief:** a review of nuclear pore biology in neurodegeneration and possible therapies. Key sentence: "nuclear pore injury and errors to nucleocytoplasmic trafficking are strongly associated with neurodegenerative disease."
- **NUP54 (verbatim):** TDP-43 and dipeptide-repeat aggregates "also contain central channel Nups, Nup54, Nup62, and Nup98" in ALS/FTD.
- **NUP54 patients and variants (model summary, not verbatim):** a table lists five NUP54 variants: I358S, K376E, Q471del, Q472del and L474F. The disease is given as "infantile striatonigral degeneration." Patient fibroblasts showed normal localization but reduced levels of NUP54, NUP62 and NUP58. The text says the phenotypes of NUP54 and NUP62 patients are "remarkably similar." No patient count is given. The variants cluster in the C-terminus, which binds NUP62.
- **NUP62 (model summary, not verbatim):** a table lists the Q391P variant as causing recessive IBSN, with normal nuclear localization in patient lymphoblastoid cells.
- **Treatment:** the only NUP62-related therapy is sigma-1 receptor stabilization of NUP62 in C9-ALS/FTD models.

### 40722357 (Brain Sci 2025, dystonia review)
- **Title:** "Neurobiology of Dystonia: Review of Genetics, Animal Models, and Neuroimaging."
- **Authors:** Rissardo JP, McGarry A, Shi Y, Caprara ALF, Walker IM.
- **Journal/year:** Brain Sci, 2025 Jul; 15(7):767.
- **DOI:** 10.3390/brainsci15070767. **PMCID:** PMC12294012 (open access, CC BY).
- **Abstract, in brief:** a review of dystonia genetics, animal models and neuroimaging.
- **NUP54 (verbatim):** NUP54 is in a STRING-derived network with EIF2AK2, EIF4A2, PRKRA, THAP1 and TOR1A. The text says "mutations in NUP54—classified as DYT-NUP54 (DYT37)—have been associated with isolated dystonia" with striatal lesions.
- **NUP54 patient details:** none in the visible text. A reference title, from the model summary of the reference list, reads "Recessive NUP54 Variants Underlie Early-Onset Dystonia with Striatal Lesions." This is the primary source to check for patients and variants. It is not fetched.
- **NUP62, NUP58, IBSN, treatment:** not mentioned.

### 16786527 (Ann Neurol 2006, the NUP62 IBSN paper)
- **Title:** "Mutated nup62 causes autosomal recessive infantile bilateral striatal necrosis."
- **Authors:** Basel-Vanagaite L, Muncher L, Straussberg R, Pasmanik-Chor M, Yahav M, Rainshtein L, Walsh CA, Magal N, Taub E, Drasinover V, Shalev H, Attia R, Rechavi G, Simon AJ, Shohat M (15 authors).
- **Journal/year:** Ann Neurol, 2006 Aug; 60(2):214-222.
- **DOI:** 10.1002/ana.20902. **PMCID:** none; the record is not open access.
- **Abstract:**
  - Eight families, 12 patients, 39 unaffected relatives; linkage to about 230 kb on 19q13.33.
  - Variant: a missense change, "a missense mutation causing a change from glutamine to proline (Q391P)" in all patients. Glutamine 391 is highly conserved.
  - No changes in the other 12 candidate genes.
  - Five prenatal diagnoses in three at-risk families.
  - The authors call it "the second example of a nuclear pore complex protein causing mendelian disease in humans."
- **Phenotype (onset, course, MRI):** the abstract does not give age of onset, clinical course or MRI findings. Full text is not accessible through Europe PMC. Secondary details from the 42056597 review summary: onset with developmental regression within the first year, a progressive and fatal course, choreiform movements and swallowing difficulties. The review also describes basal ganglia degeneration, consistent with the paper's "bilateral striatal necrosis" title. I could not verify these details against the primary paper.

### Gaps and next steps
- **Not read in full:** the middle sections of three full texts (39937650, 42056597, 38383349) were only summarized by a model, so NUP54 statements from those middle sections are unverified.
- **Leads not fetched:** the NUP54 dystonia primary paper ("Recessive NUP54 Variants Underlie Early-Onset Dystonia with Striatal Lesions") and the 2006 IBSN paper's publisher page (doi.org/10.1002/ana.20902). Both are different sites, so I did not follow them.
- **Supplementary Table 2** of 39937650 was not fetched.

### URLs read
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:36426380%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39937650%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42056597%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:38383349%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:40722357%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:16786527%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12316014/fullTextXML (two reads: start, and offset 139913)
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13137949/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10883112/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12294012/fullTextXML

# Dystonia 37, early-onset, with striatal lesions (DYT37; NUP54-related): research report

**Scope and limitations.** This report covers MONDO:0957385 (dystonia 37, early-onset, with striatal lesions), OMIM #620427. It is caused by biallelic variants in **NUP54**, nucleoporin p54, HGNC:17359. That ID comes from the UniProt cross-reference; the HGNC REST service itself was not reachable. Many primary resources could not be opened in this session because the fetch proxy refused them: OMIM, PubMed, Wiley full text, HAL, GeneCards, PanelApp, MGI, Ensembl and HGNC. The evidence therefore rests on:

- the Europe PMC record and abstract of the defining paper (Harrer et al., 2023; PMID 36333996);
- the UniProt/EBI Proteins entry Q7Z3B4;
- open-access reviews read through Europe PMC;
- web-search summaries of the OMIM and ClinVar entries, which are marked as such where used.

Patient-level genotypes, MRI evolution and treatment details from the full text were **not retrieved**. Those fields are flagged as gaps rather than filled from memory.

---

## 1. Disease information

**Overview.** DYT37 is an ultra-rare autosomal recessive childhood-onset movement disorder caused by biallelic **NUP54** variants. It presents as progressive dystonia with dysphagia and choreoathetosis, together with T2-hyperintense lesions of the striatum.

The defining paper (Harrer et al., *Ann Neurol* 2023;93(2):330–335; DOI 10.1002/ana.26544; **PMID 36333996**) found the patients "by querying sequencing-datasets of patients with dystonia and/or Leigh(-like) syndromes". It reports that "we identified 3 unrelated individuals with biallelic variants in NUP54".

On the phenotype, the abstract says: "Associated phenotypes were similar to those of NUP62-related disease, including early-onset dystonia with dysphagia". The abstract also lists choreoathetosis and T2-hyperintense striatal lesions (paraphrased from the Europe PMC record).

UniProt's disease comment on Q7Z3B4 describes "progressive dystonia, dysphagia and choreoathetosis in early life", with possible impaired intellectual development ([EBI Proteins API Q7Z3B4](https://www.ebi.ac.uk/proteins/api/proteins/Q7Z3B4)).

MedGen (concept C5830592, seen only in a search summary) adds that patients may lose the ability to walk and may need tube feeding.

**Identifiers**

| Resource | ID | Source / status |
|---|---|---|
| MONDO | MONDO:0957385 (dystonia 37, early-onset, with striatal lesions) | OLS4, verified |
| OMIM (disease) | 620427 | UniProt disease comment |
| OMIM (gene) | 607607 (NUP54) | UniProt cross-reference |
| Disease Ontology | DOID:0060956 | Search result only ([glycosmos](https://glycosmos.org/diseases/DOID:0060956)) |
| MedGen | C5830592 | Search result only |
| Orphanet | UniProt links ORPHA:225154 ("Familial infantile bilateral striatal necrosis") | This is a grouping entry, not specific to DYT37 |
| ICD-10 / ICD-11 / MeSH | No disease-specific code found | GARD shows a null ICD-10 for ORPHA:225154. The PubMed record is indexed under MeSH "Dystonic Disorders/genetics", "Dystonia/genetics" and "Nuclear Pore Complex Proteins/genetics". |

**Synonyms.** DYT37; dystonia 37; DYT-NUP54 (used in the review by Rissardo et al., *Brain Sci* 2025, PMID 40722357); NUP54-related dystonia with striatal lesions.

**Related entities.** NUP62-related disease is MONDO:0015518 (infantile bilateral striatal necrosis) and MONDO:0010080 (familial infantile bilateral striatal necrosis). Its OMIM number is 271930.

**Data source type.** All knowledge is aggregated from case-level reports of 3 patients in a single publication, plus curated databases. No EHR or registry data exist.

## 2. Etiology

- **Causal factors.** The disease is genetic: biallelic germline NUP54 variants in an autosomal recessive pattern. The abstract states: "All variants clustered in the C-terminal protein region that interacts with NUP62." Patients were either homozygous or compound heterozygous; the OMIM entry says so according to a search summary ([OMIM 620427](https://omim.org/entry/620427)).
- **Genetic risk factors.** Biallelic NUP54 C-terminal variants (see §4). No susceptibility loci, GWAS signals or modifier genes have been reported.
- **Environmental risk factors.** None have been reported. Whether infections or fever trigger deterioration, as they do in other bilateral striatal necrosis syndromes, could not be verified because the full text was unavailable.
- **Protective factors.** None known, genetic or environmental.
- **Gene–environment interactions.** None reported. CTD has no relevant data for this disorder.

## 3. Phenotypes

The cohort has n = 3 (PMID 36333996). Exact per-patient frequencies were not retrieved, so the frequencies below are qualitative.

| Phenotype | HPO term | Type | Onset / course | Frequency | Evidence |
|---|---|---|---|---|---|
| Dystonia, early-onset and progressive (described as generalized in reviews) | HP:0001332 (Dystonia); HP:0007325 (Generalized dystonia) | Sign | Early childhood; progressive | Core feature in all 3 | PMID 36333996 abstract; UniProt |
| Dysphagia | HP:0002015 (Dysphagia) | Symptom/sign | Early life | Core feature | PMID 36333996 |
| Choreoathetosis | HP:0001266 (Choreoathetosis) | Sign | Early life | Core feature | PMID 36333996 |
| T2-hyperintense striatal / putaminal lesions | HP:0010994 (Abnormal corpus striatum morphology); HP:0007146 (Bilateral basal ganglia lesions); HP:0007183 (Focal T2 hyperintense basal ganglia lesion) | Imaging | Seen in childhood | Core feature | PMID 36333996; the HAL abstract version mentions the putamina |
| Inability to walk | HP:0002540 (Inability to walk) | Disability | Progressive | Some patients (MedGen summary) | Search only |
| Feeding difficulties / tube feeding | HP:0011968 (Feeding difficulties) | Sign | Progressive | Some patients | Search only |
| Impaired intellectual development | Possible; no HPO term is assigned here | — | — | Variable ("possible") | UniProt |
| Ataxia, dysarthria, hypotonia | HP:0001251 (Ataxia); HP:0001260 (Dysarthria); HP:0001252 (Hypotonia) | Signs | — | Listed by PanelApp Australia (search snippet); unverified | Search only |

Other terms: HP:0000007 (Autosomal recessive inheritance), HP:0003676 (Progressive), HP:0011463 (Childhood onset).

**Quality of life.** No EQ-5D, SF-36 or disease-specific QoL data exist. From the features alone, it is reasonable to infer major limits on mobility, feeding and communication.

## 4. Genetic / molecular information

**Gene.** NUP54, HGNC:17359, OMIM *607607, located on chromosome 4. Other identifiers are Ensembl ENSG00000138750, MANE Select ENST00000264883.8 and NCBI Gene 53371. The protein, nucleoporin p54 (UniProt Q7Z3B4), is 507 amino acids long. It has an FG-repeat region spanning residues 5–445 and a C-terminal helix at residues 457–487 (PDB-derived). Its Pfam domains are Nup54 (PF13874), Nup54_a-b (PF29949) and Nup54_C (PF18437) ([EBI Proteins API](https://www.ebi.ac.uk/proteins/api/proteins/Q7Z3B4)).

**Disease-associated variants** (UniProt natural-variant features, all citing PMID 36333996):

| Protein change | UniProt ID | dbSNP | Type | Note |
|---|---|---|---|---|
| p.Ile358Ser | VAR_088652 | rs776306424 | Missense | ClinVar is reported to list NM_017426.4:c.1073T>G (p.Ile358Ser) as **Pathogenic** for DYT37 (search summary; [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/variation/2506591/)) |
| p.Lys376Glu | VAR_088653 | rs765028638 | Missense | — |
| p.Gln471del | VAR_088654 | — | In-frame deletion | — |
| p.Glu472Lys | VAR_088655 | — | Missense | In cis with L474F |
| p.Leu474Phe | VAR_088656 | — | Missense | In cis with E472K |

- **Classification.** UniProt labels these variants "uncertain significance". Only I358S was seen with a ClinVar Pathogenic classification, and only through a search summary. One review table (Fare & Rothstein, *Nucleus* 2024, PMID 38383349, read only as a model summary) lists "Q472del", which disagrees with UniProt's Q471del; the UniProt nomenclature is preferred here.
- **Patient genotypes.** Which variant combination belongs to which patient, and the gnomAD frequencies and CADD scores, were **not retrieved**. Two variants have dbSNP IDs, which suggests they occur at very low frequency in population databases (inference).
- **Origin.** Germline.
- **Functional consequence.** Most likely partial loss of function of the NUP62–NUP58–NUP54 subcomplex. A search summary of OMIM reports that patient fibroblasts had reduced NUP54, NUP62 and NUP58, while NUP54 still localized normally to the nuclear envelope. The abstract says: "In silico and protein-biochemical studies gave further evidence for the argument that the variants were pathogenic."
- **Modifier genes, epigenetics, chromosomal abnormalities.** None reported.

## 5. Environmental information

No environmental, lifestyle or infectious factors have been reported. Fever-triggered deterioration was not verified (see §2).

## 6. Mechanism / pathophysiology

**Causal chain**

1. Biallelic germline NUP54 variants change conserved residues in the C-terminal region (around residues 358–474) that interacts with NUP62. This is demonstrated by genetics (PMID 36333996; UniProt).
2. The altered C-terminus leads to weaker assembly or stability of the NUP62–NUP58–NUP54 central-channel subcomplex. The evidence is in-silico modelling plus reduced levels of all three proteins in patient fibroblasts (OMIM, via search summary). NUP54 localization is preserved, so the defect is quantitative, not mislocalization.
3. Less central-channel FG-nucleoporin is expected to impair nucleocytoplasmic transport (GO:0006913 nucleocytoplasmic transport; GO:0006606 protein import into nucleus; GO:0006406 mRNA export from nucleus). **This step is inferred; it has not been measured in patient cells.**
4. Striatal neurons, presumably including CL:1001474 (medium spiny neuron), appear selectively vulnerable. Why is unknown. The proposed basis is the shared phenotype with NUP62 Q391P infantile bilateral striatal necrosis (PMID 16786527) — "the second example of a nuclear pore complex protein causing mendelian disease in humans". **Inferred.**
5. Damage to the striatum and putamen shows up as T2-hyperintense lesions on MRI (demonstrated). It is not established whether these lesions are necrotic.
6. Basal ganglia circuit dysfunction then leads to dystonia, choreoathetosis and dysphagia, which progress to loss of ambulation and the need for tube feeding (clinical observation).

**Detail.** In the NPC, NUP62 "forms the main part of the gel-like matrix within the central NPC channel" together with NUP58 and NUP54 (Braun et al., *Cell Mol Life Sci* 2026, PMID 42056597). The reviews place DYT37 within a broader link between nuclear-envelope/NPC dysfunction and dystonia. That link includes DYT1/TorsinA: in DYT1 models, FG-nucleoporins form aberrant condensates in nuclear-envelope blebs (Prophet et al., *Nat Cell Biol* 2022, PMID 36302970; commentary by Di Fonzo & Zech, *Mov Disord* 2023, PMID 36426380).

Pathways not shown to be involved: metabolic, immune, oxidative-stress and epigenetic mechanisms have not been reported. Transcriptomic, proteomic, single-cell or CRISPR data specific to DYT37 have not been reported.

The Leigh-like presentation suggests a mitochondria-like energy failure picture, but no mitochondrial defect has been reported. That is inference only.

**GO terms:**
- GO:0005643 (nuclear pore)
- GO:0044613 (nuclear pore central transport channel)
- GO:0017056 (structural constituent of nuclear pore)
- GO:0006913 (nucleocytoplasmic transport)
- GO:0006606 (protein import into nucleus)
- GO:0006406 (mRNA export from nucleus)

**CL terms:** CL:1001474 (medium spiny neuron), CL:0000540 (neuron), CL:0000057 (fibroblast; the cell type used for the assay).

## 7. Anatomical structures affected

- **Organ level:** UBERON:0000955 (brain), within UBERON:0001017 (central nervous system). Secondary effects fall on swallowing and nutrition.
- **Sites:** UBERON:0002435 (striatum), UBERON:0001874 (putamen), UBERON:0002420 (basal ganglion). Caudate involvement, UBERON:0001873 (caudate nucleus), was not confirmed.
- **Subcellular level:** GO:0005643 (nuclear pore), GO:0005635 (nuclear envelope). UniProt places the protein in the central transporter region, biased toward the cytoplasmic side.
- **Lateralization:** Lesions are reported as striatal/putaminal. Bilaterality is implied by "lesions affecting the putamina" but was not confirmed.

## 8. Temporal development

- **Onset:** Early childhood or early life (UniProt; PMID 36333996). Exact ages were not retrieved.
- **Progression:** Progressive, potentially to loss of ambulation and tube feeding (MedGen summary). Staging, rate and any episodic course are unknown.
- **Remission and critical periods:** None reported.

## 9. Inheritance and population

- **Inheritance:** Autosomal recessive, HP:0000007 (UniProt; OMIM).
- **Prevalence:** Unknown. There are 3 published patients (PMID 36333996). A 2025 reanalysis of 1,877 dystonia families lists NUP54 among its disease genes but gives no new NUP54 cases in the text read (Zech et al., *Brain* 2025, PMID 39937650).
- **Penetrance, expressivity, anticipation, mosaicism, founder effects, carrier frequency:** Not established.
- **Population:** The authors' affiliations span Germany, France and Japan, but the patients' ancestry and sex were not retrieved.

## 10. Diagnostics

- **Imaging:** Brain MRI showing T2-hyperintense striatal or putaminal lesions is the key clue.
- **Genetic testing:** Exome or genome sequencing (NCIT:C101295, Whole Exome Sequencing) in children with dystonia and Leigh-like imaging. NUP54 is curated on PanelApp Australia dystonia and ataxia panels as Amber (moderate evidence), per a search snippet.
- **Tests with no role:** CMA, karyotype, FISH and repeat-expansion testing have no specific role. Mitochondrial DNA testing is relevant only for the differential.
- **Functional biomarker (research only):** Western blot of NUP54, NUP62 and NUP58 in fibroblasts.
- **Differential diagnosis:**
  - NUP62-related infantile bilateral striatal necrosis (MONDO:0015518), which has the closest phenotype;
  - Leigh syndrome (MONDO:0009723) and mitochondrial bilateral striatal necrosis;
  - other genetic dystonias.
- **Diagnostic criteria and screening:** No standardized criteria and no newborn screening.

## 11. Outcome / prognosis

No survival or mortality data exist. Morbidity is severe in at least some patients: loss of walking and dependence on tube feeding (MedGen summary). The reviews describe the related NUP62 disease as progressive and fatal, but this has **not** been shown for DYT37. No prognostic factors are known.

## 12. Treatment

No disease-specific, trial-based or gene-directed treatment exists. Treatment responses in the 3 patients were not retrieved. Symptomatic options used for dystonia in general may apply, but **none has documented efficacy in DYT37**:

- NCIT:C611 (Levodopa)
- NCIT:C61988 (Trihexyphenidyl)
- NCIT:C28858 (Baclofen)
- NCIT:C163032 (Botulinum Toxin)
- NCIT:C21024 (Deep Brain Stimulation)
- NCIT:C52006 (Gastrostomy), for dysphagia
- NCIT:C15302 (Physical Therapy)

No clinical trials (NCT) were found.

## 13. Prevention

There is no primary prevention. Supporting measures:

- genetic counseling (NCIT:C15240), with a 25% recurrence risk for carrier parents (standard autosomal recessive risk);
- cascade carrier testing;
- prenatal or preimplantation testing once the familial variants are known (a precedent is the prenatal diagnosis done for NUP62 families, PMID 16786527);
- tertiary prevention of aspiration and malnutrition through feeding support.

## 14. Other species

No naturally occurring animal disease was found. Ensembl and OMIA were not reachable. NUP54 is part of the conserved p62 complex across eukaryotes; UniProt infers human function from the rat orthologue P70582. Orthologue gene IDs (NCBITaxon:10090 Mus musculus, NCBITaxon:7955 Danio rerio, NCBITaxon:4932 Saccharomyces cerevisiae) were not retrieved.

## 15. Model organisms

No DYT37-specific animal or iPSC model has been reported. The only patient-derived system described is patient fibroblasts. Related evidence:

- zebrafish nup62l is required for pharyngeal arch development and Wnt signalling (PMIDs 31492028, 25605329);
- cryo-EM structures of the Xenopus inner ring are available (PMID 35301439).

Mouse knockout data from MGI/IMPC could not be accessed.

---

### Key gaps to fill from the full text of PMID 36333996 or OMIM 620427
- per-patient genotypes, sex, ancestry and age at onset;
- MRI evolution;
- treatment responses;
- gnomAD and CADD values;
- details of the biochemical experiments.

### Sources
- [PubMed 36333996](https://www.pubmed.gov/36333996/); [Wiley](https://onlinelibrary.wiley.com/doi/full/10.1002/ana.26544); [HAL](https://hal.archives-ouvertes.fr/hal-04225567); Europe PMC record
- [OMIM 620427](https://omim.org/entry/620427); [OMIM 607607](https://omim.org/entry/607607) (search summaries only)
- [EBI Proteins API Q7Z3B4](https://www.ebi.ac.uk/proteins/api/proteins/Q7Z3B4)
- [ClinVar VCV002506591](https://www.ncbi.nlm.nih.gov/clinvar/variation/2506591/)
- [GARD familial IBSN](https://rarediseases.info.nih.gov/diseases/17141/familial-infantile-bilateral-striatal-necrosis)
- [Brain Sci review](https://doi.org/10.3390/brainsci15070767)
- [Di Fonzo & Zech 2023](https://movementdisorders.onlinelibrary.wiley.com/doi/10.1002/mds.29289)
- Europe PMC records for PMIDs 16786527, 38383349, 42056597, 39937650, 36302970
- [EBI OLS4](https://www.ebi.ac.uk/ols4/) (term IDs); [GeneCards NUP54](https://www.genecards.org/card/NUP54); [PanelApp Australia](https://panelapp-aus.org/panels/290/gene/NUP54/); [MGI](https://www.informatics.jax.org/disease/OMIM:620427)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 4 |
| References weighed for topical relevance | 11 |
| On topic | 3 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/ana.26544` (3 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 57 |
| Resolved | 47 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 9 |
| Terms whose name was checked | 35 |
| Terms named correctly | 32 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0000007` (2 mentions) - the report calls it "Autosomal recessive inheritance", "UniProt; OMIM"; HP calls it **Autosomal recessive inheritance**
- `CL:0000057` (1 mention) - the report calls it "fibroblast; the cell type used for the assay"; CL calls it **fibroblast**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0015518` (2 mentions) - the report calls it "infantile bilateral striatal necrosis", "NUP62-related infantile bilateral striatal necrosis"; MONDO calls it **infantile bilateral striatal necrosis**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0015518` - called "infantile bilateral striatal necrosis", "NUP62-related infantile bilateral striatal necrosis"
- `HP:0000007` - called "Autosomal recessive inheritance", "UniProt; OMIM"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:36426380` (2 mentions)
- `EXT_ID:39937650` (2 mentions)
- `EXT_ID:42056597` (2 mentions)
- `EXT_ID:38383349` (2 mentions)
- `EXT_ID:40722357` (2 mentions)
- `EXT_ID:16786527` (2 mentions)
- `DOID:0060956` (3 mentions), reported as "Disease Ontology"
- `ORPHA:225154` (2 mentions), reported as "Familial infantile bilateral striatal necrosis"
- `OMIM:620427` (2 mentions)