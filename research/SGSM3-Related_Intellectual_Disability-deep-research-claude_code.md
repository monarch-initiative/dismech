---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-23T01:14:57.973822'
end_time: '2026-12-23T01:20:14.827842'
duration_seconds: 316.85
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: SGSM3-Related Intellectual Disability
  mondo_id: MONDO:0980746
  category: Mendelian
  causal_genes: SGSM3
  omim_id: OMIM:620401
  synonyms: MRT84; SGSM3-related neurodevelopmental disorder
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
  web_search_requests: 2
  num_turns: 1
  total_cost_usd: 0.8918418349999999
  session_id: bd4a4ee1-bf93-4a62-93dd-ce1ddbea6dd6
  stop_reason: end_turn
  tool_calls: 68
  retrieval_calls: 68
  assistant_text_blocks: 9
citation_count: 13
reference_validation:
  total_references: 19
  verified: 19
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 2
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:37833060
  relevance_assessed: 19
  on_topic: 5
  off_topic: 3
  off_topic_references:
  - PMID:40035702
  - PMID:40930252
  - PMID:23586710
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 43
  verified: 36
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 35
  labels_matching: 34
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0980746
    reported_labels:
    - intellectual developmental disorder, autosomal recessive 84
    - direct check
    ontology_label: intellectual developmental disorder, autosomal recessive 84
  not_configured: 6
  not_configured_terms:
  - EXT_ID:17509819
  - MGI:1916238
  - MGI:1916329
  - MGI:7425970
  - RGD:735113
  - RGD:1353613
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** SGSM3-Related Intellectual Disability
- **MONDO ID:** MONDO:0980746 (if available)
- **Causal gene(s):** SGSM3
- **OMIM:** OMIM:620401
- **Synonyms:** MRT84; SGSM3-related neurodevelopmental disorder
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **SGSM3-Related Intellectual Disability** covering all of the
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

The PubMed, OMIM and PanelApp pages refused automated fetches, so I'm trying Europe PMC and other mirrors to get the abstracts and identifiers.

I've started two lookups in the background. One fetches the SGSM3 function papers and mouse-model data, and the other confirms the ontology term IDs. I'll write the report once both finish.

I'll run the OLS4 searches in batches, starting with the MONDO and first HP queries.

The first batch is back. Next are the remaining HP queries and the GO queries.

The HP and GO results are in. Last are CL, UBERON, NCIT and NCBITaxon.

All 38 lookups returned HTTP 200. Nearly every query had an exact label or exact synonym match in the top 3. Two need attention: the SGSM3 search returned a non-MONDO record, and "Speech Therapy" has no exact NCIT label.

| Query | CURIE | Label |
|---|---|---|
| SGSM3 (MONDO) | none usable | Top hit is `obo_id` "25228" (IRI identifiers.org/hgnc/25228), label "SGSM3". This is an HGNC gene record, not a MONDO disease ID. |
| intellectual developmental disorder, autosomal recessive 84 | MONDO:0980746 | intellectual developmental disorder, autosomal recessive 84 |
| MONDO:0980746 (direct check) | MONDO:0980746 | intellectual developmental disorder, autosomal recessive 84 (also returned by EFO and PRIDE with the same IRI) |
| Intellectual disability, mild | HP:0001256 | Mild intellectual disability (matched via exact synonym "Intellectual disability, mild") |
| Intellectual disability, moderate | HP:0002342 | Moderate intellectual disability (matched via exact synonym "Intellectual disability, moderate") |
| Global developmental delay | HP:0001263 | Global developmental delay |
| Hypotonia | HP:0001252 | Hypotonia |
| Short stature | HP:0004322 | Short stature |
| Abnormality of the face | HP:0000271 | Abnormality of the face |
| Behavioral abnormality | HP:0000708 | Atypical behavior (matched via exact synonym "Behavioral abnormality") |
| Aggressive behavior | HP:0000718 | Aggressive behavior |
| Prominent ear | HP:0000411 | Protruding ear (matched via exact synonym "Prominent ear") |
| Low-set ears | HP:0000369 | Low-set ears |
| Dolichocephaly | HP:0000268 | Dolichocephaly |
| Delayed ability to walk | HP:0031936 | Delayed ability to walk |
| Delayed speech and language development | HP:0000750 | Delayed speech and language development |
| Autosomal recessive inheritance | HP:0000007 | Autosomal recessive inheritance |
| Intellectual disability | HP:0001249 | Intellectual disability |
| Rab protein signal transduction | GO:0032482 | Rab protein signal transduction |
| GTPase activator activity | GO:0005096 | GTPase activator activity |
| endosomal transport | GO:0016197 | endosomal transport |
| early endosome | GO:0005769 | early endosome |
| regulation of endocytosis | GO:0030100 | regulation of endocytosis |
| neurogenesis | GO:0022008 | neurogenesis |
| cytoplasm | GO:0005737 | cytoplasm |
| neuron | CL:0000540 | neuron |
| brain | UBERON:0000955 | brain |
| central nervous system | UBERON:0001017 | central nervous system |
| Genetic Counseling | NCIT:C15240 | Genetic Counseling |
| Physical Therapy | NCIT:C15302 | Physical Therapy |
| Speech Therapy | none exact | No exact label in top 3. Top hit is NCIT:C19177 "Speech Therapist" (not clearly the same concept). |
| Occupational Therapy | NCIT:C121351 | Occupational Therapy |
| Special Education | NCIT:C159269 | Special Education |
| Whole Exome Sequencing | NCIT:C101295 | Whole Exome Sequencing |
| Homo sapiens | NCBITaxon:9606 | Homo sapiens |
| Mus musculus | NCBITaxon:10090 | Mus musculus |
| Danio rerio | NCBITaxon:7955 | Danio rerio |
| Rattus norvegicus | NCBITaxon:10116 | Rattus norvegicus |

