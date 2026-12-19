---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T22:33:20.301863'
end_time: '2026-12-03T22:36:10.970755'
duration_seconds: 170.67
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Idiopathic Generalized Epilepsy
  mondo_id: MONDO:0005579
  category: Complex
  causal_genes: not recorded
  omim_id: OMIM:600669
  synonyms: hereditary idiopathic generalized epilepsy; EIG; IGE; epilepsy, idiopathic
    generalized; idiopathic generalised epilepsy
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
  web_search_requests: 24
  num_turns: 29
  total_cost_usd: 1.1560792
  session_id: 9393f429-4b1c-400e-949a-9326b8902312
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 28
  retrieval_calls: 25
  assistant_text_blocks: 2
citation_count: 29
reference_validation:
  total_references: 45
  verified: 45
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 2
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:11850474
  - PMID:21909233
  - PMID:25698972
  relevance_assessed: 45
  on_topic: 31
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 30
  verified: 28
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 8
  labels_matching: 2
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0005579
    reported_labels:
    - idiopathic generalized epilepsy
    - MONDO
    ontology_label: idiopathic generalized epilepsy
  labels_variant: 5
  unresolvable_prefixes:
  - OMIM
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Idiopathic Generalized Epilepsy
- **MONDO ID:** MONDO:0005579 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:600669
- **Synonyms:** hereditary idiopathic generalized epilepsy; EIG; IGE; epilepsy, idiopathic generalized; idiopathic generalised epilepsy
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Idiopathic Generalized Epilepsy** covering all of the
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

Searching for the remaining sources on epidemiology, treatment, CNVs, mechanisms and animal models.

# Idiopathic Generalized Epilepsy (IGE): Disease Characteristics Report

**Scope.** This report covers OMIM:600669 / MONDO:0005579 (idiopathic generalized epilepsy). It is a complex, polygenic disease group, not a single-gene disorder, so the template's "causal gene: not recorded" is correct. OMIM 600669 is a general heading. The susceptibility loci sit in separate numbered EIG entries, for example EIG1 at 8q24, EIG11 (#607628) and EIG18 (HCN4, #619521). MedGen lists EFHC1, CACNA1H, GABRB3, GABRA1, CLCN2 and CACNB4 as related genes ([MedGen C0270850](https://ncbi.nlm.nih.gov/medgen/C0270850); [KEGG H00808](https://www.kegg.jp/entry/H00808)). I follow the ILAE 2022 definition: IGE is a subgroup of genetic generalized epilepsy (GGE) made up of four syndromes:
- childhood absence epilepsy (CAE)
- juvenile absence epilepsy (JAE)
- juvenile myoclonic epilepsy (JME)
- epilepsy with generalized tonic-clonic seizures alone (GTCA)

**How this was researched.** Direct PubMed/E-utilities access was not available in this session, so all sources came from web search. I list a PMID only where I retrieved it. Where only a PMC ID or DOI was retrieved, I say so. I could not retrieve exact abstract wording reliably, so short quoted passages are the wording returned by search. Check them against the original abstracts before using them as exact quotes.

---

## 1. Disease Information

