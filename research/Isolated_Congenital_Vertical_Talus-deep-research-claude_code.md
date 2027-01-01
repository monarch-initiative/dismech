---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5
cached: false
start_time: '2026-12-29T14:11:00.958046'
end_time: '2026-12-29T14:18:50.329483'
duration_seconds: 469.38
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Isolated Congenital Vertical Talus
  mondo_id: MONDO:0008652
  category: Mendelian
  causal_genes: HOXD10
  omim_id: OMIM:192950
  synonyms: Charcot-Marie-Tooth disease, foot deformity of; congenital convex foot;
    congenital convex pes valgus; congenital rocker-bottom foot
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
  web_search_requests: 10
  num_turns: 22
  total_cost_usd: 3.3705252999999997
  session_id: 952bdc43-984a-4591-b460-91d1553fd621
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 56
  retrieval_calls: 54
  assistant_text_blocks: 7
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
citation_count: 28
reference_validation:
  total_references: 17
  verified: 17
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 3
  quotes_unsupported: 7
  unsupported_quote_references:
  - PMID:37753062
  - PMID:16450407
  - PMID:16005596
  - PMID:19308490
  relevance_assessed: 17
  on_topic: 13
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 50
  verified: 40
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 40
  labels_matching: 40
  not_configured: 9
  not_configured_terms:
  - OMIM:192950
  - ORPHA:178382
  - DOID:0111568
  - GARD:0005488
  - MedGen:66821
  - MedDRA:10066242
  - RO:0004003
  - MGI:1857962
  - MGI:1927871
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Isolated Congenital Vertical Talus
- **MONDO ID:** MONDO:0008652 (if available)
- **Causal gene(s):** HOXD10
- **OMIM:** OMIM:192950
- **Synonyms:** Charcot-Marie-Tooth disease, foot deformity of; congenital convex foot; congenital convex pes valgus; congenital rocker-bottom foot
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Isolated Congenital Vertical Talus** covering all of the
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

I'll research Isolated Congenital Vertical Talus (MONDO:0008652, HOXD10, OMIM 192950). Let me load search tools and begin retrieving sources.

Good start — HOXD10 M319K is confirmed as the causal variant. Now let me retrieve the primary papers and clinical details in parallel.

Primary paper retrieved. Now let me get the Dobbs 2006 abstract via E-utilities, plus ontology and clinical details.

Curl requires approval — I'll use web-fetch agents instead. Launching several retrievals in parallel.

Core clinical and genetic material is in. Filling remaining gaps: mouse models, treatment-outcome PMIDs, other candidate genes, and ontology term verification.

Almost there. One final retrieval pass to verify remaining PMIDs.

All retrievals are complete. Here is the comprehensive research report.

---

# Disease Characteristics Research Report: Isolated Congenital Vertical Talus

**Scope note:** This report covers isolated congenital vertical talus (CVT), MONDO:0008652 (congenital vertical talus), OMIM:192950, caused by heterozygous mutation in **HOXD10** (HGNC:5133 (HOXD10)). Because the isolated Mendelian form is clinically inseparable from idiopathic CVT at presentation, and because clinical management literature does not stratify by genotype, clinical sections draw on the general idiopathic/isolated CVT literature while genetic sections are specific to the HOXD10-associated form. All identifiers and quotes below were retrieved during this research session.

---

## 1. Disease Information

