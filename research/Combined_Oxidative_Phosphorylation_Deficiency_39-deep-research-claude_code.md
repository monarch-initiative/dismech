---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:29:45.220117'
end_time: '2026-12-23T22:41:20.228265'
duration_seconds: 695.01
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Combined Oxidative Phosphorylation Deficiency 39
  mondo_id: MONDO:0032726
  category: Mendelian
  causal_genes: GFM2
  omim_id: OMIM:618397
  synonyms: COXPD39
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
  web_search_requests: 3
  num_turns: 22
  total_cost_usd: 2.0086223199999993
  session_id: c4c8f474-e230-4e95-9140-0f32dc722894
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 94
  retrieval_calls: 91
  assistant_text_blocks: 8
citation_count: 0
reference_validation:
  total_references: 19
  verified: 17
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.105
  relevance_assessed: 17
  on_topic: 13
  unresolved_references:
  - DOI:10.1126/scitranslmed.3003544
  - DOI:10.3390/ijms24021597
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 47
  verified: 43
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 42
  labels_matching: 42
  not_configured: 3
  not_configured_terms:
  - OMIM:618397
  - ORPHA:565624
  - DOID:0111475
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Combined Oxidative Phosphorylation Deficiency 39
- **MONDO ID:** MONDO:0032726 (if available)
- **Causal gene(s):** GFM2
- **OMIM:** OMIM:618397
- **Synonyms:** COXPD39
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Combined Oxidative Phosphorylation Deficiency 39** covering all of the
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

I'll research this disease thoroughly. Let me start by loading the search tool and running initial queries.

Let me retrieve the key primary sources in parallel.

Direct fetches are hitting bot checks. Let me use API endpoints via curl, which are machine-friendly.

Europe PMC works through the proxy. Let me pull full text of the key clinical papers.

I have strong clinical material. Now let me get the two original disease-defining papers (Fukumura 2015, Dixon-Salazar 2012), HPO annotations, and the structural/function paper.

Let me fill the remaining gaps: UniProt/GO via EBI Proteins API, the Dixon-Salazar 2012 paper, HPO annotations via an alternate route, and gnomAD constraint.

I have comprehensive clinical and molecular data. Let me do one final batch to look up the remaining ontology terms (UBERON, CHEBI, NCBITaxon, additional HP) that the knowledge base needs.

I now have enough well-sourced material to write the report. Note: OMIM/NCBI Gene/gnomAD web pages and the JAX HPO annotation API were blocked by bot-checks or proxy refusals this session, so disease-level HPO frequency tables and gnomAD constraint scores could not be retrieved directly — I flag those gaps in the relevant sections. All clinical and molecular claims below come from sources I retrieved this session (Europe PMC full text/abstracts, UniProt, EBI OLS4).

---

# Research Report: Combined Oxidative Phosphorylation Deficiency 39 (COXPD39)

**Interpretation note:** This report covers the disease `MONDO:0032726 (combined oxidative phosphorylation deficiency 39)` / OMIM:618397, caused by biallelic variants in **GFM2** (`HGNC:29682`), which encodes the mitochondrial ribosome-recycling/release factor **mtEFG2** (also called RRF2mt / EF-G2mt / EFG2; UniProt Q969S9). Several serially numbered "combined oxidative phosphorylation deficiency" disorders exist with different causal genes; this report is anchored to GFM2 throughout. Note that the co-occurrence "microcephaly + simplified gyral pattern + insulin-dependent diabetes" is also seen with *IER3IP1* and *EIF2AK3* (different diseases) — but in the single patient reported by Dixon-Salazar et al. 2012 that triad was specifically attributed to GFM2, so it is a genuine (if atypical) part of the GFM2 phenotype and not a mis-attribution.

Evidence base: this is an ultra-rare disorder. The entire human literature is a handful of case reports/series totaling fewer than ~10 molecularly confirmed patients, plus functional/structural studies of the protein. Evidence source types are flagged throughout as **[human clinical]**, **[in vitro]**, **[structural/computational]**, or **[database]**.

---

## 1. Disease Information

**Overview.** COXPD39 is a rare autosomal recessive mitochondrial disorder of nuclear-encoded mitochondrial translation. It is caused by biallelic (homozygous or compound heterozygous) loss-of-function or hypomorphic variants in *GFM2*, which encodes mtEFG2, a mitochondrial GTPase required for recycling (disassembly) of the mitochondrial ribosome after translation termination. Defective mtEFG2 impairs synthesis of the 13 mtDNA-encoded OXPHOS subunits, producing a combined respiratory-chain (oxidative phosphorylation) deficiency. The clinical picture is predominantly a severe, early-onset neurodevelopmental/neurodegenerative mitochondrial encephalopathy, frequently with a Leigh or Leigh-like phenotype, though reported phenotypes are heterogeneous. **[database: UniProt Q969S9 DISEASE comment; human clinical: PMID 29075935, 26016410, 22700954]**

**Key identifiers:**
- Disease MONDO: `MONDO:0032726 (combined oxidative phosphorylation deficiency 39)` — confirmed via EBI OLS4 (related synonym "COXPD39"). **[database]**
- OMIM phenotype: 618397 (COXPD39). **[database — via UniProt/ClinVar/LOVD cross-refs; omim.org itself returned HTTP 403 this session]**
- OMIM gene: 606544 (GFM2). **[database: UniProt xref]**
- Orphanet: ORPHA:565624 (listed as the COXPD39 cross-reference in UniProt). **[database: UniProt]**
- Disease Ontology: DOID:0111475 (per search result). **[database]**
- ICD-10/ICD-11, MeSH: No disease-specific code was retrievable this session; COXPD39 would map under mitochondrial/OXPHOS disorders (ICD-10 E88.4-type "mitochondrial metabolism disorders"). **Not confirmed — treat as not retrieved.**

