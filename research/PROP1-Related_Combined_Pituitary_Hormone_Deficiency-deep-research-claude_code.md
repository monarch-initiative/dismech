---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T13:36:13.927883'
end_time: '2026-12-26T13:43:19.072195'
duration_seconds: 425.14
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: PROP1-Related Combined Pituitary Hormone Deficiency
  mondo_id: MONDO:0009878
  category: Mendelian
  causal_genes: PROP1
  omim_id: OMIM:262600
  synonyms: PROP1 combined pituitary hormone deficiencies, genetic form; combined
    pituitary hormone deficiencies, genetic form caused by mutation in PROP1; pituitary
    hormone deficiency, combined, type 2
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
  web_search_requests: 6
  num_turns: 2
  total_cost_usd: 1.4336541700000003
  session_id: 98e1c97a-3d05-404a-968e-7478e026e25b
  stop_reason: end_turn
  tool_calls: 118
  retrieval_calls: 118
  assistant_text_blocks: 10
citation_count: 12
reference_validation:
  total_references: 25
  verified: 25
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 10
  relevance_assessed: 25
  on_topic: 20
  validator_version: 0.8.0
term_validation:
  total_terms: 58
  verified: 56
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 52
  labels_matching: 43
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: NCIT:C2565
    reported_labels:
    - Growth Hormone Replacement Therapy
    ontology_label: Thyroid Extract
  labels_variant: 8
  not_configured: 1
  not_configured_terms:
  - MGI:1856842
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** PROP1-Related Combined Pituitary Hormone Deficiency
- **MONDO ID:** MONDO:0009878 (if available)
- **Causal gene(s):** PROP1
- **OMIM:** OMIM:262600
- **Synonyms:** PROP1 combined pituitary hormone deficiencies, genetic form; combined pituitary hormone deficiencies, genetic form caused by mutation in PROP1; pituitary hormone deficiency, combined, type 2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **PROP1-Related Combined Pituitary Hormone Deficiency** covering all of the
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

I'm gathering sources. PubMed, OMIM and Orphanet are blocking automated fetches, so I'm trying Europe PMC instead.

I'll run the OLS4 searches in parallel batches, starting with MONDO and HP.

The HP, MONDO and HGNC searches are back. Next are the GO, CL, UBERON, CHEBI, NCIT and NCBITaxon searches.

The PROP1 review fetch timed out, which is worth one retry. The two search queries returned results.

All requested OLS4 searches and the HGNC lookups returned results. Several requested terms do not exist under the wording given, so I've reported the top hit and the exact-synonym match where one exists. Labels are verbatim from the API. Where the top hit did not match the term, that's noted.

**MONDO**

| Query | obo_id | Exact label | Notes |
|---|---|---|---|
| MONDO:0009878 | MONDO:0009878 | pituitary hormone deficiency, combined, 2 | Does not match "combined pituitary hormone deficiencies, genetic form" |
| "combined pituitary hormone deficiencies, genetic form" | MONDO:0013099 | combined pituitary hormone deficiencies, genetic form | Top hit (numFound 4). Its label matches the wording you gave. |

**HP**

| Query | obo_id | Exact label | Notes |
|---|---|---|---|
| Growth hormone deficiency | HP:0034323 | Reduced circulating growth hormone concentration | "Growth hormone deficiency" is an exact synonym here. Top hit is HP:0000824 "Decreased response to growth hormone stimulation test". |
| Combined pituitary hormone deficiency | none | (numFound 0) | No HP match |
| Short stature | HP:0004322 | Short stature | Exact |
| Central hypothyroidism | HP:0011787 | Central hypothyroidism | Exact |
| Hypogonadotropic hypogonadism | HP:0000044 | Hypogonadotropic hypogonadism | Exact |
| Delayed puberty | HP:0000823 | Delayed puberty | Exact |
| Micropenis | HP:0000054 | Micropenis | Exact |
| Cryptorchidism | HP:0000028 | Cryptorchidism | Exact |
| Adrenocorticotropic hormone deficiency | HP:0011748 | Adrenocorticotropic hormone deficiency | Exact |
| Hypoprolactinemia | none | (numFound 0) | No HP match |
| Pituitary hypoplasia | HP:0010627 | Anterior pituitary hypoplasia | Top hit is HP:0010538 "Small sella turcica". HP:0010627 is the closest pituitary-specific term. |
| Enlarged pituitary gland | HP:0012505 | Enlarged pituitary gland | Exact |
| Hypoglycemia | HP:0001943 | Hypoglycemia | Exact |
| Prolonged neonatal jaundice | HP:0006579 | Prolonged neonatal jaundice | Exact |
| Autosomal recessive inheritance | HP:0000007 | Autosomal recessive inheritance | Exact |
| Delayed skeletal maturation | HP:0002750 | Delayed skeletal maturation | Exact |
| Infertility | HP:0000789 | Infertility | Exact |
| Primary amenorrhea | HP:0000786 | Primary amenorrhea | Exact |

**GO**

| Query | obo_id | Exact label |
|---|---|---|
| pituitary gland development | GO:0021983 | pituitary gland development |
| adenohypophysis development | GO:0021984 | adenohypophysis development |
| DNA-binding transcription factor activity, RNA polymerase II-specific | GO:0000981 | DNA-binding transcription factor activity, RNA polymerase II-specific |
| nucleus | GO:0005634 | nucleus |
| somatotropin secreting cell differentiation | GO:0060126 | somatotropin secreting cell differentiation |
| thyroid-stimulating hormone-secreting cell differentiation | GO:0060129 | thyroid-stimulating hormone-secreting cell differentiation |
| epithelial to mesenchymal transition | GO:0001837 | epithelial to mesenchymal transition |
| positive regulation of transcription by RNA polymerase II | GO:0045944 | positive regulation of transcription by RNA polymerase II |

**CL**