Notes:
- **SGSM3:** no MONDO disease term came back for this gene symbol. The MONDO ID for the disorder is the one under the ID 84 query, MONDO:0980746.
- **Speech Therapy:** NCIT has no exact "Speech Therapy" label in the top 3. If you need a concept, NCIT:C19177 "Speech Therapist" is the closest, but it is a person, not a service.
- **Synonym matches:** where the query was a synonym, the label shown is the preferred label. These are HP:0001256, HP:0002342, HP:0000708 and HP:0000411.

URLs read: each query used the pattern https://www.ebi.ac.uk/ols4/api/search?q=<QUERY>&ontology=<ONT>&exact=false&rows=3, with spaces percent-encoded. The MONDO check used https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0980746. The ontology values were mondo, hp, go, cl, uberon, ncit and ncbitaxon.

The ontology terms are confirmed. I'm still waiting for the lookup of function papers and mouse models.

**1. JMG blog post (SGSM3 founder variant)**
URL read: https://blogs.bmj.com/jmg/wp-json/wp/v2/posts/1976 (post dated 2024-06-18, modified 2026-02-22)
- The post does not give a carrier frequency (no "1:52" anywhere), no variant nomenclature (no c./p. notation), and no counts beyond the one below.
- Key quote: "identifying an SGSM3 gene founder variant in 13 patients from 8 Ashkenazi Jewish families" (about 97 characters).
- It says the variant is homozygous and "shared by all affected members", and that it "likely impairs SGSM3 function".
- Phenotypes listed: "mild developmental delays, intellectual challenges, hypotonia, behavioral issues, and short stature."
- It links to the primary paper, https://jmg.bmj.com/content/61/3/289, which I did not fetch. The carrier frequency and nomenclature would need to come from that paper.

**2. Europe PMC search (RabGAP-5 / CIP85 / RabGAPLP / merlin-associated protein)**
URL read: the query URL given.
- The verbatim JSON reports hitCount 82. The model-extracted summary says "Total hits in the result list: 11", which contradicts the JSON. I trust the 82.
- Only about the first third of the JSON (roughly 39,800 of 117,000 characters) was returned verbatim. The rest is a model summary and is unverified.
- Verified from the verbatim text:
  - **Tanaka S et al., "Subversion of the host endocytic pathway by Legionella pneumophila-mediated ubiquitination of Rab5."** J Cell Biol, 2025 (224:4), PMID 40035702. Relevant because it concerns RabGAP-5 (an alias of SGSM3 per the Alliance record). Quote: "facilitates the recruitment of RabGAP-5, a Rab5-specific GAP" (about 60 characters).
  - **Zhang Y et al., "Long non-coding RNA CCRR controls cardiac conduction via regulating intercellular coupling."** PMID 30301979, DOI prefix s41467 (likely Nature Communications, 2018). Only the title and authors are verbatim. The CIP85 binding finding comes from the summary, not the verbatim text.
- Hits in the verbatim text that are not relevant: Hagiwara M 2025 (JBC, PMID 40930252, Rab5 S-nitrosylation), Li X 2024 (PMID 38892334), and Li D 2021 (PMID 33793070). Both Li papers are connexin/ncRNA reviews or studies.
- From the model-extracted summary only (unverified; not in the verbatim text):
  - Turkyilmaz A et al., "A Strong Candidate Gene for Nonsyndromic Intellectual Disability Phenotype: SGSM3." Clin Genet, 2025, PMID 39390489.
  - Ichioka F et al., 2005, RabGAPLP as an Alix/AIP1-interacting protein, Biosci Biotechnol Biochem, PMID 15849434.
  - Cochrane K et al., 2013, CIP85 and internalization of connexin43, Cell Commun Adhes, PMID 23586710.

