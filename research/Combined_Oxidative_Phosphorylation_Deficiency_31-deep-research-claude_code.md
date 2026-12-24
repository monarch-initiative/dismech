---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T00:16:50.527131'
end_time: '2026-12-24T00:25:10.638032'
duration_seconds: 500.11
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Combined Oxidative Phosphorylation Deficiency 31
  mondo_id: MONDO:0014976
  category: Mendelian
  causal_genes: MIPEP
  omim_id: OMIM:617228
  synonyms: combined oxidative phosphorylation deficiency type 31; COXPD31; MIPEP
    combined oxidative phosphorylation deficiency; combined oxidative phosphorylation
    deficiency caused by mutation in MIPEP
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
  web_search_requests: 6
  num_turns: 21
  total_cost_usd: 1.7793397200000003
  session_id: af10fd32-6a4b-4395-9bd9-9851675d8dc0
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 77
  retrieval_calls: 74
  assistant_text_blocks: 11
citation_count: 0
reference_validation:
  total_references: 16
  verified: 15
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.062
  relevance_assessed: 15
  on_topic: 7
  unresolved_references:
  - DOI:10.1186/s13073-016-0360-6
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 40
  verified: 36
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 34
  labels_matching: 34
  not_configured: 3
  not_configured_terms:
  - ORPHA:478049
  - DOID:0111488
  - OMIM:617228
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Combined Oxidative Phosphorylation Deficiency 31
- **MONDO ID:** MONDO:0014976 (if available)
- **Causal gene(s):** MIPEP
- **OMIM:** OMIM:617228
- **Synonyms:** combined oxidative phosphorylation deficiency type 31; COXPD31; MIPEP combined oxidative phosphorylation deficiency; combined oxidative phosphorylation deficiency caused by mutation in MIPEP
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Combined Oxidative Phosphorylation Deficiency 31** covering all of the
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

I'll research this disease now. Let me start by loading the search tool and running initial queries.

Let me fetch the primary paper and search for additional sources.

The main PMC site is blocking. Let me try Europe PMC for the primary paper and fetch the newer case reports.

The browser-facing sites are blocked. Let me try the NCBI E-utilities API via curl, which returns data without the bot-check.

Let me use the web-fetch agent on the E-utilities API endpoint, which returns plain XML without a bot-check.

The E-utilities endpoint works. Two of my guessed PMIDs were wrong. Let me get the correct PMIDs and the verbatim abstracts.

Now let me fetch the abstracts for the other MIPEP disease papers in one batch.

I have the core clinical papers. Let me get the Pulman variant details plus frataxin/SIRT3 mechanism, and look up ontology term IDs.

Let me look up the exact ontology term IDs and the HPO phenotype annotations for this disease.

Let me grab a final set of ontology IDs for the remaining concepts, then write the report.

I now have enough well-sourced material. One gap: the HPO frequency-annotation API (JAX/Monarch) was blocked by the proxy, so per-phenotype frequencies are drawn narratively from the small published cohorts rather than a structured annotation table. I'll flag that. Writing the report now.

---

# Comprehensive Research Report: Combined Oxidative Phosphorylation Deficiency 31 (COXPD31)

**MONDO:0014976 · OMIM 617228 · Causal gene: MIPEP (HGNC:7104)**

*Scope note / interpretation:* This report covers the autosomal recessive mitochondrial disorder caused by biallelic variants in **MIPEP**, which encodes the **mitochondrial intermediate peptidase (MIP)**. The disease is indexed as "Combined oxidative phosphorylation deficiency 31" (COXPD31) and is also described clinically as a "lethal left ventricular non-compaction–seizures–hypotonia–cataract–developmental delay syndrome." It is distinct from the many other numbered COXPD entries, which are caused by different genes. The causal gene throughout this report is **MIPEP** on chromosome 13q12.12.

*Evidence-base caveat:* COXPD31 is ultra-rare. The entire human literature comprises a handful of primary reports (principally Eldomery et al. 2016, Pulman et al. 2021, and Wang et al. 2023) plus supporting gene/enzyme biology. Several ontology/annotation endpoints (HPO JAX, Monarch) and full-text sites (PMC, Springer, Frontiers, ScienceDirect) were blocked in this session; where a detail could only be reached through full text I have flagged it as not independently retrieved. Facts drawn from paraphrased abstracts via the NCBI E-utilities API are marked accordingly, with short verbatim quotes where available.

---

## 1. Disease Information

**Overview.** COXPD31 is a severe, early-onset, multisystem mitochondrial disorder. The core clinical triad/tetrad reported in the index cohort is **left ventricular non-compaction (LVNC) cardiomyopathy, global developmental delay, severe hypotonia, and seizures**, with **cataract** and abnormal movements as more variable features. Onset is in the neonatal period or early infancy, and the originally reported course was frequently lethal in infancy or early childhood (Eldomery et al. 2016, Genome Med 8(1):106, PMID 27799064). The disease is caused by biallelic (homozygous or compound heterozygous) pathogenic variants in **MIPEP**, which encodes the mitochondrial intermediate peptidase — a matrix protease that performs the final (second) processing step on a large class of nuclear-encoded mitochondrial preproteins, many of them oxidative-phosphorylation (OXPHOS) subunits. Loss of MIP function therefore produces a combined OXPHOS deficiency.

