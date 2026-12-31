---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5
cached: false
start_time: '2026-12-29T18:47:15.141698'
end_time: '2026-12-29T18:57:07.358333'
duration_seconds: 592.22
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Fetomaternal Alloimmune Thrombocytopenia 3
  mondo_id: MONDO:0980725
  category: Complex
  causal_genes: ITGA2
  omim_id: OMIM:621267
  synonyms: FMAIT3; FNAIT type 3; HPA-5b-mediated fetal and neonatal alloimmune thrombocytopenia;
    Anti-HPA-5b (Bra) neonatal alloimmune thrombocytopenia; ITGA2-associated fetal
    and neonatal alloimmune thrombocytopenia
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
  - claude-fable-5
  - claude-haiku-5-5
  web_search_requests: 7
  num_turns: 22
  total_cost_usd: 3.769181679999999
  session_id: fb7372dc-8fda-4576-8eda-5cef32344f31
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 88
  retrieval_calls: 84
  assistant_text_blocks: 6
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderAuthError
  status_code: 403
  remedy: the API key is missing, invalid, or lacks access to this endpoint
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 24
reference_validation:
  total_references: 46
  verified: 39
  not_found: 0
  unverifiable: 7
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 4
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:35383895
  - PMID:7901236
  - PMID:41089465
  quotes_not_checkable: 1
  relevance_assessed: 39
  on_topic: 17
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 43
  verified: 39
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 35
  labels_matching: 33
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0980723
    reported_labels:
    - ITGB3*, HPA-1a
    ontology_label: fetomaternal alloimmune thrombocytopenia 1
  - term_id: MONDO:0980724
    reported_labels:
    - ITGA2B
    ontology_label: fetomaternal alloimmune thrombocytopenia 2
  not_configured: 3
  not_configured_terms:
  - OMIM:621267
  - MEDGEN:1896124
  - UMLS:C6065895
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Fetomaternal Alloimmune Thrombocytopenia 3
- **MONDO ID:** MONDO:0980725 (if available)
- **Causal gene(s):** ITGA2
- **OMIM:** OMIM:621267
- **Synonyms:** FMAIT3; FNAIT type 3; HPA-5b-mediated fetal and neonatal alloimmune thrombocytopenia; Anti-HPA-5b (Bra) neonatal alloimmune thrombocytopenia; ITGA2-associated fetal and neonatal alloimmune thrombocytopenia
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Fetomaternal Alloimmune Thrombocytopenia 3** covering all of the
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

I'll research Fetomaternal Alloimmune Thrombocytopenia 3 (ITGA2/HPA-5b-mediated FNAIT). First, let me load the web search tool.

I found the key identifiers and a notable scientific debate about this condition. Now let me retrieve the primary sources in detail.

Direct curl needs approval in this environment, so I'll route retrieval through the web-fetch agent and searches instead.

Strong sources gathered. Now I need the classic clinical series, the 2025 management review, ontology term verification, and variant/population data.

Nearly complete. Final round: the classic Kaplan 1991 clinical series, population frequencies, and animal-model literature.

All retrieval is done — I have the molecular, clinical, epidemiological, and ontology data from primary sources. Here is the full report.

---

# Disease Characteristics Research Report: Fetomaternal Alloimmune Thrombocytopenia 3 (FMAIT3)

**Interpretation note:** This report covers the disease defined by **MONDO:0980725 (fetomaternal alloimmune thrombocytopenia 3)** / **OMIM:621267**, the form of fetal and neonatal alloimmune thrombocytopenia (FNAIT) mediated by maternal alloantibodies against the **HPA-5b (Brᵃ) alloantigen carried on platelet glycoprotein Ia (integrin α2), encoded by *ITGA2* (HGNC:6137)**. The *ITGA2* gene here is not "mutated" in the classical Mendelian sense: FMAIT3 is an alloimmune incompatibility disease in which a common benign *ITGA2* polymorphism (HPA-5a/5b) differs between mother and fetus. The OMIM entry page itself (omim.org/entry/621267) returned HTTP 403 to automated retrieval in this session; identifiers and the OMIM-derived definition were instead verified through MONDO/OLS, NCBI MedGen, LOVD, and KEGG. A second caveat stated up front because it shapes the whole entry: **whether anti-HPA-5b actually causes severe FNAIT is actively disputed in the current literature** (see Sections 3, 6, and 11).

---

## 1. Disease Information

