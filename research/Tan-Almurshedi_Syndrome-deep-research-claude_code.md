---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T04:19:00.849412'
end_time: '2026-12-22T04:26:16.695781'
duration_seconds: 435.85
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Tan-Almurshedi Syndrome
  mondo_id: MONDO:0957990
  category: Mendelian
  causal_genes: DRG1
  omim_id: OMIM:620641
  synonyms: not recorded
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
  num_turns: 17
  total_cost_usd: 1.5543042749999998
  session_id: d1f1635a-e5e9-4e4f-aec3-3ec3debd904b
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 172
  retrieval_calls: 171
  assistant_text_blocks: 4
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderNotConfiguredError
  remedy: the provider is not configured
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 33
reference_validation:
  total_references: 43
  verified: 43
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 9
  relevance_assessed: 43
  on_topic: 20
  validator_version: 0.8.0
term_validation:
  total_terms: 90
  verified: 83
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 76
  labels_matching: 76
  not_configured: 3
  not_configured_terms:
  - OMIM:620641
  - MGI:1343297
  - RGD:1304993
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Tan-Almurshedi Syndrome
- **MONDO ID:** MONDO:0957990 (if available)
- **Causal gene(s):** DRG1
- **OMIM:** OMIM:620641
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Tan-Almurshedi Syndrome** covering all of the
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

Shell network access isn't approved here, so I'll use web search and the page-fetch tool instead.

Excellent; the preprint PDF was saved. Reading it directly, and fetching supporting papers.

## Summary

I read the four Europe PMC URLs. Two of the requested topics, Schellhaus 2017 and Lee 2019 (Xenopus), turned up only in the verbatim part of query (a). Ishikawa 2005 and Perez-Arellano 2013 were not retrieved verbatim. Several entries come only from a model-generated summary of the fetched JSON, and I have marked those. Query (a) has 52 hits and I did not read all of them.

Quotes are short fragments under 125 characters from the Europe PMC abstracts, and the rest is paraphrase.

## Topic findings

**DRG1 microtubule/spindle (Schellhaus 2017), verified**
- PMID 28855639. "Developmentally Regulated GTP binding protein 1 (DRG1) controls microtubule dynamics." First author Schellhaus AK. Sci Rep 2017;7:9996.
- Quotes: "promote their polymerization, drive microtubule formation into bundles, and stabilize microtubules"; "delayed progression from prophase to anaphase because spindle formation is slowed down".
- Source: query (a).

**DFRP1 stabilises DRG1 (Ishikawa 2005)**
- Not found in any result. The Ishikawa papers that did appear (PMIDs 28121980 and 34382105, 2017 and 2021) are about proteome stoichiometry and are not the 2005 paper.
- Related verified papers:
  - PMID 39276770. Westrip CAE, "Rewiring protein binding specificity in paralogous DRG/DFRP complexes." Structure 2024;32(11):2049-2062. Quote: "DFRP1 binding confers increased stability and GTPase activity to DRG1".
  - PMID 34664086. Westrip CAE, "Developmentally regulated GTPases: structure, function and roles in disease." Cell Mol Life Sci 2021;78(23):7219-7235 (review). Quote: "prevents them from being degraded".
  - bioRxiv preprint PPR670006 (2023), same Westrip group. Quote: "DFRP1 can stimulate the GTPase activity of DRG1, DFRP2 binding cannot".

**Potassium/GTPase (Perez-Arellano 2013), summary only**
- PMID 23711155. Perez-Arellano I, "Human Drg1 is a potassium-dependent GTPase enhanced by Lerepo4." FEBS J. The summary says "potassium strongly stimulates the GTPase activity". I did not see the verbatim abstract.

**JMJD7 lysyl hydroxylation, verified**
- PMID 29915238. Markolovic S, "The Jumonji-C oxygenase JMJD7 catalyzes (3S)-lysyl hydroxylation of TRAFAC GTPases." Nat Chem Biol 2018;14(7):688-695. Quote: "JMJD7 catalyzes (3S)-lysyl hydroxylation".
- PMID 39276004. Bilgin N, "Substrate selectivity and inhibition of the human lysyl hydroxylase JMJD7." Protein Sci 2024;33(10):e5162. DRG1 lysine variants with cysteine or selenocysteine "efficiently inhibit JMJD7 via cross-linking".
- PMID 35410347. Chowdhury R, "Conservation of the unusual dimeric JmjC fold of JMJD7 from Drosophila melanogaster to humans." Sci Rep 2022;12:6065. Quote: "is conserved in human JMJD7".
- PMID 31034925. Oh S, review of small JMJD proteins (2019). Tangential.

**Rbg1/Tma46 (Zeng 2021), verified**
- PMID 34706231. Zeng F, "Conserved heterodimeric GTPase Rbg1/Tma46 promotes efficient translation in eukaryotic cells." Cell Rep 2021;37(4):109877. Yeast. Quote: "facilitates translational initiation, elongation, and termination by suppressing prolonged ribosome pausing".
- Preprint PPR184413 (2020), same authors.
- PMID 23002146. Francis SM, "Rbg1-Tma46 dimer structure reveals new functional domains and their role in polysome recruitment." NAR 2012;40(21):11100-11114. Quote: "the Rbg1 TGS domain is essential for the recruitment of this factor in polysomes".

