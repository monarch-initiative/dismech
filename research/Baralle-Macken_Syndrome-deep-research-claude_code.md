---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-23T16:25:43.448004'
end_time: '2026-12-23T16:33:10.742464'
duration_seconds: 447.29
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Baralle-Macken Syndrome
  mondo_id: MONDO:0031002
  category: Mendelian
  causal_genes: COPB1
  omim_id: OMIM:619255
  synonyms: BARMACS; intellectual disability-early-onset cataract-microcephaly syndrome;
    neurodevelopmental disorder with cataracts and variable microcephaly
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
  web_search_requests: 6
  num_turns: 21
  total_cost_usd: 1.7990999749999999
  session_id: d8ae718d-ff7a-404f-9758-96916cb6717b
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 257
  retrieval_calls: 255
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
citation_count: 32
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 10
  relevance_assessed: 18
  on_topic: 9
  validator_version: 0.8.0
term_validation:
  total_terms: 98
  verified: 91
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 83
  labels_matching: 83
  not_configured: 2
  not_configured_terms:
  - OMIM:619255
  - MGI:1917599
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Baralle-Macken Syndrome
- **MONDO ID:** MONDO:0031002 (if available)
- **Causal gene(s):** COPB1
- **OMIM:** OMIM:619255
- **Synonyms:** BARMACS; intellectual disability-early-onset cataract-microcephaly syndrome; neurodevelopmental disorder with cataracts and variable microcephaly
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Baralle-Macken Syndrome** covering all of the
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

Shell network access isn't permitted here, so I'll read the pages with the web-fetch reader.

# Baralle-Macken Syndrome (MONDO:0031002): Disease Characteristics Report

**Scope and access**
- Research followed MONDO:0031002, OMIM:619255 and causal gene *COPB1*. The evidence base is three clinical papers: Macken 2021, Khalid 2025 and Alroqi 2026.
- Macken 2021 was read through the Europe PMC full-text XML. The Methods, abstract and much of the Results came back as text. The variant-prediction, modelling, cell-assay and Discussion sections came back mainly as machine-extracted summaries. Items marked † rest on those summaries and should be checked against the paper before curation.
- Khalid 2025 was available as an abstract only.
- The OMIM and Orphanet pages blocked automated access. Their content is cited only through MONDO, HPO annotations, UniProt or GenCC.

## Key points

