---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T08:10:46.834974'
end_time: '2026-12-26T08:14:33.580152'
duration_seconds: 226.75
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Uncombable Hair Syndrome 2
  mondo_id: MONDO:0014989
  category: Mendelian
  causal_genes: TGM3
  omim_id: OMIM:617251
  synonyms: TGM3 uncombable hair syndrome; UHS2; uncombable hair syndrome 2; UHS2;
    uncombable hair syndrome caused by mutation in TGM3; uncombable hair syndrome
    type 2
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
  web_search_requests: 7
  num_turns: 15
  total_cost_usd: 0.87480716
  session_id: b4da0e24-823e-4f83-b9b5-52b7eb322a04
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 82
  retrieval_calls: 80
  assistant_text_blocks: 1
citation_count: 11
reference_validation:
  total_references: 8
  verified: 8
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 8
  on_topic: 8
  validator_version: 0.8.0
term_validation:
  total_terms: 47
  verified: 43
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 32
  labels_matching: 28
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: CHEBI:16349
    reported_labels:
    - L-citrulline, the product of the upstream PADI3 step
    ontology_label: L-citrulline
  - term_id: NCBITaxon:10090
    reported_labels:
    - Naturally occurring mouse mutant:** In Mus musculus
    ontology_label: Mus musculus
  labels_variant: 2
  not_configured: 3
  not_configured_terms:
  - ORPHA:1410
  - MGI:98732
  - MGI:5436399
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Uncombable Hair Syndrome 2
- **MONDO ID:** MONDO:0014989 (if available)
- **Causal gene(s):** TGM3
- **OMIM:** OMIM:617251
- **Synonyms:** TGM3 uncombable hair syndrome; UHS2; uncombable hair syndrome 2; UHS2; uncombable hair syndrome caused by mutation in TGM3; uncombable hair syndrome type 2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Uncombable Hair Syndrome 2** covering all of the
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

# Uncombable Hair Syndrome 2 (UHS2; TGM3-related): Research Report

**How I scoped this:** This report covers MONDO:0014989 (uncombable hair syndrome 2), OMIM 617251. It is caused by biallelic pathogenic variants in **TGM3** (HGNC:11779, transglutaminase 3, chromosome 20p13). It does not cover UHS1 (PADI3, OMIM 191480) or UHS3 (TCHH, OMIM 617252). Where a fact exists only for UHS in general, or for the Tgm3 mouse, I say so.

**Limits on sources and evidence:** Only three TGM3-positive patients have been reported, in two papers (PMID 27866708; PMID 36044230). No clinical description specific to TGM3 patients is available outside the 2016 supplementary case reports, which I could not read. Most clinical, natural-history and diagnostic content therefore comes from the UHS literature across all genes. Some quotes from the PMC full texts are short fragments because the retrieval tool limited verbatim length. A few details came only from a model summary of the full text, and I mark those as unverified.

---

## 1. Disease Information

