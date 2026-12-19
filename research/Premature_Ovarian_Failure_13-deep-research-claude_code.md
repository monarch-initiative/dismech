---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T05:49:56.505692'
end_time: '2026-12-05T05:56:06.197488'
duration_seconds: 369.69
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Premature Ovarian Failure 13
  mondo_id: MONDO:0044317
  category: Mendelian
  causal_genes: MSH5
  omim_id: OMIM:617442
  synonyms: POF13; MSH5-related primary ovarian insufficiency; MSH5-related premature
    ovarian insufficiency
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
  web_search_requests: 11
  num_turns: 19
  total_cost_usd: 1.069084925
  session_id: bd003ab9-cd2e-4e19-a41e-3ab90aaeaebd
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 27
  retrieval_calls: 25
  assistant_text_blocks: 2
citation_count: 16
reference_validation:
  total_references: 25
  verified: 25
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 3
  relevance_assessed: 25
  on_topic: 17
  validator_version: 0.8.0
term_validation:
  total_terms: 25
  verified: 20
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 6
  labels_matching: 0
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0044317
    reported_labels:
    - MONDO
    ontology_label: premature ovarian failure 13
  - term_id: HP:0033156
    reported_labels:
    - term not verified
    ontology_label: Elevated urine L-alloisoleucine level
  - term_id: GO:0032302
    reported_labels:
    - 'GO cellular component: MutSgamma complex'
    ontology_label: MutSbeta complex
  labels_variant: 3
  unresolvable_prefixes:
  - OMIM
  service_unreachable: 3
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Premature Ovarian Failure 13
- **MONDO ID:** MONDO:0044317 (if available)
- **Causal gene(s):** MSH5
- **OMIM:** OMIM:617442
- **Synonyms:** POF13; MSH5-related primary ovarian insufficiency; MSH5-related premature ovarian insufficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Premature Ovarian Failure 13** covering all of the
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

Pulling abstracts for the key MSH5 papers from Europe PMC.

# Premature Ovarian Failure 13 (POF13; MSH5-related primary ovarian insufficiency): Disease Characteristics Report

