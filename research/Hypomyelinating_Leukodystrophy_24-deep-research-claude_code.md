---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T01:54:22.227861'
end_time: '2026-12-05T02:01:17.511870'
duration_seconds: 415.28
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypomyelinating Leukodystrophy 24
  mondo_id: MONDO:0859242
  category: Mendelian
  causal_genes: ATP11A
  omim_id: OMIM:619851
  synonyms: HLD24; ATP11A-related hypomyelinating leukodystrophy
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
  web_search_requests: 5
  num_turns: 16
  total_cost_usd: 1.009176585
  session_id: ecc2e784-2334-4f5b-a65d-f9c24f14e7d9
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 28
  retrieval_calls: 26
  assistant_text_blocks: 2
citation_count: 20
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 13
  quotes_valid: 9
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:34403372
  - PMC:PMC8439608
  quotes_not_checkable: 1
  relevance_assessed: 14
  on_topic: 9
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 63
  verified: 62
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 21
  labels_matching: 9
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0859242
    reported_labels:
    - MONDO
    ontology_label: leukodystrophy, hypomyelinating, 24
  - term_id: DOID:0070406
    reported_labels:
    - DOID
    ontology_label: hypomyelinating leukodystrophy 24
  - term_id: HP:0000518
    reported_labels:
    - Congenital/early cataract
    ontology_label: Cataract
  labels_variant: 9
  unresolvable_prefixes:
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypomyelinating Leukodystrophy 24
- **MONDO ID:** MONDO:0859242 (if available)
- **Causal gene(s):** ATP11A
- **OMIM:** OMIM:619851
- **Synonyms:** HLD24; ATP11A-related hypomyelinating leukodystrophy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypomyelinating Leukodystrophy 24** covering all of the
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

I'm pulling the remaining primary sources now: the HLD24 patient guide, the second case report (PMID 39432785), and the ATP11A hearing-loss and mechanism papers.

# Hypomyelinating Leukodystrophy 24 (HLD24; OMIM 619851; MONDO:0859242), caused by heterozygous gain-of-function missense variants in *ATP11A*: research report

**Scope and limits.** This report covers the disorder defined by MONDO:0859242 and OMIM 619851. Its causal gene is ***ATP11A*** (ATPase phospholipid transporting 11A, chromosome 13q34, gene OMIM 605868). *ATP11A* encodes a P4-ATPase that moves phosphatidylserine across the plasma membrane.

Direct NCBI E-utilities access was not available in this run. Evidence came from web search, publisher pages, Europe PMC and PMC full text, Genomics England PanelApp, and the Unique (Rare Chromosome Disorder Support Group) patient guide. Several full texts could only be read in part, and where a detail is unverified it is flagged.

The disease has been described in **fewer than 10 people** (Unique, 2025). Many template sections, such as epidemiology, treatment trials, pharmacogenomics and epigenetics, therefore have **no disease-specific data**, and those sections say so.

---

## 1. Disease information

**Overview.** HLD24 is an ultra-rare, autosomal dominant neurodevelopmental and neurodegenerative leukodystrophy. All reported cases arose from de novo heterozygous missense variants in *ATP11A*.

