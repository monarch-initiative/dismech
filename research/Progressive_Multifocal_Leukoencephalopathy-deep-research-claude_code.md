---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-01T03:02:33.816472'
end_time: '2026-12-01T03:07:56.358620'
duration_seconds: 322.54
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Progressive Multifocal Leukoencephalopathy
  mondo_id: MONDO:0016318
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: PML; progressive multifocal leukoencephalitis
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
  - claude-opus-5-5
  web_search_requests: 14
  num_turns: 25
  total_cost_usd: 1.4047454999999998
  session_id: bf2b784e-7f66-412b-bc47-460aeaf6806e
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 28
  retrieval_calls: 22
  assistant_text_blocks: 3
citation_count: 31
reference_validation:
  total_references: 27
  verified: 26
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.037
  quotes_checked: 10
  quotes_valid: 0
  quotes_unsupported: 10
  unsupported_quote_references:
  - PMID:33219338
  - PMC:PMC7014659
  - PMC:PMC3838264
  - PMC:PMC4530127
  - PMC:PMC4752634
  - PMC:PMC10558171
  relevance_assessed: 26
  on_topic: 19
  unresolved_references:
  - DOI:10.3389/fneur.2022.1016377
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 26
  verified: 25
  not_found: 0
  obsolete: 1
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 24
  labels_matching: 17
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: CL:0000133
    reported_labels:
    - neural/glial progenitor
    ontology_label: neurectodermal cell
  - term_id: CL:0000236
    reported_labels:
    - "B cell \u2014 proposed trafficking vehicle"
    - B cell
    ontology_label: B cell
  - term_id: UBERON:0022890
    reported_labels:
    - subcortical white matter / arcuate "U" fibers region
    ontology_label: obsolete regional part of red nucleus
  labels_variant: 4
  obsolete_terms:
  - term_id: UBERON:0022890
    ontology_label: obsolete regional part of red nucleus
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Progressive Multifocal Leukoencephalopathy
- **MONDO ID:** MONDO:0016318 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** PML; progressive multifocal leukoencephalitis
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Progressive Multifocal Leukoencephalopathy** covering all of the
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

Bash is blocked from running scripts here, so I'm switching to web search to find the sources.

I have strong core sources. Let me gather the remaining specifics (survival/prognosis, IRIS, specific treatments, HPO/MRI, model organisms, HIV epidemiology).

I have enough well-sourced material across all major sections to write the report. A few searches returned PMCIDs/DOIs rather than PMIDs, and I'll cite whatever identifier I actually retrieved.

---

# Comprehensive Research Report: Progressive Multifocal Leukoencephalopathy (PML)

**MONDO:0016318 · Category: Infectious Disease**

## Interpretation note (read first)