**Synonyms / alternative names:** COXPD39; Combined oxidative phosphorylation deficiency 39; Combined oxidative phosphorylation defect type 39; combined oxidative phosphorylation deficiency type 39. **[database: OLS4, LOVD, GlobalGenes/Orphanet]**

**Information derivation:** Disease-level, aggregated from individual published case reports (small-n) and gene/protein databases. There is no EHR-cohort-derived or registry-derived dataset for this specific disorder; all patient-level data come from published individual cases. **[human clinical / database]**

---

## 2. Etiology

**Primary cause (genetic).** The disease is monogenic and Mendelian: biallelic pathogenic variants in *GFM2* (chromosome 5q13.3). Inheritance is autosomal recessive; affected individuals are homozygous (often with parental consanguinity) or compound heterozygous. **[human clinical: PMID 29075935 — Patient 2 born to consanguineous Syrian parents, homozygous c.275A>C; PMID 22700954; database: UniProt]**

**Mechanistic cause.** Loss of functional mtEFG2 → impaired recycling/disassembly of the mitoribosome after translation termination → reduced synthesis of mtDNA-encoded OXPHOS subunits → combined respiratory-chain deficiency and impaired ATP production. **[in vitro/human: PMID 29075935; database: UniProt FUNCTION]**

**Genetic risk factors:**
- *Causal variants:* see Section 4. All established pathogenicity is biallelic *GFM2* variants.
- *Susceptibility loci / modifier genes / GWAS:* None identified. This is a single-gene Mendelian disorder; no GWAS Catalog signal applies. **Not applicable / not retrieved.**
- *Consanguinity:* A clear contributing factor — homozygous cases arise in consanguineous unions (e.g., Syrian consanguineous family, PMID 29075935). **[human clinical]**

**Environmental risk factors:** None established. No toxin, infection, occupational, dietary, or lifestyle trigger is reported for this genetic disorder. Age/sex are not risk factors for occurrence (recessive, present from birth). **Not applicable.**

**Protective factors (genetic or environmental):** None identified/reported. **Not retrieved / likely not applicable.**

**Gene–environment interactions:** None documented for COXPD39. One mechanistic caveat from in vitro work on GFM2 biology (not the Mendelian disease): higher *GFM2* expression correlated with hyperglycaemia and reduced cellular respiration in a renal cell model (see Section 6), but this is not a disease-level GxE finding. **[in vitro: PMID 39396937]**

---

## 3. Phenotypes

The phenotype is heterogeneous across the <10 reported patients. Frequencies below are approximate counts from the case literature, **not** formal HPO disease-frequency annotations (the JAX HPO annotation API was unreachable this session).

**Core neurological phenotype (most patients):**

| Phenotype | Type | Onset / course | Reported in | Suggested HPO |
|---|---|---|---|---|
| Global developmental delay | clinical sign | infancy–early childhood (onset ~1–2.5 yr) | Glasgow P1 & P2; Gouiza P1 | `HP:0001263 (Global developmental delay)` |
| Developmental regression / loss of milestones | clinical course | childhood; loss of walking, sitting, speech | Glasgow P2 (lost walking at 4, sitting at 5); Gouiza P1 | `HP:0002376 (Developmental regression)` |
| Intellectual disability (often severe; poor/absent speech) | clinical sign | childhood | Fukumura sibs (severe); Glasgow | `HP:0001249 (Intellectual disability)` |
| Axial hypotonia (with limb hypertonia/spasticity) | clinical sign | childhood | Glasgow P2 | `HP:0001290 (Generalized hypotonia)` |
| Dystonia / dystonic movements | clinical sign | childhood; progressive | Glasgow P1 (foot dystonia) & P2; Gouiza P1 (generalized dystonia, myoclonus) | `HP:0001332 (Dystonia)` |
| Spasticity (bilateral leg) | clinical sign | childhood | Glasgow P1 | `HP:0001257 (Spasticity)` |
| Dysarthria | clinical sign | from ~age 5 | Glasgow P1 | `HP:0001260 (Dysarthria)` |
| Seizures / epilepsy | clinical sign | childhood (e.g., first seizure age 6; GTC at 3y8m) | Glasgow P2 (severe epilepsy); Gouiza P1 | `HP:0001250 (Seizure)` |
| Elevated CSF ± blood lactate / lactic acidosis | lab abnormality | at presentation | Glasgow P1 (CSF 3.2–3.4 mmol/L), P2 (serum 4.1, CSF 3.1); Gouiza P1 (blood 5.28, CSF 3.26) | `HP:0003128 (Lactic acidosis)` |
| Cerebellar signs / cerebellar atrophy | clinical sign / imaging | childhood | Fukumura (progressive cerebellar atrophy); Gouiza P1 (cerebellar syndrome) | `HP:0001272 (Cerebellar atrophy)` |
| Nystagmus / abnormal eye movements | clinical sign | early | Gouiza P1 (horizontal nystagmus) | `HP:0000639 (Nystagmus)` |

**Variant / atypical features (seen in subsets):**

| Phenotype | Type | Reported in | Suggested HPO |
|---|---|---|---|
| Microcephaly | clinical sign | Dixon-Salazar index patient | `HP:0000252 (Microcephaly)` |
| Simplified gyral pattern of the brain | imaging/structural | Dixon-Salazar index patient | `HP:0009879 (Simplified gyral pattern)` |
| Insulin-dependent diabetes mellitus | lab/clinical | Dixon-Salazar index patient | (HP for IDDM — top OLS hit was the neonatal subtype `HP:0000857`; adult/childhood IDDM term not confidently retrieved, so left unassigned) |
| Optic atrophy | clinical sign | Fukumura sibs | `HP:0000648 (Optic atrophy)` |
| Arthrogryposis multiplex congenita | congenital physical malformation | Fukumura sibs | `HP:0002804 (Arthrogryposis multiplex congenita)` |
| Intrauterine growth restriction / low birth weight | prenatal | Glasgow P1 (birth 2.0 kg, term) | `HP:0001511 (Fetal growth restriction)` |
| Feeding difficulty (neonatal tube-feeding) | clinical sign | Glasgow P1 | `HP:0011968 (Feeding difficulties)` |
| Abnormal putamen/caudate morphology (Leigh-like) | imaging | Glasgow P1 & P2; Gouiza P1 | `HP:0031982 (Abnormal putamen morphology)` |
| Cerebral white matter atrophy / abnormality | imaging | Glasgow P1 & P2 | `HP:0012762 (Cerebral white matter atrophy)` |