**3. Europe PMC record EXT_ID:17509819 (PMID 17509819)**
URL read: the query URL given.
- Title: "Identification of three novel proteins (SGSM1, 2, 3) which modulate small G protein (RAP and RAB)-mediated signaling pathway."
- Authors: Yang H, Sasaki T, Minoshima S, Shimizu N.
- Journal: Genomics, 2007 Aug;90(2):249-260. DOI 10.1016/j.ygeno.2007.03.013. Not open access.
- Expression:
  - Human: "human SGSM2/3 are expressed ubiquitously in various tissues" (about 61 characters). "SGSM1 is expressed mainly in brain, heart, and testis." So brain is specifically reported for SGSM1, not SGSM3.
  - Mouse brain: "Sgsm1/2/3 are expressed in the neurons of central nervous system" (in situ hybridization and immunostaining).
- Interactions: "human SGSM1/2/3 proteins are coprecipitated with RAP and RAB subfamily members of the small G protein superfamily." The abstract also notes RUN and TBC motifs.
- Citation count: 52.

**4. Mouse Sgsm3 in MGI**
- MGI:1916238 is Prpf31 (pre-mRNA processing factor 31), not Sgsm3.
- The MGI search-tool page (searchtool/Search.do?query=Sgsm3) returned only the landing page with no result rows in the fetched text.
- Sgsm3 is MGI:1916329 (URL read: https://www.informatics.jax.org/marker/MGI:1916329). Symbol Sgsm3, name "small G protein signaling modulator 3". Synonyms: 1810012I01Rik, CIP85, Rutbc3. NCBI Gene 105835. Chr15 (GRCm39).
- Alleles: 18 in total. By type: Gene trapped 13, Endonuclease-mediated 1, Chemically induced (other) 1, Radiation induced 2, Targeted 1, plus 3 genomic mutations involving Sgsm3.
- Phenotype summary: "6 phenotypes from 1 allele in 1 genetic background". The fetched page does not list the MP terms. The endonuclease allele is presumably the IMPC allele in item 5.

**5. IMPC phenotypes for Sgsm3 knockout**
URL read: https://www.ebi.ac.uk/mi/impc/solr/genotype-phenotype/select?q=marker_symbol:Sgsm3&wt=json
- numFound = 13. Only 10 documents appear in the fetched text, so 3 are not shown.
- All 10 are for allele Sgsm3<em1(IMPC)Bay> (MGI:7425970), strain C57BL/6N, BCM center, homozygotes.
- Significant calls (MP term; procedure / parameter; sex; p-value):
  - abnormal heart left ventricle size; Echo / LVPWd; not_considered; 2.6e-8
  - thick ventricular wall; Echo / LVPWd; male; 1.5e-6
  - abnormal locomotor activation; Open Field / Center distance travelled; not_considered; 2.9e-7
  - hyperactivity; Open Field / Center distance travelled; female; 3.0e-7
  - abnormal locomotor activation; Open Field / Whole arena resting time; not_considered; 3.8e-7
  - hyperactivity; Open Field / Distance travelled - total; female; 9.7e-6
  - hyperactivity; Open Field / Whole arena resting time; female; 9.4e-6
  - abnormal anxiety-related response; Open Field / Percentage center movement time; not_considered; 1.2e-6
  - abnormal locomotor activation; Open Field / Distance travelled - total; not_considered; 1.0e-5
  - abnormal locomotor activation; Open Field / Number of center entries; not_considered; 2.3e-6

**6. Alliance orthologs for HGNC:25228 (SGSM3)**
URLs read: https://www.alliancegenome.org/api/gene/HGNC:25228 and https://www.alliancegenome.org/api/gene/HGNC:25228/orthologs
- The gene record gives the Alliance description "Implicated in autosomal recessive intellectual developmental disorder 84." It also lists synonyms RabGAP-5, CIP85, rabGAPLP and merlin-associated protein.
- The orthologs endpoint returned 8 stringent, high-confidence, best-score orthologs:
  - Mouse: Sgsm3, MGI:1916329
  - Rat: Sgsm3, RGD:735113
  - Zebrafish: sgsm3, ZFIN:ZDB-GENE-040426-2635
  - Fly: CG12241, FB:FBgn0038304
  - Worm: tbc-18, WB:WBGene00018281
  - Xenopus laevis: sgsm3.S, Xenbase:XB-GENE-965525; sgsm3.L, Xenbase:XB-GENE-17331260
  - Xenopus tropicalis: sgsm3, Xenbase:XB-GENE-965522
- RGD:1353613 in the gene record is the human gene's RGD cross-reference, not the rat ortholog.

# SGSM3-Related Intellectual Disability: Intellectual developmental disorder, autosomal recessive 84 (MRT84)

**How I read the request:** This report covers MONDO:0980746 (intellectual developmental disorder, autosomal recessive 84), OMIM 620401. It is caused by biallelic loss-of-function variants in **SGSM3** (small G protein signaling modulator 3; HGNC:25228; gene MIM 610440; NCBI Gene 27352).

**Limits of the sources:**
- The OMIM, PubMed, PanelApp and journal web pages refused automated access, so I could not read them directly.
- Abstracts and the open-access full text came through the Europe PMC API. Gene and protein facts came from UniProt, MGI, IMPC and the Alliance of Genome Resources.
- The original paper (Birnbaum et al. 2024) is not open access. Its per-feature phenotype counts and carrier frequency could not be read from source.
- Only two primary human reports exist: 15 patients from 9 families.

---

## 1. Disease information

**Overview.** MRT84 is a rare autosomal recessive neurodevelopmental disorder. UniProt (Q96HU1, disease section) summarises it as "mild to moderate intellectual disability, and mild global developmental delay," with "hypotonia, facial dysmorphism, short stature, and, in some patients, atypical behavior."

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0980746 (intellectual developmental disorder, autosomal recessive 84) |
| OMIM, phenotype | 620401 |
| OMIM, gene | 610440 |
| HGNC | HGNC:25228 |
| Orphanet, ICD-10/11, MeSH | No disease-specific code retrieved. It probably falls under generic codes for intellectual disability (not verified). |

**Synonyms:** MRT84; SGSM3-related neurodevelopmental disorder; intellectual developmental disorder, autosomal recessive 84 (from MalaCards and UniProt).

**Type of evidence:** All of it comes from individual patient case series, through exome sequencing studies:
- Birnbaum et al., *J Med Genet* 2024;61(3):289–293, PMID 37833060, DOI 10.1136/jmg-2023-109504.
- Turkyilmaz et al., *Clin Genet* 2025;107(2):196–200, PMID 39390489, PMC11725557.

There are no registry or aggregated epidemiological data.

## 2. Etiology

**Cause:** Homozygous loss-of-function variants in *SGSM3* (monogenic, autosomal recessive).
- Birnbaum et al. found "13 patients from 8 Ashkenazi Jewish families" who all carried "the same homozygous frameshift variant in SGSM3," which "co-segregated with disease in all available family members" (PMID 37833060, from the abstract).

**Genetic risk factors:**
- **Ashkenazi Jewish founder variant:** NM_015705.6 c.981dup, p.(Glu328ArgfsTer90). This nomenclature is as cited in PMID 39390489.
- **Turkish variant:** NM_015705.6 c.1576C>T, p.(Arg526Ter), found in a consanguineous family (PMID 39390489).
- **Consanguinity or a founder population** is the main risk context.

**Environmental risk factors:** None known and none expected for this Mendelian disorder.

**Protective factors and gene–environment interactions:** None reported.

**Not disease risk — do not confuse:** Population association studies of an *SGSM3* 3′UTR insertion/deletion polymorphism and of breast cancer loci are not about MRT84. Examples: PMID 23918301 (hepatocellular carcinoma), PMID 29693742 (bladder cancer), PMID 27432265 (breast cancer).

## 3. Phenotypes

Turkyilmaz et al. (PMID 39390489) summarise the founder cohort only in narrative form: "most of the patients had mild to moderate ID, short stature, mild dysmorphic features, and behavioral abnormalities." The 13 Ashkenazi patients have no frequency counts in any retrievable source, so the frequencies below are qualitative.

| Phenotype | HPO term | Frequency | Onset, severity and course | Source |
|---|---|---|---|---|
| Intellectual disability | HP:0001249 (Intellectual disability) | Core feature (15/15 implied by ascertainment) | Childhood; mild to moderate; static | PMID 37833060, 39390489 |
| Mild ID | HP:0001256 (Mild intellectual disability) | Common | — | PMID 37833060 |
| Moderate ID | HP:0002342 (Moderate intellectual disability) | Some patients | — | PMID 37833060 |
| Global developmental delay | HP:0001263 (Global developmental delay) | Common; "mild" | Infancy | PMID 37833060 |
| Delayed walking | HP:0031936 (Delayed ability to walk) | 2/2 Turkish siblings (walked at 2 years) | Infancy | PMID 39390489 |
| Delayed speech | HP:0000750 (Delayed speech and language development) | 1/2 Turkish siblings (single words at 2 years) | — | PMID 39390489 |
| Hypotonia | HP:0001252 (Hypotonia) | Frequent in the founder cohort | Infancy | PMID 37833060 |
| Short stature | HP:0004322 (Short stature) | Frequent; 2/2 Turkish siblings (−1.98 and −1.85 SDS, which is borderline) | Childhood | PMID 37833060, 39390489 |
| Behavioural abnormalities | HP:0000708 (Atypical behavior) | "Some patients" | Childhood | PMID 37833060; UniProt |
| Aggression and irritability | HP:0000718 (Aggressive behavior) | 1/2 Turkish siblings | Adult | PMID 39390489 |
| Mild facial dysmorphism | HP:0000271 (Abnormality of the face) | "Mild"; no consistent gestalt | Congenital | UniProt; PMID 39390489 |
| Protruding ears | HP:0000411 (Protruding ear) | 1/2 Turkish siblings | — | PMID 39390489 |
| Low-set ears | HP:0000369 (Low-set ears) | 1/2 Turkish siblings | — | PMID 39390489 |
| Dolichocephaly | HP:0000268 (Dolichocephaly) | 1/2 Turkish siblings | — | PMID 39390489 |

**Pertinent negatives in the Turkish siblings:**
- Normal brain MRI, hearing and eye examinations.
- Head circumference within normal limits (−1.13 and −0.33 SDS).
- Seizures and EEG were not reported.

**Findings of uncertain relation:** The 36-year-old sibling had grade 1 hepatosteatosis, left ventricular hypertrophy and hypertension (PMID 39390489). These are interesting given the cardiac signals in the knockout mouse (section 15), but are unproven as part of the disease.

**Quality of life:** No formal measures exist. The older Turkish patient "was not able to read and write," which implies lifelong need for support (PMID 39390489).

## 4. Genetic and molecular information

**Gene:** *SGSM3*, on chromosome 22q13.1 (hg19 chr22:40,803,844 for the Turkish variant).
- Transcript: MANE Select ENST00000248929 / NM_015705.6.
- Protein: NP_056520.2; UniProt Q96HU1; 749 amino acids, about 85.4 kDa.
- Aliases: MAP (merlin-associated protein), RUTBC3, RabGAPLP, RabGAP-5, CIP85.
- Domains: Rab-GAP TBC (residues 114–305), coiled coil (415–439), SH3 (480–539), RUN (555–718) (UniProt).

**Pathogenic variants**

| Variant | Type | Zygosity and population | Classification | Allele frequency |
|---|---|---|---|---|
| c.981dup p.(Glu328ArgfsTer90) | Frameshift, predicted to truncate before the SH3 and RUN domains | Homozygous; 13 patients, 8 Ashkenazi Jewish families | Pathogenic or likely pathogenic, as reported by the authors | Founder variant. A search-engine summary gave about 1 in 52 Ashkenazi carriers, but I could not confirm this in a primary source. PanelApp reportedly notes no gnomAD homozygotes (also unverified). |
| c.1576C>T p.(Arg526Ter) | Nonsense in exon 14; deletes residues 526–749 (UniProt VAR_091343), including the RUN domain | Homozygous; 2 Turkish brothers; consanguineous parents | Likely pathogenic under ACMG: PVS1_Moderate, PM2_Supporting, PP1_Supporting, PM3_Moderate | gnomAD v4.1.0: 0.0003105%. Absent from 3,000 Turkish in-house exomes (PMID 39390489). |

- **Origin:** Germline, inherited from heterozygous parents. Carriers are unaffected.
- **Functional consequence:** Predicted loss of function. Birnbaum et al. describe the variant as likely to impair SGSM3 function. No functional assay has been published, and Turkyilmaz et al. state that functional studies are required.
- **Modifier genes, epigenetic changes, chromosomal abnormalities:** None reported. I did not retrieve DECIPHER data on 22q13.1 deletions that include *SGSM3*.
- **Gene curation:**
  - PanelApp Australia rates *SGSM3* green (high evidence) for biallelic intellectual disability. Other panels rate it amber.
  - This comes from search summaries; the PanelApp page itself could not be fetched.

## 5. Environmental information

No environmental, lifestyle or infectious contributors are known. This section is not applicable to this monogenic disorder.

## 6. Mechanism and pathophysiology

**Causal chain (much of it inferred):**

1. **Biallelic truncating *SGSM3* variants** (c.981dup or c.1576C>T) lead to premature stop codons.
   - Demonstrated: the genotypes and their segregation (PMID 37833060, 39390489).
2. **Premature stop codons are predicted to cause loss of SGSM3 protein.** This could happen through nonsense-mediated decay, or through truncated proteins that lack the SH3 and RUN domains.
   - Inferred: no mRNA or protein studies in patients.
3. **Loss of SGSM3's GTPase-activating activity** leads to reduced control of Rab5 and dysregulated early endocytic trafficking.
   - Inferred from normal function. UniProt describes SGSM3 as a "GTPase-activating protein (GAP) specific for Rab5 small GTPase… controlling trafficking through the early endocytic pathway."
   - Branch: SGSM3 also coprecipitates with RAP and RAB small G proteins (Yang et al. 2007, PMID 17509819). Loss of SGSM3 may therefore also disturb **Rap signalling** through the RUN domain.
   - Branch: SGSM3 (as CIP85) binds connexin 43 (GJA1) and promotes its degradation. In heart, this has been shown in rats and in cells (PMID 28716730, 29577900); its role in brain is unknown.
4. **Disturbed endosomal and Rab/Rap signalling in neurons** is hypothesised to impair neuronal development and synaptic function.
   - Inferred. Mouse *Sgsm3* is "expressed in the neurons of central nervous system" (PMID 17509819). Birnbaum et al. place SGSM3 alongside RAP and RAB genes already known to cause neurodevelopmental disorders.
5. **This results in intellectual disability, developmental delay, hypotonia and behavioural abnormalities.**
   - Separately, an unknown mechanism leads to short stature. Birnbaum et al. say further research is needed on how SGSM3 affects "neurodevelopmental processes and the regulation of growth."

**Checklist of mechanism categories**
- **Pathways:** Rab protein signal transduction, GO:0032482 (Rab protein signal transduction); Rap signalling; RAS superfamily signalling.
- **Molecular function:** GO:0005096 (GTPase activator activity).
- **Cellular processes:** GO:0016197 (endosomal transport); GO:0030100 (regulation of endocytosis); hypothesised GO:0022008 (neurogenesis).
- **Protein dysfunction:** Truncation, leading to predicted loss of function.
- **Other categories:** No data on metabolic, immune or tissue-damage mechanisms, epigenetics, omics or single-cell studies in patients.
- **Other SGSM3 interactions (UniProt, from interaction and in vitro studies):** RAB3A, RAB4A, RAB5A, RAB8A, RAB11A, RAP1A/B, RAP2A/B, PDCD6IP (ALIX) and GJA1. SGSM3 also interacts with the NF2 protein merlin and may support NF2-mediated growth suppression.
- **Cell type:** CL:0000540 (neuron), inferred.

## 7. Anatomical structures affected

- **Primary:** UBERON:0001017 (central nervous system) and UBERON:0000955 (brain). The effect is functional; brain MRI was normal in both Turkish siblings, and no imaging data for the founder cohort were retrieved.
- **Secondary:** Skeletal growth (short stature); mild craniofacial dysmorphism.
- **Cell level:** CL:0000540 (neuron), inferred from mouse expression data (PMID 17509819).
- **Subcellular:**
  - GO:0005737 (cytoplasm), per UniProt.
  - GO:0005769 (early endosome), the predicted site of Rab5 action; inferred.
  - UniProt also lists cytosol, Golgi apparatus and gap junction annotations.
- **Expression:** Human SGSM2/3 "are expressed ubiquitously in various tissues" (PMID 17509819).
- **Lateralisation:** Not applicable (systemic and symmetric).

## 8. Temporal development

- **Onset:** Congenital or infantile; developmental delay is evident in infancy (for example, sitting at 8 months and walking at 2 years; PMID 39390489).
- **Course:** Appears static and non-progressive. The oldest reported patient was 36 years old, with no regression described.
- **Stages, remission and critical periods:** Not defined. Early developmental intervention is the logical window, but this is not evidence-based for this specific disorder.

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance). Parents are heterozygous carriers.
- **Penetrance:** Appears complete in homozygotes: co-segregation in all relatives tested, and an unaffected heterozygous brother in the Turkish family.
- **Expressivity:** Variable (mild versus moderate ID; behaviour present in only some patients).
- **Anticipation and mosaicism:** None reported.
- **Founder effect:** Yes, in Ashkenazi Jews (c.981dup, 8 families).
- **Consanguinity:** First-cousin parents in the Turkish family.
- **Prevalence and incidence:** Unknown. Fifteen patients from nine families have been reported worldwide (PMID 39390489).
- **Expected frequency:** If the unconfirmed carrier frequency of about 1 in 52 is correct, about 1 in 10,800 Ashkenazi births would be homozygous. That would mean the disorder is under-diagnosed. This is my own calculation from an unverified figure.
- **Sex ratio:** The two Turkish patients are male. The sex breakdown of the Ashkenazi cohort was not retrieved, and none is expected for an autosomal disorder.