| Query | obo_id | Exact label | Notes |
|---|---|---|---|
| somatotroph | CL:0002312 | somatotroph | Exact |
| thyrotroph | CL:0000476 | thyrotroph | Exact |
| gonadotroph | CL:0000437 | gonadtroph | Label is spelled this way in OLS. "gonadotroph" is an exact synonym. |
| lactotroph | CL:0002311 | mammotroph | "lactotroph" is an exact synonym. |
| corticotroph | CL:0002309 | corticotroph | Exact |
| pituitary stem cell | CL:0000642 | folliculostellate cell | Only hit. No "pituitary stem cell" label. |

**UBERON**

| Query | obo_id | Exact label |
|---|---|---|
| adenohypophysis | UBERON:0002196 | adenohypophysis |
| pituitary gland | UBERON:0000007 | pituitary gland |
| Rathke's pouch | UBERON:0005356 | Rathke's pouch |
| hypothalamus | UBERON:0001898 | hypothalamus |

**CHEBI**

| Query | obo_id | Exact label | Notes |
|---|---|---|---|
| somatropin | CHEBI:749556 | somatropin | Exact |
| levothyroxine | CHEBI:6446 | levothyroxine sodium anhydrous | "levothyroxine" is not an exact label. CHEBI:18332 "L-thyroxine" lists it as a related synonym. |
| hydrocortisone | CHEBI:17650 | cortisol | "hydrocortisone" is a related synonym. |
| testosterone | CHEBI:17347 | testosterone | Exact |
| estradiol | CHEBI:23965 | estradiol | Exact |

**NCIT**

| Query | obo_id | Exact label | Notes |
|---|---|---|---|
| Growth Hormone Replacement Therapy | NCIT:C2565 | Thyroid Extract | Not a match |
| Somatropin | NCIT:C837 | Somatropin | Exact |
| Levothyroxine | NCIT:C62080 | Levothyroxine | Exact |
| Hydrocortisone | NCIT:C1819 | Hydrocortisone Sodium Succinate | Top hit is NCIT:C186766 "Hydrocortisone/Ketoconazole Regimen". No plain "Hydrocortisone" label. |
| Testosterone | NCIT:C2299 | Testosterone | Exact |
| Genetic Counseling | NCIT:C15240 | Genetic Counseling | Exact |
| Hormone Replacement Therapy | NCIT:C15599 | Hormone Replacement Therapy | Exact |

**NCBITaxon**

| Query | obo_id | Exact label |
|---|---|---|
| Homo sapiens | NCBITaxon:9606 | Homo sapiens |
| Mus musculus | NCBITaxon:10090 | Mus musculus |
| Danio rerio | NCBITaxon:7955 | Danio rerio |
| Canis lupus familiaris | NCBITaxon:9615 | Canis lupus familiaris |

**HGNC (PROP1)**

- OLS4 hgnc search: obo_id `hgnc:9455`, label `PROP1`.
- genenames.org REST (fetched as XML, not JSON): HGNC:9455, symbol PROP1, name "PROP paired-like homeobox 1", entrez_id 5626, location 5q35.3, locus_type "gene with protein product".

Fetched URLs: the OLS4 `/api/search` endpoint for each term above (ontologies mondo, hp, go, cl, uberon, chebi, ncit, ncbitaxon, hgnc), and https://rest.genenames.org/fetch/symbol/PROP1.

The ontology lookups are back. I'm waiting on the full-text review extraction before writing the report.

Still waiting on the full-text review extraction. I'll write the report once it arrives.

I could not read the Correa et al. 2019 review. Both attempts at https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10522137/fullTextXML timed out ("No data for 30s"). That is the one retry allowed for a timeout, so I stopped. Nothing from the review is reported below, and I have not filled those items from memory. Sending the same URL again later may work if the network recovers.

**1. Dusatkova multicentre PROP1 study (found)**
- PMID 26059845. Dusatkova P et al., Eur J Hum Genet 2016;24:415-420. Title: "Genesis of two most prevalent PROP1 gene variants causing combined pituitary hormone deficiency in 21 populations."
- Abstract fragments:
  - Founder/ancestry: "We demonstrated the ancestral origin of both variants"
  - Founder conclusion: "the most frequent variants in the PROP1 gene are not a consequence of variant hot spots"
  - Haplotype age: "arising ~101 generations ago (confidence interval 90.1-116.4)" (c.301_302delAG, 0.2 Mb haplotype)
- Other abstract numbers: 237 CPHD patients plus 15 relatives from 21 countries. Iberian patients carried a different c.301_302delAG haplotype, estimated at 23.3 generations ago. The c.150delA variant, on a ~0.3 Mb haplotype, was estimated at 43.7 generations ago.

**2. Olson 2006 Cell query (not found)**
- The query returned 16 hits, and the top 3 were unrelated: a 2025 single-cell co-expression paper, a 2021 WNT review, and a 2020 prostate cancer paper. Olson 2006 was not among them, so I have no PMID or fragment for it. A narrower query could be tried if you want it.

**3. Related PROP1 papers from the same search (for the other items you asked about)**
- PMID 24178788 (Navardauskaite et al., J Clin Endocrinol Metab 2014, Lithuania). Abstract: "High prevalence of PROP1 defects in Lithuania is due to 296delGA mutation, suggesting a founder effect."
  - 47 of 67 patients (70.1%) had biallelic PROP1 mutations, 46 of them homozygous for 296delGA.
  - Population prevalence was 15.8 per million.
  - Deficiency onset (median age): GH and TSH in 44/44 at 5.5 and 5.6 years; ACTH in 19/44 at 13.1 years; FSH/LH in 22/44 at 15.0 years.
  - Testicular retention in 31% of boys.
  - GH at about 0.027 mg/kg/day gave final height SD scores of -0.98±1.77 in 17 patients.
- PMID 28356564 (Bertko et al., J Hum Genet 2017). Deletions: a homozygous 15.9 kb deletion including all of PROP1 was found in three families, with a shared 350 kb haplotype and a suggested common ancestor in Kurdish patients.