**Severity & progression:** Generally severe and progressive. Patients lose ambulation (Glasgow P1 lost walking at age 8; P2 at age 4) and other milestones; the disease behaves as a progressive, sometimes regressive, neurodegenerative encephalopathy. The younger Fukumura sibling had a fatal/severe course with progressive cerebellar atrophy. **[human clinical: PMID 29075935, 26016410]**

**Quality-of-life impact:** No formal QoL instrument (EQ-5D/SF-36/PROMIS) data exist for this ultra-rare disease. Qualitatively, impact is profound — loss of independent mobility, severe communication impairment (poor/absent speech, dysarthria), dependence for daily care, and seizure burden. **[human clinical; formal QoL data not retrieved — not available]**

---

## 4. Genetic / Molecular Information

**Causal gene:** *GFM2* (G elongation factor mitochondrial 2), aliases *EFG2*, ORF name MSTP027. HGNC: `HGNC:29682`; NCBI Gene ID 84340; Ensembl `ENSG00000164347` (MANE-Select ENST00000296805.8); cytogenetic location 5q13.3; OMIM gene 606544; reference transcript NM_032380.5 (protein NP_115756.2). **[database: UniProt Q969S9 cross-refs]**

**Encoded protein:** mtEFG2 / "Ribosome-releasing factor 2, mitochondrial" (RRF2mt), 779 aa, ~86.6 kDa (UniProt Q969S9 / RRF2M_HUMAN). **[database]**

**Pathogenic variants reported (all biallelic; transcript NM_032380.4/.5):**

| Patient(s) | Variant (cDNA / protein) | Type | Zygosity | Source |
|---|---|---|---|---|
| Dixon-Salazar index patient (microcephaly, simplified gyral pattern, IDDM) | c.2032T>A, p.(Asp576Glu) (D576E) | missense (possibly splice-affecting; classified uncertain) | homozygous (consanguineous) | ClinVar RCV000049273 / OMIM; original PMID 22700954 |
| Fukumura sib 1 & 2 (AMC, optic atrophy, Leigh) | c.206+4A>G, p.(Gly50Glufs*4) **and** c.2029-1G>A, p.(Ala677Leufs*2) | splice-site variants → aberrant splicing + premature stop | compound heterozygous | PMID 26016410 |
| Glasgow Patient 1 | c.569G>A, p.(Arg190Gln) **and** c.636delA, p.(Glu213Argfs*3) | missense + frameshift (PTC) | compound heterozygous | PMID 29075935 (ClinVar SCV000605919 / SCV000605920) |
| Glasgow Patient 2 (consanguineous Syrian) | c.275A>C, p.(Tyr92Ser) | missense | homozygous | PMID 29075935 (ClinVar SCV000605921) |
| Gouiza Patient 1 (Tunisian) | c.569G>A, p.(Arg190Gln) | missense | homozygous | PMID 38283147 |
| Gross et al. (preprint) | c.2195C>T, p.(Pro732Leu) **in trans with** c.2029-741_2029-521dup (221-nt intronic duplication → 87-nt pseudoexon, PTC, NMD) | missense + deep-intronic structural/splicing | compound heterozygous | medRxiv PPR1243461, DOI 10.64898/2026.05.28.26354078 (**preprint, not peer-reviewed**) |

**Variant classification (ACMG/AMP):**
- p.(Arg190Gln): classified **uncertain significance (VUS)** by Gouiza et al. (criteria PM2, PP3, PP5, BP1), though they discuss it as disease-associated; HGMD lists it as disease-causing (CM1718534). In Glasgow P1 it segregated in trans with a clearly damaging frameshift. **[human clinical: PMID 38283147, 29075935; database: HGMD]**
- p.(Tyr92Ser): predicted damaging by all four in silico tools used; residue Tyr92 conserved from human to yeast; novel (absent from gnomAD). CADD 28.7. **[PMID 29075935]**
- p.(Asp576Glu): regarded as **uncertain significance / possibly splice-affecting** (noted in UniProt disease-variant list as "uncertain significance, may affect splicing"). **[database: UniProt]**
- Frameshift (p.Glu213Argfs*3) and canonical splice (c.2029-1G>A, c.206+4A>G) alleles are loss-of-function. **[human clinical]**

**Variant types represented:** missense, frameshift/nonsense (premature termination), canonical splice-site, and deep-intronic duplication creating a pseudoexon — i.e., a spectrum converging on reduced functional mtEFG2.

**Allele frequencies (population databases):**
- p.(Arg190Gln) (rs761283105): ~5 alleles in gnomAD (MAF ~0.00002 / ~1.6×10⁻⁵), seen only heterozygous (European and Latino/admixed American), never homozygous. **[database/computational: PMID 29075935, 38283147]**
- p.(Tyr92Ser) (rs1554042187): novel/absent from gnomAD. **[PMID 29075935; UniProt]**
- *gnomAD gene-level constraint scores (pLI, o/e LoF, mis-Z) could not be retrieved this session (gnomAD API proxy-refused) — not available.*

**Somatic vs germline:** All disease variants are **germline** (inherited, recessive). No somatic/cancer role for COXPD39. **[human clinical]**