## 10. Diagnostics

- **Genetic testing is the only way to diagnose it.** Both reports used exome sequencing (proband-only or trio) with filtering for rare deleterious variants. Suggested NCIT term: NCIT:C101295 (Whole Exome Sequencing).
- **Recommended approach:** Exome or genome sequencing, or an intellectual disability gene panel that includes *SGSM3* (it is on PanelApp ID panels), for any individual with unexplained ID.
  - For Ashkenazi Jewish patients, a targeted test for c.981dup is reasonable.
  - Chromosomal microarray, karyotype, FISH, mtDNA testing and repeat-expansion testing are not diagnostic for this disorder. They are standard first-tier tests in ID workup and would exclude other causes.
- **Biomarkers, laboratory tests, imaging:** No specific findings. MRI was normal in the Turkish siblings.
- **Clinical criteria:** None established.
- **Differential diagnosis:** Other autosomal recessive and nonsyndromic causes of ID, especially other RAB/RAP-pathway disorders. Turkyilmaz et al. call SGSM3 "a strong candidate gene for nonsyndromic ID."
- **Screening:** Ashkenazi carrier panels could include this variant. I found no source documenting that they currently do.

## 11. Outcome and prognosis

- **Survival:** No early mortality has been reported. Patients have survived into adulthood (36 years), but there are no survival data.
- **Morbidity:** Lifelong intellectual disability, from mild to moderate. One adult was illiterate and had aggressive behaviour (PMID 39390489).
- **Possible later complications:** Hepatosteatosis, left ventricular hypertrophy and hypertension in one adult. Whether these relate to the disorder is unknown.
- **Prognostic factors and biomarkers:** None known.