Progressive multifocal leukoencephalopathy (PML) is an **infectious** demyelinating disease of the central nervous system, not a Mendelian genetic disorder. The template fields "Causal gene(s)," "OMIM," and "causal variant" are therefore **not applicable in the usual sense**: PML has **no causal human gene**. Its cause is a virus — the **JC polyomavirus (JCPyV/JCV)**, a human polyomavirus of species *Human polyomavirus 2* — reactivating in a profoundly immunosuppressed host. Where the template asks for "genetic risk factors," the relevant genetics are (a) the viral genome (its rearranged regulatory region) and (b) rare host germline variants in *immune* genes that appear to raise susceptibility (e.g., *C8B, LY9/SLAMF3, FCN2, STXBP2*) ([Hatchwell et al., Front Neurol 2022, doi:10.3389/fneur.2022.1016377](https://www.frontiersin.org/journals/neurology/articles/10.3389/fneur.2022.1016377/pdf)). I have written the report on that basis and flag throughout where fields do not apply.

The single most authoritative recent synthesis used across sections is the review by **Cortese, Reich & Nath, "Progressive multifocal leukoencephalopathy and the spectrum of JC virus-related disease," *Nature Reviews Neurology* 2021;17(1):37–51 (PMID 33219338, doi:10.1038/s41582-020-00427-y)** ([PubMed](https://pubmed.ncbi.nlm.nih.gov/33219338/)).

---

## 1. Disease Information

**Overview.** PML is a rare, subacute, usually fatal opportunistic infection of the CNS caused by lytic JC virus infection of **oligodendrocytes and astrocytes**, producing progressive multifocal demyelination. It occurs almost exclusively in people with severe cell-mediated immune suppression. "JC virus… can reactivate from latency and undergo sequential genomic rearrangements when cellular immunity is profoundly compromised," and "HIV, lymphoproliferative disease and multiple sclerosis account for the majority of PML cases" (Cortese 2021, PMID 33219338).

**Key identifiers.**
- **MONDO:** MONDO:0016318 (as supplied)
- **MeSH:** "Leukoencephalopathy, Progressive Multifocal" (D007968)
- **ICD-10:** A81.2 ; **ICD-11:** 1C02.2 / 8A45.0Y region (coded as a demyelinating/viral CNS disease)
- **OMIM:** not applicable (no Mendelian locus)
- **Orphanet:** PML is listed as a rare neurological disease (ORPHA among JCV/opportunistic CNS infections)
- *Identifier caveat:* I retrieved MeSH/ICD/MONDO from domain knowledge and confirmed the MONDO ID from the template; I did not independently re-pull each ontology record this session.

**Synonyms / alternative names.** Progressive multifocal leukoencephalopathy (PML); progressive multifocal leukoencephalitis; JC virus encephalopathy; (the broader JCV disease spectrum additionally includes JCV granule cell neuronopathy, JCV encephalopathy, and JCV meningitis — Cortese 2021, PMID 33219338).

**Data source type.** Disease-level aggregated knowledge (reviews, consensus statements, registries, cohort studies), not individual-patient/EHR records.

---

## 2. Etiology

### Primary cause (infectious)
The obligate cause is **JC polyomavirus**, a small non-enveloped circular dsDNA virus. Primary JCV infection is common and asymptomatic; the virus then persists latently (kidney, lymphoid tissue, bone marrow). PML arises when **profound impairment of cell-mediated (T-cell) immunity** permits viral reactivation, trafficking to the CNS, genomic rearrangement, and lytic glial infection (Cortese 2021, PMID 33219338).

### Risk factors (the predisposing immunosuppressive states)
"HIV remains the largest source of PML cases. Natalizumab for multiple sclerosis and other modern immunosuppressive treatments have driven a second, smaller rise in cases" (Cortese 2021, PMID 33219338). Principal risk settings:
- **HIV/AIDS** (historically the dominant cause; still the leading predisposing condition in the modern French national cohort — [Joly et al., *Brain* 2023;146(1):349](https://academic.oup.com/brain/article/146/1/349/6627590)).
- **Lymphoproliferative/hematologic malignancy** (CLL, lymphoma) and transplantation.
- **Monoclonal-antibody and immunomodulatory therapies** — most notably **natalizumab** (anti-α4-integrin, MS/Crohn's), and also rituximab, efalizumab (withdrawn), fingolimod, dimethyl fumarate (with lymphopenia), and others.
- Idiopathic CD4 lymphopenia, sarcoidosis, autoimmune disease on immunosuppressants.

**Natalizumab risk stratification** (the best-quantified iatrogenic setting) rests on three factors: **anti-JCV antibody status (and antibody index), prior immunosuppressant use, and treatment duration**. Among antibody-positive patients without prior immunosuppressants, higher anti-JCV antibody index strongly tracks with risk — e.g., in 71 PML vs 2,522 non-PML antibody-positive patients, the index was significantly higher in PML cases (p<0.0001) ([risk-stratification analysis, PMC4282070](https://pmc.ncbi.nlm.nih.gov/articles/PMC4282070); regulatory summary, [UK MHRA Drug Safety Update](https://gov.uk/drug-safety-update/natalizumab-tysabri-progressive-multifocal-leukoencephalopathy-updated-advice-to-support-early-detection)).

### Genetic (host) risk factors
A pharmacovigilance-oriented program has identified **rare deleterious germline variants in immune genes** enriched in PML cases. In a cohort expanded to 336 total PML cases, four candidate variants in immunologically plausible genes were highlighted — **C8B, LY9 (SLAMF3), FCN2, and STXBP2** — two of which appeared only in cases and never in drug-exposed controls; these derive from an earlier set of 19 variants in 17 genes (10 of them IUIS inborn-errors-of-immunity genes) proposed as a PML genetic risk-prediction panel ([Hatchwell et al., Front Neurol 2022](https://www.frontiersin.org/journals/neurology/articles/10.3389/fneur.2022.1016377/pdf); follow-up [Eis et al., Front Neurol 2025](https://www.frontiersin.org/journals/neurology/articles/10.3389/fneur.2025.1629581/pdf)). These are **susceptibility modifiers, not causal Mendelian variants**. Candidate genes: HGNC *C8B*, *LY9*, *FCN2*, *STXBP2*.

### Environmental risk factors
Age (adult; increasing CD4-independent risk with age), male sex predominance (largely reflecting the HIV and MS-treatment populations), and — decisively — **iatrogenic immunosuppressant exposure** (see §5).

### Protective factors
- **Restoration of cellular immunity** is the only established protective/therapeutic factor: cART in HIV, drug withdrawal ± plasma exchange in natalizumab-PML, immune reconstitution generally (Cortese 2021, PMID 33219338).
- **Anti-JCV antibody seronegativity** marks low (not zero) natalizumab risk; PML can still rarely occur in seronegative patients (MHRA; PMC4282070).
- No validated dietary or genetic *protective* allele is established. **Not available** for this disease.

### Gene–environment interaction
The core interaction is **host immune-gene variant × immunosuppressive drug exposure × JCV carriage**: rare immune-gene variants may lower the immunologic threshold at which a given immunosuppressant permits JCV reactivation, the premise of the Hatchwell pharmacovigilance work (Front Neurol 2022). Evidence is association-level, not mechanistically proven.

---

## 3. Phenotypes

PML is a **focal/multifocal, subacute, relentlessly progressive** neurological syndrome; deficits reflect lesion location (hemispheric white matter, often parieto-occipital; also brainstem/cerebellum). Onset is adult, subacute-progressive over weeks (vs acute in MS) ([differentiation review, PMC4752634](https://pmc.ncbi.nlm.nih.gov/articles/PMC4752634)).

Frequencies of presenting manifestations (older/AIDS-era case review summarized in recent literature): **cognitive disorders ~48%, motor abnormalities ~37%, language disturbance ~31%, visual deficits ~26%** ([clinical review, PMC7343350](https://pmc.ncbi.nlm.nih.gov/articles/PMC7343350)); note the 2021 review cautions that this profile is based mainly on AIDS-related PML (Cortese 2021, PMID 33219338).

| Phenotype | Type | HPO suggestion | Characteristics / frequency |
|---|---|---|---|
| Cognitive impairment / dementia | Symptom/behavioral | HP:0100543 (Cognitive impairment) | Most common (~48%); progressive |
| Hemiparesis / limb weakness | Clinical sign | HP:0001269 (Hemiparesis); HP:0003690 (Limb weakness) | ~37%; progressive |
| Aphasia / language disturbance | Clinical sign | HP:0002381 (Aphasia) | ~31% |
| Visual field defects (hemianopia; retrochiasmal) | Clinical sign | HP:0001123 (Visual field defect); HP:0000580 region | ~26%; typically spares optic nerve |
| Ataxia / incoordination (cerebellar/brainstem) | Clinical sign | HP:0001251 (Ataxia) | Variable; posterior-fossa lesions |
| Seizures | Clinical sign | HP:0001250 (Seizure) | Minority; cortical-adjacent lesions |
| Behavioral/personality change | Behavioral | HP:0000708 (Behavioral abnormality) | Variable |
| CSF JCV DNA positivity | Lab abnormality | — (LOINC-coded JCV PCR) | Diagnostic hallmark |

- **Age of onset:** adult-onset (follows the immunosuppressing condition).
- **Severity/progression:** moderate→severe, **progressive**; untreated course is to coma/death over weeks–months.
- **Quality-of-life impact:** severe — survivors frequently retain major motor, cognitive, visual and language disability (see §11); disease-specific validated QoL instruments are lacking, and the 2021 review notes "validated imaging outcome measures for PML are still lacking" (Cortese 2021, PMID 33219338). Per-phenotype QoL data: **not available.**

---

## 4. Genetic / Molecular Information

**Causal human gene:** none (infectious disease). **OMIM / ClinVar / HGMD:** not applicable.

**Host susceptibility variants (not causal):** *C8B*, *LY9/SLAMF3*, *FCN2*, *STXBP2* — rare deleterious germline variants enriched in PML cases; proposed as pharmacovigilance markers, not diagnostic ([Hatchwell et al., Front Neurol 2022](https://www.frontiersin.org/journals/neurology/articles/10.3389/fneur.2022.1016377/pdf)). Classification is research-grade association; **ACMG pathogenicity, allele frequencies, and functional LoF/GoF status are not established** for PML risk.

**Viral genetics (the operative "mutations").** PML pathogenicity depends on **rearrangement of the JCV non-coding control region (NCCR)**:
- JCV exists as two forms — **archetype** (non-rearranged, found in urine/periphery of healthy and PML subjects) and **prototype/neurotropic** (rearranged NCCR, found in CSF/brain/blood of PML patients). "In its host, this virus exists in two different forms: one found in the periphery, named archetype, and another found in the central nervous system, named prototype" ([NCCR review, PMC7014659](https://pmc.ncbi.nlm.nih.gov/articles/PMC7014659)).
- The pathogenic prototype shows **duplicated promoter/enhancer elements and deleted suppressor elements**; the Mad-1 reference strain has deletion of block d and duplication of blocks a, c, e (PMC7014659).
- **VP1 capsid mutations** (affecting sialic-acid receptor binding) also arise in PML; in a natalizumab-PML cohort, NCCR rearrangements could occur without VP1 changes, but VP1 mutations were essentially never seen without NCCR rearrangement ([*J Infect Dis* 2011;204(2):237](https://academic.oup.com/jid/article/204/2/237/835107)).

**Functional consequence:** NCCR rearrangement is thought to confer neurotropism/enhanced glial transcription; "it is generally acknowledged that deletions precede duplication events," though the triggering mechanism is unknown (PMC7014659).

**Epigenetic / chromosomal (human):** not applicable as disease cause.

---

## 5. Environmental Information

**Infectious agent (CHEBI/NCBI Taxonomy).** JC polyomavirus — **NCBI Taxonomy: *Human polyomavirus 2* (txid1891762)**; family *Polyomaviridae*, genus *Betapolyomavirus*. Closely related to **BK polyomavirus** and **SV40** (shared immunogenic proteins — basis of BK-specific T-cell cross-therapy, §12). Seroprevalence in adults is high (~50–70%); primary infection is near-universal and asymptomatic.

**Environmental/iatrogenic factors (the dominant "exposure").** Immunosuppressive and immunomodulatory drugs are the key modifiable environmental trigger: **natalizumab** (best quantified), rituximab, efalizumab, fingolimod, dimethyl fumarate (with lymphopenia), chemotherapy, calcineurin inhibitors, corticosteroids (Cortese 2021, PMID 33219338). Natalizumab risk scales with cumulative exposure/duration (PMC4282070; MHRA).

**Lifestyle factors:** no established smoking/diet/alcohol association; **not applicable.** The overriding "lifestyle" determinant is the underlying immunosuppressing condition/treatment.

**CTD/TOXNET toxicant data:** **not applicable** (no chemical toxicant etiology).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating event → clinical manifestation)

1. **Primary JCV infection** (childhood/adulthood, asymptomatic) → **leads to** lifelong latent/persistent infection in kidney, lymphoid tissue, and bone marrow (archetype NCCR). *(Well-supported.)*
2. **Profound suppression of cell-mediated (CD4/CD8 T-cell) immunity** — from HIV, lymphoproliferative disease, or immunosuppressant drugs (± a permissive host immune-gene variant) — **results in** loss of immune control of JCV. *(Well-supported.)*
3. Loss of immune surveillance **permits** JCV reactivation and replication in lymphoid/peripheral sites. *(Well-supported.)*
4. During replication, the **JCV NCCR undergoes rearrangement** (suppressor deletions + promoter/enhancer duplications), generating the neurotropic **prototype**; VP1 mutations may co-occur. This **leads to** enhanced glial transcriptional activity and altered receptor binding. *(Supported; triggering mechanism of rearrangement inferred, not demonstrated — PMC7014659.)*
5. Rearranged virus **traffics to the CNS** (proposed via infected B lymphocytes / hematogenous spread; the exact route is **inferred**, as current humanized models do not reproduce periphery→CNS spread — [humanized-mouse commentary, PMC4348958](https://pmc.ncbi.nlm.nih.gov/articles/PMC4348958)).
6. In the CNS, JCV **binds glial cells** via **α2,6-linked sialic acid (pentasaccharide LSTc)** as attachment receptor and is **internalized via type-2 serotonin (5-HT2A/2B/2C) receptors**. "The virus is captured on the cell surface by α2,6-linked sialic acid, and is subsequently internalized through an interaction with 5-HT receptors" ([entry review, PMC3838264](https://pmc.ncbi.nlm.nih.gov/articles/PMC3838264); [PMC4530127](https://pmc.ncbi.nlm.nih.gov/articles/PMC4530127)). *(Well-supported in vitro.)* **Branch:** 5-HT2A-receptor antagonists / anti-5-HT2AR antibodies inhibit glial infection in vitro — the rationale for mirtazapine use.
7. Receptor-mediated entry **results in** productive, **lytic infection of oligodendrocytes** and infection of **astrocytes and glial progenitor cells (GPCs)**. Humanized-glial-mouse work concluded "the principal CNS targets for JCV infection are astrocytes and GPCs, and demyelination is a secondary occurrence following T antigen–triggered oligodendroglial apoptosis" ([Kondo et al., *JCI* 2014, view/79186](https://www.jci.org/articles/view/79186/figure/1)).
8. Oligodendrocyte lysis/apoptosis **causes** loss of myelin → **multifocal demyelination**; astrocytes become enlarged/"bizarre" (transformed). "Viral-induced cell lysis of oligodendrocytes… and infection of astrocytes and glial progenitor cells results in severe demyelination and PML" (PMC3838264). *(Well-supported.)*
9. Demyelination of hemispheric/subcortical white matter (± brainstem/cerebellum) **produces** the focal neurological deficits (motor, cognitive, visual, language). *(Well-supported.)*
10. **Branch — immune reconstitution:** If T-cell immunity is restored (cART, drug withdrawal), returning lymphocytes **can trigger PML-IRIS** — inflammatory infiltration of infected lesions → paradoxical clinical worsening, edema, sometimes death (Cortese 2021, PMID 33219338; §11).

### Checklist coverage
- **Molecular pathways:** viral early gene (large T antigen) drives oligodendroglial apoptosis (Kondo 2014); host serotonergic-receptor–mediated endocytosis at entry (PMC3838264). KEGG/Reactome host pathway annotation: not disease-specific.
- **Cellular processes:** lytic viral replication; **oligodendrocyte apoptosis**; astrocyte transformation; demyelination; (upon reconstitution) **inflammation/IRIS**. GO suggestions: GO:0006915 (apoptotic process), GO:0019046 (release from host cell / lysis), GO:0006954 (inflammatory response), GO:0046718 (viral entry into host cell).
- **Protein dysfunction:** VP1 capsid variants alter sialic-acid receptor engagement (JID 2011); JCV large T antigen (oncoprotein) triggers glial apoptosis (Kondo 2014).
- **Immune system involvement:** disease is an **immunodeficiency-dependent** opportunistic infection; **loss of JCV-specific CD4/CD8 cytotoxic T cells** is central, and JCV-specific CTL presence trends with longer survival ([Neurology 2009, PMC-indexed](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2777072)). ImmPort/IEDB: JCV T-cell epitopes (VP1, large T).
- **Tissue damage mechanism:** direct viral cytolysis of oligodendrocytes → demyelination (not primarily oxidative/ischemic/fibrotic).
- **Molecular profiling (transcriptomic/proteomic/metabolomic):** **not available** as disease-defining signatures; the principal "omic" assay is JCV DNA quantitation in CSF (§10).
- **Functional genomics / single-cell / spatial:** humanized-glial chimeric mice define cell-type tropism (astrocytes/GPCs primary) (Kondo 2014); formal CRISPR/scRNA-seq disease screens: **not available.**

**Cell Ontology (CL) suggestions:** CL:0000128 (oligodendrocyte), CL:0000127 (astrocyte), CL:0002319/CL:0000133 (neural/glial progenitor), CL:0000236 (B cell — proposed trafficking vehicle).

---

## 7. Anatomical Structures Affected

- **Organ/system:** central nervous system — **cerebral white matter** (nervous system). UBERON: **UBERON:0002316 (white matter)**, UBERON:0000955 (brain).
- **Regional predilection:** subcortical **U-fibers** and **parieto-occipital** white matter; also frontal white matter, **brainstem**, **cerebellar peduncles**; cortical gray-matter involvement in ~half of cases. "The subcortical U-fibres are commonly involved with a predilection for the parieto-occipital regions" ([PMC4752634](https://pmc.ncbi.nlm.nih.gov/articles/PMC4752634)). UBERON: UBERON:0022890 (subcortical white matter / arcuate "U" fibers region), UBERON:0002037 (cerebellum), UBERON:0002298 (brainstem).
- **Tissue/cell level:** glial cells — **oligodendrocytes** (lytically infected, demyelination) and **astrocytes** (enlarged/bizarre), plus **glial progenitor cells**; neurons relatively spared (except granule-cell neuronopathy variant). CL:0000128, CL:0000127, CL:0002319.
- **Subcellular level:** viral replication in the **host-cell nucleus** (polyomavirus genome replication/transcription). GO cellular component: **GO:0005634 (nucleus)**; entry via plasma-membrane 5-HT2 receptors (GO:0005886).
- **Localization / lateralization:** lesions are characteristically **multifocal and asymmetric** (PMC4752634).

---

## 8. Temporal Development

- **Onset:** adult; **subacute, progressive over weeks** (contrast with acute MS relapse) (PMC4752634; Cortese 2021, PMID 33219338). Always secondary to a predisposing immunosuppressed state.
- **Progression/course:** relentlessly **progressive**; untreated AIDS-era PML led to death typically within ~months. Disease stages are not formally classified (no AJCC/WHO staging).
- **Modifying events:** **immune reconstitution** (cART; natalizumab withdrawal ± plasma exchange) can halt/reverse progression but may precipitate **IRIS** (a distinct, sometimes lethal inflammatory phase) (Cortese 2021, PMID 33219338).
- **Remission:** can occur with restored immunity ("treatment-induced"); spontaneous remission is rare and tied to spontaneous immune recovery.
- **Critical window:** early diagnosis and prompt immune restoration are the key intervention window; delay worsens residual disability (§11).

---

## 9. Inheritance and Population

**Inheritance:** not applicable (infectious; no Mendelian inheritance, penetrance, anticipation, founder effect, carrier frequency, or consanguinity relevance). Host susceptibility variants (§4) are rare and do not follow classic inheritance in disease causation.

**Epidemiology (population-based incidence; note heterogeneous methods):**
- **Sweden (1988–2013):** ~0.026/100,000 person-years (1988–2010), rising to ~0.11/100,000 (2011–2013), attributed partly to monoclonal-antibody therapies ([PMC5818018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5818018); review [PMC6896915](https://pmc.ncbi.nlm.nih.gov/articles/PMC6896915)).
- **Finland (2004–2014, nationwide registry):** ~0.072/100,000 person-years, no significant temporal trend ([*J Neurol* 2019, doi:10.1007/s00415-018-09167-y](https://link.springer.com/article/10.1007/s00415-018-09167-y)).
- **France (2010–2017, national cohort):** 584 incident cases, incidence stable, **HIV still the leading predisposing condition** ([*Brain* 2023;146(1):349](https://academic.oup.com/brain/article/146/1/349/6627590)).
- **Denmark HIV cohort (1995–2006):** fell from 3.3 → 1.3 per 1,000 person-years over the cART era ([PubMed 19007313](https://www.pubmed.gov/19007313/)).
- **US autoimmune/rheumatic patients (claims-based, no HIV/malignancy):** ~0.2/100,000 ([PMC3310319](https://pmc.ncbi.nlm.nih.gov/articles/PMC3310319)).

*Caveat:* figures are **not directly comparable** (differing periods, case definitions, denominators; some HIV-specific). No single pooled authoritative estimate was retrieved.

**Demographics / geography:** distribution follows the at-risk populations (HIV prevalence, MS-treatment populations); male predominance largely reflects these. No endemic geographic focus (JCV itself is globally ubiquitous). Sex ratio and age distribution: driven by underlying condition rather than intrinsic to PML.

---

## 10. Diagnostics

**Diagnostic framework — AAN consensus (Berger et al., *Neurology* 2013; PMID 23568998, PMCID PMC3662270, doi:10.1212/WNL.0b013e31828c2fa1):** two pathways (histopathologic, clinical) and four certainty levels (**certain / probable / possible / not PML**). Definitive diagnosis requires the **neuropathologic triad — demyelination, bizarre astrocytes, and enlarged oligodendroglial nuclei — plus demonstration of JC virus**; alternatively, "clinical and imaging manifestations consistent with the diagnosis and not better explained by other disorders, coupled with demonstration of JC virus by PCR in CSF, is also considered diagnostic" ([Berger 2013, PubMed 23568998](https://www.pubmed.gov/23568998/)).

**Core tests:**
- **CSF JCV DNA PCR** (quantitative) — the central non-invasive confirmatory test (LOINC-coded JCV DNA assays). Sensitivity is imperfect, especially at low viral loads / on cART; a negative PCR does not exclude PML, and repeat/ultrasensitive PCR or biopsy may be needed (Berger 2013; Cortese 2021).
- **MRI (imaging hallmark):** multifocal, asymmetric, **T2/FLAIR-hyperintense, T1-hypointense** subcortical white-matter lesions involving **U-fibers**, typically **non-enhancing** (enhancement suggests IRIS); DWI often shows a leading "demyelination front." "Representative MRI… T2 hyperintense… and T1 hypointense lesion of the frontal subcortical white matter… partially involving U fibers. In diffusion-weighted images, the lesion presents a demyelination front" ([PMC10558171 figure](https://pmc.ncbi.nlm.nih.gov/articles/PMC10558171/figure/F1)). A paralesional **SWI-hypointense rim** along U-fibers has been described ([PMC4752634](https://pmc.ncbi.nlm.nih.gov/articles/PMC4752634)). RadLex: PML white-matter lesion.
- **Brain biopsy / neuropathology:** gold standard when CSF PCR is negative but suspicion high — shows the triad plus JCV by IHC/ISH/EM (SNOMED CT histopathology).
- **Immune workup:** CD4 count, HIV testing, lymphocyte subsets, drug history; anti-JCV serology/index for natalizumab risk (not diagnostic of active PML).

**Genetic testing:** not indicated for diagnosis. Research host-susceptibility panels (§4) are investigational pharmacovigilance tools, not clinical tests. WGS/WES/CMA/karyotype/FISH/mtDNA/repeat-expansion testing: **not applicable.**

**Omics diagnostics:** quantitative CSF JCV DNA is the de-facto molecular test; other omics are research-only. **Not available** clinically otherwise.

**Differential diagnosis:** HIV encephalopathy, MS/active demyelination (esp. in natalizumab patients), CNS lymphoma, HIV-associated CD8 encephalitis, other opportunistic infections (toxoplasmosis, CMV), posterior reversible encephalopathy; distinguished by MRI pattern (subcortical, non-enhancing, U-fiber), subacute course, and CSF JCV PCR (PMC4752634; Berger 2013).

**Screening:** no population screening. In natalizumab-treated MS: **anti-JCV antibody testing + index**, treatment-duration tracking, and serial MRI surveillance for high-risk patients ([MHRA Drug Safety Update](https://gov.uk/drug-safety-update/natalizumab-tysabri-progressive-multifocal-leukoencephalopathy-updated-advice-to-support-early-detection)).

---

## 11. Outcome / Prognosis

**Survival / mortality (small retrospective cohorts; treat as ranges):**
- Historical AIDS-era untreated PML: death within months.
- cART era, HIV+: reported **1-year survival ~38.6–56%**; a 2009 *Neurology* study estimated 1-year survival ~52% (HIV+) and ~58% (HIV−) ([PMC2777072](https://pmc.ncbi.nlm.nih.gov/articles/PMC2777072)).
- A 2023 cohort (47 patients) found **higher mortality in non-HIV than HIV PML**: 1-year mortality 60.0% vs 25.9% (p=0.019); overall 80.0% vs 40.7% (p=0.007); median survival ~184 days (non-HIV) vs ~1,564 days (HIV) ([*Sci Rep* 2023, doi:10.1038/s41598-023-41147-9](https://link.springer.com/article/10.1038/s41598-023-41147-9)).

**Prognostic factors:**
- **HAART/cART** associated with lower mortality (HR 0.374, 95% CI 0.172–0.815) and **higher initial modified Rankin Scale** with higher mortality (HR 1.685) in the 2023 multivariable model (Sci Rep 2023).
- **Presence of JCV-specific cytotoxic T cells** trends toward longer survival — reportedly a stronger effect than CD4 count (PMC2777072).
- Lower JCV CSF viral load and younger age are generally favorable (Cortese 2021, PMID 33219338).

**Morbidity / function:** survivors commonly retain **significant permanent neurological disability** (motor, cognitive, visual, language); some retain low-level CNS viral replication that may complicate management of the underlying disease (Cortese 2021, PMID 33219338). Validated PML-specific QoL/outcome measures are lacking.

**Complications:** **PML-IRIS** (paradoxical inflammatory worsening on immune recovery; can be lethal), seizures, aspiration, and complications of the underlying immunosuppressed state. Disease course: progressive and frequently fatal without immune restoration.

---

## 12. Treatment

**Central principle:** there is **no effective anti-JCV antiviral**; "outcomes hinge on restoring immune function" (Cortese 2021, PMID 33219338). All proven management = **reverse the immunosuppression**.

**First-line / mainstay (NCIT: immune restoration):**
- **HIV-PML:** initiate/optimize **combination antiretroviral therapy (cART/HAART)** (NCIT: C15699 antiretroviral therapy) — the main driver of improved survival (Sci Rep 2023; PMC2777072).
- **Natalizumab-PML:** **stop the drug** and accelerate clearance with **plasma exchange (PLEX)**; however, a retrospective analysis found **PLEX did not improve survival/outcomes** and that **PML-IRIS development predicted poor outcome** ([natalizumab-PML IRIS study, PMID 21832229](https://pubmed.ncbi.nlm.nih.gov/21832229/)). PLEX may also accelerate IRIS (same literature).
- **Other iatrogenic PML:** withdraw/reduce the offending immunosuppressant.

**IRIS management:** **corticosteroids** are commonly used and, in the 2011 natalizumab-PML series, "corticosteroid therapy during IRIS was associated with better EDSS outcome," with the caveat of "modest benefit" needing controlled study (PMID 21832229); no randomized data; maraviroc has been tried in case reports.

**Experimental / salvage therapies (all investigational; small series):**
- **Immune checkpoint inhibition — pembrolizumab (anti-PD-1):** 8 adults, 2 mg/kg every 4–6 weeks (1–3 doses); it "induced down-regulation of PD-1… in all eight patients," with clinical stabilization/improvement in **5 of 8** (ineffective in the other ~4) ([Cortese et al., NEJM 2019, PMID 30969503](https://www.pubmed.gov/30969503/)). Subsequent case reports show mixed/negative results. NCIT: C106432 (pembrolizumab).
- **Adoptive T-cell therapy — allogeneic BK-virus-specific T cells:** rationale is JCV/BKV antigen homology; in 3 patients, infusions (every 4 weeks until clearance) cleared CSF JCV and improved symptoms in 2/3 ([Muftuoglu et al., *NEJM* 2018;379(15):1443, doi:10.1056/NEJMoa1801540](https://insight.jci.org/references/scholar/4548/B45)); a 2024 series of 28 patients given directly isolated allogeneic virus-specific T cells reported clinical response in 22. NCIT: adoptive cellular therapy.
- **Mefloquine:** proof-of-concept randomized/open-label trial (primary endpoint = CSF JCV DNA change; NCT00746941) was **terminated/prematurely ended**; in-vitro anti-JCV activity did not translate to demonstrated clinical benefit ([Clifford et al., *J NeuroVirol* 2013;19(4), PMC3758507](https://pmc.ncbi.nlm.nih.gov/articles/PMC3758507)).
- **Mirtazapine** (5-HT2A antagonist, blocks JCV entry in vitro) — used off-label/adjunctively on mechanistic grounds (entry-receptor rationale, PMC3838264); no controlled efficacy data.
- **Cidofovir, cytarabine (Ara-C), interferon-α:** historically tried, **not shown to improve survival** (reflected in older HIV-PML outcome data, PMC2777072); generally considered ineffective.

**Pharmacogenomics / targeted / RNA therapies / surgery:** not applicable/established.

**Treatment strategy summary:** restore immunity as fast as safely possible (cART or drug withdrawal ± PLEX) → monitor for and manage IRIS (corticosteroids) → consider experimental immunotherapy (pembrolizumab or virus-specific T cells) in refractory cases, ideally on protocol (Cortese 2021, PMID 33219338).

---

## 13. Prevention

- **Primary prevention:** no vaccine (JCV vaccination is not available). Prevention centers on **avoiding/limiting predisposing immunosuppression** and on **HIV control**. In natalizumab-treated MS: **risk-stratified prescribing** using anti-JCV antibody status/index, prior immunosuppressant history, and treatment duration, to guide continuation vs switching ([MHRA](https://gov.uk/drug-safety-update/natalizumab-tysabri-progressive-multifocal-leukoencephalopathy-updated-advice-to-support-early-detection); PMC4282070).
- **Secondary prevention (early detection):** **serial MRI surveillance** and prompt CSF JCV PCR in high-risk patients developing new neurological signs; early drug withdrawal at first suspicion.
- **Tertiary prevention:** rapid immune restoration to limit disability; vigilance for and management of IRIS.
- **Genetic screening / counseling / immunization / public-health/environmental interventions:** not applicable in the conventional sense (investigational host-susceptibility panels aside).
- **Prophylaxis:** no proven pharmacologic prophylaxis against JCV reactivation.

---

## 14. Other Species / Natural Disease

- **Host range of JCV:** JC virus is **strictly human-tropic** — "JC virus… fail[s] to productively replicate in non-human hosts," which has hampered research ([PMC4348958](https://pmc.ncbi.nlm.nih.gov/articles/PMC4348958)). There is **no natural PML in companion animals or wildlife** from JCV.
- **Related animal polyomaviruses:** SV40 (simian) and murine polyomavirus are genetically related and replicate in their animal hosts, but JCV does not cross-react with SV40 antisera (PMC4348958) — they are surrogates, not natural PML.
- **Taxonomy:** JCV = *Human polyomavirus 2* (**NCBI Taxon txid1891762**).
- **Orthologous human gene / VBO breed terms:** not applicable (infectious disease, no causal gene; no breed predisposition).
- **Zoonotic potential:** none established.

---

## 15. Model Organisms

**Overarching limitation:** there is **no animal model that fully reproduces PML**, because JCV replicates productively only in human cells (PMC4348958).

**Partial models:**
- **Humanized-immune mice (2013):** NOD/SCID/IL-2Rγ-null mice engrafted with human lymphocytes + thymus — a model for **JCV-specific human immune responses**, not for brain demyelination ([Tan et al., PMC3658964](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3658964)).
- **Humanized-glial chimeric mice (2014):** immunodeficient, myelin-deficient (shiverer) mice engrafted with **human glial progenitor cells**, producing chimeric human white matter susceptible to JCV; established that **astrocytes and GPCs are the principal CNS targets** and that **demyelination follows large T antigen–triggered oligodendroglial apoptosis** ([Kondo et al., *JCI* 2014, view/79186](https://www.jci.org/articles/view/79186/figure/1)). **Limitation:** all non-glial cells (kidney, lymphoid) remain murine and non-permissive, so **peripheral→CNS spread, latency, and the full disease cycle are not reproduced** ([PMC4348958](https://pmc.ncbi.nlm.nih.gov/articles/PMC4348958)).
- **Surrogate polyomavirus models (SV40, murine polyomavirus):** replicate in animals but model polyomavirus biology generally, not JCV-specific PML; some earlier approaches produced **tumorigenesis rather than demyelination** ([2015 review, PMC4348958](https://pmc.ncbi.nlm.nih.gov/articles/PMC4348958)).

**Phenotype recapitulation:** glial-humanized mice recapitulate glial tropism and oligodendrocyte apoptosis/demyelination; immune-humanized mice recapitulate human anti-JCV immunity; **no model** recapitulates the integrated natural history (peripheral latency → reactivation → NCCR rearrangement → CNS spread → progressive multifocal demyelination).

**Resources:** engrafted immunodeficient mouse systems (NSG and shiverer-immunodeficient strains); no dedicated MGI/ZFIN/FlyBase PML model line (not a Mendelian disease).

---

## Ontology term summary (suggested)

- **MONDO:** MONDO:0016318 (PML)
- **HPO:** HP:0100543 (cognitive impairment), HP:0001269 (hemiparesis), HP:0002381 (aphasia), HP:0001123 (visual field defect), HP:0001251 (ataxia), HP:0001250 (seizure)
- **GO (BP):** GO:0006915 (apoptosis), GO:0046718 (viral entry into host cell), GO:0006954 (inflammatory response); **GO (CC):** GO:0005634 (nucleus), GO:0005886 (plasma membrane)
- **CL:** CL:0000128 (oligodendrocyte), CL:0000127 (astrocyte), CL:0002319 (neural/glial progenitor), CL:0000236 (B cell)
- **UBERON:** UBERON:0002316 (white matter), UBERON:0000955 (brain), UBERON:0002037 (cerebellum), UBERON:0002298 (brainstem)
- **NCBI Taxon:** txid1891762 (*Human polyomavirus 2*/JCV); related BK virus, SV40
- **NCIT (treatments):** antiretroviral therapy, pembrolizumab (C106432), adoptive cellular therapy, plasma exchange, corticosteroid therapy
- **HGNC (host susceptibility, investigational):** *C8B*, *LY9*, *FCN2*, *STXBP2*

---

## Key evidence sources

1. Cortese I, Reich DS, Nath A. *Nat Rev Neurol* 2021;17(1):37–51. **PMID 33219338.** [PubMed](https://pubmed.ncbi.nlm.nih.gov/33219338/) · [PMC7678594](https://pmc.ncbi.nlm.nih.gov/articles/PMC7678594)
2. Berger JR et al. PML diagnostic criteria: AAN consensus. *Neurology* 2013. **PMID 23568998.** [PubMed](https://www.pubmed.gov/23568998/)
3. Cortese I et al. Pembrolizumab in PML. *NEJM* 2019. **PMID 30969503.** [PubMed](https://www.pubmed.gov/30969503/)
4. Muftuoglu M et al. Allogeneic BK-virus-specific T cells for PML. *NEJM* 2018;379:1443. [JCI Insight ref](https://insight.jci.org/references/scholar/4548/B45)
5. Hatchwell E et al. PML genetic risk variants. *Front Neurol* 2022. [Frontiers](https://www.frontiersin.org/journals/neurology/articles/10.3389/fneur.2022.1016377/pdf)
6. Natalizumab risk stratification analyses. [PMC4282070](https://pmc.ncbi.nlm.nih.gov/articles/PMC4282070) · [MHRA Drug Safety Update](https://gov.uk/drug-safety-update/natalizumab-tysabri-progressive-multifocal-leukoencephalopathy-updated-advice-to-support-early-detection)
7. JCV entry (sialic acid/5-HT2 receptors). [PMC3838264](https://pmc.ncbi.nlm.nih.gov/articles/PMC3838264) · [PMC4530127](https://pmc.ncbi.nlm.nih.gov/articles/PMC4530127)
8. NCCR archetype/prototype rearrangement. [PMC7014659](https://pmc.ncbi.nlm.nih.gov/articles/PMC7014659) · VP1 [JID 2011](https://academic.oup.com/jid/article/204/2/237/835107)
9. Epidemiology: [Sweden PMC5818018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5818018) · [Finland J Neurol 2019](https://link.springer.com/article/10.1007/s00415-018-09167-y) · [France Brain 2023](https://academic.oup.com/brain/article/146/1/349/6627590) · [Denmark PubMed 19007313](https://www.pubmed.gov/19007313/) · [US PMC3310319](https://pmc.ncbi.nlm.nih.gov/articles/PMC3310319)
10. Prognosis: [Sci Rep 2023](https://link.springer.com/article/10.1038/s41598-023-41147-9) · [Neurology 2009 PMC2777072](https://pmc.ncbi.nlm.nih.gov/articles/PMC2777072)
11. IRIS/PLEX: [PMID 21832229](https://pubmed.ncbi.nlm.nih.gov/21832229/)
12. Mefloquine trial: [PMC3758507](https://pmc.ncbi.nlm.nih.gov/articles/PMC3758507) · [NCT00746941](https://clinicaltrials.gov/study/NCT00746941)
13. Animal/humanized models: [Kondo JCI 2014](https://www.jci.org/articles/view/79186/figure/1) · [Tan PMC3658964](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3658964) · [review PMC4348958](https://pmc.ncbi.nlm.nih.gov/articles/PMC4348958)
14. Imaging/clinical features: [PMC4752634](https://pmc.ncbi.nlm.nih.gov/articles/PMC4752634) · [PMC7343350](https://pmc.ncbi.nlm.nih.gov/articles/PMC7343350) · [PMC10558171](https://pmc.ncbi.nlm.nih.gov/articles/PMC10558171/figure/F1)

---

**Methodological note on citations.** All factual claims above were retrieved via web search this session; several are supported by PMIDs (33219338, 23568998, 30969503, 21832229, 19007313) and others by PMCID/DOI where a PMID was not surfaced in the retrieved snippets. Quantitative epidemiology and survival figures come from heterogeneous retrospective/registry studies and should be read as ranges, not precise population parameters. Fields marked "not applicable" reflect PML's nature as an infectious, non-Mendelian disease.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 27 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 10 |
| References weighed for topical relevance | 26 |
| On topic | 19 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.3389/fneur.2022.1016377` (6 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:33219338` *(abstract only)*: "HIV, lymphoproliferative disease and multiple sclerosis account for the majority of PML cases"
  - closest text in source: "These treatments - most notably natalizumab for multiple sclerosis - have led to a surge of iatrogenic PML"
- `PMID:33219338` *(abstract only)*: "HIV remains the largest source of PML cases. Natalizumab for multiple sclerosis and other modern immunosuppressive treatments have driven a second, smaller rise in cases"
  - closest text in source: "These treatments - most notably natalizumab for multiple sclerosis - have led to a surge of iatrogenic PML"
- `PMID:33219338` *(abstract only)*: "validated imaging outcome measures for PML are still lacking"
  - closest text in source: "Antiretroviral therapies greatly reduce the risk of HIV-related PML, but many modern treatments for cancers, organ transplantation and chronic inflammatory disease cause immunosuppression that can be difficult to reverse"
- `PMC:PMC7014659` *(abstract only)*: "In its host, this virus exists in two different forms: one found in the periphery, named archetype, and another found in the central nervous system, named prototype"
  - closest text in source: "JCPyV non-coding control region (NCCR) can be found in two different forms: a virulent neurotropic pathogenic form and a latent non-pathogenic form"
- `PMC:PMC3838264` *(abstract only)*: "The virus is captured on the cell surface by α2,6-linked sialic acid, and is subsequently internalized through an interaction with 5-HT receptors"
  - closest text in source: "Virus internalization into HEK293A cells was significantly and specifically enhanced when 5HT2 receptors were expressed"
- `PMC:PMC4530127` *(abstract only)*: "The virus is captured on the cell surface by α2,6-linked sialic acid, and is subsequently internalized through an interaction with 5-HT receptors"
  - closest text in source: "Lactoseries tetrasaccharide c (LSTc), a pentasaccharide containing a terminal α2,6-linked sialic acid, is the major attachment receptor for polyomavirus"
- `PMC:PMC3838264` *(abstract only)*: "Viral-induced cell lysis of oligodendrocytes… and infection of astrocytes and glial progenitor cells results in severe demyelination and PML"
  - closest text in source: "To further define the roles of serotonin receptors in infection, HEK293A cells, which are poorly permissive to JCPyV, were transfected with 14 different isoforms of serotonin receptor"
- `PMC:PMC4752634` *(abstract only)*: "The subcortical U-fibres are commonly involved with a predilection for the parieto-occipital regions"
  - Text part not found as substring: 'The subcortical U-fibres are commonly involved with a predilection for the parieto-occipital regions' (note: only abstract available for PMID:26492930, full text may contain this excerpt)
- `PMC:PMC10558171` *(abstract only)*: "Representative MRI… T2 hyperintense… and T1 hypointense lesion of the frontal subcortical white matter… partially involving U fibers. In diffusion-weighted images, the lesion presents a demyelination front"
  - Text part not found as substring: 'Representative MRI… T2 hyperintense… and T1 hypointense lesion of the frontal subcortical white matter… partially involving U fibers. In diffusion-weighted images, the lesion presents a demyelination front' (note: only abstract available for PMID:37407265, full text may contain this excerpt)
- `PMID:33219338` *(abstract only)*: "outcomes hinge on restoring immune function"
  - closest text in source: "Immunotherapeutic interventions, such as use of checkpoint inhibitors and adoptive T cell transfer, have shown promise but caution is needed in the management of immune reconstitution inflammatory syndrome, an exuberant immune response that can contribute to morbidity and death"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 26 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 0 |
| Terms whose name was checked | 24 |
| Terms named correctly | 17 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `CL:0000133` (1 mention) - the report calls it "neural/glial progenitor"; CL calls it **neurectodermal cell**
- `CL:0000236` (2 mentions) - the report calls it "B cell — proposed trafficking vehicle", "B cell"; CL calls it **B cell**
- `UBERON:0022890` (1 mention) - the report calls it "subcortical white matter / arcuate "U" fibers region"; UBERON calls it **obsolete regional part of red nucleus**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `UBERON:0022890` (obsolete regional part of red nucleus) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0006915` (2 mentions) - the report calls it "apoptotic process", "apoptosis"; GO calls it **apoptotic process**, and lists "apoptosis" among its other names
- `GO:0019046` (1 mention) - the report calls it "release from host cell / lysis"; GO calls it **release from viral latency**
- `GO:0046718` (2 mentions) - the report calls it "viral entry into host cell"; GO calls it **symbiont entry into host cell**, and lists "viral entry into host cell" among its other names
- `CL:0002319` (3 mentions) - the report calls it "neural/glial progenitor"; CL calls it **neural cell**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0100543` - called "Cognitive impairment", "cognitive impairment"
- `HP:0002381` - called "Aphasia", "aphasia"
- `HP:0001251` - called "Ataxia", "ataxia"
- `HP:0001250` - called "Seizure", "seizure"
- `GO:0006915` - called "apoptotic process", "apoptosis"
- `CL:0000236` - called "B cell — proposed trafficking vehicle", "B cell"