---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T22:02:49.602785'
end_time: '2026-12-28T22:09:30.833600'
duration_seconds: 401.23
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: P3H2-Related High Myopia
  mondo_id: MONDO:0013670
  category: Mendelian
  causal_genes: P3H2
  omim_id: OMIM:614292
  synonyms: MCVD; LEPREL1-related high myopia; P3H2-associated early-onset high myopia;
    high myopia with cataract and vitreoretinal degeneration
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
  web_search_requests: 18
  num_turns: 1
  total_cost_usd: 1.43133909
  session_id: 13f2be38-f8ac-4cc7-a8bd-e4ae5a95aa14
  stop_reason: end_turn
  tool_calls: 116
  retrieval_calls: 116
  assistant_text_blocks: 16
citation_count: 12
reference_validation:
  total_references: 22
  verified: 22
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 6
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:36729830
  relevance_assessed: 22
  on_topic: 15
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 83
  verified: 52
  not_found: 0
  obsolete: 0
  unverifiable: 23
  confabulation_rate: 0.0
  labels_checked: 46
  labels_matching: 42
  labels_variant: 4
  not_configured: 8
  not_configured_terms:
  - OMIM:614292
  - GARD:0018197
  - MEDGEN:481976
  - UMLS:C3280346
  - MIM:614292
  - ORPHA:98619
  - MGI:2146663
  - MGI:5792811
  service_unreachable: 22
  obsolescence_unchecked: 23
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** P3H2-Related High Myopia
- **MONDO ID:** MONDO:0013670 (if available)
- **Causal gene(s):** P3H2
- **OMIM:** OMIM:614292
- **Synonyms:** MCVD; LEPREL1-related high myopia; P3H2-associated early-onset high myopia; high myopia with cataract and vitreoretinal degeneration
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **P3H2-Related High Myopia** covering all of the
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

Searches are done. Next I'm pulling PubMed abstracts and the ontology and database IDs.

I'll run the OLS4 searches in batches, starting with the HP queries.

I've started two background lookups: one gets the clinical abstracts and the other gets ontology term IDs. While they run, I'm searching Orphanet, OMIM and ClinVar.

The HP batch is back. Two queries returned zero exact hits ("Subluxation of lens", "Myopic fundus"), so I'll run their fallbacks alongside the UBERON batch.

Both background lookups are still running. I'll wait for them before writing.

UBERON is done, with two labels that differ from the query (ciliary zonule and lens capsule resolve via synonyms). Next are the CL and GO queries.

**Source read:** https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=25469533,30608193,36729830,42924990,43229766,38789272,25525168,28442722,30245926,31560770,40725504,35499085,29491144,24368846,18487197,21757687,21885030&rettype=abstract&retmode=text (HTTP 200, full text, not truncated). Three records (30608193, 43229766, and the related 2026 items) returned no abstract text, so those entries are limited to citation data. Quotes are kept under 125 characters, and all other wording is paraphrased.

**Note on the 21885030 request:** the abstract gives no refraction range, no number of affected individuals, no RD frequency, no cataract frequency, and no LOD beyond the maximum. The only LOD reported is 11.5.

---

### 1. PMID 25469533
- **Citation:** Khan AO, Aldahmesh MA, Alsharif H, Alkuraya FS. 2015. *Ophthalmic Genet* 36(1):58-63. "Recessive mutations in LEPREL1 underlie a recognizable lens subluxation phenotype."
- **Cohort:** Four sisters from one consanguineous family. Affiliation is King Khaled Eye Specialist Hospital, Riyadh, Saudi Arabia. Ethnicity is not stated beyond that.
- **Variant:** Homozygous c.292delC; p.Gly100Alafs*104, described as novel.
- **Phenotype:** Proband (14 y) had long-standing poor vision, bilateral temporal lens subluxation, lens opacities and axial high myopia. Three sisters had bilateral juvenile lens surgery (two for juvenile cataract, one for subluxation). Both sisters who had cataract surgery developed bilateral postoperative RD. One had lens instability during surgery. Fibrillin-1 sequencing was normal. No refraction values were given.
- **Frequency and function:** None reported.
- **Quote:** "Genetic analysis revealed the phenotype to segregate with a novel homozygous recessive mutation in LEPREL1"

### 2. PMID 30608193
- **Citation:** Khan AO. 2019. *Ophthalmic Genet* 40(1):80-82. "Further phenotypic characterization of LEPREL1-related ectopia lentis."
- **Abstract:** None in the returned record, so no cohort, variant, or phenotype data can be reported.

### 3. PMID 36729830
- **Citation:** Magliyah MS, Almarek F, Nowilaty SR, Al-Abdi L, Alkuraya FS, Alowain M, Schatz P, Alfaadhel T, Khan AO, Alsulaiman SM. 2023. *Retina* 43(3):498-505. "LEPREL1-related giant retinal tear detachments mimic the phenotype of ocular Stickler syndrome."
- **Cohort:** Retrospective study of 10 patients (8 female) from three families. Saudi Arabian institutions. Ethnicity is not stated.
- **Variants:** Homozygous in two families, compound heterozygous in one. Nucleotide and protein nomenclature are not in the abstract.
- **Phenotype:**
  - Mean age at presentation 9.9 ± 2.6 y.
  - Mean axial length 28.9 ± 1.9 mm.
  - Mean refraction -13.9 ± 2.8 D.
  - Bilateral posterior subcapsular cataract in 8/10 (80%).
  - Lens subluxation in 5 eyes of 3 patients (30%).
  - RRD with giant retinal tear in 7 eyes of 5 patients (50%), at mean age 14.14 ± 5.9 y.
  - Six eyes reattached. BCVA improved from 20/120 to 20/60 on average.
- **Kidney:** Urinalysis in 9 patients showed microhematuria and/or mild proteinuria in 6 (67%). The authors call for further study of a renal association.
- **Function:** None reported.
- **Quote:** "LEPREL1-related high myopia confers a high risk of early-onset GRT-related RRD."

### 4. PMID 42924990
- **Citation:** Su X, Jiang Y, Zheng Y, Sun W, Li S, Xiao X, Zhang Q. 2026. *Invest Ophthalmol Vis Sci* 67(12):59. "Genetic and Clinical Characterization of Early-Onset High Myopia With or Without Cataract Due to Biallelic P3H2 Variants."
- **Cohort:** Zhongshan Ophthalmic Center, China. Exome sequencing of 17,045 unrelated probands with ocular conditions.
- **Variants:** 17 P/LP biallelic P3H2 variants, all novel, in 11 patients. Nomenclature is not in the abstract. Biallelic status is stated, but homozygous versus compound heterozygous is not.
- **Frequency:** 11 of 1,351 eoHM families (0.81%) versus none of 15,694 non-eoHM families (P = 7.5 × 10⁻¹³).
- **Phenotype:**
  - All 11 had eoHM. Mean spherical equivalent -12.29 ± 2.56 D.
  - Age at diagnosis 3.55 ± 1.64 y.
  - Cataract in 4/11 (36.4%), detected at age 4-16 y. These were superior/temporal peripheral opacities visible only after full mydriasis.
  - Cataract risk rose with age (P for trend < 0.001, pooled with published cases).
  - Paradoxical hyperopic shift despite continued axial elongation.
  - Tessellated fundus in 7/11. Diffuse choroidal atrophy in 4/11.
- **Function:** None reported.
- **Quote:** "Biallelic P3H2 variants represent relatively common causes of autosomal-recessive eoHM"

