---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-23T16:25:42.695675'
end_time: '2026-12-23T16:34:07.723410'
duration_seconds: 505.03
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hereditary Neutrophilia
  mondo_id: MONDO:0008092
  category: Mendelian
  causal_genes: CSF3R
  omim_id: OMIM:162830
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
  web_search_requests: 13
  num_turns: 30
  total_cost_usd: 1.8300567399999998
  session_id: 266e183d-31e9-475b-b309-954a4794d598
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Write
  tool_calls: 192
  retrieval_calls: 187
  assistant_text_blocks: 2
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
citation_count: 26
reference_validation:
  total_references: 25
  verified: 25
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 16
  quotes_valid: 13
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:19620628
  - PMID:39858009
  relevance_assessed: 25
  on_topic: 12
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 64
  verified: 55
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 49
  labels_matching: 49
  not_configured: 6
  not_configured_terms:
  - ORPHA:279943
  - DOID:0090120
  - OMIM:162830
  - MGI:1339755
  - RGD:1309114
  - MGI:2156882
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hereditary Neutrophilia
- **MONDO ID:** MONDO:0008092 (if available)
- **Causal gene(s):** CSF3R
- **OMIM:** OMIM:162830
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hereditary Neutrophilia** covering all of the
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

I have the core papers and database records. I'm now filling the remaining gaps: the germline CSF3R reviews, the T618I family details, the original 1974 family, and animal models.

# Hereditary Neutrophilia (MONDO:0008092): Disease Characteristics Report

## Scope and evidence notes

**Scope.** Hereditary neutrophilia is an autosomal dominant, lifelong neutrophil excess. It is caused by heterozygous germline activating variants of **CSF3R** (HGNC:2439), the G-CSF receptor gene at 1p34.3. This report follows MONDO:0008092 / OMIM 162830. The OMIM entry rests on the T617N (T640N) family. I also cover germline CSF3R T618I kindreds, which are usually published as "hereditary/familial chronic neutrophilic leukemia (CNL)". They overlap in gene, mechanism and phenotype, and ClinVar lists T618I under hereditary neutrophilia. **T618I data are labelled throughout and should not be merged silently with T617N data.**

