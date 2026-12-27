---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T04:19:03.549605'
end_time: '2026-12-22T04:26:26.247564'
duration_seconds: 442.7
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: FAM20B-Congenital Disorder of Glycosylation
  mondo_id: MONDO:0100588
  category: Mendelian
  causal_genes: FAM20B
  omim_id: not recorded
  synonyms: FAM20B-CDG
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
  web_search_requests: 4
  num_turns: 22
  total_cost_usd: 1.5646282349999998
  session_id: edf9cb6d-0aa7-4ad5-8140-9543faa8505f
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 209
  retrieval_calls: 207
  assistant_text_blocks: 3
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
citation_count: 42
reference_validation:
  total_references: 31
  verified: 29
  not_found: 0
  unverifiable: 2
  confabulation_rate: 0.0
  quotes_checked: 16
  quotes_valid: 14
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:39273648
  relevance_assessed: 29
  on_topic: 13
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 97
  verified: 94
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 62
  labels_matching: 62
  not_configured: 2
  not_configured_terms:
  - GARD:0027282
  - CCID:008784
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** FAM20B-Congenital Disorder of Glycosylation
- **MONDO ID:** MONDO:0100588 (if available)
- **Causal gene(s):** FAM20B
- **OMIM:** not recorded
- **Synonyms:** FAM20B-CDG
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **FAM20B-Congenital Disorder of Glycosylation** covering all of the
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

The shell can't reach the network without approval, so I'm reading the pages with the harness's page-fetch tool instead.

NCBI's own API works here, so I'll use it for the open-access full texts, the ClinVar records and the ontology lookups.

# FAM20B-Congenital Disorder of Glycosylation (MONDO:0100588): research report

## Scope and evidence quality

**Interpretation.** I followed the identifiers supplied: MONDO:0100588 (FAM20B-congenital disorder of glycosylation), causal gene **FAM20B** (HGNC:23017). The clinical papers call this condition "neonatal short limb dysplasia resembling Desbuquois dysplasia" or "FAM20B-related skeletal dysplasia". I treated these as the same disease. It is not Raine syndrome, which involves the paralogue FAM20C.

**Evidence base.** I found six affected individuals from three families in three papers: PMID 30847897, PMID 33905568 and PMID 41277483. Every frequency below is a count from these six people, not a population estimate.

**How sources were read**
- *Main full text read:* Arduç 2026 (without its supplements) and the FAM20B sections of Rios 2021.
- *Partly read in full text:* Eames 2011 and the 2024 Desbuquois review.
- *Read as abstract only:* Kuroda 2019, supplemented by ClinGen's curated case details, and all other papers.
- *Not accessible:* the OMIM entry (HTTP 403), PanelApp Australia's own page, and the gnomAD gene page.
- *No record found:* the Orphadata gene query returned HTTP 404.

---

## 1. Disease information

**Overview.** FAM20B-CDG is an ultra-rare, autosomal recessive proteoglycan "linker" disorder caused by biallelic variants in **FAM20B**. The gene encodes the Golgi kinase that phosphorylates xylose in the glycosaminoglycan (GAG)–protein linkage region. The main picture is a severe prenatal-onset, Desbuquois-like skeletal dysplasia with short limbs, joint dislocations, midface hypoplasia and thumb-side digital anomalies. It is often fatal around birth, but one person was alive at age 12 (PMID 30847897, PMID 33905568, PMID 41277483).

MONDO defines it as "Any congenital disorder of glycosylation in which the cause of the disease is a mutation in FAM20B" ([OLS/MONDO](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0100588)).

