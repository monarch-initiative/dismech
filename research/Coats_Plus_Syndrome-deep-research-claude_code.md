---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5
cached: false
start_time: '2026-12-04T21:23:24.779009'
end_time: '2026-12-04T21:32:08.107869'
duration_seconds: 523.33
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Coats Plus Syndrome
  mondo_id: MONDO:0012815
  category: Mendelian
  causal_genes: CTC1, STN1, POT1
  omim_id: not recorded
  synonyms: CRMCC; cerebroretinal microangiopathy with calcfications and cysts; cerebroretinal
    microangiopathy with calcifications and cysts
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
  - claude-fable-5-2
  - claude-haiku-5-5
  web_search_requests: 8
  num_turns: 32
  total_cost_usd: 3.47621181
  session_id: 7c2e4cb8-15af-4a73-aa16-ba0781c0d1c9
  stop_reason: end_turn
  permission_denials: 10
  denied_tools:
  - Bash
  - Write
  tool_calls: 126
  retrieval_calls: 116
  assistant_text_blocks: 2
citation_count: 7
reference_validation:
  total_references: 59
  verified: 59
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 12
  quotes_valid: 8
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:42196799
  - PMID:16943371
  - PMID:39332705
  - PMID:22267198
  relevance_assessed: 59
  on_topic: 46
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 113
  verified: 105
  not_found: 0
  obsolete: 0
  unverifiable: 8
  confabulation_rate: 0.0
  labels_checked: 11
  labels_matching: 5
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0012815
    reported_labels:
    - if available
    - Coats plus syndrome, also called CRMCC
    ontology_label: Coats plus syndrome
  - term_id: UBERON:0000945
    reported_labels:
    - Gut and liver sites:** stomach
    ontology_label: stomach
  - term_id: NCIT:C264
    reported_labels:
    - Supportive, by general practice
    ontology_label: Anticonvulsant Agent
  labels_variant: 3
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Coats Plus Syndrome
- **MONDO ID:** MONDO:0012815 (if available)
- **Causal gene(s):** CTC1, STN1, POT1
- **OMIM:** not recorded
- **Synonyms:** CRMCC; cerebroretinal microangiopathy with calcfications and cysts; cerebroretinal microangiopathy with calcifications and cysts
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Coats Plus Syndrome** covering all of the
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

Still gathering sources: PubMed abstracts are coming back through fetch agents; now pulling the detailed abstract content in parallel batches, then I'll write the report.

Research is complete; writing the report now.

# Coats Plus Syndrome (MONDO:0012815): Disease Characteristics Report

**Scope and method.** I researched the disease as defined by MONDO:0012815 (Coats plus syndrome, also called CRMCC) with causal genes CTC1, STN1 and POT1. Sources were retrieved in this session from PubMed (E-utilities), the HPO, Monarch, ClinGen, HGNC, ClinicalTrials.gov and OLS APIs, MedlinePlus, and web search.

Three limits apply to everything below:
- **Quotes are short excerpts.** The retrieval tool capped verbatim text at about 120 characters, so quotes are abstract excerpts relayed by a fetch tool. Confirm each against PubMed before using it as an exact-match evidence snippet.
- **Three sources could not be read.** GeneReviews (NBK22301) and Orphanet returned bot-check pages, and OMIM was seen only through search snippets and mirrors.
- **Nothing is filled from memory.** Where I could not retrieve something, the section says so.

---

## 1. Disease Information

