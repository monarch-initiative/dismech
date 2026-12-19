---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T22:39:45.827727'
end_time: '2026-12-02T22:46:16.817819'
duration_seconds: 390.99
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Armfield Syndrome
  mondo_id: MONDO:0010284
  category: Mendelian
  causal_genes: FAM50A
  omim_id: OMIM:300261
  synonyms: Armfield X-linked intellectual disability syndrome; intellectual developmental
    disorder, X-linked, syndromic, Armfield type; MRXSA; X-linked intellectual disability,
    Armfield type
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
  web_search_requests: 10
  num_turns: 1
  total_cost_usd: 1.10728689
  session_id: 98c44703-5876-4efe-8913-1daa70cf77e0
  stop_reason: end_turn
  tool_calls: 38
  retrieval_calls: 38
  assistant_text_blocks: 7
citation_count: 21
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 5
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:43059497
  relevance_assessed: 20
  on_topic: 10
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 7
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0010284
    reported_labels:
    - MONDO
    ontology_label: Armfield syndrome
  unresolvable_prefixes:
  - EXT_ID
  - OMIM
  - ORPHA
  - MGI
  service_unreachable: 1
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Armfield Syndrome
- **MONDO ID:** MONDO:0010284 (if available)
- **Causal gene(s):** FAM50A
- **OMIM:** OMIM:300261
- **Synonyms:** Armfield X-linked intellectual disability syndrome; intellectual developmental disorder, X-linked, syndromic, Armfield type; MRXSA; X-linked intellectual disability, Armfield type
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Armfield Syndrome** covering all of the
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

I'm still gathering sources (the full text of the main FAM50A paper, other case reports, and model-organism data) before I write the report.

All requested PMIDs were retrieved through eutils efetch, and all four esearch queries ran. Because the source is non-preapproved, I quoted only short passages (125 characters or fewer) and paraphrased the rest.

## 32703943 (Lee YR et al., 2020)
- **Title:** Mutations in FAM50A suggest that Armfield XLID syndrome is a spliceosomopathy.
- **Authors:** Lee YR (first) ... Schwartz CE (last)
- **Journal/year:** Nat Commun, 2020 Jul 23;11(1):3698. DOI 10.1038/s41467-020-17452-6
- **Organism/context:** Zebrafish model, plus patient-derived cell lines. Not cancer.
- **Quotes:**
  - "We report rare FAM50A missense variants in the original Armfield XLID syndrome family localized in Xq28"
  - "Our fam50a knockout (KO) zebrafish model exhibits abnormal neurogenesis and craniofacial patterning"
  - "In sum, Armfield XLID syndrome is a spliceosomopathy associated with aberrant mRNA processing during development."
- **Paraphrase:** The authors found FAM50A missense variants in the original Armfield family and in four more unrelated males with overlapping features. In complementation assays the patient variants were hypomorphic. Zebrafish fam50a knockouts had abnormal neurogenesis and craniofacial patterning. Their RNA-seq showed more spliceosome transcripts, fewer neurodevelopmental transcripts, and a predominance of 3' alternative splicing events. Patient cell line transcriptomes and FAM50A protein interaction data supported these results.

## 10398235 (Armfield K et al., 1999)
- **Confirmed:** Yes. This is the Armfield K et al. paper, Am J Med Genet 1999 Jul 30;85(3):236-42.
- **Title:** X-linked mental retardation syndrome with short stature, small hands and feet, seizures, cleft palate, and glaucoma is linked to Xq28.
- **Authors:** Armfield K (first) ... Stevenson RE (last)
- **DOI:** 10.1002/(sici)1096-8628(19990730)85:3<236::aid-ajmg10>3.0.co;2-9
- **Quotes:**
  - "The condition comprises short stature, small hands and feet, seizures, cleft palate, and glaucoma."
  - "The gene is localized to the terminal 8 Mb of Xq28"
- **Paraphrase:** The authors describe a new syndromic form of X-linked mental retardation mapping to Xq28, which is the most densely mapped gene-rich band. One affected male died at 19 in status epilepticus, while others survived to old age. Carrier females had no somatic anomalies or intellectual impairment. Linkage with markers distal to DXS8011 gave a lod score of 2.11 at zero recombination.

Note that PMID 10398236 is a different paper (Lubs H et al., 1999), not this one.

## Other PMIDs (summary, organism/context)
- **43059497** (Dai L et al., Nucleic Acids Res 2026): "FAM50A restrains METTL3-METTL14 catalytic activity to regulate m6A deposition and cell proliferation." FAM50A restrains the m6A writer complex, and Armfield-associated variants impair this. Human cell lines; not cancer-focused, though proliferation is studied.
- **29632184** (Li L et al., PNAS 2018): "New class of transcription factors controls flagellar assembly by recruiting RNA polymerase II in Chlamydomonas." XAP5 is a transcription factor for flagellar genes. Chlamydomonas. The record carries a 2021 expression of concern.
- **24957674** (Anver S et al., EMBO Rep 2014): "Yeast X-chromosome-associated protein 5 (Xap5) functions with H2A.Z to suppress aberrant transcripts." Xap5 suppresses antisense and repeat transcripts in fission yeast. Yeast.
- **42897138** (Bian Y et al., Cell Discov 2026): "FAM50A promotes esophageal squamous cell carcinoma progression via splicing-dependent oncogenic circSDK1- and DUSP22-mediated MAPK/FAK activation." FAM50A drives ESCC via a splicing mechanism. Cancer. Uses xenografts and patient-derived models, probably mouse.
- **41159285** (Hu H et al., Int J Surg 2026): Single-cell analysis of polyp-to-colorectal cancer progression. FAM50A is one of seven lactylation-related genes. Cancer. Human single-cell data.
- **40950660** (Wu S et al., Transl Cancer Res 2025): FAM genes in hepatocellular carcinoma. Higher FAM50A predicts poor prognosis, and knockdown reduces HCC cell proliferation and invasion. Cancer. Human tissue, cell lines.
- **40531994** (Chen W et al., Sci Adv 2025): FAM50A promotes breast cancer brain metastasis by forming a complex with C9ORF78 to boost ASNS-mediated asparagine production. Cancer. The abstract does not name a model organism.
- **40503897** (Sun S et al., mBio 2025): KSHV hijacks host splicing via FAM50A to activate STAT3. Virus-driven cancer. Rat mesenchymal stem cells, with knockdown in PEL cells.
- **40166334** (Sun S et al., bioRxiv preprint 2025): Preprint of the same KSHV study as 40503897. Cancer/virology.
- **39999107** (Li L et al., PLoS One 2025): FAM50A as a prognostic marker that modulates colorectal cancer cell proliferation through CyclinA2/CDK2. Cancer. Human tissue and cell lines.
- **37393403** (Hu MZ et al., Med Oncol 2023): Pan-cancer analysis of FAM50A across 33 cancer types, with knockdown assays. Cancer. Human databases and cell lines.
- **37150786** (Xie L et al., Signal Transduct Target Ther 2023): Ultrasound-based nuclear delivery of E-cadherin reduces Fam50a expression and its interaction with Runx2 in tumor cell invasion. Cancer. Rat C6 glioma cells.
- **36834630** (Xie X et al., Int J Mol Sci 2023): FAM50A as a proto-oncogene in hepatocellular carcinoma, with immune microenvironment effects. Cancer. Human databases and tissue, in vitro and in vivo (animal model not named in the abstract).
- **35417719** (Köferle A et al., Cell Rep 2022): Paralog dependencies in cancer, including the validated FAM50A-FAM50B pair. Cancer. Human cancer cell lines (CRISPR screens).
- **33637726** (Thompson NA et al., Nat Commun 2021): Combinatorial CRISPR screen. FAM50A/FAM50B paralogs affect fitness in cancer cells. Cancer. Human cell lines.
- **33583074** (Le Guen Y et al., Ann Neurol 2021): X-chromosome association study of Parkinson disease. The locus includes FAM50A, but the eQTL reported is for RPL10. Human genetics, not cancer.
- **32805644** (Rasekhi M et al., Theriogenology 2020): LPS exposure reduces FAM50A transcripts in ovine oocytes. Sheep. Not cancer.
- **30322386** (Zhang X et al., Reprod Biol Endocrinol 2018): lncRNA CD36-005 changes gene expression in rat endometrial stromal cells, including Fam50a, in a PCOS context. Rat.
- **28574578** (Kim Y et al., J Cell Physiol 2018): Fam50a positively regulates ameloblast differentiation by interacting with Runx2. Mouse ameloblast cells and mouse tooth germs. Not cancer.

