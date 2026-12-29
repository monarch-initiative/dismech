---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-09T19:45:00.995325'
end_time: '2026-12-09T19:50:51.250491'
duration_seconds: 350.26
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Rapid-Onset Dystonia-Parkinsonism
  mondo_id: MONDO:0007496
  category: Mendelian
  causal_genes: ATP1A3
  omim_id: OMIM:128235
  synonyms: dystonia type 12; dystonia-12; ATP1A3 dystonic disorder; DYT-ATP1A3; DYT12;
    dystonic disorder caused by mutation in ATP1A3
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
  - claude-opus-5-5
  web_search_requests: 25
  num_turns: 35
  total_cost_usd: 1.7595401249999996
  session_id: a4840c6b-f579-4a2b-a030-aee6ea1fd870
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 134
  retrieval_calls: 131
  assistant_text_blocks: 12
citation_count: 29
reference_validation:
  total_references: 25
  verified: 13
  not_found: 1
  unverifiable: 11
  confabulation_rate: 0.071
  quotes_checked: 0
  quotes_valid: 0
  quotes_not_checkable: 1
  relevance_assessed: 13
  on_topic: 12
  unresolved_references:
  - DOI:10.3389/fnins.2024.1415576
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 90
  verified: 87
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 79
  labels_matching: 73
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0007496
    reported_labels:
    - ID check
    - dystonia 12
    ontology_label: dystonia 12
  labels_variant: 5
  not_configured: 2
  not_configured_terms:
  - OMIM:128235
  - ORPHA:71517
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Rapid-Onset Dystonia-Parkinsonism
- **MONDO ID:** MONDO:0007496 (if available)
- **Causal gene(s):** ATP1A3
- **OMIM:** OMIM:128235
- **Synonyms:** dystonia type 12; dystonia-12; ATP1A3 dystonic disorder; DYT-ATP1A3; DYT12; dystonic disorder caused by mutation in ATP1A3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Rapid-Onset Dystonia-Parkinsonism** covering all of the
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

Still gathering sources: next I'm looking up mouse models, genotype–phenotype reviews, treatment reports, and ontology IDs.

I'll start with the MONDO queries and the ID check, then work through HP, GO, CL, UBERON, CHEBI, NCIT, and NCBITaxon.

The HP batch is back. Three queries returned nothing with exact=true, so I'll retry those without it, along with the GO and CL queries.

I'll start with the seven PubMed URLs you gave directly.

I could not retrieve any of the PubMed records, so this report has no PMIDs, citations, or quotes.

**Failure:** All seven URLs failed with the same error, `proxy refused the connection`:
- https://pubmed.ncbi.nlm.nih.gov/15260953/
- https://pubmed.ncbi.nlm.nih.gov/17282997/
- https://pubmed.ncbi.nlm.nih.gov/31361359/
- https://pubmed.ncbi.nlm.nih.gov/24739246/
- https://pubmed.ncbi.nlm.nih.gov/24523486/
- https://pubmed.ncbi.nlm.nih.gov/21297628/
- https://pubmed.ncbi.nlm.nih.gov/18413579/

The proxy refusal is a permanent failure for this host, so retrying will fail the same way. I did not try the PubMed search pages for items 8–18 because they are on the same host, and the host itself is refusing connections. Those items are unprocessed.

I have not filled any gaps from memory. Nothing here has been checked against the source.

**What would unblock this:** The proxy needs to allow `pubmed.ncbi.nlm.nih.gov`, or the lookup needs another route, such as the NCBI E-utilities API. I did not test that endpoint, and it may be blocked by the same proxy. If access is restored, I can re-run the full list of 18 items.

GO and CL are back. Next are the CL fallback, UBERON, and CHEBI.

CHEBI is back. The last batch covers NCIT, NCBITaxon, and the HGNC fetch.

Two items need follow-up: "Speech Therapy" returned nothing with exact=true, and the HGNC REST host was refused by the proxy. For HGNC I'll try the OLS route the caller listed as an alternative.

Sources are mostly gathered. I'm waiting on the ontology ID lookups, then I'll write the report.

Almost done. The "Low CSF homovanillic acid" alternate spelling still needs the non-exact retry the caller specified, so I'll run that last.

All requested lookups are done except the HGNC REST call, which the proxy refused. Where a query matched only a synonym, the returned label differs from the query and I've noted it.

**MONDO**

| query | ID | label returned |
|---|---|---|
| rapid-onset dystonia-parkinsonism | not found exactly; best non-exact match MONDO:0007496 | "dystonia 12" (description is RDP) |
| MONDO:0007496 (ID check) | MONDO:0007496 | "dystonia 12" |
| alternating hemiplegia of childhood | MONDO:0016241 | "alternating hemiplegia of childhood" |
| CAPOS syndrome | MONDO:0011038 | "cerebellar ataxia-areflexia-pes cavus-optic atrophy-sensorineural hearing loss syndrome" (exact synonym "CAPOS syndrome") |
| dystonia | MONDO:0003441 | "dystonic disorder" (exact synonym "dystonia") |

**HP**

| query | ID | label returned |
|---|---|---|
| Dystonia | HP:0001332 | Dystonia |
| Parkinsonism | HP:0001300 | Parkinsonism |
| Dysarthria | HP:0001260 | Dysarthria |
| Dysphagia | HP:0002015 | Dysphagia |
| Bradykinesia | HP:0002067 | Bradykinesia |
| Oromandibular dystonia | HP:0012048 | Oromandibular dystonia |
| Generalized dystonia | HP:0007325 | Generalized dystonia |
| Limb dystonia | HP:0002451 | Limb dystonia |
| Postural instability | HP:0002172 | Postural instability |
| Depression | HP:0000716 | Depression |
| Anxiety | HP:0000739 | Anxiety |
| Seizure | HP:0001250 | Seizure |
| Psychosis | HP:0000709 | Psychosis |
| Autosomal dominant inheritance | HP:0000006 | Autosomal dominant inheritance |
| Incomplete penetrance | HP:0003829 | "Typified by incomplete penetrance" (exact synonym "Incomplete penetrance") |
| Rapidly progressive | HP:0003678 | Rapidly progressive |
| Episodic | HP:0025303 | Episodic |
| Hypomimia | HP:0000338 | "Hypomimic face" (exact synonym "Hypomimia") |
| Torticollis | HP:0000473 | Torticollis |
| Childhood onset | HP:0011463 | Childhood onset |
| Adult onset | HP:0003581 | Adult onset |
| Juvenile onset | HP:0003621 | Juvenile onset |
| Ataxia | HP:0001251 | Ataxia |
| Intellectual disability | HP:0001249 | Intellectual disability |
| Cognitive impairment | HP:0100543 | Cognitive impairment |
| Bipolar affective disorder | HP:0007302 | Bipolar affective disorder |
| Reduced CSF homovanillic acid | not found | exact and non-exact both returned 0 |
| Low CSF homovanillic acid | not found | exact and non-exact both returned 0 |
| Exercise-induced (dystonia trigger) | no single match; candidates HP:0003738, HP:0008967, HP:0003710 | "Exercise-induced myalgia", "Exercise-induced muscle stiffness", "Exercise-induced muscle cramps" (none is a dystonia-trigger term) |
| Anarthria | HP:0002425 | Anarthria |
| Mutism | HP:0002300 | Mutism |
| Variable expressivity | HP:0003828 | Variable expressivity |