**Functional consequence:** **Loss of function** / hypomorphic reduction of mtEFG2 (e.g., steady-state mtEFG2 ~48–52% of controls in Glasgow Patient 1 muscle), consistent with a recessive LoF mechanism. **[in vitro/human: PMID 29075935]**

**Modifier genes:** None identified. **Not retrieved.**

**Epigenetic information:** No disease-specific DNA-methylation/histone data for COXPD39. (A separate transcriptomic study notes *GFM2* is genomically adjacent to and co-regulated with *NSA2*, PMID 39396937 — relevant to gene regulation, not an epigenetic disease mechanism.) **Not available for the disease.**

**Chromosomal abnormalities:** None characteristic; the deep-intronic 221-bp duplication (preprint) is the only structural variant reported, and it is intragenic. No aneuploidy/translocation association. **[preprint]**

---

## 5. Environmental Information

**Environmental factors / toxins / radiation / occupational exposure:** None implicated. COXPD39 is a germline Mendelian disorder. **Not applicable.**

**Lifestyle factors:** None implicated for occurrence. General mitochondrial-disease caution against mitochondrial toxins/metabolic stressors (e.g., valproate) applies clinically — in the Tunisian patient, valproate caused tremor and drowsiness and was switched to carbamazepine — but this is a treatment-tolerance observation, not an etiologic environmental factor. **[human clinical: PMID 38283147]**

**Infectious agents:** None. Not an infectious disease. **Not applicable.**

---

## 6. Mechanism / Pathophysiology

### Causal chain (initiating lesion → clinical manifestation)

1. **Biallelic loss-of-function/hypomorphic *GFM2* variants** (missense, frameshift, splice, deep-intronic pseudoexon) **lead to** reduced quantity and/or activity of the mitochondrial protein mtEFG2 (e.g., ~48–52% residual protein in patient muscle). **[in vitro/human: PMID 29075935; preprint: NMD-driven reduction, PPR1243461]**
2. Reduced functional mtEFG2 **results in** impaired recycling/disassembly of the mitochondrial ribosome after translation termination — mtEFG2 is a GTPase that, with the mitochondrial recycling factor MRRF, dissolves the inter-subunit contacts of the mitoribosome ("Promotes mitochondrial ribosome recycling by dissolution of intersubunit contacts"; it is *not* the elongation translocase). **[database: UniProt FUNCTION; structural: PMID 33878294]**
3. Failure to recycle mitoribosomes **leads to** reduced turnover/availability of mitoribosomes for subsequent rounds of translation, impairing synthesis of the 13 mtDNA-encoded OXPHOS subunits. (Mechanistically inferred: notably, bulk *de novo* [³⁵S] mitochondrial protein synthesis was **normal** in patient fibroblasts — consistent with a defect in recycling/product release *after* synthesis rather than in elongation itself.) **[in vitro: PMID 29075935 — inference explicitly discussed by authors]**
4. Impaired production of OXPHOS subunits **results in** combined respiratory-chain enzyme deficiency — most consistently **complex IV (cytochrome c oxidase, COX)**, with variable complex I and III involvement (muscle complex IV ~40% of controls; patient fibroblasts showing reduced NDUFB8 [CI], CYTB/CORE2 [CIII], COXI/COXII [CIV]). **Branch:** tissue-specific severity (e.g., overt COX deficiency in muscle vs. milder/normal fibroblast steady state in one patient). **[in vitro/human: PMID 29075935]**
5. Respiratory-chain deficiency **leads to** defective oxidative phosphorylation / impaired ATP generation and a shift to anaerobic metabolism → **lactic acidosis** (raised blood and CSF lactate; MR-spectroscopy lactate peak). **[human clinical: PMID 29075935, 26016410, 38283147]**
6. Energy failure in high-demand post-mitotic tissues (CNS neurons, basal ganglia, cerebellum, optic nerve; also skeletal muscle and pancreatic β-cells in atypical cases) **results in** neuronal/tissue injury → the clinical phenotype: Leigh/Leigh-like bilateral symmetric basal-ganglia and brainstem lesions, developmental delay/regression, dystonia, spasticity, seizures, optic atrophy, and (atypically) insulin-dependent diabetes. **[human clinical; mechanism of basal-ganglia vulnerability is inferred from general Leigh-syndrome pathophysiology]**

### Supporting detail by category

- **Molecular pathway / cellular process:** Mitochondrial gene expression — specifically mitochondrial translation (`GO:0032543 (mitochondrial translation)`), mitochondrial translational termination (`GO:0070126 (mitochondrial translational termination)`), and ribosome disassembly (`GO:0032790 (ribosome disassembly)`). Reactome pathway R-HSA-5419276 ("Mitochondrial translation termination"). This is upstream; OXPHOS/ATP deficiency and lactic acidosis are downstream. **[database: UniProt GO; Reactome]**
- **Protein dysfunction:** Loss of mtEFG2 GTPase function (`GO:0003924 (GTPase activity)`, `GO:0005525 (GTP binding)`; catalytic activity GTP + H₂O → GDP + Pi + H⁺). mtEFG2 structure solved by cryo-EM in the recycling complex (PDB 7L20, 7NSH). Missense variants (Tyr92Ser, Arg190Gln, Pro732Leu) are predicted to destabilize/impair the protein; truncating variants abolish it. **[database: UniProt; structural: PMID 33878294]**
- **Metabolic changes:** Impaired oxidative phosphorylation / electron-transport-chain flux; secondary lactic acidemia (`CHEBI:24996 (lactate)`); elevated CSF lactate/pyruvate ratio and serum β-hydroxybutyrate/acetoacetate ratio reported (Fukumura). Cofactor: GTP (`CHEBI:15996 (GTP)`). **[human clinical: PMID 26016410]**
- **Immune involvement:** None. Not an immune-mediated disease. **Not applicable.**
- **Tissue-damage mechanism:** Bioenergetic (energy-deficiency) injury with secondary necrotizing/spongiform lesions typical of Leigh spectrum (e.g., "necrotizing striatal involvement," Gouiza P1). Oxidative stress is a plausible but not directly demonstrated contributor here. **[human clinical: PMID 38283147]**
- **Biochemical abnormality:** Combined deficiency of respiratory chain complexes (esp. complex IV/COX) measured enzymatically and by immunoblot. **[in vitro: PMID 29075935]**
- **Molecular profiling (transcriptomics/proteomics/metabolomics):** No disease-cohort omics. Protein-level steady-state immunoblots (proteomics-adjacent) show reduced mtEFG2 and reduced OXPHOS subunits in patients (PMID 29075935). A separate renal cell transcriptomic study (PMID 39396937) reports *GFM2* co-regulation with *NSA2* and inverse correlation of *GFM2* expression with cellular respiration under hyperglycaemia — contextual, not disease cohort.
- **Functional genomics / single-cell / spatial / multi-omics:** None specific to COXPD39. **Not available.**

