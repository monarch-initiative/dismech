---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-30T16:55:04.623102'
end_time: '2026-12-30T17:04:24.692222'
duration_seconds: 560.07
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Severe Congenital Neutropenia 5, Autosomal Recessive
  mondo_id: MONDO:0014118
  category: Mendelian
  causal_genes: VPS45
  omim_id: OMIM:615285
  synonyms: congenital neutropenia-bone marrow fibrosis-nephromegaly syndrome; vps45
    deficiency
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
  - claude-opus-5-6
  web_search_requests: 5
  num_turns: 39
  total_cost_usd: 2.0317825299999996
  session_id: bc91f28d-1469-4aba-b64e-925b7d2eaf13
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 242
  retrieval_calls: 239
  assistant_text_blocks: 2
citation_count: 39
reference_validation:
  total_references: 27
  verified: 26
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.037
  quotes_checked: 13
  quotes_valid: 12
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:33623350
  relevance_assessed: 26
  on_topic: 13
  off_topic: 1
  off_topic_references:
  - PMID:32804076
  unresolved_references:
  - DOI:10.21911/aai.2024.617
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 93
  verified: 88
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 76
  labels_matching: 76
  not_configured: 4
  not_configured_terms:
  - ORPHA:369852
  - OMIM:615285
  - MGI:891965
  - RGD:621267
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Severe Congenital Neutropenia 5, Autosomal Recessive
- **MONDO ID:** MONDO:0014118 (if available)
- **Causal gene(s):** VPS45
- **OMIM:** OMIM:615285
- **Synonyms:** congenital neutropenia-bone marrow fibrosis-nephromegaly syndrome; vps45 deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Severe Congenital Neutropenia 5, Autosomal Recessive** covering all of the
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

PubMed, PMC and Europe PMC have been failing intermittently, so I'm retrying the key papers one at a time through other sources before I write the report.

# Severe Congenital Neutropenia 5, Autosomal Recessive (VPS45 deficiency): research report

**Scope.** This report covers MONDO:0014118 (congenital neutropenia-myelofibrosis-nephromegaly syndrome), OMIM 615285. The causal gene is **VPS45**, HGNC:14579 (VPS45), on chromosome 1q21.2. The identifiers, gene and name all agree.

