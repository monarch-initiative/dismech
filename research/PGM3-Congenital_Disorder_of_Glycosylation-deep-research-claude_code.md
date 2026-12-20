---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-16T18:07:37.708806'
end_time: '2026-12-16T18:15:15.803846'
duration_seconds: 458.1
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: PGM3-Congenital Disorder of Glycosylation
  mondo_id: MONDO:0014353
  category: Mendelian
  causal_genes: PGM3
  omim_id: OMIM:216920, OMIM:615816
  synonyms: PGM3-EXACT congenital disorder of glycosylation; immunodeficiency type
    23; CID due to PGM3 deficiency; IMD23; PGM3-CDG; combined immunodeficiency due
    to PGM3 deficiency; combined inflammatory and immunologic defect; immunodeficiency
    with hyper IgE and cognitive impairment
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
  web_search_requests: 10
  num_turns: 19
  total_cost_usd: 1.19134118
  session_id: aa80923b-4171-4458-956d-b163f4e90144
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 160
  retrieval_calls: 158
  assistant_text_blocks: 4
citation_count: 16
reference_validation:
  total_references: 20
  verified: 19
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.05
  quotes_checked: 16
  quotes_valid: 9
  quotes_unsupported: 7
  unsupported_quote_references:
  - PMID:24698316
  - PMID:37369151
  - PMC:PMC11583051
  - PMID:24589341
  - PMID:41608055
  relevance_assessed: 19
  on_topic: 13
  unresolved_references:
  - DOI:10.3389/fimmu.2024.1500381
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 108
  verified: 103
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 101
  labels_matching: 92
  labels_variant: 9
  not_configured: 4
  not_configured_terms:
  - MPATH:201
  - ORPHA:443811
  - ORPHA:446811
  - MGI:97566
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** PGM3-Congenital Disorder of Glycosylation
- **MONDO ID:** MONDO:0014353 (if available)
- **Causal gene(s):** PGM3
- **OMIM:** OMIM:216920, OMIM:615816
- **Synonyms:** PGM3-EXACT congenital disorder of glycosylation; immunodeficiency type 23; CID due to PGM3 deficiency; IMD23; PGM3-CDG; combined immunodeficiency due to PGM3 deficiency; combined inflammatory and immunologic defect; immunodeficiency with hyper IgE and cognitive impairment
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **PGM3-Congenital Disorder of Glycosylation** covering all of the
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

Bash is unavailable; switching to web search and the fetch agent.

The ontology lookup is running in the background. Meanwhile I'm searching for the mouse model and the Zhang 2014 details.

All 107 queries are resolved, including the retries. Match type shows whether the hit came from the exact label or from an exact synonym, since some hits matched only by synonym.

**HP**

| Query | obo_id | Label | Match |
|---|---|---|---|
| Eczema | HP:0000964 | Eczematoid dermatitis | synonym "Eczema" |
| Increased circulating IgE concentration | HP:0003212 | Increased circulating IgE concentration | label |
| Recurrent respiratory infections | HP:0002205 | Recurrent respiratory infections | label |
| Neutropenia | HP:0001875 | Decreased total neutrophil count | synonym "Neutropenia" |
| Lymphopenia | HP:0001888 | Decreased total lymphocyte count | synonym "Lymphopenia" |
| Eosinophilia | HP:0001880 | Increased total eosinophil count | synonym "Eosinophilia" |
| Bronchiectasis | HP:0002110 | Bronchiectasis | label |
| Intellectual disability | HP:0001249 | Intellectual disability | label |
| Global developmental delay | HP:0001263 | Global developmental delay | label |
| Hypotonia | HP:0001252 | Hypotonia | label |
| Myoclonus | HP:0001336 | Myoclonus | label |
| Ataxia | HP:0001251 | Ataxia | label |
| Skeletal dysplasia | HP:0002652 | Skeletal dysplasia | label |
| Brachydactyly | HP:0001156 | Brachydactyly | label |
| Short stature | HP:0004322 | Short stature | label |
| Failure to thrive | HP:0001508 | Failure to thrive | label |
| Pneumonia | HP:0002090 | Pneumonia | label |
| Recurrent otitis media | HP:0000403 | Recurrent otitis media | label |
| Asthma | HP:0002099 | Asthma | label |
| Food allergy | HP:0500093 | Food allergy | label |
| Autoimmunity | HP:0002960 | Autoimmunity | label |
| Vasculitis | HP:0002633 | Vasculitis | label (MPATH:201 "vasculitis" also returned) |
| Anemia | HP:0001903 | Anemia | label |
| Bone marrow failure | HP:0005528 | Bone marrow hypocellularity | synonym "Bone marrow failure" |
| Pancytopenia | HP:0001876 | Pancytopenia | label |
| Recurrent skin infections | HP:0001581 | Recurrent skin infections | label |
| Recurrent viral infections | HP:0004429 | Recurrent viral infections | label |
| Cutaneous abscess | HP:0031292 | Cutaneous abscess | label |
| Recurrent abscess formation | HP:0002722 | Recurrent abscess formation | label |
| Hypomyelination | HP:0003429 | CNS hypomyelination | no exact label or synonym match; returned for query |
| CNS hypomyelination | HP:0003429 | CNS hypomyelination | label |
| Scoliosis | HP:0002650 | Scoliosis | label |
| Pectus carinatum | HP:0000768 | Pectus carinatum | label |
| Decreased proportion of CD4-positive T cells | HP:0032218 | Decreased total CD4+ T cell proportion | synonym |
| CD4+ T-cell lymphopenia | HP:5210418 | Decreased total CD4+ T cell count | synonym (exact gave none; non-exact retry) |
| Reduced CD4 T cell count | none found | none | exact and non-exact both empty |
| B lymphocytopenia | HP:0010976 | Decreased total B cell count | synonym |
| Autosomal recessive inheritance | HP:0000007 | Autosomal recessive inheritance | label |
| Lymphoma | HP:0002665 | Lymphoma | label |
| Kyphosis | HP:0002808 | Kyphosis | label |
| Severe combined immunodeficiency | HP:0004430 | Severe combined immunodeficiency | label |
| Allergic rhinitis | HP:0003193 | Allergic rhinitis | label |
| Hypogammaglobulinemia | HP:0004313 | Decreased circulating immunoglobulin concentration | synonym "Hypogammaglobulinemia" |
| Decreased circulating IgM level | none found | none | exact gave none |
| Decreased circulating IgM concentration | HP:0002850 | Decreased circulating IgM concentration | label |
| Infantile onset | HP:0003593 | Infantile onset | label |
| Thrombocytopenia | HP:0001873 | Thrombocytopenia | label |
| Hepatosplenomegaly | HP:0001433 | Hepatosplenomegaly | label |