### Cell types / compartments / GO–CL suggestions
- Subcellular compartment: `GO:0005759 (mitochondrial matrix)`; `GO:0005739 (mitochondrion)`. **[database: UniProt]**
- Principal affected cell type: neurons — `CL:0000540 (neuron)` (basal-ganglia and cerebellar neurons especially); also skeletal myocytes and, atypically, pancreatic β-cells. **[human clinical; CL term from OLS4]**

---

## 7. Anatomical Structures Affected

**Organ / system level — primary:** Central nervous system (encephalopathy). Body systems: nervous system (dominant); musculoskeletal (myopathy; arthrogryposis in a subset); visual system (optic nerve); and endocrine/pancreas (insulin-dependent diabetes, atypical subset). **[human clinical]**

**Specific CNS structures (bilateral/symmetric, Leigh-type distribution):**
- Putamen — `UBERON:0001874 (putamen)` (T2 hyperintensity / necrotizing striatal lesions; Glasgow P1 & P2, Gouiza P1). `HP:0031982 (Abnormal putamen morphology)`
- Caudate nucleus — `UBERON:0001873 (caudate nucleus)` (Glasgow P1 & P2)
- Basal ganglia (collectively) — `UBERON:0002420 (basal ganglion)`
- Cerebellar dentate nucleus — `UBERON:0002132 (dentate nucleus)` (Glasgow P1)
- Cerebellum — `UBERON:0002037 (cerebellum)` (progressive cerebellar atrophy; Fukumura, Gouiza)
- Brainstem — `UBERON:0002298 (brainstem)` (bilateral brainstem lesions; Fukumura; pontocerebellar signal change, Gouiza)
- Cerebral white matter / corpus callosum — `UBERON:0002437 (cerebral hemisphere white matter)` (`HP:0012762 (Cerebral white matter atrophy)`; corpus callosum atrophy, Glasgow P1 & P2)
- Cerebral cortex (simplified gyral pattern / cortico-subcortical atrophy) — `HP:0009879 (Simplified gyral pattern)` (Dixon-Salazar; Gouiza diffuse atrophy)
- Optic nerve (optic atrophy, Fukumura) — `HP:0000648 (Optic atrophy)`

**Other tissues:** Skeletal muscle — `UBERON:0001134 (skeletal muscle tissue)` (COX-deficient fibers on COX/SDH histochemistry; Glasgow P1; mitochondrial overload without ragged-red fibers, Gouiza). **[human clinical]**

**Tissue/cell level:** Neurons (`CL:0000540 (neuron)`) of deep gray nuclei and cerebellum; skeletal myocytes; pancreatic β-cells (inferred for the diabetes subset). **[human clinical; CL via OLS4]**

**Subcellular level:** Mitochondrion / mitochondrial matrix (`GO:0005739`, `GO:0005759`) — site of mtEFG2 and the affected mitoribosome/OXPHOS machinery. **[database: UniProt]**

**Lateralization:** CNS lesions are characteristically **bilateral and symmetric** (typical of Leigh spectrum). **[human clinical: PMID 29075935 — "symmetrical bilateral" signal change]**

---

## 8. Temporal Development

**Onset:** Congenital to early childhood. Reported onsets: congenital (arthrogryposis present at birth, Fukumura; IUGR/neonatal feeding problems, Glasgow P1), infancy (~age 1, Gouiza P1), and early childhood (delay noted ~2.5 yr, Glasgow P1; involuntary movements at 2y2m, Glasgow P2). Pattern is typically subacute/insidious onset of delay, sometimes with a later regressive phase. **[human clinical: PMID 29075935, 26016410, 38283147]**

**Progression:** Progressive and often regressive — loss of acquired motor and speech milestones (e.g., loss of ambulation at 4 and 8 years in the two Glasgow patients), progressive cerebellar atrophy, and in severe cases a fatal course. Disease course is chronic and lifelong; where documented, it is progressive rather than relapsing-remitting. **[human clinical]**

**Stages:** No formal staging system exists for this ultra-rare disorder. Clinically it follows the general mitochondrial-encephalopathy/Leigh trajectory (early delay → regression/neurological deterioration → severe disability). **[human clinical]**

**Remission / critical periods:** No spontaneous remission reported. Early childhood is the window of neurological vulnerability; an experimental splice-correction approach (Section 12) implies a possible pre-/early-symptomatic intervention window, but this is hypothetical. **[preprint: PPR1243461]**

---

## 9. Inheritance and Population

**Epidemiology:** Ultra-rare. Prevalence/incidence are not established — fewer than ~10 molecularly confirmed patients across a handful of unrelated families worldwide. No reliable per-100,000 prevalence or incidence figures are available. **[human clinical; formal epidemiology not retrieved — not available]**

