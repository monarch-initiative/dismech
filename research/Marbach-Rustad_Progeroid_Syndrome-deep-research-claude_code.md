---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5
cached: false
start_time: '2026-12-03T23:00:52.088293'
end_time: '2026-12-03T23:23:25.588569'
duration_seconds: 1353.5
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Marbach-Rustad Progeroid Syndrome
  mondo_id: MONDO:0859147
  category: Mendelian
  causal_genes: LEMD2
  omim_id: OMIM:619322
  synonyms: LEMD2-associated nuclear envelopathy with early progeroid appearance;
    Wormian bones-micrognathia-abnormal dentition-progeroid syndrome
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
  - claude-opus-5
  web_search_requests: 3
  num_turns: 29
  total_cost_usd: 4.048131334999999
  session_id: 84051860-b267-4f12-9f38-6417abadf6ab
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 143
  retrieval_calls: 140
  assistant_text_blocks: 2
citation_count: 53
reference_validation:
  total_references: 61
  verified: 60
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.016
  quotes_checked: 12
  quotes_valid: 8
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:37067297
  - PMID:37867468
  - PMID:31840275
  relevance_assessed: 60
  on_topic: 20
  unresolved_references:
  - PMID:17097643
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 89
  verified: 69
  not_found: 0
  obsolete: 0
  unverifiable: 20
  confabulation_rate: 0.0
  labels_checked: 35
  labels_matching: 33
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0859147
    reported_labels:
    - if available
    - structured ontology
    ontology_label: Marbach-Rustad progeroid syndrome
  - term_id: GO:0005783
    reported_labels:
    - ER, label unverified
    ontology_label: endoplasmic reticulum
  unresolvable_prefixes:
  - OMIM
  - EXT_ID
  - ORPHA
  - GARD
  - MIM
  - MGI
  - RGD
  - SGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Marbach-Rustad Progeroid Syndrome
- **MONDO ID:** MONDO:0859147 (if available)
- **Causal gene(s):** LEMD2
- **OMIM:** OMIM:619322
- **Synonyms:** LEMD2-associated nuclear envelopathy with early progeroid appearance; Wormian bones-micrognathia-abnormal dentition-progeroid syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Marbach-Rustad Progeroid Syndrome** covering all of the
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

## Summary

- **LEMD2:** No registered trial mentions LEMD2. The registry term search returned an empty result.
- **Lonafarnib label (answers the key question):** The approved indication does not name LEMD2. It is limited to HGPS and to processing-deficient progeroid laminopathies with LMNA or ZMPSTE24 genotypes, and it states that the drug is "not indicated for other Progeroid Syndromes." On the literal wording, LEMD2-associated progeroid syndrome falls outside the label.
- **Failed fetches:** The FDA news page returned HTTP 404. The accessdata label PDF returned binary content that I could not read. The Drugs@FDA page loaded but has no indication text. The DailyMed label loaded and supplied the wording.

## 1. LEMD2 trial search

URL: https://clinicaltrials.gov/api/v2/studies?query.term=LEMD2&format=json

The response was `{"studies":[]}`, with no total count. No NCT IDs were returned.

## 2. Progeria trials (comparators)

URLs: the query.cond=progeria URL, plus a second read at offset 139899 for the tail.

The response is 143,007 characters. I read the first 39,899 characters verbatim and the tail verbatim. The middle section was a model-extracted summary. Across both, I can see 12 records. The last record is NCT00094393.

**Verbatim records:**

