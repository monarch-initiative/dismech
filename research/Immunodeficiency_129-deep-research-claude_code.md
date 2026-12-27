---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-11T21:11:03.184174'
end_time: '2026-12-11T21:16:08.359267'
duration_seconds: 305.18
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Immunodeficiency 129
  mondo_id: MONDO:0032666
  category: Mendelian
  causal_genes: RHOH
  omim_id: OMIM:618307
  synonyms: IMD129; RHOH deficiency; EV4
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
  web_search_requests: 4
  num_turns: 13
  total_cost_usd: 0.7907029049999998
  session_id: beff39b1-c5f2-45d9-9c66-51e23ca54940
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 97
  retrieval_calls: 94
  assistant_text_blocks: 2
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderBillingError
  status_code: 402
  remedy: the account is out of credits
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 18
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 4
  relevance_assessed: 12
  on_topic: 3
  validator_version: 0.8.0
term_validation:
  total_terms: 68
  verified: 63
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 51
  labels_matching: 49
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: NCBITaxon:10090
    reported_labels:
    - Mus musculus
    - "Rhoh\u207B/\u207B_ knockout mice"
    ontology_label: Mus musculus
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - OMIM:618307
  - DOID:0061094
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Immunodeficiency 129
- **MONDO ID:** MONDO:0032666 (if available)
- **Causal gene(s):** RHOH
- **OMIM:** OMIM:618307
- **Synonyms:** IMD129; RHOH deficiency; EV4
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Immunodeficiency 129** covering all of the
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

I'm collecting the primary sources (the 2012 JCI and 2024 J Clin Immunol patient reports, plus the mouse knockout papers) and then checking ontology IDs.

# Research report: Immunodeficiency 129 (IMD129, RHOH deficiency)

