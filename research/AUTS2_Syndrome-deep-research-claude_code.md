---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T23:02:35.861171'
end_time: '2026-12-03T23:07:05.708388'
duration_seconds: 269.85
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: AUTS2 Syndrome
  mondo_id: MONDO:0014361
  category: Mendelian
  causal_genes: AUTS2
  omim_id: OMIM:615834
  synonyms: intellectual disability type 26; ASD due to AUTS2 deficiency; MRD26; intellectual
    developmental disorder, autosomal dominant 26; mental retardation, autosomal dominant
    26; mental retardation, autosomal dominant type 26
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
  web_search_requests: 27
  num_turns: 34
  total_cost_usd: 1.372980465
  session_id: 863bba75-a223-42aa-a17f-9bb5aeda022c
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 58
  retrieval_calls: 56
  assistant_text_blocks: 2
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderNotConfiguredError
  remedy: the provider is not configured
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 26
reference_validation:
  total_references: 24
  verified: 21
  not_found: 3
  unverifiable: 0
  confabulation_rate: 0.125
  relevance_assessed: 21
  on_topic: 17
  unresolved_references:
  - DOI:10.1007/S00439-006-0284-0
  - DOI:10.1038/s41380-019-0409-1
  - DOI:10.3389/fnmol.2022.858582
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 52
  verified: 50
  not_found: 0
  obsolete: 1
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 9
  labels_matching: 4
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0014361
    reported_labels:
    - MONDO
    ontology_label: autism spectrum disorder due to AUTS2 deficiency
  - term_id: HP:0002118
    reported_labels:
    - hyperacusis, suggested
    ontology_label: Abnormal cerebral ventricle morphology
  - term_id: HP:0000750
    reported_labels:
    - Autistic behaviour, hyperactivity, learning difficulties and speech delay
    ontology_label: Delayed speech and language development
  labels_variant: 2
  obsolete_terms:
  - term_id: CL:0008030
    ontology_label: obsolete excitatory neuron
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** AUTS2 Syndrome
- **MONDO ID:** MONDO:0014361 (if available)
- **Causal gene(s):** AUTS2
- **OMIM:** OMIM:615834
- **Synonyms:** intellectual disability type 26; ASD due to AUTS2 deficiency; MRD26; intellectual developmental disorder, autosomal dominant 26; mental retardation, autosomal dominant 26; mental retardation, autosomal dominant type 26
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **AUTS2 Syndrome** covering all of the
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

I'm still gathering sources: most direct page fetches are being blocked, so I'm switching to web search to pin down PMIDs and the remaining facts.

# AUTS2 Syndrome (MONDO:0014361; OMIM #615834): Research Report

**Scope and caveats.** This report covers AUTS2 syndrome, also called intellectual developmental disorder, autosomal dominant 26 (MRD26). It is caused by heterozygous variants in the **AUTS2 gene** ("activator of transcription and developmental regulator AUTS2", OMIM *607270, 7q11.22, NCBI Gene 26053, HGNC:14262).

Source access was limited in this session. Direct fetches of PubMed, OMIM, Orphanet, ClinGen, gnomAD, Monarch and NCBI pages were refused by the network proxy. One full-text article (Sanchez-Jimeno 2021, PMC8471078) was read directly. All other facts come from indexed abstracts and repository records returned by web search.

- Quotes marked "abstract" come from those search snippets.
- PMIDs given were seen in retrieved records. Some came only from repository or mirror records and are flagged.
- Ontology IDs (HPO, GO, CL, UBERON, NCIT) are **suggestions** and were not checked against the ontology servers.
- Anything not retrieved is marked "not retrieved."

---

## 1. Disease Information

**Overview.** AUTS2 syndrome is a rare autosomal dominant neurodevelopmental disorder. Its main features are:
- global developmental delay or intellectual disability (GDD/ID), ranging from borderline to severe
- autism or autistic traits, and ADHD
- microcephaly, short stature and feeding difficulties
- hypotonia or spasticity
- a recognisable facial appearance

The landmark delineation was Beunders et al. 2013 (AJHG, **PMID 23332918**). From diagnostic testing of 49,684 individuals they found 24 exonic AUTS2 microdeletions. Abstract: *"Comparison of 17 well-characterized individuals enabled identification of a variable syndromic phenotype including ID, autism, short stature, microcephaly, cerebral palsy, and facial dysmorphisms."*

**Identifiers**