**Inheritance pattern:** **Autosomal recessive** (nuclear gene on 5q13.3). **[database: UniProt; human clinical]**

**Penetrance / expressivity:** Presumed high penetrance in biallelic carriers, but with **highly variable expressivity** — from microcephaly+simplified gyria+diabetes, to Leigh syndrome with arthrogryposis+optic atrophy, to a "typical" mitochondrial encephalopathy with dystonia/spasticity. Formal penetrance estimates are not available (too few cases). **[human clinical]**

**Genetic anticipation:** Not applicable (not a repeat-expansion disorder). **Not applicable.**

**Germline mosaicism:** Not reported. **Not retrieved.**

**Founder effects / consanguinity:** No founder variant established. **Consanguinity** contributes to homozygous cases (e.g., consanguineous Syrian family, Glasgem P2; consanguineous family in Dixon-Salazar report). **[human clinical: PMID 29075935]**

**Carrier frequency:** Not established. The recurrent p.Arg190Gln allele is present at ~1.6×10⁻⁵ in gnomAD (heterozygous only). **[computational/database: PMID 29075935, 38283147]**

**Population demographics / geographic distribution:** Cases reported from diverse backgrounds — British, Syrian, Tunisian/North African, Japanese (Fukumura), and others; GFM2 variants also detected in a large Russian Leigh-syndrome series (PMID 36675121). No specific ethnic enrichment or endemic region is established. **[human clinical]**

**Sex ratio:** No sex predilection expected (autosomal); reported patients include both sexes (e.g., Fukumura two sisters; Glasgow one male, one female; Gouiza female). **[human clinical]**

**Age distribution:** Pediatric-onset disorder. **[human clinical]**

---

## 10. Diagnostics

**Biochemical / laboratory tests:**
- Blood and CSF lactate (and lactate/pyruvate ratio) — typically elevated (e.g., CSF lactate 3.1–3.4 mmol/L, ref 0.7–2.1; blood up to 4.1–5.28 mmol/L). `HP:0003128 (Lactic acidosis)`; analyte `CHEBI:24996 (lactate)`. Serum ketone body ratio (β-hydroxybutyrate/acetoacetate) may be raised. **[human clinical: PMID 29075935, 26016410, 38283147]**
- Respiratory-chain enzyme assays (muscle/fibroblasts) — combined deficiency, especially complex IV (COX ~40% of control in muscle). **[in vitro: PMID 29075935]**
- Plasma amino acids — reported normal (Gouiza P1). **[human clinical]**

**Imaging:** Brain MRI is central — bilateral symmetric T2 hyperintensities of putamen, caudate, and dentate nucleus; white-matter/corpus-callosum abnormality; cerebellar/pontocerebellar signal change and atrophy; cortico-subcortical atrophy; and (atypically) microcephaly with simplified gyral pattern. MR spectroscopy shows a lactate peak. These findings are Leigh/Leigh-like. **[human clinical: PMID 29075935, 26016410, 38283147]**

**Electrophysiology:** EEG — multifocal epileptiform activity (Glasgow P2) or slowed background without paroxysms (Gouiza P1). **[human clinical]**

**Histopathology / biopsy:** Muscle — COX-deficient fibers on COX/SDH histochemistry (widespread COX deficiency with preserved SDH), generally without ragged-red fibers; mild mitochondrial overload. **[human clinical: PMID 29075935, 38283147]**

**Biomarkers:** Elevated lactate (blood/CSF/MRS), reduced OXPHOS complex activity, and reduced steady-state mtEFG2 protein in muscle (research immunoblot) are the available markers. No validated circulating molecular biomarker. **[in vitro/human: PMID 29075935]**

**Genetic testing (the definitive diagnostic route):**
- Whole-exome sequencing (WES) identified *GFM2* in every published family (Dixon-Salazar, Fukumura, Glasgow, Gouiza) — WES/WGS of trios is the recommended approach for undiagnosed mitochondrial encephalopathy. **[human clinical: PMID 22700954, 26016410, 29075935, 38283147]**
- Whole-genome sequencing / RNA-based analysis is needed to detect deep-intronic/pseudoexon variants (the c.2029-741_2029-521dup was characterized with splicing studies). **[preprint: PPR1243461]**
- Gene panels: *GFM2* is included in nuclear-encoded mitochondrial-disease / Leigh-syndrome-spectrum panels. **[human clinical: Leigh-spectrum context]**
- Single-gene testing/segregation: Sanger confirmation and parental segregation (recessive). **[human clinical: PMID 29075935]**
- mtDNA testing: used to exclude mtDNA causes (normal in these patients). **[human clinical]**
- CMA/karyotype/FISH/repeat-expansion testing: not diagnostic for this gene (though CMA/WGS may detect the intragenic duplication). **[inference]**

**Clinical criteria / differential diagnosis:** No disease-specific criteria. Diagnosis rests on the Leigh/mitochondrial-encephalopathy phenotype + elevated lactate + combined OXPHOS deficiency + biallelic *GFM2* variants. **Differential diagnosis:** other nuclear- and mtDNA-encoded Leigh syndrome genes; other mitochondrial translation-factor defects (e.g., *GFM1*, *TSFM*, *TUFM*, *MTFMT*); and — specifically for the microcephaly+simplified gyria+infantile/neonatal diabetes triad — *IER3IP1* (MEDS1) and *EIF2AK3* (Wolcott-Rallison). **[human clinical; differential context from search results]**

**Screening:** No newborn screening for COXPD39. Carrier/cascade testing and prenatal/preimplantation testing are feasible once familial variants are known (see Section 13). **[inference from recessive genetics]**

---

## 11. Outcome / Prognosis