| NCT ID | Title | Phase | Status | Interventions | Lead sponsor |
|---|---|---|---|---|---|
| NCT02579044 | Phase I/II Trial of Everolimus in Combination With Lonafarnib in Progeria | 1/2 | Enrolling by invitation | Everolimus and lonafarnib | Boston Children's Hospital |
| NCT03895528 | Lonafarnib for Patients With HGPS or Progeroid Laminopathy (expanded access, treatment IND) | Expanded access | Registry field: APPROVED_FOR_MARKETING | Lonafarnib | Eiger BioPharmaceuticals |
| NCT00425607 | Phase II Trial of Lonafarnib (a Farnesyltransferase Inhibitor) for Progeria | 2 | Completed (2009) | Lonafarnib | Monica E. Kleinman (Boston Children's); collaborator Schering-Plough |
| NCT00731016 | Treatment of HGPS With a Combination of Pravastatin and Zoledronic Acid | 2 | Completed (2013) | Zoledronic acid, pravastatin | Assistance Publique Hopitaux De Marseille |

Details from the verbatim records:
- NCT02579044 is a single-arm trial with an everolimus dose-escalation phase, and its primary outcomes include the MTD and dose-limiting toxicities. Its phase II outcomes include annual weight gain and pulse wave velocity. Estimated enrollment is 80, with a primary completion date of 2027-03.
- NCT03895528 is an expanded-access protocol. Its eligibility requires a clinical diagnosis of "HGPS or progeroid laminopathy," and it says genetic confirmation is "preferred but not required." It names no specific gene.
- NCT00425607 enrolled 29 patients. Its primary outcome was the proportion with successful weight gain. The posted result is 0.36 (95% CI 0.18 to 0.58) in 25 classic-HGPS patients. Its eligibility notes that patients with "other confirmed mutations in LMNA" were eligible and analyzed separately.
- NCT00731016 enrolled 15 patients. Its arm is pravastatin 10 mg daily with zoledronic acid.

**Model-extracted from the middle section (not verbatim):**

| NCT ID | Title (as summarized) | Phase | Status | Interventions | Sponsor |
|---|---|---|---|---|---|
| NCT07803432 | Creating stem cells from a progeria patient's blood to test candidate treatments | Observational | Not yet recruiting | None | Bundang CHA Hospital |
| NCT03871972 | Umbilical Cord Blood Transfusion in Progeria Syndrome | 1/2 | Completed | Umbilical cord blood unit (other name: oral sirolimus) | Bundang CHA Hospital |
| NCT04512963 | Phase I Study of Progerinin in Healthy Volunteers | 1 | Completed | Progerinin; placebo | PRG Science & Technology |
| NCT00879034 | A Study of Zoledronic Acid, Pravastatin, and Lonafarnib for Patients With Progeria | 2 | Completed | Lonafarnib; zoledronic acid; pravastatin | Boston Children's Hospital |
| NCT00916747 | Study of Zoledronic Acid, Pravastatin, and Lonafarnib for Patients With Progeria | 2 | Unknown (last known: active, not recruiting) | Same as NCT00879034 | Boston Children's Hospital |
| NCT06775041 | Optimal dose, safety, and PK of Progerinin in HGPS | 2 | Completed | Progerinin; lonafarnib | PRG Science & Technology |
| NCT07839351 | Observing disease progression in a patient with HGPS | Observational | Not yet recruiting | None | Bundang CHA Hospital |
| NCT00094393 | Clinical Studies of Progeria | Observational | Completed (summary) | None listed | NHGRI (NIH Clinical Center) |

The tail confirmed that NCT00094393 is the last record. Its NCT ID was not visible in the tail, so that ID comes from the summary.

Everolimus appears only in NCT02579044. Statin and bisphosphonate combinations appear in NCT00731016 (verbatim) and in NCT00879034 and NCT00916747 (summary). Sirolimus appears in NCT03871972 (summary).

## 3. Lonafarnib trial publications

URL: the lonafarnib AND progeria search URL. It returned hitCount 319. The top results were mostly reviews and off-topic papers. None of the results was an interventional trial report.

Verbatim records from the search:
- **PMID 41342417**, J Bone Miner Res 2026. First author Kreienkamp RJ. Lonafarnib "did not normalize the muscle-bone phenotype after 24 mo." Partial radial-shape normalization occurred in 25%.
- **PMID 42099136**, Curr Gene Ther 2026 (review). First author Pruthvi Raj R. Abstract describes lonafarnib as showing "modest benefits."
- **PMID 42309396**, Ageing Res Rev 2026 (review). First author Ali RS. Abstract says lonafarnib "improves vascular outcomes and survival," with persistent cardiovascular decline.
- **PMID 42667069**, Front Pharmacol 2026 (review). First author Lou J. Abstract says lonafarnib "extends patient survival."
- **PMID 40574397**, Rev Recent Clin Trials 2026 (review). First author Desai D. Reviews small-molecule HGPS trials; the visible abstract gives no numbers.
- **PMID 42210414**, J Transl Med 2026. Cancer-focused FTI review, not HGPS-specific.

Model-extracted from the tail (not verbatim):
- **PMID 42329128**, Aging (Albany NY) 2026, López-Vila C. Individual-patient systematic review. The summary reports median survival of 16.0 years for HGPS, 37.0 years for MAD-B, and 0.03 years for RD-ZMPSTE24. These figures are unverified.
- PMIDs 42947678 (antibacterial FTI), 42163643 (progerin cross-linking), and 41022702 (BPIFB4 in mice, no abstract) are off-topic.

**Key trial papers.** The search did not return these, so I fetched them by the PMIDs listed in the registry references. Their abstracts are verbatim:
- **PMID 23012407**, PNAS 2012;109(41):16666-71, Gordon LB et al. Phase II, 25 patients. Weight-gain outcome: 9 patients had a 50% or greater increase, 6 had a 50% or greater decrease, and 10 were stable. All patients improved on one or more secondary outcomes.
- **PMID 24795390**, Circulation 2014;130(1):27-34, Gordon LB et al. Untreated mean survival was 14.6 years. Treated vs untreated hazard ratio 0.13 (95% CI 0.04 to 0.37; P<0.001). Deaths were 5 of 43 treated vs 21 of 43 untreated. Treatment increased mean survival by 1.6 years.
- **PMID 29710166**, JAMA 2018;319(16):1687-1695, Gordon LB et al. Observational cohort against matched untreated controls. Primary cohort: 1 of 27 treated died vs 9 of 27 untreated (HR 0.12; 95% CI 0.01 to 0.93). Combined cohort: HR 0.23 (95% CI 0.06 to 0.90). The authors state the design limits interpretation.

## 4. FDA approval and indication

**Drugs@FDA** (https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&ApplNo=213969) loaded. It shows NDA 213969, ZOKINVY 50 MG and 75 MG capsules, company "SENTYNL THERAPS INC." The original approval was 11/20/2020 (Priority; Orphan; Type 1 New Molecular Entity). The page contains no indication text.

**FDA news page** (https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-first-treatment-hutchinson-gilford-progeria-syndrome-and-some-progeroid-laminopathies) returned HTTP 404. This is permanent, so resending it will fail the same way.

**Label PDF** (https://www.accessdata.fda.gov/drugsatfda_docs/label/2020/213969s000lbl.pdf) returned HTTP 200 as application/pdf, about 1.5 MB. The content is binary and was saved to a local file. I could not extract its text, so I did not use it.

**DailyMed label** (https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=97391d0c-943e-4c5a-8423-68e163aa7f50, packager Sentynl Therapeutics, Inc.) loaded. The verbatim Section 1 text is:

- Population: "patients 12 months of age and older with a body surface area of 0.39 m2 and above"
- "To reduce the risk of mortality in Hutchinson-Gilford Progeria Syndrome (HGPS)"
- "For the treatment of processing-deficient Progeroid Laminopathies with either:"
  - "Heterozygous LMNA mutation with progerin-like protein accumulation"
  - "Homozygous or compound heterozygous ZMPSTE24 mutations"
- Limitations of Use: "ZOKINVY is not indicated for other Progeroid Syndromes or processing-proficient Progeroid Laminopathies. Based upon its mechanism of action, ZOKINVY would not be expected to be effective in these populations."

The label's dates are "Updated November 12, 2026" (DailyMed page) and "Revised: 11/2026" (Highlights).

The model summary of the rest of this page conflicts with the verbatim text. It says the indications name no genes, which is wrong, and it gives a different revision date. I relied on the verbatim text.

**LEMD2 assessment.** LEMD2 is not named anywhere in the label text I read. The covered genotypes are LMNA heterozygous and ZMPSTE24 homozygous or compound heterozygous. The limitation excludes "other Progeroid Syndromes" and processing-proficient laminopathies. The literal reading therefore excludes LEMD2-associated progeroid syndrome. The label's own rationale, based on mechanism, also says the drug is not expected to work in those populations.

One caveat: the Eiger expanded-access protocol (NCT03895528) uses the broader wording "HGPS or progeroid laminopathy" with no gene requirement. The LEMD2 case literature calls it a "nuclear envelopathy" rather than a laminopathy, so whether it counts is a classification question the label itself does not settle.

## 5. Nuclear envelopathy management

URL: the "nuclear envelopathy" AND (treatment OR therapy OR management) search. It returned hitCount 28. I read 10 results.

Verbatim:
- **PMID 38757373**, Aging Cell 2024;23(8):e14189, Matter A et al. "LEMD2-associated progeroid syndrome: Expanding the phenotype..." It is a case report of the first female and fourth reported case. The abstract describes no treatment or outcome. It says only that the work "underscores potential therapeutic paths."
- **PMID 30905398**, Am J Hum Genet 2019;104(4):749-757, Marbach F et al. This describes two individuals with the same de novo LEMD2 variant (p.Ser479Phe). The abstract gives no treatment data. It says adolescent prognosis is "relatively good in comparison to that of classical Hutchinson-Gilford progeria syndrome."
- **PMID 36201626**, J Cell Mol Med 2022, Inesta-Vaquera F et al. Proposes stress-reporter mice as early biomarkers for progeria and for testing interventions. No therapy outcome.
- **PMID 40048438**, **PMID 35309568** (LGMD D2 TNPO3), **PMID 30723199** (LAP1B/LAP1C), **PMID 18646565** (emerinopathy/laminopathy): none has treatment content in the abstract.

Model-extracted from the tail (not verbatim):
- **PMID 31840275**, Muscle Nerve 2020, Heller SA. Says management of Emery-Dreifuss dystrophy is mainly supportive, with cardiac monitoring.
- **PMID 39501809**, Dis Model Mech 2024, Findlay AR. Says gene replacement suited to recessive disease does not readily apply to dominant myopathies.

No result gives management guidance specific to LEMD2 or to nuclear envelopathies in general. The LEMD2-specific papers report phenotype and cell biology only.

## Failed or limited fetches

- FDA news page: HTTP 404, permanent.
- Drugs@FDA page: loaded, but no indication text.
- Label PDF: binary content saved to a local file, not readable by me.
- The middle of the progeria registry response, and the tails of the two Europe PMC searches, were model summaries. Those claims are flagged above.

## URLs read

- https://clinicaltrials.gov/api/v2/studies?query.term=LEMD2&format=json
- https://clinicaltrials.gov/api/v2/studies?query.cond=progeria&format=json&pageSize=30 (also offset 139899)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=lonafarnib%20AND%20progeria%20AND%20(survival%20OR%20trial)&resultType=core&format=json&pageSize=10
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:29710166 OR EXT_ID:24795390 OR EXT_ID:23012407 (constructed from the registry reference list)
- https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&ApplNo=213969
- https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-first-treatment-hutchinson-gilford-progeria-syndrome-and-some-progeroid-laminopathies (404)
- https://www.accessdata.fda.gov/drugsatfda_docs/label/2020/213969s000lbl.pdf (binary, not parsed)
- https://dailymed.nlm.nih.gov/dailymed/search.cfm?labeltype=all&query=ZOKINVY
- https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=97391d0c-943e-4c5a-8423-68e163aa7f50
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22nuclear%20envelopathy%22%20AND%20(treatment%20OR%20therapy%20OR%20management)&resultType=core&format=json&pageSize=10

**Report prepared 3 December 2026. Interpretation note:** this report covers **Marbach‑Rustad progeroid syndrome (MARUPS)**, MONDO:0859147 / OMIM:619322 / ORPHA:659873, caused by heterozygous *de novo* variants in **LEMD2** (HGNC:21244, 6p21.31). It is not about the recessive *LEMD2* cataract/arrhythmic‑cardiomyopathy phenotype (CTRCT46, OMIM 212500) or the newly described recessive *LEMD2* muscular dystrophy, both of which are treated separately in §4 and §6 as distinct allelic entities.

**Retrieval limitations encountered in this session (stated up front because they constrain several sections):** OMIM (omim.org), Orphanet web pages, MalaCards, GARD, ClinVar's web interface, PMC HTML, PubMed HTML, ResearchGate, Cell Press/ScienceDirect and Wiley all refused automated fetches (403/402/404/captcha). **I was unable to retrieve the full text of the defining paper (Marbach et al. 2019, PMID 30905398)** through any of ~12 routes (PMC, Europe PMC full‑text XML returned HTTP 500, cell.com, ScienceDirect, OpenAlex/Unpaywall OA locations, three institutional repositories, scholar.archive.org). I therefore have its **verbatim abstract** (via Semantic Scholar) and its **HPO‑curated phenotype annotations with per‑patient frequencies** (via ontology.jax.org), but **not** its Table 1, per‑individual clinical narratives, or functional‑experiment detail. Where a fact would have come from that full text, I say so rather than filling the gap. Direct quotation of several non‑open‑access abstracts was limited by subagent quoting constraints; those are paraphrased and flagged.

---

## 1. Disease Information

### Overview

MARUPS is an ultra‑rare, autosomal dominant **nuclear envelopathy** presenting in infancy with a progeria‑like facial appearance, intrauterine and postnatal growth restriction, a severe dentofacial phenotype (hypoplastic jaws crowded with unerupted supernumerary teeth), skeletal under‑mineralization with wormian bones and hypoplastic clavicles, lipoatrophy, and cerebellar intention tremor — with **normal psychomotor development** and a course markedly less severe than classical Hutchinson‑Gilford progeria syndrome (HGPS). The causal gene is **LEMD2**, encoding LEM domain‑containing protein 2 (LEM2), an inner‑nuclear‑membrane protein. Essentially all reported cases carry the identical recurrent *de novo* missense variant **NM_181336.4:c.1436C>T, p.(Ser479Phe)**.

Defining report (verbatim abstract, Marbach F, Rustad CF, Riess A, et al., *Am J Hum Genet* 2019;104(4):749–757, PMID 30905398, DOI 10.1016/j.ajhg.2019.02.021, retrieved via api.semanticscholar.org/graph/v1/paper/PMID:30905398):

> "Here, we comprehensively characterized two individuals with a hitherto unknown genetic disorder caused by the same de novo mutation in LEMD2 (c.1436C>T;p.Ser479Phe), the gene which encodes the nuclear envelope protein LEM domain-containing protein 2 (LEMD2). Despite different ages and ethnic backgrounds, both individuals share a progeria-like facial phenotype and a distinct combination of physical and neurologic anomalies, such as growth retardation; hypoplastic jaws crowded with multiple supernumerary, yet unerupted, teeth; and cerebellar intention tremor. … We show that a recurrent de novo mutation in LEMD2 causes a nuclear envelopathy whose prognosis in adolescence is relatively good in comparison to that of classical Hutchinson-Gilford progeria syndrome."

The eponym honours the first two reporting clinicians/authors (F. Marbach, Cologne; C. F. Rustad, Oslo).

### Identifiers (all retrieved this session)

| Resource | Identifier | Retrieval source |
|---|---|---|
| MONDO | **MONDO:0859147** "Marbach-Rustad progeroid syndrome"; parent **MONDO:0015333 "progeroid syndrome"** (sole parent) | EBI OLS4 API, `ols4/api/ontologies/mondo/terms?short_form=MONDO_0859147` and its `/parents` |
| OMIM | **619322** (phenotype); gene **LEMD2 616312**; allelic variant **616312.0002** | MedGen 1784907 xrefs; ClinVar VCV000917488 xref to OMIM 616312.0002 |
| Orphanet | **ORPHA:659873** | Orphadata `api.orphadata.com/rd-cross-referencing/orphacodes/659873` (data date 2026‑06‑23) |
| MedGen | **C5543388** / UID **1784907** | ncbi.nlm.nih.gov/medgen/1784907 |
| UMLS | **C5543388** | Orphadata cross‑referencing (exact, validated); Monarch |
| GARD | **GARD:0026658** | MONDO xrefs; Monarch entity record (the GARD web page itself returned 404) |
| ICD‑10 | **Q87.5** — relation **NTBT** (the ORPHAcode is *narrower than* the ICD‑10 code), validated | `api.orphadata.com/rd-cross-referencing/orphacodes/659873` |
| ICD‑11 | **Not retrieved.** No ICD‑11 code appears in the Orphadata cross‑reference record. | — |
| MeSH | **No MARUPS‑specific MeSH descriptor retrieved.** PMID 30905398 is indexed under *Progeria* (genetics), *Phenotype*, *Artificial Intelligence*, *Diagnosis, Computer‑Assisted* | Europe PMC core record for EXT_ID:30905398 |
| Orphanet typology | "Malformation syndrome" | Orphadata |
| MONDO subsets | gard_rare, nord_rare, ordo_disorder, orphanet_rare, rare | OLS4 |

### Synonyms (retrieved)

- **Marbach‑Rustad progeroid syndrome (MARUPS)** — OMIM/MedGen preferred label
- **LEMD2‑associated nuclear envelopathy with early progeroid appearance** — MONDO exact synonym; Orphanet synonym
- **Wormian bones–micrognathia–abnormal dentition–progeroid syndrome** — the **MedGen and Orphanet *preferred* term** (MedGen page title; Orphadata "preferred term"), a MONDO exact synonym
- **LEMD2‑associated progeroid syndrome** — used as the title term by Matter et al. 2024 (PMID 38757373)

A curation note for the knowledge base: the three resources disagree on which label is preferred (OMIM/MONDO use the eponym; MedGen/Orphanet use the descriptive compound term). Both should be carried as synonyms of MONDO:0859147.

### Data provenance

**Disease‑level, not EHR‑derived.** All human knowledge is from individually published case reports (n ≈ 5–6 probands total, §9), aggregated secondarily into OMIM, MedGen, Orphanet, MONDO and HPO. There is no registry, no natural‑history study, and no EHR‑derived cohort. The HPO annotation set for OMIM:619322 derives from a **single publication, PMID 30905398**, and reports frequencies as affected‑of‑cohort counts out of 2 (ontology.jax.org/api/network/annotation/OMIM:619322) — i.e., the "frequencies" in HPO are from n = 2 and should not be read as population estimates.

---

## 2. Etiology

### Disease causal factor

**Monogenic, autosomal dominant, essentially always a *de novo* missense variant in *LEMD2*.** No environmental, infectious or multifactorial contribution has been proposed in any retrieved source.

The causal lesion is the recurrent variant **NM_181336.4:c.1436C>T, p.(Ser479Phe)** (NP_851853.1), dbSNP **rs1767330976**, GRCh38 chr6:33,772,704 G>A (NC_000006.12:g.33772704G>A), GRCh37 chr6:33,740,481 (ClinVar VCV000917488.5 via NCBI eutils esummary, db=clinvar, UID 917488; HGVS from `api.ncbi.nlm.nih.gov/variation/v0/refsnp/1767330976`). In alternative isoforms the same change is annotated S177F and S346F (ClinVar).

- Marbach 2019: same *de novo* variant in **two unrelated individuals of different ages and ethnic backgrounds** (PMID 30905398, abstract verbatim above).
- Lu et al. 2024 (*Clin Genet* 105(2):209–213, PMID 37867468, DOI 10.1111/cge.14441): third case worldwide, first in China; *de novo* c.1436C>T confirmed by Sanger in the proband and **absent in both parents and two older sisters**. Per the Europe PMC core record, the authors "propose this variant as a hotspot and recommend reanalysing negative exome cases" (paraphrase; one verbatim fragment: *"Here we describe the third case of Marbach-Rustad progeroid syndrome worldwide, which is also the first case in China."*).
- Matter et al. 2024 (*Aging Cell* 23(8):e14189, PMID 38757373, PMCID PMC11320348, DOI 10.1111/acel.14189): "heterozygous de novo c.1436C>T (p.Ser479Phe) pathogenic LEMD2 variant," found by **trio exome in 2022** (full‑text XML via Europe PMC).
- Delamain et al. 2026 (*JACC Case Rep*, article 111167, PMID 42969917, DOI 10.1016/j.jaccas.2026.111167): the same variant confirmed by **whole‑genome sequencing**.
- Keçeci et al. 2026 (*Clin Dysmorphol*, DOI 10.1097/MCD.0000000000000580, PMID 42808178): title explicitly calls it a **"hotspot LEMD2 variant."** (Abstract unobtainable — LWW/Ovid returned HTTP 402; Semantic Scholar and Crossref return `abstract: null`.)

**Mechanistic class:** a single‑residue substitution in the C‑terminal **winged‑helix (WH) domain** of LEM2 (UniProt Q8NC56 FT REGION 395..503 "Winged-Helix (WH)", retrieved from rest.uniprot.org/uniprotkb/Q8NC56.txt). The WH domain is the CHMP7‑activating module (von Appen et al. 2020, PMID 32494070) and the CHMP7‑binding C‑terminal domain (Gu et al. 2017, PMID 28242692) — so Ser479 lies in the ESCRT‑engagement surface, not in the chromatin/BAF‑binding LEM domain (FT DOMAIN 2..42). This is a structure‑based inference I am drawing from retrieved domain boundaries plus retrieved functional papers; **I did not retrieve a source that experimentally tests Ser479Phe's effect on CHMP7 binding.** Marbach et al.'s own abstract states only that "additional experiments suggested **mislocalization of mutant LEMD2 protein within the nuclear lamina**" — i.e., the published functional claim is mislocalization, and the paper's framing ("recapitulating previously published data in LEMD2-deficient cell lines") is consistent with a loss‑of‑function/dominant‑negative effect without discriminating between them.

### Risk factors

- **Genetic:** the causal variant is the entire genetic risk. No susceptibility loci, modifier genes or polygenic contribution have been reported (searched Europe PMC: "LEMD2 AND progeroid", 33 hits; none is an association study).
- **Parental age / germline mutational mechanism:** not addressed in any retrieved source. The recurrence of the identical C>T transition at a CpG‑compatible position in ≥5 unrelated families is consistent with a mutational hotspot, as the authors of Lu 2024 and Keçeci 2026 explicitly claim, but **no retrieved source provides a mutation‑rate or paternal‑age analysis.**
- **Environmental / lifestyle / occupational / infectious:** **none identified.** Searches of CTD‑type and toxicogenomic framing were not productive for this gene–disease pair; I retrieved no source proposing any environmental factor.
- **Sex:** both sexes affected; the first female case was reported only in 2024 (Matter et al., PMID 38757373, which describes itself as "the first female and fourth reported case"). With n ≈ 5–6, no sex effect can be assessed.
- **Family history / consanguinity:** irrelevant for the dominant *de novo* mechanism. Matter 2024 states the patient was "the second offspring of healthy, non-consanguineous Caucasian parents with a healthy older brother"; Lu 2024 documents unaffected parents and two unaffected sisters.

### Protective factors

**None reported.** No protective variant, modifier allele, dietary or lifestyle factor has been described. gnomAD constraint for *LEMD2* (retrieved via gnomAD GraphQL, GRCh37): **pLI 0.753, o/e LoF 0.180, o/e missense 0.667, missense Z 1.816** — i.e., the gene is under moderate–strong selection against LoF but is not among the most missense‑constrained genes; there is no evidence of a protective hypomorphic allele.

### Gene–environment interactions

**None documented.** One retrieved finding is adjacent: Matter et al. 2024 report that metformin produced **dose‑dependent lowering of insulin**, with doses "of 2000 mg/day or above contribut[ing] to insulin depression close to reference range" — a pharmacologic, not environmental, modification of a disease manifestation.

---

## 3. Phenotypes

### 3.1 HPO‑curated phenotype set (OMIM:619322)

The complete HPO annotation set, retrieved verbatim from `https://ontology.jax.org/api/network/annotation/OMIM:619322`. **Every annotation cites PMID:30905398 only**; frequencies are affected/total in that 2‑patient cohort. Monarch (`api.monarchinitiative.org/v3/api/entity/MONDO:0859147`) reports the same count (32 phenotypes) and the same labels.

| HPO ID | Term | Freq (n/2) | System |
|---|---|---|---|
| HP:0000006 | Autosomal dominant inheritance | — | inheritance |
| **Growth** | | | |
| HP:0001510 | Growth delay | 2/2 | growth |
| HP:0001511 | Intrauterine growth retardation | 1/2 (onset HP:0030674) | growth, prenatal |
| HP:0004322 | Short stature | 1/2 | growth |
| **Craniofacial / dental** | | | |
| HP:0000252 | Microcephaly | 2/2 | head & neck |
| HP:0000586 | Shallow orbits | 2/2 | head & neck |
| HP:0000520 | Proptosis | 2/2 | eye |
| HP:0000325 | Triangular face | 1/2 | head & neck |
| HP:0002003 | Large forehead | 1/2 | head & neck |
| HP:0011800 | Midface retrusion | 1/2 | head & neck |
| HP:0000347 | Micrognathia | 1/2 | head & neck |
| HP:0000444 | Convex nasal ridge | 1/2 | head & neck |
| HP:0000319 | Smooth philtrum | 1/2 | head & neck |
| HP:0000160 | Narrow mouth | 1/2 | head & neck |
| HP:0000668 | Hypodontia | 2/2 | dental |
| HP:0000706 | Eruption failure | 2/2 | dental |
| HP:0000680 | Delayed eruption of primary teeth | 2/2 | dental |
| **Skeletal** | | | |
| HP:0002645 | Wormian bones | 1/2 | skull |
| HP:0000894 | Short clavicles | 1/2 | skeletal |
| HP:0004349 | Reduced bone mineral density | 1/2 | skeletal |
| HP:0031846 | Femur fracture | 1/2 | limbs |
| **Connective tissue / skin** | | | |
| HP:0003758 | Reduced subcutaneous adipose tissue | 1/2 | connective tissue |
| HP:0001015 | Prominent superficial veins | 2/2 | (HPO assigns to cardiovascular) |
| **Neurologic** | | | |
| HP:0002080 | Intention tremor | 2/2 | nervous system |
| HP:0030890 | Hyperintensity of cerebral white matter on MRI | 1/2 | nervous system |
| HP:0003429 | CNS hypomyelination | 1/2 | nervous system |
| **Muscular** | | | |
| HP:0001324 | Muscle weakness | 1/2 | musculature |
| **Cardiovascular** | | | |
| HP:0005144 | Ventricular septal hypertrophy | 1/2 | cardiovascular |
| HP:0011712 | Complete right bundle branch block | 1/2 | cardiovascular |
| HP:0010444 | Pulmonic regurgitation | 1/2 | cardiovascular |
| **Metabolic / laboratory** | | | |
| HP:0000855 | Insulin resistance | 1/2 | laboratory/metabolism |
| **Digestive** | | | |
| HP:0004396 | Poor appetite | 1/2 | digestive |
| **Prenatal** | | | |
| HP:0001788 | Premature rupture of membranes | 1/2 (onset HP:0011461) | prenatal & birth |

Onset modifier IDs **HP:0011461** (attached to premature rupture of membranes) and **HP:0030674** (attached to IUGR) were returned by the API; Monarch's association records label these as "fetal" and "antenatal" onset respectively — I retrieved the IDs directly but the labels only via Monarch's record, so treat the labels as second‑hand.

### 3.2 Orphanet's clinical description (verbatim)

Retrieved from EBI OLS4 ORDO search (`ols4/api/search?q=Marbach-Rustad&ontology=ordo`), term ORDO_659873:

> "A rare multiple congenital anomalies/dysmorphic syndrome characterized by progeroid appearance (with triangular face, prominent eyes, crooked nose, septum deviation, micrognathia, dental crowding, supernumenary teeth and delayed dentition), microcephaly, skeletal features including Wormian bones and hypoplastic clavicles, generalized lipoathrophy, thin skin, prominent veins and intention tremor. Additional clinical features may include developmental delay, short stature and low bone density."

This adds **nasal septum deviation, generalized lipoatrophy, thin skin**, and (contrary to the OMIM description's "psychomotor development is normal") **developmental delay as a possible additional feature**. The OMIM‑derived definition quoted on MedGen 1784907 states that psychomotor development is normal and that MARUPS resembles HGPS but is "less severe with a relatively good prognosis" (paraphrased from the MedGen page as retrieved; I could not reach omim.org itself). **This is a genuine lump/split‑relevant discrepancy between sources — surface it rather than resolving it: HPO/OMIM annotate no intellectual disability, Orphanet admits developmental delay as optional, and Matter 2024 does not report cognition at all.**

### 3.3 Phenotypes added by cases 3–6 (post‑2019 phenotype expansion)

These are **not** in the HPO annotation set, because HPO's MARUPS annotations derive only from PMID 30905398. They are important for KB completeness, and each is attributed to the single case that reported it.

**Matter et al. 2024 (case 4, female, Switzerland; PMID 38757373, full text retrieved):**
- **Hepatic: steatohepatitis with hepatomegaly — the paper's headline novel finding.** Liver biopsy at age 14 showed "massive macrovesicular (ca. 70%) and microvesicular (ca. 20%) steatosis," ballooned hepatocytes, some necroinflammation, "consistent with steatohepatitis." Ultrasound: hyperechogenic parenchyma relative to right kidney; hepatomegaly with the right lobe extending below the lower renal pole. **Recurrent severe abdominal pain crises from age 14**, attributed to liver‑capsule stretch, managed with opioids and cannabis.
- **Cardiac (early adulthood): arterial hypertension and tachycardia** (metoprolol then losartan); **"a dilated, eccentric hypertrophic left ventricle"**; **"a fibrotic aortic valve with mild insufficiency and stenosis."** The authors state these were not previously documented in *LEMD2* patients.
- **Skeletal: "multiple and multilocal exostoses requiring repeated surgical removal since the age of 10 years."** (Langer‑Giedion syndrome and proximal 11p deletion syndrome were excluded.)
- **Neuro‑structural: Chiari I malformation with platybasia and basilar invagination**, plus "bilateral diffuse abnormal white matter hyperintensity with subcortical extension" on MRI at age 18 (figure legend).
- **Notably absent: "no signs of intention tremor"** — the first reported patient without the feature HPO annotates 2/2.
- **Metabolic:** peripheral insulin resistance (metformin‑responsive, dose‑dependent); **sustained hypertriglyceridemia in adulthood**; **elevated serum biotinidase activity**, which the authors call atypical and of unclear significance (they cite Forny et al. 2021, PMID 33473341, on biotinidase as a possible marker of perturbed glucose/lipid metabolism).
- Birth: 37 weeks, uneventful pregnancy, weight 2240 g (<P10), length 45 cm (<P10), OFC 30.5 cm (<P3).
- **Not reported in the main text** (supplementary Tables S1/S2 were unavailable to me, and the Wiley/BORIS PDF routes failed with 403/503): adult height/weight SD scores, DXA Z‑scores, dental findings, cognition, renal, ocular, hearing, thyroid and pubertal status, and whether growth hormone was actually administered (GH appears only as an abbreviation in the therapy panel of Figure 1).

**Delamain et al. 2026 (*JACC Case Rep*, PMID 42969917) — 30‑year‑old man; the most advanced cardiovascular and metabolic phenotype yet reported.** Per the Europe PMC core record (paraphrased; keywords: *Calcific Aortic Stenosis; Atrioventricular Block; Cardiac Magnetic Resonance; Laminopathy; Transcatheter Aortic Valve Replacement; Nuclear Envelopathy*):
- Presented with **syncope from high‑grade atrioventricular block**; background of short stature, skeletal fragility, facial dysmorphism.
- **Premature severe calcific aortic stenosis** and **mild mitral stenosis** on echocardiography.
- **Cardiac MRI: preserved biventricular function, no late gadolinium enhancement** — described as the first *in vivo* cardiac MRI characterization of this genotype.
- **CT: valvular calcification but no coronary calcium.** Chagas serology negative. WGS confirmed p.Ser479Phe.
- **Treatment: permanent pacemaker, then transcatheter aortic valve replacement 6 months later.**
- **Overt type 2 diabetes, severe hypertriglyceridemia, and nephropathy** — "the most advanced metabolic phenotype reported."
- Verbatim conclusion fragment: **"These findings support routine cardiac and metabolic surveillance in LEMD2-associated progeroid syndromes."**
- The report states four cases had been reported previously, implying this is the fifth proband; **whether he is the same individual as one of Marbach 2019's boys grown up could not be determined from the abstract** (the full text is paywalled; no PMCID).

**Keçeci et al. 2026 (*Clin Dysmorphol*, PMID 42808178):** the title announces "expanding the phenotypic spectrum with **skeletal, cutaneous, and renal findings**." Authors are from pediatric genetics, metabolism and endocrinology at Konya City Hospital and GENOKS, Ankara (Crossref metadata), implying a Turkish patient. **The abstract is not available in Europe PMC, Semantic Scholar or Crossref, and the publisher refused access (HTTP 402); I therefore cannot report what the skeletal, cutaneous and renal findings are.** This is a live gap for the KB entry; it should be filled from the full text.

### 3.4 Phenotype characteristics

- **Age of onset:** congenital/neonatal. IUGR and low birth parameters (Matter 2024); prematurity and failure to thrive (Lu 2024); HGPS was clinically suspected in both Marbach patients "during their first years" per the paper's text as surfaced in search snippets. Onset therefore maps to **congenital/neonatal onset**, with the metabolic and cardiovascular layers emerging in adolescence through the third decade.
- **Severity:** variable but consistently **milder than HGPS** (PMID 30905398 abstract, verbatim). Severity is dominated in childhood by growth failure, feeding/appetite problems and the dentofacial phenotype; in adolescence/adulthood by bone fragility, hepatic steatohepatitis with pain, insulin resistance/diabetes, dyslipidemia and valvular/conduction heart disease.
- **Progression:** **progressive, with sequential organ recruitment.** This is an inference from cross‑sectional case ages (childhood-only features in cases 1–3; hepatic and cardiac disease appearing at 14 y and "early adulthood" in case 4; calcific valve disease, AV block, diabetes and nephropathy at 30 y in case 5), **not** from any longitudinal natural‑history study — none exists.
- **Frequency among affected individuals:** only the n = 2 HPO counts above are curated. Features present in both original patients (**intention tremor, growth delay, microcephaly, shallow orbits, proptosis, hypodontia, eruption failure, delayed primary dentition, prominent superficial veins**) are the most reproducible; but intention tremor was explicitly absent in case 4, so "2/2" must not be read as obligate.
- **Quality of life impact:** **no formal QoL instrument (EQ‑5D, SF‑36, PROMIS, PedsQL) has been applied to this disease** — I found no such data. Qualitatively, from the retrieved case descriptions: recurrent severe abdominal pain crises requiring opioids and cannabis (Matter 2024), repeated exostosis surgeries since age 10 (Matter 2024), syncope and major cardiac interventions (Delamain 2026), feeding difficulty/poor appetite, and a dentition requiring complex management. Intention tremor is functionally relevant for fine motor tasks and writing, though no retrieved source quantifies it.

### 3.5 Phenotype‑type classification (for KB typing)

- **Physical manifestations / dysmorphology:** triangular face, large forehead, midface retrusion, micrognathia, convex nasal ridge, smooth philtrum, narrow mouth, shallow orbits, proptosis, microcephaly, lipoatrophy, thin skin, prominent veins.
- **Clinical signs:** intention tremor, muscle weakness, hepatomegaly, murmur/valve disease, hypertension, tachycardia.
- **Symptoms:** abdominal pain crises, poor appetite, syncope.
- **Radiographic/imaging:** wormian bones, short clavicles, reduced BMD, cerebral white‑matter hyperintensity, CNS hypomyelination, Chiari I malformation, hepatic steatosis on ultrasound, valvular calcification on CT.
- **Laboratory abnormalities:** insulin resistance, hypertriglyceridemia, overt T2DM, elevated ALT/AST, elevated serum biotinidase activity.
- **Electrophysiologic:** complete right bundle branch block (case 2 of Marbach 2019, per HPO), high‑grade AV block (Delamain 2026).
- **Behavioral changes:** none reported. No DSM/RDoC‑classifiable phenotype has been described, and psychomotor development is reported as normal by OMIM.

---

## 4. Genetic / Molecular Information

### Causal gene

**LEMD2** — HGNC:21244, approved name "LEM domain nuclear envelope protein 2" (previous name "LEM domain containing 2"); aliases **LEM2, NET25, dJ482C21.1**; alias name "lamina-associated polypeptide-emerin-MAN1 domain containing 2"; location **6p21.31**; Ensembl **ENSG00000161904**; NCBI Gene **221496**; UniProt **Q8NC56**; MANE Select **NM_181336.4 / ENST00000293760.10**, protein **NP_851853.1**; CCDS47411 and CCDS4785; OMIM **616312** (all retrieved from `rest.genenames.org/fetch/symbol/LEMD2`).

Protein: **503 aa** (UniProt Q8NC56, "LEM domain-containing protein 2," short name hLEM2; chain 2–503 after Met1 removal). Domain architecture, verbatim from `rest.uniprot.org/uniprotkb/Q8NC56.txt`:

| Feature | Residues |
|---|---|
| **LEM domain** (PROSITE PRU00313) | 2–42 |
| Disordered | 42–97 |
| **Region required for nuclear retention and interaction with LMNA isoform C** | 74–130 |
| Disordered | 127–157 |
| Disordered | 172–198 |
| **Transmembrane helix 1** | 213–233 |
| **Transmembrane helix 2** | 377–397 |
| **Winged‑helix (WH) region** | 395–503 |

**Ser479 lies within the winged‑helix region (395–503).** Leu13 (the CTRCT46 variant) lies within the LEM domain (2–42). **The two human disease variants therefore sit in functionally distinct modules of the same protein** — the chromatin/BAF‑binding LEM domain versus the ESCRT‑activating WH domain — which is the cleanest molecular explanation available for the phenotypic divergence between CTRCT46/arrhythmic cardiomyopathy and MARUPS. (Domain boundaries and variant positions retrieved; the functional assignment of the WH domain to CHMP7 activation is from von Appen 2020 PMID 32494070 and Gu 2017 PMID 28242692; the inference linking the two is mine and is untested for S479F.)

### The MARUPS variant in ClinVar (retrieved via NCBI eutils)

**ClinVar VCV000917488.5** (UID 917488), `NM_181336.4(LEMD2):c.1436C>T (p.Ser479Phe)`:
- Molecular consequence: **missense**
- **Aggregate germline classification: "Conflicting classifications of pathogenicity"**; review status **"criteria provided, conflicting classifications"**; last evaluated 2023‑06‑14
- 3 SCVs (SCV001593280, SCV005327740, SCV001245067) under 3 RCVs (RCV001174505, RCV001391659, RCV004720774)
- Cross‑references: ClinGen allele **CA363685391**; OMIM **616312.0002**
- **`allele_freq_set` is empty — no population allele frequency in ClinVar**
- Component RCVs (from the dbSNP refsnp record):
  - **RCV001174505.2 — Likely pathogenic**, single submitter with criteria, last evaluated 2019‑03‑21, origin **de novo**, clinical testing; condition recorded as a list of 19 progeroid/skeletal HPO‑style features (including "Progeroid facial appearance," "Micrognathia," "Short stature," "Proptosis," "Teeth, supernumerary"); links OMIM 616312.0002.
  - **RCV001391659.2 — Pathogenic**, "no assertion criteria provided," last evaluated 2021‑05‑12, condition **Marbach‑Rustad progeroid syndrome** (MONDO:0859147, MedGen C5543388, OMIM 619322), germline, literature‑only, citing **PMID 30905398**.
  - RCV004720774 not individually retrieved.

**Curation‑relevant flag:** despite being a recurrent *de novo* variant in ≥5 unrelated probands with a concordant phenotype and supportive cell biology, ClinVar's **aggregate status is "conflicting,"** apparently driven by a third submission I could not resolve. The variant has **not** been classified by a ClinGen Variant Curation Expert Panel as far as I could retrieve, and there is no ClinGen gene–disease validity assertion for *LEMD2*–MARUPS in anything I retrieved. Any KB statement of "Pathogenic" should name its submitter and date rather than cite "ClinVar" as if it were settled.

### Allele frequency

- **dbSNP rs1767330976** (`api.ncbi.nlm.nih.gov/variation/v0/refsnp/1767330976`): created 2021‑04‑26, last updated 2024‑11‑03; **the `frequency` array is empty — no ALFA, gnomAD or global MAF values are present.** The variant is thus absent from the queried population frequency resources, consistent with a *de novo* pathogenic allele; **I did not retrieve a direct gnomAD record for this variant** and will not assert "absent from gnomAD" as a retrieved fact.
- Gene‑level gnomAD constraint (GRCh37, retrieved via gnomAD GraphQL): **pLI 0.753; o/e LoF 0.180; o/e missense 0.667; missense Z 1.816.**
- `LEMD2[gene]` has **174 records in ClinVar** (eutils esearch, db=clinvar, count = 174).

### Variant type and functional consequence

- **Type:** single‑nucleotide missense substitution; **germline, de novo**, heterozygous. No somatic involvement has been reported; *LEMD2* is not a recognized tumor‑predisposition or somatic cancer driver gene in anything I retrieved, and no malignancy has been reported in any MARUPS patient.
- **Functional consequence:** Marbach et al. report "mutation-induced disturbance of nuclear architecture, recapitulating previously published data in LEMD2-deficient cell lines, and additional experiments suggested **mislocalization of mutant LEMD2 protein within the nuclear lamina**" (verbatim, PMID 30905398). Matter et al. 2024 independently found that **~50% siRNA knockdown of LEMD2 in HepG2 cells reproduced the patient's nuclear phenotype**, and explicitly framed this as "mimicking one functional and one diseased allele" — i.e., their working model is **haploinsufficiency‑like loss of function**. **No retrieved study has formally tested dominant‑negative versus simple loss‑of‑function behaviour for S479F** (no co‑expression/complementation assay, no S479F knock‑in animal). Label this as unresolved.

### Allelic series: other *LEMD2* disease phenotypes (keep separate from MARUPS)

Per UniProt Q8NC56 CC DISEASE lines (retrieved):

1. **Cataract 46, juvenile‑onset, with or without arrhythmic cardiomyopathy (CTRCT46; MIM:212500)** — recessive; variant **p.Leu13Arg** in the LEM domain (VAR_076992, dbSNP rs878852983, primary reference **PMID 26788539**), a Hutterite founder allele.
 ClinVar **VCV000235192.4** (retrieved): `NM_181336.4(LEMD2):c.38T>G (p.Leu13Arg)`; **Pathogenic**, last evaluated 2022‑12‑30; review status **"criteria provided, multiple submitters, no conflicts"**; 3 SCVs / 2 RCVs; conditions "Cataract 46 juvenile-onset" (OMIM 212500, MONDO:0008925, ORPHA:91492) and "LEMD2-related disorders"; xrefs ClinGen CA10581242, UniProtKB Q8NC56#VAR_076992, OMIM 616312.0001; GRCh38 chr6:33,789,079; GRCh37 chr6:33,756,856. (Note the annotation also flags a 5′‑UTR consequence for the overlapping locus LOC129996186.)
2. **Marbach‑Rustad progeroid syndrome (MARUPS; MIM:619322)** — autosomal dominant; **p.Ser479Phe** (VAR_085694, rs1767330976, reference **PMID 30905398**).
3. **Recessive *LEMD2* muscular dystrophy — a newly described third entity (2026).** Pauper M, Kölbel H, Karakesisoglou I, … Roos A. "A muscular dystrophy associated with bi-allelic LEMD2 variants: Expanding the genotype of nuclear envelopathies." *Brain Pathol* 2026;36(4):e70082, PMID 41776713, PMCID PMC13239970, DOI 10.1111/bpa.70082 (open access, full text retrieved). One 13‑year‑old boy, non‑consanguineous family, **compound heterozygous NM_181336.4:c.854-1G>A (maternal, splice acceptor, SpliceAI 1.0, CADD 34, absent from gnomAD v4.1.0) and c.1442G>A p.(Arg481His) (paternal, CADD 27, AlphaMissense 0.8, gnomAD AF 1.239 × 10⁻⁶, 2 heterozygotes).** A sibling died at 7 with suspected muscular dystrophy. Phenotype: early motor/speech delay, progressive weakness with elevated CK, elbow contractures, rigid spine by age 8, scoliosis requiring fusion, loss of ambulation (age 11 in text, 14 in figure legend — an internal discrepancy), restrictive respiratory failure on nocturnal ventilation, mild cognitive impairment, impaired growth with low GH‑dependent factors (GH declined by family), **no cardiomyopathy**; framed as **"EDMD-like … without cardiomyopathy."** Muscle EM: **abnormally lobulated myonuclei in >10% of nuclei**, irregular chromatin distribution, nuclear splitting/segmentation; nucleoplasmic mislocalization of emerin, lamin A/C and lamin B1 in occasional myonuclei; matrin‑3 irregularity. **Unbiased muscle proteomics (NMD‑GPS cohort, n = 216): LEMD2 was the only outlier surviving multiple‑testing correction — fold change 0.31 (log₂FC −1.68), adjusted p = 4.177 × 10⁻⁶** (ProteomeXchange PXD065567). ACMG classification is internally inconsistent in the paper (Results: both VUS; Discussion: "likely pathogenic") — worth flagging if this entity is curated.
 **Note the striking adjacency: p.Arg481His (recessive muscular dystrophy) sits two residues from p.Ser479Phe (dominant progeroid syndrome), both in the WH domain.** The paper itself notes the pleiotropy: *"A nearby dominant missense variant, p.Ser479Phe, has been linked to Marbach-Rustad progeroid syndrome (MIM:619322), with progeria-like features and neurologic deficits, underscoring the gene's pleiotropic impact."* It does not mention p.L13R.

**Lump/split recommendation:** keep **three** distinct *LEMD2* disease entries — MARUPS (AD, WH‑domain S479F), CTRCT46 ± arrhythmic cardiomyopathy (AR, LEM‑domain L13R), and biallelic *LEMD2* muscular dystrophy (AR, LoF + WH missense) — rather than a single "LEMD2‑related disorder." They differ in inheritance, affected protein module, organ set and age of onset. MONDO currently has no term for the 2026 muscular dystrophy entity as far as I retrieved.

### Modifier genes, epigenetics, chromosomal abnormalities

- **Modifier genes:** none reported.
- **Epigenetic information specific to MARUPS patients:** none. No methylation array, episignature or chromatin profiling of MARUPS patients has been published that I could retrieve. **This is a notable gap, given that LEM2's core function involves heterochromatin tethering**; Caravia et al. 2022 (PMID 36377660) showed "disorganised, transcriptionally silent heterochromatin at the nuclear envelope" in *Lemd2* p.L13R knock‑in cardiomyocytes, but that is a different variant in mice.
- **Chromosomal abnormalities:** none — MARUPS is not caused by CNVs, aneuploidy or rearrangement. Relevantly, Matter et al. 2024 explicitly **excluded Langer‑Giedion syndrome and proximal 11p deletion syndrome** before the exome diagnosis, because the exostoses phenotype mimicked them.

---

## 5. Environmental Information

**Not applicable.** No environmental factor, toxin, radiation exposure, pollutant, occupational exposure, dietary factor, lifestyle behaviour or infectious agent has been implicated in the causation or modification of MARUPS in any source I retrieved. The disease is fully explained by a *de novo* germline missense variant.

Two retrieved items are the closest to "environmental" content and should not be mistaken for etiologic factors:
- **Chagas serology was obtained and negative** in Delamain et al. 2026's patient — an appropriate infectious work‑up for AV block in a Brazilian patient, i.e., *differential diagnosis*, not etiology.
- Mechanistically, *mechanical* load is a disease‑relevant non‑genetic variable in the *model organism* literature: Ross et al. 2023 (PMID 37067297) showed that in *Lem2* conditional‑knockout fetal mouse hearts the defects are **myosin‑contraction‑driven**, and that "inhibiting myosin contraction or L-type calcium channels ameliorated them." Chen et al. 2023 (PMID 36656972) used **electrical stimulation and increased substrate stiffness** to unmask the L13R nuclear phenotype in cells. This makes mechanical stress a plausible disease‑modifying physical factor in mechanically active tissues — an inference from model systems, with **no human data in MARUPS.**

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

**Step 1 — Initiating lesion.** A *de novo* single‑base transition, `NM_181336.4:c.1436C>T`, **leads to** the amino‑acid substitution p.Ser479Phe in the winged‑helix (395–503) domain of LEM2, an inner‑nuclear‑membrane protein (variant and domain boundaries retrieved: ClinVar VCV000917488; UniProt Q8NC56).

**Step 2 — Protein mislocalization.** The substituted protein **results in** abnormal distribution of LEM2 within the nuclear lamina rather than its normal uniform inner‑nuclear‑membrane localization — the explicit experimental claim of Marbach et al. 2019 ("additional experiments suggested mislocalization of mutant LEMD2 protein within the nuclear lamina," verbatim). *Normal localization to the inner membrane is LMNA‑dependent (UniProt CC SUBCELLULAR LOCATION), and residues 74–130 are "required for nuclear retention and interaction with LMNA isoform C" — so mislocalization of a WH‑domain mutant is itself not fully explained; **this step is demonstrated as a phenomenon but its basis is not mechanistically resolved.***

**Step 3 — Loss/alteration of LEM2 function at the nuclear envelope.** This **branches** into the three functional arms LEM2 is known to serve (each demonstrated for wild‑type LEM2 or LEM2 depletion, **not** for S479F specifically):

- **3a — ESCRT‑mediated nuclear envelope sealing.** LEM2 is "a conserved nuclear site-specific adaptor that recruits Cmp7p/CHMP7" and downstream ESCRT‑III factors (CHMP2A, IST1/CHMP8) to holes in the nuclear membrane (Gu et al. 2017, *PNAS* 114(11):E2166–E2175, PMID 28242692 — fission yeast *lem2*/*cmp7* loss‑of‑function suppresses *vps4Δ* nuclear defects, placing LEM2 upstream in the pathway; human CHMP7/LEM2 co‑concentrate at the chromatin‑disk periphery and CHMP7 binds the LEM2 C‑terminal domain *in vitro*). Mechanistically, "LEM2 condenses into a liquid-like phase and coassembles with CHMP7 to form a macromolecular O-ring seal," with the **winged‑helix domain of LEM2 activating CHMP7**, the LEM motif binding BAF for chromatin affinity, and a proline‑arginine‑rich low‑complexity segment binding microtubules (von Appen et al. 2020, *Nature* 582:115–118, PMID 32494070). Disrupting these events "prevented downstream ESCRT recruitment and compromised spindle disassembly … [and] caused defects in nuclear integrity and DNA damage."
- **3b — Mechanical integrity and nuclear shape.** Depletion of LEM2 in human cells "leads to abnormally shaped nuclei" and severely reduced survival (Ulbert et al. 2006, *FEBS Lett* 580:6435–6441, PMID 17097643). In *C. elegans*, LEM‑2 and emerin tether chromatin to the membrane (Barger et al., bioRxiv preprint PPR1222234 — **preprint, lead only**).
- **3c — Heterochromatin tethering and gene regulation.** LEM2 mediates protein localization to chromatin (GO:0071168, IMP, PMID 28242692, verified in QuickGO). LEM2 partners SATB2; "activity-driven nuclear envelope plasticity needs SATB2, its interactor LEMD2, and the ESCRT-III/VPS4 complex," and **LEMD2‑regulated genes are enriched for *de novo* variants in intellectual disability and schizophrenia** (Feurle et al. 2021, *EMBO J* 40(3):e103701, PMID 33319920).

**Step 4 — Abnormal nuclear architecture in patient cells (the demonstrated human endpoint).** Steps 2–3 **lead to** measurable nuclear envelope deformation in patient‑derived cells. In MARUPS specifically: immunofluorescence of **patient fibroblasts** revealed "mutation-induced disturbance of nuclear architecture, recapitulating previously published data in LEMD2-deficient cell lines" (PMID 30905398, verbatim). Matter et al. 2024 extended this to two additional patient cell types — **human urothelial cells (HUCs)** and **CD19⁺ B lymphocytes** — showing by lamin A/C and emerin immunocytochemistry "irregular NE shaping, characteristic membrane invaginations and intrusions" with loss of circular nuclear morphology but preserved nuclear localization of those markers (quantified: HUCs WT n = 130 vs mutant n = 115; CD19⁺ WT n = 242 vs mutant n = 217; three independent experiments).

**Step 5 — Aberrant growth‑factor signalling.** Reduced LEM2 function **results in** sustained activation of MAPK and AKT cascades. In mouse, *Lemd2* knockout and *Lem2* knockdown in C2C12 myoblasts both cause "activation of multiple MAP kinases (ERK1/2, JNK, p38) and AKT" (Tapia et al. 2015, *PLoS One* 10(3):e0116196, PMID 25790465). **Replicated in a MARUPS‑relevant human system:** siLEMD2 HepG2 cells showed increased and sustained phospho‑AKT and phospho‑ERK1/2 at ≥72 h (Matter et al. 2024, Figure 2e). GO annotation independently records *LEMD2* in **negative regulation of PI3K/PKB signal transduction (GO:0051898**, IEA, verified in QuickGO).

**Step 6 — Branch A: DNA damage, senescence and sterile inflammation (the fibrosis/degeneration arm).** Impaired envelope repair **leads to** nuclear rupture, **which leads to** genome instability. Demonstrated for the L13R allele and for *Lemd2* deletion, not for S479F: *Lemd2*‑deficient cardiomyocytes show "nuclear envelope deformations, extensive DNA damage and apoptosis linked to p53 activation," and L13R knock‑in cardiomyocytes show disorganised, transcriptionally silent heterochromatin at the envelope (Caravia et al. 2022, *J Clin Invest* 132(22):e158897, PMID 36377660 — conclusion verbatim: "our results reveal the essentiality of LEMD2 for genome stability and cardiac function"). Chen et al. 2023 (*Circ Res* 132(2):e43–e58, PMID 36656972) resolve the chain further for L13R: the LEM‑domain mutation **disrupts LEM2–BAF interaction**, which is required to initiate nuclear‑envelope‑rupture repair; "impaired nuclear envelope rupture repair capacity resulted in increased DNA damage," with **KU80 leakage into the cytoplasm**, **cGAS recruitment to the nuclear membrane and micronuclei**, **cGAS/STING/interferon activation**, and **premature senescence** — which the authors link to fibrotic and inflammatory remodelling. Ross et al. 2023 (PMID 37067297) add the mechanical trigger: "Lem2 cKO hearts displayed high levels of DNA damage, nuclear rupture, and apoptosis," with Lem2 "critical for integrity at the nascent NE in foetal hearts, and protect[ing] the nucleus from the mechanical forces of muscle contraction."

**Step 7 — Branch B: Tissue‑level consequences in MARUPS (clinically observed, mechanistically inferred).** The combination of nuclear fragility, aberrant MAPK/AKT signalling and (inferred) senescence **results in** the organ phenotype:
- *Mesenchymal/osteogenic lineages* → reduced bone mineral density, wormian bones, short clavicles, micrognathia with eruption failure, fractures; **inferred**, with no bone‑cell study in MARUPS.
- *Adipose* → generalized lipoatrophy and reduced subcutaneous fat; **inferred**. Mechanistically plausible by analogy with laminopathic lipodystrophy (Dutour et al. 2011, PMID 21724554, cited by Matter et al. for the high prevalence of laminopathies among metabolic‑syndrome patients), but not demonstrated.
- *Hepatocyte* → steatohepatitis. Matter et al. propose "a potential role for LEMD2 in hepatic homeostasis regulation," supported by their HepG2 knockdown model and by the hepatocyte‑specific *Lmna* knockout mouse that develops male‑selective steatohepatitis (Kwan et al. 2017, PMID 28913408).
- *Cardiomyocyte, cardiac conduction tissue and valve interstitium* → septal hypertrophy, RBBB (Marbach 2019), eccentric hypertrophy with fibrotic aortic valve (Matter 2024), high‑grade AV block and premature **calcific** aortic stenosis (Delamain 2026). The conduction/myocardial arm is strongly supported by *Lemd2* mouse cardiac models; **the premature calcific valve phenotype has no mechanistic model and is, at present, an unexplained clinical observation.**
- *Cerebellum/white matter* → intention tremor, white‑matter hyperintensity, CNS hypomyelination. Note **GTEx shows cerebellum as the highest‑expressing tissue for *LEMD2*** (below), which makes a cell‑intrinsic cerebellar mechanism attractive — but **no neuropathology or cerebellar model of LEM2 loss was retrieved**, so this remains a correlation.
- *Skeletal muscle* → muscle weakness; GO records *LEMD2* in **skeletal muscle cell differentiation (GO:0035914**, IGI, PMID 19720741, verified), and *Lemd2* heterozygous mice show **delayed cardiotoxin‑induced muscle regeneration** (Tapia 2015; MGI allele record for Lemd2^Gt(DD0639)Wtsi, MP:0031328).

**Step 8 — Metabolic branch.** Insulin resistance (1/2 in HPO) **progresses to** overt type 2 diabetes and severe hypertriglyceridemia with nephropathy by the third decade (Delamain 2026), with metformin‑responsive peripheral insulin resistance at an intermediate stage (Matter 2024). The link from nuclear‑envelope dysfunction to insulin resistance is **inferred by analogy to laminopathies** and supported by the sustained AKT/ERK activation Matter et al. demonstrated in LEMD2‑knockdown hepatocytes; **the causal chain from LEM2 to insulin signalling has not been demonstrated.**

### 6.2 Checklist coverage

- **Molecular pathways:** ESCRT‑III / CHMP7 / VPS4 nuclear envelope sealing (Reactome annotations for Q8NC56 include R‑HSA‑9668335/9668389/9668395/9668398/9668405/9668415/9668419, all assigned to GO:0005635 nuclear envelope, verified in QuickGO); MAPK (ERK1/2, JNK, p38); PI3K‑AKT; p53 DNA‑damage response; cGAS‑STING type‑I interferon. **No Wnt or mTOR involvement was retrieved** (note that everolimus is in trial for HGPS, NCT02579044 — not for MARUPS).
- **Cellular processes:** nuclear envelope reformation after mitosis, nuclear envelope rupture repair, spindle disassembly, heterochromatin tethering, apoptosis, cellular senescence, DNA damage response, myoblast differentiation, cell‑cycle/mitotic exit.
- **Protein dysfunction:** missense substitution in the WH/CHMP7‑activating domain → mislocalization within the lamina (demonstrated); loss of function/haploinsufficiency‑like behaviour (inferred from knockdown phenocopy); dominant‑negative behaviour **untested**.
- **Metabolic changes:** insulin resistance → T2DM; hypertriglyceridemia; hepatic macro‑ and microvesicular steatosis; **elevated serum biotinidase activity** (Matter 2024; the authors cite Forny et al. 2021, PMID 33473341, proposing biotinidase as a marker of perturbed glucose/lipid metabolism — an intriguing, unreplicated observation).
- **Immune involvement:** no immunodeficiency or autoimmunity reported in patients. The **cGAS/STING/IFN sterile‑inflammation axis** is mechanistically implicated for *LEMD2* L13R (Chen 2023) and is a plausible but untested contributor to MARUPS fibrosis; a 2025 review of sterile inflammation in laminopathies exists (de Faria et al., *Eur J Cell Biol* 2025, PMID 40897109 — retrieved as a citation only, not read).
- **Tissue damage mechanisms:** mechanical stress‑induced nuclear rupture; DNA damage; apoptosis; fibrosis (endocardial fibrosis in L13R mice; valve fibrosis/calcification in patient case 4/5); hepatic necroinflammation.
- **Biochemical abnormalities:** no enzyme deficiency, receptor or ion‑channel defect is involved. Elevated ALT/AST and biotinidase are secondary.
- **Epigenetic changes:** heterochromatin disorganisation at the nuclear envelope is demonstrated in L13R knock‑in mouse cardiomyocytes (Caravia 2022). **No patient epigenomic data for MARUPS exists.**
- **Molecular profiling:** Transcriptomics — RNA‑seq was performed in *Lem2* cKO mouse hearts (Ross 2023), not in MARUPS patients. Proteomics — the only *LEMD2* human proteomic dataset is from the **recessive muscular dystrophy** patient (Pauper 2026; ProteomeXchange **PXD065567**; LEMD2 fold change 0.31, adj. p = 4.18 × 10⁻⁶). Metabolomics / lipidomics — **none for MARUPS.** Single‑cell, spatial transcriptomics, multi‑omics integration, CRISPR/RNAi screens in a MARUPS context — **none retrieved.**
- **Verified GO terms for LEMD2** (QuickGO, UniProtKB:Q8NC56; 35 annotations retrieved — term names cross‑checked against UniProt DR lines):
 *Biological process:* **GO:0006998** nuclear envelope organization (IMP, PMID 17097643); **GO:0071763** nuclear membrane organization (IBA); **GO:0071168** protein localization to chromatin (IMP, PMID 28242692); **GO:0035914** skeletal muscle cell differentiation (IGI, PMID 19720741); **GO:0060914** heart formation (IEA); **GO:0022008** neurogenesis (IEA); **GO:0051898** negative regulation of PI3K/PKB signal transduction (IEA).
 *Cellular component:* **GO:0005637** nuclear inner membrane (IDA PMID 16339967; EXP PMID 17097643, **PMID 30905398**, PMID 32494070); **GO:0005635** nuclear envelope (IDA PMID 28242692; TAS Reactome); **GO:0031965** nuclear membrane; **GO:0034399** nuclear periphery; **GO:0000785** chromatin (IDA PMID 28242692); **GO:0005819** spindle; **GO:0016020** membrane; **GO:0005783** (endoplasmic reticulum — IDA PMID 28242692; *name not returned by either source, so treat the label as unverified*).
 *Molecular function:* **GO:0005515** protein binding (IPI; PMIDs 28242692, 28514442, 33961781; *label unverified by the retrieved sources*).
 Note that **PMID 30905398 is itself a GO evidence source for GO:0005637** — the MARUPS paper contributed the experimental localization annotation.
- **Cell types involved** (named in words; **CL identifiers were not retrieved in this session and must be looked up before entry**): osteoblast/osteocyte, odontoblast/ameloblast and dental follicle cells (inferred from eruption failure), adipocyte, hepatocyte, cardiomyocyte, cardiac conduction‑system cell, valve interstitial cell, oligodendrocyte (inferred from hypomyelination), cerebellar Purkinje cell (inferred from intention tremor), skeletal muscle myoblast/myocyte, dermal fibroblast (the studied patient cell type), urothelial cell and CD19⁺ B lymphocyte (studied patient cell types in Matter 2024).

---

## 7. Anatomical Structures Affected

**Identifier caveat: I did not retrieve UBERON, FMA or SNOMED CT identifiers in this session. Structures are therefore named in words only, and the CURIEs must be looked up before populating the KB. I am not supplying remembered UBERON IDs.**

### Organ level

**Primary (directly affected, consistently):**
- **Craniofacial skeleton** — mandible and maxilla (hypoplastic jaws), calvarium (wormian bones, large forehead, microcephaly), orbits (shallow orbits with proptosis), nasal skeleton (convex ridge, septal deviation per Orphanet)
- **Teeth / dentition** — hypodontia, multiple unerupted supernumerary teeth, delayed primary eruption, dental crowding
- **Appendicular and axial skeleton** — clavicles (hypoplastic/short), long bones (femur fracture, reduced BMD), spine (scoliosis in the recessive MD patient; basilar invagination/platybasia in case 4)
- **Subcutaneous adipose tissue** — generalized lipoatrophy
- **Skin** — thin skin with prominent superficial veins
- **Cerebellum and cerebral white matter** — intention tremor; white‑matter hyperintensity; CNS hypomyelination
- **Heart** — interventricular septum (hypertrophy), left ventricle (eccentric hypertrophy), **aortic valve** (fibrosis → premature severe calcific stenosis), **mitral valve** (mild stenosis), **pulmonic valve** (regurgitation), **conduction system** (complete RBBB; high‑grade AV block)

**Secondary / later‑onset:**
- **Liver** — steatohepatitis, hepatomegaly (right lobe below the lower renal pole)
- **Pancreatic islet/insulin target tissues** — insulin resistance → overt T2DM
- **Kidney** — nephropathy (Delamain 2026); renal findings also announced by Keçeci 2026, content unretrieved
- **Skeletal muscle** — weakness
- **Craniocervical junction / hindbrain** — Chiari I malformation (case 4)
- **Bone surfaces** — multiple multilocal exostoses (case 4)

**Body systems:** skeletal, dental/craniofacial, cardiovascular, central nervous, endocrine/metabolic, hepatobiliary, integumentary/adipose, musculoskeletal, renal, and (prenatally) the fetal membranes (premature rupture).

### Tissue and cell level

Connective/skeletal tissue (bone, cartilage), dental hard and follicular tissue, adipose tissue, cardiac muscle and cardiac conduction tissue, valvular connective tissue, hepatic parenchyma, CNS white matter (myelin) and cerebellar cortex, skeletal muscle, dermis, vascular wall. Patient cell types actually studied: **dermal fibroblast** (Marbach 2019), **human urothelial cell** and **CD19⁺ B lymphocyte** (Matter 2024) — the last two are notable because they establish that the nuclear phenotype is detectable in non‑invasively accessible cells.

### Subcellular level (verified GO cellular‑component terms)

**GO:0005637 nuclear inner membrane** (the primary compartment — LEM2 is a multi‑pass inner‑nuclear‑membrane protein), **GO:0005635 nuclear envelope**, **GO:0031965 nuclear membrane**, **GO:0034399 nuclear periphery**, **GO:0000785 chromatin**, **GO:0005819 spindle** (during post‑mitotic reformation), **GO:0016020 membrane**, and GO:0005783 (ER, label unverified). Human Protein Atlas annotates LEMD2 subcellular location as **"Nuclear membrane" (main and additional)**, antibody HPA017340 (retrieved via proteinatlas.org API).

### Localization and lateralization

Craniofacial, skeletal, dental and lipoatrophic features are **bilateral and broadly symmetric**. Brain MRI findings are described as **"bilateral diffuse abnormal white matter hyperintensity with subcortical extension," predominantly around the frontal horns** (Matter 2024, figure legend). Valve disease is lesion‑specific (aortic > mitral > pulmonic). Exostoses are "multilocal." The only asymmetric finding retrieved is incidental and from a mouse: IMPC reports "Left posterior chamber depth" abnormality in heterozygous *Lemd2*^em1(IMPC)Bay females.

### Expression context (relevant to tissue selectivity)

GTEx v10 median TPM for ENSG00000161904.12 (retrieved, gtexportal.org/api/v2): **brain cerebellum 73.5**, cerebellar hemisphere 70.6, endocervix 65.3, uterus 63.9, ovary 63.6, thyroid 61.3, spleen 61.1, fallopian tube 60.5, testis 59.9, tibial nerve 56.2; **lowest: heart left ventricle 12.4, liver 16.2.** Human Protein Atlas classifies RNA tissue specificity as **"low tissue specificity."**
**This is mechanistically discordant and worth flagging:** the two organs with the most severe adult disease (heart, liver) are among the *lowest* expressors, while the highest expressor (cerebellum) produces a relatively mild sign (intention tremor). Expression level alone does not predict tissue vulnerability here; the mouse data (Ross 2023) suggest instead that **mechanical load and developmental timing** determine which tissues decompensate.

---

## 8. Temporal Development

### Onset

- **Congenital / prenatal–neonatal onset.** Prenatal manifestations: IUGR (HP:0001511, 1/2, onset annotated antenatal) and premature rupture of membranes (HP:0001788, 1/2, onset annotated fetal). Matter's patient was born at 37 weeks with weight 2240 g (<P10), length 45 cm (<P10), OFC 30.5 cm (<P3). Lu's proband had premature birth and failure to thrive.
- **Onset pattern: chronic and insidious.** HGPS was clinically suspected in the two index children "during their first years" because of the early progeria‑like appearance with little subcutaneous fat and triangular facies (from the Marbach 2019 text as surfaced in search; the full text was not retrievable).
- **Diagnostic onset is typically delayed.** Lu et al.'s patient had a **non‑diagnostic exome at age 1 and was solved only on reanalysis four years later** — the basis for their recommendation to reanalyse negative exomes. Matter's patient was diagnosed by trio exome **in 2022**, after a childhood of misdirected work‑up (Langer‑Giedion and 11p deletion syndromes were considered). Delamain's patient was diagnosed/confirmed by WGS at 30.

### Progression (constructed from cross‑sectional case ages; **no natural‑history study exists**)

| Approximate window | Features first documented |
|---|---|
| Prenatal | IUGR, premature rupture of membranes |
| Birth–3 y | low birth parameters, microcephaly, progeroid facies, lipoatrophy, triangular face, feeding difficulty/poor appetite, failure to thrive, motor delay (Lu) |
| Childhood (3–10 y) | delayed/failed dental eruption, supernumerary unerupted teeth, short stature, wormian bones, short clavicles, reduced BMD, intention tremor, muscle weakness, white‑matter hyperintensity; **exostoses from age 10** (case 4) |
| Adolescence (10–18 y) | **hepatic steatohepatitis with pain crises from age 14** (case 4), femur fracture (case 1 or 2), insulin resistance, Chiari I/platybasia and white‑matter change on MRI at 18 (case 4) |
| Early adulthood (18–25 y) | arterial hypertension, tachycardia, dilated eccentric hypertrophic LV, fibrotic aortic valve with mild stenosis/insufficiency, sustained hypertriglyceridemia (case 4) |
| Third decade (~30 y) | **high‑grade AV block with syncope → pacemaker; severe calcific aortic stenosis → TAVR; mild mitral stenosis; overt type 2 diabetes; severe hypertriglyceridemia; nephropathy** (case 5, Delamain 2026) |

- **Progression rate:** slow and chronic over decades, in explicit contrast to HGPS. "Prognosis in adolescence is relatively good in comparison to that of classical Hutchinson-Gilford progeria syndrome" (PMID 30905398, verbatim). For comparison, untreated HGPS mean survival is **14.6 years** (Gordon et al., *Circulation* 2014;130(1):27–34, PMID 24795390, retrieved verbatim) — MARUPS patients are alive and ambulant at 25 and 30.
- **Course pattern:** **progressive with a superimposed episodic component** — the abdominal pain crises of case 4 are recurrent/episodic, and the exostoses required repeated surgery.
- **Duration:** chronic, lifelong.
- **Disease staging:** **no formal staging system exists.** The table above is a descriptive natural‑history sketch assembled from five cases and should be labelled as such.

### Patterns

- **Remission:** none; no spontaneous or treatment‑induced remission has been reported. Specific manifestations are modifiable: metformin lowered insulin dose‑dependently; pacemaker and TAVR corrected the cardiac decompensation.
- **Critical periods:** no human data. **Model‑organism evidence identifies a sharp developmental window:** *Lem2* conditional knockout in **embryonic** cardiomyocytes produced underdeveloped, transcriptionally abnormal hearts with DNA damage, nuclear rupture and apoptosis, whereas reducing Lem2 to ~45% in **adult** cardiomyocytes produced "no overt dysfunction up to 18 months of age" (Ross et al. 2023, PMID 37067297). The authors interpret this as Lem2 being required to protect the **nascent** nuclear envelope from contractile mechanical force. **Transferring this to a human intervention window for MARUPS is an inference and is untested.** Clinically, the actionable windows that are defensible from the retrieved literature are (i) early childhood for feeding/growth and dental planning, (ii) adolescence for bone, hepatic and metabolic surveillance, and (iii) early adulthood for cardiac conduction and valve surveillance.

---

## 9. Inheritance and Population

### Epidemiology

- **No prevalence or incidence estimate exists.** `api.orphadata.com/rd-prevalence/orphacodes/659873` returned **HTTP 404** — Orphanet holds no prevalence record for ORPHA:659873. No figure is available from OMIM (inaccessible), GARD (404), or any publication retrieved.
- **Reported case count (the only quantitative epidemiologic statement that can be sourced):**
 1–2. Marbach et al. 2019, two unrelated individuals (PMID 30905398) — "different ages and ethnic backgrounds"
 3. Lu et al. 2024, **China** — "the third case … worldwide, which is also the first case in China" (verbatim fragment, PMID 37867468)
 4. Matter et al. 2024, **Switzerland**, "the first female and fourth reported case" (PMID 38757373)
 5. Delamain et al. 2026, 30‑year‑old man, Brazil (sponsor institutions and the Chagas work‑up imply Brazil); their background states "four cases have been reported" before theirs (PMID 42969917)
 6. Keçeci et al. 2026, **Turkey** (author affiliations: Konya City Hospital, GENOKS Ankara) (PMID 42808178)
 **Total ≈ 5–6 published probands.** I cannot exclude that the Delamain patient is a previously reported individual re‑reported in adulthood; the paywalled abstract does not say, and the patient's age (30) and sex are compatible with one of the 2019 boys. **Flag this explicitly in the KB rather than asserting a count of 6.**
- **Classification:** an ultra‑rare disease; Orphanet typology "Malformation syndrome"; in MONDO's rare‑disease subsets.

### Genetic etiology parameters

- **Inheritance: autosomal dominant (HP:0000006** in the HPO annotation set; Monarch confirms autosomal dominant inheritance for MONDO:0859147). In practice **all reported cases are *de novo***; **no transmission from an affected parent to a child has been reported**, so the dominant designation rests on mode of action rather than on observed segregation.
- **Penetrance:** **complete in all reported heterozygotes** (every known carrier of p.Ser479Phe is affected), but this is a truism of ascertainment — all cases were found by phenotype‑driven sequencing. **There are no unaffected carriers and no population carriers (rs1767330976 has no frequency data), so penetrance is formally unestimated.**
- **Expressivity: variable.** The clearest evidence: intention tremor was 2/2 in the original pair but **explicitly absent** in case 4; hepatic steatohepatitis and exostoses were present only in case 4; calcific aortic stenosis, AV block and overt diabetes only in case 5. Because the variant is invariant across patients, **the phenotypic variability must arise from modifiers, stochastic factors or (most parsimoniously for the metabolic/cardiac features) age at ascertainment** — my inference, not a published analysis.
- **Genetic anticipation:** not applicable (no repeat expansion; no multi‑generation families).
- **Germline mosaicism:** **not reported.** No parental mosaicism study was described in any retrieved report; Lu et al. tested both parents and two siblings by Sanger and found the variant absent, which does not exclude low‑level parental gonadal mosaicism. Somatic mosaicism in a patient has not been described.
- **Founder effects:** none for MARUPS. **Contrast:** the allelic CTRCT46 variant p.Leu13Arg **is** a Hutterite founder allele (the Hutterite origin was established in the CTRCT46 literature, PMID 26788539 per UniProt's disease reference; I did not retrieve that paper's text directly, so treat the Hutterite attribution as a secondary‑source claim here).
- **Consanguinity:** no role for MARUPS (dominant *de novo*). Matter 2024 explicitly documents non‑consanguineous parents. Consanguinity *is* relevant to the recessive *LEMD2* entities — though notably Pauper 2026's biallelic muscular‑dystrophy family was also non‑consanguineous.
- **Carrier frequency:** **not applicable** for a dominant *de novo* disorder; and no population frequency data exist for the allele.

### Population demographics

- **Affected populations:** no ethnic predilection. Reported probands span **European (Marbach's two were of "different ethnic backgrounds"; Swiss), Chinese, Brazilian (inferred) and Turkish (inferred)** origins — consistent with a recurrent *de novo* hotspot rather than a founder allele.
- **Geographic distribution:** sporadic and worldwide; no endemic region.
- **Variant geography:** the **same** variant in every reported case on at least three continents — the strongest available argument for a mutational hotspot.
- **Sex ratio:** cases 1–3 male, case 4 female, case 5 male; sex of case 6 unknown. With n ≈ 5–6, **no sex ratio can be estimated**; the notable fact is that the first female was reported only in 2024, which is plausibly chance.
- **Age distribution of affected individuals:** reported ages span the neonatal period to **30 years** (oldest reported living patient, Delamain 2026). **No death has been reported in any MARUPS patient in the literature I retrieved.**

---

## 10. Diagnostics

### Clinical/laboratory tests (as used in reported cases)

- **Routine chemistry:** elevated **ALT and AST** (Matter 2024; numeric values in unavailable Table S2); **fasting glucose/HbA1c and insulin** (insulin resistance; overt T2DM in case 5); **triglycerides** (sustained elevation in case 4; "severe hypertriglyceridemia" in case 5); renal function/proteinuria (nephropathy in case 5). **Serum biotinidase activity** was elevated in case 4 — an unexpected finding the authors call atypical and of unclear significance. **LOINC codes were not retrieved and are not supplied.**
- **Biomarkers:** **there is no diagnostic or monitoring biomarker for MARUPS.** No FDA‑qualified biomarker; no progerin‑equivalent assay. *Critically for differential diagnosis:* MARUPS is **not** a lamin‑A‑processing disorder, so progerin accumulation assays — which support HGPS and ZMPSTE24‑related disease — would not be expected to be informative. (This follows from the Zokinvy label's distinction between "processing-deficient" and "processing-proficient" progeroid laminopathies, §12; I retrieved no study that measured progerin in a MARUPS patient.)
- **Imaging actually used in reported cases:** skeletal survey/radiographs (wormian bones, hypoplastic clavicles, exostoses); **DXA** for bone mineral density (reduced BMD is HPO‑annotated; Matter's Figure 1 lists BMD among diagnostics, but **no Z‑scores are available in the retrievable text**); **brain MRI** (white‑matter hyperintensity, hypomyelination, Chiari I with platybasia and basilar invagination); **head CT with 3D skull reconstruction** (Matter 2024); **liver ultrasound** (hyperechogenic parenchyma, hepatomegaly); **echocardiography** (septal hypertrophy, valve stenosis/regurgitation, LV geometry); **cardiac MRI** (preserved biventricular function, **no late gadolinium enhancement** — Delamain 2026, reported as the first *in vivo* CMR characterization); **cardiac CT** (valvular calcification, absent coronary calcium); dental radiography/panoramic imaging for unerupted supernumerary teeth. **RadLex identifiers were not retrieved.**
- **Electrophysiology:** **ECG is essential** — complete right bundle branch block (HPO 1/2) and high‑grade AV block with syncope (case 5). Holter/ambulatory monitoring is implied but not explicitly described.
- **Functional tests:** no pulmonary or exercise testing reported for MARUPS (restrictive respiratory failure with nocturnal ventilation is a feature of the *recessive* muscular dystrophy entity, not MARUPS).
- **Biopsy / pathology:** **liver biopsy** (case 4, age 14) is the only diagnostic biopsy reported in MARUPS: "massive macrovesicular (ca. 70%) and microvesicular (ca. 20%) steatosis," ballooned hepatocytes, some necroinflammation, "consistent with steatohepatitis." **Research‑grade cellular diagnostics:** immunocytochemistry for **lamin A/C and emerin** on patient **fibroblasts** (Marbach 2019), **urothelial cells** and **CD19⁺ B lymphocytes** (Matter 2024) demonstrates "irregular NE shaping, characteristic membrane invaginations and intrusions." This is a **supportive functional assay, not a validated clinical test**, but the use of urine‑derived urothelial cells is an attractive non‑invasive route for future functional confirmation.

### Genetic testing

- **Recommended approach: trio exome or genome sequencing.** Every reported diagnosis was made by **WES (trio)** or **WGS**; no clinical single‑gene *LEMD2* test is likely to be ordered prospectively, because the phenotype is not recognizable enough a priori.
- **Single‑gene / targeted testing:** appropriate only for **confirmation** (Sanger of c.1436C>T and parental testing to establish *de novo* status, as done by Lu et al.) or for cascade exclusion in siblings.
- **Panels:** *LEMD2* should be on **progeroid/premature‑aging panels, laminopathy/nuclear‑envelopathy panels, lipodystrophy panels, and skeletal dysplasia/wormian‑bone panels.** GTR lists **2 genetic tests for the "Wormian bones, micrognathia, abnormal dentition, progeroid syndrome" concept — one deletion/duplication analysis and one sequence analysis of the entire coding region** (MedGen 1784907). That is a thin testing landscape; a KB entry should note that panel coverage of *LEMD2* is not guaranteed.
- **Exome reanalysis is specifically indicated.** Lu et al. 2024's case was **missed by WES at age 1 and diagnosed only on reanalysis four years later**, and they explicitly "recommend reanalysing negative exome cases" on the basis that c.1436C>T is a hotspot. For a knowledge base this is the single most actionable diagnostic point.
- **WGS utility:** demonstrated (Delamain 2026 used WGS). No WGS‑specific advantage over WES is documented for this variant class.
- **CMA / karyotype / FISH:** **not diagnostic for MARUPS.** Their role is in excluding mimics — Matter et al. explicitly excluded **Langer‑Giedion syndrome** and **proximal 11p deletion syndrome** (both contiguous‑gene/deletion disorders presenting with exostoses) before the exome diagnosis. CMA will be normal in MARUPS.
- **mtDNA testing, repeat‑expansion testing:** not applicable.

### Omics‑based diagnostics

- **RNA‑seq / transcriptomics:** no established diagnostic role for MARUPS; would only be informative for splice‑altering alleles (relevant to the recessive entity's c.854‑1G>A).
- **Proteomics:** not clinically established, **but of demonstrated diagnostic power in the allelic recessive entity** — Pauper et al. 2026 used **unbiased muscle proteomics as the primary pointer to *LEMD2*** ("Proteomics-guided exome re-analysis identifies bi-allelic variants in the nuclear envelope LEMD2 gene", graphical‑abstract line, verbatim), with LEMD2 the sole significant outlier (FC 0.31, adj. p = 4.18 × 10⁻⁶) in a 216‑sample cohort. Whether an S479F missense allele would show a comparable protein‑abundance reduction is **unknown**.
- **Metabolomics, lipidomics, epigenomics (episignature), liquid biopsy:** **no data for MARUPS.** Given that *LEMD2* is a chromatin‑tethering gene, an episignature study is an obvious unmet opportunity.

### Clinical criteria and differential diagnosis

- **There are no published diagnostic criteria, no society guideline, and no GeneReviews chapter for MARUPS** (none retrieved). Diagnosis is **molecular**: the recurrent *de novo* p.Ser479Phe variant in a child with progeroid facies, growth restriction, the characteristic dental phenotype and intention tremor.
- **The most specific clinical handle** combines three elements that are unusual together: **(1) progeroid facies with lipoatrophy, (2) hypoplastic jaws crowded with multiple unerupted supernumerary teeth, and (3) cerebellar intention tremor with preserved cognition.** The dental finding in particular differs from HGPS.
- **Differential diagnosis** (each entry sourced):
 – **Hutchinson‑Gilford progeria syndrome (HGPS, OMIM 176670, *LMNA*)** — the principal mimic; HGPS was clinically suspected in both index patients. Distinguish by: far more severe and rapidly fatal course (untreated mean survival 14.6 y, PMID 24795390) with prominent alopecia, sclerodermatous skin, severe atherosclerotic coronary and cerebrovascular disease; MARUPS has a "relatively good" adolescent prognosis (PMID 30905398), supernumerary unerupted teeth, and intention tremor.
 – **Other nuclear envelopathies.** Deep‑neural‑network facial analysis in Marbach et al. placed the two patients in "phenotypic proximity to other nuclear envelopathies," and an unsupervised similarity model "clustered both individuals closely together" (verbatim) — i.e., the facial gestalt is nuclear‑envelopathy‑like, not syndrome‑unique. Relevant comparators include *TOR1AIP1*‑associated nuclear envelopathies (Lessel I et al., *Hum Genet* 2020, PMID 32055997, PMCID PMC7078146) and the *LMNA*/*ZMPSTE24* atypical progeroid syndromes (Garg et al., *J Clin Endocrinol Metab* 2009, PMID 19875478; Hussain et al., *LMNA* p.T10I generalized‑lipodystrophy progeroid syndrome, PMID 29267953 — both cited by Matter et al.).
 – **SATB2‑associated syndrome.** A published commentary notes that the LEMD2 phenotype shares "dental and craniofacial abnormalities, feeding difficulties, dysmorphic features, and low bone mineral density" with SAS (surfaced in search results; I could not retrieve the commentary itself — **treat as a lead, not a verified citation**). This overlap is mechanistically rational given the demonstrated **SATB2–LEMD2 protein interaction** (Feurle et al. 2021, PMID 33319920).
 – **Langer‑Giedion syndrome and proximal 11p deletion syndrome** — explicitly excluded in case 4 because of exostoses.
 – **Mandibuloacral dysplasia (*LMNA*, *ZMPSTE24*) and *MTX2*‑related mandibuloacral dysplasia progeroid syndrome** — retrieved as related progeroid entities in the search corpus (e.g., PMC10965776 for *MTX2*); overlapping micrognathia, lipoatrophy and skeletal findings.
 – **Cleidocranial dysplasia (*RUNX2*)** deserves consideration on phenotype grounds — hypoplastic clavicles, wormian bones, delayed eruption and **supernumerary unerupted teeth** are the cardinal CCD features and overlap MARUPS almost point for point. **I did not retrieve a source that makes this comparison**, so I flag it as my own differential reasoning that a curator should verify; it is, however, the differential most likely to be raised by a dentist or radiologist.
 – **Chagas disease** — a necessary exclusion for AV block in an endemic region (serology negative, Delamain 2026).
 – For a general framework, Lessel D & Kubisch C, "Hereditary Syndromes with Signs of Premature Aging," *Dtsch Arztebl Int* 2019;116:489–496, PMID 31452499, PMCID PMC6726857, DOI 10.3238/arztebl.2019.0489, is the relevant review (co‑authored by two of the Marbach 2019 authors) — **its full text was not retrievable (Europe PMC returned HTTP 500), so I cannot report its classification scheme or table.** Worm C et al., "Defining the progeria phenome," *Aging (Albany NY)* 2024;16(3):2026–2046, PMID 38345566, PMCID PMC10911340, DOI 10.18632/aging.205537, **does include "Marbach-Rustad Progeroid Syndrome" with gene LEMD2 in its Table 1 of 32 premature‑aging syndromes** (verified in the retrieved full text), and provides an SVM classifier for progeria phenotypes at mitodb.com — but the per‑disease phenotype prevalences for MARUPS are in figures/supplements I could not read.

### Screening

- **Newborn screening: not applicable and not performed anywhere.** No biochemical marker exists.
- **Carrier screening: not applicable** (dominant, *de novo*).
- **Cascade screening: essentially not applicable** — unaffected parents of a *de novo* case need no cascade testing, and sibling recurrence risk is low (see §13).
- **Prenatal/preimplantation testing** is technically available once the familial variant is known, but with a *de novo* variant and unaffected parents the indication is weak; see §13.

---

## 11. Outcome / Prognosis

### Survival and mortality

- **No death has been reported in any MARUPS patient** in the literature I retrieved. The oldest reported patient is **30 years old** and underwent pacemaker implantation and TAVR (Delamain 2026).
- **No survival rate, life expectancy or mortality rate can be stated.** There is no cohort, no registry and no actuarial data. **Any number would be fabricated.**
- The only sourced prognostic statement is comparative: prognosis "in adolescence is relatively good in comparison to that of classical Hutchinson-Gilford progeria syndrome" (PMID 30905398, verbatim), and the MedGen/OMIM definition likewise describes MARUPS as "less severe [than HGPS] with a relatively good prognosis."
- **Benchmark for context (not MARUPS data):** untreated HGPS mean survival 14.6 years; lonafarnib‑treated vs untreated hazard ratio 0.13 (95% CI 0.04–0.37; P < 0.001), 5/43 vs 21/43 deaths, mean survival increase 1.6 years (Gordon LB et al., *Circulation* 2014;130(1):27–34, PMID 24795390, retrieved verbatim). A later observational cohort reported 1/27 treated vs 9/27 untreated deaths, HR 0.12 (95% CI 0.01–0.93) in the primary cohort and HR 0.23 (0.06–0.90) combined, with the authors noting design limitations (Gordon LB et al., *JAMA* 2018;319(16):1687–1695, PMID 29710166).

### Morbidity and function

- **Principal morbidities:** growth failure and short stature; dental disability requiring complex management; bone fragility with fracture and reduced BMD; intention tremor affecting fine motor function; recurrent severe abdominal pain requiring opioids (case 4); repeated exostosis surgery from age 10 (case 4); progressive cardiovascular disease culminating in pacing and valve replacement (case 5); type 2 diabetes with nephropathy (case 5); muscle weakness.
- **Cognition is preserved** per OMIM (psychomotor development normal) and per Lu et al. (normal intelligence and speech, despite delayed motor milestones) — a major prognostic difference from several other progeroid and nuclear‑envelope disorders, and from the **recessive** *LEMD2* muscular dystrophy entity (mild cognitive impairment, Pauper 2026). Orphanet nonetheless lists developmental delay as a possible additional feature (§3.2) — the discrepancy is unresolved.
- **Disability outcomes:** no ICF‑coded or standardized disability data exist. All reported patients were ambulatory. (Loss of ambulation at 11–14 y belongs to the *recessive* entity, not MARUPS.)
- **Quality of life:** **no EQ‑5D, SF‑36, PROMIS or disease‑specific instrument has been applied.** Stating otherwise would be unsupported.

### Disease course and complications

Sequential complications documented across cases: fracture; steatohepatitis with pain crises; multilocal exostoses requiring surgery; Chiari I malformation with platybasia/basilar invagination; arterial hypertension; conduction block with syncope; premature calcific aortic stenosis and mild mitral stenosis; type 2 diabetes; severe hypertriglyceridemia; nephropathy. **Recovery potential:** none for the underlying disorder; individual complications are correctable (pacing, valve replacement, metformin, antihypertensives, exostosis resection).

### Prediction

- **Prognostic factors:** none validated. Age is the only evident determinant of cardiovascular and metabolic burden across the reported series — which is a cross‑sectional inference, not a validated prognostic factor.
- **Prognostic biomarkers:** none. Candidate, unvalidated markers suggested by the retrieved literature: triglycerides, insulin/HbA1c, ALT/AST, serum biotinidase (Matter 2024), echocardiographic valve gradients and ECG conduction intervals. **No retrieved study has evaluated any of these as predictors.**

---

## 12. Treatment

**Headline: there is no disease‑modifying therapy for MARUPS, and no clinical trial has ever enrolled a *LEMD2* patient.** A ClinicalTrials.gov API query for "LEMD2" returned `{"studies":[]}` — **zero registered trials mention the gene** (clinicaltrials.gov/api/v2/studies?query.term=LEMD2, retrieved). Management is entirely **symptomatic, organ‑directed and supportive.** **NCIT identifiers were not retrieved in this session; intervention terms below are named in words and the CURIEs must be looked up before entry.**

### Pharmacotherapy actually administered to reported patients

| Agent | Indication in MARUPS | Reported outcome | Source |
|---|---|---|---|
| **Metformin** | peripheral insulin resistance | **dose‑dependent**: "administration of 2000 mg/day or above contributed to insulin depression close to reference range" | Matter 2024, PMID 38757373 |
| **Metoprolol**, then **losartan** | arterial hypertension, tachycardia in early adulthood | not quantified | Matter 2024 |
| **Opioids and cannabis** | hepatic‑capsular pain crises; pain management was "intensified" | not quantified | Matter 2024 |
| **Growth hormone** | appears only as an abbreviation in the therapy panel of Matter's Figure 1; **whether it was given, at what dose, and with what effect is not stated in the retrievable text** | unknown | Matter 2024 |

**Not reported in MARUPS:** bisphosphonates, statins, lonafarnib, or any investigational agent. **Bisphosphonates are a conspicuous gap** given HPO‑annotated reduced BMD and a femur fracture — no retrieved source documents their use or outcome in MARUPS.

### Pharmacogenomics

**None.** No PharmGKB/CPIC‑relevant interaction has been described for *LEMD2*. Nothing suggests altered drug metabolism.

### Advanced therapeutics

- **Gene therapy: preclinical proof of principle exists for a different *LEMD2* allele and is the most important translational signal in this literature.** Caravia et al. 2022 report that "cardiomyocyte-specific Lemd2 gene therapy via adeno-associated virus rescued cardiac function in KI/KI mice" (verbatim, PMID 36377660) — in **p.L13R knock‑in mice**, i.e., the CTRCT46/cardiomyopathy allele, with a **gene‑replacement** (LoF‑rescue) strategy. Whether gene replacement would help a heterozygous missense MARUPS genotype depends on whether S479F acts by loss of function or dominant‑negatively — **the unresolved question flagged in §4.** Ross et al. 2023 add a relevant caution and a relevant hope: fetal hearts need Lem2 acutely, whereas adults tolerated ~45% Lem2 for 18 months, suggesting the therapeutic window for cardiac rescue may be developmental.
- **Cell therapy:** none for MARUPS. (Umbilical‑cord‑blood transfusion with oral sirolimus has been trialled in HGPS, NCT03871972 — not applicable here.)
- **RNA‑based therapy:** none. If S479F were shown to be dominant‑negative, allele‑selective knockdown would be the rational modality — **this is my suggestion, not a published proposal.**
- **Targeted therapy:** none. Mechanistically rational but entirely untested targets from the retrieved mechanism literature: **MEK/ERK or AKT inhibition** (sustained phospho‑ERK/phospho‑AKT in LEMD2‑knockdown hepatocytes, Matter 2024; MAPK/AKT activation in *Lemd2* KO mice, Tapia 2015), and **cGAS/STING inhibition or senolytics** (Chen 2023's L13R mechanism). No such agent has been tested in any *LEMD2* model of MARUPS.
- **Immunotherapy:** not applicable.

### Lonafarnib (Zokinvy) — explicitly outside the label

This matters because MARUPS is a progeroid syndrome and the question will be asked. The **DailyMed label (Sentynl Therapeutics; Revised 11/2026)** indication, verbatim fragments retrieved:
- "To reduce the risk of mortality in Hutchinson-Gilford Progeria Syndrome (HGPS)"
- "For the treatment of processing-deficient Progeroid Laminopathies with either:" — "Heterozygous **LMNA** mutation with progerin-like protein accumulation" or "Homozygous or compound heterozygous **ZMPSTE24** mutations"
- Population: "patients 12 months of age and older with a body surface area of 0.39 m2 and above"
- **Limitations of Use: "ZOKINVY is not indicated for other Progeroid Syndromes or processing-proficient Progeroid Laminopathies. Based upon its mechanism of action, ZOKINVY would not be expected to be effective in these populations."**

**LEMD2 is not named anywhere in the label.** On the literal wording and on the label's own mechanistic rationale (lonafarnib inhibits farnesyltransferase and acts on farnesylated progerin), **MARUPS falls outside the indication** — LEM2 is not part of the lamin‑A processing pathway. FDA approval record: NDA **213969**, ZOKINVY 50 mg and 75 mg capsules, original approval **20 Nov 2020**, Priority/Orphan/Type‑1 NME (Drugs@FDA, ApplNo 213969). One ambiguity worth recording: the Eiger **expanded‑access** protocol **NCT03895528** uses the broader eligibility "HGPS or progeroid laminopathy" with genetic confirmation "preferred but not required" and names no gene — but the *LEMD2* literature consistently calls this a **"nuclear envelopathy"** rather than a laminopathy, so eligibility would be a classification judgement the label does not settle. **I found no report of lonafarnib being given to a *LEMD2* patient.**

### Surgical and interventional (all documented in MARUPS patients)

- **Permanent pacemaker implantation** for high‑grade AV block, then **transcatheter aortic valve replacement (TAVR)** six months later for severe calcific aortic stenosis (Delamain 2026) — the first reported structural cardiac interventions in this disease.
- **Repeated surgical removal of multilocal exostoses since age 10** (Matter 2024).
- **Dental/oral surgery** is implied by the phenotype (multiple unerupted supernumerary teeth in hypoplastic jaws) but no retrieved source describes the procedures or outcomes. Spinal fusion for scoliosis belongs to the recessive entity (Pauper 2026), not MARUPS.

### Supportive and rehabilitative

- **Nutrition/feeding support** for poor appetite and failure to thrive (implied by the phenotype; no protocol published).
- **Pain management** — escalated, opioid‑ and cannabis‑based, for hepatic pain crises (Matter 2024).
- **Physical/occupational therapy** for muscle weakness and intention tremor, and **speech/orthodontic** input for the dentofacial phenotype: clinically obvious but **not documented in any retrieved report.** I flag this as an inference rather than a sourced recommendation.

### Treatment strategy

- **No treatment algorithm, clinical pathway or guideline exists.** Searches for management of nuclear envelopathies returned no LEMD2‑specific or even nuclear‑envelopathy‑general guidance (Europe PMC: `"nuclear envelopathy" AND (treatment OR therapy OR management)`, 28 hits, none with management content for LEMD2). For the related Emery‑Dreifuss group, management is reported as "mainly supportive, with cardiac monitoring" (Heller SA, *Muscle Nerve* 2020, PMID 31840275 — retrieved via a subagent's model summary of a truncated response; **treat this attribution as unverified**).
- **The one explicit recommendation in the literature** is Delamain et al. 2026's: **"These findings support routine cardiac and metabolic surveillance in LEMD2-associated progeroid syndromes"** (verbatim). Matter et al. add that hepatic involvement is "a relevant clinical sign" and should be watched for, reasoning by analogy with *LMNA*‑related disease.
- **Combination therapy / personalized medicine:** none established. Genotype is invariant across patients, so genotype‑guided stratification is currently vacuous for MARUPS.

### HGPS comparator trials (context only — none enrolled LEMD2 patients)

Retrieved from clinicaltrials.gov: **NCT02579044** (Phase 1/2 everolimus + lonafarnib, Boston Children's, enrolling by invitation, est. 80, primary completion 2027‑03); **NCT03895528** (lonafarnib expanded access, Eiger); **NCT00425607** (Phase 2 lonafarnib, completed 2009, n = 29; weight‑gain success 0.36, 95% CI 0.18–0.58 in 25 classic‑HGPS patients); **NCT00731016** (Phase 2 pravastatin 10 mg + zoledronic acid, AP‑HM Marseille, completed 2013, n = 15). Additional records retrieved via a subagent's model summary and therefore **less reliable**: NCT00879034 / NCT00916747 (lonafarnib + zoledronic acid + pravastatin), NCT04512963 and NCT06775041 (progerinin), NCT03871972 (cord blood/sirolimus), NCT00094393 (NHGRI natural history). Also retrieved verbatim: Kreienkamp RJ et al., *J Bone Miner Res* 2026, PMID 41342417 — lonafarnib "did not normalize the muscle-bone phenotype after 24 mo," with partial radial‑shape normalization in 25%.

---

## 13. Prevention

### Prevention levels

- **Primary prevention: not possible.** The disease arises from a *de novo* germline variant; there is no modifiable exposure, no vaccine‑preventable component and no risk‑factor modification that could prevent occurrence.
- **Secondary prevention (early detection in a known‑affected individual): this is where the actionable content lies.** The single sourced recommendation is Delamain et al. 2026: **"routine cardiac and metabolic surveillance in LEMD2-associated progeroid syndromes"** (verbatim). Matter et al. 2024 add hepatic vigilance. Drawing only on what reported patients actually developed, a defensible surveillance framework is:
 – **Cardiac:** periodic **ECG** (RBBB reported in childhood; high‑grade AV block at 30) and **echocardiography** (septal hypertrophy, progressive aortic valve fibrosis → calcific stenosis, mitral stenosis, pulmonic regurgitation); consider **cardiac MRI** for tissue characterization and **cardiac CT** for valve calcification when indicated. **Syncope in a MARUPS patient should be treated as possible high‑grade conduction block.**
 – **Metabolic:** fasting glucose/HbA1c, insulin, **triglycerides and full lipid panel**, from at least adolescence (insulin resistance in childhood → overt T2DM with nephropathy by 30).
 – **Hepatic:** ALT/AST and liver ultrasound; consider biopsy if steatohepatitis is suspected (case 4 required biopsy at 14).
 – **Renal:** creatinine/eGFR and urine protein (nephropathy at 30; renal findings also announced in the unretrievable Keçeci 2026 report).
 – **Skeletal:** **DXA** and fracture vigilance (reduced BMD, femur fracture); skeletal survey for exostoses if symptomatic.
 – **Dental:** early and ongoing specialist dental/orthodontic assessment with imaging for unerupted supernumerary teeth.
 – **Neurologic:** brain MRI to characterize white‑matter change, **and specifically to look for Chiari I malformation/basilar invagination**, which was found in case 4 and has surgical implications.
 **Attribution note: only the cardiac/metabolic and hepatic elements are explicitly recommended in the literature. The rest of this framework is my synthesis from the manifestations reported across five patients — it is not a published guideline and should be labelled as expert‑inferred in the KB.**
- **Tertiary prevention:** pacing for conduction disease, valve replacement for severe stenosis, antihypertensives, metformin for insulin resistance, pain control, exostosis resection, and (by inference) fracture‑prevention measures.

### Immunization

No disease‑specific vaccine strategy. Routine childhood immunization applies; **no immunodeficiency has been reported**, so no live‑vaccine restriction is indicated by anything retrieved.

### Screening and early detection

- **Population screening: none, and none is justifiable** — the disease is ultra‑rare with no biochemical marker and no preventive intervention.
- **Newborn screening: not applicable.**
- **Genetic screening:** prenatal diagnosis or PGT is technically feasible once a familial variant is known, but with an apparently always‑*de novo* variant and unaffected parents the practical indication is limited to reassurance in a subsequent pregnancy. **No retrieved source reports prenatal testing for MARUPS.**
- **Risk stratification:** no risk model, calculator or stratification scheme exists.

### Behavioural interventions

No evidence‑based lifestyle intervention has been studied. Diet, exercise and weight management are standard adjuncts for the insulin resistance, hypertriglyceridemia and hepatic steatosis these patients develop — **this is general metabolic practice, not MARUPS‑specific evidence, and should be labelled as such.**

### Genetic counselling

Sourced parameters: autosomal dominant mechanism (HP:0000006); all reported cases *de novo*; parental testing negative in the cases where it is described (Lu 2024 tested both parents and two siblings; Matter 2024 documents healthy non‑consanguineous parents and a healthy brother). Counselling points that follow:
- **Sibling recurrence risk is low** but not zero, because **parental germline/gonadal mosaicism has not been excluded in any reported family** — no mosaicism study was performed in any case I retrieved. Do not quote a numeric recurrence risk; state the mosaicism caveat.
- **An affected individual's offspring risk would be 50%**, though **no affected individual has been reported to reproduce**, and fertility/gonadal function is undocumented in every case (Matter et al. do not report pubertal or gonadal status).
- Counselling should cover the **prognostic contrast with HGPS**, which families will have encountered: MARUPS is the milder entity with normal cognition and survival to at least 30 years.
- NSGC/ACMG resources specific to this disorder: **none exist.**

### Public health and environmental interventions; prophylaxis

**Not applicable.** No public‑health or environmental intervention bears on a *de novo* monogenic disorder, and no prophylactic medication has been studied.

---

## 14. Other Species / Natural Disease

### Taxonomy and orthologs (retrieved from the Alliance of Genome Resources, `alliancegenome.org/api/gene/HGNC:21244/orthologs`)

| Species | Gene | Identifier | Confidence |
|---|---|---|---|
| *Mus musculus* (house mouse) | **Lemd2** | **MGI:2385045**; NCBI Gene **224640**; Ensembl ENSMUSG00000044857; Chr 17:27,408,574–27,423,443 (GRCm39, − strand); 13.82 cM | high |
| *Rattus norvegicus* | **Lemd2** | **RGD:1305341** | moderate |
| *Caenorhabditis elegans* | **lem-2** | **WB:WBGene00002275** | high |
| *Saccharomyces cerevisiae* | **HEH2** | **SGD:S000002866** | high |
| *Saccharomyces cerevisiae* | **SRC1** | **SGD:S000004497** | high |

**No zebrafish (ZFIN) or *Drosophila* (FlyBase) ortholog was returned** by the Alliance API; ZFIN and Xenbase were "not called" as prediction sources. **NCBI Taxon IDs were not retrieved in this session and are not supplied.** Note that *Schizosaccharomyces pombe* **lem2** — not returned by the Alliance (which does not include *S. pombe*) — is in practice the most mechanistically informative non‑mammalian system (Gu et al. 2017, PMID 28242692).

### Natural disease in other species

- **No naturally occurring *LEMD2*‑associated disease in any animal species was found.** An OMIA search by gene (`omia.org/results/?search_type=advanced&gene=LEMD2`) returned no LEMD2 row in the portions retrievable (the gene‑level view lists 1,962 gene records; the verbatim text covered A through ~*gja5b* without LEMD2, and the remainder could not be verified). **This is an incomplete check**, but combined with the absence of any veterinary publication in the Europe PMC searches, there is no evidence of a spontaneous animal model.
- **Breed:** no VBO‑identified breed predisposition. Not applicable.
- **Veterinary relevance:** none established.

### Comparative biology

- **Evolutionary conservation is deep and functionally meaningful.** The LEM2–ESCRT axis operates in fission yeast and human cells alike: "Lem2p/LEM2 is a conserved nuclear site-specific adaptor that recruits Cmp7p/CHMP7" and downstream ESCRT factors (Gu et al. 2017, PMID 28242692, verbatim fragment) — loss‑of‑function alleles of yeast *lem2* or *cmp7* **suppress** the severe nuclear defects of *vps4Δ*, genetically ordering the pathway. In *C. elegans*, LEM‑2 and emerin tether chromatin to the nuclear membrane, and ER lipid flux affects nuclear envelope assembly (Barger et al., bioRxiv PPR1222234 — **preprint; lead only**). Fission‑yeast work links Lem2 and Bqt4 to lipid metabolism for nuclear envelope maintenance (Ishiguro KI, *J Biochem* 2025, PMID 39446564; Wang K et al., *Biochem Biophys Res Commun* 2025, PMID 39892963 — **both retrieved only via a subagent's model summary of a truncated response; treat as leads**).
- **Comparative pathology:** the *human* disease spectrum (progeroid/skeletal/dental vs cataract‑cardiomyopathy vs muscular dystrophy) is broader than what any single animal model shows; mouse models of *Lemd2* loss are dominated by **embryonic lethality and cardiac disease** (§15), which maps onto the human CTRCT46/cardiomyopathy allele far better than onto MARUPS.
- **Zoonotic potential / cross‑species transmission:** not applicable — this is a germline monogenic disorder.

---

## 15. Model Organisms

### Mouse (*Lemd2*, MGI:2385045) — all allele and phenotype data retrieved from informatics.jax.org and the IMPC Solr API

MGI records **13 alleles** of *Lemd2*: 7 endonuclease‑mediated, 2 gene‑trapped, 3 targeted, 1 radiation‑induced, plus 1 genomic mutation involving the gene. Four alleles carry phenotype annotations (54 phenotype records total). **No allele named "tawa" was found in anything I retrieved**, and I could not obtain the individual allele list to confirm the names of the remaining nine.

| Allele | Type / background | Genotype | Phenotypes (MP terms as retrieved) | Reference |
|---|---|---|---|---|
| **Lemd2^em1(IMPC)Bay** (MGI:6257680) | CRISPR, C57BL/6N, IMPC/BCM (colony LEMDB, BaSH) | homozygous | **MP:0013293** embryonic lethality prior to tooth bud stage; **MP:0011100** preweaning lethality, complete penetrance (males); **MP:0011110** preweaning lethality, incomplete penetrance (females) | J:211773; IMPC |
| same | | heterozygous | **MP:0011959** abnormal eye posterior chamber depth ("Left posterior chamber depth," p = 3.11 × 10⁻⁵, effect size −27.96, −84.78%); **MP:0009142** decreased prepulse inhibition (males, p = 2.41 × 10⁻⁵, −158.9%) | IMPC |
| **Lemd2^Gt(DD0639)Wtsi** (MGI:3871218) | gene trap, B6.129P2 | homozygous | abnormal craniofacial development, anemia, **open neural tube**, **thin myocardium**, decreased embryo size, others; MGI gene description: homozygotes "die by E11.5 with reduced embryo size and underdeveloped cardiac and neural tissue" | J:221495 (= Tapia et al. 2015, PMID 25790465) |
| same | | heterozygous | **MP:0031328** delayed skeletal muscle regeneration (cardiotoxin‑induced) | J:221495 |
| **Lemd2^em1Eno** (MGI:7444804) | C3H × C57BL/6 × C57BL/6N | homozygous | **MP:0002795** dilated cardiomyopathy; **MP:0003141** cardiac fibrosis; **MP:0010519 atrioventricular block**; **MP:0005140** decreased cardiac muscle contractility; **MP:0000280** thin ventricular wall; **MP:0002083** premature death | J:331716 (= Caravia et al. 2022, PMID 36377660) |
| **Lemd2^em2Eno** (MGI:7444807) | with Tg(Myh6‑cre)2182Mds | homozygous | **MP:0002795** dilated cardiomyopathy; **MP:0011088** neonatal lethality, incomplete penetrance | J:331716 |

**MGI disease‑model mapping:** mouse model of **cardiomyopathy (DOID:0050700)** via homozygous Lemd2^em1Eno. Human association listed for **cataract 46, juvenile‑onset (DOID:0110243; OMIM:212500)** with **no mouse model assigned.** The Alliance's automated note states the human ortholog is implicated in cataract 46 and a progeroid syndrome and that the mouse gene is "used to study cardiomyopathy."

### Genetic model types available

- **Constitutive knockout** (CRISPR em1(IMPC)Bay; gene trap Gt(DD0639)Wtsi) — **homozygous embryonic lethal**, with death by E11.5 and global tissue hypoplasia: "homozygous Lemd2 knockout mice died by E11.5"; E10.5 embryos had normal morphogenetic hallmarks but most tissues were "substantially reduced in size," with "activation of multiple MAP kinases (ERK1/2, JNK, p38) and AKT" (Tapia et al. 2015, PMID 25790465, verbatim fragments). The same paper concludes "LEMD2 should be considered to be another candidate gene for human disease" — four years before MARUPS was described.
- **Humanized knock‑in of a human variant:** *Lemd2* **p.L13R** knock‑in mice exist in two independent lines — Caravia et al. 2022 (PMID 36377660: severe DCM, cardiac fibrosis, premature death; disorganised transcriptionally silent heterochromatin at the nuclear envelope) and Chen et al. 2023 (PMID 36656972: cardiomyopathy with predominantly **endocardial** fibrosis, LV dilatation, systolic dysfunction, ventricular arrhythmias and conduction disease; cardiomyocytes with increased nuclear membrane invaginations and decreased nuclear circularity).
- **Conditional / cardiac‑specific:** cardiac Lemd2 deletion causes death shortly after birth (Caravia 2022); embryonic‑cardiomyocyte cKO hearts are "morphologically and transcriptionally underdeveloped" with "high levels of DNA damage, nuclear rupture, and apoptosis," whereas **inducible adult** knockdown to ~45% caused "no overt dysfunction up to 18 months of age" (Ross et al. 2023, PMID 37067297).
- **Conditional with Myh6‑cre:** Lemd2^em2Eno (MGI:7444807).
- **No knock‑in of the human MARUPS variant p.Ser479Phe exists in any species.** This is the single largest gap in the model landscape for this disease.

### Cellular and in vitro models

- **Patient‑derived primary cells (human):** dermal **fibroblasts** (Marbach 2019 — the original demonstration of disturbed nuclear architecture and mutant mislocalization); **urothelial cells from urine** and **CD19⁺ B lymphocytes** (Matter 2024, quantified against healthy donors). The urine‑derived route is a practical, non‑invasive patient model.
- **Knockdown cell lines:** **siLEMD2 HepG2** (~50% protein knockdown at 72 h, assessed to 96 h), chosen explicitly to mimic "one functional and one diseased allele"; produced irregular nuclear shapes, invaginations and blebbing, plus sustained phospho‑AKT and phospho‑ERK1/2 (Matter 2024). **Lem2‑depleted HeLa** cells (Ulbert 2006, PMID 17097643: abnormally shaped nuclei, severely reduced survival; von Appen 2020, PMID 32494070 for the phase‑separation/CHMP7 work). **C2C12 myoblasts** with Lem2 knockdown, reproducing MAPK/AKT activation (Tapia 2015). **HeLa under electrical stimulation and increased stiffness** as a mechanical‑stress model for L13R (Chen 2023).
- **Yeast:** *S. pombe* **lem2/cmp7/vps4** genetics (Gu 2017) — the system that established the LEM2→CHMP7→ESCRT‑III hierarchy.
- **No iPSC line, organoid, or cardiomyocyte‑differentiated iPSC model of the MARUPS variant was retrieved.** (One registered study, NCT07803432, proposes creating stem cells from a progeria patient's blood — **HGPS, not LEMD2**, and retrieved via a model summary so treat as a lead.)

### Phenotype recapitulation and limitations

- **What the models recapitulate well:** the **cellular** phenotype — abnormal nuclear shape, envelope invagination, impaired envelope reformation/repair, DNA damage, senescence/apoptosis, and MAPK/AKT activation — is reproduced consistently across patient cells, knockdown lines, mouse and yeast. The **cardiac** phenotype (conduction block, cardiomyopathy, fibrosis) is reproduced in L13R knock‑in and cardiac‑cKO mice and aligns strikingly with the human cardiac features now reported in MARUPS (RBBB, AV block, septal/eccentric hypertrophy).
- **What they do not recapitulate — the limitations that matter most for MARUPS:**
 1. **No model carries the MARUPS allele.** Every mammalian model is either a null or the LEM‑domain L13R allele — a different domain, a different inheritance mode and a different human disease.
 2. **The homozygous null is embryonically lethal by E11.5**, so the null cannot model a viable heterozygous missense disorder; heterozygous nulls are nearly normal (only delayed muscle regeneration and the two IMPC het findings), which means **a simple haploinsufficiency mouse does not produce a progeroid phenotype.** That observation is itself an argument that S479F may do something beyond halving function — a reasoned inference, not a published conclusion.
 3. **No model shows the defining human features:** no reported progeroid facies, no supernumerary unerupted teeth, no wormian bones, no lipoatrophy, no intention tremor, no hepatic steatohepatitis.
 4. The IMPC heterozygous **eye** finding (posterior chamber depth) and **decreased prepulse inhibition** are intriguing but of unclear relevance; neither corresponds to a reported MARUPS feature.

### Research applications

Available models support study of: nuclear envelope reformation and ESCRT recruitment; nuclear rupture repair and the BAF interaction; mechanotransduction and mechanical protection of the nucleus; heterochromatin tethering and gene regulation; DNA damage/p53 and cGAS‑STING‑driven senescence and fibrosis; cardiac development and conduction; myoblast differentiation and muscle regeneration; hepatic lipid handling (HepG2 knockdown); and **AAV gene‑replacement proof of concept** (Caravia 2022). The priority experiment the field lacks is an **S479F knock‑in mouse or iPSC‑derived isogenic line** to settle loss‑of‑function versus dominant‑negative and to test whether gene replacement could ever apply.

### Model databases and resources

MGI (informatics.jax.org/marker/MGI:2385045 — 13 alleles), IMPC/mousephenotype.org (allele em1(IMPC)Bay, BCM, 7 genotype‑phenotype records), Alliance of Genome Resources (alliancegenome.org/gene/MGI:2385045; ortholog API), RGD:1305341, WormBase WBGene00002275, SGD S000002866 and S000004497. **ProteomeXchange PXD065567** holds the human muscle proteomics from the recessive *LEMD2* entity. Antibody resource: **HPA017340** (Human Protein Atlas). **IMSR, EMMA and MMRRC catalogues were not queried**, so I cannot state which alleles are distributable as live stock.

---

## Appendix A — Evidence inventory and source classes

| Source | Class | Identifier | What I retrieved |
|---|---|---|---|
| Marbach F, Rustad CF, Riess A, et al. *Am J Hem Genet* 2019;104(4):749–757 | **primary literature, defining report** | PMID 30905398, DOI 10.1016/j.ajhg.2019.02.021, PMCID PMC6451726 | **Verbatim abstract only** (via Semantic Scholar). Full text unobtainable — ~12 routes failed. |
| Lu Z, Zhang W, Mao X, Li D, Chen X, Liu L, Lin Y. *Clin Genet* 2024;105(2):209–213 | primary literature, case report | PMID 37867468, DOI 10.1111/cge.14441 | Europe PMC core record + abstract (paraphrased; one verbatim fragment). No PMC copy. |
| Matter A, Kaufman C, Zürcher N, Lenggenhager D, Grehten P, Bartholdi D, Horka L, Häberle J, Makris G. *Aging Cell* 2024;23(8):e14189 | primary literature, case report + in vitro | PMID 38757373, DOI 10.1111/acel.14189, PMCID PMC11320348 | **Full text (JATS XML) retrieved.** Supplementary Tables S1/S2 and Figures S1–S4 **not** retrieved. |
| Delamain TRB, Casarini G, Delamain JHH, Boya C, Correia EB, Salvador P, Siqueira D, Della Togna D, Feres F, Franchini KG. *JACC Case Rep* 2026;111167 | primary literature, case report | PMID 42969917, DOI 10.1016/j.jaccas.2026.111167 | Europe PMC core record + structured abstract (paraphrased; one verbatim fragment). Paywalled, no PMCID. |
| Keçeci HN, Kahraman AB, Çiftçi N, Tekin İM. *Clin Dysmorphol* 2026 (online 23 Sep 2026) | primary literature, case report | PMID 42808178, DOI 10.1097/MCD.0000000000000580 | **Title and Crossref metadata only — no abstract exists in Europe PMC, Semantic Scholar or Crossref; publisher returned HTTP 402.** Contents unknown. |
| Pauper M, Kölbel H, … Roos A. *Brain Pathol* 2026;36(4):e70082 | primary literature, allelic recessive entity | PMID 41776713, DOI 10.1111/bpa.70082, PMCID PMC13239970 | **Full text retrieved** (CC BY). |
| HPO annotations for OMIM:619322 | **structured database (curated)** | ontology.jax.org/api/network/annotation/OMIM:619322 | Complete 32‑term set with n/2 frequencies, all citing PMID:30905398 |
| MONDO / OLS4; Monarch | structured ontology | MONDO:0859147 | Label, synonyms, xrefs, parent MONDO:0015333, 32 phenotypes |
| Orphanet (via Orphadata + OLS4 ORDO) | structured database | ORPHA:659873 | Preferred term, synonyms, **verbatim clinical description**, ICD‑10 Q87.5 (NTBT), xrefs. **Prevalence record: HTTP 404 — does not exist.** |
| MedGen | structured database | C5543388 / UID 1784907 | OMIM‑derived definition (paraphrased), HPO term list, GTR test count |
| ClinVar (eutils) | structured database | VCV000917488.5; VCV000235192.4 | Classifications, review status, RCV detail, coordinates |
| dbSNP (refsnp API) | structured database | rs1767330976 | HGVS, coordinates, RCV detail; **empty frequency array** |
| HGNC, UniProt, QuickGO, HPA, GTEx, gnomAD | structured databases | HGNC:21244; Q8NC56; ENSG00000161904 | Gene/protein identifiers, domain boundaries, **35 verified GO annotations**, subcellular location, tissue expression, constraint metrics |
| MGI, IMPC, Alliance | structured databases | MGI:2385045 | Allele list, MP terms, disease models, orthologs |
| Tapia 2015 (PMID 25790465); Gu 2017 (PMID 28242692); von Appen 2020 (PMID 32494070); Feurle 2021 (PMID 33319920); Caravia 2022 (PMID 36377660); Chen 2023 (PMID 36656972); Ross 2023 (PMID 37067297); Ulbert 2006 (PMID 17097643); Borah 2022 (PMID 36172278) | primary literature + one review, **mechanism (abstract‑level only)** | as listed | Verbatim abstracts via Europe PMC; **full texts not read** |
| Worm C et al. *Aging* 2024;16(3):2026–2046 | primary literature (phenome analysis) | PMID 38345566, PMCID PMC10911340 | Partial full text; **confirmed MARUPS/LEMD2 in Table 1 of 32 progeroid syndromes** |
| DailyMed / Drugs@FDA | **regulatory label** | NDA 213969 (Zokinvy) | Verbatim indication and Limitations of Use |
| ClinicalTrials.gov API v2 | registry | — | **Zero LEMD2 trials**; HGPS comparator records |
| Gordon LB et al. 2014 (PMID 24795390), 2018 (PMID 29710166), 2012 (PMID 23012407) | primary literature, **HGPS comparator only** | as listed | Verbatim abstracts |
| Lessel D & Kubisch C. *Dtsch Arztebl Int* 2019 | review (differential diagnosis) | PMID 31452499, PMCID PMC6726857 | **Full text NOT retrieved (HTTP 500) — its classification scheme and feature table are a stated gap** |
| OMIM entry 619322, clinical synopsis, and gene entry 616312 | structured database | — | **NOT retrieved (HTTP 403 on all three).** The system‑by‑system OMIM Clinical Synopsis requested in §1 could not be obtained; the HPO annotation table above is its closest available substitute. |

## Appendix B — Explicit gaps a curator should close

1. **Marbach et al. 2019 full text** — the per‑individual clinical narratives, Table 1, growth SD scores, DXA values, brain MRI detail, the functional‑experiment methods and quantification, the discussion of Ser479's domain context, and any management advice. Requires institutional access (corresponding author C. Netzer, Cologne).
2. **OMIM 619322 Clinical Synopsis** by organ system, and OMIM 616312's gene/function/animal‑model/allelic‑variant text.
3. **Keçeci et al. 2026** — the entire content, including what the new skeletal, cutaneous and renal findings are, and the patient's demographics. This is the most recent phenotype expansion and is currently a blank.
4. **Matter et al. 2024 Supplementary Table S1** — the patient‑by‑patient comparison across all reported cases — and **Table S2** (laboratory values), plus whether growth hormone was administered.
5. **Delamain et al. 2026 full text** — in particular whether their 30‑year‑old man is a newly reported proband or a previously reported patient in adulthood. This determines the true case count.
6. **Lessel & Kubisch 2019** review table for a sourced differential‑diagnosis framework.
7. **UBERON, CL, NCIT, SNOMED CT, LOINC and NCBI Taxon identifiers** — deliberately not supplied, because I did not retrieve them in this session.
8. **Whether p.Ser479Phe is loss‑of‑function or dominant‑negative** — unresolved in the literature, and determinative for whether AAV gene replacement (proven for L13R in mice) could ever apply.
9. **The ClinVar "conflicting classifications" status** of VCV000917488 — RCV004720774's submitter and rationale were not retrieved.
10. **The Hutterite origin of p.L13R** — asserted in secondary sources; PMID 26788539 was not read directly.

---

**Sources:**

[PubMed 30905398 — Marbach et al. 2019, AJHG](https://pubmed.ncbi.nlm.nih.gov/30905398/) · [Semantic Scholar record, PMID 30905398 (verbatim abstract)](https://api.semanticscholar.org/graph/v1/paper/PMID:30905398) · [Marbach 2019 PMC record](https://pmc.ncbi.nlm.nih.gov/articles/PMC6451726) · [MDC Berlin repository record](https://edoc.mdc-berlin.de/id/eprint/20564/) · [PubMed 37867468 — Lu et al. 2024, Clin Genet](https://pubmed.ncbi.nlm.nih.gov/37867468/) · [Wiley — Lu et al. 2024](https://onlinelibrary.wiley.com/doi/10.1111/cge.14441) · [PMC11320348 — Matter et al. 2024, Aging Cell](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11320348/) · [Wiley — Matter et al. 2024](https://onlinelibrary.wiley.com/doi/10.1111/acel.14189) · [BORIS PDF — Matter et al. 2024](https://boris.unibe.ch/196894/1/Aging_Cell_-_2024_-_Matter_-_LEMD2_associated_progeroid_syndrome_Expanding_the_phenotype_of_the_nuclear_envelopathy_caused.pdf) · [PubMed 42969917 — Delamain et al. 2026, JACC Case Rep](https://pubmed.ncbi.nlm.nih.gov/42969917/) · [Clinical Dysmorphology latest articles (Keçeci et al. 2026)](https://www.ovid.com/jnls/clindysmorphol/toc/latest) · [MedGen C5543388 / UID 1784907](https://www.ncbi.nlm.nih.gov/medgen/1784907) · [OMIM 619322 entry](https://omim.org/entry/619322) · [OMIM 619322 clinical synopsis](https://omim.org/clinicalSynopsis/619322) · [OMIM 616312 — LEMD2](https://omim.org/entry/616312) · [MalaCards — Marbach-Rustad progeroid syndrome](https://www.malacards.org/card/marbach_rustad_progeroid_syndrome) · [GeneCards — LEMD2](https://www.genecards.org/cgi-bin/carddisp.pl?gene=LEMD2) · [ResearchGate record — Marbach et al. 2019](https://www.researchgate.net/publication/331967938_The_Discovery_of_a_LEMD2-Associated_Nuclear_Envelopathy_with_Early_Progeroid_Appearance_Suggests_Advanced_Applications_for_AI-Driven_Facial_Phenotyping) · [HPO/JAX annotations for OMIM:619322](https://ontology.jax.org/api/network/annotation/OMIM:619322) · [EBI OLS4 — MONDO:0859147](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?short_form=MONDO_0859147) · [EBI OLS4 ORDO search — ORPHA:659873](https://www.ebi.ac.uk/ols4/api/search?q=Marbach-Rustad&ontology=ordo) · [Orphadata cross-referencing — ORPHA:659873](https://api.orphadata.com/rd-cross-referencing/orphacodes/659873?lang=en) · [Monarch Initiative — MONDO:0859147](https://api.monarchinitiative.org/v3/api/entity/MONDO:0859147) · [HGNC — LEMD2](https://rest.genenames.org/fetch/symbol/LEMD2) · [UniProt Q8NC56](https://rest.uniprot.org/uniprotkb/Q8NC56.txt) · [QuickGO annotations for Q8NC56](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=UniProtKB:Q8NC56&limit=200) · [ClinVar VCV000917488 (eutils)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&retmode=json&id=917488) · [ClinVar VCV000235192 (eutils)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&retmode=json&id=235192) · [dbSNP rs1767330976](https://api.ncbi.nlm.nih.gov/variation/v0/refsnp/1767330976) · [gnomAD — LEMD2 (ENSG00000161904)](https://gnomad.broadinstitute.org/gene/ENSG00000161904) · [Human Protein Atlas — LEMD2](https://www.proteinatlas.org/ENSG00000161904-LEMD2) · [GTEx — LEMD2 median expression](https://gtexportal.org/api/v2/expression/medianGeneExpression?gencodeId=ENSG00000161904.12&format=json) · [MGI — Lemd2 (MGI:2385045)](https://www.informatics.jax.org/marker/MGI:2385045) · [MGI Lemd2 phenotypes](https://www.informatics.jax.org/marker/phenotypes/MGI:2385045) · [IMPC genotype-phenotype — Lemd2](https://www.ebi.ac.uk/mi/impc/solr/genotype-phenotype/select?q=marker_symbol:Lemd2&rows=100&wt=json) · [Alliance of Genome Resources — LEMD2 orthologs](https://www.alliancegenome.org/api/gene/HGNC:21244/orthologs) · [OMIA gene search](https://www.omia.org/results/?search_type=advanced&gene=LEMD2) · [PMC13239970 — Pauper et al. 2026, Brain Pathol](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13239970/fullTextXML) · [PMC10911340 — Worm et al. 2024, Defining the progeria phenome](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10911340/fullTextXML) · [PMC6726857 — Lessel & Kubisch 2019 (full text unavailable)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6726857/) · [PMC7078146 — Lessel I et al. 2020, TOR1AIP1 nuclear envelopathies](https://pmc.ncbi.nlm.nih.gov/articles/PMC7078146) · [ClinicalTrials.gov API — LEMD2 query](https://clinicaltrials.gov/api/v2/studies?query.term=LEMD2&format=json) · [ClinicalTrials.gov API — progeria](https://clinicaltrials.gov/api/v2/studies?query.cond=progeria&format=json&pageSize=30) · [DailyMed — ZOKINVY label](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=97391d0c-943e-4c5a-8423-68e163aa7f50) · [Drugs@FDA — NDA 213969](https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&ApplNo=213969) · [Europe PMC search — LEMD2 AND progeroid](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=LEMD2%20AND%20progeroid&resultType=core&format=json&pageSize=25)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 61 |
| Resolved | 60 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 12 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 60 |
| On topic | 20 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:17097643` (5 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

3 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:37067297` *(abstract only)*: "no overt dysfunction up to 18 months of age"
  - closest text in source: "Conversely, reducing Lem2 levels to ∼45% in adult cardiomyocytes did not lead to overt cardiac dysfunction up to 18 months of age"
- `PMID:37867468` *(abstract only)*: "the third case … worldwide, which is also the first case in China"
  - closest text in source: "Here we describe the third case of Marbach-Rustad progeroid syndrome worldwide, which is also the first case in China"
- `PMID:31840275`: "mainly supportive, with cardiac monitoring"
  - closest text in source: "Management is primarily supportive, but it is important to monitor patients closely, especially for potential cardiac complications"
- `PMID:37067297` *(abstract only)*: "no overt dysfunction up to 18 months of age"
  - closest text in source: "Conversely, reducing Lem2 levels to ∼45% in adult cardiomyocytes did not lead to overt cardiac dysfunction up to 18 months of age"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 89 |
| Resolved | 69 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 20 |
| Terms whose name was checked | 35 |
| Terms named correctly | 33 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0859147` (11 mentions) - the report calls it "if available", "structured ontology"; MONDO calls it **Marbach-Rustad progeroid syndrome**
- `GO:0005783` (2 mentions) - the report calls it "ER, label unverified"; GO calls it **endoplasmic reticulum**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0859147` - called "if available", "structured ontology"
- `ORPHA:659873` - called "Orphanet", "structured database"
- `MGI:2385045` - called "13 alleles", "structured databases"
- `MGI:7444807` - called "Lemd2^em2Eno", "Conditional with Myh6‑cre:** Lemd2^em2Eno"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `EXT_ID`, `ORPHA`, `GARD`, `MIM`, `MGI`, `RGD`, `SGD`.