**Overview.** Coats plus syndrome is an autosomal recessive, multisystem telomere biology disorder. It is caused most often by biallelic variants in **CTC1**, less often in **STN1**, and in one reported sibship by a homozygous **POT1** variant. Monarch describes it as "a pleiotropic multisystem disorder characterized by retinal telangiectasia and exudates, intracranial calcification with leukoencephalopathy and brain cysts, osteopenia with predisposition to fractures, bone marrow suppression, gastrointestinal bleeding and portal hypertension" ([Monarch MONDO:0012815](https://api.monarchinitiative.org/v3/api/entity/MONDO:0012815)).

**Identifiers** (from the Monarch record, [HPO annotation API](https://ontology.jax.org/api/network/annotation/OMIM:612199) and [HGNC](https://rest.genenames.org/fetch/symbol/CTC1)):

| Resource | Identifier |
|---|---|
| MONDO (parent) | MONDO:0012815, Coats plus syndrome |
| MONDO (gene-specific children) | MONDO:0024564 (CRMCC1, CTC1); MONDO:0015026 (CRMCC2, STN1); MONDO:0957264 (CRMCC3, POT1) |
| MONDO (parents) | MONDO:0100137 telomere syndrome; MONDO:0020247 congenital vitreoretinal dysplasia |
| OMIM | Phenotypic series PS612199; CRMCC1 #612199; CRMCC2 #617341; CRMCC3 #620368 |
| Orphanet | ORPHA:313838 |
| MeSH | C567401 |
| UMLS / MedGen | C2677299 / 383079 |
| GARD | 0017412 |
| SNOMED CT | 711482008 |
| ICD-9 | 348.89 |
| ICD-10 / ICD-11 | Not retrieved (absent from the Monarch record; Orphanet unreadable) |

- OMIM reportedly flags the POT1 form (CRMCC3) as provisional ("?"). This comes from a search summary of an OMIM mirror and should be checked at omim.org.

**Synonyms.** CRMCC; cerebroretinal microangiopathy with calcifications and cysts; Coats' plus. Monarch carries the misspelled exact synonym "calcfications".

**Nosology.** Coats plus was formerly lumped with leukoencephalopathy with calcifications and cysts (LCC, Labrune syndrome) under "CRMCC" (Briggs 2008, PMID:18076099; Linnankivi 2006, PMID:16943371). The two are now separate:
- LCC is "a purely neurological disorder distinguished genetically by the absence of" CTC1 mutations (Livingston 2014, PMID:24407470).
- LCC is caused by SNORD118 variants (Jenkinson 2016, PMID:27571260; Crow 2021, PMID:33029936).

**Data provenance.** All knowledge is aggregated from case reports, small series and disease-level resources. No EHR-scale or registry data were found. A 2026 report counted "29 cases in 15 English-language reports" (Foley, PMID:42196799).

---

## 2. Etiology

**Causal factors.** The disease is purely genetic (germline, biallelic).

| Gene | Key finding | Source |
|---|---|---|
| CTC1 | Variants found in nine of ten exome-sequenced families; quote: "shortened telomeres in three individuals with Coats plus" | Anderson 2012, PMID:22267198 |
| CTC1 | Compound heterozygous variants found independently by exome sequencing | Polvi 2012, PMID:22387016 |
| STN1 | Two patients with "distinct, novel mutations in STN1, a member of the human CTC1-STN1-TEN1 (CST) complex" | Simon 2016, PMID:27432940 |
| POT1 | "We identified a homozygous POT1 S322L substitution (POT1(CP)) in two siblings with CP." | Takai 2016, PMID:27013236 |
| POLA2 (emerging, phenotypically overlapping) | Biallelic variants in five individuals from two families: "Our results suggest POLA2 as a novel autosomal recessive gene for a TBD with Coats plus features." | Kvarnung 2025, PMID:39616267 |
| POLA2 | An adult described as "the sixth reported case" | Serber 2026, PMID:42971757 |

**Genetic risk factors**
- Biallelic inheritance and parental consanguinity are the main risks. Consanguineous families are reported for STN1 (Pakistani families, per the OMIM summary) and CTC1 (PMID:41554616, PMID:41575730).
- Heterozygous CTC1 carriers are described as unaffected. Rare heterozygous deleterious CTC1 variants were nonetheless found in acquired bone marrow failure, and "some of the inherited CTC1 variants may represent predisposition factors" (Shen 2019, PMID:30891747).

**Environmental risk factors, protective factors, gene–environment interactions.** None are established. In vitro only:
- CTC1-mutant cells are hypersensitive to replication stress (PMID:29481669).
- Patient iPSCs show "increased radiation sensitivity" (PMID:36011306).

These findings suggest, but do not prove, that genotoxic exposures could aggravate disease.

---

## 3. Phenotypes

HPO IDs below are copied from the HPO annotations for OMIM:612199, 617341 and 620368. Frequencies are the HPO-curated counts, drawn mainly from PMID:22267198 (CTC1), PMID:27432940 (STN1) and PMID:27013236 (POT1).

| Phenotype (HPO) | Type | Frequency | Onset / course |
|---|---|---|---|
| Cerebral calcification (HP:0002514) | Imaging sign | 12/12 CTC1; 2/2 POT1 | Infancy–childhood; progressive |
| Leukoencephalopathy (HP:0002352); Leukodystrophy (HP:0002415) | Imaging sign | 12/12 CTC1; 2/2 POT1 | Progressive, often asymmetric |
| Parenchymal brain cysts (HPO ID not retrieved) | Imaging sign | 5/13 in the Finnish series (PMID:16943371) | Later, progressive |
| Retinal telangiectasia (HP:0007763); Retinal exudate (HP:0001147); Serous retinal detachment (HP:0012231); Blindness (HP:0000618); Optic atrophy (HP:0000648) | Ocular signs | Retinal telangiectasias/angiomas in 11/13 (PMID:16943371); exudate 2/2 POT1 | Infancy–childhood; bilateral; progressive |
| Intrauterine growth retardation (HP:0001511); Postnatal growth retardation (HP:0008897); Short stature (HP:0004322) | Growth | 11/12 CTC1; 2/2 STN1; 2/2 POT1 | Prenatal onset |
| Pathologic fracture (HP:0002756); Osteopenia (HP:0000938); Osteoporosis (HP:0000939); Metaphyseal sclerosis (HP:0004979); Short femoral neck (HP:0100864); Genu valgum (HP:0002857); Scoliosis (HP:0002650) | Skeletal | Fractures 8/12 CTC1; osteopenia 2/2 STN1 | Childhood; poor healing |
| Gastrointestinal telangiectasia (HP:0002604); Gastrointestinal hemorrhage (HP:0002239); Intestinal bleeding (HP:0002584) | GI sign/symptom | 6/13 CTC1; 2/2 STN1; 1/2 POT1 | Childhood–adolescence; recurrent; life-threatening |
| Portal hypertension (HP:0001409); Esophageal varix (HP:0002040); Hepatic fibrosis (HP:0001395) | Hepatic | 2/2 STN1 | Later childhood |
| Anemia (HP:0001903); Thrombocytopenia (HP:0001873); Bone marrow hypocellularity (HP:0005528); Pancytopenia (HP:0001876) | Laboratory | Anemia 5/13; marrow hypocellularity "Occasional" (CTC1), 2/2 STN1 | Variable |
| Seizure (HP:0001250); Spasticity (HP:0001257); Dystonia (HP:0001332); Ataxia (HP:0001251); Tremor (HP:0001337); Hemiplegia (HP:0002301); Dysarthria (HP:0001260); Mental deterioration (HP:0001268); Motor regression (HP:0033044) | Neurological | All 13 Finnish patients had neurologic symptoms (PMID:16943371) | Progressive |
| Premature graying of hair (HP:0002216); Sparse hair (HP:0008070); Fine hair (HP:0002213); Nail dystrophy (HP:0008404); Thin skin (HP:0000963); Oral leukoplakia (HP:0002745) | Integument | Graying 3/12; nail dystrophy 5/13; fine hair 2/13; leukoplakia occasional | Childhood onward |
| Pulmonary fibrosis (HP:0002206) | Respiratory | 1/13 | Late |
| Abnormally low T cell receptor excision circle level (HP:0031545) | Laboratory | 2/2 STN1 | — |

**Additional reported features without retrieved HPO IDs**

| Feature | Source |
|---|---|
| Gastric antral vascular ectasia ("watermelon stomach") | PMID:21373254, PMID:25843205 |
| Primary ovarian failure | PMID:34706368 |
| Vitreous hemorrhage / tractional retinal detachment | PMID:33034244 |
| Hepatopulmonary syndrome | PMID:40973993 |
| Thrombotic microangiopathy–associated kidney disease and subcutaneous dystrophic calcifications (adult) | PMID:42613580 |
| Tumefactive brain lesion | PMID:40953348, PMID:42196799 |
| Café-au-lait spots | [MedlinePlus](https://medlineplus.gov/genetics/condition/coats-plus-syndrome/) |

**Ophthalmic imaging detail.** Two series of pediatric telomere biology disorders (7 patients each, 5 with CTC1) used widefield fluorescein angiography and OCT angiography (PMID:39332705, PMID:40139649):
- Incomplete peripheral vascularization in 100% of eyes.
- Aneurysmal dilatation in 85.7%.
- Capillary dropout in 71.4%.
- Neovascularization in 64.3%.
- Macular microvascular abnormality on OCT angiography in all 13 eyes.

**Quality of life.** No instrument-based (EQ-5D, SF-36, PROMIS) data were found. Morbidity is inferred from the case literature: visual loss or blindness, progressive motor and cognitive disability, fragility fractures, and transfusion dependence. One series concluded that the bleeding causes significant morbidity (PMID:32971146).

---

## 4. Genetic / Molecular Information

**Genes** ([HGNC REST](https://rest.genenames.org/fetch/symbol/STN1)):

| Gene | HGNC | Locus | OMIM gene | NCBI Gene | UniProt | Aliases |
|---|---|---|---|---|---|---|
| CTC1 | HGNC:26169 | 17p13.1 | 613129 | 80169 | Q2NKJ3 | C17orf68, AAF132 |
| STN1 | HGNC:26200 | 10q24.33 | 613128 | 79991 | Q9H668 | OBFC1 |
| POT1 | HGNC:17284 | 7q31.33 | 606478 | 25913 | Q9NUX5 | hPot1 |

**Gene–disease validity.** ClinGen's Leukodystrophy and Leukoencephalopathy expert panel classifies CTC1–CRMCC1 (autosomal recessive) as **Definitive**, dated 02/02/2026 ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:26169)). STN1 and POT1 curations were not retrieved.

**CTC1 variant spectrum**
- Polvi 2012 (PMID:22387016) found 11 mutations: four missense, one nonsense, two in-frame deletions and four frameshift deletions.
- The typical genotype is one hypomorphic allele (missense or in-frame) in trans with a truncating allele: "No individuals with two frameshift or nonsense mutations were identified".
- The inferred mechanism is partial loss of function, with complete loss presumed lethal. This matches the lethality of Ctc1-null mice (PMID:22531781).
- A later patient with two truncating-type variants retained some normally spliced transcript (PMID:34706368).

**Specific variants retrieved**

| Gene | Variant(s) | Note | PMID |
|---|---|---|---|
| CTC1 | c.775G>A p.(Val259Met) | Recurrent; homozygous and compound heterozygous | 41554616, 29111009, 23220793 |
| CTC1 | c.2954_2956del p.(Cys985del) | Homozygous in an adult-onset case | 40953348, 33034244 |
| CTC1 | c.724_727del p.(Lys242Leufs*41); c.1617+5G>T | Compound heterozygous | 34706368 |
| CTC1 | c.2959C>T p.(Arg987Trp); c.322C>T p.(Arg108*) | Progeroid phenotype with fractures | 30393977 |
| CTC1 | c.1451A>C p.(His484Pro) | Homozygous | 25928698 |
| CTC1 | c.2066A>G p.(Tyr689Cys) | Novel missense | 29111009 |
| CTC1 | c.33+1G>T; c.1213delG | Splice; frameshift | 33034244, 23220793 |
| CTC1 | c.787G>A p.(Val263Met); c.2930C>G p.(Ser977Cys) | Classified VUS by the authors | 40555664 |
| CTC1 | L1142H | Functionally modelled | 29774655 |
| STN1 | R135T; D157Y | Homozygous (per OMIM summary) | 27432940 |
| STN1 | c.397C>T p.(Arg133*); c.985G>C p.(Ala329Pro) | Compound heterozygous | 32627942 |
| STN1 | c.894dup p.(Asp299Argfs*58); c.707T>C p.(Leu236Pro) | Compound heterozygous | 34110109 |
| STN1 | c.470A>T | Biallelic; adult-onset | 41387117 |
| POT1 | p.Ser322Leu | Homozygous | 27013236 |

- A 2024 study reported novel POT1 variants in dyskeratosis congenita-like families (PMID:39198715).

**ClinVar counts** (E-utilities query this session): 174 pathogenic/likely pathogenic records for CTC1 and 21 for STN1.

**Population allele frequencies.** gnomAD was not queried, so no figures are given. Individual reports describe novel variants as absent from ExAC, 1000 Genomes and gnomAD (PMID:32627942).

**Origin.** All variants are germline; no somatic or mosaic disease is described.

**Functional consequences (in vitro)**
- CTC1 frameshift alleles yield "truncated or unstable protein products" that cannot assemble CST. Missense alleles still form CST but destabilize STN1 and reduce Polα interaction (Gu 2013, PMID:23869908).
- CTC1 mutations variously disrupt CST formation, Polα-primase binding, ssDNA binding, or nuclear and telomere localization (Chen 2013, PMID:24115768).
- POT1 S322L is a separation-of-function allele: it is expressed normally and still represses ATR, but is defective in C-strand maintenance and telomerase control (PMID:27013236).

**Modifier genes.** None are established. Reported co-occurring variants are anecdotal: NDP (PMID:23220793), and HES7 and TEK (PMID:25928698).

**Epigenetic information and chromosomal abnormalities.** No disease-specific epigenetic data were found. No constitutional chromosomal abnormalities are reported. Cellular chromosomal instability includes fused chromosomes, fragmentation, and dicentrics after irradiation (PMID:23869908, PMID:29481669, PMID:36011306).

---

## 5. Environmental Information

No environmental, lifestyle or infectious cause is known.

- Intracranial calcification can masquerade as congenital TORCH infection (PMID:41554616).
- The radiosensitivity and replication-stress sensitivity noted in section 2 is cell-based only (PMID:36011306, PMID:29481669).

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Initiating lesion.** Biallelic hypomorphic variants in CTC1 or STN1 (CST complex), or homozygous POT1 S322L, **lead to** reduced function of the POT1–CST–Polα/primase axis. *(Demonstrated: human genetics; PMID:22267198, 27432940, 27013236.)*
2. **Failed recruitment and activation.** Mutations disrupt CST assembly, ssDNA binding, or the interface with Polα/primase and POT1/TPP1. This **results in** failed recruitment or activation of Polα/primase at telomere ends. Coats plus residues map to these interfaces in cryo-EM structures. *(Demonstrated in vitro and structurally; PMID:24115768, 35578024, 38838667.)*
3. **Branch A — C-strand fill-in failure.** Defective fill-in after telomerase extension **leads to** extended 3′ G-overhangs, loss of leading-end telomeres and "stochastic" telomere truncations. *(Demonstrated in cells; PMID:27013236, 28334750, 29774655.)*
4. **Branch B — telomere replication defect.** Impaired restart of stalled forks in telomeric duplex DNA **results in** internal single-stranded gaps and catastrophic telomere loss. *(Demonstrated in mouse and cells; PMID:22531781, 24115768.)*
5. **Branch C — deregulated telomerase.** Loss of CST- or POT1-mediated telomerase termination **leads to** variable, sometimes elongated, telomeres. This explains why short telomeres are an inconsistent biomarker. *(Demonstrated in cells; PMID:27013236, 29774655, 37021555. Human variability: PMID:22899577, 42613580.)*
6. **Branch D — genome-wide replication stress.** CST-mutant cells show reduced RAD51 interaction and fragile-site instability, which **results in** spontaneous chromosome breakage. *(In vitro; PMID:29481669, 30393977.)*
7. **DNA damage response and proliferative failure.** Truncated or dysfunctional telomeres and DNA breaks **lead to** γH2AX/53BP1/ATM-ATR signalling, G2/M arrest, senescence and proliferative failure. *(Demonstrated: patient cells, iPSCs and mouse haematopoietic stem cells; PMID:22267198, 36011306, 22531781.)*
8. **Tissue selectivity.** Truncated telomeres halt proliferation in telomerase-negative cells but are healed in telomerase-expressing tissues such as bone marrow. This is the proposed explanation for why vascular and somatic tissues dominate the picture and marrow failure is less constant than in dyskeratosis congenita. *(Authors' hypothesis; PMID:27013236.)*
9. **Microangiopathy.** Presumed endothelial and vascular cell attrition **leads to** an obliterative small-vessel microangiopathy. Neuropathology shows "abnormal small vessels with thickened, hyalinized walls". *(Histology is demonstrated in PMID:16943371; the link from telomere dysfunction to endothelial failure is **inferred**.)*
10. **Organ manifestations (branches).** *(Clinical correlation; mechanisms inferred.)*
    - Retina: capillary nonperfusion and ischemia lead to telangiectasia, exudation, neovascularization and detachment.
    - Brain: microangiopathy leads to dystrophic calcification, leukoencephalopathy and cysts.
    - Gut and liver: vascular ectasias and non-cirrhotic portal hypertension lead to bleeding. Bleeding is associated with "vascular ectasias rather than varices" (PMID:32971146).
    - Bone: low-turnover osteoporosis leads to fractures (PMID:21523908).
    - Marrow: stem cell attrition leads to cytopenias.
11. **VEGF dependence.** Responses to bevacizumab and thalidomide suggest a VEGF-dependent, angiogenic component to the ectasias. *(Inferred from treatment response; PMID:27432940, 39539839, 32971146.)*

### Supporting detail

- **Protein function.** CST is an RPA-like ssDNA-binding trimer. "CST collaborates with DNA polα-primase to promote faithful telomere DNA replication" (PMID:24115768). Phosphorylated POT1 "holds CST-Polα/primase in an inactive, autoinhibited state until telomerase has extended the telomere ends" (PMID:38838667).
- **CST subunit comparison.** Conditional human STN1 knockout "closely resembles CTC1 versus TEN1 KO" (PMID:42148867).
- **Molecular profiling.** No disease-specific transcriptomic, proteomic, metabolomic, single-cell or spatial datasets were found. Patient iPSCs showed telomerase with ALT activation, micronuclei and anaphase bridges (PMID:36011306).
- **Immune involvement.** Low T cell receptor excision circle levels were recorded in the STN1 patients (HPO annotation from PMID:27432940). One adult was misdiagnosed with autoimmune disease for nine years (PMID:40953348).
- **Metabolic and epigenetic changes.** No data found.

**Suggested GO terms** (IDs verified via OLS)

| Aspect | Term |
|---|---|
| Biological process | GO:0032201 telomere maintenance via semi-conservative replication |
| Biological process | GO:0032211 negative regulation of telomere maintenance via telomerase |
| Biological process | GO:0016233 telomere capping |
| Biological process | GO:0031297 replication fork processing |
| Biological process | GO:0006974 DNA damage response |
| Biological process | GO:0090398 cellular senescence |
| Molecular function | GO:0043047 single-stranded telomeric DNA binding |
| Cellular component | GO:1990879 CST complex |
| Cellular component | GO:0005658 alpha DNA polymerase:primase complex |
| Cellular component | GO:0070187 shelterin complex |
| Cellular component | GO:0000781 chromosome, telomeric region |

**Suggested CL terms** (IDs verified via OLS): CL:0000115 endothelial cell; CL:0002585 retinal blood vessel endothelial cell; CL:2000044 brain microvascular endothelial cell; CL:0000037 hematopoietic stem cell; CL:0000062 osteoblast; CL:0000092 osteoclast; CL:0000057 fibroblast; CL:0000669 pericyte (speculative).

---

## 7. Anatomical Structures Affected

- **Primary organs:** retina (UBERON:0000966; retina blood vessel UBERON:0003501), brain (UBERON:0000955), bone (UBERON:0002481), gastrointestinal tract and liver.
- **Brain sites:** white matter (UBERON:0002316), basal ganglion (UBERON:0002420), thalamus (UBERON:0001897), dentate nucleus (UBERON:0002132). Calcification involves "deep gray nuclei, brainstem, white matter, and dentate nuclei" (PMID:16943371).
- **Gut and liver sites:** stomach (UBERON:0000945), pyloric antrum (UBERON:0001165), small intestine (UBERON:0002108), liver (UBERON:0002107).
- **Secondary involvement:** bone marrow (UBERON:0002371), skin (UBERON:0002097), nail (UBERON:0001705), hair follicle (UBERON:0002073), and rarely lung, kidney, ovary and heart valve.
- **Subcellular:** nucleus and telomere (GO:0000781).
- **Laterality:** retinal disease is characteristically bilateral, unlike classic Coats disease (PMID:15002047). Leukoencephalopathy is often asymmetric (PMID:25843205, PMID:40953348).

---

## 8. Temporal Development

- **Onset.** Prenatal growth restriction, then infantile or childhood presentation (HPO: Infantile onset HP:0003593). The eyes are often the first site, including in premature infants mistaken for atypical retinopathy of prematurity (PMID:37008390, PMID:35416114).
- **Adult onset.** Recognized at ages 38 and 46 and in the 30s–40s (PMID:37974921, 40953348, 42613580, 31874382, 41387117).
- **Course.** Chronic and progressive (HP:0003676), with no spontaneous remission. Radiological progression of calcification and cysts is documented (PMID:19638852, title only).
- **Typical sequence** (from case series): intrauterine growth restriction, then retinopathy, then neurological signs and fractures, then gastrointestinal bleeding and portal hypertension, with or without marrow failure.
- **Critical windows.** Early retinal ablation prevents detachment. Liver transplantation is best timed before irreversible pulmonary vascular change (PMID:40973993).

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (HP:0000007) for all three genes.
- **Prevalence and incidence:** unknown. MedlinePlus states: "Coats plus syndrome appears to be a rare disorder. Its prevalence is unknown." The Orphanet prevalence class could not be retrieved.
- **Penetrance and expressivity:** penetrance appears complete in biallelic individuals. Expressivity is highly variable, including within families (PMID:35416114, PMID:30393977). The same gene causes classic dyskeratosis congenita (PMID:22532422), marrow failure without retinal or brain disease (PMID:22899577; "intracranial and retinal abnormalities are not a defining feature"), and progeroid phenotypes (PMID:30393977).
- **Anticipation:** not reported for these recessive genes.
- **Germline mosaicism and founder effects:** no data retrieved. A Finnish cluster exists (PMID:16943371, PMID:21523908), but founder analysis was not retrieved.
- **Carrier frequency:** not retrieved.
- **Geography:** worldwide. Reports come from the UK, Ireland, Finland, France, China, India, Pakistan, Turkey, Brazil, Japan and the USA.
- **Sex ratio:** no skew documented.

---

## 10. Diagnostics

**Imaging**
- Brain CT and MRI show the triad of calcification (deep grey nuclei, thalami, dentate, deep white matter), leukoencephalopathy and parenchymal cysts.
- Skeletal radiographs and DXA show osteopenia and metaphyseal changes (PMID:21523908).
- Widefield fluorescein angiography and OCT angiography characterise the retinopathy: "Widefield FA should be done in patients with confirmed or suspected TBD" (PMID:39332705, as paraphrased by the retrieval tool).

**Endoscopy.** Gastric antral vascular ectasia, intestinal telangiectasia or angiodysplasia, and esophageal varices (PMID:21373254, 35260125, 32971146).

**Laboratory.** Full blood count and bone marrow examination (hypocellularity).

**Telomere length**
- Telomere length is variable: short in some patients (PMID:22267198, PMID:25928698) and normal or low-normal in others (PMID:22387016, PMID:42613580).
- Elongation is seen in cells with POT1 S322L (PMID:27013236).
- A normal telomere length therefore does **not** exclude Coats plus.

**Histopathology.** Brain: calcinosis and hyalinized, narrowed small vessels (PMID:16943371). Bone: low-turnover osteoporosis (PMID:21523908). Liver: portal fibrosis without cirrhosis (PMID:40973993).

**Genetic testing**
- Sequence CTC1, STN1 and POT1 (and consider POLA2) by multigene panel, exome or genome. All of these routes have made diagnoses (PMID:40953348, 32627942, 34110109, 39616267).
- RNA analysis helps with splice variants (PMID:34706368).
- Chromosomal microarray, karyotype, FISH, mitochondrial DNA and repeat-expansion testing have no established role.

**Diagnostic criteria.** No formal criteria were found. Diagnosis rests on the clinical and radiological pattern plus biallelic variants.

**Differential diagnosis**

| Condition | Distinguishing feature | Source |
|---|---|---|
| LCC / Labrune syndrome (SNORD118) | Purely neurological; no retinal or systemic disease | PMID:24407470, 33029936 |
| Revesz syndrome (TINF2) | Dyskeratosis congenita with exudative retinopathy | PMID:22387016 |
| Aicardi-Goutières syndrome | Type 1 interferon disorder with calcification | PMID:39322397 |
| Congenital TORCH infection | Infectious cause of calcification | PMID:41554616 |
| Familial exudative vitreoretinopathy, Norrie disease, retinopathy of prematurity, isolated Coats disease | Retinal mimics; isolated Coats disease is unilateral and not systemic | PMID:39539839, 23220793, 37008390 |
| Retinal vasculopathy with cerebral leukoencephalopathy (TREX1) | Excluded by TREX1 sequencing in an adult case | PMID:40953348 |
| Brain tumour (cystic mass) | Excluded by imaging pattern and genetics | PMID:42196799 |

**Screening.** No newborn screening exists. Cascade and sibling testing is appropriate; an affected brother was identified this way (PMID:42196799).

---

## 11. Outcome / Prognosis

- **Survival statistics:** no cohort survival curves were found.
- **Mortality in series:** in the Finnish series, 7 of 13 patients were deceased at ascertainment (PMID:16943371).
- **Causes of death:** gastrointestinal bleeding (PMID:35260125), multi-organ failure (PMID:31874382), and respiratory failure with sepsis (PMID:41554616). One POT1 sibling died in childhood (HPO annotation, 1/2).
- **Longest survival:** adults in their fourth and fifth decades are reported, including what its authors call "the longest survival to date" (PMID:42613580).
- **Morbidity:** blindness, spasticity, dystonia, ataxia, cognitive decline, fractures with delayed healing, transfusion dependence, portal hypertension and hepatopulmonary syndrome.
- **Bleeding outcome:** in telomere biology disorders with gastrointestinal hemorrhage, recurrence was common and long-term outcome was poor (PMID:32971146).
- **Prognostic factors:** no validated factors or biomarkers. Gastrointestinal and hepatic vascular disease appears to drive mortality. Adult-onset cases are milder (PMID:40953348).

---

## 12. Treatment

No disease-modifying therapy or guideline exists. All evidence is case-level.

| Modality | Evidence | NCIT / CHEBI |
|---|---|---|
| Retinal laser photocoagulation, with or without cryotherapy | All 14 eyes were lasered and "required multiple" treatments (PMID:39332705) | NCIT:C217424; NCIT:C40030 |
| Intravitreal anti-VEGF (bevacizumab) | 13 eyes treated (PMID:39332705); "dramatically improved" retinal changes when combined with laser (PMID:35416114) | NCIT:C2039 |
| Systemic and local corticosteroids plus laser | Decreased exudation in a premature infant (PMID:37008390) | — |
| Vitrectomy | For vitreous hemorrhage and tractional detachment (PMID:33034244) | NCIT:C50837 |
| Systemic bevacizumab | Reduced bleeding and resolved cystoid macular edema (PMID:39539839); one sustained responder among 16 bleeders (PMID:32971146); a report with no abstract (PMID:35973898) | NCIT:C2039 |
| Thalidomide | Rescued the zebrafish phenotype and controlled bleeding in one STN1 patient (PMID:27432940) | NCIT:C870; CHEBI:9513 |
| Octreotide | Monthly dosing controlled bleeding (PMID:35286046); transient control before a fatal outcome (PMID:35260125) | NCIT:C711; CHEBI:7726 |
| Estrogen–progesterone | "monthly blood transfusions could be stopped" (PMID:21373254); poorly sustained benefit (PMID:32627942) | NCIT:C2293 |
| Liver transplantation | Resolved hepatopulmonary syndrome (PMID:40973993); bleeding resolved after transplant (PMID:40555664) | NCIT:C15271 |
| Embolization or surgery for bleeding | Incomplete control (PMID:31874382); laparoscopy report, title only (PMID:39268024) | — |
| Transfusion | Supportive | NCIT:C15409 (Packed Red Blood Cell Transfusion) |
| Hematopoietic cell transplantation | Standard for marrow failure in telomere biology disorders (PMID:31478401); no Coats plus–specific outcome series retrieved; 10 of 16 patients with gastrointestinal hemorrhage had prior transplantation (PMID:32971146) | NCIT:C15431 |
| Danazol | Phase 1–2 trial in telomere diseases (not Coats plus–specific): 800 mg/day; "led to telomere elongation"; liver enzyme elevation in 41%, cramps in 33% (PMID:27192671; NCT01441037) | NCIT:C414; CHEBI:4315 |
| Anticonvulsants; fracture, bone and rehabilitation care | Supportive, by general practice | NCIT:C264 |

- The rationale for danazol is uncertain in Coats plus because telomeres are not consistently short.
- In related LCC, biweekly bevacizumab reduced cyst volume, and the authors called for studies in Coats plus (PMID:28424147).
- Gene, RNA and cell therapies: none specific to Coats plus.
- Pharmacogenomics: no data.

**Clinical trials** ([ClinicalTrials.gov API](https://clinicaltrials.gov/api/v2/studies?query.cond=telomere+biology+disorder))
- No interventional trial is specific to Coats plus.
- NCT04089995: completed natural-history series of 10 pediatric Coats plus and LCC cases.
- Trials for telomere biology disorders generally: NCT04211714 and NCT05868499 (EXG34217, phase 1); NCT06817590 (deoxycytidine and deoxythymidine, phase 1); NCT07628972 (quercetin, phase 1); NCT03579875 and NCT04232085 (transplant protocols, phase 2).

---

## 13. Prevention

- **Primary prevention:** genetic counselling for a 25% sibling recurrence risk (NCIT:C15240), carrier testing of relatives, and prenatal or preimplantation testing. The first preimplantation testing case for CTC1-related disease produced healthy births (PMID:41575730).
- **Secondary prevention:** sibling testing, and early retinal examination under anaesthesia with fluorescein angiography in at-risk infants.
- **Tertiary prevention:** serial retinal imaging and treatment; endoscopic surveillance; blood counts; bone density monitoring; liver and portal imaging; and "hypoxemia monitoring and regular imaging" for hepatopulmonary syndrome (PMID:40973993, as paraphrased by the retrieval tool). Lifelong multidisciplinary care is advised (PMID:41956864).
- **Not applicable or absent:** immunization-based prevention, population screening, behavioural and public-health interventions, and evidence-based prophylactic drugs.
- GeneReviews surveillance schedules could not be retrieved.

---

## 14. Other Species / Natural Disease

- No naturally occurring Coats plus–like disease in animals was identified. OMIA was not queried, so this is an absence of retrieved evidence.
- The disease is not infectious or zoonotic.
- Mouse orthologs (from HGNC records): Ctc1 MGI:1916214; Stn1 MGI:1915581; Pot1 MGI:2141503. Mice have two POT1 paralogs, Pot1a and Pot1b (PMID:34535663, PMID:30082315, titles only).
- CST is conserved from yeast (Cdc13–Stn1–Ten1) to mammals; human CTC1 is "a component of the mammalian homolog of the yeast CST telomeric capping complex" (PMID:22267198, as summarised).
- NCBI Taxon and breed (VBO) identifiers were not retrieved.

---

## 15. Model Organisms

| Model | Findings | Recapitulation / limits | PMID |
|---|---|---|---|
| Mouse, conditional Ctc1 knockout | "catastrophic telomere loss"; death from complete marrow failure; G2/M arrest of haematopoietic stem cells; no telomere deprotection | Models marrow failure only. A null allele is more severe than hypomorphic patient genotypes. No retinal, brain or gut vasculopathy reported | 22531781 |
| Zebrafish, stn1 deficiency | Patient phenotype recapitulated; rescued by wild-type STN1 or thalidomide | Guided thalidomide use in a patient | 27432940 |
| Mouse, inducible Stn1 knockout | Increased colorectal cancer; base excision repair defect; oxidative damage | Cancer model, not Coats plus | 37163605 |
| Mouse, Ten1 exon 3 deletion | "telomere attrition, short life span, skin hyperpigmentation," aplastic anemia, cerebellar hypoplasia | Models dyskeratosis congenita; TEN1 is not yet a human Coats plus gene | 40215293 |
| Human cells, CRISPR CTC1 L1142H knock-in (HCT116, RPE) | Telomerase deregulation; C-strand loss | Mechanistic | 29774655 |
| Human cells, conditional CTC1 / STN1 knockout | Fill-in failure; G-overhang elongation; genome instability | Mechanistic | 28334750, 42148867 |
| Patient-derived iPSCs (CTC1 compound heterozygote) | Telomere instability; ALT activation; radiosensitivity | First patient-specific platform | 36011306 |
| Reconstituted and cryo-EM systems | CST–Polα/primase and CST–POT1/TPP1 structures map patient residues | Structural | 35578024, 38838667 |
| Zebrafish shelterin knockouts | Not detailed in this session | Title only | 35667242 |

**Key gap.** No animal model reproducing the retinal and cerebral microangiopathy with calcification through patient-like hypomorphic alleles was found.

**Resources.** MGI IDs are listed in section 14. IMPC, ZFIN and Cellosaurus were not queried.

---

## Key evidence items (PMID with short abstract excerpt)

| Claim | PMID | Excerpt (confirm before reuse) | Evidence type |
|---|---|---|---|
| CTC1 causes Coats plus | 22267198 | "shortened telomeres in three individuals with Coats plus and an increase in" | Human |
| CTC1 genotype pattern | 22387016 | "No individuals with two frameshift or nonsense mutations were identified" | Human |
| STN1 causes Coats plus | 27432940 | "both harbor distinct, novel mutations in STN1, a member of the human CTC1-STN1-TEN1 (CST) complex" | Human, zebrafish |
| POT1 causes Coats plus | 27013236 | "We propose that CP is caused by a defect in POT1/CST-dependent telomere fill-in." | Human, in vitro |
| Replication defect | 24115768 | "CTC1 mutations commonly lead to the accumulation of internal single-stranded gaps of telomeric DNA" | In vitro |
| Mouse model | 22531781 | "Acute deletion of CTC1 does not result in telomere deprotection" | Mouse |
| Microangiopathy | 16943371 | "The primary abnormality seems to be an obliterative cerebral angiopathy involving small" | Human pathology |
| Telomere length variable | 22899577 | "the effect of these mutations on telomere length is variable" | Human |
| Bleeding source and therapy | 32971146 | "No single intervention was uniformly associated with cessation of bleeding" | Human |
| Bone disease | 21523908 | "CRMCC-associated bone disease is characterized by low BMD and pathological" | Human |
| LCC is distinct | 24407470 | "LCC is a purely neurological disorder distinguished genetically by the absence of" | Human |
| Structural regulation | 38838667 | "POT1 hinge phosphorylation is required for CST recruitment" | Structural |

**Retrieval gaps to fill before curation:** GeneReviews NBK22301 (management and surveillance); Orphanet 313838 (prevalence class, ICD-10/11); OMIM full entries; gnomAD allele and carrier frequencies; OMIA; full texts for per-patient frequencies and variant tables.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 59 |
| Resolved | 59 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 12 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 59 |
| On topic | 46 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:42196799` *(abstract only)*: "29 cases in 15 English-language reports"
  - closest text in source: "A total of 29 cases in 15 reports have been reported in the English literature"
- `PMID:16943371` *(abstract only)*: "deep gray nuclei, brainstem, white matter, and dentate nuclei"
  - closest text in source: "Progressive intracerebral calcifications involved deep gray nuclei, brainstem, cerebral and cerebellar white matter, and dentate nuclei and were accompanied by diffuse white matter signal changes and, in five patients, cerebral cysts"
- `PMID:39332705` *(abstract only)*: "Widefield FA should be done in patients with confirmed or suspected TBD"
  - closest text in source: "Although further research is warranted to fully understand the etiology of these subtle vascular anomalies, widefield FA should be conducted in patients with genetically confirmed or suspected TBD"
- `PMID:22267198` *(abstract only)*: "a component of the mammalian homolog of the yeast CST telomeric capping complex"
  - closest text in source: "Here, we show that Coats plus results from mutations in CTC1, encoding conserved telomere maintenance component 1, a member of the mammalian homolog of the yeast heterotrimeric CST telomeric capping complex"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 113 |
| Resolved | 105 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 8 |
| Terms whose name was checked | 11 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0012815` (6 mentions) - the report calls it "if available", "Coats plus syndrome, also called CRMCC"; MONDO calls it **Coats plus syndrome**
- `UBERON:0000945` (1 mention) - the report calls it "Gut and liver sites:** stomach"; UBERON calls it **stomach**
- `NCIT:C264` (1 mention) - the report calls it "Supportive, by general practice"; NCIT calls it **Anticonvulsant Agent**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0000781` (2 mentions) - the report calls it "Subcellular:** nucleus and telomere"; GO calls it **chromosome, telomeric region**, and lists "nuclear chromosome, telomere" among its other names
- `UBERON:0002316` (1 mention) - the report calls it "Brain sites:** white matter"; UBERON calls it **white matter**, and lists "CNS white matter" among its other names
- `UBERON:0002371` (1 mention) - the report calls it "Secondary involvement:** bone marrow"; UBERON calls it **bone marrow**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0012815` - called "if available", "Coats plus syndrome, also called CRMCC"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`.