## 12. Treatment

There is no disease-specific therapy, and there are no clinical trials for this disorder (I found no NCT entries). Management is supportive, following general practice for intellectual disability; this is not specific to SGSM3.

- Early developmental intervention and special education: NCIT:C159269 (Special Education).
- Physical therapy for hypotonia and motor delay: NCIT:C15302 (Physical Therapy).
- Occupational therapy: NCIT:C121351 (Occupational Therapy).
- Speech and language therapy: no exact NCIT term confirmed.
- Behavioural or psychiatric management of aggression and irritability.
- Growth monitoring.
- Genetic counselling: NCIT:C15240 (Genetic Counseling).

There is no information on gene, RNA or targeted therapy, or on pharmacogenomics.

## 13. Prevention

- **Primary and secondary prevention:** Carrier screening (especially in Ashkenazi Jewish and consanguineous couples), prenatal diagnosis and preimplantation genetic testing are possible once familial variants are known.
- **Recurrence risk:** 25% for each pregnancy when both parents are carriers, which is standard for autosomal recessive inheritance.
- **Cascade testing:** Testing relatives of known carriers.
- **Tertiary prevention:** Monitoring behaviour and growth. Possibly cardiovascular and metabolic surveillance in adults, given one report of left ventricular hypertrophy, hypertension and hepatosteatosis; this is speculative.
- **Vaccines, prophylaxis, public-health measures:** Not applicable.