| Resource | Identifier or status | Source |
|---|---|---|
| MONDO | MONDO:0100588 (FAM20B-congenital disorder of glycosylation); parent MONDO:0015286 (congenital disorder of glycosylation) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0100588) |
| GARD | GARD:0027282 (the only cross-reference in the MONDO record) | same |
| OMIM | Gene entry 611063. MONDO lists no OMIM disease entry | [HGNC](https://rest.genenames.org/fetch/symbol/FAM20B) |
| Orphanet | No gene record at the Orphadata gene endpoint (404) | [Orphadata](https://api.orphadata.com/rd-associated-genes/genes/symbols/FAM20B) |
| ICD-10/11, MeSH | No disease-specific code in the MONDO cross-references. I did not search ICD or MeSH directly | n/a |

**Synonyms.** FAM20B-CDG (MONDO exact synonym). Descriptive names in use are FAM20B-related skeletal dysplasia (PMID 41277483) and neonatal short limb dysplasia resembling Desbuquois dysplasia (PMID 30847897).

**Nosology.** Two names compete. ClinGen curates the gene under congenital disorder of glycosylation. PanelApp Australia and Franklin curate it under MONDO:0015426 (Desbuquois dysplasia) ([GenCC](https://thegencc.org/genes/HGNC:23017)).

**Data origin.** Individual case reports plus aggregated curation. There is no registry or cohort.

---

## 2. Etiology

**Causal factor.** Biallelic germline FAM20B variants (PMID 30847897, PMID 33905568, PMID 41277483).

**Strength of the gene–disease link**

| Submitter | Disease label | Classification | Date |
|---|---|---|---|
| ClinGen CDG expert panel | Congenital disorder of glycosylation | **Limited** | 3 Apr 2025 |
| PanelApp Australia | Desbuquois dysplasia | Moderate | 17 Jan 2025 |
| Franklin (Genoox) | Desbuquois dysplasia | Limited | 1 Oct 2020 |

Source: [GenCC](https://thegencc.org/genes/HGNC:23017).

- ClinGen scored 2.5 genetic and 4.5 experimental points. That total fits "Moderate", but the panel downgraded it because it counted only one clinical case. It found no contradictory evidence ([ClinGen CCID:008784](https://search.clinicalgenome.org/kb/gene-validity/CGGV:assertion_72f70309-971d-4adf-8409-8aab95aad5e6-2025-04-03T17:00:00.000Z)).
- *My assessment:* the ClinGen reference list does not include Rios 2021, and the evaluation predates Arduç 2026. Two further unrelated families therefore appear uncounted, and re-curation could raise the classification.

**Risk factors.** The only established risk is having two carrier parents. No modifier gene, environmental risk factor, protective factor or gene–environment interaction was found.

**Common-variant associations are not this disease.** FAM20B has been nominated in association or eQTL studies of psoriasis (PMID 25205356) and mesiodens (PMID 31133012). These do not concern biallelic loss of function.

---

## 3. Phenotypes

### 3.1 The six reported individuals

| | Family 1, girl | Family 1, boy | Family 2, girl | Family 3, twins (2) | Family 3, girl |
|---|---|---|---|---|---|
| Source | PMID 30847897 | PMID 30847897 | PMID 33905568 | PMID 41277483 | PMID 41277483 |
| Genotype | p.Thr59Alafs\*19 / p.Asn347Metfs\*4 | Not reported in the abstract | p.Arg129\* / p.Arg290His | ~8 kb terminal-exon deletion / p.Arg290Cys | Same as twins |
| Outcome | Died 2 h after birth | Died on day 66 | Examined at age 12 | Fetal demise at 33 weeks | Died on day 12 |

- The ages at death in Family 1 are as cited by Arduç et al.
- The paper does not state the twins' sex.

### 3.2 Phenotype table

Counts are the minimum documented. "Not reported" does not mean "absent".

| Phenotype | HPO term | Documented | Onset and notes |
|---|---|---|---|
| Growth restriction | HP:0001511 (Fetal growth restriction) | 6/6 with pre- or postnatal growth deficiency | Prenatal. Birth length about −7 SD in Family 1 |
| Severe short stature | HP:0003510 (Severe short stature) | Family 1; Family 2 at −3.5 SD (120.3 cm at 11 y) | Persistent |
| Short limbs | HP:0003027 (Mesomelia); HP:0002983 (Micromelia); HP:0008905 (Rhizomelia) | 5/6 | Mesomelic in Family 1, micromelic in the twins |
| Bowed long bones | HP:0006487 (Bowing of the long bones) | 3/6 (Family 3) | Prenatal |
| Joint dislocation or subluxation | HP:0001373 (Joint dislocation); HP:0032153 (Joint subluxation) | At least 5/6 | Large joints in Family 1; finger joints only in Family 2 |
| Contractures | HP:0001371 (Flexion contracture); HP:0012385 (Camptodactyly) | At least 3/6 | Congenital. Family 2 had bilateral finger contractures |
| Prominent lesser trochanter | HP:6000816 (Prominent lesser trochanter) | 3/6 (Families 1 and 2) | Radiographic hallmark |
| Flared metaphyses | HP:0003016 (Metaphyseal widening) | 2/6 (Family 1) | Radiographic |
| Midface hypoplasia | HP:0011800 (Midface retrusion) | 5/6 | Contributed to fatal respiratory failure in Family 3 |
| Thoracic hypoplasia | HP:0005257 (Thoracic hypoplasia) | 2/6 (Family 1) | Severe |
| Respiratory failure | HP:0002878 (Respiratory failure) | 3/6 | Neonatal |
| Small or receding jaw | HP:0000347 (Micrognathia); HP:0000278 (Retrognathia) | At least 3/6 | Congenital |
| Prominent eyes | HP:0000520 (Proptosis); HP:0000586 (Shallow orbits) | 3/6 | Congenital |
| Thumb-side digital anomalies | HP:0009777 (Absent thumb); HP:0001199 (Triphalangeal thumb); HP:0009778 (Short thumb); HP:0001177 (Preaxial hand polydactyly) | 5/6 | The type varies between and within families |
| Overlapping or fused digits | HP:0010557 (Overlapping fingers); HP:0001845 (Overlapping toe); HP:0004691 (2-3 toe syndactyly) | At least 3/6 | Congenital |
| Clubfoot | HP:0001762 (Talipes equinovarus) | 2/6 (twins) | Prenatal |
| Vertebral segmentation defects | HP:0005640 (Abnormal vertebral segmentation and fusion) | Family 3 twins | Radiographic |
| Increased nuchal translucency | HP:0010880 (Increased nuchal translucency) | 4/6 | About 5 mm in the twins, 6.3 mm in their sister |
| Polyhydramnios | HP:0001561 (Polyhydramnios) | At least 2 pregnancies | Prenatal |
| Fetal or neonatal death | HP:0003826 (Stillbirth); HP:0003811 (Neonatal death) | 4/6; one more died on day 66 | n/a |
| Glaucoma | HP:0000501 (Glaucoma) | 1/6 (Family 2) | Surgery at 6 months |
| Corneal opacity | HP:0007957 (Corneal opacity) | 1/6 (Family 1 girl) | Congenital |
| Muscular ventricular septal defect | HP:0011623 (Muscular ventricular septal defect) | 1/6 (Family 2) | Closed by 6 months |
| Microcephaly, prominent forehead, depressed nasal bridge | HP:0000252 (Microcephaly); HP:0011220 (Prominent forehead); HP:0005280 (Depressed nasal bridge) | 1/6 (Family 1 girl) | Congenital |
| High palate, flat feet | HP:0000218 (High palate); HP:0001763 (Pes planus) | 1/6 (Family 2) | Noted at 12 y |

Sources: PMID 30847897 with [ClinGen case details](https://search.clinicalgenome.org/kb/gene-validity/CGGV:assertion_72f70309-971d-4adf-8409-8aab95aad5e6-2025-04-03T17:00:00.000Z); PMID 33905568; PMID 41277483.

**Points that distinguish cases**
- The surviving girl had no joint laxity: "no joint laxity was elicited" (PMID 33905568).
- Her development and cognition were **not reported**, so no conclusion about intellectual disability is possible.
- No laboratory abnormality has been described in any patient.

**Quality of life.** No quality-of-life data exist. Short stature, finger contractures and glaucoma are the features most likely to affect daily function in a survivor (my inference).

---

## 4. Genetic and molecular information

### 4.1 Gene and protein

- **Gene:** FAM20B, HGNC:23017, chromosome 1q25.2, OMIM gene 611063, NCBI Gene 9917, MANE transcript NM_014864.4 ([HGNC](https://rest.genenames.org/fetch/symbol/FAM20B)).
- **Protein:** glycosaminoglycan xylosylkinase, UniProt O75063, 409 amino acids. It is a single-pass type II Golgi membrane protein that uses Mn²⁺. It is widely expressed, strongly in pancreas, spleen and fetal liver ([UniProt](https://rest.uniprot.org/uniprotkb/O75063.txt)).

### 4.2 Reported disease variants

| Variant (NM_014864) | Protein | Type | Family | Population frequency |
|---|---|---|---|---|
| c.174_178delTACCT (ClinGen: c.175_179del) | p.Thr59Alafs\*19 | Frameshift | 1 | Not retrieved |
| c.1038delG (ClinGen: c.1038del) | p.Asn347Metfs\*4 | Frameshift | 1 | Not retrieved |
| c.385C>T (rs1222347878) | p.Arg129\* | Nonsense | 2 | 3.4×10⁻⁶ exomes; 2.0×10⁻⁵ genomes |
| c.869G>A (rs1183872117) | p.Arg290His | Missense | 2 | 1.4×10⁻⁶ exomes |
| c.868C>T (rs1460470968) | p.Arg290Cys | Missense | 3 (maternal) | 3.4×10⁻⁶ exomes; 5 heterozygotes, no homozygotes in v4.1 |
| arr[GRCh37]1q25.2(179038804_179046623)×1 | Loss of terminal exon 8 (76 aa) | ~8 kb deletion | 3 (paternal) | Absent from DGV |

- Variant sources: PMID 30847897, PMID 33905568, PMID 41277483, and ClinGen for normalised names.
- Frequencies are gnomAD values returned by [Ensembl VEP](https://rest.ensembl.org/vep/human/hgvs/NM_014864.4:c.869G%3EA?content-type=application/json&refseq=1). The heterozygote count for p.Arg290Cys comes from PMID 41277483.
- Arduç et al. print the p.Arg290Cys frequency as "0.000003%". The VEP value of 3.4×10⁻⁶ is a *fraction*, so the percent sign is probably a typographical error.

**Classification**
- None of the three papers' text that I read assigns formal ACMG classes.
- None of the five sequence variants appears among the 68 single-gene FAM20B records in ClinVar.
- Those 68 records comprise 1 pathogenic (c.998+6_998+36del), 1 likely pathogenic (c.1223del, p.His408fs), 53 of uncertain significance, 1 likely benign and 12 without a germline classification.
- Both the pathogenic and likely pathogenic records are single-submitter entries for Desbuquois syndrome, last evaluated 28 Sep 2026 ([ClinVar query](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=FAM20B[gene]+AND+single_gene[prop]&retmax=100)). They may reflect a further patient, but I found no matching publication.

**Origin and consequence.** All variants are germline, and the predicted effect is loss of function. No patient-specific enzyme or GAG measurement was found. ClinGen notes that GAG levels were not measured in the case it scored.

**Structural effect of the missense variants (computational)**
- Arg290 forms a salt bridge with Asp282, and both substitutions are predicted to destabilise the protein (PMID 33905568, PMID 41277483).
- p.Arg290Cys has a REVEL score of 0.86. The authors state the changes "are predicted to destabilize the protein more severely than the p.(Arg290His) substitution" (PMID 41277483).

**Constraint.** pLI is 0 and LOEUF is 0.913, "suggesting that heterozygous LOF variants may not be pathogenic" (PMID 41277483). This fits recessive inheritance.

**Modifiers, epigenetics, chromosomal abnormalities.** No modifier genes or disease-related epigenetic changes were found. The only structural variant reported in a patient is the ~8 kb deletion. ClinVar also holds large multigene 1q copy-number records that include FAM20B, but these are not evidence for this disease.

---

## 5. Environmental information

No environmental, lifestyle or infectious contributor has been reported. This is a monogenic disorder, and these categories do not apply on current evidence.

---

## 6. Mechanism and pathophysiology

### 6.1 Causal chain

1. **Biallelic FAM20B variants lead to loss or reduction of xylosylkinase activity in the Golgi.** *Inferred* from variant type and modelling; not measured in patients.
2. **Kinase loss results in failure to phosphorylate xylose at the 2-O position in the linkage region.** *Demonstrated* biochemically and in cells (PMID 19473117, PMID 25331875).
3. **Missing phosphate leads to poor activity of galactosyltransferase II (B3GALT6), so the linker stalls.** *Demonstrated:* knockout cells carry a truncated, sialic acid-capped linker that cannot be elongated (PMID 25331875).
4. **The stalled linker results in fewer chondroitin sulfate and heparan sulfate chains on proteoglycans.** *Demonstrated* in cells and mice. In zebrafish the loss was mainly of chondroitin sulfate (PMID 19473117, PMID 31513834, PMID 21901110).
5. **GAG-poor cartilage matrix leads to misregulated growth-factor signalling.** *Demonstrated* in animals. The mechanism then branches:
   - **5a. Raised BMP signalling leads to early chondrocyte maturation** (zebrafish, PMID 38117077).
   - **5b. Altered IHH diffusion and weakened IHH–PTHrP feedback lead to premature hypertrophy** (mouse, PMID 40362273).
   - **5c. Overactive WNT, BMP and PTHrP/IHH signalling leads to defective postnatal ossification** (mouse, PMID 27405802).
   - **5d. Reduced BMP signalling and more apoptosis in the palate, plus a small jaw, lead to cleft palate** (mouse, PMID 37298583).
   - **5e. Reduced TGF-β and altered MAPK signalling lead to disc malformation and spinal deformity** (mouse, PMID 31513834).
6. **Premature hypertrophy and ossification result in short, misshapen bones and unstable joints.** *Inferred* for humans by analogy with the models.
7. **Skeletal undergrowth branches to clinical outcomes:**
   - Small thorax and midface hypoplasia lead to respiratory failure and early death (*observed clinically*).
   - Residual enzyme activity leads to a milder, survivable phenotype (*inferred* from the p.Arg290His case).

### 6.2 Supporting detail

**Protein function**
- Koike et al.: "we identified FAM20B as a kinase that phosphorylates the xylose residue in the linkage region." Overexpression raised, and RNAi lowered, chondroitin and heparan sulfate in HeLa cells, while chain length stayed similar (PMID 19473117). The defect is therefore mainly in chain *number*.
- Wen et al.: GalT-II activity "is dramatically increased by Fam20B-dependent xylose phosphorylation" (PMID 25331875).
- Sammon et al.: "Linker phosphorylation by the xylose kinase FAM20B accelerates linker synthesis and initiation of both HS and CS" (PMID 37828045).
- FAM20B is monomeric and has "a unique active site for recognizing Galβ1-4Xylβ1" (PMID 29572475).

**The phosphate must be transient.** The phosphatase XYLP removes it, and knocking XYLP down also lowers GAG output (PMID 24425863). In glioblastoma cells, both gain and loss of FAM20B function reduced GAG synthesis (PMID 40422215). This matters for any future gene-replacement approach, because over-expression could be harmful (my inference).

**Apparent conflict on BMP.** BMP signalling is increased in zebrafish cartilage (PMID 38117077) and mouse epiphyseal chondrocytes (PMID 27405802), but decreased in mouse palate (PMID 37298583). The effect appears to depend on tissue, so "BMP up" should not be recorded as universal.

**Shared pathway.** B3GALT6 mutations, which cause a form of Ehlers-Danlos syndrome, produce proteoglycan maturation defects similar to FAM20B deletion (PMID 25331875). This supports grouping FAM20B with the linkeropathies.

**Matrix and tissue.** Zebrafish *fam20b* mutants retained 50 ± 3.0% of wild-type Alcian blue staining (PMID 21901110).

**Immune and metabolic involvement.** None reported.

**Patient omics.** No patient transcriptomic, proteomic, metabolomic, lipidomic, single-cell or spatial data were found.

### 6.3 Suggested annotations

- **GO, molecular function and process:** GO:0016773 (phosphotransferase activity, alcohol group as acceptor); GO:0030166 (proteoglycan biosynthetic process); GO:0006024 (glycosaminoglycan biosynthetic process); GO:0050650 (chondroitin sulfate proteoglycan biosynthetic process); GO:0015012 (heparan sulfate proteoglycan biosynthetic process); GO:0046835 (carbohydrate phosphorylation)
- **GO, downstream:** GO:0002062 (chondrocyte differentiation); GO:0003415 (chondrocyte hypertrophy); GO:0001958 (endochondral ossification); GO:0036073 (perichondral ossification); GO:0030509 (BMP signaling pathway); GO:0007224 (smoothened signaling pathway); GO:0060070 (canonical Wnt signaling pathway)
- **CL:** CL:0000138 (chondrocyte); CL:0000743 (hypertrophic chondrocyte); CL:0000062 (osteoblast); CL:0011012 (neural crest cell)
- **CHEBI:** CHEBI:18222 (xylose); CHEBI:18085 (glycosaminoglycan); CHEBI:37397 (chondroitin sulfate); CHEBI:28815 (heparan sulfate); CHEBI:37396 (proteoglycan); CHEBI:15422 (ATP); CHEBI:29035 (manganese(2+))

---

## 7. Anatomical structures affected

| Level | Structures | Basis |
|---|---|---|
| Primary system | UBERON:0001434 (skeletal system) | Human |
| Long bones | UBERON:0002495 (long bone); UBERON:0000981 (femur) | Human |
| Chest | UBERON:0003252 (thoracic rib cage) | Human; secondary respiratory failure |
| Spine | UBERON:0001130 (vertebral column) | Human (twins); UBERON:0006444 (annulus fibrosus) in mouse only |
| Eye | UBERON:0000970 (eye) | Human: glaucoma, corneal opacity |
| Growth cartilage | UBERON:0004129 (growth plate cartilage); UBERON:0002418 (cartilage tissue); UBERON:0002222 (perichondrium) | Animal models |
| Palate | UBERON:0001716 (secondary palate) | Cleft in mouse only; high palate in one human |
| Heart | Ventricular septum | One human, resolved |

**Subcellular site.** GO:0000139 (Golgi membrane) is where the enzyme acts, and GO:0031012 (extracellular matrix) is where the consequence appears.

**Laterality.** The sources do not address laterality systematically. In Family 2, finger contractures were bilateral, while the partial phalangeal duplication was left-sided (PMID 33905568).

---

## 8. Temporal development

- **Onset:** prenatal or congenital in all reported cases. Enlarged nuchal translucency was recorded in Family 3 and in the Family 1 girl.
- **Course:** usually rapidly fatal. The five severe cases died between 33 weeks' gestation and day 66.
- **Long-term course:** known from one person only. Growth deficiency persisted (−3.5 SD at 11 years) and glaucoma needed early surgery. Whether skeletal disease progresses is unknown.
- **Stages, remission:** no staging system exists and no remission has been described.
- **Critical periods:** fetal skeletal development and the immediate newborn period, when respiratory failure occurs. Early infancy may matter for glaucoma detection.

---

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance). Compound heterozygosity was shown in all three families, and no homozygous patient was found in the published reports.
- **Prevalence, incidence, carrier frequency:** unknown, with too few cases to calculate. Individual known alleles occur at roughly 10⁻⁵ to 10⁻⁶.
- **Penetrance:** no unaffected person with biallelic pathogenic variants has been reported, but the numbers are too small to claim complete penetrance.
- **Expressivity:** variable between families, from fetal death to survival past age 12.
- **Sex:** at least four affected individuals are female or male as stated (three girls, one boy); the twins' sex was not reported. No sex bias can be inferred.
- **Ancestry:** Family 2 was "born to non-consanguineous unaffected parents of Bolivian descent" (PMID 33905568). Ancestry is not stated for Family 3 and was not available for Family 1.
- **Founder effects, anticipation, germline mosaicism:** none reported.

---

## 10. Diagnostics

### 10.1 Suggested approach

This is my synthesis; no published guideline exists.

1. **Suspect it** when prenatal ultrasound shows enlarged nuchal translucency, short bowed limbs, dislocations and thumb anomalies, or when a newborn has Desbuquois-like radiographs.
2. **Take a skeletal survey.** Look for prominent lesser trochanters, flared metaphyses and dislocations.
3. **Run exome or genome sequencing with explicit FAM20B review:** NCIT:C101295 (Whole Exome Sequencing) or NCIT:C101294 (Whole Genome Sequencing).
4. **Add copy-number analysis.** In Family 3 the ~8 kb deletion was identified by SNP array, while the missense allele came from sequencing (PMID 41277483). If only one FAM20B variant is found, a second-allele deletion should be sought.
5. **Test the parents** to confirm the variants are on opposite chromosomes.

**Panels.** FAM20B may be missing from older panels. In Family 1, a 4,813-gene panel was negative and exome sequencing made the diagnosis (ClinGen summary of PMID 30847897). FAM20B is on no [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/FAM20B/) panel.

**Expected yield of prenatal exome sequencing in general** (not FAM20B-specific)
- Fetal skeletal abnormalities: "The pooled incremental yield was 60.2% (95% CI, 53.4%-66.9%)" (PMID 39611236).
- Fetal skeletal dysplasia: "The pooled additional diagnostic yield was 69.0%" (PMID 37372383).

### 10.2 Biochemical tests

- **No validated FAM20B biomarker exists.**
- Serum bikunin is a plausible candidate. For linkeropathies generally, "Western-blot analysis of the light forms could allow the fast and easy detection of patients with linkeropathy" (PMID 32700771). The abstract does not mention FAM20B, so using it here is an extrapolation.
- I found no source reporting transferrin glycosylation results in FAM20B patients. A normal transferrin screen should not be assumed to exclude the disease.

**Other tests.** Echocardiography and an eye examination with pressure measurement are reasonable given the septal defect and glaucoma (my inference). No electrophysiology, tissue biopsy or omics-based diagnostic data were found. Karyotyping, FISH, mitochondrial DNA and repeat-expansion testing have no specific role in confirming this diagnosis.

### 10.3 Differential diagnosis

| Condition | Gene | Distinguishing points |
|---|---|---|
| MONDO:0009629 (Desbuquois dysplasia 1) | CANT1 | Accessory proximal phalanx ossification is "typical only in DBQD1" (PMID 39273648) |
| MONDO:0014343 (Desbuquois dysplasia 2) | XYLT1 (CANT1 also cited) | Short femoral neck is characteristic (PMID 39273648) |
| B3GALT6-related spondylodysplastic EDS | B3GALT6 | Prominent kyphoscoliosis (PMID 43149515) |
| B4GALT7-related spondylodysplastic EDS | B4GALT7 | Marked joint laxity and dislocations (PMID 43149515) |
| B3GAT3-related disorder | B3GAT3 | Skeletal dysplasia with variable cardiac defects and bone fragility (PMID 31196143) |

- Advanced carpal bone age occurred in nearly 80% of published Desbuquois cases (PMID 39273648). I did not find it documented in the FAM20B cases, so its status there is unresolved.
- Clinical overlap is large, so molecular testing is needed.

**Diagnostic criteria:** none published. **Newborn or population screening:** none identified. **Cascade testing:** appropriate for relatives of a confirmed family.

---

## 11. Outcome and prognosis

- **Mortality:** 5 of 6 reported individuals died before 10 weeks of age or in utero. This probably overstates lethality, because severe cases are more likely to be investigated and published.
- **Cause of death:** respiratory failure. "Respiratory failure due to midface hypoplasia led to neonatal death on day 12" (PMID 41277483). Thoracic hypoplasia with respiratory failure is a hallmark in Family 1 (PMID 30847897).
- **Life expectancy:** cannot be estimated.
- **Survivor morbidity:** short stature, finger contractures, flat feet and surgically treated glaucoma (PMID 33905568).
- **Possible prognostic factor, genotype:** p.Arg290His opposite a null allele was compatible with survival. Two truncating alleles, or p.Arg290Cys with the deletion, were lethal. The authors propose that "cysteine has less potential to functionally replace the original arginine compared to histidine" (PMID 41277483). This rests on three genotypes and should be labelled a hypothesis.
- **Prognostic biomarkers:** none.

---

## 12. Treatment

**There is no disease-specific therapy.** No treatment outcome data exist beyond one mention of glaucoma surgery. ClinicalTrials.gov returned no studies for [FAM20B](https://clinicaltrials.gov/api/v2/studies?query.term=FAM20B) or [Desbuquois](https://clinicaltrials.gov/api/v2/studies?query.cond=Desbuquois).

The 2024 Desbuquois review agrees: "Targeted therapies for Desbuquois dysplasia are currently lacking" (PMID 39273648).

| Intervention | NCIT term | Evidence |
|---|---|---|
| Supportive multidisciplinary care | NCIT:C15747 (Supportive Care) | Desbuquois review (PMID 39273648); extrapolated |
| Respiratory support | NCIT:C70909 (Mechanical Ventilation) | Inferred from respiratory failure; benefit unknown |
| Physiotherapy | NCIT:C15302 (Physical Therapy) | Recommended for joint laxity in Desbuquois (PMID 39273648); extrapolated |
| Occupational therapy | NCIT:C121351 (Occupational Therapy) | Inferred, for hand contractures |
| Orthopaedic surgery | NCIT:C16186 (Orthopedic Surgical Procedure) | "may be necessary for severe joint dislocations, spinal deformities" in Desbuquois (PMID 39273648); extrapolated |
| Glaucoma surgery | No matching term found | Performed at 6 months in one patient (PMID 33905568); outcome not reported |

- **Anaesthesia:** the Desbuquois review stresses careful airway management where craniofacial abnormalities complicate intubation (PMID 39273648). This seems relevant given the midface and jaw findings.
- **Palliative planning** is reasonable when severe thoracic hypoplasia is found prenatally (my inference).

**Experimental leads (preclinical only)**
- The BMP inhibitor DMH1 rescued early *ihha* and *col10a1a* expression and perichondral bone formation in *fam20b* mutant zebrafish (PMID 38117077).
- A WNT inhibitor "was able to rescue part of the bone defects" in conditional knockout mice (PMID 27405802).
- Neither has been tested in patients. Much of the disease is established before birth, which limits the treatment window.

Gene, cell, RNA-based, immune and pharmacogenomic approaches: none found.

---

## 13. Prevention

- **Primary prevention:** not possible by lifestyle or environmental change. Reproductive options depend on knowing the family's variants.
- **Genetic counselling:** NCIT:C15240 (Genetic Counseling). Standard recessive inheritance gives carrier parents a 25% risk in each pregnancy. Recurrence was seen in Families 1 and 3.
- **Prenatal testing:** molecular diagnosis from amniotic fluid was achieved in Family 3 (PMID 41277483). Early ultrasound can add information, since nuchal translucency was raised in both affected pregnancies of that family. Preimplantation testing is feasible in principle once both variants are known.
- **Secondary prevention:** eye surveillance for glaucoma from birth in survivors (my inference from one case).
- **Tertiary prevention:** monitoring of joints, spine, breathing and growth, extrapolated from related disorders.
- **Immunisation, prophylaxis, public health measures:** no disease-specific measures.

---

## 14. Other species and natural disease

| Species | Taxon | Orthologue (NCBI Gene) |
|---|---|---|
| Human | NCBITaxon:9606 (Homo sapiens) | FAM20B, 9917 |
| Mouse | NCBITaxon:10090 (Mus musculus) | Fam20b, 215015 |
| Zebrafish | NCBITaxon:7955 (Danio rerio) | fam20b, 557060 |

- **Naturally occurring disease:** none surfaced in the PubMed search. I did not query OMIA directly, so this is not a confirmed negative.
- **Conservation:** strong for the mechanism, because loss of function impairs GAG production and skeletal development in fish and mice. Monomeric Fam20B predates dimeric Fam20C in evolution (PMID 29572475).
- **Transmission or zoonotic potential:** not applicable.

---

## 15. Model organisms

| Model | Genotype | Findings | Relevance to human disease |
|---|---|---|---|
| Mouse, germline null | Fam20b⁻/⁻ | "severe stunting and increased mortality at E13.5" (PMID 22732358) | Severity matches, but too early to study the skeleton |
| Mouse, hypomorph | Fam20b W224R (ENU), homozygous | Viable with reduced skeletal growth (PMID 33905568) | Closest to the milder human form |
| Mouse, neural crest | Wnt1-Cre;Fam20b fl/fl | Death at birth, cleft palate, micrognathia, microcephaly, poor craniofacial mineralisation (PMID 30105814) | Models facial features; cleft not reported in humans |
| Mouse, palate mesenchyme | Osr2-Cre;Fam20b fl/fl | No palatal abnormality (PMID 37298583) | Suggests the cleft is secondary to a small jaw |
| Mouse, joint cartilage | Osr2-Cre;Fam20B fl/fl | Knee chondrosarcoma, postnatal ossification defects (PMID 27405802) | Models ossification; no tumour reported in humans |
| Mouse, jaw joint | Wnt1-Cre;Fam20b fl/fl embryos | Small condylar cartilage, premature hypertrophy (PMID 40362273) | Mechanistic |
| Mouse, type I collagen lineage | Conditional knockout | Spine deformity, disc malformation (PMID 31513834) | Possible link to spinal findings |
| Mouse, dental epithelium | Conditional knockout | Extra incisors (PMID 26465965); FGFR2b signalling (PMID 32664967) | Extra teeth not reported in humans |
| Zebrafish | b1127 (C331R), b1125 (Q388\*) | Early perichondral bone, about 50% less cartilage GAG stain; adults viable with hypoplastic midface and bulging eyes (PMID 21901110) | Reproduces the facial pattern well; milder overall |
| Cells | FAM20B knockout | Truncated linker (PMID 25331875) | Defines the biochemical lesion |
| Cells | Floxed Fam20b chondrocyte line | Research tool (PMID 40162017) | Mechanistic studies |

**Useful observations**
- The zebrafish b1125 allele truncates only "the last 22 amino acids" yet impairs function (PMID 21901110). This supports the pathogenicity of the human terminal-exon deletion (my inference).
- *fam20b*⁻/⁻ adult fish "did not show fin regeneration defects" (PMID 41205547), suggesting that dermal bone repair is less dependent on the gene.

**Limitations.** Conditional knockouts remove all activity in one tissue, whereas patients have partial or complete loss everywhere. No model carrying a patient variant, and no patient-derived stem cell or organoid model, was found.

**Chondrosarcoma caution.** The mouse finding should not be recorded as a human phenotype. No long-term follow-up exists to confirm or exclude a risk.

---

## Key gaps and curation cautions

1. **Six patients, three families.** Record frequencies as counts, not percentages.
2. **The gene–disease classification is contested** (Limited versus Moderate) and appears not to include two of the three families.
3. **The Family 1 boy's genotype** is not reported in the abstract. His inclusion rests on sibship and phenotype.
4. **No human biochemical proof.** GAG deficiency is inferred from cells and animals.
5. **Neurodevelopment, carpal bone age, transferrin and bikunin** are unreported in the sources I read.
6. **Naming.** Some databases file this gene under Desbuquois dysplasia, so searches should cover both labels.

---

## Principal references

**Human disease**
- Kuroda Y, et al. *Clin Genet* 2019;95:713–717. [PMID 30847897](https://pubmed.ncbi.nlm.nih.gov/30847897/)
- Rios JJ, et al. *J Bone Miner Res* 2021;36:1548–1565. [PMID 33905568](https://pubmed.ncbi.nlm.nih.gov/33905568/), [PMC8862308](https://pmc.ncbi.nlm.nih.gov/articles/PMC8862308/)
- Arduç A, et al. *Clin Genet* 2026;109:946–950 (online Nov 2025). [PMID 41277483](https://pubmed.ncbi.nlm.nih.gov/41277483/), [PMC13066759](https://pmc.ncbi.nlm.nih.gov/articles/PMC13066759/)

**Biochemistry and structure**
- Koike T, et al. *Biochem J* 2009. [PMID 19473117](https://pubmed.ncbi.nlm.nih.gov/19473117/)
- Wen J, et al. *PNAS* 2014. [PMID 25331875](https://pubmed.ncbi.nlm.nih.gov/25331875/)
- Koike T, et al. *J Biol Chem* 2014. [PMID 24425863](https://pubmed.ncbi.nlm.nih.gov/24425863/)
- Zhang H, et al. *Nat Commun* 2018. [PMID 29572475](https://pubmed.ncbi.nlm.nih.gov/29572475/)
- Sammon D, et al. *Nat Commun* 2023. [PMID 37828045](https://pubmed.ncbi.nlm.nih.gov/37828045/)
- Barré L, et al. *Cells* 2025. [PMID 40422215](https://pubmed.ncbi.nlm.nih.gov/40422215/)

**Animal models**
- Eames BF, et al. *PLoS Genet* 2011. [PMID 21901110](https://pubmed.ncbi.nlm.nih.gov/21901110/)
- Vogel P, et al. *Vet Pathol* 2012. [PMID 22732358](https://pubmed.ncbi.nlm.nih.gov/22732358/)
- Tian Y, et al. *Eur J Oral Sci* 2015. [PMID 26465965](https://pubmed.ncbi.nlm.nih.gov/26465965/)
- Ma P, et al. *Sci Rep* 2016. [PMID 27405802](https://pubmed.ncbi.nlm.nih.gov/27405802/)
- Liu X, et al. *Eur J Oral Sci* 2018. [PMID 30105814](https://pubmed.ncbi.nlm.nih.gov/30105814/)
- Saiyin W, et al. *Biochim Biophys Acta Mol Basis Dis* 2019. [PMID 31513834](https://pubmed.ncbi.nlm.nih.gov/31513834/)
- Wu J, et al. *BMC Biol* 2020. [PMID 32664967](https://pubmed.ncbi.nlm.nih.gov/32664967/)
- Chen X, et al. *Int J Mol Sci* 2023. [PMID 37298583](https://pubmed.ncbi.nlm.nih.gov/37298583/)
- Koosha E, et al. *Development* 2024. [PMID 38117077](https://pubmed.ncbi.nlm.nih.gov/38117077/)
- Chen X, et al. *Int J Mol Sci* 2025. [PMID 40362273](https://pubmed.ncbi.nlm.nih.gov/40362273/)
- Wu X, et al. *Regen Ther* 2025. [PMID 40162017](https://pubmed.ncbi.nlm.nih.gov/40162017/)
- Koosha E, et al. *Differentiation* 2025. [PMID 41205547](https://pubmed.ncbi.nlm.nih.gov/41205547/)

**Related disorders and diagnostics**
- Piwar H, et al. *Int J Mol Sci* 2024. [PMID 39273648](https://pubmed.ncbi.nlm.nih.gov/39273648/)
- Doolan BJ, et al. *Am J Med Genet C* 2026. [PMID 43149515](https://pubmed.ncbi.nlm.nih.gov/43149515/)
- Colman M, et al. *Orphanet J Rare Dis* 2019. [PMID 31196143](https://pubmed.ncbi.nlm.nih.gov/31196143/)
- Haouari W, et al. *J Inherit Metab Dis* 2020. [PMID 32700771](https://pubmed.ncbi.nlm.nih.gov/32700771/)
- Tse et al. *Genes* 2023. [PMID 37372383](https://pubmed.ncbi.nlm.nih.gov/37372383/)
- Wang et al. *Acta Obstet Gynecol Scand* 2025. [PMID 39611236](https://pubmed.ncbi.nlm.nih.gov/39611236/)

**Common-variant associations**
- Yin X, et al. *J Dermatol Sci* 2014. [PMID 25205356](https://pubmed.ncbi.nlm.nih.gov/25205356/)
- Liu S, et al. *BMC Oral Health* 2019. [PMID 31133012](https://pubmed.ncbi.nlm.nih.gov/31133012/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 31 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 2 |
| Quoted claims checked | 16 |
| Quoted claims found in source | 14 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 29 |
| On topic | 13 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:39273648` *(abstract only)*: "typical only in DBQD1"
  - Text part not found as substring: 'typical only in DBQD1' (note: only abstract available for PMID:39273648, full text may contain this excerpt)
- `PMID:39273648` *(abstract only)*: "Targeted therapies for Desbuquois dysplasia are currently lacking"
  - closest text in source: "Among these, Desbuquois dysplasia is a rare but severe condition characterized by profound dwarfism, distinct facial features, joint hypermobility with multiple dislocations, and unique vertebral and metaphyseal anomalies"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 97 |
| Resolved | 94 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 62 |
| Terms named correctly | 62 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `GARD:0027282` (1 mention)
- `CCID:008784` (1 mention)

94 of 97 terms resolved to a current term; the rest could not be looked up either way.