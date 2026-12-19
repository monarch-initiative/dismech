---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-05T13:54:55.980183'
end_time: '2026-12-05T14:10:49.944212'
duration_seconds: 953.96
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Superficial CD34-Positive Pleomorphic Fibroblastic Tumor
  mondo_id: ''
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Superficial CD34-positive fibroblastic tumor; SCD34FT; SCPFT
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
  - claude-haiku-4-5-20251001
  - claude-opus-5[1m]
  web_search_requests: 11
  num_turns: 75
  total_cost_usd: 5.150481000000002
  session_id: 30062144-b0f1-48a6-8b9d-7864d57c14c9
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 74
  retrieval_calls: 73
  assistant_text_blocks: 6
citation_count: 36
reference_validation:
  total_references: 48
  verified: 48
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 1
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:38073992
  relevance_assessed: 48
  on_topic: 25
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 31
  verified: 24
  not_found: 0
  obsolete: 0
  unverifiable: 7
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 1
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: NCIT:C177324
    reported_labels:
    - manifests as a slow-growing, painless mass of the superficial soft tissues."*
      Zafar et al
    - abundant, eosinophilic, granular to glassy cytoplasm
    - Prognostic summary
    ontology_label: Superficial CD34-Positive Fibroblastic Tumor
  unresolvable_prefixes:
  - UMLS
  - MEDGENCUI
  service_unreachable: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Superficial CD34-Positive Pleomorphic Fibroblastic Tumor