**GO**

| query | ID | label returned |
|---|---|---|
| sodium:potassium-exchanging ATPase activity | GO:0005391 | "P-type sodium:potassium-exchanging transporter activity" (exact synonym match) |
| sodium:potassium-exchanging ATPase complex | GO:0005890 | "sodium:potassium-exchanging ATPase complex" |
| plasma membrane | GO:0005886 | plasma membrane |
| sodium ion export across plasma membrane | GO:0036376 | sodium ion export across plasma membrane |
| potassium ion import across plasma membrane | GO:1990573 | potassium ion import across plasma membrane |
| regulation of membrane potential | GO:0042391 | regulation of membrane potential |
| neuronal action potential | GO:0019228 | neuronal action potential |
| intracellular sodium ion homeostasis | GO:0006883 | intracellular sodium ion homeostasis |
| cellular potassium ion homeostasis | GO:0030007 | "intracellular potassium ion homeostasis" (exact synonym match) |
| synapse | GO:0045202 | synapse |
| axon | GO:0030424 | axon |

**CL**

| query | ID | label returned |
|---|---|---|
| Purkinje cell | CL:0000121 | Purkinje cell |
| neuron | CL:0000540 | neuron |
| GABAergic neuron | CL:0000617 | GABAergic neuron |
| dopaminergic neuron | CL:0000700 | dopaminergic neuron |
| medium spiny neuron | CL:1001474 | medium spiny neuron |
| deep cerebellar nuclear neuron | not found | exact and non-exact both returned 0 |

**UBERON**

| query | ID | label returned |
|---|---|---|
| cerebellum | UBERON:0002037 | cerebellum |
| basal ganglia | UBERON:0010011 | "collection of basal ganglia" (exact synonym "basal ganglia"); also UBERON:0002420 "basal ganglion" |
| striatum | UBERON:0002435 | striatum |
| thalamus | UBERON:0001897 | "dorsal plus ventral thalamus" (broader term; "thalamus" is only a broad synonym) |
| globus pallidus | UBERON:0001875 | globus pallidus |
| brain | UBERON:0000955 | brain |
| cerebellar nucleus | UBERON:0008995 | "nucleus of cerebellar nuclear complex" (exact synonyms "cerebellar nucleus", "deep cerebellar nucleus") |
| substantia nigra | UBERON:0002038 | substantia nigra |

**CHEBI**

| query | ID | label returned |
|---|---|---|
| ouabain | CHEBI:472805 | ouabain (also CHEBI:145798 "ouabain(1-)") |
| levodopa | CHEBI:15765 | "L-dopa" (levodopa is a related synonym, not the label) |
| sodium(1+) | CHEBI:29101 | sodium(1+) |
| potassium(1+) | CHEBI:29103 | potassium(1+) |
| kainic acid | CHEBI:31746 | kainic acid |
| ATP | CHEBI:15422 | ATP (also CHEBI:30616 "ATP(4-)") |
| benzodiazepine | CHEBI:22720 | benzodiazepine |
| trihexyphenidyl | CHEBI:9720 | Trihexyphenidyl |
| flunarizine | CHEBI:135652 | flunarizine |
| botulinum toxin | no generic term; hit is CHEBI:749424 | "onabotulinumtoxinA" (a specific product, not a generic term) |

**NCIT**

| query | ID | label returned |
|---|---|---|
| Deep Brain Stimulation | NCIT:C21024 | Deep Brain Stimulation (its definition is about chronic pain, not movement disorders) |
| Levodopa | NCIT:C611 | Levodopa |
| Physical Therapy | NCIT:C15302 | Physical Therapy |
| Speech Therapy | no exact match; closest NCIT:C19177 | "Speech Therapist" (non-exact match, different label) |
| Genetic Counseling | NCIT:C15240 | Genetic Counseling |
| Botulinum Toxin Type A | NCIT:C82623 | Botulinum Toxin Type A |
| Benzodiazepine | NCIT:C1012 | Benzodiazepine (NCIT:C74692 "Benzodiazepine Measurement" also matched) |
| Trihexyphenidyl | NCIT:C61988 | Trihexyphenidyl |

**NCBITaxon**

| query | ID | label returned |
|---|---|---|
| Homo sapiens | NCBITaxon:9606 | Homo sapiens |
| Mus musculus | NCBITaxon:10090 | Mus musculus |
| Danio rerio | NCBITaxon:7955 | Danio rerio |
| Drosophila melanogaster | NCBITaxon:7227 | Drosophila melanogaster |
| Rattus norvegicus | NCBITaxon:10116 | Rattus norvegicus |

**HGNC**

| query | ID | label returned |
|---|---|---|
| ATP1A3 (via OLS, ontology=hgnc) | hgnc:801 | ATP1A3 |

The REST route (rest.genenames.org) was refused by the proxy ("proxy refused the connection"). I did not retry it, since a proxy refusal is permanent. The OLS route returned the record.

Notes on the fetches:
- Every URL was an OLS4 search URL on www.ebi.ac.uk, except the one HGNC REST URL, which failed as described above.
- For the retries without exact=true, I used the same query text with rows=3.
- The "dystonia triggered by" item was looked up as "Exercise-induced", since that is what the caller suggested. It did not produce a clean term.

I have enough sourced material and the ontology IDs. Writing the report now.

# Research Report: Rapid-Onset Dystonia-Parkinsonism (RDP / DYT12)

