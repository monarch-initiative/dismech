---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T05:54:19.918349'
end_time: '2026-12-05T05:59:57.582595'
duration_seconds: 337.66
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Premature Ovarian Failure 15
  mondo_id: MONDO:0054862
  category: Mendelian
  causal_genes: FANCM
  omim_id: OMIM:618096
  synonyms: POF15; FANCM-related primary ovarian insufficiency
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
  num_turns: 26
  total_cost_usd: 1.337196515
  session_id: 395e3412-3f5f-4ae3-8118-7315786fa1d3
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 44
  retrieval_calls: 41
  assistant_text_blocks: 2
citation_count: 24
reference_validation:
  total_references: 30
  verified: 30
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 3
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:40832744
  - PMC:PMC12365610
  relevance_assessed: 30
  on_topic: 19
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 41
  verified: 38
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 13
  labels_matching: 7
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: MONDO:0054862
    reported_labels:
    - MONDO
    ontology_label: premature ovarian failure 15
  - term_id: HP:0008209
    reported_labels:
    - Clinical sign
    ontology_label: Premature ovarian insufficiency
  - term_id: HP:0000869
    reported_labels:
    - Symptom
    ontology_label: Secondary amenorrhea
  - term_id: HP:0000786
    reported_labels:
    - Symptom
    ontology_label: Primary amenorrhea
  labels_variant: 2
  unresolvable_prefixes:
  - ORPHA
  - MGI
  obsolescence_unchecked: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Premature Ovarian Failure 15
- **MONDO ID:** MONDO:0054862 (if available)
- **Causal gene(s):** FANCM
- **OMIM:** OMIM:618096
- **Synonyms:** POF15; FANCM-related primary ovarian insufficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Premature Ovarian Failure 15** covering all of the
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

Next I'm looking up PubMed IDs for the key FANCM papers.

I have enough sources now and am writing the report.

# Premature Ovarian Failure 15 (POF15; FANCM-related primary ovarian insufficiency): research report

**How the report was scoped.** The report covers the disease defined by MONDO:0054862 and OMIM #618096. Its causal gene is **FANCM**, which stands for "FA complementation group M" (HGNC:23168; NCBI Gene 57697; OMIM *609644; chromosome 14q21). It does not cover other numbered POF entries such as POF1–14 or POF16 and later.

**Methods.** I searched the web, read Europe PMC abstract records, and read the full text of PMC articles where it was available. Several PubMed pages were blocked by a bot check. Where I could only see a paraphrase or a snippet and not the primary abstract, the text says so. I did not retrieve ClinGen curation, gnomAD frequencies, Orphanet gene-specific entries, the MeSH tree or HPO annotation files for this entity. Those gaps are noted in the relevant sections.

---

## 1. Disease information