- **MONDO ID:**  (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Superficial CD34-positive fibroblastic tumor; SCD34FT; SCPFT
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Superficial CD34-Positive Pleomorphic Fibroblastic Tumor** covering all of the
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

I'll research this disease now. Let me start by loading the search tools.

I'll research this disease now, starting with core identifiers and primary literature.

PubMed's web interface is blocking. Let me use the NCBI E-utilities API instead.

The fetcher is paraphrasing. Let me request exact transcription and gather more sources.

Let me verify key abstracts via the Europe PMC API for exact wording.

# Superficial CD34-Positive Pleomorphic Fibroblastic Tumor (SCD34FT)
## Comprehensive Disease Research Report

**Prepared:** 5 December 2026 · **Scope note / interpretation:** The target disease named in the template ("Superficial CD34-Positive Pleomorphic Fibroblastic Tumor"; synonyms SCD34FT / SCPFT) is the entity formally designated **"superficial CD34-positive fibroblastic tumour"** in the 5th edition WHO Classification of Soft Tissue and Bone Tumours. The variant name including "pleomorphic" is used in recent review literature (e.g. PMID 42704753, PMID 42419102) and is treated here as the same entity. **No MONDO ID was supplied and none exists** (verified below). The template records "causal gene: not recorded"; retrieval establishes that the recurrent driver is a **somatic rearrangement of *PRDM10*** (PR/SET domain 10; HGNC:13995; 11q24.3), fused most often to ***MED12*** (Xq13.1) or ***CITED2*** (6q24.1). This is a **somatic, sporadic neoplasm — there is no germline/heritable form**, and the gene-centric sections of the template (inheritance, carrier frequency, penetrance, prenatal screening) are therefore largely not applicable; this is stated explicitly rather than filled from inference.

---

## 1. Disease Information

### Overview

Superficial CD34-positive fibroblastic tumour (SCD34FT) is a rare mesenchymal neoplasm of the skin and subcutis, of **intermediate (borderline) malignancy**, defined morphologically by striking nuclear pleomorphism combined with a strikingly **low** mitotic rate, abundant eosinophilic granular-to-glassy cytoplasm, and diffuse strong CD34 expression.

It was first delineated as a distinct entity by Carter, Weiss, Linos, DiCaudo and Folpe in 2014 (**PMID 23887307**, Mod Pathol 2014;27(2):294–302, DOI 10.1038/modpathol.2013.139). Verbatim from that abstract:

> "We report our experience of two decades with a distinctive, previously undescribed low-grade fibroblastic tumor of the superficial soft tissues. Eighteen cases were identified within our consultation files, previously coded as 'low-grade sarcoma, not further classified' and 'malignant fibrous histiocytoma, low grade'. … The unique clinicopathological features of superficial CD34-positive fibroblastic tumor define them as a novel subset of low-grade fibroblastic neoplasms, best considered to be of borderline malignancy."

It was subsequently incorporated into the **5th edition WHO classification of soft tissue and bone tumours**, in the *fibroblastic/myofibroblastic, intermediate (rarely metastasising)* category — stated explicitly in Perret & Hostein, Surg Pathol Clin 2024 (**PMID 38278599**): *"Superficial CD34-positive fibroblastic tumor is a mesenchymal neoplasm of 'intermediate malignancy' recently included in the fifth edition of the World Health Organization classification of soft tissue and bone tumors"*; and in Das et al., Indian J Surg Oncol 2025 (**PMID 40114902**): *"It was incorporated for the first time in the fifth edition of the World Health Organization (WHO) classification in the rarely metastasizing category of soft tissue tumors with an intermediate biological potential."*

It has since **also** been incorporated into the 5th edition WHO classification of **skin** tumours. Choi JH, J Pathol Transl Med 2026 (**PMID 41820009**) lists among new entities: *"EWSR1::SMAD3-rearranged fibroblastic tumor, neurotrophic tyrosine receptor kinase (NTRK)-rearranged spindle cell neoplasm, superficial CD34-positive fibroblastic tumor, and CRTC1::TRIM11 cutaneous tumor."* See also Kalmykova et al., Virchows Arch 2024 (**PMID 39264472**).

### Key identifiers (retrieved)

| Resource | Identifier | Status |
|---|---|---|
| **MONDO** | **None** | Verified: OLS4 search of MONDO for "superficial CD34-positive fibroblastic tumor" returned `numFound: 0`; a broad MONDO search for "fibroblastic tumor" (28 terms) returned no SCD34FT term. Nearest ancestor concept: **MONDO:0006209** "fibroblastic neoplasm" ("A benign, intermediate, or malignant mesenchymal neoplasm characterized by the presence of neoplastic fibroblasts"). **Recommendation: this entity is a genuine gap in MONDO and warrants a new term request.** |
| **NCIt** | **NCIT:C177324** "Superficial CD34-Positive Fibroblastic Tumor" (synonym: SCD34FT) | Verified via OLS4 |
| **NCIt (related)** | **NCIT:C207621** "PRDM10-Rearranged Soft Tissue Tumor" — defined as *"A superficial CD34-positive fibroblastic tumor that is associated with PRDM10 gene rearrangement."* | Verified via OLS4 |
| **SNOMED CT** | **SNOMED:1292998000** (disorder); **SNOMED:1292997005** (morphologic abnormality) | Verified via OLS4 |
| **UMLS / MedGen** | **UMLS:C5447696** / MEDGENCUI:C5447696 | Verified via OLS4 |
| **ICD-O-3** | **8810/1** (intermediate/uncertain behaviour) | Retrieved from secondary source (PathologyOutlines, via search index); direct page fetch returned HTTP 429. **Treat as high-confidence but secondary-sourced.** |
| **ICD-11** | **2B53.Y** "Other specified fibroblastic and myofibroblastic tumour, primary site" | Same provenance caveat as above; direct ICD-11 browser query did not render results. |
| **OMIM** | **No disease MIM entry retrieved.** OMIM IDs exist for the involved *genes*: *PRDM10* **MIM 618319**, *MED12* **MIM 300188**, *CITED2* **MIM 602937**, *CADM3* **MIM 609743**, *CD34* **MIM 142230** (all verified via HGNC REST). |
| **Orphanet** | **No ORPHA code retrieved.** Targeted search returned no Orphanet entry; the Orphadata cross-referencing API returned HTTP 404. Report as "not found" rather than "does not exist". |
| **MeSH** | No dedicated MeSH descriptor retrieved in this session. |

The full NCIt definition (NCIT:C177324), verbatim:

> "A low-grade neoplasm of the skin and subcutaneous tissue that is characterized by the presence of CD34-positive spindle cells with abundant, eosinophilic, granular to glassy cytoplasm, low mitotic activity, marked nuclear pleomorphism, and frequent keratin immunoreactivity. Rearrangement of PRDM10 gene is often present. It manifests as a slow-growing, painless mass of the superficial soft tissues, with a predilection to the lower extremities. Rare cases present as deep-seated tumors. The prognosis is excellent."

### Synonyms and alternative names (all attested in retrieved literature)

- Superficial CD34-positive fibroblastic tumour / tumor (WHO preferred)
- **SCD34FT** (most common abbreviation in the pathology literature)
- **SCPFT**, **SPFT**, **SCD34PFBT** (variant abbreviations in case series: PMID 40114902, PMID 39351654, PMID 38073992)
- **Superficial CD34-positive pleomorphic fibroblastic tumour** (PMID 42704753, PMID 42419102)
- **PRDM10-rearranged soft tissue tumour (PRDM10-STT / PRT)** — originally described as a separate entity (PMID 30570551) but now regarded as the same entity or an overlapping subset (PMID 34121219, PMID 34969957, PMID 35713642)

### Evidence provenance

All information in this report derives from **aggregated disease-level resources** — peer-reviewed case series, systematic review, and ontology/gene databases. **No EHR-derived or individual-patient-level registry data were retrieved**; no SEER, GBD, or national-registry entry for this entity was found (expected, given its recency and ICD-O /1 behaviour code, which excludes it from most cancer registry capture).

---

## 2. Etiology

### Disease causal factors

The primary causal factor is a **somatic, acquired structural rearrangement of *PRDM10*** producing an in-frame fusion gene in a dermal/subcutaneous fibroblastic cell. This is a **clonal genetic (non-inherited, non-infectious, non-environmental) mechanism**.

Evidence that the fusion is the driver — Hofvander et al., J Pathol 2019 (**PMID 31313299**), verbatim:

> "The genomic analyses identified few and nonrecurrent mutations in addition to the structural variants giving rise to the gene fusions, strongly indicating that the PRDM10-fusions represent the critical driver mutations."

Fusion prevalence in SCD34FT varies with assay and cohort:

| Study | Method | PRDM10 rearrangement detected |
|---|---|---|
| Das et al. systematic review, J Clin Pathol 2026 (**PMID 41965262**) — 190 patients, 14 studies | pooled | **73%** of cases; **PRDM10::MED12 66%**, **PRDM10::CITED2 28%** |
| AJCP 2023, 10 cases (**PMID 36812381**) | FISH | **7/9 (77.8%)**; NGS: **MED12::PRDM10 in 4/7 (57%)** |
| Wakefield et al., Histopathology 2024 (**PMID 39044682**) — reclassified "atypical FH" | FISH | **6/10 (60%)** |
| Anderson et al., Am J Surg Pathol 2022 (**PMID 35713642**) — 59 cases | FISH (limited subset) | **3/8 (38%)** |
| Sugita et al., Med Mol Morphol 2023 (**PMID 36344703**) | FISH + IHC | 2/5 cases PRDM10-IHC nuclear positive; FISH split signals in 44% and 24% of tumour cells in those two |
| Li SY et al., Pediatr Hematol Oncol 2021 (**PMID 33792506**) — paediatric case | FISH | **Negative** for PRDM10 (and PDGFB) |

**Important branch:** roughly a quarter to a third of morphologically and immunophenotypically classic SCD34FT lack a demonstrable *PRDM10* rearrangement, yet are clinically indistinguishable. Perret et al., Histopathology 2021 (**PMID 34121219**) found SynCAM3/CADM3 *"diffusely expressed in 12 cases … independently of fusion status."* Bruce-Brand et al. (**PMID 36221951**) state verbatim: *"A subset of these tumors harbor PRDM10-rearrangements, but a defining molecular feature has not yet been described, highlighting the need for further molecular characterization of this potentially genetically heterogenous tumor."* An alternative convergent driver in fusion-negative cases is **inferred, not demonstrated**.

**Specificity caveat:** *PRDM10* rearrangement is **not unique to SCD34FT**. Hofvander et al. 2015 (**PMID 25516889**) first found it in undifferentiated pleomorphic sarcoma: *"Our results suggest that PRDM10 fusions are present in around 5% of UPS."* Aksin et al., Med Mol Morphol 2026 (**PMID 40560238**) found *"two cases diagnosed as superficial CD34-positive fibroblastic tumor and two cases diagnosed as undifferentiated pleomorphic sarcoma have PRDM10 gene rearrangement"*, concluding *"PRDM10 gene rearrangement is not limited to superficial CD34-positive fibroblastic tumors."*

### Risk factors

- **Genetic risk factors:** **None identified.** No germline susceptibility locus, GWAS signal, predisposition syndrome association, or familial clustering has been reported for SCD34FT in any retrieved source. Exome sequencing of SCD34FT/PRDM10-STT (PMID 34121219) *"showed no recurrent pathogenic mutations."*
- **Environmental risk factors:** **None identified.** No retrieved study implicates radiation, chemical exposure, occupational exposure, trauma, smoking, or any lifestyle factor. Demographic associations only (see §9): middle-aged adults, slight male predominance, lower-limb predilection — these are descriptive, not established risk factors.
- **Age / sex / family history:** age range 8–85 years reported (see §9); near-equal sex distribution with slight male excess; **no family history association reported.**

### Protective factors

**No genetic or environmental protective factors have been reported.** No gnomAD-based protective-allele analysis, dietary, or lifestyle protective association exists in the retrieved literature. This is expected for a sporadic somatic fusion-driven neoplasm.

### Gene–environment interactions

**No data.** No GxE study, CTD entry, or PheGenI signal relating to SCD34FT was retrieved. Given a single dominant somatic driver and no known exposure, GxE analysis has not been attempted in the literature.

---

## 3. Phenotypes

SCD34FT is a **localised soft-tissue neoplasm**; its "phenotype" is essentially a single clinical sign (a mass) plus histopathological and immunohistochemical laboratory findings. There is no systemic, neurological, metabolic, or behavioural phenotype.

### 3.1 Clinical signs / physical manifestations

| Phenotype | Description & evidence | Frequency | Onset | Severity | Progression | Suggested ontology |
|---|---|---|---|---|---|---|
| **Painless, slow-growing subcutaneous/cutaneous mass** | The near-universal presentation. NCIT:C177324: *"manifests as a slow-growing, painless mass of the superficial soft tissues."* Zafar et al. (**PMID 38073992**): *"frequently presents as a slow-growing painless subcutaneous mass."* | ~100% | Adult (median 42 y, PMID 35713642); range 8–85 y | Mild — functionally trivial in most cases | Slowly progressive over years then static | **HP:0001482** Subcutaneous nodule (verified); **HP:0008069** Neoplasm of the skin (verified) |
| **Very long symptom duration before presentation** | Documented repeatedly: 7-year thigh mass in a 27-year-old (PMID 39351654); 5-year thigh swelling and 10-year leg swelling (PMID 38073992); 3-year thigh swelling (PMID 36151940). Contrast with Ding et al. (**PMID 33969057**), where duration was only *"12 days to 3 months"* — so duration is **variable**. | Common | — | — | Indolent | — |
| **Well-circumscribed, mobile, firm lesion** | PMID 38073992 Case 4: *"freely mobile swelling"*; PMID 36221951 and PMID 33969057 describe circumscription grossly and on imaging. | Majority | — | — | Stable | — |
| **Local recurrence** | Pooled: **9/169 (5.3%)** (PMID 41965262). Anderson et al.: **2 local recurrences (6%)** of 32 followed patients (PMID 35713642). Perret et al.: 4/20 (2 SCD34FT, 2 PRDM10-STT) (PMID 34121219). Documented case report: PMID 36107756. | ~5–6% | Post-operative | Mild–moderate | Episodic | **HP:0030448** Soft tissue sarcoma (closest verified HPO soft-tissue neoplasm term; imperfect fit) |
| **Regional lymph node metastasis** | Pooled: **4/190 (2.1%)** (PMID 41965262). Carter et al. 2014: *"One patient had regional lymph node metastases, 7 years after incomplete excision of the primary tumor"* (PMID 23887307). Anderson et al.: one regional nodal metastasis (PMID 35713642). | ~2% | Delayed (up to 7 y) | Moderate | Very slow | — |
| **Distant / skeletal metastasis** | **Pooled rate zero** (PMID 41965262: *"zero distant metastases or deaths reported"*). **One exception since that review:** Wangsiricharoen & Yu, Virchows Arch 2025 (**PMID 41114795**) — a 48-year-old man with a right triceps SCD34FT and *"metastasis to the right ninth rib that slowly grew over 6 years"*, harbouring *"a CITED2::PRDM10 fusion"*; *"the patient remained disease-free at 1 year."* | <1% (single reported case) | Very delayed (6 y) | Moderate | Very slow | — |
| **Pain / tenderness** | Explicitly uncommon — the lesion is characteristically *painless*. | Rare | — | — | — | — |

### 3.2 Laboratory / histopathological abnormalities

These are the diagnostically defining features (see §10 for the full panel):

- **Marked / bizarre nuclear pleomorphism** with **intranuclear pseudoinclusions**, in the near-absence of mitoses — the signature paradox of the entity. Carter et al. (PMID 23887307): *"striking, often bizarre cellular pleomorphism and variably prominent nucleoli."* Ding et al. (PMID 33969057): *"scattered abnormal and pleomorphic nuclei"* with *"intranuclear pseudoinclusions"*, and *"mitosis was rarely observed (< 1/50 HFP)"*, *"necrosis was not found."*
- **Diffuse strong CD34 expression** — 100% of cases (PMID 23887307, PMID 41965262).
- **Low proliferation index** — Ki-67 1–2% (occasionally 5%) (PMID 33969057); <3% in all 10 AJCP cases (PMID 36812381).

### 3.3 Behavioural phenotype

**Not applicable.** No behavioural, cognitive, or psychiatric manifestations are associated with SCD34FT. No DSM/RDoC domain applies.

### 3.4 Quality-of-life impact

**No disease-specific QoL data exist.** No EQ-5D, SF-36, PROMIS, or disease-specific PRO instrument has been applied to SCD34FT in any retrieved publication — unsurprising given fewer than ~200 reported cases worldwide. Qualitatively, the expected impact is low: the lesion is painless, slow-growing, functionally silent in most sites, and curable by excision with excellent outcomes (PMID 41965262). The principal QoL burdens are inferred rather than measured: (i) **anxiety and overtreatment risk from misdiagnosis as sarcoma** — an explicitly stated concern (PMID 36221951: *"Awareness of this entity among surgeons and pathologists is important to prevent misclassification as an aggressive sarcoma and avoid over-treatment"*; PMID 40114902: *"an accurate histopathological diagnosis of SCPFT is undoubtedly a key to prevent its misdiagnosis as a malignant tumor with drastically different clinical implications"*); and (ii) cosmetic/functional cost of wide excision, particularly on the limbs.

---

## 4. Genetic / Molecular Information

### Causal gene

| Field | Value | Source |
|---|---|---|
| **Gene symbol** | ***PRDM10*** | HGNC REST |
| **HGNC ID** | **HGNC:13995** | HGNC REST |
| **Approved name** | "PR/SET domain 10" | HGNC REST |
| **Previous symbols** | "PR domain containing 10", "PR domain 10" | HGNC REST |
| **Aliases** | KIAA1231, PFM7, MGC131802; also **TRIS / Tristanin** (UniProt) | HGNC, UniProt |
| **Cytogenetic location** | **11q24.3** | HGNC REST |
| **Ensembl** | ENSG00000170325 | HGNC REST |
| **Entrez Gene** | 56980 | HGNC REST |
| **UniProt** | **Q9NQV6** | HGNC REST / UniProt |
| **OMIM (gene)** | **618319** | HGNC REST |
| **RefSeq** | NM_199437 | HGNC REST |
| **Protein length** | 1147 aa | UniProt Q9NQV6 |

### Fusion partner genes

| Gene | HGNC | Name | Location | Entrez | UniProt | OMIM |
|---|---|---|---|---|---|---|
| ***MED12*** | HGNC:11957 | mediator complex subunit 12 | **Xq13.1** | 9968 | Q93074 | 300188 |
| ***CITED2*** | HGNC:1987 | Cbp/p300 interacting transactivator with ED-rich tail 2 | **6q24.1** | 10370 | Q99967 | 602937 |

*(All verified via HGNC REST.)*

### Pathogenic variants

- **Variant class:** **Structural variant — balanced/unbalanced interchromosomal rearrangement generating an in-frame gene fusion.** No recurrent SNV, indel, frameshift, nonsense, or splice-site variant defines this entity.
- **Somatic vs germline:** **Somatic only.** No germline *PRDM10* alteration has been reported in SCD34FT.
- **Fusion architecture (verbatim-sourced):** The **MED12::PRDM10** fusion joins **MED12 exon 43** to **PRDM10 exon 13 or 14**; the MED12 breakpoint lies in the intron between exons 43 and 44, so *"MED12 only loses two of its 45 exons in the fusion event."* On the PRDM10 side, *"the PR domain is lost, but nine of the 10 zinc-finger domains are included in the fusion."* The breakpoints in MED12 and CITED2 lie *"close to the 3′ end of the genes, which might indicate that the functions of these proteins are still intact despite the fusion events."* (PMID 36812381 / Hofvander et al. PMID 25516889.)
- **Nomenclature direction note:** The literature uses both orientations. Hofvander et al. 2015 (PMID 25516889) specify *PRDM10* as the **3′ partner** with MED12 or CITED2 as 5′ — i.e. **MED12::PRDM10** and **CITED2::PRDM10**. The 2026 systematic review (PMID 41965262) reports the same fusions written as "PRDM10::MED12 (66%)" and "PRDM10::CITED2 (28%)". These describe the same events; **MED12::PRDM10 / CITED2::PRDM10 is the structurally accurate ordering.**
- **ACMG/AMP classification:** **Not applicable.** ACMG/AMP germline criteria do not apply to somatic fusions. Under the AMP/ASCO/CAP somatic framework these would be **Tier II (potential clinical significance — diagnostic)** biomarkers; no retrieved source assigns a formal tier, so this is a framework-based statement, not a cited classification.
- **Allele frequency in population databases:** **Not applicable** (somatic structural variant; absent from gnomAD/1000G/dbSNP by definition).
- **Functional consequence:** **Gain of function / neomorphic promoter-swap**, not loss of function — see §6.

### Other genomic features

- **Genomically quiet tumour.** Perret et al. (**PMID 34121219**) verbatim: *"aCGH profiles were 'flat' (PRDM10-STT, n = 4; SCD34FT, n = 2) and exome sequencing showed no recurrent pathogenic mutations (PRDM10-STT, n = 2; SCD34FT, n = 4)."* This contrasts sharply with the complex, highly aneuploid genomes of conventional undifferentiated pleomorphic sarcoma and is mechanistically important (see §6, step 7).
- **TP53:** Carter et al. (PMID 23887307): *"TP53 overexpression was absent."* Ding et al. (PMID 33969057): p53 negative by IHC. No *TP53* mutation reported.
- **Explicitly excluded rearrangements:** *TGFBR3* and *MGEA5* (= *OGA*) — *"Fluorescence in-situ hybridization studies for TGFBR3 and/or MGEA5 rearrangements were negative in all tested cases"* (PMID 23887307); confirmed in PMID 36812381. ***PDGFB*** (DFSP) and ***ALK*** negative (PMID 33969057, PMID 33792506).

### Modifier genes

**None identified.** No modifier locus has been reported. Whether the 5′ partner identity (*MED12* vs *CITED2*) modifies behaviour is unresolved; notably, the single reported case with skeletal metastasis carried a **CITED2::PRDM10** fusion (PMID 41114795), but with n=1 this is **anecdotal and must not be treated as a prognostic modifier.**

### Epigenetic information

Direct epigenomic profiling of SCD34FT tumours has **not** been published. The one relevant functional dataset is chromatin-accessibility profiling of a fusion-expressing cell model — Hofvander et al., J Pathol 2019 (**PMID 31313299**), verbatim:

> "This conclusion is in line with sequencing data from ATAC-seq, showing enrichment of PRDM10 binding sites, suggesting that the amino-terminal fusion partner contributes by making the DNA more accessible to PRDM10 binding."

**No DNA-methylation classifier, ENCODE/Roadmap, DiseaseMeth, or MethBase entry for SCD34FT was retrieved.** A methylation-class analysis is an obvious unmet research need, particularly for resolving fusion-negative cases.

### Chromosomal abnormalities

The fusions imply recurrent **t(X;11)(q13.1;q24.3)**-type (MED12::PRDM10) and **t(6;11)(q24.1;q24.3)**-type (CITED2::PRDM10) rearrangements. **Note:** these cytogenetic band designations are derived from the verified gene loci rather than quoted from a published karyotype — no retrieved paper states a karyotypic translocation nomenclature, and detection has been by FISH/RNA-seq rather than karyotyping. Otherwise the genome is near-diploid and "flat" (PMID 34121219). No DECIPHER/dbVar/ECARUCA entry applies.

---

## 5. Environmental Information

- **Environmental factors:** **None known.** No toxin, radiation, pollutant, or occupational exposure has been linked to SCD34FT in any retrieved source. No CTD or EPA association exists for this entity.
- **Lifestyle factors:** **None known.** No smoking, diet, alcohol, exercise, or BMI association has been reported. No CDC/WHO/NHANES data exist for this entity.
- **Infectious agents:** **Not applicable.** SCD34FT has no reported infectious aetiology or trigger. No viral integration, EBV/HHV8 association, or microbial agent has been implicated. (Contrast with other CD34-positive or spindle-cell lesions such as Kaposi sarcoma, where HHV-8 is causal — no analogous link exists here.)
- **Prior trauma/scar:** Not reported as a precipitant in any retrieved series.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

**Step 1.** A **somatic interchromosomal rearrangement** occurs in a dermal/subcutaneous fibroblastic (CD34-positive) precursor cell, joining the 3′ end of ***MED12*** (Xq13.1) or ***CITED2*** (6q24.1) in-frame to an internal breakpoint of ***PRDM10*** (11q24.3). → **leads to** an in-frame chimeric fusion gene. *(Demonstrated: RNA-seq, PMID 25516889; FISH + targeted NGS, PMID 36812381.)*

**Step 2.** The *PRDM10* breakpoint (exon 13/14) **deletes the N-terminal PR/SET domain** while **retaining 9 of 10 C2H2 zinc fingers**. → **results in** a chimeric protein that keeps PRDM10's sequence-specific DNA-binding module but loses its PR/SET region. *(Demonstrated at the breakpoint level, PMID 36812381; domain architecture from UniProt Q9NQV6 — "SET domain (residues 208–326; degenerated, lacks methyltransferase activity)" and "10 C2H2-type zinc fingers". Because wild-type PRDM10's SET domain is already catalytically degenerate, **its loss is unlikely to be the transforming event** — this interpretation is inferred, not demonstrated.)*

