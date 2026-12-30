---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-01T19:48:08.469898'
end_time: '2026-12-01T19:56:25.156192'
duration_seconds: 496.69
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Intellectual Developmental Disorder, Autosomal Dominant 70
  mondo_id: MONDO:0859333
  category: Mendelian
  causal_genes: SETD2
  omim_id: not recorded
  synonyms: MRD70; SETD2 p.Arg1740Gln intellectual disability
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
  - claude-opus-5-5
  web_search_requests: 11
  num_turns: 22
  total_cost_usd: 2.5319104399999994
  session_id: da837603-9d95-40e2-a6bb-badbca505e22
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 45
  retrieval_calls: 43
  assistant_text_blocks: 3
citation_count: 14
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 2
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:32710489
  relevance_assessed: 15
  on_topic: 8
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 58
  verified: 51
  not_found: 0
  obsolete: 2
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 10
  labels_matching: 5
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0859333
    reported_labels:
    - SAIL
    ontology_label: intellectual developmental disorder, autosomal dominant 70
  - term_id: DOID:0061043
    reported_labels:
    - Disease Ontology
    ontology_label: autosomal dominant intellectual developmental disorder 70
  - term_id: HP:0001513
    reported_labels:
    - Height above the 50th centile; obesity in one Lee case
    ontology_label: Obesity
  labels_variant: 2
  obsolete_terms:
  - term_id: GO:0097198
    ontology_label: obsolete histone H3-K36 trimethylation
  - term_id: GO:0044728
    ontology_label: obsolete DNA methylation or demethylation
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Intellectual Developmental Disorder, Autosomal Dominant 70
- **MONDO ID:** MONDO:0859333 (if available)
- **Causal gene(s):** SETD2
- **OMIM:** not recorded
- **Synonyms:** MRD70; SETD2 p.Arg1740Gln intellectual disability
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Intellectual Developmental Disorder, Autosomal Dominant 70** covering all of the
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

Reading the Rabin 2020 paper directly, since text extraction was blocked.

I've collected the core sources. One more lookup on Setd2 knockout lethality, then I'll write the report.

# Intellectual Developmental Disorder, Autosomal Dominant 70 (MRD70): research report on the SETD2 p.Arg1740Gln disorder

**Scope.** This report covers MONDO:0859333 / OMIM #620157. The causal gene is **SETD2** (SET domain containing 2; HGNC symbol SETD2; NCBI Gene 29072; OMIM *612778; location 3p21.31). The disorder is defined by one recurrent de novo heterozygous missense variant, **NM_014159.6:c.5219G>A, p.(Arg1740Gln)** (R1740Q; OMIM allelic variant 612778.0006).

