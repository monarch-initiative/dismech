---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T01:03:45.375890'
end_time: '2026-12-04T01:07:04.337299'
duration_seconds: 198.96
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mitochondrial DNA Depletion Syndrome 11
  mondo_id: MONDO:0014039
  category: Mendelian
  causal_genes: MGME1
  omim_id: OMIM:615084
  synonyms: mitochondrial DNA depletion syndrome type 11; MGME1 mitochondrial DNA
    depletion syndrome; PEO-myopathy-emaciation syndrome; mitochondrial DNA depletion
    syndrome caused by mutation in MGME1; mitochondrial DNA maintenance syndrome due
    to MGME1 deficiency; mtDNA maintenance syndrome due to MGME1 deficiency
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
  web_search_requests: 24
  num_turns: 31
  total_cost_usd: 1.2266948699999998
  session_id: 87362b35-2d87-45b9-8649-12f576c097c1
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 39
  retrieval_calls: 37
  assistant_text_blocks: 3
citation_count: 16
reference_validation:
  total_references: 17
  verified: 11
  not_found: 0
  unverifiable: 6
  confabulation_rate: 0.0
  relevance_assessed: 11
  on_topic: 7
  validator_version: 0.8.0
term_validation:
  total_terms: 52
  verified: 42
  not_found: 1
  obsolete: 2
  unverifiable: 7
  confabulation_rate: 0.022
  labels_checked: 21
  labels_matching: 6
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: HP:0007716
    reported_labels:
    - white retinal flecks; nearest term
    ontology_label: Uveal melanoma
  - term_id: HP:0012260
    reported_labels:
    - approximate
    ontology_label: Abnormal central microtubular pair morphology of respiratory motile
      cilia
  labels_variant: 13
  unresolved_terms:
  - UBERON:0011223
  obsolete_terms:
  - term_id: GO:0000002
    ontology_label: obsolete mitochondrial genome maintenance
  - term_id: GO:0000738
    ontology_label: obsolete DNA catabolic process, exonucleolytic
    replaced_by: GO:0006308
  service_unreachable: 7
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mitochondrial DNA Depletion Syndrome 11
- **MONDO ID:** MONDO:0014039 (if available)
- **Causal gene(s):** MGME1
- **OMIM:** OMIM:615084
- **Synonyms:** mitochondrial DNA depletion syndrome type 11; MGME1 mitochondrial DNA depletion syndrome; PEO-myopathy-emaciation syndrome; mitochondrial DNA depletion syndrome caused by mutation in MGME1; mitochondrial DNA maintenance syndrome due to MGME1 deficiency; mtDNA maintenance syndrome due to MGME1 deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mitochondrial DNA Depletion Syndrome 11** covering all of the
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

Status: I've found the key MGME1 papers. Next I'm reading the main ones (the original patients, mechanism, mouse models and case reports) to pull out quotes and PMIDs.

None of the full-text fetches worked, so I'll build the report from targeted search results instead.

Status: searching is done. I'm now writing the report from what I could retrieve. Full-text pages were blocked, so the report draws on abstracts, OMIM, GARD and indexing records.

# Mitochondrial DNA Depletion Syndrome 11 (MTDPS11; MGME1-related): Research Report

**Scope and limits.** This report covers MONDO:0014039 / OMIM #615084. The disease is caused by **biallelic loss-of-function variants in *MGME1*** (mitochondrial genome maintenance exonuclease 1; formerly *C20orf72*/"Ddk1"; OMIM *615076; chromosome 20p11.23).

Direct full-text fetching from PubMed, PMC, Springer and Frontiers was blocked in this session. Everything below therefore comes from abstracts, OMIM pages, GARD/Orphanet mirrors and bibliographic records seen in search results. Exact abstract quotes are given only where the search tool returned verbatim text. Per-patient tables from the primary papers could not be checked, and the gaps are flagged in each section.

---

## 1. Disease Information