## Esearch results
- **"XAP5 spermatogenesis"** (Count 2)
  - 40009443: Control of ciliary transcriptional programs during spermatogenesis by antagonistic transcription factors (eLife 2025). Mouse knockouts of Xap5 and Xap5l.
  - 10534398: Human and mouse XAP-5 and XAP-5-like (X5L) genes: identification of an ancient functional retroposon differentially expressed in testis (Genomics 1999).
- **"Xap5 mouse"** (Count 4)
  - 41196445: Inhibition of ACSL6 ameliorates atherosclerosis (Mol Biol Rep 2025). False match on the xCT name, not Xap5.
  - 40009443: as above.
  - 29023377: Response of intestinal bacterial flora to long-term AFB1 feeding in mice (Toxins 2017). Not Xap5-related; the match appears to come from an author email address.
  - 10534398: as above.
- **"FAM50A zebrafish"** (Count 1): 32703943 only, described above.

## URLs read
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=32703943,10398235,43059497,29632184,24957674,42897138,41159285,40950660,40531994,40503897&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=40166334,39999107,37393403,37150786,36834630,35417719,33637726,33583074,32805644,30322386,28574578&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=40009443,10534398,29023377&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=XAP5+spermatogenesis
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Xap5+mouse
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=FAM50A+zebrafish

Meanwhile, checking HPO/MONDO annotations and ClinVar.

The full-text agent for the main paper is still running. I'll wait for its results before writing the report.

I'm waiting for the full-text extraction of Lee et al. 2020 to finish. It holds the per-patient variant and phenotype data the report needs.

## Summary

Both Europe PMC requests returned content, but the Lee 2020 full text was only partly readable verbatim. The main text up to about character 79,800 and the reference list/data statement were read verbatim, which covers Table 1, Table 2, Figures 1–5 legends, and the Results through the start of the splicing analysis. The LCL RNA-seq, IP-MS, Discussion, and Methods sections (roughly characters 79,800–139,900) came only as a model-generated summary, and I could not read them verbatim. Those items are marked "(summary only)". Some summary numbers were cross-checked against verbatim text where possible.

**Reading status:** Lee 2020 verbatim read: characters 0–79,828 and 139,914–179,828. Summary only: 79,828–139,914 and 179,828–217,993 (the final part was not read). Dai 2026 is the Europe PMC JSON record only (abstract and metadata). The full text is subscription-only.

Sources:
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7378245/fullTextXML (three windows: offsets 0, 39914, 139914)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:43059497&resultType=core&format=json

Paper: Lee YR, Khan K, Armfield-Uhas K, et al. "Mutations in FAM50A suggest that Armfield XLID syndrome is a spliceosomopathy." Nat Commun 2020;11:3698. PMID 32703943. DOI 10.1038/s41467-020-17452-6.

---

## (a) Clinical data (Table 1, verbatim)

Variant reference is NM_004699.4 (stated in Results). Table 1 lists 6 individuals from 5 families. All are male.

| Individual | Variant (cDNA; protein) | Inheritance | Age (table) | Ethnicity |
|---|---|---|---|---|
| K8100 IV-1 | c.764A>G; p.Asp255Gly | Inherited (segregates) | 28 y | Caucasian |
| K8100 IV-2 | c.764A>G; p.Asp255Gly | Inherited | 24 y | Caucasian |
| K9648 II-3 | c.616T>G; p.Trp206Gly | Maternally inherited (text) | 7 y 10 mo (text says 10 y at last exam) | Mixed |
| K9656 II-1 | c.761A>G; p.Glu254Gly | De novo | 9 y 7 mo | Caucasian |
| K9667 II-2 | c.817C>T; p.Arg273Trp | De novo | 8 y 3 mo | Caucasian |
| K9677 II-1 | c.763G>A; p.Asp255Asn | De novo | 25 y 10 mo | Caucasian |

Denominator is N=6 individuals in Table 1 unless noted.

**Growth**
- Birth GA: 40, 40, 34, 35, 38.5 wk; K9677 not recorded.
- Current height below 3rd centile: 5/6 (A, B, C, D, F). E was at the 9th centile.
- Current head circumference: 85th (A), 85th (B), 5th (C), 75th (D), 30th (E), above 97th (F).
- Birth head circumference: 55th (A), 50th (B), 20th (E), above 97th (F). C and D were NA.

**Development and cognition**
- Global developmental delay: 6/6.
- IQ recorded: A 66, E below 50, F 63 (3/6 recorded).
- Speech: short phrases (A), single words (B), no speech (C, E). D and F not stated.
- Non-ambulatory: 1/6 (C).
- Special education: A, B, E. D attended regular classes with support.

**Facial and craniofacial**
- Dysmorphic features described in 6/6.
- Prominent or broad forehead: 4/6 (B, C, E, F).
- Epicanthal folds: 3/6 (A, B, D).
- Micrognathia or microretrognathia: 3/6 (A, B, F).
- Downslanted palpebral fissures: 2/6 (A, B).
- Cleft palate: 1/6 (A).
- Hemangiomas (facial or other): 4/6 (A, B, D, F).

**Ocular**
- Strabismus: 2/6 (A, D). Exotropia: 2/6 (E, F). Combined strabismus or exotropia: 4/6.
- Glaucoma: 1/6 (C, Axenfeld–Rieger with glaucoma).
- Nystagmus: 2/6 (C, F).
- Keratoconus: 1/6 (F).
- Cataract: none recorded (0/6).
- Any ocular finding: 5/6 (B recorded none).
- Myopia is mentioned for E in the text but not in the table.