**Overview.** UHS is a rare hair shaft anomaly of childhood. The original report describes it this way: *"UHS is characterized by dry, frizzy, spangly, and often fair hair that is resistant to being combed flat"* (Basmanav et al., Am J Hum Genet 2016;99:1292–1304, PMID 27866708, https://pmc.ncbi.nlm.nih.gov/articles/PMC5142115). UHS2 is the form caused by biallelic **TGM3** variants. TGM3 encodes the hair and epidermal transglutaminase that cross-links trichohyalin and keratin intermediate filaments in the hair shaft (MedlinePlus TGM3, https://medlineplus.gov/genetics/gene/tgm3).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0014989 (uncombable hair syndrome 2); parent MONDO:0008621 (uncombable hair syndrome) | OLS4 lookup; NCBI MedGen https://ncbi.nlm.nih.gov/medgen/934616 |
| OMIM | 617251 (UHS2). Related: 191480 (UHS1/PADI3), 617252 (UHS3/TCHH) | MedGen; NORD https://rarediseases.org/mondo-disease/uncombable-hair-syndrome-2/ |
| Orphanet | ORPHA:1410 (uncombable hair syndrome, the umbrella entry) | GARD record https://rarediseases.info.nih.gov/assets/singles/5404.json |
| ICD-10/ICD-11, MeSH | Not retrieved in this session | — |

**Synonyms:** UHS2; TGM3 uncombable hair syndrome; uncombable hair syndrome type 2. Synonyms for the umbrella UHS entry are "spun glass hair", "pili trianguli et canaliculi" and "unmanageable hair syndrome" (MedlinePlus, https://medlineplus.gov/genetics/condition/uncombable-hair-syndrome).

**Data source type:** All knowledge comes from aggregated case reports and series of individual patients (n=3 with TGM3) and from disease-level resources (OMIM, MedGen, MedlinePlus). No EHR-based data exist.

---

## 2. Etiology

- **Causal factor:** Monogenic. Biallelic (homozygous or compound heterozygous) loss-of-function variants in TGM3 cause the disease. *"All of these individuals carry homozygous or compound heterozygous mutations in one of these three genes"* (PMID 27866708).
- **Genetic risk factors:** The only one is the biallelic TGM3 genotype. Consanguinity raises the chance of homozygosity, as in any recessive disorder, but no TGM3-specific consanguinity data were retrieved.
- **Environmental risk factors:** None reported.
- **Protective factors (genetic or environmental):** None reported.
- **Gene–environment interactions:** None reported. CTD and GxE data for this disease were not retrieved.

---

## 3. Phenotypes

None of the published TGM3 patients has phenotype-frequency data. The descriptions below come from UHS across all genes.

| Phenotype | HPO term | Type | Onset / course | Frequency / notes | Source |
|---|---|---|---|---|---|
| Hair cannot be combed flat; stands away from the scalp | HP:0030056 (Uncombable hair) | Clinical sign | Infancy to about age 3, possibly as late as 12; improves with age | Defining feature (all patients) | PMID 27866708; MedlinePlus |
| Dry hair | HP:0011359 (Dry hair) | Sign | Childhood | Frequent | PMID 27866708 ("dry, frizzy, spangly") |
| Light-coloured hair (silvery, blond or straw-coloured) | HP:0002286 (Fair hair) | Sign | Childhood | "often fair" | PMID 27866708 |
| Coarse, wiry texture | HP:0002208 (Coarse hair) (closest; no "wiry hair" term found) | Sign | Childhood | Common | PMID 27866708, Introduction: "dry, frizzy, and wiry" |
| Longitudinal grooves on the hair shaft and a triangular or heart-shaped cross-section on SEM | HP:0002235 (Pili canaliculi) | Microscopy finding | Present while the hair is affected | Seen in ≥50% of hairs examined (diagnostic threshold); MedlinePlus gives 50–100% of strands | PMID 27866708; MedlinePlus |
| General hair shaft abnormality | HP:0001595 (Abnormal hair morphology) | Sign | — | — | — |
| Inheritance | HP:0000007 (Autosomal recessive inheritance) | — | — | — | PMID 36044230 |
| Onset | HP:0003593 (Infantile onset) / HP:0011463 (Childhood onset) | — | — | — | MedlinePlus |

- **Negative findings:** The hair *"is not more fragile or brittle than normal hair"* (PMID 27866708). MedlinePlus says "Only scalp hair is affected" and that the hair grows at a normal or slightly slower rate.
- **Rare associations in UHS generally:** Ectodermal dysplasia, retinitis pigmentosa, juvenile cataract and polydactyly have been reported, but UHS "typically manifests as an isolated hair anomaly" (PMID 36044230). None has been reported with TGM3.
- **Quality of life:** No formal QoL studies (EQ-5D, SF-36) were found. The impact is cosmetic and psychosocial, and it lessens as the hair improves with age.

---

## 4. Genetic / Molecular Information

**Causal gene.** TGM3, HGNC:11779, transglutaminase 3, 20p13. The protein (TGase 3, also called TGE) is made as a zymogen and activated by proteolysis and calcium. It catalyses γ-glutamyl-ε-lysine isopeptide cross-links (MedlinePlus TGM3; John et al. 2012, PMID 22496784).

**Reported pathogenic variants (all germline)**

| Variant (NM_003245, per the 2016 paper) | Type | Zygosity | gnomAD MAF | Functional / in silico evidence | Source |
|---|---|---|---|---|---|
| c.1351C>T, p.(Gln451*) | Nonsense (truncating) | Homozygous | Not reported | In HEK293T cells, TGM3 activity was 0.10 ± 0.04 vs. WT 0.84 ± 0.45 (mock 0.07 ± 0.02). The mutant "did not differ from the mock transfected negative control". The truncated protein is about 40 kDa vs. 70 kDa for WT | PMID 27866708 (Fig. 7C); homozygosity confirmed in PMID 36044230 |
| c.1966C>T, p.(Arg656Trp), rs151074346 | Missense | Compound heterozygous (in trans with the next variant) | 5.00 × 10⁻⁴ | 3D model: *"The Arg656Trp substitution will most likely not affect protein stability"*; reduces surface charge of barrel-2 domain | PMID 36044230 |
| c.1993C>T, p.(Arg665Trp), rs150949349 | Missense | Compound heterozygous | 3.16 × 10⁻³ | 3D model: loses two hydrogen bonds; *"Both hydrogen bonds are lost by mutation to Trp"*; destabilises barrel-2/core contact | PMID 36044230 (Fig. 4 legend numbers residues 655/656, an unexplained discrepancy with the text) |

- **Patient ancestry:** According to an unverified model summary of the 2016 full text, the homozygous p.Gln451* patient was a Turkish male. The 2022 paper gives no ancestry, sex or age for the compound heterozygous patient.
- **ACMG/ClinVar classification:** The authors call all three variants "pathogenic". ClinVar entries were not retrieved in this session.
- **Functional consequence:** Loss of function. Truncation abolishes enzyme activity. The missense variants are predicted to destabilise the protein or change its surface.
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported. DECIPHER and ENCODE were not queried.
- **Genetic heterogeneity:** Of 107 index patients with suspected UHS, 80 (74.8%) were genetically solved: 76 with PADI3, 2 with TGM3 and 2 with TCHH. *"2 carried 3 pathogenic variants in TGM3"* (Basmanav et al., JAMA Dermatol 2022;158:1245–1253, PMID 36044230, https://pmc.ncbi.nlm.nih.gov/articles/PMC9434486).

---

## 5. Environmental Information

No environmental, lifestyle or infectious contributors have been described. These categories are not applicable to this disease.

---

## 6. Mechanism / Pathophysiology

**Causal chain**

1. Biallelic TGM3 loss-of-function variants (nonsense, or destabilising missense) **lead to** absent or markedly reduced transglutaminase 3 activity. This step is shown in vitro for p.Gln451* (PMID 27866708) and predicted in silico for the missense variants (PMID 36044230).
2. Loss of TGase 3 activity **results in** failure to form ε-(γ-glutamyl)lysine cross-links between trichohyalin (TCHH) and keratin intermediate filaments in the developing hair shaft medulla and inner root sheath, and in the cuticle. MedlinePlus states the mechanism: "the hair shaft protein trichohyalin cannot bind to other trichohyalin proteins or to molecules called keratin intermediate filaments". In Tgm3-null mouse hair, *"hair protein cross-linking is markedly decreased"* (PMID 22496784). This step is demonstrated in mouse and inferred in human.
   - **Parallel branch (same pathway, other UHS genes):** PADI3 normally citrullinates TCHH first, and TGM3 then cross-links it. The authors describe the three gene products as *"hair shaft proteins that display sequential interactions with each other"* (PMID 27866708). Loss of the upstream PADI3 step (UHS1) or of the substrate TCHH (UHS3) therefore converges on the same defect.
3. Inadequate cross-linking **leads to** defective shaping and mechanical strengthening of the hair shaft. The 2022 paper describes UHS-related variants as causing a deficiency in the shaping and mechanical strengthening of the hair shaft (PMID 36044230, paraphrased). In Tgm3-null mice, hair *"is thinner, has major alterations in the cuticle cells"* (PMID 22496784).
4. Abnormal shaping **results in** an irregular, triangular, heart-shaped or flat cross-section with longitudinal grooves (pili trianguli et canaliculi) (MedlinePlus TGM3; PMID 27866708).
5. Irregularly shaped, rigid shafts **lead to** hair that stands away from the scalp and cannot be combed flat. The connection between cross-section geometry and uncombability is inferred, not demonstrated mechanically.
6. The phenotype improves with age. The mechanism is unknown, and MedlinePlus says "For unknown reasons". In the Tgm3 mouse, the waviness of the first coat fades in later coats while vibrissa defects persist (PMID 22496784; PMID 26194162). Compensation by other transglutaminases, shown in the epidermis, is a possible explanation but is speculative for hair.

**Why the skin is spared:** In Tgm3-null epidermis there are *"no overt changes in barrier function or ability to heal wounds"*, consistent with the authors' view that *"in the epidermis loss of TGase 3 can be compensated for by other family members"* (PMID 22496784). This is mouse evidence.

**Checklist coverage**

- **Biochemical abnormality:** Deficiency of a calcium-dependent cross-linking enzyme. Activation requires a rise in Ca²⁺, which displaces Mg²⁺, and proteolytic cleavage, with cathepsin L the in vivo candidate (PMID 22496784). Relevant entities are CHEBI:29108 (calcium(2+)), CHEBI:30011 (L-glutamine residue), CHEBI:18019 (L-lysine), CHEBI:21863 (N6-(L-isoglutamyl)-L-lysine, the isopeptide cross-link product) and CHEBI:16349 (L-citrulline, the product of the upstream PADI3 step).
- **Substrates:** Trichohyalin *"is a substrate for TGase 3"*. Keratins, filaggrin, loricrin and involucrin are *"all known substrates for TGase 3"* (PMID 22496784).
- **Immune, metabolic, tissue-damage and epigenetic mechanisms:** None are implicated.
- **Omics, single-cell and CRISPR data:** No disease-specific datasets were retrieved.
- **Suggested GO terms:** GO:0003810 (protein-glutamine gamma-glutamyltransferase activity), GO:0018149 (peptide cross-linking), GO:0005509 (calcium ion binding), GO:0031424 (keratinization), GO:0001942 (hair follicle development), GO:0042633 (hair cycle), GO:0030216 (keratinocyte differentiation), GO:0001533 (cornified envelope; relevant to the epidermal role).
- **Suggested CL terms:** CL:0002560 (inner root sheath cell), CL:0000312 (keratinocyte). I found no CL term for hair cuticle or medulla cells.

---

## 7. Anatomical Structures Affected

- **Primary organ:** Scalp hair, UBERON:0002074 (hair shaft) on UBERON:0000403 (scalp). MedlinePlus says "Only scalp hair is affected".
- **Hair structures:** UBERON:0002073 (hair follicle), UBERON:0005941 (hair inner root sheath), UBERON:0005184 (hair medulla), UBERON:0002076 (cuticle of hair). In mouse pelage, TGase 3 is expressed *"in the medulla and in the inner root sheath"* (PMID 22496784, Fig. 2 legend).
- **Skin:** TGM3 is expressed in the epidermis (UBERON:0002097, skin of body), but no skin phenotype is reported in humans or in the mouse.
- **Mouse-specific:** UBERON:0006378 (strand of vibrissa hair) is affected in Tgm3 mutants.
- **Body system:** Integumentary only. There is no secondary organ involvement.
- **Subcellular:** The enzyme acts in the cytoplasm of differentiating keratinized cells, on the keratin intermediate filament and trichohyalin network. GO:0001533 (cornified envelope) applies to the epidermal context.
- **Lateralization:** Diffuse and symmetric across the scalp.

---

## 8. Temporal Development

- **Onset:** UHS "develops in childhood, often between infancy and age 3, but can appear as late as age 12" (MedlinePlus). It *"usually manifests in infancy or early childhood"* (PMID 36044230). Onset is insidious, becoming noticeable as the hair grows.
- **Course:** UHS *"frequently improves with age"*, and *"in some cases, by adulthood the UHS phenotype becomes barely recognizable"* (PMID 36044230). MedlinePlus says that by adolescence the hair "lies flat and has normal or nearly normal texture". Improvement is spontaneous, and there are no defined disease stages.
- **TGM3-specific natural history:** Not reported.

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive, HP:0000007 (Autosomal recessive inheritance). *"all of the individuals with pathogenic variants in PADI3, TGM3, or TCHH showed an autosomal recessive mode of inheritance"* (PMID 36044230). Families that looked dominant turned out to show pseudodominance, but those were PADI3 families.
- **Prevalence:** Unknown for UHS overall, with "at least 100 cases" reported before 2016 (MedlinePlus). TGM3 explains only 2 of 107 index patients (about 2%) in the largest cohort (PMID 36044230). Three individuals in total are published.
- **Penetrance and expressivity:** Not determinable from n=3. Anticipation and germline mosaicism are not reported.
- **Founder effects:** Shown for the four most common PADI3 variants, not for TGM3 (PMID 36044230).
- **Carrier frequency:** Not established. The two missense alleles are present in gnomAD at MAF 5.0 × 10⁻⁴ and 3.16 × 10⁻³ (PMID 36044230). That is relatively common for a recessive disease allele and argues for careful variant interpretation.
- **Sex ratio:** The whole UHS cohort was 76.6% female (82/107) (PMID 36044230). This may reflect ascertainment bias, and there are no TGM3-specific data.
- **Geography:** The 2016 cohort included the UK, Germany and Turkey (PMID 27866708). The 2022 cohort was recruited worldwide.

---

## 10. Diagnostics

- **Clinical diagnosis:** Based on typical scalp hair in a child.
- **Hair microscopy:** Scanning electron microscopy (NCIT:C16855, Scanning Electron Microscopy) shows *"a triangular or heart-shaped cross-section"* and *"longitudinal grooves along the entire length of the hair shaft"* in at least 50% of hairs (PMID 27866708). Light microscopy and cross-sections are adjuncts.
- **Genetic testing:** Sanger sequencing (NCIT:C19641, Dideoxy Chain Termination DNA Sequencing) or a gene panel of PADI3, TGM3 and TCHH, or whole-exome sequencing (NCIT:C101295, Whole Exome Sequencing). These were the methods used in the cohort. The cohort authors note that identifying variants in these genes *"may open a new avenue for clinicians"* toward molecular diagnosis (PMID 36044230).
- **Diagnostic yield:** 74.8% of suspected UHS cases are solved, so about 25% remain unexplained (PMID 36044230). CMA, karyotype, FISH, mtDNA and repeat testing have no role. No biomarkers, imaging or omics diagnostics exist.
- **Differential diagnosis:** Discussed in the UHS literature but not retrieved in detail here. Within UHS, the main distinction is from UHS1 (PADI3) and UHS3 (TCHH), which is made only by genotype. Syndromic associations such as ectodermal dysplasia should be considered (PMID 36044230).
- **Screening:** No newborn or population screening exists. Carrier or cascade testing is possible once familial variants are known.

---

## 11. Outcome / Prognosis

- **Survival:** Normal life expectancy. The disease is not life-threatening and has no reported mortality. The Tgm3 knockout mouse has a *"normal lifespan"* (PMID 22496784).
- **Morbidity:** Cosmetic only. The hair is not fragile (PMID 27866708), and there are no systemic complications in TGM3 cases.
- **Recovery:** Spontaneous improvement is frequent by adolescence or adulthood (PMID 36044230; MedlinePlus).
- **Prognostic factors and biomarkers:** None identified.

---

## 12. Treatment

- **No proven therapy.** The 2022 cohort paper says no medical therapy is available (PMID 36044230).
- **Biotin** (CHEBI:15956, biotin; NCIT:C309, Biotin) has been tried for UHS in the older case literature. I did not retrieve primary evidence on it in this session, so efficacy is unverified.
- **Supportive care:** Gentle hair care, conditioners and soft brushes. I found no NCIT label match for hair conditioner; the closest is NCIT:C202740 (Leave-On Non-Coloring Hair Conditioner Cosmetic Product). Psychosocial reassurance about the expected improvement.
- **Advanced therapies:** None. There are no gene, cell, RNA, targeted or immune therapies and no clinical trials. A ClinicalTrials.gov search was not performed, and none is expected.
- **Pharmacogenomics:** Not applicable.

---

## 13. Prevention

- **Primary prevention:** Not applicable beyond reproductive options.
- **Genetic counselling:** NCIT:C15240 (Genetic Counseling). Recurrence risk is 25% for sibs of an affected child under autosomal recessive inheritance (PMID 36044230). Prenatal or preimplantation testing is technically possible but rarely indicated for a benign, self-improving cosmetic condition.
- **Other prevention:** There are no screening programmes, vaccines, prophylaxis, or behavioural or environmental interventions.

---

## 14. Other Species / Natural Disease

- **Naturally occurring mouse mutant:** In Mus musculus (NCBITaxon:10090), the classic recessive mutant **wellhaarig (we)** was shown to be caused by Tgm3 defects. Three of four *we* alleles had Tgm3 lesions, and compound heterozygotes with the induced allele Tgm3^Btlr had wavy hair, which confirmed allelism. The phenotype is curly vibrissae and a wavy first coat that is most obvious at 10–21 days and fades in later coats (Mol Genet Metab 2015, PMID 26194162, https://pmc.ncbi.nlm.nih.gov/articles/PMC4640993).
- **Human:** Homo sapiens (NCBITaxon:9606).
- **Domestic animals:** OMIA was not queried, and I retrieved no reports of TGM3-related hair disease in domestic animals.
- **Conservation:** The phenotype is closely parallel between human and mouse: a hair-shaft-restricted defect that improves with age while the epidermis is spared. That suggests a conserved role for TGM3 in hair. Mouse Tgm3 is MGI:98732 (from the MGI page URL); I did not retrieve an NCBI Gene ID.
- **Zoonosis:** Not applicable.

---

## 15. Model Organisms

| Model | Type | Phenotype | Recapitulation | Source |
|---|---|---|---|---|
| Tgm3 knockout, allele Tgm3^tm1Sjo (neo cassette disrupting exon 6; mRNA and protein absent) | Mouse knockout (null) | Wavy pelage at about 4 weeks that becomes less obvious with age; irregular vibrissae that persist; thinner hair with cuticle alterations on SEM; reduced hair protein cross-linking; normal epidermal barrier and wound healing; fertile with normal lifespan | Good. It matches the hair-limited, age-improving phenotype and the cross-linking mechanism. The mouse does not show triangular cross-sections or longitudinal grooves, which are human-specific | PMID 22496784; MGI https://www.informatics.jax.org/allele/MGI:5436399 |
| wellhaarig (we) alleles | Spontaneous mouse mutants | Curly whiskers, wavy first coat, smaller-diameter shafts | Good; natural recessive alleles | PMID 26194162 |
| Tgm3^Btlr | ENU-induced mouse allele | Wavy hair in trans with *we* | Used for complementation | PMID 26194162 |
| HEK293T cells transfected with WT or mutant TGM3 | In vitro | Enzymatic activity assay | Used to test whether variants abolish function | PMID 27866708 |

- **Limitations:** Mouse pelage and vibrissae differ in structure from human scalp hair. The epidermal compensation seen in mice may hide roles that matter in humans.
- **Applications:** Hair shaft biomechanics, the PADI3–TGM3–TCHH cross-linking pathway, and the biology of age-related improvement.

---

## Key evidence items

| PMID | Evidence type | Key quote |
|---|---|---|
| 27866708 | Human genetics + in vitro | "UHS is characterized by dry, frizzy, spangly, and often fair hair that is resistant to being combed flat." / "All of these individuals carry homozygous or compound heterozygous mutations in one of these three genes" |
| 36044230 | Human cohort | "The genetic characteristics of patients with UHS were established in 80 of 107 (74.8%) index patients" / "2 carried 3 pathogenic variants in TGM3" |
| 22496784 | Mouse model | "hair lacking TGase 3 is thinner, has major alterations in the cuticle cells" / "hair protein cross-linking is markedly decreased" |
| 26194162 | Mouse genetics | wellhaarig (we) mutations result from defects in Tgm3 (paraphrased from the title and abstract) |

**Sources:**
- [Basmanav et al. 2016, AJHG (PMC5142115)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5142115)
- [Basmanav et al. 2022, JAMA Dermatol (PMC9434486)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9434486)
- [John et al. 2012, PLoS ONE (PMC3319564)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3319564)
- [wellhaarig/Tgm3 2015 (PMC4640993)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4640993), [PubMed 26194162](https://www.pubmed.gov/26194162/)
- [MGI Tgm3^tm1Sjo](https://www.informatics.jax.org/allele/MGI:5436399)
- [MedlinePlus TGM3](https://medlineplus.gov/genetics/gene/tgm3)
- [MedlinePlus UHS](https://medlineplus.gov/genetics/condition/uncombable-hair-syndrome)
- [NCBI MedGen UHS2](https://ncbi.nlm.nih.gov/medgen/934616)
- [NORD UHS2](https://rarediseases.org/mondo-disease/uncombable-hair-syndrome-2/)
- [GARD record (ORPHA:1410)](https://rarediseases.info.nih.gov/assets/singles/5404.json)
- Ontology IDs: EBI OLS4 and HGNC REST, both queried 2026-12-26.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 8 |
| On topic | 8 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 47 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 32 |
| Terms named correctly | 28 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `CHEBI:16349` (1 mention) - the report calls it "L-citrulline, the product of the upstream PADI3 step"; CHEBI calls it **L-citrulline**
- `NCBITaxon:10090` (1 mention) - the report calls it "Naturally occurring mouse mutant:** In Mus musculus"; NCBITaxon calls it **Mus musculus**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0001533` (2 mentions) - the report calls it "cornified envelope; relevant to the epidermal role", "cornified envelope"; GO calls it **cornified envelope**
- `NCBITaxon:9606` (1 mention) - the report calls it "Human:** Homo sapiens"; NCBITaxon calls it **Homo sapiens**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0001533` - called "cornified envelope; relevant to the epidermal role", "cornified envelope"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:1410` (2 mentions), reported as "uncombable hair syndrome, the umbrella entry"
- `MGI:98732` (1 mention)
- `MGI:5436399` (3 mentions)