### 5. PMID 43229766
- **Citation:** Wang Y, Qin R, Hou A, Dai Z, Liu K, Xu Z, Li B, Ding X. 2026 (epub ahead of print 23 Dec). *Clin Exp Ophthalmol*, doi 10.1111/ceo.70227. "Novel Clinical Phenotypic and Genotypic Spectrum of Early-Onset High Myopia Caused by Biallelic LEPREL1 Mutations."
- **Abstract:** None in the returned record. The title indicates a biallelic LEPREL1 (P3H2) series from Sichuan, China, but no counts, variants, or phenotypes can be reported.

### 6. PMID 38789272
- **Citation:** Ye L, Guo YM, Cai YX, Wei J, Huang J, Bi J, Chen D, Li FF, Huang XF. 2024. *BMJ Open Ophthalmol* 9(1):e001720. "Trio-based whole-exome sequencing reveals mutations in early-onset high myopia."
- **Cohort:** 26 familial trios with eoHM, Shaanxi, China. Ethnicity is not stated.
- **Variants:** Two P3H2 variants: c.1865T>C, p.Phe622Ser and c.212T>C, p.Leu71Pro. Zygosity is not stated.
- **Frequency:** Variants found in 7 families. No per-gene count is given.
- **Phenotype and function:** None reported.
- **Quote:** "two mutations in the P3H2 gene (c.1865T>C, p.Phe622Ser and c.212T>C, p.Leu71Pro)"

### 7. PMID 25525168
- **Citation:** Jiang D, Li J, Xiao X, Li S, Jia X, Sun W, Guo X, Zhang Q. 2014 (epub 18 Dec). *Invest Ophthalmol Vis Sci* 56(1):339-45. "Detection of mutations in LRPAP1, CTSH, LEPREL1, ZNF644, SLC39A5, and SCO2 in 298 families with early-onset high myopia by exome sequencing."
- **Cohort:** 298 unrelated eoHM patients, China.
- **LEPREL1 result:** No homozygous or compound heterozygous LEPREL1 variants were found. No P3H2 variants were reported.
- **Phenotype and function:** None reported.
- **Quote:** "No homozygous or compound heterozygous variants were found in CTSH and LEPREL1."

### 8. PMID 28442722
- **Citation:** Feng CY, Huang XQ, Cheng XW, Wu RH, Lu F, Jin ZB. 2017. *Sci Rep* 7:1120. "Mutational screening of SLC39A5, LEPREL1 and LRPAP1 in a cohort of 187 high myopia patients."
- **Cohort:** 187 unrelated adult Chinese patients with high myopia. Sanger sequencing with control screening.
- **Variants:**
  - c.1982A>G, p.Lys661Arg (novel). Named as potentially causative.
  - c.1582G>A, p.Ala528Thr. Found in one patient together with c.1982A>G. The abstract calls both heterozygous.
- **Frequency:** Not given as a percentage. The abstract reports seven heterozygous mutations across the three genes.
- **Phenotype and function:** None reported beyond high myopia.
- **Quote:** "c.1982A > G, p.Lys661Arg in LEPREL1, were identified as potentially causative mutations"

### 9. PMID 30245926
- **Citation:** Wan L, Deng B, Wu Z, Chen X. 2018. *PeerJ* 6:e5552. "Exome sequencing study of 20 patients with high myopia."
- **Cohort:** 20 individuals with high myopia, Sichuan, China. Ethnicity is not stated.
- **Result:** Potential pathogenic variants in 16/20 patients. P3H2 was among five known myopia genes with novel variants (with ADAMTS18, CSMD1, RPGR and SLC39A5). The P3H2 nucleotide change, protein change and zygosity are not given.
- **Frequency and function:** None reported.
- **Quote:** "In addition to the novel mutations found in five known myopia genes (ADAMTS18, CSMD1, P3H2, RPGR, and SLC39A5)"

### 10. PMID 31560770
- **Citation:** Cai XB, Zheng YH, Chen DF, Zhou FY, Xia LQ, Wen XR, Yuan YM, Han F, Piao SY, Zhuang W, Lu F, Qu J, Yu AY, Jin ZB. 2019. *Invest Ophthalmol Vis Sci* 60(12):4052-4062. "Expanding the Phenotypic and Genotypic Landscape of Nonsyndromic High Myopia: A Cross-Sectional Study in 731 Chinese Patients."
- **Cohort:** 731 Chinese participants. Pathogenic mutations were found in 45 patients, including 20 novel.
- **LEPREL1:** Named as more relevant to refracting media than to eye elongation. No LEPREL1 counts, variants, or refraction values are given. P3H2 is not mentioned.
- **Quote:** "ZNF644, SCO2, and LEPREL1 appeared more relevant to refracting media."

### 11. PMID 40725504
- **Citation:** AlEissa MM, Alhawsawi AA, Milibari D, Schatz P, AlBalawi HB, Alali NM, Abu-Amero KK, Hameed S, Magliyah MS. 2025. *Genes (Basel)* 16(7):848. "Genetics and Clinical Findings Associated with Early-Onset Myopia and Retinal Detachment in Saudi Arabia."
- **Content:** Saudi Arabia-focused review-style abstract. It notes that recessive non-syndromic high myopia linked to LRPAP1 and LEPREL1 carries a high chance of retinal detachment. It recommends prophylactic laser or pars plana vitrectomy in such cases.
- **Data:** No patient numbers, variants, refraction values, or frequencies.
- **Quote:** "high chance of causing retinal detachment, like those linked to LRPAP1 and LEPREL1"

### 12. PMID 35499085
- **Citation:** Aypek H, Krisp C, Lu S, Liu S, Kylies D, Kretz O, Wu G, Moritz M, Amann K, Benz K, Tong P, Hu ZM, Alsulaiman SM, Khan AO, Grohmann M, Wagner T, Müller-Deile J, Schlüter H, Puelles VG, Bergmann C, Huber TB, Grahammer F. 2022. *J Clin Invest* 132(9):e147253. "Loss of the collagen IV modifier prolyl 3-hydroxylase 2 causes thin basement membrane nephropathy."
- **Human data:** P3H2 was identified as a GBM regulator in a cohort of patients with albuminuria. Variant details are not in the abstract.
- **Mouse data:** Podocyte-specific P3H2 loss (P3h2ΔPod) caused thin basement membrane nephropathy. The GBM was thinner than in wild-type mice, with microhematuria and microalbuminuria developing over time. GBM proteomics showed decreased collagen IV subchains and interaction partners.
- **Function:** P3H2 hydroxylates the 3' position of prolines in collagen IV subchains in the ER.
- **Quote:** "loss or mutation of P3H2 causes TBMN and focal segmental glomerulosclerosis in mice and humans."

### 13. PMID 29491144
- **Citation:** Montgomery NT, Zientek KD, Pokidysheva EN, Bächinger HP. 2018. *J Biol Chem* 293(16):5987-5999. "Post-translational modification of type IV collagen with 3-hydroxyproline affects its interactions with glycoprotein VI and nidogens 1 and 2."
- **Model:** PFHR-9 cells, wild-type versus P3H2 knockout.
- **Function:**
  - The putative GPVI-binding site is 3-Hyp-modified in wild-type but not in knockout cells (tandem MS).
  - 3-Hyp occupancy is altered at many other sites.
  - Nidogen binding is lost without 3-Hyp.
  - Amino acid analysis confirms P3H2 is the major, but not the only, type IV collagen 3-Hyp enzyme.
- **Quote:** "P3H2 is the major, but not the only 3-Hyp-modifying enzyme of type IV collagen."