**Overview.** IGEs are common epilepsies of childhood through early adulthood. They have generalized seizures, normal neurological development in most patients, and generalized spike-wave discharges at 2.5–5.5 Hz on EEG. ILAE 2022 sets them out as a distinct subgroup of GGE. Patients with generalized seizures and this EEG pattern who do not meet the criteria for one of the four syndromes are classified as GGE (Hirsch et al., *Epilepsia* 2022;63(6):1475–1499, **PMID 35503716**, doi:10.1111/epi.17236; [Glasgow eprints](https://eprints.gla.ac.uk/270405); [Wiley summary](https://epilepsy.knowledgehub.wiley.com/redefining-idiopathic-generalised-epilepsy-syndromes)). The authors say the subgrouping may improve diagnosis, reduce unnecessary investigations, and guide treatment, prognosis and clinical-trial design.

**Identifiers**

| System | ID | Source |
|---|---|---|
| OMIM | 600669 (EIG); numbered susceptibility loci EIG1–EIG18+ (e.g., 607628 EIG11, 619521 EIG18) | MedGen / OMIM mirrors |
| MONDO | MONDO:0005579 | Template-supplied; I did not verify it in this session |
| ICD-10 | G40.3 "Generalized idiopathic epilepsy and epileptic syndromes" | [gesund.bund.de](https://gesund.bund.de/en/icd-code-suche/g40-3), [AAPC](https://aapc.com/codes/icd-10-codes/G40.3) |
| MeSH | D004829 "Epilepsy, Generalized"; supplementary concept C562694 "Epilepsy, Idiopathic Generalized" | [MeSH D004829](https://meshb.nlm.nih.gov/record/ui?ui=D004829), [MeSH C562694](https://meshb.nlm.nih.gov/record/ui?ui=C562694) |
| MedGen | C0270850 | [MedGen](https://ncbi.nlm.nih.gov/medgen/C0270850) |
| KEGG | H00808 | [KEGG](https://www.kegg.jp/entry/H00808) |
| Orphanet / ICD-11 | Not retrieved in this session | — |

**Synonyms.** IGE; EIG; hereditary idiopathic generalized epilepsy; idiopathic generalised epilepsy. The broader category is genetic generalized epilepsy (GGE). Component syndromes: CAE (pyknolepsy), JAE, JME (Janz syndrome), and GTCA (formerly "generalized tonic-clonic seizures on awakening").

**Data source type.** Aggregated, disease-level resources (OMIM, MeSH, ILAE) plus cohort and consortium studies. No individual EHR data were used.

---

## 2. Etiology

**Causal factors.** The cause is mainly genetic and polygenic, with no single necessary gene.
- A 2012 exome study of 885 people with IGE found no single rare variant of large effect, which points to a complex architecture ([PMC3415540](https://pmc.ncbi.nlm.nih.gov/articles/PMC3415540)).
- **Common variants:** The ILAE Consortium on Complex Epilepsies GWAS (*Nature Genetics* 2023;55:1471–1482; doi:10.1038/s41588-023-01485-w; [PMC10484785](https://pmc.ncbi.nlm.nih.gov/articles/PMC10484785); PMID not retrieved) analysed 29,944 cases. It found 26 genome-wide significant loci, 19 of them specific to GGE, and 29 likely causal genes. The prioritized genes "implicate synaptic processes" and overlap with antiseizure-medication targets. "Common variants explain between 39.6% and 90% of genetic risk for GGE and its subtypes." No genome-wide significant loci were found for JAE (n=671) or GTCA (n=499).
- **Polygenic burden:** In 8,386 patients and 622,212 controls, the generalized-epilepsy polygenic risk score (PRS) was higher in generalized than in focal epilepsy. The top 0.5% of GE-PRS carried a 4.5–4.6-fold enrichment of generalized epilepsy. European-derived PRS did not predict epilepsy in Japanese-ancestry individuals (Leu et al., *Brain* 2019, **PMID 31608925**).
- **Ultra-rare variants:** Epi25 exome sequencing of 9,170 cases and 8,436 controls found that "inhibitory GABAA receptor genes were enriched for missense variants across all three classes of epilepsy," with no enrichment in excitatory receptor genes (**PMID 31327507**). The larger Epi25 study (20,979 cases, 33,444 controls; *Nat Neurosci* 2024; PMID not retrieved) implicated seven genes, three gene sets and four CNVs at exome-wide significance ([orbilu](https://orbilu.uni.lu/bitstream/10993/62172/1/Epi25-3.NatNeuro2024.pdf)). Koko et al. (*Epilepsia*) studied ultra-rare variants in 1,928 GGE cases versus 8,578 controls (PMID not retrieved).
- **Recurrent CNV:** 15q13.3 microdeletions were found in 12 of 1,223 IGE patients and 0 of 3,699 controls (joint P = 5.32×10⁻⁸) (Helbig et al., *Nat Genet* 2009;41:160–162; doi:10.1038/ng.292; [PMC3026630](https://pmc.ncbi.nlm.nih.gov/articles/PMC3026630)). The deletion behaves as a susceptibility factor with incomplete penetrance ([PMC3465696](https://pmc.ncbi.nlm.nih.gov/articles/PMC3465696)).

**Risk factors**
- **Genetic:** family history of epilepsy, high GGE-PRS, 15q13.3 deletion, and rare variants in GABA-A receptor genes, SLC2A1 and others (Section 4).
- **Age:** onset is in childhood or adolescence.
- **Sex:** female sex in JME has been examined as a modifier of seizure precipitants (BIOJUME consortium, *Sci Rep* 2022; [PMC8861057](https://pmc.ncbi.nlm.nih.gov/articles/PMC8861057)).

**Environmental factors (precipitants, not primary causes)**
- In 75 JME patients, stress (83%) and sleep deprivation (77%) were the most common self-reported precipitants. Flashing lights or playing games were reported by 15% (**PMID 15955714**).
- In the BIOJUME cohort, sleep deprivation was the most frequent precipitant and photosensitivity was present in 49%. Among females with absence seizures, alcohol was associated with seizures (OR 1.8, 95% CI 1.0–3.1) ([PMC8861057](https://pmc.ncbi.nlm.nih.gov/articles/PMC8861057)).

**Protective factors.** No protective genetic variants or environmental protective factors specific to IGE were found. Avoiding sleep deprivation and other triggers is a practical modifier of seizure occurrence, not of disease risk.

**Gene–environment interaction.** The best-supported example is photosensitivity: a genetically determined trait, the photoparoxysmal response, interacting with exposure to flashing light. Sex-specific trigger profiles in JME are a second example ([PMC8861057](https://pmc.ncbi.nlm.nih.gov/articles/PMC8861057)). No formal G×E studies (CTD or PheGenI) were retrieved.

---

## 3. Phenotypes

| Phenotype | Suggested HPO | Onset | Frequency / notes | Source |
|---|---|---|---|---|
| Typical absence seizures | HP:0011147 | CAE about 4–10 y; JAE adolescence | Defining feature of CAE/JAE; present in a subset of JME | ILAE 2022 (PMID 35503716) |
| Myoclonic seizures (morning, upper limb) | HP:0032794 / HP:0002123 | Adolescence | Required for JME | PMID 35503716 |
| Generalized tonic-clonic seizures | HP:0002069 | Childhood–adulthood | Required for GTCA; common in JME/JAE; occur later in some CAE patients (PMID 26311751) | — |
| Generalized spike-wave (2.5–5.5 Hz) / polyspike-wave on EEG | HP:0010850 (generalized spike-and-wave), HP:0002123-related | — | Diagnostic hallmark | PMID 35503716 |
| Photosensitivity / photoparoxysmal response | HP:0001250 + HP:0010834 (EEG with photoparoxysmal response) | Adolescence | 49% in a JME cohort | PMC8861057 |
| Seizures triggered by sleep deprivation | HP:0025286-class (seizure precipitant) | — | 77% in JME | PMID 15955714 |
| Impulsivity / executive dysfunction | HP:0100710 (impulsivity), HP:0033051 | — | Reduced response inhibition in a meta-analysis of 1,047 JME patients | PMC7818143 |
| Anxiety, mood disorders, psychosis | HP:0000739, HP:0100754 (mood), HP:0000709 | — | About 23% anxiety, 19% mood, 8% psychotic disorders in JME (review cited by Almane et al. 2020) | — |
| Attention deficit (also a drug effect) | HP:0007018 | Childhood | Attention dysfunction 49% on valproate vs 33% on ethosuximide in CAE | PMID 20200383 |

- **Course:** episodic seizures. Severity ranges from mild (self-limited CAE) to drug-resistant JME.
- **Quality of life:** psychosocial outcome is often poor, even in absence epilepsies considered benign ([PMC3999182](https://pmc.ncbi.nlm.nih.gov/articles/PMC3999182)). Frontal and executive deficits occur alongside average IQ in JME ([PMC7501547](https://pmc.ncbi.nlm.nih.gov/articles/PMC7501547), [PMC10390197](https://pmc.ncbi.nlm.nih.gov/articles/PMC10390197)). No IGE-specific EQ-5D or SF-36 data were retrieved.

---

## 4. Genetic / Molecular Information

**Architecture.** Multifactorial and polygenic. Rare variants of moderate-to-large effect are found in a minority of families.

| Gene (HGNC symbol) | Evidence | Variant / function | Source |
|---|---|---|---|
| GABRA1 | AD JME in a French-Canadian family | p.Ala322Asp (A322D) missense. Smaller GABA currents (loss of function); the mutant subunit is degraded before reaching the membrane | Cossette et al. *Nat Genet* 2002, **PMID 11992121**; [MedlinePlus](https://medlineplus.gov/genetics/gene/gabra1) |
| GABRG2 | Familial CAE with febrile seizures | p.Arg43Gln (R43Q); reduced surface expression; haploinsufficiency | Tan et al. PNAS 2007, **PMID 17947380** |
| GABA-A receptor genes as a group | Burden of ultra-rare missense variants | Missense enrichment | **PMID 31327507** |
| EFHC1 | JME | Five missense variants co-segregating in six families. The wild-type protein induces apoptosis in hippocampal neurons and the variants reduce this effect. Causality was later re-evaluated against ACMG criteria (54 variants) | Suzuki et al. *Nat Genet* 2004, **PMID 15258581**; [Genet Med 2016](https://www.nature.com/articles/gim201686) |
| CACNA1H (Cav3.2 T-type) | CAE susceptibility (Han Chinese cohort, n=118) | Missense variants; gating changes | Chen et al. *Ann Neurol* 2003;54:239–243 (PMID not retrieved); functional follow-up PMID 15888660 / 14729682 ("Gating effects of mutations in the Cav3.2 T-type calcium channel associated with CAE") |
| SLC2A1 (GLUT1) | Early-onset absence epilepsy and about 1% of IGE | Loss of function | 11 of 89 (12%) early-onset absence probands: Arsov et al. **PMID 23106342**; about 1% of IGE: **PMID 23280796**; rare in familial IGE: **PMID 22282645** |
| HCN4 | EIG18 (AD) | — | OMIM 619521 |
| CHRNA7 (15q13.3 region) | Leading candidate in the microdeletion | Deletion (CNV) | PMC3026630 |

- **ACMG classification and allele frequencies:** ClinVar and gnomAD were not queried in this session. Most IGE-associated rare variants act as risk factors and should not be assumed to be Mendelian pathogenic.
- **Origin:** variants are germline. No somatic role was found.
- **Modifiers:** polygenic background modifies rare-variant penetrance (PMID 31608925). Sex modifies the trigger profile in JME (PMC8861057).
- **Epigenetics:** evidence is limited and largely negative.
  - A whole-blood methylation study in 15 GGE trios is deposited as GEO GSE119684 ([PMC6368378](https://pmc.ncbi.nlm.nih.gov/articles/PMC6368378)).
  - BRD2 promoter methylation showed no association in GGE families (**PMID 29608786**).
  - A replication in 782 Europeans found uniformly low (<4.5%) BRD2 methylation (*Epilepsia* 2019, doi:10.1111/epi.14657).
- **Chromosomal abnormalities:** recurrent microdeletions at 15q13.3 (about 1% of IGE, PMC3026630). No aneuploidy is associated.

---

## 5. Environmental Information

- **Toxins and pollution:** no IGE-specific data were retrieved.
- **Lifestyle:** sleep deprivation, stress, alcohol and photic stimulation act as precipitants (PMID 15955714; PMC8861057).
- **Infectious agents:** not applicable.

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain**

1. **Inherited polygenic risk plus occasional rare variants** in synaptic and ion-channel genes (GABA-A receptor subunits, T-type Ca²⁺ channels, GLUT1) **lead to** a lower threshold for synchronous thalamocortical oscillation. Supporting evidence: human genetics (PMC10484785; PMID 31327507). The link from genotype to network threshold is *inferred*.
2. **Branch A – reduced GABAergic inhibition.** Loss-of-function GABRA1 or GABRG2 variants reduce receptor surface expression and GABA currents (PMID 11992121; PMID 17947380). This **results in** reduced cortical inhibition: GABA-A currents were reduced in cortical pyramidal neurons but not in the thalamic nuclei tested in the R43Q mouse.
3. **Branch B – altered T-type Ca²⁺ channel gating.** CACNA1H variants alter Cav3.2 gating (PMID 15888660). This *is inferred to* increase thalamic burst firing.
4. **Branch C – energy-substrate deficit.** SLC2A1 loss of function reduces glucose transport into the brain (PMID 23106342). This *is inferred to* impair network inhibition.
5. **Cortical hyperexcitability** in a focal region (perioral somatosensory cortex in rat models) **initiates** spike-wave discharges, which then **propagate** through the corticothalamic loop: the "cortical focus theory" (Meeren et al. **PMID 11850474**; Pinault & O'Brien **PMID 21909233**; Lüttjohann & van Luijtelaar **PMID 25698972**). This is demonstrated in animal models and extrapolated to humans.
6. **Thalamocortical oscillation** (cortex, thalamic reticular nucleus, thalamocortical relay neurons) **results in** bilateral synchronous 2.5–5.5 Hz spike-wave discharges.
7. **The resulting clinical seizures** depend on the regions recruited:
   - transient impaired awareness → absence seizures
   - motor cortex recruitment → myoclonus
   - widespread spread → generalized tonic-clonic seizures
8. **State-dependent triggers** (sleep–wake transition, sleep deprivation, photic stimulation) **lower the threshold** further, producing clustering on awakening (human clinical observation).
9. **Downstream consequences:**
   - frontal and executive dysfunction and psychiatric comorbidity (association shown; causality not established)
   - injury and SUDEP from generalized tonic-clonic seizures

**Pathways and GO terms**
- GO:0007214 gamma-aminobutyric acid signaling pathway
- GO:0050804 modulation of chemical synaptic transmission
- GO:0070509 calcium ion import
- GO:1904659 glucose transmembrane transport
- GO:0042391 regulation of membrane potential

**Cell types (CL)**
- cortical pyramidal neuron (CL:0000598)
- GABAergic interneuron (CL:0011005)
- thalamic reticular nucleus neuron and thalamocortical relay neuron (closest CL terms; IDs not verified)

**Tissue damage.** The IGEs are non-lesional and no primary tissue destruction is documented.

**Molecular profiling.** No transcriptomic, proteomic, metabolomic, single-cell or spatial datasets specific to IGE were retrieved. Integrative omics prioritization for the common epilepsies was reported by Mushunuri et al., *Epilepsia* 2025 ([orbilu](https://orbilu.uni.lu/bitstream/10993/66575/1/Epilepsia%20-%202025%20-%20Mushunuri%20-%20Genetic%20risk%20factor%20identification%20for%20common%20epilepsies%20guided%20by%20integrative%20omics%20data.pdf)).

---

## 7. Anatomical Structures Affected

- **Organ and system:** brain (UBERON:0000955), nervous system.
- **Key circuit:** cerebral cortex (UBERON:0000956), including the somatosensory cortex as the initiation zone in models (PMID 11850474). The thalamus (UBERON:0001897) and the thalamic reticular nucleus are also involved; CHRNA7 is highly expressed in the reticular thalamus (PMC3026630).
- **Subcellular (GO cellular component):** GABA-A receptor complex (GO:1902711), postsynaptic membrane (GO:0045211), voltage-gated calcium channel complex (GO:0005891), plasma membrane.
- **Lateralization:** bilateral and generalized.
- **Secondary involvement:** injury from seizures, and neuropsychiatric comorbidity.

---

## 8. Temporal Development

- **Onset:**
  - CAE in childhood
  - JAE and JME in adolescence
  - GTCA in adolescence to adulthood
  - 92.1% of adult IGE patients were diagnosed before age 25 (population study, *Eur J Neurol* 2020; MEDLINE mdl-31838768, PMID 31838768 likely but not confirmed)
- **Onset pattern:** acute and episodic.
- **Course:**
  - CAE often remits. About two-thirds of children enter long-term remission ([PMC3999182](https://pmc.ncbi.nlm.nih.gov/articles/PMC3999182)). In a Connecticut cohort, complete remission was 76% with ethosuximide versus 39% with valproate (doi:10.1111/epi.12551).
  - Long-term generalized tonic-clonic outcomes in the CAE trial cohort are reported in PMID 26311751.
  - JME is usually lifelong. About 78% (95% CI 52–94%) relapse after withdrawing medication, and prognosis did not improve over publication years (Stevelink et al. **PMID 30223294**; see also **PMID 33781581**).
- **Critical periods:** puberty and adolescence (onset of JME and JAE). The childbearing years matter for drug choice (Section 12).

---

## 9. Inheritance and Population

- **Frequency:**
  - About 15–20% of all epilepsies (Jallon & Latour 2005 review; PMID not retrieved).
  - Adult incidence 2.9 per 100,000 per year.
  - Adult point prevalence 1.0 per 1,000: JME 0.4, absence epilepsies 0.3, GTCA 0.3 (*Eur J Neurol* 2020, mdl-31838768).
  - Childhood cumulative incidence 1.75 per 1,000 (Norwegian MoBa cohort, 2025; [PMC11296088](https://pmc.ncbi.nlm.nih.gov/articles/PMC11296088), linked from the search but not confirmed as the MoBa paper).
- **Inheritance:**
  - Multifactorial and polygenic.
  - Rare autosomal dominant families with incomplete penetrance exist (GABRA1, EIG18/HCN4).
  - SNP-heritability ranges from 39.6% to 90% (PMC10484785).
- **Penetrance:** incomplete. The 15q13.3 deletion has unaffected carriers.
- **Not reported:** anticipation, germline mosaicism and a role for consanguinity.
- **Founder effects:** GABRA1 A322D was found in a French-Canadian family. CACNA1H variants were reported in a Han Chinese cohort.
- **Ancestry:** European-derived PRS does not transfer to Japanese-ancestry patients (PMID 31608925). In JME, ethnicity predicts drug resistance (individual-participant-data meta-analysis, [Glasgow 288094](https://eprints.gla.ac.uk/288094)).
- **Sex ratio:** not retrieved.

---

## 10. Diagnostics

- **Clinical criteria:** ILAE 2022 syndrome definitions (PMID 35503716).
- **EEG** (the key test): normal background with generalized spike-wave at 2.5–5.5 Hz. Hyperventilation provokes absences. A photoparoxysmal response is common. A sleep-deprived EEG increases yield when the routine EEG is normal ([SCHN handbook](https://www.schn.health.nsw.gov.au/epilepsy-clinician-handbook-pennsw/epilepsy-syndromes/juvenile-myoclonic-epilepsy-jme-epilepsy)).
- **MRI:** normal in IGE. ILAE 2022 notes that the subgrouping can reduce unnecessary investigations.
- **Laboratory and genetic testing:**
  - Routine gene panels have low yield in typical IGE.
  - Test SLC2A1 (GLUT1), with CSF glucose, in early-onset absence epilepsy (before age 4), where about 12% have GLUT1 deficiency (PMID 23106342).
  - Chromosomal microarray can detect 15q13.3 deletions, particularly when there is comorbid intellectual disability.
  - PRS is a research tool, not a clinical test.
- **Not applicable:** WGS/WES as first-line tests, mtDNA testing, repeat-expansion testing, liquid biopsy and newborn screening.
- **Differential diagnosis:**
  - focal epilepsies with secondary bilateral synchrony
  - developmental and epileptic encephalopathies (e.g., Lennox–Gastaut syndrome)
  - GLUT1 deficiency syndrome
  - progressive myoclonus epilepsies (in drug-resistant JME-like presentations)
  - syncope
  - psychogenic non-epileptic seizures
  - inattention or ADHD (versus absences)

---

## 11. Outcome / Prognosis

- **Remission:**
  - CAE: about two-thirds remit (PMC3999182).
  - JME: frequently drug-responsive but lifelong; refractoriness is common.
  - Predictors of refractory JME: three seizure types, absence seizures, psychiatric comorbidity, earlier onset, history of CAE, and praxis-induced seizures (PMID 30223294). An individual-participant-data analysis of 2,518 people added ethnicity and family history ([Glasgow 288094](https://eprints.gla.ac.uk/288094)).
- **Mortality:** generalized tonic-clonic seizures are the main SUDEP risk factor ([PMC5517398](https://pmc.ncbi.nlm.nih.gov/articles/PMC5517398); [PMC5613169](https://pmc.ncbi.nlm.nih.gov/articles/PMC5613169)). Population SUDEP incidence has been underestimated, particularly in boys and older people (**PMID 28592455**). No mortality figures specific to IGE were retrieved.
- **Morbidity:** attention, executive and psychiatric comorbidity, and poor psychosocial outcome (PMC3999182; PMC7818143).

---

## 12. Treatment

| Drug (suggested NCIT) | Use | Evidence |
|---|---|---|
| Ethosuximide (NCIT: Ethosuximide) | CAE, first line | At 16–20 weeks, freedom from failure was 53% with ethosuximide versus 58% with valproate and 29% with lamotrigine. Ethosuximide had fewer attention effects. At 12 months: 45%, 44% and 21%. "Ethosuximide is the optimal initial empirical monotherapy" (Glauser et al. NEJM 2010 **PMID 20200383**; **PMID 23167925**; NCT00088452) |
| Valproate (NCIT: Valproic Acid) | Broad-spectrum first line (JME, GTCA, JAE) | SANAD II (n=520; 397 generalized): levetiracetam was not non-inferior (ITT HR 1.19). Per-protocol, valproate was superior (HR 1.68). Levetiracetam was "neither clinically effective nor cost-effective" compared with valproate (**PMID 33838758**) |
| Levetiracetam, lamotrigine | Alternatives, especially for women of childbearing potential | SANAD II; PMID 20200383. High impulsivity predicts psychiatric adverse effects on levetiracetam (PMC7818143) |

- **Valproate teratogenicity:** malformation risk is dose-dependent, and doses of 650 mg/day or less still carry higher risk than levetiracetam (EURAP **PMID 29680205**). The UK MHRA cites about 10% malformation risk and 30–40% neurodevelopmental disorder risk after exposure, and requires a Pregnancy Prevention Programme ([gov.uk](https://www.gov.uk/drug-safety-update/valproate-medicines-and-serious-harms-in-pregnancy-new-annual-risk-acknowledgement-form-and-clinical-guidance-from-professional-bodies-to-support-compliance-with-the-pregnancy-prevention-programme)).
- **Pharmacogenomics:** a CAE pharmacogenetics study was part of NCT00088452. No CPIC guidance for IGE was retrieved.
- **Not applicable / no data:** gene, cell, RNA and immune therapies, and surgery. Vagus nerve stimulation and the ketogenic diet were not researched here; the ketogenic diet is the treatment for GLUT1 deficiency.
- **Supportive care:** sleep hygiene, avoidance of alcohol and triggers, and psychiatric support.

---

## 13. Prevention

- **Primary prevention:** none available; the disease is genetic.
- **Secondary prevention:** early EEG diagnosis.
- **Tertiary prevention:**
  - Avoid triggers (sleep deprivation, alcohol, photic stimulation).
  - Adhere to medication.
  - Counsel against medication withdrawal in JME, given the high relapse rate (PMID 30223294).
  - Reduce SUDEP risk by controlling generalized tonic-clonic seizures.
  - Plan valproate avoidance before pregnancy (PMID 29680205).
- **Genetic counselling:** recurrence risk is empirical and polygenic. No prenatal or carrier screening is indicated.
- **Not applicable:** vaccines.

---

## 14. Other Species / Natural Disease

- **Dog** (*Canis lupus familiaris*, NCBI Taxon 9615), **Rhodesian Ridgeback** breed (VBO ID not retrieved): generalized myoclonic epilepsy with photosensitivity, onset 6 weeks to 18 months.
  - Cause: a fully penetrant autosomal recessive 4-bp deletion in DIRAS1, p.(D189Afs*11).
  - About 15% of the breed are carriers.
  - The disorder resembles human JME (Wielaender et al. PNAS 2017, **PMID 28223533**; [OMIA 002095-9615](https://omia.org/4007)).
  - Absence seizures are also described (**PMID 29194766**).
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

| Model | Type | Recapitulation | Source |
|---|---|---|---|
| GAERS rat; WAG/Rij rat | Polygenic inbred strains (spontaneous) | Spike-wave discharges with behavioral arrest. Cortical focus in the perioral somatosensory cortex | PMID 11850474, 21909233, 25698972 |
| Gabrg2 R43Q knock-in mouse (MGI allele pages, e.g., [MGI:3764923](https://www.informatics.jax.org/allele/MGI:3764923)) | Knock-in | 6–7 Hz spike-wave discharges with behavioral arrest, blocked by ethosuximide. Onset at about postnatal day 20; reduced cortical inhibition | PMID 17947380 |
| Gabra1 A322D, EFHC1 and Cacna1h models | Knock-in or knockout | Not retrieved in this session | — |
| DIRAS1 dog | Natural model | JME-like disorder with photosensitivity | PMID 28223533 |

- **Limitations:** rodent spike-wave discharges run at 6–9 Hz rather than the 3 Hz seen in humans. The models are monogenic or inbred strains, whereas human IGE is polygenic. They capture comorbidity and adolescent-onset JME poorly.
- **Not retrieved:** iPSC and organoid models specific to IGE.

---

### Sections with limited retrieved evidence
- Orphanet and ICD-11 identifiers
- ClinVar/gnomAD frequencies and ACMG classifications
- omics and single-cell data
- IGE-specific mortality and QoL instruments
- sex ratio
- PMIDs for the 2023 Nature Genetics GWAS, the Helbig 2009 paper, Chen 2003 and the 2024 Epi25 paper (identified by DOI or PMC ID only)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 45 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 45 |
| On topic | 31 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:11850474` *(abstract only)*: "cortical focus theory"
  - Text part not found as substring: 'cortical focus theory' (note: only abstract available for PMID:11850474, full text may contain this excerpt)
- `PMID:21909233` *(abstract only)*: "cortical focus theory"
  - Text part not found as substring: 'cortical focus theory' (note: only abstract available for PMID:21909233, full text may contain this excerpt)
- `PMID:25698972` *(abstract only)*: "cortical focus theory"
  - Text part not found as substring: 'cortical focus theory' (note: only abstract available for PMID:25698972, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 30 |
| Resolved | 28 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 8 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 5 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0005579` (2 mentions) - the report calls it "idiopathic generalized epilepsy", "MONDO"; MONDO calls it **idiopathic generalized epilepsy**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002069` (1 mention) - the report calls it "Generalized tonic-clonic seizures"; HP calls it **Bilateral tonic-clonic seizure**
- `HP:0007018` (1 mention) - the report calls it "Attention deficit (also a drug effect)"; HP calls it **Attention deficit hyperactivity disorder**, and lists "Attention deficit disorder" among its other names
- `CL:0000598` (1 mention) - the report calls it "cortical pyramidal neuron"; CL calls it **pyramidal neuron**
- `UBERON:0000955` (1 mention) - the report calls it "Organ and system:** brain"; UBERON calls it **brain**, and lists "the brain" among its other names
- `UBERON:0000956` (1 mention) - the report calls it "Key circuit:** cerebral cortex"; UBERON calls it **cerebral cortex**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0005579` - called "idiopathic generalized epilepsy", "MONDO"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`.