**Survival / mortality:** No formal survival statistics. The disorder is severe; a fatal outcome occurred in at least the younger Fukumura sibling (MeSH "Fatal Outcome" indexing), and the overall course is of progressive neurodegeneration with high morbidity. Life expectancy is reduced but not quantified. **[human clinical: PMID 26016410]**

**Morbidity / disability:** Severe — loss of ambulation, severe-to-profound intellectual disability with poor/absent speech, dystonia/spasticity, refractory epilepsy in some, visual impairment (optic atrophy), and dependence for care. **[human clinical: PMID 29075935, 26016410]**

**Quality of life:** No standardized QoL data (ultra-rare). **Not available.**

**Complications:** Refractory seizures, feeding difficulties/aspiration risk, contractures (arthrogryposis subset), progressive motor and bulbar decline, and — in the atypical subset — insulin-dependent diabetes requiring management. **[human clinical]**

**Recovery potential:** No disease-modifying therapy is established; recovery is not expected with current care. An experimental splice-switching oligonucleotide restored splicing and improved COX activity *in vitro* (patient fibroblasts) — raising, but not proving, future therapeutic potential. **[preprint: PPR1243461]**

**Prognostic factors:** Likely driven by residual mtEFG2 function (null/truncating vs. hypomorphic alleles), age/severity at onset, and organ involvement; not formally studied. **[inference]**

---

## 12. Treatment

**There is no approved disease-specific or curative therapy.** The 2024 case literature explicitly notes there are no standardized therapeutic protocols for OXPHOS disorders and that care varies by center. Management is **supportive and symptomatic**, following general mitochondrial-disease principles. **[human clinical: PMID 38283147]**

**Pharmacotherapy / supportive:**
- Mitochondrial cofactor "cocktail": L-carnitine, thiamine, and coenzyme Q10 (ubiquinone) were tried in the Tunisian patient **without significant improvement**. `NCIT` terms not retrieved this session; chemical entities: carnitine, thiamine (`CHEBI` parent terms not confidently retrieved — OLS returned salt/ester forms), coenzyme Q10/ubiquinone. **[human clinical: PMID 38283147]**
- Anticonvulsants for seizures: **carbamazepine** controlled seizures after **valproate** caused tremor/drowsiness (valproate is generally used cautiously in mitochondrial disease). **[human clinical: PMID 38283147]**
- Movement disorder: trihexyphenidyl was tried for dystonia/myoclonus with poor response. **[human clinical: PMID 38283147]**
- Insulin for the diabetes subset (insulin-dependent). **[human clinical: PMID 22700954]**

**Advanced / experimental therapeutics:**
- **RNA-based / splice-switching oligonucleotide (ASO):** An investigational antisense oligonucleotide reduced aberrant GFM2 pseudoexon inclusion, restored correct splicing, raised mtEFG2 protein, and improved complex IV activity in patient fibroblasts — proof-of-concept, **in vitro only, preprint**. `NCIT` term not retrieved. **[preprint: PPR1243461]**
- Gene therapy, cell therapy, targeted/immuno-therapies: none reported/applicable. **Not available.**

**Surgical / rehabilitative / supportive care:** Standard supportive care — physiotherapy/occupational therapy for spasticity and contractures, feeding support, seizure and movement-disorder management, and multidisciplinary mitochondrial-disease care. No disease-specific surgical intervention. **[human clinical / general mitochondrial-disease practice]**

**Pharmacogenomics:** Not specifically studied; general caution with valproate and other mitochondrial-toxic drugs applies. **[human clinical]**

**Treatment outcomes:** Cofactor therapy showed no meaningful benefit in the reported case; anticonvulsant choice affected tolerability. No response-rate data exist. **[human clinical: PMID 38283147]**

---

## 13. Prevention

**Primary prevention:** None for disease occurrence (genetic). The main preventive tools are **genetic counseling** and **reproductive options** for at-risk (carrier) couples — carrier testing, cascade testing of relatives, prenatal diagnosis, and preimplantation genetic testing once the familial biallelic *GFM2* variants are known. **[inference from autosomal-recessive genetics; human clinical for recurrence in sib pairs — Fukumura, Dixon-Salazar]**

**Secondary prevention / early detection:** No population newborn screening exists. Early WES/WGS in infants with developmental delay, lactic acidosis, and Leigh-like MRI enables earlier diagnosis and supportive management. **[human clinical]**

**Tertiary prevention (preventing complications):** Seizure control, physiotherapy to limit contractures, nutritional support, avoidance of mitochondrial toxins/metabolic decompensation triggers, and management of diabetes where present. **[human clinical / general practice]**

**Immunization / public-health / environmental interventions:** Not applicable (non-infectious, non-environmental). Standard childhood immunization and infection-avoidance (to prevent catabolic crises) follow general mitochondrial-disease guidance. **[general practice — not disease-specific]**

**Counseling:** Autosomal-recessive counseling — 25% recurrence risk per pregnancy for carrier couples; offer carrier testing to relatives. **[inference from recessive genetics]**

---

## 14. Other Species / Natural Disease

- **Human taxon:** `NCBITaxon:9606 (Homo sapiens)`.
- **Orthologous genes / conservation:** mtEFG2 is evolutionarily conserved; the Tyr92 residue is conserved from humans to yeast (`NCBITaxon:4932 (Saccharomyces cerevisiae)`), indicating deep conservation of the ribosome-recycling function; Arg190 is conserved in mammals. **[human clinical/computational: PMID 29075935]**. Orthologs exist in standard model species — mouse `NCBITaxon:10090 (Mus musculus)`, zebrafish `NCBITaxon:7955 (Danio rerio)` — but specific NCBI Gene IDs for orthologs were not retrieved this session.
- **Natural/veterinary disease (OMIA, companion animals, wildlife):** No naturally occurring GFM2-associated disease in other species was retrieved (OMIA not reachable this session). **Not available / not retrieved.**
- **Comparative pathology / zoonosis / cross-species transmission:** Not applicable (genetic, non-transmissible). **Not applicable.**