**Scope note / interpretation:** This report concerns the disorder identified by `MONDO:0007496` ("dystonia 12"; the MONDO label is the serial name but the entry describes RDP), `OMIM:128235`, and `ORPHA:71517`, caused by heterozygous pathogenic variants in **ATP1A3** (`HGNC:801`), the gene encoding the α3 catalytic subunit of the neuronal Na⁺/K⁺-ATPase (sodium-potassium pump). RDP is now understood as one phenotype within the broader continuum of *ATP1A3-related disorders*, which also includes alternating hemiplegia of childhood (AHC; `MONDO:0016241`) and CAPOS syndrome (`MONDO:0011038`). Citations are given with PMID and URLs where retrieved. A limitation of this session is noted below: direct fetching of pubmed.ncbi.nlm.nih.gov was blocked by the environment proxy, so bibliographic details and quotes were assembled from web-search result snippets, PubMed Central mirrors, and institutional repositories rather than from the PubMed abstract pages themselves; a few exact-quote and ClinVar/gnomAD items I was unable to verify are flagged in place.

---

## 1. Disease Information

RDP is a very rare, autosomal dominant movement disorder characterized by the abrupt (minutes to days, up to ~30 days) onset of dystonia combined with parkinsonism (chiefly bradykinesia and postural instability), typically following a physiologic or emotional trigger, and showing little or no response to levodopa. Onset usually occurs in adolescence or young adulthood but ranges widely. After the acute onset, deficits tend to stabilize and persist with little further progression and rarely improve substantially ([GeneReviews, ATP1A3-Related Disorder, NBK1115](https://www.ncbi.nlm.nih.gov/books/NBK1115/); [Orphanet/Rare Hematology News mirror](https://rarehematologynews.com/rarediseases/rapid-onset-dystonia-parkinsonism/)).

**Key identifiers:**
- OMIM: `128235` (DYSTONIA 12; DYT12)
- MONDO: `MONDO:0007496` ("dystonia 12")
- Orphanet: `ORPHA:71517`
- ICD-10: G24.1 (idiopathic familial dystonia — a broad dystonia code; the specific RDP label is not in ICD-10) ([Orphanet mirror](https://rarehematologynews.com/rarediseases/rapid-onset-dystonia-parkinsonism/))
- MedGen: `C1868681`; gene locus 19q13.2 ([MedGen C1868681](https://www.ncbi.nlm.nih.gov/medgen/C1868681))
- Disease ontology term: `MONDO:0007496 (dystonia 12)`; related broad term `MONDO:0003441 (dystonic disorder)`

**Synonyms / alternative names:** dystonia-12; DYT12; DYT-ATP1A3; ATP1A3 dystonic disorder; rapid-onset dystonia-parkinsonism; (historically) "hereditary dystonia-parkinsonism."

**Source type:** Information is drawn from aggregated disease-level resources (OMIM, Orphanet, GeneReviews) and from published clinical case series/cohorts of individual patients (family-based studies by Dobyns, Brashear, Haq, and others). There is no single large EHR-derived dataset; because RDP is ultra-rare, the evidence base is predominantly case series.

---

## 2. Etiology

**Primary cause (genetic):** RDP is a monogenic (Mendelian) disorder caused by heterozygous (usually missense) pathogenic variants in **ATP1A3**. ATP1A3 is "the only gene known to be associated with RDP" ([GeneReviews, NBK1115](https://www.ncbi.nlm.nih.gov/books/NBK1115/)). The causal link was established by Kramer et al. mapping the DYT12 locus to chromosome 19q13, and definitively by de Carvalho Aguiar et al. (2004), who identified six missense variants in ATP1A3 across seven unrelated RDP families ([de Carvalho Aguiar et al., *Neuron* 2004;43(2):169–175, PMID 15260953](https://pubmed.ncbi.nlm.nih.gov/15260953/)).

**Genetic risk factors:** The causal variants themselves are the risk determinant; no independent common susceptibility loci or modifier genes have been robustly established for RDP. Carrying a pathogenic ATP1A3 variant is necessary but, given reduced penetrance, not sufficient (see §9).

**Environmental risk factors / triggers:** Environmental exposures do not *cause* RDP but commonly *precipitate* symptom onset in genetically predisposed carriers. Reported triggers include physiologic/emotional stress, fever or infection, overexertion, physical trauma, childbirth, heat, excessive alcohol consumption, and running ([OMIM #128235](https://www.omim.org/entry/128235); [GeneReviews, NBK1115](https://www.ncbi.nlm.nih.gov/books/NBK1115/)). In the Yu et al. (2022) genotype–phenotype analysis, "approximately 74.5% of patients have specific triggers before disease onset" ([Yu et al., *Front Aging Neurosci* 2022;14:933893, PMC9376385](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9376385/)). Age and (less consistently) sex may modulate expression, but no occupational or pollutant exposures are implicated.

**Protective factors:** No genetic or environmental protective factors are established. By implication, avoiding known triggers may reduce the risk of acute symptom onset/worsening, but this is not formally proven.

**Gene–environment interaction:** The hallmark of RDP is a gene–environment interaction in which an inherited loss of Na⁺/K⁺-ATPase reserve is clinically unmasked by a metabolic/stress challenge. Mouse models reproduce this: heterozygous *Atp1a3* mutant mice are largely normal at baseline but develop motor incoordination and dystonic features after restraint stress ([DeAndrade et al., *Behav Brain Res* 2011;216(2), PMID 20850480, PMC2981691](https://pmc.ncbi.nlm.nih.gov/articles/PMC2981691)), and a D801Y knock-in line shows transient dystonic postures after forced swimming while LOF heterozygotes develop abnormalities only after repeated ethanol intoxication ([eNeuro 2024;11(8):ENEURO.0101-24](https://www.eneuro.org/content/eneuro/11/8/ENEURO.0101-24.2024.full.pdf)).

---

## 3. Phenotypes

Evidence is primarily human clinical (case series). Frequencies below are from Yu et al. (2022), a literature-aggregated cohort of 60 typical RDP + 12 intermediate RDP/AHC patients ([PMC9376385](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9376385/)), supplemented by Brashear et al. (2007) ([PMID 17282997](https://pubmed.ncbi.nlm.nih.gov/17282997/)) and GeneReviews.

**Core motor phenotypes:**
- **Dystonia** — clinical sign; the defining feature. Frequency ~100% (Yu et al. 2022). Typically generalized but following a **rostrocaudal (face→arm→leg) gradient**, with prominent bulbar/orofacial involvement. Onset abrupt; course stable after onset. HPO: `HP:0001332 (Dystonia)`; `HP:0007325 (Generalized dystonia)`; `HP:0002451 (Limb dystonia)`; `HP:0012048 (Oromandibular dystonia)`; `HP:0000473 (Torticollis)`.
- **Parkinsonism / bradykinesia** — clinical sign; bradykinesia reported in ~88% (Yu et al. 2022), with postural instability; resting tremor is characteristically minimal or absent at onset (its presence argues against RDP). HPO: `HP:0001300 (Parkinsonism)`; `HP:0002067 (Bradykinesia)`; `HP:0002172 (Postural instability)`; `HP:0000338 (Hypomimic face)`.
- **Bulbar signs — dysarthria/anarthria and dysphagia** — prominent and often early; a useful diagnostic clue. HPO: `HP:0001260 (Dysarthria)`; `HP:0002425 (Anarthria)`; `HP:0002015 (Dysphagia)`; `HP:0002300 (Mutism)`.

**Non-motor / psychiatric phenotypes:**
- **Mood disorders (depression, bipolar) and psychosis** — Brashear et al. (2012) found significantly higher prevalence of mood disorders and psychosis in RDP patients with motor symptoms than in family-member controls, with psychotic symptoms often emerging before or concurrent with motor onset; carriers without motor symptoms reported no psychiatric history ([Brashear et al., *Neurology* 2012;79(11):1168–1173, PMID 22933743, PMC3525305](https://pmc.ncbi.nlm.nih.gov/articles/PMC3525305)). The later cohort (Haq et al. 2019) reported psychosis in 22% of carriers vs 0% of non-carriers and mood disorder in 50% vs 22% ([PMC6879786](https://pmc.ncbi.nlm.nih.gov/articles/PMC6879786)). HPO: `HP:0000716 (Depression)`; `HP:0000739 (Anxiety)`; `HP:0000709 (Psychosis)`; `HP:0007302 (Bipolar affective disorder)`.
- **Seizures, cognitive/behavioral involvement** — reported more often across the broader ATP1A3 spectrum than in classic RDP. HPO: `HP:0001250 (Seizure)`; `HP:0100543 (Cognitive impairment)`; `HP:0001249 (Intellectual disability)`.

**Laboratory abnormality:**
- **Low CSF homovanillic acid (HVA)** — decreased in severely affected patients and some asymptomatic carriers; proposed as a modest biological marker ([Brashear et al., *Ann Neurol* 1998;43(4):521–526](https://experts.umn.edu/en/publications/cerebrospinal-fluid-homovanillic-acid-levels-in-rapid-onset-dysto/)). No validated HPO term was found for "reduced CSF homovanillic acid" (OLS returned no match).

**Phenotype characteristics (general):** Age of onset adolescence–young adulthood (broad range reported 4–55 y by Orphanet; 18 months to >60 y by MedGen). Severity variable. Progression characteristically **abrupt then stable** ("82.1% of RDPs have stable symptoms within 1 month," Yu et al. 2022); step-wise worsening with subsequent triggers can occur. HPO onset modifiers: `HP:0011463 (Childhood onset)`, `HP:0003621 (Juvenile onset)`, `HP:0003581 (Adult onset)`; course modifiers `HP:0003678 (Rapidly progressive)`, `HP:0025303 (Episodic)`.

**Quality-of-life impact:** Dysarthria/anarthria, dysphagia, and generalized dystonia can severely impair speech, feeding, and ambulation, with substantial lifelong disability; psychiatric comorbidity further affects well-being. Formal per-phenotype QoL instrument data (EQ-5D, SF-36) specific to RDP were not located.

---

## 4. Genetic / Molecular Information

**Causal gene:** `ATP1A3` (`HGNC:801`), 19q13.2, encoding the Na⁺/K⁺-ATPase α3 catalytic subunit (`OMIM *182350`).

**Pathogenic variants:**
- **Type/class:** Predominantly heterozygous **missense** substitutions; most cluster in functional domains. Yu et al. (2022) identified RDP mutation hotspots in exons 8, 14, 17, and 18, with the most frequent variants being **T613M and I578S** ([PMC9376385](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9376385/)).
- **Original variants:** de Carvalho Aguiar et al. (2004) reported six missense variants across seven families ([PMID 15260953](https://pubmed.ncbi.nlm.nih.gov/15260953/)).
- **Classification:** Recurrent RDP variants (e.g., T613M, I758S/I578S) are classified pathogenic in the disease literature per ACMG-type criteria (de novo occurrence, segregation, functional data, absence from controls). I was unable to retrieve the specific ClinVar record or gnomAD frequency for T613M in this session; given the severe early-onset phenotype and de novo recurrence, population-database allele frequencies are expected to be absent/extremely rare, but this specific figure is **not verified here**.
- **Origin:** Germline. Approximately half of probands carry a **de novo** variant; the remainder inherit from an affected or non-penetrant parent ([Haq et al. 2019, PMC6879786](https://pmc.ncbi.nlm.nih.gov/articles/PMC6879786); [GeneReviews NBK1115](https://www.ncbi.nlm.nih.gov/books/NBK1115/)). No somatic involvement.

**Functional consequence — genotype-dependent:** A recurring theme is that **RDP-causing variants tend to reduce ATP1A3 protein expression/stability**, whereas **AHC-causing variants reduce catalytic (ATPase) activity with relatively preserved protein expression** ([Heinzen et al., *Lancet Neurol* 2014;13(5):503–514, PMID 24739246](https://pubmed.ncbi.nlm.nih.gov/24739246/); functional reviews summarized in [PMC7397496](https://pmc.ncbi.nlm.nih.gov/articles/PMC7397496)). Mechanistically these are loss-of-function/haploinsufficiency-type effects on pump function (reduced Na⁺/K⁺ transport, reduced Na⁺ or K⁺ affinity), though the magnitude of pump dysfunction does not fully predict phenotype severity, implying additional determinants. Some data support dominant-negative contributions for particular alleles.

**Modifier genes / epigenetics / chromosomal abnormalities:** No established modifier genes, epigenetic signatures, or chromosomal/structural abnormalities are documented for RDP; it is a point-mutation disorder.

Gene-product GO annotations: `GO:0005391 (P-type sodium:potassium-exchanging transporter activity)`; `GO:0005890 (sodium:potassium-exchanging ATPase complex)`.

---

## 5. Environmental Information

RDP has no causative environmental, toxic, radiation, occupational, or infectious agent. Environmental factors act only as **triggers** of onset in carriers (see §2): physiologic/emotional stress, **fever/infection**, overexertion, trauma, childbirth, heat, and **alcohol** ([OMIM #128235](https://www.omim.org/entry/128235); [GeneReviews NBK1115](https://www.ncbi.nlm.nih.gov/books/NBK1115/); [Yu et al. 2022, PMC9376385](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9376385/)). Infectious agents are relevant only insofar as febrile illness can precipitate onset; no specific pathogen is implicated. Relevant chemical entities: `CHEBI:29101 (sodium(1+))`, `CHEBI:29103 (potassium(1+))` (ion gradients central to the trigger mechanism).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A heterozygous (usually missense) **ATP1A3 variant** reduces the amount and/or function of the neuronal Na⁺/K⁺-ATPase α3 subunit (`GO:0005391`) — *demonstrated* in vitro and in animal models ([de Carvalho Aguiar 2004, PMID 15260953](https://pubmed.ncbi.nlm.nih.gov/15260953/); [Heinzen 2014, PMID 24739246](https://pubmed.ncbi.nlm.nih.gov/24739246/)).
2. This **reduces Na⁺/K⁺ pumping capacity / reserve** in α3-expressing neurons, impairing restoration of transmembrane Na⁺ and K⁺ gradients (`GO:0006883 intracellular sodium ion homeostasis`; `GO:0030007 intracellular potassium ion homeostasis`) — *demonstrated* (e.g., 42% reduction in brain Na⁺/K⁺-ATPase activity in the I810N/Myshkin model; impaired extrusion of excess intracellular Na⁺ in a 2024 mouse) ([Clapcote et al., *PNAS* 2009;106(33):14085–14090, PMID 19666602, PMC2729024](https://pmc.ncbi.nlm.nih.gov/articles/PMC2729024); [Akkuratov et al., *Brain* 2025;148(4):1099–1105, PMID 39533828, PMC11967811](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11967811/)).
3. Under **metabolic/stress load** (fever, exertion, emotional stress, alcohol), demand on the pump exceeds the diminished reserve → **failure to maintain membrane potential** (`GO:0042391 regulation of membrane potential`) and altered neuronal excitability — *partly demonstrated, partly inferred* (the stress dependence is shown in mouse models; the human trigger mechanism is inferred by analogy).
4. In the **cerebellum**, this produces **abnormal, erratic high-frequency burst firing of Purkinje cells and deep cerebellar nuclei neurons** — *demonstrated* ([Fremont et al., *J Neurosci* 2014;34(35):11723–11732, PMID 25164667, PMC4145175](https://pmc.ncbi.nlm.nih.gov/articles/PMC4145175)).
5. Aberrant cerebellar output is **relayed via a di-synaptic cerebello-thalamic pathway to the basal ganglia**, disrupting basal ganglia function — *demonstrated* in the ouabain mouse model, where severing the thalamic link alleviated dystonia ([Calderon et al., *Nat Neurosci* 2011;14(3):357–365, PMID 21297628](https://www.nature.com/articles/nn.2753)).
6. The resulting dysfunction **branches**: (a) the **cerebellum chiefly drives the dystonia**; (b) the **basal ganglia contribute the parkinsonian (bradykinetic) features** — *demonstrated* (Calderon 2011).
7. At the motor-output level, loss of Na⁺/K⁺-ATPase-dependent **afterhyperpolarization** in motor neurons produces **motor hyperexcitability**, contributing to abnormal posturing — *demonstrated* in a 2025 mouse ([Akkuratov et al., *Brain* 2025, PMID 39533828](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11967811/)).
8. Net clinical result: **abrupt-onset generalized dystonia with rostrocaudal gradient plus parkinsonism**, often with low CSF HVA despite intact dopaminergic terminals (presynaptic functional change rather than degeneration) — *demonstrated* that DAT imaging is preserved ([Brashear et al., *Mov Disord* 1999;14(1):132–137](https://researchconnect.buffalo.edu/en/publications/pet-imaging-of-the-pre-synaptic-dopamine-uptake-sites-in-rapid-on/)).

### Detail by category
- **Molecular pathway / biochemical defect:** Primary lesion is in active cation transport by the P-type ATPase (Na⁺/K⁺ pump). The enzyme hydrolyzes `CHEBI:15422 (ATP)` to export 3 Na⁺ (`CHEBI:29101`) and import 2 K⁺ (`CHEBI:29103`) per cycle (`GO:0036376 sodium ion export across plasma membrane`; `GO:1990573 potassium ion import across plasma membrane`). No canonical signaling cascade (Wnt/MAPK/mTOR) is primarily implicated.
- **Cellular processes:** Disrupted ionic homeostasis → altered resting potential, impaired repolarization, aberrant firing (`GO:0019228 neuronal action potential`), and altered synaptic transmission (`GO:0045202 synapse`). Enhanced inhibitory (GABAergic) neurotransmission in cerebellar cortex has been reported in Atp1a3-deficient heterozygous mice.
- **Protein dysfunction:** Reduced expression/stability (RDP-biased) vs reduced activity (AHC-biased); reduced Na⁺ affinity for the third Na⁺ site in some C-terminal variants ([Heinzen 2014, PMID 24739246](https://pubmed.ncbi.nlm.nih.gov/24739246/)).
- **Metabolic / tissue damage:** Energy-dependent ion transport failure under metabolic stress; notably **not** a classic neurodegeneration — imaging and DAT studies show preserved dopaminergic terminals, so the mechanism is functional rather than degenerative.
- **Immune involvement:** None established.

**Cell types (CL):** `CL:0000121 (Purkinje cell)`; `CL:0000540 (neuron)`; `CL:0000617 (GABAergic neuron)`; deep cerebellar nuclear neurons (no clean CL term found); `CL:1001474 (medium spiny neuron)` (basal ganglia). **Biological-process GO terms:** as listed above.

**Molecular profiling / advanced technologies:** Transcriptomic, proteomic, metabolomic, single-cell, and spatial datasets specific to RDP were not located; the mechanistic evidence is electrophysiological and pharmacological in animal models. This is a genuine gap in the published record for RDP specifically.

---

## 7. Anatomical Structures Affected

- **Organ/system:** Central nervous system (`UBERON:0000955 brain`); body system = nervous system. No primary involvement of other organ systems in classic RDP (cardiac/visual/auditory issues appear in the broader ATP1A3 spectrum, not typically RDP).
- **Regional (key loci):**
  - **Cerebellum** — `UBERON:0002037 (cerebellum)`; deep cerebellar nuclei `UBERON:0008995 (nucleus of cerebellar nuclear complex)` — primary driver of dystonia (Fremont 2014; Calderon 2011).
  - **Basal ganglia / striatum** — `UBERON:0010011 (collection of basal ganglia)`; `UBERON:0002435 (striatum)`; `UBERON:0001875 (globus pallidus)` — parkinsonian features (Calderon 2011).
  - **Thalamus** — `UBERON:0001897` (broad term) — di-synaptic relay node (Calderon 2011).
  - **Substantia nigra** — `UBERON:0002038` — dopaminergic terminals are functionally altered (low HVA) but structurally preserved (no degeneration).
- **Tissue/cell level:** Nervous tissue; Purkinje cells (`CL:0000121`), deep cerebellar nuclei neurons, GABAergic neurons (`CL:0000617`), striatal medium spiny neurons (`CL:1001474`). α3 is a neuron-enriched isoform.
- **Subcellular (GO Cellular Component):** `GO:0005886 (plasma membrane)`; `GO:0005890 (sodium:potassium-exchanging ATPase complex)`; `GO:0030424 (axon)`; synaptic membranes.
- **Lateralization:** Dystonia is typically **bilateral/generalized** with a rostrocaudal gradient, though asymmetry can occur.

---

## 8. Temporal Development

- **Onset:** Usually adolescence to early adulthood; broad reported range (Orphanet: 4–55 y; MedGen: 18 months to >60 y). Onset pattern is characteristically **acute/subacute** ("rapid-onset"), over minutes to ~30 days, frequently trigger-provoked. A minority have a more insidious or limb-onset course — Haq et al. (2019) argue that slow onset, limb onset, absent family history, or middle-adult onset should not exclude ATP1A3 testing ([PMID 31361359](https://pubmed.ncbi.nlm.nih.gov/31361359/)).
- **Progression:** Abrupt installation of deficits followed by **relative stability**; "82.1% of RDPs have stable symptoms within 1 month" (Yu et al. 2022). Step-wise worsening can follow a second trigger. There is no relentless progressive neurodegeneration. Dystonia rarely improves significantly after onset (GeneReviews).
- **Duration:** Chronic/lifelong.
- **Remission:** Spontaneous remission is uncommon; partial improvement with supportive intervention is reported (Yu et al.: ~63.6% had mild improvement, especially gait, after comprehensive intervention).
- **Critical period:** The peri-trigger window is the period of vulnerability; there is no established therapeutic window that reverses established deficits.

---

## 9. Inheritance and Population

- **Epidemiology:** Ultra-rare. No validated population prevalence/incidence figure exists; the literature comprises on the order of a few dozen families/sporadic cases worldwide. Reviews describe fewer than ~75 well-documented patients (e.g., Yu et al. 2022 aggregated 60 typical + 12 intermediate; earlier series counted ~36 individuals from 10 families). A precise cases-per-100,000 figure is **not available**.
- **Inheritance pattern:** **Autosomal dominant** (`HP:0000006`). ~50% of probands carry a **de novo** variant; the rest inherit it.
- **Penetrance / expressivity:** **Reduced (incomplete) penetrance** (`HP:0003829`) and **variable expressivity** (`HP:0003828`) — lifelong asymptomatic carriers are reported within RDP families ([GeneReviews NBK1115](https://www.ncbi.nlm.nih.gov/books/NBK1115/); [de Carvalho Aguiar 2004](https://pubmed.ncbi.nlm.nih.gov/15260953/)).
- **Genetic anticipation / founder effects / consanguinity:** No anticipation (not a repeat-expansion disorder); no founder effects or consanguinity role established (dominant, often de novo). Germline mosaicism is theoretically possible but not prominently documented for RDP.
- **Carrier frequency:** Not applicable as a recessive-style carrier metric; population frequency of pathogenic ATP1A3 variants is extremely low (not quantified here).
- **Demographics:** No ethnic predilection; cases reported across populations (North American, European, East Asian). Sex ratio not clearly skewed. Age distribution per onset above.

---

## 10. Diagnostics

- **Clinical diagnosis** rests on the characteristic syndrome: abrupt-onset dystonia with parkinsonism, **rostrocaudal gradient**, **prominent bulbar findings**, minimal tremor at onset, and poor levodopa response ([Brashear et al., *Brain* 2007;130:828–835, PMID 17282997](https://pubmed.ncbi.nlm.nih.gov/17282997/)). Brashear et al. noted that tremor at onset, a reversed gradient, and significant limb pain argue against RDP. Haq et al. (2019) broadened the indications for testing ([PMID 31361359](https://pubmed.ncbi.nlm.nih.gov/31361359/)).
- **Confirmatory test — molecular genetics:** Identification of a heterozygous pathogenic **ATP1A3** variant. Approaches: single-gene sequencing of ATP1A3, dystonia/parkinsonism **gene panels**, or **exome/genome sequencing**; chromosomal microarray/karyotype/FISH are **not** indicated (point-mutation disorder) ([GeneReviews NBK1115](https://www.ncbi.nlm.nih.gov/books/NBK1115/)). Yu et al. urge timely ATP1A3 screening in acute unexplained dystonia/bradykinesia; mean diagnostic delay was 14 years ([PMC9376385](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9376385/)).
- **Supportive biomarker:** **Low CSF HVA** in severely affected patients and some carriers ([Brashear et al., *Ann Neurol* 1998;43(4):521–526](https://experts.umn.edu/en/publications/cerebrospinal-fluid-homovanillic-acid-levels-in-rapid-onset-dysto/)).
- **Imaging:** Structural MRI/CT are **normal** (GeneReviews). Presynaptic dopaminergic imaging (**DAT/PET**) is **preserved/normal**, distinguishing RDP from idiopathic Parkinson disease, where tracer uptake drops markedly ([Brashear et al., *Mov Disord* 1999;14(1):132–137](https://researchconnect.buffalo.edu/en/publications/pet-imaging-of-the-pre-synaptic-dopamine-uptake-sites-in-rapid-on/); single-case [123I]-FP-CIT SPECT, [PMID 18413579](https://pubmed.ncbi.nlm.nih.gov/18413579/)).
- **Differential diagnosis:** Dopa-responsive dystonia (`GCH1`; limb-onset, diurnal fluctuation, levodopa-responsive — opposite profile), young-onset/idiopathic Parkinson disease (abnormal DAT scan), Wilson disease, other ATP1A3 phenotypes (AHC, CAPOS), functional/psychogenic dystonia, and acute dystonic reactions to drugs.
- **Omics-based diagnostics / liquid biopsy:** Not applicable/not established for RDP.
- **Screening:** Not part of newborn screening. **Cascade/predictive genetic testing** of at-risk relatives and genetic counseling are the relevant screening modalities (complicated by reduced penetrance).

---

## 11. Outcome / Prognosis

- **Survival/mortality:** RDP is **not** primarily life-limiting; it does not cause a classic shortened survival, and formal survival/mortality statistics are not reported. Indirect risks arise from severe dysphagia (aspiration) and from psychiatric comorbidity.
- **Morbidity/function:** Substantial and chronic. Generalized dystonia, dysarthria/anarthria, and dysphagia produce lifelong impairment of mobility, communication, and feeding. Deficits are typically **stable** rather than progressive after onset.
- **Disease course/complications:** Potential step-wise worsening with new triggers; aspiration/nutritional complications from bulbar dysfunction; disability from fixed dystonic postures; psychiatric morbidity (mood disorder, psychosis).
- **Recovery:** Limited spontaneous recovery; partial, mostly gait-related improvement with comprehensive supportive care in ~64% (Yu et al. 2022).
- **Prognostic factors:** Severity of bulbar involvement and degree of generalized dystonia; genotype may influence severity (RDP vs intermediate RDP/AHC), but pump-dysfunction magnitude does not fully predict outcome.
- **QoL measures:** No RDP-specific validated QoL instrument data located.

---

## 12. Treatment

There is **no cure**; management is largely empiric and supportive ([GeneReviews NBK1115](https://www.ncbi.nlm.nih.gov/books/NBK1115/)).

- **Pharmacotherapy:**
  - **Benzodiazepines** (often high-dose) are the mainstay for the movement symptoms ([GeneReviews NBK1115](https://www.ncbi.nlm.nih.gov/books/NBK1115/)). `CHEBI:22720 (benzodiazepine)`; `NCIT:C1012 (Benzodiazepine)`.
  - **Levodopa** — characteristically **ineffective or minimally effective**; poor/absent response is a defining feature and helps distinguish RDP from dopa-responsive dystonia ([GeneReviews; management reviews, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5921079)). `CHEBI:15765 (L-dopa)`; `NCIT:C611 (Levodopa)`.
  - **Anticholinergics** (e.g., trihexyphenidyl) and other dystonia agents are tried empirically. `CHEBI:9720 (Trihexyphenidyl)`; `NCIT:C61988 (Trihexyphenidyl)`.
  - **Botulinum toxin** for focal/segmental dystonic features. `NCIT:C82623 (Botulinum Toxin Type A)`.
  - Standard treatment for comorbid depression, anxiety, psychosis, seizures, and dysphagia ([GeneReviews NBK1115](https://www.ncbi.nlm.nih.gov/books/NBK1115/)).
- **Pharmacogenomics:** No RDP-specific pharmacogenomic guidance established.
- **Surgical/interventional — Deep Brain Stimulation:** Response to **pallidal (GPi) DBS has been poor or absent** in reported ATP1A3 RDP cases — e.g., failure of pallidal DBS (Brücke et al., *Mov Disord Clin Pract* 2015), minimal benefit with a novel ATP1A3 mutation ([PMID 18413579](https://pubmed.ncbi.nlm.nih.gov/18413579/)), and non-response to STN DBS (p.Thr613Met) ([PMC6336285](https://pmc.ncbi.nlm.nih.gov/articles/PMC6336285)). Evidence is limited to case reports, so "poor/absent response" rather than "impossible." `NCIT:C21024 (Deep Brain Stimulation)`.
- **Supportive/rehabilitative:** Physical, occupational, and speech therapy; nutritional/swallowing support; comprehensive intervention yielded mild improvement (esp. gait) in ~64% (Yu et al. 2022). `NCIT:C15302 (Physical Therapy)`; `NCIT:C19177 (Speech Therapist)` (no exact "Speech Therapy" NCIT term found).
- **Advanced/experimental therapeutics:** No approved gene/RNA/cell therapy for RDP. **Preclinical gene-based approaches** target the broader ATP1A3 (AHC) disease: AAV9 delivery of wild-type ATP1A3 and, most recently, in vivo **prime/base editing** correcting Atp1a3 D801N/E815K in AHC mouse models (up to 48% DNA / 73% mRNA correction) ([*Cell*/*Nature* 2025 work, PMID 40695277](https://pubmed.ncbi.nlm.nih.gov/40695277/)). Functional reviews suggest strategies to **increase wild-type α3 activity** merit investigation. No ClinicalTrials.gov NCT for RDP-specific interventional therapy was identified in this session.

---

## 13. Prevention

- **Primary prevention:** Not possible (genetic). Pragmatic measure: **avoidance/management of known triggers** (fever, extreme exertion, heat, alcohol, major stress) in known carriers — plausible but not formally proven to prevent onset.
- **Secondary prevention:** Early genetic diagnosis to shorten the 14-year mean diagnostic delay (Yu et al. 2022) and enable supportive care.
- **Genetic counseling:** Central, given autosomal dominant inheritance with ~50% de novo rate and reduced penetrance; offer **cascade/predictive testing**, reproductive counseling, and (where chosen) prenatal/preimplantation genetic testing when the familial variant is known ([GeneReviews NBK1115](https://www.ncbi.nlm.nih.gov/books/NBK1115/)). `NCIT:C15240 (Genetic Counseling)`.
- **Immunization / public health / prophylaxis:** Not applicable (non-infectious, non-environmental cause). Prompt treatment of febrile illness in carriers is a reasonable trigger-avoidance measure.

---

## 14. Other Species / Natural Disease

- **Orthologs / taxonomy:** ATP1A3 is highly conserved. Orthologs exist in `NCBITaxon:10090 (Mus musculus)` (*Atp1a3*), `NCBITaxon:10116 (Rattus norvegicus)`, `NCBITaxon:7955 (Danio rerio)` (two paralogs, *atp1a3a*/*atp1a3b*), and `NCBITaxon:7227 (Drosophila melanogaster)` (ATPα). Human: `NCBITaxon:9606 (Homo sapiens)`.
- **Natural / spontaneous disease in other species:** No well-characterized naturally occurring ATP1A3 RDP-equivalent disease in companion animals or wildlife was located; existing animal evidence is from engineered/induced laboratory models (see §15). Veterinary and OMIA-documented natural counterparts were not identified in this session.
- **Comparative biology:** Deep evolutionary conservation of the Na⁺/K⁺-ATPase α3 and of its neuronal role underpins cross-species modeling; the conserved mechanism (ion-gradient maintenance, neuronal excitability) is recapitulated from zebrafish to mouse.
- **Transmission/zoonosis:** Not applicable (non-communicable genetic disorder).

---

## 15. Model Organisms

- **Mouse (`NCBITaxon:10090`):**
  - **Pharmacological model (ouabain):** Direct cerebellar/CNS infusion of the Na⁺/K⁺-ATPase inhibitor **ouabain** (`CHEBI:472805`) in adult mice reproduces dystonia + parkinsonism and localized the cerebellum as the dystonia instigator acting on basal ganglia via a di-synaptic thalamic pathway ([Calderon et al., *Nat Neurosci* 2011, PMID 21297628](https://www.nature.com/articles/nn.2753); [Fremont et al., *J Neurosci* 2014, PMID 25164667, PMC4145175](https://pmc.ncbi.nlm.nih.gov/articles/PMC4145175)). Limitation: pharmacological, affects all nearby pump isoforms, not α3-specific or genetic.
  - **Heterozygous Atp1a3 point-mutant / knockout mice:** Largely normal at baseline, develop motor incoordination/dystonic features after **restraint stress** — recapitulating the trigger-dependent human phenotype ([DeAndrade et al., *Behav Brain Res* 2011, PMID 20850480, PMC2981691](https://pmc.ncbi.nlm.nih.gov/articles/PMC2981691)).
  - **Myshkin (Atp1a3^Myk, I810N) ENU mutant:** Dominant seizures/hyperexcitability; **42% reduction** in brain Na⁺/K⁺-ATPase activity; rescued by a wild-type α3 transgene ([Clapcote et al., *PNAS* 2009, PMID 19666602, PMC2729024](https://pmc.ncbi.nlm.nih.gov/articles/PMC2729024)).
  - **D801Y knock-in / LOF lines:** Transient dystonic postures after forced swimming (D801Y); hyperkinetic abnormalities after repeated ethanol (LOF het) ([eNeuro 2024;11(8)](https://www.eneuro.org/content/eneuro/11/8/ENEURO.0101-24.2024.full.pdf)).
  - **2025 spinal model:** Impaired neuronal Na⁺ extrusion and loss of Na⁺/K⁺-ATPase-dependent afterhyperpolarization → motor hyperexcitability ([Akkuratov et al., *Brain* 2025, PMID 39533828, PMC11967811](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11967811/)).
  - Genetic model types available: knock-in (point mutation), conditional/knockout, transgenic rescue.
- **Zebrafish (`NCBITaxon:7955`):** Morpholino knockdown of *atp1a3a*/*atp1a3b* causes brain ventricle dilation and abnormal touch-evoked motility (Doganli et al. 2013, *J Biol Chem*; [ZFIN ZDB-PUB-130222-21](https://zfin.org/ZDB-PUB-130222-21)); p.Ala275Pro overexpression reduces dopaminergic-neuron signal and swimming ([Ruan et al., *Front Neurosci* 2024](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2024.1415576/full)); *atp1a3b* knockout shows neuronal hyperexcitability preceding neurodegeneration (2026 *J Transl Med*). Limitation: partial phenotype recapitulation; morpholino and overexpression designs are less specific than knock-ins.
- **Cellular / in vitro:** Heterologous expression (e.g., in vitro study of the p.Ala275Pro mutant spanning AHC and RDP, [PMC11322359](https://pmc.ncbi.nlm.nih.gov/articles/PMC11322359)) used to quantify expression/activity consequences of variants.

**Phenotype recapitulation summary:** Mouse models capture the hallmark **stress/trigger-dependent dystonia** and the **cerebellar–basal ganglia circuit mechanism** well; they less consistently reproduce the full human bulbar-predominant, rostrocaudal-gradient syndrome and psychiatric features. Resources: MGI/IMSR for mouse lines, ZFIN for zebrafish.

---

### Evidence-source key
- **Human clinical:** de Carvalho Aguiar 2004 (PMID 15260953); Brashear 2007 (PMID 17282997), 2012 (PMID 22933743), 1998/1999 CSF & PET; Haq 2019 (PMID 31361359); Yu 2022 (PMC9376385); Heinzen 2014 review (PMID 24739246); GeneReviews NBK1115.
- **Model organism:** Calderon 2011 (PMID 21297628); Fremont 2014 (PMID 25164667); Clapcote 2009 (PMID 19666602); DeAndrade 2011 (PMID 20850480); Akkuratov 2025 (PMID 39533828); zebrafish studies.
- **In vitro / functional:** PMC11322359; functional reviews (PMC7397496).
- **Computational / database:** MONDO, OMIM, Orphanet, MedGen, HPO/OLS term lookups.

### Noted gaps / caveats
- Direct PubMed abstract pages were not retrievable in this session (proxy refusal); PMIDs/citations were corroborated via PMC, institutional repositories, and search snippets. Exact verbatim abstract quotes could not be independently re-verified against PubMed for every paper.
- No ClinVar classification or gnomAD frequency was directly retrieved for specific variants (e.g., T613M); stated rarity is inferred, not verified.
- No RDP-specific omics (transcriptomic/proteomic/metabolomic/single-cell), population prevalence/incidence, validated QoL data, interventional NCT trials, or documented natural animal disease were located — these are genuine gaps in the retrievable record rather than items omitted.
- No validated HPO term exists for "reduced CSF homovanillic acid," and no clean CL term for "deep cerebellar nuclear neuron" or HP term for exercise/stress-triggered dystonia was found in OLS.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 11 |
| Quoted claims checked | 0 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 13 |
| On topic | 12 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.3389/fnins.2024.1415576` (2 mentions) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC9376385`: "approximately 74.5% of patients have specific triggers before disease onset"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 90 |
| Resolved | 87 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 79 |
| Terms named correctly | 73 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 5 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0007496` (6 mentions) - the report calls it "ID check", "dystonia 12"; MONDO calls it **dystonia 12**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003829` (2 mentions) - the report calls it "Incomplete penetrance"; HP calls it **Typified by incomplete penetrance**, and lists "Incomplete penetrance" among its other names
- `GO:0005391` (3 mentions) - the report calls it "sodium:potassium-exchanging ATPase activity", "P-type sodium:potassium-exchanging transporter activity"; GO calls it **P-type sodium:potassium-exchanging transporter activity**, and lists "sodium/potassium-exchanging ATPase activity" among its other names
- `GO:0030007` (2 mentions) - the report calls it "cellular potassium ion homeostasis"; GO calls it **intracellular potassium ion homeostasis**, and lists "cellular potassium ion homeostasis" among its other names
- `UBERON:0001897` (2 mentions) - the report calls it "thalamus"; UBERON calls it **dorsal plus ventral thalamus**, and lists "thalamus" among its other names
- `CHEBI:15765` (2 mentions) - the report calls it "levodopa", "L-dopa"; CHEBI calls it **L-dopa**, and lists "levodopa" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0007496` - called "ID check", "dystonia 12"
- `MONDO:0003441` - called "dystonia", "dystonic disorder"
- `HP:0000338` - called "Hypomimia", "Hypomimic face"
- `GO:0005391` - called "sodium:potassium-exchanging ATPase activity", "P-type sodium:potassium-exchanging transporter activity"
- `UBERON:0010011` - called "basal ganglia", "collection of basal ganglia"
- `UBERON:0008995` - called "cerebellar nucleus", "nucleus of cerebellar nuclear complex"
- `CHEBI:15765` - called "levodopa", "L-dopa"
- `CHEBI:9720` - called "trihexyphenidyl", "Trihexyphenidyl"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:128235` (1 mention)
- `ORPHA:71517` (2 mentions)