### 14. PMID 24368846
- **Citation:** Pokidysheva E, Boudko S, Vranka J, Zientek K, Maddox K, Moser M, Fässler R, Ware J, Bächinger HP. 2014. *PNAS* 111(1):161-6. "Biological role of prolyl 3-hydroxylation in type IV collagen."
- **Mouse data:** P3H2-null mice die by embryonic day 8.5. Non-3-hydroxylated embryonic type IV collagen binds maternal platelet GPVI, causing platelet aggregation and maternal thrombosis. Double knockout with GPVI rescues the phenotype.
- **Human relevance:** The authors suggest a link to unexplained fetal losses and note P3H2 epigenetic silencing in breast cancer. These are not human genetic data.
- **Quote:** "P3H2-null mice are embryonic-lethal by embryonic day 8.5."

### 15. PMID 18487197
- **Citation:** Tiainen P, Pasanen A, Sormunen R, Myllyharju J. 2008. *J Biol Chem* 283(28):19432-9. "Characterization of recombinant human prolyl 3-hydroxylase isoenzyme 2, an enzyme modifying the basement membrane collagen IV."
- **Function:**
  - Recombinant human P3H2 expressed in insect cells was mostly insoluble.
  - CRTAP co-expression did not improve solubility or activity.
  - Assay used (Gly-Pro-4Hyp)5 as substrate.
  - 2-oxoglutarate Km and Ki resembled lysyl hydroxylases rather than collagen P4Hs.
  - P3H2 hydroxylated collagen IV-derived peptides more effectively than a collagen I peptide.
  - P3H2 is strongly expressed in kidney and other basement-membrane-rich tissues.
- **Quote:** "Unlike P3H1, P3H2 was strongly expressed in tissues rich in basement membranes, such as the kidney."

### 16. PMID 21757687
- **Citation:** Fernandes RJ, Farnand AW, Traeger GR, Weis MA, Eyre DR. 2011. *J Biol Chem* 286(35):30662-30669. "A role for prolyl 3-hydroxylase 2 in post-translational modification of fibril-forming collagens."
- **Function:**
  - In RCS-LTC cells, P3H2 knockdown reduced 3-Hyp at Pro-944, Pro-707 and the C-terminal GPP repeat of pNα1(II). Pro-986 stayed fully hydroxylated.
  - In SAOS-2 cells (low P3H2), 3-Hyp at Pro-944 of α2(V) was largely lost. Pro-707 of α2(V) and α2(I) was sharply reduced. Pro-986 of α1(I) was unaffected.
- **Quote:** "P3H2 has preferred substrate sequences among the classes of 3Hyp sites in clade A collagen chains."

### 17. PMID 21885030
- **Citation:** Mordechai S, Gradstein L, Pasanen A, Ofir R, El Amour K, Levy J, Belfair N, Lifshitz T, Joshua S, Narkis G, Elbedour K, Myllyharju J, Birk OS. 2011. *Am J Hum Genet* 89(3):438-45. "High myopia caused by a mutation in LEPREL1, encoding prolyl 3-hydroxylase 2."
- **Cohort:** Bedouin Israeli consanguineous kindred. Autosomal-recessive high-grade axial myopia.
- **Requested items:**
  - **Refraction range:** Not stated. Only "high-grade axial myopia" is given.
  - **Number affected:** Not stated.
  - **RD frequency:** Not quantified. "Severe retinal detachments" occurred in some affected individuals.
  - **Cataract:** "Variable expressivity of early-onset cataracts" in some affected individuals. No frequency given.
  - **Vitreoretinal:** "Peripheral vitreo-retinal degeneration" in some affected individuals.
  - **LOD:** Maximum LOD 11.5 at θ = 0 for marker D3S1314. Linkage to a ~1.7 Mb interval on 3q28.
- **Variant:** Single mutation c.1523G>T in exon 10 of LEPREL1, encoding p.Gly508Val. The glycine is conserved across P3H isozymes. Zygosity is not stated beyond the autosomal-recessive model.
- **Function:** Recombinant P3H2 (Gly508Val) expressed in insect cells was completely inactivated.
- **Quotes:** "the maximum LOD score was 11.5 at θ = 0 for marker D3S1314"; "the mutation led to complete inactivation of P3H2"

---

**Cross-cohort summary:**
- The only quantified P3H2 frequency is 11/1,351 eoHM families (0.81%) in PMID 42924990.
- The most complete LEPREL1 phenotype series is PMID 36729830 (n = 10). It reports mean refraction -13.9 D, cataract in 80%, and RRD in 50%.
- Kidney data come from PMID 35499085 (mouse and human albuminuria cohort) and from the renal findings in PMID 36729830.
- The enzyme and substrate data are in PMIDs 18487197, 21757687, 29491144 and 24368846.

Still waiting on the two background lookups (the clinical abstracts and the ontology IDs).

The clinical abstracts are in. I'm waiting for the ontology-ID lookup before writing the report.

CL and GO are back, with two zero-hit queries ("scleral fibroblast", "collagen-containing extracellular matrix") that need fallbacks. Next are the CHEBI and NCIT batches, plus the fallbacks and the MONDO term.

Still waiting on the ontology-ID lookup.

Waiting for the ontology lookup to finish before I write the report.

MONDO came back, and CHEBI and NCIT are mostly resolved. Remaining: NCIT fallbacks (Cataract Extraction, Intraocular Lens Implantation, Ophthalmologic Examination), the NCBITaxon queries, and one extra CHEBI check for trans-3-hydroxy-L-proline.

Only one call is still open: "Lens Implantation" timed out. That is retry-worthy, so I'll retry it once.

All queries were run against OLS4 (exact=true first, then the non-exact fallback where needed). Where the returned label differs from the query, I matched on an exact synonym or the closest term and say so in the Note column. Nothing below is from memory.

**HP**

| Query | CURIE | Exact label | Note |
|---|---|---|---|
| High myopia | HP:0011003 | High myopia | |
| Axial myopia | HP:0031730 | Axial myopia | |
| Cataract | HP:0000518 | Cataract | |
| Juvenile cataract | HP:0001118 | Juvenile cataract | |
| Retinal detachment | HP:0000541 | Retinal detachment | |
| Ectopia lentis | HP:0001083 | Ectopia lentis | |
| Subluxation of lens | none | none | No exact label. Non-exact search returned HP:0001132 "Lens subluxation" (closest), plus HP:0008494 "Inferior lens subluxation" and HP:0008019 "Superior lens subluxation". |
| Vitreoretinal degeneration | HP:0007773 | Vitreoretinopathy | Matched exact synonym "Vitreoretinal degeneration" |
| Lattice retinal degeneration | HP:0007992 | Lattice retinal degeneration | |
| Retinal tear | HP:0020364 | Retinal tear | Also HP:0011958 "Retinal break" returned |
| Myopia | HP:0000545 | Myopia | |
| Autosomal recessive inheritance | HP:0000007 | Autosomal recessive inheritance | |
| Nuclear cataract | HP:0100018 | Nuclear cataract | |
| Posterior subcapsular cataract | HP:0007787 | Posterior subcapsular cataract | |
| Increased axial length of the globe | HP:0007800 | Increased axial length of the globe | |
| Chorioretinal atrophy | HP:0000533 | Chorioretinal atrophy | |
| Myopic fundus | none | none | Zero results with and without exact=true |
| Tessellated fundus | HP:6001439 | Tigroid fundus | Matched exact synonym "Tessellated fundus" |
| Microspherophakia | HP:0030961 | Microspherophakia | |
| Glaucoma | HP:0000501 | Glaucoma | |
| Strabismus | HP:0000486 | Strabismus | |
| Nystagmus | HP:0000639 | Nystagmus | |
| Amblyopia | HP:0000646 | Amblyopia | |
| Visual impairment | HP:0000505 | Visual impairment | |
| Hematuria | HP:0000790 | Hematuria | |
| Abnormal vitreous humor morphology | HP:0004327 | Abnormal vitreous humor morphology | |