Key verbatim framing from the index paper's conclusions: *"Loss of MIP function results in a syndrome which consists of LVNC, DD, seizures, hypotonia, and cataracts"* (PMID 27799064, abstract).

**Key identifiers.**
- MONDO: **MONDO:0014976** (combined oxidative phosphorylation deficiency 31) — provided in template; consistent with GARD/Monarch mapping (search result).
- OMIM (phenotype): **617228** (COXPD31). OMIM (gene): **602241** (MIPEP) (OMIM entries; search result).
- Orphanet: **ORPHA:478049** (search result — GARD/Monarch mapping).
- Disease Ontology: **DOID:0111488** (search result, disease-ontology.org / ZFIN).
- MedGen: **C4310661** (search result).
- ICD: No specific ICD-10 code for COXPD31 was retrieved; mitochondrial disorders of this class generally fall under broad metabolic codes. Not independently verified in this session — treat as not available.
- MeSH: No dedicated MeSH descriptor for COXPD31 was retrieved.

**Synonyms / alternative names.** COXPD31; Combined oxidative phosphorylation deficiency type 31; MIPEP combined oxidative phosphorylation deficiency; "lethal left ventricular non-compaction–seizures–hypotonia–cataract–developmental delay syndrome" (search results: OMIM, GARD/NORD); "cardiomyopathy-hypotonia-lactic acidosis syndrome" is also used descriptively (search result, Monarch/dismech).