| Resource | ID / label | Status |
|---|---|---|
| MONDO | MONDO:0014361 | Given in the brief; Monarch page not reachable |
| OMIM (phenotype) | #615834, Intellectual developmental disorder, autosomal dominant 26; MRD26 | Seen in a search result title |
| OMIM (gene) | *607270, AUTS2 | Seen in a search result |
| Orphanet | Listed as "Autism spectrum disorder due to AUTS2 deficiency" (synonyms: AUTS2 syndrome, MRD26) ([Global Genes](https://globalgenes.org/disorder/autism-spectrum-disorder-due-to-auts2-deficiency/); [NORD/MONDO](https://rarediseases.org/mondo-disease/autism-spectrum-disorder-due-to-auts2-deficiency/)) | ORPHA number not retrieved |
| ICD-10 / ICD-11 / MeSH | — | Not retrieved; no disease-specific MeSH heading was confirmed |
| ClinGen | AUTS2 → syndromic intellectual disability: **Definitive**, approved 09/01/2020; mechanism haploinsufficiency ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/26053)) | From search snippet |

**Synonyms:** AUTS2 syndrome; AUTS2-related syndrome; autism spectrum disorder due to AUTS2 deficiency; MRD26; intellectual disability type 26; mental retardation, autosomal dominant 26.