**DFRP1/2 ribo-seq, verified but yeast only**
- PMID 34900236. Egorov AA, "Ribo-Seq and RNA-Seq of TMA46 (DFRP1) and GIR2 (DFRP2) knockout yeast strains." F1000Research 2021;10:1162. Quote: "individual deletions of the TMA46 and GIR2 genes". No human DFRP1/2 ribo-seq was found.

**Developmental expression**
- Xenopus, verified. PMID 31270137. Lee M, "Developmentally regulated GTP-binding protein 1 modulates ciliogenesis via an interaction with Dishevelled." J Cell Biol 2019;218(8):2659-2676. Quote: "Drg1 is a newly identified partner of Dvl in regulating ciliogenesis".
- Mouse. The only mention is in the summary of 37179472: "targeted inactivation of mouse Drg1 resulted in preweaning lethality". Unverified.
- Drosophila and zebrafish: nothing found.

**Patient reports**
- PMID 37179472. Westrip CAE, "Inactivation of DRG1, encoding a translation factor GTPase, causes a recessive neurodevelopmental disorder." Genetics in Medicine, 2023. Known only from the first summary, which was internally inconsistent about this record. Its title and year need checking against the record.
- medRxiv preprint PPR549598 (2022), same title. Summary only.
- No verbatim patient case report was read.

## DRG1 and disease, flagged after 2023

- **PMID 42498092** (2026). Wang P, "Integrative multi-omics profiling reveals DRG1 promotes hepatocellular carcinoma via c-Myc phosphorylation and facilitates lenvatinib resistance." Cell Signal, vol 147. Verbatim quotes: "DRG1 was significantly upregulated in HCC tissues"; "DRG1 depletion enhanced sensitivity to lenvatinib treatment in HCC models". An erratum is listed (PMID 42642314).
- **PMID 42070819** (2026). Ye S, "Ambient NO2 induces premature pulmonary senescence in rats: The role of the ROS-DRG1/CDK5 axis." J Environ Sci (China), vol 164. Verbatim quote: "The study demonstrated that NO2/NaNO3 induces bronchial epithelial cellular senescence".
- **PMID 41786215** (2026, borderline). Kim JH, "Molecular role of developmentally regulated GTP-binding protein 1 in coordinating osteoclast and osteoblast differentiation during bone remodeling." Mol Cells, vol 49. Verbatim quote: "DRG1 deficiency in vivo does not disrupt bone mass under physiological or pathological conditions". This is a skeletal study, not a disease study.
- **PMID 39475132** (2024, summary only). Dai X, "Identification of fibrosis-associated lncRNAs in diabetic cardiomyopathy patients." Endokrynologia Polska. DRG1 is named as one of eight core genes. Needs checking.
- **PMID 38743498** (2024, summary only). He X, CARDINAL lncRNA in cardiac hypertrophy (JCI). Unclear whether DRG1 is discussed.

Pre-2024 disease papers, for reference: PMID 32266933 (Ling Z 2020, osteosarcoma, verbatim quote "Silencing of Drg1 resulted in decreased viability"); PMID 37270558 (Haldrup J 2023, prostate cancer CRISPR screen, verbatim: DRG1 among five validated hits); PMID 33471252 (Lu L 2021, necrotizing enterocolitis, summary only); PMID 27626498 (Lu L 2016, lung adenocarcinoma, summary only).

## Excluded

- Yeast Drg1 AAA-ATPase (Drg1 as ribosome-maturation factor): PMID 36097293 (Prattes 2022), PMID 31909713 (Klingauf-Nerurkar 2020), PMID 31703473 (Prattes 2019 review), and preprint PPR61185.
- ZC3H15 (DFRP1 under another name): PMID 34988227.
- Arabidopsis "DRG1-3" gene label: preprint PPR1065342.

## Citing papers (query d)

Query (d) returned 3 hits for CITES:37179472_MED:
- PMID 41786215 (Kim JH, 2026). Bone remodelling. See above.
- PMID 39276770 (Westrip CAE, 2024). Structure paper, quoted above.
- Preprint PPR670006 (Westrip CAE, 2023).

## Other new DRG1 papers, not on the requested topics

- PMID 42709785 (Wohlenberg CM 2026, eIF5A), PMID 43099148 (Walter J 2026, SPATA5), PMID 35790840 (Beljan S 2022, sponge DRG1), PMID 21076151 (Daugeron MC 2011, DRG and Slh1), PMID 19448108 (Wout PK 2009, Rbg1/Gcn1). Summary only, unverified.
- PPR1210938 (Saha S 2026 bioRxiv, "Ribosome-Associated GTPase Drg1 Links Cytosolic Translation to Mitochondrial Homeostasis"). Verbatim quote: "as a translation factor required for mitochondrial homeostasis and cellular fitness". Human DRG1 in HEK293T, not disease.

## Coverage gaps

- Query (a): hitCount is 52, pageSize 50. I read verbatim the first five hits and the Schellhaus, Lee, Haldrup, Ling, and Chowdhury records from a second chunk. Summaries cover parts of the middle. Hits after about character 279,664 (roughly the last third of the JSON) were not read.
- Query (c) hitCount is 23. Only the first five hits were read verbatim.
- Not searched: NEDD3 as a synonym, and DRG1 with "spindle", "Drosophila", "zebrafish" or "Xenopus" as separate queries. Those would need new searches, which I did not run.

## Final URLs read

- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:DRG1%20AND%20(GTPase%20OR%20GTP-binding)&format=json&resultType=core&pageSize=50 (offsets 0 and 139832)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:JMJD7%20AND%20DRG1&format=json&resultType=core
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=Rbg1%20AND%20Tma46&format=json&resultType=core&pageSize=15
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=CITES:37179472_MED&format=json&resultType=core

# Tan-Almurshedi Syndrome (MONDO:0957990; OMIM:620641; causal gene *DRG1*)

**Summary.** Tan-Almurshedi syndrome (TANALS) is an ultra-rare autosomal recessive neurodevelopmental disorder caused by biallelic loss-of-function variants in ***DRG1*** (HGNC:3029, 22q12.2), which encodes a GTPase that works with ribosomes during translation. The clinical evidence I found comes from one study: 4 individuals from 3 families ([PMID:37179472](https://pubmed.ncbi.nlm.nih.gov/37179472/), Genet Med, Sept 2023).

**Scope and evidence limits**
- **Main clinical source:** The final Genetics in Medicine article was paywalled. I read its abstract and the full 2022 medRxiv preprint ([10.1101/2022.09.20.22279914](https://doi.org/10.1101/2022.09.20.22279914), cited below as "preprint"). Table 1 details come from the preprint and could differ from the published version.
- **Not accessible:** OMIM entry text, the gnomAD browser and the NCBI Genetic Testing Registry. I did not search Orphanet.
- **Small numbers:** All frequencies have a denominator of 4 or fewer and should not be read as population estimates.
- **Later cases:** My searches found no further patient reports. Europe PMC listed three citing works, none of them a patient report.
- **Name confusion:** Yeast "Drg1" (an AAA-ATPase in ribosome maturation) and human *NDRG1* are different genes and are excluded.

---

## 1. Disease Information

**Overview.** The published abstract describes "global developmental delay, primary microcephaly, short stature, and craniofacial anomalies" (PMID:37179472). UniProt adds intellectual deficit, poor or absent speech and failure to thrive ([UniProt Q9Y295](https://rest.uniprot.org/uniprotkb/Q9Y295.txt)).

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0957990 (Tan-Almurshedi syndrome) |
| OMIM phenotype / gene | 620641 / 603952 |
| MedGen / UMLS | 1848300 / C5882727 |
| Orphanet, ICD-10, ICD-11, MeSH | None listed among the MONDO cross-references |

Source: [OLS4 MONDO record](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0957990).

- **Synonyms:** MONDO lists none. UniProt uses the abbreviation TANALS. "DRG1 deficiency" is descriptive wording from the abstract: "Our work defines a new Mendelian disorder of DRG1 deficiency" (PMID:37179472).
- **Broader class:** MONDO:0700092 (neurodevelopmental disorder) is a reasonable parent. This is my suggestion, not a retrieved MONDO relationship.
- **Source of information:** Individual patient data from one case series, redistributed by disease-level resources (HPO, UniProt, ClinVar, MONDO).

## 2. Etiology

**Causal factor.** Germline biallelic loss of function of *DRG1*. The abstract states: "These alleles are recessively inherited in 4 affected individuals from 3 distinct families" (PMID:37179472).

**Genetic risk factors**
- Having two heterozygous carrier parents.
- Parental consanguinity, present in families 1 and 3 (preprint).
- No susceptibility loci or modifier genes have been reported.

**Environmental risk factors, protective factors and gene-environment interactions.** I found no data on any of these.

## 3. Phenotypes

Frequencies come from [HPO annotations for OMIM:620641](https://ontology.jax.org/api/network/annotation/OMIM:620641), all citing PMID:37179472. I checked them against preprint Table 1.

| Phenotype | HPO term | Frequency | Notes |
|---|---|---|---|
| **Growth** | | | |
| Fetal growth restriction | HP:0001511 (Fetal growth restriction) | 4/4 | Birth weights 2.3, 2.12 and 1.67 kg; one not recorded |
| Failure to thrive | HP:0001508 (Failure to thrive) | 4/4 | Growth delay continued after birth |
| Short stature | HP:0003508 (Proportionate short stature) | 4/4 | |
| **Neurological** | | | |
| Neurodevelopmental delay | HP:0012758 (Neurodevelopmental delay) | 4/4 | |
| Spasticity | HP:0001257 (Spasticity) | 2/4 | Both siblings in family 1 |
| Seizure | HP:0001250 (Seizure) | 1/4 | See discrepancy note |
| Myelomeningocele | HP:0002475 (Myelomeningocele) | 1/4 | Family 3 |
| **Craniofacial** | | | |
| Microcephaly | HP:0000252 (Microcephaly) | 4/4 | −2.4, −6.7 and −3.1 SD where recorded |
| Short palpebral fissures | HP:0012745 (Short palpebral fissure) | 4/4 | |
| Brachycephaly | HP:0000248 (Brachycephaly) | 4/4 | |
| Prominent forehead | HP:0011220 (Prominent forehead) | 4/4 | |
| Hypoplastic supraorbital ridges | HP:0009891 (Underdeveloped supraorbital ridges) | 4/4 | |
| Broad nasal bridge | HP:0000431 (Wide nasal bridge) | 4/4 | |
| Low-set ears | HP:0000369 (Low-set ears) | 4/4 | |
| Widely spaced teeth | HP:0000687 (Widely spaced teeth) | 4/4 | |
| Posteriorly rotated ears | HP:0000358 (Posteriorly rotated ears) | 3/4 | |
| Everted lower lip | HP:0000232 (Everted lower lip vermilion) | 3/4 | |
| Short eyelashes | HP:0010764 (Short eyelashes) | 3/4 | |
| **Limb** | | | |
| Camptodactyly | HP:0012385 (Camptodactyly) | 4/4 | |
| Clubfoot | HP:0001762 (Talipes equinovarus) | 3/4 | |
| **Skin** | | | |
| Infantile eczema | HP:0000964 (Eczematoid dermatitis) | 4/4 | |
| Dry skin | HP:0000958 (Dry skin) | 3/4 | |
| **Immune and laboratory** | | | |
| Recurrent infections | HP:0002719 (Recurrent infections) | 1/2 | Not determined in family 1 |
| Raised immunoglobulins | HP:0010702 (Increased circulating immunoglobulin concentration) | 1/2 | Not determined in family 1 |
| Autoimmune hemolytic anemia | HP:0001890 (Autoimmune hemolytic anemia) | 1/2 | Not determined in family 1 |

**Supported in text, without a formal HPO annotation**
- HP:0000750 (Delayed speech and language development), 4/4: "They all had a variable speech delay" (preprint).
- HP:0001344 (Absent speech): reported, frequency not given (UniProt).
- HP:0001249 (Intellectual disability): listed in the shared phenotype as "intellectual deficit" (preprint).
- HP:0001263 (Global developmental delay) and HP:0011451 (Primary microcephaly): both named in the published abstract.

**Data discrepancy.** The preprint's seizure row totals "2/4", but only one individual (family 1, II:1) is marked positive. HPO records 1/4, which matches the individual entries. I recommend 1/4.

**Clustering of immune findings.** All three immune or hematologic abnormalities occurred in the same person (family 2). A link to *DRG1* is therefore unproven.

**Characteristics**
- **Onset:** Congenital in 4/4, HP:0003577 (Congenital onset).
- **Severity:** Microcephaly ranged widely, from −2.4 to −6.7 SD.
- **Progression:** No longitudinal data were available.
- **Quality of life:** No formal measures were found. The preprint says that "in general, they were able to walk and interact with their surroundings."

## 4. Genetic/Molecular Information

**Causal gene.** *DRG1* (HGNC:3029), developmentally regulated GTP binding protein 1. Previous symbol NEDD3; NCBI Gene 4733; Ensembl ENSG00000185721; UniProt Q9Y295 (367 amino acids); MANE Select NM_004147.4 ([HGNC](https://rest.genenames.org/fetch/symbol/DRG1)).

**Pathogenic variants**

| cDNA (NM_004147) | Protein | Type | Genotype | ClinVar |
|---|---|---|---|---|
| c.160G>T | p.Gly54* | Nonsense | Homozygous, 2 siblings, family 1 | Likely pathogenic, VCV002664492 |
| c.787A>T | p.Lys263* | Nonsense | Compound heterozygous, maternal, family 2 | Likely pathogenic, VCV002664494 |
| c.742_743delinsTT (ClinVar: c.742_743inv) | p.Asn248Phe | Missense | Compound heterozygous, paternal, family 2 | Likely pathogenic, VCV002664493 |
| c.418C>T | p.Arg140* | Nonsense | Homozygous, family 3 | Likely pathogenic, VCV002664495 |

Genotypes are from the preprint. Classifications are from [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/?term=DRG1%5Bgene%5D) (last evaluated 3 March 2024).

**Other ClinVar records of interest**
- **c.118C>T (p.Arg40Ter), VCV000816815.** Likely pathogenic for "Flexion contracture", with "no assertion criteria provided". This may be relevant given camptodactyly in 4/4 patients, but the record is not assigned to Tan-Almurshedi syndrome and I found no zygosity. It should not be counted as a case.
- **c.42+1G>A, VCV004457668.** A splice-donor variant with no classification.

**Population frequency and constraint (preprint)**
- None of the four variants appeared in gnomAD, BRAVO/TOPMed, ExAC or 1000 Genomes, nor in more than 50,000 in-house exomes/genomes.
- No homozygous damaging variants were reported in gnomAD v2.1.1 or v3.1.
- The predicted loss-of-function observed/expected ratio was 0.23, and RVIS was −0.19.
- CADD scores were above 30 for the truncating variants and 26.4 for p.Asn248Phe.

**Origin and consequence.** All variants are germline and act by loss of function.

**Modifier genes and epigenetic information.** None reported.

**Chromosomal abnormalities.** ClinVar holds multi-gene copy-number records that include *DRG1*. These are not evidence for this single-gene disorder.

## 5. Environmental Information

No environmental, lifestyle or infectious contributors were found. This is a Mendelian disorder. The recurrent infections in one patient are a possible manifestation, not a cause.

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Biallelic *DRG1* variants** lead to defective mRNA or protein. *(Demonstrated, human)*
2. The mechanism branches by variant type:
   - **2a. Nonsense alleles** result in low mRNA, consistent with nonsense-mediated decay. *(Supported for p.Lys263* in patient fibroblasts; predicted for p.Gly54* and p.Arg140*)*
   - **2b. p.Asn248Phe** leads to rapid protein turnover, loss of GTPase activity and loss of ZC3H15 binding. *(Demonstrated in vitro and in cells)*
3. Both branches cause **severe depletion of functional DRG1** and a modest fall in ZC3H15. *(Demonstrated in fibroblasts from one patient)*
4. DRG1 loss leads to **prolonged ribosome pausing and less efficient translation**. *(Inferred from yeast and cell lines; not measured in patient cells)*
5. Possible parallel branches:
   - **5a.** Slower mitotic spindle formation. *(HeLa knockdown; inferred for disease)*
   - **5b.** Impaired ciliogenesis. *(Xenopus; inferred for disease)*
   - **5c.** Mitochondrial dysfunction. *(HEK293T preprint; inferred for disease)*
6. These defects result in **reduced cell survival and growth**. *(A colony-formation deficit was shown in patient fibroblasts; which branch causes it is unknown)*
7. Reduced growth of neural progenitors and other embryonic cells leads to **microcephaly, developmental delay, growth restriction and craniofacial or limb anomalies**. *(Inferred; no patient neural tissue or neural model has been studied)*

Steps 1–3 are upstream and well supported. Steps 4–7 are downstream and largely inferred.

### Evidence by step

**mRNA and protein loss (human cells; preprint)**
- *DRG1* mRNA was significantly reduced in p.Lys263*/p.Asn248Phe fibroblasts, to roughly one-third of control by my reading of Figure 2C.
- cDNA sequencing detected only the p.Asn248Phe transcript.
- Full-length DRG1 protein was "dramatically reduced", to under about 10% of control by my reading of Figure 2E.
- The half-life of tagged protein fell "from ~5 hours in the wildtype to ~1 hour" for p.Asn248Phe.
- DRG2 and its partner RWDD1 were not reduced, so the effect was specific to the DRG1/ZC3H15 complex.

**Protein dysfunction**
- Asn248 lies in the G4 motif (NKID), which binds the guanine base of GTP. GTP hydrolysis by p.Asn248Phe "was undetectable" (preprint).
- Both p.Asn248Phe and p.Lys263* "were unable to bind ZC3H15" (preprint).
- This matters because "DFRPs provide stability to the target DRG proteins through physical association" ([PMID:15676025](https://pubmed.ncbi.nlm.nih.gov/15676025/)). DFRP1 is another name for ZC3H15.
- "Potassium strongly stimulates the GTPase activity" of human DRG1, and the ZC3H15 ortholog Lerepo4 raises catalysis about fourfold ([PMID:23711155](https://pubmed.ncbi.nlm.nih.gov/23711155/)).
- In 2024, AlphaFold-guided work showed that DFRP1 raises both the stability and activity of DRG1, whereas DFRP2 raises only stability ([PMID:39276770](https://pubmed.ncbi.nlm.nih.gov/39276770/)).

**Translation**
- In yeast, the orthologous Rbg1/Tma46 complex "facilitates translational initiation, elongation, and termination by suppressing prolonged ribosome pausing" ([PMID:34706231](https://pubmed.ncbi.nlm.nih.gov/34706231/)). Cryo-EM places Rbg1 at the GTPase association center and A-site tRNA.
- In mammalian cells, "the Drg1/Dfrp1 complex cosediments with polysome" ([PMID:19819225](https://pubmed.ncbi.nlm.nih.gov/19819225/)).
- Yeast DRGs are redundant with the helicase Slh1; only a triple mutant showed severe translation defects ([PMID:21076151](https://pubmed.ncbi.nlm.nih.gov/21076151/)). Similar redundancy in humans might explain survival without DRG1, but that is speculation.

**Post-translational regulation.** JMJD7 hydroxylates a conserved lysine in DRG1/2 ([PMID:29915238](https://pubmed.ncbi.nlm.nih.gov/29915238/)). Its relevance to this syndrome is untested.

**Microtubules and mitosis.** DRG1 binds, bundles and stabilizes microtubules. HeLa cells with reduced DRG1 showed "delayed progression from prophase to anaphase because spindle formation is slowed down" ([PMID:28855639](https://pubmed.ncbi.nlm.nih.gov/28855639/)). This role "does not require GTP hydrolysis", so protein depletion, not GTPase loss alone, would be the relevant defect.

**Ciliogenesis.** In *Xenopus* embryos, Drg1 loss reduced cilia length and number through the Dishevelled–Daam1–RhoA axis ([PMID:31270137](https://pubmed.ncbi.nlm.nih.gov/31270137/)). A connection to the single myelomeningocele case is my hypothesis only.

**Mitochondria and metabolism.** A 2026 preprint reports that *DRG1* deletion in HEK293T cells altered mitochondrial architecture and lowered membrane potential and ATP production. Wild-type DRG1 rescued these defects, but a GTPase-deficient mutant did not ([10.64898/2026.02.23.707305](https://doi.org/10.64898/2026.02.23.707305); not peer reviewed).

**Immune involvement.** No mechanism has been established.

**Molecular profiling.** I found no transcriptomic, proteomic, metabolomic, single-cell or spatial data from patients. Related datasets are yeast *TMA46*/*GIR2* knockout RNA-Seq and Ribo-Seq, GSE185458 and GSE185286 ([PMID:34900236](https://pubmed.ncbi.nlm.nih.gov/34900236/)).

### Suggested ontology terms

- **GO molecular function:** GO:0003924 (GTPase activity); GO:0005525 (GTP binding); GO:0008017 (microtubule binding); GO:0030955 (potassium ion binding)
- **GO biological process:**
  - Annotated to DRG1 in UniProt: GO:0002181 (cytoplasmic translation); GO:0031116 (positive regulation of microtubule polymerization); GO:1901673 (regulation of mitotic spindle assembly)
  - Suggested here: GO:0002182 (cytoplasmic translational elongation); GO:0072344 (rescue of stalled cytosolic ribosome); GO:0000184 (nuclear-transcribed mRNA catabolic process, nonsense-mediated decay); GO:0060271 (cilium assembly); GO:0008283 (cell population proliferation); GO:0007420 (brain development)
- **CL:** CL:0002620 (skin fibroblast), demonstrated; CL:0011020 (neural progenitor cell) and CL:0000540 (neuron), inferred
- **CHEBI:** CHEBI:15996 (GTP); CHEBI:17552 (GDP); CHEBI:29103 (potassium(1+))
- **HGNC (interactors):** HGNC:29528 (ZC3H15); HGNC:34397 (JMJD7); HGNC:11394 (STK16)

## 7. Anatomical Structures Affected

| Level | Structure | Basis |
|---|---|---|
| Organ, primary | UBERON:0000955 (brain); UBERON:0001017 (central nervous system) | Microcephaly, developmental delay, spasticity, seizure |
| Region | UBERON:0000033 (head); UBERON:0001456 (face) | Dysmorphism, 4/4 |
| Limb | UBERON:0002544 (digit); UBERON:0002387 (pes) | Camptodactyly 4/4; clubfoot 3/4 |
| Skin | UBERON:0002097 (skin of body) | Eczema 4/4; dry skin 3/4 |
| Spinal cord | UBERON:0002240 (spinal cord) | Myelomeningocele 1/4 |
| Immune system | UBERON:0002405 (immune system) | One patient only |

- **Subcellular (UniProt):** GO:0005829 (cytosol); GO:0005737 (cytoplasm); GO:0005634 (nucleus). Also relevant to function: GO:0022626 (cytosolic ribosome); GO:0072686 (mitotic spindle).
- **Normal expression:** UniProt reports high expression in skeletal muscle, heart and kidney. No primary disease of these organs was listed in Table 1.
- **Lateralization:** Not formally reported.
- **Brain imaging:** No MRI findings appear in the sources I could read.

## 8. Temporal Development

- **Onset:** Prenatal or congenital. All four had intrauterine growth restriction.
- **Course:** Growth delay persisted after birth and milestones were delayed. Whether the disorder is static or progressive is not established. A chronic lifelong course is expected from its genetic nature, but this is an inference.
- **Stages and remission:** None defined.
- **Critical period:** Not defined in humans. Mouse data support prenatal importance: "drg is expressed strongly in various embryonic tissues" and "The expression of drg mRNA is greatly reduced in newborn animals" ([PMID:1280421](https://pubmed.ncbi.nlm.nih.gov/1280421/)).

## 9. Inheritance and Population

- **Prevalence and incidence:** Unknown. Four individuals have been described in the literature I found.
- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Penetrance:** Apparently complete, on very limited data. All four people with two variants were affected. In family 1, three siblings with one or no variant were unaffected, as were the carrier parents (preprint pedigrees).
- **Expressivity:** Variable. The two family 1 siblings shared a genotype, but only one had a seizure.
- **Consanguinity:** Present in families 1 and 3. Family 2 was compound heterozygous.
- **Sex ratio:** 2 females to 2 males.
- **Geography:** Ancestry was redacted in the preprint. Ethics approvals came from Oman (family 1), Singapore (family 2) and Centogene, Germany (family 3). These indicate where approval was given, not ancestry.
- **Founder effects:** Not shown. Each family had different variants.
- **Carrier frequency, anticipation and germline mosaicism:** No data.

## 10. Diagnostics

**Clinical suspicion.** No formal diagnostic criteria exist. The most consistent pattern (4/4 each) was prenatal-onset growth restriction, microcephaly, developmental delay, short palpebral fissures, widely spaced teeth, camptodactyly and infantile eczema. Treating this combination as a diagnostic clue is my synthesis, not a validated rule.

**Genetic testing**
- **Exome sequencing, NCIT:C101295 (Whole Exome Sequencing),** identified all three families, with Sanger confirmation of segregation (preprint). It is the best-supported approach.
- **Genome sequencing** could plausibly find noncoding or structural variants. No reported case demonstrates this.
- **Gene panels:** A search summary lists *DRG1* as "green" with biallelic inheritance on the Genomics England [Fetal anomalies panel](https://panelapp.genomicsengland.co.uk/panels/478/gene/DRG1/). I could not open the page to confirm it.
- **Chromosomal microarray, karyotype, FISH, mitochondrial and repeat testing** have no specific role in detecting the reported variants, though they may help exclude other causes.

**Functional follow-up of uncertain variants.** The published study used fibroblast *DRG1* mRNA and protein levels, cycloheximide stability, GTPase assay and ZC3H15 co-immunoprecipitation. These are research tests.

**Laboratory tests and biomarkers.** There is no validated biomarker. Because of the family 2 findings, a blood count, hemolysis tests and immunoglobulin levels are reasonable to consider. No guideline addresses this.

**Imaging, EEG and biopsy.** No characteristic findings were available.

**Differential diagnosis**

| Condition | Gene | Overlap | Distinguishing point |
|---|---|---|---|
| MONDO:0859163 (Faundes-Banka syndrome) | *EIF5A* | Developmental delay, microcephaly, dysmorphism | De novo heterozygous variants; micrognathia ([PMID:33547280](https://pubmed.ncbi.nlm.nih.gov/33547280/)) |
| MONDO:0032775 (neurodevelopmental disorder with seizures and speech and walking impairment) | *DHPS* | Recessive neurodevelopmental disorder | Recurrent p.Asn173Ser with a second disruptive allele ([PMID:30661771](https://pubmed.ncbi.nlm.nih.gov/30661771/)) |
| eEF1-complex disorders | *EEF1A2*, *EEF1B2*, *EEF1D*, *VARS* | Developmental delay, intellectual disability | *EEF1A2* is linked to epilepsy and autism ([PMID:30370994](https://pubmed.ncbi.nlm.nih.gov/30370994/)) |
| MONDO:0019342 (Seckel syndrome) | Not researched here | Growth restriction with microcephaly | My suggestion, not from the DRG1 literature; separate by molecular testing |

The *DRG1* authors name the first three groups as clinically overlapping translation-elongation disorders (preprint).

**Screening.** I found no newborn or population screening for this disorder. Cascade testing is possible once family variants are known.

## 11. Outcome/Prognosis

- **Survival, life expectancy and mortality:** No data. I found no deaths reported in the four individuals, but follow-up duration was not available.
- **Function:** Developmental and speech impairment in all four. Walking was generally achieved (preprint).
- **Possible complications:** Seizures, spasticity, contracture-related problems, infections and autoimmune hemolytic anemia, each based on a very small number of cases.
- **Prognostic factors:** None validated. The most severe microcephaly (−6.7 SD) occurred in the patient carrying the missense allele, so there is no evidence that p.Asn248Phe is milder.
- **Quality of life:** No standardized measures were found.

## 12. Treatment

**There is no disease-specific or approved treatment, and I found no treatment outcomes.** A ClinicalTrials.gov search for "Tan-Almurshedi" [returned zero studies](https://clinicaltrials.gov/api/v2/studies?query.cond=Tan-Almurshedi&pageSize=5). The options below follow from the phenotypes, not from evidence in this syndrome.

| Need | Intervention | NCIT term |
|---|---|---|
| General care | Coordinated multidisciplinary care | NCIT:C15747 (Supportive Care) |
| Failure to thrive | Dietetic assessment and support | NCIT:C15433 (Nutritional Support) |
| Motor delay, spasticity, contractures | Physiotherapy | NCIT:C15302 (Physical Therapy) |
| Hand function, daily living | Occupational therapy | NCIT:C121351 (Occupational Therapy) |
| Speech delay | Speech and language therapy | NCIT:C159273 (Speech Language Therapy) |
| Learning | Educational support | NCIT:C159269 (Special Education) |
| Seizures | Standard antiseizure medicines | NCIT:C264 (Anticonvulsant Agent) |
| Eczema | Standard topical treatment | NCIT:C122078 (Topical Corticosteroid Therapy) |
| Family planning | Genetic counseling | NCIT:C15240 (Genetic Counseling) |

- **Surgery:** Orthopedic care for clubfoot and neurosurgical care for myelomeningocele would follow usual practice. No outcomes were reported.
- **Pharmacogenomics, gene, cell and RNA therapy:** No studies found.
- **Experimental lead from a related disorder:** Spermidine partly rescued yeast and zebrafish models of eIF5A deficiency (PMID:33547280). This has not been tested in DRG1 deficiency and should not be extrapolated to patients.

## 13. Prevention

- **Primary prevention:** No environmental prevention applies. Reproductive options depend on knowing the family's variants.
- **Genetic counseling, NCIT:C15240 (Genetic Counseling):** Under autosomal recessive inheritance, two carrier parents have a 25% chance of an affected child in each pregnancy. This is a standard Mendelian calculation. Carrier testing of relatives, prenatal testing and preimplantation testing are possible in principle; I found no reports of their use here.
- **Secondary prevention:** Early molecular diagnosis allows earlier developmental support. The benefit has not been measured in this disorder.
- **Tertiary prevention:** Monitoring growth, nutrition, seizures, contractures, skin and infections is reasonable by phenotype. No surveillance guideline exists.
- **Immunization, behavioral, public health and prophylactic measures:** No disease-specific recommendations found.

## 14. Other Species / Natural Disease

- **Natural disease:** I could not establish whether a naturally occurring animal counterpart exists. The OMIA search did not filter by gene, so the result was inconclusive.
- **Orthologs:** Mouse *Drg1*, NCBITaxon:10090 (Mus musculus), NCBI Gene 13494, MGI:1343297; rat, RGD:1304993; yeast *RBG1*, NCBITaxon:4932 (Saccharomyces cerevisiae).
- **Conservation:** Asn248 is conserved across human, cow, chicken, *Xenopus*, zebrafish, *C. elegans*, yeast and *Arabidopsis* (preprint, Figure 1D).
- **Transmission:** Not applicable to a genetic disorder.

## 15. Model Organisms

| Model | Type | Main finding | Relevance and limits |
|---|---|---|---|
| Mouse, NCBITaxon:10090 (Mus musculus), *Drg1*<sup>em1(IMPC)Tcp</sup> | CRISPR knockout (971-bp deletion, C57BL/6N) | At weaning: 43 wild-type, 60 heterozygous, 2 homozygous pups (N = 105; p = 3.8×10⁻⁸) | Confirms the gene is essential; early death limits study of brain and behavior |
| *Xenopus* embryos | Loss of function | Fewer, shorter cilia; disrupted basal body docking (PMID:31270137) | Developmental mechanism; not a disease model |
| Yeast, NCBITaxon:4932 (Saccharomyces cerevisiae) | Ortholog mutants, cryo-EM | Ribosome pausing (PMID:34706231) | Best mechanistic data; no developmental phenotype |
| Patient fibroblasts | p.Lys263*/p.Asn248Phe | Low DRG1, reduced colony formation (preprint) | Direct human relevance; one donor, non-neural |
| HeLa | Knockdown | Slowed spindle formation (PMID:28855639) | Cancer cell line |
| HEK293T | Knockout | Mitochondrial defects (2026 preprint) | Not peer reviewed; not neural |
| Zebrafish, NCBITaxon:7955 (Danio rerio) | Expression only | *drg* transcripts are maternal and persist through embryogenesis ([PMID:15620211](https://pubmed.ncbi.nlm.nih.gov/15620211/)) | I found no knockout phenotype |

**Mouse details.** [MGI](https://www.informatics.jax.org/marker/phenotypes/MGI:1343297) records homozygotes as "preweaning lethality, incomplete penetrance" and heterozygotes with increased red blood cell distribution width. The lethality is more severe than the human picture, where all four patients survived infancy.

**Bone.** A 2026 study found that "DRG1 deficiency in vivo does not disrupt bone mass under physiological or pathological conditions" ([PMID:41786215](https://pubmed.ncbi.nlm.nih.gov/41786215/)). This does not address the short stature or limb contractures seen in patients.

**Main gap.** I found no patient-variant knock-in, conditional neural knockout, iPSC-derived neuron or brain organoid model. These would be needed to test steps 4–7 of the causal chain.

---

## Confidence Assessment

| Claim | Confidence | Reason |
|---|---|---|
| Biallelic *DRG1* loss of function causes the syndrome | Moderate to high | Three unrelated families, segregation, functional data, mouse lethality; one publication |
| Core growth, brain and facial phenotype | Moderate | Consistent in 4/4, but very few patients |
| Immune or hematologic involvement | Low | One patient |
| Myelomeningocele as part of the syndrome | Low | One patient |
| Impaired translation as the disease mechanism | Moderate | Strong ortholog data; not measured in patient cells |
| Spindle, cilia or mitochondrial contributions | Low | Non-patient models only |
| Prognosis and treatment | Insufficient data | No longitudinal or interventional studies |

## Key References

1. Westrip CAE, et al. *Genet Med* 2023;25(9):100893. [PMID:37179472](https://pubmed.ncbi.nlm.nih.gov/37179472/). Preprint, 23 Sept 2022: [medRxiv](https://doi.org/10.1101/2022.09.20.22279914). *Human clinical, in vitro, mouse*
2. Westrip CAE, et al. *Structure* 2024;32(11):2049-2062. [PMID:39276770](https://pubmed.ncbi.nlm.nih.gov/39276770/). *Computational, in vitro*
3. Westrip CAE, et al. *Cell Mol Life Sci* 2021;78(23):7219-7235. [PMID:34664086](https://pubmed.ncbi.nlm.nih.gov/34664086/). *Review of DRG GTPases*
4. Zeng F, et al. *Cell Rep* 2021;37(4):109877. [PMID:34706231](https://pubmed.ncbi.nlm.nih.gov/34706231/). *Yeast, structural*
5. Lee M, et al. *J Cell Biol* 2019;218(8):2659-2676. [PMID:31270137](https://pubmed.ncbi.nlm.nih.gov/31270137/). *Xenopus*
6. Markolovic S, et al. *Nat Chem Biol* 2018;14(7):688-695. [PMID:29915238](https://pubmed.ncbi.nlm.nih.gov/29915238/). *In vitro*
7. Schellhaus AK, et al. *Sci Rep* 2017;7:9996. [PMID:28855639](https://pubmed.ncbi.nlm.nih.gov/28855639/). *In vitro, HeLa*
8. Pérez-Arellano I, et al. *FEBS J* 2013;280(15):3647-57. [PMID:23711155](https://pubmed.ncbi.nlm.nih.gov/23711155/). *In vitro*
9. Francis SM, et al. *Nucleic Acids Res* 2012;40(21):11100-14. [PMID:23002146](https://pubmed.ncbi.nlm.nih.gov/23002146/). *Yeast, structural; Rbg1 TGS domain needed for polysome recruitment*
10. Ishikawa K, et al. *Genes Cells* 2005;10(2):139-50. [PMID:15676025](https://pubmed.ncbi.nlm.nih.gov/15676025/). *Cell-based*
11. Saha S, et al. bioRxiv, 24 Feb 2026. [10.64898/2026.02.23.707305](https://doi.org/10.64898/2026.02.23.707305). *HEK293T, not peer reviewed*

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 43 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 43 |
| On topic | 20 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 90 |
| Resolved | 83 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 76 |
| Terms named correctly | 76 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620641` (4 mentions)
- `MGI:1343297` (3 mentions)
- `RGD:1304993` (1 mention)

83 of 90 terms resolved to a current term; the rest could not be looked up either way.