**Read URLs**
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=AUTH:%22Dusatkova%20P%22%20AND%20PROP1&format=json&resultType=core&pageSize=5
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PROP1%20AND%20beta-catenin%20AND%20Olson&format=json&resultType=core&pageSize=3

# PROP1-related combined pituitary hormone deficiency (CPHD2): research report

**What this covers:** the disease is identified as MONDO:0009878 / OMIM #262600. It is caused by biallelic pathogenic variants in **PROP1** (HGNC:9455), the gene for the PROP paired-like homeobox 1 transcription factor at 5q35.3. A similarly named group entry, MONDO:0013099 (combined pituitary hormone deficiencies, genetic form), covers CPHD from all genes and is not the subject here.

**Sources and limits:**
- PubMed, NCBI Bookshelf (GeneReviews full text), OMIM.org and Orphanet all blocked automated access.
- Evidence comes instead from:
  - Europe PMC abstract records, which give the PMIDs;
  - a public mirror of OMIM #262600 (entry last edited 2024);
  - MedlinePlus Genetics;
  - the EBI OLS4 and HGNC REST services, which were used to check every ontology ID and label given below.
- Abstract quotes are short fragments. They were capped in length during retrieval.
- Some items could not be retrieved:
  - the full text of the 2019 Correa et al. review (it timed out);
  - the OMIM #601538 gene entry;
  - the Orphanet number and ICD codes;
  - gnomAD and ClinVar data.
- Each section says where a figure is missing rather than filling it from memory.

---

## 1. Disease information

**Overview.** PROP1-related CPHD is an autosomal recessive form of congenital hypopituitarism.
- It combines growth hormone (GH) deficiency with deficiency of thyroid-stimulating hormone (TSH), the gonadotropins (LH/FSH) and prolactin. Many patients later lose ACTH as well.
- The GeneReviews chapter (Carvalho LR … Mendonca BB; first posted 2000 Dec 7, updated 2022 Feb 24; PMID 20301521; NBK1347) describes it this way:
  - "Most affected individuals are ascertained because of short stature during childhood."
  - "ACTH deficiency is less common and, when present, usually occurs in adolescence or adulthood."
  - "Hypothyroidism is usually mild."
- MedlinePlus Genetics (updated 2025-05-07) says: "PROP1 gene variants are the most common genetic cause of congenital combined pituitary hormone deficiency."
- The 2019 review by Correa et al. (PMID 31090814) says: "Bi-allelic PROP1 mutations are currently the most frequently recognized genetic cause of CPHD worldwide."

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| MONDO | MONDO:0009878 (pituitary hormone deficiency, combined, 2) | Checked in OLS |
| Parent grouping | MONDO:0013099 (combined pituitary hormone deficiencies, genetic form) | Checked in OLS |
| OMIM phenotype | #262600, "PITUITARY HORMONE DEFICIENCY, COMBINED, 2; CPHD2" | Checked via OMIM mirror |
| OMIM gene | *601538 (PROP1) | Number confirmed; entry content not retrieved |
| HGNC | HGNC:9455, PROP1, "PROP paired-like homeobox 1" | Checked via HGNC REST |
| NCBI Gene | 5626 | Checked via HGNC REST |
| GeneReviews | NBK1347 / PMID 20301521 | Checked |
| Orphanet, ICD-10/11, MeSH | Not retrieved | Orphanet page was behind a verification wall |

**Synonyms:**
- CPHD2; combined pituitary hormone deficiency type 2;
- PROP1-related CPHD; PROP1 combined pituitary hormone deficiencies, genetic form;
- panhypopituitarism (from MedlinePlus).

The OMIM clinical synopsis also lists older names: "ateliotic dwarfism with hypogonadism", "pituitary dwarfism III" and "Hanhart dwarfism". These were seen only in a summary of the OMIM mirror and were not confirmed word for word.

**Source type:** the information is aggregated at disease level from case series, cohorts and curated resources, not from individual EHR data.

## 2. Etiology

**Cause.** Inactivating (loss-of-function) variants in both copies of PROP1, either homozygous or compound heterozygous.
- Wu et al. 1998 (PMID 9462743): "identified four CPHD families with homozygosity or compound heterozygosity for inactivating mutations of PROP1."

**Genetic risk factors**
- **Parental consanguinity.** Fluck et al. 1998 (via OMIM) described "2 apparently unrelated consanguineous CPHD families" homozygous for p.R120C.
- **Founder alleles.** Some populations carry founder variants, which raises the chance that both parents are carriers (see Section 9):
  - c.301_302delAG (also written 296delGA);
  - c.150delA;
  - p.Arg73Cys in Tunisia;
  - a 15.9 kb whole-gene deletion in Kurdish families.

**Environmental risk factors:** none. This is a monogenic disease.

**Protective factors / gene–environment interactions:** none documented. Severity and age of onset vary even among siblings with the same genotype (Fluck 1998, via OMIM). Vallette-Kasic et al. 2001 (via OMIM) found "no correlation between phenotype and genotype". This points to unidentified modifiers, but no specific modifier gene has been established in the retrieved sources.

## 3. Phenotypes