**Step 3.** The retained DNA-binding module is placed **under the control of the strong, broadly active *MED12* or *CITED2* 5′ regulatory region and N-terminus**. → **leads to** ectopic/elevated nuclear accumulation of PRDM10-containing protein. *(Supported: nuclear PRDM10 immunoreactivity in PRDM10-rearranged tumours — "all were CD34 and showed nuclear positivity for PRDM10", PMID 30570551; protein-level confirmation of both fusion types, PMID 31313299. The promoter-swap interpretation is the standard model but is **inferred**; the 3′-proximal partner breakpoints noted in PMID 36812381 suggest partner-protein function is largely preserved and may also contribute.)*

**Step 4.** The chimera binds **PRDM10 consensus motifs** genome-wide, and the N-terminal partner **increases chromatin accessibility at those sites**. → **results in** a reprogrammed, fusion-specific transcriptional output. *(Demonstrated in a fibroblast cell model: conditional CITED2–PRDM10 expression + RNA-seq + ATAC-seq, PMID 31313299 — "showing enrichment of PRDM10 binding sites, suggesting that the amino-terminal fusion partner contributes by making the DNA more accessible to PRDM10 binding." A consensus PRDM10 motif "highly enriched within PRDM10 binding sites" with "strong sequence conservation" was independently defined by ChIP-seq, PMID 32681107.)*

**Step 5.** This program produces a transcriptome **distinct from both high-grade UPS and other soft-tissue tumours**, with ***CADM3* (SynCAM3/Necl-1) as a consistently and highly upregulated direct target.** → **leads to** the diagnostic CADM3-positive immunophenotype. *(Demonstrated: "RNA-seq of tumors showed a distinct gene expression profile, separating PRT from high-grade UPS and other soft tissue tumors. CADM3 was among the genes that was consistently and highly expressed in both PRT and fibroblasts expressing CITED2-PRDM10, suggesting that it is a direct target of the PRDM10 transcription factor" — PMID 31313299. Confirmed at protein level in tumours: 41/43 CADM3-positive, PMID 34969957; 95% CADM3 expression in 59 cases, PMID 35713642.)*

**Step 6 (branch A — phenotype).** The transformed cell retains a **fibroblastic identity with strong CD34 expression** and acquires **aberrant low-level keratin and WT1 expression**, and accumulates abundant eosinophilic granular/glassy cytoplasm. → **results in** the characteristic histological lesion. *(Demonstrated descriptively across all series; the molecular basis of the keratin and WT1 aberrancy, and of the granular/glassy cytoplasm, is **unknown and not demonstrated**.)*

**Step 7 (branch B — behaviour).** Because the fusion is **essentially the sole driver** in a near-diploid, mutationally quiet genome, there is **no co-occurring loss of cell-cycle control** (TP53 wild-type/non-overexpressed). → **results in** very low proliferative output (mitoses <1/mm²; Ki-67 <3%) and absent necrosis → **leads to** the indolent, rarely metastasising clinical course, despite alarming nuclear morphology. *(Genomic evidence: PMID 34121219 "flat" aCGH, no recurrent pathogenic mutations; PMID 31313299 "few and nonrecurrent mutations"; PMID 23887307 TP53 overexpression absent. The causal link from genomic quiescence to indolence is **a strong inference, not an experimentally demonstrated chain.*)*

**Step 8 (branch C — the pleomorphism paradox).** Marked nuclear pleomorphism with pseudoinclusions arises **without** a corresponding proliferative drive. → The favoured explanation is **degenerative/"ancient"-type nuclear atypia in a slowly cycling, long-lived clone** rather than genomic instability. **This mechanism is inferred and has not been demonstrated**; no study has tested it. The practical consequence is explicitly stated in the literature — Das et al. (PMID 40114902): *"Histologically, these tumors appear to be malignant at the outset but atypical mitosis or necrosis are rarely seen."*

**Step 9 (branch D — fusion-negative cases).** ~27% of otherwise identical tumours lack detectable *PRDM10* rearrangement yet express CADM3 diffusely. → An **alternative upstream driver converging on the same PRDM10-target transcriptional program** is **inferred** (supported by fusion-independent CADM3 expression, PMID 34121219) but has not been identified. Alternatively, some may be cryptic/complex rearrangements below FISH or RNA-seq sensitivity — Aksin et al. (PMID 40560238) note IHC has *"lower sensitivity than fluorescence in situ hybridization for detection"*, implying assay sensitivity is a real contributor.

### 6.2 Component detail against the checklist

**Molecular pathways.** The mechanism is **transcription-factor-driven, not signalling-pathway-driven**. No Wnt, MAPK, mTOR, PI3K-AKT, Hedgehog, or Notch pathway involvement has been demonstrated in SCD34FT in any retrieved source. The relevant axis is: fusion TF → chromatin accessibility → target gene transcription (*CADM3* among them). **No KEGG/Reactome/WikiPathways pathway specific to this entity exists.** This is an honest negative, not a gap in searching — the entity is too new and too rare for pathway curation.

**Verified GO annotations for PRDM10 (UniProt Q9NQV6):**
- Molecular function: **GO:0003700** DNA-binding transcription factor activity; **GO:0000976** transcription cis-regulatory region binding
- Biological process: **GO:0045893** positive regulation of DNA-templated transcription; **GO:0045944** positive regulation of transcription by RNA polymerase II
- Cellular component: **GO:0005634** nucleus; **GO:0005654** nucleoplasm; **GO:0000785** chromatin

*(Only these GO IDs were retrieved in this session and are asserted. Other plausibly relevant terms — e.g. for translational initiation or cell-adhesion — were not retrieved and no IDs are offered for them.)*

**Normal PRDM10 function (relevant background, from a different biological context).** UniProt Q9NQV6 describes PRDM10 as a *"Transcriptional activator, essential for early embryonic development and survival of embryonic stem cells"* that supports cell growth by activating *EIF3B* expression to sustain translation, and also activates *FLNC* transcription. Han et al., Nat Commun 2020;11:3603 (**PMID 32681107**, DOI 10.1038/s41467-020-17304-3) showed PRDM10 *"functions as a sequence-specific transcription factor"* maintaining global translation via *Eif3b*, *"a core component of the eukaryotic translation initiation factor 3 (eIF3) complex."* **Whether this EIF3B/translation axis operates in SCD34FT is unknown and has not been tested** — it is reported here as context for the wild-type protein, not as tumour mechanism.

**Cellular processes.** Dysregulated transcription and (inferred) altered cell adhesion via CADM3 upregulation. **Apoptosis, autophagy, senescence, and inflammation have not been mechanistically studied in SCD34FT.** A prominent **mixed inflammatory infiltrate** is a consistent histological finding — *"All showed poorly defined cellular fascicles of pleomorphic cells within a fibrous stroma with frequent myxoid change and a prominent inflammatory infiltrate"* (PMID 30570551); *"Mixed inflammation comprising lymphocytes, plasma cells, and occasional neutrophils is a common finding"* (PMID 38073992); *"Inflammatory infiltrates were universal"* (PMID 36812381) — but whether this is causally driven by the fusion, is a reactive bystander response, or contributes to tumour maintenance is **entirely unknown**.

**Protein dysfunction.** Neomorphic chimeric transcription factor (**gain of function**), not misfolding, aggregation, or loss of function. Structural data: UniProt Q9NQV6 (1147 aa; SET 208–326; ten C2H2 zinc fingers at 355–377, 530–552, 560–582, 588–610, 616–639, 644–666, 672–695, 727–750, 772–795, 834–857; subcellular location **nucleus**). **No PDB structure of PRDM10 or of a fusion protein was retrieved.**