**GO**

| Query | obo_id | Label | Match |
|---|---|---|---|
| UDP-N-acetylglucosamine biosynthetic process | GO:0006048 | UDP-N-acetylglucosamine biosynthetic process | label |
| phosphoacetylglucosamine mutase activity | GO:0004610 | phosphoacetylglucosamine mutase activity | label |
| protein N-linked glycosylation | GO:0006487 | protein N-linked glycosylation | label |
| protein O-linked glycosylation | GO:0006493 | protein O-linked glycosylation | label |
| hexosamine biosynthetic process | none found | none | exact and non-exact both empty |
| hexosamine biosynthetic | none found | none | exact and non-exact both empty |
| T cell proliferation | GO:0042098 | T cell proliferation | label |
| T cell differentiation | GO:0030217 | T cell differentiation | label |
| cytosol | GO:0005829 | cytosol | label |
| endoplasmic reticulum | GO:0005783 | endoplasmic reticulum | label |
| Golgi apparatus | GO:0005794 | Golgi apparatus | label |
| neutrophil differentiation | GO:0030223 | neutrophil differentiation | label |
| hematopoietic progenitor cell differentiation | GO:0002244 | hematopoietic progenitor cell differentiation | label |

**CL**

| Query | obo_id | Label | Match |
|---|---|---|---|
| T cell | CL:0000084 | T cell | label |
| CD4-positive, alpha-beta T cell | CL:0000624 | CD4-positive, alpha-beta T cell | label |
| naive thymus-derived CD4-positive, alpha-beta T cell | CL:0000895 | naive thymus-derived CD4-positive, alpha-beta T cell | label |
| neutrophil | CL:0000775 | neutrophil | label |
| B cell | CL:0000236 | B cell | label |
| eosinophil | CL:0000771 | eosinophil | label |
| T-helper 2 cell | CL:0000546 | T-helper 2 cell | label |
| T-helper 17 cell | CL:0000899 | T-helper 17 cell | label |
| hematopoietic stem cell | CL:0000037 | hematopoietic stem cell | label |
| chondrocyte | CL:0000138 | chondrocyte | label |
| oligodendrocyte | CL:0000128 | oligodendrocyte | label |
| regulatory T cell | CL:0000815 | regulatory T cell | label |
| memory B cell | CL:0000787 | memory B cell | label |

**UBERON**

| Query | obo_id | Label | Match |
|---|---|---|---|
| bone marrow | UBERON:0002371 | bone marrow | label |
| skin of body | UBERON:0002097 | skin of body | label |
| lung | UBERON:0002048 | lung | label |
| brain | UBERON:0000955 | brain | label |
| skeletal system | UBERON:0001434 | skeletal system | label |
| thymus | UBERON:0002370 | thymus | label |
| immune system | UBERON:0002405 | immune system | label |
| hematopoietic system | UBERON:0002390 | hematopoietic system | label |
| central nervous system | UBERON:0001017 | central nervous system | label |
| femur | UBERON:0000981 | femur | label |
| white matter | UBERON:0002316 | white matter | label |

**NCBITaxon**

| Query | obo_id | Label | Match |
|---|---|---|---|
| Homo sapiens | NCBITaxon:9606 | Homo sapiens | label |
| Mus musculus | NCBITaxon:10090 | Mus musculus | label |
| Drosophila melanogaster | NCBITaxon:7227 | Drosophila melanogaster | label |
| Saccharomyces cerevisiae | NCBITaxon:4932 | Saccharomyces cerevisiae | label |
| Danio rerio | NCBITaxon:7955 | Danio rerio | label |
| Caenorhabditis elegans | NCBITaxon:6239 | Caenorhabditis elegans | label |
| Aspergillus fumigatus | NCBITaxon:746128 | Aspergillus fumigatus | label |

**NCIT**

| Query | obo_id | Label | Match |
|---|---|---|---|
| Hematopoietic Stem Cell Transplantation | NCIT:C15431 | Hematopoietic Cell Transplantation | synonym |
| Intravenous Immunoglobulin | NCIT:C121331 | Intravenous Immunoglobulin Therapy | synonym |
| Antibiotic Prophylaxis | NCIT:C51993 | Antibiotic Prophylaxis | label |
| Granulocyte Colony-Stimulating Factor | NCIT:C26078 | Granulocyte Colony-Stimulating Factor | label |
| Antifungal Agent | NCIT:C514 | Antifungal Agent | label |
| Lung Transplantation | NCIT:C15274 | Lung Transplantation | label |
| Corticosteroid | NCIT:C2322 | Corticosteroid | label |
| Dupilumab | NCIT:C162455 | Dupilumab | label |
| Uridine | NCIT:C922 | Uridine | label |
| N-Acetylglucosamine | NCIT:C83975 | N-Acetylglucosamine | label (NCIT:C77375 "N-Acetyl-Alpha-D-Glucosamine" also matches by synonym) |
| Genetic Counseling | NCIT:C15240 | Genetic Counseling | label |
| Whole Exome Sequencing | NCIT:C101295 | Whole Exome Sequencing | label |
| Prenatal Diagnosis | none found | none | exact gave none; non-exact top hits are unrelated GAIA classes |
| Preimplantation Genetic Diagnosis | none found | none | exact and non-exact both empty |

**Notes**
- The HP term ID for "CD4+ T-cell lymphopenia" is HP:5210418, which has seven digits, unlike the other HP IDs here. OLS returned it that way, so verify it before using it.
- Where the instructions allowed an alternative label, I used it only when the primary query had no exact match. The alternative was needed for "Decreased circulating IgM level" (HP:0002850).
- Several HP and NCIT queries returned a synonym match rather than a label match. The table marks these so you can check the label before using them.

All reads were of `https://www.ebi.ac.uk/ols4/api/search?q=<QUERY>&ontology=<ONT>&exact=true&rows=3`, plus non-exact retries for the cases above. All returned HTTP 200.

**Note on scope:** This report covers MONDO:0014353 (immunodeficiency 23). Its causal gene is **PGM3** (HGNC:8907), and the condition is also called PGM3-CDG or PGM3 deficiency. Direct PubMed, OMIM and Orphanet pages were blocked by bot checks during this session. Bibliographic data and abstract content were taken from the Europe PMC API, PMC, publisher pages and NCBI MedGen. Some abstract quotes are short fragments because only short quotes could be relayed. Items marked [summary-derived] come from summaries of partly read full text and should be checked against the source.

---

# PGM3-Congenital Disorder of Glycosylation (Immunodeficiency 23; PGM3 deficiency)

## 1. Disease Information