| Phenotype | HPO | Type | Onset / course | Frequency (source) |
|---|---|---|---|---|
| GH deficiency | HP:0034323 (Reduced circulating growth hormone concentration) | Lab | Childhood; permanent | 44/44 (100%), median age at onset 5.5 y (Lithuania, PMID 24178788) |
| Short stature / growth failure | HP:0004322 (Short stature) | Sign | Presented at mean 4.9 ± 0.8 y (Böttner 2004, via OMIM) | Nearly universal |
| Central hypothyroidism | HP:0011787 (Central hypothyroidism) | Lab | Childhood; usually mild | 44/44, median 5.6 y (PMID 24178788) |
| Hypogonadotropic hypogonadism; no or arrested puberty | HP:0000044 (Hypogonadotropic hypogonadism); HP:0000823 (Delayed puberty); HP:0000786 (Primary amenorrhea) | Lab/sign | Adolescence; sometimes partial puberty followed by loss of function | 22/44 diagnosed at median 15.0 y in Lithuania (PMID 24178788); patients "do not enter puberty spontaneously" (PMID 9462743); "spontaneously initiated in only 2 females" (Reynaud 2004, via OMIM) |
| Cryptorchidism | HP:0000028 (Cryptorchidism) | Sign | Congenital | 31% of boys (PMID 24178788) |
| Micropenis | HP:0000054 (Micropenis) | Sign | Congenital/infancy | Treated with testosterone courses (GeneReviews); frequency not retrieved |
| Prolactin deficiency | No HPO match found ("Hypoprolactinemia" returned nothing) | Lab | Childhood/adult | Reported in the Riepe 2001 siblings (via OMIM); frequency not retrieved |
| ACTH deficiency / secondary adrenal insufficiency | HP:0011748 (Adrenocorticotropic hormone deficiency) | Lab | Late and progressive: adolescence or adulthood | 19/44 (43%), median 13.1 y (PMID 24178788); "All patients developed at least partial adrenal insufficiency", hydrocortisone started at mean 18.4 y (Böttner 2004, via OMIM) |
| Enlarged pituitary, which may regress | HP:0012505 (Enlarged pituitary gland) | Imaging | Childhood, fluctuating | 5/15 enlarged, 3 of these regressed spontaneously (Voutetakis 2004, via OMIM) |
| Small or hypoplastic anterior pituitary | HP:0010627 (Anterior pituitary hypoplasia) | Imaging | Often follows earlier enlargement | 7/15 small, 3/15 normal (Voutetakis 2004, via OMIM) |
| Delayed bone age | HP:0002750 (Delayed skeletal maturation) | Imaging | Childhood | Listed in the OMIM synopsis |
| Infertility | HP:0000789 (Infertility) | Clinical | Adult | Can be treated with gonadotropins (GeneReviews) |
| Hypoglycemia; prolonged neonatal jaundice | HP:0001943 (Hypoglycemia); HP:0006579 (Prolonged neonatal jaundice) | Sign | Neonatal/infancy | Possible features of congenital hypopituitarism; PROP1-specific frequencies **not retrieved** |

**Inheritance term:** HP:0000007 (Autosomal recessive inheritance).

**Quality of life:** no PROP1-specific EQ-5D or SF-36 data were retrieved. The main burdens are:
- short stature when untreated;
- absent puberty and infertility;
- daily or weekly injections;
- the life-threatening risk of adrenal crisis once ACTH deficiency appears.

## 4. Genetic and molecular information

**Gene:** PROP1, HGNC:9455, at 5q35.3, NCBI Gene 5626. It encodes "a novel, tissue-specific, paired-like homeodomain transcription factor, termed Prophet of Pit-1" (Sornson 1996, PMID 8934515).

**Variants.** The 2019 review curated the published PROP1 variants: "29 were pathogenic, 2 were likely pathogenic, and 2 were of unknown significance" (PMID 31090814).

| Variant | Type | Key evidence |
|---|---|---|
| c.301_302delAG (p.Leu102CysfsTer8); also called 296delGA / 301-302delAG | Frameshift; most common | "55% (11 of 20) of PROP1 alleles have the 301-302delAG deletion in familial CPHD cases", but "only 12% (5 of 42)" in sporadic cases (Cogan 1998, PMID 9745452). Homozygous in 5 sporadic Turkish patients (PMID 31948187). |
| c.150delA (149delGA) | Frameshift; second most common | Founder haplotype of ~0.3 Mb, about 43.7 generations old (Dusatkova 2016, PMID 26059845) |
| p.Arg120Cys (R120C) | Missense in the homeodomain | Two consanguineous families (Fluck 1998, via OMIM) |
| p.Arg73Cys | Missense | "the common p.Arg73Cys mutation in seven patients from four unrelated pedigrees" (Tunisia, PMID 36556141) |
| c.340C>T | Nonsense (novel) | One sporadic Tunisian case (PMID 36556141) |
| 13-bp deletion | Frameshift, predicted null | Agarwal 2000 (via OMIM) |
| 15.9 kb whole-gene deletion | Structural (CNV) | Homozygous in 3 families sharing a 350 kb haplotype, suggesting a common Kurdish ancestor (Bertko 2017, PMID 28356564) |

**Other variant properties:**
- All variants are germline. There is no somatic role.
- All are loss of function. No dominant-negative or gain-of-function mechanism is established in the retrieved sources, and heterozygous carriers are asymptomatic (GeneReviews).
- gnomAD population allele frequencies and ClinVar classifications were **not retrieved**.
- Vallette-Kasic 2001 (via OMIM) found that the variants cluster in exon 2.

**Modifier genes and epigenetics:** none established in the retrieved literature.

**Chromosomal abnormalities:** no recurrent aneuploidy or translocation is involved. Whole-gene deletions are the only structural lesions documented (PMID 28356564).

## 5. Environmental information

There are no known environmental, lifestyle or infectious causes or triggers, so this section does not apply. Stress and illness matter only as triggers of adrenal crisis in patients who already have ACTH deficiency (see Section 11).

## 6. Mechanism and pathophysiology

**Causal chain**