**Overview.** Congenital vertical talus is a rare, rigid congenital flatfoot deformity present at birth, defined by a fixed dorsal dislocation of the navicular bone on the head and neck of a near-vertically oriented talus, producing the characteristic convex plantar surface ("rocker-bottom foot") with hindfoot equinovalgus, midfoot dorsiflexion, and forefoot abduction ([Day et al., Cureus 2023, PMID 37753062](https://pmc.ncbi.nlm.nih.gov/articles/PMC10518251); [Alaee, Boehm & Dobbs, J Child Orthop 2007, PMID 19308490](https://pmc.ncbi.nlm.nih.gov/articles/PMC2656724)). The 2023 review defines it as "the presence of rigid flatfoot deformity characterized by hindfoot valgus and equinus" with "a persistent dorsal dislocation of the talonavicular joint at the head of the talus" (PMID 37753062). Approximately half of CVT cases occur with neuromuscular or syndromic disorders; the other half are isolated/idiopathic, and 12–20% of isolated cases are familial with autosomal dominant inheritance (PMID 19308490). The only gene in which point mutation has been demonstrated to cause isolated autosomal dominant CVT (OMIM:192950) is **HOXD10**, via the recurrent missense variant M319K ([Shrimpton et al., Am J Hum Genet 2004, PMID 15146389](https://pmc.ncbi.nlm.nih.gov/articles/PMC1182012); [Dobbs et al., J Orthop Res 2006, PMID 16450407](https://pubmed.ncbi.nlm.nih.gov/16450407/)).

**Identifiers** (retrieved from the [Monarch Initiative record for MONDO:0008652](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0008652) and [MedGen/GARD search results](https://ncbi.nlm.nih.gov/medgen/66821)):
- MONDO:0008652 (congenital vertical talus); subtypes MONDO:0017547 (bilateral congenital vertical talus) and MONDO:0017546 (unilateral congenital vertical talus); parents MONDO:0003847 (hereditary disease) and MONDO:0017427 (congenital deformities of limbs)
- OMIM: 192950 (phenotype); HOXD10 gene OMIM: 142984 (per [LOVD/search results](https://databases.lovd.nl/shared/diseases/01598))
- Orphanet: ORPHA:178382 ([GARD](https://rarediseases.info.nih.gov/assets/singles/5488.json), [MedGen](https://ncbi.nlm.nih.gov/medgen/66821))
- UMLS: C0240912; MeSH: C536345; ICD-9: 755.67; ICD-11 foundation ID 1525079646 (no distinct ICD-10 code in the Monarch xref set); DOID:0111568; GARD:0005488; MedGen:66821; MedDRA:10066242; SNOMED CT: 205082007

**Synonyms** (Monarch): CVT; Charcot-Marie-Tooth disease, foot deformity of; congenital convex foot; congenital convex pes valgus; congenital rocker-bottom foot; rocker bottom foot; vertical talus, congenital. Historically also called "reversed club foot" (PMID 37753062).

**Data provenance.** Information below is from aggregated disease-level resources (OMIM, Orphanet via Monarch, Monarch/HPO annotations) and from primary published family studies and surgical case series — not from individual-patient EHR data.

## 2. Etiology

**Primary cause (Mendelian form).** Heterozygous missense mutation in HOXD10 (HGNC:5133 (HOXD10)), a homeobox transcription factor gene in the HOXD cluster at chromosome 2q31.1. The causal variant in both reported families is **M319K (956T→A)** in the homeodomain recognition helix. Shrimpton et al. reported "detection of a single missense mutation, M319K (956T→A), in the HOXD10 gene" that "very likely accounts for both CVT and CMT in heterozygotes" (PMID 15146389, abstract, verbatim). Dobbs et al. independently found the same variant segregating in one large British family (LOD contribution to a 2q linkage peak, Zmax = 1.43 at θ = 0.1 across six families) but found no HOXD10 mutations in five other families or five sporadic patients, "suggesting genetic heterogeneity" (PMID 16450407).

**Genetic risk factors / heterogeneity.** Isolated CVT is genetically heterogeneous:
- **HOXD10 M319K** — the only established cause of OMIM:192950 (PMIDs 15146389, 16450407).
- **GDF5/CDMP-1 R438C (1312C>T)** segregated with CVT plus variable brachydactyly type C/clinodactyly in one North American family among six screened; "CDMP-1 mutations may occur in apparently isolated CVT but are not a frequent cause" ([Dobbs et al., J Orthop Res 2005, PMID 16005596](https://iro.uiowa.edu/esploro/outputs/journalArticle/Variable-hand-and-foot-abnormalities-in/9984040534902771)). A separate CDMP-1 frameshift (insG206) caused severe bilateral vertical talus in two carriers in brachydactyly type C families (Savarirayan et al. 2003, PMID 12567410).
- **Exome-era yield:** Whole-exome sequencing of 62 CVT probands found likely causative variants in known disease genes in **30.6% (19/62)**, with recurrent hits in **TSHZ1, GDF5, and LMX1B**, plus two causative CNVs (a 12q13.13 deletion of the 5′ HOXC cluster and an 18q22.3q23 deletion involving TSHZ1). Yield was 75% (9/12) in familial versus 20% (10/50) in non-familial cases ([Tayebi et al., Eur J Med Genet 2022, PMID 35487415](https://profiles.wustl.edu/en/publications/diagnostic-yield-of-exome-sequencing-in-congenital-vertical-talus/)).
- Family history is positive in 12–20% of idiopathic CVT, consistent with autosomal dominant inheritance with incomplete penetrance (PMID 19308490; PMID 15146389: "The reported familial cases are consistent with an autosomal dominant mode of inheritance with incomplete penetrance.").

**Non-genetic etiologic hypotheses.** Historical theories include "increased intrauterine pressure and resultant tendon contractures, or an arrest in fetal development occurring between the 7th and 12th week of gestation" (PMID 19308490, verbatim). Neither is established for the HOXD10 form, where the genetic cause is demonstrated.

**Environmental risk factors, protective factors, gene–environment interactions.** No environmental risk factors, protective factors (genetic or environmental), or gene–environment interactions for isolated/HOXD10-associated CVT were retrievable in this session; the condition is a prenatally determined malformation. This section is reported as "no data found" rather than filled from general principles.

## 3. Phenotypes

All phenotypes are congenital physical malformations/clinical signs (not laboratory abnormalities). HPO annotations below were retrieved from Monarch (Orphanet- and OMIM-sourced); frequencies are Orphanet qualitative classes. Items marked * come from a partially verified portion of the Monarch response (see caveat in Section 1 sources) and were cross-checked against the clinical literature where possible.

| Phenotype | HPO term | Frequency (Orphanet class) | Notes |
|---|---|---|---|
| Rocker-bottom foot | HP:0001838 (Rocker bottom foot)* | Very frequent* | Defining deformity; convex plantar surface (PMID 37753062) |
| Pes valgus | HP:0008081 (Pes valgus) | Very frequent (HP:0040281) | Hindfoot valgus component |
| Talonavicular dislocation | HP:0030311 (Lower extremity joint dislocation) | Very frequent (HP:0040281) | Fixed dorsal/dorsolateral navicular dislocation (PMID 19308490) |
| Hindfoot equinus | HP:0008138 (Equinus calcaneus) | annotated by both Orphanet and OMIM | "Perhaps the most sensitive finding" on exam (PMID 37753062) |
| Achilles tendon contracture | HP:0001771 (Achilles tendon contracture)* | Very frequent* | Drives equinus (PMIDs 37753062, 19308490) |
| Rigid flatfoot | HP:0001763 (Pes planus) | Frequent (HP:0040282) | Rigidity distinguishes CVT from flexible flatfoot |
| Foot pain | HP:0025238 (Foot pain) | Frequent (HP:0040282) | "Pain often develops in early adolescence" if untreated (PMID 19308490) |
| Distal arthrogryposis | HP:0005684 (Distal arthrogryposis) | Frequent (HP:0040282) | In associated (non-isolated) CVT |
| Nervous system abnormality | HP:0000707 (Abnormality of the nervous system) | Frequent (HP:0040282) | Reflects neuromuscular associations; in the HOXD10 family, a CMT-like neuropathy |
| Calcaneovalgus deformity | HP:0001848 (Calcaneovalgus deformity)* | OMIM-annotated | Seen in the CDMP-1 family (PMID 16005596) |
| Arthritis | HP:0001369 (Arthritis)* | OMIM-annotated | Degenerative arthritis as a late/post-arthrodesis complication (PMID 19308490) |
| Myelomeningocele | HP:0002475 (Myelomeningocele)* | Occasional* | In syndromic, not isolated, CVT |
| Callosities | HP:0030268 (Hyperplastic callus formation)* | Occasional* | Plantar-medial calluses over the weight-bearing talar head (PMIDs 37753062, 19308490) |
| Ankle pain | HP:0030840 (Ankle pain)* | Occasional* | |

**HOXD10-specific phenotype spectrum.** In the New York family (36 members genotyped): 12 with bilateral CVT, 2 with bilateral CMT-like neuropathy (pes cavus, claw toes), and 2 with both — one of whom had CVT in one foot and CMT in the other foot. "Affected members had only foot abnormalities. Hands, vertebrae and mental faculties were normal," and the CMT features were "typical of CMT, though with a somewhat earlier-than-usual onset and less clinical severity" (PMID 15146389). Variable expressivity also included clubfoot in some carriers in subsequent family reports (per [search-result summaries of a four-generation family report](https://www.springermedicine.com/congenital-vertical-talus-in-four-generations-of-the-same-family/20699802)).

**Onset, severity, progression.** Onset is congenital (visible at birth); Orphanet-derived data list neonatal/infancy onset ([PhenoDis/Orphanet](https://iegext02.helmholtz-munich.de/phenodis/disease/show/1401)). Untreated, the structural deformity is stable in kind but progressive in rigidity: weight-bearing worsens the deformity with adaptive tarsal changes; "ambulation is usually not delayed but the gait is usually awkward with difficulty balancing," with abnormal shoe wear and pain developing in early adolescence (PMID 19308490, partly verbatim).

**Quality-of-life impact.** No formal EQ-5D/SF-36/PROMIS data for CVT were found in this session. Functionally, untreated patients walk without heel strike ("peg-leg"-type gait with limited push-off), develop painful plantar-medial calluses, and have difficulty with footwear (PMIDs 37753062, 19308490). Treated patients typically retain mild deficits: smaller foot, calf atrophy, and reduced ankle range of motion (PMID 37753062).

## 4. Genetic / Molecular Information

**Causal gene.** HGNC:5133 (HOXD10); OMIM gene 142984; chromosome 2q31.1 within the HOXD cluster; encodes a helix-turn-helix homeodomain (HOX) transcription factor (PMID 15146389; [Wikipedia/NCBI gene summaries](https://en.wikipedia.org/wiki/HOXD10)). Monarch records the causal relationship as germline mutation (RO:0004003) with HP:0000006 (Autosomal dominant inheritance).

**Pathogenic variant.** A single recurrent variant accounts for all reported OMIM:192950 families:
- Legacy nomenclature: **M319K (956T→A)** — thymine→adenine transversion at nucleotide 956 in exon 2, changing codon 319 ATG(Met)→AAG(Lys) (PMID 15146389)
- HGVS (per [LOVD variant #0000922765](https://databases.lovd.nl/shared/variants/0000922765)): NM_002148.3:c.956T>A; genomic NC_000002.11:g.176983892T>A; protein p.Met319Lys; dbSNP **rs104893634** (per [GeneBe aggregator](https://genebe.net/variant/hg38/rs104893634))
- Classification: listed in ClinVar as **Pathogenic** (single submitter, no assertion criteria/0 stars), with GeneBe's own ACMG computation "Likely pathogenic" — both per the GeneBe aggregator page; the primary ClinVar record was not directly retrieved this session, so treat the star level as provisional
- Population frequency: reported absent from gnomAD controls (GeneBe aggregator; not verified directly on gnomAD this session). Shrimpton et al. directly reported the variant absent from 114 Italian-American, 200 Italian, and 162 additional white control chromosomes (PMID 15146389)
- Origin: germline, autosomal dominant, with three male-to-male transmissions in the index family (PMID 15146389)
- Functional consequence: Met319 is homeodomain position 54 in the DNA-recognition helix, contacting the DNA major groove, and is conserved across species and in paralogs HOXA10/HOXC10. The authors favored "a novel gain of function that could lead to a change in target specificity and/or binding affinity" (by analogy to HOXA13 Q50L in Guttmacher syndrome) over haploinsufficiency/dominant-negative effects — a hypothesis, not experimentally tested (PMID 15146389). A later review similarly characterizes the proposed mechanism as dominant gain-of-function ([Epstein's Inborn Errors of Development chapter](https://academic.oup.com/book/25284/chapter/189919398)). Note one 2014 source miscites the variant as "M391K"; the primary papers (M319K) are authoritative.

**Other genes in the broader isolated-CVT differential** (not OMIM:192950 itself): GDF5/CDMP-1 (R438C, PMID 16005596; insG206, PMID 12567410), TSHZ1, LMX1B, and HOXC-cluster/18q deletions (PMID 35487415); TNNT3 p.(Arg63His) in digitotalar dysmorphism (distal arthrogryposis with vertical talus; Vorster et al. 2016, PMID 26915936).

**Modifier genes:** none identified. **Epigenetics:** no disease-specific epigenetic data found. **Chromosomal abnormalities:** for OMIM:192950, none; in the broader CVT population, trisomies 13, 15, and 18 (PMID 19308490) and the deletions noted above (PMID 35487415).

## 5. Environmental Information

No environmental toxins, lifestyle factors, or infectious agents are implicated in isolated (HOXD10-associated) CVT in any source retrieved this session. The only non-genetic hypotheses in the literature are historical and unproven (intrauterine pressure; developmental arrest at gestational weeks 7–12; PMID 19308490). Not applicable: infectious agents.

## 6. Mechanism / Pathophysiology

**Causal chain** (steps 1–3 are inferred from human genetics plus mouse models rather than directly demonstrated; steps 4–6 are demonstrated clinically/anatomically):

1. Heterozygous HOXD10 M319K substitutes lysine for methionine at homeodomain position 54 in the DNA-recognition helix, which **leads to** (hypothesized, untested) altered DNA-binding specificity and/or affinity of the transcription factor — most likely a gain of function (PMID 15146389).
2. Altered HOXD10 transcriptional output during limb and lumbosacral patterning (HOXD10 normally acts in distal hindlimb and lumbosacral spinal cord development) **results in** disrupted specification of distal hindlimb structures and/or the motor neurons innervating them. This step is inferred from the Hoxd10-null mouse, which shows hindlimb-specific gait defects, sacral vertebral homeotic transformations, patellar displacement, and "a decrease in the number of spinal segments projecting nerve fibers through the sacral plexus" with a shifted lumbar lateral motor column ([Carpenter et al., Development 1997, PMID 9409668](https://ouci.dntb.gov.ua/works/4KnRv3v7)).
3. **Branch point.** The disrupted program manifests in carriers as either (a) a primary skeletal/soft-tissue patterning defect of the foot, or (b) a CMT-like neuromuscular deficit (pes cavus, claw toes), or both — even differing between the two feet of one individual. The authors attribute this stochastic variability to "a general disruption of the development of the foot" (PMID 15146389). Whether the foot deformity is primarily neurogenic (muscle imbalance from deficient innervation) or skeletogenic is unresolved.
4. In the CVT branch, imbalance between contracted dorsiflexor/evertor structures (tibialis anterior, extensor hallucis brevis, peroneus tertius/longus/brevis, Achilles tendon, dorsal talonavicular capsule) and attenuated plantar supports **results in** fixed dorsal and lateral dislocation of the navicular onto the talar neck, with the talus driven into near-vertical plantarflexion (PMIDs 19308490, 37753062).
5. The plantarflexed talus **leads to** attenuation of the calcaneonavicular (spring) ligament and anterior deltoid fibers; the calcaneus is plantarflexed and externally rotated in equinus, and in severe cases the calcaneocuboid joint subluxes dorsolaterally; the peroneal and posterior tibial tendons sublux anteriorly and "act mainly as dorsiflexors rather than plantarflexors," reinforcing the deformity (PMIDs 37753062, 19308490).
6. Weight-bearing on the uncovered talar head **results in** the rigid rocker-bottom foot, plantar-medial callosities, gait without heel strike or push-off, progressive adaptive tarsal deformation, and pain by adolescence (PMIDs 19308490, 37753062).

**Checklist coverage.** Molecular pathway: HOX transcriptional patterning — GO:0003700 (DNA-binding transcription factor activity), GO:0009952 (anterior/posterior pattern specification), GO:0035137 (hindlimb morphogenesis), GO:0008045 (motor neuron axon guidance), GO:0001501 (skeletal system development); subcellular site GO:0005634 (nucleus). Cell types plausibly involved: CL:0000100 (motor neuron) (mouse evidence), CL:0000138 (chondrocyte) and CL:0008002 (skeletal muscle fiber) (inferred participants in the skeletal/contracture phenotype; no direct profiling data exist). No canonical signaling cascade (Wnt/MAPK/etc.), metabolic, immune, or tissue-damage mechanism applies. **Omics/molecular profiling, single-cell, spatial, and functional-screen data specific to this disease: none found** in this session; a 2015/2022 observation that HOXC-cluster deletions may alter HOXD10 expression in lower-limb phenotypes is the nearest finding (PMID 35487415; [PMC4955942 via search](https://pmc.ncbi.nlm.nih.gov/articles/PMC4955942)).

## 7. Anatomical Structures Affected

- **Primary organ/site:** the foot — UBERON:0002387 (pes); specifically UBERON:0002395 (talus), UBERON:0001451 (navicular bone of pes), the talonavicular articulation (nearest ontology term UBERON:0011963 (talocalcaneonavicular joint)), calcaneus, calcaneocuboid joint, and UBERON:0003701 (calcaneal tendon) plus the tibialis anterior, toe extensor, and peroneal tendons (PMIDs 19308490, 37753062). Developmental context: UBERON:0002103 (hindlimb).
- **Secondary involvement:** in the CMT-like branch of HOXD10 disease, peripheral nerves of the lower leg/foot; mouse data implicate the lumbosacral UBERON:0002240 (spinal cord) motor columns (PMID 9409668). Hands, vertebrae, and cognition are normal in the human HOXD10 family (PMID 15146389).
- **Body systems:** musculoskeletal (primary); peripheral nervous system (in CMT-expressing carriers).
- **Tissue/cell level:** bone, cartilage, tendon/ligament (connective tissue), and motor innervation — CL:0000100 (motor neuron), CL:0000138 (chondrocyte), CL:0008002 (skeletal muscle fiber) as above.
- **Subcellular:** HOXD10 acts in the GO:0005634 (nucleus); no organelle pathology is described.
- **Lateralization:** bilateral in ~50% of CVT overall (PMID 19308490); the HOXD10 index family was predominantly bilateral (12/16 affected had bilateral CVT), with one striking asymmetric case (CVT one foot, CMT the other) (PMID 15146389). Monarch distinguishes MONDO:0017547 (bilateral congenital vertical talus) and MONDO:0017546 (unilateral congenital vertical talus).

## 8. Temporal Development

- **Onset:** congenital; the deformity is present and diagnosable at birth, though neonatal diagnoses are often missed, which is why true incidence is uncertain (PMID 37753062). Orphanet-derived onset: neonatal/infancy.
- **Progression:** the dislocation itself is fixed from birth; rigidity and secondary adaptive bony changes progress with growth and weight-bearing. Untreated course: awkward gait from walking age, callosities, shoe-fitting problems, pain emerging in early adolescence, increasing rigidity (PMID 19308490). The CMT-like neuropathic phenotype in HOXD10 carriers had earlier-than-usual onset but milder severity than typical CMT (PMID 15146389).
- **Course pattern:** chronic, lifelong structural deformity; no remission, no episodic pattern, no spontaneous resolution (unlike oblique talus, which may be observed or casted only; PMID 19308490).
- **Critical period:** treatment is most effective when serial casting begins "ideally in the first few months of life" (PMID 37753062); correction becomes progressively harder, with age thresholds for escalating surgery — children >3 years may need navicular excision, 4–8 years open reduction with extra-articular arthrodesis, >8 years often triple arthrodesis (PMID 19308490). A walking-age series nonetheless showed the minimally invasive method can still work in untreated older infants ([WUSTL profile, "Untreated congenital vertical talus deformity in walking age"](https://profiles.wustl.edu/en/publications/untreated-congenital-vertical-talus-deformity-in-walking-age-mini/); details not retrieved).

## 9. Inheritance and Population

- **Prevalence/incidence:** estimated **1 in 10,000 live births** for CVT overall ("has an estimated incidence of 1 in 10,000," PMID 19308490; "The estimated prevalence of this disorder is 1 in 10,000 live births," PMID 37753062). True incidence is unknown owing to missed neonatal diagnoses (PMID 37753062). Isolated familial (OMIM:192950) CVT is far rarer — only two M319K families are published (PMIDs 15146389, 16450407). No incidence figure specific to the HOXD10 form exists.
- **Inheritance pattern:** autosomal dominant — HP:0000006 (Autosomal dominant inheritance) (Monarch/Orphanet; PMIDs 15146389, 16450407).
- **Penetrance:** complete ("fully penetrant") for M319K within the index family (LOD 6.33 at θ=0; PMID 15146389), but familial idiopathic CVT in general shows **incomplete penetrance** (PMID 15146389 abstract; PMID 19308490).
- **Expressivity:** markedly variable — bilateral CVT, CMT-like cavus/claw-toe feet, mixed phenotypes, and even discordance between an individual's two feet (PMID 15146389); clubfoot reported as a variant expression in a four-generation family (search-level source above).
- **Anticipation:** none reported. **Germline mosaicism:** none reported. **Founder effects:** none established — the same M319K arose in an Italian-descent American family and a British family, and was absent from >470 control chromosomes (PMIDs 15146389, 16450407). **Consanguinity:** not relevant (dominant). **Carrier frequency:** not applicable (dominant); variant absent from population databases (GeneBe/gnomAD aggregator, unverified directly).
- **Demographics:** "Fifty percent of children have bilateral involvement and there is no sex predilection" (PMID 19308490, verbatim); "no discernible gender preference" (PMID 37753062). No ethnic or geographic clustering is documented.

## 10. Diagnostics

- **Clinical examination:** rigid rocker-bottom foot with hindfoot equinovalgus, forefoot abduction, midfoot dorsiflexion, a deep dorsal midfoot crease, and a palpable talar head plantar-medially; hindfoot equinus is "perhaps the most sensitive finding." Rigidity (failure of the deformity to reduce with forefoot plantarflexion) is the key discriminator; reducibility predicts better prognosis. Toe motor function (absent/slight/definitive, hallux graded separately) should be documented — reduced motion correlates with rigid CVT and poorer prognosis (PMID 37753062).
- **Imaging (definitive test):** plain radiographs — AP plus three lateral views (neutral, maximal dorsiflexion, maximal plantarflexion). "The lateral view obtained during maximal plantarflexion is most informative": in CVT the talar long axis remains malaligned with the first metatarsal ("persistent vertical orientation of the talus"), whereas in **oblique talus** the dorsal talonavicular subluxation reduces. The forced-dorsiflexion lateral shows persistently decreased tibiocalcaneal angle (fixed equinus). Measured angles: talocalcaneal (Kite; normal 20–40° under age 5), tibiocalcaneal, tibiotalar, talo–first metatarsal (Meary, often >30°), and the talar axis–first metatarsal base angle (TAMBA); no single angle is pathognomonic (PMIDs 37753062, 19308490, 37069684). Interpretation in neonates is limited by ossification timing — the navicular does not ossify until ~9 months–5 years (PMIDs 37753062, 19308490).
- **Laboratory tests, biomarkers, electrophysiology, biopsy:** none are part of CVT diagnosis. In the index HOXD10 family, nerve conduction/EMG were notably *not* performed on CMT-affected members (PMID 15146389). Nerve conduction studies would be the rational work-up for carriers with cavus feet, but no disease-specific data exist.
- **Genetic testing:** no CVT-specific consensus pathway was retrieved. The evidence supports: targeted HOXD10 sequencing in dominant families matching OMIM:192950; and **exome sequencing** as the highest-yield broad test — 30.6% overall diagnostic yield, 75% in familial cases — with chromosomal microarray relevant given causative CNVs (HOXC-cluster and TSHZ1 deletions) (PMID 35487415). Karyotype is informative where trisomy 13/15/18 is suspected in syndromic CVT (PMID 19308490). FISH, mtDNA, and repeat-expansion testing: not applicable. The GTR lists HOXD10 testing ([NCBI GTR gene 3236](https://www.ncbi.nlm.nih.gov/gtr/genes/3236); page not fetched in detail).
- **Differential diagnosis:** oblique talus (reduces on plantarflexion lateral; may need only observation/casting), positional calcaneovalgus (flexible, no equinus; dorsal talonavicular gap disappears on plantarflexion), idiopathic flexible flatfoot, posteromedial tibial bowing, congenital fibular absence, and uncorrected/overcorrected clubfoot (PMIDs 37753062, 19308490; [JBJS-Br 1958 comparison series](https://doi.org/10.1302%2F0301-620X.40B1.33)). Every CVT diagnosis mandates evaluation for associated conditions: dysmorphic features → genetics referral; sacral dimple → spine MRI and neuromuscular referral (PMID 37753062).
- **Screening:** no newborn, carrier, or population screening program exists; detection is by newborn physical examination. Cascade clinical/molecular evaluation of relatives in M319K families is implied by the dominant inheritance but not formalized in any retrieved guideline.
- **Omics-based diagnostics:** none beyond exome/CMA as above.

## 11. Outcome / Prognosis

- **Survival/mortality:** isolated CVT is not lethal; no mortality data exist and life expectancy is presumed normal (no source states otherwise; mortality figures were not found because the condition is a limb malformation). Mortality in syndromic CVT reflects the underlying syndrome (e.g., trisomy 18), not the foot.
- **Morbidity and function:** untreated, a rigid painful deformity with gait without heel strike, poor push-off, callosities, and shoe intolerance, worsening through adolescence (PMIDs 19308490, 37753062). Treated early with the minimally invasive method, outcomes are favorable: in the original series (11 patients, 19 feet, minimum 2-year follow-up), correction was achieved in all feet; mean ankle dorsiflexion 25° and plantarflexion 33°; all radiographic parameters improved significantly (p<0.0001) into age-normal ranges (Dobbs et al., JBJS-Am 2006, PMID 16757750). A 2023 independent series (8 children, 11 feet, mean 35.8 months follow-up) found neutral foot position and normal range of motion in 10/11 feet, radiographic normalization in all but one, recurrence in one, and no treatment complications (PMID 37069684).
- **Complications:** recurrent dorsal talonavicular subluxation — 3/11 patients (27.3%) in the original series, all in feet *without* talonavicular pinning (PMIDs 16757750, 37753062); undercorrection is "arguably the most prevalent complication" overall. Extensive open releases (the older standard) carry wound necrosis, talar avascular necrosis (66.7% in one two-stage series vs 0 in single-stage; Mazzocca comparison cited in PMID 37753062), ankle/subtalar stiffness, undercorrection, and eventual need for salvage fusions; arthrodesis predisposes to later degenerative ankle/midtarsal arthritis (PMIDs 19308490, 37753062).
- **Prognostic factors:** reducibility of the deformity on plantarflexion and preserved toe motor function predict better outcomes; reduced lower-leg motor function and neuromuscular association (e.g., spina bifida — higher recurrence per Kodros, cited in PMID 37753062) predict rigidity and relapse; teratologic cases showed (non-significantly) higher recurrence than idiopathic in a UK Dobbs-method series ([J Child Orthop 2016, PMC4837173](https://pmc.ncbi.nlm.nih.gov/articles/PMC4837173)). Talonavicular pin fixation protects against recurrence (PMID 16757750). No molecular prognostic biomarkers exist.
- **Residual deficits after successful treatment:** foot-size asymmetry, calf atrophy, and modestly reduced ankle range of motion (PMID 37753062). Evidence remains limited to small retrospective series; no long-term (adulthood) outcome dataset was found.

## 12. Treatment

There is no pharmacotherapy, gene/cell/RNA therapy, targeted therapy, or immunotherapy for CVT; treatment is orthopedic. (Pharmacogenomics: not applicable.)

- **Standard of care — minimally invasive "Dobbs method" (reverse Ponseti):** serial manipulation and long-leg casting (average ~5 casts, changed every 1–2 weeks, begun ideally in the first months of life) stretching the foot into plantarflexion–adduction–inversion with counterpressure on the talar head (the reverse of Ponseti clubfoot casting; calcaneal manipulation avoided), followed by minimally invasive talonavicular reduction with retrograde Kirschner-wire fixation (small capsulotomy if needed) and **percutaneous Achilles tenotomy**; selective fractional lengthening of tibialis anterior/peroneus brevis for residual contracture (PMIDs 16757750, 37753062, 19308490, 37069684). Post-correction: casting ~2 more weeks, wire removal at 4–6 weeks, then shoe-and-bar bracing full-time 3–4 months and nightly for several years, with daily parental stretching; solid AFOs for daytime support (PMID 37753062). NCIT clinical-intervention term suggestions: cast application, tenotomy, fracture-pin/K-wire fixation, orthosis — **no NCIT identifiers are given because none were retrieved this session.**
- **Historical/escalation surgery:** talectomy (Lamy & Weissman 1939) and naviculectomy (Eyre-Brook 1967) are abandoned as primary treatments; extensive single-stage dorsal or two-stage soft-tissue releases were the prior standard (Stricker & Rosen 1997: good results in 17/20 feet; single-stage superior to two-stage on revision rate, Adelaar score, tourniquet time, and avascular necrosis in the Mazzocca comparison) but carry the complication burden in Section 11 (PMIDs 37753062, 19308490).
- **Salvage for late/recurrent deformity:** repeat casting for relapse; open talonavicular reduction after age 2; navicular excision >3 years; open reduction with extra-articular (Grice-Green) subtalar fusion at 4–8 years; triple arthrodesis or talectomy >8 years (PMIDs 37753062, 19308490).
- **Treatment response rates:** initial correction in 19/19 feet (PMID 16757750); 10/11 feet with neutral position and normal ROM at ~3 years (PMID 37069684); recurrence ~27% without pinning (PMID 16757750), one of 11 feet in the 2023 series (PMID 37069684).
- **Experimental therapies / clinical trials:** no registered interventional trials for CVT were identified in this session's searches (no NCT identifiers retrievable); this is reported as a gap rather than an absence confirmed on ClinicalTrials.gov.
- **Personalized approaches:** none genotype-guided; the practical stratification is idiopathic vs. neuromuscular/syndromic (the latter more rigid, more relapse-prone, and more challenging for the Dobbs method; PMC4837173, PMID 19308490).

## 13. Prevention

- **Primary prevention:** none possible — the deformity is determined prenatally by germline mutation; no vaccine, behavioral, public-health, environmental, or prophylactic intervention applies (no source suggests otherwise).
- **Secondary prevention (early detection):** careful newborn foot examination with early referral is the decisive lever, since casting begun in the first months of life gives the best results and neonatal diagnoses are often missed (PMIDs 37753062, 19308490). Screening the feet of infants with myelomeningocele and arthrogryposis is rational given the association (10% of myelomeningocele foot deformities were vertical talus in one series; PMID 19308490).
- **Tertiary prevention:** talonavicular pinning (prevents recurrent subluxation; PMID 16757750), prolonged bracing and stretching after correction, and relapse surveillance — especially in neuromuscular cases (PMID 37753062).
- **Genetic counseling:** autosomal dominant transmission with ~50% recurrence risk per child of an M319K carrier, complete penetrance in the index family but variable expressivity (CVT, CMT-like feet, or clubfoot), and 12–20% positive family history in idiopathic CVT generally — all supporting family evaluation and counseling (PMIDs 15146389, 16450407, 19308490). Exome sequencing informs counseling with 75% yield in familial cases (PMID 35487415). Preimplantation/prenatal testing is technically feasible for a known familial variant, but no CVT-specific guideline addressing it was retrieved.

## 14. Other Species / Natural Disease

- **Naturally occurring CVT in non-human species:** no reports were found in this session (OMIA was not directly searchable in the results obtained); this is reported as not found rather than confirmed absent.
- **Orthologs:** mouse Hoxd10 — NCBI Gene ID 15430 for the mouse gene appeared in retrieved search results ([NCBI](https://ncbi.nlm.nih.gov/gene/?term=15430)); the human ortholog page notes implication in congenital vertical talus. Species: NCBITaxon:9606 (Homo sapiens), NCBITaxon:10090 (Mus musculus). Deep conservation: the Shrimpton paper notes Met at homeodomain position 54 is conserved from Drosophila Abd-B and coelacanth through human HOXD10/HOXA10/HOXC10 (PMID 15146389), indicating strong evolutionary constraint on the mutated residue.
- **Zoonotic potential / transmission:** not applicable (non-infectious genetic malformation).
- **Breed data (VBO):** not applicable/none found.

## 15. Model Organisms

- **Mouse knockout (principal model):** *Hoxd10*-null mice (targeted neo-cassette disruption of exon 2; MGI allele record [MGI:1857962](https://www.informatics.jax.org/allele/MGI:1857962)) show hindlimb-specific gait and adduction abnormalities, homeotic transformation of sacral vertebrae from S2, anterior shift of the patella, occasional anterior sesamoid, outward rotation of the lower leg, fewer spinal segments projecting through the sacral plexus (with occasional deletion of a hindlimb nerve), and a shifted lumbar lateral motor column, with no major hindlimb muscle alterations (Carpenter et al., Development 1997, PMID 9409668). JAX allele summaries also describe reduced common peroneal and tibial nerve projections ([MGI](https://www.informatics.jax.org/allele/allgenoviews/MGI:1927871)).
- **Compound mutants:** per retrieved search summaries, combined disruption of *Hoxc10* and *Hoxd10* causes severe hindlimb locomotor defects with rostral lumbar motor neurons adopting thoracic identity ([PMC2713654](https://pmc.ncbi.nlm.nih.gov/articles/PMC2713654)); I could not verify this paper's PMID this session, so treat the citation as the PMC link only.
- **Phenotype recapitulation and limitations:** the mouse models support HOXD10's dual skeletal and lumbosacral-motor roles — paralleling the human CVT-plus-CMT spectrum — but **no mouse model reproduces a vertical talus**; no talus phenotype is described in the knockout (search of MGI/literature this session), and the human M319K is a putative gain-of-function missense, whereas the mouse models are nulls, so they do not directly model the human allele's mechanism. No M319K knock-in, zebrafish, iPSC, or organoid model of CVT was found.
- **Resources:** MGI (allele and expression records above); IMSR/KOMP not specifically queried.

---

## Key gaps and caveats

1. The entire Mendelian evidence base for OMIM:192950 rests on **two families with one recurrent variant (M319K)** and negative screens of other families/sporadics (PMIDs 15146389, 16450407); the gain-of-function mechanism is hypothesized, never functionally tested.
2. ClinVar/gnomAD details for rs104893634 came from aggregators (GeneBe, LOVD), not the primary databases.
3. A subset of Monarch HPO frequency annotations (marked * in Section 3) came from a partially verified API response.
4. No quality-of-life instruments, clinical trials, long-term adult outcomes, epigenetic, omics, or animal natural-disease data exist for this condition in anything retrieved; those sections are thin because the literature is, not because they were skipped.

**Principal sources:** [Shrimpton 2004, PMID 15146389](https://pmc.ncbi.nlm.nih.gov/articles/PMC1182012) · [Dobbs 2006, PMID 16450407](https://pubmed.ncbi.nlm.nih.gov/16450407/) · [Dobbs 2006 JBJS, PMID 16757750](https://profiles.wustl.edu/en/publications/early-results-of-a-new-method-of-treatment-for-idiopathic-congeni/) · [Alaee/Dobbs 2007, PMID 19308490](https://pmc.ncbi.nlm.nih.gov/articles/PMC2656724) · [Day 2023, PMID 37753062](https://pmc.ncbi.nlm.nih.gov/articles/PMC10518251) · [Tayebi 2022, PMID 35487415](https://profiles.wustl.edu/en/publications/diagnostic-yield-of-exome-sequencing-in-congenital-vertical-talus/) · [Dobbs 2005 CDMP-1, PMID 16005596](https://iro.uiowa.edu/esploro/outputs/journalArticle/Variable-hand-and-foot-abnormalities-in/9984040534902771) · [Carpenter 1997, PMID 9409668](https://ouci.dntb.gov.ua/works/4KnRv3v7) · [Grzegorzewski 2023, PMID 37069684](https://pubmed.ncbi.nlm.nih.gov/37069684/) · [Monarch MONDO:0008652](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0008652) · [GARD 5488](https://rarediseases.info.nih.gov/assets/singles/5488.json) · [LOVD variant 0000922765](https://databases.lovd.nl/shared/variants/0000922765) · [GeneBe rs104893634](https://genebe.net/variant/hg38/rs104893634)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 7 |
| References weighed for topical relevance | 17 |
| On topic | 13 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:37753062` *(abstract only)*: "a persistent dorsal dislocation of the talonavicular joint at the head of the talus"
  - closest text in source: "This foot deformity is associated with midfoot dorsiflexion and forefoot abduction due to a fixed dorsal dislocation of the navicular relative to the head of the talus"
- `PMID:16450407` *(abstract only)*: "suggesting genetic heterogeneity"
  - Text part not found as substring: 'suggesting genetic heterogeneity' (note: only abstract available for PMID:16450407, full text may contain this excerpt)
- `PMID:16005596` *(abstract only)*: "CDMP-1 mutations may occur in apparently isolated CVT but are not a frequent cause"
  - closest text in source: "Hence, CDMP-1 mutations may be found in individuals with apparently isolated CVT, although careful examination of family members may reveal additional, subtle hand and foot abnormalities"
- `PMID:19308490` *(abstract only)*: "increased intrauterine pressure and resultant tendon contractures, or an arrest in fetal development occurring between the 7th and 12th week of gestation"
  - Text part not found as substring: 'increased intrauterine pressure and resultant tendon contractures, or an arrest in fetal development occurring between the 7th and 12th week of gestation' (note: only abstract available for PMID:19308490, full text may contain this excerpt)
- `PMID:37753062` *(abstract only)*: "ideally in the first few months of life"
  - Text part not found as substring: 'ideally in the first few months of life' (note: only abstract available for PMID:37753062, full text may contain this excerpt)
- `PMID:19308490` *(abstract only)*: "Fifty percent of children have bilateral involvement and there is no sex predilection"
  - Text part not found as substring: 'Fifty percent of children have bilateral involvement and there is no sex predilection' (note: only abstract available for PMID:19308490, full text may contain this excerpt)
- `PMID:37753062` *(abstract only)*: "no discernible gender preference"
  - Text part not found as substring: 'no discernible gender preference' (note: only abstract available for PMID:37753062, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 50 |
| Resolved | 40 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 9 |
| Terms whose name was checked | 40 |
| Terms named correctly | 40 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:192950` (9 mentions), reported as "PMIDs 15146389, 16450407"
- `ORPHA:178382` (1 mention)
- `DOID:0111568` (1 mention)
- `GARD:0005488` (1 mention)
- `MedGen:66821` (1 mention)
- `MedDRA:10066242` (1 mention)
- `RO:0004003` (1 mention)
- `MGI:1857962` (3 mentions)
- `MGI:1927871` (2 mentions)

40 of 50 terms resolved to a current term; the rest could not be looked up either way.