**Other systems**
- Seizures: 3/6 (A, B, F).
- Hypotonia: 4/6 (C, D, E, F). E also had hypotonia/hypertonia, and E had a tethered cord.
- Hearing loss: not recorded.
- Cardiac: 3/6 (A: ASD and PDA; C: tetralogy of Fallot with RV dilation; D: ASD).
- Genitourinary: 3/6 (C: horseshoe kidney, micropenis, undescended testis; D: unilateral renal agenesis, micropenis, small scrotum; E: cryptorchidism).
- Cryptorchidism or undescended testis: 2/6 (C, E). Micropenis: 2/6 (C, D).
- Small feet: 5/6 (A, B, C, E, F). Small hands: 3/6 (C, E, F).
- Other limb findings: pes cavus and hammertoes (A, B); club foot (F); coxa valga and mild scoliosis (C); joint hypermobility (D).
- GI: 4/6 (C: G-tube; D: inguinal hernia; E: hiatal hernia, dysphagia, constipation; F: umbilical hernia and imperforate anus).
- Brain MRI findings were listed for 3 individuals (A: enlarged third ventricle, extra-axial fluid; B: asymmetric ventricles; C: decreased white matter, small corpus callosum, small brainstem). D, E, F had no MRI findings listed.
- Behaviour: aggressive (B); impulsive and mood disorder (F); sleep disturbance (C, E); obstructive sleep apnea (A).
- Dental: 2/6 (C: single median incisor, hypodontia; F: hypodontia).
- Other: hypothyroidism (F); obesity and gynecomastia (D); incontinence (E, F).

Table 1 footnote: "—" means not present, and ND or NA means no data. The Figure 1 legend says K8100-III-6 had macrocephaly, seizures, and ventricular enlargement, but was not genotyped.

**Discrepancies**
- The text says "nine males from five unrelated families" carry variants. Table 1 lists only six individuals.
- K9648 proband age is "10 years" in the text versus 7–10 in the table.
- The text says K8100 variants and K9648 variant were "inherited". The table marks de novo only for K9656, K9667, and K9677.
- The text says A (K8100 IV-1) had macrocephaly, but the table gives head circumference at the 85th centile.

---

## (b) X-inactivation (carrier mothers)

- Method: AR-locus X-inactivation assay, applied to all available females in K8100. Fig. 1a legend notes ratios exist.
- Results: no correlation between carrier status and degree of skewing.
- Non-carrier III-3 and carrier III-5 both had significant skewing.
- Carriers II-2 and III-2, and non-carrier IV-3, had random-to-moderate skewing.
- II-3 and II-7 were uninformative.
- Numeric ratios are shown only in Figure 1a and are not in the text I could read.

---

## (c) Variant characterization, structure, localization

- **gnomAD:** p.Asp255Gly is absent from 182,557 gnomAD alleles (accessed April 2019) and absent from 400 in-house ethnically matched X-chromosomes.
- **Prediction tools:** all algorithms called the variants likely pathogenic or deleterious, but no CADD scores appear in the text I read.
- **Conservation:** the Asp255 region ("KEDLI" motif) is conserved in vertebrates, D. melanogaster, C. elegans, and S. pombe.
- **Location:** the variants lie in the highly conserved XAP domain in the C-terminal portion of FAM50A. The protein is 339 aa.
- **Modelling (verbatim):**
  - Asp255Gly and Glu254Gly sit in short loops in a low-confidence region.
  - Trp206Gly sits in a short loop of the high-confidence region, partly buried.
  - Arg273Trp is in a helix in the high-confidence region. Its side chain is buried and H-bonds with Glu200 and the Ile199 backbone.
  - Asp255Asn loses an H-bond with Arg180.
  - Folding ΔΔG predictions were inconsistent across servers.
  - No cryo-EM spliceosome PDB IDs appear in the verbatim text I read.
- **Modelling (summary only):** I-TASSER with PDB 3AG7 as template, residues 173–248.
- **IP-MS (summary only):** 99 interactors (SAINT >0.7). The summary does not name them. Named proteins such as CDC5L, PLRG1, PRPF19, and BCAS2 were not confirmed in the text I read. Summary reports co-IP with EFTUD2 and DDX41 in U-87 cells.
- **Localization (verbatim):**
  - Endogenous FAM50A is dispersed and nuclear in NIH/3T3 cells across the cell cycle.
  - WT and mutant (W206G, E254G, D255G) C-terminally V5-tagged FAM50A are all nuclear in COS-7 cells and indistinguishable.
  - cNLS Mapper predicts an NLS at residues 149–157 (ITTKKRKLG, score 7.5). cNLStradamus predicts residues 88–116.
  - None of the variants affects a predicted NLS.
- **Protein levels:** FAM50A levels are not significantly different in patient LCLs versus controls.

---

## (d) Zebrafish

**Allele and expression (verbatim)**
- Single zebrafish ortholog, 339 aa, 86% identity and 93% similarity.
- Expression: ubiquitous before and during gastrulation; from 24 to 72 hpf, restricted to brain, eye, and mandible.
- KO: Cas9 mRNA with guides to exon 6 or exon 7 of fam50a, disrupting the XAP domain.
- Alleles: KO1 (compound 11 bp + 5 bp deletion), used for all phenotyping, and KO2 (4 bp deletion).
- No fam50a mRNA or protein detected at 24 hpf (WISH, IF, immunoblot).

**Phenotypes (verbatim unless noted)**
- Mendelian ratios normal. Gross morphology similar to WT until about 3 dpf.
- At 5 dpf: abnormal brain, eye, and cartilage development. Lethal by about 6 dpf.
- Neurogenesis: huc:egfp neurons normal at 2 dpf (n=20) and reduced at 3 dpf (n=20). her4.1 WISH reduced at 3 dpf (n=21; 2 dpf n=24).
- p53 pathway at 2 dpf (midbrain): tp53 (n=41), mdm2 (n=52), and cdkn1a (n=39) elevated.
- Proliferation: the text says pcna and ccnd1 are depleted at 3 dpf (Results), but later says they show no significant difference and Table 2 gives pcna log2FC −0.08 (p=0.72) and ccnd1 −0.01 (p=0.97). This is internally inconsistent.
- Vasculature normal to 2.5 dpf (kdrl:egfp; etv2, cdh5, cldn5b).
- Alcian blue: no major differences at 2.5 dpf. At 3 dpf, anterior–posterior shortening of the pharyngeal skeleton and delayed branchial arch patterning, persisting to 4.5 dpf (n=28, 21, 14).
- Ceratohyal angle (−1.4col1a1:egfp, 3 dpf): wider in KO than het or WT, p = 5.3E−13 (n=20, 37, 24).
- Meckel's cartilage, palatoquadrate, ceratohyal, and ceratobranchial arches are shown in Fig. 2e; no quantitative values are given in the text.
- Eye size, sox10, and dlx2a are not mentioned in the verbatim text I read.
- Summary only: morphant TUNEL increase (p=4.8E−06) rescued by WT mRNA (p=1.5E−06); PH3 increase (p=1.5E−07); fam50a/tp53 double KO similar to fam50a KO at 5 dpf.