**Scope and interpretation.** This report covers the disease identified by MONDO:0032666 and OMIM:618307. Its causal gene is ***RHOH*** (HGNC:686, ras homolog family member H; gene OMIM 602037), located on chromosome 4p14. In OLS4, MONDO:0032666 is labelled "epidermodysplasia verruciformis, susceptibility to, 4" (synonym EV4). OMIM has since renamed OMIM:618307 to "Immunodeficiency 129" ([PanelApp Australia](https://panelapp-aus.org/panels/137/gene/RHOH/); [Disease Ontology DOID:0061094](https://disease-ontology.org/term/DOID:0061094)). Several sources could not be read directly in this session: OMIM (HTTP 403), full PubMed records and PMC (blocked by a browser check), Orphanet, ClinVar, gnomAD and ICD. Where that leaves a gap, the section says so. Only two families have been reported, so most sections are necessarily thin.

**Evidence base, all retrieved in this session:**
- **Crequer A et al.** "Human RHOH deficiency causes T cell defects and susceptibility to EV-HPV infections." J Clin Invest 2012;122(9):3239–47. PMID 22850876, doi 10.1172/JCI62949 ([JCI](https://www.jci.org/articles/view/62949); [Institut Pasteur record](https://research.pasteur.fr/en/b/97m)).
- **Zhou J et al.** "A Novel Homozygous RHOH Variant Associated with T Cell Dysfunction and Recurrent Opportunistic Infections." J Clin Immunol 2024;44(6):131. PMID 38775840 ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38775840/); [preprint](https://www.researchsquare.com/article/rs-3958385/v1)).
- **Mouse studies** found through Europe PMC and PubMed searches: Gu 2006 (PMID 17028588), Dorn 2007 (PMID 17119112), Oda 2009 (PMID 19124738), Porubsky 2011 (PMID 21182079), Tamehiro 2019 (PMID 30339851) and Horiguchi 2022 (PMID 34983288).

---

## 1. Disease information

**Overview.** IMD129 is an autosomal recessive T-cell deficiency.
- The Disease Ontology describes it as "a T cell deficiency characterized by recurrent bacterial, viral, and fungal infections beginning in the first or second decades of life, caused by homozygous mutation in the RHOH gene on chromosome 4p14" ([DOID:0061094](https://disease-ontology.org/term/DOID:0061094)).
- It was first described as susceptibility to epidermodysplasia verruciformis (EV), meaning persistent infection with beta-papillomaviruses (EV-HPV) ([PMID 22850876](https://www.jci.org/articles/view/62949)).
- A second family broadened the picture to invasive opportunistic infections ([PMID 38775840](https://pubmed.ncbi.nlm.nih.gov/38775840/)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0032666 (epidermodysplasia verruciformis, susceptibility to, 4) |
| Parent concept | MONDO:0009176 (epidermodysplasia verruciformis) |
| OMIM | 618307 (phenotype); 602037 (gene) |
| Disease Ontology | DOID:0061094 |
| HGNC | HGNC:686 (RHOH) |
| Orphanet, ICD-10/11, MeSH | Not retrieved in this session. No disease-specific code was confirmed; EV-related codes may apply. |

**Synonyms.** IMD129; RHOH deficiency ([IDF](https://primaryimmune.org/understanding-primary-immunodeficiency/types-of-pi/rhoh-deficiency)); EV4; epidermodysplasia verruciformis, susceptibility to, 4.

**Data source type.** All knowledge comes from individual patients in published case reports: three affected individuals with molecular confirmation, plus one deceased sibling who was probably affected. There are no registries or aggregated cohorts.

## 2. Etiology

**Causal factors**
- The disease is caused by germline biallelic (homozygous) loss-of-function or hypomorphic variants in *RHOH*.
- In the first family, two siblings carried "a homozygous nucleotide substitution (C>G) at position 114 in exon 3 of the RHOH gene" that creates "a stop codon (Y38X)" ([JCI 2012](https://www.jci.org/articles/view/62949)).
- In the second family, the patient carried "a novel germline homozygous RHOH c.245G > A (p.Cys82Tyr) variant" ([PMID 38775840](https://pubmed.ncbi.nlm.nih.gov/38775840/)).
- Infections are triggered by environmental pathogens:
  - EV-HPV: NCBITaxon:333922 (Betapapillomavirus); NCBITaxon:1188015 (Human betapapillomavirus).
  - Molluscum contagiosum virus: NCBITaxon:10279 (Molluscum contagiosum virus).
  - Opportunistic bacteria, viruses and fungi.

**Risk factors**
- Parental consanguinity: the first family was "born to consanguineous French parents" ([JCI 2012](https://www.jci.org/articles/view/62949)).
- No GWAS or susceptibility loci, modifier genes or environmental risk factors have been described.
- Protective factors and gene–environment interactions: none reported. The only interaction is that disease expression requires exposure to pathogens, especially ubiquitous beta-HPVs.

## 3. Phenotypes

The cohort is three genotyped patients, so frequencies are given as n/3 where they can be inferred.

| Phenotype | HPO | Details and evidence |
|---|---|---|
| Persistent EV-HPV skin lesions (flat warts / EV) | No exact HP term for EV. Nearest: HP:5210306 (Chronic warts); HP:0200043 (Verrucae) | 2/3 (Y38X family). Childhood onset: "the first lesions appeared at the ages of 7 and 4 years in P1 and P2" ([JCI 2012](https://www.jci.org/articles/view/62949)). Chronic and persistent. Not reported in the C82Y patient. |
| Recurrent viral infections | HP:0004429 (Recurrent viral infections) | 3/3 |
| Recurrent bacterial infections | HP:0002718 (Recurrent bacterial infections) | Part of the DOID definition. In the C82Y patient, the preprint lists multiple bacteria ([preprint](https://www.researchsquare.com/article/rs-3958385/v1)). |
| Recurrent fungal infections | HP:0002841 (Recurrent fungal infections) | DOID definition. *P. jirovecii* is listed in the C82Y preprint, but this was not confirmed in the published version. |
| Bronchopulmonary disease / recurrent respiratory infections | HP:0002205 (Recurrent respiratory infections); HP:0006532 (Recurrent pneumonia) | 2/3: P1 had "bronchopulmonary disease" (JCI 2012), and the C82Y patient had lung infections. The C82Y patient's sister died of a lung infection in early adulthood ([PMID 38775840](https://pubmed.ncbi.nlm.nih.gov/38775840/)). |
| Lung granulomas | HP:0030250 (Pulmonary granulomatosis) | Listed for RHOH deficiency in the IUIS-based table found in search ([rupress table](https://rupress.org/view-large/9553934)). Frequency unknown. |
| Molluscum contagiosum | HP:0032163 (Unusual molluscum contagiosum) | Listed in the IUIS-based table. Frequency unknown. |
| Burkitt lymphoma | HP:0030080 (Burkitt lymphoma); HP:0002665 (Lymphoma) | 1/3 (P1). The authors say Y38X "may also have contributed to the development of Burkitt lymphoma in P1" (JCI 2012). |
| Ocular and CNS opportunistic infection | HP:5210146 (Unusual cytomegalovirus infection) is relevant if CMV is confirmed | 1/3 (C82Y): infections "affecting the lungs, eyes, and brain" ([PMID 38775840](https://pubmed.ncbi.nlm.nih.gov/38775840/)). CMV, rotavirus, *P. jirovecii* and helminths are listed only in the preprint. |
| Reduced naive T cells | HP:0031397 (Decreased naive T cell proportion) | 2/3. Naive CD4+ and CD8+ T cells and recent thymic emigrants were "consistently very low in both patients"; effector memory and TEMRA subsets were elevated (JCI 2012). |
| Normal total T cells but CD4 lymphopenia | HP:5210418 (Decreased total CD4+ T cell count) | In the Y38X family, total T-cell counts "fell within the normal range" with slightly low CD4+ and high CD8+ frequencies. The C82Y patient had a persistently low CD4+ count. HP:0005403 (Decreased total T cell count) applies to the mouse model and the 2024 patient's CD4 lineage. |
| B-cell lymphopenia | HP:0010976 (Decreased total B cell count) | 1/3 (C82Y). B cells were normal in the Y38X family. |
| Abnormal NK cell count | HP:0040089 (Abnormal total natural killer cell count) | 1/3 (C82Y, decreased) |
| Hypogammaglobulinemia | HP:0004313 (Decreased circulating immunoglobulin concentration) | 1/3 (C82Y). Ig levels were normal in the Y38X family. |
| Impaired T-cell proliferation to TCR stimulation | HP:0031379 (Abnormal T cell proliferation) | 3/3. In the Y38X family, patients "failed to proliferate in response to various doses of OKT3"; with co-stimulation, "proliferation rates remained below the normal range" (JCI 2012). The C82Y patient showed impaired activation after TCR stimulation. |
| Autoimmunity | — | Absent in the Y38X family (JCI 2012). |

**Additional laboratory abnormalities in the Y38X family** (JCI 2012):
- Memory T cells had an exhaustion-like profile: 2B4, CX3CR1, CD57, granzyme B and perforin increased; CD127, CD27 and CD62L decreased.
- The TCR Vβ repertoire was skewed.
- "The β7+ and α4+β7+ subsets were extremely small."
- Skin-homing subsets (CLA+, CCR4/CCR6/CCR10+) were reduced.

**Inheritance.** HP:0000007 (Autosomal recessive inheritance).

**Quality of life.** No formal measures (EQ-5D, SF-36) have been reported. In practice, the main burdens are chronic disfiguring skin lesions with a theoretical risk of skin cancer typical of EV, recurrent hospitalisations, and life-threatening invasive infections.

## 4. Genetic and molecular information

**Gene**
- *RHOH* (HGNC:686) encodes an atypical, hematopoietic cell–specific, GTPase-deficient Rho-family protein (JCI 2012; [PMID 17028588](https://pubmed.ncbi.nlm.nih.gov/17028588/)).
- Interacting partners: ZAP70 (HGNC:12858) and LCK (HGNC:6524).

**Reported variants**

| Variant | Type | Zygosity | Effect | Evidence |
|---|---|---|---|---|
| c.114C>G, p.Tyr38Ter (Y38X), exon 3 | Nonsense | Homozygous; parents and a sibling are healthy heterozygotes | Loss of function (null). Not found in 1,050 healthy controls. | JCI 2012, PMID 22850876 |
| c.245G>A, p.Cys82Tyr (C82Y) | Missense | Homozygous | Hypomorph: reduced RHOH protein expression and impaired ZAP70 interaction | PMID 38775840 |

**How the Y38X variant was found and tested** (JCI 2012):
- Linkage analysis plus whole-exome sequencing left two shared candidate genes, FAM179A and RHOH. The authors chose RHOH.
- Retroviral transduction of Rhoh⁻/⁻ mouse bone marrow showed that Y38X, like the truncated 139-C construct, could not restore T-cell numbers, while wild-type RHOH gave a "partial rescue."
- In P2's herpesvirus saimiri–transformed T cells, wild-type RHOH increased ZAP70 phosphorylation.

**Other molecular features**
- **Origin:** both families carry germline variants.
- **Classification and frequency:** ACMG/ClinVar classifications and gnomAD allele frequencies were not retrieved in this session.
- **Gene-level evidence strength:** PanelApp Australia rates RHOH as moderate evidence, noting that only two homozygous probands have been reported ([PanelApp](https://panelapp-aus.org/panels/223/gene/RHOH/)).
- **Somatic context, distinct from IMD129:** RHOH is a known target of somatic hypermutation and translocation in B-cell lymphomas, and is implicated in CLL ([PMID 19847197](https://pubmed.ncbi.nlm.nih.gov/19847197/)). This is cited for context only.
- **Modifier genes, epigenetics, chromosomal abnormalities:** none reported.

## 5. Environmental information

- The relevant exposures are infectious agents:
  - Beta-HPVs (NCBITaxon:333922), which are ubiquitous on skin.
  - Molluscum contagiosum virus (NCBITaxon:10279).
  - Opportunistic pathogens. CMV, rotavirus, *Pneumocystis jirovecii* and helminths are reported in the 2024 preprint ([Research Square](https://www.researchsquare.com/article/rs-3958385/v1)).
- In classic EV, UV exposure is a co-factor for skin carcinogenesis. This has not been documented specifically for RHOH deficiency (inference).
- No toxin or lifestyle factors have been reported.

## 6. Mechanism and pathophysiology

**Causal chain**
1. A biallelic *RHOH* loss-of-function variant (Y38X nonsense) or hypomorphic variant (C82Y) **leads to** absent or reduced RHOH protein in hematopoietic cells (C82Y: demonstrated reduced expression, [PMID 38775840](https://pubmed.ncbi.nlm.nih.gov/38775840/); Y38X: truncation, functionally null in rescue assays, JCI 2012).
2. Loss of RHOH **results in** failure to recruit and activate ZAP70 at the TCR. RHOH normally binds Zap70 through ITAM-like motifs and controls how ZAP70 and LCK are positioned in the cell ([PMID 17028588](https://pubmed.ncbi.nlm.nih.gov/17028588/); [PMID 21103055](https://pubmed.ncbi.nlm.nih.gov/21103055/)). In patient cells, "little or no ZAP70 phosphorylation was observed" (JCI 2012), and C82Y impairs ZAP70 binding (PMID 38775840).
3. Defective proximal TCR signaling **leads to** impaired thymocyte maturation. Mice show blocks at the DN3→DN4 transition and at positive selection ([PMID 17119112](https://pubmed.ncbi.nlm.nih.gov/17119112/); PMID 17028588). In humans this is inferred from very low naive T cells and recent thymic emigrants (JCI 2012).
4. Reduced thymic output, together with homeostatic expansion of surviving clones, **results in** a T-cell compartment dominated by oligoclonal, exhausted effector memory cells with poor proliferation to TCR stimulation (demonstrated in patients, JCI 2012).
5. **Branch A, homing to skin and mucosa:** RHOH deficiency **leads to** a severe loss of β7-integrin+ (α4β7+) T cells and reduced skin-homing T-cell subsets (demonstrated in patients and *Rhoh⁻/⁻* mice, JCI 2012). This impairs T-cell surveillance of keratinocytes, which **results in** persistent EV-HPV infection and EV lesions. The link from homing defect to HPV persistence is inferred.
6. **Branch B, systemic cellular immunity:** defective T-cell help and effector function, plus B- and NK-cell lymphopenia and hypogammaglobulinemia in the C82Y patient, **lead to** recurrent and invasive bacterial, viral and fungal infections of the lungs, eyes and brain (clinical association; mechanism partly inferred).
7. **Branch C, lymphomagenesis:** loss of RHOH may contribute to B-cell lymphoma (Burkitt lymphoma in P1).
   - In mice, *Rhoh* deletion de-represses Bcl-6 through decreased KAISO and speeds up lymphoma ([PMID 34983288](https://pubmed.ncbi.nlm.nih.gov/34983288/)).
   - The authors note that Y38X "may also have contributed to the development of Burkitt lymphoma" (JCI 2012).
   - Possible contributions: EBV, and the impaired T-cell control in step 6. This branch is speculative.
8. **Other roles, from mouse data:**
   - RhoH is needed for FcεRI signaling in mast cells through Syk ([PMID 19124738](https://pubmed.ncbi.nlm.nih.gov/19124738/)).
   - RhoH deficiency promotes Th17 polarization and psoriasis-like dermatitis ([PMID 30339851](https://pubmed.ncbi.nlm.nih.gov/30339851/)).
   - These effects have not been documented in patients.

**Suggested GO terms**
- GO:0050852 (T cell receptor signaling pathway)
- GO:0033077 (T cell differentiation in thymus)
- GO:0050870 (positive regulation of T cell activation)
- GO:0035021 (negative regulation of Rac protein signal transduction): RHOH is a known antagonist of Rac signaling. This annotation is from GO search, not verified in a retrieved paper.
- GO:0034669 (integrin alpha4-beta7 complex)
- GO:0007155 (cell adhesion)
- GO:0001772 (immunological synapse)
- GO:0003924 (GTPase activity): note that RHOH itself is GTPase-deficient.

**Suggested CL terms**
- CL:0000084 (T cell)
- CL:0000893 (thymocyte)
- CL:0000898 (naive T cell)
- CL:0000905 (effector memory CD4-positive, alpha-beta T cell)
- CL:0000624 (CD4-positive, alpha-beta T cell)
- CL:0000625 (CD8-positive, alpha-beta T cell)
- CL:0000236 (B cell)
- CL:0000623 (natural killer cell)
- CL:0000097 (mast cell)
- CL:0000312 (keratinocyte): the HPV-infected target cell.

**Profiling.** No transcriptomic, proteomic, metabolomic or single-cell datasets for patients were found. **Metabolic changes:** none described.

## 7. Anatomical structures affected

- **Primary:**
  - UBERON:0002370 (thymus): T-cell development.
  - UBERON:0000178 (blood): lymphocyte abnormalities.
  - UBERON:0002097 (skin of body): EV-HPV lesions and molluscum.
- **Secondary:**
  - UBERON:0002048 (lung): infections and granulomas.
  - UBERON:0000970 (eye) and UBERON:0000955 (brain): opportunistic infections in the C82Y patient.
  - UBERON:0000029 (lymph node) and UBERON:0002371 (bone marrow): hematopoietic expression; lymphoma.
- **Subcellular:** GO:0005886 (plasma membrane), GO:0005737 (cytoplasm) and GO:0001772 (immunological synapse), where RHOH recruits ZAP70 and LCK (PMID 21103055).
- **Lateralization:** systemic and bilateral; skin lesions are disseminated (inference).

## 8. Temporal development

- **Onset:** childhood to early adulthood.
  - EV lesions started at ages 4 and 7 (JCI 2012).
  - The DOID definition gives infections "beginning in the first or second decades of life."
  - The C82Y patient was described at age 21, and his sister died of a lung infection in early adulthood.
- **Course:** chronic and lifelong. Skin lesions persist, and infections are recurrent or episodic. Lymphoma occurred in adulthood in one patient.
- **Staging, remission and natural history:** no data. No spontaneous remission is described.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (HP:0000007). Heterozygous carriers are healthy (JCI 2012).
- **Families:** two reported.
  - A consanguineous French family with two affected siblings, Y38X.
  - The C82Y family, likely Chinese based on author affiliation; this is not confirmed in retrieved text. It includes one patient and a probably affected sister who died.
- **Sex:** both sexes affected, per the description of siblings, though the sex of each Y38X sibling was not verified in this session. The C82Y patient is male.
- **Penetrance and expressivity:** penetrance appears complete in homozygotes, but the sample is tiny. Expressivity is variable: EV-predominant in the Y38X family versus invasive opportunistic infections with B/NK lymphopenia in the C82Y patient.
- **Not described:** anticipation, mosaicism, founder effects, carrier frequency, prevalence and incidence. The condition is ultra-rare (fewer than five patients worldwide).

## 10. Diagnostics

**Immunological work-up**
- Lymphocyte subset flow cytometry: CD4/CD8, naive versus memory (CD45RA/CCR7), recent thymic emigrants, B and NK counts.
- Serum immunoglobulins.
- T-cell proliferation to anti-CD3 (OKT3), with and without anti-CD28, PHA and PMA/ionomycin.
- α4β7 integrin staining.
- Phospho-ZAP70 after CD3 stimulation, which is a useful functional biomarker.
- TCR repertoire analysis (JCI 2012; PMID 38775840).

**Skin and infection work-up**
- Skin biopsy with HPV genotyping for beta-HPV.
- Pathogen-directed testing for opportunistic infections.

**Genetic testing**
- Exome or genome sequencing, or inborn-errors-of-immunity panels that include RHOH. RHOH is on PanelApp Australia's Combined Immunodeficiency and related panels.
- Both index variants were found by WES and targeted sequencing.
- Chromosomal microarray, karyotype, FISH, mitochondrial DNA and repeat-expansion testing are not relevant.

**Differential diagnosis**
- Other EV/EV-HPV susceptibility genes: TMC6/EVER1, TMC8/EVER2, CIB1.
- T-cell–intrinsic disorders presenting with EV-HPV: STK4, CORO1A, LCK, DOCK8, RASGRP1, TPP2, IL7, among others.
- ZAP70 deficiency, which shows CD8 lymphopenia.
- Classic combined immunodeficiencies.

This list reflects standard IUIS groupings and the JCI 2012 introduction, which names EVER1/EVER2. Detailed comparisons were not retrieved in this session.

**Screening:** no newborn screening. T-cell receptor excision circle (TREC) screening might detect low thymic output, but this is untested.

## 11. Outcome and prognosis

- **Y38X family:** both siblings were alive as young adults in 2012, aged 20 and 31, with chronic EV and, in P1, Burkitt lymphoma (JCI 2012). Later outcomes were not retrieved.
- **C82Y family:** recurrent invasive infections. The patient's sister died of a lung infection in early adulthood (PMID 38775840).
- **Prognosis:** guarded. The main threats are invasive infections and malignancy, including lymphoma and possibly HPV-associated skin cancer, which is inferred from EV in general. No survival statistics exist.
- **Prognostic factors:** perhaps variant severity. The hypomorphic C82Y variant was associated with a more severe infectious phenotype than the null Y38X variant, which is paradoxical. No validated prognostic factors exist.

## 12. Treatment

No disease-specific trials or guidelines exist. The approaches below are supportive measures generally used for T-cell deficiencies and EV; they are not documented outcomes in RHOH patients.

| Approach | NCIT / CHEBI | Notes |
|---|---|---|
| Antimicrobial prophylaxis (e.g., anti-*Pneumocystis*) | NCIT:C51993 (Antibiotic Prophylaxis) | Standard for CD4 lymphopenia with opportunistic infections. |
| Immunoglobulin replacement | NCIT:C121331 (Intravenous Immunoglobulin Therapy) | Rational when hypogammaglobulinemia is present (C82Y). |
| Antivirals | NCIT:C281 (Antiviral Agent); CHEBI:3696 (cidofovir anhydrous) | For CMV and other viral infections. |
| Topical or systemic therapy for EV lesions | CHEBI:36704 (imiquimod); CHEBI:50172 (acitretin) | Used in EV generally; not reported for RHOH patients. |
| Lymphoma chemotherapy | NCIT:C15632 (Chemotherapy) | Given for Burkitt lymphoma in P1; regimen details not retrieved. |
| Allogeneic HSCT | NCIT:C46089 (Allogeneic Hematopoietic Stem Cell Transplantation); NCIT:C15431 (Hematopoietic Cell Transplantation) | The only theoretically curative option, because RHOH is restricted to hematopoietic cells. No transplanted RHOH patient has been documented in retrieved sources. |

- **Gene therapy:** retroviral wild-type RHOH partially rescued T cells in *Rhoh⁻/⁻* mice and restored ZAP70 phosphorylation in patient T-cell lines (JCI 2012). This is preclinical only.
- **Clinical trials:** none with NCT numbers were found.
- **Pharmacogenomics:** not applicable.

## 13. Prevention

- **Primary prevention:** genetic counseling for consanguineous families. Carrier testing and prenatal or preimplantation diagnosis are possible once the familial variant is known (25% recurrence risk per pregnancy).
- **Secondary prevention:** early immune evaluation of siblings. The C82Y family's deceased sister illustrates the risk to siblings.
- **Tertiary prevention:**
  - Antimicrobial prophylaxis.
  - Avoiding live vaccines in T-cell–deficient patients (general CID practice).
  - Sun protection and dermatologic surveillance for EV skin cancer (inferred from EV management).
  - Lymphoma surveillance.
- **HPV vaccination:** current vaccines target alpha-HPVs, not EV beta-HPVs, so the benefit is unproven.

## 14. Other species and natural disease

- No naturally occurring RHOH deficiency was identified in animals. OMIA was not searched successfully.
- The mouse ortholog *Rhoh* is in *Mus musculus* (NCBITaxon:10090).
- The core function of RhoH, coupling TCR to ZAP70 for thymocyte selection, is conserved between mouse and human (JCI 2012; PMID 17028588).
- No zoonotic aspect.

## 15. Model organisms

**_Rhoh⁻/⁻_ knockout mice** (NCBITaxon:10090)

| Finding | Evidence |
|---|---|
| Impaired TCR-mediated thymocyte selection and maturation; RhoH recruits and activates Zap70 | Gu 2006, Nat Immunol, PMID 17028588 |
| Block at DN3→DN4 transition and at positive selection; reduced TCR signaling | Dorn 2007, Blood, PMID 17119112 |
| Profound T lymphopenia; fewer β7+ and more α4+ T cells, matching patients | Crequer 2012, PMID 22850876 |
| Reduced peripheral T-cell function and attenuated kidney allograft rejection | Porubsky 2011, PMID 21182079 |
| Defective FcεRI–Syk signaling in mast cells; impaired anaphylaxis | Oda 2009, PMID 19124738 |
| Psoriasis-like dermatitis through Th17 polarization (reduced Ubr5/Nr2f6, raised RORγt, IL-17/IL-22) | Tamehiro 2019, PMID 30339851 |
| Shorter lifespan and B-cell splenomegaly; faster Bcl-6-driven lymphoma through loss of KAISO | Horiguchi 2022, PMID 34983288 |
| Differential requirement for RhoH across T-cell subsets, including CD8αα intraepithelial lymphocytes | Oda 2013, PMID 23499578 |

- **What the model recapitulates:** the TCR signaling defect, T lymphopenia, the β7 integrin defect and the lymphoma tendency.
- **Limitations:**
  - Mice are not natural hosts for human beta-HPVs, so the EV phenotype cannot be modelled directly.
  - Mouse T lymphopenia is more profound than in Y38X patients, whose total T-cell counts were normal.
- **Cellular models:**
  - Herpesvirus saimiri–transformed patient T cells (JCI 2012).
  - Retroviral rescue in *Rhoh⁻/⁻* bone marrow transplanted into Rag2⁻/⁻ mice (JCI 2012).
  - Jurkat-type overexpression systems (PMID 21103055).
- **Resources:** MGI and IMSR were not queried in this session; the disease is cross-referenced in [MGI under OMIM:618307](https://www.informatics.jax.org/disease/OMIM:618307).

---

## Key verified quotes

- "Human RHOH deficiency causes T cell defects and susceptibility to EV-HPV infections" (title, PMID 22850876).
- "a homozygous nucleotide substitution (C>G) at position 114 in exon 3 of the RHOH gene … a stop codon (Y38X)" (JCI 2012).
- "little or no ZAP70 phosphorylation was observed in the presence or absence of CD3 stimulation" (JCI 2012).
- "the β7+ and α4+β7+ subsets were extremely small" (JCI 2012).
- "a novel germline homozygous RHOH c.245G > A (p.Cys82Tyr) variant in a 21-year-old male suffering from recurrent, invasive, opportunistic infections affecting the lungs, eyes, and brain" (PMID 38775840).

## Gaps in this report
- I could not read OMIM, Orphanet, ClinVar, gnomAD, ICD or MeSH, so there are no Orphanet or ICD codes, variant classifications or allele frequencies.
- Patient-level details from the JCI Methods section were not verified, including the sex of each sibling, specific HPV types, treatments and HSCT status.
- The full text of the 2024 J Clin Immunol paper was not available; the pathogen list comes from the preprint.
- Abstract-level descriptions of the mouse papers came partly from summaries and search snippets, not verbatim abstracts.

## Sources
- [Crequer et al., J Clin Invest 2012 (JCI)](https://www.jci.org/articles/view/62949)
- [Institut Pasteur record, PMID 22850876](https://research.pasteur.fr/en/b/97m)
- [Zhou et al., J Clin Immunol 2024, PubMed 38775840](https://pubmed.ncbi.nlm.nih.gov/38775840/)
- [Research Square preprint of the 2024 report](https://www.researchsquare.com/article/rs-3958385/v1)
- [Disease Ontology DOID:0061094](https://disease-ontology.org/term/DOID:0061094)
- [PanelApp Australia: RHOH](https://panelapp-aus.org/panels/137/gene/RHOH/)
- [PanelApp Australia: Combined Immunodeficiency, RHOH](https://panelapp-aus.org/panels/223/gene/RHOH/)
- [Immune Deficiency Foundation: RHOH deficiency](https://primaryimmune.org/understanding-primary-immunodeficiency/types-of-pi/rhoh-deficiency)
- [IUIS table (rupress)](https://rupress.org/view-large/9553934)
- [MGI: OMIM:618307](https://www.informatics.jax.org/disease/OMIM:618307)
- [Europe PMC REST API](https://www.ebi.ac.uk/europepmc/webservices/rest/search)
- PubMed search results for the mouse papers: PMIDs 17028588, 17119112, 19124738, 21182079, 21103055, 23499578, 30339851, 34983288 and 19847197
- EBI OLS4 and HGNC REST, for ontology identifiers

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 12 |
| On topic | 3 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 68 |
| Resolved | 63 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 51 |
| Terms named correctly | 49 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCBITaxon:10090` (2 mentions) - the report calls it "Mus musculus", "Rhoh⁻/⁻_ knockout mice"; NCBITaxon calls it **Mus musculus**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCBITaxon:333922` (2 mentions) - the report calls it "Betapapillomavirus", "Beta-HPVs"; NCBITaxon calls it **Betapapillomavirus**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCBITaxon:333922` - called "Betapapillomavirus", "Beta-HPVs"
- `HP:0000007` - called "Autosomal recessive inheritance", "Inheritance:** autosomal recessive"
- `NCBITaxon:10090` - called "Mus musculus", "Rhoh⁻/⁻_ knockout mice"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618307` (7 mentions)
- `DOID:0061094` (8 mentions), reported as "Disease Ontology"