**Scope.** This report covers MONDO:0044317 / OMIM:617442, premature ovarian failure 13. It is the autosomal-recessive primary ovarian insufficiency (POI) caused by biallelic variants in **MSH5** (MutS homolog 5; HGNC:7328; NCBI Gene 4439). Male infertility from biallelic MSH5 variants (non-obstructive azoospermia, NOA) appears only as supporting mechanistic evidence. GeneCards lists that male condition separately as "Spermatogenic Failure 74" ([GeneCards](https://genecards.org/card/MSH5)).

**How the sources were read.** PubMed article pages blocked automated access. Abstracts were therefore read through the Europe PMC REST API, the PMC full text (Guo 2017) and database pages. Abstract text below is mostly paraphrased. Short quotes are marked where they were captured verbatim. Where an identifier or fact was not retrieved in this session, the report says so.

---

## 1. Disease information

**Overview.** POF13 is a non-syndromic form of hypergonadotropic female infertility. MedGen summarises it as secondary amenorrhea starting in the third decade of life, with atrophic ovaries that lack follicles ([MedGen C4479510 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C4479510/index.html?cmd=HTOn)).

The entry rests on one Han Chinese family. Guo et al. 2017 found two sisters homozygous for MSH5 c.1459G>T, p.Asp487Tyr (PMID 28175301; [PMC5393145](https://pmc.ncbi.nlm.nih.gov/articles/PMC5393145/)). Some databases display the OMIM phenotype with a "?" (provisional) prefix ([LOVD disease #06702](https://databases.lovd.nl/shared/diseases/06702)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| OMIM phenotype | 617442 | [LOVD](https://databases.lovd.nl/shared/diseases/06702), [MGI](https://informatics.jax.org/disease/OMIM:617442) |
| OMIM gene (MSH5) | 603382 | NCBI Gene search snippet ([NCBI Gene 4439](https://www.ncbi.nlm.nih.gov/gene/4439)) |
| MONDO | MONDO:0044317 | Supplied in the request |
| MedGen | C4479510 | [MedGen mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C4479510/index.html?cmd=HTOn) |
| HGNC / Ensembl / UniProt | HGNC:7328 / ENSG00000204410 / O43196 | [Ensembl](https://www.ensembl.org/id/ENSP00000394649), [HPA](https://www.proteinatlas.org/ENSG00000204410-MSH5/summary/gene) |
| ClinVar (p.D487Y) | RCV000477966; rs1060505055 | [ClinVar](https://https.ncbi.nlm.nih.gov/clinvar/RCV000477966.6), [GeneBe](https://genebe.net/variant/hg38/rs1060505055) |
| UniProt variant | VAR_078117 | [Expasy](https://web.expasy.org/variant_pages/VAR_078117.html) |
| Orphanet, ICD-10/11, MeSH | **Not retrieved in this session.** These would map to the general POI concept; there are no gene-specific codes. | — |

**Synonyms:** POF13; MSH5-related primary/premature ovarian insufficiency; "?Premature ovarian failure 13" (LOVD).

**Evidence type:** Disease-level curated resources (OMIM, MedGen, ClinVar, PanelApp) plus a small number of family case reports. No EHR-derived data exist.

## 2. Etiology

**Causal factor:** Biallelic germline loss-of-function or damaging missense variants in MSH5. Evidence that heterozygous variants cause disease is weak.

- In the index family the heterozygous mother was fertile; she "gave birth to four children" (Guo 2017, PMID 28175301). The authors stated that the three heterozygous variants found in sporadic POI patients "might not be responsible for POI pathogenesis due to heterozygosity."

**Genetic risk factors**
- Homozygous MSH5 variants (see §4).
- Possible oligogenic contribution. Luo et al. 2023 screened 500 Han Chinese POI patients with a 28-gene panel and reported the first **digenic heterozygous MSH4 + MSH5** case (PMID 36793102; DOI 10.1186/s13048-023-01104-6). Patients carrying digenic or multigenic variants had delayed menarche, early-onset POI and frequent primary amenorrhea.
- Consanguinity raises the risk of homozygosity, as for any recessive condition. The NOA families with MSH5 variants were consanguineous (PMID 35742973). The POF13 index family was "non-consanguineous Han Chinese" (PMID 28175301).

**Regulatory, non-coding contribution (mechanistic, not causal for POF13):** Wang et al. 2020 found the lncRNA HCP5 under-expressed in granulosa cells from women with biochemical POI. HCP5 loss reduces YB1 binding to the MSH5 promoter, which lowers MSH5 expression, impairs DNA damage repair and increases granulosa-cell apoptosis (PMID 32112110; DOI 10.1093/nar/gkaa127).

**Environmental risk factors, protective factors and gene–environment interactions:** None have been described for POF13. General POI risk factors (chemotherapy, radiotherapy, ovarian surgery, autoimmunity) were specifically excluded in the index family (PMID 28175301). No protective variants or GxE data were found.

## 3. Phenotypes

The data come from the 2 homozygous sisters (Guo 2017), 3 homozygous sisters (Mao 2026) and 2 further homozygous cases (Fergus-Mackie 2026). The total is about 7 reported women, so frequencies are approximate.

| Phenotype | Suggested HPO term | Type | Onset / course | Frequency | Evidence |
|---|---|---|---|---|---|
| Premature ovarian insufficiency | HP:0008209 Premature ovarian insufficiency | Clinical / endocrine | 2nd–3rd decade; progressive, then permanent | 100% (defining) | PMID 28175301, 42104542 |
| Secondary amenorrhea | HP:0000869 Secondary amenorrhea | Symptom | Amenorrhea at 25 and 23 y in the index sisters | Most cases ("mostly present with secondary amenorrhoea") | PMID 28175301, 42386447 |
| Oligomenorrhea preceding amenorrhea | HP:0000876 Oligomenorrhea | Symptom | From menarche (13–14 y) | 2/2 index | PMID 28175301 |
| Elevated FSH | HP:0011969 Elevated circulating follicle stimulating hormone level | Laboratory | At diagnosis; 44.46 and 94.2 IU/L | 2/2 | PMID 28175301 |
| Atrophic or ovaries not visible; absent follicles | HP:0000815 Hypergonadotropic hypogonadism; ovarian atrophy (exact HPO term not verified) | Imaging sign | Index sister 1: ovaries 1.3×0.4 and 1.6×0.4 cm with 0 follicles; sister 2: ovaries "invisible" | 2/2 | PMID 28175301 |
| Small (infantile) uterus | HP:0000013 Hypoplasia of the uterus | Imaging sign | Uterus 3.5×2.7 and 2.5×2.1 cm | 2/2 | PMID 28175301 |
| Female infertility | HP:0008222 Female infertility | Clinical | Adult | 100% | All |
| Diminished ovarian reserve (milder end of spectrum) | HP:0033156 (term not verified) | Laboratory | Variable | Emerging evidence | PMID 42386447 |

- **Menarche:** normal age (13–14 y) in the index family, so this is not primary gonadal dysgenesis. The digenic MSH4/MSH5 cases had delayed menarche and primary amenorrhea (PMID 36793102).
- **No extragonadal features have been reported.** Chromosomal abnormalities, FMR1 premutation and autoimmunity were absent in the index family.
- **Quality of life:** No POF13-specific data exist. The general POI burden includes estrogen-deficiency symptoms, infertility-related distress, and bone and cardiovascular risk (ESHRE 2024 guideline, PMID 39660328 / 39647506).

## 4. Genetic / molecular information

**Gene:** MSH5, 6p21.33, within the MHC class III region. GRCh38 chr6:31,739,677–31,762,676(+) ([MGI](https://www.informatics.jax.org/marker/MGI:1329021); [NCBI Gene 4439](https://www.ncbi.nlm.nih.gov/gene/4439)). The canonical protein is 834 aa (UniProt O43196). It forms a heterodimer with MSH4 (MutSγ) and "facilitates crossovers between homologs during meiosis" (UniProt, via search).

**Reported variants in women with POI**

| Variant | Type | Zygosity / cases | Classification and frequency | Functional data | Reference |
|---|---|---|---|---|---|
| c.1459G>T, p.Asp487Tyr (ENST00000375755; NM_172166.4) | Missense; DNA-binding domain; conserved from yeast to human | Homozygous in 2 sisters; heterozygous in 1 sporadic POI case | ClinVar Pathogenic (single submitter, 0 stars, "no assertion criteria"; last evaluated 28 Jun 2022). GeneBe ACMG call: VUS. gnomAD exome AF about 6.8×10⁻⁷, no homozygotes. Absent in 400 fertile controls. | More γH2AX after etoposide and lower clonogenic survival in U2OS/HeLa cells. The mouse knock-in Msh5 p.D486Y gives infertile females with no follicles. | PMID 28175301; [ClinVar](https://https.ncbi.nlm.nih.gov/clinvar/RCV000477966.6); [GeneBe](https://genebe.net/variant/hg38/rs1060505055) |
| c.271+1G>A | Canonical splice donor (intron 3); skips exon 3; reduced mRNA | Homozygous in proband and 2 sisters; parents heterozygous and unaffected | Novel | Impaired HR repair, reduced clonogenic survival, more apoptosis | Mao et al. 2026, PMID 42104542 (DOI 10.1111/jcmm.70745) |
| c.1051C>G, p.Arg351Gly | Missense; conserved region | Zygosity not stated in abstract (POI exome cohort) | Proposed pathogenic | CRISPR equivalent in *C. elegans msh-5*: "defective crossover outcomes in the homozygous and hemizygous states" | Macaisne et al. 2022, PMID 35437714 (DOI 10.1007/s10815-022-02494-0) |
| Two homozygous variants (nomenclature not in abstract) | — | 2 women | Novel in POI | Not stated | Fergus-Mackie et al. 2026, PMID 42386447 (DOI 10.1016/j.maturitas.2026.109034) |
| c.1057C>A p.Leu353Met; c.2107A>G p.Ile703Val (ATPase domain) | Missense | Heterozygous; sporadic POI | Uncertain; heterozygous only | None | PMID 28175301 |
| Heterozygous MSH5 + heterozygous MSH4 | Digenic | 1 patient | Uncertain | None | PMID 36793102 |

Fergus-Mackie et al. (2026) note that pathogenic variants "are typically loss-of-function or disrupt the C-terminal ATPase domain." They also note that many MSH5 variants lack functional validation (PMID 42386447).

**Supporting male data (same gene, same mechanism)**
- Wyrwoll et al. 2021, Hum Reprod (PMID 34755185; DOI 10.1093/humrep/deab230):
  - 4 men had homozygous MSH5 LoF variants, including p.(Ala620GlnTer9) and p.(Ser26GlnfsTer42). This was 2 of 90 men with meiotic arrest and 4 of 902 azoospermic men.
  - In HEK293T cells, p.(Ala620GlnTer9) truncated the protein and p.(Ser26GlnfsTer42) abolished it.
  - Testicular γH2AX staining showed early prophase I arrest.
  - The title states these variants "cause infertility in both sexes."
- Gong et al. 2022 (PMID 35742973; DOI 10.3390/ijms23126522): homozygous c.1126del in two consanguineous brothers with NOA. The variant caused MSH5 mRNA degradation, abolished MutSγ axial loading, and produced zygotene-like arrest with failure of synapsis and DSB repair.

**Germline vs somatic:** All variants are germline. Somatic or COSMIC data are not relevant here.

**Mechanism class:** Loss of function (null/splice variants; missense with impaired function). No dominant-negative or gain-of-function evidence was found.

**Modifier genes:** MSH4 (digenic case, PMID 36793102) is a candidate only. In mice, BCL-2 family pro-apoptotic genes (Puma, Noxa, Bax) influence oocyte elimination in Msh5⁻/⁻ ovaries (ElInati et al. 2020, Nat Commun, DOI 10.1038/s41467-020-16441-z; PMID not retrieved).

**Epigenetics:** No disease-specific methylation data. HCP5/YB1 regulation of MSH5 transcription is described in §2 (PMID 32112110).

**Chromosomal abnormalities:** None. A normal karyotype is part of the POF13 picture (PMID 28175301).

## 5. Environmental information

No environmental, lifestyle or infectious contributors to POF13 have been identified. Genotoxic exposures were excluded in the index cases (PMID 28175301). The CTD gene–chemical link was not searched in this session.

## 6. Mechanism / pathophysiology

**Causal chain (germ-cell branch, the main one)**

1. Biallelic MSH5 LoF or damaging missense variant → loss or dysfunction of MSH5 protein. Shown for nonsense, frameshift and splice variants (PMID 34755185, 35742973, 42104542). For p.D487Y the effect is inferred from cell-based DSB-repair assays (PMID 28175301).
2. Loss of MSH5 → no functional MutSγ (MSH4–MSH5) heterodimer. MutSγ recognises Holliday junctions and forms a meiosis-specific sliding clamp (Snowden et al. 2004, Mol Cell 15:437–451, retrieved via secondary citation; Reactome R-HSA-914109 "MSH4:MSH5").
3. Absent MutSγ on chromosome axes → failure to stabilise recombination intermediates arising from SPO11-induced DSBs. This leads to failed homologous pairing and synapsis in prophase I. Shown in mouse (PMID 10072381, 9916805), *C. elegans* (PMID 35437714) and human spermatocytes (PMID 35742973).
4. Asynapsis plus unrepaired DSBs (persistent γH2AX) → oocytes arrest at a zygotene-like stage. Shown in mouse: "an extended zygotene stage, characterized by impaired and aberrant chromosome synapsis, that was followed by apoptotic cell death" (de Vries 1999, PMID 10072381).
5. Arrest → meiotic checkpoint (DNA-damage-dependent and -independent) → apoptosis via BCL-2 family (Puma/Noxa/Bax) → loss of fetal and perinatal oocytes. Shown in mouse (PMID 15640358; ElInati 2020). In Msh5⁻/⁻ mice, ovaries are of normal size at birth but "degenerate progressively to become rudimentary" as oocyte numbers fall.
6. Depleted primordial follicle pool → too few follicles to sustain cycles → oligomenorrhea, then secondary amenorrhea in the 2nd–3rd decade.
   - Inferred for humans. Normal menarche suggests some oocytes survive; the mechanism of partial escape is unknown.
   - Mouse nulls lose all oocytes, so human missense or splice alleles may be hypomorphic. This is inferred.
7. Follicle loss → loss of ovarian estradiol and inhibin feedback → raised FSH (hypergonadotropic hypogonadism) → atrophic ovaries, uterine hypoplasia, infertility and estrogen-deficiency sequelae.

**Branch (granulosa cells, speculative):** MSH5 is expressed in adult granulosa cells (hGCs, COV434). Guo et al. proposed that the mutant might impair HR in granulosa cells; this was not tested (PMID 28175301). The HCP5–YB1–MSH5 axis links low MSH5 to granulosa-cell DNA-damage accumulation and apoptosis in biochemical POI (PMID 32112110).

**Ontology suggestions**
- GO biological process: reciprocal meiotic recombination (GO:0007131); synaptonemal complex assembly (GO:0007130); homologous chromosome pairing at meiosis (GO:0007129); double-strand break repair via homologous recombination (GO:0000724); oogenesis (GO:0048477); intrinsic apoptotic signaling pathway in response to DNA damage (GO:0008630).
- GO cellular component: MutSgamma complex (GO:0032302); condensed nuclear chromosome / synaptonemal complex.
- CL: oocyte (CL:0000023); primary oocyte (CL:0000654); granulosa cell (CL:0000501); primary spermatocyte (CL:0000656, male).
- These GO and CL IDs come from standard ontology knowledge and were not retrieved in this session; verify before loading.

**Omics:** No transcriptomic, proteomic, metabolomic or single-cell datasets specific to POF13 were found.

## 7. Anatomical structures

- **Primary organ:** ovary (UBERON:0000992), bilateral. Ovarian follicles and the oocyte pool are depleted.
- **Secondary:** uterus (UBERON:0000995), hypoplastic from hypoestrogenism. The hypothalamic–pituitary axis responds with raised FSH. Bone and cardiovascular effects follow as general POI sequelae.
- **Body systems:** reproductive and endocrine.
- **Cell level:** oocytes / primordial follicles, with possible involvement of granulosa cells.
- **Subcellular:** nucleus, meiotic chromosome axis / synaptonemal complex.

## 8. Temporal development

- **Onset:** The meiotic defect begins in fetal life. In mice, oocyte loss starts around e18 (PMID 15640358 / PMC545532 excerpt).
- **Clinical presentation:** adolescence to young adulthood, with oligomenorrhea from menarche and amenorrhea at 19–29 y. Diagnosis was at 25–33 y in the 2017 series (PMID 28175301).
- **Course:** insidious, progressive and irreversible. No spontaneous remission is reported.
- **Critical window:** The period before follicle exhaustion could in theory allow fertility preservation (oocyte cryopreservation). No reports exist for MSH5 specifically.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (OMIM via LOVD; PanelApp "biallelic", [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/155/gene/MSH5)). PanelApp rates MSH5 **amber** (moderate evidence) for POI.
- **Penetrance and expressivity:**
  - Homozygous females were affected in all families described.
  - Heterozygous carriers are fertile (PMID 28175301, 42104542).
  - Expressivity may range from POI to diminished ovarian reserve (PMID 42386447).
- **Sex-specific effect:** The same genotype causes NOA/meiotic arrest in males (PMID 34755185, 35742973).
- **Anticipation and mosaicism:** not reported.
- **Prevalence of POF13:** unknown and ultra-rare, with about 4–5 families. For context, the pooled global prevalence of POI overall is 3.7% (95% CI 3.1–4.3) (Golezar et al. 2019, Climacteric, [DOI 10.1080/13697137.2019.1574738](https://informahealthcare.com/doi/abs/10.1080/13697137.2019.1574738)).
- **Populations:** Han Chinese (Guo 2017; Mao 2026; Luo 2023). Cohort origins for Macaisne 2022 and Fergus-Mackie 2026 were not stated in the abstracts retrieved. Male cases come from European (MERGE) and Pakistani consanguineous (Gong 2022) backgrounds.
- **Founder effects and carrier frequency:** no data. p.D487Y is extremely rare (AF about 6.8×10⁻⁷).

## 10. Diagnostics

- **Clinical criteria:** ESHRE/ASRM/CREWHIRL/IMS 2024 guideline: oligo/amenorrhea for ≥4 months plus **a single FSH >25 IU/L** before age 40. AMH and a repeat FSH may help when the diagnosis is uncertain. Genetic-testing recommendations were also updated (PMID 39660328; 39647506; [ASRM PDF](https://asrm.org/globalassets/_asrm/practice-guidance/practice-guidelines/pdf/evidence-based-guideline-premature-ovarian-insufficiency.pdf)).
- **Labs:** FSH (raised), estradiol (low), AMH (expected low or undetectable), karyotype, FMR1 premutation testing, and adrenal/thyroid autoantibodies to exclude other causes. All of these exclusions were performed in the index family.
- **Imaging:** pelvic ultrasound shows small or non-visualised ovaries with no follicles and a small uterus.
- **Genetic testing:**
  - MSH5 is on POI panels (Genomics England PanelApp 155; [PanelApp Australia 3166](https://panelapp-aus.org/panels/3166/gene/MSH5/)).
  - WES/WGS is the usual route. All POF13 cases were found by WES.
  - Splice variants (c.271+1G>A) may need RNA studies to confirm.
  - Variants found in a proband support cascade testing of sisters, as in the families above. In male relatives, identifying such variants has prognostic value for deciding on testicular sperm extraction (PMID 34755185).
- **Differential diagnosis:** Turner syndrome and other X-chromosome abnormalities (karyotype); FMR1 premutation; autoimmune POI; iatrogenic POI; other meiosis/DNA-repair POI genes such as MSH4, STAG3, SYCE1, HFM1, MCM8/9 and others (França & Mendonca 2022 review, PMID 34794894); FSHR/BMP15/NOBOX; galactosemia.
- **Screening:** no newborn or population screening exists. Carrier testing is possible in families.

## 11. Outcome / prognosis

- **Survival:** No effect on life expectancy is reported. No mortality data exist.
- **Morbidity:**
  - Permanent infertility with own oocytes.
  - Long-term estrogen-deficiency risks (bone loss, cardiovascular and cognitive effects) are general to POI and addressed by hormone therapy (ESHRE 2024).
  - **Cancer:** MSH5 is a meiosis-specific MutS homolog, not a mismatch-repair (Lynch) gene, and no cancer predisposition has been reported. This is noted for completeness.
- **Recovery:** none expected.
- **Prognostic factors:** Residual follicles at diagnosis may matter, but this has not been studied for MSH5.

## 12. Treatment

There is no disease-specific therapy; management follows POI guidelines (ESHRE 2024).

| Intervention | NCIT concept (suggested; IDs not retrieved) | Evidence |
|---|---|---|
| Hormone replacement: estradiol plus a progestogen until the average age of menopause. The index sisters received estradiol valerate 1–2 mg/d for 21 days plus micronised progesterone 200 mg for 12 days each month. | Hormone Replacement Therapy; Estradiol Valerate; Progesterone | PMID 28175301; ESHRE 2024 |
| Combined oral contraceptive as an alternative; testosterone in selected cases | Oral Contraceptive; Testosterone | ESHRE 2024 |
| **Oocyte donation IVF.** Mao et al. 2026 reported two healthy daughters born to an MSH5 c.271+1G>A homozygote. | In Vitro Fertilization; Oocyte Donation | PMID 42104542 |
| Bone health (calcium, vitamin D, weight-bearing exercise) and psychological support | Supportive Care | ESHRE 2024 (general) |

- **Gene, cell or RNA therapy:** none exists. No MSH5-specific clinical trials were identified (ClinicalTrials.gov MCP unavailable; not searched directly).
- **Pharmacogenomics:** not applicable.

## 13. Prevention

- **Primary prevention:** none.
- **Genetic counselling:** 25% recurrence risk for each pregnancy of carrier parents. Affected sisters should be tested early, and at-risk brothers informed about NOA risk (PMID 34755185). Preimplantation or prenatal testing is technically possible once familial variants are known.
- **Secondary prevention:** early diagnosis in at-risk sisters, which could allow fertility preservation before follicle exhaustion. This is theoretical.
- **Tertiary prevention:** hormone therapy to prevent osteoporosis and cardiovascular sequelae (ESHRE 2024).

## 14. Other species / natural disease

- **Orthologues:** mouse *Msh5* (MGI:1329021; [MGI](https://www.informatics.jax.org/marker/MGI:1329021)); *C. elegans msh-5* (required for meiotic crossing over; Kelly et al. 2000, PMID 11014811); budding-yeast MSH5.
- The meiotic MutSγ function is conserved from yeast to mammals.
- No naturally occurring animal disease (OMIA) was identified; OMIA was not searched directly. No zoonotic relevance.

## 15. Model organisms

| Model | Genetics | Phenotype and how well it matches the human disease | Reference |
|---|---|---|---|
| Mouse Msh5⁻/⁻ (two independent knockouts) | Targeted null | Viable, born at Mendelian ratios; both sexes sterile. Zygotene arrest with aberrant synapsis, then apoptosis. Females lose oocytes from late fetal life, and ovaries degenerate to rudiments by adulthood. More severe than the human disease (complete, early loss). | de Vries et al. 1999 Genes Dev 13:523 (PMID 10072381); Edelmann et al. 1999 Nat Genet 21:123 (PMID 9916805) |
| Mouse Msh5 p.D486Y knock-in (humanised equivalent of p.D487Y) | CRISPR/Cas9 | All homozygous females infertile. Ovaries markedly smaller; at 2 months no developing follicles and no Ddx4⁺ germ cells. Males not reported. Close match to the human ovarian phenotype. | Guo et al. 2017 (PMID 28175301) |
| Mouse Msh5⁻/⁻ crossed with Puma⁻/⁻, Noxa⁻/⁻ or Bax⁻/⁻ | Compound mutants | Partial rescue of oocyte loss, which identifies the apoptotic checkpoint as downstream | ElInati et al. 2020 Nat Commun (DOI 10.1038/s41467-020-16441-z) |
| Msh5⁻/⁻ vs Spo11⁻/⁻ and Dmc1⁻/⁻ comparison | Null | Oocyte loss has DNA-damage-dependent and -independent components | Di Giacomo et al. 2005 PNAS (PMID 15640358) |
| *C. elegans msh-5* p.R351G-equivalent | CRISPR knock-in | Defective crossover outcomes in diakinesis nuclei; used to test variant pathogenicity | Macaisne et al. 2022 (PMID 35437714) |
| Human cell lines (U2OS, HeLa, HEK293T, COV434 granulosa-like) | Transfection / siRNA | DSB-repair (γH2AX), clonogenic-survival and protein-stability assays | PMID 28175301, 34755185, 42104542, 32112110 |

**Model limitations:**
- Null mice lose all oocytes before puberty, whereas patients have menarche and later amenorrhea.
- Worm and cell assays capture meiotic or HR function but not ovarian endocrine physiology.
- Resources: MGI, IMSR.

---

## Key evidence quotes (short verbatim excerpts as captured)

- Guo 2017 (PMID 28175301): sisters from a "non-consanguineous Han Chinese family"; the variant was "absent in 400 fertile women"; heterozygous variants "might not be responsible for POI pathogenesis due to heterozygosity"; "all the Msh5D486Y/D486Y females were infertile."
- de Vries 1999 (PMID 10072381): "an extended zygotene stage, characterized by impaired and aberrant chromosome synapsis, that was followed by apoptotic cell death."
- Macaisne 2022 (PMID 35437714): "defective crossover outcomes in the homozygous and hemizygous states."
- Wyrwoll 2021 (PMID 34755185): "(likely) pathogenic, homozygous variants in MSH5."

## Evidence gaps

- Fewer than 10 affected women have been reported; there are no natural-history, quality-of-life or prevalence data.
- The ClinVar assertion for p.D487Y has 0 stars, and the gene–disease link is rated moderate (amber).
- Full variant details for Fergus-Mackie 2026 and the cohort details for Macaisne 2022 were not available in the abstracts.
- Orphanet, ICD and MeSH codes and the ontology term IDs were not retrieved and should be checked before loading into the knowledge base.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 25 |
| On topic | 17 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 25 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 6 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0044317` (2 mentions) - the report calls it "MONDO"; MONDO calls it **premature ovarian failure 13**
- `HP:0033156` (1 mention) - the report calls it "term not verified"; HP calls it **Elevated urine L-alloisoleucine level**
- `GO:0032302` (1 mention) - the report calls it "GO cellular component: MutSgamma complex"; GO calls it **MutSbeta complex**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CL:0000023` (1 mention) - the report calls it "CL: oocyte"; CL calls it **oocyte**
- `UBERON:0000992` (1 mention) - the report calls it "Primary organ:** ovary"; UBERON calls it **ovary**, and lists "animal ovary" among its other names
- `UBERON:0000995` (1 mention) - the report calls it "Secondary:** uterus"; UBERON calls it **uterus**

### Terms the ontology service could not be reached for

3 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MGI:1329021` (4 mentions)
- `GO:0007131` (1 mention)
- `GO:0007129` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.