- Baralle-Macken syndrome (BARMACS) is an ultra-rare autosomal recessive neurodevelopmental disorder caused by biallelic variants in ***COPB1*** (HGNC:2231), which encodes the β subunit (β-COP) of the COPI coat.
- The published literature describes **eight patients from three families** (Roma/Polish, Saudi and Pakistani) and **three homozygous variants** ([Alroqi 2026, PMID:41676145](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2026.1752685/full); [Khalid 2025, PMID:40396222](https://pubmed.ncbi.nlm.nih.gov/40396222/)).
- The core features are severe intellectual disability, early-onset cataract and variable microcephaly. Spasticity with combined immunodeficiency (Saudi family) and an obesity/insulin-resistance phenotype (Roma family) have each been reported in one family.
- Gene–disease validity is still modest. GenCC lists it as **Limited** (G2P, Labcorp) and **Supportive** (Orphanet) ([GenCC](https://thegencc.org/genes/HGNC:2231)). ClinGen has not curated it ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:2231)).
- No disease-specific treatment exists. The most actionable points are cataract care and early immune evaluation.

---

## 1. Disease Information

**Overview.** MONDO defines the disease as "A syndromic disease caused by a variation in the COPB1 gene, characterized by severe intellectual disability, global developmental delay with absent or limited speech, inability or difficulty to walk, early-onset cataract, and variable microcephaly." It adds that dysmorphism, hypotonia, spasticity, metabolic abnormalities and immunodeficiency with lymphopenia may occur ([MONDO via OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0031002)). The original authors wrote: "We present a new recessive coatopathy typified by severe developmental delay and cataracts and variable microcephaly." ([Macken 2021, PMID:33632302](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7908744/)).

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0031002 (Baralle-Macken syndrome) |
| OMIM (phenotype / gene) | 619255 / 600959 |
| Orphanet | 633035 |
| MedGen / UMLS | 1778777 / C5543241 |
| ICD-10, ICD-11, MeSH | No disease-specific code retrieved |

Sources: [MONDO](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0031002) and [HGNC](https://rest.genenames.org/fetch/symbol/COPB1).

**Synonyms:** BARMACS; intellectual disability-early-onset cataract-microcephaly syndrome; neurodevelopmental disorder with cataracts and variable microcephaly (MONDO, as above).

**Source of information:** Individual patients in published family reports, plus disease-level databases that largely restate those reports. No registry or EHR cohort was found.

## 2. Etiology

- **Cause:** Germline biallelic *COPB1* variants. All reported patients are homozygous.
- **Genetic risk factor:** Parental relatedness.
  - The Saudi family was recruited from "consanguineous Saudi populations" (PMID:33632302), and the Pakistani siblings came from a consanguineous family (PMID:40396222).
  - Alroqi 2026 describes all three families as consanguineous. The Macken text I read did not state this for the Roma family.
- **Modifier genes:** None established. Macken et al. noted that immunodeficiency and spasticity in the Saudi family "may be due to an as yet unidentified second variant"†. Later repeat genome sequencing in Saudi siblings with the same variant found "No additional relevant variants" (PMID:41676145).
- **Environmental risk factors, protective factors and gene–environment interactions:** No evidence found.

## 3. Phenotypes

Frequencies are from the HPO annotations of the original six patients ([HPO, OMIM:619255](https://ontology.jax.org/api/network/annotation/OMIM:619255); PMID:33632302). That dataset lists infantile onset, HP:0003593 (Infantile onset), in 6/6.

### Neurodevelopmental and neurological

| Phenotype | HPO term | Frequency | Notes |
|---|---|---|---|
| Severe intellectual disability | HP:0010864 (Severe intellectual disability) | 6/6 | Lifelong |
| Delayed walking | HP:0031936 (Delayed ability to walk) | 6/6 | Roma sisters walked at about 4 and 5 years† |
| Inability to walk | HP:0002540 (Inability to walk) | 4/6 | All in the Saudi family |
| Speech delay | HP:0000750 (Delayed speech and language development) | 5/6 | |
| Absent speech | HP:0001344 (Absent speech) | 2/6 | Macken Table 1 (as summarized) suggests three patients without speech† |
| Neonatal hypotonia | HP:0001319 (Neonatal hypotonia) | 2/2 assessed | Neonatal data were unavailable for the Saudi family |
| Spasticity | HP:0001257 (Spasticity) | 4/6 | Later progression to quadriplegia in Saudi siblings |
| Focal seizures | HP:0007359 (Focal-onset seizure) | 1/6; 37% of 8 | Onset at 14 years, controlled on levetiracetam† |
| Dystonia | HP:0001332 (Dystonia) | 1/6 | |
| Migraine | HP:0002076 (Migraine) | 1/6 | |
| Brain atrophy | HP:0002283 (Global brain atrophy) | 1/6 | "Mild generalised atrophy" |

The 37% seizure figure is from Alroqi 2026, which also gives spasticity in 50% of the eight patients.

### Head, eye and dysmorphism

| Phenotype | HPO term | Frequency | Notes |
|---|---|---|---|
| Microcephaly | HP:0000252 (Microcephaly) | 5/6 | Head circumference ranged from −0.2 to −7.9 SD |
| Cataract | HP:0000518 (Cataract) | 6/6 | Roma sisters: found at 7 and 13 years; the older sister's was nuclear sclerotic with dense amblyopia and squint |
| Upslanted palpebral fissures | HP:0000582 (Upslanted palpebral fissure) | 2/2 assessed | |
| High, narrow palate | HP:0002705 (High, narrow palate) | 2/2 assessed | |
| Tapered fingers | HP:0001182 (Tapered finger) | 2/2 assessed | |

Additional ocular terms for the older Roma sister: HP:0100018 (Nuclear cataract), HP:0000646 (Amblyopia), HP:0000486 (Strabismus).

**Conflict in the literature:** Alroqi 2026 states that microcephaly is "present in all reported patients". The original data show one patient (IV8) at −0.2 SD, which is not microcephaly. The original per-patient figures are preferable for curation.

### Metabolic, skin, skeletal and other

| Phenotype | HPO term | Frequency |
|---|---|---|
| Obesity | HP:0001513 (Obesity) | 2/6 |
| Acanthosis nigricans | HP:0000956 (Acanthosis nigricans) | 2/6 |
| Hirsutism | HP:0001007 (Hirsutism) | 2/6 |
| Insulin resistance | HP:0000855 (Insulin resistance) | Reported in one Roma sister (IV3) |
| Striae | HP:0001065 (Striae distensae) | 2/6 |
| Kyphosis | HP:0002808 (Kyphosis) | 2/6 |
| Urinary incontinence | HP:0000020 (Urinary incontinence) | 2/6 |
| Pes planus | HP:0001763 (Pes planus) | 1/6 |
| Café-au-lait spot | HP:0000957 (Cafe-au-lait spot) | 1/6 |

- Macken et al. describe the Roma sisters as having "developed a metabolic syndrome with obesity, hirsutism and insulin resistance or diabetes", from late childhood. Lipid, HbA1c and liver values were not found in the text I read.
- Kyphoscoliosis, HP:0002751 (Kyphoscoliosis), was noted in three of the eight patients (PMID:41676145).

### Immunological

The original paper reported "severe lymphopenia being present in all four patients" in the Saudi family. They "failed to mount antibody responses to any specific antigens tested", and immunoglobulin levels were "normal overall" (PMID:33632302). Alroqi 2026 gives detail on three Saudi sisters, before immunoglobulin therapy:

| Measure | Normal | P1 | P2 | P3 |
|---|---|---|---|---|
| CD3+ T cells/µL | 1070–2166 | 44 | 141 | 222 |
| CD4+ T cells/µL | 559–1179 | 29 | 72 | 63 |
| CD8+ T cells/µL | 337–893 | 14 | 60 | 150 |
| CD19+ B cells/µL | 100–360 | 33 | 43 | 94 |
| NK cells/µL | 84–440 | 19 | 45 | 79 |
| IgG (g/L) | 6.0–16.0 | 9.94 | 9.77 | 8.50 |
| Tetanus antibody | >0.15 | 0.0 | 0.07 | 0.04 |
| Polio antibody titre | ≥1:8 | 0.0 | 0.0 | 0.0 |

- **Other findings:** Naive T cells and memory B cells were reduced. T-cell proliferation, cytokine secretion and regulatory T-cell frequency were normal.
- **Infections:** "All patients experienced recurrent infections beginning in early childhood." They were mainly viral and cutaneous fungal, with intermittent CMV/EBV viraemia.
- **Caution:** The abstract reports neutropenia, but I found no neutrophil counts in the text or table I read.
- **HPO terms:** HP:0005387 (Combined immunodeficiency), HP:0005403 (Decreased total T cell count), HP:0001888 (Decreased total lymphocyte count), HP:0001875 (Decreased total neutrophil count), HP:0030374 (Decreased memory B cell proportion), HP:0032126 (Decreased unswitched memory B cell proportion), HP:0032140 (Decreased specific antibody response to vaccination), HP:0002719 (Recurrent infections), HP:0004429 (Recurrent viral infections), HP:0002841 (Recurrent fungal infections).

**Likely patient overlap.** The three sisters in Alroqi 2026 share the variant and nationality of Macken's Saudi family, and the paper cites Macken for their clinical course. It does not state outright that they are the same people. I infer they are a follow-up of that family, so they should not be counted as new patients.

**Pakistani brothers.** The abstract gives no individual phenotype data.

**Quality of life.** No instrument-based data exist. The main burdens reported are non-ambulation, inability to self-care, limited or no speech, incontinence and recurrent admissions.

## 4. Genetic and Molecular Information

**Gene.** *COPB1*, HGNC:2231 (COPB1), is at 11p15.2. Other identifiers are NCBI Gene 1315, UniProt P53618 and MANE transcript NM_001144061.2 ([HGNC](https://rest.genenames.org/fetch/symbol/COPB1)). The protein has 953 amino acids ([UniProt](https://rest.uniprot.org/uniprotkb/P53618.txt)).

**Constraint.** The gene is highly intolerant of loss of function: pLI ≈1.0, observed/expected LoF 0.19 (upper bound 0.28), missense Z 2.8 ([gnomAD](https://gnomad.broadinstitute.org/gene/ENSG00000129083)).

### Reported disease variants (all germline, homozygous)

| Variant | Type | Family | gnomAD | ClinVar | Functional evidence |
|---|---|---|---|---|---|
| c.957+1G>T | Splice donor | Roma/Polish, 2 sisters | Absent† | [996016](https://www.ncbi.nlm.nih.gov/clinvar/variation/996016/): Pathogenic/Likely pathogenic, no assertion criteria | RT-PCR; *Xenopus* model |
| c.1651T>G, p.Phe551Val | Missense, exon 14 | Saudi, 4 sisters/relatives | Absent† | [996037](https://www.ncbi.nlm.nih.gov/clinvar/variation/996037/): Pathogenic, single submitter | Mislocalized in cells |
| c.2693G>T, p.Arg898Leu | Missense | Pakistani, 2 brothers | Not in abstract | Not found in the search | None; inferred from conservation |

Sources: PMID:33632302 and PMID:40396222.

- **c.957+1G>T:** This gives "two aberrant transcripts". One skips exon 8, a 108-bp in-frame loss of 36 amino acids. The other loses one base (c.958G) and creates a frameshift with an early stop codon. A figure legend in the paper says 12 amino acids, but 108 bp corresponds to 36.
- **p.Phe551Val:** In-silico tools predict damage (CADD 32)†. The residue lies in the trunk domain, away from the ARF1-binding site†.
- **Functional class:** The authors hypothesise "both the missense and splice variants are hypomorphs which retain some functionality" and suggest null alleles "may be embryonically lethal in mammals"†.

**Other ClinVar entries linked to BARMACS** ([ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/?term=%22Baralle-Macken%22)):
- c.-57-2A>G: conflicting classifications (gnomAD 0.00043)
- p.Met16Val, p.Val789Ile and p.Ser410Arg: uncertain significance

**Chromosomal findings.** A familial 12;13 translocation was present in the Roma sisters, balanced in one and unbalanced in the other. One sister also had homozygous *GJB2* c.71G>A, which explains her deafness†. Neither should be annotated as part of BARMACS.

**Epigenetic information and somatic variants:** No disease-relevant data found.

## 5. Environmental Information

No environmental, lifestyle or infectious cause is reported. Infections in the Saudi sisters are a consequence of the disease, not a trigger.

## 6. Mechanism and Pathophysiology

### Causal chain

1. Biallelic hypomorphic *COPB1* variants **lead to** abnormal β-COP. *Demonstrated* at RNA level for the splice variant; *inferred* for p.Arg898Leu.
2. Abnormal β-COP **results in** impaired COPI recycling from Golgi to ER. *Demonstrated in cultured cells* for p.Phe551Val: "defective Golgi to ER recycling of this mutant β-COP, with the mutant protein being retarded in the Golgi" (PMID:33632302).
3. Impaired recycling **leads to** ER stress and disturbed secretion. *Inferred for patients*, but shown in COPB1-depleted cells (below). Alroqi et al. state: "we did not perform direct experimental assessment of ER stress in patients with COPB1 deficiency."
4. The mechanism then **branches by tissue**:
   - **4a. Developing brain:** defective trafficking **results in** reduced brain growth, **causing** microcephaly and intellectual disability. *Demonstrated at organism level in Xenopus*; the cellular step is unknown.
   - **4b. Lens:** COPI dysfunction **causes** cataract. *Reproduced in Xenopus*, but the authors state "The pathogenesis of this phenotype is unclear."†
   - **4c. Lymphocytes:** high secretory demand is proposed to **lead to** poor lymphocyte development and antibody production, **causing** recurrent infection. *Hypothesis.* It is supported by the related COPG1 disorder.
   - **4d. Metabolic tissue:** COPI loss may **contribute to** obesity and insulin resistance. *Speculative*, based on one family and cell-line lipid data.

### Supporting detail

- **Normal function.** The coatomer binds dilysine motifs and is required for budding from Golgi membranes and for retrograde Golgi-to-ER transport. It also has roles in lipid droplets and autophagy ([UniProt P53618](https://rest.uniprot.org/uniprotkb/P53618.txt)).
- **Stress response and autophagy (in vitro).** In WI-38 fibroblasts, "silencing COPI constituents COPA, COPB1, COPB2, or COPD induced ATF4 production", with disrupted autophagy and "all hallmarks of impaired Golgi-to-endoplasmic reticulum transport" (Mazan-Mamczarz 2026, [PMID:42490423](https://pubmed.ncbi.nlm.nih.gov/42490423/)).
- **ER stress and ferroptosis (mouse and in vitro).** "COPB1 deficiency induces ferroptosis and endoplasmic reticulum stress in cells", through an ATF6–SLC7A11 route in osteoblasts (Wang 2025, [PMID:40206560](https://pubmed.ncbi.nlm.nih.gov/40206560/)). Osteoporosis is not an established BARMACS feature.
- **Lipid metabolism (in vitro).** "Silencing of COPA, COPB1, COPB2, ARCN1, COPG1, and COPZ1 in Huh-7 cells resulted in decreased uptake of LDL" (Panteloglou 2026, [PMID:42667864](https://pubmed.ncbi.nlm.nih.gov/42667864/)).
- **Neuronal RNA transport (in vitro).** "Efficient transport of kor mRNA into the side chamber requires Copb1" in sensory neurons (Bi 2007, [PMID:17698811](https://pubmed.ncbi.nlm.nih.gov/17698811/)). Relevance to BARMACS is untested.
- **Immune parallel.** In COPG1 deficiency, "The mutation disrupts COPI binding to the KDEL receptor", and "Homozygous Copg1K652E mice had increased ER stress in activated T and B cells" (Bainter 2021, [PMID:33529166](https://pubmed.ncbi.nlm.nih.gov/33529166/)).
- **STING/interferon.** COPA syndrome involves "a defect in COPI transport" that "causes ligand-independent activation of STING" (Deng 2020, [PMID:32725126](https://pubmed.ncbi.nlm.nih.gov/32725126/)). I found no interferon testing in BARMACS patients.
- **Molecular profiling.** No patient transcriptomic, proteomic, metabolomic, single-cell or spatial dataset was found.

### Suggested terms

- **GO processes:** GO:0006890 (retrograde vesicle-mediated transport, Golgi to endoplasmic reticulum), GO:0006891 (intra-Golgi vesicle-mediated transport), GO:0007030 (Golgi organization), GO:0034976 (response to endoplasmic reticulum stress), GO:0030968 (endoplasmic reticulum unfolded protein response), GO:0006914 (autophagy), GO:0007420 (brain development), GO:0002088 (lens development in camera-type eye), GO:0030098 (lymphocyte differentiation)
- **Cell types with patient evidence:** CL:0000084 (T cell), CL:0000624 (CD4-positive, alpha-beta T cell), CL:0000898 (naive T cell), CL:0000787 (memory B cell), CL:0000775 (neutrophil)
- **Cell types inferred only:** CL:0000540 (neuron), CL:0011020 (neural progenitor cell), CL:0011004 (lens fiber cell), CL:0000786 (plasma cell)

## 7. Anatomical Structures Affected

| Level | Structure | Basis |
|---|---|---|
| Primary organ | UBERON:0000955 (brain) | Intellectual disability, microcephaly, mild atrophy in one patient |
| Primary organ | UBERON:0000965 (lens of camera-type eye) | Cataract in all original patients |
| Body system | UBERON:0001017 (central nervous system) | Spasticity, seizures, dystonia |
| Body system | UBERON:0002405 (immune system) | Saudi family |
| Secondary | UBERON:0001130 (vertebral column) | Kyphosis or kyphoscoliosis |
| Secondary | UBERON:0001013 (adipose tissue) | Obesity, Roma family |
| Subcellular | GO:0005794 (Golgi apparatus), GO:0030126 (COPI vesicle coat) | Mutant protein localization |
| Subcellular | GO:0005783 (endoplasmic reticulum), GO:0005793 (endoplasmic reticulum-Golgi intermediate compartment) | Inferred |

**Lateralization.** One Roma sister had bilateral cataracts. The other had a left-sided cataract (PMID:33632302).

## 8. Temporal Development

- **Onset:** Infancy, with low tone and delayed milestones. One child came to attention at 8 months "as she was not sitting or smiling."
- **Cataract:** Recorded at 7 and 13 years in the Roma sisters. Ages were not given for the Saudi family.
- **Late childhood and adolescence:** Weight gain, acanthosis and hirsutism (Roma sisters), and focal seizures at 14 years (one sister).
- **Course:** Chronic and lifelong. Saudi siblings showed progressive motor decline, with spasticity and quadriplegia, "becoming wheelchair-bound" (PMID:41676145).
- **Staging, remission and critical periods:** No formal data. The amblyopia seen with late-detected cataract suggests that early eye examination matters. This is my inference.

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Prevalence and incidence:** No estimate retrieved. Eight patients had been published by January 2026.
- **Penetrance:** Not formally studied. Carrier parents and siblings in the Roma family are not reported as affected†.
- **Expressivity:** Variable, both within families (head size −0.2 to −7.9 SD in one family) and between them.
- **Sex:** Six females and two males. The first six were all female. The Pakistani report "represents the first documented case involving affected males". With so few patients, no sex bias can be inferred.
- **Founder effects, carrier frequency, anticipation, germline mosaicism:** No data found.
- **Age range:** The oldest patient documented is 24 years.

## 10. Diagnostics

**No formal diagnostic criteria exist.** A reasonable trigger for testing is severe developmental delay with cataract, especially with microcephaly, spasticity or lymphopenia.

- **Genetic testing**
  - Exome or genome sequencing is the best-supported approach. Macken et al. identified both families by "Whole exome or genome sequencing". Terms: NCIT:C101295 (Whole Exome Sequencing), NCIT:C101294 (Whole Genome Sequencing).
  - *COPB1* is **Amber** on the Genomics England cataract, severe microcephaly and intellectual disability panels, and **Red** on DDG2P ([PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/COPB1/)). Amber genes may be omitted from routine panel reports, so a negative panel does not exclude the diagnosis.
  - RNA analysis helps interpret splice variants, as in the Roma family.
  - Microarray does not detect the known sequence variants. It was normal in the one Saudi patient tested†.
- **Immunology:** Lymphocyte subsets and vaccine antibody responses. Total IgG alone is misleading, because it was normal despite absent specific antibodies.
- **Ophthalmology:** Slit-lamp examination at diagnosis and during follow-up (inferred from the reported timing).
- **Imaging and EEG:** Non-specific. Findings ranged from normal to mild generalised atrophy. One patient with seizures had a normal interictal EEG†.
- **Metabolic screening:** Weight, glucose and insulin resistance, based on the Roma sisters.
- **Biomarkers and omics diagnostics:** None validated.

### Differential diagnosis

| Condition | Gene | Distinguishing features | Source |
|---|---|---|---|
| MONDO:0054716 (microcephaly 19, primary, autosomal recessive) | *COPB2*, HGNC:2232 (COPB2) | Microcephaly, seizures and spasticity; cataract not mentioned in the case abstract | [PMID:37734708](https://pubmed.ncbi.nlm.nih.gov/37734708/) |
| COPB2-related osteoporosis with developmental delay | *COPB2* | "osteoporosis, fractures, and developmental delay of variable severity" | [PMID:34450031](https://pubmed.ncbi.nlm.nih.gov/34450031/) |
| MONDO:0014948 (short stature-micrognathia syndrome) | *ARCN1*, HGNC:649 (ARCN1) | Micrognathia and short stature in all; cataract is a rarer feature | [PMID:35300924](https://pubmed.ncbi.nlm.nih.gov/35300924/) |
| MONDO:0800136 (non-severe combined immunodeficiency due to COPG1 deficiency) | *COPG1*, HGNC:2236 (COPG1) | Persistent infections; impaired T-cell proliferation, unlike COPB1 deficiency | [PMID:33529166](https://pubmed.ncbi.nlm.nih.gov/33529166/) |
| MONDO:0014629 (autoimmune interstitial lung disease-arthritis syndrome) | *COPA*, HGNC:2230 (COPA) | Lung disease and arthritis; heterozygous variants | [PMID:25894502](https://pubmed.ncbi.nlm.nih.gov/25894502/) |
| Cranio-lenticulo-sutural dysplasia | *SEC23A* | "late-closing fontanels, sutural cataracts" | [PMID:16980979](https://pubmed.ncbi.nlm.nih.gov/16980979/) |

**Screening:** No newborn screening programme specific to BARMACS was identified. Cascade testing is feasible once a familial variant is known.

## 11. Outcome and Prognosis

- **Survival and life expectancy:** Unknown. No death from molecularly confirmed BARMACS was found. Three cousins in the Roma family "died early in childhood" but were never tested, so any link is unproven.
- **Disability:** Severe and lifelong. All four Saudi patients were unable to walk. The Roma sisters walk but need help with self-care.
- **Complications:** Recurrent infection, CMV/EBV viraemia, amblyopia, kyphoscoliosis, quadriplegia, epilepsy and insulin resistance.
- **Prognostic factors:** None validated. The Saudi (p.Phe551Val) family had more severe motor and immune disease. Three genotypes in three families cannot support a genotype–phenotype rule.

## 12. Treatment

No treatment corrects the underlying defect. A ClinicalTrials.gov search returned no studies for [*COPB1*](https://clinicaltrials.gov/api/v2/studies?query.term=COPB1) or for the disease name. The evidence below consists of individual case descriptions.

| Intervention | NCIT term | Evidence in BARMACS |
|---|---|---|
| Cataract surgery | NCIT:C157809 (Cataract Surgery) | Done in two patients, one by lens aspiration with implants at age 8; visual outcome not found |
| Immunoglobulin replacement | NCIT:C121331 (Intravenous Immunoglobulin Therapy) | Started in all three Saudi sisters; response not reported |
| Antimicrobial prophylaxis | NCIT:C51993 (Antibiotic Prophylaxis) | *Pneumocystis* prophylaxis in all three |
| Antivirals | NCIT:C281 (Antiviral Agent) | One patient with high CMV titres |
| Levetiracetam, CHEBI:6437 (levetiracetam) | NCIT:C47581 (Levetiracetam) | Seizures controlled in one patient† |
| Physiotherapy | NCIT:C15302 (Physical Therapy) | Used for neonatal torticollis in one patient |
| Occupational and speech therapy | NCIT:C121351 (Occupational Therapy), NCIT:C159273 (Speech Language Therapy) | Extrapolated from general care; no disease-specific data |
| Educational and supportive care | NCIT:C159269 (Special Education), NCIT:C15747 (Supportive Care) | Extrapolated |

- **Expert recommendation:** Alroqi et al. advise making immune evaluation a standard part of assessment, with early immunoglobulin replacement and prophylaxis to reduce infections and prevent bronchiectasis. This is author opinion from three siblings.
- **Suggested care sequence (my synthesis, not a guideline):** confirm genotype; examine eyes; test lymphocyte subsets and vaccine responses; assess tone, spine and seizures; monitor weight and glucose; arrange developmental support.
- **Live vaccines:** I found no BARMACS-specific guidance. The immune findings justify specialist advice before giving them.
- **Gene, cell, RNA and targeted therapy; pharmacogenomics:** No BARMACS studies found. Ascorbic acid partly rescued *COPB2*-deficient zebrafish and cells ([PMID:34450031](https://pubmed.ncbi.nlm.nih.gov/34450031/)), but this has not been tested for *COPB1*.

## 13. Prevention

- **Primary:** The disease cannot be prevented by lifestyle or environmental change. For known carrier couples, each pregnancy carries the standard 25% recessive risk. Options in principle are prenatal or preimplantation testing for the familial variant. Term: NCIT:C15240 (Genetic Counseling).
- **Secondary:** Early sequencing, and early eye and immune assessment in affected siblings.
- **Tertiary:** Infection prevention, amblyopia care, and management of contractures and spine deformity. The latter two are extrapolated.
- **Population screening, vaccines and public health measures:** None specific to this disease.

## 14. Other Species and Natural Disease

- **Natural disease:** None found. OMIA lists no *COPB1* records ([OMIA](https://www.omia.org/results/?search_type=advanced&gene_symbol=COPB1)).
- **Orthologs:** Mouse *Copb1*, NCBI Gene 70349, MGI:1917599 ([MGI](https://www.informatics.jax.org/marker/MGI:1917599)); zebrafish *copb1* (*happy*), [NCBI Gene 338138](https://www.ncbi.nlm.nih.gov/gene/338138).
- **Conservation:** COPI function is needed for development in both zebrafish and frog, which supports a conserved mechanism.
- **Transmission:** Not applicable to a genetic disease.

## 15. Model Organisms

| Model | Design | Findings | Limits |
|---|---|---|---|
| *Xenopus tropicalis*, NCBITaxon:8364 (Xenopus tropicalis) | CRISPR/Cas9 of exon 8, mimicking the Roma variant | Microcephaly in 27/30 vs 2/30 controls; cataract or anophthalmia in 19/30 vs none; shorter survival† | Mosaic first-generation animals; does not test cognition or immunity |
| Zebrafish, NCBITaxon:7955 (Danio rerio) | *happy* mutants (β-COP) | ER export blocked, Golgi disrupted, notochord defects; "mutant embryos eventually degenerate due to widespread apoptosis" | Severe early loss of function, not a patient allele |
| Mouse, NCBITaxon:10090 (Mus musculus) | IMPC *Copb1* em1 allele | No significant findings in the heterozygous embryo records retrieved | No homozygous or viability result found |
| Mouse | Conditional knockout (bone study) | Bone phenotype with ER stress and ferroptosis | Not a BARMACS model |
| Human cell lines | p.Phe551Val expression in RPE1 cells | Mutant protein diffuse and retained in Golgi† | Qualitative; overexpression |

Sources, in order: [PMID:33632302](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7908744/); Coutinho 2004, [PMID:15469843](https://pubmed.ncbi.nlm.nih.gov/15469843/); [IMPC](https://www.mousephenotype.org/data/genes/MGI:1917599); [PMID:40206560](https://pubmed.ncbi.nlm.nih.gov/40206560/); PMID:33632302.

- **Best model:** *Xenopus*. The authors report that it does "recapitulate features of the human syndrome including microcephaly and cataracts".
- **Related evidence on lethality:** For the partner subunit, "Copb2 is essential for early stages of embryogenesis" in mice ([PMID:29036432](https://pubmed.ncbi.nlm.nih.gov/29036432/)). This supports, but does not prove, the view that complete COPB1 loss is lethal.
- **Gaps:** I found no patient-allele mouse, brain organoid, lens or patient-derived lymphocyte trafficking model.

---

## Main Uncertainties for Curation

1. **Very small evidence base.** Percentages derive from six to eight patients in three families and should not be read as population frequencies.
2. **Immunodeficiency.** It is documented only in carriers of p.Phe551Val. Whether it belongs to the syndrome generally is unknown.
3. **Metabolic phenotype.** It is documented only in two Roma sisters, who also carry a chromosome 12;13 translocation.
4. **p.Arg898Leu.** The supporting evidence I could read is conservation and family context, without functional testing.
5. **ER stress.** It is a plausible mechanism from cell and animal work, but it has not been measured in patients.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 18 |
| On topic | 9 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 98 |
| Resolved | 91 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 83 |
| Terms named correctly | 83 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619255` (4 mentions)
- `MGI:1917599` (5 mentions)

91 of 98 terms resolved to a current term; the rest could not be looked up either way.