**Metabolic changes.** **No data.** No metabolic, energy-metabolism, or lipid-metabolism alteration has been studied in SCD34FT, despite the common histological finding of "lipidized cells" / "lipoblast-like cells" (PMID 38073992, PMID 34121219) — these are morphological observations with **no metabolic characterisation**.

**Immune system involvement.** No autoimmunity, immunodeficiency, or defined immune mechanism. The inflammatory infiltrate is descriptive only (above). **No immune profiling, PD-L1 status, or TIL characterisation has been published.**

**Tissue damage mechanisms.** Minimal — the lesion is expansile and well-circumscribed rather than destructive, though *"infiltrative tumour margins"* and collagen entrapment are described in the atypical-FH-like subset (PMID 39044682), and one case showed extension *"to deep fascia between muscles"* (PMID 33969057). No oxidative stress, ischaemia, or necrosis mechanism applies — **necrosis is characteristically absent** (PMID 33969057; one exception in the original series, PMID 23887307).

**Biochemical abnormalities.** **None.** No enzyme deficiency, receptor dysfunction, or ion-channel defect is involved. Notably, the PRDM10 SET domain is *"degenerated, lacks methyltransferase activity"* (UniProt), so — unlike several other PRDM family members — **no histone methyltransferase catalytic defect is in play**.

**Molecular profiling summary**

| Modality | Status in SCD34FT |
|---|---|
| Transcriptomics | **Done.** Distinct expression profile separating PRDM10-rearranged tumours from high-grade UPS and other soft-tissue tumours; CADM3 the key discriminating upregulated gene (PMID 31313299). RNA-seq also used diagnostically for fusion detection (PMID 25516889, PMID 36812381). |
| Proteomics | **Not done.** No PRIDE/ProteomeXchange dataset or proteomic study retrieved. IHC only. |
| Metabolomics | **Not done.** |
| Lipidomics | **Not done.** |
| Epigenomics | **Partial** — ATAC-seq in a fusion-expressing fibroblast model only (PMID 31313299); no tumour methylome. |
| Genomic structure | **Done.** WGS + genomic arrays (PMID 31313299); aCGH + exome (PMID 34121219). Near-diploid, "flat". |
| Single-cell analysis | **Not done.** No scRNA-seq, Human Cell Atlas, or CELLxGENE dataset for this entity. |
| Spatial transcriptomics | **Not done.** |
| Multi-omics integration | **Not done.** Absent from TCGA/ICGC/cBioPortal (post-dates these cohorts and is coded /1). |
| CRISPR/RNAi functional screens | **Not done** for SCD34FT. No DepMap model exists. |

**Cell types involved (Cell Ontology).** The cell of origin is a **superficial dermal/subcutaneous fibroblast**. Verified CL terms retrieved in this session that are relevant to the CD34-positive stromal compartment: **CL:0000186** myofibroblast cell, **CL:0000135** circulating fibrocyte (a CD34-positive bone-marrow-derived stromal cell), **CL:0000134** mesenchymal stem cell. *(I did not retrieve and therefore do not assert a CL ID for "fibroblast" itself; the knowledge-base curator should verify the fibroblast CL term directly.)* **The precise cell of origin has never been experimentally established** — "fibroblastic" lineage is assigned on morphological and immunophenotypic grounds.

---

## 7. Anatomical Structures Affected

### Organ level

- **Primary organ: skin and subcutis.** SCD34FT is by definition **superficial** — confined to dermis and/or subcutaneous tissue. AJCP 2023 (PMID 36812381): *"All tumors were superficial, involving the dermis and/or subcutaneous tissue without deep muscular involvement."* Carter et al. (PMID 23887307): *"confined to the superficial soft tissues."*
- **Deep extension is the exception.** NCIT:C177324 notes *"Rare cases present as deep-seated tumors."* Ding et al. (PMID 33969057) report one case extending *"to deep fascia between muscles"*; Puls et al. (PMID 30570551) described PRDM10-rearranged tumours in *"superficial and deep soft tissues."*
- **Secondary organ involvement:** **Regional lymph nodes** (~2.1%, PMID 41965262) and, in one reported instance, **bone (ninth rib)** (PMID 41114795). No visceral, pulmonary, hepatic, or CNS involvement has been reported.
- **Body system:** **Integumentary / musculoskeletal (soft tissue)**. No cardiovascular, neurological, respiratory, digestive, renal, or endocrine system involvement.

### Anatomical site distribution (UBERON terms verified where retrieved)

| Site | Frequency | Source |
|---|---|---|
| **Lower limb overall** | **73%** (59-case series); *"most commonly in lower extremity locations"* (190-patient review) | PMID 35713642; PMID 41965262 |
| **Thigh** (dominant single site) | 5/18 in the original series; **8/10** in AJCP series; 8/11 reclassified cases; all four cases in Ding et al. were lower limb | PMID 23887307; PMID 36812381; PMID 39044682; PMID 33969057 |
| Knee / peri-knee | 2/18 original; thigh/knee region 4/9 PRDM10-STT | PMID 23887307; PMID 30570551 |
| **Upper limb** | **8%** | PMID 35713642 (via secondary summary) |
| **Back / trunk** | **7%** | PMID 35713642 (via secondary summary) |
| **Supraclavicular** | **3%** | PMID 35713642 (via secondary summary) |
| Other documented sites | chest wall (PMID 38073992, PMID 33792506), forearm (PMID 39639427, PMID 38073992), buttock/gluteal (PMID 36221951), calf (PMID 36107756), foot (PMID 36812381, PMID 30570551), hallux (PMID 38245423), axilla (PMID 39222342), neck (PMID 33487713), shoulder, perineum (PMID 30570551), triceps (PMID 41114795) | as cited |

**Verified UBERON terms (retrieved via OLS4):** **UBERON:0002067** dermis; **UBERON:0001993** reticular layer of dermis; **UBERON:0003585** dermis connective tissue; **UBERON:0002072** hypodermis; **UBERON:0002190** subcutaneous adipose tissue; **UBERON:0011818** superficial fascia. *(No UBERON term for "thigh" as an anatomical region was returned by my query — the search surfaced only hindlimb-stylopod muscle terms. The curator should verify the correct UBERON region term for thigh/lower limb directly rather than relying on this report.)*

### Tissue and cell level

- **Tissue type: connective (fibrous) tissue** of dermis and subcutis.
- **Cell population: fibroblastic spindled-to-epithelioid/polygonal cells**, CD34-positive. Carter et al.: *"a fascicular growth pattern of the neoplastic spindled cells."* AJCP 2023: *"sheets and fascicles of plump spindled to polygonal cells, with glassy cytoplasm and pleomorphic nuclei."*
- **Accompanying non-neoplastic populations:** lymphocytes, plasma cells, eosinophils, occasional neutrophils (PMID 38073992, PMID 38021590); multinucleate giant cells including **Touton-like forms** in the atypical-FH-mimicking subset (PMID 39044682).
- CL terms: see §6.

### Subcellular level

- **Nucleus (GO:0005634) / nucleoplasm (GO:0005654) / chromatin (GO:0000785)** — the site of fusion-protein action (UniProt Q9NQV6, verified).
- **Cytoplasm** — the defining morphological abnormality is cytoplasmic: *"abundant, eosinophilic, granular to glassy cytoplasm"* (NCIT:C177324), with *"granular cell change"* and *"lipidized cells"* (PMID 34121219, PMID 38073992). **The ultrastructural/organellar basis of this granularity has not been characterised** — no electron-microscopy or lysosomal/mitochondrial attribution was retrieved. (In morphologically analogous "granular cell change" elsewhere, lysosome accumulation is typical, but **this has not been shown for SCD34FT** and is not asserted here.)
- **Nuclear membrane** — cytoplasmic invaginations producing *"intranuclear pseudoinclusions"* (PMID 33969057) and *"nuclear pseudo inclusions"* (PMID 38021590).
- **Cell membrane** — CD34 and CADM3/SynCAM3 are membrane proteins; their expression is the diagnostic surface phenotype.

### Localization / lateralization

**Solitary and unilateral** in essentially all reported cases. **No multifocal or bilateral presentation was identified in any retrieved source.** Where laterality is stated it is incidental (e.g. right triceps, left thigh).

---

## 8. Temporal Development

### Onset

- **Typical age:** adult, **median 42 years** (range 14–85) in the largest single series (PMID 35713642); **median 41 years** (range 26–64) in the AJCP series (PMID 36812381); **median 38 years** (range 20–76) in the original series (PMID 23887307); **median 41 years** (range 27–51) in Ding et al. (PMID 33969057). The 2026 systematic review concludes it *"primarily affected middle-aged individuals"* (PMID 41965262).
- **Paediatric onset is rare but documented**, and is an area of recent expansion:
  - **8-year-old girl**, chest wall — *"This case represents the first SCPFT description in children"* (Li SY et al., Pediatr Hematol Oncol 2021, **PMID 33792506**).
  - **11-year-old girl**, axilla (Zheng et al., Skin Res Technol 2024, **PMID 39222342**).
  - **16-year-old**, forearm — *"one of the youngest diagnosed"* (Wang & Mandavilli, J Cutan Pathol 2025, **PMID 39639427**).
- **Congenital/neonatal onset: not reported.**
- **Onset pattern: insidious and chronic.** Typically a mass noticed incidentally and tolerated for years (7 years, PMID 39351654; 10 years, PMID 38073992) before presentation — though some present within weeks to months (PMID 33969057).

### Progression

- **Staging:** **No AJCC stage grouping applies.** As an ICD-O /1 (uncertain behaviour) lesion it is outside conventional sarcoma staging; FNCLCC grading is likewise not meaningfully applicable (the defining feature is high-grade nuclear atypia with grade-1 mitotic count and no necrosis). No WHO-specific stage system exists for this entity. **Use of a sarcoma staging system here would be a diagnostic error of the kind the literature repeatedly warns against.**
- **Progression rate: very slow / indolent.** Tumours enlarge over years. Even metastatic disease progresses slowly — the single skeletal metastasis *"slowly grew over 6 years"* (PMID 41114795), and the index lymph-node metastasis occurred *"7 years after incomplete excision of the primary tumor"* (PMID 23887307).
- **Disease course pattern:** slowly progressive until excised, then **stable/cured** in >94% of cases; **episodic recurrence** in ~5%.
- **Disease duration:** effectively **self-limited by surgery** — excision is curative in the great majority. Not a chronic lifelong disease. There is **no documented malignant transformation to high-grade sarcoma** in any retrieved case.

### Patterns

- **Remission:** **Treatment-induced (surgical) only.** No spontaneous regression has been reported. No case of medical (chemotherapy/radiotherapy-induced) remission was retrieved.
- **Critical periods:** The only identifiable critical window is **surgical**. Incomplete initial excision is the one factor associable with later adverse events in the literature — the index nodal metastasis followed *"incomplete excision of the primary tumor"* (PMID 23887307), and local recurrence in Ding et al.'s series occurred *"at 6 months post-resection"* and *"resolved after extensive re-excision"* (PMID 33969057). **However, this association is based on individual cases, not a controlled analysis**; notably, the AJCP series recorded *"no recurrence or metastasis"* at median 35 months *"despite positive surgical margins in 40% of cases"* (PMID 36812381), so margin status is **not a reliable predictor**.
- **No developmental, prenatal, or age-dependent vulnerability window applies.**