- MedGen and OMIM describe it this way: "Hypomyelinating leukodystrophy-24 (HLD24) is an autosomal dominant disorder characterized by global developmental delay and neurologic deterioration" ([MedGen 1805365](https://www.ncbi.nlm.nih.gov/medgen/1805365)).
- The first case: "We identified a de novo heterozygous point mutation of the ATP11A gene in a patient with developmental delay and neurological deterioration" (Segawa et al., *J Clin Invest* 2021;131(18):e148005, **PMID 34403372**, DOI 10.1172/JCI148005, [PMC8439608](https://pmc.ncbi.nlm.nih.gov/articles/PMC8439608)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| OMIM (phenotype) | 619851 | [MGI disease page](https://www.informatics.jax.org/disease/OMIM:619851), PanelApp |
| OMIM (gene) | 605868 (*ATP11A*) | [PanelApp](https://panelapp.genomicsengland.co.uk/panels/476/gene/ATP11A/) |
| MONDO | MONDO:0859242 | PanelApp |
| DOID | DOID:0070406 | [Disease Ontology](https://disease-ontology.org/term/DOID:0070406) |
| MedGen / UMLS CUI | 1805365 / C5676974 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1805365), [GTR](https://www.ncbi.nlm.nih.gov/gtr/conditions/C5676974) |
| KEGG | H00679 (grouped under "Hypomyelinating leukodystrophy") | [KEGG](https://www.kegg.jp/entry/H00679) |
| Orphanet | No HLD24-specific ORPHA code retrieved; likely falls under the broader hypomyelinating leukodystrophy grouping | Not verified |
| ICD-10 / ICD-11 | No specific code. Leukodystrophies generally map to ICD-10 E75.2x / ICD-11 8A44 (not verified for HLD24) | Not verified |
| MeSH | No specific descriptor; parent concept "Leukoencephalopathies" / "Hereditary Central Nervous System Demyelinating Diseases" | Not verified |

**Synonyms:** HLD24; Leukodystrophy, hypomyelinating, 24; ATP11A-related hypomyelinating leukodystrophy.

**Data provenance:** The knowledge comes from individual-patient case reports (n = 3 published HLD24 probands with hypomyelination, plus related cases), not from registries or EHR-scale aggregation.

**Allelic disorders of the same gene, with different mechanisms (keep separate):**
- **Deafness, autosomal dominant 84 (DFNA84 / DFNA33 locus).** Caused by splice and frameshift variants. "Autosomal dominant non-syndromic hearing loss maps to DFNA33 (13q34) and co-segregates with splice and frameshift variants in ATP11A, a phospholipid flippase gene" (*Hum Genet* 2022, **PMID 35278131**, [link](https://link.springer.com/article/10.1007/s00439-022-02444-x)).
- **Auditory neuropathy, autosomal dominant 2 (AUNA2).** Caused by a 5.5-kb deletion. "By whole-genome sequencing, we now detected a 5500 bp deletion in ATP11A on chromosome 13q34", and the altered C-terminus "loses its flippase activity for phosphatidylserine" (*Hum Mol Genet* 2023;32(7):1083-1089, **PMID 36300302**).
- **ATP11A-related refractory focal epilepsy without leukodystrophy.** Ye et al., *J Med Genet* 2025;62(6):396-404, **PMID 40185629**.

---

## 2. Etiology

**Causal factors**
- The disease is genetic. It is caused by de novo, heterozygous, germline missense variants in *ATP11A* that alter which lipids the flippase transports. The variants confer gain of function (neomorphic): the mutant pump gains the ability to move phosphatidylcholine.
- Segawa et al. 2021: "ATP11A translocates phosphatidylserine (PtdSer), but not phosphatidylcholine (PtdCho)... The mutation (Q84E) in the first transmembrane segment allowed ATP11A to flip PtdCho" (PMID 34403372).
- Calianese et al. 2024: "These mutations, situated near the predicted phospholipid exit site, similarly confer the ability for ATP11A to recognize PtdCho as a substrate" (*PNAS* 121(44):e2415755121, **PMID 39432785**, PMC11536178).

**Genetic risk factors**
- The only known risk factor is a de novo missense variant at specific residues: p.Gln84Glu, p.Glu114Gly and p.Ser399Leu (see Section 4).
- No susceptibility loci, GWAS signals or modifier genes are known.

**Environmental risk factors:** None known. The Unique guide states that the change "is not due to any lifestyle, dietary or environmental factors" ([Unique HLD24 guide, 2025](https://rarechromo.org/media/singlegeneinfo/Single%20Gene%20Disorder%20Guides/ATP11A%20-%20HLD24.pdf)).

**Protective factors:** None identified, genetic or environmental.

**Gene–environment interactions:** None described.
- In the first case, aspiration pneumonia coincided with acceleration of the neurological decline (PMID 34403372). This is a clinical association, not a demonstrated gene–environment interaction.
- No CTD entries specific to HLD24 were retrieved.

---

## 3. Phenotypes

Five individuals carry the three known HLD24-associated variants (Q84E, E114G and S399L ×2). Four of them had abnormal brain imaging: three with hypomyelination and one with severe atrophy and hypomyelination. Patient 2 of Calianese et al. had a normal MRI at age 11. The frequencies below are counted out of these five carriers and are therefore only indicative.

| Phenotype | Suggested HPO | Type | Onset | Severity / course | Frequency (n/5) | Source |
|---|---|---|---|---|---|---|
| CNS hypomyelination | HP:0003429 | Imaging sign | Childhood–adolescence (detected at ages 9 and 19; congenital/infantile in Q84E) | Progressive (appears after earlier normal MRIs) | 3/5 (Q84E, E114G, S399L pt 1) | PMID 34403372; PMID 39432785 |
| Progressive lower-limb spasticity | HP:0002061 (lower limb spasticity); HP:0007020 (progressive spastic paraplegia) | Sign | Childhood | Progressive | 3/3 Calianese patients; Q84E patient had limb stiffness and contractures | PMID 39432785 |
| Toe walking / gait abnormality | HP:0040129; HP:0001288 | Sign | Childhood | Progressive | 3/3 Calianese | PMID 39432785 |
| Peripheral axonal polyneuropathy | HP:0003477; HP:0007078 (axonal) | Sign / electrophysiology | Childhood–adult | Mild–moderate | 3/5 (Q84E, E114G, S399L pt 2) | PMID 34403372; PMID 39432785 |
| Seizures / epilepsy | HP:0001250 | Sign | Neonatal (2 weeks, Q84E); later (E114G) | Variable | 2/5 | PMID 34403372; PMID 39432785 |
| Global developmental delay, profound | HP:0001263; HP:0012736 | Symptom | Infancy | Severe (DQ 13 at age 2, Q84E) | 1/5 | PMID 34403372 |
| Developmental regression / loss of milestones | HP:0002376 | Symptom | School age | Progressive | 1/5 (Q84E); intellectual regression also in E114G per Ye 2025 | PMID 34403372; PMID 40185629 |
| Intellectual disability | HP:0001249 (mild HP:0001256) | Symptom | Childhood | Mild (E114G) to profound (Q84E); 2/5 normal intelligence | 2/5 | PMID 39432785 |
| Cerebral atrophy with ventriculomegaly | HP:0002059; HP:0002119 | Imaging | Childhood / adult | Severe, "nonprogressive" on repeat MRI (Q84E); later atrophy in E114G | 2/5 | PMID 34403372; PMID 39432785 |
| Thin corpus callosum | HP:0002079 | Imaging | — | — | 1/5 | PMID 34403372 |
| Enlarged subarachnoid space | HP:0012704 | Imaging | — | — | 1/5 | PMID 34403372 |
| Congenital/early cataract | HP:0000518 | Sign | Infancy | — | 1/5 | PMID 34403372 |
| Mild hypothyroidism | HP:0000821 | Laboratory | Infancy | Mild | 1/5 | PMID 34403372 |
| Severe short stature (−4.6 SD) and microcephaly (OFC −4.0 SD) | HP:0004322; HP:0000252 | Physical | — | Severe | 1/5 | PanelApp curator note on PMID 34403372 |
| Limb flexion contractures; neck/limb rigidity | HP:0001371; HP:0002063 | Sign | Adolescence | — | 1/5 | PMID 34403372 |
| Areflexia | HP:0001284 | Sign | — | — | 1/5 | PMID 34403372 |
| Tongue fasciculations | HP:0001308 | Sign | — | — | 1/5 | PMID 34403372 |
| Absent visual fixation/tracking | HP:0007663 (or HP:0000529 for reduced visual acuity) | Sign | — | — | 1/5 | PMID 34403372 |
| Reduced CD19+ B cells (1.0%) | HP:0010976 | Laboratory | — | Immunoglobulins normal | 1/5 | PMID 34403372 |
| Respiratory failure requiring ventilation; aspiration pneumonia | HP:0002878; HP:0011951 | Complication | Adolescence (bedridden and ventilated by 18 y) | Severe | 1/5 | PMID 34403372 |
| Ataxic gait / balance problems | HP:0002066 | Sign | — | — | Listed in patient guide | Unique 2025 |

**Quality of life.** No EQ-5D, SF-36 or other formal QoL data exist.
- In the most severe (Q84E) case, the patient became bedridden and ventilator-dependent by 18 years (PMID 34403372).
- In the milder S399L/E114G cases, the main burden is progressive spastic gait and neuropathy, with intelligence preserved or mildly reduced (PMID 39432785).

**Phenotypic spectrum.** Ye et al. 2025 (PMID 40185629) reported two de novo variants, p.Lys812Ile and p.Trp1036Cys, that cause refractory focal epilepsy with normal MRI and cognition. They pooled these with the HLD24 cases and concluded that variants on or near transmembrane regions associate with more severe, multi-system phenotypes. It is unresolved whether the epilepsy-only cases belong under HLD24.

---

## 4. Genetic and molecular information

**Gene:** *ATP11A*.
- HGNC symbol ATP11A; HGNC ID 13552 (not verified this session); NCBI Gene 23250 (KEGG hsa:23250, [KEGG](https://www.kegg.jp/entry/hsa:23250)); OMIM 605868; locus 13q34.
- Protein: phospholipid-transporting ATPase IH, a P4-ATPase that forms an obligate complex with CDC50A (TMEM30A). GeneCards describes it as translocating PS and PE to the inner leaflet to maintain plasma-membrane asymmetry ([GeneCards](https://www.genecards.org/card/ATP11A)).

**Reported HLD24 and HLD24-spectrum variants (all heterozygous, germline, de novo)**

| Variant (protein) | cDNA | Domain | Patients | Functional effect | Source |
|---|---|---|---|---|---|
| p.Gln84Glu (Q84E) | c.250C>G (exon 3) | TM1, substrate entry site | 1 (Japanese male) | Gains PtdCho flipping; PS/PE flipping retained; mouse knock-in lethal | PMID 34403372 |
| p.Glu114Gly (E114G) | c.341A>G | Near phospholipid exit site | 1 (US male) | Gains PtdCho flipping; surface SM ↑ | PMID 39432785 |
| p.Ser399Leu (S399L) | c.1196C>T | Near phospholipid exit site | 2 unrelated (Canada M; Hungary F) | Gains PtdCho flipping; surface SM ↑ | PMID 39432785 |
| p.Lys812Ile | c.2435A>T (NM_032189.4) | — | 1 (focal epilepsy only) | In silico only | PMID 40185629 |
| p.Trp1036Cys | c.3108G>T (NM_032189.4) | — | 1 (focal epilepsy only) | In silico only | PMID 40185629 |

- **Transcripts.** Calianese et al. use NM_015205.3 as the reference. Ye et al. use NM_032189.4. The two are alternative isoforms, so check the nomenclature against the matching transcript.
- **Variant type.** All are missense.
- **ACMG/ClinVar classification.** Not retrieved this session. PanelApp rates *ATP11A* "Green (high evidence)" for HLD24 with monoallelic inheritance (panel v7.15, March 2026). The curator comment says three heterozygous variants were found "in four unrelated cases" ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/476/gene/ATP11A/)).
- **Population frequency.** Because all variants are de novo, they are expected to be absent from gnomAD. gnomAD was not checked directly.
- **Functional class: gain of function (neomorphic substrate specificity), with a dominant effect.**
  - Segawa et al. "concluded that the heterozygous mutation acts dominantly" (PMID 34403372).
  - Loss of function does not cause HLD24. Heterozygous truncating, splice and deletion alleles instead cause late-onset hearing loss or auditory neuropathy (PMIDs 35278131, 36300302).
  - Graham's commentary on Calianese et al. is titled "The danger of flipping an outside lipid to the inside" (*PNAS* 2024, **PMID 39680784**).

**Not reported for HLD24:** modifier genes, epigenetic contributions, and chromosomal abnormalities or CNVs as a cause.

---

## 5. Environmental information

- **Environmental factors:** None known.
- **Lifestyle factors:** None known.
- **Infectious agents:** None causal. Aspiration pneumonia was a secondary complication that coincided with deterioration in the Q84E patient (PMID 34403372).

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **A de novo heterozygous missense variant arises in *ATP11A*** (Q84E in TM1; E114G or S399L near the exit site). *Human genetic, PMIDs 34403372, 39432785.*
2. → The variant **results in an altered substrate-binding pocket**, at the entry gate (Q84E) or the exit site (E114G, S399L). *Molecular dynamics: PtdCho binds at the entry site for Q84E, and E114G/S399L raise PtdCho affinity in an ATP11C model. Computational.*
3. → This **leads to neomorphic, ATP-dependent flipping of phosphatidylcholine** from the outer to the inner leaflet. Normal PS/PE flipping is retained. The activity is orthovanadate-sensitive, and the purified Q84E enzyme is activated by POPC. *In vitro, W3 Atp11a/Atp11c double-knockout cells.*
4. → This **results in loss of plasma-membrane PtdCho asymmetry**: outer-leaflet PtdCho falls and outer-leaflet sphingomyelin rises.
   - E114G and S399L cells bound 13.1- and 11.6-fold more of the SM probe lysenin.
   - The cells were lysed by neutral sphingomyelinase at about 10-fold lower concentration.
   - *In vitro, PMIDs 34403372, 39432785.*
5. → **Compensatory and secondary lipid remodelling.** SGMS1 (sphingomyelin synthase 1) is upregulated 6.5–14.6-fold, and accessible cholesterol is reduced (PFO-D4 binding 3.1–3.6-fold lower). Altered cholesterol homeostasis and slower cell growth follow. *In vitro, PMID 39432785; PMID 34403372.*
   - **Branch A, CNS:** In Q84E knock-in mouse embryos, MALDI imaging mass spectrometry showed "a marked increase in SM" in the brain (PMID 34403372). Pyknotic neurons in the E14 medulla and about 4-fold more TUNEL-positive (apoptotic) foci in neonatal brain were reported (PMID 34403372, partially verified).
   - **Branch B, myelin (inferred):** Myelin is unusually rich in cholesterol and sphingolipids. Disturbed PC/SM/cholesterol balance in oligodendrocyte membranes is inferred to impair myelin formation and maintenance, leading to hypomyelination. *Inferred. No oligodendrocyte or myelin experiments have been reported.* The Unique guide states that this change "disrupts formation of the myelin sheath", which is an interpretive lay summary.
   - **Branch C, peripheral nerve:** Axonal polyneuropathy is seen in 3 of 5 patients. The mechanism is presumed to be analogous, through axonal or Schwann-cell membrane disruption. *Inferred.*
6. → **Neuronal dysfunction and loss** results in seizures, developmental delay or regression, cerebral atrophy and ventriculomegaly. Corticospinal or white-matter involvement results in progressive spastic paraparesis.
7. → **Clinical progression** may track the rise in *ATP11A* brain expression with age. Ye et al. 2025 proposed this as the reason all patients worsened over time (PMID 40185629). *Hypothesis.*

### Checklist of mechanism categories

- **Pathways.** Plasma-membrane phospholipid asymmetry and phospholipid translocation (Reactome "Ion transport by P-type ATPases" / phospholipid translocation). Sphingomyelin biosynthesis (SGMS1). Cholesterol homeostasis.
  - Suggested GO: phospholipid translocation (GO:0045332); phosphatidylserine floppase/flippase activity (ATPase-coupled intramembrane lipid transporter activity GO:0140326); plasma membrane phospholipid scrambling contrast; sphingomyelin metabolic process (GO:0006684); cholesterol homeostasis (GO:0042632); myelination (GO:0042552); central nervous system myelination (GO:0022010); neuronal apoptotic process (GO:0051402).
- **Protein dysfunction.** Altered substrate specificity (neomorph). The protein is expressed and trafficked to the plasma membrane at normal levels, without misfolding (PMID 39432785). The mutant allele is transcribed as efficiently as wild type in patient fibroblasts (PMID 34403372).
- **Metabolic and lipid changes.**
  - Q84E is reported to reduce cholesteryl esters by more than 70% and to roughly double SM. These figures come from the partially read full text and are **unverified**.
  - Suggested ChEBI: phosphatidylcholine (CHEBI:16110), sphingomyelin (CHEBI:17636), phosphatidylserine (CHEBI:18303), phosphatidylethanolamine (CHEBI:16038), cholesterol (CHEBI:16113).
- **Immune involvement.** Reduced CD19+ B cells in one patient (PMID 34403372). Its significance is unknown.
- **Tissue damage.** Neuronal apoptosis in mouse. Membrane fragility shown by sphingomyelinase sensitivity in vitro.
- **Epigenetics, omics, single-cell, spatial, CRISPR screens.** Nothing disease-specific has been reported. The only omics-type datum is MALDI-IMS lipid imaging in the mouse.
- **Cell types (CL).** Neuron (CL:0000540); oligodendrocyte (CL:0000128; inferred); Schwann cell (CL:0002573; inferred); B cell (CL:0000236; lab finding). In the related hearing phenotype, cochlear hair cells (CL:0000202) are affected (PMID 40223426, zebrafish).

---

## 7. Anatomical structures affected

- **Primary organ.** Brain and central nervous system (UBERON:0000955, UBERON:0001017), including:
  - cerebral white matter (UBERON:0002437)
  - corpus callosum (UBERON:0002336)
  - lateral ventricles (UBERON:0002285), which are enlarged
  - cerebral cortex (UBERON:0000956), which is atrophic
- **Peripheral nervous system.** Peripheral nerve (UBERON:0001021), with axonal neuropathy; sural nerve biopsy in Calianese Patient 2.
- **Secondary involvement.**
  - Eye: lens (UBERON:0000965), with cataract
  - Thyroid gland (UBERON:0002046), with mild hypothyroidism
  - Respiratory system, through aspiration and ventilation dependence
  - Musculoskeletal system, with contractures
  - Growth, with short stature
- **Subcellular (GO CC).** Plasma membrane (GO:0005886); the ATP11A–CDC50A complex sits at the plasma membrane (PMID 39432785); outer leaflet of plasma membrane (GO:0009897 / cell surface); myelin sheath (GO:0043209; inferred).
- **Laterality.** Hypomyelination, spasticity and neuropathy are bilateral and symmetric. The S399L and E114G cases had "bilateral hypomyelination" (PMID 39432785).

---

## 8. Temporal development

- **Onset.** Onset is mostly in early childhood.
  - Severe Q84E form: neonatal onset, with epilepsy at 2 weeks of age (PMID 34403372).
  - E114G and S399L forms: "Initial growth and psychomotor development appeared normal", followed by toe walking and progressive lower-extremity spasticity in childhood (PMID 39432785).
- **Onset pattern:** Insidious.
- **Progression:** Progressive and lifelong.
  - Q84E: walked with a walker until elementary school, then "gradually lost developmental milestones" and was bedridden and ventilated by 18 years. Imaging atrophy was described as "nonprogressive" on repeated MRI (PMID 34403372).
  - E114G: hypomyelination appeared at 19 years after earlier normal MRIs, with later atrophy (PMID 39432785).
  - Ye et al. state that all pooled patients worsened over time (PMID 40185629).
- **Stages:** Not defined.
- **Remission:** None reported.
- **Critical periods:** None defined. A rise in *ATP11A* expression with brain maturation has been proposed as a window of vulnerability (PMID 40185629; hypothesis).

---

## 9. Inheritance and population

- **Inheritance:** Autosomal dominant. All reported cases are de novo (PMIDs 34403372, 39432785; Unique 2025). PanelApp lists the mode as "MONOALLELIC, autosomal or pseudoautosomal, NOT imprinted".
- **Prevalence and incidence:** Unknown. Fewer than 10 individuals have been reported, and the condition is described as ultra-rare (Unique 2025).
- **Penetrance:** Not determined. The cases being de novo implies high penetrance for these specific alleles.
- **Expressivity:** Highly variable.
  - Q84E: profound developmental delay leading to ventilator dependence.
  - S399L: two patients with average intelligence. One had hypomyelination with normal nerve studies; the other had a normal MRI with axonal neuropathy (PMID 39432785).
- **Genetic anticipation, founder effects, carrier frequency, consanguinity:** Not applicable or not known. The first patient's parents were non-consanguineous.
- **Germline mosaicism:** Theoretical recurrence risk only. The Unique guide notes "a small chance... due to something called germline mosaicism".
- **Demographics:**
  - Patients come from Japan, Canada, Hungary, the USA, and China (the last for the epilepsy-only cases).
  - Sex: 4 male and 1 female among the five carriers of the three HLD24-associated variants. This small count does not suggest any sex bias.

---

## 10. Diagnostics

- **Imaging.**
  - Brain MRI shows T2-hyperintense, diffuse bilateral hypomyelination, often with cerebral atrophy, ventriculomegaly and a thin corpus callosum (PMIDs 34403372, 39432785).
  - MRI can be normal early in the course (Calianese Patient 3 had earlier normal MRIs; Patient 2 had a normal MRI at age 11), so repeat imaging may be needed.
- **Electrophysiology.**
  - EEG: In the Q84E patient it later showed "no prominent epileptic activity". Focal spikes appear in the epilepsy-spectrum cases (PMID 40185629).
  - EMG and nerve conduction studies: axonal neuropathy in 3 of 5 carriers.
- **Biopsy.** A sural nerve biopsy suggested axonal neuropathy (PMID 39432785).
- **Laboratory.** There is no specific biochemical marker. Thyroid function testing and lymphocyte subsets may be considered, based on the findings in the first case.
- **Research-only functional assays** that can support variant pathogenicity:
  - NBD-PC uptake in ATP11A-expressing cells
  - lysenin binding (surface SM)
  - sphingomyelinase sensitivity
- **Genetic testing.**
  - Trio exome or genome sequencing is the established route. All cases were found by exome sequencing with parental Sanger confirmation (PMIDs 34403372, 39432785, 40185629).
  - *ATP11A* is a Green gene on Genomics England panels for hypomyelinating leukodystrophy (panel 476) and inherited white-matter disorders (panel 42). It is also on Australian PanelApp panel 298.
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant to the causal variants, but may help with the differential.
- **Differential diagnosis.** Other hypomyelinating leukodystrophies, for example:
  - *PLP1* (Pelizaeus–Merzbacher disease)
  - *POLR3A/B* (4H syndrome)
  - *TUBB4A*
  - *PI4KA*
  - *ATP8A2* (another P4-ATPase; recessive cerebellar ataxia, mental retardation and disequilibrium syndrome; see PMC11118633)

  Further differentials are hereditary spastic paraplegias and other causes of epileptic encephalopathy. The distinguishing features of HLD24 are de novo *ATP11A* missense variants, combined spastic paraparesis with polyneuropathy, and cataract.
- **Screening:** None. Newborn and carrier screening are not applicable.

---

## 11. Outcome and prognosis

- **Survival:** No data. Patients have been reported alive at ages 15 to 33 years. The Q84E patient was ventilator-dependent at 26 years (PMIDs 34403372, 39432785).
- **Morbidity:**
  - Severe form: loss of ambulation, contractures, respiratory failure and aspiration.
  - Milder form: progressive spastic gait and neuropathy with preserved cognition.
- **Prognostic factors (hypothesis):** Variant location. Transmembrane or entry-site variants such as Q84E have been associated with more severe disease than non-transmembrane variants (PMID 40185629).
- **Not available:** Formal QoL measures and prognostic biomarkers.

---

## 12. Treatment

- **No disease-modifying therapy exists.** "HLD24 cannot be cured at the present time" (Unique 2025).
- **Pharmacotherapy:** Symptomatic only.
  - Antiseizure medications. The epilepsy-spectrum cases were refractory (PMID 40185629).
  - Antispasticity agents (not specifically reported).
  - Thyroid hormone replacement as needed.
- **Supportive care and rehabilitation** (Unique 2025):
  - multidisciplinary follow-up
  - speech and swallowing therapy
  - occupational therapy
  - physiotherapy
  - augmentative and alternative communication (AAC)
  - educational support
  - respiratory support (mechanical ventilation in the severe case, PMID 34403372)
- **Suggested NCIT intervention terms:** Physical Therapy (C17101), Occupational Therapy (C16976), Speech Therapy (C17205), Mechanical Ventilation (C70909), Anticonvulsant Agent (C264), Genetic Counseling (C16627). These term IDs were not verified this session.
- **Advanced therapeutics:**
  - No gene, RNA or cell therapy or clinical trials were found.
  - Because the mechanism is a dominant gain of function, a conceptually rational approach would be allele-specific silencing of the mutant allele, for example with an ASO or siRNA. This is speculative and has not been tested.
  - The hearing-loss literature notes that surface PS "can be pharmaceutically targeted" (PMID 35278131). That point concerns loss of function and does not transfer to HLD24.
- **Pharmacogenomics:** None.

---

## 13. Prevention

- **Primary prevention:** Not possible, because the variants are sporadic de novo events.
- **Genetic counselling:** Recurrence risk is low but not zero, because of possible parental germline mosaicism (Unique 2025). Prenatal diagnosis or preimplantation genetic testing (PGT-M) could be offered for a known familial variant. This is standard practice and not HLD24-specific.
- **Tertiary prevention:**
  - Aspiration prevention, including swallowing assessment
  - Contracture management
  - Seizure control
  - Thyroid and eye (cataract) surveillance, inferred from the first case's phenotype
- **Not applicable:** Vaccination, public-health measures and environmental interventions.

---

## 14. Other species and natural disease

- **Naturally occurring disease:** No *ATP11A* leukodystrophy is described in OMIA or found in this search.
- **Orthologues:** Mouse *Atp11a* and zebrafish *atp11a*. NCBI Gene IDs were not retrieved this session; the human gene is 23250.
- **Zebrafish:** Loss-of-function zebrafish show fewer stereocilia, fewer neuromast hair cells and smaller photoreceptor outer segments. "Mutations in ATP11A have been described in individuals with sensorineural hearing loss and neurological deterioration" (*J Cell Sci* 2025;138(10), **PMID 40223426**).
  - This is a loss-of-function model of the hearing and eye phenotypes, not of HLD24.
- **Zoonotic potential:** None.

---

## 15. Model organisms

| Model | Genetics | Phenotype | Relevance to HLD24 | Source |
|---|---|---|---|---|
| **Mouse Atp11a Q84E conditional knock-in** (Atp11a^fl; Cre-induced c.250C>G, CAG-Cre) | Heterozygous gain of function | Perinatal lethality: "80% of mutant mice died within 1 week of birth"; survivors had growth retardation, tremors, abnormal gait, hindlimb clasping; reduced brain volume (421.7 vs 495.4 mm³) with dilated ventricles at 11 weeks; brain SM ↑ (MALDI-IMS); neuronal apoptosis | **Best model.** Recapitulates the dominant neurological disease, cerebral atrophy and ventriculomegaly. Myelin histology was not reported in the verified text | PMID 34403372 |
| Mouse *Atp11a* null | Loss of function | Embryonic death around E14.5 with thin-walled heart ventricles and defective placental labyrinth and syncytiotrophoblast fusion | Shows the gene is essential. Mechanism (LoF) differs from HLD24 | *PNAS* 2022;119(18):e2200582119, **PMID 35476530** |
| Mouse conditional *Atp11a* knockout (inner ear) | Loss of function | Progressive loss of auditory compound action potentials | Hearing-loss allelic disorder | PMID 36300302 |
| Zebrafish *atp11a* LoF | Loss of function | Ear and eye structural degeneration | Hearing and eye phenotypes | PMID 40223426 |
| **W3 mouse T-lymphoma Atp11a⁻/⁻Atp11c⁻/⁻ cells** expressing human WT or mutant ATP11A | In vitro | PtdCho flipping, surface SM ↑, cholesterol ↓, sphingomyelinase hypersensitivity, SGMS1 ↑ | Main mechanistic platform for variant testing | PMIDs 34403372, 39432785 |
| Patient fibroblasts | Ex vivo | Mutant allele transcribed equally to wild type | Allelic expression | PMID 34403372 |
| BeWo trophoblast ATP11A/ATP11C-deficient cells | In vitro | Loss of PS flipping and cell fusion | Physiological function | PMID 35476530 |

**Model limitations**
- The knock-in mouse is more severe than most patients (perinatal lethality).
- Oligodendrocyte and myelin phenotyping has not been reported, so the *hypomyelination* mechanism remains unproven.
- No iPSC-derived oligodendrocyte or organoid models exist.

**Resources:** MGI disease page for OMIM:619851 ([MGI](https://www.informatics.jax.org/disease/OMIM:619851)).

---

## Key evidence items (PMIDs)

| PMID | Citation | Evidence type | Key quote / finding |
|---|---|---|---|
| 34403372 | Segawa K, Kikuchi A, … Kure S, Nagata S. *J Clin Invest* 2021;131(18):e148005 | Human, in vitro, mouse | "The mutation (Q84E) in the first transmembrane segment allowed ATP11A to flip PtdCho" |
| 39432785 | Calianese DC, … Nagata S. *PNAS* 2024;121(44):e2415755121 | Human (3 patients), in vitro, computational | "These mutations, situated near the predicted phospholipid exit site, similarly confer the ability for ATP11A to recognize PtdCho as a substrate" |
| 39680784 | Graham TR. *PNAS* 2024;121(52):e2421371121 | Commentary | "The danger of flipping an outside lipid to the inside" |
| 40185629 | Ye Z-L, … Shi Y-W, Zhang L-B. *J Med Genet* 2025;62(6):396-404 | Human (2 new + 6 pooled patients) | "Two de novo heterozygous missense variants of ATP11A were identified in two unrelated patients" with refractory focal epilepsy |
| 35476530 | *PNAS* 2022;119(18):e2200582119 | Mouse, in vitro | Atp11a-null embryos die about E14.5; placental defect |
| 36300302 | *Hum Mol Genet* 2023;32(7):1083-1089 | Human, mouse (allelic AUNA2) | 5.5-kb deletion; "loses its flippase activity for phosphatidylserine" |
| 35278131 | *Hum Genet* 2022;141:431-444 | Human (allelic DFNA33/84) | Splice and frameshift variants co-segregate with hearing loss (journal details from a search summary) |
| 40223426 | *J Cell Sci* 2025;138(10) | Zebrafish | Atp11a is required for maintenance of eye and ear structure |

## Sources
- [Segawa et al. 2021, JCI (PMC8439608)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8439608)
- [JCI article page](https://www.jci.org/articles/view/148005)
- [Calianese et al. 2024, PNAS](https://www.pnas.org/doi/full/10.1073/pnas.2415755121), read through the [Europe PMC full-text API](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11536178/fullTextXML)
- [Ye et al. 2025, J Med Genet (ResearchGate)](https://www.researchgate.net/publication/390517875_De_novo_heterozygous_missense_variants_in_ATP11A_are_associated_with_refractory_focal_epilepsy)
- [Genomics England PanelApp, ATP11A (panel 476)](https://panelapp.genomicsengland.co.uk/panels/476/gene/ATP11A/)
- [PanelApp, inherited white matter disorders (panel 42)](https://panelapp.genomicsengland.co.uk/panels/42/gene/ATP11A)
- [PanelApp Australia](https://panelapp-aus.org/panels/298/gene/ATP11A/)
- [Unique HLD24 guide (2025)](https://rarechromo.org/media/singlegeneinfo/Single%20Gene%20Disorder%20Guides/ATP11A%20-%20HLD24.pdf)
- [MedGen 1805365](https://www.ncbi.nlm.nih.gov/medgen/1805365)
- [GTR C5676974](https://www.ncbi.nlm.nih.gov/gtr/conditions/C5676974)
- [MGI OMIM:619851](https://www.informatics.jax.org/disease/OMIM:619851)
- [Disease Ontology DOID:0070406](https://disease-ontology.org/term/DOID:0070406)
- [KEGG H00679](https://www.kegg.jp/entry/H00679)
- [KEGG hsa:23250](https://www.kegg.jp/entry/hsa:23250)
- [GeneCards ATP11A](https://www.genecards.org/card/ATP11A)
- [Hum Genet 2022 (DFNA33)](https://link.springer.com/article/10.1007/s00439-022-02444-x)
- [PubMed 35278131](https://pubmed.ncbi.nlm.nih.gov/35278131/)
- [Europe PMC REST records for PMIDs 35476530, 36300302, 40223426, 39680784, 40185629](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ATP11A&format=json)
- [ATP8A2 comparison preprint (PMC11118633)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11118633)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 13 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 4 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 14 |
| On topic | 9 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:34403372` *(abstract only)*: "We identified a de novo heterozygous point mutation of the ATP11A gene in a patient with developmental delay and neurological deterioration"
  - closest text in source: "Here, we detected a de novo heterozygous point mutation of ATP11A in a patient with developmental delays and neurological deterioration"
- `PMC:PMC8439608` *(abstract only)*: "We identified a de novo heterozygous point mutation of the ATP11A gene in a patient with developmental delay and neurological deterioration"
  - closest text in source: "Here, we detected a de novo heterozygous point mutation of ATP11A in a patient with developmental delays and neurological deterioration"
- `PMID:34403372` *(abstract only)*: "ATP11A translocates phosphatidylserine (PtdSer), but not phosphatidylcholine (PtdCho)... The mutation (Q84E) in the first transmembrane segment allowed ATP11A to flip PtdCho"
  - closest text in source: "ATP11A translocates phosphatidylserine (PtdSer), but not phosphatidylcholine (PtdCho), from the outer to the inner leaflet of plasma membranes, thereby maintaining the asymmetric distribution of PtdSer"
- `PMID:34403372` *(abstract only)*: "concluded that the heterozygous mutation acts dominantly"
  - closest text in source: "Here, we detected a de novo heterozygous point mutation of ATP11A in a patient with developmental delays and neurological deterioration"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1172/JCI148005`: "We identified a de novo heterozygous point mutation of the ATP11A gene in a patient with developmental delay and neurological deterioration"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 63 |
| Resolved | 62 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 21 |
| Terms named correctly | 9 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 9 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0859242` (3 mentions) - the report calls it "MONDO"; MONDO calls it **leukodystrophy, hypomyelinating, 24**
- `DOID:0070406` (5 mentions) - the report calls it "DOID"; DOID calls it **hypomyelinating leukodystrophy 24**
- `HP:0000518` (1 mention) - the report calls it "Congenital/early cataract"; HP calls it **Cataract**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001250` (1 mention) - the report calls it "Seizures / epilepsy"; HP calls it **Seizure**, and lists "Seizures" among its other names
- `HP:0002376` (1 mention) - the report calls it "Developmental regression / loss of milestones"; HP calls it **Developmental regression**, and lists "Loss of developmental milestones" among its other names
- `HP:0002079` (1 mention) - the report calls it "Thin corpus callosum"; HP calls it **Hypoplasia of the corpus callosum**, and lists "Hypoplastic corpus callosum" among its other names
- `HP:0012704` (1 mention) - the report calls it "Enlarged subarachnoid space"; HP calls it **Widened subarachnoid space**, and lists "Enlarged subarachnoid space" among its other names
- `HP:0000821` (1 mention) - the report calls it "Mild hypothyroidism"; HP calls it **Hypothyroidism**
- `HP:0010976` (1 mention) - the report calls it "Reduced CD19+ B cells (1.0%)"; HP calls it **Decreased total B cell count**, and lists "Reduction in B cell number" among its other names
- `HP:0002066` (1 mention) - the report calls it "Ataxic gait / balance problems"; HP calls it **Gait ataxia**, and lists "Ataxic gait" among its other names
- `GO:0045332` (1 mention) - the report calls it "Suggested GO: phospholipid translocation"; GO calls it **phospholipid translocation**
- `CHEBI:16110` (1 mention) - the report calls it "Suggested ChEBI: phosphatidylcholine"; CHEBI calls it **1,2-diacyl-sn-glycero-3-phosphocholine(1+)**, and lists "L-alpha-phosphatidylcholine" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.