**Overview.** Fetomaternal alloimmune thrombocytopenia 3 (FMAIT3) is the subtype of fetal and neonatal alloimmune thrombocytopenia attributed to maternal IgG alloantibodies directed against the human platelet antigen HPA-5b (historically "Brᵃ"), an epitope created by a single amino-acid polymorphism of integrin α2 (platelet glycoprotein Ia, the α-subunit of the GPIa/IIa collagen receptor, encoded by *ITGA2*). A mother homozygous for HPA-5a who carries an HPA-5b–positive fetus (the 5b allele inherited from the father) can form anti-HPA-5b; the IgG crosses the placenta and binds fetal platelets, producing thrombocytopenia that typically presents neonatally with petechiae. The MedGen/OMIM definition states that fetomaternal alloimmune thrombocytopenia "is characterized by neonatal presentation of petechiae associated with thrombocytopenia" caused by maternal alloantibodies against paternally inherited platelet antigens, with most cases mild and rare cases complicated by intracranial hemorrhage ([MedGen C6065895](https://www.ncbi.nlm.nih.gov/medgen/?term=CN379741)). Anti-HPA-5b is the **second most frequent alloantibody implicated in NAIT in European-ancestry populations after anti-HPA-1a** (Peterson et al., *Transfusion* 2010, PMID 20883258: "maternal-fetal incompatibility for HPA-5 antigens is second only to incompatibility for HPA-1a as a cause of NAIT").

**Identifiers (all verified this session):**
- MONDO:0980725 (fetomaternal alloimmune thrombocytopenia 3) — label confirmed via [EBI OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0980725); no textual definition or synonyms in MONDO yet; flagged in MONDO subsets `rare` and `inferred_rare`; cross-references MEDGEN:1896124, OMIM:621267, UMLS:C6065895. **No Orphanet cross-reference exists.**
- OMIM: 621267 (FETOMATERNAL ALLOIMMUNE THROMBOCYTOPENIA 3; FMAIT3). Sibling entries: FMAIT1 = OMIM 621264 / MONDO:0980723 (*ITGB3*, HPA-1a) and FMAIT2 = OMIM 621266 / MONDO:0980724 (*ITGA2B*), per [KEGG H02979](https://www.kegg.jp/entry/H02979) and OLS. These OMIM/MONDO entries are new (the [LOVD disease record #07218](https://databases.lovd.nl/shared/diseases/07218) for FMAIT3 was created 2025-12-13), which is why Orphanet, GeneReviews, and ICD lack dedicated entries.
- MedGen: UID 1896124, Concept ID C6065895 (concept CN379741 was replaced by C6065895); MedGen hierarchy places it under "Neonatal alloimmune thrombocytopenia."
- Parent/umbrella term: MONDO:0019415 (fetal and neonatal alloimmune thrombocytopenia), exact synonym "NAIT."
- Gene: *ITGA2*, HGNC:6137 (integrin subunit alpha 2), NCBI Gene 3673, chromosome 5q11.2 ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/3673), MedGen).
- ICD-10/ICD-11 and MeSH: no FMAIT3-specific code was retrievable this session; coding in practice uses general neonatal alloimmune thrombocytopenia codes (not independently verified here).

**Synonyms:** FMAIT3; FNAIT type 3; HPA-5b–mediated FNAIT; anti-HPA-5b (anti-Brᵃ) neonatal alloimmune thrombocytopenia; *ITGA2*-associated FNAIT. MedGen lists "FETOMATERNAL ALLOIMMUNE THROMBOCYTOPENIA 3; FMAIT3". Historical antigen names: Brᵃ (= HPA-5b), Brᵇ (= HPA-5a), and the Zav antigen system (equivalence noted in historical serology literature; the Br nomenclature is used in the defining papers cited below).

**Data provenance:** All information below is from aggregated disease-level resources and published cohorts/case series, not individual-patient EHR data.

## 2. Etiology

**Causal factor.** FMAIT3 is caused by maternal humoral alloimmunization against the HPA-5b epitope of fetal platelet GPIa. The antigen system was characterized serologically by Santoso et al. (*Br J Haematol* 1989;72:191–198, PMID 2757965), who immunoprecipitated the Brᵃ/Brᵇ antigens with maternal NAIT sera and localized them to glycoproteins Ia/IIa (apparent Mr 155,000/130,000 non-reduced), concluding the Br system is "the first platelet-specific alloantigen system on GPIa." The molecular basis was identified by Santoso et al. (*J Clin Invest* 1993;92:2427–2432, PMID 7901236, [DOI 10.1172/JCI116849](https://www.jci.org/articles/view/116849)): "a single A↔G polymorphism at base 1648" of GPIa cDNA, where "This single base change results in a substitution of Lys (AAG) in Br(a) to Glu (GAG) in Brb at amino acid residue 505." In HPA nomenclature: **HPA-5a = Glu505 (GAG) = Brᵇ; HPA-5b = Lys505 (AAG) = Brᵃ** (confirmed in Peterson et al. 2010, PMID 20883258). In current variant nomenclature this is *ITGA2* c.1600G>A, rs1801106, described as **E534K** in precursor-protein numbering (the ~29-residue difference reflects signal-peptide inclusion): "A single nucleotide polymorphism in the integrin α2 gene ITGA2 (rs1801106; G1600A) creates the non-conservative amino acid substitution E534K, the basis of the human platelet alloantigen system HPA-5" ([Haematologica 2012 article](https://haematologica.org/article/view/6312); rs1801106 also listed as the HPA-5 variant in the [Versiti HPA database](https://versiti.org/products-services/human-platelet-antigen-hpa-database/hpa-gene-database)).

**Genetic risk factors:**
- *Obligate configuration:* mother lacking HPA-5b (HPA-5a/5a); fetus HPA-5b–positive via the paternal allele. In the Dutch national cohort, 79% (38/48) of multigravida anti-HPA-5b cases were HPA-5 incompatible versus an expected 52% by allele frequencies — enrichment consistent with (but weaker than) causality; for anti-HPA-1a the figures were 100% observed vs 86% expected (de Vos et al., *Br J Haematol* 2021;195:595–603, PMID 34402048, DOI 10.1111/bjh.17731).
- *Maternal HLA:* an older prospective study found serologic HLA-DR6 in 8 anti-HPA-5b responders but also in 3 of 11 non-responders, concluding "The HLA allotypes do not predict the risk for NAIT due to HPA-1 or -5 alloimmunization" ([prospective study of maternal alloimmunization](https://scilit.com/publications/dc5113de539802081ee2f7e7aba3fd37)). This contrasts with the strong, clinically used HLA-DRB3\*01:01 association for anti-HPA-1a (Sachs et al., *Transfus Med Hemother* 2025;52:318–333, PMID 41089465, DOI 10.1159/000547985). No allele-level HLA-DRB1 mapping for anti-HPA-5b was retrievable.
- Sensitizing events: prior pregnancy with an HPA-5b–positive fetus; anti-Brᵇ (the reciprocal antibody) has been described in a polytransfused patient (PMID 2757965), indicating transfusion can also immunize against HPA-5 antigens.

**Environmental risk factors:** None established. This is not a toxin-, lifestyle-, or infection-driven disease; pregnancy itself (fetomaternal exposure to incompatible platelets) is the "exposure."

**Protective factors:** HPA-5 compatibility (fetus HPA-5a/5a, or mother HPA-5b-positive) precludes the disease. Populations with very low or absent HPA-5b allele frequency (e.g., HPA-5b was absent among 130 South American Amerindian chromosomes, Covas et al., *Eur J Haematol* 2000;65:128–131, PMID 10966174 — number flagged by my retrieval agent as summary-extracted; verify before database entry) have correspondingly little risk. For FNAIT generally, ABO incompatibility does **not** protect against HPA-1a immunization (Miserre et al. 2022, PMID 36431288, title finding); no HPA-5b-specific protective-factor studies were found.

**Gene–environment interaction:** The disease is intrinsically a gene-by-pregnancy interaction: a common genetic polymorphism becomes pathogenic only through the immunological environment of an incompatible pregnancy. No CTD-style chemical interactions are applicable.

## 3. Phenotypes

The phenotype is that of neonatal alloimmune thrombocytopenia, with a crucial caveat: severity attributable specifically to anti-HPA-5b is contested (details under each phenotype). Suggested HPO terms were all verified via OLS this session.

| Phenotype | Type | HPO | Onset/frequency/severity notes |
|---|---|---|---|
| Thrombocytopenia | laboratory abnormality | HP:0001873 (Thrombocytopenia) | Fetal/neonatal onset; in classic series may be severe, but case-control data show neonatal platelet counts in suspected FNAIT did not differ with vs without maternal anti-HPA-5b (Alm et al. 2022, PMID 35383895) |
| Petechiae | clinical sign | HP:0000967 (Petechiae) | The defining presenting sign per the OMIM-derived definition ("neonatal presentation of petechiae associated with thrombocytopenia") |
| Purpura/bruising | clinical sign | HP:0000979 (Purpura); HP:0000978 (Bruising susceptibility) | Common in symptomatic NAIT generally |
| Intracranial hemorrhage | clinical sign/complication | HP:0002170 (Intracranial hemorrhage) | In Kaplan's 39-case anti-HPA-5b series: 3 infants with intracerebral hemorrhage, 1 death (PMID 1873226). But Mueller-Eckhardt's 348-case series found **no** ICH in Brᵃ-mediated NAIT vs 14% in Zwᵃ(HPA-1a)-mediated NAIT (PMID 2563515), and in a Swedish neonatal ICH registry cohort anti-HPA-5b occurred in 2/105 (1.9%) — the rate expected by chance (Sachs et al. 2025, PMID 41089465) |
| Gastrointestinal and other mucosal hemorrhage | clinical sign | HP:0002239 (Gastrointestinal hemorrhage); HP:0000790 (Hematuria) | Components of "severe bleeding" outcomes in FNAIT cohorts; severe bleeding occurred in 4/40 (10%) anti-HPA-5b cases vs 14/129 (11%) anti-HPA-1a cases in the Dutch cohort (PMID 34402048) |
| Onset qualifiers | — | HP:0003623 (Neonatal onset); HP:0030674 (Antenatal onset) | Thrombocytopenia begins in utero once IgG transfer is established (~13 weeks; PMID 41089465); clinical recognition is usually at birth |

**Severity and progression:** When present, thrombocytopenia is typically transient, resolving over days as maternal IgG decays — e.g., in the Peterson 2010 case the platelet count was 38×10⁹/L at birth, 39 on day 4, normal by day 8 (PMID 20883258). Mueller-Eckhardt et al. reported that in Brᵃ-NAIT "most children recovered without specific therapy" (PMID 2563515). Kaplan et al. reported two children with CNS sequelae in the neonatal period among the 39 cases (PMID 1873226).

**Frequency among those with the antibody:** critically low. Mueller-Eckhardt gave a NAIT frequency of only 19% for Brᵃ incompatibility versus 78% for Zwᵃ (PMID 2563515); Alm et al. found only "weak" evidence "that a small proportion of women with anti-HPA-5b give birth to newborns with mild thrombocytopenia" (PMID 35383895). A 2000 study of 17 mothers with HPA-5b antibodies found all offspring had normal platelet counts ([Springer, Platelets 2000](https://link.springer.com/article/10.1007/s002779900153)).

**Quality of life:** No HPA-5b-specific QoL instrument data exist. For FNAIT generally, a 2026 qualitative study examined the lived experience of affected families (de Kreij et al., PMID 42775122, title retrieved; content not reviewed). Long-term QoL burden tracks with ICH-related neurodisability when it occurs.

## 4. Genetic/Molecular Information

- **Gene:** *ITGA2* — HGNC:6137 (integrin subunit alpha 2); NCBI Gene 3673; 5q11.2; RefSeqGene NG_ (MedGen lists RefSeqGene record 195546896). GeneCards notes *ITGA2* is also associated with platelet-type bleeding disorder 9 and FMAIT1-related entries ([GeneCards](https://www.genecards.org/card/ITGA2); note: the GeneCards snippet's linkage of ITGA2 to "fetomaternal alloimmune thrombocytopenia 1" appears to be a GeneCards indexing artifact — OMIM assigns FMAIT1 to *ITGB3* per KEGG).
- **The antigen-defining variant:** *ITGA2* c.1600G>A, rs1801106, p.Glu505Lys in mature-protein numbering (reported as base 1648 A↔G in the original 1993 cDNA numbering; PMID 7901236) / E534K in precursor numbering ([Haematologica](https://haematologica.org/article/view/6312)). G (Glu) = HPA-5a; A (Lys) = HPA-5b. **This is a benign common polymorphism, not a pathogenic variant** — it has no ACMG pathogenicity classification in the Mendelian sense; disease arises from maternal–fetal genotype mismatch. Functionally neutral: "Platelets homozygous for Br(a) or Brb adhered equally well to collagen types I, III and V" (PMID 7901236), and surface α2β1 levels do not differ by HPA-5 allele ([Haematologica 2012](https://haematologica.org/article/view/6312/33515)).
- **Allele frequencies:** HPA-5a ≈ 0.89, HPA-5b ≈ 0.11 in the populations referenced by Peterson et al. (PMID 20883258); rs1801106 MAF 0.0976 in one cohort vs 0.0918 in ExAC ([PMC7036567](https://pmc.ncbi.nlm.nih.gov/articles/PMC7036567)); Taiwan blood donors 1.5% HPA-5b (Pai et al. 2013, PMID 23865077); Malta: 22.0% HPA-5a/5b + 0.6% 5b/5b carriers ([mmsjournals](https://mmsjournals.org/index.php/mmj/article/download/418/1206/7909)); Brazil (Belo Horizonte) HPA-5a allele 0.8525 (Silva-Malta 2018, PMID 30574056); Amerindians: HPA-5b absent (PMID 10966174, flagged above). Per-population gnomAD values were not retrieved this session.
- **Germline vs somatic:** germline polymorphism in both mother and fetus; no somatic component.
- **Rare third alleles:** an *ITGA2* nucleotide 1601 G>T variant (Val505, "GTG") was found in a father during a NAIT investigation — a third HPA-5 allele of unknown frequency (Peterson et al., *Transfusion* 2010;50:1855–1856, PMID 20883258).
- **Modifier genes:** The *ITGA2* −52C/T and 807C/T promoter/silent polymorphisms modulate α2β1 receptor density on platelets, but 807C/T "is not associated with a risk for maternal–fetal human platelet antigen-5 incompatibility" ([Platelets 2000](https://link.springer.com/article/10.1007/s002779900153)); an *ITGA2* haplotype (−52C/T, 807C, 1648A) is more prevalent in African than Caucasian/Asian populations ([PMC3417737](https://pmc.ncbi.nlm.nih.gov/articles/PMC3417737)). Maternal HLA (serologic DR6) is a weak, non-predictive candidate modifier of immunization (Section 2).
- **Epigenetics, chromosomal abnormalities:** none implicated; no data retrieved and none expected for an alloimmune mechanism.

## 5. Environmental Information

Not applicable in the toxicological sense. No environmental toxins, lifestyle factors, or infectious agents are implicated in FMAIT3 in any source retrieved. The only "exposures" of relevance are immunizing events: incompatible pregnancy and, for anti-HPA-5 antibodies generally, platelet-containing transfusion (anti-Brᵇ arose in a polytransfused patient; PMID 2757965).

## 6. Mechanism / Pathophysiology

**Causal chain (anti-HPA-5b FNAIT model):**

1. The fetus inherits the paternal *ITGA2* HPA-5b allele (c.1600A; Lys505 on mature GPIa), and fetal platelets express the HPA-5b epitope on the GPIa/IIa (integrin α2β1) collagen receptor — *demonstrated* (PMID 7901236, PMID 2757965).
2. Fetomaternal passage of fetal platelets/antigen leads to maternal B-cell alloimmunization in an HPA-5a/5a mother, resulting in class-switched IgG anti-HPA-5b — *demonstrated serologically* (maternal anti-Brᵃ sera from NAIT pregnancies, PMID 2757965); the precise sensitizing-cell route is inferred from the general FNAIT model.
3. Maternal IgG binds FcRn on syncytiotrophoblast (CL:0000525 (syncytiotrophoblast cell)) in the placenta (UBERON:0001987 (placenta)), which results in active transplacental transfer into the fetal circulation beginning around week 13 — *demonstrated for IgG generally*: "FcRn in syncytiotrophoblast is essential for active transfer of maternal IgG to the fetus. Transfer starts about 13 weeks" (Sachs et al. 2025, PMID 41089465).
4. Anti-HPA-5b IgG opsonizes fetal platelets (CL:0000233 (platelet)) by binding GPIa — *demonstrated in vitro* (MAIPA capture with GPIa/IIa monoclonals Gi14 and 12F1, PMID 2757965).
5. Opsonized platelets are presumed to be cleared by Fcγ-receptor–bearing macrophages (CL:0000235 (macrophage)) of the reticuloendothelial system (spleen UBERON:0002106 (spleen), liver UBERON:0002107 (liver)), leading to fetal/neonatal thrombocytopenia — *inferred from the general FNAIT/immune-platelet-clearance model; not directly demonstrated for anti-HPA-5b in any source retrieved this session*. Relevant process terms: GO:0006909 (phagocytosis).
6. Thrombocytopenia impairs primary hemostasis (GO:0007596 (blood coagulation) context), which can result in petechiae, purpura, and — in the most severe (and, for this antibody, disputed) cases — intracranial hemorrhage in the brain (UBERON:0000955 (brain)) — *demonstrated association for FNAIT overall; causality for anti-HPA-5b specifically is contested* (PMID 35383895 vs PMID 34402048).
7. Postnatally, cessation of antibody supply plus catabolism of transferred IgG leads to spontaneous platelet recovery within ~1–2 weeks — *demonstrated clinically* (day-8 normalization, PMID 20883258; "most children recovered without specific therapy," PMID 2563515).

**Branch point — why anti-HPA-5b disease is milder/disputed:** The target antigen density is very low. Direct binding measurements found **6,470 ± 500 anti-GPIa/IIa binding sites per platelet versus 51,500 ± 3,900 for GPIIb/IIIa** (the HPA-1a carrier) (Santoso et al. 1989, PMID 2757965); a review cites ~800–2,800 GPIa/IIa copies/platelet ([Haematologica](https://haematologica.org/article/view/6312)). Low epitope density plausibly limits opsonization and clearance — *inferred, not demonstrated*. The epidemiological branch: Alm/Bein and colleagues concluded after systematic review plus an 817-family cohort that the evidence "does not support the hypothesis that anti-HPA-5b antibodies cause severe thrombocytopenia" and the association "may be coincidental" (PMID 35383895), while de Vos et al. found comparable severe-bleeding rates to anti-HPA-1a (10% vs 11%) and concluded anti-HPA-5b "can be associated with severe neonatal bleeding symptoms," while calling for prospective data (PMID 34402048; see also the commentary by Curtis, "Are HPA-5b antibodies a significant cause of FNAIT and associated bleeding or merely an incidental finding?", PMID 34402050).

**Mechanisms *not* engaged:** Unlike anti-HPA-1a/anti-β3, there is no evidence anti-HPA-5b impairs platelet function — anti-Brᵃ/anti-Brᵇ "did not block adhesion" to collagen (PMID 7901236). The anti-angiogenic mechanism proposed for β3-mediated ICH — in mouse FNAIT models "Only anti–β3 integrin–mediated FNAIT reduced brain and retina vessel density, impaired angiogenic signaling, and increased endothelial cell apoptosis, all of which were abrogated by maternal administration of intravenous immunoglobulin" (Yougbaré et al., *J Clin Invest* 2015, [JCI 77820](https://www.jci.org/articles/view/77820/cite)) — depends on β3 integrin's endothelial expression and has no demonstrated α2 counterpart; this is a mechanistic reason why GPIbα- (and plausibly GPIa-) targeted antibodies cause less ICH despite similar platelet drops.

**Relevant molecular function/process terms:** GO:0005518 (collagen binding) and GO:0007155 (cell adhesion) — the normal functions of α2β1/GPIa-IIa; GO:0070527 (platelet aggregation) — intact in both HPA-5 genotypes; GO:0006958 (complement activation, classical pathway) — a theoretical effector arm, not demonstrated for anti-HPA-5b in retrieved sources. No transcriptomic, proteomic, metabolomic, single-cell, or CRISPR-screen datasets specific to FMAIT3 were found.

## 7. Anatomical Structures Affected

- **Primary:** circulating blood — UBERON:0000178 (blood); the affected cell is the fetal/neonatal platelet CL:0000233 (platelet) (and by extension its precursor, the megakaryocyte CL:0000556 (megakaryocyte), though megakaryocyte injury by anti-HPA-5b is not documented in retrieved sources).
- **Interface organ:** placenta UBERON:0001987 (placenta), specifically syncytiotrophoblast CL:0000525 (syncytiotrophoblast cell) as the FcRn-mediated conduit (PMID 41089465).
- **Clearance organs (inferred):** spleen UBERON:0002106 (spleen), liver UBERON:0002107 (liver); effector cell macrophage CL:0000235 (macrophage); antibody source B cell CL:0000236 (B cell) / plasma cell CL:0000786 (plasma cell).
- **Secondary (bleeding sites):** skin UBERON:0002097 (skin of body) (petechiae/purpura); brain UBERON:0000955 (brain) (ICH, when it occurs); gastrointestinal tract and urinary tract in severe bleeding phenotypes. Bone marrow UBERON:0002371 (bone marrow) is the site of compensatory thrombopoiesis.
- **Subcellular:** the antigen is on the plasma-membrane integrin α2β1 (VLA-2) complex; epitope expression is independent of GPIIb/IIIa (normal Brᵇ expression on thrombasthenic platelets, PMID 2757965) and independent of sialic acid (PMID 7901236).
- **Lateralization:** not applicable; ICH lesions are focal but without characteristic laterality (one case-series example: a small right thalamic intraparenchymal hemorrhage in a NAIT infant — albeit from a different low-frequency antigen; PMID 19821948).

## 8. Temporal Development

- **Onset:** congenital/antenatal. Maternal IgG transfer begins ~week 13 (PMID 41089465), so fetal thrombocytopenia can develop from the second trimester; clinical presentation is at birth (HP:0003623 (Neonatal onset), with biological onset HP:0030674 (Antenatal onset)). In FNAIT generally, ICH when it occurs usually happens **in utero**, often before 28 weeks (PMID 41089465). A possible antenatal presentation described for FNAIT: subamniotic hemorrhage (Giesbers et al. 2022, PMID 35021176, title retrieved).
- **Course:** acute, self-limited. The nadir may occur after birth — platelet counts "often fall after birth," so monitoring every 4–24 h is advised (PMID 41089465) — followed by recovery within roughly 1–2 weeks as maternal IgG is catabolized (day-8 normalization, PMID 20883258; recovery without specific therapy in most Brᵃ cases, PMID 2563515).
- **Remission:** spontaneous and complete in hematological terms; neurological sequelae of ICH are permanent (2 of 39 with CNS sequelae in Kaplan's series, PMID 1873226).
- **Recurrence across pregnancies:** FNAIT tends to recur and the first affected pregnancy is usually the index diagnosis. For FNAIT overall, ~70% recurrence of severe thrombocytopenia after a severely thrombocytopenic sibling (10/14 in the Norwegian cohort; PMID 41089465). Kaplan et al. judged subsequent pregnancies after an anti-HPA-5b–affected child to be high-risk (PMID 1873226). The critical intervention window is antenatal (from 12–24 weeks; Section 12).

## 9. Inheritance and Population

- **Inheritance pattern:** Not a Mendelian disease of the affected child. Susceptibility is determined by the maternal–fetal *ITGA2* genotype combination (mother 5a/5a, fetus 5a/5b or 5b/5b) plus a maternal immune response. OMIM lists it as a distinct phenotype entry rather than a classically inherited one (the LOVD record's inheritance field is empty; [LOVD #07218](https://databases.lovd.nl/shared/diseases/07218)). There is no penetrance in the usual sense; the key conditional probability is that **only ~19% of Brᵃ-incompatible pregnancies with maternal antibody produced NAIT** in the Mueller-Eckhardt series (vs 78% for Zwᵃ; PMID 2563515). No anticipation, germline mosaicism, founder effect, or consanguinity effect is documented.
- **Antibody epidemiology:** pooled prevalence of anti-HPA-5b 1.96% (n = 3,113) in unselected pregnant women of European descent vs 3.4% (n = 5,003) in suspected-FNAIT pregnancies (Alm et al. 2022, PMID 35383895; given as 1.92% vs 3.32% in Sachs 2025, PMID 41089465); 3.2% of 500 ever-pregnant female blood donors (PMID 41089465). In the Dutch national referral cohort anti-HPA-5b was found in 60/1,864 (3.2%) of suspected FNAIT cases vs anti-HPA-1a in 161 (8.6%) (PMID 34402048). Anti-HPA-5b is credited with **7–16% of serologically resolved FNAIT cases** ([PMC4317092](https://pmc.ncbi.nlm.nih.gov/articles/PMC4317092)) or **10–15%** (PMID 41089465), second to anti-HPA-1a (~75–80%).
- **Disease epidemiology (FNAIT overall, for context):** incidence estimates range ~1:350–1:1,000 live births to ~1:1,500 across reviews ([PMC4317092](https://pmc.ncbi.nlm.nih.gov/articles/PMC4317092), [Dovepress review](https://www.dovepress.com/neonatal-alloimmune-thrombocytopenia-peer-reviewed-fulltext-article-IJCTM), [PMC5402885](https://pmc.ncbi.nlm.nih.gov/articles/PMC5402885)); Sachs et al. 2025 give severe FNAIT ≈ 40/100,000 newborns (1:2,500) and FNAIT with ICH ≈ 10/100,000 (1:10,000) (PMID 41089465). **No incidence figure specific to confirmed HPA-5b-caused disease exists**, and given the causality debate any such figure would be model-dependent.
- **Population demographics:** HPA-5b allele frequency ~0.11 in European-ancestry populations (PMID 20883258), ~1.5% in Taiwan (PMID 23865077), absent in studied Amerindian populations (PMID 10966174, flagged), with notably high carrier rates reported in Malta (22.6% of sample carrying ≥1 5b allele; [Malta Medical Journal](https://mmsjournals.org/index.php/mmj/article/download/418/1206/7909)). In Japanese populations anti-HPA-4b, not anti-HPA-5b, dominates clinically evident FNAIT (PMID 41089465); a combined anti-HPA-4b + anti-HPA-5b severe FNAIT family was reported from Japan (Kiyokawa et al. 2023, PMID 36797397, title retrieved). Clinically apparent FNAIT cases are more often male (PMID 41089465). Indian-population HPA variant landscapes have been catalogued from 1,029 whole genomes (Rophina et al. 2023, PMID 37160415, title retrieved).

## 10. Diagnostics

- **Index laboratory finding:** isolated neonatal thrombocytopenia (platelet count; e.g., 38×10⁹/L at birth in the Peterson case) in a well-appearing newborn, with normal maternal platelet count. (Characteristics distinguishing NAIT from non-NAIT neonatal thrombocytopenia were studied by Zemer et al. 2023, PMID 37027241, title retrieved.)
- **Antibody detection (the diagnostic cornerstone):** the **MAIPA assay** — monoclonal antibody-specific immobilization of platelet antigens (Kiefel et al., *Blood* 1987;70:1722–1726, PMID 2445398) — remains "the gold standard in platelet serology and is robust against HLA class I antibodies"; for HPA-5, GPIa/IIa-specific capture antibodies (historically Gi14, 12F1; PMID 2757965) are used, often with maternal serum crossmatched against paternal platelets (PMID 41089465). A quantitative MAIPA for anti-HPA-1a, -3a and -5b has inter-assay CVs of 3.2–6.3% for anti-HPA-5b (Li et al., *Platelets* 2018, PMID 28406722). The bead-based **PakLx** assay screens for anti-HPA-1a and anti-HPA-5b in ~3 hours (vs up to 8 for MAIPA) (PMID 41089465). Important pitfall: anti-HPA-5b is found in ~2% of *all* pregnancies (PMID 35383895), so detecting it does not prove causation — alternative causes of neonatal thrombocytopenia must still be considered (illustrative: the Peterson 2010 case with anti-HPA-5-system workup turned out to have trisomy 21–associated thrombocytopenia, PMID 20883258).
- **Genotyping:** parental and neonatal HPA genotyping for HPA-1, -2, -3, -4, -5, -6, -9, -15 (add HPA-21 for Asian-ancestry parents) is recommended to confirm serology (PMID 41089465). For HPA-5, the original method was MnlI RFLP of RT-PCR products (PMID 7901236); current methods include SSP-PCR, NGS panels, and MALDI-TOF MS genotyping (case report, Chen et al. 2026, PMID 43059098, title retrieved).
- **Non-invasive prenatal fetal genotyping** from maternal cell-free DNA is preferred from ~12 weeks over amniocentesis/CVS (which risk boosting immunization); requires fetal fraction ≥~4% (PMID 41089465); droplet-digital-PCR platelet-antigen NIPT is in clinical use (Calandrini et al. 2025, PMID 39647598, title retrieved) and NGS-based fetal typing is being validated (Wienzek-Lischka et al. 2025, PMID 41095891, title retrieved).
- **What is *not* useful:** antibody titers do not predict severity or ICH (between-lab variation up to 144%); no non-invasive method estimates fetal platelet count; cordocentesis is reserved for exceptional cases (PMID 41089465).
- **Imaging:** fetal ultrasound surveillance (every 2 weeks in the FREESIA-3 protocol, PMID 41290206); for neonatal bleeding, MRI is preferred for recent, extracerebral and infratentorial bleeds (PMID 41089465).
- **Clinical criteria/guidelines:** international evidence-based recommendations: Lieberman et al., *Br J Haematol* 2019;185:549–562 (PMID 30828796); updated review Sachs et al. 2025 (PMID 41089465).
- **Differential diagnosis:** other-antibody FNAIT (HPA-1a, -1b, -3a, -4b, -15, anti-CD36, low-frequency antigens — Peterson et al. 2010, PMID 19821948: "Maternal immunization against low-frequency PLT-specific alloantigens should be considered in cases of apparent NATP not resolved by conventional serologic and molecular testing"), maternal ITP with transplacental autoantibody (PMID 42317662, title retrieved), sepsis/consumption, and genetic thrombocytopenias including trisomy 21 (PMID 20883258).
- **Screening:** there is no population FNAIT screening program; notably, **a consensus panel recommended that FNAIT screening should *not* include anti-HPA-5b** (PMID 41089465).

## 11. Outcome/Prognosis

- **Overall:** for anti-HPA-5b-associated NAIT the hematological prognosis is excellent; thrombocytopenia is transient and "most children recovered without specific therapy" (PMID 2563515).
- **Mortality/severe morbidity:** in the worst published series, 3/39 anti-HPA-5b cases had intracerebral hemorrhage with 1 death and 2 infants with neonatal CNS sequelae (Kaplan et al. 1991, PMID 1873226). The Dutch cohort found severe bleeding in 4/40 (10%) anti-HPA-5b cases, statistically similar to anti-HPA-1a (11%) (PMID 34402048). Against this, the German single-center analysis of 817 suspected-FNAIT families found no association of anti-HPA-5b with neonatal platelet count, and ICH-registry data showed anti-HPA-5b at background prevalence (1.9%) among ICH cases (PMID 35383895; PMID 41089465). For FNAIT overall (dominated by HPA-1a), ICH carries 30–50% perinatal mortality (PMID 41089465) — this figure should not be applied to FMAIT3 specifically.
- **Prognostic factors:** for subsequent pregnancies, the strongest predictor in FNAIT generally is the severity/ICH history of the prior affected sibling (PMID 41089465); antibody detection itself has limited predictive value, and for anti-HPA-5b specifically even HPA incompatibility plus antibody gave only ~19% NAIT frequency historically (PMID 2563515). No validated prognostic biomarker exists for anti-HPA-5b.
- **Quality of life/disability:** determined almost entirely by whether ICH with sequelae occurred; no FMAIT3-specific EQ-5D/SF-36 data exist.

## 12. Treatment

No treatment is specific to FMAIT3; management follows general FNAIT practice, with the important nuance that expert consensus now treats standard-risk anti-HPA-5b pregnancies more conservatively.

- **Postnatal management:** platelet transfusion — NCIT:C15366 (Platelet Transfusion) — for platelet count <25×10⁹/L in a mature newborn without internal hemorrhage; target ≥100×10⁹/L initially for life-threatening bleeding, then ≥50 for ~1 week; **HPA-selected platelets (from HPA-1a- and HPA-5b-negative donors) should be used when available, but non-selected platelets are acceptable and donor search must never delay transfusion**; transfuse on suspicion of ICH before imaging; postnatal IVIG alone or with steroids adds no benefit (all Sachs et al. 2025, PMID 41089465). Random-donor platelets produced satisfactory responses in NAIT cases from low-frequency antibodies (PMID 19821948). Historical series also used IVIG 1.0–2.0 g/kg for persistent thrombocytopenia ([PMC5402885](https://pmc.ncbi.nlm.nih.gov/articles/PMC5402885)). Registries of HPA-typed platelet donors support provision of compatible units (Li et al. 2021, PMID 34074844, title retrieved).
- **Antenatal management of a subsequent pregnancy:** weekly maternal **IVIG** — NCIT:C121331 (Intravenous Immunoglobulin Therapy) — typically 1 g/kg/week (range 0.4–2), started at 12–16 weeks for high-risk (prior sibling ICH) or 20–24 weeks for standard-risk pregnancies; use is off-label; antenatal corticosteroids (e.g., prednisone, NCIT:C770 (Prednisone)) are not recommended in standard-risk pregnancies and lack consensus in high-risk ones; **intrauterine platelet transfusions should no longer be performed** (PMID 41089465). A systematic review found comparable ICH outcomes across antenatal strategies, with weekly IVIG ± corticosteroids as the standard ([PMC5402885](https://pmc.ncbi.nlm.nih.gov/articles/PMC5402885)); effectiveness data for antenatal IVIG in recurrent FNAIT: Zloto et al. 2025 (PMID 41097884, title retrieved). **For anti-HPA-5b specifically:** the consensus panel did not endorse IVIG in standard-risk anti-HPA-5b pregnancies but did vote for IVIG in high-risk anti-HPA-5b pregnancies — described by Sachs et al. as an ethical dilemma "not necessarily supported by epidemiological evidence" (PMID 41089465). Kjeldsen-Kragh et al. have argued that low-risk pregnancies do not require IVIG (2023, PMID 37685558, title retrieved).
- **Experimental — FcRn blockade:** **nipocalimab** — NCIT:C170891 (Nipocalimab) — an anti-FcRn monoclonal antibody intended to block transplacental IgG transfer: "Pharmaceutics that block placental transport are currently undergoing clinical trials and may replace IVIgs in the future" (PMID 41089465). Phase 3 trials: **FREESIA-3 / NCT06533098** (randomized open-label, nipocalimab 45 mg/kg IV weekly vs IVIG + prednisone from 12–18 weeks; primary endpoint death/severe bleeding or birth platelets <30×10⁹/L; recruiting since 2025-02-10; **eligibility includes anti-HPA-1a and/or anti-HPA-5b** — i.e., FMAIT3 pregnancies are enrollable) and **FREESIA-1 / NCT06449651** (double-blind placebo-controlled, anti-HPA-1a only; recruiting since 2024-11-11) (Bussel et al., *Am J Perinatol* 2026;43:1335–1344, PMID 41290206, DOI 10.1055/a-2753-9323; [ClinicalTrials.gov API](https://clinicaltrials.gov/api/v2/studies?query.term=nipocalimab%20FNAIT&format=json)).
- **Pharmacogenomics, gene/cell/RNA therapy, surgery, rehabilitation:** not applicable/none; delivery planning (mode/timing, e.g., cesarean section NCIT:C46088 (Cesarean Section) considerations) is institution-dependent and no specific recommendation was retrieved this session.

## 13. Prevention

- **Primary prevention:** none available for HPA-5. (An anti-HPA-1a prophylaxis analogous to anti-D was in a phase 2 trial, which was discontinued; PMID 41089465. Nothing comparable exists for HPA-5b.)
- **Secondary prevention:** identification of at-risk subsequent pregnancies after an affected index child, via maternal antibody testing, parental HPA genotyping, paternal zygosity, and non-invasive fetal *ITGA2* genotyping from cfDNA (Section 10), followed by risk-stratified antenatal IVIG (Section 12). **Population screening is not recommended for anti-HPA-5b** by consensus (PMID 41089465).
- **Tertiary prevention:** antenatal IVIG in high-risk anti-HPA-5b pregnancies; immediate availability of HPA-compatible platelets at delivery and cord platelet count when FNAIT is known prenatally; early imaging and transfusion to prevent ICH extension (PMID 41089465).
- **Counseling:** genetic/transfusion-medicine counseling about recurrence (per-pregnancy risk depends on paternal 5b zygosity), the contested severity evidence (PMID 35383895 vs PMID 34402048), and trial options (FREESIA-3). Women with anti-HPA-5b should also receive HPA-5b-negative platelets if they themselves ever need transfusion (standard practice; direct source not retrieved — flagged).
- **Immunization/public health/behavioral/prophylactic drugs:** not applicable.

## 14. Other Species / Natural Disease

No naturally occurring HPA-5/ITGA2-alloantigen FNAIT in non-human species was found in any source retrieved this session; the HPA-5 polymorphism is defined on the human gene, and OMIA-indexed veterinary analogs were not identified (not searched exhaustively — noted as a gap). Comparative points that are sourced:
- Orthologous gene: mouse *Itga2* (species NCBITaxon:10090 (Mus musculus); human NCBITaxon:9606 (Homo sapiens)); mouse knockouts exist (Section 15), demonstrating evolutionary conservation of α2β1's platelet collagen-receptor role (Habart et al. 2013, PMID 23359821).
- Alloimmune fetomaternal cytopenias as a class are modeled in mice via immunization of antigen-deficient dams (Section 15); no zoonotic or transmission dimension exists.

## 15. Model Organisms

- **No HPA-5b/FMAIT3-specific animal model exists** in the retrieved literature; the Lys505/Glu505 alloantigen is a human polymorphism, and published FNAIT models target other glycoproteins.
- **Mouse FNAIT models (mechanistic surrogates):** β3-integrin-deficient dams immunized against β3, and GPIbα models — Yougbaré et al. (*J Clin Invest* 2015, [JCI 77820](https://www.jci.org/articles/view/77820/cite)) showed ICH occurred only in the anti-β3 model despite similar thrombocytopenia in the anti-GPIbα model, with impaired angiogenesis as the proposed ICH mechanism, abrogated by maternal IVIG. A CRISPR-generated, alloantigen-specific FNAIT mouse model was described by Zhi et al. (*Blood Advances* 2021; [PMC8945581](https://pmc.ncbi.nlm.nih.gov/articles/PMC8945581)). **Limitation for FMAIT3:** these models recapitulate β3/GPIbα biology, not the low-density GPIa target of anti-HPA-5b, so they cannot adjudicate the HPA-5b causality debate.
- ***Itga2* (α2 integrin) mouse models (gene-function models, not disease models):** megakaryocyte-specific conditional *Itga2* knockout (Pf4-Cre) mice develop normally, are fertile, show defective adhesion/aggregation to soluble type I collagen and reduced mean platelet volume (Habart et al., *PLoS One* 2013;8:e55094, PMID 23359821); *Gp6/Itga2* double-deficient mice have normal platelet counts and normal megakaryocyte maturation/localization, with decreased megakaryocyte contact with collagen I at sinusoids (Semeniak et al., *PLoS One* 2019;14:e0216839, PMID 31398205); a commentary on the systemic α2 knockout: Mercurio, *Am J Pathol* 2002 (PMID 12107082). These establish that α2β1 loss is well tolerated — consistent with the human observation that HPA-5 genotype does not alter collagen adhesion (PMID 7901236).
- **In vitro systems:** MAIPA with GPIa/IIa-specific monoclonals (PMID 2445398, PMID 2757965); in-vitro–generated megakaryocytes are being developed as antigen-presenting substrates for HPA-antibody detection (Uzun et al. 2025, PMID 40201624, title retrieved).
- **Resources:** mouse lines above are in the primary literature; no IMPC/MGI records were queried this session (gap).

---

## Key information gaps (explicitly not available or not retrieved)

1. The OMIM 621267 full-text entry (HTTP 403 to automated access); its definition was captured indirectly via MedGen.
2. No Orphanet entry, no dedicated ICD-10/ICD-11 or MeSH code retrieved for FMAIT3.
3. Per-population gnomAD frequencies for rs1801106 (only cohort-vs-ExAC comparisons retrieved); no Japanese HPA-5b allele-frequency study retrieved.
4. No FMAIT3-specific incidence, mortality statistics, QoL instrument data, omics datasets, or prognostic biomarkers exist.
5. The reticuloendothelial clearance step and the maternal-transfusion-avoidance recommendation are standard FNAIT doctrine marked as inferred above, pending direct anti-HPA-5b sources.

## Principal sources

Santoso 1993 (PMID 7901236, [JCI](https://www.jci.org/articles/view/116849)); Santoso 1989 (PMID 2757965); Kiefel 1987 MAIPA (PMID 2445398); Mueller-Eckhardt 1989 (PMID 2563515); Kaplan 1991 (PMID 1873226); Peterson 2010 letter (PMID 20883258, [PMC3576880](https://pmc.ncbi.nlm.nih.gov/articles/PMC3576880)); Peterson 2010 low-frequency antigens (PMID 19821948, [PMC3568744](https://pmc.ncbi.nlm.nih.gov/articles/PMC3568744)); de Vos 2021 (PMID 34402048); Curtis 2021 commentary (PMID 34402050); Alm/Bein 2022 (PMID 35383895); Lieberman 2019 guideline (PMID 30828796); Sachs 2025 update (PMID 41089465, [Karger](https://karger.com/tmh/article-split/52/5/318/932370/Diagnosis-and-Management-of-Fetal-and-Neonatal)); Bussel 2026 FREESIA-3 design (PMID 41290206); ClinicalTrials.gov NCT06533098, NCT06449651; Yougbaré 2015 ([JCI 77820](https://www.jci.org/articles/view/77820/cite)); Habart 2013 (PMID 23359821); Semeniak 2019 (PMID 31398205); Pai 2013 (PMID 23865077); Covas 2000 (PMID 10966174); Li 2018 quantitative MAIPA (PMID 28406722); [MONDO:0980725 via EBI OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0980725); [MedGen C6065895](https://www.ncbi.nlm.nih.gov/medgen/?term=CN379741); [LOVD #07218](https://databases.lovd.nl/shared/diseases/07218); [KEGG H02979](https://www.kegg.jp/entry/H02979); [NCBI Gene ITGA2](https://www.ncbi.nlm.nih.gov/gene/3673); [GeneCards ITGA2](https://www.genecards.org/card/ITGA2); [Versiti HPA database](https://versiti.org/products-services/human-platelet-antigen-hpa-database/hpa-gene-database); [Haematologica α2β1 density study](https://haematologica.org/article/view/6312); [Platelets 2000 −807C/T study](https://link.springer.com/article/10.1007/s002779900153); [PMC4317092](https://pmc.ncbi.nlm.nih.gov/articles/PMC4317092); [PMC5402885](https://pmc.ncbi.nlm.nih.gov/articles/PMC5402885); [PMC7036567](https://pmc.ncbi.nlm.nih.gov/articles/PMC7036567); [PMC3417737](https://pmc.ncbi.nlm.nih.gov/articles/PMC3417737); [Malta Medical Journal HPA study](https://mmsjournals.org/index.php/mmj/article/download/418/1206/7909); [Dovepress NAIT review](https://www.dovepress.com/neonatal-alloimmune-thrombocytopenia-peer-reviewed-fulltext-article-IJCTM); [maternal alloimmunization prospective study](https://scilit.com/publications/dc5113de539802081ee2f7e7aba3fd37); [PMC8945581](https://pmc.ncbi.nlm.nih.gov/articles/PMC8945581).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 46 |
| Resolved | 39 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 7 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 3 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 39 |
| On topic | 17 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

2 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:35383895` *(abstract only)*: "that a small proportion of women with anti-HPA-5b give birth to newborns with mild thrombocytopenia"
  - closest text in source: "We found weak evidence that a small proportion of pregnant women presenting with anti-HPA-5b antibodies will give birth to a newborn with mild thrombocytopenia"
- `PMID:7901236` *(abstract only)*: "Platelets homozygous for Br(a) or Brb adhered equally well to collagen types I, III and V"
  - closest text in source: "This single base change results in a substitution of Lys (AAG) in Br(a) to Glu (GAG) in Brb at amino acid residue 505 In spite of the reversal in charge at this position, however, we found no difference in the ability of Bra and Brb homozygous platelets to adhere to collagens types I, III, or V, nor did anti-Bra or anti-Brb alloantibodies interfere with platelet adhesion to any of these fibrillar collagens"
- `PMID:41089465`: "FcRn in syncytiotrophoblast is essential for active transfer of maternal IgG to the fetus. Transfer starts about 13 weeks"
  - closest text in source: "The neonatal Fc receptor (FcRn), which is expressed in syncytiotrophoblast cells and develops a high affinity for the Fc portion of IgG antibodies under acidic endosomal pH conditions, is essential in the active transport process (review in [ 31 ])"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1007/s002779900153`: "is not associated with a risk for maternal–fetal human platelet antigen-5 incompatibility"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 43 |
| Resolved | 39 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 35 |
| Terms named correctly | 33 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0980723` (1 mention) - the report calls it "ITGB3*, HPA-1a"; MONDO calls it **fetomaternal alloimmune thrombocytopenia 1**
- `MONDO:0980724` (1 mention) - the report calls it "ITGA2B"; MONDO calls it **fetomaternal alloimmune thrombocytopenia 2**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:6137` - called "ITGA2", "integrin subunit alpha 2"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:621267` (2 mentions)
- `MEDGEN:1896124` (1 mention)
- `UMLS:C6065895` (1 mention)