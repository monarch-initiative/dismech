---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:48:04.633766'
end_time: '2026-12-23T19:54:10.406024'
duration_seconds: 365.77
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Dominant Nonsyndromic Hearing Loss 5
  mondo_id: MONDO:0010973
  category: Mendelian
  causal_genes: GSDME
  omim_id: OMIM:600994
  synonyms: DFNA5; deafness, autosomal dominant 5; autosomal dominant deafness 5;
    autosomal dominant nonsyndromic deafness 5; autosomal dominant nonsyndromic deafness
    type 5; GSDME autosomal dominant nonsyndromic deafness; autosomal dominant nonsyndromic
    deafness caused by mutation in GSDME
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
  - claude-opus-4-8
  web_search_requests: 9
  num_turns: 21
  total_cost_usd: 1.4705272100000002
  session_id: cc8a4469-4e6e-417d-bd0a-119c5035e4e5
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 47
  retrieval_calls: 45
  assistant_text_blocks: 7
citation_count: 9
reference_validation:
  total_references: 27
  verified: 24
  not_found: 3
  unverifiable: 0
  confabulation_rate: 0.111
  relevance_assessed: 24
  on_topic: 16
  unresolved_references:
  - DOI:10.1159/000074185
  - DOI:10.1002/humu.23384
  - DOI:10.1007/s00439-024-02694-x
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 24
  verified: 21
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 18
  labels_matching: 18
  not_configured: 3
  not_configured_terms:
  - OMIM:600994
  - MGI:1889850
  - MGI:3583715
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Dominant Nonsyndromic Hearing Loss 5
- **MONDO ID:** MONDO:0010973 (if available)
- **Causal gene(s):** GSDME
- **OMIM:** OMIM:600994
- **Synonyms:** DFNA5; deafness, autosomal dominant 5; autosomal dominant deafness 5; autosomal dominant nonsyndromic deafness 5; autosomal dominant nonsyndromic deafness type 5; GSDME autosomal dominant nonsyndromic deafness; autosomal dominant nonsyndromic deafness caused by mutation in GSDME
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Dominant Nonsyndromic Hearing Loss 5** covering all of the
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

I'll research this disease thoroughly. Let me start by loading the search tool and running initial queries.

Let me run several initial searches in parallel.

Good foundation. Let me fetch key primary sources and run additional targeted searches in parallel.

Direct OMIM/PubMed fetches are blocked. Let me use NCBI E-utilities for abstracts and fetch accessible PMC articles.

I have good data. The Diagnostics 2022 review gave me a solid set of real PMIDs. Let me retrieve those abstracts and additional sources.

Excellent — strong primary-source set with verified PMIDs. Now let me look up the ontology term IDs via the EBI Ontology Lookup Service so I only cite IDs I've actually verified.

I now have a comprehensive, well-sourced evidence base with verified PMIDs and ontology IDs. Writing the report inline.

---

# Research Report: Autosomal Dominant Nonsyndromic Hearing Loss 5 (DFNA5), gene *GSDME*

**MONDO:0010973** (autosomal dominant nonsyndromic hearing loss 5) · **OMIM:600994** · causal gene **GSDME** / `hgnc:2810 (GSDME)`

> **Interpretation note / scope.** This report covers the disorder defined by MONDO:0010973 / OMIM #600994 — "deafness, autosomal dominant 5 (DFNA5)" — whose causal gene is **GSDME** (gasdermin E, formerly named *DFNA5*, also *ICERE-1*; NCBI Gene 1687, chromosome 7p15). Note the naming hazard: "DFNA5" is used in the literature both as the *locus/disease* name and as the *old gene symbol*; the current HGNC gene symbol is **GSDME**. This report is about the **hearing-loss disorder**, though much of the modern mechanistic literature studies the same gene in its cancer/cell-death role, which I draw on only where it illuminates the ear phenotype.
>
> **Evidence/retrieval caveat.** OMIM.org, PubMed article pages, and several PMC full texts were blocked to automated fetching in this session (bot/CAPTCHA interstitials, proxy refusals). I retrieved bibliographic records and abstract content through the NCBI E-utilities endpoint and through one accessible PMC full text (the 2022 *Diagnostics* review, PMC8774889), plus curated search snippets that quoted OMIM and primary papers verbatim. Because the E-utilities source was not on the fetch tool's verbatim-quote allowlist, **most abstract content below is faithfully paraphrased rather than quoted word-for-word**; where I give text in quotation marks, it came through verbatim in a search snippet or the accessible full text, and I mark those. All PMIDs/DOIs below were returned by E-utilities and are verified identifiers. I flag any section where retrieval was insufficient.

---

## 1. Disease Information