---

## 9. Inheritance and Population

### Epidemiology

**No population-based prevalence or incidence estimate exists.** This must be stated plainly: SCD34FT is absent from SEER, GBD, WHO, CDC, and national cancer registries, in part because its ICD-O behaviour code (/1) excludes it from mandatory cancer registration in most jurisdictions, and in part because it was only defined in 2014. **Any prevalence figure per 100,000 would be fabrication.**

What can be stated is **cumulative reported case counts**, which trace the entity's recognition:

| Year | Reported cumulative cases | Source |
|---|---|---|
| 2014 | 18 (original description) | PMID 23887307 |
| 2021 | 47 (1 new + 46 reviewed) | PMID 33792506 |
| 2023 | *"only 44 cases have been reported in the English-language literature"* | PMID 37853859 |
| 2023 | *"Over forty cases have been described to date"* | PMID 36221951 |
| 2023 | *"fewer than 100 instances documented in scientific literature"* | PMID 38021590 |
| 2025 | *"less than 40 cases"* in English literature (per that author's count) | PMID 39351654 |
| **2026** | **190 patients across 14 studies** (systematic review, pooled) | **PMID 41965262** |

The discrepant counts reflect inconsistent inclusion of PRDM10-STT cases and of non-English reports. The **190-patient systematic review (PMID 41965262) is the best current denominator.**

The true frequency is probably **higher than reported**, because the tumour is systematically misdiagnosed. Carter et al. found their 18 index cases had been *"previously coded as 'low-grade sarcoma, not further classified' and 'malignant fibrous histiocytoma, low grade'"* (PMID 23887307). Wakefield et al. (PMID 39044682) reclassified **11/20 (55%)** of CD34-positive "atypical fibrous histiocytoma" as SCD34FT. Salah et al. (PMID 36107756) note *"SCPFT is underdiagnosed because of its rarity and misdiagnosis as sarcoma."*

### For genetic etiology

**All items in this subsection are NOT APPLICABLE.** SCD34FT is a sporadic somatic neoplasm with no germline component:

- **Inheritance pattern:** None — not a Mendelian disorder. No AD/AR/X-linked/mitochondrial/polygenic pattern.
- **Penetrance / expressivity / anticipation:** Not applicable.
- **Germline mosaicism:** Not applicable; no reports.
- **Founder effects:** Not applicable; no population-specific variant.
- **Consanguinity:** Not applicable; no association reported.
- **Carrier frequency:** Not applicable; no carrier state exists.

**Distinguishing note (important for knowledge-base curation):** A **separate, genuinely hereditary disorder** involving the same gene does exist and must not be conflated with SCD34FT. van de Beek et al., Hum Mol Genet 2023;32(7):1223– (DOI 10.1093/hmg/ddac288) describe a germline **PRDM10 c.2030G>A, p.(Cys677Tyr)** missense variant in the seventh C2H2 zinc finger, co-segregating across nine informative meioses, causing an autosomal-dominant syndrome overlapping Birt–Hogg–Dubé: *"Here, we reveal a novel hereditary disorder in a family with skin and mucosal lesions, extensive lipomatosis and renal cell carcinomas."* Mechanistically distinct — *"PRDM10 acts as a critical transcriptional regulator of FLCN expression in human cells"*, and the variant *"loses affinity for a regulatory binding motif in the FLCN promoter"*, causing reduced FLCN. Pulmonary cysts (present in 70–100% of BHD) were **absent**. **This germline PRDM10 disorder has no reported relationship to SCD34FT**, and no SCD34FT case has been reported in such a family.

### Population demographics

- **Sex ratio:** Near-equal, with a **slight male predominance**. Original series: 10 M : 8 F (PMID 23887307). Largest series: **33 males, 26 females** = **M:F 1.27:1** (PMID 35713642). AJCP series: 7 M : 3 F (PMID 36812381). PRDM10-STT series: 5 M : 4 F (PMID 30570551). An 11-case series reported 8/11 (73%) male (cited in PMID 38073992). Ding et al. note *"no significant sex differences"* (PMID 33969057).
- **Age distribution:** Peak in the **4th–5th decades**; Zafar et al. (PMID 38073992): *"SCD34PFBT commonly occurs in the fourth and fifth decades of life."* Full reported range **8–85 years**.
- **Ethnic / ancestry predilection:** **None identified.** Cases are reported from the USA, UK, Sweden, France, Czech Republic, Korea (PMID 37853859 — *"the first two cases of SCPFT reported in Korea"*), China (PMID 33969057, PMID 39222342), Japan (PMID 36344703), India (PMID 40114902, PMID 39351654, PMID 36151940), Pakistan (PMID 38073992), Turkey (PMID 33487713, PMID 40560238), and South Africa (PMID 36221951). This geographic spread argues **against** any ancestry-restricted distribution, but **no formal ancestry analysis has been performed.**
- **Geographic distribution:** No endemic or regional clustering. Reporting geography reflects where expert soft-tissue pathology and molecular testing are available, not true incidence.
- **Geographic distribution of specific variants:** **No data.** Fusion-partner frequency has not been analysed by population.

---

## 10. Diagnostics

Diagnosis is **histopathological and immunohistochemical**, supported in selected cases by molecular testing. There is no blood test, serum biomarker, or imaging finding that establishes the diagnosis.

### Biopsy / histopathology

**Gross:** Well-circumscribed, firm, often yellowish subcutaneous nodule. Example: *"a relatively circumscribed firm yellowish mass measuring 40 x 37 x 30 mm"* (PMID 38073992). **Median size 3.0 cm**, range 1.0–9.0 cm (PMID 35713642); 1.5–10 cm, mean 4.1 cm in the original series (PMID 23887307); 1.5–7.0 cm, mean 3.7 cm (PMID 36812381); 2.5–6.0 cm (PMID 33969057).

**Microscopic — essential diagnostic features (quoted):**
- *"superficial location; large eosinophilic cells with granular to glassy cytoplasm; marked nuclear pleomorphism but a very low mitotic count; diffuse CD34 expression and frequent keratin immunoreactivity"* (PMID 36221951)
- *"sheets and fascicles of plump spindled to polygonal cells, with glassy cytoplasm and pleomorphic nuclei"* (PMID 36812381)
- *"relatively well-circumscribed and composed of sheets and fascicles of spindle and pleomorphic cells showing low mitotic activity (< 1/mm²) without necrosis"* (PMID 34121219)
- *"The tumor cells are spindled to the epithelioid, usually arranged in fascicles, with dense eosinophilic cytoplasm. The nuclei are often bizarre appearing with frequent intranuclear inclusions"* (PMID 38073992)
- Fascicular **and storiform** growth pattern (PMID 35344860)

**Variant / additional features** (expanding the morphological spectrum — important for recognition): granular cell change; **lipoblast-like cells**; ectatic blood vessels with fibrinous material; **myxoid stromal change**; **metaplastic bone**; increased mitotic activity >1/mm² in a minority (all PMID 34121219). Myxoid stroma is emphasised in PMID 36221951 as *"not been previously emphasized in this entity"*, broadening the differential toward myxoid tumours. Haemosiderin deposition and mixed inflammation are common (PMID 38073992, PMID 36812381). An **atypical-fibrous-histiocytoma-like pattern** with *"variable cellularity, spindled morphology, infiltrative tumour margins, collagen entrapment, epidermal hyperpigmentation, and acanthosis"* plus *"multinucleate giant cells, including Touton-like forms"* is now recognised (PMID 39044682).

**Mitotic rate:** <1/mm² (PMID 34121219); *"< 1/50 HFP"* (PMID 33969057); 1–3 per 10–20 HPF in individual cases (PMID 38073992). **Necrosis absent** (one exception in the original 18 cases, PMID 23887307).

### Immunohistochemistry

**Positive:**

| Marker | Frequency / pattern | Source |
|---|---|---|
| **CD34** | **100%**, strong and diffuse — *"All cases showed strong, diffuse CD34 positivity"* | PMID 23887307; universal in PMID 41965262 |
| **CADM3 / SynCAM3 / Necl-1** | **95%** in the 59-case series; **41/43** tumours positive; *"only SCPFT showed strong and diffuse SynCAM3 expression"*; expressed **independently of fusion status** | PMID 35713642; PMID 34969957; PMID 36344703; PMID 34121219 |
| **WT1** | **~75%** (59-case series); 3/4 cases in another series showed focal or strong nuclear positivity | PMID 35713642; PMID 38073992 |
| **Cytokeratin (AE1/AE3, CAM5.2)** | **Focal in ~68–70%** — *"68% of tested cases demonstrated focal cytokeratin expression"*; 40% in the AJCP series; 5/6 in PRDM10-STT; rare cases show **diffuse** CK (a pitfall) | PMID 23887307; PMID 36812381; PMID 30570551; PMID 39639427 |
| **Cyclin D1** | Strong nuclear + weak cytoplasmic (shared with MIFS) | PMID 36344703 |
| **PRDM10 (nuclear)** | Variable, **low sensitivity** — 2/5 cases in one series; *"immunohistochemistry demonstrates lower sensitivity than fluorescence in situ hybridization"* | PMID 36344703; PMID 40560238 |
| Vimentin | Positive | PMID 33792506 |

**Negative (consistently):** desmin, S100 protein, SMA (occasional weak/patchy focal staining), smooth muscle actin, ERG, FLI-1, CD31, EMA, STAT6, ALK, HMB45, CD68, MDM2, CDK4, p53/TP53 (no overexpression), myogenin, MUC4, NSE. *(Sources: PMID 23887307; PMID 33969057; PMID 33792506; PMID 36221951; PMID 38073992.)*

**Ki-67:** low — 1–2% (occasionally 5%) (PMID 33969057); **<3% in all cases** (PMID 36812381).

**Key practical point:** the combination of **CD34 + CADM3 (SynCAM3) + cyclin D1 + focal keratin** is the discriminating panel — *"a combination of SynCAM3 and cyclin D1 in addition to CD34 and cytokeratin AE1/AE3 may be useful for the differential diagnosis of SCPFT and its histological mimics"* (PMID 36344703); *"CADM3 and WT1 may be useful in the distinction from histologic mimics"* (PMID 35713642). CADM3 is highly specific — *"CADM3 expression was rarely seen in other soft tissue tumors"* (PMID 34969957).

### Cytology (FNA)

FNA is often the first-line test in some health systems. Reported cytomorphology: *"spindle and pleomorphic cells with fine to more vesicular chromatin, and moderate to abundant granular to characteristic 'glassy' cytoplasm"*, CD34-diffuse and AE1/AE3-focal on cell block (Rekhi, Cytopathology 2023, **PMID 36151940** — one of the first cytomorphological descriptions). See also Sharma et al. (**PMID 39351654**), who note FNAC *"is still considered a first line of investigation in such cases in many countries including India"*, and the 2026 soft-tissue cytopathology update (**PMID 42704753**). **FNA alone cannot establish the diagnosis** — the pleomorphism invites a false-positive sarcoma call.

### Imaging

Imaging is **non-specific and supportive only** — its role is to confirm superficial location and circumscription, not to diagnose.
- **Ultrasound/CT:** *"uniform density and clear boundary with surrounding muscles"*, well-circumscribed, no calcification; hypodense relative to skeletal muscle with weak contrast enhancement (PMID 33969057; Radiopaedia).
- **MRI:** **T1 low/iso-to-mildly-hyperintense relative to muscle; T2 hyperintense; mild gadolinium enhancement**, sometimes with an internal lobulated appearance (PMID 33969057: *"low signal intensity"* on T1 and *"high signal intensity on T2-weighted images"*; corroborated by Radiopaedia). One reported lesion was *"a 2.8 cm well-defined lesion in subcutaneous location"* (PMID 36151940).
- **Note:** I was unable to fetch the Radiopaedia article directly (HTTP 402); the MRI signal characteristics above are corroborated by the primary report PMID 33969057 and by a search-index summary of Radiopaedia, and should be treated as **moderate-confidence**.

### Molecular / genetic testing

- **Recommended approach:** Molecular confirmation is **optional, not required**. Das et al. (PMID 40114902) state plainly: *"Some of the SCPFT harbor PRDM10 rearrangement; however, the diagnosis does not require molecular testing."* It is most useful in morphologically ambiguous cases or to exclude mimics.
- **FISH** — break-apart probe for ***PRDM10*** is the **most sensitive single assay** (PMID 40560238: IHC has *"lower sensitivity than fluorescence in situ hybridization"*). Positive in 60–78% of SCD34FT. Also used to **exclude** mimics: *PDGFB* (DFSP), *TGFBR3*/*MGEA5* (MIFS/PHAT/HFLT), *ALK*, *USP6*.
- **Targeted RNA-based NGS / fusion panels** — identifies the specific partner (MED12 or CITED2) and breakpoint. MED12::PRDM10 found in 4/7 tested (PMID 36812381). Unusual fusion architectures occur (a *MED12::chr4 intergenic::PRDM10* fusion has been reported).
- **RNA sequencing** — the discovery method (PMID 25516889) and useful for cryptic rearrangements.
- **WGS/WES:** **Low diagnostic yield for this entity** — *"exome sequencing showed no recurrent pathogenic mutations"* (PMID 34121219). Useful for research, not routine diagnosis.
- **Chromosomal microarray / aCGH:** **Low yield** — profiles are *"flat"* (PMID 34121219). Can be a *negative* discriminator against genomically complex UPS/pleomorphic liposarcoma.
- **Karyotyping:** Not used; no published karyotype retrieved.
- **Gene panels:** No SCD34FT-specific GTR-listed panel was retrieved; in practice, broad commercial sarcoma fusion panels covering *PRDM10* are used.
- **Not applicable:** mitochondrial DNA testing, repeat-expansion testing, germline single-gene testing.

### Omics-based diagnostics

**Liquid biopsy: no data** — no ctDNA/cfDNA application reported. **Proteomics, metabolomics, epigenomics (methylation classifier): no diagnostic application reported.** RNA-seq/transcriptomics is the only omics modality in diagnostic use, and only for fusion detection.

### Clinical criteria

**There are no formal, published, standardised diagnostic criteria** (no DSM/ICD-style criteria set, no society consensus statement specific to SCD34FT). Diagnosis follows the WHO 5th-edition morphological + immunophenotypic definition. The operative heuristic repeatedly stated in the literature: **"a high index of suspicion for SCD34FT should be warranted in a superficially located tumour with striking nuclear pleomorphism but an unexpectedly low mitotic index."**

### Differential diagnosis

| Mimic | Distinguishing features |
|---|---|
| **Undifferentiated pleomorphic sarcoma (UPS)** | Deep, high-grade, brisk mitoses, necrosis, complex/aneuploid genome, CD34-negative, CADM3-negative. *"Typically dedifferentiated and high grade with increased mitotic figures"* (PMID 38021590). Note overlap: ~5% of UPS carry PRDM10 fusions (PMID 25516889) and these behave indolently. |
| **Atypical fibroxanthoma (AFX) / pleomorphic dermal sarcoma** | Sun-damaged head/neck skin of elderly; **CD34-negative** — *"negative CD34 immunoreactivity aids in differentiating"* (PMID 38021590); high mitotic rate. |
| **Myxofibrosarcoma (MFS)** | Curvilinear vessels, pseudolipoblasts, infiltrative; *"Increased mitotic activity is seen in most cases"*; CD34-negative, CADM3-negative, cyclin D1+ (PMID 38021590, PMID 36344703). |
| **Myxoinflammatory fibroblastic sarcoma (MIFS)** | Virocyte-like cells, acral predilection; ***TGFBR3*/*MGEA5* rearrangement**; cyclin D1+ but **SynCAM3-negative** (PMID 33969057, PMID 36344703). |
| **Pleomorphic hyalinizing angiectatic tumour (PHAT) / HFLT** | *TGFBR3*/*MGEA5* rearranged; ectatic hyalinised vessels. Explicitly excluded by FISH in SCD34FT (PMID 23887307, PMID 36812381). |
| **Dermatofibrosarcoma protuberans (DFSP)** | **COL1A1::PDGFB fusion**; uniform bland storiform CD34+ cells **without pleomorphism**; honeycomb fat infiltration (PMID 38021590, PMID 33969057). |
| **Atypical fibrous histiocytoma (dermatofibroma)** | Major newly recognised overlap — 55% of CD34+ "atypical FH" reclassified as SCD34FT using CADM3 (PMID 39044682). CD34-negative atypical FH were uniformly CADM3-negative (0/20). |
| **Solitary fibrous tumour** | **STAT6 nuclear positive**; staghorn vessels (PMID 33969057, PMID 36221951). |
| **Pleomorphic liposarcoma** | True lipoblasts, MDM2/CDK4 amplification (a pitfall: 2/6 showed nuclear PRDM10 IHC, PMID 30570551). |
| **Epithelioid sarcoma / myoepithelial neoplasms** | Keratin-positive mesenchymal mimics; **INI1/SMARCB1 loss** in epithelioid sarcoma. Important because SCD34FT is keratin-positive in ~70% — see PMID 37147159 on *"Superficial mesenchymal tumours expressing epithelial markers on immunohistochemistry: Diagnostic clues and pitfalls."* |
| **Plaque-like CD34-positive dermal fibroma (PDF)** | NCIT:C170889; benign, plaque/medallion-shaped, **no pleomorphism**; a subset carries **NTRK3 fusions** (SPTBN1::NTRK3, PPFIBP1::NTRK3) — Cloutier et al., Histopathology 2026 (**PMID 41755369**). |
| **Inflammatory myofibroblastic tumour** | ALK-positive / *ALK*-rearranged. |
| **Low-grade fibromyxoid sarcoma** | MUC4-positive, *FUS::CREB3L2*. |
| **Pseudomyogenic haemangioendothelioma** | Keratin+ and ERG+/FOSB+; SCD34FT is ERG/FLI-1 negative (PMID 23887307). |

Recent algorithmic guidance: Gross et al., Semin Diagn Pathol 2026 (**PMID 42419102**) present *"a practical, algorithmic approach integrating clinical, radiologic, gross, histologic, immunohistochemical, and molecular findings to facilitate accurate classification"* for pleomorphic sarcomas and mimics; see also Monteagudo, Int J Surg Pathol 2026 (**PMID 42862211**), who cautions that *"most superficial pleomorphic tumors lack specific immunohistochemical and/or genetic markers, a differential diagnosis is paramount."*

### Screening

**No screening exists or is indicated.** There is no newborn screening, carrier screening, cascade screening, or population screening applicable to SCD34FT — appropriately so, given its sporadic somatic origin, rarity, benign-to-intermediate behaviour, and absence of a heritable predisposition.

---

## 11. Outcome / Prognosis

### Survival and mortality

- **Disease-specific mortality: zero in all pooled data.** The 2026 systematic review of 190 patients reports *"zero distant metastases or deaths reported"* (PMID 41965262). Carter et al. 2014: *"All patients are currently alive and disease free"* (PMID 23887307).
- **5-year / 10-year survival:** **No formal survival analysis has been performed**, because there are no deaths and follow-up is short. Reported median follow-up durations: 24 months (range 1–104) in the original series (PMID 23887307); 26 months in the 59-case series (PMID 35713642); 35 months in the AJCP series (PMID 36812381); 14–16 months median in Perret et al. (PMID 34121219); 13–57 months (mean 35) in Ding et al. (PMID 33969057). **Any quoted 5- or 10-year survival figure for this entity would be unsupported.**
- **Life expectancy:** Not measurably reduced on current evidence.
- **Prognostic summary (NCIT:C177324):** *"The prognosis is excellent."*

### Event rates (pooled, PMID 41965262, n=190/169)

| Outcome | Rate |
|---|---|
| **Local recurrence** | **9/169 (5.3%)** |
| **Lymph node metastasis** | **4/190 (2.1%)** |
| **Distant metastasis** | **0** (in the review; one subsequent case report, PMID 41114795) |
| **Disease-related death** | **0** |

Concordant single-series figures: 2/32 (6%) local recurrence + 1 regional nodal metastasis (PMID 35713642); 1/9 local recurrence, none metastasised (PMID 30570551); 4/20 local recurrence (PMID 34121219); 0/10 recurrence or metastasis at median 35 months (PMID 36812381); 1/4 local recurrence (PMID 33969057).

### Morbidity and function

- **Morbidity is low** and chiefly surgical. No disability outcome, ICF classification, or functional-impairment study was retrieved. **No GBD or disability-registry data exist.**
- **Quality of life:** no validated instrument has been applied (see §3.4).

### Complications

- **Local recurrence** (~5%), managed by re-excision — *"resolved after extensive re-excision"* (PMID 33969057); re-excision in PMID 38073992 Case 2 produced negative margins with no further recurrence.
- **Regional lymph node metastasis** (~2%) — *"which were completely excised"* in the 59-case series; no adverse outcome followed.
- **Distant metastasis** — one case (rib) at 6 years, with the patient *"disease-free at 1 year"* after treatment (PMID 41114795).
- **Iatrogenic over-treatment following misdiagnosis as sarcoma** — repeatedly flagged as a real clinical harm (PMID 36221951, PMID 40114902, PMID 36107756). **This is arguably the most consequential complication of the disease.**

### Prognostic factors

- **No validated prognostic model, nomogram, or biomarker exists.**
- **Margin status:** intuitively relevant and the one factor noted in individual adverse cases (the index nodal metastasis followed *"incomplete excision"*, PMID 23887307), **but not supported as a predictor in the larger series** — the AJCP cohort had *"positive surgical margins in 40% of cases"* with *"no recurrence or metastasis"* at median 35 months (PMID 36812381). Margin status should therefore **not** be presented as an established prognostic factor.
- **Fusion status (PRDM10-positive vs -negative):** **Not prognostic.** *"Cases of SCD34FT with and without demonstrable PRDM10 rearrangement were clinicopathologically indistinguishable"* (PMID 35713642 / review synthesis).
- **Mitotic rate, Ki-67, size, age, sex:** none has been shown to stratify outcome; events are too few.
- **Prognostic biomarkers:** **none.** No FDA-listed biomarker and no entity-specific prognostic marker.
- **Major caveat:** the literature consistently notes that long-term data are inadequate — *"Long-term data regarding clinical behavior are also lacking"*, with a recommendation for *"long-term follow-up of the patients"* (PMID 38073992). Given metastatic events at 6–7 years, **follow-up durations of 1–3 years are too short to characterise the true event rate.**

---

## 12. Treatment

### Surgical and interventional (the mainstay)

**Complete surgical excision with negative margins is the standard and usually the only treatment.**
- *"Usual treatment option for SCD34PFBT is total surgical excision"* (PMID 38073992).
- *"Complete excision preferred with negative margins; expanded resection performed when margins positive"* (PMID 33969057).
- Wide local excision is used where margins are focally infiltrative; simple local/marginal excision is often sufficient given the circumscription.
- **Mohs micrographic surgery** has been used successfully — Florek AG, Amin SM, Guitart J, Krunic AL, *"Superficial CD34-Positive Fibroblastic Tumor Successfully Treated With Mohs Micrographic Surgery"*, Dermatol Surg 2018 (**PMID 28498203**; erratum PMID 30044308). This is an attractive tissue-sparing option for superficial lesions in cosmetically or functionally sensitive sites, though evidence is limited to case-level reports.
- Reported procedure mix across the literature (from a secondary summary of the case corpus): excisional biopsy (n=5), incomplete excision (n=9), local/marginal excision (n=17), wide excision (n=7), Mohs (n=2). *(Secondary-sourced; treat the exact counts as indicative.)*
- **Sentinel lymph node biopsy / elective nodal dissection: not standard and not recommended** by any retrieved source — the 2.1% nodal rate does not justify it, and nodal metastases that occurred were managed by excision when they appeared.

**Suggested NCIt intervention terms:** surgical excision / wide local excision / Mohs micrographic surgery concepts in NCIt. *(I verified NCIT:C177324 and NCIT:C207621 for the disease itself but did not retrieve the specific NCIt procedure codes in this session; the curator should look these up directly rather than relying on an unverified ID from me.)*

### Pharmacotherapy

**None established. No drug therapy is indicated or reported for SCD34FT.** No chemotherapy regimen, targeted agent, or systemic therapy appears in any retrieved case or series. Given zero disease-specific mortality and a 5% recurrence rate, systemic therapy would be inappropriate.

- **Pharmacogenomics:** Not applicable — no drug therapy, therefore no PharmGKB/CPIC guidance.

### Advanced therapeutics

- **Targeted therapy:** **None available.** The driver is a **chimeric transcription factor**, which is not currently a druggable target class — there is no small-molecule inhibitor of PRDM10 or of MED12/CITED2–PRDM10 fusions. **No OncoKB/My Cancer Genome/CIViC actionable annotation for PRDM10 fusions was retrieved.** *(By contrast, the NTRK3 fusions found in the mimic plaque-like CD34-positive dermal fibroma (PMID 41755369) are TRK-inhibitor-actionable — a further reason the differential matters, although that entity is benign and also treated surgically.)*
- **Gene therapy, cell therapy, RNA-based therapy (ASO/siRNA/mRNA), immunotherapy (checkpoint inhibitors, mAbs):** **None reported, none in development, none indicated.**

### Radiotherapy

**No role established.** No retrieved case or series reports adjuvant or definitive radiotherapy for SCD34FT. Given the indolent behaviour and successful management of recurrence by re-excision, radiotherapy would represent over-treatment in the absence of specific indication.

### Supportive and rehabilitative care

No specific supportive-care requirements. Post-operative wound care and, where a large limb excision is performed, standard physiotherapy. **No disease-specific supportive-care guideline exists.**

### Experimental treatments / clinical trials

**No clinical trial specific to SCD34FT was identified.** No NCT identifier for this entity was retrieved. Patients would not meet eligibility for sarcoma trials given the /1 behaviour code and excellent prognosis.

### Treatment outcomes

- **Response rate to surgery: effectively curative** in >94% (see §11).
- **Re-excision for positive margins** achieved negative margins and no recurrence in reported cases (PMID 38073992).
- **Adverse events:** surgical only (wound complications, scar, functional/cosmetic deficit). **No FAERS signal applies** since no drug is used.

### Treatment strategy / algorithm

The consensus approach, synthesised from the retrieved literature:

1. **Establish the correct diagnosis first** — this is the single most important therapeutic decision. Confirm superficial location, pleomorphism-with-low-mitoses morphology, and run **CD34 + CADM3/SynCAM3 (± cyclin D1, keratin, WT1)**. Use FISH for *PRDM10* if morphology is ambiguous, and FISH/IHC to exclude DFSP (*PDGFB*), MIFS/PHAT (*TGFBR3*/*MGEA5*), SFT (STAT6), ALK-rearranged tumours.
2. **Complete local excision with clear margins** (wide excision where margins are infiltrative; Mohs is a reasonable option at cosmetically sensitive superficial sites).
3. **Re-excise** if margins are positive and re-excision is feasible without undue morbidity — though recognise that positive margins have **not** reliably predicted recurrence (PMID 36812381), so morbid re-resection is not automatically justified.
4. **No adjuvant chemotherapy or radiotherapy.** No sentinel node procedure.
5. **Clinical surveillance**, including regional nodal examination. *"Wide local excision and regular follow-up are the currently followed steps for management."* Because metastatic events have occurred at **6–7 years**, surveillance should extend well beyond the 1–3 years used in most published series.