**What it is.** PGM3-CDG is an autosomal recessive congenital disorder of glycosylation (CDG) and inborn error of immunity. It is caused by biallelic, mostly hypomorphic variants in **PGM3**, which encodes phosphoacetylglucosamine mutase (also called phosphoglucomutase 3).

- **Enzyme function:** the enzyme converts GlcNAc‑6‑P to GlcNAc‑1‑P during UDP‑GlcNAc synthesis. UDP‑GlcNAc is "a sugar nucleotide critical to multiple glycosylation pathways including protein N- and O-glycosylation" ([UniProt O95394](https://rest.uniprot.org/uniprotkb/O95394.txt)).
- **Clinical spectrum:** a hyper‑IgE‑syndrome‑like picture (atopy, eczema, high IgE, recurrent infections), combined immunodeficiency (CID), and a SCID form with neutropenia, skeletal dysplasia and bone marrow failure. Neurocognitive impairment, autoimmunity and EBV‑driven malignancy also occur.
- **Founding reports (2014):**
  - Zhang et al., PMID 24589341: "autosomal recessive, hypomorphic PGM3 mutations underlie a disorder of severe atopy, immune deficiency, autoimmunity, intellectual disability and hypomyelination" (wording as relayed by search; [PubMed](https://ncbi.nlm.nih.gov/pubmed/24589341)).
  - Sassi et al., PMID 24698316: "biallelic hypomorphic mutations… associated with impaired glycosylation and a hyper-IgE-like phenotype" ([PubMed](https://pubmed.ncbi.nlm.nih.gov/24698316/)).
  - Stray‑Pedersen et al., PMID 24931394: "We define PGM3-CDG as a treatable immunodeficiency" ([PMC4085583](https://pmc.ncbi.nlm.nih.gov/articles/PMC4085583)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0014353 (immunodeficiency 23) ([OLS](https://www.ebi.ac.uk/ols4/)) |
| OMIM (phenotype) | 615816; gene 172100 (HGNC). OMIM 216920 was supplied in the template, but its content could not be retrieved (OMIM returned 403). |
| MedGen | UID 862808 / CUI C4014371, "PGM3-related congenital disorder of glycosylation (IMD23; IVMS)" ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/?term=615816)) |
| Orphanet | ORPHA:443811 "PGM3-CDG" per MedGen and UniProt. HGNC lists ORPHA:446811, so this needs checking. |
| ICD‑10 / ICD‑11 / MeSH | Not retrieved (the Orphanet page was blocked) |
| Gene | HGNC:8907; NCBI Gene 5238; Ensembl ENSG00000013375; UniProt O95394; 6q14.1; MANE NM_015599.3; EC 5.4.2.3 ([HGNC](https://rest.genenames.org/fetch/symbol/PGM3)) |

**Synonyms.** IMD23; PGM3‑CDG; phosphoglucomutase 3 deficiency; combined immunodeficiency due to PGM3 deficiency; immunodeficiency with hyper‑IgE and cognitive impairment; immunodeficiency–vasculitis–myoclonus syndrome (IVMS) (MedGen/MONDO).

**Data source type.** Evidence is aggregated from case series and case reports, plus one systematic review of 44 published patients ([Yang 2024, PMID 39776909](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2024.1500381/full)) and one prospective NIH natural‑history cohort of 10 patients ([Wang, J Hum Immun 2025/26, PMID 41608055](https://rupress.org/jhi/article/2/2/e20250176/278570/Extended-clinical-phenotypes-and-long-term)). No registry or EHR data were found.

## 2. Etiology

- **Causal factor:** biallelic germline loss‑of‑function, mostly hypomorphic, variants in PGM3. These reduce enzyme activity and UDP‑GlcNAc supply, which causes defective N‑ and O‑glycosylation (PMID 24589341). Complete loss is not seen in patients: "complete absence of PGM3 is embryonically lethal" ([Milner 2023, PMID 37369151](https://pmc.ncbi.nlm.nih.gov/articles/PMC11583051/)).
- **Genetic risk factors:**
  - Consanguinity is the main risk factor (Tunisian, Pakistani/Afghani and other consanguineous kindreds; PMIDs 24698316, 28704707).
  - Tunisia has a founder allele, p.Glu340del.
  - Disease severity correlates with residual PGM3 expression: "low levels of residual PGM3 expression are correlated with disease severity" (PMID 39776909).
- **Modifiers:** Wang et al. attribute heterogeneity to "residual PGM3 enzyme activity, genetic background, and environmental exposures" (PMID 41608055). No specific modifier gene has been identified.
- **Environmental and protective factors:** none have been established. Infections, especially EBV, shape the phenotype (Section 5).
- **Gene–environment interaction:** the main interaction is between the glycosylation defect and pathogen exposure, including EBV‑associated lymphomagenesis (PMID 41608055). Exogenous GlcNAc can restore UDP‑GlcNAc in vitro (Milner, PMID 37369151). No CTD or GWAS data are available.

## 3. Phenotypes

The main frequency source is Yang 2024 (n=44; [PMID 39776909](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2024.1500381/full)). Frequencies marked † are summary‑derived. The NIH cohort (n=10) is PMID 41608055.

| Phenotype | HPO | Frequency / notes |
|---|---|---|
| Recurrent infections (overall) | HP:0002205 (Recurrent respiratory infections) | 93% overall; recurrent respiratory infections in 39/42 |
| Pneumonia | HP:0002090 (Pneumonia) | 32/42 |
| Recurrent otitis media | HP:0000403 (Recurrent otitis media) | 21/42 |
| Bronchiectasis | HP:0002110 (Bronchiectasis) | 13/42; 5/10 in the NIH cohort; a major cause of morbidity |
| Recurrent viral and skin infections; candidiasis | HP:0004429 (Recurrent viral infections); HP:0001581 (Recurrent skin infections) | Viral 18; candidiasis 13; molluscum 4/10 (NIH) |
| Abscesses | HP:0002722 (Recurrent abscess formation) | Reported; frequency not retrieved |
| Eczema / atopic dermatitis | HP:0000964 (Eczematoid dermatitis) | 37/44; 10/10 (NIH); onset at 2–3 months (PMID 24931394) |
| Atopy (overall) | — | 84% |
| Food allergy | HP:0500093 (Food allergy) | 9/10 (NIH) |
| Asthma, allergic rhinitis, EoE, ABPA | HP:0002099 (Asthma); HP:0003193 (Allergic rhinitis) | Reported. EoE in 2 and ABPA in 1 in the NIH cohort |
| Raised IgE | HP:0003212 (Increased circulating IgE concentration) | 25/32 (78%)†; median 9,320 IU/mL (range 650–141,300)†. IgE can be normal (PMID 26482871; PMID 24931394 P1 and P3) |
| Lymphopenia | HP:0001888 (Decreased total lymphocyte count) | 65%† |
| Low CD4+ T cells / naive CD4 | HP:5210418 (Decreased total CD4+ T cell count) | 32/34 (94%)†; naive CD4 reduced in 9/9 studied |
| Eosinophilia | HP:0001880 (Increased total eosinophil count) | 54%† |
| Neutropenia | HP:0001875 (Decreased total neutrophil count) | 43%†; chronic and severe in the NIH cohort |
| Anemia | HP:0001903 (Anemia) | 35%† |
| Bone marrow failure | HP:0005528 (Bone marrow hypocellularity) | 11%†; SCID form (PMID 24931394) |
| Thrombocytopenia | HP:0001873 (Thrombocytopenia) | 3%† |
| Low B cells | HP:0010976 (Decreased total B cell count) | B‑cell abnormality in 71%† (mostly low memory B cells) |
| Low IgM | HP:0002850 (Decreased circulating IgM concentration) | 2/3 in PMID 24931394 |
| Severe combined immunodeficiency | HP:0004430 (Severe combined immunodeficiency) | 11/44 (SCID group); CID 7/44; HIES‑like 26/44 |
| Skeletal dysplasia (Desbuquois‑like) | HP:0002652 (Skeletal dysplasia) | 61% overall, but only 18% present in utero or at birth† (these figures conflict). Features: brachydactyly HP:0001156 (Brachydactyly), "monkey‑wrench" femora, pectus carinatum HP:0000768 (Pectus carinatum), Wormian bones. Scoliosis HP:0002650 (Scoliosis) in 6/10 (NIH). |
| Developmental delay / intellectual disability | HP:0001263 (Global developmental delay); HP:0001249 (Intellectual disability) | Developmental delay 61%; neurological disorder 48%; neurocognitive impairment 7/10 (NIH) |
| Hypotonia, myoclonus, ataxia | HP:0001252 (Hypotonia); HP:0001336 (Myoclonus); HP:0001251 (Ataxia) | Listed in MedGen/HPO; myoclonus is part of IVMS. Frequency not retrieved |
| CNS hypomyelination | HP:0003429 (CNS hypomyelination) | Zhang 2014 (PMID 24589341) |
| Failure to thrive | HP:0001508 (Failure to thrive) | 40% |
| Autoimmunity, vasculitis | HP:0002960 (Autoimmunity); HP:0002633 (Vasculitis) | 5/10 (NIH): cutaneous leukocytoclastic vasculitis 4, MPGN 2, psoriasis 1. Bullous pemphigoid reported (PMID 36566211) |
| Lymphoma (EBV+) | HP:0002665 (Lymphoma) | 3/10 (NIH): Hodgkin lymphoma and DLBCL; plus ocular squamous cell carcinoma |

- **Onset:** infantile, HP:0003593 (Infantile onset); median age at presentation 1 year (PMID 39776909).
- **Severity:** variable, from lethal SCID to mild HIES‑like disease. The p.Asp267Tyr families had "a mild form of PGM3 deficiency" ([PMID 41904308](https://pmc.ncbi.nlm.nih.gov/articles/PMC13156099/)).
- **Quality of life:** no EQ‑5D or SF‑36 data were found. Burden comes from chronic infection, bronchiectasis, neurologic decline (one patient wheelchair‑bound, PMID 41608055) and severe atopy.

## 4. Genetic/Molecular Information

**Gene.** PGM3 (HGNC:8907), 6q14.1; aliases AGM1 and PAGM. The protein is 542 aa, Mg²⁺‑dependent, and cytosolic: GO:0005829 (cytosol). It catalyses CHEBI:57776 (N-acetyl-alpha-D-glucosamine 1-phosphate(2-)) ⇌ N‑acetyl‑D‑glucosamine 6‑phosphate. Its pathway product is CHEBI:16264 (UDP-N-acetyl-alpha-D-glucosamine) (UniProt O95394).

**Selected pathogenic variants** (all germline; inherited as autosomal recessive)

| Variant | Type | Notes / source |
|---|---|---|
| p.Glu340del | in‑frame deletion | Tunisian founder; severe phenotype; 13/44 patients (29.5%); shared ~10 Mb haplotype, founder event ~100 years ago (PMID 28704707; PMID 39776909) |
| c.737A>G p.Asn246Ser | missense | ~1% of wild‑type activity; SCID with skeletal dysplasia (PMID 24931394) |
| c.715G>C p.Asp239His + 1.2 Mb 6q14.1–q14.2 deletion | missense + deletion (CNV) | 59% activity in E. coli assay (PMID 24931394) |
| c.737dupA p.Asn246Lysfs*7 / c.1352A>G p.Gln451Arg | frameshift / missense | p.Gln451Arg ~50% activity; patient died at 7 months (PMID 24931394) |
| p.Glu529Gln + c.1438_1442del p.Leu480Serfs*10 | missense / frameshift | NIH kindred I; 5/44 patients (PMIDs 24589341, 41608055) |
| p.Asp325Glu; p.Ala328Thr; p.Ala531Val + p.Ser207Ter | missense / nonsense | NIH cohort (PMID 41608055) |
| p.Ile322Thr; p.Leu83Ser; p.Asp502Tyr; p.Phe379Leu | missense | Variants tested in Yang 2024 (PMID 39776909) |
| p.Val282Ala | missense | Combined immunodeficiency with bullous pemphigoid (PMID 36566211) |
| p.Asp267Tyr | missense | VUS (PM5, PP3, PM2); milder HIES phenotype (PMID 41904308) |
| Splice‑site variant | splice | "Eleven percent intact PGM3" (PMID 30157810) |
| De novo variant | — | Treated with HSCT (PMID 35040011) |
| Swedish family (reported 1976) | homozygous missense | Infection susceptibility without hyper‑IgE (PMID 26482871) |

- **Variant classes and mechanism:** variants are mostly missense or in‑frame. Every reported patient carries at least one hypomorphic allele, consistent with null alleles being embryonic lethal. The mechanism is loss of function. There is no evidence for dominant‑negative or gain‑of‑function effects, and heterozygous carriers are unaffected.
- **Not retrieved:** ClinVar classification counts and gnomAD allele frequencies.
- **Not applicable / no data:** somatic variants, epigenetic changes, modifier genes. The only chromosomal abnormality reported is the 1.2 Mb deletion acting as the second allele (PMID 24931394).

## 5. Environmental Information

There are no toxin or lifestyle causes.

- **Infectious agents that drive morbidity:**
  - Bacteria (29/42 patients).
  - Viruses, including molluscum and EBV. EBV causes EBV+ Hodgkin lymphoma and DLBCL (PMID 41608055).
  - Candida (13/44).
  - Fungi: ABPA (*Aspergillus fumigatus*, NCBITaxon:746128) and allergic fungal otomastoiditis (PMID 41608055).
- **COVID‑19:** a fatal case of COVID‑19 respiratory failure was reported (PMID 41608055) [summary-derived].

## 6. Mechanism / Pathophysiology

**Causal chain**

1. Biallelic hypomorphic PGM3 variants lead to reduced PGM3 protein abundance and/or catalytic activity. This is demonstrated in patient cells and in E. coli assays (PMIDs 24589341, 24931394, 28704707).
2. Reduced GlcNAc‑6‑P → GlcNAc‑1‑P conversion in the hexosamine pathway results in a lower intracellular UDP‑GlcNAc pool. This is demonstrated: "decreased enzyme activity and reduced UDP-GlcNAc" (PMID 24589341).
3. Low UDP‑GlcNAc leads to decreased N‑linked and O‑linked (including O‑GlcNAc) protein glycosylation in patient cells (PMID 24589341). Serum transferrin isoelectric focusing is usually **normal** (PMID 24931394), so the defect is tissue‑ and cell‑selective. Greig 2007 found "specific rather than wholesale changes" in mice (PMID 17548465).
4. The pathway then branches:
   - **4a. T cells.**
     - Naive T cells are especially sensitive to reduced UDP‑GlcNAc (Milner, PMID 37369151). This leads to reduced naive CD4+ counts and defective TCR‑driven proliferation (15/20 patients).
     - Pharmacological PGM3 inhibition with FR054 lowered UDP‑GlcNAc, complex N‑glycans, O‑GlcNAc, glycolysis and mitochondrial respiration (in vitro, PMID 39776909).
   - **4b. Th skewing.** Partial PGM3 loss enhanced Th1 and Th2 differentiation and attenuated Th17 and Treg differentiation (in vitro, PMID 39776909). Patient CD4 cells showed increased Th2 and Th17 cytokines (PMID 24589341); the two studies conflict on Th17. Either way, Th2 skewing results in atopy and high IgE.
   - **4c. Cytokine receptor glycosylation.** Hypoglycosylation reduces gp130 surface expression, which leads to "attenuated gp130-dependent STAT3 phosphorylation" (PMID 41904308; Ben‑Ali 2019 as cited in PMID 37369151). The proposed result is an HIES‑like phenocopy of STAT3 and IL‑6 signalling defects, possibly with IL‑4R upregulation (hypothesis, Milner).
   - **4d. Haematopoiesis.** Glycosylation‑sensitive myeloid and lymphoid progenitors cause neutropenia, lymphopenia, anaemia and bone marrow failure. This is supported by hypomorphic mice that are "anemic, leukopenic, and thrombocytopenic" (PMID 17548465). The human mechanism is inferred.
   - **4e. Cartilage and bone.** The proposed mechanism is defective proteoglycan glycosylation in chondrocytes (inferred), resulting in Desbuquois‑like skeletal dysplasia (PMID 24931394).
   - **4f. CNS.** The proposed mechanism is defective myelin glycoprotein glycosylation (inferred), resulting in hypomyelination, intellectual disability and myoclonus (PMID 24589341).
5. Combined immunodeficiency and neutropenia lead to recurrent sinopulmonary infection, which results in bronchiectasis. Impaired EBV control results in EBV+ lymphoma, which drives early‑adult mortality (PMID 41608055).

**Ontology terms**

- **GO terms:**
  - GO:0004610 (phosphoacetylglucosamine mutase activity)
  - GO:0006048 (UDP-N-acetylglucosamine biosynthetic process)
  - GO:0006487 (protein N-linked glycosylation)
  - GO:0006493 (protein O-linked glycosylation)
  - GO:0042098 (T cell proliferation)
  - GO:0030217 (T cell differentiation)
  - GO:0030223 (neutrophil differentiation)
  - GO:0002244 (hematopoietic progenitor cell differentiation)
- **CL terms:**
  - CL:0000895 (naive thymus-derived CD4-positive, alpha-beta T cell)
  - CL:0000624 (CD4-positive, alpha-beta T cell)
  - CL:0000546 (T-helper 2 cell)
  - CL:0000899 (T-helper 17 cell)
  - CL:0000815 (regulatory T cell)
  - CL:0000775 (neutrophil)
  - CL:0000771 (eosinophil)
  - CL:0000787 (memory B cell)
  - CL:0000037 (hematopoietic stem cell)
  - CL:0000138 (chondrocyte)
  - CL:0000128 (oligodendrocyte); oligodendrocyte involvement is inferred
- **Omics:** no transcriptomic, proteomic or single‑cell datasets for PGM3 deficiency were identified. Glycomic and metabolic findings come from targeted assays only (PMID 39776909).

## 7. Anatomical Structures Affected

- **Primary:**
  - immune and haematopoietic systems: UBERON:0002405 (immune system), UBERON:0002390 (hematopoietic system), UBERON:0002371 (bone marrow), UBERON:0002370 (thymus); thymus involvement is inferred from T lymphopenia
  - UBERON:0002097 (skin of body)
  - UBERON:0002048 (lung)
- **Secondary:**
  - UBERON:0001434 (skeletal system), UBERON:0000981 (femur)
  - UBERON:0001017 (central nervous system), UBERON:0002316 (white matter)
  - kidney (MPGN; no UBERON term was looked up)
  - eye (squamous cell carcinoma)
- **Subcellular:** cytosol, GO:0005829 (cytosol), where UDP‑GlcNAc is synthesised. Downstream glycosylation takes place in GO:0005783 (endoplasmic reticulum) and GO:0005794 (Golgi apparatus).
- **Laterality:** systemic and bilateral.

## 8. Temporal Development

- **Onset:** infancy, with eczema from 2–3 months (PMID 24931394) and a median presentation age of 1 year (PMID 39776909). Skeletal anomalies can be visible in utero.
- **Course:** chronic and lifelong. It is often progressive: bronchiectasis, neurological decline, bone marrow failure in the SCID form, and lymphoma in young adulthood (PMID 41608055).
- **Remission:** none spontaneous. HSCT can correct the haematological and immune manifestations.
- **Critical period:** early infancy for the SCID form. One untransplanted infant died at 7 months (PMID 24931394), and two siblings died of infection at 5 and 7 months.

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance) (OMIM via MedGen). One de novo allele has been reported (PMID 35040011).
- **Penetrance and expressivity:** penetrance appears complete for biallelic variants. Expressivity is highly variable, both between and within families.
- **Not reported:** anticipation and germline mosaicism.
- **Prevalence:** ultra‑rare. There were 44 published patients from 21 families by 2023 (PMID 39776909), plus later reports (5 in PMID 41904308; NIH cohort). No population prevalence or incidence figure was retrieved.
- **Populations:** Tunisian founder p.Glu340del, with 12 patients from 3 consanguineous families in west‑central Tunisia (PMID 28704707). Other reports include Afghani, Mexican‑American, German (PMID 24931394), Swedish (PMID 26482871), Turkish (PMID 41904308) and Iranian (PMID 36566211) patients, and US kindreds.
- **Not available:** sex ratio (no bias reported; NIH cohort 7 male : 3 female), carrier frequency, and gnomAD data.

## 10. Diagnostics

- **Laboratory:**
  - CBC: neutropenia, lymphopenia, eosinophilia.
  - Lymphocyte subsets: low CD4 and naive CD4, low memory B cells.
  - Serum IgE, often very high.
  - Immunoglobulins: variable.
  - Lymphocyte proliferation to mitogens.
- **Glycosylation testing:**
  - Transferrin IEF and ApoCIII are typically **normal**, so a normal CDG screen does not exclude the diagnosis (PMID 24931394).
  - L‑PHA lectin binding on CD4+ T cells can detect hypoglycosylation; it normalised after HSCT (PMID 41608055) [summary-derived].
- **Specialised and functional assays:**
  - PGM3 enzyme activity, UDP‑GlcNAc measurement and PGM3 protein western blot (PMIDs 24589341, 30157810).
  - gp130 surface expression and pSTAT3 (PMID 41904308).
- **Imaging:**
  - Skeletal survey: brachydactyly, monkey‑wrench femora, Wormian bones, vertebral clefts.
  - Brain MRI: hypomyelination.
  - Chest CT: bronchiectasis.
- **Genetic testing:**
  - WES/WGS or inborn‑errors‑of‑immunity and CDG panels including PGM3 is the diagnostic standard (all index cases were found by WES or linkage).
  - CNV analysis or chromosomal microarray is needed to detect deletions (PMID 24931394).
  - Targeted p.Glu340del testing is appropriate for Tunisian patients.
- **Clinical criteria:** no formal criteria exist. NIH HIES scores were 38–43 in some patients (PMID 41608055).
- **Differential diagnosis:**
  - STAT3‑HIES (dominant negative), DOCK8 deficiency (Sassi: STAT3 and DOCK8 normal), ERBIN deficiency, IL6ST/IL6R defects.
  - SCID and severe congenital neutropenia.
  - Desbuquois dysplasia (CANT1/XYLT1).
  - Other CDGs.
- **Screening:** no newborn screening exists. TREC‑based newborn screening may detect the SCID form; this is inferred and not documented in retrieved sources.

## 11. Outcome/Prognosis

- **Survival:**
  - Systematic review: about 80% at 3 years, 66% at 16 years and 56% at 44 years. Deaths were 14–16/44, a number that is inconsistent within the paper (PMID 39776909) [summary-derived].
  - NIH cohort: 4/10 died, at ages 18–42, from EBV+ DLBCL (2), squamous cell carcinoma (1) and COVID‑19 respiratory failure (1). Survival was about 83% at age 20 and 63% at age 40 (PMID 41608055) [summary-derived].
  - The disease "often lead[s] to premature mortality in early adulthood" (PMID 41608055).
- **Morbidity:** bronchiectasis (one patient needed bilateral lung transplant at 28), neurocognitive disability, autoimmune nephritis (MPGN) and malignancy.
- **Prognostic factors:**
  - Residual PGM3 expression or activity (PMID 39776909).
  - Genotype: p.Glu340del and p.Asn246Ser are severe; p.Asp267Tyr is mild.
  - SCID phenotype or bone marrow failure.
- **Quality of life:** no validated QoL data were found.

## 12. Treatment

| Intervention | NCIT | Evidence |
|---|---|---|
| Allogeneic HSCT | NCIT:C15431 (Hematopoietic Cell Transplantation) | Engraftment and correction of neutropenia and lymphopenia in 2/2 patients (PMID 24931394: "both had successful engraftment"). Complete immune reconstitution in 3/4 in the review, with one death after HSCT at 8 months (PMID 39776909). 2/2 in the NIH cohort improved (PMID 41608055). Successful HSCT also reported for a de novo case (PMID 35040011). |
| Antimicrobial prophylaxis | NCIT:C51993 (Antibiotic Prophylaxis); NCIT:C514 (Antifungal Agent) | Used in 39/44 patients, with incomplete efficacy (PMID 39776909) |
| Immunoglobulin replacement | NCIT:C121331 (Intravenous Immunoglobulin Therapy) | Variable or minimal benefit (PMIDs 39776909, 41608055) |
| G‑CSF | NCIT:C26078 (Granulocyte Colony-Stimulating Factor) | Modest to moderate improvement in 3 patients (PMID 41608055) [summary-derived] |
| Dupilumab; omalizumab | NCIT:C162455 (Dupilumab) | Rapid eczema improvement in an infant case. However, 3 NIH patients had first‑dose hypersensitivity, including one anaphylaxis requiring ICU admission (PMID 41608055) [summary-derived]. |
| Topical or systemic corticosteroids | NCIT:C2322 (Corticosteroid) | For eczema and autoimmunity (supportive) |
| Lung transplantation | NCIT:C15274 (Lung Transplantation) | One patient, for bronchiectasis (PMID 41608055) |
| Oral GlcNAc ± uridine (NCT02511041) | NCIT:C83975 (N-Acetylglucosamine); NCIT:C922 (Uridine) | Rationale: GlcNAc restores UDP‑GlcNAc in vitro (PMID 37369151). The trial treated 2 patients and was halted for enhanced inflammation (a vasculitis flare and rising proteinuria) (PMID 41608055) [summary-derived]. |

- **Not available:** gene therapy, RNA‑based therapy and pharmacogenomic data.
- **Overall strategy:** prophylaxis and atopy management, with early HSCT consideration. Wang et al. say HSCT "appears promising for atopy and infection susceptibility" (PMID 41608055).

## 13. Prevention

- **Primary prevention:** carrier testing and cascade testing in affected families. PGD and prenatal diagnosis are possible once the familial variants are known; this is general practice, not PGM3‑specific evidence. Genetic counselling: NCIT:C15240 (Genetic Counseling). Founder‑allele testing is relevant in Tunisia.
- **Secondary prevention:** early WES (NCIT:C101295 (Whole Exome Sequencing)) in infants with eczema plus neutropenia or lymphopenia or skeletal dysplasia.
- **Tertiary prevention:**
  - antimicrobial prophylaxis
  - surveillance for bronchiectasis, EBV viraemia and lymphoma
  - avoiding live vaccines in the CID/SCID forms (general IEI practice; not PGM3‑specific evidence)

## 14. Other Species / Natural Disease

- **Natural disease:** no naturally occurring PGM3 deficiency was found in animals. The OMIA search was not performed.
- **Orthologs:** PGM3/AGM1 is conserved across eukaryotes. Mouse *Pgm3* is MGI:97566 ([IMPC](https://mousephenotype.org/data/genes/MGI:97566)). The yeast ortholog is AGM1/PCM1, but no source was retrieved for it. Zoonotic potential: not applicable.

## 15. Model Organisms

- **Mouse (NCBITaxon:10090 (Mus musculus)):**
  - **Hypomorphic models (Greig et al. 2007, Mol Cell Biol, PMID 17548465):** generated with two hypomorphic Agm1/Pgm3 mutations. "Mice with no Pgm3 die before implantation."
    - Mice with partial activity are viable. Those with milder activity loss are sterile, have altered pancreatic architecture, and are "anemic, leukopenic, and thrombocytopenic," with "specific rather than wholesale changes" to glycosylation ([PMC1952135](https://pmc.ncbi.nlm.nih.gov/articles/PMC1952135)).
    - Recapitulation: these mice recapitulate the haematological cytopenias. They do not model the skeletal or atopic phenotypes; this is limited evidence.
  - **Other mouse alleles:**
    - An MGI gene‑trap allele is annotated as embryonic lethal.
    - The IMPC CRISPR allele Pgm3^em1(IMPC)Hmgu has a 966 bp deletion and is preweaning lethal with complete penetrance ([MGI](https://www.informatics.jax.org/marker/phenotypes/MGI:97566)).
- **Cellular models:**
  - Patient fibroblasts and T cells (PMIDs 24589341, 24698316).
  - E. coli expression of mutant PGM3 for activity assays (PMID 24931394).
  - Pharmacological PGM3 inhibition with FR054 in primary human CD4+ T cells and in cell lines expressing 12 mutant constructs (PMID 39776909).
- **Other organisms:** no zebrafish, Drosophila or C. elegans disease models were identified in the searches.
- **Limitations:** null alleles are lethal, and no model reproduces the human HIES‑like, neurological and skeletal spectrum.

---

### Key references
- PMID 24589341: Zhang Y et al., J Allergy Clin Immunol 2014
- PMID 24698316: Sassi A et al., J Allergy Clin Immunol 2014
- PMID 24931394: Stray‑Pedersen A et al., Am J Hum Genet 2014 ([PMC4085583](https://pmc.ncbi.nlm.nih.gov/articles/PMC4085583))
- PMID 17548465: Greig KT et al., Mol Cell Biol 2007
- PMID 26482871: Lundin KE et al., Clin Immunol 2015
- PMID 28704707: Ben‑Khemis L et al. (author per Europe PMC; another index lists Mekki N), Mol Immunol 2017
- PMID 30157810: BMC Pediatr 2018
- PMID 33534079: Fusaro M et al., J Clin Immunol 2021
- PMID 35040011: Winslow A et al., J Clin Immunol 2022
- PMID 36566211: Fallahi M et al., 2022
- PMID 37369151: Milner JD, Curr Opin Immunol 2023 ([PMC11583051](https://pmc.ncbi.nlm.nih.gov/articles/PMC11583051/))
- PMID 39776909: Yang L et al., Front Immunol 2024 ([full text](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2024.1500381/full))
- PMID 41608055: Wang C et al., J Hum Immun 2025/26 ([rupress](https://rupress.org/jhi/article/2/2/e20250176/278570/Extended-clinical-phenotypes-and-long-term))
- PMID 41904308: Gemici Karaaslan B et al., J Clin Immunol 2026 ([PMC13156099](https://pmc.ncbi.nlm.nih.gov/articles/PMC13156099/))
- PMID 42286793: Cherneskie J et al., Pediatr Allergy Immunol 2026; no abstract retrieved

**Databases:** [MedGen](https://www.ncbi.nlm.nih.gov/medgen/?term=615816) · [HGNC](https://rest.genenames.org/fetch/symbol/PGM3) · [UniProt O95394](https://rest.uniprot.org/uniprotkb/O95394.txt) · [EBI OLS4](https://www.ebi.ac.uk/ols4/) · [ClinicalTrials NCT02511041](https://ctv.veeva.com/study/immunologic-effects-of-supplemental-monosaccharide-and-nucleoside-derivatives-in-patients-with-inher)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 16 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 7 |
| References weighed for topical relevance | 19 |
| On topic | 13 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.3389/fimmu.2024.1500381` (4 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

3 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:24698316`: "biallelic hypomorphic mutations… associated with impaired glycosylation and a hyper-IgE-like phenotype"
  - closest text in source: "CONCLUSION: Impairment of PGM3 function leads to a novel primary (inborn) error of development and immunity because biallelic hypomorphic mutations are associated with impaired glycosylation and a hyper-IgE-like phenotype"
- `PMID:37369151` *(abstract only)*: "complete absence of PGM3 is embryonically lethal"
  - closest text in source: "ERBIN and phosphoglucomutase 3 (PGM3) mutations both lead to rare primary atopic disorders characterized by allergic disease and connective tissue abnormalities, though each disorder has its own rather unique pattern of multisystem presentations"
- `PMC:PMC11583051` *(abstract only)*: "complete absence of PGM3 is embryonically lethal"
  - closest text in source: "ERBIN and phosphoglucomutase 3 (PGM3) mutations both lead to rare primary atopic disorders characterized by allergic disease and connective tissue abnormalities, though each disorder has its own rather unique pattern of multisystem presentations"
- `PMID:24589341`: "decreased enzyme activity and reduced UDP-GlcNAc"
  - closest text in source: "Although PGM3 protein expression was variably diminished, impaired function was demonstrated by decreased enzyme activity and reduced uridine diphosphate-N-acetyl-D-glucosamine, along with decreased O- and N-linked protein glycosylation in patients' cells"
- `PMID:37369151` *(abstract only)*: "attenuated gp130-dependent STAT3 phosphorylation"
  - Text part not found as substring: 'attenuated gp130-dependent STAT3 phosphorylation' (note: only abstract available for PMID:37369151, full text may contain this excerpt)
- `PMID:41608055`: "often lead[s] to premature mortality in early adulthood"
  - closest text in source: "PGM3 deficiency is a multisystem disorder characterized by recurrent infections, chronic severe neutropenia, and virus-associated malignancies, often leading to premature mortality in early adulthood"
- `PMID:41608055`: "appears promising for atopy and infection susceptibility"
  - closest text in source: "Clinical features of patients with PGM3 deficiency | P# | Kindred code | Age at last follow-up, sex | PGM3 variants | Atopy | Oto-sino-pulmonary infections | Mucocutaneous viral infections | Neurocognitive impairments | Skeletal abnormality | Chronic neutropenia | Clinical autoimmunity | Malignancy | Others | NIH HIES score | HSCT | Outcomes | | 1 | I.1a | 47, M | Compound heterozygous, c.1585G>C, p.Glu529Gln; c.1438_1442del, p.Leu480SerfsTer10 [rowspan=4] | Atopic dermatitis | Recurrent, c/b bronchiectasis | No | Yes | Scoliosis, degenerative disc disease | No | MPGN (failed kidney transplantation, on dialysis), cutaneous leukocytoclastic vasculitis | No | Nonischemic cardiomyopathy | 36 | No | Alive | | 2 | I.2 | 41, F | Atopic dermatitis, food allergy | Recurrent, c/b bronchiectasis | No | Yes | Scoliosis, degenerative disc disease | Yes | Cutaneous leukocytoclastic vasculitis | EBV-positive DLBCL | Chronic norovirus infection | 39 | No | Died | | 3 | I.3 | 37, M | Atopic dermatitis, food allergy, eosinophilic esophagitis | Recurrent, c/b bronchiectasis | Molluscum contagiosum, HSV-1 infection (skin, mouth, and eye) | Yes | Scoliosis | Yes | Cutaneous leukocytoclastic vasculitis | EBV-positive Hodgkin lymphoma, DLBCL | ​ | 43 | No | Died | | 4 | I.4 | 42, M | Atopic dermatitis, food allergy, eosinophilic esophagitis | Recurrent, c/b bronchiectasis | Molluscum contagiosum, HSV-1 infection (skin) | Yes | Scoliosis | No | MPGN, cutaneous leukocytoclastic vasculitis | EBV-positive Hodgkin lymphoma; right eye SCC | ​ | 40 | No | Died | | 5 | II.1 | 24, M | Homozygous, c.975T>G, p.Asp325Glu [rowspan=3] | Atopic dermatitis, food allergy, allergic bronchopulmonary aspergillosis | Recurrent, c/b bronchiectasis | No | Yes | Scoliosis | Yes (with positive anti-neutrophil antibody) | Psoriasis | No | ​ | 42 | No | Alive | | 6 | II.2 | 18, M | Atopic dermatitis, food allergy | Recurrent | Verruca plana | Yes | Scoliosis | Yes | No | No | Coombs-negative hemolytic anemia | 38 | No | Died | | 7 | II.3 | 13, M | Atopic dermatitis, food allergy, allergic fungal otomastoiditis | Recurrent | HSV-1 (mouth) | Yes | No | Yes | No | No | ​ | 33 | Yes | Alive | | 8 | III.1 | 11, F | Homozygous, c.982G>A, p.Ala328Thr | Atopic dermatitis, food allergy | Recurrent | No | No | No | Yes | No | No | ​ | 8 | No | Alive | | 9 | IV.1 | 6, M | Compound heterozygous, c.1592C>T, p.Ala531Val; c.620C>G, p.Ser207Ter [rowspan=2] | Atopic dermatitis, food allergy | No | Molluscum contagiosum | No | End-plate irregularity | No | No | No | ​ | 12 | No | Alive | | 10 | IV.2 | 8, F | Atopic dermatitis, food allergy | Recurrent | Molluscum contagiosum | No | End-plate irregularity | Yes | No | No | ​ | 16 | Yes | Alive | M, male; F, female; c/b, complicated by; MPGN, membranoproliferative glomerulonephritis; DLBCL, diffuse large B cell lymphoma; SCC, squamous cell carcinoma; HIES, hyper-IgE syndrome"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 108 |
| Resolved | 103 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 101 |
| Terms named correctly | 92 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 9 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001875` (2 mentions) - the report calls it "Neutropenia", "Decreased total neutrophil count"; HP calls it **Decreased total neutrophil count**, and lists "Neutropenia" among its other names
- `HP:0001888` (2 mentions) - the report calls it "Lymphopenia", "Decreased total lymphocyte count"; HP calls it **Decreased total lymphocyte count**, and lists "Lymphopenia" among its other names
- `HP:0001880` (2 mentions) - the report calls it "Eosinophilia", "Increased total eosinophil count"; HP calls it **Increased total eosinophil count**, and lists "Eosinophilia" among its other names
- `HP:0003429` (3 mentions) - the report calls it "Hypomyelination", "CNS hypomyelination"; HP calls it **CNS hypomyelination**
- `HP:0032218` (1 mention) - the report calls it "Decreased proportion of CD4-positive T cells"; HP calls it **Decreased total CD4+ T cell proportion**, and lists "Decreased proportion of CD4-positive T cells" among its other names
- `HP:5210418` (3 mentions) - the report calls it "CD4+ T-cell lymphopenia", "Decreased total CD4+ T cell count"; HP calls it **Decreased total CD4+ T cell count**, and lists "CD4+ T cell lymphopenia" among its other names
- `HP:0010976` (2 mentions) - the report calls it "B lymphocytopenia", "Decreased total B cell count"; HP calls it **Decreased total B cell count**, and lists "B lymphocytopenia" among its other names
- `HP:0004313` (1 mention) - the report calls it "Hypogammaglobulinemia"; HP calls it **Decreased circulating immunoglobulin concentration**, and lists "Hypogammaglobulinemia" among its other names
- `HP:0002850` (3 mentions) - the report calls it "Decreased circulating IgM concentration", "Decreased circulating IgM level"; HP calls it **Decreased circulating IgM concentration**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000964` - called "Eczema", "Eczematoid dermatitis"
- `HP:0001875` - called "Neutropenia", "Decreased total neutrophil count"
- `HP:0001888` - called "Lymphopenia", "Decreased total lymphocyte count"
- `HP:0001880` - called "Eosinophilia", "Increased total eosinophil count"
- `HP:0005528` - called "Bone marrow failure", "Bone marrow hypocellularity"
- `HP:0003429` - called "Hypomyelination", "CNS hypomyelination"
- `HP:5210418` - called "CD4+ T-cell lymphopenia", "Decreased total CD4+ T cell count"
- `HP:0010976` - called "B lymphocytopenia", "Decreased total B cell count"
- `HP:0002850` - called "Decreased circulating IgM concentration", "Decreased circulating IgM level"
- `NCIT:C15431` - called "Hematopoietic Stem Cell Transplantation", "Hematopoietic Cell Transplantation"
- `NCIT:C121331` - called "Intravenous Immunoglobulin", "Intravenous Immunoglobulin Therapy"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MPATH:201` (1 mention)
- `ORPHA:443811` (1 mention)
- `ORPHA:446811` (1 mention)
- `MGI:97566` (5 mentions)

103 of 108 terms resolved to a current term; the rest could not be looked up either way.