**UBERON**

| Query | CURIE | Exact label | Note |
|---|---|---|---|
| sclera | UBERON:0001773 | sclera | |
| lens of camera-type eye | UBERON:0000965 | lens of camera-type eye | |
| lens capsule | UBERON:0001804 | capsule of lens | Matched exact synonym "lens capsule" |
| retina | UBERON:0000966 | retina | |
| vitreous humor | UBERON:0001797 | vitreous humor | |
| cornea | UBERON:0000964 | cornea | |
| eyeball of camera-type eye | UBERON:0010230 | eyeball of camera-type eye | |
| ciliary zonule | UBERON:0006762 | suspensory ligament of lens | Matched exact synonym "ciliary zonule" |
| kidney | UBERON:0002113 | kidney | |
| glomerular basement membrane | UBERON:0005777 | glomerular basement membrane | |
| Bruch's membrane | UBERON:0003957 | Bruch's membrane | |

**CL**

| Query | CURIE | Exact label | Note |
|---|---|---|---|
| fibroblast | CL:0000057 | fibroblast | |
| lens epithelial cell | CL:0002224 | lens epithelial cell | |
| retinal pigment epithelial cell | CL:0002586 | retinal pigment epithelial cell | Exact synonym "RPE" |
| podocyte | CL:0000653 | podocyte | |
| scleral fibroblast | none | none | Zero results with and without exact=true; no such CL term returned |

**GO**

| Query | CURIE | Exact label | Note |
|---|---|---|---|
| procollagen-proline 3-dioxygenase activity | GO:0019797 | procollagen-proline 3-dioxygenase activity | |
| peptidyl-proline hydroxylation | GO:0019511 | peptidyl-proline hydroxylation | |
| collagen fibril organization | GO:0030199 | collagen fibril organization | |
| endoplasmic reticulum lumen | GO:0005788 | endoplasmic reticulum lumen | |
| basement membrane | GO:0005604 | basement membrane | |
| collagen metabolic process | GO:0032963 | collagen metabolic process | |
| extracellular matrix organization | GO:0030198 | extracellular matrix organization | |
| negative regulation of platelet aggregation | GO:0090331 | negative regulation of platelet aggregation | Checked; exists |
| collagen-containing extracellular matrix | none | none | No exact label. Non-exact search returned only unrelated or non-matching terms (e.g. GO:0005604 "basement membrane", GO:0051216 "cartilage development"). |

**CHEBI**

| Query | CURIE | Exact label | Note |
|---|---|---|---|
| 2-oxoglutarate | CHEBI:16810 | 2-oxoglutarate(2-) | Matched exact synonym "2-oxoglutarate"; no term labelled exactly "2-oxoglutarate" |
| ascorbic acid | CHEBI:22652 | ascorbic acid | Also CHEBI:29073 "L-ascorbic acid" |
| iron(2+) | CHEBI:29033 | iron(2+) | |
| 3-hydroxyproline | CHEBI:64368 | 3-hydroxyproline | Also CHEBI:20056 "3-hydroxy-L-proline" |
| trans-3-hydroxy-L-proline | CHEBI:16889 | trans-3-hydroxy-L-proline | |
| atropine | CHEBI:16684 | atropine | |

**NCIT**

| Query | CURIE | Exact label | Note |
|---|---|---|---|
| Cataract Extraction | none | none | Zero results with and without exact=true |
| Vitrectomy | NCIT:C50837 | Vitrectomy | |
| Scleral Buckling | NCIT:C220139 | Scleral Buckling | |
| Eyeglasses | NCIT:C87148 | Glasses | Matched exact synonym "Eyeglasses" |
| Contact Lens | NCIT:C50031 | Contact Lens | |
| Genetic Counseling | NCIT:C15240 | Genetic Counseling | |
| Atropine | NCIT:C28840 | Atropine | |
| Laser Photocoagulation | NCIT:C217424 | Laser Photocoagulation | |
| Whole Exome Sequencing | NCIT:C101295 | Whole Exome Sequencing | |
| Intraocular Lens Implantation | none | none | No exact label. Non-exact search returned NCIT:C49999 "Intraocular Lens Implant Device" (closest, not a procedure). |
| Lens Implantation (fallback) | none | none | Zero results with exact=true (retried once after a timeout) |
| Ophthalmologic Examination | NCIT:C38060 | Eye Examination | Matched exact synonym "Ophthalmic Examination" (non-exact search) |

**NCBITaxon**

| Query | CURIE | Exact label | Note |
|---|---|---|---|
| Homo sapiens | NCBITaxon:9606 | Homo sapiens | |
| Mus musculus | NCBITaxon:10090 | Mus musculus | |
| Danio rerio | NCBITaxon:7955 | Danio rerio | |

**MONDO:0013670** (from /ols4/api/ontologies/mondo/terms?obo_id=MONDO:0013670)
- Label: myopia, high, with cataract and vitreoretinal degeneration
- Exact synonym: "myopia, high, with cataract and vitreoretinal degeneration" (OMIM:614292 xref on the synonym)
- Related synonym: "MCVD" (abbreviation)
- database_cross_reference: GARD:0018197, MEDGEN:481976, OMIM:614292, UMLS:C3280346
- No Orphanet cross-reference is present in the record.

Final URLs read: the ols4/api/search URLs for each query above (all on www.ebi.ac.uk/ols4), plus https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0013670. No local file paths were involved.

# P3H2-Related High Myopia (MCVD; MONDO:0013670): research report

**Scope:** This report covers the disease defined by MONDO:0013670 and OMIM:614292. Its causal gene is **P3H2**, formerly called LEPREL1 (HGNC:19317; NCBI Gene 55214; OMIM gene 610341; chromosome 3q28; source: HGNC REST record). P3H2 encodes prolyl 3-hydroxylase 2, which modifies collagen. Do not confuse it with **P3H1**, formerly LEPRE1, which causes recessive osteogenesis imperfecta.

**Methods:**
- PubMed was searched through E-utilities. The query "LEPREL1 OR P3H2" returned 75 records.
- Abstracts were retrieved for the key papers.
- Ontology identifiers were checked live against EBI OLS4.
- Some details come only from secondary summaries (the Arizona Hereditary Ocular Diseases database, GeneBe, ClinVar Miner). These are labelled where used.
- Quotes from abstracts are short excerpts, because the retrieval tool limited quote length.

---

## 1. Disease information

**Overview.** MCVD is an autosomal recessive, non-syndromic disorder. It causes early-onset, severe, axial high myopia, often with:
- juvenile or early-onset cataract,
- lens subluxation (ectopia lentis),
- peripheral vitreoretinal degeneration,
- a high risk of rhegmatogenous retinal detachment, often from giant retinal tears.