**Source type.** All information comes from aggregated case series and literature reviews of individual patients, not from EHR datasets. The main series are:
- Beunders 2013, 17 well-characterised individuals
- Beunders 2016 (J Med Genet 53:523–532), 13 patients including 6 adults; PMID 27075013, seen only in a repository record listing and not confirmed on PubMed ([JMG PDF](https://jmg.bmj.com/content/early/2016/04/13/jmedgenet-2015-103601.full.pdf))
- Sanchez-Jimeno 2021, 5 new patients plus 61 from the literature (**PMID 34573342**)
- Loberti 2025, 58 patients (**PMID 39953909**, Genet Med 27(6):101375; PMID from a UZH repository record)
- Erdogan 2025, 80 individuals with HX-domain and other variants (**PMID 40317680**, Am J Med Genet A 197(9):e64093)

---

## 2. Etiology

**Causal factor.** The cause is entirely genetic: heterozygous loss-of-function of AUTS2, through exonic deletions, translocations or inversions, truncating single-nucleotide variants (SNVs), or a distinct class of missense variants in the HX repeat.

- **Early evidence:**
  - Sultana et al. 2002 (Genomics 80:129–134) described monozygotic twins concordant for autism with a balanced t(7;20)(q11.2;p11.2) translocation disrupting AUTS2.
  - Kalscheuer et al. 2007 (Hum Genet 121:501–509) reported three unrelated patients with de novo balanced translocations disrupting AUTS2. The title states *"Mutations in autism susceptibility candidate 2 (AUTS2) in patients with mental retardation"* ([Springer](https://doi.org/10.1007/S00439-006-0284-0)).
  - PMIDs for both were not retrieved.
- **Dosage sensitivity.** ClinGen haploinsufficiency is "Sufficient evidence for dosage pathogenicity" (evaluated 2020-06-24), with no triplosensitivity evidence ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/26053)). In gnomAD, LoF observed/expected = 0.13, indicating strong LoF constraint ([GeneBe](https://genebe.net/gene/hg38/AUTS2)).

**Risk factors**
- **Genetic:** a pathogenic AUTS2 variant. Most occur de novo; an affected parent gives a 50% transmission risk under autosomal dominant inheritance. Beunders 2013 included 4 family members with exonic deletions, which shows familial transmission occurs.
- **Environmental:** none identified.

**Protective factors:** none reported.

**Gene–environment interactions:** none reported. CTD was not queried.

---

## 3. Phenotypes

**Frequencies.** These are pooled literature frequencies from Sanchez-Jimeno 2021, Table 1 (**PMID 34573342**, full text read; n = affected/evaluated). Abstract: *"GDD/ID in 98% of patients, microcephaly in 65%, feeding difficulties in 62%, ADHD or hyperactivity in 54%, and autistic traits in 52%."*

| Phenotype | Type | Freq. (literature) | Suggested HPO |
|---|---|---|---|
| Global developmental delay / ID | Sign / behavioural | 98.4% (60/61) | HP:0001263; HP:0001249 |
| Microcephaly | Physical | 65.4% (34/52) | HP:0000252 |
| Feeding difficulties | Symptom | 62.0% (31/50) | HP:0011968 |
| Hyperactivity / ADHD | Behavioural | 54.2% (13/24) | HP:0000752; HP:0007018 |
| Autism / autistic features | Behavioural | 51.9% (12/36)* | HP:0000729; HP:0000717 |
| Narrow mouth | Dysmorphic | 50.0% (16/32) | HP:0000160 |
| Hypertelorism | Dysmorphic | 43.8% (14/32) | HP:0000316 |
| Short stature | Physical | 42.6% (23/54) | HP:0004322 |
| Generalised hypotonia | Sign | 38.2% (21/55) | HP:0001290 |
| Cerebral palsy / spasticity / high tone | Sign | 36.5% (19/52) | HP:0100021; HP:0001257 |
| Sound sensitivity | Behavioural | 33.3% (27/52)* | HP:0002118 (hyperacusis, suggested) |
| Ptosis | Dysmorphic | 28.1% (9/32) | HP:0000508 |
| Structural brain anomaly | Imaging | 26.8% (11/41) | HP:0012443 |
| Kyphosis / scoliosis | Skeletal | 23.8% (10/42) | HP:0002808; HP:0002650 |
| Low birth weight | Neonatal | 20.4% (10/49) | HP:0001518 |
| Umbilical hernia | Physical | 11.1% (6/54) | HP:0001537 |
| PFO / atrial septal defect | Cardiac | 4.2% (1/24) | HP:0001655; HP:0001631 |

\*For these two rows the numerators and denominators in the source text do not match the stated percentages (12/36 ≈ 33%, 27/52 ≈ 52%). They are reproduced as given.

**Within the 5 new patients** (Sanchez-Jimeno abstract):
- *"ADHD and ASD or autistic features and mild GDD or ID, all in 4/5 patients (80%). Microcephaly and short stature were found in 60% … feeding difficulties, generalized hypotonia, and ptosis, were each found in 40%."*
- The authors propose ADHD and ASD as **core** features.

**Subtype-specific features**
- **Loberti 2025 (58 patients):**
  - Autistic behaviour, hyperactivity, learning difficulties and speech delay (HP:0000750) were common regardless of the type of defect.
  - Variants affecting **both isoforms** gave a recognisable appearance with microcephaly and a **broad nasal base**.
  - Behavioural problems were more frequent when only the **long isoform** was disrupted.
  - **Arthrogryposis** (HP:0002804) and stiff movements appeared only in SNV carriers ([RUG record](https://research.rug.nl/en/publications/auts2-related-syndrome-insights-from-a-large-european-cohort/)).
- **HX-repeat domain variants (Erdogan 2025, PMID 40317680):**
  - **Cerebellar anomalies** (HP:0001317) not seen with other AUTS2 variants
  - **Digit anomalies** (symphalangism, HP:0100264; distal phalangeal hypoplasia, HP:0009843) found only in this group
  - An overall phenotype resembling Rubinstein–Taybi syndrome ([Drexel record](https://researchdiscovery.drexel.edu/esploro/outputs/journalArticle/Further-Delineation-of-the-AUTS2-HX/991022197332604721))

**Onset, severity and course**
- Onset is congenital or in infancy: low birth weight, neonatal feeding problems, developmental delay.
- Severity is variable, with ID from borderline to severe; 3′ (exon 9–19) lesions are more severe (see §4).
- The course is static and neurodevelopmental, not degenerative. Beunders 2016 described 6 adults (JMG PDF).

**Quality of life.** No EQ-5D, SF-36 or disease-specific QoL data were found. The likely impact comes from ID, behavioural features (ADHD/ASD) and feeding difficulty in infancy, but this is inferred.

---

## 4. Genetic / Molecular Information

**Gene structure**
- AUTS2 has 19 exons: a less conserved 5′ region (exons 1–8) and a conserved 3′ region (exons 9–19).
- A **short C-terminal isoform** arises from an alternative transcription start site in exon 9 and is expressed in the human brain (Beunders 2013, PMID 23332918; Sanchez-Jimeno 2021).
- During neuronal differentiation, expression shifts from the long to the short isoform. The long isoform's first exons act as a repressor and the short-isoform region as an activator (Monderer-Rothkoff et al., Mol Psychiatry 2021;26(2), doi:10.1038/s41380-019-0409-1, PMID not retrieved; [HUJI record](https://cris.huji.ac.il/en/publications/auts2-isoforms-control-neuronal-differentiation/)).
- The **HX repeat** (histidine-rich, aa ~525–542, encoded by exon 9) recruits P300 (Liu et al. 2021, Mol Cell, **PMID 34637754**).

**Variant spectrum**
- ClinVar (accessed 15 July 2021) listed 96 pathogenic or likely pathogenic AUTS2 variants: 34 sequence variants and 62 deletions/duplications (Sanchez-Jimeno 2021).
- Variant classes:
  - exonic deletions (the most common)
  - balanced translocations and inversions with breakpoints in AUTS2
  - frameshift, nonsense and splice variants
  - in-frame 5′ deletions (milder)
  - HX-repeat missense variants. One example is the de novo **p.Thr534Pro (T534P)** in the histidine-rich domain (Fair et al. 2022, Brain, **PMID 35802027**).
- Loberti 2025 found recurrent SNVs in patients from different countries, suggesting mutational hotspots.

**Genotype–phenotype correlation**
- Beunders 2013 abstract: *"The dysmorphic features were more pronounced in persons with 3′ AUTS2 deletions."*
- Beunders 2016 reported milder phenotypes with small in-frame 5′ deletions and more severe phenotypes with haploinsufficiency of the full-length transcript.
- Sanchez-Jimeno 2021 compared median AUTS2 Syndrome Severity Score (ASSS): 8.5 (±5.2) for N-terminal variants (n=26) vs 15 (±4.8) for C-terminal variants (n=10), Mann–Whitney p = 0.03.

**Functional consequence**
- The main mechanism is loss of function (haploinsufficiency), supported by ClinGen.
- HX-repeat missense variants act through a specific interaction loss: *"mutations in the HX repeat of AUTS2 derived from affected individuals disrupt its interaction with P300"* (Liu 2021, PMID 34637754).

**Other genetic details**
- **Germline vs somatic:** germline, mostly de novo. Somatic AUTS2 alterations in cancer were not researched.
- **Allele frequency:** pathogenic alleles are essentially absent from gnomAD, as expected for a constrained gene (LoF o/e 0.13). Variant-specific frequencies were not retrieved.
- **Modifier genes:** none reported.
- **Epigenetics:** AUTS2 itself is a chromatin regulator (see §6). No disease-specific DNA methylation episignature was found in what was retrieved.
- **Chromosomal abnormalities:** 7q11.22 microdeletions; balanced t(7;20)(q11.2;p11.2) and other translocations or inversions disrupting AUTS2.

---

## 5. Environmental Information

No environmental, lifestyle or infectious contributors are known. This section is not applicable to this monogenic disorder.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. A heterozygous AUTS2 lesion (deletion, truncating SNV or rearrangement) **leads to** about 50% loss of AUTS2 protein, or loss of the long and/or short isoform depending on location (human genetics; ClinGen haploinsufficiency).
   - **Branch A:** 3′ (exon 9–19) lesions remove both isoforms, which **results in** a more severe phenotype, microcephaly and dysmorphism (PMID 23332918; 34573342; Loberti 2025).
   - **Branch B:** 5′ lesions affect only the long isoform, which **results in** a milder overall phenotype but more frequent behavioural problems (Loberti 2025).
   - **Branch C:** HX-repeat missense variants (exon 9) **disrupt** AUTS2–P300 binding, giving an RTS-like phenotype with cerebellar and digit anomalies (PMID 34637754; 40317680).
2. **Nuclear arm.** Loss of AUTS2 **leads to** failure of the non-canonical PRC1.3/PRC1.5–AUTS2 complex to activate neuronal genes.
   - Normally, the complex's CK2 component *"neutralizes PRC1 repressive activity, whereas AUTS2-mediated recruitment of P300 leads to gene activation"* (Gao et al. 2014, Nature 516:349, **PMID 25519132**). ChIP-seq showed that *"AUTS2 regulates neuronal gene expression through promoter association"* (in vitro/mouse).
   - NRF1 recruits AUTS2–ncPRC1.3 to specific brain gene targets (Liu 2021, PMID 34637754).
   - The background on PRC1 subcomplexes is from Gao et al. 2012, Mol Cell (PMID 22325352, from a Scopus record). The AUTS2–PCGF3/5 association reported in that paper was not confirmed in retrieved text.
3. **RNA arm.** AUTS2 also associates with proteins that regulate RNA transcription, splicing, localisation and stability. Its loss **leads to** dysregulation of AUTS2-associated transcripts (Castanza et al. 2021, Cereb Cortex, **PMID 34013328**; mouse).
4. Steps 2 and 3 together **result in** abnormal neural progenitor proliferation and neurogenesis:
   - Patient-derived cerebral organoids (T534P) show impaired growth, reduced NPC proliferation and disrupted NPC polarity; CRISPR correction rescues growth (PMID 35802027; human in vitro).
   - Zebrafish auts2 knockdown gives a smaller head and fewer neurons (Oksenberg 2013, PLoS Genet, **PMID 23349641**). Beunders 2013 showed microcephaly rescued by full-length or C-terminal AUTS2.
   - A 2024 bioRxiv preprint (not peer-reviewed) reports reduced intermediate progenitor division and fewer upper-layer neurons, with AUTS2 cooperating with PRC2.
   - These findings **lead to** **microcephaly** (the link is inferred from models plus human genotype–phenotype data).
5. **Cytoplasmic arm.** AUTS2 loss **leads to** impaired Rac1 activation and dysregulated Cdc42 in the cytoplasm and growth cones. *"AUTS2 activates Rac1 to induce lamellipodia but downregulates Cdc42 to suppress filopodia"*. This **results in** defective cortical neuronal migration and neurite outgrowth (Hori et al. 2014, Cell Rep, **PMID 25533347**; mouse).
6. **Circuit and synapse level.** Auts2 disruption **results in** excess excitatory synapses with no change in inhibitory synapses, i.e. E/I imbalance. This is accompanied by impaired social interaction and altered vocal communication (Hori et al. 2020, iScience, **PMID 32498016**; mouse).
   - In the cerebellum, AUTS2 in Purkinje cells is needed for climbing-fibre synapse elimination and translocation and for limiting parallel-fibre synapses. Its loss **leads to** motor-learning and vocal-communication deficits (Yamashiro 2020, iScience, **PMID 33305180**). This may relate to the cerebellar anomalies in HX-domain patients (inferred).
   - In the hippocampus, cortical Auts2 inactivation **leads to** dentate gyrus hypoplasia with agenesis of hilar mossy neurons and abnormal EEG spiking (PMID 34013328).
7. Steps 4–6 together **result in** ID, ASD, ADHD, motor abnormalities (hypotonia or spasticity) and possibly seizure susceptibility. The link from mouse to human for each specific clinical feature is inferred.

Upstream mechanisms are the chromatin and transcription control (step 2) and RNA processing (step 3). Downstream are progenitor output, migration, synaptogenesis and behaviour (steps 4–7).

### Checklist

| Category | Findings |
|---|---|
| Molecular pathways | Non-canonical PRC1.3/1.5 (RING1A/B, PCGF3/5), CK2 (CSNK2), P300/EP300, NRF1; Rac1/Cdc42 small-GTPase signalling. A later review reports AUTS2 binding to the Rac GEF P-REX1 (secondary source). |
| Protein features | Intrinsically disordered, low-complexity regions typical of RNA-binding proteins; mainly nuclear but also cytoplasmic (Biel et al. 2022 review, Front Mol Neurosci, **PMID 35431798**). |
| Cell types (suggested CL) | Neural progenitor cell (CL:0011020); intermediate progenitor; cortical excitatory neuron (CL:0008030); Purkinje cell (CL:0000121); cerebellar Golgi cell (CL:0001031); dentate gyrus granule cell (CL:0001033); hilar mossy cell. |
| Suggested GO terms | Positive regulation of transcription by RNA polymerase II (GO:0045944); neuron migration (GO:0001764); neuron projection development (GO:0031175); regulation of Rac protein signal transduction (GO:0035020); regulation of synapse assembly (GO:0051963); cerebral cortex development (GO:0021987); cerebellum development (GO:0021549); dentate gyrus development (GO:0021542). |
| Metabolic, immune, tissue damage | Not reported or not applicable. |
| Transcriptomics / proteomics | AUTS2 interactome in neonatal mouse cortex is enriched for RNA-processing proteins (PMID 34013328); ChIP-seq of AUTS2 targets (PMID 25519132). A 2025 bioRxiv preprint reports dual DNA/RNA binding in human cortical progenitors (not peer-reviewed). |
| Evolution | AUTS2 contains *"the most significantly accelerated genomic region differentiating humans from Neanderthals,"* mostly noncoding (PMID 23349641). |

---

## 7. Anatomical Structures Affected

**Primary organ.** The brain (UBERON:0000955):
- cerebral cortex (UBERON:0000956)
- hippocampus and dentate gyrus (UBERON:0002421; UBERON:0001885)
- cerebellum (UBERON:0002037), especially with HX-repeat variants

About 27% of patients have a structural brain anomaly.

**Secondary involvement**
- Skull and head size (microcephaly)
- Growth (short stature)
- Musculoskeletal (kyphosis or scoliosis; arthrogryposis with SNVs; digit anomalies with HX variants)
- Gastrointestinal (feeding difficulties)
- Face and eyes (ptosis, hypertelorism)
- Abdominal wall (umbilical hernia)
- Heart (rare septal defects)
- Urogenital and limb malformations were described in one Kalscheuer 2007 translocation patient.

**Subcellular localisation**
- Nucleus (GO:0005634) and chromatin (GO:0000785)
- Cytoplasm (GO:0005737) and growth cone (GO:0030426) (PMID 25533347)

**Laterality:** bilateral and symmetric (neurodevelopmental).

---

## 8. Temporal Development

- **Onset:** congenital. Low birth weight occurs in 20% and feeding difficulties appear in infancy. Developmental delay becomes evident in the first years.
- **Course:** chronic, lifelong and static. No progression or regression has been reported. Adult follow-up exists for 6 adults in Beunders 2016.
- **Remission:** none.
- **Critical periods:** prenatal and early postnatal cortical, hippocampal and cerebellar development, based on models: progenitor proliferation, migration, and postnatal Purkinje-cell synapse refinement (PMID 33305180). The early-intervention window for developmental therapies is inferred.

---

## 9. Inheritance and Population

- **Prevalence and incidence:** not established, and no Orphanet prevalence figure was retrieved. Over 60 patients had been reported by 2021, 58 in the European cohort (2025) and 80 in the 2025 HX review. In Beunders 2013, 24 exonic deletions were found among 49,684 individuals referred for diagnostic testing, about 1 in 2,000 in that referral population. This is not a population prevalence.
- **Inheritance:** autosomal dominant. Most cases are de novo, and familial transmission has been documented (Beunders 2013 family members).
- **Penetrance:** apparently high, with **variable expressivity**, especially by variant location. Formal penetrance estimates were not retrieved.
- **Not reported:** anticipation; germline mosaicism specific data; founder effects; a role for consanguinity; carrier frequency (not applicable to a dominant, mostly de novo disorder).
- **Demographics:** no ethnic, geographic or sex predilection reported. The case series are mostly European.

---

## 10. Diagnostics

**Genetic testing (the core of diagnosis)**
- **Chromosomal microarray (CMA):** detects the common exonic deletions and duplications (the 2013 cohort came from CMA diagnostic data).
- **Exome or genome sequencing:** detects SNVs and indels, including HX-repeat missense variants. Genome sequencing can also find balanced rearrangements with AUTS2 breakpoints.
- **Karyotype / FISH:** can identify balanced translocations or inversions.
- **Gene panels:** AUTS2 is included in ID/ASD panels (specific GTR panels not retrieved).
- **Not relevant:** mitochondrial testing, repeat-expansion testing.
- **Variant interpretation:** for deletions, location (5′ in-frame vs 3′) should be assessed, and the ASSS used for severity.

**Severity scoring.** The AUTS2 Syndrome Severity Score (ASSS) is the sum of 32 clinical features, defined in Beunders 2013 and 2016.

**Ancillary tests**
- Brain MRI: structural anomalies in about 27%; cerebellar anomalies with HX variants.
- EEG if seizures are suspected. Abnormal spiking was seen in mice; human seizure frequency was not retrieved.
- Echocardiography for septal defects.
- Spine evaluation for scoliosis.

**Omics.** No validated transcriptomic, proteomic or methylation biomarker was retrieved.

**Differential diagnosis** (Biel 2022 review, PMID 35431798; Erdogan 2025):
- **Rubinstein–Taybi syndrome** (CREBBP/EP300). Particularly relevant for HX-repeat variants, given the shared P300 mechanism.
- NONO syndrome
- TBR1 syndrome
- FBRSL1 syndrome
- Other syndromic ID/ASD disorders

**Clinical criteria.** No consensus diagnostic criteria exist; diagnosis is molecular.

**Screening.** No newborn or population screening. Cascade testing of parents is used for recurrence counselling.

---

## 11. Outcome / Prognosis

- **Survival:** no data on reduced life expectancy were found. Adults are described (Beunders 2016). No mortality data.
- **Morbidity:** lifelong ID and behavioural disability (ASD/ADHD), plus motor problems (hypotonia, spasticity or cerebral-palsy-like features in 36%).
- **Prognostic factors:**
  - variant location (3′/both isoforms more severe: ASSS 15 vs 8.5)
  - isoform involvement (long-isoform-only variants more often cause behavioural issues)
  - HX-repeat missense (RTS-like, cerebellar involvement)
- **QoL instruments:** none applied in the retrieved literature.

---

## 12. Treatment

No disease-specific, disease-modifying, gene or RNA therapy was found. No clinical trials registered specifically for AUTS2 syndrome were found (ClinicalTrials.gov not directly queried). Care is supportive and symptom-based, and the items below are standard ID/ASD care rather than AUTS2-specific evidence:

| Intervention | Suggested NCIT concept |
|---|---|
| Early developmental intervention; physical, occupational and speech therapy | Physical Therapy (NCIT C17097 suggested); Speech Therapy; Occupational Therapy |
| Feeding support / nutritional therapy in infancy | Nutritional Support |
| Behavioural therapy for ASD; ADHD management (pharmacotherapy per standard practice) | Behavioral Intervention |
| Orthopaedic management of scoliosis or contractures | Orthopedic Surgical Procedure |
| Antiseizure medication if epilepsy occurs | Anticonvulsant Agent |

Pharmacogenomics: not applicable. Treatment response data: none.

---

## 13. Prevention

- **Primary prevention:** not possible for de novo cases.
- **Genetic counselling:**
  - Affected individuals have a 50% recurrence risk for each child.
  - When parents test negative, recurrence risk is low but not zero, because parental germline mosaicism is possible (general principle; not AUTS2-specific data).
- **Prenatal or preimplantation testing:** possible when the familial variant is known.
- **Tertiary prevention:**
  - growth and feeding monitoring
  - developmental and behavioural surveillance
  - scoliosis screening
  - cardiac evaluation
- **Not applicable:** vaccines, public-health measures, environmental measures.

---

## 14. Other Species / Natural Disease

- **Natural disease:** no naturally occurring AUTS2 disease in animals was found (OMIA not queried).
- **Orthologs:** mouse *Auts2* and zebrafish *auts2* are used experimentally. Their NCBI Gene IDs were not retrieved.
- **Evolution:** the AUTS2 locus is highly conserved in its 3′ region and shows human-specific accelerated noncoding evolution (PMID 23349641).
- **Zoonotic potential:** none.

---

## 15. Model Organisms

| Model | Key phenotype | Recapitulation | PMID |
|---|---|---|---|
| Zebrafish auts2 morpholino knockdown | Smaller head, fewer neurons (midbrain, sensory, motor), reduced mobility; rescued by human AUTS2 mRNA | Microcephaly, motor deficits | 23349641; 23332918 |
| Mouse conventional *Auts2* KO | Homozygous neonatal lethal; neuronal migration and neuritogenesis defects through Rac1 | Cortical development | 25533347 |
| Mouse heterozygous *Auts2* | Impaired emotional control and cognitive memory (Hori 2015, PLoS One, **PMID 26717414**); vocal-communication deficits | Genetically matches human heterozygosity | 26717414; 33305180 |
| Mouse forebrain/CNS conditional KO | Developmental defects, slowed righting reflex; excess excitatory synapses, social and vocal deficits | ASD-like behaviour | 25519132; 32498016 |
| Mouse cortical cKO (Hevner lab) | Dentate gyrus hypoplasia, loss of hilar mossy neurons, abnormal EEG spiking | Hippocampal and seizure-related features | 34013328 |
| Mouse Purkinje-cell cKO | Defects in climbing- and parallel-fibre synapse refinement; motor-learning deficits | Cerebellar or motor features | 33305180 |
| Human patient iPSC cerebral organoids (T534P) | Reduced growth, reduced NPC proliferation and polarity; CRISPR rescue | Microcephaly in a human tissue model | 35802027 |
| Mouse ES-cell corticogenesis (heterozygous / truncating) | Increased cell death; premature neuronal differentiation | In vitro neurogenesis | Reported via search snippet; PMID not retrieved |

**Limitations**
- Homozygous mouse KO is lethal, whereas the human disease is heterozygous.
- Morpholino knockdown has off-target concerns, although rescue experiments partly address them.
- Facial dysmorphism, short stature and feeding problems are not well modelled.
- Organoid work is based on a single variant.

**Resources:** MGI and IMSR for *Auts2* alleles; ZFIN (ZDB-PUB-130201-20, ZDB-PUB-130131-8). Specific allele IDs were not retrieved.

---

## Key PMIDs

| PMID | Paper |
|---|---|
| 23332918 | Beunders 2013, AJHG, exonic deletions and C-terminal isoform |
| 27075013 | Beunders 2016, JMG, 13 patients (unconfirmed) |
| 34573342 | Sanchez-Jimeno 2021, Genes, frequencies and genotype–phenotype |
| 39953909 | Loberti 2025, Genet Med, 58-patient cohort |
| 40317680 | Erdogan 2025, AJMG-A, HX-domain phenotype |
| 25519132 | Gao 2014, Nature, AUTS2–PRC1 activation |
| 34637754 | Liu 2021, Mol Cell, NRF1/AUTS2/P300 and HX variants |
| 25533347 | Hori 2014, Cell Rep, Rac1 |
| 26717414 | Hori 2015, PLoS One, heterozygous mice |
| 32498016 | Hori 2020, iScience, synapses |
| 33305180 | Yamashiro 2020, iScience, cerebellum |
| 34013328 | Castanza 2021, Cereb Cortex, RNA metabolism and dentate gyrus |
| 23349641 | Oksenberg 2013, PLoS Genet, zebrafish and evolution |
| 35802027 | Fair 2022, Brain, organoids |
| 35431798 | Biel 2022, Front Mol Neurosci, review |
| 22325352 | Gao 2012, Mol Cell, PRC1 family |

**Sources consulted (web):**
- [PMC8471078](https://pmc.ncbi.nlm.nih.gov/articles/PMC8471078)
- [EUR repository – Beunders 2013](https://pure.eur.nl/en/publications/exonic-deletions-in-auts2-cause-a-syndromic-form-of-intellectual-/)
- [BVS – PMID 23332918](https://pesquisa.bvsalud.org/portal/resource/es/mdl-23332918)
- [JMG 2016 PDF](https://jmg.bmj.com/content/early/2016/04/13/jmedgenet-2015-103601.full.pdf)
- [RUG – Loberti 2025](https://research.rug.nl/en/publications/auts2-related-syndrome-insights-from-a-large-european-cohort/)
- [ZORA – Loberti 2025](https://www.zora.uzh.ch/entities/publication/c02cfca3-6a9c-4147-9374-f80334789ef1)
- [Drexel – Erdogan 2025](https://researchdiscovery.drexel.edu/esploro/outputs/journalArticle/Further-Delineation-of-the-AUTS2-HX/991022197332604721)
- [pubmed.gov/25519132](https://www.pubmed.gov/25519132/)
- [NYU Langone news](https://nyulangone.org/news/master-regulator-gene-long-tied-autism-disorders-can-stimulate-other-genes-involved-early-brain-development)
- [FAU – Liu 2021](https://cris.fau.de/publications/266481914)
- [DOAJ – Hori 2014](https://doaj.org/article/9a42077389734df494474d47a8d31655)
- [PMC4699902](https://pmc.ncbi.nlm.nih.gov/articles/PMC4699902)
- [PMC7267731](https://pmc.ncbi.nlm.nih.gov/articles/PMC7267731)
- [PMC7708818](https://pmc.ncbi.nlm.nih.gov/articles/PMC7708818)
- [PubMed 34013328](https://pubmed.ncbi.nlm.nih.gov/34013328/)
- [PMC3547868](https://pmc.ncbi.nlm.nih.gov/articles/PMC3547868)
- [pubmed.gov/35802027](https://www.pubmed.gov/35802027/)
- [Frontiers – Biel 2022](https://www.frontiersin.org/journals/molecular-neuroscience/articles/10.3389/fnmol.2022.858582/full)
- [HUJI – AUTS2 isoforms](https://cris.huji.ac.il/en/publications/auts2-isoforms-control-neuronal-differentiation/)
- [bioRxiv 2024.04.15.589462](https://www.biorxiv.org/content/10.1101/2024.04.15.589462.full.pdf)
- [Springer – Kalscheuer 2007](https://doi.org/10.1007/S00439-006-0284-0)
- [NCBI Gene 26053](https://www.ncbi.nlm.nih.gov/gene/26053)
- [GeneBe AUTS2](https://genebe.net/gene/hg38/AUTS2)
- [PSU – Gao 2012](https://pure.psu.edu/en/publications/pcgf-homologs-cbx-proteins-and-rybp-define-functionally-distinct-/)
- [Global Genes](https://globalgenes.org/disorder/autism-spectrum-disorder-due-to-auts2-deficiency/)
- [NORD/MONDO](https://rarediseases.org/mondo-disease/autism-spectrum-disorder-due-to-auts2-deficiency/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 0 |
| References weighed for topical relevance | 21 |
| On topic | 17 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1007/S00439-006-0284-0` (3 mentions) - Identifier did not resolve to a record
- `DOI:10.1038/s41380-019-0409-1` (1 mention) - Identifier did not resolve to a record
- `DOI:10.3389/fnmol.2022.858582` (2 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 52 |
| Resolved | 50 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 1 |
| Terms whose name was checked | 9 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014361` (2 mentions) - the report calls it "MONDO"; MONDO calls it **autism spectrum disorder due to AUTS2 deficiency**
- `HP:0002118` (1 mention) - the report calls it "hyperacusis, suggested"; HP calls it **Abnormal cerebral ventricle morphology**
- `HP:0000750` (1 mention) - the report calls it "Autistic behaviour, hyperactivity, learning difficulties and speech delay"; HP calls it **Delayed speech and language development**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `CL:0008030` (obsolete excitatory neuron) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002804` (1 mention) - the report calls it "Arthrogryposis"; HP calls it **Arthrogryposis multiplex congenita**, and lists "Arthrogryposis" among its other names
- `HP:0001317` (1 mention) - the report calls it "Cerebellar anomalies"; HP calls it **Abnormal cerebellum morphology**, and lists "Cerebellar abnormalities" among its other names