## 14. Other species and natural disease

- I found no naturally occurring disease in animals; OMIA was not searched.
- **Orthologs** (Alliance of Genome Resources, stringent best-score matches):

| Species | Gene | ID |
|---|---|---|
| Mouse, NCBITaxon:10090 (Mus musculus) | *Sgsm3* | MGI:1916329; NCBI Gene 105835 |
| Rat, NCBITaxon:10116 (Rattus norvegicus) | *Sgsm3* | RGD:735113 |
| Zebrafish, NCBITaxon:7955 (Danio rerio) | *sgsm3* | ZFIN:ZDB-GENE-040426-2635 |
| *Drosophila* | *CG12241* | FBgn0038304 |
| *C. elegans* | *tbc-18* | WBGene00018281 |
| *Xenopus laevis* | *sgsm3.S / sgsm3.L* | — |
| *Xenopus tropicalis* | *sgsm3* | — |

- Zoonotic potential: not applicable.

## 15. Model organisms

**Mouse knockout:** *Sgsm3*<sup>em1(IMPC)Bay</sup> (MGI:7425970), on a C57BL/6N background, made by IMPC/BCM. MGI lists 18 *Sgsm3* alleles in total, mostly gene traps.

IMPC reported these significant phenotypes in homozygotes (10 of 13 calls retrieved):