The first description was in a consanguineous Bedouin Israeli family (Mordechai et al. 2011, *Am J Hum Genet* 89:438–445, **PMID 21885030**). Microhematuria and/or mild proteinuria have since been reported in some patients (PMID 36729830). A thin basement membrane nephropathy appears in P3h2-deficient mice (PMID 35499085).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0013670 (myopia, high, with cataract and vitreoretinal degeneration) | OLS4 |
| OMIM | 614292 | MONDO xref; [Pharos](https://pharos.nih.gov/idg/diseases/MIM:614292) |
| UMLS / MedGen | C3280346 / MedGen 481976 | MONDO xref; [GTR](https://ncbi.nlm.nih.gov/gtr/conditions/C3280346) |
| GARD | 0018197 | MONDO xref |
| LOVD | Disease #03595 | [LOVD](https://databases.lovd.nl/shared/diseases/03595) |
| Orphanet | No dedicated entry found. The closest is ORPHA:98619 (rare isolated myopia), described as non-syndromic severe myopia that may come with cataract and vitreoretinal degeneration. That entity is broader. | [MedGen](https://https.ncbi.nlm.nih.gov/medgen/371537) |
| ICD-10/ICD-11, MeSH | No disease-specific code found. The general high-myopia codes would apply. | not retrieved |

**Synonyms:**
- MCVD
- Myopia, high, with cataract and vitreoretinal degeneration
- LEPREL1-related high myopia
- LEPREL1-related ectopia lentis (PMID 30608193)
- P3H2-related early-onset high myopia (PMID 42924990)

**Evidence base.** All evidence is at the level of individual patients and families: case series, family linkage, and exome cohorts. No registry or EHR-level data exist.

---

## 2. Etiology

**Causal factor.** Biallelic loss-of-function variants in P3H2.
- Mordechai et al. 2011: linkage gave a "maximum LOD score was 11.5 at θ = 0 for marker D3S1314" at 3q28. The single candidate variant, c.1523G>T (p.Gly508Val), "led to complete inactivation of P3H2" in a recombinant enzyme assay (PMID 21885030).
- Guo et al. 2014 (*Clin Genet* 86:575–579, **PMID 24172257**): "identified a homozygous non-sense mutation in the LEPREL1 gene", c.13C>T (p.Gln5*), in a family with high myopia, early-onset cataract and retinal degeneration. The authors concluded that "homozygous loss-of-function mutation of this gene can cause severely high myopia and early-onset cataract".

**Genetic risk factors:**
- Biallelic P3H2 variants, either homozygous (common in consanguineous families) or compound heterozygous (PMID 36729830).
- In a cohort of 17,045 Chinese probands, biallelic P3H2 variants were found in 11 of 1,351 families with early-onset high myopia (eoHM), or 0.81%. None were found in 15,694 families without eoHM (P = 7.5×10⁻¹³). The authors concluded: "Biallelic P3H2 variants represent relatively common causes of autosomal-recessive eoHM" (Su et al. 2026, PMID 42924990).
- Heterozygous P3H2 variants have been reported in high-myopia cohorts: p.Lys661Arg and p.Ala528Thr (PMID 28442722); p.Phe622Ser and p.Leu71Pro (PMID 38789272); an unnamed P3H2 variant (PMID 30245926). Biallelic status was not established in these reports. Single heterozygous variants should not be treated as causal.
- No modifier genes or protective variants have been reported.

**Environmental, protective and gene–environment factors.** None specific to MCVD have been reported. General myopia risk factors such as near work and little time outdoors have not been studied in P3H2 patients.

**Family history and consanguinity.** Consanguinity is a major contributor. Families were Bedouin and Saudi consanguineous kindreds (PMIDs 21885030, 25469533, 36729830).

---

## 3. Phenotypes

| Phenotype | HPO | Frequency / characteristics | Source |
|---|---|---|---|
| High myopia | HP:0011003 (High myopia) | ~100%. Onset in early childhood: mean age at diagnosis 3.55 ± 1.64 y; mean spherical equivalent −12.29 ± 2.56 D (n=11). Mean refraction −13.9 ± 2.8 D at mean age 9.9 y (n=10). A range of about −5 to −18 D in the Bedouin family comes from a secondary summary. | PMID 42924990; PMID 36729830; [Arizona HOD](https://disorders.eyes.arizona.edu/print/1894) |
| Axial myopia / long globe | HP:0031730 (Axial myopia); HP:0007800 (Increased axial length of the globe) | Mean axial length 28.9 ± 1.9 mm. Axial elongation continues over time. | PMID 36729830; PMID 42924990 |
| Cataract (juvenile, posterior subcapsular, peripheral) | HP:0000518 (Cataract); HP:0001118 (Juvenile cataract); HP:0007787 (Posterior subcapsular cataract) | Bilateral posterior subcapsular cataract in 8/10 (80%) in the Saudi series. Cataract in 4/11 (36.4%), detected at ages 4–16 y, in the Chinese series. The Chinese opacities were superior/temporal peripheral and visible only after full mydriasis. Prevalence rises with age (P-trend < 0.001). | PMID 36729830; PMID 42924990 |
| Lens subluxation / ectopia lentis | HP:0001083 (Ectopia lentis); HP:0001132 (Lens subluxation) | Lens subluxation in 30% of patients (5 eyes of 3 patients). In the Khan 2015 family the subluxation was bilateral and temporal. Lens instability during surgery has been reported. | PMID 36729830; PMID 25469533 |
| Peripheral vitreoretinal degeneration | HP:0007773 (Vitreoretinopathy); HP:0007992 (Lattice retinal degeneration) is a possible finer term | "Peripheral vitreo-retinal degeneration" was present in some affected members of the Bedouin family. A secondary summary reports 9/13. | PMID 21885030; Arizona HOD |
| Retinal detachment / giant retinal tear | HP:0000541 (Retinal detachment); HP:0020364 (Retinal tear) | Rhegmatogenous retinal detachment (RRD) from a giant retinal tear in 50% of patients (7 eyes of 5), at a mean age of 14.1 ± 5.9 y. Detachment after lens surgery was seen in both sisters who had cataract surgery. | PMID 36729830; PMID 25469533 |
| Tessellated fundus | HP:6001439 (Tigroid fundus) | 7/11 | PMID 42924990 |
| Diffuse choroidal / chorioretinal atrophy | HP:0000533 (Chorioretinal atrophy) | 4/11 | PMID 42924990 |
| Visual impairment / blindness | HP:0000505 (Visual impairment) | A secondary summary reports blindness in at least one eye in 23%. Best-corrected visual acuity averaged 20/120 before retinal repair and 20/60 after. | Arizona HOD; PMID 36729830 |
| Microhematuria / mild proteinuria | HP:0000790 (Hematuria) | 6/9 who had urinalysis (67%) | PMID 36729830 |

**Other features.** Su et al. describe a "paradoxical hyperopic shift" in refraction despite continued axial elongation, which they attribute to changes in the lens (PMID 42924990). Cai et al. noted that LEPREL1 "appeared more relevant to refracting media" than to eye elongation (PMID 31560770).

**Quality of life.** No formal measures (EQ-5D, NEI-VFQ) exist for this disease. Childhood high myopia, cataract and retinal detachment carry well-known risks of amblyopia and lasting visual disability, but none of the retrieved sources quantify this.

---

## 4. Genetic and molecular information

**Gene:** P3H2, HGNC:19317. Previous symbol LEPREL1 ("leprecan-like 1"). Location 3q28. NCBI Gene 55214; OMIM 610341. It belongs to the leprecan family (PMID 15063763).

**Reported pathogenic variants associated with disease:**

| Variant (LEPREL1/P3H2) | Type | Zygosity | Population | Evidence | PMID |
|---|---|---|---|---|---|
| c.1523G>T, p.Gly508Val (exon 10) | Missense; the glycine is conserved across P3H isozymes | Homozygous | Bedouin Israeli | Linkage (LOD 11.5); enzyme completely inactive | 21885030 |
| c.13C>T, p.Gln5* | Nonsense | Homozygous | Chinese family (inferred from author affiliations, not confirmed in the abstract) | Exome sequencing; co-segregation | 24172257 |
| c.292delC, p.Gly100Alafs*104 | Frameshift | Homozygous | Saudi consanguineous family | Segregation | 25469533 |
| Variants from three Saudi families | Not given in the abstract | 2 homozygous, 1 compound heterozygous | Saudi | Case series | 36729830 |
| 17 novel P/LP variants in 11 patients | Not given in the abstract | Biallelic | Chinese | Cohort enrichment | 42924990 |
| Further biallelic LEPREL1 variants | Not given; no abstract retrieved | Biallelic | Chinese (Sichuan) | Case series | 43229766 |

**ClinVar classification.** Per [ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-condition/Myopia/significance/any), myopia-related P3H2 submissions include 4 pathogenic, 2 likely pathogenic, 2 VUS and 6 benign. These are submission counts, not distinct variants.

**Population frequency and constraint.** Per [GeneBe](https://genebe.net/gene/hg38/P3H2), gnomAD has a loss-of-function observed/expected ratio of 0.87 and no pLI value. GeneBe reports about 142 heterozygous loss-of-function carriers and no homozygous loss-of-function individuals. This fits a recessive disorder, with heterozygous loss-of-function tolerated. Allele frequencies for individual pathogenic variants were not retrieved.

**Other variant properties:**
- **Origin:** germline only.
- **Functional consequence:** loss of function (enzyme inactivation, PMID 21885030; premature stop at codon 5, PMID 24172257).
- **Somatic changes:** epigenetic silencing of P3H2 has been reported in breast cancer and lymphoma (PMIDs 19436308, 22955849). These are unrelated to MCVD.

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported for MCVD.

---

## 5. Environmental information

No environmental, lifestyle or infectious causes are known. The disease is monogenic. Whether near work or time outdoors changes how fast myopia progresses in P3H2 patients has not been studied.

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. Biallelic P3H2 loss-of-function variants (missense such as p.Gly508Val, nonsense, frameshift) **lead to** an absent or catalytically inactive P3H2 enzyme. This is shown in vitro for p.Gly508Val (PMID 21885030) and inferred for truncating alleles (PMID 24172257).
2. Loss of P3H2 activity in the endoplasmic reticulum lumen **results in** under-3-hydroxylation of proline residues in collagen chains.
   - P3H2 is a 2-oxoglutarate-dependent dioxygenase that prefers type IV collagen sequences. "Unlike P3H1, P3H2 was strongly expressed in tissues rich in basement membranes, such as the kidney" (PMID 18487197).
   - It also modifies fibril-forming collagens I, II and V at sites such as Pro-707 and Pro-944 (PMID 21757687).
   - "P3H2 is the major, but not the only 3-Hyp-modifying enzyme of type IV collagen" (PMID 29491144).
3. In the eye, this **results in** under-hydroxylated type I collagen in the sclera and cornea and type IV collagen in the lens capsule. This is demonstrated in mice: "Almost every known site of prolyl 3-hydroxylation in types I and IV collagen from P3h2(n/n) mouse eye tissues was significantly under-hydroxylated" (Hudson et al. 2015, PMID 25645914).
4. Abnormal post-translational modification **is hypothesized to lead to** altered supramolecular assembly and interactions of collagen. Absence of 3-Hyp changes type IV collagen binding to nidogens and to glycoprotein VI (GPVI) (PMID 29491144), and disrupts the collagen IV α3/α4/α5 network in the glomerular basement membrane (PMID 35499085). The mechanical consequences in the eye are **inferred**.
5. The pathway then branches:
   - **5a. Sclera.** A biomechanically weakened scleral collagen matrix **is hypothesized to lead to** excessive axial elongation and progressive high myopia. Hudson et al. wrote: "altered collagen prolyl 3-hydroxylation is caused by loss of P3H2", and they hypothesized that this "leads to structural abnormalities in multiple eye tissues, but particularly sclera, causing progressive myopia". This step is inferred, not directly measured in humans.
   - **5b. Lens capsule and zonules.** A defective type IV collagen lens capsule **is inferred to lead to** juvenile cataract (posterior subcapsular or peripheral), lens instability and ectopia lentis (PMIDs 25469533, 36729830, 42924990). Changes in the lens may explain the paradoxical hyperopic shift (PMID 42924990).
   - **5c. Vitreous and peripheral retina.** Abnormal vitreous collagen and the long globe **are inferred to lead to** peripheral vitreoretinal degeneration and giant retinal tears, and then to rhegmatogenous retinal detachment and blindness. The phenotype resembles ocular Stickler syndrome (PMID 36729830).
   - **5d. Kidney.** Loss of P3H2 in podocytes leads to reduced 3-Hyp in the glomerular basement membrane, a disrupted collagen IV network and thin basement membrane nephropathy, with microhematuria and later albuminuria and focal segmental glomerulosclerosis. This is demonstrated in mice. In humans the evidence is microhematuria and proteinuria in 67% of tested patients. The authors state: "loss or mutation of P3H2 causes TBMN and focal segmental glomerulosclerosis in mice and humans" (PMIDs 35499085, 36729830).
   - **5e. Development (mouse only).** Non-3-hydroxylated embryonic collagen IV activates maternal platelet GPVI, which leads to thrombosis and embryonic death in the exon-2-null mouse (PMID 24368846). This has no known human counterpart.

**Pathway categories:**
- **Molecular pathway:** post-translational modification of collagen in the ER. No signalling cascade is implicated.
- **Biochemistry:** a 2-oxoglutarate-, Fe²⁺- and ascorbate-dependent dioxygenase reaction. The 2-oxoglutarate Km resembled lysyl hydroxylases rather than collagen prolyl 4-hydroxylases (PMID 18487197). Relevant chemicals are listed below.
- **Immune involvement:** none, apart from the maternal platelet mechanism in mice.
- **Omics, single-cell, screens:** none retrieved for MCVD.
- **Expression:** the Human Protein Atlas reports low tissue specificity. It notes, based on similarity to other species, that P3H2 "contributes to proline 3-hydroxylation of collagen COL4A1 and COL1A1 in tendons, the eye sclera and in the eye lens capsule" ([HPA](https://www.proteinatlas.org/ENSG00000090530-P3H2/summary/gene)).

**Relevant chemicals:**
- CHEBI:16810 (2-oxoglutarate(2-)), co-substrate
- CHEBI:29033 (iron(2+)), cofactor
- CHEBI:29073 (L-ascorbic acid), cofactor
- CHEBI:64368 (3-hydroxyproline), product
- CHEBI:16889 (trans-3-hydroxy-L-proline), product

**Suggested GO terms:**
- GO:0019797 (procollagen-proline 3-dioxygenase activity)
- GO:0019511 (peptidyl-proline hydroxylation)
- GO:0032963 (collagen metabolic process)
- GO:0030199 (collagen fibril organization)
- GO:0030198 (extracellular matrix organization)
- GO:0090331 (negative regulation of platelet aggregation), mouse data
- GO:0005788 (endoplasmic reticulum lumen)
- GO:0005604 (basement membrane)

**Suggested CL terms:**
- CL:0000057 (fibroblast), for scleral and corneal fibroblasts; no CL term for scleral fibroblast exists
- CL:0002224 (lens epithelial cell), which produces the lens capsule
- CL:0000653 (podocyte)

---

## 7. Anatomical structures affected

**Primary site: the eye.** UBERON:0010230 (eyeball of camera-type eye). Structures involved:
- UBERON:0001773 (sclera)
- UBERON:0000965 (lens of camera-type eye)
- UBERON:0001804 (capsule of lens)
- UBERON:0006762 (suspensory ligament of lens)
- UBERON:0001797 (vitreous humor)
- UBERON:0000966 (retina)
- UBERON:0000964 (cornea), where collagen changes were shown in mice

**Secondary site:** UBERON:0002113 (kidney) and UBERON:0005777 (glomerular basement membrane). This is shown in mice and suggested in humans.

**Tissue level:** connective tissue extracellular matrix and basement membranes.

**Subcellular level:** GO:0005788 (endoplasmic reticulum lumen), where the enzyme acts, and GO:0005604 (basement membrane), where the affected product sits.

**Lateralization:** bilateral. High myopia and posterior subcapsular cataract are reported as bilateral (PMIDs 25469533, 36729830). Retinal detachment may be unilateral or asymmetric: 7 eyes in 5 patients (PMID 36729830).

---

## 8. Temporal development

**Onset:** congenital or early childhood myopia, with a mean age at diagnosis of 3.55 y (PMID 42924990). Cataract follows the onset of myopia, detected at ages 4–16 y. Giant-retinal-tear detachments occur in the teens, at a mean age of 14 y (PMIDs 42924990, 36729830).

**Progression:**
- Chronic and lifelong.
- Axial elongation is progressive.
- Lens and retinal complications accumulate with age (cataract P-trend < 0.001; PMID 42924990).
- Remission does not occur.

**Critical window:** childhood and adolescence. This is the period for amblyopia management and for watching for retinal breaks before and after lens surgery (PMIDs 25469533, 40725504).

No formal staging system exists.

---

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance) (PMIDs 21885030, 24172257).
- **Prevalence:** unknown. The disease is ultra-rare, with fewer than about 40 published patients across the retrieved series. P3H2 accounts for 0.81% of Chinese eoHM families (PMID 42924990). No biallelic variants were found among 298 Chinese eoHM families in an earlier study (PMID 25525168).
- **Penetrance:** apparently complete for myopia. Expressivity of cataract, vitreoretinal degeneration and retinal detachment is variable: "variable expressivity of early-onset cataracts" (PMID 21885030).
- **Anticipation and germline mosaicism:** none reported.
- **Founder effect:** p.Gly508Val in one Bedouin kindred. Formal founder analysis has not been done.
- **Populations:** Bedouin Israeli, Saudi Arabian and Chinese.
- **Sex ratio:** 8 of 10 Saudi patients were female (PMID 36729830). This is likely chance; autosomal inheritance predicts equal sex distribution.
- **Carrier frequency:** not established (see the gnomAD notes in Section 4).

---

## 10. Diagnostics

**Clinical examination:**
- Cycloplegic refraction.
- Axial length biometry (ultrasound or optical).
- Dilated slit-lamp examination. Peripheral cataract may be seen only after full mydriasis (PMID 42924990).
- Assessment of lens position.
- Wide-field fundus examination for lattice degeneration and tears, with OCT.
- Urinalysis for microhematuria and proteinuria. The Saudi series recommends further study of this (PMID 36729830).
- NCIT term: NCIT:C38060 (Eye Examination).

**Genetic testing:**
- Exome sequencing (NCIT:C101295 (Whole Exome Sequencing)) or an eoHM/inherited-eye-disease panel that includes P3H2.
- Biallelic variants confirm the diagnosis.
- Segregation testing in parents is advised.
- Genome sequencing, chromosomal microarray, karyotype, FISH, mitochondrial DNA testing and repeat-expansion testing have no specific role.
- No biochemical biomarker is in clinical use. Collagen 3-Hyp mass spectrometry is a research tool only.

**Differential diagnosis:**

| Condition | Distinguishing features |
|---|---|
| Ocular Stickler syndrome (COL2A1) | Phenotype closely mimicked: "may be confused with ocular Stickler syndrome if genetic testing is not performed" (PMID 36729830) |
| Marfan syndrome (FBN1) / ADAMTSL4 ectopia lentis | FBN1 sequencing was normal in the LEPREL1 family (PMID 25469533) |
| Knobloch syndrome, Donnai–Barrow (LRP2) | Not retrieved in this session |
| Other recessive eoHM genes: LRPAP1, CTSH, ZNF644, SLC39A5, SCO2 | PMIDs 25525168, 40725504 |

Knobloch and Donnai–Barrow are listed on general knowledge and were not verified in this session.

**Screening:** no population screening. Cascade testing of siblings is appropriate in consanguineous families.

---

## 11. Outcome and prognosis

- **Mortality:** not affected. No data suggest reduced life expectancy.
- **Morbidity:** severe visual morbidity.
  - Rhegmatogenous retinal detachment from giant retinal tears in 50% (PMID 36729830).
  - Blindness in at least one eye in about 23% in the Bedouin family (secondary summary, [Arizona HOD](https://disorders.eyes.arizona.edu/print/1892)).
  - Detachment after cataract or lens surgery (PMID 25469533).
- **Recovery:** after surgical repair, 6 of 7 eyes reattached, and mean best-corrected visual acuity improved from 20/120 to 20/60 (PMID 36729830).
- **Renal outcome:** long-term kidney outcome in humans is unknown. Mice develop progressive albuminuria and focal segmental glomerulosclerosis (PMID 35499085).
- **Prognostic factors:** age (cumulative risk of cataract and retinal detachment) and intraocular surgery, which is a risk factor for detachment. No validated biomarkers exist.

---

## 12. Treatment

There is no disease-modifying therapy. Management is supportive and surgical.

| Intervention | NCIT | Notes / evidence |
|---|---|---|
| Optical correction | NCIT:C87148 (Glasses); NCIT:C50031 (Contact Lens) | Standard care for high myopia; amblyopia therapy as needed |
| Atropine (myopia control) | NCIT:C28840 (Atropine); CHEBI:16684 (atropine) | No P3H2-specific data; extrapolated from general myopia care |
| Cataract / lens surgery with intraocular lens | NCIT:C49999 (Intraocular Lens Implant Device) is the closest term; no NCIT procedure term was found | Lens instability during surgery and postoperative retinal detachment have been reported (PMID 25469533) |
| Prophylactic laser retinopexy | NCIT:C217424 (Laser Photocoagulation) | Recommended for high-risk recessive eoHM genes, including LEPREL1: "high chance of causing retinal detachment, like those linked to LRPAP1 and LEPREL1" (PMID 40725504). This is expert opinion, not a trial. |
| Retinal detachment repair: pars plana vitrectomy, scleral buckle | NCIT:C50837 (Vitrectomy); NCIT:C220139 (Scleral Buckling) | 6/7 eyes reattached (PMID 36729830) |
| Genetic counselling | NCIT:C15240 (Genetic Counseling) | Recurrence risk is 25% for siblings |

- **Gene, cell, RNA, targeted and immune therapies:** none.
- **Clinical trials:** none registered specifically for P3H2 or LEPREL1 were found.
- **Pharmacogenomics:** not applicable.
- **Formal treatment algorithms:** none. Proposed practice is close retinal surveillance, a low threshold for prophylactic retinopexy, and cautious lens surgery (PMIDs 36729830, 40725504).

---

## 13. Prevention

- **Primary prevention:**
  - Carrier testing and genetic counselling in consanguineous families.
  - Prenatal or preimplantation testing is possible once the familial variants are known.
  - No vaccine or public-health measures apply.
- **Secondary prevention:**
  - Early genetic diagnosis in children with eoHM, which separates this disease from Stickler syndrome (PMID 36729830).
  - Urinalysis.
- **Tertiary prevention:**
  - Regular dilated peripheral retinal examinations.
  - Consideration of prophylactic laser or vitrectomy (PMID 40725504).
  - Surgical planning that accounts for lens instability (PMID 25469533).
  - Renal monitoring is reasonable but not evidence-based.

---

## 14. Other species and natural disease

- No naturally occurring P3H2-related disease in animals was found.
- One OMIA/veterinary-adjacent hit (PMID 27485430, Lundehund syndrome in dogs) appeared in the "LEPREL1 OR P3H2" search because the gene was among the candidates screened. No causal role for P3H2 was established from the retrieved summary.
- The mouse orthologue is P3h2 (MGI:2146663) in NCBITaxon:10090 (Mus musculus).
- Conservation: the mutated glycine (p.Gly508) is conserved across P3H isozymes (PMID 21885030).
- Zoonotic potential: not applicable.

---

## 15. Model organisms

| Model | Description | Recapitulation | PMID |
|---|---|---|---|
| P3h2 exon-3 null mouse (Hudson et al.) | Viable, with no gross musculoskeletal phenotype | Widespread under-3-hydroxylation of type I (sclera, cornea) and type IV (lens capsule) collagen. MGI describes eye tissue dysmorphology and progressive myopia; the paper frames myopia as a hypothesis. | 25645914 |
| P3h2tm1d(KOMP)Wtsi (MGI:5792811), C57BL/6N | KOMP allele | Listed in [MGI](https://www.informatics.jax.org/allele/MGI:5792811) | — |
| P3h2 null mouse (exon 2; Pokidysheva et al.) | "P3H2-null mice are embryonic-lethal by embryonic day 8.5". Rescued by maternal GPVI deficiency. | Not a model of the eye disease; shows a developmental role of collagen IV 3-Hyp | 24368846 |
| Podocyte-specific P3h2 knockout (P3h2ΔPod) | Conditional knockout | Thin basement membrane nephropathy with microhematuria, albuminuria by 36–48 weeks, and podocyte loss. Models the renal features seen in patients. | 35499085 |
| PFHR-9 P3H2-knockout cells | In vitro | Shows P3H2 is the major collagen IV 3-Hyp enzyme; loss of nidogen and GPVI interaction effects | 29491144 |
| RCS-LTC / SAOS-2 cells (knockdown or low expression) | In vitro | Substrate site preferences in collagens I, II and V | 21757687 |
| Recombinant human P3H2 (insect cells) | Biochemical | Enzyme kinetics; p.Gly508Val inactivation | 18487197; 21885030 |

**Limitations:**
- Myopia, cataract and retinal detachment have not been documented quantitatively with refraction or biometry in the mouse abstracts retrieved.
- Mouse eyes differ from human eyes in how emmetropization and scleral remodelling work.
- No zebrafish, other non-mammalian, iPSC or organoid models were found.

Resources: MGI, IMPC/KOMP.

---

## Key references (PMIDs)

**Clinical:**
- 21885030: Mordechai 2011, AJHG
- 24172257: Guo 2014, Clin Genet
- 25469533: Khan 2015, Ophthalmic Genet
- 30608193: Khan 2019, Ophthalmic Genet
- 36729830: Magliyah 2023, Retina
- 42924990: Su 2026, IOVS
- 43229766: Wang 2026, Clin Exp Ophthalmol
- 38789272: Ye 2024
- 28442722: Feng 2017
- 30245926: Wan 2018
- 25525168: Jiang 2014
- 31560770: Cai 2019
- 40725504: AlEissa 2025

**Mechanistic and model studies:**
- 18487197: Tiainen 2008
- 21757687: Fernandes 2011
- 24368846: Pokidysheva 2014
- 25645914: Hudson 2015
- 29491144: Montgomery 2018
- 35499085: Aypek 2022

**Gaps:**
- No abstract was available for PMIDs 30608193 and 43229766.
- The exact family counts in the Bedouin family (affected n=13, 9/13 with vitreoretinal degeneration, 4 with retinal detachment) and the 23% blindness figure come from secondary summaries, not the primary abstract.
- No ICD, MeSH or Orphanet disease-specific code was found.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 22 |
| On topic | 15 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:36729830` *(abstract only)*: "may be confused with ocular Stickler syndrome if genetic testing is not performed"
  - closest text in source: "The ocular phenotype may be confused with that of ocular Stickler syndrome if genetic testing is not performed"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 83 |
| Resolved | 52 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 23 |
| Not in the configured ontologies | 8 |
| Terms whose name was checked | 46 |
| Terms named correctly | 42 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 4 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0007773` (2 mentions) - the report calls it "Vitreoretinal degeneration"; HP calls it **Vitreoretinopathy**, and lists "Vitreoretinal degeneration" among its other names
- `HP:6001439` (2 mentions) - the report calls it "Tessellated fundus", "Tigroid fundus"; HP calls it **Tigroid fundus**, and lists "Tessellated fundus" among its other names
- `UBERON:0001804` (2 mentions) - the report calls it "lens capsule", "capsule of lens"; UBERON calls it **capsule of lens**, and lists "lens capsule" among its other names
- `NCIT:C38060` (2 mentions) - the report calls it "Ophthalmologic Examination", "Eye Examination"; NCIT calls it **Eye Examination**, and lists "Ophthalmic Examination" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:6001439` - called "Tessellated fundus", "Tigroid fundus"
- `UBERON:0001804` - called "lens capsule", "capsule of lens"
- `UBERON:0006762` - called "ciliary zonule", "suspensory ligament of lens"
- `NCIT:C38060` - called "Ophthalmologic Examination", "Eye Examination"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:614292` (3 mentions)
- `GARD:0018197` (1 mention)
- `MEDGEN:481976` (1 mention)
- `UMLS:C3280346` (1 mention)
- `MIM:614292` (2 mentions)
- `ORPHA:98619` (1 mention), reported as "rare isolated myopia"
- `MGI:2146663` (1 mention)
- `MGI:5792811` (3 mentions)

### Terms the ontology service could not be reached for

22 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0000518` (2 mentions)
- `HP:0001118` (2 mentions)
- `HP:0020364` (2 mentions)
- `HP:0007800` (2 mentions)
- `HP:0030961` (1 mention)
- `HP:0000486` (1 mention)
- `HP:0000790` (2 mentions)
- `HP:0004327` (1 mention)
- `UBERON:0001773` (2 mentions)
- `UBERON:0000965` (2 mentions)
- `UBERON:0000966` (2 mentions)
- `UBERON:0005777` (2 mentions)
- `CL:0000057` (2 mentions)
- `CL:0002224` (2 mentions)
- `CL:0000653` (2 mentions)
- `GO:0030199` (2 mentions)
- `GO:0005788` (3 mentions)
- `GO:0005604` (4 mentions)
- `CHEBI:22652` (1 mention)
- `CHEBI:16889` (2 mentions)
- `CHEBI:16684` (2 mentions)
- `NCBITaxon:9606` (1 mention)

### Terms whose obsolescence could not be checked

23 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0011003` (2 mentions)
- `HP:0031730` (2 mentions)
- `HP:0008494` (1 mention)
- `HP:0008019` (1 mention)
- `HP:0007773` (2 mentions)
- `HP:0000545` (1 mention)
- `HP:0007787` (2 mentions)
- `HP:0000533` (2 mentions)
- `HP:0000501` (1 mention)
- `HP:0000639` (1 mention)
- `HP:0000646` (1 mention)
- `UBERON:0010230` (2 mentions)
- `UBERON:0002113` (2 mentions)
- `GO:0019511` (2 mentions)
- `GO:0032963` (2 mentions)
- `GO:0051216` (1 mention)
- `CHEBI:16810` (2 mentions)
- `NCIT:C50837` (2 mentions)
- `NCIT:C87148` (2 mentions)
- `NCIT:C15240` (2 mentions)
- `NCIT:C28840` (2 mentions)
- `NCBITaxon:10090` (2 mentions)
- `MONDO:0013670` (7 mentions)

52 of 83 terms resolved to a current term; the rest could not be looked up either way.