**Personalised/genotype-guided treatment:** **Not applicable** — fusion status does not change management (PMID 35713642).

---

## 13. Prevention

**No prevention is possible or indicated for SCD34FT.** This is stated as a positive finding, not a gap: the disease arises from a sporadic somatic rearrangement with no identified environmental, infectious, behavioural, or heritable contributor (§2, §5).

- **Primary prevention:** **None available.** No modifiable risk factor exists to target. No vaccination applies.
- **Secondary prevention (early detection):** **No population screening programme exists or is warranted** — prevalence is far too low, there is no pre-clinical detectable phase, and the condition is not life-threatening. Practical secondary prevention consists of **prompt evaluation and excisional biopsy of any enlarging superficial soft-tissue mass**, which is general soft-tissue-lump practice rather than disease-specific.
- **Tertiary prevention (preventing complications in those affected):** This is the only meaningful prevention level, and it has two components:
  1. **Complete excision** at the first operation, with post-operative clinical surveillance including regional nodes — aimed at preventing local recurrence and the rare delayed nodal/skeletal metastasis.
  2. **Preventing diagnostic over-treatment** — the literature's dominant prevention message. *"Awareness of this entity among surgeons and pathologists is important to prevent misclassification as an aggressive sarcoma and avoid over-treatment"* (PMID 36221951). Davis & Samiei, Mod Pathol 2026 (**PMID 41759784**): *"recognition of these tumors is particularly important because their mimickers often have markedly disparate prognoses and management strategies."* The practical intervention is **referral to specialist soft-tissue pathology and application of the CD34/CADM3 panel** before any radical surgery or systemic therapy is undertaken.