| Phenotype | Test | Sex | p-value |
|---|---|---|---|
| Hyperactivity / abnormal locomotor activation | Open field, total distance | Females | 9.7e-6 |
| Hyperactivity / abnormal locomotor activation | Open field, centre distance | Females | 3.0e-7 |
| Hyperactivity / abnormal locomotor activation | Open field, resting time | Females | 9.4e-6 |
| Abnormal anxiety-related response | Percentage of time moving in the centre | Not specified | 1.2e-6 |
| Thick ventricular wall / abnormal left ventricle size | Echocardiography, LVPWd | Males | 1.5e-6 |

**How well the mouse matches the human disease:**
- The behavioural abnormalities partly parallel the human behavioural features.
- The cardiac phenotype is notable given the left ventricular hypertrophy in one patient.
- No cognitive, growth or brain-histology data were retrieved.
- This is model-organism evidence and has not been characterised in a dedicated publication.

**Rat and cell models (cardiac, not neurodevelopmental):**
- SGSM3 binds Cx43 and contributes to its degradation after myocardial infarction (PMID 28716730).
- Kenpaullone protected cardiomyocytes by inhibiting SGSM3-mediated Cx43 degradation (PMID 29577900).
- SGSM3 knockdown attenuated apoptosis in hypoxic rat mesenchymal stem cells (PMID 32271805).

