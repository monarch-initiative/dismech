---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T01:03:39.083244'
end_time: '2026-12-04T01:06:20.265963'
duration_seconds: 161.18
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mitochondrial DNA Depletion Syndrome 8A (Encephalomyopathic Type with
    Renal Tubulopathy)
  mondo_id: MONDO:0012792
  category: Mendelian
  causal_genes: RRM2B
  omim_id: OMIM:612075
  synonyms: mitochondrial DNA depletion syndrome type 8a; RRM2B mitochondrial DNA
    depletion syndrome; mitochondrial DNA depletion syndrome caused by mutation in
    RRM2B; mtDNA depletion syndrome, encephalomyopathic form with renal tubulopathy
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
  web_search_requests: 19
  num_turns: 25
  total_cost_usd: 1.0300231950000003
  session_id: 3b297f8b-a64c-494a-aa70-a963981dde48
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 28
  retrieval_calls: 25
  assistant_text_blocks: 3
citation_count: 14
reference_validation:
  total_references: 20
  verified: 16
  not_found: 0
  unverifiable: 4
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 16
  on_topic: 12
  off_topic: 1
  off_topic_references:
  - PMID:10716435
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 5
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0012792
    reported_labels:
    - MONDO
    ontology_label: mitochondrial DNA depletion syndrome 8a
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
- **Disease Name:** Mitochondrial DNA Depletion Syndrome 8A (Encephalomyopathic Type with Renal Tubulopathy)
- **MONDO ID:** MONDO:0012792 (if available)
- **Causal gene(s):** RRM2B
- **OMIM:** OMIM:612075
- **Synonyms:** mitochondrial DNA depletion syndrome type 8a; RRM2B mitochondrial DNA depletion syndrome; mitochondrial DNA depletion syndrome caused by mutation in RRM2B; mtDNA depletion syndrome, encephalomyopathic form with renal tubulopathy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mitochondrial DNA Depletion Syndrome 8A (Encephalomyopathic Type with Renal Tubulopathy)** covering all of the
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

Still gathering sources — next I'm pulling GeneReviews, OMIM/Orphanet, and the infantile cohort paper to get identifiers and figures.

Direct page fetches are blocked by the proxy, so I'm switching to targeted searches for the remaining details.

# Mitochondrial DNA Depletion Syndrome 8A (MTDPS8A), caused by *RRM2B*: research report

**Scope and limitations.** This report covers the autosomal recessive, infantile encephalomyopathic form of mtDNA depletion caused by biallelic variants in **RRM2B**. That gene encodes p53R2, the p53-inducible small subunit of ribonucleotide reductase. The identifiers used are MONDO:0012792 and OMIM:612075. The other *RRM2B* disorders (MTDPS8B, an MNGIE-like form; and autosomal dominant or recessive progressive external ophthalmoplegia) appear only for comparison.

The proxy blocked direct fetches of GeneReviews, Nature, Orphanet and PubMed pages, so the evidence comes from search-engine extracts of abstracts and database records. Exact quotes are reproduced only where those extracts showed the text verbatim. Ontology terms (HPO, GO, CL, UBERON, CHEBI, NCIT) are given as **term labels only**: their numeric IDs were not retrieved in this session and need checking against the ontologies before entry.

---

## 1. Disease information

**Overview.** MTDPS8A is a severe, early-infantile mitochondrial disease. Biallelic loss-of-function variants in *RRM2B* reduce the deoxyribonucleotide supply for mtDNA replication in post-mitotic tissues. The result is profound loss of mtDNA in muscle and other tissues, followed by multisystem failure.