**Evidence base and limits**
- The literature consists of case reports and small series. A 2025 abstract cites "fewer than 40 cases reported" ([Kilich 2025](https://cdn.rupress.org/article-minimal/277636)).
- I read the main text of three papers: Vilboux 2013, Alotaibi 2020 and Kostel Bal 2024. I read most of Shadur 2019, but not its complete transplant table.
- The other primary papers were read as abstracts only, unless stated.
- Karaatmaca 2020 (PMID 32037586) and Hashem 2023 (PMID 36913133) have no PubMed abstract, so I could not extract their findings.
- The OMIM entry and the Orphanet web page could not be opened. OMIM-derived features come from HPO and GARD, and Orphanet data come from the Orphadata API.
- Evidence types are tagged as [human], [in vitro], [model], [computational] or [database].

---

## 1. Disease information

**Overview.** SCN5 is an ultra-rare primary immunodeficiency with onset in the newborn period or infancy. Its main features are:
- severe neutropenia with neutrophil dysfunction that does not respond to G-CSF
- marrow fibrosis with extramedullary hematopoiesis, causing hepatosplenomegaly and often nephromegaly
- progressive anemia and thrombocytopenia
- life-threatening infection
- neurological disease, in a genotype-dependent subset

Orphanet defines it as "A rare, genetic, primary immunodeficiency disorder characterized by severe congenital neutropenia, bone marrow fibrosis and neutrophil dysfunction which is refractory to granulocyte colony-stimulating factor" ([Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/369852)). The first reports, both in 2013, were [PMID 23599270](https://pubmed.ncbi.nlm.nih.gov/23599270/) and [PMID 23738510](https://pubmed.ncbi.nlm.nih.gov/23738510/).

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0014118 (congenital neutropenia-myelofibrosis-nephromegaly syndrome) | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0014118) |
| OMIM phenotype / gene | 615285 / 610035 | [UniProt](https://rest.uniprot.org/uniprotkb/Q9NRW7.txt) |
| Orphanet | ORPHA:369852 | OLS4 |
| DOID / GARD / MedGen | 0112132 / 0017585 / 815361 | OLS4 |
| UMLS | C3809031 (MONDO, MedGen); C4755251 (Orphanet) | OLS4; Orphadata |
| NCIt | C176612 | [GARD](https://rarediseases.info.nih.gov/assets/singles/17585.json) |
| ICD-10 | D70 (the ORPHA code is narrower than D70) | Orphadata |
| ICD-11, MeSH | No mapping found in the records retrieved | – |

**Synonyms:** SCN5; VPS45 deficiency; neutropenia, severe congenital, 5, autosomal recessive; congenital neutropenia-bone marrow fibrosis-nephromegaly syndrome (OLS4).

**Source type.** Disease-level resources (OMIM, HPO, GARD, Orphanet) aggregate published case reports. HPO frequencies for this disease come from a single paper of seven children ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:615285)).

---

## 2. Etiology

**Cause.** Biallelic germline VPS45 variants. In the NEJM series, "All seven affected children had homozygous mutations" ([PMID 23738510](https://pubmed.ncbi.nlm.nih.gov/23738510/)) [human].

**Genetic risk factors**
- Parental consanguinity is the main risk factor. All 16 patients reported before 2019 were born to consanguineous parents ([Shadur 2019, PMID 30294941](https://pmc.ncbi.nlm.nih.gov/articles/PMC6249036/)).
- Consanguinity is not required. One family carried two different missense variants in trans ([Kilich 2025](https://cdn.rupress.org/article-minimal/277636)).
- An affected sibling is a risk factor, as expected for recessive inheritance.
- I found no GWAS susceptibility loci or validated modifier genes.

**Environmental risk, protective factors and gene-environment interaction.** I found no published evidence of environmental causes, protective alleles or protective exposures. Infection is a consequence and the main cause of death, not a cause of the disease.

---

## 3. Phenotypes

### 3.1 Core features

Counts are HPO annotations from the seven children in PMID 23738510 ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:615285)). They overstate how uniform the disease is, as the later cohorts in 3.2 show.

| Phenotype | HPO term | Frequency | Type |
|---|---|---|---|
| Neutropenia | HP:0001875 (Decreased total neutrophil count) | 7/7 | Laboratory |
| Recurrent infections | HP:0002719 (Recurrent infections) | 7/7 | Clinical |
| Anemia | HP:0001903 (Anemia) | 7/7 | Laboratory |
| Thrombocytopenia | HP:0001873 (Thrombocytopenia) | 7/7 | Laboratory |
| Splenomegaly | HP:0001744 (Splenomegaly) | 7/7 | Sign |
| Hepatomegaly | HP:0002240 (Hepatomegaly) | 7/7 | Sign |
| Nephromegaly | HP:0000105 (Enlarged kidney) | 7/7 | Sign |
| Extramedullary hematopoiesis | HP:0001978 (Extramedullary hematopoiesis) | 5/5 | Pathology |
| Raised immunoglobulins | HP:0010702 (Increased circulating immunoglobulin concentration) | 7/7 | Laboratory |
| Failure to thrive | HP:0001508 (Failure to thrive) | 7/7 | Sign |
| Chronic diarrhea | HP:0002028 (Chronic diarrhea) | 7/7 | Symptom |
| Leukopenia | HP:0001882 (Decreased total leukocyte count) | 5/7 | Laboratory |
| Global developmental delay | HP:0001263 (Global developmental delay) | 2/7 | Neurodevelopmental |
| Onset | HP:0003593 (Infantile onset) / HP:0003623 (Neonatal onset) | 5/7 / 2/7 | Onset |

### 3.2 Additional and later-reported features

- **Marrow fibrosis**, HP:0011974 (Myelofibrosis). Pre-G-CSF biopsies showed hypercellularity, HP:0031020 (Bone marrow hypercellularity), with reticulin fibrosis of grade 3 out of 4 ([Vilboux 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3787600)).
- **Neutrophil dysfunction**, HP:0011990 (Abnormal neutrophil physiology). This includes HP:0040238 (Impaired neutrophil chemotaxis) and HP:0003203 (Decreased neutrophil oxidative burst).
- **Platelet dysfunction**, HP:0003540 (Impaired platelet aggregation). The Blood paper reports "defective platelet aggregation" ([PMID 23599270](https://pubmed.ncbi.nlm.nih.gov/23599270/)).
- **Circulating nucleated red cells**, HP:0033281 (Circulating nucleated red blood cells) (Vilboux 2013), and HP:0001923 (Reticulocytosis) (Orphadata).
- **Infections:**
  - HP:0025615 (Abscess) and HP:0002090 (Pneumonia).
  - Cultures in the NEJM series grew mainly *Staphylococcus aureus* and *Aspergillus* (Vilboux 2013).
  - In the Turkish series, three of four patients had neonatal sepsis, two had omphalitis and one had temporal mastoiditis ([Kostel Bal 2024, doi:10.21911/aai.2024.617](https://aai.org.tr/pdf.php?id=533)).
- **Lymphoid defects.** All four Turkish patients had lymphopenia, with CD8 cells most affected and mitogen responses "markedly decreased" (Kostel Bal 2024). This contrasts with the normal T-cell subsets and mitogen responses in the NEJM series.
- **Neurological features:**
  - HP:0000639 (Nystagmus), HP:0100704 (Cerebral visual impairment) and HP:0000365 (Hearing impairment)
  - HP:0001252 (Hypotonia), HP:0001270 (Motor delay) and HP:0001251 (Ataxia)
  - HP:0033725 (Thin corpus callosum) and HP:0002353 (EEG abnormality)
  - Sources: Vilboux 2013, Shadur 2019 and Kostel Bal 2024
- **Facial and skeletal features.** Reported findings are a prominent forehead, almond-shaped palpebral fissures, a bulbous nasal tip, a high palate and 11 rib pairs (Kostel Bal 2024). Orphanet also lists osteosclerosis.
- **Oral disease**, HP:0000704 (Periodontitis). A Saudi child aged 3 years 9 months had generalized alveolar bone loss, HP:0410027 (Alveolar bone loss around teeth), and attachment loss of 4–7 mm. Her 22-month-old sister had mild gingival inflammation, HP:0000230 (Gingivitis) ([Alotaibi 2020, PMID 33623350](https://pubmed.ncbi.nlm.nih.gov/33623350/)).
- **HLH-like presentation.** A 15-year-old transplanted at 4 months for presumed HLH was later found to have biallelic VPS45 variants. Her marrow showed no hemophagocytes (Kilich 2025). A congress poster describes two further infants with p.Glu238Lys, one with an HLH-like course ([EAACI](https://virtual.eaaci.org/media/9662)). I saw that poster only through search summaries.
- **Hypersplenism**, HP:0001971 (Hypersplenism). A 4-year-old presented with "transfusion-refractory hypersplenism and horizontal nystagmus" ([Mohamad 2026, PMID 42862072](https://pubmed.ncbi.nlm.nih.gov/42862072/)).

**Nephromegaly is not universal.** It was present in all seven NEJM patients but "was absent in our patients" in the four-patient Turkish series (Kostel Bal 2024). Pooling only these two series gives 7/11 (my calculation). Its absence should not exclude the diagnosis.

### 3.3 Genotype and phenotype

| Feature | p.Thr224Asn (n=13) | p.Glu238Lys (n=8) |
|---|---|---|
| CNS involvement | − | ++ |
| Lymphopenia | − | ++ |
| CD8 cells | Normal | Low |
| Immunoglobulins | Normal/high | Normal/low |
| Dysmorphism | − | ++ |

Source: Kostel Bal 2024, Table II [human]. Meerschaut and colleagues first proposed "a possible genotype-phenotype correlation for neurological involvement" ([PMID 26358756](https://pubmed.ncbi.nlm.nih.gov/26358756/)). There is an exception: one child with the common Palestinian variant developed a pervasive developmental disorder four months after transplant, cause unknown (Shadur 2019).

### 3.4 Severity, course and quality of life

The disease is severe and progressive. I found no study using a formal quality-of-life instrument. Published sources describe the burden as repeated hospitalization, transfusion dependence, failure to thrive, dental loss and, in some genotypes, visual and motor disability. One incompletely engrafted survivor had a Karnofsky score of 90 five years after transplant (Shadur 2019).

---

## 4. Genetic and molecular information

**Gene.** VPS45, HGNC:14579 (VPS45), NCBI Gene 11311, UniProt Q9NRW7 (570 amino acids), MANE transcript NM_007259.5 ([HGNC](https://rest.genenames.org/fetch/symbol/VPS45); UniProt).

### Reported disease variants

All are germline. Every variant below is missense.

| Variant (NM_007259.5 unless noted) | Reported in | Classification / frequency |
|---|---|---|
| c.671C>A, p.Thr224Asn | Palestinian families; the most common variant | ClinVar 55906: pathogenic, multiple submitters. One gnomAD exome allele, about 6.8 × 10⁻⁷ ([Ensembl](https://rest.ensembl.org/variation/human/rs879255237?content-type=application/json;pops=1)) |
| c.712G>A, p.Glu238Lys | Moroccan and Turkish families | ClinVar 55907: likely pathogenic. Three gnomAD exome alleles, about 2.1 × 10⁻⁶ ([Ensembl](https://rest.ensembl.org/variation/human/rs782269909?content-type=application/json;pops=1)) |
| c.1403C>T, p.Pro468Leu | One Mexican patient | ClinVar 430321: likely pathogenic; [PMID 28453180](https://pubmed.ncbi.nlm.nih.gov/28453180/) |
| c.1217T>C, p.Leu406Pro (ENST00000369130.3) | Two Turkish patients | Absent from gnomAD; CADD 26.2 (Kostel Bal 2024) |
| c.1229T>C, p.Leu410Pro | Two Saudi siblings | PMID 33623350 |
| c.991C>T, p.His331Tyr | One 4-year-old | PMID 42862072 |
| c.1157G>A, p.Arg386His | One Mexican-Irish patient (homozygous, personal communication) | Shadur 2019 |
| c.652C>T, p.Arg218Cys with p.Arg386His | One patient, compound heterozygous | Kilich 2025 |

**Curation cautions**
- Shadur 2019 writes the common variant as "p.T224A" beside c.671C>A. ClinVar, Ensembl and the original papers give **p.Thr224Asn**, so this looks like a typographical error.
- Kostel Bal 2024 uses both "L406P" and "P406L". The coding change c.1217T>C and the main text support **p.Leu406Pro**.
- The Table II genotype totals in Kostel Bal 2024 (n=24) do not include p.Leu410Pro, although the paper cites that report.

**Truncating variants.** ClinVar holds at least 13 single-submitter "likely pathogenic" nonsense or frameshift entries, such as p.Arg60Ter and p.Arg433Ter ([ClinVar query](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&retmax=100&term=VPS45[gene]+AND+(pathogenic[CLNSIG]+OR+likely_pathogenic[CLNSIG])+AND+single_gene[prop])). I found no published patient with two truncating alleles. Because knockout mice die as embryos, complete loss in humans may also be lethal, but this is an inference.

**Functional consequence.** Partial loss of function through protein destabilization:
- VPS45 mRNA was normal in the patient tested. Protein was about 20% of control in blood cells and about 50% in fibroblasts (Vilboux 2013) [in vitro].
- Of 17 prediction programs, 16 predicted destabilization or impaired function for both p.Thr224Asn and p.Glu238Lys (Vilboux 2013) [computational].
- Thr224, Glu238 and Pro468 "cluster in a VPS45 'hinge' region" (PMID 28453180) [computational].

**Modifier genes, epigenetics and chromosomal abnormalities.** No modifier or epigenetic data were found. Marrow in the NEJM series showed no chromosomal aberration or dysplasia (Vilboux 2013).

---

## 5. Environmental information

- **Environmental and lifestyle factors:** none are known to cause or modify the disease.
- **Infectious agents as complications:**
  - *S. aureus* and *Aspergillus* (Vilboux 2013)
  - *Candida* (buccal), suspected *Pneumocystis*, post-transplant *Klebsiella* and *Pseudomonas* skin infection, and local BCG infection (Shadur 2019)
  - CMV (Kostel Bal 2024)
  - Epstein-Barr virus reactivation (PMID 42862072)

---

## 6. Mechanism and pathophysiology

### 6.1 Ordered causal chain

1. **Biallelic missense VPS45 variants** *lead to* destabilized VPS45 protein. [Demonstrated in patient cells and yeast: PMID 23738510, 23599270]
2. **Reduced VPS45** *results in* loss of its partners rabenosyn-5 and syntaxin-16. [Demonstrated in patient cells: PMID 23738510. Also shown by depletion in cell lines: [PMID 19931244](https://pubmed.ncbi.nlm.nih.gov/19931244/)]
3. **Loss of this fusion machinery** *causes* defective Rab5-to-Rab7 conversion, which traps cargo in early endosomes and impairs delivery to lysosomes. [Demonstrated in VPS45-deficient mammalian cells: [PMID 33512427](https://pubmed.ncbi.nlm.nih.gov/33512427/)]
4. **Endosomal failure then branches:**
   - **4a. Receptor recycling.** It *reduces* surface β1 integrin, which is associated with impaired migration. [Demonstrated; restoring VPS45 corrected the migration defect]
   - **4b. G-CSF receptor.** It *causes* aberrant receptor trafficking. [Demonstrated.] This *probably leads to* the poor G-CSF response. [Inferred]
   - **4c. Survival.** It *leads to* increased apoptosis of neutrophils, marrow cells and fibroblasts. [Demonstrated; re-expression reduced fibroblast apoptosis. The molecular trigger is unknown]
   - **4d. Granules and lysosomes.** It *results in* fewer azurophil granules, depleted platelet α-granules and absent fibroblast lysosomes. [Observed; the direct link to trafficking is inferred]
   - **4e. Stroma.** It *leads to* expansion of αSMA-positive myofibroblast-like cells and reticulin deposition. [Demonstrated in p.Thr224Asn organoids; the signal is unknown]
   - **4f. Nervous system and T cells.** It *may cause* neurological disease and CD8 lymphopenia. [Inferred; mechanism unstudied]
5. **4b and 4c** *result in* severe G-CSF-refractory neutropenia despite a hypercellular marrow.
6. **4a and 4d** *result in* defective chemotaxis, degranulation and oxidative burst, and in platelet dysfunction.
7. **4e** *leads to* marrow failure (anemia and thrombocytopenia) and *drives* extramedullary hematopoiesis in liver, spleen and kidney, causing organ enlargement. [Extramedullary hematopoiesis proven on kidney biopsy; the causal order is inferred]
8. **5, 6 and 7 together** *lead to* sepsis, deep abscesses, transfusion dependence and early death.

### 6.2 Supporting detail

**Normal function**
- VPS45 is a Sec1/Munc18 protein. It binds rabenosyn-5, which links it to Rab5 on early endosomes ([PMID 11062261](https://pubmed.ncbi.nlm.nih.gov/11062261/)) [in vitro].
- Structural work shows that Vps45 holds its SNARE partner Tlg2 in an open conformation ([PMID 32804076](https://pubmed.ncbi.nlm.nih.gov/32804076/)) [in vitro].

**Key quotes**
- "Loss of VPS45 causes defective Rab5-to-Rab7 conversion resulting in trapping of cargos in early endosomes" (PMID 33512427)
- "aberrant trafficking of the granulocyte colony-stimulating factor receptor in the absence of VPS45" (PMID 33512427)
- "The level of β1 integrin was reduced on the surface of VPS45-deficient neutrophils and fibroblasts." (PMID 23738510)
- "Transfection of patient cells with nonmutated VPS45 corrected the migration defect and decreased apoptosis." (PMID 23738510)
- "accelerated apoptosis was observed in the patients' neutrophils and bone marrow" (PMID 23599270)

**Quantitative findings from patient cells (Vilboux 2013)** [in vitro]
- Chemotaxis to fMLP was 0–4 cells per field, against 42–57 in controls.
- Apoptotic fibroblasts were 6.6 ± 2%, against 0.5 ± 0.1% in controls.
- Superoxide production was absent in three patients although NADPH-oxidase subunit levels were normal.
- The ER-stress marker BiP did not differ from controls.

**Organoid findings** ([Frenz-Wiessner 2024, PMID 38374263](https://pubmed.ncbi.nlm.nih.gov/38374263/)) [in vitro]
- "VPS45-mutant BMOs showed increased deposition of reticulin fibers"
- αSMA was increased (P < 0.0001), as was annexin V on mature neutrophils (P = 0.0155).
- Mature neutrophil numbers were *higher*, not lower, than in controls. This fits a hypercellular marrow with excess cell death better than a maturation block.

**Conflicting evidence.** Human VPS45 carrying three pathogenic variants "functioned almost normally with respect to larval development and endocytosis" in *C. elegans* ([PMID 38089934](https://pubmed.ncbi.nlm.nih.gov/38089934/)) [model]. One reading is that reduced protein quantity, rather than lost core function, drives the human disease. That is my interpretation.

**Omics and other gaps**
- The organoid study used single-cell RNA sequencing to characterize the organoid system.
- I found no patient transcriptomic, proteomic, metabolomic, lipidomic, spatial or epigenetic datasets, and no VPS45-specific CRISPR screen for this disease.
- No primary metabolic defect has been described. Metabolic screening was normal in two patients (Kostel Bal 2024).

### 6.3 Ontology suggestions

- **Processes:** GO:0045022 (early endosome to late endosome transport); GO:0008333 (endosome to lysosome transport); GO:0032456 (endocytic recycling); GO:0001881 (receptor recycling); GO:0035493 (SNARE complex assembly); GO:0001781 (neutrophil apoptotic process); GO:1990266 (neutrophil migration); GO:0042554 (superoxide anion generation); GO:0016192 (vesicle-mediated transport)
- **Molecular function:** GO:0019905 (syntaxin binding)
- **Cells:** CL:0000775 (neutrophil); CL:0000233 (platelet); CL:0000556 (megakaryocyte); CL:0000057 (fibroblast); CL:0000037 (hematopoietic stem cell)
- **Chemical entity:** CHEBI:18421 (superoxide)

---

## 7. Anatomical structures affected

| Level | Structures |
|---|---|
| Primary organ | UBERON:0002371 (bone marrow) |
| Secondary organs | UBERON:0002106 (spleen); UBERON:0002107 (liver); UBERON:0002113 (kidney), through extramedullary hematopoiesis |
| Other sites | Brain (cortical visual impairment, thin corpus callosum), inner ear, periodontium, bone |
| Body systems | Hematopoietic and immune; also nervous, renal, skeletal and oral |
| Cells | Neutrophils, platelets, marrow stroma, fibroblasts, CD8 T cells |
| Subcellular | GO:0005769 (early endosome); GO:0010008 (endosome membrane); GO:0005764 (lysosome); GO:0000139 (Golgi membrane); GO:0005802 (trans-Golgi network); GO:0042582 (azurophil granule); GO:0031091 (platelet alpha granule) |

**Localization.** Mutant VPS45 was diffusely cytoplasmic, whereas control protein was strongly perinuclear (Vilboux 2013). Lateralization has not been systematically reported.

---

## 8. Temporal development

- **Onset:** neonatal or infantile ([Orphadata](https://api.orphadata.com/rd-natural_history/orphacodes/369852)). All reviewed genotypes presented between birth and about 3 months (Kostel Bal 2024, Table II).
- **Early stage:** neutropenia and infection. Platelets may be normal or high at first. Two Turkish infants fell from 432,000 to 49,000/mm³ (2 to 6 months) and from 480,000 to 81,000/mm³ (3 to 7 months) (Kostel Bal 2024).
- **Progression:** worsening anemia, thrombocytopenia, fibrosis and organ enlargement over months. The Blood paper describes "progressive bone marrow failure" (PMID 23599270).
- **Course:** progressive and lifelong without transplant. I found no reports of spontaneous remission.
- **Critical window:** early infancy, before severe infection or advanced fibrosis. Transplant is advised as early as possible (Shadur 2019).
- **Late course:** neurological disease can continue to progress after transplant. One patient had ataxia, choreiform movements and brain calcifications later in childhood (Kilich 2025).

---

## 9. Inheritance and population

- **Prevalence:** below 1 per 1,000,000 ([Orphadata](https://api.orphadata.com/rd-epidemiology/orphacodes/369852)). GARD's estimate of up to 8,000 people worldwide is far higher than the published case count and should not be read as observed cases.
- **Incidence and carrier frequency:** no estimates were found. The two recurrent alleles are extremely rare in gnomAD.
- **Reported cases over time:** 16 before the 2019 review, 24 in the 2024 review, and "fewer than 40" in 2025.
- **Inheritance:** autosomal recessive.
- **Penetrance:** appears complete, since I found no unaffected people with biallelic pathogenic variants. The numbers are small and ascertainment is biased.
- **Carriers:** healthy. Parental and sibling neutrophil counts and killing function were normal in the families tested (Vilboux 2013).
- **Expressivity:** variable, partly by genotype.
- **Anticipation and germline mosaicism:** anticipation is not expected and mosaicism has not been reported.
- **Founder effect:** likely for p.Thr224Asn in Palestinian families. Three apparently separate NEJM families shared one homozygous region on chromosome 1 (149.3–154.3 Mb), and two of them were distantly related (Vilboux 2013). I found no formal dating of the founder haplotype.
- **Geography:** Palestinian, Moroccan, Turkish, Saudi and Mexican families, plus one Mexican-Irish patient.
- **Sex ratio:** no sex bias is established. The published numbers are too small to judge.

---

## 10. Diagnostics

**Laboratory findings**
- Neutrophils were 100–520/mm³ in the NEJM series, despite G-CSF at 20 µg/kg (Vilboux 2013).
- Supporting findings are anemia, falling platelets, nucleated red cells and, in many patients, hypergammaglobulinemia.
- Lymphocyte subsets and mitogen responses should be checked because some patients present with a SCID-like picture (Kostel Bal 2024).
- DHR or NBT testing can be abnormal and may mislead toward chronic granulomatous disease. One patient was negative on both (Kostel Bal 2024).

**Marrow**
- Aspiration often gives a dry tap. Biopsy shows increased reticulin (Shadur 2019).
- Typical histology is hypercellular and granulocyte-rich without maturation arrest, with many apoptotic nuclei (Vilboux 2013; Kostel Bal 2024).
- Early marrow can look normal. Two Turkish patients had normal trilineage maturation on aspirate.

**Imaging and other tests.** Abdominal ultrasound can show hepatosplenomegaly and nephromegaly. Brain MRI, EEG, hearing and vision testing suit patients with neurological signs. Shadur 2019 does not image the brain routinely without a clinical reason. There is no validated circulating biomarker.

**Genetic testing**
- European guidelines call a targeted panel of all known congenital neutropenia genes (more than 30) "a reasonable first step". Exome sequencing follows if the panel is negative, ideally with parental DNA ([Fioredda 2023, PMID 37008163](https://pubmed.ncbi.nlm.nih.gov/37008163/)). The guideline's gene table includes VPS45.
- For a consanguineous child with G-CSF-unresponsive neutropenia and any wider marrow failure, Shadur 2019 advises immediate sequencing, HLA typing and a donor search.
- Reanalysis has value. One case was solved only when earlier negative genome data were re-examined (Kilich 2025).
- Karyotype, FISH, microarray, mitochondrial and repeat-expansion testing have no specific role in confirming VPS45 deficiency. Marrow cytogenetics is recommended yearly for congenital neutropenia generally (Fioredda 2023).

**Differential diagnosis**

| Condition | Distinguishing point |
|---|---|
| Other SCN syndromes: Cohen (VPS13B), Kostmann (HAX1), reticular dysgenesis (AK2) | May share neurodevelopmental deficits. "early-onset myelofibrosis is a unique characteristic of VPS45 deficiency" (Kostel Bal 2024) |
| MONDO:1060165 (ELANE-related neutropenia) | Tested first in typical SCN (Fioredda 2023) |
| MONDO:0009692 (primary myelofibrosis), adult type | VPS45 disease starts in infancy and has not been linked to malignant transformation (Shadur 2019) |
| MONDO:0007686 (gray platelet syndrome) | Shares α-granule loss (Shadur 2019) |
| Hemophagocytic lymphohistiocytosis | Presentation can overlap (Kilich 2025) |
| Severe combined immunodeficiency | A T−B+NK+ picture led to an unconditioned first transplant in one patient (Kostel Bal 2024) |

**Screening.** I found no newborn screening program for this disease. Cascade testing of siblings and potential related donors is appropriate.

---

## 11. Outcome and prognosis

- **Without transplant:** very poor. Three of four Turkish patients died before transplant, "typically between three months and one year of age" (Kostel Bal 2024).
- **Overall mortality:** eight of the first 16 reported patients died, at ages from 3 months to 3 years (Shadur 2019).
- **Cause of death:** mainly infection. The NEJM series attributes all of its reported deaths to infection (Vilboux 2013).
- **Survival rates:** no 5- or 10-year estimates exist.

**Transplant outcomes.** These tallies overlap and must not be added together.

| Source | Transplanted | Survived | Died |
|---|---|---|---|
| [EBMT review 2019](https://www.frontiersin.org/articles/10.3389/fped.2019.00436/full) | 9 | 6 | 3 |
| Kostel Bal 2024 | 11 of 24 reported patients | 8 | 3 |

A further transplant death appears in a 2026 report: an older sibling "had died after failed hematopoietic stem cell transplantation" (PMID 42862072). Publication bias probably favors successful transplants.

**Prognostic factors**
- *Unfavorable:* graft failure (all non-survivors in the 2019 and 2024 reviews) and low donor chimerism.
- *Favorable:* early transplant and full donor chimerism.
- *Genotype:* p.Glu238Lys predicts neurological involvement.
- No molecular prognostic biomarker is validated.

**Complications:** sepsis, deep abscesses, bleeding, transfusion dependence, periodontal bone loss, hypersplenism and neurological disability.

**Malignancy risk:** the EBMT review lists MDS/AML risk as "Unknown". Shadur 2019 states the disease "is not associated with malignant transformation". Follow-up is too limited to treat the risk as zero.

---

## 12. Treatment

### 12.1 Hematopoietic cell transplantation

NCIT:C15431 (Hematopoietic Cell Transplantation) is the only established curative treatment. The first report of successful transplantation described three transplants, two successful, and concluded that the disease "can be successfully corrected by HSCT" if done early with appropriate conditioning ([PMID 24164830](https://pubmed.ncbi.nlm.nih.gov/24164830/)).

Expert recommendations from Shadur 2019 [human, low certainty]:
- **Timing:** as early as possible.
- **Donor:** the closest-matched available. Two patients who received grafts from heterozygous sibling carriers did well.
- **Conditioning:** myeloablative with busulfan, NCIT:C321 (Busulfan), CHEBI:28901 (busulfan). Center regimens combined this with NCIT:C1094 (Fludarabine), NCIT:C875 (Thiotepa) and antithymocyte globulin.
- **Cord blood:** "we do not recommend cord blood HSCT for VPS45." This rests on one failed graft.
- **Splenectomy:** "we do not recommend pre-HSCT splenectomy or radiation."
- **Chimerism:** aim for full donor chimerism. Plan early for a stem cell boost or NCIT:C16145 (Donor Lymphocyte Infusion).

Illustrative outcomes:
- A patient given treosulfan-based conditioning, CHEBI:82557 (Treosulfan), later lost chimerism to 57%. Neutropenia and fibrosis returned (Shadur 2019).
- Another patient given fludarabine and treosulfan at a second transplant had full chimerism in the fourth year (Kostel Bal 2024). The evidence against treosulfan is therefore weak.
- Early graft failure was "rescued with stem cell boost" in the p.Pro468Leu patient (PMID 28453180).
- Refractory immune hemolytic anemia after transplant had a "fast and sustained response" to NCIT:C74007 (Daratumumab) ([PMID 31544339](https://pubmed.ncbi.nlm.nih.gov/31544339/)). This is a single case.

Transplant does not reliably correct established neurological disease.

### 12.2 G-CSF

NCIT:C1474 (Filgrastim) is generally ineffective: "This form of SCN does not respond to treatment with granulocyte-colony stimulating factor (G-CSF)" (Shadur 2019). There was no response at 20 µg/kg in the NEJM series. Failure should prompt sequencing and transplant planning rather than prolonged dose escalation.

### 12.3 Supportive care

- **Prophylaxis:** NCIT:C909 (Trimethoprim-Sulfamethoxazole) for *Pneumocystis* plus an antifungal such as NCIT:C1707 (Voriconazole), CHEBI:10023 (voriconazole) (Shadur 2019). This disease-specific advice differs from general guidance for chronic neutropenia (see section 13).
- **Infection:** aggressive treatment, with blood and tissue cultures and imaging to find deep foci (Shadur 2019).
- **Transfusion:** NCIT:C15409 (Packed Red Blood Cell Transfusion) and NCIT:C15366 (Platelet Transfusion).
- **Nutrition:** dietitian input for failure to thrive (Shadur 2019).
- **Dental care:** plaque control, fluoride and chlorhexidine 0.2%. The authors note that correcting the neutrophil count alone "is insufficient to maintain good oral health" (PMID 33623350).
- **Splenectomy:** NCIT:C15328 (Splenectomy) was under multidisciplinary evaluation before transplant in one child with refractory hypersplenism (PMID 42862072). It is not routine.
- **Rehabilitation:** developmental, visual and hearing support is reasonable for affected patients. No trials exist.

### 12.4 Experimental and advanced therapy

A ClinicalTrials.gov search for "VPS45" returned no studies ([query](https://clinicaltrials.gov/api/v2/studies?query.term=VPS45&pageSize=10)). I found no gene therapy, RNA therapy, targeted drug or pharmacogenomic guidance. Restoring VPS45 corrected patient fibroblast defects, which supports gene correction in principle only.

### 12.5 Suggested pathway

This is my synthesis of the sources above, not a published guideline:

1. Infant with severe neutropenia, poor G-CSF response, dry tap or fibrosis, or neurological signs.
2. Urgent panel or exome sequencing, with HLA typing in parallel.
3. Prophylaxis, transfusion and nutrition support.
4. Early myeloablative transplant from the best non-cord donor.
5. Close monitoring of chimerism, with early intervention if it falls, plus long-term neurological and dental follow-up.

---

## 13. Prevention

- **Primary prevention:** no environmental measure prevents the disease. Reproductive options depend on knowing the familial variants. NCIT:C15240 (Genetic Counseling) should cover the 25% recurrence risk for each pregnancy of carrier parents, which follows from recessive inheritance. Prenatal and preimplantation testing are technically possible once variants are known. I found no published VPS45-specific experience.
- **Secondary prevention:** test newborn siblings early and screen potential family donors. The European guideline recommends genetic testing of unaffected related donors before transplant (Fioredda 2023).
- **Tertiary prevention:** infection prophylaxis, dental surveillance and early transplant.
- **Antibiotic prophylaxis, conflicting guidance:** the 2025 European guideline appears to advise against routine antibiotic prophylaxis in chronic neutropenia ([PMID 40242664](https://pubmed.ncbi.nlm.nih.gov/40242664/)). I could not verify that passage directly. It does not appear to address VPS45, where the disease expert group recommends prophylaxis.
- **Immunization:**
  - No VPS45-specific schedule exists. The 2025 guideline reportedly advises influenza and COVID-19 vaccination in chronic neutropenia (same verification limit).
  - One patient developed local BCG infection after transplant and needed prolonged treatment (Shadur 2019). Given the reported T-cell defects, live vaccines warrant specialist review. That caution is my inference.
- **Public health and behavioral interventions:** not applicable beyond infection avoidance and oral hygiene.

---

## 14. Other species and natural disease

- **Natural disease:** I found no report of naturally occurring VPS45 deficiency in animals. I did not search OMIA directly, so this is not a confirmed absence.
- **Orthologs:** mouse *Vps45* (MGI:891965, NCBI Gene 22365) ([MGI](https://www.informatics.jax.org/marker/MGI:891965)); rat (RGD:621267) (HGNC). MGI also lists one zebrafish ortholog. Functional orthologs exist in yeast, *C. elegans* and *Drosophila*.
- **Conservation:** human VPS45 can replace the worm protein (PMID 38089934). The equivalent Thr224Asn change in yeast lowered both Vps45 and its SNARE partner Tlg2 (PMID 23599270).
- **Transmission:** not applicable. This is a non-infectious genetic disease.

---

## 15. Model organisms

| Model | Key findings | Fidelity and limits | Source |
|---|---|---|---|
| NCBITaxon:10090 (Mus musculus), knock-in p.Glu238Lys | Neutropenia, lymphopenia, low body weight, increased mortality; more neutrophil apoptosis, less peroxide, phagocytosis and migration | Best in vivo match. It "phenocopies, in part, human SCN5". Fewer homozygotes than expected. Preprint; abstract only read | [PMID 42367833](https://pubmed.ncbi.nlm.nih.gov/42367833/) |
| Mouse, knock-in p.Thr224Asn | "milder phenotype or no abnormalities" | Does not reproduce severe human p.Thr224Asn disease | PMID 42367833 |
| Mouse, knockout | "embryonic lethality around 7.5, with impaired germ layer formation" | Shows the gene is essential; not usable for postnatal disease | MGI; PMID 33512427 |
| NCBITaxon:7955 (Danio rerio), morpholino | "a marked paucity of myeloperoxidase-positive cells (i.e., neutrophils)" | Reproduces neutropenia. Transient knockdown | PMID 23738510 |
| Zebrafish, *vps45* mutant | Abnormal lens fiber differentiation through TGFβ and Wnt changes | Developmental role; no direct human match | [PMID 30322969](https://pubmed.ncbi.nlm.nih.gov/30322969/) |
| Human iPSC marrow organoids, p.Thr224Asn | Increased reticulin, αSMA-positive stroma and neutrophil apoptosis | Models fibrosis; no systemic infection or organ involvement | PMID 38374263 |
| Patient fibroblasts and blood cells | Partner-protein loss, migration defect, apoptosis; rescue by VPS45 | Direct human relevance; few donors | PMID 23738510 |
| NCBITaxon:6239 (Caenorhabditis elegans) | vps-45 is required for viability and endocytosis; human variants work almost normally | Good for core function; poor for disease-variant effects | [PMID 17235359](https://pubmed.ncbi.nlm.nih.gov/17235359/); PMID 38089934 |
| *C. elegans* suppressor screen | A VPS33A domain 3a mutation suppresses lethality from VPS-45 loss | Suggests a possible bypass route | [PMID 38585203](https://pubmed.ncbi.nlm.nih.gov/38585203/) |
| NCBITaxon:4932 (Saccharomyces cerevisiae) | The Thr224Asn equivalent reduces Vps45 and Tlg2 | Molecular mechanism only | PMID 23599270 |

---

## 16. Key uncertainties for curators

1. **Phenotype frequencies** rest on seven patients. Record nephromegaly as common but not obligate.
2. **The spectrum is widening** to include combined immunodeficiency, HLH-like onset and progressive neurological disease. Much of this evidence is recent and partly from meeting abstracts.
3. **How VPS45 loss causes fibrosis** is unknown. "The pathogenesis underlying this process still needs to be identified" (Kostel Bal 2024).
4. **G-CSF resistance** has a plausible explanation in receptor mistrafficking, but causation in patients is not proven.
5. **Transplant evidence** comes from about a dozen published cases. Conditioning and donor advice is expert opinion.
6. **Compound heterozygous cases** and variants such as p.Arg218Cys still need functional confirmation.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 27 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 13 |
| Quoted claims found in source | 12 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 26 |
| On topic | 13 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.21911/aai.2024.617` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:33623350` *(abstract only)*: "is insufficient to maintain good oral health"
  - closest text in source: "Patients suffering from this disorder having profound neutropenia in the first months of life, fever, pneumonitis, skin infections, oral ulcerations, and gingivitis"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:32804076` (3 mentions) - The Sec1/Munc18 protein Vps45 holds the Qa-SNARE Tlg2 in an open conformation.
  - shared terms: vps45

Weighed against this report's own most characteristic terms: `disease`, `vps45`, `patient`, `shadur`, `cell`, `transplant`, `found`, `bal`, `kostel`, `neutrophil`, `neutropenia`, `variant`, `infection`, `neurological`, `marrow`, `vilboux`, `loss`, `gene`, `failure`, `human`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 93 |
| Resolved | 88 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 76 |
| Terms named correctly | 76 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:369852` (1 mention), reported as "Orphanet"
- `OMIM:615285` (3 mentions)
- `MGI:891965` (3 mentions)
- `RGD:621267` (1 mention)

88 of 93 terms resolved to a current term; the rest could not be looked up either way.