**Numbering trap.** Two numbering systems are in use.
- **T617N (legacy) is the same variant as p.Thr640Asn (T640N)**, NM_000760.4:c.1919C>A ([ClinVar 16005](https://www.ncbi.nlm.nih.gov/clinvar/variation/16005/)).
- **T618I is already in current numbering** (c.1853C>T, p.Thr618Ile; [ClinVar 208339](https://www.ncbi.nlm.nih.gov/clinvar/variation/208339/)).
- T617N and T618I are therefore not adjacent residues. Residue 640 lies in the transmembrane helix (628–650). Residue 618 lies in the extracellular juxtamembrane segment ([UniProt Q99062](https://rest.uniprot.org/uniprotkb/Q99062.txt)).

**Evidence limits.**
- The literature consists of a handful of families and case reports. There are no trials, registries or guidelines specific to this disease.
- I read Plo 2009 in large part, plus the 2024 Frontiers case, the 2023 T640I case and the PubMed abstracts cited.
- Items marked † were seen only as search-result extracts, because the publisher or OMIM page blocked access. Check these against the original before curation.
- Quotation marks show exact source wording. Everything else is paraphrase.

---

## 1. Disease Information

**Overview.** UniProt defines the condition as "A form of lifelong, persistent neutrophilia" ([Q99062](https://rest.uniprot.org/uniprotkb/Q99062.txt)). The curated description lists chronic neutrophilia, raised circulating CD34+ cells, increased marrow granulocyte precursors and splenomegaly. Most people have no symptoms ([GARD 17287](https://rarediseases.info.nih.gov/assets/singles/17287.json)).

| Resource | Identifier |
|---|---|
| Mondo | MONDO:0008092 (hereditary neutrophilia) |
| OMIM phenotype / gene | 162830 / 138971 |
| Orphanet | ORPHA:279943 |
| Disease Ontology | DOID:0090120 |
| MeSH | C563010 |
| UMLS / MedGen | C0543669 / 154252 |
| SNOMED CT | 129639005 |
| GARD | 0017287 |
| ICD-10 / ICD-11 | No specific code retrieved |

Sources: [Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0008092), [MedGen](https://ncbi.nlm.nih.gov/medgen/154252), [HGNC](https://rest.genenames.org/fetch/symbol/CSF3R).

- **Synonyms:** "Neutrophilia, hereditary" is the only one recorded by MedGen. The literature also uses "hereditary chronic neutrophilia" (PMID:19620628), "familial CNL" and "hereditary CNL" (PMID:38934467).
- **Data origin:** Aggregated resources, but nearly all of their content traces to one 16-member pedigree (PMID:19620628) and one 1974 family (PMID:4825608).

---

## 2. Etiology

**Causal factor.** The cause is a heterozygous germline activating CSF3R variant. In the index family: "We identify an autosomal mutation in the CSF3R gene in a family with a chronic neutrophilia." (PMID:19620628; human clinical).

**Genetic risk factors**
- An affected parent confers the risk, with 50% transmission per child under autosomal dominant inheritance.
- De novo variants occur. A woman with germline T618I had parents who both tested negative ([Grano 2024](https://www.frontiersin.org/journals/hematology/articles/10.3389/frhem.2024.1508463/full)).
- No modifier gene or susceptibility locus has been established.

**Environmental risk, protective factors and gene–environment interaction.** I found no published evidence for any of these. No protective variant is known. Mutant cells over-respond to G-CSF (PMID:19620628). Infection, inflammation or therapeutic G-CSF might therefore exaggerate counts, but this is **inference, not demonstrated**.

---

## 3. Phenotypes

### Core phenotypes, T617N/T640N family (Plo 2009, PMID:19620628)

| Phenotype | HPO term | Type | Frequency | Notes |
|---|---|---|---|---|
| Neutrophilia | HP:0011897 (Increased total neutrophil count) | Laboratory | 12/12 | Median 16,900/mm³ |
| Leukocytosis | HP:0001974 (Increased total leukocyte count) | Laboratory | 12/12 | Median 21,350/mm³ |
| Splenomegaly | HP:0001744 (Splenomegaly) | Sign | 12/12 in text; see caveat | Severity not graded |
| Granulocytic hyperplasia | HP:0012138 (Granulocytic hyperplasia) | Marrow finding | 2/2 examined | No excess of blasts |
| Raised circulating CD34+ percentage | No HPO term found | Laboratory | Few tested | 3- to 20-fold increase |
| Myelodysplasia | HP:0002863 (Myelodysplasia) | Complication | 1/12 | RAEB-1, patient 15 |

**Curation caveats**
- **Splenomegaly.** The text says 12 of 16 members "presented with a chronic neutrophilia associated with splenomegaly", and HPO annotates [12/12](https://ontology.jax.org/api/network/annotation/OMIM:162830). Table I marks splenomegaly "Yes" for only five people (nos. 2, 4, 7, 15, 16). The other affected members are "NS". The 12/12 figure may be overstated.
- **Count ranges.** The text gives ranges of 14,900–32,800 (WBC) and 11,000–23,700 (neutrophils). Table I includes an apparently affected member with WBC 14,700 and another with neutrophils of 9,700. The medians do reproduce from the table when member 9 (normal counts) is excluded.

**Other blood lines (Table I).** Hemoglobin was 12–14.7 g/dl and platelets 103,000–474,000/mm³ across the table. Anemia is not a baseline feature.

**The one symptomatic patient (patient 15)**
- He had "a unique episode of systemic inflammatory response syndrome that combined fever, tachycardia, dyspnea, pleural and pericardial effusion, hepatosplenomegaly, and weight loss." WBC reached 102,000/mm³.
- Terms, each 1/12 and episodic: HP:0001945 (Fever), HP:0001649 (Tachycardia), HP:0002094 (Dyspnea), HP:0002202 (Pleural effusion), HP:0001698 (Pericardial effusion), HP:0001433 (Hepatosplenomegaly), HP:0001824 (Weight loss).
- Pancytopenia, HP:0001876 (Pancytopenia), came later with the MDS.

### 1974 family (Herring et al., PMID:4825608)†
- A mother and three of her four children had lifelong neutrophilia with morphologically and functionally normal granulocytes, and a benign course.
- Associated findings:
  - hepatosplenomegaly
  - Gaucher-type histiocytes
  - thickened calvaria from widened diploë, HP:0002684 (Thickened calvaria)
  - high leukocyte alkaline phosphatase scores, HP:0008318 (Elevated leukocyte alkaline phosphatase)
  - vitamin B12 and heat-labile serum alkaline phosphatase findings (direction not stated in the extract)
- I found no report that this family was tested for CSF3R. Its extra features should **not** be assumed to be CSF3R-related.

### Germline T618I phenotypes

| Report | Affected | Findings |
|---|---|---|
| Druhan 2016, PMID:27581359 | Child, first germline T618I case | Leukocytosis, splenomegaly, thrombocytopenia; stable for 11 years; untreated (per Grano 2024) |
| Duployez 2019, PMID:31697825 | Man aged 18, sister 9, mother 37 | Leukocytosis and splenomegaly (per Grano 2024) |
| Lance 2024, PMID:38934467 | Four generations, aged 4–53 | No leukemic transformation |
| Grano 2024 | Woman, de novo | Neutrophils 80,000/mm³ at birth; spleen 8.8 cm at 6 months, 21 cm at 14 years, 24 cm at 20 years |
| Pediatric abstract A38 (2023)† | Child of 13 months, and father | Father had lifelong leukocytosis, diagnosed at 33 |

A 2015 meeting abstract† describes a 10-year-old girl with WBC of 24,000–35,000 since birth and about 50% allele frequency in both buccal and blood cells. This is probably the same child as Druhan 2016 (my inference), so do not count her twice.

**Onset, severity and progression.** Onset is congenital or in early childhood. Severity is usually mild for T617N and more variable for T618I. Counts are generally stable.

**Quality of life.** No EQ-5D, SF-36 or other formal data were found. "All affected patients except patient 15 had no clinical symptoms" (PMID:19620628), which implies little daily impact in that family.

---

## 4. Genetic and Molecular Information

**Causal gene.** CSF3R (HGNC:2439; OMIM 138971; NCBI Gene 1441; UniProt Q99062; MANE transcript NM_000760.4) ([HGNC](https://rest.genenames.org/fetch/symbol/CSF3R)).

### Variants

| Variant | ClinVar status | Origin | Effect | Population frequency |
|---|---|---|---|---|
| **c.1919C>A, p.Thr640Asn (T617N)**, rs121918426 | Pathogenic; no assertion criteria (2009); [VCV000016005](https://www.ncbi.nlm.nih.gov/clinvar/variation/16005/) | Germline here; somatic in CNL/aCML and AML | Gain of function, transmembrane | No gnomAD record returned |
| **c.1853C>T, p.Thr618Ile**, rs796065343 | Pathogenic/Likely pathogenic, multiple submitters; [VCV000208339](https://www.ncbi.nlm.nih.gov/clinvar/variation/208339/) | Mostly somatic (CNL); rarely germline | Gain of function, juxtamembrane | No gnomAD record returned |
| c.1919C>T, p.Thr640Ile | Conflicting; [VCV000432324](https://www.ncbi.nlm.nih.gov/clinvar/variation/432324/) | Germline polymorphism | Not shown to cause disease | gnomAD exome 0.041%; African 0.48% ([MyVariant](https://myvariant.info/v1/query?q=clinvar.variant_id:432324&fields=dbsnp.rsid,gnomad_exome,gnomad_genome,clinvar.rcv,cadd.phred)) |

**Interpretation points**
- **T640I is not T640N.** They share a codon and an rsID. In one woman with monoclonal gammopathy, germline T640I was misleading: the neutrophilia was reactive, with serum G-CSF of 18,300 pg/mL (PMID:37601857).
- **Loss-of-function entries.** ClinVar also links hereditary neutrophilia to c.843+2T>C and p.Trp547Ter. These are predicted or shown loss-of-function alleles. Their relevant condition is MONDO:0014865 (autosomal recessive severe congenital neutropenia due to CSF3R deficiency). The neutrophilia label probably reflects shared-gene submission (my inference).
- **Variant type.** Both established causal variants are heterozygous missense. No causal structural variant was found.
- **Somatic context.** T618I was present in 83% (10 of 12) of WHO-defined CNL (PMID:23604229). T617N had previously been seen as an acquired change in 2 of 555 AML patients (cited in PMID:19620628). Germline status therefore must be proven in non-blood tissue.

**Related germline alleles.** Three other germline variants were functionally abnormal in patients with hematologic malignancy: p.Trp547* and p.Ala119Thr (reduced function) and p.Pro784Thr (gain of function) (PMID:33108454). They are not established causes of hereditary neutrophilia.

**Co-occurring variants.** In the Duployez family the mother and sister carried an NRAS frameshift (p.L19Dfs*12, VAF 49%). The Grano patient carried RUNX1 L56S, considered benign ([Grano 2024](https://www.frontiersin.org/journals/hematology/articles/10.3389/frhem.2024.1508463/full)). Neither has a proven modifying effect.

**Chromosomal abnormalities.** No constitutional abnormality is known. Patient 15 acquired del(3q26) in 14 of 20 metaphases at MDS, with about 30% lower EVI1 (MECOM, HGNC:3498) mRNA (PMID:19620628).

**Epigenetics.** No disease-specific data found.

---

## 5. Environmental Information

No toxic, occupational, lifestyle or infectious cause has been reported. This is a monogenic disorder. Environmental causes matter mainly for differential diagnosis.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **A heterozygous germline CSF3R missense variant** alters the receptor near or within the membrane, which **leads to** abnormal receptor pairing.
   - *Branch A, T617N/T640N:* the change in the transmembrane helix energetically favors dimerization. **Computational** evidence: about −81 versus −69 kcal/mol for wild type (PMID:19620628).
   - *Branch B, T618I:* loss of an O-glycosylation site increases dimerization. **In vitro** evidence (PMID:24403076), but disputed (see below).
2. Stabilized dimers **cause** ligand-independent signaling and exaggerated responses to G-CSF. **Demonstrated** in patient CD34+ cells for T617N.
3. The active receptor **results in** phosphorylation of JAK2, STAT3, AKT and ERK without ligand. After G-CSF, phosphorylation of these and STAT5 is stronger and longer. **Demonstrated**; a JAK2 inhibitor blocks it (PMID:19620628).
4. This signaling **drives** two processes:
   - *4a.* Greater proliferation and granulocytic differentiation of progenitors. **Demonstrated** in patient-cell cultures and mouse models.
   - *4b.* Longer neutrophil survival through MCL1. **Demonstrated for T618I only** (PMID:38934467).
5. Together these **lead to** marrow granulocytic hyperplasia and chronic neutrophilia.
6. Expansion and tissue accumulation of granulocytes **result in** splenomegaly. Shown in mice; **inferred** in humans.
7. Rarely, an acquired second hit **leads to** MDS. **Inferred** from one patient with new del(3q26); causality is unproven.

### Detail

- **Pathways:** GO:0038158 (granulocyte colony-stimulating factor signaling pathway); GO:0007259 (cell surface receptor signaling pathway via JAK-STAT); GO:0070371 (ERK1 and ERK2 cascade); GO:0043491 (phosphatidylinositol 3-kinase/protein kinase B signal transduction).
- **Cellular processes:** GO:0030223 (neutrophil differentiation); GO:0030851 (granulocyte differentiation); GO:0033029 (regulation of neutrophil apoptotic process).
- **Protein dysfunction:** gain of function of GO:0004902 (granulocyte colony-stimulating factor receptor activity). Key quote: "This T617N mutation energetically favors dimerization of the granulocyte colony-stimulating factor (G-CSF) receptor" (PMID:19620628).
- **JAK dependence:** "a specific JAK2 inhibitor abrogated constitutive and G-CSF–induced activation" (PMID:19620628; AZD1480 at 1 µM, ex vivo). This is the rationale for ruxolitinib.
- **Ligand not elevated:** serum G-CSF was below detection in the two patients tested (PMID:19620628). This argues for a receptor-intrinsic process.
- **Conflicting evidence on T618I:**
  - One study found "Mutation at these sites prevents O-glycosylation of CSF3R and increases receptor dimerization." (PMID:24403076).
  - A later study found "the T618I CSF3R is indeed glycosylated but undergoes enhanced spontaneous internalization and degradation" (PMID:31848046).
  - The initiating step for T618I is therefore unsettled. Relevant terms: GO:0006493 (protein O-linked glycosylation), GO:0031623 (receptor internalization).
- **Survival mechanism:** "the T618I mutation also confers a survival advantage to neutrophils in an MCL1-dependent manner." (PMID:38934467). The preceding meeting abstract† reported more than 40% less apoptosis at 48 hours. MCL1 is HGNC:6943.
- **Immune involvement:** granulocytes were functionally normal in the 1974 family†. No immunodeficiency or autoimmunity is described.
- **Tissue damage:** none is typical. One inflammatory episode has been reported.
- **Metabolic changes, omics, single-cell, spatial and CRISPR screens:** no disease-specific data found.

**Cell types:** CL:0000037 (hematopoietic stem cell); CL:0000049 (common myeloid progenitor); CL:0000557 (granulocyte monocyte progenitor cell); CL:0000560 (band form neutrophil); CL:0000775 (neutrophil). The assignment to specific progenitor stages is inferred from marrow and CD34+ data.

---

## 7. Anatomical Structures Affected

- **Primary:** UBERON:0002371 (bone marrow), the site of overproduction; UBERON:0000178 (blood).
- **Secondary:** UBERON:0002106 (spleen); UBERON:0002107 (liver) in some patients.
- **Occasional:** pleura, pericardium and skin, in patient 15 only. The skin showed infiltration by mature granulocytes at the MDS stage (PMID:19620628). Skull thickening occurred in the 1974 family only†.
- **Body systems:** hematopoietic and immune.
- **Subcellular:** GO:0005886 (plasma membrane); GO:0009897 (external side of plasma membrane) ([UniProt](https://rest.uniprot.org/uniprotkb/Q99062.txt)).
- **Lateralization:** not applicable.

---

## 8. Temporal Development

- **Onset:** congenital in documented T618I cases. In the T617N family, affected members were aged 8–80 at study; age at first abnormal count was not reported.
- **Pattern:** insidious, and often found on a routine blood count (inferred from the lack of symptoms).
- **Course:** chronic, lifelong and largely stable. The Grano patient shows that splenomegaly can progress over decades. There is no staging system.
- **Remission:** no spontaneous remission reported. Hematologic control on treatment is described in one patient (Section 12).
- **Critical periods:** none established. Patient 15 developed MDS 18 months after his inflammatory episode, so a sudden change in counts deserves prompt reassessment (my inference).

---

## 9. Inheritance and Population

- **Prevalence and incidence:** no reliable figure exists. [GARD](https://rarediseases.info.nih.gov/assets/singles/17287.json) carries estimate fields ("1,000" for the USA; "1 to 8,000" worldwide), but these look like generic rare-disease bands and should not be used as measured prevalence. OMIM† notes one family for the gene association. For context, all CNL has an estimated incidence of "0.1 cases per 1,000,000 people" (PMID:39858009).
- **Inheritance:** HP:0000006 (Autosomal dominant inheritance).
- **Penetrance:** the T617N family showed inheritance "with complete penetrance" (PMID:19620628). In the large T618I family, all living affected members carried the variant and the unaffected members tested did not (PMID:38934467).
- **Expressivity:** variable, from silent neutrophilia to massive splenomegaly or MDS.
- **Anticipation, founder effect:** none reported.
- **Consanguinity:** "There was no evidence of consanguinity in this pedigree." (PMID:19620628). It is not relevant to a dominant disorder.
- **Germline mosaicism:** not documented, but cannot be excluded for unaffected parents of a de novo case.
- **Sex ratio:** equal, 6 males and 6 females (PMID:19620628).
- **Populations:** the T617N family was Caucasian. There are too few families to infer geographic or ethnic patterns.

---

## 10. Diagnostics

### Laboratory and pathology
- **Blood count and smear:** persistent mature neutrophilia. In the T617N family there were ">70% segmented neutrophils or band cells and <10% immature granulocytes." (PMID:19620628).
- **Marrow:** granulocytic hyperplasia without excess blasts, sampled by NCIT:C15193 (Bone Marrow Biopsy).
- **Leukocyte alkaline phosphatase:** high in the 1974 family†. It is also raised in CNL, "in contrast to chronic myeloid leukemia (CML)" (PMID:39858009).
- **Serum G-CSF:** undetectable in two T617N patients. A markedly high level points to a reactive cause (PMID:37601857).
- **Imaging:** ultrasound for spleen size was used in the Grano case.
- **Functional and electrophysiology tests:** not applicable.

### Genetic testing (suggested approach; no guideline exists)
1. Exclude reactive causes and BCR::ABL1.
2. Sequence CSF3R, including codons 618 and 640, by single-gene testing or a myeloid/neutrophil panel. NCIT:C15709 (Genetic Testing).
3. **Confirm germline origin in non-blood tissue.** Published studies used saliva (Grano 2024), mesenchymal stromal cells (PMID:38934467), and nail and hair (PMID:37601857). A VAF near 50% in blood suggests germline origin but does not prove it.
4. Test relatives (cascade testing).
5. Add myeloid co-mutation testing and karyotype if counts change, cytopenias appear or dysplasia is seen.

Exome or genome sequencing should detect these missense variants and is reasonable when panels are negative. Chromosomal microarray, mitochondrial and repeat-expansion tests have no role. FISH and karyotype are for suspected progression. No omics-based test is established.

### Clinical criteria and differential diagnosis
There are no formal criteria for hereditary neutrophilia. **It can satisfy CNL criteria**, so a CNL label alone does not tell clinicians whether disease is inherited or acquired. WHO 2022 requires leukocytes ≥25 × 10⁹/L, neutrophils ≥80%, <10% circulating precursors, no dysplasia, and an activating CSF3R mutation. ICC lowers the leukocyte threshold to ≥13 × 10⁹/L in CSF3R-mutated cases (PMID:38644693).

| Condition | Distinguishing feature |
|---|---|
| MONDO:0019451 (chronic neutrophilic leukemia), sporadic | CSF3R variant confined to blood cells; usually no family history |
| MONDO:0011996 (chronic myeloid leukemia) | BCR::ABL1 present |
| MONDO:0004653 (atypical chronic myeloid leukemia, BCR-ABL1 negative) | Dysgranulopoiesis; ≥10% circulating precursors |
| Plasma-cell-associated neutrophilia | Monoclonal protein; high serum G-CSF; improves with anti-myeloma therapy (PMID:37601857, PMID:42630736) |
| Infection, inflammation, drugs | Transient, with an identifiable trigger |

### Screening
I found no evidence that the condition is part of any newborn or population screening program. A parental or sibling blood count is a simple first cascade step.

---

## 11. Outcome and Prognosis

- **Survival:** no survival rates or life-expectancy data exist for hereditary neutrophilia. Affected T617N carriers were alive at ages up to 80 (PMID:19620628, Table I).
- **Transformation:** 1 of 12 T617N carriers developed MDS. In the largest T618I family, "none of whom have transformed to acute leukemia" (PMID:38934467).
- **Do not apply sporadic CNL figures.** Sporadic CNL has overall survival of 15–31 months and leukemic transformation of about 10–25% (PMID:38644693). The inherited form appears far milder.
- **Why the course may differ:** sporadic CNL often carries additional mutations. Isolated germline CSF3R activation may be insufficient for transformation. This is a plausible interpretation, not proven.
- **Unresolved risk:** the original authors wrote that "more investigations are necessary to know if CSF3RT617N mutation predisposes to malignant myeloid hemopathies." (PMID:19620628). Lifetime risk remains unquantified.
- **Complications:** progressive splenomegaly, a rare hyperinflammatory episode, and rare MDS.
- **Prognostic markers:** none validated. The Mayo CNL score (platelets <160, leukocytes >60, ASXL1 mutation; PMID:38644693) was developed for CNL, not for inherited disease.

---

## 12. Treatment

No drug is approved for, or trialled in, hereditary neutrophilia specifically. Evidence comes from single patients and from sporadic CNL.

| Treatment | NCIT / CHEBI | Evidence |
|---|---|---|
| Observation | NCIT:C15722 (Patient Observation) | Untreated relatives in the T618I families and the untreated Druhan child remained stable (per Grano 2024) |
| Ruxolitinib (JAK1/2 inhibitor) | NCIT:C77888 (Ruxolitinib); CHEBI:66919 (ruxolitinib) | Germline: case-level only. The Lance proband's leukocytes improved to 43.0 × 10⁹/L†. Sporadic: see below |
| Ruxolitinib plus pegylated interferon | Interferon type not specified | One germline T618I patient: "normalization of both neutrophil and platelet counts after 6 weeks of treatment", sustained about 8 years (Grano 2024) |
| Hydroxyurea | NCIT:C560 (Hydroxyurea); CHEBI:44423 (hydroxyurea) | Used in two germline cases; effect in CNL is usually transient (PMID:39858009) |
| Imatinib | NCIT:C62035 (Imatinib); CHEBI:45783 (imatinib) | Given to the Lance proband before ruxolitinib; no supporting rationale found |
| Splenectomy | NCIT:C15328 (Splenectomy) | Done in two patients; neutrophils and platelets rose afterward in the Grano patient |
| Allogeneic transplant | NCIT:C46089 (Allogeneic Hematopoietic Stem Cell Transplantation) | The only curative option in CNL (PMID:39858009). Offered to and declined by the Grano patient |

**Sporadic CNL/aCML trial data (NCT02092324, PMID:31880950).** This phase II trial enrolled 44 patients (21 CNL, 23 aCML).
- Overall response was 35%. There were 11 partial and 4 complete responses, and all complete responses were in CNL.
- Grade ≥3 anemia occurred in 34% and thrombocytopenia in 14%.
- "Patients with a diagnosis of CNL and/or harboring CSF3R-T618I were most likely to respond."

**Genotype-guided rationale.** T640N cells are JAK-inhibitor sensitive "to a similar degree as cells transformed by CSF3R T618I" (PMID:26475333; in vitro). I found no report of a germline T617N patient treated with ruxolitinib.

**Suggested strategy (my synthesis, not a guideline)**
1. Observe asymptomatic carriers.
2. Consider JAK inhibition for symptomatic splenomegaly or marked, progressive counts.
3. Avoid splenectomy where possible.
4. Reserve transplant for transformation or clonal progression. If a relative is the donor, **test them for the family variant first**.

**Gene, RNA, cell-engineering and immune therapies:** none found. MCL1 inhibition is a theoretical target only. No CPIC-type pharmacogenomic guidance was identified, and rehabilitation is not applicable.

---

## 13. Prevention

- **Primary:** none; the disease is genetic. Reproductive options can be discussed, although I found no published use of prenatal or preimplantation testing for this disorder.
- **Secondary:** cascade testing of relatives, which can prevent repeated investigation for infection or leukemia.
- **Tertiary:** periodic blood counts and spleen assessment, with marrow and molecular review if counts change. No evidence-based interval exists.
- **Counseling:** NCIT:C15240 (Genetic Counseling). Cover the 50% transmission risk, the usually benign course, uncertain MDS risk, and de novo occurrence.
- **Avoidable harm:** therapeutic G-CSF should be used cautiously, given the receptor's hypersensitivity (inference).
- **Immunization, lifestyle, prophylaxis and public health measures:** no disease-specific recommendations found.

---

## 14. Other Species / Natural Disease

- **Natural disease:** an [OMIA](https://www.omia.org/results/?search_type=advanced&gene_symbol=CSF3R) search for CSF3R returned "No phene records found." No breed predisposition is known.
- **Orthologs:** mouse *Csf3r* (MGI:1339755), NCBITaxon:10090 (Mus musculus); rat (RGD:1309114); zebrafish *csf3r*. NCBI Gene IDs for the orthologs were not retrieved.
- **Conservation:** zebrafish engineered with truncated receptors overproduce neutrophils, supporting conserved control of granulopoiesis (PMID:36703974).
- **Transmission:** not infectious; no zoonotic potential.

---

## 15. Model Organisms

| Model | Findings | Fidelity and limits |
|---|---|---|
| **Mouse marrow transplant, T617N** (PMID:19620628) | At 5 weeks: Gr-1+ blood granulocytes 33% vs 15% (wild-type receptor); spleen 31% vs 6%. "All CSF3RT617N mice developed splenomegaly." | Closest match to the human disease. Four mice per group; retroviral expression, not germline |
| **Patient-cell xenograft, NOG mice** (PMID:19620628) | Myeloid predominance at week 15 | Donor was patient 15, who later developed MDS, so may not represent typical carriers |
| **Mouse marrow transplant, T618I** (PMID:24081659) | Uniformly fatal; granulocytes infiltrate spleen and liver; ruxolitinib lowers WBC and spleen weight | Much more severe than inherited human disease |
| **Mouse transplant and cell transformation, T640N** (PMID:26475333) | Oncogenic; JAK-inhibitor sensitive | Models somatic cancer rather than germline disease |
| **T618I with Shb knockout** (PMID:29792386) | Faster leukemia development | Candidate modifier in mice only |
| **Zebrafish csf3r truncations** (PMID:36703974) | Raised embryonic neutrophils; no overt leukemia | Models truncation variants, not T617N or T618I |
| **Patient CD34+ cultures** (PMID:19620628) | Constitutive JAK2, STAT3, AKT and ERK phosphorylation | Only two patients studied |

**Database caution.** [MGI](https://www.informatics.jax.org/disease/OMIM:162830) lists *Csf3r*<sup>tm1Eur</sup> as a model for this disease. That allele carries a nonsense mutation at codon 715 "equivalent to that identified in humans with severe chronic neutropenia (SCN)" ([allele page](https://www.informatics.jax.org/allele/MGI:2156882)). It is not a variant-matched model.

**Gap.** I found no germline knock-in animal carrying T617N/T640N or T618I at physiological expression. Such a model would best test why inherited disease is milder than transplant models suggest.

---

## Key uncertainties for curators

1. **Disease boundary.** Whether germline T618I "familial CNL" belongs under MONDO:0008092 is a classification choice. Tag evidence by variant.
2. **Splenomegaly frequency.** The 12/12 figure is not fully supported by Table I.
3. **1974 family.** Its CSF3R status is unknown to me, so its skeletal and histiocyte findings need separate attribution.
4. **MDS risk.** One case in 12 is too few to estimate risk.
5. **T618I mechanism.** The glycosylation findings conflict.

---

## Principal references

| PMID | Citation | Evidence type |
|---|---|---|
| 19620628 | Plo I et al. J Exp Med 2009;206:1701–7 ([full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC2722170)) | Human, in vitro, mouse, computational |
| 4825608 | Herring WB et al. Am J Med 1974;56:729–34 ([PubMed](https://pubmed.ncbi.nlm.nih.gov/4825608/))† | Human |
| 38934467 | Lance A et al. Am J Hematol 2024;99:1877–86 ([PubMed](https://pubmed.ncbi.nlm.nih.gov/38934467/)); [2021 meeting abstract](https://ashpublications.org/blood/article/138/Supplement%201/3594/479752/Hereditary-Chronic-Neutrophilic-Leukemia-in-a-Four)† | Human, in vitro |
| 31697825 | Duployez N et al. Blood 2019;134:2414–6 ([link](https://ashpublications.org/blood/article/134/26/2414/422691/Inherited-transmission-of-the-CSF3R-T618I)); details taken from Grano 2024 | Human |
| 27581359 | Druhan LJ et al. Blood 2016;128:2097–9 ([link](https://ashpublications.org/blood/article/128/16/2097/35599/Chronic-neutrophilic-leukemia-in-a-child-with-a)); details taken from Grano 2024; [2015 meeting abstract](https://ashpublications.org/blood/article/126/23/1623/134903/Congenital-Neutrophilia-Arising-from-a-T618I)† | Human |
| Not retrieved | Grano S et al. Front Hematol, 12 Dec 2024 ([10.3389/frhem.2024.1508463](https://www.frontiersin.org/journals/hematology/articles/10.3389/frhem.2024.1508463/full)) | Human |
| Not retrieved | Abstract A38, Blood Cancer Discov 2023 ([link](https://aacrjournals.org/bloodcancerdiscov/article/4/3_Supplement/A38/725956/Abstract-A38-Pediatric-Germline-CSF3R-T618I))† | Human |
| 37601857 | Willekens C et al. EJHaem 2023;4:823–6 ([PMC10435719](https://pmc.ncbi.nlm.nih.gov/articles/PMC10435719/)) | Human |
| 42630736 | Larin É et al. Case Rep Hematol 2026;7405586 | Human |
| 33108454 | Trottier AM et al. Blood Adv 2020;4:5269–84 | Human, in vitro |
| 23604229 | Pardanani A et al. Leukemia 2013;27:1870–3 | Human |
| 24403076 | Maxson JE et al. J Biol Chem 2014;289:5820–7 | In vitro |
| 31848046 | Price A et al. Biochem Biophys Res Commun 2020;523:208–13 | In vitro |
| 26475333 | Maxson JE et al. Clin Cancer Res 2016;22:757–64 | In vitro, mouse |
| 24081659 | Fleischman AG et al. Blood 2013;122:3628–31 | Mouse |
| 29792386 | Jamalpour M et al. Tumour Biol 2018;40(4) | Mouse |
| 36703974 | Bulleeraz V et al. Front Immunol 2023;13:1095453 ([link](https://www.frontiersin.org/articles/10.3389/fimmu.2022.1095453/full)) | Zebrafish |
| 31880950 | Dao KT et al. J Clin Oncol 2020;38:1006–18 ([PubMed](https://pubmed.ncbi.nlm.nih.gov/31880950/)) | Human trial |
| 38644693 | Szuber N et al. Am J Hematol 2024;99:1360–87 | Review |
| 39858009 | Elbaz Younes I et al. Cancers 2025;17:227 ([link](https://www.mdpi.com/2072-6694/17/2/227)) | Review |

Other relevant reviews: PMID:25189721 (2014), which states "Hereditary neutrophilia has been described in one family with an activating germline mutation in CSF3R."; PMID:39643989 (2024); PMID:41154433 (2025).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 16 |
| Quoted claims found in source | 13 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 25 |
| On topic | 12 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

2 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:19620628`: "hereditary chronic neutrophilia"
  - Text part not found as substring: 'hereditary chronic neutrophilia'
- `PMID:39858009` *(abstract only)*: "0.1 cases per 1,000,000 people"
  - Text part not found as substring: '0.1 cases per 1,000,000 people' (note: only abstract available for PMID:39858009, full text may contain this excerpt)
- `PMID:39858009` *(abstract only)*: "in contrast to chronic myeloid leukemia (CML)"
  - Text part not found as substring: 'in contrast to chronic myeloid leukemia (CML)' (note: only abstract available for PMID:39858009, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 64 |
| Resolved | 55 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 49 |
| Terms named correctly | 49 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MGI:1339755` - called "Csf3r", "Orthologs:** mouse *Csf3r"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:279943` (1 mention), reported as "Orphanet"
- `DOID:0090120` (1 mention), reported as "Disease Ontology"
- `OMIM:162830` (4 mentions)
- `MGI:1339755` (1 mention), reported as "Csf3r", "Orthologs:** mouse *Csf3r"
- `RGD:1309114` (1 mention)
- `MGI:2156882` (2 mentions)

55 of 64 terms resolved to a current term; the rest could not be looked up either way.