Two other SETD2 disorders have different OMIM numbers and are easy to confuse with this one:
- **Rabin–Pappas syndrome (RAPAS, OMIM #620155)** is caused by a change at the same codon, p.Arg1740Trp.
- **Luscan–Lumish syndrome (LLS, OMIM #616831)** is caused by loss-of-function variants.

**Evidence base and limits.** Only a handful of patients have been described: 3 in the founding report, plus 2 more in a 2023 methylation study that may overlap with them. I read the original paper (Rabin et al. 2020) in full. I could not open the GeneReviews chapter on SETD2 neurodevelopmental disorders (PMID 34978780): the NCBI and Europe PMC pages blocked automated access. Its management and counselling content is therefore **not** reproduced here. Where I give general guidance in its place, it is labelled as general practice. PubMed abstract pages were also blocked, so some abstracts below are paraphrased from the PMC full text.

---

## 1. Disease information

**Overview.** OMIM and MedGen define MRD70 as "an autosomal dominant intellectual developmental disorder characterized by mild global developmental delay, moderately impaired intellectual disability with speech difficulties, and behavioral abnormalities. More variable findings may include hypotonia and dysmorphic features" (MedGen C5774271, which cites Rabin et al. 2020; [MedGen mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C5774271/index.html)).

The founding paper described the group as having "moderate to severe intellectual disability, low normal head circumference, and absence of additional major congenital anomalies" (Rabin et al. 2020, **PMID 32710489**, Am J Med Genet A 182(9):2037–2048, doi:10.1002/ajmg.a.61724; [PDF](https://pure.amsterdamumc.nl/ws/files/156919749/Genotypephenotype-correlation-at-codon-1740-of-setd2.pdf)).

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0859333. Parents: "intellectual disability, autosomal dominant" (MONDO:0100172) and SETD2-related neurodevelopmental disorder (MONDO:0800477) | [SAIL concept library](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0859333/); MedGen |
| OMIM | #620157 (created by C. L. Kniffin, 12/12/2022) | [OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/620157) |
| Disease Ontology | DOID:0061043 | [MGI disease page](https://www.informatics.jax.org/disease/OMIM:620157) |
| MedGen | C5774271 (UID 1824044) | MedGen |
| Orphanet | The OMIM page links ORPHA:178469 and ORPHA:597743 | OMIM mirror. I did not open the Orphanet pages; these may be grouping classes rather than an entry specific to MRD70. |
| ICD-10 / ICD-11 / MeSH | No specific code. General ID codes apply (for example ICD-10 F71/F79; ICD-11 6A00 series). | Not retrieved from a source; given as general coding practice |

**Synonyms.** MRD70; autosomal dominant intellectual developmental disorder 70; SETD2 p.Arg1740Gln intellectual disability. In the codon-1740 literature it is called "Group 2" (Rabin 2020) or "Type 2 (R1740Q)" (Lee et al. 2023, **PMID 37166351**).

**Data provenance.** All data come from aggregated case reports: 3 patients in Rabin 2020 and 2 in Lee 2023. OMIM, MedGen, HPO and MONDO summarize these reports. There are no EHR-derived or registry data.

## 2. Etiology

- **Cause.** The cause is genetic: a heterozygous de novo SETD2 missense variant, c.5219G>A p.(Arg1740Gln). "Three individuals with heterozygosity of the c.5219G>A p.(Arg1740Gln) variant in SETD2 (NM_014159.6) present with moderate to severe intellectual disability, low normal head circumference, and absence of additional congenital anomalies" (Rabin 2020, PMID 32710489).
- **Genetic risk factors.** The only known risk factor is the variant itself. All reported cases arose de novo (Rabin 2020 Table 1: "Autosomal dominant, all de novo"; Lee 2023 Table 1: both R1740Q cases de novo; Parra et al. 2023 Table 1: de novo, CADD 28.5, classified by ACMG criteria as a **VUS** in that review, **PMID 37372360**). No susceptibility loci, GWAS signals or modifier genes have been reported.
- **Environmental risk factors.** None are known or plausible.
- **Protective factors.** None are known, genetic or environmental.
- **Gene–environment interactions.** None have been reported.

## 3. Phenotypes

The core quantitative source is Rabin 2020 Table 1 (n=3). Parra 2023 Table 3 re-tabulates the same 3 patients. Lee 2023 Table 2 adds n=2.

| Phenotype | HPO term | Frequency | Onset / course | Source |
|---|---|---|---|---|
| Intellectual disability / global developmental delay | HP:0001249 / HP:0001263 | 3/3 (100%) in Rabin; DD 2/2 in Lee ("mild/moderate developmental delay 100%"). OMIM: impaired intellectual development, moderate (HP:0002342) | Infancy onset; static, nonprogressive | Rabin 2020; Lee 2023 |
| Speech delay | HP:0000750 | 3/3. "All patients in Group 2 had speech delay but did achieve speech (Patient 2 … was speaking in short sentences at 4 years 6 months)" | Childhood; improves over time | Rabin 2020 p.2040 |
| Motor delay | HP:0001270; mildly delayed walking HP:0031936 | 2/3, "mild motor developmental delay" | Infancy | Rabin 2020 |
| Impaired fine motor skills | HP:0007010 | 1/3 (Patient 3) | Childhood | Rabin 2020 |
| Hypotonia | HP:0001252 (Rabin lists HP:0001290) | 2/3 | Infancy | Rabin 2020 Table 1 |
| Behavioural abnormalities: anxiety, executive dysfunction, slow processing speed | HP:0000708; anxiety HP:0000739 | Anxiety and executive dysfunction 1/3 (Patient 3). Autism 0/3 | Childhood | Rabin 2020 p.2042 |
| Head circumference: low-normal, drifting downward; never microcephaly | none exact (OMIM "low-normal head circumference") | 3/3 low-normal; microcephaly 0/3 (Rabin) and 0/2 (Lee) | Postnatal drift | Rabin 2020; Lee 2023 |
| Brachycephaly | HP:0000248 | 1/3 | Childhood | Rabin 2020 |
| Retrognathia | HP:0000278 | 2/3 | — | Rabin 2020 |
| Upslanted palpebral fissures | HP:0000582 | 1/3 | — | Rabin 2020 |
| Straight eyebrows | HP:0011228 | 1/3 | — | OMIM synopsis |
| Malar flattening; pointed chin; broad nasal tip | HP:0000272; HP:0000307; HP:0000455 | 1/3 each | — | Rabin 2020 Table 1 |
| High-arched palate; crowded teeth | HP:0000218; HP:0000678 | 1/3 | — | Rabin 2020 |
| Skeletal anomalies: fifth-finger clinodactyly, camptodactyly; advanced bone age in 1 patient | HP:0000924; HP:0004209; HP:0012385; HP:0200001 | Skeletal 2/3 | — | Rabin 2020 |
| Myopia; strabismus | HP:0000545; HP:0000486 | 1/3 each | Childhood | Rabin 2020 |
| Height above the 50th centile; obesity in one Lee case | HP:0001513 | Height >50th centile in 3/3 (Rabin, normal range); obesity 1/2 (Lee). Overgrowth 0/3 (Rabin) | — | Rabin 2020; Lee 2023 |
| Polyhydramnios (prenatal) | HP:0001561 | 1/3 | Prenatal | Rabin 2020 |
| Constipation; laryngomalacia (resolved) | HP:0002019; HP:0001601 | 1/3 | Infancy | Rabin 2020 |

**Features absent in MRD70 (0/3 in Rabin; 0/2 in Lee).** Seizures, autism, microcephaly, failure to thrive, congenital heart defects, brain malformations (normal MRI in Patient 2), retinal disease, hearing loss, genitourinary anomalies, hyponatraemia and neoplasm. These absences distinguish MRD70 from RAPAS.

**Cognitive data.** One patient's formal IQ testing gave full-scale IQ 67, verbal 76, performance 70. The oldest patient, at 15 years, had "achieved some reading and writing skills" (Rabin 2020).

**Note on severity wording.** Rabin describes "moderate to severe" ID. OMIM and Parra describe "moderately impaired" ID, and Parra's results text says "Mild intellectual disability (100%)". Lee reports "mild/moderate". Overall the reported range is mild to moderate, with severe at the upper end in the original description.

**Caution on MedGen's feature list.** MedGen's clinical-feature list for C5774271 includes RAPAS and LLS features such as overgrowth, microcephaly, retinal telangiectasia and hyponatraemia. These appear to come from automated parsing of the whole of Rabin Table 1, which covers all three SETD2 groups. Do not import those features as MRD70 phenotypes.

**Quality of life.** No EQ-5D, SF-36 or PROMIS data exist. The main impact comes from intellectual disability, speech and language limitation, and anxiety and executive-function problems that affect schooling and independence. This statement is inferred, not measured.

## 4. Genetic and molecular information

- **Gene.** SETD2. HGNC symbol SETD2; NCBI Gene 29072; OMIM 612778; UniProt Q9BYW2 (cited in Rabin 2020); 3p21.31.
- **Variant.** NM_014159.6:c.5219G>A, p.(Arg1740Gln), exon 10, chr3:47088171 (GRCh38) (Parra 2023 Table 1). This is a missense change at a CpG-containing codon; the neighbouring c.5218C>T gives Arg1740Trp.
  - "The c.5219G>A variant is absent from population databases such as GnomAD and is predicted deleterious according to in silico analyses" (Rabin 2020).
  - Arg1740 is conserved across vertebrates (Rabin 2020 Fig. 6b).
- **Classification.**
  - Parra 2023 listed it as ACMG **VUS**.
  - OMIM treats it as the disease-causing allele (612778.0006).
  - I could not retrieve a ClinVar record specific to c.5219G>A; ClinVar searches returned only the Arg1740Trp record (VCV000388568). This gap is unresolved.
- **Origin.** Germline, de novo in all cases. No somatic or COSMIC data were retrieved for R1740Q. Rabin notes that the Trp change, not Gln, was recorded 4 times in COSMIC.
- **Functional consequence.** Not established experimentally. Both founding groups propose a non-loss-of-function mechanism:
  - Rabin 2020: "While LLS is likely due to loss of function of SETD2, the clinical features seen in individuals with variants affecting codon 1740 are more severe suggesting an alternative mechanism, such as gain of function, effects on epigenetic regulation, or posttranslational modification of the cytoskeleton."
  - Lee 2023 (from the DNA-methylation evidence) "predict a gain-of-function mechanism for SETD2 codon 1740 pathogenic variants."
  - Parra 2023: R1740Q "has been predicted to exhibit a minor effect on the protein function compared to the p.Arg1740Trp."
- **Protein location.** Rabin: "This codon is caudal from the catalytic SET methyltransferase domain mapped to amino acids 1,550–1,667," downstream of the region spanning codons 1418–1714 that is proposed to interact with TUBA1A. Lee 2023: "Arg1740 is on the surface of the DAS domain, so the mutants, including R1740W and R1740Q, possibly disrupt" its interaction network without disrupting folding.
- **Modifier genes.** None are known.
- **Epigenetic information.** This is the main molecular finding. Genome-wide methylation profiling (EPIC array, about 2 million CpGs as described) shows:
  - SETD2 codon-1740 variants have a **hypermethylation episignature**, opposite to the hypomethylation seen with LLS truncating variants.
  - "all four Type 1 (R1740W) cases showed a more severe hypermethylation pattern than in the two Type 2 (R1740Q) cases."
  - Fig. 5 legend: "Type 2 (R1740Q) cases display slightly milder episignatures than Type 1 (R1740W)."
  - Source: Lee 2023, PMID 37166351, Hum Mol Genet 32(22):3123–3134, [PMC10630252](https://pmc.ncbi.nlm.nih.gov/articles/PMC10630252).
- **Chromosomal abnormalities.** Not applicable; MRD70 is a single-nucleotide variant disorder.

## 5. Environmental information

There are no known environmental, lifestyle or infectious contributors. Not applicable.

## 6. Mechanism and pathophysiology

**Causal chain.** Steps 1–2 are established. Steps 3 onward are inferred or partly evidenced, as marked.

1. A de novo c.5219G>A change in the germline or early embryo **results in** substitution of Arg1740 by Gln in SETD2, on the surface of the DAS domain downstream of the catalytic SET domain. *Demonstrated: genetic data, Rabin 2020 and Lee 2023.*
2. Arg1740Gln **leads to** altered SETD2 function that is qualitatively different from haploinsufficiency. The supporting evidence is phenotypic: patients do not have the LLS overgrowth and macrocephaly picture. *Inferred: proposed gain of function or altered activity; not tested biochemically.*
3. Altered SETD2 activity on chromatin **results in** genome-wide DNA **hypermethylation**, an episignature milder than that of R1740W. *Evidence: patient blood DNA (Lee 2023). The link through H3K36me3 is inferred.*
   - Proposed link, based on literature reviewed in Rabin 2020: H3K36me2/3 recruits DNMT3A through its PWWP domain, and gain-of-function DNMT3A causes microcephalic dwarfism with hypermethylation. A SETD2 gain of function might therefore act like gain-of-function DNMT3A.
   - *Branch, unproven:* altered methylation of α-tubulin at lysine 40 could also contribute (Rabin 2020 abstract).
4. Epigenetic and transcriptional dysregulation in developing cortical neural progenitors and neurons **leads to** abnormal neurodevelopment. *Inferred, by analogy with Setd2 mouse models: cortical arealization defects through H3K36me3-dependent clustered protocadherin expression (Xu 2021, PMID 33523829), and neurite and dendritic deficits in a tubulin-methylation-deficient model (Koenning 2021, PMID 34014281). Neither model carries R1740Q.*
5. Abnormal neurodevelopment **results in** global developmental delay, moderate ID, speech delay, hypotonia and anxiety or executive dysfunction. A milder brain-growth effect gives low-normal head size without microcephaly. *Demonstrated clinically (n≈3–5).*
   - *Dose and severity branch:* Arg→Trp gives a larger effect (stronger hypermethylation, multisystem anomalies; RAPAS). Arg→Gln gives a smaller effect (milder episignature, neurodevelopment only; MRD70).

**Checklist coverage**

- **Pathways.** Histone H3K36 trimethylation and the H3K36me3–DNMT3A crosstalk on DNA methylation. Clustered protocadherin regulation comes from the mouse model.
- **Cellular processes.** Chromatin organization and transcription elongation control; possibly microtubule methylation and cytoskeletal function.
- **Suggested GO terms.** GO:0097198 histone H3-K36 trimethylation; GO:0046975 histone H3K36 methyltransferase activity; GO:0006325 chromatin organization; GO:0044728 DNA methylation or demethylation; GO:0007399 nervous system development; GO:0021987 cerebral cortex development; GO:0000226 microtubule cytoskeleton organization.
- **Protein dysfunction.** Missense change on the surface of the DAS domain; folding is predicted to be preserved (Lee 2023). The exact functional change is unknown.
- **Metabolic, immune and tissue-damage mechanisms.** None reported.
- **Molecular profiling.** The only patient omics data are the blood DNA-methylation episignature (Lee 2023). No transcriptomic, proteomic, metabolomic or single-cell data exist for R1740Q.
- **Suggested CL terms (inferred).** CL:0000540 neuron; CL:0011020 neural progenitor cell; CL:0000598 pyramidal neuron.

## 7. Anatomical structures affected

- **Primary.** Brain and central nervous system: UBERON:0000955 brain; UBERON:0001851 cortex (inferred site). Brain imaging was normal in the one MRD70 patient imaged (Rabin 2020).
- **Secondary and minor.** Craniofacial skeleton (UBERON:0003129 skull; mandible UBERON:0001684, for retrognathia); hand (UBERON:0002398, digits); eye (UBERON:0000970, myopia and strabismus); dentition.
- **Subcellular.** Nucleus and chromatin (GO:0005634; GO:0000785). Possibly microtubule cytoskeleton (GO:0015630), as SETD2 methylates tubulin.
- **Lateralization.** Not applicable; the disorder is systemic and symmetric.

## 8. Temporal development

- **Onset.** Infancy (OMIM synopsis: "Onset in infancy"). One case had prenatal polyhydramnios. Growth measurements at birth were normal (Rabin 2020).
- **Course.** Static neurodevelopmental disorder that persists for life. Head circumference drifts toward low-normal in childhood but does not reach microcephaly. Development progresses: speech is acquired, and one patient had some reading and writing ability at 15 years.
- **Stages, remission.** Not applicable.
- **Critical periods.** Early childhood is the window for developmental therapies. This is general practice, not evidence specific to MRD70.

## 9. Inheritance and population

- **Inheritance.** Autosomal dominant (OMIM). All reported cases are de novo.
- **Penetrance and expressivity.** Unknown because so few cases exist. Expressivity varies in facial and skeletal features.
- **Anticipation, founder effects, consanguinity.** Not applicable or not reported.
- **Germline mosaicism.** Not reported for MRD70. Parental gonadal mosaicism is a general consideration for de novo variants.
- **Prevalence.** Unknown. Reported cases:
  - Rabin 2020: 3 patients (2 male, 1 female).
  - Lee 2023: 2 patients (a 12-year-old female and a 5-year-old male), listed without a "previously published" flag. Several authors overlap with Rabin 2020, so overlap cannot be fully excluded. The total is 3–5 individuals worldwide.
  - Parra 2023 found "No patients with the MRD70 phenotype … in our series" of 18 new SETD2 patients.
- **Demographics, geography, sex ratio.** Cases were ascertained in the USA, UK, Canada, Germany and the Netherlands (author affiliations; ascertainment through GeneDx, Ambry, GeneMatcher, DDD and the 100,000 Genomes Project). There are no data on population distribution. Known cases are approximately 3 male and 2 female.

## 10. Diagnostics

- **Genetic testing is the only way to diagnose MRD70.** In the founding cases, exome or genome sequencing (trio) found the variant (Rabin 2020 methods). WES and WGS are the appropriate first-tier tests for unexplained ID or global developmental delay. Single-gene SETD2 testing is reasonable if the variant is already known in the family. CMA, karyotype, FISH, mtDNA and repeat-expansion testing do not detect this variant.
- **Epigenomic (episignature) testing.** A SETD2 codon-1740 hypermethylation episignature exists (Lee 2023). It can support classification of a VUS, which matters because R1740Q has been called a VUS. Whether it is clinically validated on commercial platforms was not confirmed.
- **Imaging, EEG, laboratory tests.** No specific markers. MRI was normal in the one patient imaged.
- **Clinical criteria.** None. MedGen and GeneReviews indicate that no consensus diagnostic criteria exist for SETD2 neurodevelopmental disorders; diagnosis rests on suggestive findings plus a heterozygous SETD2 variant (summary in search results for GeneReviews, PMID 34978780; full text not accessed).
- **Differential diagnosis.**
  - RAPAS (p.Arg1740Trp): microcephaly, profound ID, Coats-like retinopathy, congenital heart, brain and kidney anomalies, hyponatraemia.
  - LLS (SETD2 loss of function): macrocephaly, overgrowth, autism.
  - Other nonsyndromic or mildly syndromic autosomal dominant ID disorders, especially those of other chromatin regulators (for example SETD1A, SETD5, NSD1 and DNMT3A disorders).
- **Screening.** No newborn or carrier screening applies.

## 11. Outcome and prognosis

- **Survival.** No deaths have been reported in MRD70. Patients were followed to at least 15 years of age. In contrast, one RAPAS patient died at 1 month (Rabin 2020). Life expectancy data do not exist.
- **Morbidity.** Lifelong ID of mild to severe degree, speech limitation and behavioural or anxiety problems. "None of the patients in Group 2 had any major medical issues" (Rabin 2020).
- **Cancer.** SETD2 is a tumour suppressor. Lee 2023 found neoplasms in 2/10 SETD2 patients, but none in the R1740Q cases (neoplasm 0% in Table 2). A 2025 report (Lucain et al., Am J Med Genet A, doi:10.1002/ajmg.a.64043) extends SETD2-related disorders to a multiple-tumour phenotype, but not for R1740Q. Tumour risk in MRD70 is unknown.
- **Prognostic factors and biomarkers.** None are established. The degree of hypermethylation in the episignature tracks severity across codon-1740 variants (Lee 2023), but this has not been validated as a prognostic tool.

## 12. Treatment

- **No disease-specific pharmacotherapy, gene therapy, ASO therapy or clinical trial exists.** No trials were found.
- **Supportive care (general practice for ID).**
  - Early intervention (NCIT C15329, early intervention / developmental services).
  - Speech-language therapy (NCIT C17006 speech therapy).
  - Occupational therapy for fine-motor problems (NCIT C17366).
  - Physical therapy for hypotonia (NCIT C15350).
  - Special education and individualized educational support.
  - Behavioural and psychological interventions for anxiety and executive dysfunction.
  - Ophthalmology review for myopia and strabismus; dental and orthodontic care for crowded teeth.
  - Treat constipation as needed.
- **Pharmacogenomics.** None.

The specific recommendations in GeneReviews could not be retrieved; consult PMID 34978780 directly.

## 13. Prevention

- **Primary prevention.** Not possible; the variant arises de novo.
- **Genetic counselling.**
  - An affected individual's children have a 50% risk of inheriting the variant (autosomal dominant; GeneReviews summary from search results).
  - For parents of a child with a de novo variant, recurrence risk is low but above the general population, because of possible parental gonadal mosaicism. This is general counselling practice; no MRD70-specific data exist.
  - Prenatal testing and preimplantation genetic testing are possible once the familial variant is known.
- **Secondary prevention.** Early genomic diagnosis of children with developmental delay allows early therapy.
- **Tertiary prevention.** Developmental, vision and behavioural surveillance. Tumour surveillance is not established.
- **Vaccination, public health, environmental measures.** Not applicable.

## 14. Other species and natural disease

- No naturally occurring animal disease is recorded, and no OMIA entry was found.
- The mouse ortholog is *Setd2* (MGI:1918177; NCBI Taxon 10090). Arg1740 is conserved in mammals, chicken, zebrafish and *Xenopus*, but has no alignment in *Drosophila* or *C. elegans* (Rabin 2020 Fig. 6b).
- No zoonotic relevance.

## 15. Model organisms

No R1740Q (or R1740W) model exists. MGI lists "Models (0)" for OMIM:620157 ([MGI](https://www.informatics.jax.org/disease/OMIM:620157)). The relevant *Setd2* models are:

| Model | Findings | Relevance to MRD70 | PMID |
|---|---|---|---|
| *Setd2* constitutive knockout mouse | Loss of H3K36me3 without change in me1 or me2. Embryonic lethal at E10.5–E11.5 from vascular remodelling defects | Shows that SETD2 is essential. A null allele does not model a missense variant | 20133625 (Hu et al., PNAS 2010) |
| *Setd2* conditional knockout in dorsal forebrain (Emx1-Cre or Nestin-Cre; floxed exons 6–7, allele *Setd2^em1.1Appsc*) | Abnormal neocortical arealization and cortico-thalamo-cortical circuits. Social, motor-learning and spatial-memory deficits. H3K36me3-dependent maintenance of clustered protocadherin expression | Models SETD2 loss of function in brain (LLS-like). It shows SETD2's role in cortical development, but the predicted direction of effect is opposite to a gain of function | 33523829 (Xu et al., Sci Adv 2021; GEO GSE137622, GSE138153) |
| *Setd2* SRI-domain knock-in, R2483H (human R2510H) | Homozygotes are not viable; heterozygotes show an anxiety-like phenotype and neurite and dendritic deficits. Microtubule methylation is lost while H3K36me3 is essentially preserved | Links the tubulin-methylation arm to behaviour. Anxiety is also seen in one MRD70 patient, but this is a different domain and variant | 34014281 (Koenning et al., Brain 2021) |

**Gaps.** No knock-in mouse, iPSC line or organoid carrying R1740Q (or R1740W) has been reported. Such models would be needed to test the gain-of-function hypothesis and the hypermethylation mechanism.

---

### Key evidence items (PMIDs and quotes)

- **PMID 32710489** (Rabin 2020, human clinical): "Individuals in Group 2 had moderate to severe intellectual disability, low normal head circumference, and absence of additional major congenital anomalies."
- **PMID 37166351** (Lee 2023, human epigenomic): codon-1740 variants are associated with hypermethylation, and the authors "predict a gain-of-function mechanism for SETD2 codon 1740 pathogenic variants"; R1740Q episignatures are "slightly milder" than R1740W.
- **PMID 37372360** (Parra 2023, human review): "Three patients who carried the missense variant p.Arg1740Gln in SETD2 were reported…"; "These three disorders seem to be allelic."
- **PMID 33523829, 34014281, 20133625** (mouse models): see section 15.
- **PMID 34978780** (GeneReviews, SETD2 neurodevelopmental disorders): **not accessed**; verify management and counselling content there.

**Sources:** [Rabin 2020 PDF](https://pure.amsterdamumc.nl/ws/files/156919749/Genotypephenotype-correlation-at-codon-1740-of-setd2.pdf) · [Parra 2023, PMC10297832](https://pmc.ncbi.nlm.nih.gov/articles/PMC10297832) · [Lee 2023, PMC10630252](https://pmc.ncbi.nlm.nih.gov/articles/PMC10630252) · [OMIM 620157 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/620157) · [MedGen C5774271 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C5774271/index.html) · [MONDO:0859333 (SAIL)](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0859333/) · [MGI OMIM:620157](https://www.informatics.jax.org/disease/OMIM:620157) · [MGI allele MGI:7550392](https://www.informatics.jax.org/allele/MGI:7550392) · [Xu 2021, PMC7775761](https://pmc.ncbi.nlm.nih.gov/articles/PMC7775761) · [Koenning 2021, PMC8418347](https://pmc.ncbi.nlm.nih.gov/articles/PMC8418347) · [Hu 2010, PMC2840328](https://pmc.ncbi.nlm.nih.gov/articles/PMC2840328) · [ClinVar R1740W](https://ncbi.nlm.nih.gov/clinvar/variation/388568/) · [Lucain 2025](https://onlinelibrary.wiley.com/doi/10.1002/ajmg.a.64043) · [GeneReviews NBK575927 (not accessible)](https://www.ncbi.nlm.nih.gov/books/NBK575927/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 15 |
| On topic | 8 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:32710489` *(abstract only)*: "Three individuals with heterozygosity of the c.5219G>A p.(Arg1740Gln) variant in SETD2 (NM_014159.6) present with moderate to severe intellectual disability, low normal head circumference, and absence of additional congenital anomalies"
  - closest text in source: "Individuals in Group 2 had moderate to severe intellectual disability, low normal head circumference, and absence of additional major congenital anomalies"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 58 |
| Resolved | 51 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 2 |
| Unverifiable | 5 |
| Terms whose name was checked | 10 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0859333` (6 mentions) - the report calls it "SAIL"; MONDO calls it **intellectual developmental disorder, autosomal dominant 70**
- `DOID:0061043` (1 mention) - the report calls it "Disease Ontology"; DOID calls it **autosomal dominant intellectual developmental disorder 70**
- `HP:0001513` (1 mention) - the report calls it "Height above the 50th centile; obesity in one Lee case"; HP calls it **Obesity**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0097198` (obsolete histone H3-K36 trimethylation) (1 mention)
- `GO:0044728` (obsolete DNA methylation or demethylation) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0007010` (1 mention) - the report calls it "Impaired fine motor skills"; HP calls it **Poor fine motor coordination**, and lists "Impaired fine motor skills" among its other names
- `HP:0001561` (1 mention) - the report calls it "Polyhydramnios (prenatal)"; HP calls it **Polyhydramnios**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`.