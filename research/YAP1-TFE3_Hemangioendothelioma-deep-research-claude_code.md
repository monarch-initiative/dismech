---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-11T21:33:02.297572'
end_time: '2026-12-11T21:56:33.747756'
duration_seconds: 1411.45
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: YAP1-TFE3 Hemangioendothelioma
  mondo_id: ''
  category: Cancer
  causal_genes: YAP1, TFE3
  omim_id: not recorded
  synonyms: YAP1::TFE3-fused hemangioendothelioma; YAP1-TFE3-fused hemangioendothelioma;
    TFE3-rearranged epithelioid hemangioendothelioma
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
  web_search_requests: 19
  num_turns: 126
  total_cost_usd: 9.201982999999998
  session_id: eb5bcac2-a305-40b0-988c-39521ca8e7df
  stop_reason: end_turn
  tool_calls: 125
  retrieval_calls: 125
  assistant_text_blocks: 3
citation_count: 41
reference_validation:
  total_references: 95
  verified: 95
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 20
  quotes_valid: 17
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:36157226
  - PMC:PMC9507694
  - PMID:40887511
  quotes_not_checkable: 1
  relevance_assessed: 95
  on_topic: 66
  off_topic: 1
  off_topic_references:
  - PMID:41258885
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 57
  verified: 54
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 54
  labels_matching: 54
  not_configured: 1
  not_configured_terms:
  - ORPHA:157791
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** YAP1-TFE3 Hemangioendothelioma
- **MONDO ID:**  (if available)
- **Causal gene(s):** YAP1, TFE3
- **OMIM:** not recorded
- **Synonyms:** YAP1::TFE3-fused hemangioendothelioma; YAP1-TFE3-fused hemangioendothelioma; TFE3-rearranged epithelioid hemangioendothelioma
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **YAP1-TFE3 Hemangioendothelioma** covering all of the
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

I'll research this disease now, starting with the core literature on YAP1::TFE3-fused hemangioendothelioma.

Now let me look up the ontology terms I'll need.

**Interpretation note:** The template's MONDO ID field was blank. I searched MONDO and found no dedicated term for the YAP1::TFE3 entity; the nearest MONDO class is `MONDO:0015523 (epithelioid hemangioendothelioma)`, and the precise concept is captured instead by `NCIT:C177553 (Epithelioid Hemangioendothelioma with YAP1-TFE3 Gene Fusion)`. All content below concerns the tumour driven by the **YAP1::TFE3** fusion specifically, and I distinguish it throughout from conventional *WWTR1::CAMTA1* epithelioid hemangioendothelioma (EHE), with which it is frequently aggregated in the literature. A second note: YAP1::TFE3 fusions also occur in two *non-endothelial* tumours (clear cell stromal tumour of lung and inflammatory spindle cell PEComa) with **different breakpoints** — this is handled in §4 and §10.

---

# YAP1::TFE3 Hemangioendothelioma — Comprehensive Disease Report

---

## 1. Disease Information

### Overview