- **Immunization:** Not applicable.
- **Genetic screening / carrier screening / PGD / prenatal testing:** **Not applicable** — somatic, non-heritable.
- **Genetic counselling:** **Not indicated.** Patients and families can be reassured that SCD34FT is **not inherited and confers no familial risk**. (Counselling *is* indicated for the distinct germline *PRDM10* p.Cys677Tyr lipomatosis/RCC syndrome described in §9 — a separate condition that must not be conflated with this one.)
- **Risk stratification models:** None exist.
- **Behavioural interventions / public health / environmental interventions / prophylaxis:** **All not applicable.**

---

## 14. Other Species / Natural Disease

**No naturally occurring animal counterpart of SCD34FT has been reported.** I found no OMIA entry, no veterinary case series, and no comparative-pathology literature for this entity in any species. This section is therefore almost entirely a negative result.

- **Taxonomy:** The disease as defined is **human-only** (*Homo sapiens*). No NCBI Taxon identifier other than human applies.
- **Breed:** Not applicable — **no VBO breed association**, since no animal disease counterpart exists.
- **Orthologous genes:** *Prdm10* is conserved in mouse and has been functionally studied there (see §15), as have *Med12* and *Cited2*. *(I did not retrieve the specific NCBI Gene IDs for the mouse orthologues in this session and therefore do not assert them; the curator should look these up in NCBI Gene / Alliance of Genome Resources directly.)*
- **Natural disease in other species:** **None reported.** No companion-animal or wildlife tumour has been characterised as the SCD34FT equivalent. *(Note: MONDO:0700173 "horse sarcoid" is described as *"A fibroblastic tumor that occurs in the skin of a horse"* — it is a papillomavirus-associated equine skin fibroblastic tumour and is **mechanistically unrelated** to SCD34FT. It is mentioned only to pre-empt mistaken association.)*
- **Veterinary relevance:** **None.**
- **Comparative pathology:** **No comparative study exists.** The only cross-species biology available concerns the *normal* function of PRDM10 (mouse embryogenesis — §15), not the tumour.
- **Evolutionary conservation of mechanism:** PRDM10's role as a sequence-specific transcriptional activator is conserved between mouse and human, and a consensus binding motif shows *"strong sequence conservation"* (PMID 32681107). **Whether the oncogenic fusion mechanism is reproducible across species is untested.**
- **Zoonotic potential / cross-species transmission:** **Not applicable** — this is a non-transmissible somatic neoplasm.

---

## 15. Model Organisms

**There is no animal model, no xenograft, no organoid, and no established cell line of SCD34FT.** This is a substantive and explicit gap in the field, and it limits everything in §6 that is marked "inferred".

### What does exist

**1. An in vitro fusion-expression cell model (the only disease-relevant model).**
Hofvander et al., J Pathol 2019 (**PMID 31313299**) performed *"conditional expression of the CITED2-PRDM10 fusion in a fibroblast cell line, followed by RNA-seq and an assay for transposase-accessible chromatin (ATAC-seq)."*
- **Model type:** in vitro, immortalised human fibroblast line with inducible fusion transgene.
- **Phenotype recapitulation:** **Transcriptional only.** It reproduced the key molecular readout — *"CADM3 was among the genes that was consistently and highly expressed in both PRT and fibroblasts expressing CITED2-PRDM10, suggesting that it is a direct target"* — and demonstrated the chromatin-accessibility effect.
- **Limitations:** It does **not** reproduce the tumour. No data on transformation, tumorigenicity, nuclear pleomorphism, granular cytoplasm, CD34 or keratin expression, growth in vivo, or indolence. It is a mechanistic reporter system, not a disease model.
- **Research applications:** target-gene identification, chromatin-accessibility mapping, fusion-protein structure–function.

**2. *Prdm10* knockout mouse (models normal gene function, NOT the tumour).**
Han BY, Seah MKY, Brooks IR, et al. *"Global translation during early development depends on the essential transcription factor PRDM10."* Nat Commun 2020;11:3603 (**PMID 32681107**, DOI 10.1038/s41467-020-17304-3).
- **Model type:** mammalian germline knockout + *Prdm10*-null mouse embryonic stem cells.
- **Phenotype:** **Early embryonic lethal.** *"No Prdm10Δ/Δ live pups were recovered"* from heterozygous crosses; mutant embryos arrested at the morula stage, before blastocyst formation, independent of implantation failure. Null mESCs showed reduced growth and increased apoptosis but retained pluripotency markers. Mechanism: direct activation of *Eif3b*, *"a core component of the eukaryotic translation initiation factor 3 (eIF3) complex"*; EIF3B restoration gave *"partial phenotypic rescue."*
- **Phenotype recapitulation of SCD34FT: ZERO.** This is a **loss-of-function** model; SCD34FT is a **gain-of-function fusion** disease. Embryonic lethality precludes any tumour phenotype. **This model must not be annotated as a model of SCD34FT** — it is a model of PRDM10 developmental biology only.
- **Research applications:** PRDM10 target identification, ChIP-seq motif definition, translation-initiation biology.