**Overview.** MTDPS11 is a very rare autosomal recessive disorder of mtDNA maintenance caused by MGME1 deficiency.
- The founding paper is Kornblum et al. 2013, *Nat Genet* 45:214–219, **PMID 23313956**, PMC3678843. It reported homozygous *MGME1* mutations in affected people from three families. They had "a mitochondrial syndrome characterized by external ophthalmoplegia, emaciation and respiratory failure", and muscle biopsies "showed mtDNA depletion and multiple mtDNA deletions" (https://www.nature.com/articles/ng.2501).
- OMIM describes the phenotype: "The phenotype was somewhat variable, but common features included ptosis, progressive external ophthalmoplegia (PEO), muscle weakness and atrophy, severe emaciation, and respiratory insufficiency due to muscle weakness" (https://omim.org/entry/615084).
- GARD describes it as "a rare mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies" (https://rarediseases.info.nih.gov/assets/singles/17517.json).

**Identifiers**

| Resource | ID |
|---|---|
| OMIM (phenotype) | #615084 (MTDPS11) |
| OMIM (gene) | *615076 (*MGME1*) |
| MONDO | MONDO:0014039 |
| Orphanet | ORPHA:352447, taken from the GARD mirror; the official Orphanet name was not confirmed on orpha.net |
| MedGen / UMLS | C3554462 (https://www.ncbi.nlm.nih.gov/medgen/767376) |
| NCBI GTR gene | 92667 |
| ICD-10 / ICD-11 / MeSH | No disease-specific code was retrieved. Generic mitochondrial-disease codes would apply (e.g., ICD-10 E88.4x); not verified |

**Synonyms:** MTDPS11; mtDNA maintenance syndrome due to MGME1 deficiency; progressive external ophthalmoplegia–myopathy–emaciation syndrome; MGME1 mitochondrial DNA depletion syndrome (GARD).

**Data source type:** The data are aggregated at disease level from fewer than about 15 published individual case descriptions (case reports and small family series). No EHR or registry cohorts exist.

## 2. Etiology

- **Cause:** The cause is genetic. Biallelic *MGME1* loss of function impairs processing of mtDNA replication intermediates, which leads to mtDNA depletion and multiple deletions in post-mitotic tissue (PMID 23313956; PMID 24986917).
- **Genetic risk factors:** The only known factors are homozygous or compound-heterozygous pathogenic *MGME1* alleles. Most reported families were consanguineous or homozygous; see Section 9.
- **Modifier genes:** None have been established in humans. In cell and mouse work, combined loss of MGME1 and POLG 3′→5′ exonuclease activity "could not maintain mtDNA". This means POLG exonuclease function partly compensates for MGME1 loss and is a plausible modifier (Gonzalez et al. 2024, *J Biol Chem* 300:107128, **PMID 38432635**). This is model data only.
- **Environmental risk, protective factors and gene–environment interactions:** None have been reported. In the mouse, ageing combined with Mgme1 loss leads to inflammatory kidney disease. Linked nucleotide-pool and ribonucleotide-incorporation mechanisms are discussed in Section 6.

## 3. Phenotypes

Frequencies are qualitative because of the small numbers. The figure of "seven reported cases" up to 2023 is from PMID 37429773. Sources are OMIM #615084 and its clinical synopsis, PMID 23313956, PMID 28711739, PMID 37429773 and PMID 41508548.

| Phenotype | Suggested HPO | Onset / course | Frequency (qualitative) |
|---|---|---|---|
| Progressive external ophthalmoplegia | HP:0000590 | Childhood to adult; slowly progressive | Core feature; most patients |
| Ptosis | HP:0000508 | From about 11 years in one case (PMID 37429773) | Most |
| Proximal or generalized muscle weakness / myopathy | HP:0001324 / HP:0003198 | Progressive | Most |
| Muscle atrophy | HP:0003202 | Progressive | Common |
| Severe emaciation / low body weight | HP:0004326 (cachexia) / HP:0004325 | Progressive | Common in the original families |
| Respiratory insufficiency from muscle weakness | HP:0002093 / HP:0002747 | Late; often life-threatening | Common in the original families |
| Exercise intolerance | HP:0003546 | — | Listed in OMIM |
| Dilated cardiomyopathy | HP:0001644 | Young adult (death at 25 years in one Kornblum patient; heart transplant in a Turkish sibling) | Occasional |
| Spinal deformity / scoliosis | HP:0002650 | — | Variable (OMIM; Turkish siblings) |
| Intellectual disability / learning difficulty | HP:0001249 | Childhood | Occasional |
| Cerebellar ataxia | HP:0001251 | Early childhood (PMID 28711739) | Occasional |
| Cerebellar atrophy on MRI | HP:0001272 | — | Reported in PMID 28711739 and 37429773 |
| Microcephaly | HP:0000252 | Congenital or early | One case (PMID 28711739) |
| Speech delay | HP:0000750 | Childhood | One case |
| Fundus albipunctatus | HP:0007716 (white retinal flecks; nearest term) | Childhood | One case |
| Frequent falls | HP:0002359 | — | One case (PMID 37429773) |
| Gastrointestinal symptoms | HP:0011024 | — | Turkish siblings (PMID 41508548) |
| Renal colic | (HP:0100518 nephrolithiasis, approximate) | — | Listed by GARD; primary source not identified |
| Ragged-red fibres on muscle biopsy | HP:0003200 | — | All six original patients |
| COX-negative fibres | HP:0003688 | — | All six original patients |
| mtDNA depletion in muscle | HP:0012260 (approximate) | — | Original families |
| Multiple mtDNA deletions in muscle | HP:0003689 | — | Original families |

**Quality of life:** No EQ-5D, SF-36 or disease-specific QoL data were found. The likely main drivers are the ocular, motor and respiratory features, emaciation and, where present, cardiac failure; this is an inference.

## 4. Genetic / Molecular Information

- **Gene:** *MGME1* (HGNC symbol MGME1; HGNC ID not retrieved in this session), OMIM *615076, 20p11.23. It encodes a mitochondrial RecB-type exonuclease of the PD-(D/E)XK superfamily (PMID 23313956).

**Reported variants**

| Variant | Zygosity / population | Class | Source |
|---|---|---|---|
| c.456G>A, p.Trp152* | Homozygous; Lebanese and Italian families. CAGS records 3 Lebanese sibling deaths | Nonsense, LoF | OMIM 615076.0001; PMID 23313956 |
| c.698A>G, p.Tyr233Cys | Homozygous; German woman with adult onset; conserved residue | Missense | OMIM 615076.0002 |
| c.359del, p.Pro120Leufs*2 (NM_052865.2) | Homozygous; Indian child | Frameshift, predicted to cause NMD | PMID 28711739 (Hebbar et al. 2017, *Eur J Med Genet*) |
| c.862C>T, p.Gln288* | Homozygous; 40-year-old woman | Nonsense, novel | PMID 37429773 (*Neuromuscul Disord* 2023) |
| c.818T>A, p.Val273Glu (NM_052865.4) | Homozygous; Turkish siblings | Missense, **VUS** | PMID 41508548 (Acikgoz et al., *Am J Med Genet A* 2026; 200:1128–1133) |
| c.589_590del, p.Asp197* | Homozygous (LOVD record) | Frameshift / nonsense | LOVD #0000130266 |
| c.820G>A, p.Ala274Thr | Homozygous; 5 individuals from unrelated South Indian families | Missense | **Preprint, not peer-reviewed** (Sciety/bioRxiv, 2026) |

- **Classification:** ClinVar lists pathogenic submissions for the MONDO condition, including from Kasturba Medical College (ClinVar Miner). I could not retrieve per-variant ACMG classifications. The authors state p.Val273Glu remains a VUS.
- **Allele frequencies (gnomAD):** Not retrieved.
- **Origin:** All variants are germline. No somatic role is known.
- **Functional consequence:** Loss of function. Notably, Trp152 (the site of the founder nonsense allele) forms part of the aromatic "pin" (Trp152/Phe173) needed for duplex unwinding and flap cleavage (Yang et al. 2018, *NAR* 46:11075, PMC6237815; PDB 5ZYT–5ZYW).
- **Epigenetics and chromosomal abnormalities:** None are reported. Not applicable.

## 5. Environmental Information

No environmental, lifestyle or infectious factors are known. This is a monogenic disorder. General mitochondrial-disease cautions, such as avoiding mitochondrially toxic drugs, apply by extrapolation but were not sourced specifically for MGME1.

## 6. Mechanism / Pathophysiology

**Causal chain**
1. Biallelic *MGME1* LoF variants (germline) **result in** absent or nonfunctional MGME1. This is demonstrated for nonsense and frameshift alleles; for missense alleles it is inferred.
2. Loss of the MGME1 single-strand-preferring, end-dependent DNase ("requires free ends… does not degrade circular substrates"; Szczesny et al. 2013, *NAR* 41:3144, PMC3597694) **leads to** failure to process 5′ flaps of nascent mtDNA into ligatable nicks. In vitro, MGME1 acts with POLγ, and ligation in a coupled assay required MGME1 (Uhler et al. 2016, *NAR* 44:5861, PMC4937333).
3. Failed 5′-end processing **results in** accumulation of elongated 7S DNA, replication stalling and replication intermediates (PMID 23313956; PMID 24986917).
4. Replication stalling and breakage at fragile sites **lead to** a persistent 11-kb linear mtDNA fragment spanning the major arc, plus duplications and rearrangements (PMID 24986917). In mouse heart they also lead to D-loop-proximal and roughly 100-bp duplications (PMID 38432635).
5. These events **result in** mtDNA depletion and clonal expansion of multiple deletions in post-mitotic tissue. This is shown in patient muscle and in mouse tissues (PMID 23313956; PMID 29572490). Patient fibroblasts also fail to repopulate mtDNA after chemically induced depletion (PMID 23313956).
6. Deletions and depletion **lead to** mosaic OXPHOS deficiency, seen as COX-negative and ragged-red fibres.
7. **Branch A (muscle):** OXPHOS failure in extraocular, skeletal and respiratory muscle **leads to** PEO, ptosis, myopathy and respiratory insufficiency. Emaciation is also seen; its mechanism is inferred.
8. **Branch B (heart and CNS):** OXPHOS failure in cardiomyocytes and cerebellar neurons **leads to** dilated cardiomyopathy, ataxia and cerebellar atrophy. This is inferred from phenotype co-occurrence.
9. **Branch C (inflammation; demonstrated in mouse only):** In Mgme1⁻/⁻ mice, mtDNA instability **leads to** release of mtDNA into the cytosol and activation of cGAS–STING. The result is an interferon-stimulated gene response, inflammatory kidney disease, glomerular dysfunction, fibrosis and nephrotic syndrome (Milenkovic et al. 2022, *PLoS Genet*, **PMID 35533204**). The ISG response in kidney was blunted when STING was also lost (Clausen et al. 2025, *Nature*, DOI 10.1038/s41586-025-09541-7, PMC12629987). That study links ribonucleotide incorporation into mtDNA to this inflammation. Whether this happens in human patients is unknown.

**Protein and structure**
- The protein is a metal-dependent DNase with two-cation-assisted catalysis and no RNase activity (PMC6237815).
- MGME1 is "a rigid DNA clamp equipped with a single-strand (ss)-selective arch", in which the arch acts as a ruler for the cleavage site (Mao et al. 2024, *NAR* 52:4067, **PMID 38471810**; PDB 8XA9).
- MGME1 interacts with POLG (PolgA) and is proposed to be part of the replisome (PMID 24986917).

**Suggested GO terms:** mitochondrial DNA replication (GO:0006264); mitochondrial genome maintenance (GO:0000002); DNA catabolic process, exonucleolytic (GO:0000738); 5′-flap endonuclease activity (GO:0017108); single-stranded DNA exodeoxyribonuclease activity (GO:0008297); cGAS/STING signaling pathway (GO:0140896); type I interferon-mediated signaling (GO:0060337).

**Suggested CL terms:** skeletal muscle fiber (CL:0008002); cardiac muscle cell (CL:0000746); cerebellar Purkinje cell (CL:0000121; inferred); kidney glomerular podocyte (CL:0000653; mouse); fibroblast (CL:0000057; patient cell model).

**Omics:** A ProteomeXchange dataset PXD009138 accompanies the mouse paper (PMID 29572490). No human transcriptomic, single-cell or CRISPR-screen data specific to MTDPS11 were found.

## 7. Anatomical Structures Affected

- **Primary:** extraocular muscles (UBERON:0001601); levator palpebrae superioris (UBERON:0011223); skeletal musculature (UBERON:0001134); respiratory muscles such as the diaphragm (UBERON:0001103).
- **Secondary:** heart and myocardium (UBERON:0002349); cerebellum (UBERON:0002037); retina (UBERON:0000966, fundus albipunctatus); vertebral column (UBERON:0001130); GI tract.
- **Mouse only:** kidney glomerulus (UBERON:0000074); lens and retina (weight loss, cataract and retinopathy reported in aged knockouts).
- **Subcellular:** mitochondrion (GO:0005739); mitochondrial nucleoid (GO:0042645); mitochondrial matrix (GO:0005759); cytosol, for released mtDNA in the mouse (GO:0005829).
- **Laterality:** Ptosis and PEO are bilateral.

## 8. Temporal Development

- **Onset:** Ranges from early childhood (ataxia and microcephaly case, PMID 28711739) to childhood or adolescence (ptosis at 11 years, PMID 37429773) and adulthood (German Y233C case, OMIM). Onset is insidious.
- **Course:** Chronic, slowly progressive, lifelong. No remission has been reported. Respiratory or cardiac failure may occur in young adulthood (death at 25 years from DCM, OMIM).
- **No formal staging exists.** The critical window for intervention is surveillance for respiratory and cardiac decline; this is an inference.

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive (OMIM; GARD).
- **Prevalence:** Unknown. Fewer than about 15 published patients are known; Orphanet-type classification would be fewer than 1 in 1,000,000 (inferred).
- **Penetrance:** Presumed complete for biallelic LoF. **Expressivity is variable**, including within one family (Turkish siblings, PMID 41508548).
- **Anticipation and germline mosaicism:** Not reported.
- **Founder effect:** c.456G>A was found in families of both Lebanese and Italian origin (PMID 23313956). Whether this reflects a shared haplotype was not established in the sources I retrieved. A possible South Indian recurrent allele, c.820G>A, is reported only in a preprint.
- **Consanguinity:** All reported genotypes are homozygous, which is consistent with consanguinity or endogamy.
- **Carrier frequency:** Not retrieved.
- **Ethnicities reported:** Lebanese, Italian, German, Indian, Turkish, plus the 2023 case.
- **Sex ratio:** Both sexes are affected.

## 10. Diagnostics

- **Muscle biopsy:** COX-negative and ragged-red fibres. Southern blot or long-range PCR shows multiple deletions, and qPCR shows mtDNA depletion (PMID 23313956). Atypical findings are the linear 11-kb fragment and duplications, seen with S1-nuclease-free Southern analysis (PMID 24986917). Elongated 7S DNA is also seen and is a research-level biomarker.
- **Other tests:** CK and lactate (generic). Brain MRI shows cerebellar atrophy. Echocardiography or ECG for cardiomyopathy. Pulmonary function testing and nocturnal ventilation studies. Ophthalmologic exam and fundus imaging.
- **Genetic testing:** Use exome or genome sequencing, or an mtDNA-maintenance gene panel including *MGME1*, after a muscle finding of multiple deletions or depletion. The GeneReviews mtDNA maintenance overview lists MGME1 (El-Hattab et al., **PMID 29517884**, NBK487393). Reanalysis of a previously negative exome found the Turkish diagnosis (PMID 41508548). mtDNA analysis of muscle, rather than blood, supports the diagnosis. CMA and karyotype have no role.
- **Differential diagnosis:** Other autosomal recessive and dominant PEO / multiple-deletion disorders:
  - *POLG*, *TWNK*, *SLC25A4*, *RRM2B*, *TK2*, *DGUOK* and *RNASEH1*
  - MNGIE (*TYMP*), which shows emaciation with prominent GI dysmotility
  - Single large-scale mtDNA deletion syndromes (KSS/CPEO)
  - Myasthenia gravis and oculopharyngeal muscular dystrophy
- **Screening:** No newborn screening exists. Cascade carrier testing is possible in families.

## 11. Outcome / Prognosis

No survival statistics exist. Reported outcomes are:
- Three deaths among the Lebanese siblings (CAGS, citing an OMIM 2016 update)
- Death at 25 years from dilated cardiomyopathy (OMIM)
- Long survival into the 40s with slowly progressive disease (PMID 37429773)
- Successful heart transplant (PMID 41508548)

The main causes of death and morbidity are respiratory insufficiency and cardiomyopathy. Cardiac involvement is a likely adverse prognostic factor (inferred). No QoL instruments or prognostic biomarkers have been reported.

## 12. Treatment

There is no disease-modifying therapy. Management of mtDNA maintenance defects "is currently mostly limited to supportive and symptom specific therapies" (review surfaced alongside GeneReviews NBK487393).

| Intervention | Rationale | Suggested NCIT term |
|---|---|---|
| Non-invasive or mechanical ventilation | Respiratory muscle failure | Mechanical Ventilation (C70909) |
| Heart transplantation | Refractory DCM; one successful case (PMID 41508548) | Heart Transplantation (C38146; verify) |
| Heart-failure pharmacotherapy | DCM | — |
| Ptosis surgery (blepharoptosis repair) | Visual axis | — |
| Nutritional support (high-calorie, gastrostomy) | Emaciation | Nutritional Support (verify) |
| Physical and occupational therapy | Myopathy and ataxia | Physical Therapy (C15334; verify) |
| Scoliosis management | Spinal deformity | — |
| Coenzyme Q10 / vitamin cocktails | Generic mitochondrial practice; no MGME1-specific evidence | — |

- **Pharmacogenomics:** None known. Avoid valproate and other mitochondrially toxic drugs by general mitochondrial-disease practice; this is extrapolated.
- **Gene, cell or RNA therapy:** None are in development for *MGME1*. No ClinicalTrials.gov entries specific to MTDPS11 were identified.
- **Experimental:** STING inhibition is a hypothetical approach for the inflammatory component, supported by mouse data only (Clausen 2025). Nucleoside supplementation is used for TK2 deficiency but has no MGME1 evidence.

## 13. Prevention

- **Primary prevention:** Genetic counseling (25% recurrence risk for carrier parents), carrier testing of relatives, and prenatal or preimplantation diagnosis once the familial variants are known. Consanguineous populations warrant particular attention.
- **Tertiary prevention:** Regular cardiac surveillance (echo/ECG), pulmonary function testing and sleep studies, nutritional monitoring, scoliosis follow-up, and ophthalmologic review. This is inferred from the phenotype spectrum and general guidance in GeneReviews NBK487393.
- **Not applicable:** vaccination, public health or environmental measures.

## 14. Other Species / Natural Disease

- **Natural disease:** No naturally occurring MGME1 disease in animals was found (OMIA not checked successfully). No zoonotic relevance.
- **Orthologs:** Mouse *Mgme1* (NCBI protein NP_083260; Gene ID not retrieved). The RecB-type nuclease fold is conserved and is related to bacterial RecB/AddA (PMC6237815). No Drosophila, zebrafish or yeast ortholog studies were found.

## 15. Model Organisms

1. **Mgme1⁻/⁻ mouse (constitutive knockout)** — Matic et al. 2018, *Nat Commun* 9:1202, **PMID 29572490**, "Mice lacking the mitochondrial exonuclease MGME1 accumulate mtDNA deletions without developing progeria."
   - The mice are viable. "MGME1 is not essential for embryonic development, its loss leads to accumulation of multiple deletions and depletion of mtDNA in a range of different mouse tissues."
   - They accumulate "a long linear subgenomic mtDNA species, similar to the one found in mtDNA mutator mice, but do not develop progeria."
   - Replication stalling phenotypes "vary dramatically in different tissues."
   - With age they show progressive weight loss, cataract and retinopathy.
   - **Recapitulated:** depletion, multiple deletions, and linear fragments (as in patient cells), and weight loss (parallels emaciation).
   - **Not clearly recapitulated:** PEO and respiratory failure.
2. **Aged Mgme1⁻/⁻ mouse, kidney phenotype** — Milenkovic et al. 2022, *PLoS Genet*, **PMID 35533204**.
   - "Aged knockout mice also develop kidney inflammation leading to glomerular changes, fibrosis and nephrotic syndrome."
   - Pro-inflammatory plasma cytokines are raised, and premature death is reported at about 70 weeks.
   - Deleted linear mtDNA did not accumulate further with age in kidney, liver or heart (10 vs 50 weeks).
   - Renal disease has not been established in patients; GARD lists "renal colic" only.
3. **Mgme1⁻/⁻; Sting loss-of-function double knockout** — Clausen et al. 2025, *Nature*. STING loss blunts the kidney ISG response, identifying the cGAS–STING axis.
4. **MGME1 × POLG exo-deficient combinations (cells and mice)** — Gonzalez et al. 2024, *JBC*, **PMID 38432635**. Loss of both activities abolishes mtDNA. Each single loss gives distinct duplications, and degradation of linear mtDNA after a double-strand break is delayed.
5. **Human cell models:**
   - Patient fibroblasts (PMID 23313956; PMID 24986917).
   - RNAi knockdown in human cells, in which 7S DNA accumulates while mtDNA levels are unchanged (Szczesny 2013).
   - CRISPR *MGME1*-KO HEK293/293T cells (linear-mtDNA degradation and ddC studies).
6. **In vitro reconstitution and structures:**
   - Reconstituted MGME1–POLγ–ligase systems (Uhler 2016).
   - Crystal structures: PDB 5ZYT/5ZYU/5ZYV/5ZYW and 8XA9.
- **Repositories:** MGI and IMPC/MMRRC holdings for *Mgme1* alleles were not verified.

---

### Key references (as retrieved)
- Kornblum C et al. *Nat Genet* 2013;45:214–219. PMID 23313956. https://www.nature.com/articles/ng.2501
- Szczesny RJ et al. *Nucleic Acids Res* 2013;41:3144–3161. PMC3597694. https://pmc.ncbi.nlm.nih.gov/articles/PMC3597694
- Nicholls TJ et al. *Hum Mol Genet* 2014;23:6147–6162. PMID 24986917. https://pubmed.ncbi.nlm.nih.gov/24986917/
- Uhler JP et al. *Nucleic Acids Res* 2016;44:5861–5871. PMC4937333. https://pmc.ncbi.nlm.nih.gov/articles/PMC4937333
- Hebbar M et al. *Eur J Med Genet* 2017. PMID 28711739.
- Matic S et al. *Nat Commun* 2018;9:1202. PMID 29572490. https://www.nature.com/articles/s41467-018-03552-x
- Yang C et al. *Nucleic Acids Res* 2018;46:11075–11088. PMC6237815. https://pmc.ncbi.nlm.nih.gov/articles/PMC6237815
- Milenkovic D et al. *PLoS Genet* 2022;18:e1010190. PMID 35533204. https://pubmed.ncbi.nlm.nih.gov/35533204/
- Case report, "A case of mitochondrial DNA depletion syndrome type 11 – expanding the genotype and phenotype," *Neuromuscul Disord* 2023. PMID 37429773. https://pubmed.ncbi.nlm.nih.gov/37429773
- Gonzalez et al. *J Biol Chem* 2024;300:107128. PMID 38432635. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11002302/
- Mao, Yen, Wu. *Nucleic Acids Res* 2024;52:4067–4078. PMID 38471810.
- Clausen et al. *Nature* 2025. DOI 10.1038/s41586-025-09541-7. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12629987/
- Acikgoz NB et al. *Am J Med Genet A* 2026;200:1128–1133. PMID 41508548. https://pubmed.ncbi.nlm.nih.gov/41508548/
- El-Hattab AW et al. GeneReviews: Mitochondrial DNA Maintenance Defects Overview. PMID 29517884. https://www.ncbi.nlm.nih.gov/books/NBK487393/
- OMIM #615084 (https://omim.org/entry/615084) and *615076 (https://omim.org/entry/615076); GARD/MONDO record (https://rarediseases.info.nih.gov/assets/singles/17517.json); MedGen C3554462.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 6 |
| References weighed for topical relevance | 11 |
| On topic | 7 |
| Off topic | 0 |

11 of 17 references resolved; the rest could not be looked up either way.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 52 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 2 |
| Unverifiable | 7 |
| Terms whose name was checked | 21 |
| Terms named correctly | 6 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 13 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0007716` (1 mention) - the report calls it "white retinal flecks; nearest term"; HP calls it **Uveal melanoma**
- `HP:0012260` (1 mention) - the report calls it "approximate"; HP calls it **Abnormal central microtubular pair morphology of respiratory motile cilia**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `UBERON:0011223` (1 mention) - UBERON does not contain this term

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0000002` (obsolete mitochondrial genome maintenance) (1 mention)
- `GO:0000738` (obsolete DNA catabolic process, exonucleolytic) (1 mention) - replaced by `GO:0006308`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003202` (1 mention) - the report calls it "Muscle atrophy"; HP calls it **Skeletal muscle atrophy**, and lists "Muscle atrophy" among its other names
- `HP:0002650` (1 mention) - the report calls it "Spinal deformity / scoliosis"; HP calls it **Scoliosis**
- `HP:0001249` (1 mention) - the report calls it "Intellectual disability / learning difficulty"; HP calls it **Intellectual disability**
- `HP:0001251` (1 mention) - the report calls it "Cerebellar ataxia"; HP calls it **Ataxia**, and lists "Cerebellar ataxia" among its other names
- `HP:0001272` (1 mention) - the report calls it "Cerebellar atrophy on MRI"; HP calls it **Cerebellar atrophy**
- `HP:0011024` (1 mention) - the report calls it "Gastrointestinal symptoms"; HP calls it **Abnormality of the gastrointestinal tract**, and lists "Gastrointestinal disease" among its other names
- `HP:0003200` (1 mention) - the report calls it "Ragged-red fibres on muscle biopsy"; HP calls it **Ragged-red muscle fibers**
- `HP:0003688` (1 mention) - the report calls it "COX-negative fibres"; HP calls it **Cytochrome C oxidase-negative muscle fibers**, and lists "Cytochrome C oxidase-negative muscle fibres" among its other names
- `HP:0003689` (1 mention) - the report calls it "Multiple mtDNA deletions in muscle"; HP calls it **Multiple mitochondrial DNA deletions**, and lists "Multiple mtDNA deletions" among its other names
- `UBERON:0001601` (1 mention) - the report calls it "Primary:** extraocular muscles"; UBERON calls it **extra-ocular muscle**, and lists "extraocular muscle" among its other names
- `UBERON:0002349` (1 mention) - the report calls it "Secondary:** heart and myocardium"; UBERON calls it **myocardium**, and lists "heart myocardium" among its other names
- `UBERON:0000074` (1 mention) - the report calls it "Mouse only:** kidney glomerulus"; UBERON calls it **renal glomerulus**
- `GO:0005739` (1 mention) - the report calls it "Subcellular:** mitochondrion"; GO calls it **mitochondrion**

### Terms the ontology service could not be reached for

7 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0014039` (2 mentions)
- `ORPHA:352447` (1 mention)
- `HP:0001324` (1 mention)
- `HP:0004326` (1 mention)
- `HP:0004325` (1 mention)
- `HP:0001644` (1 mention)
- `GO:0008297` (1 mention)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0000508` (1 mention)