1. **Initiating lesion:** biallelic PROP1 loss-of-function variants (frameshift, missense in the homeodomain, or whole-gene deletion) **lead to** absence of functional PROP1 transcription factor in the embryonic pituitary primordium (Rathke's pouch). This is shown in humans and mice (PMIDs 9462743, 8934515).
2. **Loss of the stem-cell programme.** Without PROP1, pituitary stem cells fail to undergo an epithelial-to-mesenchymal transition (EMT)-like process. This **results in** failure of progenitors to leave the stem-cell niche and differentiate. In mice, "PROP1 is essential for stimulating stem cells to undergo an epithelial to mesenchymal transition-like process"; "Zeb2 activation appears to be a key step in the EMT process" (Pérez Millán 2016, PMID 27351100). PROP1 is "necessary to establish the stem cell pool" (Cheung 2017 review, PMID 27650955). This step is demonstrated in mice and inferred in humans.
3. **Transcriptional switch fails.** PROP1 normally represses *Hesx1* and activates *Pou1f1* (PIT1) (PMID 27351100). Its loss **leads to** failure to switch on PIT1. Sornson 1996 (PMID 8934515) states: "The df phenotype results from an apparent failure of initial determination of the Pit-1 lineage."
4. **The mechanism then branches:**
   - **4a. PIT1-dependent lineages.** No PIT1 **results in** hypoplasia or absence of somatotrophs, thyrotrophs and lactotrophs. This causes GH, TSH and prolactin deficiency, which in turn **lead to** growth failure, central hypothyroidism and low prolactin.
   - **4b. Gonadotrophs.** PROP1 deficiency also impairs gonadotroph function. Wu 1998 (PMID 9462743) found that patients "cannot produce LH and FSH at a sufficient level and do not enter puberty spontaneously". This **leads to** hypogonadotropic hypogonadism, cryptorchidism and micropenis. The exact mechanism (development versus maintenance) is not fully resolved in the retrieved sources.
   - **4c. Corticotrophs (indirect).** Corticotrophs do not depend on PIT1. In aged Prop1-mutant mice, "Circulating ACTH and corticosterone levels are elevated" (Nasonkin 2011, PMID 22145038), so ACTH production is preserved in the mouse. The late, progressive ACTH deficiency seen in humans is therefore probably secondary, for example from progressive loss of pituitary cells or gland involution. This is inferred, not demonstrated.
5. **Pituitary morphology.** Progenitors that fail to differentiate are thought to accumulate. This **leads to** transient enlargement of the gland in childhood, which is followed by involution and hypoplasia (Voutetakis 2006, PMID 16794371: "Pituitary enlargement followed by regression and subnormal pituitary size has been documented"). The progenitor-accumulation step is inferred from the mouse stem-cell data.
6. **Clinical result:** hormone deficiencies that evolve over time, roughly GH and TSH first, then gonadotropins, then ACTH (GeneReviews; PMID 24178788).

**Ontology terms**

| Category | Terms |
|---|---|
| GO | GO:0021983 (pituitary gland development); GO:0021984 (adenohypophysis development); GO:0001837 (epithelial to mesenchymal transition); GO:0060126 (somatotropin secreting cell differentiation); GO:0060129 (thyroid-stimulating hormone-secreting cell differentiation); GO:0000981 (DNA-binding transcription factor activity, RNA polymerase II-specific); GO:0045944 (positive regulation of transcription by RNA polymerase II) |
| CL | CL:0002312 (somatotroph); CL:0000476 (thyrotroph); CL:0002311 (mammotroph), i.e. lactotroph; CL:0000437 (gonadtroph), label spelled this way in CL; CL:0002309 (corticotroph). CL has no specific "pituitary stem cell" term. |

**Not available:** metabolic, immune, proteomic, metabolomic, spatial and CRISPR-screen data specific to PROP1-CPHD were not found. Pituitary single-cell studies exist, but none were retrieved.

## 7. Anatomical structures affected

- **Primary organ:**
  - UBERON:0000007 (pituitary gland), specifically UBERON:0002196 (adenohypophysis);
  - developmental origin: UBERON:0005356 (Rathke's pouch).
- **Secondary effects:** downstream endocrine organs (thyroid, gonads, adrenal cortex) and the growth plate. These are affected functionally, through hormone deficiency, and are structurally normal.
- **Body system:** endocrine.
- **Cells:** see the CL terms in Section 6.
- **Subcellular:** PROP1 acts in GO:0005634 (nucleus) as a transcription factor.
- **Not involved:** UBERON:0001898 (hypothalamus). This separates PROP1-CPHD from hypothalamic causes.
- **Lateralization:** not applicable (midline organ).

## 8. Temporal development

**Onset**
- Present from birth, but usually diagnosed in childhood. Böttner 2004 (via OMIM) reported growth failure at a mean of 4.9 ± 0.8 years.
- Onset of each deficiency is insidious.

**Progression**
- The condition is **progressive and evolving**, and lifelong.
- In Lithuania (PMID 24178788), median age at onset was:

| Deficiency | Median age at onset |
|---|---|
| GH | 5.5 y |
| TSH | 5.6 y |
| ACTH | 13.1 y |
| FSH/LH | 15.0 y |

- The 2019 review notes that "some patients develop late ACTH deficiency" (PMID 31090814).
- Pituitary size fluctuates over years (PMID 16794371).

**Remission:** none. Pituitary enlargement may regress, but hormone function does not recover.

**Critical periods**
- Early GH treatment during childhood determines final height.
- Testosterone in infancy is used for micropenis.
- Induction of puberty is timed in adolescence.
- Ongoing surveillance for adrenal insufficiency is needed into adulthood.

## 9. Inheritance and population

**Inheritance:** autosomal recessive. Wu 1998 described it as "consistent with autosomal recessive inheritance" (via OMIM). For parents who are both carriers, each sibling has a 25% chance of being affected, a 50% chance of being a carrier and a 25% chance of being neither (GeneReviews, PMID 20301521).

**Penetrance and expressivity:** penetrance appears complete for biallelic null variants. Expressivity varies, both in which hormones are lost and in timing, even within families (Fluck 1998; Vallette-Kasic 2001, via OMIM). No anticipation and no germline mosaicism have been reported.

**Epidemiology**

| Measure | Figure | Source |
|---|---|---|
| Congenital CPHD, all causes | "approximately 1 in 16,000" | MedlinePlus |
| PROP1-related CPHD | Fewer than 1:30,000 | GeneReviews summary, as reported in a search result; not read in the chapter itself |
| PROP1 deficiency, Lithuania | 15.8 per million; 70.1% of CPHD patients (47/67) had biallelic PROP1 variants, 46 homozygous for 296delGA | PMID 24178788 |
| Share of PROP1 variants | 55% of alleles in familial CPHD vs 12% in sporadic CPHD | PMID 9745452 |

Correa et al. 2019 also report geographic variation, but their figures were not retrieved.

**Founder effects**
- Dusatkova 2016 (PMID 26059845) studied 237 patients from 21 countries. They "demonstrated the ancestral origin of both variants", which "are not a consequence of variant hot spots".
  - c.301_302delAG arose "~101 generations ago (confidence interval 90.1-116.4)". A separate Iberian haplotype is about 23.3 generations old.
  - c.150delA is about 43.7 generations old.
- MedlinePlus: PROP1 variants are "more common in individuals with ancestors from Eastern Europe or the Iberian Peninsula."
- Other founder alleles: p.Arg73Cys in Tunisia (PMID 36556141); the whole-gene deletion in Kurdish families (PMID 28356564).

**Carrier frequency** (gnomAD) was not retrieved. **Sex ratio** is expected to be 1:1 for an autosomal recessive condition; no registry data were found.

## 10. Diagnostics

**Laboratory tests**
- GH stimulation testing and IGF-1.
- Free T4 with an inappropriately low or normal TSH, i.e. central hypothyroidism.
- LH, FSH, testosterone or estradiol at the age of puberty.
- Prolactin.
- Morning cortisol and ACTH, plus dynamic testing.
- Bone age.

**Imaging:** pituitary MRI shows hypoplasia or enlargement, and the size can change over time. There is no ectopic posterior pituitary or stalk interruption, which separates PROP1 disease from pituitary stalk interruption syndrome (PMID 40539145 describes PSIS as a differential).

**Genetic testing**
- Diagnosis requires "biallelic pathogenic variants in PROP1" (GeneReviews).
- Approach: targeted testing for founder variants, or sequencing of PROP1 alone, or a hypopituitarism panel (PROP1, POU1F1, HESX1, LHX3, LHX4, GLI2, and others), or exome sequencing.
- Diagnostic yield in modern cohorts is modest:
  - Plachy 2024 (PMID 39078873): "Genetic etiology was confirmed in 7/34 (21%) children", with variants in GLI2, PROP1, POU1F1 and other genes.
  - Lee 2024 (PMID 39778407), a Korean cohort: diagnostic yield 19.2%, with no PROP1 cases.
- Copy-number analysis (MLPA, microarray, or CNV calling from exome data) is needed to detect whole-gene deletions (PMID 28356564).
- Karyotype, FISH, mitochondrial and repeat-expansion testing are not applicable.

**Differential diagnosis**
- POU1F1 deficiency: no gonadotropin or ACTH involvement.
- HESX1, LHX3/LHX4, GLI2, OTX2 and SOX3 defects: often with extra-pituitary features.
- Septo-optic dysplasia.
- Pituitary stalk interruption syndrome.
- Acquired causes: craniopharyngioma or other tumours, cranial irradiation.
- An enlarged pituitary in PROP1 disease can mimic an adenoma (PMID 16794371).

**Screening:** there is no specific newborn screening. Cascade testing of siblings and carrier testing in founder populations are appropriate.

## 11. Outcome and prognosis

**Survival:** life expectancy with full hormone replacement is presumed near normal, but no survival data were retrieved. The main threat to life is undiagnosed adrenal insufficiency (adrenal crisis).

**Height:** treatment with GH at about 0.027 mg/kg/day gave final height SDS of −0.98 ± 1.77 (n = 17; PMID 24178788). Untreated height data were not retrieved.

**Complications**
- Late-onset adrenal insufficiency.
- Infertility without gonadotropin treatment.
- Hypercholesterolemia (listed in the OMIM synopsis).
- Reduced bone mass and metabolic effects of untreated hypogonadism (general CPHD knowledge; not retrieved specifically for PROP1).

**Prognostic factors:** age at start of GH, adherence to treatment, and timely detection of ACTH deficiency. No molecular biomarker predicts the course.

## 12. Treatment

| Treatment | Purpose | Ontology terms |
|---|---|---|
| Recombinant GH (daily somatropin); long-acting weekly lonapegsomatropin (FDA approval Aug 2021 for pediatric GHD, based on the phase 3 heiGHt trial in 161 children) | GH deficiency | NCIT:C837 (Somatropin); CHEBI:749556 (somatropin) |
| Levothyroxine | Central hypothyroidism | NCIT:C62080 (Levothyroxine); CHEBI:18332 (L-thyroxine) |
| Hydrocortisone, with stress dosing | ACTH deficiency | NCIT:C1819 (Hydrocortisone Sodium Succinate), the closest NCIT match; CHEBI:17650 (cortisol) |
| Testosterone (infant micropenis; puberty induction and maintenance) or estradiol plus a progestin | Hypogonadism | NCIT:C2299 (Testosterone); CHEBI:17347 (testosterone); CHEBI:23965 (estradiol) |
| Gonadotropins (hCG/FSH) | Fertility | — |
| Overall approach | Hormone replacement and family counselling | NCIT:C15599 (Hormone Replacement Therapy); NCIT:C15240 (Genetic Counseling) |

- **Source for these treatments:** GeneReviews (PMID 20301521). It recommends GH, L-thyroxine, hydrocortisone, testosterone courses for micropenis and gonadotropins for fertility. It also says ACTH and other axes should be reassessed every three to four months.
- **Lonapegsomatropin sources:** FDA bulletin (https://content.govdelivery.com/accounts/USFDA/bulletins/2ee5c60) and Healio (https://www.healio.com/news/endocrinology/20210826/fda-approves-first-onceweekly-injection-for-pediatric-gh-deficiency). Its approval covers GH deficiency in general, not PROP1 disease specifically.
- **Treatment sequencing:** start glucocorticoid replacement before thyroxine when both axes are deficient. This is standard practice; no PROP1-specific citation was retrieved.

**Not applicable or not found:**
- Pharmacogenomics: no PROP1-specific data.
- Gene, cell or RNA therapies: none in development for PROP1, and no PROP1-specific NCT trials were found.
- Surgery: generally not indicated. Pituitary enlargement regresses on its own (Voutetakis 2004, via OMIM), so it should not be operated on as if it were an adenoma.

## 13. Prevention

- **Primary prevention:** genetic counselling (25% recurrence risk for carrier parents), carrier testing for relatives, and prenatal or preimplantation genetic testing once the familial variants are known.
- **Secondary prevention:** early genetic testing of affected children's siblings, before short stature becomes evident.
- **Tertiary prevention:**
  - lifelong monitoring for new deficiencies, especially ACTH;
  - stress-dose steroid education and an emergency card;
  - timely induction of puberty.
- **Not applicable:** vaccination, behavioural measures, public-health measures and environmental interventions.

## 14. Other species and natural disease

- **Orthologs:**
  - Mouse *Prop1*, NCBITaxon:10090 (Mus musculus);
  - Zebrafish *prop1*, NCBITaxon:7955 (Danio rerio).
- **Mouse natural disease:** the Ames dwarf (*Prop1^df*) is a spontaneous recessive mouse mutation. According to MGI, it is a T>C change causing p.S83P in helix 1 of the homeodomain (MGI:1856842; Sornson 1996, PMID 8934515).
- **Mouse longevity:** Ames dwarf mice are a classic longevity model (Brown-Borg 1996, *Nature*, "Dwarf mice and the ageing process", PMID 8900272; no abstract was available).
- **Dogs:** no natural PROP1 disease was found in dogs (NCBITaxon:9615) or other domestic animals. Canine pituitary dwarfism is linked to other genes, for example a POU1F1 intronic variant. No OMIA entry for PROP1 was retrieved.
- **Zoonotic potential:** none.

## 15. Model organisms

| Model | Type | Key findings | Fit to human disease |
|---|---|---|---|
| Ames dwarf *Prop1^df/df* mouse | Spontaneous missense | Pit-1 lineage is not specified, so GH, PRL and TSH are lacking (PMID 8934515) | Reproduces GH/TSH/PRL deficiency and dwarfism |
| *Prop1* knockout mouse (Nasonkin et al.) | Targeted null | "approximately one third … die precipitously between weaning and adulthood"; ACTH and corticosterone are *elevated* in aged mutants (PMID 22145038) | Does **not** reproduce the progressive human ACTH deficiency, a key limitation |
| *Prop1* mutant pituitary stem-cell studies | Mouse | EMT-like defect, Zeb2 dependence (PMID 27351100) | Explains the defect in progenitor exit; relevance to human pituitary size changes is inferred |
| *prop1−/−* zebrafish | Engineered (targeted integration) | "the first prop1-/- zebrafish" (Martinez-Mayer 2026, PMID 42035243) | New model; full phenotype not retrieved |

- **Resources:** MGI lists Prop1 alleles, including Prop1^df (MGI:1856842).
- **Not found:** iPSC-derived or organoid models of human PROP1 disease.

---

### Key references
- 8934515 — Sornson 1996, *Nature*
- 9462743 — Wu 1998, *Nat Genet*
- 9745452 — Cogan 1998, *JCEM*
- 20301521 — GeneReviews, Carvalho et al., updated 2022
- 31090814 — Correa 2019, *Arch Endocrinol Metab*
- 26059845 — Dusatkova 2016, *EJHG*
- 24178788 — Navardauskaite 2014, *JCEM*
- 28356564 — Bertko 2017, *J Hum Genet*
- 36556141 — Moalla 2022, *J Clin Med*
- 31948187 — Bulut 2020, *J Clin Res Pediatr Endocrinol*
- 16794371 — Voutetakis 2006, *J Endocrinol Invest*
- 27351100 — Pérez Millán 2016, *eLife*
- 27650955 — Cheung 2017, *Mol Cell Endocrinol*
- 22145038 — Nasonkin 2011, *PLoS One*
- 8900272 — Brown-Borg 1996, *Nature*
- 39078873 — Plachy 2024, *Endocr Connect*
- 39778407 — Lee 2024, *Ann Pediatr Endocrinol Metab*
- 40539145 — Prusty 2025, *Cureus*
- 42035243 — Martinez-Mayer 2026, *Endocrinology*

Böttner 2004, Riepe 2001, Reynaud 2004, Voutetakis 2004, Fluck 1998, Agarwal 2000 and Vallette-Kasic 2001 are cited from the OMIM #262600 text. Their PMIDs were not retrieved.

### Web sources
- [OMIM #262600 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/262600)
- [MedlinePlus Genetics: combined pituitary hormone deficiency](https://medlineplus.gov/genetics/condition/combined-pituitary-hormone-deficiency)
- [GeneReviews NBK1347](https://www.ncbi.nlm.nih.gov/books/NBK1347/)
- [MGI Prop1^df allele](https://www.informatics.jax.org/allele/MGI:1856842)
- [Correa 2019 review (PMC10522137)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10522137/)
- [FDA bulletin on lonapegsomatropin](https://content.govdelivery.com/accounts/USFDA/bulletins/2ee5c60)
- [Healio report on lonapegsomatropin](https://www.healio.com/news/endocrinology/20210826/fda-approves-first-onceweekly-injection-for-pediatric-gh-deficiency)
- [Wu 1998, *Nature Genetics*](https://www.nature.com/articles/ng0298-147.pdf)
- EBI OLS4 and genenames.org REST APIs (ontology and HGNC checks)

# Addendum to the PROP1-CPHD (MONDO:0009878; gene PROP1, HGNC:9455) report

On a second try I got the full text of the Correa 2019 review (PMID 31090814, PMC10522137). I also found PMIDs for four primary papers that the first report could only cite through OMIM. Two caveats:
- The Böttner and Voutetakis PMIDs came from the review's reference list and were not checked against their own PubMed records. The Flück and Olson PMIDs were checked in Europe PMC.
- The review does not report adult height after GH treatment, so the Lithuanian figure in Section 11 (PMID 24178788) is still the only height data.

## Updates by section

**Section 4 – Protein and variants**
- PROP1 "encodes a 226-amino-acid-paired–like homeodomain transcription factor" (PMID 31090814).
- Missense variants "affect the PROP1 homeodomain, which is crucial for activating POU1F1 expression and pituitary organogenesis."
- The common variant c.301_302delAG "leads to a premature stop codon at residue 110."

**Section 6 – Extra step in the causal chain**
- PROP1 also works through β-catenin. Olson et al. 2006 (*Cell*, PMID 16678101) report "interactions between beta-catenin and a specific homeodomain factor, Prop1, rather than Lef/Tcfs." This shows that switching on the PIT1 lineage needs a WNT/β-catenin–PROP1 complex (mouse evidence).
- Additional GO term, from the earlier OLS lookups: GO:0045944 (positive regulation of transcription by RNA polymerase II).

**Section 3 / 8 – Corrections and additions**
- **ACTH deficiency.** Across the literature, mean age at diagnosis was "25.3 years (range, 7.4–67 years)". In the Brazilian cohort, "Seven patients evolved to ACTH deficiency (mean age at diagnosis, 28 years, range 11.9–52.1 years)" out of 14 (50%), plus one partial case (PMID 31090814). This is later than the Lithuanian median of 13.1 years (PMID 24178788).
- **Puberty varies a lot.** In Flück et al. 1998 (PMID 9768691; two consanguineous families with p.R120C, n = 12): "All of the subjects entered puberty spontaneously." Hypogonadism appeared later. This contrasts with Wu 1998, whose patients "do not enter puberty spontaneously". So HP:0000044 (Hypogonadotropic hypogonadism) can start late and progress, rather than always presenting as absent puberty.
- **Pituitary MRI.** "MRI showed a hypoplastic anterior pituitary in 11" of 14 patients (79%; HP:0010627, Anterior pituitary hypoplasia). The review also says "The anterior lobe … is usually hypoplastic but may be normal or even enlarged." Two patients had imaging that suggested a microadenoma.
- **Progression.** Böttner et al. 2004 (PMID 15472232) is titled "PROP1 mutations cause progressive deterioration of anterior pituitary function."
- **Imaging cohort.** Voutetakis et al. 2004 (PMID 15126542), "Pituitary magnetic resonance imaging in 15 patients with Prop1 gene mutations", is the source of the 7 small / 3 normal / 5 enlarged split.

**Section 9 – Epidemiology**
- Across countries, the share of CPHD caused by PROP1 ranges "0.8–64.8%" (PMID 31090814).
- The founder variant "is especially frequent in Eastern Europe, Portuguese, and Latin American patients."
- In Brazil, 52% (15/29) of index cases with CPHD and a normally placed posterior pituitary carried biallelic PROP1 variants. The split was 6 of 6 familial cases versus 9 of 23 sporadic cases (Madeira 2017, PMID 28734020, as cited in the review). As in Cogan 1998, the yield is much higher in familial cases.

**Section 10 – Who to test first**
- Testing has the highest yield in patients with familial CPHD who have a normally placed posterior pituitary and no stalk interruption on MRI.

## Gaps that remain
- Orphanet number, ICD-10/11 and MeSH codes.
- gnomAD carrier frequencies and ClinVar classifications.
- Measured quality-of-life data specific to PROP1-CPHD.
- Survival data.
- A natural PROP1 disease in any non-mouse animal.

PubMed, OMIM and Orphanet blocked automated access, so these could not be filled.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 25 |
| On topic | 20 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 58 |
| Resolved | 56 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 52 |
| Terms named correctly | 43 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 8 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCIT:C2565` (1 mention) - the report calls it "Growth Hormone Replacement Therapy"; NCIT calls it **Thyroid Extract**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0034323` (2 mentions) - the report calls it "Growth hormone deficiency", "Reduced circulating growth hormone concentration"; HP calls it **Reduced circulating growth hormone concentration**, and lists "Growth hormone deficiency" among its other names
- `HP:0010627` (4 mentions) - the report calls it "Pituitary hypoplasia", "Anterior pituitary hypoplasia"; HP calls it **Anterior pituitary hypoplasia**
- `CL:0000437` (2 mentions) - the report calls it "gonadotroph"; CL calls it **gonadtroph**, and lists "gonadotroph" among its other names
- `CL:0002311` (2 mentions) - the report calls it "lactotroph"; CL calls it **mammotroph**, and lists "lactotroph" among its other names
- `CL:0000642` (1 mention) - the report calls it "pituitary stem cell"; CL calls it **folliculostellate cell**, and lists "pituitary folliculostellate cell" among its other names
- `CHEBI:6446` (1 mention) - the report calls it "levothyroxine"; CHEBI calls it **levothyroxine sodium anhydrous**, and lists "Levothyrox" among its other names
- `CHEBI:17650` (2 mentions) - the report calls it "hydrocortisone"; CHEBI calls it **cortisol**, and lists "Hydrocortisone" among its other names
- `NCIT:C1819` (2 mentions) - the report calls it "Hydrocortisone"; NCIT calls it **Hydrocortisone Sodium Succinate**, and lists "Hydrocort" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0034323` - called "Growth hormone deficiency", "Reduced circulating growth hormone concentration"
- `HP:0010627` - called "Pituitary hypoplasia", "Anterior pituitary hypoplasia"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:1856842` (4 mentions), reported as "Resources:** MGI lists Prop1 alleles, including Prop1^df"