- MedlinePlus describes the condition as "associated with brain dysfunction combined with muscle weakness (encephalomyopathy)", and says many affected individuals also have renal tubulopathy ([MedlinePlus](https://medlineplus.gov/genetics/condition/rrm2b-related-mitochondrial-dna-depletion-syndrome-encephalomyopathic-form-with-renal-tubulopathy)).
- GeneReviews places it in the "RRM2B mitochondrial DNA maintenance defects (RRM2B-MDMDs)", which have four phenotypes: encephalomyopathic MDMD, adPEO, arPEO and an MNGIE-like form (Lim et al., GeneReviews, PMID 24741716; [NBK195854](https://www.ncbi.nlm.nih.gov/books/NBK195854/)).

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| MONDO | MONDO:0012792 | Given in the brief |
| OMIM (phenotype) | 612075 | Given in the brief |
| OMIM (gene) | 604712 | Retrieved ([OMIM](https://ncbi.nlm.nih.gov/omim/604712)) |
| Orphanet | ORPHA:255235 | Taken from the MedGen record; the Orphanet page itself was not reached ([MedGen 412815](https://ncbi.nlm.nih.gov/medgen/412815)) |
| MedGen | 412815 | Retrieved |
| GeneReviews | NBK195854 (PMID 24741716) | Retrieved |
| ICD-10, ICD-11, MeSH | — | Not retrieved; no disease-specific code was confirmed |

**Synonyms:** MTDPS8A; RRM2B-MDS; RRM2B-related mitochondrial DNA depletion syndrome, encephalomyopathic form with renal tubulopathy; mitochondrial DNA depletion syndrome 8A (encephalomyopathic type with renal tubulopathy); RRM2B encephalomyopathic MDMD (MedGen; MedlinePlus).

**Data source type.** All of the information is aggregated from disease-level resources (OMIM, GeneReviews, MedlinePlus) and published case series and cohorts. No EHR-derived data were found.

## 2. Etiology

- **Cause.** The disease is monogenic and autosomal recessive, caused by biallelic *RRM2B* variants. Bourdon et al. (2007) studied seven patients from four families with severe mtDNA depletion. They found nonsense, missense and splice-site variants and in-frame deletions, and concluded that p53R2 supplies nucleotides for mtDNA synthesis (Nat Genet 39:776–780; PMID 17486094; [Nature](https://www.nature.com/articles/ng2040)).
- **Genetic risk and modifiers.** Variant class influences severity: in the infantile cohort, patients with biallelic truncating variants had the worst survival (Keshavan et al. 2020, PMID 31462754). No modifier genes or GWAS loci have been reported.
- **Environmental risk factors, protective factors and gene–environment interactions.** None have been reported. Searches found no CTD or GxE data specific to this disease.

## 3. Phenotypes

Frequencies come from the 31-infant natural-history cohort (9 new and 22 published cases) unless marked otherwise (Keshavan et al., *Genet Med* 2020;22:199–209, PMID 31462754). The abstract states: "Infants presented at a mean of 1.95 months with truncal hypotonia, generalized weakness, and faltering growth."

| Phenotype (suggested HPO label) | Type | Onset and course | Frequency / evidence |
|---|---|---|---|
| Truncal hypotonia / generalized hypotonia | Sign | Neonatal to early infancy; progressive | Cardinal presenting sign (PMID 31462754) |
| Generalized muscle weakness; myopathy | Sign | Infancy; progressive | Cardinal sign (PMID 31462754); predominant organ is skeletal muscle (review of 82 patients, [Thieme DOI 10.1055/s-0037-1609039](https://www.thieme-connect.com/products/ejournals/pdf/10.1055/s-0037-1609039.pdf)) |
| Failure to thrive; feeding difficulties | Sign | Infancy | Cardinal sign (PMID 31462754); also reported by Kollberg et al. 2009 (PMID 19138848) |
| Respiratory distress / respiratory failure | Sign | Infancy; often terminal | 58% (PMID 31462754) |
| Renal tubular dysfunction (proximal tubulopathy / renal Fanconi-type) | Lab and sign | Infancy | 55% (PMID 31462754); PMID 19138848; Stojanović et al. 2013 (PMID 24382854) |
| Nephrocalcinosis | Imaging sign | Infancy | Case-level evidence (PMID 24382854); a GeneReviews diagnostic feature |
| Seizures | Sign | Typically by about 3 months | About 39% (PMID 31462754) |
| Sensorineural hearing impairment | Sign | Infancy | 36% (PMID 31462754) |
| Lactic acidosis | Lab | Infancy | All three patients in Bornstein et al. 2008 (PMID 18504129); PMID 19138848 |
| Peripheral neuropathy | Sign | Infancy | Case-level evidence (PMID 24382854) |
| Central hypomyelination; encephalopathy | Imaging and sign | Infancy | Case report by Acham-Roschitz et al. 2009 (*Mol Genet Metab*), cited in the Thieme review; PMID not retrieved |
| Chronic diarrhoea / GI dysmotility | Sign | Infancy | One fatal case in PMID 18504129 |
| Muscle mtDNA depletion | Lab and biopsy | — | All patients (PMIDs 17486094, 18504129) |

Other organs that may be involved are the eyes, ears, endocrine organs, heart, GI tract, bone marrow and peripheral nerves (82-patient review, Thieme).

**Quality of life.** No EQ-5D, SF-36 or other quality-of-life data exist. Given the infantile lethality, the main impacts are on ventilation, feeding (tube feeding) and hearing, plus the burden on caregivers. This is inferred; no study measured it.

## 4. Genetic and molecular information

**Gene:** *RRM2B*, ribonucleotide reductase regulatory TP53-inducible subunit M2B.
- Identifiers: HGNC:17296; NCBI Gene 50484; OMIM 604712 ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/50484)).
- Location: OMIM records 8q23.1 from the original FISH mapping and 8q22.3 from GRCh38 sequence alignment.
- Aliases: P53R2, MTDPS8A, MTDPS8B, RCDFRD (NCBI Gene).
- Discovery: p53R2 was identified as a p53-dependent ribonucleotide reductase gene in the DNA-damage checkpoint (Tanaka et al. 2000, PMID 10716435).

**Pathogenic variants (examples retrieved)**

| Variant | Zygosity | Phenotype | Source |
|---|---|---|---|
| c.686G>T (p.Gly229Val) | Homozygous | Two brothers who died in infancy; one had proximal tubulopathy | Kollberg et al. 2009, PMID 19138848 |
| c.707G>A (p.Cys236Tyr) | — | Infantile myopathy, deafness, neuropathy, nephrocalcinosis, proximal tubulopathy | Stojanović et al. 2013, PMID 24382854 |
| c.551-2A>G with c.686G>T | Compound heterozygous (splice + missense) | Neonatal-onset form | *Mol Genet Metab Rep* 2022, PMID 35756861 ([PMC9218228](https://pmc.ncbi.nlm.nih.gov/articles/PMC9218228)) |
| p.Ile52Thr | Homozygous | Chinese infant with progressive neurological decline | *Front Pediatr* 2024 ([PMC11084280](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11084280/)) |
| Three missense variants and two single-nucleotide deletions (exons 6, 8, 9) | — | Three unrelated patients | Bornstein et al. 2008, PMID 18504129 |

- **Variant types:** missense, nonsense, frameshift, splice-site and in-frame deletions (PMID 17486094). The review in Thieme counts 43 different variants across 81 patients.
- **Mechanism class:** loss of function. All variants are germline.
- **Not retrieved:** ACMG classifications in ClinVar and gnomAD allele frequencies. No founder variant was identified in the searches.
- **Genotype–phenotype correlation:** biallelic truncating variants give the most severe infantile disease (PMID 31462754). In adults, compound heterozygous variants cause multisystem disease with a mean onset of 7 years, while dominant heterozygous variants cause milder myopathy/PEO with a mean onset of 46 years (Pitceathly et al., *Brain* 2012, PMID 23107649).
- **Modifier genes, epigenetics and chromosomal abnormalities:** none reported.

## 5. Environmental information

No environmental, lifestyle or infectious causes are known. Intercurrent infections may precipitate decompensation, as in mitochondrial disease generally, but no source specific to *RRM2B* was retrieved.

## 6. Mechanism and pathophysiology

**Causal chain**

1. Biallelic loss-of-function *RRM2B* variants **lead to** absent or dysfunctional p53R2 protein (PMID 17486094).
2. Loss of p53R2 **results in** loss of the R1–p53R2 ribonucleotide reductase activity. In post-mitotic and quiescent cells the R2 subunit is degraded in late mitosis, so p53R2 is the only small subunit available. In quiescent fibroblasts this enzyme reduces ribonucleotides at about 2–3% of the cycling-cell rate (PNAS 2012, [PMID 22847445](https://pubmed.ncbi.nlm.nih.gov/22847445/); Pontarin et al., JBC 2011, [PMID 21297166](https://pubmed.ncbi.nlm.nih.gov/21297166/)).
3. Reduced *de novo* dNDP synthesis **leads to** depleted or imbalanced dNTP pools in non-dividing cells. Ribonucleotide reduction is cytosolic, so the mitochondria must import these dNTPs (PMID 18997010). This step is demonstrated in Rrm2b-null mice, whose dNTP pools are attenuated (Kimura et al. 2003, PMID 12858174), and in patient cells.
4. Insufficient dNTPs **result in** stalled mtDNA replication by POLγ and progressive **mtDNA depletion**. Rrm2b⁻/⁻ mouse kidney retained 5.6% of normal mtDNA, muscle 5.2% and liver 21% (Bourdon 2007). In patient cells, adding deoxynucleosides raised dNTP pools and normalized mtDNA synthesis (PMC3064167).
5. mtDNA depletion **leads to** loss of the mtDNA-encoded subunits of OXPHOS complexes I, III, IV and V. This causes a combined respiratory-chain deficiency, COX-deficient fibres and impaired ATP production. Combined deficiency is inferred from the general MDDS literature; COX deficiency is documented in the RRM2B myopathy cohorts (PMID 23107649).
6. The energy failure then branches by tissue:
   - **6a. Skeletal muscle** → myopathy, hypotonia and respiratory muscle failure, the most common cause of death (PMID 31462754).
   - **6b. Renal proximal tubule cells**, which are highly ATP-dependent → proximal tubulopathy and nephrocalcinosis. In a tubule-restricted Rrm2b knockout mouse, the defects were mitochondrial dysfunction and increased oxidative stress that worsened with age (Chen et al., *Sci Rep* 2019, PMID 31519977).
   - **6c. CNS, cochlea and peripheral nerve** → encephalopathy, seizures, hypomyelination, sensorineural hearing loss and neuropathy.
   - **6d. Systemic** → a shift to glycolysis causes lactic acidosis.
7. Multi-organ energetic failure **results in** death in infancy (16% survival at 1 year).

A proposed parallel arm comes from the mouse: renal failure in *Rrm2b*-deficient mice was attributed to activation of p53-dependent apoptosis (Chen 2019 citing Kimura 2003). Whether this happens in humans is not established.

**Checklist of other categories**
- **Pathways:** de novo dNTP biosynthesis; mtDNA replication; OXPHOS.
- **Suggested GO labels:** "deoxyribonucleotide biosynthetic process", "mitochondrial DNA replication", "mitochondrial genome maintenance", "ribonucleoside-diphosphate reductase activity, thioredoxin disulfide as acceptor", "DNA repair".
- **Suggested CL labels:** "skeletal muscle fiber", "epithelial cell of proximal tubule", "neuron", "cochlear hair cell" (the hair-cell involvement is inferred).
- **Suggested CHEBI labels:** dNTPs, lactate.
- **Immune involvement and epigenetics:** none reported.
- **Omics:** no transcriptomic, proteomic, single-cell or CRISPR datasets specific to this disease were found.

## 7. Anatomical structures affected

- **Primary organs:** skeletal muscle, brain and kidney; these are the most affected organs in the 82-patient review (Thieme). Suggested UBERON labels: "skeletal muscle tissue", "brain", "kidney", "proximal convoluted tubule".
- **Secondary organs:** inner ear (cochlea), peripheral nerve, gastrointestinal tract, eye, endocrine organs, heart and bone marrow.
- **Body systems:** neuromuscular, nervous, renal, auditory and respiratory (secondary to muscle weakness).
- **Subcellular:** mitochondrion and mitochondrial nucleoid, plus cytosol, where ribonucleotide reductase is located (PMID 18997010). Suggested GO cellular-component labels: "mitochondrial nucleoid", "cytosol".
- **Laterality:** bilateral and symmetric (systemic disease).

## 8. Temporal development

- **Onset:** neonatal to early infancy, at a mean of 1.95 months (PMID 31462754). Onset is subacute: hypotonia and faltering growth, followed by seizures by about 3 months.
- **Course:** rapidly progressive. No remissions are described.
- **Critical period:** the first 6 months, when mortality is highest.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (GeneReviews). The dominant *RRM2B* phenotype is adPEO, a separate entity.
- **Penetrance:** biallelic carriers appear fully penetrant in the published cases. Expressivity varies, ranging from death in the first months to survival beyond 36 months (two of three patients in PMID 18504129).
- **Prevalence:** unknown. MedlinePlus counts at least 15 reported cases. Keshavan et al. counted 31 infants. A 2024 report notes "fewer than 40 cases of infantile-onset MDDS" due to *RRM2B* (PMC11084280). GeneReviews lists 78 individuals from 52 families across all *RRM2B*-MDMD phenotypes.
- **Not available:** founder effects, carrier frequency, sex ratio and geographic distribution. Cases have been reported from European and Asian (Chinese) populations. Consanguinity is plausible in homozygous cases (for example, the two brothers in PMID 19138848), but no data were retrieved.

## 10. Diagnostics

- **Laboratory tests:**
  - Plasma lactate is raised.
  - Urine shows a tubulopathy: generalized aminoaciduria, phosphaturia, glycosuria and low-molecular-weight proteinuria. These are the components of the proximal-tubulopathy definition; individual-patient detail was not retrieved.
  - Renal ultrasound for nephrocalcinosis.
  - Hearing assessment (auditory brainstem response).
  - EEG.
  - Brain MRI for hypomyelination.
- **Muscle biopsy:**
  - Quantitative PCR shows severe mtDNA depletion (PMIDs 17486094, 18504129).
  - Histochemistry may show COX-deficient fibres.
  - Respiratory-chain enzyme analysis shows combined deficiency.
- **Genetic testing:** a mitochondrial nuclear-gene panel or exome/genome sequencing. Testing should include *RRM2B* alongside *TK2*, *POLG*, *TWNK* (C10orf2), *MPV17*, *SUCLA2*, *SUCLG1*, *FBXL4* and *DGUOK*. Biallelic pathogenic *RRM2B* variants confirm the diagnosis (GeneReviews). mtDNA copy-number testing on muscle supports it. Karyotype, FISH, repeat-expansion testing and chromosomal microarray have no primary role.
- **Differential diagnosis:**
  - *TK2*-related myopathic MDDS, which usually has no tubulopathy.
  - *SUCLA2* and *SUCLG1* deficiencies, which show methylmalonic aciduria.
  - *POLG*-related Alpers syndrome, which has liver failure.
  - Spinal muscular atrophy and congenital myopathies.
  - Other causes of infantile Fanconi syndrome with deafness.

  These are expert-knowledge differentials; no differential-diagnosis source was retrieved.
- **Screening:** newborn screening is not available. Cascade carrier testing and prenatal or preimplantation testing are possible once the familial variants are known (GeneReviews).

## 11. Prognosis

- **Survival:** 29% at 6 months and 16% at 1 year. Keshavan et al. 2020 call it "a severe disorder with characteristic clinical features and extremely poor prognosis" (PMID 31462754).
- In an earlier series, all children died before 4 months of age (summarized in PMC11084280).
- Bornstein et al. described one death at 3 months and two milder patients alive at 27 and 36 months (PMID 18504129).
- **Prognostic factor:** biallelic truncating variants predict the worst survival (PMID 31462754).
- **Main cause of death:** respiratory failure.
- **Quality-of-life instruments:** no data.

## 12. Treatment

- **Current care:** supportive only. Keshavan et al.: "Presently management is supportive as there is no effective treatment." GeneReviews similarly notes that there are no known cures. Suggested NCIT labels:
  - Respiratory support (mechanical ventilation)
  - Nutritional support (gastrostomy or tube feeding)
  - Tubulopathy management: electrolyte, phosphate and bicarbonate replacement
  - Antiseizure medications
  - Hearing aids or cochlear implants
  - Physiotherapy
  - Palliative care
- **Experimental:** the phase 2 trial **NCT04802707** (McGill University Health Centre) tests deoxycytidine plus deoxythymidine in mtDNA depletion disorders. The registry text lists *RRM2B* among the eligible genes. Mirrors of the record give differing gene lists, so the current ClinicalTrials.gov record should be checked ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT04802707)).
- **Preclinical:**
  - In the *rrm2b* knockout zebrafish, only the **purine** deoxynucleosides (dGuo + dAdo, given with the adenosine deaminase inhibitor EHNA) raised mtDNA copy number, improved movement and lowered lactate. Other combinations had no effect or made things worse (Munro et al., *Hum Mol Genet* 2025;34:967–977, doi:10.1093/hmg/ddaf047; [PMC12085779](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12085779/)). This suggests that the pyrimidine regimen used for TK2 deficiency may not suit *RRM2B* disease. That is an inference, not yet tested in humans.
  - In patient cells, deoxynucleosides normalized mtDNA synthesis (PMC3064167).
- **Not available:** gene, cell or RNA therapy, and pharmacogenomic data.

## 13. Prevention

- **Primary:** genetic counselling (25% recurrence risk for carrier parents), carrier testing of relatives, and prenatal or preimplantation genetic testing (GeneReviews).
- **Tertiary:** monitoring of renal, respiratory and hearing function. It is also generally advised to avoid mitochondrial-toxic drugs, but no source specific to *RRM2B* was retrieved for this.
- **Not applicable:** vaccines and public-health measures.

## 14. Other species

- **OMIA:** no naturally occurring animal disease was found.
- **Orthologues:** mouse *Rrm2b* (MGI allele MGI:2672883, [MGI](https://www.informatics.jax.org/allele/MGI:2672883)) and zebrafish *rrm2b* (ZFIN ZDB-PUB-250411-19). The p53R2 role in mtDNA maintenance is conserved across vertebrates.
- **Zoonotic potential:** none.

## 15. Model organisms

| Model | Phenotype | Fit to the human disease | Reference |
|---|---|---|---|
| *Rrm2b*⁻/⁻ mouse (Kimura et al., *Nat Genet* 2003;34:440–445) | Normal until weaning, then growth retardation, severe renal failure and death by about 14 weeks; dNTP pools attenuated | Good for kidney and mtDNA depletion (kidney 5.6%, muscle 5.2%, liver 21% of normal); later onset than in humans | PMID 12858174 (retrieved from a secondary source); Bourdon 2007 |
| Renal-tubule-specific *Rrm2b* knockout mouse | Mitochondrial dysfunction and oxidative stress in tubules, worsening with age | Models the tubulopathy | Chen et al. 2019, PMID 31519977 |
| *rrm2b* knockout zebrafish | Impaired movement, reduced mtDNA, raised lactate; rescued by dGuo + dAdo | Suited to drug screening; larval-stage only | Munro et al. 2025 |
| Patient and quiescent fibroblasts; p53R2-deficient cells | Defective mtDNA synthesis only during quiescence | Captures the defect specific to non-dividing cells | PMID 22847445; PMID 21297166 |

The main limitation shared by these models is that mice and fish do not fully reproduce the human pattern of neonatal neuromuscular and auditory disease.

---

**Main references (PMIDs):** 17486094 (Bourdon 2007); 18504129 (Bornstein 2008); 19138848 (Kollberg 2009); 24382854 (Stojanović 2013); 31462754 (Keshavan 2020); 23107649 (Pitceathly 2012); 24741716 (GeneReviews); 12858174 (Kimura 2003); 31519977 (Chen 2019); 10716435 (Tanaka 2000); 21297166, 22847445 and 18997010 (RNR biology); 35756861 (2022 case report).

**Other sources:**
- Munro et al. 2025, doi:10.1093/hmg/ddaf047
- Review of 82 patients, Thieme doi:10.1055/s-0037-1609039 (authors not confirmed in this session)
- ClinicalTrials.gov NCT04802707

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 4 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 16 |
| On topic | 12 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:10716435` (1 mention) - A ribonucleotide reductase gene involved in a p53-dependent cell-cycle checkpoint for DNA damage.
  - shared terms: gene, p53r2

Weighed against this report's own most characteristic terms: `rrm2b`, `mtdna`, `patient`, `disease`, `depletion`, `variant`, `biallelic`, `mitochondrial`, `renal`, `tubulopathy`, `muscle`, `failure`, `cause`, `infantile`, `respiratory`, `keshavan`, `severe`, `gene`, `p53r2`, `phenotype`.

16 of 20 references resolved; the rest could not be looked up either way.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 5 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0012792` (2 mentions) - the report calls it "MONDO"; MONDO calls it **mitochondrial DNA depletion syndrome 8a**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`.