**Morpholino and mRNA rescue (verbatim)**
- Splice-donor MO at exon 4 (exons 3–4 deleted). Dose-dependent ceratohyal phenotype: 3 ng p=0.34, 6 ng p=1.5E−38, 9 ng p=4.3E−31.
- Co-injection of 150 pg human FAM50A WT mRNA rescues. Benign gnomAD controls also rescue: A137V and E143K (p=9.9E−13 and 5.7E−11; WT p=2.4E−12). The Fig. 3 legend calls the first one A136V, so the numbering is inconsistent.
- Patient variants, each compared against WT rescue (all significantly broader ceratohyal angle):
  - p.Trp206Gly: p=0.0025
  - p.Glu254Gly: p=0.0003
  - p.Asp255Gly: p=3.3E−13
  - p.Asp255Asn: p=1.06E−09
  - p.Arg273Trp: p=0.0004
- All five patient variants are hypomorphic (partial loss of function) by this assay.
- Overexpression alone caused no significant defects.
- KO swim-bladder rescue: WT rescues; only a subset of three patient variants partially improved (not named in the verbatim text).

---

## (e) RNA-seq

**Zebrafish (verbatim)**
- Design: heads at 2 dpf, 20 heads per pool, n=5 sibling-matched WT and KO replicates. About 37 million 50 bp single-end reads per library.
- Differential expression (Wald test, BH FDR p<0.05): 2,804 genes (~12%). 1,359 down (~48%), 1,445 up (~52%).
- fam50a was the most reduced transcript (log2FC about −3).
- Examples: gss −1.39; aaas −1.21; ggt1b +2.9; eftud2 +1.45; cdkn1a +2.40; tp53 +2.16; mdm2 +1.98; snapc4 +2.79.
- GSEA: top downregulated sets relate to neurodevelopment, brain function, and cartilage patterning. Nine of the top ten upregulated sets relate to mRNA processing or splicing.
- WISH validation: Table 2 lists 24 genes, but the text says "25 genes" and then "all 18 genes" were confirmed. The counts do not match.
- rMATS (verbatim up to retained intron, rest summary):
  - Alternative 3′ splice site: 235 (49%)
  - Exon skipping: 145 (30%)
  - Retained intron: 50 (10%) (summary)
  - Mutually exclusive exons: 29 (6%) (summary)
  - Alternative 5′ splice site: 18 (4%) (summary)
  - Total 477, which is consistent with the listed counts.

**Patient LCLs (summary only)**
- About 38% of transcriptome dysregulated. Splicing events: exon skipping 443 (53%), retained intron 172 (20%), alternative 3′ SS 136 (16%), alternative 5′ SS 75 (9%), mutually exclusive 15 (2%). Total 841. Spliceosome among top enriched groups.
- No specific missplicing examples were verified in the text I read.

---

## (f) Prognosis, treatment, female penetrance

- Verbatim: variants were found in "affected males and unaffected carrier females", i.e. carrier females in the cohort were unaffected.
- Summary only: the paper does not discuss prognosis or treatment, and does not describe female penetrance beyond the carriers. Summary says null variants would likely be embryonic lethal, based on gnomAD o/e = 0.06.
- Verbatim: all X-inactivation results are described in (b).

---

## (g) Methods (summary only)

Not verifiable verbatim. The summary lists:
- Zebrafish: WT and fam50a KO; tg(huc:egfp), tg(kdrl:egfp), −1.4col1a1:egfp; tp53 mutant line. The verbatim text confirms huc:egfp, kdrl:egfp, and −1.4col1a1:egfp.
- Cell lines: NIH/3T3 and COS-7 (verbatim); HEK-293T/17 and U-87 (summary only); EBV-transformed patient and control LCLs.
- Antibody: anti-FAM50A (Novus NBP1-89344), summary only.

---

## Dai et al. 2026, Nucleic Acids Research (PMID 43059497)

Title: "FAM50A restrains METTL3-METTL14 catalytic activity to regulate m6A deposition and cell proliferation." Dai L, Peng J, Liu F, San M, He D, Yang C, Xiao R. NAR 2026;54(21):gkag1236. DOI 10.1093/nar/gkag1236. Published online 2026-11-01. Not open access (full text requires subscription).

Abstract key findings:
- FAM50A is a chromatin-associated negative regulator of m6A deposition.
- TurboID-based chromatin proteomics shows FAM50A directly binds METTL3.
- Acute FAM50A depletion raises global mRNA m6A (GLORI single-nucleotide mapping).
- FAM50A directly restrains METTL3–METTL14 catalytic activity without blocking RNA substrate binding.
- Elevated m6A changes stability of proliferation-associated transcripts (destabilizes some, stabilizes others). This impairs proliferation and viability.
- Abstract states that pathogenic FAM50A variants linked to Armfield XLID show defective m6A regulation and impaired cellular function.

Regarding Armfield variants: the abstract does not name which variants were tested, and the full text was not accessible, so I cannot report the specific variants or their effects.

---

## Accession numbers (verbatim, Lee 2020)

- ClinVar: VCV000872936.1 through VCV000872940.1 (five FAM50A variants)
- GEO: GSE145711 (zebrafish RNA-seq), GSE145710 (human RNA-seq)
- ProteomeXchange: PXD017642
- Consent restrictions prevent deposition of K8100 X-exome and WES data for K9648, K9656, K9667, K9677.

# Armfield Syndrome (FAM50A-related X-linked syndromic intellectual disability): research report

**Scope and how this was researched.** This report covers the disease with MONDO:0010284 and OMIM:300261, caused by missense variants in **FAM50A** (also called XAP5) at Xq28. It is not about any other X-linked intellectual disability (XLID) entity with a similar serial name.

- **Sources used:** PubMed (E-utilities), the Europe PMC full text of the main gene-discovery paper, and web searches.
- **Paywalled or partly read sources:** nature.com, Springer and PMC pages were paywalled or blocked. Some later sections of Lee et al. 2020 (patient-cell RNA-seq, immunoprecipitation–mass spectrometry (IP-MS) and Methods) were only available as a model-generated summary. Facts from those sections are marked "(summary-level)".
- **Ontology IDs:** IDs are given only where a retrieved source showed them. Other ontology terms are given as labels marked *[ID to verify]*, because their IDs were not retrieved in this session.
- **Evidence base:** It is very small. Two papers describe affected people (PMID 10398235 and PMID 32703943), one describes a methylation signature (PMID 33498634), one reports affected females (PMID 42920011), and one is a mechanistic study (PMID 43059497).

---

## 1. Disease information

**Overview.** Armfield syndrome is a rare XLID syndrome. It was first described in one family whose features were "short stature, small hands and feet, seizures, cleft palate, and glaucoma", and was mapped to "the terminal 8 Mb of Xq28" (Armfield K et al., *Am J Med Genet* 1999;85(3):236–42, PMID 10398235).