**3. Model systems that do NOT exist for this entity** (all verified negatives from targeted searching):
- No genetically engineered mouse expressing MED12::PRDM10 or CITED2::PRDM10
- No conditional, tissue-restricted (e.g. fibroblast-specific) fusion-expression model
- No patient-derived xenograft (PDX)
- No patient-derived cell line in Cellosaurus/ATCC
- No organoid or iPSC-derived model
- No zebrafish, *Drosophila*, *C. elegans*, or yeast model
- No DepMap entry, and therefore no CRISPR/RNAi dependency data

### Priority model-development needs (research gap statement)

A conditional, fibroblast-restricted MED12::PRDM10 or CITED2::PRDM10 knock-in mouse is the obvious missing tool. It would permit direct testing of the three mechanistic steps currently flagged as inferred: (i) whether promoter-swap overexpression alone is transforming, (ii) whether the fusion is sufficient to generate the pleomorphism-without-proliferation phenotype, and (iii) what determines the lineage-restricted, superficial, lower-limb-predominant anatomical distribution — currently entirely unexplained.

### Model databases

MGI, IMPC/KOMP, IMSR, RGD, ZFIN, FlyBase, WormBase, Cellosaurus, ATCC, DepMap — **none contains an SCD34FT model.** MGI holds *Prdm10* allele data relevant to item 2 above.

---

## Evidence Summary Table

| Section | Evidence strength | Principal sources |
|---|---|---|
| Disease definition, classification | **Strong** — WHO-recognised, multiple independent large series | PMID 23887307, 35713642, 38278599, 41965262 |
| Clinicopathology, demographics, sites | **Strong** — systematic review of 190 patients + 59-case series | PMID 41965262, 35713642 |
| Immunophenotype (CD34, CADM3) | **Strong** — reproduced across ≥5 independent cohorts | PMID 34969957, 35713642, 36344703, 34121219 |
| *PRDM10* fusion as driver | **Strong** (RNA-seq, WGS, FISH, cell model) | PMID 25516889, 31313299, 36812381 |
| Mechanism: chromatin accessibility → CADM3 | **Moderate** — single in vitro model, not replicated | PMID 31313299 |
| Mechanism: pleomorphism without proliferation | **Weak / inferred only** — no experimental test | — |
| Fusion-negative subset driver | **Unknown** | PMID 36221951, 34121219 |
| Prognosis (indolent, rare metastasis) | **Moderate** — consistent, but follow-up is short relative to observed 6–7-year event latency | PMID 41965262, 35713642, 41114795 |
| Treatment (surgical excision) | **Moderate** — consistent practice, no comparative or randomised evidence | PMID 38073992, 33969057, 28498203 |
| Epidemiology (prevalence/incidence) | **Absent** — no population-based data exist | — |
| Quality of life | **Absent** — no instrument ever applied | — |
| Animal models | **Absent for the disease** | PMID 32681107 (gene only) |
| Prevention, inheritance, genetic counselling | **Not applicable** — sporadic somatic | — |

---

## Methodological Notes and Limitations

1. **Ontology gap:** No MONDO term exists for this entity (verified by two OLS4 queries). **NCIT:C177324 should be used as the primary ontology anchor** pending a MONDO term request; **SNOMED:1292998000** and **UMLS:C5447696** are also available. No Orphanet code was found; no dedicated MeSH descriptor was retrieved.
2. **Abstract retrieval:** PubMed's web interface and PathologyOutlines returned HTTP 429/402 blocks; abstracts were obtained via NCBI E-utilities and institutional repositories. The fetching layer paraphrased some abstracts; **passages reproduced in quotation marks are verbatim**, while unquoted figures drawn from paraphrased fetches are flagged where provenance is weaker (notably the Anderson 2022 CADM3 95%/WT1 75% and FISH 3/8 figures, and the ICD-O/ICD-11 codes).
3. **Fusion nomenclature:** Both MED12::PRDM10 and PRDM10::MED12 appear in the literature for the same event; the structurally accurate ordering (PRDM10 as 3′ partner) is noted in §4.
4. **Follow-up adequacy:** Published median follow-up (14–35 months) is **shorter than the observed latency of metastatic events (6–7 years)**. Reported recurrence and metastasis rates should be read as **lower bounds**, and prognostic statements in this report are qualified accordingly.
5. **Ascertainment bias:** Nearly all series derive from tertiary soft-tissue consultation practices, which enriches for diagnostically difficult cases; and 55% reclassification of CD34+ "atypical FH" (PMID 39044682) indicates substantial historical under-ascertainment. True frequency is likely higher, and the behavioural profile may be even more benign than reported, than current data suggest.

---

## Sources

**Primary literature (PMID-cited)**
- [Carter et al., Mod Pathol 2014 — original description, 18 cases (PMID 23887307)](https://pubmed.ncbi.nlm.nih.gov/23887307/)
- [Hofvander et al., Clin Cancer Res 2015 — PRDM10 fusions in UPS (PMID 25516889)](https://pubmed.ncbi.nlm.nih.gov/25516889/)
- [Puls et al., Am J Surg Pathol 2019 — PRDM10-rearranged STT, 9 cases (PMID 30570551)](https://pubmed.ncbi.nlm.nih.gov/30570551/)
- [Hofvander et al., J Pathol 2019 — expression profile, ATAC-seq, CADM3 (PMID 31313299)](https://pubmed.ncbi.nlm.nih.gov/31313299/)
- [Han et al., Nat Commun 2020 — Prdm10 knockout mouse, EIF3B (PMID 32681107 / PMC7368010)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7368010/)
- [Li SY et al., Pediatr Hematol Oncol 2021 — first paediatric case (PMID 33792506)](https://pubmed.ncbi.nlm.nih.gov/33792506/)
- [Ding et al., World J Clin Cases 2021 — 4 cases, imaging (PMID 33969057)](https://doi.org/10.12998/wjcc.v9.i12.2739)
- [Perret et al., Histopathology 2021 — 20 cases, aCGH/exome (PMID 34121219)](https://pubmed.ncbi.nlm.nih.gov/34121219/)
- [Puls et al., Mod Pathol 2022 — CADM3, 43 tumours + 226 mimics (PMID 34969957)](https://www.nature.com/articles/s41379-021-00991-8)
- [Anderson et al., Am J Surg Pathol 2022 — 59 cases (PMID 35713642)](https://portal.research.lu.se/en/publications/superficial-cd34-positive-fibroblastic-tumor-a-clinicopathologic-/)
- [AJCP 2023 — recurrent PRDM10 fusions, 10 cases, breakpoints (PMID 36812381)](https://academic.oup.com/ajcp/article/159/4/367/7051170)
- [Sugita et al., Med Mol Morphol 2023 — SynCAM3 and cyclin D1 (PMID 36344703)](https://pubmed.ncbi.nlm.nih.gov/36344703/)
- [Bruce-Brand et al., Int J Surg Pathol 2023 — myxoid stroma (PMID 36221951)](https://pubmed.ncbi.nlm.nih.gov/36221951/)
- [Salah et al., J Cutan Pathol 2023 — recurrent SCPFT (PMID 36107756)](https://pubmed.ncbi.nlm.nih.gov/36107756/)
- [Rekhi, Cytopathology 2023 — FNA cytology (PMID 36151940)](https://pubmed.ncbi.nlm.nih.gov/36151940/)
- [Yim et al., Ann Dermatol 2023 — two Korean cases (PMID 37853859)](https://pubmed.ncbi.nlm.nih.gov/37853859/)
- [Shaker et al., Cureus 2023 — review (PMID 38021590 / PMC10676761)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10676761/)
- [Zafar et al., Cureus 2023 — case series + review (PMID 38073992 / PMC10705819)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10705819/)
- [Perret & Hostein, Surg Pathol Clin 2024 — review (PMID 38278599)](https://pubmed.ncbi.nlm.nih.gov/38278599/)
- [Wakefield et al., Histopathology 2024 — atypical FH overlap (PMID 39044682)](https://pubmed.ncbi.nlm.nih.gov/39044682/)
- [Kalmykova et al., Virchows Arch 2024 — WHO skin 5th ed (PMID 39264472)](https://pubmed.ncbi.nlm.nih.gov/39264472/)
- [Wang & Mandavilli, J Cutan Pathol 2025 — adolescent case (PMID 39639427)](https://pubmed.ncbi.nlm.nih.gov/39639427/)
- [Das et al., Indian J Surg Oncol 2025 — 5 cases (PMID 40114902)](https://pubmed.ncbi.nlm.nih.gov/40114902/)
- [Wangsiricharoen & Yu, Virchows Arch 2025 — locoregional/rib metastasis (PMID 41114795)](https://link.springer.com/article/10.1007/s00428-025-04313-0)
- [Aksin et al., Med Mol Morphol 2026 — PRDM10 IHC vs FISH (PMID 40560238)](https://pubmed.ncbi.nlm.nih.gov/40560238/)
- [Das et al., J Clin Pathol 2026 — systematic review, 190 patients (PMID 41965262)](https://pubmed.ncbi.nlm.nih.gov/41965262/)
- [Cloutier et al., Histopathology 2026 — NTRK3 in plaque-like CD34+ dermal fibroma (PMID 41755369)](https://pubmed.ncbi.nlm.nih.gov/41755369/)
- [Davis & Samiei, Mod Pathol 2026 (PMID 41759784)](https://pubmed.ncbi.nlm.nih.gov/41759784/)
- [Choi, J Pathol Transl Med 2026 — WHO skin 5th ed (PMID 41820009)](https://pubmed.ncbi.nlm.nih.gov/41820009/)
- [van de Beek et al., Hum Mol Genet 2023 — germline PRDM10 / FLCN disorder](https://academic.oup.com/hmg/article/32/7/1223/6849546)

**Databases and ontologies**
- [HGNC REST — PRDM10, MED12, CITED2, CADM3, CD34](https://rest.genenames.org/fetch/symbol/PRDM10)
- [UniProt Q9NQV6 — PRDM10 protein, domains, GO terms](https://rest.uniprot.org/uniprotkb/Q9NQV6.txt)
- [EMBL-EBI OLS4 — NCIT, SNOMED, MONDO, UBERON, HPO, CL term lookups](https://www.ebi.ac.uk/ols4/)
- [NCBI E-utilities — PubMed record retrieval](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/)
- [Radiopaedia — superficial CD34-positive fibroblastic tumour (imaging; secondary source)](https://radiopaedia.org/articles/superficial-cd34-positive-fibroblastic-tumour?lang=gb)
- [PathologyOutlines — superficial CD34+ fibroblastic tumor (ICD-O/ICD-11 codes; accessed via search index, direct fetch blocked)](https://www.pathologyoutlines.com/topic/softtissuesuperficialcd34fibro.html)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 48 |
| Resolved | 48 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 48 |
| On topic | 25 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:38073992` *(abstract only)*: "lipoblast-like cells"
  - Text part not found as substring: 'lipoblast-like cells' (note: only abstract available for PMID:38073992, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 31 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 7 |
| Terms whose name was checked | 2 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCIT:C177324` (8 mentions) - the report calls it "manifests as a slow-growing, painless mass of the superficial soft tissues."* Zafar et al", "abundant, eosinophilic, granular to glassy cytoplasm", "Prognostic summary"; NCIT calls it **Superficial CD34-Positive Fibroblastic Tumor**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCIT:C177324` - called "manifests as a slow-growing, painless mass of the superficial soft tissues."* Zafar et al", "abundant, eosinophilic, granular to glassy cytoplasm", "Prognostic summary"

### Terms the ontology service could not be reached for

2 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `SNOMED:1292998000` (2 mentions)
- `SNOMED:1292997005` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `UMLS`, `MEDGENCUI`.