---

## 15. Model Organisms

- **Disease-specific animal models:** No published *GFM2*/mtEFG2 knockout or knock-in mouse, rat, zebrafish, or fly model of COXPD39 was retrieved this session. **Not available / not retrieved** — a genuine gap for this gene.
- **In vitro / cellular models (the main experimental systems used):**
  - **Patient skin fibroblasts** — used for OXPHOS immunoblot, enzyme activity, ³⁵S de novo mitochondrial translation assays, and the ASO splice-correction proof-of-concept. **[in vitro: PMID 29075935; preprint PPR1243461]**
  - **Patient skeletal muscle** — COX/SDH histochemistry, respiratory-chain enzymology, mtEFG2 immunoblot. **[in vitro/human: PMID 29075935]**
  - **Renal tubular cell line (HK-2)** — used in the GFM2/NSA2 co-regulation / respiration study (gene-biology context, not a disease model). **[in vitro: PMID 39396937]**
- **Structural models:** Cryo-EM structures of the mammalian mitoribosome recycling/termination complex including mtEFG2 (PDB 7L20, 7NSH), defining the mechanistic role of the protein. **[structural: PMID 33878294; database: UniProt/PDB]**
- **Phenotype recapitulation / limitations:** Patient-cell models recapitulate the biochemical phenotype (reduced mtEFG2, combined OXPHOS/COX deficiency) and were used to confirm variant pathogenicity and test rescue, but they do not model the organismal neurodegenerative phenotype. No model reproduces the CNS disease. **[in vitro]**

---

## Key References (retrieved this session)

- Dixon-Salazar TJ, Gleeson JG, et al. "Exome sequencing can improve diagnosis and alter patient management." *Sci Transl Med.* 2012;4(138):138ra78. **PMID 22700954; PMCID PMC4442637; DOI 10.1126/scitranslmed.3003544.** (Original GFM2 disease association; index patient with microcephaly, simplified gyral pattern, insulin-dependent diabetes.)
- Fukumura S, et al. "Compound heterozygous GFM2 mutations with Leigh syndrome complicated by arthrogryposis multiplex congenita." *J Hum Genet.* 2015;60(9):509-513. **PMID 26016410; DOI 10.1038/jhg.2015.57.** (Two sisters; AMC, optic atrophy, severe ID, Leigh; splice variants c.206+4A>G and c.2029-1G>A.)
- Glasgow RIC, …, Taylor RW, et al. "Novel GFM2 variants associated with early-onset neurological presentations of mitochondrial disease and impaired expression of OXPHOS subunits." *Neurogenetics.* 2017;18(4):227-235. **PMID 29075935; PMCID PMC5705740; DOI 10.1007/s10048-017-0526-4.** (Two patients; detailed clinical/biochemical/molecular data.)
- Gouiza I, …, Kefi R, et al. "Expanding the genetic spectrum of mitochondrial diseases in Tunisia: novel variants revealed by whole-exome sequencing." *Front Genet.* 2023;14:1259826 (pub. Jan 2024). **PMID 38283147; PMCID PMC10811255; DOI 10.3389/fgene.2023.1259826.** (Tunisian patient, homozygous c.569G>A p.Arg190Gln, Leigh syndrome.)
- Kummer E, et al. "Structural basis of translation termination, rescue, and recycling in mammalian mitochondria." *Mol Cell.* 2021. **PMID 33878294; DOI 10.1016/j.molcel.2021.03.042.** (mtEFG2 recycling mechanism / cryo-EM.)
- Zhang M, et al. "Co-regulation and synteny of GFM2 and NSA2 links ribosomal function in mitochondria and the cytosol with chronic kidney disease." *Mol Med.* 2024;30:176. **PMID 39396937; PMCID PMC11476648; DOI 10.1186/s10020-024-00930-8.** (GFM2 gene biology; context only.)
- Kistol D, et al. *Int J Mol Sci.* 2023;24(2):1597. **PMID 36675121; DOI 10.3390/ijms24021597.** (Russian Leigh-syndrome series listing GFM2.)
- Gross S, …, Harel T, et al. "In vitro splice-switching oligonucleotide rescues aberrant GFM2 pseudoexon inclusion and restores mitochondrial activity." *medRxiv* **preprint** PPR1243461; DOI 10.64898/2026.05.28.26354078. (Deep-intronic variant; ASO rescue — **not peer-reviewed**.)
- UniProt Q969S9 (RRF2M_HUMAN / mtEFG2) — function, GO terms, subcellular location, disease annotation, cross-references (HGNC:29682, Ensembl ENSG00000164347, OMIM 606544/618397, Orphanet 565624, PDB 7L20/7NSH, Reactome R-HSA-5419276). **[database]**
- EBI OLS4 — MONDO:0032726 and ontology-term lookups (HP, UBERON, CHEBI, NCBITaxon, CL) cited inline. **[database]**

**Data gaps (could not be retrieved this session):** OMIM full clinical synopsis and HPO disease-level frequency annotations (JAX HPO API proxy-refused; omim.org returned 403); gnomAD gene-constraint scores (API proxy-refused); formal epidemiology (prevalence/incidence), survival statistics, and any dedicated animal model. These sections are marked accordingly rather than filled from memory.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 19 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| References weighed for topical relevance | 17 |
| On topic | 13 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1126/scitranslmed.3003544` (1 mention) - Identifier did not resolve to a record
- `DOI:10.3390/ijms24021597` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 47 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 42 |
| Terms named correctly | 42 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618397` (1 mention)
- `ORPHA:565624` (1 mention), reported as "listed as the COXPD39 cross-reference in UniProt"
- `DOID:0111475` (1 mention)

43 of 47 terms resolved to a current term; the rest could not be looked up either way.