YAP1::TFE3 hemangioendothelioma is an ultra-rare malignant vascular (endothelial) neoplasm driven by a somatic gene fusion between **YAP1** (`HGNC:16262`, Yes1 associated transcriptional regulator, 11q22.1, NCBI Gene 10413, OMIM 606608, UniProt P46937, Ensembl ENSG00000137693) and **TFE3** (`HGNC:11752`, transcription factor binding to IGHM enhancer 3, Xp11.23, NCBI Gene 7030, OMIM 314310, UniProt P19532, Ensembl ENSG00000068323). Gene identifiers verified via the HGNC REST service (https://rest.genenames.org/fetch/hgnc_id/16262 and /11752) and NCBI Gene eSummary. The fusion arises from a **t(X;11)(p11;q22)** translocation.

It was first defined as a molecular entity by Antonescu and colleagues in 2013 (PMID 23737213, DOI 10.1002/gcc.22073), who described it as "*a novel subset of EHE occurring in young adults, showing a distinct phenotype and YAP1-TFE3 fusions*" (https://pubmed.ncbi.nlm.nih.gov/23737213/).

**Landmark 2026 nosological change.** The 6th edition of the WHO Classification of Tumours of Soft Tissue and Bone (STB6) has promoted this tumour to a free-standing entity. Hornick et al., *Am J Surg Pathol* 2026;50(12):e48–e64 (PMID 42839882, PMCID PMC13742349, DOI 10.1097/pas.0000000000002624) state verbatim:

> "*YAP1::TFE3* hemangioendothelioma has been separated from epithelioid hemangioendothelioma given the differences in histopathology, molecular pathogenesis, and clinical behavior."

and define it as:

> "*YAP1::TFE3* hemangioendothelioma is a malignant vascular neoplasm composed of epithelioid endothelial cells that often display abundant eosinophilic cytoplasm and vasoformative features … characterized by *YAP1::TFE3* fusion."

It is listed there as one of two newly added entities in the vascular tumour chapter (alongside spindle cell haemangioma), within a chapter of 18 vascular tumours of soft tissue and bone. The same source notes: "*Patients with this tumor type have a more favorable clinical outcome than those with conventional epithelioid hemangioendothelioma.*"

### Key identifiers (all retrieved this session)

| Resource | Identifier | Notes |
|---|---|---|
| NCI Thesaurus | `NCIT:C177553 (Epithelioid Hemangioendothelioma with YAP1-TFE3 Gene Fusion)` | Verified at OLS4; parent `NCIT:C3800 (Epithelioid Hemangioendothelioma)`; synonym "Epithelioid Hemangioendothelioma with YAP1::TFE3 Gene Fusion" |
| MONDO | No specific term found. Nearest: `MONDO:0015523 (epithelioid hemangioendothelioma)` | OLS4 MONDO searches for "YAP1-TFE3 hemangioendothelioma", "TFE3" and "YAP1" returned no matching entity |
| Orphanet | `ORPHA:157791` — epithelioid hemangioendothelioma (parent entity; no subtype code found) | Verified via OLS4/ORDO; the ORDO definition explicitly covers "WWTR1-CAMTA1 (∼90%) or YAP1-TFE3 (∼10%) fusions" |
| ICD-O-3 | 9133/3 (epithelioid hemangioendothelioma, malignant) | Retrieved only via secondary web sources (PathologyOutlines/SEER ICD-O-3 validation list); **not** independently verified against a primary WHO/IARC coding document in this session |
| ICD-11 | Reported as 2B5Y + XH9GF8 (other specified malignant mesenchymal neoplasms + epithelioid hemangioendothelioma NOS) | Same caveat as above — secondary source only |
| OMIM (disease) | **None.** This is a somatic, non-heritable fusion neoplasm; OMIM entries exist only for the constituent genes (YAP1 606608; TFE3 314310) | |
| MeSH | Not retrieved as a distinct descriptor in this session | |
| Contrast entity | `NCIT:C177552 (Epithelioid Hemangioendothelioma with WWTR1-CAMTA1 Gene Fusion)` | Defined as occurring in ">90% of epithelioid hemangioendotheliomas" |

### Synonyms

YAP1::TFE3-fused hemangioendothelioma; YAP1-TFE3-fused hemangioendothelioma; TFE3-rearranged epithelioid hemangioendothelioma; epithelioid hemangioendothelioma, YAP1-TFE3 variant; EHE with YAP1::TFE3 gene fusion. Historically (2013–2025) almost always written as a *variant/subset of EHE*; since STB6 (2026) the preferred name drops "epithelioid".

### Nature of the evidence base

Essentially **all** information is derived from **aggregated disease-level resources** — multi-institutional pathology consultation series, single-institution cohorts, and case reports — not from EHR/registry phenotyping. The largest genetically confirmed series is 24 cases (Dermawan et al. 2021). Population cancer registries (SEER, CanSaRCC) capture "epithelioid hemangioendothelioma" without fusion subtyping, so no registry-derived incidence figure exists for the YAP1::TFE3 subtype specifically.

---

## 2. Etiology

### Disease causal factors

The **sole established cause is a somatic chromosomal translocation**, t(X;11)(p11;q22), producing an in-frame **YAP1::TFE3** chimeric transcription factor. This is the tumour-initiating event; multiple independent experimental systems show the fusion is transforming on its own (see §6 and §15).

There is **no evidence of an infectious, toxic, radiation-related, occupational or dietary cause**. The National Center for Advancing Translational Sciences/GARD page and expert commentary retrieved this session state that EHE is not considered hereditary and that no clearly known exposures increasing risk have been identified (https://rarediseases.info.nih.gov/diseases/20014/epithelioid-hemangioendothelioma).

### Risk factors

**Genetic.** No germline susceptibility allele, susceptibility locus or modifier gene has been reported for YAP1::TFE3 hemangioendothelioma. No familial clustering has been documented. Searches of the literature in this session returned no familial or germline-predisposition cases. The fusion is **somatic only** and is not present in population variant databases (gnomAD, 1000 Genomes) because structural fusions of this class are not germline polymorphisms.

Reported *secondary* somatic alterations: Rosenbaum et al. 2020 performed MSK-IMPACT targeted DNA sequencing on 18 translocation-positive EHE (15 *WWTR1-CAMTA1*, **3 *YAP1-TFE3***) and reported "*more than half of tumors had a genetic alteration beyond the disease-defining gene fusion*" (PMID 31537895, verbatim from the PubMed abstract). The small number of sequenced YAP1-TFE3 cases means no subtype-specific secondary-alteration profile can be stated. In a case with the rare *WWTR1::TFE3* variant, six additional secondary mutations including a loss-of-function *FANCA* mutation were found (Li et al. 2024, PMID 38380774).

**Environmental.** Age is the only demographic correlate: patients are younger than those with the *WWTR1::CAMTA1* subtype (median 34 vs 51 years; Tsuchihashi & Baba, *Jpn J Clin Oncol* 2024;54(7):739, PMID 38555494). A female predominance is reported in the largest genetically confirmed series (17 F : 7 M; Dermawan et al. 2021, PMID 34381186) though the original 2013 series reported "*equal gender distribution*" (PMID 23737213). No occupational, lifestyle or toxic exposure has been linked.

### Protective factors

**None identified.** No protective genetic variants, dietary factors or lifestyle exposures have been reported for this disease. This is a true data gap, not a negative finding.

### Gene–environment interactions

**No data.** No GxE interaction has been investigated or reported. The only demonstrated genetic *cooperating* event is cell-intrinsic: loss of *CDKN2A* cooperates with the related *WWTR1(TAZ)-CAMTA1* fusion to promote tumour progression, and "*Loss of Cdkn2a within EHE was associated with more aggressive disease*" (Seavey et al., *Clin Cancer Res* 2023, PMID 36598859, DOI 10.1158/1078-0432.CCR-22-2497). For YAP1::TFE3 specifically, the only *in vivo* model required a *Cdkn2a*-null background (Cimino et al. 2025, PMID 40887511) — see §15.

---

## 3. Phenotypes

This is a neoplastic disease; "phenotypes" are the clinical manifestations of tumour burden at the sites involved. Frequencies below are drawn from the 24-case genetically confirmed series (Dermawan et al. 2021, PMID 34381186) and the 10-case index series (Antonescu et al. 2013, PMID 23737213), supplemented by whole-EHE cohorts where subtype-specific data do not exist.

### Core disease-defining manifestations

| Phenotype | Type | Frequency | Onset / course | Suggested ontology term |
|---|---|---|---|---|
| Malignant vascular neoplasm (primary mass) | Clinical sign / histopathology | 100% | Adult onset (range 20–78 y, median 44 y); typically indolent, slowly progressive | `HP:0100742 (Vascular neoplasm)` |
| Multifocal disease (≥2 lesions) | Clinical sign / imaging | **~two-thirds** of cases at presentation (Dermawan 2021) | Present at diagnosis; often stable for years | — |
| Distant organ metastasis at diagnosis | Clinical sign | 7/24 (29%) (Dermawan 2021); 60% in the YAP1-TFE3 subset of Rosenbaum 2020 (n=10) | At presentation | — |
| Soft-tissue mass | Physical manifestation | 50% of cases (primary site) | Adult onset; slow growth | `UBERON:0002384 (connective tissue)` as site |
| Bone lesion / osseous tumour | Clinical sign, imaging | 29% (primary site) | Adult onset | `HP:0010622 (Neoplasm of the skeletal system)` |
| Lung nodule(s)/pulmonary tumour | Imaging / clinical sign | 13% (primary site) | Often incidental | `HP:0033608 (Pulmonary nodule)`; `HP:0100526 (Neoplasm of the lung)` |
| Hepatic lesion(s) | Imaging / clinical sign | 8% (primary site) | Often incidental, multifocal | `HP:0002896 (Neoplasm of the liver)` |

**Direct quote on presentation (Dermawan et al. 2021, PMID 34381186, abstract verbatim):** "*Tumors were most commonly located in soft tissue (50%), followed by bone (29%), lung (13%), and liver (8%), ranging from 3 to 115 mm in size (median 40 mm). About two-thirds presented with multifocal disease, including 7 cases with distant organ metastasis.*"

### Site-dependent symptoms (largely extrapolated from whole-EHE cohorts — subtype-specific frequencies not available)

| Phenotype | Type | Evidence / frequency | Suggested term |
|---|---|---|---|
| Bone pain | Symptom | Common in osseous EHE; frequency not quantified for YAP1::TFE3 | `HP:0002653 (Bone pain)` |
| Pathologic fracture | Clinical sign | Reported in bone vascular neoplasms generally (Anetaki et al. 2026, PMID 42882923); not quantified for this subtype | `HP:0002756 (Pathologic fracture)` |
| Pleural effusion / serosal involvement | Clinical sign | A major adverse prognostic factor in EHE overall; **notably *less* frequent in YAP1-TFE3** — Rosenbaum 2020 found YAP1-TFE3 patients "*have less frequent pleural disease*" | `HP:0002202 (Pleural effusion)`; `HP:6001078 (Malignant pleural effusion)` |
| Haemoptysis | Symptom | Reported in pulmonary EHE case literature | `HP:0002105 (Hemoptysis)` |
| Anaemia | Laboratory abnormality | ESMO consensus: "*Anemia is the only reported negative prognostic factor*" among haematologic markers (PMID 34090171) | `HP:0001903 (Anemia)` |
| Weight loss | Symptom | Part of the tumour-related systemic symptom complex in EHE; present with fever and fatigue in 41% of the Charité cohort at diagnosis (Striefler et al. 2026, PMID 42435082) | `HP:0001824 (Weight loss)` |
| Fever, fatigue | Symptoms | ESMO consensus: "*EHE can present with tumor-related systemic symptoms such as fever, weight loss and fatigue*" | HPO terms not verified in this session |
| Incidental, asymptomatic detection | Clinical course | 31% of all-comer EHE in the Canadian CanSaRCC cohort (Weadick et al. 2025, PMID 41218239) | — |

### Unusual presentations documented for this subtype specifically

- **Groin lymph node primary**, 29-year-old male, with plump spindle-cell morphology and **absence of vasoformation** (Puls et al., *Virchows Arch* 2015, PMID 25680571) — demonstrating that the "distinct phenotype" is not invariant.
- **Hepatic multifocal disease** requiring liver transplantation, with YAP1 exon 1–TFE3 exon 4 fusion confirmed by RNA-seq (Lotfalla et al., *Case Rep Gastrointest Med* 2019;2019:7530845, PMID 31341686, PMCID PMC6612390).
- **Inferior vena cava intraluminal mass** in a 65-year-old (Sommer et al., *Radiol Case Rep* 2026, PMID 42181953).
- **Intracerebral TFE3-rearranged EHE**, managed over 13 years with repeated surgery, radiation and surveillance (Matsui et al., *J Neurosurg Case Lessons* 2025, PMID 41052472).

### Quality-of-life impact

No QoL data exist for the YAP1::TFE3 subtype in isolation. The best available evidence is the global patient-driven study of EHE overall (Weidema ME, Husson O, van der Graaf WTA, et al., *Acta Oncol* 2020;59(8):975–982, PMID 32476528, DOI 10.1080/0284186X.2020.1766696). Abstract verbatim:

> "Among 115 EHE patients from 20 countries, three clusters were identified, with low-, intermediate- and high-symptom burden, respectively. Highly symptomatic patients (33%) had clinically relevantly lower scores on HRQoL compared to the other two groups (p < 0.001). These patients suffered mostly from **pain, insomnia and fatigue**. Symptom burden significantly correlated with reduced daily functioning and high levels of psychological distress."

Instruments used: EORTC QLQ-C30 and the Hospital Anxiety and Depression Scale, collected through the PROFILES registry. Patients with high symptom burden scored 25–30 points lower on physical, role, cognitive and social functioning — "*large clinical differences*". Because YAP1::TFE3 disease is enriched for indolent, often asymptomatic multifocal presentations, the subtype most likely populates the low-burden cluster, but this is an **inference**, not a measured finding.

A complementary qualitative study of supportive-care needs exists (Husson et al., *Eur J Cancer Care* 2021, DOI 10.1111/ecc.13461), framed around the unpredictability of the disease course.

---

## 4. Genetic / Molecular Information

### Causal gene fusion

**YAP1::TFE3**, resulting from **t(X;11)(p11;q22)**. This is the disease-defining, somatic, tumour-initiating lesion.

- **YAP1** `HGNC:16262`, 11q22.1, NCBI Gene 10413, OMIM 606608, UniProt P46937. NCBI Gene summary: "*a downstream nuclear effector of the Hippo signaling pathway which is involved in development, growth, repair, and homeostasis.*"
- **TFE3** `HGNC:11752`, Xp11.23, NCBI Gene 7030, OMIM 314310, UniProt P19532. NCBI Gene summary: "*a basic helix-loop-helix domain-containing transcription factor*" that binds E-box sequences.

### Breakpoint architecture — the key discriminating feature

| Fusion configuration | Frequency in hemangioendothelioma | Source |
|---|---|---|
| **YAP1 exon 1 :: TFE3 exon 4** | **88%** (21/24) | Dermawan et al. 2021, PMID 34381186 |
| **YAP1 exon 1 :: TFE3 exon 6** | **12%** (3/24) | Dermawan et al. 2021; first described by Puls et al. 2015 (PMID 25680571) as "*a previously unreported fusion variant*" |

Dermawan et al. verbatim: "*All cases were confirmed by molecular testing to harbor YAP1-TFE3 gene fusions: majority with YAP1 exon 1 fused to TFE3 exon 4 (88%), or less commonly, TFE3 exon 6 (12%).*"

**Critical distinction for diagnosis:** YAP1::TFE3 fusions in *non-endothelial* tumours use **different breakpoints** — clear cell stromal tumour of the lung (CCST-L) and inflammatory spindle cell PEComa use **YAP1 exon 4 (or exon 3) :: TFE3 exon 7** (Malik A, Zhang G, Fritchie K, Dermawan JK, *Am J Surg Pathol* 2026, PMID 41521327, abstract verbatim: "*Targeted RNA sequencing identified YAP1::TFE3 fusions in all tumors, with 2 showing identical breakpoints to CCST-L (YAP1 exon 4-TFE3 exon 7), and 1 showing a breakpoint involving YAP1 exon 3-TFE3 exon 7*"). Breakpoint resolution therefore carries real diagnostic weight.

### Variant classification, type and origin

- **Variant type/class:** balanced reciprocal **structural rearrangement** (interchromosomal translocation) producing an in-frame chimeric transcript. Not a point mutation; no missense/frameshift/nonsense/splice-site nomenclature applies.
- **ACMG/AMP germline classification:** **not applicable** — ACMG/AMP criteria are for germline sequence variants. The appropriate framework is the AMP/ASCO/CAP somatic tiering system; this fusion is a Tier I (strong clinical significance) diagnostic biomarker. I did not retrieve a ClinVar or ClinGen record for this fusion in this session.
- **Allele frequency:** not applicable; absent from gnomAD/1000 Genomes/TOPMed as a somatic structural event.
- **Somatic vs germline:** **exclusively somatic.** No germline cases retrieved.
- **Functional consequence:** **gain of function / neomorphic**. The fusion is neither a simple LOF nor a simple dominant negative — it is a chimeric transcription factor that both (a) constitutively activates the YAP–TEAD programme (escaping Hippo suppression) and (b) imposes a TFE3/MiT-family transcriptional programme. See §6.

### Related and non-canonical fusions in the same tumour family

| Fusion | Context | Reference |
|---|---|---|
| *WWTR1::CAMTA1* | Conventional EHE; >90% of EHE | `NCIT:C177552`; Antonescu 2013 background |
| *WWTR1::TFE3* | Novel hybrid variant; one case with "*hybrid morphological characteristics between WWTR1::CAMTA1-fused EHE and YAP1::TFE3-fused EHE*"; shown *in vitro* to "*promote colony formation in soft agar*" and to require WWTR1–TEAD binding | Li S, Dermawan JK, Seavey CN, Ma S, Antonescu CR, Rubin BP. *Genes Chromosomes Cancer* 2024, PMID 38380774, PMCID PMC11293803 |
| *RREB1::TFE3* | Single EHE case | Schumacher T et al., *Virchows Arch* 2026, PMID 40650764, DOI 10.1007/s00428-025-04183-6 |

### Modifier genes

None established. *CDKN2A* loss is the best candidate progression modifier (demonstrated for *TAZ-CAMTA1* EHE: Seavey et al. 2023, PMID 36598859; and required as a sensitising background in the only YAP1::TFE3 *in vivo* model: Cimino et al. 2025, PMID 40887511), but has not been shown to modify YAP1::TFE3 disease in patients.

### Epigenetic information

There is **no DNA-methylation classifier** for this entity; targeted searching returned no methylation-profiling study of YAP1::TFE3 hemangioendothelioma. The established epigenetic biology is instead **chromatin-modifier recruitment by the fusion protein**:

Merritt N, Garcia K, Rajendran D, et al. *eLife* 2021;10:e62857 (PMID 33913810, PMCID PMC8143797, DOI 10.7554/eLife.62857), abstract verbatim:

> "A combined proteomic/genetic screen in human cell lines identified YEATS2 and ZZZ3, components of the Ada2a-containing histone acetyltransferase (ATAC) complex, as key interactors of both fusion proteins despite the dissimilarity of the C terminal fusion partners CAMTA1 and TFE3. Integrative next-generation sequencing approaches in human and murine cell lines showed that the fusion proteins drive a unique transcriptome by simultaneously hyperactivating a TEAD-based transcriptional program and modulating the chromatin environment via interaction with the ATAC complex. Interaction of the ATAC complex with both fusion proteins indicates that it is a key oncogenic driver and unifying enzymatic therapeutic target for this sarcoma."

Mechanistic detail from the same paper: ATAC primarily acetylates H3K9 and, to a lesser degree, H3K14 (`GO:0043992 (histone H3K9 acetyltransferase activity)`; `GO:0036408 (histone H3K14 acetyltransferase activity)`; complex-level `GO:0070775 (H3 histone acetyltransferase complex)`). YEATS2 binds H3K27ac; the ZZ domain of ZZZ3 binds the histone H3 tail; KAT14 also showed enhanced interaction with YAP-TFE3 by co-IP. 68% of YAP-TFE3 binding peaks overlapped H3K27ac marks.

Whole-genome sequencing of patient-derived EHE primary cultures "*identified links to epigenetic modifying complexes, metabolic processes, and pointed to the importance of the extracellular matrix (ECM) in these tumors*" (Scalora N et al., *Sci Rep* 2025;15, PMID 41073554, PMCID PMC12514230, DOI 10.1038/s41598-025-19453-1).

### Chromosomal abnormalities

The defining event is the balanced **t(X;11)(p11;q22)**. Aneuploidy and recurrent large-scale copy-number changes have not been catalogued for this subtype. One EHE case (fusion subtype not stated as YAP1-TFE3) reported "*a novel deletion of the long arm of Chromosome 16*" with an aggressive course (Thor DC et al., *Case Rep Oncol Med* 2026, PMID 41766767).

---

## 5. Environmental Information

- **Environmental factors:** None identified. No toxin, radiation, pollutant or occupational exposure has been linked to YAP1::TFE3 hemangioendothelioma or to EHE generally. (Note: this contrasts with angiosarcoma, where vinyl chloride, thorotrast and prior radiation are established — no such associations exist for EHE.)
- **Lifestyle factors:** None identified. No smoking, dietary, alcohol or exercise association reported.
- **Infectious agents:** None. No viral, bacterial, fungal or parasitic trigger has been proposed. (Distinguish from Kaposi sarcoma/HHV-8 — unrelated.)

This section is a genuine void in the literature rather than a set of negative studies; no case–control or exposure study of EHE aetiology was retrieved.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. A somatic **t(X;11)(p11;q22)** translocation occurs in a **blood vessel endothelial cell** (`CL:0000071`), **leading to** an in-frame **YAP1 exon 1 :: TFE3 exon 4 (or exon 6)** fusion gene. *The cell of origin is inferred from the endothelial immunophenotype (ERG, CD31) of the tumour and from the endothelial-specific models in §15; it has not been directly demonstrated in a human lineage-tracing experiment.*

2. The fusion transcript is translated into a chimeric transcription factor that **retains the YAP1 N-terminal TEAD-binding domain but loses the YAP1 WW domain and, critically, the LATS1/2 phosphoacceptor residues S127 and S381**. Merritt et al. verbatim: "*YAP-TFE3 contains the TEAD binding domain, but not the WW domain*"; "*the key residues targeted by LATS1/2 (S127 and S381) are not present in YAP-TFE3.*"

3. Loss of the phosphodegron **results in** failure of 14-3-3–mediated cytoplasmic sequestration and failure of β-TrCP-mediated degradation — i.e., **escape from Hippo pathway control** (`GO:0035329 (hippo signaling)`; `GO:0035331 (negative regulation of hippo signaling)`). Demonstrated directly: under confluent conditions where wild-type YAP accumulates in cytoplasm, "*YAP-TFE3 remained predominantly nuclear*" (Merritt 2021).

4. Constitutive nuclear YAP1::TFE3 binds **TEAD transcription factors** through the retained YAP1 interface, **leading to** hyperactivation of a TEAD-dependent growth programme (`GO:0003713 (transcription coactivator activity)`). Causally demonstrated: the S94A mutation, which disrupts TEAD binding, "*completely abrogated YAP-TFE3-driven anchorage-independent growth*", and *Tead1* knockdown "*reduced anchorage independent growth on poly-HEMA and in soft agar*" (Merritt 2021).

5. **In parallel (branch point)**, the retained TFE3 C-terminus contributes a **transactivation domain, a basic helix-loop-helix domain and a leucine zipper**, which **results in** DNA binding at MiT/TFE-family (CLEAR/E-box) motifs. Chromatin profiling showed YAP-TFE3-bound peaks were enriched for the MiTF motif in **58%** of peaks versus **16%** for activated YAP5SA, while TEAD-motif occupancy fell (38% vs 51%) — i.e., the fusion **redirects** rather than merely amplifies the YAP programme (Merritt 2021).

6. The fusion protein **recruits the ATAC histone acetyltransferase complex** via YEATS2, ZZZ3 and KAT14, **leading to** H3K9/H3K14 acetylation and an altered, permissive chromatin environment at fusion-bound loci (`GO:0004402 (histone acetyltransferase activity)`). This is the "unifying enzymatic therapeutic target" proposed by Merritt et al.

7. The combined TEAD + MiT/TFE + ATAC output **drives** a neomorphic transcriptome. *In vivo* dissection (Cimino PJ, Keiser DJ, Parrish AG, Holland EC, Szulzewsky F. *Sci Rep* 2025, PMID 40887511, PMCID PMC12399754) shows the **TFE3 activation domain is the dominant oncogenic contributor**: "*Deletion of the TFE3 activation domain almost completely abolished the ability of YT to induce tumor formation*" (only 2/10 mice developed small lesions), whereas "*Deletion of either the LZ or bHLH domains did not significantly reduce the penetrance of tumors*" though latency lengthened (median survival 191.5 and 241 days vs 107 days). Mutating the YAP1 TEAD-binding domain decreased YAP activity but **increased** TFE3 activity — an inverse relationship between the two arms.

8. In endothelial cells, fusion expression **causes endothelial-to-mesenchymal transition (EndMT)** — loss of specialised endothelial identity and gain of mesenchymal gene expression. Murphy A, Hartzler S, Vargas Carranza PA, et al. *Mol Oncol* 2026 (PMID 40819258, PMCID PMC12936420, DOI 10.1002/1878-0261.70112), abstract verbatim: "*inducible expression of YAP1::TFE3 (YT) caused a significant change in cellular plasticity. Specifically, YT expression led to endothelial-to-mesenchymal transition (EndMT) … This plasticity is associated with anoikis resistance and increased migratory phenotypes. Notably, YT drives this phenotypic change independent of TEAD activity but requires dimerization and DNA binding domains encoded by the C-terminal TFE3 gene.*" (`GO:0001837 (epithelial to mesenchymal transition)` — the closest verified GO term; `GO:0043276 (anoikis)`).

9. EndMT plus anoikis resistance **leads to** the two hallmark clinical behaviours: **anchorage-independent survival in the circulation** and **early multifocal/metastatic seeding**. This explains why ~two-thirds of patients present with multifocal disease and why multifocal lesions are clonally related rather than independent primaries — Errani et al. showed by fusion-breakpoint analysis that "*multifocal EHE are monoclonal and thus represent metastatic implants of the same neoplastic clone*" (*Cancer Genet* 2012, PMID 22429593).

10. Tumour cells retaining partial endothelial differentiation **form** the characteristic (pseudo)vasoformative channels and intracytoplasmic lumina, **producing** the histological appearance that defines the entity, while mass effect at the involved organ **produces** the clinical phenotype (pain, nodules, effusions) described in §3.

11. **Branch — indolence.** Relative to *WWTR1::CAMTA1*, the YAP1::TFE3 programme appears to produce a **less aggressive** net phenotype (5-year OS 86% vs 59%; §11). The mechanistic basis for this difference is not established; Murphy et al. argue it reflects genuinely divergent biology: "*This work supports a growing body of evidence that YT and WWTR1-CAMTA1 driven EHE may have distinct biological mechanisms.*" *This step is an inference connecting molecular divergence to clinical outcome, not a demonstrated causal link.*

### Mechanism checklist, mapped to the chain

**Molecular pathways.** Hippo–YAP/TAZ–TEAD (steps 2–4; `GO:0035329`). MiT/TFE–CLEAR network (step 5). Chromatin acetylation / ATAC (step 6). Downstream pathways upregulated in patient-derived EHE cultures: "*PI3K-Akt signaling, ECM/ECM receptor interaction, and the Hippo signaling pathway*" (Scalora 2025, PMID 41073554). For the sibling *TAZ-CAMTA1* fusion, CTGF and Ras-MAPK are required — "*CTGF and the Ras-MAPK signaling cascade are essential for TC-mediated tumorigenesis*" (Ma S et al., *Clin Cancer Res* 2022, PMID 35443056) — but this has **not** been demonstrated for YAP1::TFE3, and the trametinib trial that tested this hypothesis enrolled only one YAP1-TFE3 patient (§12).

**Cellular processes.** Cell-identity reprogramming/EndMT; anoikis resistance; anchorage-independent growth; increased migration; increased proliferation. Inflammation is a *feature* (prominent admixed lymphocytic and erythrocytic infiltrates in 24-case series) but has no demonstrated causal role.

**Protein dysfunction.** Neomorphic gain of function through domain recombination — not misfolding or aggregation. Wild-type TFE3 is normally restrained by mTORC1-dependent phosphorylation and 14-3-3 cytoplasmic sequestration at the lysosome; wild-type YAP1 by LATS1/2. The fusion escapes **both** regulatory axes by construction. (Reviewed for MiT/TFE: Singh P, Abor EK, Shi W, *Cells* 2026, PMID 42041586 — "*The MiT/TFE family transcription factors play a critical role in lysosomal biogenesis, autophagy, mitochondrial turnover and lipid catabolism by regulating the Coordinated Lysosomal Expression and Regulation (CLEAR) gene network*"; regulation "*through pathways involving mTORC1, AMPK, and lysosomal stress*".)

**Metabolic changes.** Not directly characterised for YAP1::TFE3 tumours. WGS of EHE primary cultures linked to "*metabolic processes*" (Scalora 2025). In the sibling fusion, AMPK is a regulator: "*AMPK activation impairs EHE viability through dual mechanisms: by promoting TAZ-CAMTA1 expression and by inhibiting mTOR signaling*" (Kanai R et al., *Cancers* 2025, PMID 40940986, PMCID PMC12427514). Given TFE3's canonical role in lysosomal/autophagic metabolism, metabolic rewiring is mechanistically plausible but **unmeasured** in this entity.

**Immune system involvement.** No autoimmune or immunodeficiency component. Dense lymphocytic infiltrates are a described histological feature (Dermawan 2021). No immune-mediated pathogenic mechanism demonstrated.

**Tissue damage mechanisms.** Damage is by space-occupying growth, vascular channel formation and destructive infiltration (lytic bone lesions, hepatic parenchymal replacement), not by oxidative stress, ischaemia or fibrosis as primary mechanisms.

**Biochemical abnormalities.** No enzyme deficiency, receptor defect or channelopathy. The defect is transcriptional.

**Molecular profiling.**
- *Transcriptomics:* RNA-seq originally identified the fusion (Antonescu 2013, via FusionSeq). GEO series **GSE287795** ("YAP1-TFE3 mediates endothelial to mesenchymal transition in epithelioid hemangioendothelioma") corresponds to the Murphy et al. work. GEO **GSE152737** is associated with the Merritt et al. ATAC study.
- *Single-cell:* Scalora et al. 2025 performed scRNA-seq on EHE primary cultures: cultures were "*relatively homogenous by single cell RNA-Seq*" and "*allowed for single-cell profiling which demonstrated different cell compartments within the cultures*."
- *Proteomics:* the YEATS2/ZZZ3 interaction was discovered by a "*combined proteomic/genetic screen*" (Merritt 2021).
- *Metabolomics / lipidomics / spatial transcriptomics:* **no studies retrieved**.
- *Functional genomics (CRISPR/RNAi):* genetic screening contributed to the ATAC discovery; *Tead1* knockdown and S94A mutagenesis provided the functional validation. No published genome-wide DepMap-style dependency map exists for a YAP1::TFE3 line (no such line is catalogued in Cellosaurus — see §15).

### Suggested ontology terms for mechanism

- Processes: `GO:0035329 (hippo signaling)`; `GO:0035331 (negative regulation of hippo signaling)`; `GO:0003713 (transcription coactivator activity)`; `GO:0001837 (epithelial to mesenchymal transition)`; `GO:0043276 (anoikis)`; `GO:0001525 (angiogenesis)`; `GO:0004402 (histone acetyltransferase activity)`; `GO:0010484 (histone H3 acetyltransferase activity)`; `GO:0043992 (histone H3K9 acetyltransferase activity)`; `GO:0036408 (histone H3K14 acetyltransferase activity)`; `GO:0070775 (H3 histone acetyltransferase complex)`.
- Cell types: `CL:0000071 (blood vessel endothelial cell)`; `CL:0002139 (endothelial cell of vascular tree)`; `CL:0000115 (endothelial cell)`.

---

## 7. Anatomical Structures Affected

### Organ level

**Primary organs** (frequencies from the 24 genetically confirmed cases, Dermawan et al. 2021, PMID 34381186):

| Site | Frequency | UBERON |
|---|---|---|
| Soft tissue (somatic, deep and superficial) | 50% | `UBERON:0002384 (connective tissue)` — no verified UBERON term for "soft tissue" was retrieved |
| Bone | 29% | `UBERON:0001474 (bone element)` |
| Lung | 13% | `UBERON:0002048 (lung)` |
| Liver | 8% | `UBERON:0002107 (liver)` |

The original 2013 series had a somewhat different distribution: "*The lesions were located in somatic soft tissue in six cases, lung in three and one in bone*" (Antonescu 2013, PMID 23737213) — reflecting small-series sampling.

**Documented additional/unusual sites (case-level):** inferior vena cava (PMID 42181953); groin lymph node (PMID 25680571); brain/intracerebral (PMID 41052472); liver with transplantation (PMID 31341686). In the pathology-wide TFE3 context, head and neck TFE3-rearranged neoplasms span sinonasal cavities, tongue, oral cavity, salivary gland and orbit — but these are ASPS/PEComa, not hemangioendothelioma (Agaimy A et al., *Am J Surg Pathol* 2025, PMID 39593216).

**Secondary organ involvement.** Metastatic/multifocal disease in ~two-thirds; distant organ metastasis in 7/24 (29%). In EHE generally, lung, liver, bone, lymph nodes and pleura are the common secondary sites; pleural involvement is specifically **less common** in the YAP1-TFE3 subtype (Rosenbaum 2020, PMID 31537895).

**Body systems:** cardiovascular (vascular tree) primarily; musculoskeletal, respiratory, hepatobiliary and lymphatic secondarily.

### Tissue and cell level

- **Tissue types:** vascular/endothelial lining; connective (soft) tissue; bone; lung parenchyma; hepatic parenchyma.
- **Cell of origin / target population:** endothelial cells. `CL:0000071 (blood vessel endothelial cell)`; `CL:0002139 (endothelial cell of vascular tree)`; `CL:0000115 (endothelial cell)`. Site-specific descendants plausibly relevant: `CL:1001567 (lung endothelial cell)`, `CL:1000398 (endothelial cell of hepatic sinusoid)`, `CL:0002543 (vein endothelial cell)`. The endothelial assignment is supported by consistent, usually strong and diffuse **ERG** and **CD31** expression in all 24 genetically confirmed cases (Dermawan 2021).
- Tumour cells additionally acquire **mesenchymal** gene expression via EndMT (Murphy 2026) — so the mature tumour is phenotypically hybrid.

### Subcellular level

- **Nucleus** — the principal compartment: the fusion protein is constitutively nuclear ("*YAP-TFE3 remained predominantly nuclear*", Merritt 2021), and nuclear TFE3 immunoreactivity is the diagnostic IHC readout.
- **Chromatin** — the ATAC complex acts on nucleosomal histone H3.
- **Cytoplasm** — the characteristic "abundant, glassy eosinophilic to vacuolated cytoplasm" with intracytoplasmic vacuoles (primitive lumina) is the defining cytomorphological feature (88% of cases).
- GO cellular-component CURIEs for nucleus/chromatin were not individually looked up in this session and are therefore not asserted.

### Localisation and lateralisation

No lateralisation preference is reported. The dominant spatial pattern is **multifocality** (~two-thirds of cases), which is clonal/metastatic rather than multicentric (Errani et al. 2012, PMID 22429593). Bone lesions may be multifocal within one limb or axial skeleton; hepatic disease is characteristically multinodular and bilobar.

---

## 8. Temporal Development

### Onset

- **Age:** adult-onset. Range **20–78 years, median 44** in the 24-case genetically confirmed series (Dermawan 2021). Mean 30 in the 10-case index series (Antonescu 2013). The review literature gives a **median of 34 years for YAP1-TFE3 vs 51 years for WWTR1-CAMTA1** (Tsuchihashi & Baba, PMID 38555494). Antonescu's framing — "*a novel subset of EHE occurring in young adults*" — remains the standard characterisation, though the 2021 series extended the upper range to 78. **No paediatric YAP1::TFE3 hemangioendothelioma case was retrieved**; paediatric EHE exists (European paediatric Soft tissue sarcoma Study Group: 11 children, median age 14.3 y, Orbach D et al., *Pediatr Blood Cancer* 2022, PMID 35841307) but fusion subtype was not reported in that abstract.
- **Onset pattern:** **insidious and chronic**. A substantial minority are detected **incidentally** — 31% of all-comer EHE in the Canadian cohort (Weadick 2025, PMID 41218239).
- Congenital, neonatal and geriatric-specific onset: not characteristic (upper range extends to 78 years).

### Progression

- **Staging:** no disease-specific staging system exists. AJCC soft-tissue sarcoma staging is applied by site in practice; the WHO/ESMO framework classifies EHE as a malignant vascular tumour with intermediate-to-malignant behaviour. **Grading:** "*Two histologic grades have been described in classic epithelioid hemangioendothelioma of the soft tissue. However, proposed criteria do not apply to other clinical presentations and have not been assessed in the YAP1-TFE3 positive tumors*" (Rosenbaum 2020, PMID 31537895, verbatim). The ESMO consensus concurs: "*Grading systems based on a combination of mitotic activity and tumor size, or of histologic atypia and tumor size have been proposed, but their prognostic value needs to be confirmed*" [IV, C].
- **Progression rate:** characteristically **slow and variable**. In the 24-case series, over a follow-up of 4–360 months (median 36), "*35% of patients remained alive without disease, and 47% survived many years with stable, albeit multifocal and/or metastatic disease*" (Dermawan 2021, verbatim).
- **Course pattern:** predominantly **indolent/stable**, often with long plateaus; a minority follow a progressive course. The ESMO consensus describes EHE overall as having "*clinical behavior … ranging from that of a low-grade malignancy to that of a high-grade sarcoma*" with "*a high propensity for systemic involvement*" (PMID 34090171).
- **Duration:** **chronic, lifelong**. Median overall survival in all-comer EHE was **8.6 years** (95% CI 5.4–16.5) in the Canadian cohort; the YAP1-TFE3 subtype has better survival than that mixed figure implies (§11).

### Patterns

- **Spontaneous remission/regression:** documented for EHE. ESMO consensus verbatim: "*Prolonged disease stability and occasional regression have been reported*" — the explicit rationale for active surveillance in asymptomatic metastatic disease.
- **Treatment-induced remission:** achievable with R0 surgery in unifocal disease ("*an expected cure rate of 70%-80%*", ESMO consensus) and with liver transplantation in liver-confined unresectable disease.
- **Critical periods / intervention windows:** (i) at diagnosis, complete R0 resection of unifocal disease is the only curative-intent intervention; (ii) in liver-confined unresectable disease, transplantation **before** extrahepatic spread or tumour rupture — ESMO: "*History of tumor rupture should be considered a major contraindication to LT*"; (iii) at the point of documented radiological or symptomatic progression, when surveillance should convert to systemic therapy.

---

## 9. Inheritance and Population

### Epidemiology

**For the YAP1::TFE3 subtype specifically, no incidence or prevalence estimate exists.** It must be derived as a fraction of EHE:

- **EHE incidence (SEER 1975–2019):** "*The overall incidence was 0.230 per 1,000,000 person-years*" (Liu Z, He S. *J Oncol* 2022;2022:2349991, PMID 36157226, PMCID PMC9507694). A separate US analysis (2001–2017) reported hemangioendothelioma at ~0.4 per million person-years.
- **EHE prevalence:** <1 per 1,000,000 (ultra-rare by ESMO/EURACAN definition).
- **YAP1::TFE3 fraction of EHE:** reported as **~10%** by the ESMO consensus and the ORDO definition; as **"<5%"** by Anderson, Fletcher & Hornick (*Mod Pathol* 2021, PMID 34148063: "*Epithelioid hemangioendothelioma (EHE) with YAP1-TFE3 fusion is a recently characterized distinctive variant of EHE that accounts for a small subset (<5%) of cases*"); and as "**10% or less**" in the 2024 JJCO review.
- **Derived estimate:** combining 0.230/10⁶/year with a 5–10% fraction gives an order-of-magnitude incidence of roughly **0.01–0.02 per 1,000,000 person-years** — i.e., on the order of a handful of new cases per year in a country of 60–70 million. **This is my arithmetic, not a published figure**, and should be labelled as such in any knowledge base entry.

Supporting subtype-fraction data from individual series:
- Pulmonary EHE, 40 cases: "*WWTR1-CAMTA1 gene fusion*" in 36 and "*YAP1-TFE3 fusion in 4 cases*" (Wang TL et al., *Zhonghua Bing Li Xue Za Zhi* 2026, PMID 41795991) — i.e. 10%.
- Rosenbaum 2020 (n=93 translocation-positive): 83 *WWTR1-CAMTA1*, **10** *YAP1-TFE3* (10.8%).
- Chinese 115-case single-centre series: TFE3 break-apart FISH positive in 12/88 (13.6%) (Zhang S et al., *Front Oncol* 2025;15:1577968, PMID 40919137).
- Hepatic EHE: CAMTA1-immunonegative cases are rare — 7/57 hepatic EHE, of which 4 were TFE3-rearranged with YAP1::TFE3 (Nie Y et al., *Front Oncol* 2025, PMID 40040722, PMCID PMC11876046).
- Charité cohort (n=41 EHE): TFE3 expression in only 22% of the 18 tested (Striefler JK et al., *J Cancer Res Clin Oncol* 2026, PMID 42435082) — note that *TFE3 IHC positivity is not equivalent to fusion positivity* (see §10).

### For genetic etiology

Because the causal lesion is a **somatic** translocation, essentially every heritability parameter is **not applicable**:

| Parameter | Status |
|---|---|
| Inheritance pattern | **Not applicable** — somatic; not inherited |
| Penetrance | Not applicable |
| Expressivity | Not applicable (though *clinical* expressivity of the tumour is highly variable) |
| Genetic anticipation | Not applicable |
| Germline mosaicism | Not reported |
| Founder effects | Not applicable |
| Consanguinity | No role |
| Carrier frequency | Not applicable |

No familial or germline-predisposition case of EHE was retrieved in this session, and NIH GARD states hereditary cases have not been reported.

### Population demographics

- **Sex ratio.** Conflicting. Antonescu 2013 (n=10): "*equal gender distribution*". Dermawan 2021 (n=24): **female predominance, 17 F : 7 M (~2.4:1)**. For all-comer EHE, a slight female preponderance is generally reported. Best current statement: **female-predominant, approximately 2:1, based on the largest genetically confirmed series**.
- **Age distribution.** 20–78 y, median 44 (Dermawan 2021); mean 30 (Antonescu 2013); median 34 in review aggregation. Younger than *WWTR1::CAMTA1* EHE (median 51). By contrast, all-comer EHE in SEER peaks at **ages 60–79** — reflecting the dominance of the CAMTA1 subtype in registry data.
- **Ethnic/geographic distribution.** No population-specific enrichment reported. Cases are documented from North America, Europe (Dermawan 2021 was multi-institutional across Europe/North America/Japan), China, Japan, India and the Middle East. For all-comer EHE, SEER found worse survival in African-American and certain Asian/Pacific Islander patients (Liu & He 2022) — an **outcome** disparity, not an incidence disparity, and not subtype-specific.
- **Geographic distribution of specific variants:** none; the YAP1 ex1–TFE3 ex4 breakpoint predominates worldwide.

---

## 10. Diagnostics

### Clinical tests

**Laboratory tests.** No specific blood or urine test. Routine labs may show **anaemia** (`HP:0001903`), which the ESMO consensus identifies as "*the only reported negative prognostic factor*" among haematologic markers. No specific enzyme assay exists. No LOINC codes were retrieved for a disease-specific analyte because none exists.

**Biomarkers.** The **YAP1::TFE3 fusion transcript** is the diagnostic biomarker. No validated circulating/liquid-biopsy biomarker has been reported for this entity; I retrieved no ctDNA or cfRNA study.

**Imaging.** No pathognomonic imaging signature. Reported features (from the case literature; note these come from secondary-source synthesis rather than a dedicated radiology series, and should be treated as low-grade evidence): CT shows soft-tissue-density masses with heterogeneous enhancement, sometimes with punctate calcification; MRI shows inhomogeneous low T1 / high T2 signal with moderate-to-intense heterogeneous enhancement. In hepatic disease, lesions showed "*peripheral enhancement with central hypoattenuation on arterial phase*" with calcifications in some (Lotfalla et al. 2019, PMID 31341686). Pulmonary disease presents as multiple nodules, frequently detected incidentally and frequently misread as metastatic carcinoma. The practical role of imaging is disease mapping (multifocality, serosal involvement) and response assessment by RECIST — **not** subtype assignment.

**Functional tests / electrophysiology.** Not applicable.

**Biopsy, histopathology and immunohistochemistry — the diagnostic core.**

Histology (Dermawan 2021, verbatim): "*we describe three dominant architectural patterns: solid sheets of coalescing nests, pseudoalveolar and (pseudo)vasoformative pattern, and discohesive strands and clusters of cells set in a myxoid to myxohyaline stroma. These patterns were present in variable proportions across different tumors and often coexisted within the same tumor. The dominant cytomorphology (88%) was large epithelioid cells with abundant, glassy eosinophilic to vacuolated cytoplasm, prominent nucleoli and well-demarcated cell borders. Multinucleated or binucleated cells, prominent admixed erythrocytic and lymphocytic infiltrates, and intratumoral fat were frequently present.*"

Earlier characterisation (Antonescu 2013, verbatim): "*The TFE3-rearranged EHEs showed similar morphologic features with at least focally, well-formed vascular channels, in addition to a variably solid architecture.*"

**Caveat:** vasoformation is *not* obligatory. Puls et al. 2015 (PMID 25680571) reported a case where "*Plump spindle cell morphology and absence of vasoformation made correct diagnosis particularly difficult.*"

Immunohistochemistry panel and expected results:

| Marker | Result in YAP1::TFE3 HE | Frequency | Source |
|---|---|---|---|
| ERG | Positive (nuclear) | 100% (consistent) | Dermawan 2021 |
| CD31 | Positive | 100% (consistent) | Dermawan 2021 |
| TFE3 (nuclear) | Positive, strong | 100% (consistent) | Dermawan 2021; Antonescu 2013 ("*strong nuclear TFE3*") |
| CD34 | Positive | 83% | Dermawan 2021 |
| Cytokeratin AE1/AE3 | Positive | 20% | Dermawan 2021 |
| **CAMTA1** | **Negative** | Negative in all but 1 of 24 | Dermawan 2021 |
| **YAP1 C-terminus** | **Loss of expression** | 10/13 (77%) | Anderson WJ, Fletcher CDM, Hornick JL, *Mod Pathol* 2021, PMID 34148063 |

The YAP1 C-terminus antibody is a useful ancillary marker. Anderson et al. verbatim: "*Loss of expression of YAP1-CT appears to be associated with good sensitivity and specificity for EHE variant with YAP1-TFE3 fusion*". Note it is not specific to this entity alone — all retiform and composite hemangioendotheliomas with YAP1 rearrangements also showed loss.

**Important IHC pitfall:** TFE3 immunohistochemistry is substantially less specific than CAMTA1. The ESMO consensus states: CAMTA1 IHC is "*a good surrogate to detect translocation, whereas TFE3 IHC is less specific and therefore, when suspected, molecular confirmation is suggested.*" The Zhang 2025 115-case series makes the magnitude concrete: TFE3 was positive by IHC in **58.0% (51/88)** but by break-apart FISH in only **13.6% (12/88)** — a false-positive rate that would badly mislead a knowledge base if IHC were treated as equivalent to fusion status.

### Genetic testing

**Recommended approach.** ESMO consensus: "*The immunohistochemical (IHC) or molecular assessment of WWTR1-CAMTA1 and/or YAP1-TFE3 is highly recommended to confirm the diagnosis*" [V, A]. The pragmatic algorithm is: morphology → CAMTA1 + TFE3 IHC → if CAMTA1-negative/TFE3-positive, confirm by FISH and/or RNA-based sequencing. Nie et al. 2025 state the principle verbatim: "*the diagnosis of EHE should be based on morphology, combined with CAMTA1 and TFE3 IHC, and if necessary, supplemented by genetic analysis including FISH and NGS, to establish correct diagnosis.*"

| Modality | Utility |
|---|---|
| **Targeted RNA sequencing / fusion panel** | **Highest utility.** Resolves partner gene *and* exact exon breakpoints — essential for separating hemangioendothelioma (YAP1 ex1) from CCST-L/PEComa (YAP1 ex3–4). Used in Dermawan 2021, Li 2024, Malik 2026 |
| **FISH (break-apart)** | **TFE3 break-apart**: high utility, widely available; **YAP1 break-apart**: confirmatory. Antonescu 2013 used TFE3 break-apart to screen and YAP1 FISH to confirm (7/9 remaining cases). Does **not** identify the partner |
| **RT-PCR** | Used for validation of specific breakpoints (Antonescu 2013; Puls 2015) |
| **Whole-genome sequencing** | Research use; applied to EHE primary cultures (Scalora 2025). Not a routine diagnostic |
| **Whole-exome sequencing** | **Low utility** — WES poorly detects balanced fusions; use RNA-based methods instead |
| **Targeted DNA panels (e.g. MSK-IMPACT)** | Detect the fusion if structural coverage is included; also reveal secondary alterations (Rosenbaum 2020) |
| **Chromosomal microarray** | **Low utility** — the translocation is balanced and copy-number neutral |
| **Karyotyping** | Historically how t(X;11)(p11;q22) was characterised; rarely used now |
| **mtDNA testing / repeat expansion testing** | **Not applicable** |
| **Germline testing** | **Not indicated** — no germline predisposition |

### Omics-based diagnostics

- **RNA-seq:** the diagnostic method of choice (above). Also the discovery method — Antonescu 2013: "*One case with available frozen tissue was tested by RNA sequencing and FusionSeq data analysis to detect novel fusions. A YAP1-TFE3 fusion was thus detected.*"
- **Proteomics, metabolomics, epigenomics, liquid biopsy:** no validated diagnostic application. No methylation classifier exists for this entity.

### Clinical criteria and differential diagnosis

Diagnosis is **pathological**, per WHO STB6: epithelioid endothelial morphology with vasoformative features + endothelial markers + TFE3 expression + demonstrated YAP1::TFE3 fusion. There is no DSM/ICD-style clinical criteria set.

**Differential diagnosis:**

| Entity | Distinguishing features |
|---|---|
| Conventional EHE (*WWTR1::CAMTA1*) | CAMTA1-positive, TFE3-negative; cords/nests in myxohyaline stroma; less vasoformation; older patients; worse prognosis. `NCIT:C177552` |
| **Clear cell stromal tumour of the lung (CCST-L)** | **Also YAP1::TFE3** but **YAP1 exon 4 :: TFE3 exon 7**; spindled/epithelioid cells with clear cytoplasm; **ERG/CD31 negative**; TFE3, CD10, vimentin, IFITM1 positive. Luo L et al., *Front Oncol* 2026, PMID 41743955; Jakša R et al., *Diagn Pathol* 2023, PMID 36707859 |
| **Inflammatory spindle cell PEComa** | **Also YAP1::TFE3** (YAP1 ex3–4 :: TFE3 ex7); HMB45/SMA/cathepsin K positive; **ERG and CD31 negative**. Malik A et al., *Am J Surg Pathol* 2026, PMID 41521327; paediatric case Ali RH et al., *Virchows Arch* 2026, PMID 41790187 |
| Alveolar soft part sarcoma | *ASPSCR1::TFE3*; TFE3-positive but ERG/CD31-negative; alveolar architecture, crystalline inclusions. Agaimy A et al., PMID 39593216 |
| TFE3-rearranged renal cell carcinoma | `MONDO:0006397`; renal, epithelial markers; TFE3-positive. `MONDO:0017886 (MIT family translocation renal cell carcinoma)` |
| Epithelioid angiosarcoma | `MONDO:0016982 (angiosarcoma)`; high-grade, marked atypia, high mitotic rate, necrosis; no YAP1/WWTR1 fusion |
| Epithelioid haemangioma | Benign; well-formed vessels, eosinophils; *FOS/FOSB* fusions |
| Composite hemangioendothelioma | `MONDO:0018712`; mixed components; may carry YAP1 rearrangements and show YAP1-CT loss (Anderson 2021) |
| Metastatic carcinoma / melanoma | The most common clinical misdiagnosis, especially on liver and lung biopsies — e.g. Mitra S et al., *Cureus* 2026, PMID 42064482; Di Prete M et al., PMID 41258885 (melanoma with pseudovascular morphology) |
| Cutaneous hemangioma with *TPM3/4::ALK* fusion | ALK-positive; younger patients. Dehner CA et al., *Am J Surg Pathol* 2025, PMID 40070162 |

**A contested finding worth flagging.** Lee SJ, Yang WI, Chung WS, Kim SK (*Oncotarget* 2016;7, PMID 26840265, PMCID PMC4884933) reported that TFE3 and CAMTA1 rearrangements can **co-occur**: "*we observed CAMTA1 gene break-apart in all of the five TFE3-positive EHEs via FISH assays, and four out of the five TFE3-positive EHEs exhibited WWTR1-CAMTA1 gene fusions via RT-PCR. These results indicate that these two chromosomal alterations are not mutually exclusive but compossible in EHEs.*" This directly contradicts the mutual-exclusivity assumption of the field and of Dermawan 2021 (CAMTA1 negative in 23/24). It has **not been replicated** in the larger subsequent series and should be recorded as an unconfirmed outlier. Interestingly, the Charité cohort reported both CAMTA1 fusion and TFE3 positivity in 3 patients (18%) (PMID 42435082), though with TFE3 assessed by IHC, which is non-specific.

### Screening

**No screening is applicable.** There is no asymptomatic at-risk population to screen (no germline predisposition), no newborn screening role, no carrier screening and no cascade testing. Surveillance applies only *after* diagnosis, as imaging follow-up of known disease.

---

## 11. Outcome / Prognosis

### Survival and mortality

**The central prognostic fact: YAP1::TFE3 disease has substantially better survival than conventional EHE.**

| Metric | YAP1::TFE3 | WWTR1::CAMTA1 | Source |
|---|---|---|---|
| **5-year overall survival** | **86%** (n=10) | **59%** (n=83) | Rosenbaum E et al., *Mod Pathol* 2020;33:591–602, PMID 31537895 |
| 3-year overall survival | 88% | 70% | As aggregated in Tsuchihashi & Baba, *Jpn J Clin Oncol* 2024, PMID 38555494 |
| Distant metastasis at diagnosis | 60% | 70% | Rosenbaum 2020 (as summarised in the JJCO review) |
| **5-year progression-free survival** | **88%** | — | Dermawan et al. 2021, PMID 34381186 |

Rosenbaum et al. verbatim: "*Patients with conventional epithelioid hemangioendothelioma with WWTR1-CAMTA1 fusion had a less favorable outcome compared with the YAP1-TFE3 subset, the 5-year overall survival being 59% versus 86%, respectively.*" The WHO STB6 endorses this: "*Patients with this tumor type have a more favorable clinical outcome than those with conventional epithelioid hemangioendothelioma.*"

**Disease status at last follow-up** (Dermawan 2021, n=17 with follow-up, 4–360 months, median 36): 35% alive without disease; 47% "*survived many years with stable, albeit multifocal and/or metastatic disease*". The remaining ~18% is not itemised in the abstract.

**Context — all-comer EHE for comparison.** SEER 1975–2019: 5-year OS **55.6%** (Liu & He 2022, PMID 36157226). Canadian CanSaRCC (n=198): median EFS 5.5 years, **median OS 8.6 years** (Weadick 2025, PMID 41218239). Chinese single-centre (n=115): 1-/3-/5-year OS 93.0%/89.6%/83.5% with 18.3% mortality over a median 912-day follow-up (Zhang 2025, PMID 40919137).

**Life expectancy and mortality rate:** no life-expectancy table exists for this subtype. Disease-specific mortality is not separately reported.

### Morbidity and function

No disability or ICF-coded outcome data exist for this entity. The functional burden is captured by the EHE-wide HRQoL study (§3): one-third of EHE patients are highly symptomatic with pain, insomnia and fatigue and 25–30-point deficits in physical, role, cognitive and social functioning (Weidema 2020, PMID 32476528). Instruments in use: **EORTC QLQ-C30**, **HADS**; PROMIS pain intensity and interference were used as endpoints in the trametinib trial.

### Disease course and complications

Complications are site-driven: pathological fracture and pain in bone disease; pleural effusion and respiratory compromise in thoracic disease (though less common in this subtype); hepatic dysfunction in extensive liver disease; mass effect at any site. Tumour rupture is specifically important for hepatic disease because it contraindicates transplantation.

**Recovery potential.** Cure is realistic for **unifocal** disease with R0 resection — ESMO: "*The primary aim of surgery is the complete resection of EHE with microscopic negative (R0) margins, with an expected cure rate of 70%-80%.*" For multifocal/metastatic disease, cure is not expected; long-term stable disease is the realistic goal, and in this subtype it is commonly achieved.

### Prognostic factors

**Favourable:** YAP1::TFE3 fusion itself (vs WWTR1::CAMTA1); unifocal disease; absence of pleural involvement; absence of serosal effusion; younger age; complete surgical resection.

**Adverse** (derived from EHE-wide cohorts; the YAP1-TFE3-specific subset is too small for independent multivariate analysis):

| Factor | Effect | Source |
|---|---|---|
| Pleural involvement | 5-year OS **22%** | Rosenbaum 2020 |
| Lymph node metastases | 5-year OS **30%** | Rosenbaum 2020 |
| Serosal effusion | "*the expected survival ranges from 1 to 11 months*" | ESMO consensus, PMID 34090171 |
| Multifocality, distant metastasis | Significantly worse OS | Rosenbaum 2020 |
| Anaemia | Negative prognostic | ESMO consensus |
| Tumour-related systemic symptoms (fever, weight loss, fatigue) | Correlate with worse QoL and survival | ESMO consensus |
| Older age, ascites, primary lung disease, metastatic disease | Associated with poor survival on multivariate analysis | Weadick 2025, PMID 41218239 |
| Tumour >50 mm (HR 3.42), age >50 y (HR 2.66), multi-organ involvement (HR 4.44), atypical histology (HR 2.97) | Independent adverse factors in a 115-case risk model giving 5-year survival of 91.2% / 68.8% / 12.5% for low / intermediate / high risk | Zhang 2025, PMID 40919137 |

**Important limitation, stated by ESMO verbatim:** "*There are no clearly validated pathological/molecular prognostic factors for EHE*" and "*Reliable molecular and biological features to stratify prognosis for advanced EHE are lacking.*" The Rosenbaum fusion-subtype finding is the strongest molecular prognostic signal available, and it is based on only 10 YAP1-TFE3 patients.

**Prognostic biomarkers.** Fusion subtype is the principal one. Ki-67 >10% has been proposed as adverse in EHE (aggregated in the JJCO review); serial Ki-67 evolution has been tracked in a long-course hepatic EHE case (Tang Z et al., *Am J Case Rep* 2026, PMID 42786708). No validated circulating prognostic biomarker exists.

---

## 12. Treatment

**No agent is approved specifically for this disease.** ESMO consensus verbatim: "*No active systemic agents are currently approved specifically for EHE, which is typically refractory to the antitumor drugs used in sarcomas.*" There is **no YAP1::TFE3-specific treatment algorithm**; management follows the EHE consensus, with the subtype's better natural history arguing for restraint.

### Treatment strategy / algorithm

The ESMO/EHE global consensus (Stacchiotti S, Miah AB, Frezza AM, et al. *ESMO Open* 2021;6(3):100170, PMID 34090171, PMCID PMC8182432, DOI 10.1016/j.esmoop.2021.100170), developed in December 2020 with ">80 experts from several disciplines from Europe, North America and Asia, together with a patient representative from the EHE Group … and Sarcoma Patient EuroNet (SPAEN)":

1. **Unifocal disease → surgery.** "*The treatment of choice for confirmed unifocal EHE (most often located in soft tissue) is surgery*" [II, A], aiming for R0 margins, in a sarcoma referral centre. Expected cure rate 70–80%. Prolonged watchful waiting for unifocal disease is **not** suggested [V, A], except where comorbidity precludes surgery.
2. **Asymptomatic locoregional or systemic metastases → active surveillance.** "*Active surveillance is the initial recommended option in cases presenting with asymptomatic locoregional or systemic metastases*" [V, A], justified by documented prolonged stability and occasional regression. `NCIT:C15722 (Patient Observation)` (synonyms: Active Surveillance, Watchful Waiting).
3. **Unresectable liver-confined disease → liver transplantation.** "*LT should be proposed as a treatment modality for patients with unresectable EHE*" with no extrahepatic disease [IV, B]; "*LT has been associated with a 5-year post-LT survival rate in excess of 50%*", with median post-transplant survival of 7.6 years in one 149-patient study. Contraindicated with extrahepatic disease [V, A]; tumour rupture is "*a major contraindication*". Recurrence risk factors: tumour rupture, macrovascular invasion, hilar lymph node metastases. `NCIT:C15271 (Liver Transplantation)`.
4. **Progressive or symptomatic disease → systemic therapy**, mTOR inhibitors first.

### Pharmacotherapy

| Agent | Class / MoA | Evidence | Ontology |
|---|---|---|---|
| **Sirolimus** | mTOR inhibitor (FKBP12–mTOR) | Italian Rare Cancer Network, n=38 (37 evaluable): PR 4 (10.8%), SD 28 (75.7%), PD 5 (13.5%); **ORR 10.8%** (95% CI 0.7–18.2); clinical benefit rate 64.9%; **median PFS 13 months**; 12-month PF rate 54.1%, 24-month 42.4%. Serosal effusion drastically worsened outcome: only 15.3% PF at 12 months with effusions vs 62.8% PF at 24 months without (Stacchiotti et al., *Cancer* 2021, DOI 10.1002/cncr.33247) | `NCIT:C1212 (Sirolimus)`; `CHEBI:9168 (sirolimus)` |
| **Everolimus** | mTOR inhibitor | Single-centre case series in advanced progressive EHE (Tan H et al., *Drug Des Devel Ther* 2026, PMID 42221353) | `NCIT:C48387 (Everolimus)` |
| **Interferon alfa-2b** | Immunomodulatory / antiangiogenic | World Sarcoma Network, n=15: 1 PR (7%), 11 SD (73%), 3 PD (20%); **median PFS 8.9 months, median OS 64.3 months** — the longest OS of any regimen in that series (Frezza AM et al., *Cancer Med* 2021;10(8):2645–2659, PMID 33713582, PMCID PMC8026938) | `NCIT:C1953 (Recombinant Interferon Alfa-2b)` |
| **Anthracycline-based regimens** | Cytotoxic | n=33: 1 PR (3%), 25 SD (76%), 7 PD (21%); median PFS 5.5 mo, median OS 14.3 mo (Frezza 2021) | — |
| **Paclitaxel** | Taxane | n=11: 1 PR (9%), 6 SD (55%), 4 PD (36%); median PFS 2.9 mo, median OS 18.6 mo (Frezza 2021) | — |
| **Pazopanib** | Multi-TKI (VEGFR-1/2/3, c-kit, PDGFR) | n=12: 0 PR, 3 SD (25%), 9 PD (75%); median PFS 2.9 mo, median OS 8.5 mo (Frezza 2021). A smaller first-line retrospective (n=13) reported markedly better results — median PFS 35.1 mo, median OS 53.8 mo — illustrating selection bias in this literature. Durable benefit also reported in a disseminated hepatic case (Zaro AN et al., *Front Oncol* 2026, PMID 42318483) | `NCIT:C74547 (Pazopanib)`; `CHEBI:71219 (pazopanib)` |
| **Trametinib** | MEK1/2 inhibitor | See trial below | `NCIT:C77908 (Trametinib)`; `CHEBI:75998 (trametinib)` |
| **Thalidomide** | Antiangiogenic | ESMO [V, C] | — |
| **Other** | Ifosfamide (1 PR), gemcitabine+docetaxel (5 SD), oral cyclophosphamide (2 SD) (Frezza 2021) | — | — |

ESMO's summary verbatim: "*Conventional chemotherapy available for STS appears to have very limited activity*" [V, D]; mTOR inhibitors demonstrate "*the highest clinical activity … with a progression-free survival (PFS) and overall survival in the range of 1 year and 2 years, respectively, and ∼10% of patients having even longer PFS.*" The World Sarcoma Network authors conclude: "*Systemic therapies available for advanced sarcomas have limited activity in EHE. The identification of new active compounds, especially for rapidly progressive cases, is acutely needed.*"

**Pharmacogenomics.** No EHE-specific pharmacogenomic marker. No CPIC guideline applies. Fusion subtype is the only genotype-adjacent treatment consideration, and even there the evidence is weak — the trametinib trial's rationale was built on *TAZ-CAMTA1*→Ras-MAPK biology (Ma S et al., PMID 35443056) that has not been demonstrated for YAP1::TFE3.

### Targeted therapy — trial data

**Trametinib (P10015/SARC033, NCT03148275).** Schuetze SM, Ballman KV, Heise R, et al. *Clin Cancer Res* 2024;30(20):4584–4592 (PMID 38446990, PMCID PMC11377863, DOI 10.1158/1078-0432.CCR-23-3817). 44 enrolled, 42 treated. *TAZ-CAMTA1* detected in 27 (61.4%); **only one YAP1-TFE3 case was identified on central review** — so the trial provides essentially **no efficacy data for this subtype**. Results in the TAZ-CAMTA1 population: "*The ORR was 3.7% (95% CI: 0.094, 19.0)*"; "*median PFS was 10.4 months*"; 2-year OS 33.3%. Whole population: ORR 9.5%, median PFS 8.3 months, 2-year OS 41.1%. Grade ≥3 AEs in 73.8%; one treatment-related death from pneumonitis/ARDS. A palliative signal was observed: "*Median pain intensity and interference scores improved significantly after 4 weeks of trametinib in patients using opiates.*"

**Eribulin (NCT03331250)** — completed, n=13 (angiosarcoma + EHE).

### Experimental and emerging approaches

| Agent/trial | NCT | Status (as listed on ClinicalTrials.gov, retrieved Dec 2026) | Rationale |
|---|---|---|---|
| **nab-Sirolimus (SARC046)** | **NCT07104331** | Recruiting, Phase 2, n=41, start 2026-02-24 | mTOR inhibition, albumin-bound formulation, in progressing/symptomatic EHE |
| Albumin-bound sirolimus injection | **NCT07684287** | Not yet recruiting, Phase 2, n=40, start 2026-08-01 | As above |
| **VT3989** (TEAD palmitoylation inhibitor) | **NCT04665206** | Recruiting, Phase 1/2, n=474 | **Most mechanistically rational agent for this disease** — directly targets the YAP–TEAD interface that the fusion hijacks. Phase 1 enrolled mesothelioma, meningioma, **epithelioid hemangioendothelioma** and sarcoma; 69 patients in the dose-escalation; 6 confirmed/unconfirmed PRs, all in epithelioid mesothelioma; no DLTs; mostly low-grade proteinuria, oedema, nausea, fatigue. **No EHE-specific response data retrieved** |
| IK-930 (TEAD inhibitor) | NCT05228015 | **Terminated**, Phase 1 | TEAD |
| BPI-460372 (covalent TEAD palmitoylation inhibitor) | — | First-in-human Phase Ia reported 2026 (Liang H et al., *Biomark Res*, PMID 42855739) | TEAD |
| BGC515 | NCT06452160 | Recruiting, Phase 1 | Advanced solid tumours |
| **EURACAN EHE Registry** | **NCT06408441** | Recruiting, n=100, start 2023-12-01 | Natural history |
| EHE Observational Study | NCT06680401 | Recruiting, n=50 | Prospective international observational |
| MIRAS (immune characterisation of rare STS) | NCT03967834 | Recruiting, n=400 | Correlative |

**Preclinical targets not yet in trials for this disease:** the **ATAC complex** (YEATS2/ZZZ3/KAT14) — proposed by Merritt et al. as "*a key oncogenic driver and unifying enzymatic therapeutic target for this sarcoma*"; **AMPK activation** (Kanai 2025); the TAZ–TEAD interface disruptor aurintricarboxylic acid, shown to "*disrupt the undruggable TAZ-TEAD interface*" and abrogate anchorage-independent growth (Che K et al., *PLoS ONE* 2022, PMID 35417479). TEAD inhibitor efficacy was tested *in vitro* on the new EHE primary cultures (Scalora 2025).

**Gene therapy, cell therapy, RNA-based therapy, CAR-T:** none reported or in development for this entity.

**Immunotherapy:** no EHE-specific data. SARC028-type multi-arm sarcoma immunotherapy trials (e.g. NCT02815995, durvalumab/tremelimumab) have included rare sarcomas but no EHE-specific signal was retrieved.

### Surgical and interventional

- **Complete resection (R0)** — the only curative modality. `NCIT:C64982 (Therapeutic Surgical Procedure)`.
- **Liver transplantation** — `NCIT:C15271`. Used in 7/198 Canadian patients and 5/41 Charité patients, the latter "*associated with persisting disease-free survival*" (PMID 42435082).
- **Irreversible electroporation** — reported as a valid option for hepatic EHE in an international multicentre experience (PMC11239779).
- **Radiotherapy** — used in selected cases (e.g. maxillary sinus EHE, Ichou S et al., *Cureus* 2025, PMID 41050014; intracerebral TFE3-rearranged EHE, PMID 41052472). No paediatric patient in the EPSSG series received radiotherapy. Not a standard modality.
- **TACE** — used in the Chinese hepatic cohort as part of the "surgical/interventional" arm (Zhang 2025).

### Supportive, rehabilitative and treatment-outcome considerations

Pain control is the dominant supportive need (the top symptom in the HRQoL study). Opiate-sparing was a measurable endpoint in the trametinib trial. No disease-specific rehabilitation protocol exists; needs are site-dependent (orthopaedic rehabilitation after bone resection, pulmonary rehabilitation after thoracic surgery). Patient advocacy infrastructure is unusually strong for an ultra-rare cancer: the **EHE Group** (global patient advocacy) and **SPAEN** were formal participants in the ESMO consensus, and the HRQoL study was patient-initiated and Facebook-recruited.

---

## 13. Prevention

**No prevention is possible or applicable at any level, because the disease arises from a sporadic somatic translocation with no known modifiable cause.** Each sub-item is addressed explicitly:

- **Primary prevention:** None. No risk factor to modify, no vaccine, no chemoprevention. No USPSTF, CDC or WHO recommendation exists or could exist.
- **Secondary prevention (early detection):** No population screening programme exists or is justified. Incidence of ~0.01–0.02 per million/year makes any screening test's positive predictive value negligible. The one practical early-detection observation is that 31% of EHE cases are discovered **incidentally** on imaging done for other reasons (Weadick 2025) — serendipity, not a programme.
- **Tertiary prevention (preventing complications in those with disease):** This is where the actionable content lies. (i) Structured **imaging surveillance** of known disease, which is the formal ESMO recommendation for asymptomatic metastatic disease; (ii) **avoiding over-treatment** — given 5-year OS of 86% and 5-year PFS of 88%, exposing an asymptomatic YAP1::TFE3 patient to cytotoxic chemotherapy with ~3–9% ORR and 74% grade ≥3 toxicity (trametinib data) is a real iatrogenic harm; (iii) **timely transplant referral** for liver-confined unresectable disease *before* extrahepatic spread or rupture; (iv) surgery at a **sarcoma referral centre** to maximise R0 rates.
- **Immunization:** Not applicable.
- **Genetic screening, carrier screening, PGD, prenatal testing:** **Not applicable** — somatic fusion, no germline risk.
- **Risk stratification:** Applies only post-diagnosis (§11), not to prevention.
- **Behavioural interventions:** None established.
- **Genetic counselling:** The relevant counselling message is reassurance — this tumour is **not heritable**, relatives are not at increased risk, and no cascade testing is indicated. This is a frequent and legitimate patient question given the young age at onset.
- **Public health / environmental interventions, prophylaxis:** Not applicable.

---

## 14. Other Species / Natural Disease

**Summary: there is no documented naturally occurring YAP1::TFE3 hemangioendothelioma in any non-human species.** Targeted searching for OMIA entries and veterinary reports returned no such disease. This section is therefore largely a statement of absence plus comparative genomics.

### Taxonomy

- *Homo sapiens* — the only species in which this disease is documented.
- *Mus musculus* — `NCBITaxon:10090 (Mus musculus)` — the only species in which the disease has been **experimentally induced** (§15).

### Orthologous genes (NCBI Gene eSummary, retrieved this session)

| Species | Gene | NCBI Gene ID | Location |
|---|---|---|---|
| Human | YAP1 | 10413 | 11q22.1 |
| Human | TFE3 | 7030 | Xp11.23 |
| Mouse | Yap1 | 22601 | Chr 9, 2.46 cM |
| Mouse | Tfe3 | 209446 | Chr X, 3.5 cM (supersedes obsolete ID 21424, *Tcfe3*) |

Both genes are conserved between human and mouse, and the mouse orthologues sit on the syntenic chromosomes (mouse Chr 9 ↔ human 11q; mouse X ↔ human X), which is what makes the murine system usable.

### Breed

**Not applicable** — no VBO identifiers, as no breed-associated natural disease exists.

### Natural disease and veterinary relevance

No naturally occurring case of YAP1::TFE3 hemangioendothelioma has been reported in companion animals or wildlife. Note the important distinction: **canine haemangiosarcoma** is a common and important veterinary vascular malignancy, but it is a different entity with a different biology and is **not** driven by YAP1::TFE3. Two murine hemangioendothelioma cell lines exist in Cellosaurus — **EOMA** (`CVCL_3507`, "Hemangioendothelioma of mouse blood vessel, malignant"), **EOMA-GFP** (`CVCL_3508`), and **mEHE/CH5** (`CVCL_Y275`, mouse thyroid) — but none is documented as YAP1-TFE3-driven; these are spontaneous/experimental murine lines, not models of this human entity.

### Comparative biology

- **Evolutionary conservation of mechanism.** The Hippo–YAP/TAZ–TEAD axis and the MiT/TFE family are both deeply conserved across metazoans (the Hippo pathway was defined in *Drosophila*; `GO:0035329 (hippo signaling)` is defined in terms of both mammalian STK3/STK4 and Drosophila *hpo*). This conservation is what permits the mouse and (prospectively) zebrafish modelling of EHE.
- **Comparative pathology.** The induced mouse tumours differ morphologically from most other YAP1-fusion tumours in a way that mirrors human pathology: YAP1::TFE3 tumours were "*pleomorphic, enlarged and epithelioid, with abundant eosinophilic cytoplasm*", "*differing substantially from other YAP1 fusion tumors which showed spindled morphology*" (Cimino et al. 2025, PMID 40887511) — a genuine cross-species recapitulation of the human cytomorphology.

### Transmission

**Zoonotic potential: none.** **Cross-species susceptibility: not applicable.** This is a non-transmissible somatic neoplasm.

---

## 15. Model Organisms

**Overall assessment: YAP1::TFE3 is markedly under-modelled relative to the WWTR1::CAMTA1 subtype.** This is stated explicitly in the only dedicated review of EHE model systems (Neil E, Kouskoff V. "Current Model Systems for Investigating Epithelioid Haemangioendothelioma." *Cancers (Basel)* 2023;15(11):3005, PMID 37296967, PMCID PMC10251951, DOI 10.3390/cancers15113005):

> "Only one GEMM investigating YT-driven tumourigenesis has been described to date."

and, in the conclusions:

> "Most current studies have focussed on characterising TC function and regulation in EHE development. While this is understandable, as TC is the most common driver fusion protein, future investigation should expand this to include YT-driven EHE, and the rarer TAZ fusion proteins present in cardiac EHEs."

### Model types and specific systems

| Model | Type | Description | Phenotype recapitulation | Reference |
|---|---|---|---|---|
| **RCAS/tv-a somatic gene transfer, Nestin/tv-a; Cdkn2a-null mice** | GEMM (induced, somatic) | DF1 producer cells (1×10⁵ in 1 µL) injected near the ventricles of newborn (p0–p2) pups; eight different YAP1 fusions expressed in vivo plus domain-deletion mutants (ΔLZ, ΔbHLH, ΔAD, S94A) | **Partial.** Produces intracranial and muscular tumours with epithelioid, eosinophilic-cytoplasm morphology resembling human YAP1::TFE3 tumours. **Does not** model the endothelial lineage, the typical anatomic sites (soft tissue/bone/lung/liver), or multifocal visceral dissemination; requires a *Cdkn2a*-null sensitising background | Cimino PJ et al., *Sci Rep* 2025, PMID 40887511, PMCID PMC12399754; GFAP/Nestin-tv-a variants noted in Neil & Kouskoff 2023 |
| **Inducible YAP1::TFE3 endothelial cell lines** | In vitro, cellular | Doxycycline-inducible YT expression in endothelial cell lines | **Good for the cell-biology phenotype:** recapitulates EndMT, anoikis resistance, increased migration. Domain requirements mapped (requires TFE3 dimerization + DNA-binding; TEAD-independent for EndMT) | Murphy A et al., *Mol Oncol* 2026, PMID 40819258, PMCID PMC12936420 |
| **NIH3T3 and SW872 (human liposarcoma) ectopic expression** | In vitro, cellular | TC or YT expressed ectopically; RNA-seq and ChIP-seq | Models transcriptional output and transformation (soft-agar colony formation), not tissue context. Showed YT occupies **MiTF motifs** while TC occupies **EGR2 motifs** | Merritt N et al., *eLife* 2021, PMID 33913810; Neil & Kouskoff 2023; Li S et al. 2024 (used NIH3T3 for the *WWTR1::TFE3* variant) |
| **HEK293, MS1 (endothelial)** | In vitro | Used in the proteomic/genetic screen that identified YEATS2/ZZZ3 | Mechanistic only | Merritt 2021 |
| **Patient-derived EHE extended primary cultures** | In vitro, patient-derived | Multi-omic + functional characterisation; scRNA-seq, WGS, bulk RNA-seq; used as a TEAD-inhibitor testing platform. "*The cell cultures, relatively homogenous by single cell RNA-Seq, demonstrated established characteristics of EHE including increased proliferation, anchorage independent growth, as well as the overall gene expression profile and secondary genetic alterations seen in EHE*" | Best available human-derived system. **The abstract does not state whether any culture carries YAP1::TFE3** rather than TAZ-CAMTA1 — this needs verification before annotating as a YT model | Scalora N et al., *Sci Rep* 2025, PMID 41073554, PMCID PMC12514230 |
| **Mammary epithelial cell models of YAP1/WWTR1 fusions** | In vitro | Comparative dissection of YAP1 and WWTR1 fusion oncogenic function | Non-physiological lineage | Warden EA et al., *Cancer Lett* 2026, PMID 41991140, PMCID PMC13197963 |
| **Zebrafish** | Whole-organism | A doctoral thesis ("The zebrafish as a model for Epithelioid hemangioendothelioma", White Rose eTheses 37089) addresses EHE modelling in zebrafish | Not peer-review-published for YT as far as retrieved; treat as preliminary | — |

### Contrast: the much richer WWTR1::CAMTA1 toolkit (useful for comparative annotation)

- **Conditional endothelial GEMM:** Seavey CN, Pobbati AV, Hallett A, et al. "WWTR1(TAZ)-CAMTA1 gene fusion is sufficient to dysregulate YAP/TAZ signaling and drive epithelioid hemangioendothelioma tumorigenesis." *Genes Dev* 2021 (PMID 33766982, PMCID PMC8015722, DOI 10.1101/gad.348220.120) — "*TAZ-CAMTA1 is sufficient to drive EHE formation*" with "*exquisite specificity*", establishing "*a valid preclinical model for understanding the role of TAZ dysregulation*". Tet-off system with TC under CMV/TRE and tTA under the endothelial *Cdh5* promoter; also a FLEx/Cre-inducible system under the *WWTR1* promoter.
- **Cdkn2a-cooperation model and the first EHE cell lines:** Seavey CN et al., *Clin Cancer Res* 2023 (PMID 36598859).
- **mESC-derived endothelial differentiation with doxycycline-inducible TC** (Neil & Kouskoff 2023).
- **Xenografts:** NIH3T3 and SW872 cells expressing TC/YT implanted into mice; EHE cell line xenografts.

### Model limitations

1. **No endothelial-lineage, site-faithful YAP1::TFE3 GEMM exists.** The one *in vivo* model expresses the fusion in Nestin-positive neural progenitors and requires *Cdkn2a* loss — neither matches human disease, where the cell of origin is endothelial and *CDKN2A* status is unknown.
2. **No multifocal/metastatic phenotype** is reproduced, despite this being the dominant clinical feature (two-thirds of patients).
3. **No catalogued YAP1::TFE3 cell line.** A Cellosaurus query for "hemangioendothelioma" returned six lines — mEHE/CH5 (`CVCL_Y275`), EOMA (`CVCL_3507`), EOMA-GFP (`CVCL_3508`), TWNT-4 (`CVCL_W296`), TWNT-1 (`CVCL_J364`), LI90 (`CVCL_0390`) — **none annotated with a YAP1-TFE3 fusion**. (The TWNT/LI90 human lines are annotated to "epithelioid hemangioendothelioma" but are widely used as hepatic stellate cell lines; they should not be assumed to be fusion-positive EHE models without verification.)
4. **The indolent natural history is not modelled at all** — all current systems select for rapid transformation, the opposite of the clinical phenotype that most distinguishes this subtype.

### Research applications

Current models support: mapping the fusion's domain requirements (Cimino 2025); defining the TEAD-dependent vs TEAD-independent arms of the programme (Merritt 2021; Murphy 2026); identifying chromatin-modifier dependencies (ATAC complex); and drug testing (TEAD inhibitors, mTOR inhibitors, AMPK activators). They do **not** currently support studies of metastasis, dormancy, or the determinants of indolent vs aggressive behaviour — arguably the most clinically important open questions.

### Model databases

MGI (mouse), IMSR/KOMP/EuMMCR (strain repositories), Cellosaurus (cell lines), Alliance of Genome Resources (orthology), ZFIN (zebrafish). **No YAP1::TFE3 EHE strain or line was found deposited in any public repository during this session** — researchers must currently obtain models directly from the originating laboratories (Holland/Szulzewsky/Cimino for the RCAS/tv-a system; Hanna lab for the inducible endothelial lines; Tanas lab for the primary cultures; Rubin lab for the TC lines).

---

## Consolidated Ontology Term Suggestions

*(every CURIE below was looked up during this session; terms I could not verify are omitted rather than guessed)*

**Disease:** `NCIT:C177553 (Epithelioid Hemangioendothelioma with YAP1-TFE3 Gene Fusion)` · `NCIT:C3800 (Epithelioid Hemangioendothelioma)` · `MONDO:0015523 (epithelioid hemangioendothelioma)` *(parent; no subtype term exists)* · `MONDO:0016982 (angiosarcoma)` *(differential)* · `MONDO:0018712 (composite hemangioendothelioma)` *(differential)* · `MONDO:0006397 (Renal cell carcinoma associated with Xp11.2 translocations/TFE3 gene fusions)` *(differential)* · `MONDO:0017886 (MIT family translocation renal cell carcinoma)` *(differential)* · `NCIT:C177552 (Epithelioid Hemangioendothelioma with WWTR1-CAMTA1 Gene Fusion)` *(sibling entity)*

**Genes:** `HGNC:16262 (YAP1)` · `HGNC:11752 (TFE3)`

**Phenotypes:** `HP:0100742 (Vascular neoplasm)` · `HP:0002896 (Neoplasm of the liver)` · `HP:0100526 (Neoplasm of the lung)` · `HP:0033608 (Pulmonary nodule)` · `HP:0010622 (Neoplasm of the skeletal system)` · `HP:0002653 (Bone pain)` · `HP:0002756 (Pathologic fracture)` · `HP:0002202 (Pleural effusion)` · `HP:6001078 (Malignant pleural effusion)` · `HP:0002105 (Hemoptysis)` · `HP:0001903 (Anemia)` · `HP:0001824 (Weight loss)`

**Cell types:** `CL:0000071 (blood vessel endothelial cell)` · `CL:0002139 (endothelial cell of vascular tree)` · `CL:0000115 (endothelial cell)` · `CL:1001567 (lung endothelial cell)` · `CL:1000398 (endothelial cell of hepatic sinusoid)` · `CL:0002543 (vein endothelial cell)`

**Anatomy:** `UBERON:0002107 (liver)` · `UBERON:0002048 (lung)` · `UBERON:0001474 (bone element)` · `UBERON:0001981 (blood vessel)` · `UBERON:0002384 (connective tissue)`

**Biological processes / functions:** `GO:0035329 (hippo signaling)` · `GO:0035331 (negative regulation of hippo signaling)` · `GO:0003713 (transcription coactivator activity)` · `GO:0001837 (epithelial to mesenchymal transition)` · `GO:0043276 (anoikis)` · `GO:0001525 (angiogenesis)` · `GO:0004402 (histone acetyltransferase activity)` · `GO:0010484 (histone H3 acetyltransferase activity)` · `GO:0043992 (histone H3K9 acetyltransferase activity)` · `GO:0036408 (histone H3K14 acetyltransferase activity)` · `GO:0070775 (H3 histone acetyltransferase complex)`

**Chemicals:** `CHEBI:9168 (sirolimus)` · `CHEBI:75998 (trametinib)` · `CHEBI:71219 (pazopanib)`

**Interventions:** `NCIT:C64982 (Therapeutic Surgical Procedure)` · `NCIT:C15271 (Liver Transplantation)` · `NCIT:C15722 (Patient Observation)` *(= active surveillance / watchful waiting)* · `NCIT:C1212 (Sirolimus)` · `NCIT:C48387 (Everolimus)` · `NCIT:C77908 (Trametinib)` · `NCIT:C74547 (Pazopanib)` · `NCIT:C1953 (Recombinant Interferon Alfa-2b)`

**Taxon:** `NCBITaxon:10090 (Mus musculus)`

---

## Explicit Evidence Gaps

The following were searched for and **not found**; a knowledge base entry should record these as absent rather than unexamined:

1. A dedicated MONDO term for this entity.
2. Any incidence/prevalence estimate for the YAP1::TFE3 subtype specifically (only derivable as a fraction of EHE).
3. Any DNA-methylation classifier, metabolomic, lipidomic or spatial-transcriptomic study of this entity.
4. Any environmental, infectious, occupational or lifestyle risk or protective factor.
5. Any germline predisposition, familial case, or gene–environment interaction.
6. Any QoL or disability data specific to this subtype (only EHE-wide).
7. Any prospective therapeutic trial enrolling a meaningful number of YAP1::TFE3 patients (the trametinib trial contained **one**).
8. Any naturally occurring equivalent disease in a non-human species, or an OMIA entry.
9. Any catalogued YAP1::TFE3-positive cell line or publicly deposited mouse strain.
10. Any validated circulating/liquid-biopsy biomarker.
11. A dedicated radiology series describing imaging features of this subtype (imaging claims rest on case reports and secondary synthesis).

---

## Sources

- [Novel YAP1-TFE3 fusion defines a distinct subset of epithelioid hemangioendothelioma (Antonescu et al., Genes Chromosomes Cancer 2013; PMID 23737213)](https://pubmed.ncbi.nlm.nih.gov/23737213/)
- [YAP1-TFE3-fused hemangioendothelioma: a multi-institutional clinicopathologic study of 24 genetically-confirmed cases (Dermawan et al., Mod Pathol 2021; PMID 34381186)](https://www.nature.com/articles/s41379-021-00879-7)
- [The 2026 WHO Classification of Tumors of Soft Tissue and Bone: 6th Edition (Hornick et al., Am J Surg Pathol 2026; PMID 42839882)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13742349/)
- [Prognostic stratification of clinical and molecular epithelioid hemangioendothelioma subsets (Rosenbaum et al., Mod Pathol 2020; PMID 31537895)](https://pubmed.ncbi.nlm.nih.gov/31537895/)
- [TAZ-CAMTA1 and YAP-TFE3 alter the TAZ/YAP transcriptome by recruiting the ATAC histone acetyltransferase complex (Merritt et al., eLife 2021; PMID 33913810)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8143797/)
- [YAP1::TFE3 mediates endothelial-to-mesenchymal plasticity in epithelioid hemangioendothelioma (Murphy et al., Mol Oncol 2026; PMID 40819258)](https://doi.org/10.1002/1878-0261.70112)
- [C-terminal fusion partner activity contributes to the oncogenic functions of YAP1::TFE3 (Cimino et al., Sci Rep 2025; PMID 40887511)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12399754/)
- [Epithelioid hemangioendothelioma, an ultra-rare cancer: a consensus paper from the community of experts (Stacchiotti et al., ESMO Open 2021; PMID 34090171)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8182432/)
- [A Single Arm Phase 2 Trial of Trametinib in Patients With Locally Advanced or Metastatic Epithelioid Hemangioendothelioma (Schuetze et al., Clin Cancer Res 2024; PMID 38446990)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11377863/)
- [Systemic therapies in advanced epithelioid haemangioendothelioma (Frezza et al., Cancer Med 2021; PMID 33713582)](https://doi.org/10.1002/cam4.3807)
- [Activity of sirolimus in patients with progressive epithelioid hemangioendothelioma (Stacchiotti et al., Cancer 2021)](https://acsjournals.onlinelibrary.wiley.com/doi/full/10.1002/cncr.33247)
- [Epithelioid Hemangioendothelioma: Incidence, Mortality, Prognostic Factors, and Survival Analysis Using the SEER Database (Liu & He, J Oncol 2022; PMID 36157226)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9507694/)
- [Incidence, prevalence and treatment of patients with EHE in Canada — CanSaRCC/PRO_CARE (Weadick et al., Eur J Cancer 2025; PMID 41218239)](https://doi.org/10.1016/j.ejca.2025.116100)
- [Characteristics of patients with EHE: retrospective analysis of the Charité (Striefler et al., J Cancer Res Clin Oncol 2026; PMID 42435082)](https://doi.org/10.1007/s00432-026-06549-y)
- [Clinicopathological features, risk model and prognosis of 115 cases of epithelioid hemangioendothelioma (Zhang et al., Front Oncol 2025; PMID 40919137)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12408550/)
- [Epithelioid hemangioendothelioma — its history, clinical features, molecular biology and current therapy (Tsuchihashi & Baba, Jpn J Clin Oncol 2024; PMID 38555494)](https://academic.oup.com/jjco/article/54/7/739/7637964)
- [Loss of expression of YAP1 C-terminus as an ancillary marker (Anderson, Fletcher & Hornick, Mod Pathol 2021; PMID 34148063)](https://doi.org/10.1038/s41379-021-00854-2)
- [YAP1-TFE3 epithelioid hemangioendothelioma: a case without vasoformation and a new transcript variant (Puls et al., Virchows Arch 2015; PMID 25680571)](https://doi.org/10.1007/s00428-015-1730-y)
- [EHE with WWTR1::TFE3 gene fusion, a novel fusion variant (Li et al., Genes Chromosomes Cancer 2024; PMID 38380774)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11293803/)
- [CAMTA1-immunonegative epithelioid hemangioendotheliomas of the liver (Nie et al., Front Oncol 2025; PMID 40040722)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11876046/)
- [Hepatic YAP1-TFE3 Rearranged Epithelioid Hemangioendothelioma (Lotfalla et al., Case Rep Gastrointest Med 2019; PMID 31341686)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6612390/)
- [Nonvisceral YAP1::TFE3-Rearranged Inflammatory Spindle Cell PEComa (Malik et al., Am J Surg Pathol 2026; PMID 41521327)](https://doi.org/10.1097/pas.0000000000002509)
- [Epithelioid hemangioendotheliomas with TFE3 gene translocations are compossible with CAMTA1 gene rearrangements (Lee et al., Oncotarget 2016; PMID 26840265)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4884933/)
- [Monoclonality of multifocal epithelioid hemangioendothelioma of the liver (Errani et al., Cancer Genet 2012; PMID 22429593)](https://pubmed.ncbi.nlm.nih.gov/22429593/)
- [Current Model Systems for Investigating Epithelioid Haemangioendothelioma (Neil & Kouskoff, Cancers 2023; PMID 37296967)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10251951/)
- [WWTR1(TAZ)-CAMTA1 gene fusion is sufficient to dysregulate YAP/TAZ signaling (Seavey et al., Genes Dev 2021; PMID 33766982)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8015722/)
- [Loss of CDKN2A Cooperates with WWTR1(TAZ)-CAMTA1 (Seavey et al., Clin Cancer Res 2023; PMID 36598859)](https://doi.org/10.1158/1078-0432.ccr-22-2497)
- [EHE cell cultures are a platform for mechanistic and therapeutic investigation (Scalora et al., Sci Rep 2025; PMID 41073554)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12514230/)
- [Health-related quality of life and symptom burden of EHE patients (Weidema et al., Acta Oncol 2020; PMID 32476528)](https://pubmed.ncbi.nlm.nih.gov/32476528/)
- [Epithelioid hemangioendothelioma in children: EpSSG experience (Orbach et al., Pediatr Blood Cancer 2022; PMID 35841307)](https://doi.org/10.1002/pbc.29882)
- [ClinicalTrials.gov — SARC046 nab-sirolimus (NCT07104331)](https://clinicaltrials.gov/study/NCT07104331) · [VT3989 (NCT04665206)](https://clinicaltrials.gov/study/NCT04665206) · [Trametinib P10015/SARC033 (NCT03148275)](https://clinicaltrials.gov/study/NCT03148275) · [EURACAN EHE Registry (NCT06408441)](https://clinicaltrials.gov/study/NCT06408441)
- Ontology lookups: [OLS4](https://www.ebi.ac.uk/ols4) (MONDO, NCIT, GO, UBERON, CL, CHEBI, ORDO, NCBITaxon) · [HPO API](https://ontology.jax.org/api/hp/search) · [HGNC REST](https://rest.genenames.org) · [NCBI Gene E-utilities](https://eutils.ncbi.nlm.nih.gov) · [Cellosaurus API](https://api.cellosaurus.org)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 95 |
| Resolved | 95 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 20 |
| Quoted claims found in source | 17 |
| Quoted claims **not** found in source | 3 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 95 |
| On topic | 66 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:36157226` *(abstract only)*: "*The overall incidence was 0.230 per 1,000,000 person-years*"
  - closest text in source: "RESULTS: The overall incidence rate (IR) of EHE was 0.230 (95%confidence interval [CI] = 0.201-0.263) per 1,000,000 person-years"
- `PMC:PMC9507694` *(abstract only)*: "*The overall incidence was 0.230 per 1,000,000 person-years*"
  - closest text in source: "RESULTS: The overall incidence rate (IR) of EHE was 0.230 (95%confidence interval [CI] = 0.201-0.263) per 1,000,000 person-years"
- `PMID:40887511` *(abstract only)*: "*differing substantially from other YAP1 fusion tumors which showed spindled morphology*"
  - closest text in source: "Tumors induced by YAP1::TFE3 displayed a significantly different histomorphology compared to tumors induced by other YAP1 fusions or activated non-fusion YAP1"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:41258885` (1 mention) - Primary malignant melanoma with pseudovascular morphology: a diagnostic pitfall.
  - shared terms: clinical

Weighed against this report's own most characteristic terms: `ehe`, `tfe3`, `yap1`, `fusion`, `disease`, `hemangioendothelioma`, `patient`, `gene`, `subtype`, `tumour`, `yap1-tfe3`, `cell`, `epithelioid`, `exist`, `dermawan`, `clinical`, `cancer`, `camta1`, `verbatim`, `esmo`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1038/s41598-025-19453-1`: "*identified links to epigenetic modifying complexes, metabolic processes, and pointed to the importance of the extracellular matrix (ECM) in these tumors*"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 57 |
| Resolved | 54 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 54 |
| Terms named correctly | 54 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:157791` (1 mention)

54 of 57 terms resolved to a current term; the rest could not be looked up either way.