**Overview.** POF15 is an autosomal recessive form of primary ovarian insufficiency (POI) caused by biallelic loss-of-function variants in **FANCM**. The OMIM summary describes it as "primary amenorrhea, oligomenorrhea, or secondary amenorrhea; small ovaries with reduced or absent follicles; and elevated gonadotropic hormones," caused by homozygous or compound heterozygous FANCM mutations ([OMIM #618096 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/618096)).

The entity was defined by Fouquet et al. 2017 (PMID 29231814). They studied two Finnish sisters with non-syndromic POI. Exome sequencing "revealed a homozygous mutation in FANCM, leading to a truncated protein (p.Gln1701*)." The authors call it "the first Mendelian phenotype due to a biallelic FANCM mutation" ([eLife 2017;6:e30490](https://elifesciences.org/articles/30490); [PMC5764568](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5764568/)).

Later data show that biallelic FANCM truncating variants cause a broader recessive syndrome:
- A 2025 systematic review found 40 carriers in 20 articles. It concluded that "while infertility is always observed," the severity of chromosome fragility, cancer and chemotherapy toxicity depends on where the truncating variant sits and on the carrier's sex (Figliolio et al., *Mutat Res Rev Mutat Res* 2025;796:108559, PMID 40818381).
- A FinnGen study proposed "a novel FANCM cancer syndrome that is separate from FA [Fanconi anemia]." In this syndrome, homozygotes have "high recessive risks of ovarian dysfunction" (Nynäs et al., *Genet Med* 2025;27:101521, PMID 40642874).

POF15 is therefore best seen as the **gonadal part of a recessive FANCM syndrome**. The ovaries can be the first or the only clinically apparent feature.

**Identifiers**

| System | ID | Source / note |
|---|---|---|
| MONDO | MONDO:0054862 | Template; ClinVar Miner indexes FANCM variants under Mondo 54862 ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/54862)) |
| OMIM (phenotype) | #618096 | [OMIM](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/618096) |
| OMIM (gene) | *609644 | [NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/57697) |
| MedGen | C4748170 | [MedGen](https://https.ncbi.nlm.nih.gov/medgen/C4748170) |
| LOVD disease | #05647 | [LOVD](https://databases.lovd.nl/shared/diseases/05647) |
| Orphanet | No gene-specific entry found. The parent "premature ovarian failure" is ORPHA:619 | [MedGen C0085215](https://https.ncbi.nlm.nih.gov/medgen/C0085215) |
| ICD-10 | E28.3 (primary ovarian failure) | [KEGG H00627](https://www.kegg.jp/entry/H00627); [AAPC](https://www.aapc.com/codes/icd-10-codes/E28.3) |
| ICD-11 | GA30.6 (premature ovarian failure) | [CISMeF](https://www.cismef.org/page/detail/en/ICD11_SC_756899519). I could not confirm the code 5A61.0 and it should be checked |
| KEGG disease | H00627 (POF, parent) | [KEGG](https://www.kegg.jp/entry/H00627) |
| MeSH | Not retrieved. The parent heading is likely "Primary Ovarian Insufficiency" | Unverified |

**Synonyms.** POF15; premature ovarian failure 15; ovarian failure, premature, type 15 (LOVD); FANCM-related POI. NCBI Gene lists the gene aliases POF15, SPGF28, FAAP250 and KIAA1596. SPGF28 is the male infertility phenotype ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/57697)).

**Type of evidence.** The evidence comes from individual case and family reports (PMID 29231814; 38948269; 34568721; 40832744). It is aggregated in OMIM, in a systematic review (PMID 40818381) and in one population biobank study (FinnGen, PMID 40642874). No EHR-based disease registry exists.

## 2. Etiology

**Causal factors.** The cause is genetic: biallelic germline loss-of-function variants in FANCM. FANCM is a DNA translocase that works in the Fanconi anemia / interstrand-crosslink (ICL) repair pathway and in meiotic recombination. In the original family:
- Both patients' lymphoblasts were hypersensitive to mitomycin C (MMC), and MMC-induced FANCD2 monoubiquitination was impaired.
- Adding back wild-type FANCM restored MMC resistance and FANCD2 monoubiquitination (PMID 29231814; [eLife](https://elifesciences.org/articles/30490)).

**Genetic risk factors**
- **Causal variants.** The table in §4 lists them. The recurrent Finnish-enriched nonsense variant c.5101C>T p.(Gln1701*) is the best-characterized one.
- **Heterozygotes.** Carrying one copy is not established as a cause of POI. The heterozygous mother in the index family "had regular menses at 47 years" (PMID 29231814, full text). Heterozygous carriers do have a modest increase in breast cancer risk: for c.5101C>T, breast cancer OR 1.24 and hypopharyngeal cancer OR 3.98 (PMID 40642874).
- **Consanguinity.** This is a risk factor. The index Finnish family was consanguineous (PMID 29231814), and so was the Chinese family reported by Wen et al. 2024 (PMID 38948269).
- **Sex.** The ovarian phenotype is by definition limited to women. The same genotypes cause non-obstructive azoospermia (NOA) or oligoasthenospermia in men (PMIDs 30075111, 29895858, 34976027).

**Environmental risk factors.** None specific to POF15 have been shown. Patients are hypersensitive to DNA crosslinking agents. **Genotoxic chemotherapy** (alkylating agents, anthracycline combinations) and radiotherapy cause severe toxicity in biallelic carriers. They could plausibly speed up loss of ovarian reserve, but this has not been quantified. The 2025 case report notes that POI "could not be confirmed because of the confounding effect of chemotherapy on fertility" (Sulkava et al., *Cancer Rep* 2025, PMID 40832744; [PMC12365610](https://pmc.ncbi.nlm.nih.gov/articles/PMC12365610/)).

**Protective factors.** No protective genetic or environmental factors have been reported. The evidence suggests that **variant position** changes how severe the overall syndrome is. N-terminal truncations are linked to a "more detrimental effect than the C-terminal LoF variants" (PMID 40832744), and PMID 40818381 reports that position and sex determine severity. No allele has been shown to protect the ovaries specifically.

**Gene–environment interaction.** The best-supported interaction is between biallelic FANCM loss and exposure to crosslinking agents. It shows up as MMC/DEB hypersensitivity in vitro (PMIDs 29231814, 28837157) and as clinical chemotherapy toxicity (PMIDs 28837157, 28837162, 40642874). I found no entries in the Comparative Toxicogenomics Database (CTD) or other GxE databases specific to POF15.

## 3. Phenotypes

Frequencies are qualitative because only a few women have been reported. The 2025 review's statement that infertility is "always observed" among 40 biallelic carriers of both sexes (PMID 40818381) supports a gonadal phenotype in nearly all carriers.

| Phenotype | Type | Suggested HPO | Onset / course | Evidence |
|---|---|---|---|---|
| Primary ovarian insufficiency / premature ovarian failure | Clinical sign | HP:0008209 Premature ovarian insufficiency | Young adult (diagnosed at 22–24 y in the index sisters); progressive | PMID 29231814 |
| Secondary amenorrhea | Symptom | HP:0000869 | Proband at 24 y | PMID 29231814 (Table 1) |
| Oligomenorrhea / spaniomenorrhea; irregular cycles from menarche | Symptom | HP:0000876 Oligomenorrhea; HP:0000858 Irregular menstruation | From menarche (12 y); proband's cycles were 20–60 days, later 21–140 days | PMID 29231814; Wen 2024 PMID 38948269 (irregular menses from menarche at 16) |
| Primary amenorrhea | Symptom | HP:0000786 | Listed by OMIM as a possible presentation | OMIM #618096 |
| Hot flushes | Symptom | HP:0031217 Hot flashes | Proband (≈1 year before diagnosis); sister from age 20 | PMID 29231814 |
| Elevated FSH (hypergonadotropic hypogonadism) | Laboratory | HP:0000815 Hypergonadotropic hypogonadism; HP:0011969 Elevated circulating FSH | Proband 41 → 120 IU/L (24→26 y); Wen patient 26.79 IU/L | PMIDs 29231814, 38948269 |
| Elevated LH | Laboratory | HP:0011969-related term / "Increased circulating LH" | Proband LH 38–51 | PMID 29231814 |
| Low AMH (diminished ovarian reserve) | Laboratory | HP:0034490-type terms ("Decreased circulating AMH"; exact term should be checked) | <0.2 ng/mL (proband); 0.6 (sister); 0.07 (Wen) | PMIDs 29231814, 38948269 |
| Small ovaries / few or absent follicles | Imaging | HP:0000137 Abnormality of the ovary; "Small ovary"; HP:0008193-type "Primary/absent ovarian follicles" | Few follicles (proband); none (sister at 23 y); "small dense ovaries with few follicles" (2025 case) | PMIDs 29231814, 40832744 |
| Infertility (primary) | Clinical sign | HP:0000789 Infertility; HP:0008222 Female infertility | Variable. One index sister conceived spontaneously and had a healthy child about 6 months after poor ovarian stimulation | PMIDs 29231814, 38948269 |
| Uterine hypoplasia | Imaging | HP:0000013 Hypoplasia of the uterus | Single patient | PMID 38948269 |
| Early menopause (in cancer-ascertained biallelic carriers) | Clinical sign | HP:0008209 | Adult | Catucci 2018 PMID 28837162 ("early menopause") |
| Increased chromosome breakage (spontaneous / MMC-induced) | Laboratory | HP:0040012 Chromosome breakage | Present in index sisters; in 2025 case 8/20 metaphases had >10 breaks after MMC | PMIDs 29231814, 40832744 |
| Cancer predisposition (breast, head and neck SCC, GI, gynecologic, hematologic, skin, lung) | Associated feature of the recessive syndrome | HP:0003002 Breast carcinoma; HP:0012288 Neoplasm of head and neck | Adult; not present in the index POI sisters | PMIDs 40642874, 34568721, 40832744 |
| Chemotherapy toxicity (neutropenia, sepsis) | Associated | HP:0001875 Neutropenia; "Abnormal response to chemotherapy" | Upon treatment | PMIDs 28837157, 40832744, 40642874 |

**Absent features.** These are useful for distinguishing POF15 from Fanconi anemia. The index patients had normal blood counts, skin pigmentation, skeleton, karyotype and FMR1 (PMID 29231814). FinnGen homozygotes showed no risk of bone marrow failure or physical FA features (PMID 40642874). Bogliolo et al. found no congenital malformations or FA-type hematologic findings (PMID 28837157).

**Quality-of-life impact.** I found no studies that measured quality of life in POF15 with EQ-5D, SF-36 or similar tools. By extrapolation from POI in general (not FANCM-specific), the main burdens are infertility, symptoms of estrogen deficiency, and long-term bone and cardiovascular risk. The added cancer risk and chemotherapy toxicity of the recessive FANCM syndrome are likely to dominate morbidity, but this has not been quantified.

## 4. Genetic and molecular information

**Causal gene.** FANCM (HGNC:23168; NCBI Gene 57697; Ensembl ENSG00000187790; UniProt Q8IYD8, 2,048 aa) ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/57697); [GeneCards](https://www.genecards.org/card/FANCM)). Sources give the cytoband as 14q21.2 (MGI/OMIM) or 14q21.3 (Wikipedia). The protein is a DEAH-box helicase/translocase with a degenerate C-terminal ERCC4-like nuclease domain that binds FAAP24.

**Reported biallelic variants with ovarian or gonadal phenotypes**

| Variant (HGVS) | Type | Zygosity / sex / phenotype | Ancestry | Source |
|---|---|---|---|---|
| c.5101C>T p.(Gln1701*), rs147021911, exon 20 | Nonsense; removes C-terminal nuclease/FAAP24-binding domains | Homozygous; 2 sisters with POI | Finnish | PMID 29231814 |
| c.5101C>T p.(Gln1701*) | Nonsense | Homozygous woman with TNBC at 35, oligomenorrhea at 37, postmenopausal FSH at 40 | Finnish | PMID 40832744 |
| c.5101C>T p.(Gln1701*) | Nonsense | Homozygous man with NOA | Estonian | Kasak et al. 2018, PMID 30075111 |
| c.5101C>T (76 homozygotes in FinnGen) | Nonsense | "High recessive risks of ovarian dysfunction" plus multiple cancers | Finnish | PMID 40642874 |
| c.1152_1155del p.(Leu386Valfs*10) | Frameshift | Homozygous woman with POI; an affected sister with ovarian insufficiency | Chinese, consanguineous | Wen et al. 2024, PMID 38948269 |
| c.1972C>T p.(Arg658*) + c.5494_5495delGA p.(Glu1832Serfs*19) | Nonsense + frameshift | Compound heterozygous; ovarian failure preceding HNSCC | — | Vellanki et al. 2021, PMID 34568721 |
| Novel FANCM variant (details not retrieved) | — | Biallelic, POI | Australian cohort | Jaillard et al. *Maturitas* 2020;141:9–19, doi:10.1016/j.maturitas.2020.06.004 |
| FANCM variants in a large POI cohort (n=375) | — | Study "confirmed the causal role of … FANCM" | Multi-ethnic | Heddar et al. *EBioMedicine* 2022;84:104246, PMID 36099812 |
| c.1491dupA p.(Gln498Thrfs*7) + c.4387-10A>G (splice) | Frameshift + splice | Compound heterozygous; male NOA/SCOS (shown for the allelic spectrum) | Estonian | PMID 30075111 |
| c.5791C>T p.(Arg1931*) | Nonsense (exon skipping) | Homozygous; male NOA; rare as a homozygote in FinnGen | Portuguese / Finnish | PMIDs 30075111, 40642874 |
| c.1946_1958del p.(Pro648Leufs*16) | Frameshift | Homozygous; male infertility | Pakistani | Yin et al. 2019, PMID 29895858 |

- **Allele frequency.** For c.5101C>T, ExAC gives an overall MAF of 0.0013 and a Finnish MAF of 0.0089, with one homozygote in ExAC (PMID 29231814, full text). In FinnGen there were 10,940 heterozygotes and 76 homozygotes among 500,348 participants (PMID 40642874). I did not query gnomAD v4 directly.
- **Classification.** ClinVar lists about 251 FANCM variants, mostly VUS ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/54862)). Genomics England PanelApp rates FANCM green on its POI panel; the search summary also reported a question-mark flag that I did not confirm directly ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/155/gene/FANCM/)). I did not retrieve a ClinGen gene–disease validity classification.
- **Origin and functional consequence.** All reported variants are germline. They act by loss of function: protein truncation, impaired FANCD2 monoubiquitination, and loss of nuclear localization for p.Leu386Valfs*10 (PMID 38948269).
- **Modifier genes.** None have been identified. The main known modifiers of the syndrome are variant position and sex (PMID 40818381).
- **Epigenetics.** No human data. In *C. elegans*, FNCM-1 is needed to maintain histone methylation (PMID 29588287; title only seen).
- **Chromosomal abnormalities.** The constitutional karyotype is normal (PMID 29231814). Chromosome breakage is increased in cells, both spontaneously and after crosslinker exposure (PMIDs 29231814, 40832744).

## 5. Environmental information

- **Environmental or toxic factors.** No disease-causing exposures are known. Crosslinking agents such as MMC, DEB, cisplatin-class drugs and alkylators produce exaggerated cellular and clinical toxicity (PMIDs 29231814, 28837157, 40642874).
- **Lifestyle.** No FANCM-specific data were found.
- **Infectious agents.** Not applicable.

## 6. Mechanism and pathophysiology

**Causal chain**

1. Biallelic germline truncating or frameshift variants in FANCM (e.g., p.Gln1701*) **lead to** absent or truncated FANCM that lacks key domains: the C-terminal FAAP24 and nuclease-like domains for p.Gln1701*, or most of the protein for N-terminal variants (PMID 29231814; 38948269).
2. Loss of FANCM **results in** failure to recognize and remodel stalled replication forks and ICL-containing DNA. Cells show **impaired FANCD2 monoubiquitination** and MMC hypersensitivity, and adding back wild-type FANCM reverses both (PMID 29231814). This was demonstrated in patient lymphoblasts.
3. **Branch A, germ cells in development (mitotic stage):** Replication-associated DNA repair fails in proliferating primordial germ cells (PGCs). This **leads to** ATM–p53–p21 activation and reduced PGC proliferation, not apoptosis, which **results in** fewer germ cells at birth in both sexes. This was demonstrated in *Fancm* mutant mice (Luo et al. *PLoS Genet* 2014, PMID 25010009). In humans it is inferred.
4. **Branch B, meiosis:** FANCM is expressed in human fetal oogonia and concentrates along pachytene chromosomes (PMID 29231814). It acts as an anti-crossover factor. In mice, loss of *Fancm* **leads to** increased meiotic crossovers and "heavily perturbed" gametogenesis (Tsui et al. *Cell Genom* 2023, PMID 37601968). Fouquet et al. propose that defective meiotic recombination in fetal oocytes **leads to** oocyte loss. That step is inferred in humans.
5. Steps 3 and 4 together **result in** a smaller primordial follicle pool established before birth. *Fancm*-deficient mice show "hypogonadism" and fewer ovarian follicles (Bakker et al. *Hum Mol Genet* 2009, PMID 19561169).
6. A smaller follicle pool **leads to** early exhaustion of follicles after puberty. Low AMH and few or absent antral follicles appear first, then rising FSH/LH and falling estradiol (PMID 29231814).
7. Follicle exhaustion **results in** irregular cycles, oligo- or amenorrhea, hot flushes, infertility and clinical POI in the 20s to 30s.
8. **Parallel somatic branch:** Genomic instability in somatic cells **leads to** chromosome fragility, cancer predisposition and chemotherapy toxicity (PMIDs 40642874, 40818381). These are not part of the ovarian chain, but they share step 2.

**Pathway and process detail**
- **Molecular pathways:** Fanconi anemia pathway (KEGG hsa03460); Reactome "Fanconi Anemia Pathway" (R-HSA-6783310); homologous recombination; meiotic crossover control.
- **Suggested GO terms:**
  - interstrand cross-link repair (GO:0036297)
  - replication fork processing (GO:0031297)
  - negative regulation of reciprocal meiotic recombination / meiotic crossover (GO:0045128)
  - oogenesis (GO:0048477)
  - primordial germ cell proliferation-related terms
  - ovarian follicle development (GO:0001541)
  - FANCM-MHF complex (GO:0071821)
  - Fanconi anaemia nuclear complex (GO:0043240)
  - nucleus (GO:0005634)
- **Protein dysfunction:** Loss of function through truncation. In vitro, p.Leu386Valfs*10 loses nuclear localization (PMID 38948269). No gain-of-function or dominant-negative effect has been shown.
- **Suggested cell types (CL):** primordial germ cell (CL:0000670); oogonial cell (CL:0000024); oocyte (CL:0000023); primordial / granulosa follicle cells (CL:0000501 granulosa cell, affected secondarily); in males, spermatogonium (CL:0000020).
- **Metabolic, immune and epigenetic changes:** None specific have been reported. There is no evidence of autoimmune ovarian involvement.
- **Molecular profiling, single-cell data and functional screens:** No POF15-specific transcriptomic, proteomic or single-cell datasets were found.

## 7. Anatomical structures

- **Primary organ:** ovary (UBERON:0000992), within the female reproductive and endocrine systems. Effects include small ovaries and a depleted ovarian follicle pool (UBERON:0001305 ovarian follicle).
- **Secondary:** uterus (UBERON:0000995), where hypoplasia was seen in one case (PMID 38948269) and may be secondary to estrogen deficiency. In biallelic carriers, cancer affects the breast (UBERON:0000310), head and neck mucosa, GI tract and other sites (PMID 40642874). In males, the testis is affected (UBERON:0000473), with Sertoli cell-only syndrome (PMIDs 30075111, 34976027).
- **Cells:** germ-line cells (oogonia, oocytes) are the primary target. Somatic follicle cells are lost secondarily.
- **Subcellular:** nucleus and chromatin; pachytene chromosome axes (GO:0000794 condensed nuclear chromosome) (PMID 29231814).
- **Laterality:** both ovaries are affected (PMID 29231814, ultrasound).

## 8. Temporal development

- **Onset.** The underlying lesion is probably established before birth through reduced fetal germ cells, based on mouse data and fetal expression. It is inferred, not shown in humans. Clinical onset is in adolescence or young adulthood. Menarche was normal at 12 years, cycles were irregular from menarche, and POI was diagnosed at 22–24 years (PMID 29231814). The pattern is chronic and insidious.
- **Progression.** It moves from diminished ovarian reserve to "incipient POI" to established POI. The proband's FSH rose from 41 to 120 IU/L over 2 years (PMID 29231814). There is no formal staging.
- **Remission.** None is expected. Fertility can be intermittent: one sister conceived spontaneously after a failed stimulation (PMID 29231814).
- **Critical window.** The years between menarche and follicle exhaustion are the window for fertility preservation, which is not studied for FANCM specifically. For carriers who need cancer treatment, the time before gonadotoxic therapy is another window.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (OMIM #618096).
- **Prevalence:** unknown. POI in general affects about 1–3.7% of women under 40 (Heddar 2022, PMID 36099812). FANCM accounts for a small fraction; no exact share was retrieved for that cohort.
- **Penetrance and expressivity:** The gonadal phenotype appears highly penetrant ("infertility is always observed," PMID 40818381). Expressivity varies: from incipient POI with a spontaneous pregnancy to established POI, and from non-syndromic disease to a cancer-predisposition syndrome. No genetic anticipation or germline mosaicism has been reported.
- **Founder effect:** c.5101C>T is Finnish-enriched, with a Finnish MAF of 0.0089 versus 0.0013 overall (PMID 29231814). It is also found in Estonia (PMID 30075111). In Finland, about 1 in 46 people carries it (10,940/500,348 in FinnGen, PMID 40642874), and 76 homozygotes were identified.
- **Consanguinity:** present in the index Finnish and Chinese families (PMIDs 29231814, 38948269).
- **Sex:** only women have the ovarian phenotype. Men with the same genotypes have azoospermia or oligoasthenospermia (SPGF28).
- **Geography:** reported in Finland, China, Australia, a French-referral multi-ethnic cohort, the USA, Estonia, Portugal and Pakistan.

## 10. Diagnostics

- **Laboratory tests:** FSH (more than 25 IU/L on two occasions, per ESHRE POI criteria; the guideline was not retrieved here), LH, estradiol, AMH, and prolactin and TSH to exclude other causes. These were the tests used in the index family (PMID 29231814).
- **Imaging:** pelvic ultrasound showing small ovaries and few or no follicles.
- **Recommended exclusions:** karyotype (Turner syndrome and X abnormalities) and FMR1 premutation testing. Both were normal in the index cases (PMID 29231814).
- **Genetic testing:** WES or POI multigene panels that include FANCM are the most practical approach. Heddar 2022 used WES and targeted NGS with ACMG classification in 375 patients (PMID 36099812), and Ke/Qin 2023 sequenced the exomes of 1,030 POI patients (*Nat Med* 29:483–492; [PMC9941050](https://pmc.ncbi.nlm.nih.gov/articles/PMC9941050)). I did not confirm FANCM-specific findings in that study. FANCM is on the Genomics England POI panel. Single-variant testing for c.5101C>T is reasonable in women of Finnish or Estonian ancestry. CMA, FISH, mtDNA testing and repeat-expansion testing have no specific role apart from FMR1.
- **Functional support:** chromosome breakage tests with MMC or DEB and FANCD2 monoubiquitination assays can support pathogenicity (PMIDs 29231814, 40832744). Results vary, and one carrier showed no DEB sensitivity (PMID 34568721).
- **Differential diagnosis:**
  - Turner syndrome and X-chromosome abnormalities
  - FMR1 premutation (POF1)
  - autoimmune or adrenal-autoimmune POI
  - iatrogenic POI
  - other DNA-repair and meiosis POI genes (BRCA2, MCM8/9, HFM1, STAG3, MSH4, SPIDR, HROB, HELQ, etc.; PMID 36099812)
  - classic Fanconi anemia, which is distinguished by bone marrow failure, congenital anomalies and pancytopenia, all absent in FANCM carriers (PMIDs 28837157, 28837162, 40642874)
- **Screening:** No newborn screening. Cascade testing of siblings is reasonable. A sister in the Wen family was also affected (PMID 38948269).

## 11. Outcome and prognosis

- **Survival:** No data specific to POF15. Life expectancy in non-syndromic patients is not documented. In biallelic carriers, survival is mainly limited by cancer risk: homozygous c.5101C>T carriers had high risks of breast, head and neck, GI, gynecological, hematologic, skin and lung cancer (PMID 40642874).
- **Morbidity:** infertility, consequences of estrogen deficiency, and severe chemotherapy toxicity such as neutropenic sepsis (PMID 40832744).
- **Recovery:** POI is generally irreversible, although spontaneous conception can occasionally happen (PMID 29231814).
- **Prognostic factors:** variant position (N-terminal truncations are more severe) and sex (PMIDs 40818381, 40832744).
- **Prognostic biomarkers:** AMH and FSH trajectories (PMID 29231814). No validated prognostic biomarker exists.

## 12. Treatment

No disease-specific therapy exists. Management follows general POI care, with added cancer-related precautions.

- **Hormone replacement therapy** (estrogen–progestin; NCIT "Hormone Replacement Therapy," C15445). This was started in the proband after failed stimulation (PMID 29231814).
- **Ovarian stimulation and ART** (NCIT "Assisted Reproductive Technology"). Response was absent or poor in the index sisters (PMID 29231814). Oocyte donation is the realistic route to pregnancy; I found no FANCM-specific evidence on it.
- **Fertility preservation** (oocyte or ovarian tissue cryopreservation). This is plausible for diagnosed young women with remaining reserve, but there are no FANCM-specific data.
- **Pharmacogenomics.** The most important point: biallelic carriers have severe toxicity from crosslinking and genotoxic chemotherapy. Bogliolo et al. advise caution with chemotherapy and radiation (PMID 28837157; [ScienceDaily summary](https://www.sciencedaily.com/releases/2017/09/170922091422.htm)). FinnGen reported hematologic side effects after cancer treatment (PMID 40642874). No CPIC or PharmGKB guideline exists.
- **Gene, cell and RNA therapies:** none. No clinical trials specific to FANCM-POI were identified; I did not query ClinicalTrials.gov directly because the tool was unavailable.
- **Supportive care:** bone health and cardiovascular risk management, and psychological support (general POI practice, not FANCM-specific evidence).

## 13. Prevention

- **Primary prevention:** carrier testing and genetic counseling for families, especially those of Finnish or Estonian ancestry and consanguineous couples. Preimplantation genetic testing (PGT-M) or prenatal testing is possible once the familial variants are known.
- **Secondary prevention:** early AMH and FSH monitoring and timely family planning or fertility preservation in sisters who carry two variants (inferred).
- **Tertiary prevention:** HRT, and cancer surveillance that takes the recessive FANCM cancer syndrome into account, such as breast and head and neck surveillance (PMID 40642874). Avoid unnecessary genotoxic exposures, and adjust chemotherapy doses if cancer develops.
- **Vaccination and public health measures:** not applicable.

## 14. Other species and natural disease

- I found no naturally occurring FANCM-related ovarian disease in OMIA (not queried directly).
- **Orthologs:** mouse *Fancm* (MGI:2442306, from the [MGI accession](https://www.informatics.jax.org/accession/MGI:2442306)), *C. elegans* fncm-1, *Drosophila* FANCM, *S. pombe* Fml1, *S. cerevisiae* Mph1, *Arabidopsis* FANCM.
- **Conserved function:** FANCM's role in limiting meiotic crossovers is conserved from yeast and plants to mammals:
  - *Arabidopsis*: "FANCM limits meiotic crossovers," PMID 22723424
  - rice: PMID 37632767
  - wheat: PMID 35752733
  - *Brassica*: PMID 29628933
  - yeast Mph1: PMID 32386601
  - mouse: PMID 37601968
- **Zoonotic potential:** not applicable.

## 15. Model organisms

| Model | Phenotype relevant to POF15 | Source |
|---|---|---|
| Mouse *Fancm*^Δ2/Δ2 (exon 2 deletion) | "FANCM deficiency caused hypogonadism in mice"; fewer female mice than expected; reduced ovarian follicles | Bakker et al. 2009, PMID 19561169 |
| Mouse *Fancm* mutant (Schimenti lab) | Reduced PGC proliferation (not apoptosis) through ATM–p53–p21, causing fewer germ cells in neonates of both sexes | Luo et al. 2014, PMID 25010009 |
| Mouse *Fancm* loss-of-function | More meiotic crossovers; "Gametogenesis is heavily perturbed … consistent with the reproductive defects reported in humans"; both sexes still fertile | Tsui et al. 2023, PMID 37601968 |
| Mouse male model of human p.P648Lfs*16 | Germ cell loss in 50.2% of seminiferous tubules | Yin et al. 2019, PMID 29895858 |
| Human lymphoblastoid cells from patients ± FANCM cDNA | MMC hypersensitivity and loss of FANCD2-Ub, rescued by adding FANCM | PMID 29231814 |
| *C. elegans*, *Drosophila*, yeast, plants | Mechanism of meiotic and mitotic crossover control | PMIDs 25205745, 22723424, 32386601 |

- **Recapitulation:** The mouse models reproduce reduced germ cells and follicles (hypogonadism). They also show that FANCM's two roles, in germ cell maintenance and in limiting crossovers, can be separated (PMID 37601968).
- **Limitations:** Mice remain fertile and do not show a clear human-like premature cessation of ovarian function. The rodent ovarian reserve and its timeline differ from humans.
- **Resources:** MGI, IMPC, IMSR.

---

## Evidence gaps

- POF15 rests on a handful of women: the 2 index sisters, the Wen 2024 family, single cases from Jaillard 2020 and Heddar 2022, and cancer-ascertained women with ovarian dysfunction. FinnGen gave risk estimates but no POI frequency in its abstract.
- Not retrieved: ClinGen validity curation, gnomAD v4 frequencies, Orphanet or MeSH entries specific to this entity, quality-of-life data and clinical trials.
- I relied on abstracts or search snippets for Jaillard 2020, Heddar 2022 (PMID 36099812), Ke/Qin 2023 and Vellanki 2021. Their FANCM-specific details should be verified against the full texts.

## Key references

- **Fouquet B, et al.** *eLife* 2017;6:e30490. PMID 29231814. https://elifesciences.org/articles/30490
- **Kasak L, et al.** *Am J Hum Genet* 2018;103:200–212. PMID 30075111. https://pmc.ncbi.nlm.nih.gov/articles/PMC6080835
- **Catucci I, et al.** *Genet Med* 2018;20:452–457. PMID 28837162.
- **Bogliolo M, et al.** *Genet Med* 2018;20:458–463. PMID 28837157. https://www.nature.com/articles/gim2017124
- **Yin H, et al.** *Genet Med* 2019;21:62–70. PMID 29895858.
- **Jaillard S, et al.** *Maturitas* 2020;141:9–19. doi:10.1016/j.maturitas.2020.06.004. https://hal.archives-ouvertes.fr/hal-02931925
- **Vellanki PJ, et al.** *JCO Precis Oncol* 2021;5. PMID 34568721. https://pmc.ncbi.nlm.nih.gov/articles/PMC8457871
- **Zhang Y, et al.** *Front Genet* 2021;12:799886. PMID 34976027.
- **Heddar A, et al.** *EBioMedicine* 2022;84:104246. PMID 36099812. https://pmc.ncbi.nlm.nih.gov/articles/PMC9475279
- **Ke H / Qin Y, et al.** *Nat Med* 2023;29:483–492. https://pmc.ncbi.nlm.nih.gov/articles/PMC9941050
- **Tsui V, et al.** *Cell Genom* 2023;3:100349. PMID 37601968. https://pmc.ncbi.nlm.nih.gov/articles/PMC10435384
- **Wen X, et al.** *Sichuan Da Xue Xue Bao Yi Xue Ban* 2024;55:559–565. PMID 38948269.
- **Nynäs E, et al.** *Genet Med* 2025;27:101521. PMID 40642874.
- **Sulkava S, et al.** *Cancer Rep* 2025;8:e70283. PMID 40832744. https://pmc.ncbi.nlm.nih.gov/articles/PMC12365610/
- **Figlioli G, et al.** *Mutat Res Rev Mutat Res* 2025;796:108559. PMID 40818381.
- **Bakker ST, et al.** *Hum Mol Genet* 2009;18:3484–3495. PMID 19561169.
- **Luo Y, et al.** *PLoS Genet* 2014;10:e1004471. PMID 25010009. https://pmc.ncbi.nlm.nih.gov/articles/PMC4091704

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 30 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 30 |
| On topic | 19 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:40832744` *(abstract only)*: "could not be confirmed because of the confounding effect of chemotherapy on fertility"
  - closest text in source: "BACKGROUND: Biallelic FANCM variants are linked to a Fanconi anemia-like cancer predisposition syndrome, which includes early onset breast cancer, chemotherapy toxicity, and chromosome fragility"
- `PMC:PMC12365610` *(abstract only)*: "could not be confirmed because of the confounding effect of chemotherapy on fertility"
  - closest text in source: "BACKGROUND: Biallelic FANCM variants are linked to a Fanconi anemia-like cancer predisposition syndrome, which includes early onset breast cancer, chemotherapy toxicity, and chromosome fragility"
- `PMID:40832744` *(abstract only)*: "more detrimental effect than the C-terminal LoF variants"
  - closest text in source: "However, the published results have been inconsistent, and the risks and the functional effects associated with the variants also vary depending on the position in the gene, with N-terminal truncating variants having a stronger effect"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 41 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 13 |
| Terms named correctly | 7 |
| Terms named as a **different** term | 4 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0054862` (2 mentions) - the report calls it "MONDO"; MONDO calls it **premature ovarian failure 15**
- `HP:0008209` (2 mentions) - the report calls it "Clinical sign"; HP calls it **Premature ovarian insufficiency**
- `HP:0000869` (1 mention) - the report calls it "Symptom"; HP calls it **Secondary amenorrhea**
- `HP:0000786` (1 mention) - the report calls it "Symptom"; HP calls it **Primary amenorrhea**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0000992` (1 mention) - the report calls it "Primary organ:** ovary"; UBERON calls it **ovary**, and lists "animal ovary" among its other names
- `UBERON:0000995` (1 mention) - the report calls it "Secondary:** uterus"; UBERON calls it **uterus**

### Terms whose obsolescence could not be checked

2 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0054862` (2 mentions)
- `UBERON:0000473` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `MGI`.