**Gaps:** No zebrafish, fly, worm or iPSC/organoid models of MRT84 were found.

---

## Key evidence quotes

- PMID 37833060: "13 patients from 8 Ashkenazi Jewish families" carried "the same homozygous frameshift variant in SGSM3" (abstract, quoted through Europe PMC).
- PMID 39390489: identified a "novel homozygous stop-gain" variant, NM_015705.6: c.1576C>T: p.(Arg526Ter); the authors report "15 cases from a total of nine families in two different populations (Turkish and Ashkenazi Jews)."
- PMID 17509819: "human SGSM1/2/3 proteins are coprecipitated with RAP and RAB subfamily members"; "Sgsm1/2/3 are expressed in the neurons of central nervous system."
- UniProt Q96HU1: "GTPase-activating protein (GAP) specific for Rab5 small GTPase… controlling trafficking through the early endocytic pathway."

## Sources

- Birnbaum R et al. *J Med Genet* 2024;61:289–293. PMID 37833060. https://jmg.bmj.com/content/61/3/289
- Turkyilmaz A et al. *Clin Genet* 2025;107:196–200. PMID 39390489, PMC11725557. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11725557/fullTextXML
- Yang H et al. *Genomics* 2007;90:249–260. PMID 17509819
- Cardiac and rat studies: PMID 28716730, 29577900, 32271805
- UniProt Q96HU1: https://rest.uniprot.org/uniprotkb/Q96HU1.txt
- MGI Sgsm3: https://www.informatics.jax.org/marker/MGI:1916329
- IMPC phenotypes: https://www.ebi.ac.uk/mi/impc/solr/genotype-phenotype/select?q=marker_symbol:Sgsm3&wt=json
- Alliance orthologs: https://www.alliancegenome.org/api/gene/HGNC:25228/orthologs
- MalaCards: https://malacards.org/card/intellectual_developmental_disorder_autosomal_recessive_84
- PanelApp Australia: https://panelapp-aus.org/panels/250/gene/SGSM3 (search summary only; page not accessible)
- JMG blog: https://blogs.bmj.com/jmg/wp-json/wp/v2/posts/1976
- Ontology IDs checked with EBI OLS4: https://www.ebi.ac.uk/ols4/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 19 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 19 |
| On topic | 5 |
| Off topic | 3 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:37833060` *(abstract only)*: "co-segregated with disease in all available family members"
  - closest text in source: "The variant co-segregated with the disease in all available family members"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:40035702` (1 mention) - Subversion of the host endocytic pathway by Legionella pneumophila-mediated ubiquitination of Rab5.
  - shared terms: disease, protein
- `PMID:40930252` (1 mention) - Nitric oxide regulates phagocytosis through S-nitrosylation of Rab5.
  - shared terms: protein
- `PMID:23586710` (1 mention) - The connexin43-interacting protein, CIP85, mediates the internalization of connexin43 from the plasma membrane.
  - shared terms: protein

Weighed against this report's own most characteristic terms: `sgsm3`, `patient`, `disorder`, `gene`, `intellectual`, `disability`, `variant`, `ashkenazi`, `turkish`, `developmental`, `autosomal`, `recessive`, `mild`, `phenotype`, `moderate`, `carrier`, `disease`, `mouse`, `protein`, `delay`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 43 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 35 |
| Terms named correctly | 34 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0980746` (8 mentions) - the report calls it "intellectual developmental disorder, autosomal recessive 84", "direct check"; MONDO calls it **intellectual developmental disorder, autosomal recessive 84**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0980746` - called "intellectual developmental disorder, autosomal recessive 84", "direct check"
- `HP:0001256` - called "Intellectual disability, mild", "Mild intellectual disability"
- `HP:0002342` - called "Intellectual disability, moderate", "Moderate intellectual disability"
- `HP:0000708` - called "Behavioral abnormality", "Atypical behavior"
- `HP:0000411` - called "Prominent ear", "Protruding ear"
- `HGNC:25228` - called "SGSM3", "HGNC"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:17509819` (1 mention), reported as "PMID 17509819"
- `MGI:1916238` (1 mention)
- `MGI:1916329` (6 mentions)
- `MGI:7425970` (2 mentions)
- `RGD:735113` (2 mentions), reported as "Sgsm3"
- `RGD:1353613` (1 mention)