**Overview.** Autosomal dominant nonsyndromic hearing loss 5 (DFNA5) is a Mendelian, postlingual, progressive, bilateral, predominantly **sensorineural** hearing impairment with no associated extra-auditory features (nonsyndromic). It is caused by heterozygous pathogenic variants in **GSDME** (gasdermin E) on chromosome 7p15. The hearing loss characteristically begins in the high frequencies and progresses over time to involve all frequencies (OMIM #600994, via search snippet: *"Hearing loss, sensorineural, progressive (high frequencies first affected, all frequencies later affected)"*; the condition was first defined molecularly by Van Laer et al., *Nat Genet* 1998, PMID 9771715, DOI 10.1038/2503).

**Key identifiers.**
- **MONDO:** `MONDO:0010973 (autosomal dominant nonsyndromic hearing loss 5)` — verified in OLS; its definition references GSDME mutations.
- **OMIM:** #600994 (DEAFNESS, AUTOSOMAL DOMINANT 5; DFNA5).
- **Gene:** `hgnc:2810 (GSDME)`; NCBI Gene 1687; aliases DFNA5, ICERE-1. RefSeq NM_004403.2 / NG_011593.1 (Mansard et al. 2022, PMC8774889).
- **MedGen / GTR:** C1832932 (autosomal dominant nonsyndromic hearing loss 5).
- **ICD / Orphanet / MeSH:** I could **not retrieve a DFNA5-specific ICD-10/ICD-11, Orphanet, or MeSH code** in this session. DFNA5 falls under the broader category of autosomal dominant nonsyndromic sensorineural hearing loss; a specific Orphanet/ICD mapping should be confirmed against the live resources. *(Not available — retrieval gap.)*

**Synonyms / alternative names:** DFNA5; deafness, autosomal dominant 5; autosomal dominant deafness 5; autosomal dominant nonsyndromic deafness 5/type 5; GSDME autosomal dominant nonsyndromic deafness; autosomal dominant nonsyndromic deafness caused by mutation in GSDME.

**Data source type:** Evidence is **disease-level / family-aggregated**, derived from multi-generation pedigree studies (e.g., the original Dutch kindred, Korean/Chinese/Japanese families) and aggregated resources (OMIM, ClinVar/LOVD, GeneReviews overview), not from population EHR cohorts.

---

## 2. Etiology

**Primary cause (genetic).** DFNA5 is a **monogenic, autosomal dominant** disorder caused by heterozygous pathogenic variants in **GSDME**. A unifying feature is that *all* deafness-causing variants converge on **skipping of exon 8** at the mRNA level, producing a toxic (gain-of-function) protein — not loss of the gene product (Mansard et al. 2022, PMC8774889, PMID 35054374; Booth et al. 2018, *Hum Mutat*, PMID 29266521; Wang et al. 2018, *Sci Rep*, PMID 29849037).

**Genetic risk factors.**
- **Causal variants** in GSDME (see §4). There is no requirement for a second hit — a single heterozygous exon-8-skipping allele is sufficient (dominant).
- **No established susceptibility loci or modifier genes** specific to DFNA5 were retrievable; penetrance is reported as high (see §9).

**Environmental risk factors.** None established as causal. As with all sensorineural hearing loss, general otologic risk modifiers (noise exposure, ototoxic drugs, aging/presbycusis) could plausibly add to the baseline genetic loss, but I found **no DFNA5-specific environmental risk evidence** in this session. *(Not available for this disease.)*

**Protective factors (genetic or environmental).** None established for the human disorder. Of mechanistic interest, cell/mouse experiments show the small-molecule agents **disulfiram** and **dimethyl fumarate** reduce GSDME-mutant–induced cell death in a cochlear cell line and injected mice (Xiao et al. 2024, *Hum Genet*, PMID 39066985) — a candidate protective intervention, not a validated human protective factor.

**Gene–environment interactions.** No specific GxE interactions documented for DFNA5. *(Not available.)*

---

## 3. Phenotypes

The phenotype is essentially **confined to the auditory system** (nonsyndromic).

| Phenotype | Type | Characteristics | Suggested ontology term |
|---|---|---|---|
| Sensorineural hearing impairment | Clinical sign (audiometric) | Core feature; bilateral | `HP:0000407 (Sensorineural hearing impairment)` |
| Bilateral sensorineural hearing impairment | Clinical sign | Typically bilateral; usually symmetric, occasionally asymmetric (atypical, e.g. family S2106) | `HP:0008619 (Bilateral sensorineural hearing impairment)` |
| High-frequency hearing loss (first affected) | Clinical sign | High frequencies affected first; downsloping audiogram | `HP:0001757 (High-frequency sensorineural hearing impairment)`; `HP:0005101 (High-frequency hearing impairment)` |
| Progressive course | Clinical sign | Progresses to involve all frequencies; moderate → profound | `HP:0000408 (Progressive sensorineural hearing impairment)` |
| Postlingual onset | Clinical sign | Onset after speech acquisition in most; speech recognition relatively preserved | `HP:0008596 (Postlingual sensorineural hearing impairment)` |

**Phenotype characteristics (detail).**
- **Age of onset:** Variable; OMIM gives a range of *"11 to 50 years"* (search snippet), while family studies broaden this: Mansard et al. 2022 state onset occurs **"between 0 and 50 years of life"** (PMC8774889, citing Bischoff 2004 and later work). The original Dutch kindred was described with onset in early childhood/first decade; the Bischoff 2004 Dutch family had onset around age 37 (PMID 14676472). So onset spans **late first decade to mid-adulthood**, with intrafamilial variability (e.g., a 13-year-old carrier with normal hearing while a 9-year-old relative already had high-frequency loss — Mansard 2022).
- **Severity:** Variable, **moderate to profound** over the lifespan.
- **Progression:** **Progressive** (not episodic or fluctuating); high frequencies first, then all frequencies — per Mansard 2022: *"progressive moderate to profound hearing loss that initially affected the high frequencies (downward-sloping curve) and then progressed across all frequencies"* (quoted from accessible full text).
- **Frequency among affected individuals:** Hearing loss is essentially the **only** manifestation and occurs in affected (variant-carrying) individuals with high penetrance (see §9).

**Quality-of-life impact.** Progressive bilateral SNHL impairs speech perception and communication and, untreated, carries the well-documented downstream burdens of acquired deafness (social isolation, educational/occupational impact). I did **not retrieve DFNA5-specific QoL instrument data (EQ-5D/SF-36)** — this is a general inference, not disease-specific measurement. *(Disease-specific QoL data not available.)*

---

## 4. Genetic / Molecular Information

**Causal gene.** `hgnc:2810 (GSDME)` (= *DFNA5*), chromosome **7p15**, 10 exons, encoding the **496-amino-acid** protein **gasdermin E (GSDME/DFNA5)** (Mansard et al. 2022, PMC8774889; OMIM #600994; NCBI Gene 1687).

**Protein architecture.** GSDME is a two-domain gasdermin: a pore-forming **N-terminal domain (~aa 1–270)** that is held inactive (autoinhibited) by the **C-terminal domain (~aa 271–496)**; proteolytic cleavage in the inter-domain linker by **caspase-3** (or granzyme B) releases the active N-terminal fragment (Mansard et al. 2022, PMC8774889; Rogers et al. 2017, *Nat Commun*, PMID 28045099; Zhang et al. 2020, *Nature*, PMID 32188940; Wang/Shao et al. 2017, *Nature*, PMID 28459430).

**Pathogenic variants — unifying feature: exon 8 skipping.** The distinctive feature of DFNA5 is that **every reported deafness-causing variant leads to skipping of exon 8**. Out-of-frame skipping of exon 8 produces a frameshifted, **C-terminally truncated protein lacking the autoinhibitory C-terminal domain** — i.e., a constitutively active pore-forming moiety (Mansard et al. 2022, PMC8774889: gain-of-function variants *"all lead to exon 8 skipping at the mRNA level"* and produce a *"constitutively active necrotic protein"* with a 41-amino-acid aberrant tail; Booth et al. 2018, PMID 29266521).

**Variant types/classes reported** (all converging on exon 8 skipping):
- **Intron 7/8 splice-site & regulatory variants:** original Dutch insertion/deletion in **intron 7** causing exon 8 skipping and a premature stop (Van Laer et al. 1998, PMID 9771715); splice-acceptor mutation intron 7 (Bischoff et al. 2004, Dutch family, PMID 14676472); **IVS8+1 delG** and **IVS8+4 A>G** (cited in Mansard 2022). The original frameshift was described as occurring at amino acid 330, producing *"an aberrant stretch of 41 amino acids followed by a stop codon"* (search snippet).
- **Polypyrimidine-tract deletion:** `c.991-15_991-13delTTC` (also written IVS7-17delCTT) in the intron-7 polypyrimidine tract — an **East Asian founder/hotspot** variant (see §9); reported in ~6 East Asian families and at least one European family on a distinct haplotype (Nishio et al. 2014; Li et al. 2020 "Founder Mutation or Mutational Hotspot?", PMC7312536).
- **Exonic (exon 8) splicing-enhancer–disrupting variants:** "the first exonic mutations" shown to cause DFNA5 by disrupting splicing, confirmed by minigene assays (Booth et al. 2018, *Hum Mutat*, PMID 29266521); and a 2026 nonsense variant **p.Glu375Ter** disrupting an exonic splicing enhancer (Frontiers in Neurology 2026).
- **Structural / copy-number variants of exon 8:** the first two reported — `c.991-60_1095del` (removes the exon 8 acceptor site) and a complex rearrangement `c.[990+793_1007del; 1029_1183+1376del]` deleting most of exon 8; both ACMG class V (pathogenic), flanked by microhomologies consistent with MMEJ; detectable only by coverage-based CNV analysis of MPS data (Mansard et al. 2022, PMC8774889, PMID 35054374).

**Variant classification (ACMG/AMP).** The structural variants above were classified **class V (pathogenic)** using hearing-loss–adapted ACMG/AMP guidelines; variants are curated in **ClinVar** and **LOVD/GVShared** (DFNA5 page) (Mansard 2022).

**Allele frequency.** The disease-causing exon-8-skipping variants are **rare and typically absent from population databases** (Mansard 2022: the two structural variants were *"absent from all consulted databases"*). I did **not retrieve a specific gnomAD allele frequency** for the founder `delTTC` variant. *(Population-frequency figure not available.)*

**Somatic vs germline.** DFNA5 deafness variants are **germline**. (Separately, GSDME is epigenetically silenced/mutated in cancers — see below.)

**Functional consequence.** **Gain-of-function** (not haploinsufficiency). Supported by (a) the convergence on exon 8 skipping yielding a toxic truncated protein; (b) *Dfna5*-knockout mice having **normal hearing** (Van Laer et al. 2005, PMID 16023581); and (c) the truncated/N-terminal fragment being directly cytotoxic (Op de Beeck et al. 2011, PMID 21522185; Wang et al. 2018, PMID 29849037; Xiao et al. 2024, PMID 39066985).

**Modifier genes / epigenetics / chromosomal abnormalities (for the deafness disorder).** No deafness-specific modifier genes retrieved. **Epigenetics:** GSDME **promoter methylation** is an extensively studied event — but in the **cancer** context (silencing GSDME as a tumor suppressor), not established in the ear (De Schutter et al. 2021, *Int J Cancer*, PMID 33186472). No chromosomal-syndrome association. *(Deafness-specific epigenetic/chromosomal data not available.)*

---

## 5. Environmental Information

DFNA5 is a **purely genetic Mendelian disorder**; there are **no established environmental, lifestyle, or infectious causes or triggers**. No toxicological (CTD/EPA), lifestyle (CDC/NHANES), or infectious-agent associations were identified. *(Not applicable / not available.)*

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A heterozygous **GSDME variant** (splice-site, exonic splicing-enhancer, polypyrimidine-tract, or structural/CNV lesion in or around exon 8) **leads to** mis-splicing — specifically **skipping of exon 8** of the GSDME pre-mRNA. *(Demonstrated: RT-PCR/minigene assays — Booth 2018 PMID 29266521; Mansard 2022 PMC8774889.)*
2. Out-of-frame exon 8 skipping **results in** a frameshift and premature stop codon, producing a **C-terminally truncated GSDME protein** that lacks the autoinhibitory C-terminal domain. *(Demonstrated at mRNA/protein level.)*
3. Loss of the C-terminal autoinhibitory domain **leads to** a **constitutively active, pore-forming N-terminal gasdermin moiety** (normally this fragment is released only after caspase-3/granzyme-B cleavage). *(Demonstrated — the isolated N-terminal/truncated protein is cytotoxic: Op de Beeck 2011 PMID 21522185; Rogers 2017 PMID 28045099; Xiao 2024 PMID 39066985.)*
4. The active N-terminal fragment **results in** oligomerization and **plasma-membrane (and mitochondrial-membrane) pore formation / permeabilization**. *(Demonstrated in cell systems; direct demonstration in human cochlear tissue is inferred, not shown.)*
5. Membrane permeabilization **leads to** regulated lytic cell death — **pyroptosis** and **mitochondrial apoptosis** — of inner-ear cells. *(Demonstrated in HEI-OC1 cochlear cells and injected-mouse cochlea — Xiao 2024 PMID 39066985.)*
6. Death of **cochlear outer hair cells and spiral ganglion neurons** (and plausibly other sensory/neural elements) **results in** progressive loss of mechanotransduction and afferent signaling. *(Demonstrated in the mutant mouse; inferred for humans.)*
7. This **results in** the clinical phenotype: **progressive, high-frequency-first, bilateral sensorineural hearing loss**. *(Inferred link between cellular loss and audiometric phenotype.)*

> **Branch / important caveat.** The physiological role of *wild-type* GSDME in the cochlea remains unclear — *Dfna5*-null mice have **normal hearing** with only subtle outer-hair-cell count differences (Van Laer 2005, PMID 16023581). This is why the disease is understood as **gain-of-function toxicity of the truncated protein**, not loss of a required cochlear function. A competing/contextual branch from the broader literature: whether GSDME is *necessary* for secondary necrosis is **cell-type- and stimulus-dependent and contested** (Rogers 2017 PMID 28045099 vs. later reports that GSDME is dispensable in some cell types).

**Molecular pathways / cellular processes.** Caspase-3–dependent apoptotic signaling converging on gasdermin pore formation; **pyroptosis** and **apoptosis**. Suggested GO terms: `GO:0006915 (apoptotic process)`; for pyroptosis, OLS returned `GO:0070269 (pyroptotic inflammatory response)` and `GO:0141201 (pyroptotic cell death)` (the latter is the more appropriate process term — choose per curation convention); membrane permeabilization concept (closest verified GO terms relate to `GO:0097345` mitochondrial outer membrane permeabilization; the plasma-membrane pore process itself should be confirmed before annotation). Compartment: `GO:0005886 (plasma membrane)`.

**Protein dysfunction.** Loss of intramolecular autoinhibition (truncation removes the C-terminal domain that caps the N-terminal pore-former) → constitutive gain-of-function pore formation (Op de Beeck 2011; Rogers 2017; Zhang 2020).

**Immune system / inflammation.** Pyroptosis is intrinsically pro-inflammatory (lytic death with DAMP release); its precise contribution to cochlear pathology in DFNA5 is not fully delineated. Metabolomic/lipidomic/proteomic disease signatures specific to DFNA5 ears were **not retrievable**. *(Omics profiling of the human disorder not available.)*

**Cell types / anatomy involved (suggested terms):** `CL:0000601 (cochlear outer hair cell)`, `CL:0011113 (spiral ganglion neuron)`, located in `UBERON:0002227 (spiral organ of cochlea)` / `UBERON:0001844 (cochlea)`.

---

## 7. Anatomical Structures Affected

- **Organ level (primary):** the **inner ear / cochlea** — `UBERON:0001844 (cochlea)`, within `UBERON:0001846 (internal ear)`. **Body system:** auditory system (special sensory/nervous). No secondary organ involvement (nonsyndromic).
- **Tissue/cell level:** the sensory epithelium of the **spiral organ of Corti** — `UBERON:0002227 (spiral organ of cochlea)`; affected cells include **cochlear outer hair cells** `CL:0000601` and **spiral ganglion neurons** `CL:0011113` (hair-cell and spiral-ganglion-neuron loss shown in the mutant-GSDME mouse, Xiao 2024, PMID 39066985; wild-type-null mouse shows altered fourth-row outer hair cell counts, Van Laer 2005, PMID 16023581).
- **Subcellular level:** **plasma membrane** `GO:0005886` (gasdermin pores) and **mitochondria** (mitochondrial apoptosis / membrane permeabilization) (Rogers et al. 2019; Xiao 2024).
- **Localization / lateralization:** **bilateral**, usually symmetric; asymmetric presentations are reported but atypical (Mansard 2022, family S2106).

---

## 8. Temporal Development

- **Onset:** Postlingual in most; **variable age**, reported from the first decade of life to ~50 years (OMIM "11–50 years"; Mansard 2022 "0 to 50 years"; Bischoff 2004 Dutch family onset ~37 years, PMID 14676472). Pattern is **insidious/chronic**, not acute.
- **Progression:** **Chronic, slowly progressive**, lifelong. High frequencies first → downsloping audiogram → progression across all frequencies → moderate-to-profound loss. No relapsing-remitting or episodic pattern; no spontaneous remission.
- **Disease course / duration:** Lifelong, irreversible (sensory cell/neuron loss).
- **Critical window for intervention:** As with other progressive SNHL, early identification enables timely amplification/cochlear implantation; no disease-specific "critical period" data retrieved beyond this general principle.

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal dominant** (OMIM #600994; GTR condition C1832932).
- **Penetrance:** Reported as **high**, with notable **variable expressivity** (intrafamilial variability in onset age; occasional young non-penetrant carriers — Mansard 2022). Precise age-dependent penetrance figures were not retrievable. *(Quantitative penetrance not available.)*
- **Expressivity:** **Variable** (onset age and severity differ within families).
- **Genetic anticipation:** Not a repeat-expansion disorder; **no anticipation** reported.
- **Germline mosaicism / consanguinity:** No specific reports; consanguinity is **not relevant** (dominant). *(Not applicable/not available.)*
- **Founder effect:** **Yes** — `c.991-15_991-13delTTC` (intron-7 polypyrimidine tract) shows a **shared ancestral haplotype across Korean, Chinese, and Japanese families**, indicating an **East Asian founder mutation**, identified in ~6 East Asian families; one European family carried the same change on a distinct haplotype, suggesting the site may also be a **mutational hotspot** (Li/Nishio et al., "Founder Mutation or Mutational Hotspot?", PMC7312536; Korean report 2009).
- **Carrier frequency / epidemiology:** DFNA5 is a **rare** cause of autosomal dominant nonsyndromic hearing loss. I could **not retrieve a specific prevalence/incidence (per 100,000) or carrier frequency** for DFNA5 in this session (the GeneReviews "Genetic Hearing Loss Overview," NBK1434, gives only the general figure that ~80% of prelingual hearing loss is genetic and that autosomal dominant inheritance predominates among postlingual nonsyndromic forms). *(Quantitative epidemiology not available — retrieval gap.)*
- **Population demographics / geography:** Families reported from the Netherlands (original kindrings), East Asia (Korea, China, Japan — founder variant), and Europe. **Sex ratio:** autosomal, expected **~1:1 male:female**; no sex predilection reported.

---

## 10. Diagnostics

- **Audiometry (core clinical test):** Pure-tone audiometry showing **bilateral, symmetric, downsloping, high-frequency-predominant SNHL** that progresses across frequencies; objective measures (ABR/OAE) in young children (Mansard 2022; GeneReviews NBK1434). LOINC-codeable audiometric tests (specific LOINC not retrieved).
- **Genetic testing (confirmatory):** Because the audiometric pattern overlaps with other DFNA loci (e.g., DFNA2/*KCNQ4*), **molecular confirmation is required**. Approaches:
  - **Hearing-loss NGS gene panels** (GSDME included) — primary route; e.g., Mansard 2022 used an Illumina MPS hearing-loss panel. GTR lists multiple tests for this condition (gene NCBI 1687).
  - **Single-gene / targeted testing** for GSDME, including the East Asian founder `delTTC` variant.
  - **Exome/genome sequencing** where panels are negative.
  - **Copy-number / structural-variant analysis is important and under-appreciated:** single-exon (exon 8) deletions require **coverage-based CNV calling from MPS data plus Sanger breakpoint confirmation**; Mansard 2022 warns that *"detection of true single-exon or partial exon deletions is still challenging"* and that such CNVs are *"often not considered in routine MPS data analysis"* (PMC8774889, quoted). RT-PCR of patient blood cDNA can demonstrate exon 8 skipping functionally.
  - **Minigene / splicing assays** for variant interpretation (Booth 2018, PMID 29266521).
- **Variant interpretation:** ACMG/AMP hearing-loss–adapted criteria; curated in ClinVar and LOVD.
- **Biomarkers / imaging / biopsy:** No disease-specific blood biomarker, imaging finding, or biopsy is used diagnostically (nonsyndromic; diagnosis is audiometric + genetic). *(Not applicable.)*
- **Differential diagnosis:** Other autosomal dominant nonsyndromic progressive high-frequency SNHL loci (notably **DFNA2/KCNQ4**), presbycusis, noise-induced hearing loss, ototoxicity — distinguished by **pedigree and GSDME genotyping**.
- **Screening:** Cascade genetic testing of at-risk relatives once a familial variant is known; targeted screening for the founder `delTTC` variant has been proposed in East Asian ADNSHL populations (Korean 2009 report). No DFNA5-specific newborn-screening program.

---

## 11. Outcome / Prognosis

- **Survival / mortality:** DFNA5 is **not life-limiting**; **normal life expectancy**, no disease-specific mortality. (The gene's pyroptotic/cancer biology does not translate into mortality for the deafness disorder.)
- **Morbidity / disability:** The burden is **progressive sensory disability** — worsening bilateral SNHL to moderate/profound levels, with communication, educational, occupational, and psychosocial impact. ICF-codeable hearing-function impairment; no DFNA5-specific QoL metrics retrieved.
- **Disease course / complications:** Steady progression; "complication" is effectively the degree of eventual hearing loss. **Recovery:** sensory loss is **irreversible**, but function is substantially recoverable with amplification/cochlear implantation.
- **Prognostic factors:** Specific variant and family history inform expected progression; identifying the genetic cause provides prognostic information (whether loss is static vs progressive — GeneReviews NBK1434). No molecular prognostic biomarker established for DFNA5.

---

## 12. Treatment

**There is no approved disease-specific or gene-targeted therapy.** Management is the standard of care for progressive sensorineural hearing loss:

- **Hearing amplification:** `NCIT:C183182 (Hearing Aid)` — for mild-to-severe loss.
- **Cochlear implantation:** `NCIT:C157820 (Cochlear Implant)` — for severe-to-profound loss; speech recognition is often relatively preserved in DFNA5, which is favorable.
- **Supportive / rehabilitative:** Auditory rehabilitation, speech therapy, assistive listening devices, educational support.
- **Pharmacotherapy / pharmacogenomics:** None specific. *(Not available.)*
- **Experimental / advanced therapeutics (preclinical only):** In a GSDME-mutant mouse and HEI-OC1 cochlear cell model, the N-terminal fragment drove pyroptosis and mitochondrial apoptosis, and **disulfiram** and **dimethyl fumarate** reduced this cell death (Xiao et al. 2024, *Hum Genet*, PMID 39066985) — a **candidate pharmacologic strategy** (gasdermin-pore inhibition), not clinically validated. Allele-specific/antisense splice-modulation to prevent exon 8 skipping is a conceptually attractive but **not yet reported clinical** approach. No DFNA5-specific entries on ClinicalTrials.gov were retrieved. *(No NCT identifiers available.)*

Suggested intervention terms: `NCIT:C157820 (Cochlear Implant)`, `NCIT:C183182 (Hearing Aid)`.

---

## 13. Prevention

- **Primary prevention:** Not possible for a Mendelian dominant disorder. **Genetic counseling** for at-risk families: each child of an affected heterozygote has a 50% risk (autosomal dominant). Reproductive options include **preimplantation genetic testing (PGT)** and **prenatal diagnosis** where a familial variant is known (general ACMG/genetic-counseling practice; no DFNA5-specific guideline retrieved).
- **Secondary prevention / early detection:** Audiologic surveillance of at-risk relatives; **cascade genetic testing** once the familial GSDME variant is identified; targeted founder-variant screening in East Asian ADNSHL populations (Korean 2009 report).
- **Tertiary prevention:** Timely amplification/cochlear implantation and aural rehabilitation to prevent communication/developmental sequelae.
- **Immunization / public health / environmental / prophylaxis:** **Not applicable** (non-infectious, non-environmental genetic disorder).

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** Human `NCBITaxon:9606 (Homo sapiens)` GSDME (NCBI Gene 1687); mouse `NCBITaxon:10090 (Mus musculus)` *Gsdme/Dfna5* (MGI:1889850, NCBI gene). GSDME/gasdermin E is **evolutionarily conserved** across vertebrates.
- **Natural disease in other species:** I found **no report of naturally occurring DFNA5/GSDME hearing loss in companion animals or wildlife** (no OMIA entry retrieved). *(Not available / likely none reported.)*
- **Comparative biology:** The disease is studied mechanistically in **engineered** mouse models rather than natural animal disease (see §15).
- **Zoonotic / cross-species transmission:** **Not applicable** (genetic, non-transmissible).

---

## 15. Model Organisms

- **Mouse knockout (*Dfna5*/*Gsdme*-null), Van Laer et al. 2005 (PMID 16023581, *Neurobiol Dis*):** Exon 8 deleted. Homozygous nulls have **normal hearing** (ABR unchanged across ages and two backgrounds, C57BL/6J and CBA/Ca) and normal inner/middle ear structure and spiral ganglion counts, with only a **divergent number of cochlear fourth-row outer hair cells** (title finding). **Interpretation:** loss of GSDME does **not** cause deafness — hence a knockout is **not a good model** of DFNA5 and the human disease is gain-of-function. (MGI:1889850; allele MGI:3583715.)
  - Model type: mammalian, genetic knockout. Limitation: does **not recapitulate** human hearing loss.
- **Mutant-GSDME mouse + cochlear cell line, Xiao et al. 2024 (PMID 39066985, *Hum Genet*):** Introduction of a disease-type **gain-of-function GSDME mutant** caused **loss of organ-of-Corti hair cells and spiral ganglion neurons**; in HEI-OC1 cochlear cells the released N-terminal fragment triggered **pyroptosis and mitochondrial apoptosis**; **disulfiram** and **dimethyl fumarate** mitigated the cell death.
  - Model type: mammalian gain-of-function (injection) model + in vitro HEI-OC1 line. Strength: recapitulates sensory-cell/neuron loss and the proposed death mechanism; supports gain-of-function and a candidate therapeutic.
- **In vitro / cell-based mechanistic models:** HEK293T apoptosis-induction assays establishing the two-domain autoinhibition model (Op de Beeck et al. 2011, PMID 21522185); caspase-3 cleavage/pore assays (Rogers et al. 2017, PMID 28045099; Wang/Shao et al. 2017, PMID 28459430); minigene splicing assays for variant validation (Booth et al. 2018, PMID 29266521).
- **Resources:** MGI (mouse, MGI:1889850). No zebrafish/Drosophila/C. elegans DFNA5-deafness model retrieved.

---

## Key references (verified identifiers)

- Van Laer L, et al. **Nonsyndromic hearing impairment is associated with a mutation in DFNA5.** *Nat Genet.* 1998;20(2):194–197. PMID **9771715**; DOI 10.1038/2503. https://pubmed.ncbi.nlm.nih.gov/9771715/
- Bischoff AM, et al. **A novel mutation identified in the DFNA5 gene in a Dutch family.** *Audiol Neurootol.* 2004;9(1):34–46. PMID **14676472**; DOI 10.1159/000074185.
- Van Laer L, et al. **Mice lacking Dfna5 show a diverging number of cochlear fourth row outer hair cells.** *Neurobiol Dis.* 2005;19:386–399. PMID **16023581**; DOI 10.1016/j.nbd.2005.01.019.
- Op de Beeck K, et al. **The DFNA5 gene … encodes a novel apoptosis-inducing protein.** *Eur J Hum Genet.* 2011;19(9):965–973. PMID **21522185**; DOI 10.1038/ejhg.2011.63.
- Rogers C, et al. **Cleavage of DFNA5 by caspase-3 … mediates progression to secondary necrotic/pyroptotic cell death.** *Nat Commun.* 2017;8:14128. PMID **28045099**; DOI 10.1038/ncomms14128.
- Wang Y, et al. **Chemotherapy drugs induce pyroptosis through caspase-3 cleavage of a gasdermin.** *Nature.* 2017;547(7661):99–103. PMID **28459430**; DOI 10.1038/nature22393.
- Booth KT, et al. **Exonic mutations and exon skipping: Lessons learned from DFNA5.** *Hum Mutat.* 2018;39(3):433–440. PMID **29266521**; DOI 10.1002/humu.23384.
- Wang H, et al. **Further evidence for "gain-of-function" mechanism of DFNA5 related hearing loss.** *Sci Rep.* 2018;8(1):8424. PMID **29849037**; DOI 10.1038/s41598-018-26554-7. https://pmc.ncbi.nlm.nih.gov/articles/PMC5976723/
- Li L, et al. **DFNA5 (GSDME) c.991-15_991-13delTTC: Founder Mutation or Mutational Hotspot?** *Int J Mol Sci.* 2020;21(11):3951. https://pmc.ncbi.nlm.nih.gov/articles/PMC7312536/
- Zhang Z, et al. **Gasdermin E suppresses tumour growth by activating anti-tumour immunity.** *Nature.* 2020;579(7799):415–420. PMID **32188940**; DOI 10.1038/s41586-020-2071-9.
- De Schutter E, et al. **GSDME and its role in cancer.** *Int J Cancer.* 2021;148(12):2872–2883. PMID **33186472**; DOI 10.1002/ijc.33390.
- Mansard L, et al. **Identification of the First Single GSDME Exon 8 Structural Variants Associated with Autosomal Dominant Hearing Loss.** *Diagnostics (Basel).* 2022;12(1):207. PMID **35054374**; DOI 10.3390/diagnostics12010207. https://pmc.ncbi.nlm.nih.gov/articles/PMC8774889/
- Xiao Y, et al. **Gain-of-function variants in GSDME cause pyroptosis and apoptosis associated with post-lingual hearing loss.** *Hum Genet.* 2024;143(8):979–993. PMID **39066985**; DOI 10.1007/s00439-024-02694-x.
- OMIM #600994 (DFNA5); GeneReviews "Genetic Hearing Loss Overview" (NBK1434); NCBI GTR condition C1832932 / gene 1687; MGI:1889850.

Sources: [OMIM #600994 (mirror)](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/600994), [PMID 9771715](https://pubmed.ncbi.nlm.nih.gov/9771715/), [PMC8774889 (Diagnostics 2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8774889/), [PMC5976723 (Sci Rep 2018)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5976723/), [PMC7312536 (IJMS 2020)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7312536/), [GeneReviews NBK1434](https://www.ncbi.nlm.nih.gov/books/NBK1434/), [GTR C1832932](https://www.ncbi.nlm.nih.gov/gtr/conditions/C1832932/), [MGI:1889850](https://www.informatics.jax.org/marker/MGI:1889850), [Xiao 2024 (Hum Genet)](https://pubmed.ncbi.nlm.nih.gov/39066985/).

---

### Summary of retrieval gaps (flagged above)
- Specific **ICD-10/ICD-11, Orphanet, MeSH** codes for DFNA5 — not retrieved.
- Quantitative **prevalence/incidence, carrier frequency, penetrance %, gnomAD allele frequencies** — not retrieved.
- **DFNA5-specific QoL instrument data** and **omics (transcriptomic/proteomic/metabolomic) profiling of affected ears** — not available.
- Most abstracts were **faithfully paraphrased** (not verbatim) because the retrieval endpoint fell outside the fetch tool's verbatim-quote allowlist; quoted phrases came through verbatim via OMIM/search snippets or the accessible *Diagnostics* 2022 full text. The live OMIM clinical synopsis, ClinVar, and gnomAD should be consulted directly to fill the quantitative gaps.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 27 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 0 |
| References weighed for topical relevance | 24 |
| On topic | 16 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1159/000074185` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/humu.23384` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1007/s00439-024-02694-x` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 24 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 18 |
| Terms named correctly | 18 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:600994` (1 mention)
- `MGI:1889850` (7 mentions)
- `MGI:3583715` (1 mention)

21 of 24 terms resolved to a current term; the rest could not be looked up either way.