**Information source type.** All disease-level content derives from **aggregated resources and primary case literature** (OMIM, Orphanet/GARD, individual case reports and functional studies), not from EHR/patient-level registries. The LOVD gene/disease pages (databases.lovd.nl disease #06217; MIPEP gene homepage) list the gene–disease association but reported essentially no individual patient phenotype entries at the time of this search.

---

## 2. Etiology

**Primary cause — genetic.** COXPD31 is a **monogenic, autosomal recessive** disorder caused by biallelic loss-of-function/hypomorphic variants in **MIPEP** (HGNC:7104; Entrez 4285; Ensembl ENSG00000027001; UniProt Q99797) at 13q12.12. In the index study, *"biallelic single nucleotide variants (SNVs) or copy number variants (CNVs) in MIPEP … were present in all four probands"* (PMID 27799064, abstract paraphrase). There is no environmental or infectious cause; the disorder is strictly Mendelian.

**Genetic risk factors.** The causal variants themselves are the risk determinant. Reported pathogenic alleles (variant details in §4) include missense, nonsense, whole-gene/multi-exon deletions, and a contiguous 1.4-Mb 13q12.12 microdeletion encompassing MIPEP. Carriers (heterozygotes) are unaffected. **Consanguinity** is a contributing factor: one of the four index families was consanguineous with a homozygous variant (PMID 27799064).

**Environmental risk / protective factors.** None established. No lifestyle, occupational, dietary, toxic, or infectious modifiers of COXPD31 risk have been reported. This reflects both the rarity and the fully penetrant-appearing recessive genetics; no data were retrieved on protective alleles or modifier genes specific to COXPD31.

**Gene–environment interactions.** No specific GxE interactions have been described for COXPD31. (Note: common non-coding variants at the *MIPEP* locus, 13q12.12, are associated with high myopia in Han Chinese GWAS — PMID 21640322, PMID 31604699, PMID 33979260 — but these are **locus-level common-variant associations unrelated to the recessive COXPD31 disease** and should not be conflated with it.)

---

## 3. Phenotypes

Per-phenotype frequencies below are derived narratively from the small published cohorts (principally the 4-patient index series plus the Pulman and Wang single cases); a structured HPO frequency-annotation table could not be retrieved this session (JAX/Monarch endpoints blocked). Treat percentages as approximate given the very small denominators.

| Phenotype | Type | Onset / course | Frequency (reported cases) | Suggested HPO term |
|---|---|---|---|---|
| Left ventricular non-compaction (LVNC) cardiomyopathy | Clinical sign / structural cardiac | Neonatal–infantile; can progress to cardiac failure | Core feature in the index cohort (reported in affected index probands) | **HP:0030682** (Left ventricular noncompaction) |
| Hypertrophic cardiomyopathy (variant presentation) | Clinical sign / structural cardiac | Infantile | Reported in the Chinese infant case instead of LVNC (PMID 36727025) | **HP:0001639** (Hypertrophic cardiomyopathy) |
| Global developmental delay | Behavioral / developmental | Infantile, early | Essentially universal in reported cases | **HP:0001263** (Global developmental delay) |
| Severe hypotonia | Clinical sign (neuromuscular) | Neonatal–infantile | Essentially universal | **HP:0001252** (Hypotonia; syn. Muscular hypotonia) |
| Seizures | Clinical sign (neurological) | Infancy; variable | Variable/common | **HP:0001250** (Seizure) |
| Cataract | Physical / ophthalmologic | Infancy; variable | Variable (named in index syndrome) | **HP:0000518** (Cataract) |
| Increased circulating lactate (lactic acidosis) | Laboratory abnormality | Infancy; "severe lactic acidosis" in HCM case | Reported; severe in PMID 36727025 | **HP:0002151** (Increased circulating lactate concentration) |
| Hyperalaninemia (increased serum alanine) | Laboratory abnormality | Infancy | Reported (OMIM clinical synopsis, search result) | **HP:0003348** (Hyperalaninemia) |
| Mild optic neuropathy / optic atrophy | Clinical sign (neuro-ophthalmologic) | Reported in the surviving adult | Milder-spectrum case (PMID 34620555) | **HP:0000648** (Optic atrophy) — closest term |
| Ataxia (mild) | Clinical sign (neurological) | Reported in the surviving adult | Milder-spectrum case (PMID 34620555) | **HP:0001251** (Ataxia) |
| Abnormal movements | Clinical sign | Infancy; variable | Variable (OMIM) | (no specific term looked up) |
| Feeding difficulties | Clinical sign | Infancy | Plausible in severe cases; not individually quantified | **HP:0011968** (Feeding difficulties) |

**Severity / progression.** The disease spans a **severity spectrum**: at the severe end, a lethal infantile multisystem presentation with LVNC or HCM, lactic acidosis, profound hypotonia and developmental delay, with death in infancy/early childhood (three of four index patients died in infancy/childhood — PMID 27799064; the Chinese infant died two months after admission — PMID 36727025). At the milder end, a surviving adult (alive at age 20) with a complex neurological phenotype (developmental delay, global hypotonia, mild optic neuropathy, mild ataxia) and **no cardiomyopathy** (PMID 34620555). This establishes variable expressivity, likely allele-dependent (hypomorphic alleles → milder, longer survival).

**Quality-of-life impact.** Not formally measured with instruments (EQ-5D/SF-36/PROMIS) in any retrieved source. By clinical description, impact is profound in severe cases (early death, no independent function); the surviving adult has chronic neurological disability. No disease-specific QoL data available.

---

## 4. Genetic / Molecular Information

**Causal gene.** **MIPEP** — mitochondrial intermediate peptidase (HGNC:7104; Entrez Gene 4285; Ensembl ENSG00000027001; OMIM 602241; UniProt Q99797). Location **13q12.12**. The gene spans ~57 kb and comprises **19 exons** (Chew et al. 2000, Genomics 65(2):104–112, PMID 10783257). Enzyme classification **EC 3.4.24.59**; the protein is a metalloendopeptidase of the **M3 peptidase family** (NCBI "M3A_MIP" conserved domain; search result).

**Pathogenic variants reported (human nomenclature as given in abstracts):**

From Eldomery et al. 2016 (PMID 27799064), four unrelated probands:
- Proband: compound heterozygous **p.L582R / p.L71Q** (missense / missense).
- Proband: compound heterozygous **p.E602\* / p.L306F** (nonsense / missense).
- Proband (consanguineous family): homozygous **p.K343E** (missense).
- Proband (identified via **GeneMatcher / Matchmaker Exchange**): paternal **p.H512D** (missense) + maternal **1.4-Mb deletion of 13q12.12** encompassing MIPEP (copy-number variant).

From Wang et al. 2023 (PMID 36727025), Chinese infant: compound heterozygous **c.1081T>A (p.Tyr361Asn)** and a **whole-gene deletion (Ex1–19 del)**, each inherited from a healthy parent (verbatim quote: *"Two novel compound heterozygous variants, c.1081T > A (p. Tyr361Asn) and a whole deletion (Ex1-19 del)"*).

From Pulman et al. 2021 (PMID 34620555): **compound heterozygous** variants, one *"not previously linked to mitochondrial disease,"* in the surviving adult. Exact c./p. nomenclature is in the full text (not retrieved this session).

**Variant types/classes represented:** missense, nonsense (p.E602\*), intragenic/whole-gene deletion (Ex1–19 del), and large contiguous-gene microdeletion (1.4 Mb). This spectrum is consistent with a **loss-of-function** disease mechanism.

**Variant classification (ACMG/AMP).** The index paper predates and/or combined genetic plus functional yeast evidence to support pathogenicity (functional studies = PS3-type evidence); formal ACMG five-tier classifications were not quoted in the abstracts retrieved. In ClinVar these alleles are expected to be curated as pathogenic/likely pathogenic, but I did not independently retrieve ClinVar records this session.

**Allele frequency.** The reported disease alleles are private/novel (several explicitly "novel"); no population allele frequencies were retrieved. Consistent with an ultra-rare recessive disorder, pathogenic alleles are expected to be absent or ultra-rare in gnomAD (not independently verified here).

**Somatic vs germline.** All reported variants are **germline**, biallelic, inherited from carrier parents.

**Functional consequences.** **Loss of function / hypomorphic.** Functional testing in *Saccharomyces cerevisiae* (yeast MIP = Oct1) showed two missense variants severely reduced protease activity and impaired respiratory growth, and one failed to localize to mitochondria (details in §6). Nonsense and deletion alleles are null.

**Modifier genes / epigenetics / chromosomal abnormalities.** No disease-specific modifier genes identified. No disease-specific epigenetic mechanism reported for COXPD31. (Incidental, non-disease: *MIPEP* was reported among hypomethylated genes in a metabolic-syndrome EWAS, PMID 31739726 — not relevant to COXPD31 pathogenesis.) The only "chromosomal" lesion relevant to the disease is the contiguous **1.4-Mb 13q12.12 microdeletion** acting as one null allele (PMID 27799064) and the whole-gene deletion (PMID 36727025).

Suggested terms: **HGNC:7104** (MIPEP); gene product activity **GO:0004222** (metalloendopeptidase activity).

---

## 5. Environmental Information

No environmental, lifestyle, or infectious factors contribute to COXPD31. It is a purely genetic (autosomal recessive) disorder. No toxins, radiation, occupational exposures, dietary factors, or pathogens have been implicated as causes or triggers in any retrieved source. **Not applicable.**

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic MIPEP variants** (missense/nonsense/deletion) **lead to** absent or severely reduced mitochondrial intermediate peptidase (MIP) protein and/or enzymatic activity (loss of function). *Demonstrated* for several alleles by yeast complementation/activity assays (PMID 27799064); some alleles are frank nulls (deletions).
2. Reduced/absent MIP activity **results in** failure of the **second (intermediate) N-terminal processing step** of nuclear-encoded mitochondrial preproteins. Normally, the mitochondrial processing peptidase (MPP) makes the first cut, then MIP removes a residual **octapeptide** from substrates carrying the characteristic R-2/octapeptide motif (Chew et al. 1997, PMID 9073519; Chew et al. 2000, PMID 10783257).
3. Failure of octapeptide removal **leads to** accumulation of **non-processed (intermediate-length) precursor substrates** and impaired maturation of their mature forms. *Demonstrated* in yeast: mutations corresponding to human p.L306F and p.K343E caused *"a severe decrease of Oct1 protease activity and accumulation of non-processed Oct1 substrates"* (functional study reported via search result). For one allele (human p.L71Q / yeast p.L83Q) the protein *"failed to localize to the mitochondria,"* removing MIP from its compartment entirely.
4. Because MIP substrates are enriched for **OXPHOS subunits and components of the mitochondrial genetic apparatus** (PMID 9073519), defective maturation **results in** impaired assembly/abundance of respiratory chain complexes — i.e., a **combined OXPHOS deficiency**. *Demonstrated in human cells:* in patient fibroblasts and HEK293FT cells carrying hypomorphic alleles, MIP deficiency **impaired post-import processing of subunits from four of the five OXPHOS complexes** and caused **decreased abundance and activity of some of these complexes** (PMID 34620555). The authors conclude this *"establishes MIP as an important regulator of OXPHOS biogenesis and function in human cells."*
5. Defective OXPHOS **leads to** a cellular **ATP/energy deficit and a shift to anaerobic glycolysis**, manifesting biochemically as **elevated lactate (lactic acidosis)** and **elevated alanine** (HP:0002151, HP:0003348). In the HCM case, mitochondrial DNA copy number was additionally reduced (PMID 36727025). (The lactate/alanine linkage is the canonical consequence of respiratory-chain failure; *inferred* for COXPD31 from the observed biochemistry rather than pathway-resolved in these papers.)
6. Energy failure in **high-demand, mitochondria-rich tissues** (heart, brain, skeletal muscle — tissues of highest MIP expression; PMID 9073519) **results in** the organ phenotypes: **cardiomyocyte dysfunction → left ventricular non-compaction or hypertrophic cardiomyopathy → cardiac failure**; **CNS energy failure → developmental delay, hypotonia, seizures**; and **lens involvement → cataract**.
   - **Branch point:** the cardiac phenotype diverges by case — classic **LVNC** in the index cohort (PMID 27799064) vs **hypertrophic cardiomyopathy** in the Chinese infant (PMID 36727025); and a milder, **cardiomyopathy-sparing neurological** phenotype in the surviving adult (PMID 34620555). The determinant is most plausibly residual MIP activity (allele severity), though this is *inferred*.
7. In the most severe presentations, combined cardiac + metabolic failure **leads to** **death in infancy or early childhood** (PMID 27799064; PMID 36727025).

### Supporting detail by category

- **Molecular pathway / cellular process:** mitochondrial preprotein import and presequence maturation. Mitochondrial presequence proteases process roughly **70% of nuclear-encoded mitochondrial preproteins** (PMID 27799064 background). MIP performs the terminal cut. Suggested GO terms: **GO:0034982** (mitochondrial protein processing), **GO:0051604** (protein maturation), **GO:0006508** (proteolysis), **GO:0006119** (oxidative phosphorylation).
- **Protein dysfunction:** loss of metalloendopeptidase catalytic activity (**GO:0004222**, metalloendopeptidase activity), mislocalization (one allele), or complete absence (deletions). M3-family zinc-dependent metalloendopeptidase mechanism (EC 3.4.24.59; divalent-cation dependent).
- **Metabolic changes:** combined respiratory-chain (OXPHOS) deficiency → lactic acidosis, hyperalaninemia; reduced mtDNA copy number reported in one case.
- **Known/putative additional substrates of MIP** (broader biology): **frataxin pathway / iron-utilizing proteins** — the yeast homolog *"promotes mitochondrial iron uptake by catalyzing the maturation of iron-utilizing proteins and exacerbates the mitochondrial iron accumulation that results from loss of yeast frataxin"*; MIPEP was proposed as a candidate modifier locus for Friedreich ataxia (PMID 10783257). **SIRT3** — MIPEP cleaves the SIRT3 precursor to its mature form (mouse adipose-tissue study, PMID 32115557). These expand the substrate repertoire but have not been tied mechanistically to specific COXPD31 organ phenotypes.
- **Immune involvement / tissue-damage specifics:** no autoimmune or inflammatory mechanism reported; tissue injury is attributable to bioenergetic failure (oxidative/energetic stress) rather than immune mechanisms.
- **Cell types / compartment:** cardiomyocytes (**CL:0000746**, cardiac muscle cell), neurons (**CL:0000540**, neuron); subcellular compartment **GO:0005759** (mitochondrial matrix) / **GO:0005739** (mitochondrion).

**Molecular profiling.** Human-cell evidence is proteomic/biochemical (OXPHOS subunit processing and complex abundance/activity assays in fibroblasts and HEK293FT; PMID 34620555) plus mtDNA copy-number measurement (PMID 36727025). No transcriptomic, metabolomic, lipidomic, single-cell, spatial, or CRISPR-screen datasets specific to COXPD31 were retrieved.

---

## 7. Anatomical Structures Affected

**Organ level (primary):**
- **Heart** — **UBERON:0000948** (heart); specifically left ventricular myocardium **UBERON:0006566** (left ventricle myocardium). Phenotype: LVNC or hypertrophic cardiomyopathy; secondary **cardiac failure**.
- **Brain / central nervous system** — **UBERON:0000955** (brain). Phenotype: developmental delay, seizures, central hypotonia; in milder cases optic neuropathy and ataxia.
- **Eye / lens** — **UBERON:0000965** (lens of camera-type eye). Phenotype: cataract.

**Secondary / systemic:** skeletal muscle — **UBERON:0001134** (skeletal muscle tissue) — contributing to hypotonia; systemic **metabolic acidosis** (lactic acidosis). Body systems involved: **cardiovascular, nervous, musculoskeletal, ophthalmologic, metabolic**. Pancreas is a high-MIP-expression tissue (PMID 9073519) but pancreatic disease is not a described clinical feature.

**Tissue/cell level:** cardiac muscle cells (**CL:0000746**), neurons (**CL:0000540**); skeletal muscle. The disorder targets high-energy-demand, mitochondria-rich post-mitotic cells.

**Subcellular level:** **mitochondrion (GO:0005739)**, specifically the **mitochondrial matrix (GO:0005759)**, where MIP resides and processes imported preproteins.

**Localization/lateralization:** cardiac involvement is typically global/left-ventricular; cataract and CNS involvement are **bilateral**. No systematic lateralization data retrieved.

---

## 8. Temporal Development

- **Onset:** Congenital to early infantile. The index syndrome presents *"soon after birth or in early infancy"* (OMIM, search result). The HCM case presented by 8 months (PMID 36727025).
- **Onset pattern:** Subacute/insidious infantile presentation (hypotonia, developmental delay) with cardiomyopathy that may progress to acute cardiac failure.
- **Progression / course:** In the severe form, **progressive** with early mortality — three of four index patients died in infancy/childhood (PMID 27799064); the Chinese infant died two months after first admission (PMID 36727025). In the milder, cardiomyopathy-sparing form, a **chronic stable** course compatible with survival to adulthood (alive at 20; PMID 34620555).
- **Disease stages:** Not formally staged. Practically: early infantile presentation → cardiac/metabolic decompensation → (in severe cases) end-stage cardiac failure and death; (in mild cases) chronic static/slowly evolving neurological disability.
- **Remission:** None reported; no spontaneous remission. Critical periods: infancy is the period of highest mortality risk, making it the key window for supportive intervention.

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal recessive** (homozygous or compound heterozygous MIPEP variants; carrier parents unaffected) (PMID 27799064; OMIM 617228).
- **Penetrance / expressivity:** Appears essentially fully penetrant for biallelic pathogenic genotypes, but with **marked variable expressivity** — ranging from lethal infantile multisystem disease to a surviving adult with isolated neurological features (PMID 27799064 vs PMID 34620555). The determinant is likely residual enzyme activity (allele severity).
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism:** None reported.
- **Consanguinity:** Contributory — one index family was consanguineous (homozygous p.K343E) (PMID 27799064).
- **Founder effects / carrier frequency / specific-variant geography:** None established; reported alleles are largely private/novel. No gnomAD carrier-frequency data retrieved.
- **Epidemiology:** **Ultra-rare.** No validated prevalence/incidence figures exist; a Monarch/dismech note states population prevalence has not been established (search result). A GARD-associated US figure of ~1,000 affected people appeared in a search result but is **unverified and likely an automated estimate** — treat with caution. Orphanet ID **ORPHA:478049**.
- **Population demographics:** Cases reported across multiple ancestries (e.g., consanguineous Middle Eastern family in the index cohort; a Chinese infant in PMID 36727025). No ethnic predilection, sex bias, or geographic clustering established; numbers are too small. Age distribution of reported cases is heavily infantile.

---

## 10. Diagnostics

**Biochemical/laboratory clues:** elevated blood **lactate** (lactic acidosis; HP:0002151, CHEBI:24996 lactate), elevated **alanine** (hyperalaninemia; HP:0003348, CHEBI:16977 L-alanine). These, with the cardiac/neurological phenotype, prompt a mitochondrial work-up.

**Imaging / cardiac:** **echocardiography** (and cardiac MRI) to detect left ventricular non-compaction (HP:0030682) or hypertrophic cardiomyopathy (HP:0001639). Brain MRI to characterize CNS involvement. (RadLex/DICOM specifics not retrieved.)

**Other functional tests:** EEG for seizures; ophthalmologic exam for cataract/optic neuropathy. Muscle/fibroblast studies can show respiratory-chain (OXPHOS) enzyme deficiency and impaired preprotein maturation (PMID 34620555).

**Genetic testing (definitive):**
- **Whole-exome sequencing (WES)** was the discovery modality and remains the primary diagnostic route; trio exome is especially useful (PMID 27799064; trio exome + CNV analysis in PMID 36727025).
- **Whole-genome sequencing (WGS)** and **chromosomal microarray / CNV analysis** are important because disease alleles include **large deletions** (1.4-Mb 13q12.12 microdeletion; whole-gene Ex1–19 deletion) that single-nucleotide-focused panels can miss — combined SNV + CNV detection is essential.
- **Targeted/single-gene MIPEP sequencing** with deletion/duplication analysis is appropriate once suspected.
- **GeneMatcher / Matchmaker Exchange** was instrumental in identifying additional cases (PMID 27799064).
- Functional confirmation (yeast complementation; OXPHOS processing assays in patient cells) supports pathogenicity of novel/VUS alleles.

**Diagnostic criteria:** No formal consensus criteria exist for this ultra-rare disorder; diagnosis rests on compatible phenotype + biallelic pathogenic MIPEP variants (± functional/biochemical confirmation).

**Differential diagnosis:** other causes of infantile **left ventricular non-compaction and mitochondrial cardiomyopathy** (e.g., Barth syndrome/TAZ, DNAJC19/DCMA syndrome, TMEM70, other combined-OXPHOS-deficiency genes, mtDNA disorders) and other infantile lactic acidosis/mitochondrial encephalocardiomyopathies. The reviewing literature places MIPEP among mitochondrial-proteostasis cardiomyopathy genes alongside DNAJC19, TIMM50, and HSPD1 (PMID 35328774).

**Screening:** No newborn-screening assay exists. Cascade/carrier testing within families and prenatal testing are available once the familial variants are known (see §13).

---

## 11. Outcome / Prognosis

- **Mortality / survival:** Historically **poor** in the severe form. In the index cohort, **three of four** probands died in infancy or early childhood (PMID 27799064). The Chinese infant with HCM and severe lactic acidosis **died two months after first admission** (PMID 36727025). Death is typically from **cardiac failure** and/or metabolic decompensation.
- **Milder spectrum:** survival to adulthood is possible — one patient was **alive at age 20** with a neurological-only phenotype and no cardiomyopathy (PMID 34620555), indicating that absence of cardiomyopathy is a favorable prognostic feature.
- **Morbidity / disability:** survivors have significant chronic neurological disability (developmental delay, hypotonia, and in the reported adult, optic neuropathy and ataxia).
- **Prognostic factors:** presence and type/severity of **cardiomyopathy** (LVNC/HCM with cardiac failure = worst prognosis); degree of **lactic acidosis**; and underlying **allele severity / residual MIP activity**. Formal prognostic biomarkers or validated models have not been established.
- **QoL measures:** none formally reported.

---

## 12. Treatment

**No disease-specific or curative therapy exists.** Management is **supportive and symptomatic** (**NCIT:C15747**, Supportive Care), consistent with general mitochondrial-disease care. No MIPEP-targeted pharmacologic, gene, cell, or RNA therapy has been reported in any retrieved source.

- **Cardiac:** standard heart-failure management for cardiomyopathy; monitoring for arrhythmia and thromboembolic risk associated with LVNC. (Specific agents not detailed in the COXPD31 literature retrieved.)
- **Seizures:** antiseizure medication as clinically indicated (**NCIT:C264**, Anticonvulsant Agent).
- **Metabolic:** supportive management of lactic acidosis; "mitochondrial cocktail"–type supplements (e.g., riboflavin, coenzyme Q10, L-carnitine — CHEBI:16347 is the closest looked-up term, labeled "(R)-carnitine") are used empirically in mitochondrial disease generally, though **no efficacy data specific to COXPD31** were retrieved.
- **Rehabilitation / supportive:** physical therapy (**NCIT:C15302**, Physical Therapy), occupational and feeding support, nutritional support for feeding difficulties.
- **Experimental / targeted / immunotherapy:** none identified; no ClinicalTrials.gov entries specific to COXPD31 were retrieved.
- **Pharmacogenomics / personalized medicine:** not applicable/none reported.

**Treatment strategy:** multidisciplinary (cardiology, neurology, metabolic/genetics, ophthalmology, rehabilitation) supportive care with genetic counseling for the family. No validated treatment algorithm exists for this ultra-rare disorder.

---

## 13. Prevention

- **Primary prevention:** Not possible for an affected fetus (monogenic recessive). Prevention operates at the **reproductive-counseling** level.
- **Genetic counseling:** autosomal recessive 25% recurrence risk for carrier couples; counseling is central (NSGC/ACMG-style framework). Once familial MIPEP variants are known, **carrier testing** of relatives, **prenatal diagnosis**, and **preimplantation genetic testing (PGT)** are options.
- **Cascade screening:** of at-risk relatives for carrier status.
- **Secondary/tertiary prevention:** early echocardiographic and metabolic surveillance in a known-at-risk infant to detect and manage cardiomyopathy and acidosis promptly; preventing complications (heart failure, status epilepticus, metabolic crises).
- **Immunization / public-health / environmental / behavioral interventions:** not applicable (no infectious or environmental component).
- **Newborn screening:** not currently part of standard panels.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** MIPEP is evolutionarily conserved. The human enzyme is a **functional homolog of yeast Oct1/YMIP** (*Saccharomyces cerevisiae*): human MIPEP complements a YMIP-null yeast strain (PMID 10783257). A mouse ortholog (*Mipep*; **NCBITaxon:10090**, *Mus musculus*) exists and is functionally studied (SIRT3 precursor processing in mouse adipose tissue; PMID 32115557).
- **Natural disease in other species:** No naturally occurring MIPEP-deficiency disease in companion animals or wildlife was retrieved (OMIA not accessed this session). No VBO breed associations retrieved. Veterinary relevance: none established.
- **Comparative biology / evolutionary conservation:** The octapeptide-removal function of MIP on nuclear-encoded OXPHOS and mitochondrial-apparatus preproteins is conserved from yeast to human (PMID 9073519, PMID 10783257), which is the basis for using yeast as a functional model (PMID 27799064).
- **Zoonotic potential / cross-species transmission:** Not applicable (genetic disorder).

---

## 15. Model Organisms

- **Yeast (*Saccharomyces cerevisiae*, Oct1/YMIP):** the principal functional model. Used to (a) demonstrate human–yeast functional homology via complementation (PMID 10783257), and (b) test pathogenicity of patient variants — human-equivalent mutations **p.L306F (yeast p.L339F)** and **p.K343E (yeast p.K376E)** caused severe loss of Oct1 protease activity, accumulation of unprocessed Oct1 substrates, and impaired respiratory growth, while **p.L71Q (yeast p.L83Q)** disrupted mitochondrial localization (PMID 27799064). **Phenotype recapitulation:** excellent at the molecular/enzymatic level (protease activity, substrate processing, respiratory-growth defect); **limitation:** cannot model organ-level phenotypes (heart, brain, lens).
- **Human cell models:** **patient fibroblasts** and **HEK293FT cells** engineered with hypomorphic MIPEP alleles recapitulate impaired post-import processing of subunits from four of five OXPHOS complexes and reduced complex abundance/activity (PMID 34620555). These bridge enzymatic defect to cellular OXPHOS phenotype but not to whole-organism disease.
- **Mouse (*Mipep*; NCBITaxon:10090):** used in metabolic/aging studies (SIRT3 processing; PMID 32115557). No published Mipep knockout model of COXPD31 disease phenotype was retrieved this session; a dedicated mammalian disease model appears to be a gap.
- **Resources:** MGI (mouse), SGD (yeast Oct1) are the relevant databases (not directly queried this session). No iPSC/organoid or zebrafish/*Drosophila*/C. elegans COXPD31 models were retrieved.

**Model limitations overall:** the available models capture the enzymatic and cellular OXPHOS defects well but do not reproduce the cardiac (LVNC/HCM), CNS, and ophthalmologic manifestations, limiting preclinical therapeutic testing.

---

## Key References (retrieved this session)

- Eldomery MK, Akdemir ZC, Vögtle FN, et al. **MIPEP recessive variants cause a syndrome of left ventricular non-compaction, hypotonia, and infantile death.** *Genome Med.* 2016;8(1):106. **PMID 27799064**; DOI 10.1186/s13073-016-0360-6; PMCID PMC5088683.
- Pulman J, Ruzzenente B, Horak M, et al. **Variants in the MIPEP gene presenting with complex neurological phenotype without cardiomyopathy, impair OXPHOS protein maturation and lead to a reduced OXPHOS abundance in patient cells.** *Mol Genet Metab.* 2021;134(3):267–273. **PMID 34620555**; DOI 10.1016/j.ymgme.2021.09.005.
- Wang L, Lu P, Yin J, et al. **Case report: Rare novel MIPEP compound heterozygous variants presenting with hypertrophic cardiomyopathy, severe lactic acidosis and hypotonia in a Chinese infant.** *Front Cardiovasc Med.* 2023;9:1095882 (eCollection 2022). **PMID 36727025**; DOI 10.3389/fcvm.2022.1095882.
- Wachoski-Dark E, Zhao T, Khan A, et al. **Mitochondrial Protein Homeostasis and Cardiomyopathy.** *Int J Mol Sci.* 2022;23(6):3353. **PMID 35328774**.
- Eldomery MK, Coban-Akdemir Z, Harel T, et al. **Lessons learned from additional research analyses of unsolved clinical exome cases.** *Genome Med.* 2017;9(1):26. **PMID 28327206**.
- Chew A, Buck EA, Peretz S, Sirugo G, Rinaldo P, Isaya G. **Cloning, expression, and chromosomal assignment of the human mitochondrial intermediate peptidase gene (MIPEP).** *Genomics.* 1997;40(3):493–496. **PMID 9073519**.
- Chew A, Sirugo G, Alsobrook JP 2nd, Isaya G. **Functional and genomic analysis of the human mitochondrial intermediate peptidase, a putative protein partner of frataxin.** *Genomics.* 2000;65(2):104–112. **PMID 10783257**.
- Kobayashi M, Higami Y. **[Metabolic Alteration in Aging Process: Metabolic Remodeling in White Adipose Tissue by Caloric Restriction].** *Yakugaku Zasshi.* 2020;140(3):383–389. **PMID 32115557** (MIPEP–SIRT3 processing; basic biology, not disease).
- OMIM 617228 (COXPD31) and OMIM 602241 (MIPEP); Orphanet **ORPHA:478049**; MONDO:0014976; DOID:0111488; MedGen C4310661 (database entries via search).

**Ontology term glossary used:** MONDO:0014976 (combined oxidative phosphorylation deficiency 31); HGNC:7104 (MIPEP); HP:0030682 (Left ventricular noncompaction); HP:0001639 (Hypertrophic cardiomyopathy); HP:0001263 (Global developmental delay); HP:0001252 (Hypotonia); HP:0001250 (Seizure); HP:0000518 (Cataract); HP:0002151 (Increased circulating lactate concentration); HP:0003348 (Hyperalaninemia); HP:0000648 (Optic atrophy); HP:0001251 (Ataxia); HP:0011968 (Feeding difficulties); HP:0000639 (Nystagmus); HP:0000252 (Microcephaly); GO:0034982 (mitochondrial protein processing); GO:0051604 (protein maturation); GO:0006508 (proteolysis); GO:0006119 (oxidative phosphorylation); GO:0004222 (metalloendopeptidase activity); GO:0005759 (mitochondrial matrix); GO:0005739 (mitochondrion); CL:0000746 (cardiac muscle cell); CL:0000540 (neuron); UBERON:0000948 (heart); UBERON:0006566 (left ventricle myocardium); UBERON:0000955 (brain); UBERON:0000965 (lens of camera-type eye); UBERON:0001134 (skeletal muscle tissue); CHEBI:24996 (lactate); CHEBI:16977 (L-alanine); CHEBI:29105 (zinc(2+)); CHEBI:16347 ((R)-carnitine); NCIT:C15747 (Supportive Care); NCIT:C15302 (Physical Therapy); NCIT:C264 (Anticonvulsant Agent); NCBITaxon:10090 (Mus musculus).

---

### Notable gaps / data not retrievable this session
- A structured **HPO annotation table with per-phenotype frequencies/onset** for OMIM:617228 (JAX and Monarch APIs were proxy-blocked); frequencies here are narrative estimates from small cohorts.
- **Exact c./p. nomenclature and the specific named OXPHOS subunits** from the Pulman 2021 full text (abstract only was accessible).
- **ClinVar/gnomAD records** and **Orphanet prevalence class** were not independently opened (the ~1,000 US figure seen in a search result is unverified).
- No **mammalian (mouse) disease model**, iPSC/organoid, or omics (transcriptomic/metabolomic/single-cell) datasets specific to COXPD31 were found.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 15 |
| On topic | 7 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1186/s13073-016-0360-6` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 40 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 34 |
| Terms named correctly | 34 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:478049` (3 mentions)
- `DOID:0111488` (2 mentions)
- `OMIM:617228` (1 mention), reported as "JAX and Monarch APIs were proxy-blocked"

36 of 40 terms resolved to a current term; the rest could not be looked up either way.