In 2020, Lee et al. reported "rare FAM50A missense variants in the original Armfield XLID syndrome family localized in Xq28" plus four unrelated males. They concluded that "Armfield XLID syndrome is a spliceosomopathy associated with aberrant mRNA processing during development" (*Nat Commun* 2020;11:3698, PMID 32703943, DOI 10.1038/s41467-020-17452-6).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0010284 | [GARD JSON](https://rarediseases.info.nih.gov/assets/singles/16742.json), [PomBase](https://www.pombase.org/term/MONDO:0010284) |
| OMIM | 300261 | [MedGen 375800](https://www.ncbi.nlm.nih.gov/medgen/375800) |
| Orphanet | ORPHA:85276 | MedGen 375800; [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/6805) |
| MedGen / UMLS | 375800 / C1846057 | [GTR condition](https://ncbi.nlm.nih.gov/gtr/conditions/C1846057) |
| GARD | 16742 | [GARD](https://rarediseases.info.nih.gov/diseases/16742/armfield-syndrome) |
| ICD-10 / ICD-11 / MeSH | Not retrieved. No disease-specific code was found. | — |

**Synonyms:**
- Armfield X-linked intellectual disability syndrome
- Intellectual developmental disorder, X-linked, syndromic, Armfield type
- MRXSA
- X-linked intellectual disability, Armfield type
- Intellectual deficit, X-linked, Armfield type (PhenoDis)

**Where the data come from.** Everything is case-level: a handful of published patients and families. There are no electronic health record (EHR) cohorts or registries. Database entries such as Orphanet, GARD and PhenoDis summarise these same reports.

---

## 2. Etiology

**Cause.** The disease is monogenic, caused by germline hemizygous missense variants in FAM50A in males (PMID 32703943). Two heterozygous females have since been reported (PMID 42920011; Section 9).

**Genetic risk factors:**
- Male sex, because the gene is on the X chromosome.
- A mother who carries a variant. The variants were inherited in the original family and in K9648.
- De novo variants were found in three of the five families in Lee 2020.

**Environmental risk factors.** None are known. Not applicable.

**Protective factors.** None have been described. One possible genetic modifier is the X-inactivation pattern in heterozygous females. A skewed pattern that favours the mutant allele was linked to disease in one female (PMID 42920011). In the original family, carrier status did not correlate with skewing (PMID 32703943).

**Gene–environment interactions.** None are known. CTD and similar databases hold no disease-specific gene–environment data.

---

## 3. Phenotypes

**Source:** Table 1 of Lee 2020 (PMID 32703943). It covers six genotyped males from five families, so the frequencies below are n/6. The text of the paper mentions "nine males from five unrelated families", which conflicts with the six-person table.

**Original family (PMID 10398235):** "One affected male died at age 19 years in status epilepticus, but others have survived to old age."

**Onset:** congenital or infantile, with developmental delay in all. The course is static, as expected for a neurodevelopmental disorder; no progression is documented.

| Phenotype | Frequency (n/6) | Notes | Suggested HPO term |
|---|---|---|---|
| Global developmental delay / ID | 6/6 | IQ 66, <50, 63 where tested; no speech in 2, short phrases or single words in others; 1 non-ambulatory | Global developmental delay; Intellectual disability *[IDs to verify]* |
| Short stature (height <3rd centile) | 5/6 | | Short stature |
| Small feet | 5/6 | | Short foot |
| Small hands | 3/6 | Listed as "very frequent" in the Orphanet-derived PhenoDis data | Small hand |
| Dysmorphic face | 6/6 | Prominent or broad forehead 4/6; epicanthal folds 3/6; micrognathia 3/6; downslanted palpebral fissures 2/6 | Prominent forehead; Epicanthus (HP:0000286, seen in a [PubCaseFinder](https://pubcasefinder.dbcls.jp/phenotype_context/disease:ORDO:85276/phenotype:HP:0000286/page:1/size:20) URL); Micrognathia; Downslanted palpebral fissures |
| Strabismus or exotropia | 4/6 | | Strabismus; Exotropia |
| Nystagmus | 2/6 | | Nystagmus |
| Glaucoma | 1/6 | Axenfeld–Rieger anomaly with glaucoma; glaucoma also present in the original 1999 family | Glaucoma |
| Keratoconus | 1/6 | | Keratoconus |
| Cataract | 0/6 in Lee 2020 | Listed as "frequent" in PhenoDis and GTR | Cataract |
| Seizures | 3/6 | Death in status epilepticus in the 1999 family | Seizure; Status epilepticus |
| Hypotonia | 4/6 | | Hypotonia |
| Hemangiomas | 4/6 | | Hemangioma |
| Congenital heart defect | 3/6 | ASD+PDA; tetralogy of Fallot; ASD | Atrial septal defect; Tetralogy of Fallot; Patent ductus arteriosus |
| Genitourinary anomalies | 3/6 | Horseshoe kidney; unilateral renal agenesis; micropenis 2/6; cryptorchidism 2/6 | Horseshoe kidney; Unilateral renal agenesis; Micropenis; Cryptorchidism |
| Gastrointestinal | 4/6 | G-tube, dysphagia, constipation, hernias, imperforate anus | Feeding difficulties; Imperforate anus; Inguinal hernia |
| Cleft palate | 1/6 | Also present in the 1999 family | Cleft palate |
| Brain MRI anomalies | 3/6 | Ventricular enlargement or asymmetry; reduced white matter; small corpus callosum; small brainstem | Ventriculomegaly; Thin corpus callosum |
| Abnormal head size | Variable | Head circumference from the 5th to >97th centile; macrocephaly in 1 (and in an ungenotyped relative) | Macrocephaly |
| Behavioural problems | 2/6 | Aggression; impulsivity or mood disorder; sleep disturbance in 2; obstructive sleep apnoea in 1 | Aggressive behavior; Impulsivity; Sleep disturbance |
| Dental anomalies | 2/6 | Single median incisor; hypodontia | Hypodontia |
| Skeletal | Variable | Pes cavus or hammertoes; club foot; coxa valga, scoliosis; joint hypermobility | Pes cavus; Talipes; Scoliosis |
| Other | Single cases | Hypothyroidism; obesity or gynecomastia; incontinence | — |

**Females (PMID 42920011):** macrocephaly, global developmental delay and **leukoencephalopathy**. The authors call leukoencephalopathy "a previously unrecognized phenotypic feature". Suggested HPO term: Leukoencephalopathy *[ID to verify]*.

**Quality of life.** No EQ-5D, SF-36 or other quality-of-life data exist. The main functional burdens implied by the case data are:
- intellectual disability with absent or limited speech;
- seizures, including fatal status epilepticus;
- non-ambulation in 1/6;
- feeding difficulty requiring a G-tube.

---

## 4. Genetic and molecular information

**Gene.** FAM50A (family with sequence similarity 50 member A; alias XAP5) at Xq28. NCBI Gene ID 9130 ([NCBI Gene](https://ncbi.nlm.nih.gov/gene/9130)).

- **Protein:** 339 amino acids, with a highly conserved C-terminal XAP5 domain.
- **Nuclear localisation signal:** predicted at residues 149–157 (PMID 32703943).
- **Retrocopy:** an intronless autosomal retrocopy, X5L or FAM50B, exists and is differentially expressed in testis (Genomics 1999, PMID 10534398).
- **HGNC ID:** not retrieved.

**Reported variants** (reference transcript NM_004699.4):

| Variant | Family / origin | Zebrafish rescue (Lee 2020) | Source |
|---|---|---|---|
| c.764A>G p.(Asp255Gly) | K8100, the original Armfield family; segregates | Hypomorphic, p=3.3E−13 vs WT rescue | 32703943 |
| c.616T>G p.(Trp206Gly) | K9648; maternally inherited | Hypomorphic, p=0.0025 | 32703943 |
| c.761A>G p.(Glu254Gly) | K9656; de novo | Hypomorphic, p=0.0003 | 32703943 |
| c.817C>T p.(Arg273Trp) | K9667; de novo | Hypomorphic, p=0.0004 | 32703943 |
| c.763G>A p.(Asp255Asn) | K9677; de novo | Hypomorphic, p=1.06E−09 | 32703943 |
| c.905A>T p.(His302Leu) | Female; de novo heterozygous | RNA expression analysis | 42920011 |
| c.866G>A p.(Arg289Gln) | Female; heterozygous (found via GeneMatcher) | — | 42920011 |

**Classification and frequency:**
- The Lee 2020 variants were deposited in ClinVar as VCV000872936–VCV000872940.
- The Expasy/UniProt variant pages list Asp255Gly as likely pathogenic/pathogenic ([VAR_084565](https://web.expasy.org/variant_pages/VAR_084565.html)) and Trp206Gly as of uncertain significance ([VAR_084567](https://web.expasy.org/variant_pages/VAR_084567.html)).
- Asp255Gly was absent from 182,557 gnomAD alleles.
- All variants fall in the conserved XAP5 domain. The Asp255 "KEDLI" motif is conserved down to fission yeast.

**Variant type and functional effect:**
- All reported variants are germline missense changes.
- They are **hypomorphic (partial loss of function)**. Two benign gnomAD missense controls (A137V, E143K) fully rescued the zebrafish defect, but the patient variants did not.
- Protein levels and nuclear localisation are normal for the variant proteins.
- Gene constraint (summary-level): the authors noted a gnomAD missense o/e of 0.06 and suggested that null alleles may be embryonic lethal. Truncating variants have not been reported in patients.

**Other genetic and epigenetic information:**
- **Modifier genes:** none known.
- **Epigenetics:** a blood **DNA-methylation episignature** of 175 CpG sites has been defined from six males in three families (Haghshenas S et al., *Int J Mol Sci* 2021;22:1111, PMID 33498634). It separated cases from 42 controls and had >99% specificity against more than 1,000 samples. The paper also found 55 differentially methylated regions; the top one (17 CpGs) overlaps CHKB/CPT1B on chromosome 22.
- **Chromosomal abnormalities:** none described. Xq28 copy-number variants involving FAM50A have not been characterised as a cause of this disease.

---

## 5. Environmental information

There are no environmental, lifestyle or infectious causes. Not applicable.

The only environment-related findings are unrelated to the disease: lipopolysaccharide (LPS) exposure lowers FAM50A transcripts in sheep oocytes (PMID 32805644), and Kaposi sarcoma herpesvirus (KSHV) hijacks host splicing via FAM50A (PMID 40503897).

---

## 6. Mechanism and pathophysiology

### Causal chain

1. A germline hemizygous missense variant in the FAM50A XAP5 domain **results in** a stable, nuclear but **hypomorphic** FAM50A protein. *Demonstrated:* normal protein levels and localisation, plus failed zebrafish rescue (PMID 32703943).
2. Reduced FAM50A function **leads to** abnormal activity of the spliceosome C complex. *Partly inferred.* The authors call FAM50A a putative C-complex protein. IP-MS found 99 interactors and co-IP with EFTUD2 and DDX41 was reported (summary-level).
3. Abnormal splicing **results in** widespread alternative splicing, mainly use of alternative 3′ splice sites. *Demonstrated:*
   - zebrafish knockout: 477 events, 49% alternative 3′ splice site and 30% exon skipping;
   - patient lymphoblastoid cell lines (LCLs): 841 events, 53% exon skipping and 16% alternative 3′ splice site (summary-level).
4. Missplicing **leads to** a feedback rise in spliceosome transcripts and loss of neurodevelopmental transcripts. *Demonstrated in zebrafish:* 2,804 differentially expressed genes; nine of the top ten upregulated gene sets relate to mRNA processing, and the downregulated sets relate to neurodevelopment and cartilage patterning.
   - **Branch A (neural):** activation of the p53 pathway (tp53, mdm2, cdkn1a up) and more apoptosis **leads to** fewer neurons (huc:egfp, her4.1 reduced at 3 dpf). In patients this is *inferred* to cause **intellectual disability, seizures and brain anomalies**. A fam50a/tp53 double knockout did not rescue the phenotype (summary-level), so p53 is not the only driver.
   - **Branch B (cranial neural crest / cartilage):** abnormal patterning of the pharyngeal arches **leads to** shortened jaw cartilage and a wider ceratohyal angle. In patients this is *inferred* to underlie **craniofacial dysmorphism, micrognathia and cleft palate**.
   - **Branch C (epitranscriptomic, newer):** FAM50A binds METTL3 and restrains METTL3–METTL14 catalysis. Losing it **leads to** more mRNA m6A methylation, changed transcript stability and impaired proliferation. The abstract states that "pathogenic FAM50A variants linked to Armfield XLID show defective m6A regulation" (Dai L et al., *NAR* 2026, PMID 43059497; in vitro).
5. Effects across many tissues during development **result in** a multisystem congenital phenotype: short stature, small hands and feet, eye, heart and genitourinary anomalies. The link from steps 1–4 to these features is *inferred*.
6. A parallel, downstream readout is a specific **blood DNA-methylation episignature** (PMID 33498634). Whether it is causal is unknown.

### Further detail

- **Pathways and processes:** mRNA splicing via the spliceosome; the spliceosomal C complex; p53 signalling; mRNA m6A methylation; neurogenesis; cranial neural crest and pharyngeal skeleton development.
  - Suggested GO terms *[IDs to verify]*: mRNA splicing, via spliceosome; catalytic step 2 spliceosome; negative regulation of mRNA methylation; neurogenesis; cartilage development.
- **Ancestral functions:**
  - In *Chlamydomonas*, XAP5 is a transcription factor that recruits RNA polymerase II to flagellar genes (PNAS 2018, PMID 29632184; this paper has a 2021 expression of concern).
  - In fission yeast, Xap5 works with H2A.Z to suppress aberrant transcripts (PMID 24957674).
  - In mice, Xap5 activates the ciliary transcription factors FOXJ1 and RFX during spermatogenesis (eLife 2025, PMID 40009443).
  - Plant XCT/XAP5 modulates 3′ splice-site recognition (PMID 35065375).
  - Together these support a conserved role in transcription and splicing.
- **Cell types:** neurons and neural progenitors; cranial neural crest–derived chondrocytes. Suggested CL terms *[IDs to verify]*: neuron, neural progenitor cell, cranial neural crest cell, chondrocyte.
- **Not implicated:** immune, metabolic and tissue-damage mechanisms.
- **Omics datasets:** GEO GSE145711 (zebrafish RNA-seq), GSE145710 (human LCL RNA-seq), ProteomeXchange PXD017642. There are no single-cell or spatial data for this disease.
- **CRISPR screens in cancer cell lines:** FAM50A and FAM50B form a synthetic-lethal paralog pair (PMIDs 33637726, 35417719).

---

## 7. Anatomical structures affected

**Organ level**

- **Primary:** the brain (central nervous system).
- **Craniofacial:** the face, palate and jaw.
- **Eye:** anterior segment (glaucoma, Axenfeld–Rieger anomaly, keratoconus) and ocular motility (strabismus, nystagmus).
- **Musculoskeletal:** skeletal growth, hands and feet.
- **Cardiovascular:** atrial septum, ductus arteriosus, conotruncal defects.
- **Genitourinary:** kidney, penis, testis.
- **Gastrointestinal:** anus and abdominal wall hernias.
- **Endocrine:** hypothyroidism (1 case).
- **Skin:** hemangiomas.
- **Teeth.**
- Suggested UBERON labels *[IDs to verify]*: brain, cerebral white matter, corpus callosum, eye, palate, mandible, heart, kidney, hand, foot.

**Tissue and cell level**
- Nervous tissue and cartilage are involved, based on the zebrafish model.

**Subcellular level**
- FAM50A localises to the nucleus (endogenous and tagged protein; PMID 32703943). The Dai 2026 study places it on chromatin (PMID 43059497).
- Suggested GO cellular component terms *[IDs to verify]*: nucleus, spliceosomal complex, chromatin.

**Lateralisation**
- Not applicable. Features are bilateral or midline, except unilateral renal agenesis in one patient.

---

## 8. Temporal development

- **Onset:** congenital. Some patients were born preterm (34–35 weeks), and developmental delay is evident in infancy (PMID 32703943).
- **Course:** a lifelong neurodevelopmental disorder with no defined stages. Affected males in the original family "survived to old age" (PMID 10398235).
- **Possible progression:** the leukoencephalopathy in a female (PMID 42920011) raises the possibility of white-matter changes, but its natural history is unknown.
- **Remission:** none.
- **Critical period:** embryonic neurogenesis and cranial neural crest development. This is inferred from the zebrafish phenotype appearing at 2–5 days post-fertilisation.

---

## 9. Inheritance and population

- **Inheritance:** X-linked recessive, per Orphanet/PhenoDis and the 1999 pedigree (six affected males in three generations). Carrier females in the original family were unaffected: "Carrier females do not have somatic anomalies or mental impairment" (PMID 10398235).
- **Affected females:** two heterozygous females were reported in 2026. In one, the variant was expressed mainly from the paternal allele because of skewed X-inactivation (PMID 42920011).
  - This makes expression in females incomplete and variable.
  - PanelApp Australia and Genomics England note that heterozygous females may be affected, usually more mildly ([PanelApp AU](https://panelapp-aus.org/panels/250/gene/FAM50A/); [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/285/gene/FAM50A/)).
- **Penetrance:** appears complete in hemizygous males, with variable expressivity.
- **De novo variants:** 3/5 families in Lee 2020 and 1/2 females.
- **Not reported:** anticipation, founder effects, a role for consanguinity, germline mosaicism.
- **Prevalence:** fewer than 20 genotyped individuals have been published.
  - Orphanet-derived data give a prevalence of "6 cases", reflecting the original family.
  - GARD's US estimate of about 1,000 is not evidence-based.
  - Carrier frequency is unknown; the variants are absent from gnomAD.
- **Demographics:** most reported patients are Caucasian (US families; one Spanish female). The sex ratio is predominantly male.

---

## 10. Diagnostics

**Genetic testing**
- Exome or genome sequencing, or an XLID or intellectual-disability gene panel that includes FAM50A, is the route to diagnosis. PanelApp Australia rates FAM50A **Green** for intellectual disability.
- The original locus was found by linkage (LOD score 2.11 distal to DXS8011) and solved by X-exome sequencing.
- Single-gene testing is appropriate for cascade testing in families.
- Chromosomal microarray, karyotype, FISH, repeat-expansion and mitochondrial DNA testing have no specific role, apart from excluding other diagnoses.
- GTR lists the condition ([GTR C1846057](https://ncbi.nlm.nih.gov/gtr/conditions/C1846057)).

**Variant interpretation aids**
- **Methylation episignature (PMID 33498634):** a 175-CpG blood signature with a support vector machine classifier. It can resolve variants of uncertain significance. This is the main omics-based diagnostic.
- **RNA analysis:** the 2026 female case used RNA expression analysis and assessment of X-inactivation (PMID 42920011).
- **X-inactivation studies:** useful for evaluating females.

**Supportive investigations**
- Brain MRI, which may show ventriculomegaly, white-matter loss, thin corpus callosum or leukoencephalopathy.
- EEG for seizures.
- Ophthalmological exam for glaucoma, strabismus and keratoconus.
- Echocardiogram.
- Renal ultrasound.
- Thyroid function tests.
- These are inferred from the phenotype spectrum; no guideline exists.

**Clinical criteria and differential diagnosis**
- There are no formal diagnostic criteria.
- Differential diagnosis: other XLID syndromes, especially other Xq28 disorders, and other spliceosomopathies. Features that suggest Armfield syndrome are short stature, small hands and feet, glaucoma or strabismus, cleft palate and seizures together.

**Screening**
- There is no newborn screening. Carrier and cascade testing of female relatives is possible once the familial variant is known.

---

## 11. Outcome and prognosis

- **Survival:**
  - Variable. One male died at 19 in status epilepticus, while "others have survived to old age" (PMID 10398235).
  - The oldest genotyped males in Lee 2020 were in their 20s.
  - No survival statistics exist.
- **Morbidity:**
  - Mild to severe intellectual disability (IQ <50 to 66).
  - Absent speech in some.
  - Seizures.
  - Need for special education.
  - Non-ambulation in 1/6.
  - Feeding difficulty.
- **Complications:** status epilepticus, obstructive sleep apnoea, and glaucoma-related vision loss (inferred).
- **Prognostic factors:** none established. Cardiac and epileptic complications are the likely drivers of mortality (inferred).
- **Biomarkers:** no prognostic biomarkers. The episignature is diagnostic only.

---

## 12. Treatment

No disease-specific therapy, clinical trial, gene therapy or RNA therapy exists. ClinicalTrials.gov was not searched successfully in this session, and no trials were found in the literature. Management is supportive and symptom-based; these recommendations are inferred from the phenotypes, as no guideline exists.

| Need | Intervention | Suggested NCIT term *[ID to verify]* |
|---|---|---|
| Seizures | Antiseizure medication | Anticonvulsant Agent |
| Glaucoma | IOP-lowering drops or surgery | Glaucoma surgery |
| Strabismus | Ophthalmologic care and surgery | Strabismus surgery |
| Cleft palate; heart defects; imperforate anus; cryptorchidism | Surgical repair (cleft palate repair, cardiac surgery, orchiopexy) | Surgical Procedure |
| Feeding problems | Gastrostomy and nutritional support | Gastrostomy |
| Development | Physical, occupational and speech therapy; special education | Physical Therapy; Speech Therapy; Occupational Therapy |
| Behaviour and sleep | Behavioural management; sleep apnoea evaluation | Behavioral Intervention |
| Hypothyroidism | Thyroid hormone replacement | — |

**Pharmacogenomics:** none.

**Future therapeutic angle (speculative):** the hypomorphic mechanism and the m6A finding (PMID 43059497) could in principle suggest METTL3-targeted modulation. No preclinical data support this.

---

## 13. Prevention

- **Primary prevention:** not possible beyond reproductive options.
- **Genetic counselling:**
  - A carrier mother has a 50% risk of passing the variant on with each pregnancy; affected male offspring are expected to be affected.
  - Prenatal diagnosis and preimplantation genetic testing are possible once the familial variant is known.
  - For apparently de novo cases, the recurrence risk is low but not zero.
- **Tertiary prevention:** surveillance for seizures, glaucoma, heart and kidney anomalies, thyroid problems and sleep apnoea (inferred).
- **Not applicable:** vaccines, prophylactic medications and public-health measures.

---

## 14. Other species and natural disease

- **Naturally occurring disease:** no naturally occurring FAM50A disease has been reported in animals (OMIA was not queried successfully).
- **Orthologues:**
  - Zebrafish fam50a: 339 amino acids, 86% identity and 93% similarity to the human protein (PMID 32703943).
  - Mouse Fam50a: MGI:1351626 ([MGI](https://www.informatics.jax.org/marker/MGI:1351626)).
  - Drosophila, *C. elegans* and *S. pombe* orthologues share the conserved Asp255 motif.
  - *Chlamydomonas* XAP5 (PMID 29632184).
  - *Arabidopsis* XCT (PMID 18515502).
- **Conservation:** the conserved roles in transcription and splicing support a deeply conserved mechanism.
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

| Model | Description | Recapitulation | Source |
|---|---|---|---|
| **Zebrafish fam50a knockout** | CRISPR alleles KO1 (11+5 bp deletion) and KO2 (4 bp deletion) in exons 6/7 disrupting the XAP5 domain; no mRNA or protein | Abnormal brain, eye and cartilage development by 5 dpf; lethal by about 6 dpf; reduced neurogenesis; p53 activation; abnormal pharyngeal skeleton (wider ceratohyal angle, p=5.3E−13); missplicing | PMID 32703943 |
| **Zebrafish morphant + human mRNA rescue** | Splice-blocking morpholino; WT vs variant human FAM50A mRNA | Functional assay: all five patient variants are hypomorphic | PMID 32703943 |
| **Patient LCLs** | EBV-transformed lymphoblastoid cell lines | Transcriptome and splicing changes (summary-level); normal protein levels | PMID 32703943 |
| **Mouse Xap5 germ-cell knockout** | Germ-cell deletion | Male infertility from meiotic prophase arrest; affects ciliary transcription programmes; no neurodevelopmental phenotype reported | PMID 40009443 |
| **Mouse ameloblast cells / tooth germ** | Fam50a functional studies | Fam50a promotes ameloblast differentiation via Runx2. Possibly relevant to the patients' hypodontia (inferred) | PMID 28574578 |
| **Human cell lines** | FAM50A depletion; TurboID proteomics; GLORI m6A mapping | METTL3–METTL14 restraint; Armfield variants defective | PMID 43059497 |
| **Non-vertebrate models** | *Chlamydomonas*, *S. pombe*, *Arabidopsis* | Mechanistic only (transcription, splicing) | PMIDs 29632184, 24957674, 35065375 |

**Limitations of the models:**
- The zebrafish knockout is a complete null and lethal, whereas patients carry hypomorphic missense variants.
- There is no mouse model of the neurodevelopmental disease, and no knock-in of a patient variant.
- There are no iPSC-derived neurons or organoids.

**Resources:** ZFIN, MGI, GEO GSE145710/GSE145711, ProteomeXchange PXD017642.

---

## Key citations

| PMID | Reference | Type |
|---|---|---|
| 10398235 | Armfield K et al. *Am J Med Genet* 1999;85:236–42. Original family; Xq28 linkage. | Human clinical |
| 32703943 | Lee YR et al. *Nat Commun* 2020;11:3698. FAM50A discovery; zebrafish; spliceosomopathy. | Human + zebrafish + in vitro |
| 33498634 | Haghshenas S et al. *Int J Mol Sci* 2021;22:1111. DNA-methylation episignature. | Human, epigenomic |
| 42920011 | Cotrina-Vinagre FJ et al. *Neurol Sci* 2026;47:885. Heterozygous females; skewed XCI; leukoencephalopathy. | Human clinical |
| 43059497 | Dai L et al. *Nucleic Acids Res* 2026. FAM50A restrains METTL3–METTL14; Armfield variants defective. | In vitro |
| 40009443 | eLife 2025. Xap5 and Xap5l in mouse spermatogenesis. | Mouse |
| 10534398 | *Genomics* 1999. Human and mouse XAP-5 and X5L retroposon. | Molecular |
| 29632184; 24957674 | XAP5 in *Chlamydomonas* (transcription factor) and *S. pombe* (H2A.Z). | Non-vertebrate models |
| 28574578 | Kim Y et al. *J Cell Physiol* 2018. Fam50a and Runx2 in ameloblasts. | Mouse cells |
| 33637726; 35417719 | CRISPR paralog screens: FAM50A/FAM50B. | Cancer cell lines |

**Gaps:**
- ICD codes, the HGNC ID and current ClinVar classifications were not retrieved.
- Most HPO, GO, CL, UBERON and NCIT IDs need verification against the ontologies.
- Lee 2020 is internally inconsistent: its text says nine affected males but its table lists six, and the ages and inheritance statements differ between text and table.
- The Dai 2026 full text was not accessible, so the specific Armfield variants it tested are unknown.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 20 |
| On topic | 10 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:43059497` *(abstract only)*: "pathogenic FAM50A variants linked to Armfield XLID show defective m6A regulation"
  - closest text in source: "Furthermore, pathogenic FAM50A variants associated with Armfield X-linked intellectual disability exhibited defective m6A regulation and impaired cellular functions"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 7 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0010284` (4 mentions) - the report calls it "MONDO"; MONDO calls it **Armfield syndrome**

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `ORDO:85276` (2 mentions)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0010284` (4 mentions)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `EXT_ID`, `OMIM`, `ORPHA`, `MGI`.