---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T16:45:55.547277'
end_time: '2026-12-24T16:51:10.918775'
duration_seconds: 315.37
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Marbach-Schaaf Neurodevelopmental Syndrome
  mondo_id: MONDO:0859214
  category: Mendelian
  causal_genes: PRKAR1B
  omim_id: OMIM:619680
  synonyms: MASNS; PRKAR1B-related Marbach-Schaaf neurodevelopmental syndrome; PRKAR1B-related
    neurodevelopmental disorder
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
  web_search_requests: 18
  num_turns: 26
  total_cost_usd: 1.5849361100000001
  session_id: 9447afe2-5adf-42d1-b2ff-9fa3be5b11fb
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 30
  retrieval_calls: 27
  assistant_text_blocks: 9
citation_count: 25
reference_validation:
  total_references: 10
  verified: 9
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.1
  quotes_checked: 3
  quotes_valid: 2
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:7568030
  relevance_assessed: 9
  on_topic: 8
  unresolved_references:
  - DOI:10.1038/s41436-021-01152-7
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 6
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 1
  labels_variant: 1
  not_configured: 3
  not_configured_terms:
  - OMIM:619680
  - MGI:97759
  - RGD:3392
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Marbach-Schaaf Neurodevelopmental Syndrome
- **MONDO ID:** MONDO:0859214 (if available)
- **Causal gene(s):** PRKAR1B
- **OMIM:** OMIM:619680
- **Synonyms:** MASNS; PRKAR1B-related Marbach-Schaaf neurodevelopmental syndrome; PRKAR1B-related neurodevelopmental disorder
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Marbach-Schaaf Neurodevelopmental Syndrome** covering all of the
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

I'll research this disease now, starting with the key sources. Let me load the WebSearch tool and run several searches in parallel.

Let me retrieve the primary paper and additional sources in parallel.

The PMC page is bot-blocked. Let me try the open-access full texts (eScholarship and medRxiv preprint) and gather more sources.

Let me check the proxy README for the PMC/full-text fetch issue, and fetch the accessible NORD and humandiseasegenes pages.

Let me try fetching directly via curl through the proxy with the CA bundle.

Bash network commands require interactive approval, which isn't available here. WebSearch is working well and returning detailed quoted extractions, so I'll rely on targeted searches to fill in the remaining specifics.

I now have a correction on mechanism (decreased basal PKA activity). Let me gather the remaining details: the 2022 phenotype paper, the distinct neurodegenerative disorder, mouse models, and verify the Cushing claim.

Let me verify the endocrine/Cushing claim and get the HGNC ID and Orphanet number.

I have enough well-sourced material to write the report. Full-text of several primary papers was bot-blocked, but WebSearch returned detailed quoted extractions from them; I'll flag where details couldn't be verified. Writing the report now.

---

# Research Report: Marbach–Schaaf Neurodevelopmental Syndrome (MASNS)

**Interpretation / scope note:** This report covers the *PRKAR1B*-related neurodevelopmental disorder (MONDO:0859214; OMIM:619680), caused by heterozygous variants in **PRKAR1B** (HGNC:9390), the gene encoding the type I-β regulatory subunit (RIβ) of cAMP-dependent protein kinase A. This must be carefully distinguished from two other, separate *PRKAR1B*-associated conditions discussed in the literature: (1) an adult late-onset **neurodegenerative disorder** with neuronal intermediate-filament inclusions caused by the p.Leu50Arg variant (Wong et al. 2014, PMID 24722252), and (2) a preliminary association with **adrenocortical disease / Cushing syndrome** (Berthon/Stratakis group, Genetics in Medicine 2021). Neither of those is MASNS. Where sources conflated them, I note it.

**Evidence-access caveat:** The full texts of the key primary papers (PMC8354857, eScholarship, medRxiv, Wiley) were blocked to automated retrieval in this session (bot-check / proxy refusal / HTTP 403). The clinical and molecular details below were obtained through search-engine extraction of those same sources with verbatim quotes where available. Primary identifiers (PMIDs, DOIs) were retrieved. Claims I could not verify to the sentence level are explicitly flagged.

---

## 1. Disease Information

**Overview.** Marbach–Schaaf neurodevelopmental syndrome (MASNS) is an ultra-rare autosomal dominant (predominantly de novo) Mendelian neurodevelopmental disorder caused by heterozygous variants in **PRKAR1B**. It is characterized by global developmental delay, speech/language delay, variable intellectual disability, motor-planning deficits (apraxia/dyspraxia), behavioral anomalies (autistic features, ADHD, anxiety), and a distinctive feature of reduced sensitivity to pain, particularly in carriers of the recurrent p.Arg335Trp variant. The syndrome was first delineated by Marbach, Schaaf and colleagues in 2021 ([PMID 33833410](https://www.pubmed.gov/33833410/); [Nature/GIM](https://www.nature.com/articles/s41436-021-01152-7)).

**Key identifiers:**
- **MONDO:** MONDO:0859214 (Marbach-Schaaf neurodevelopmental syndrome) — per the DrugMap disease record ([drugmap.idrblab.net](https://drugmap.idrblab.net/data/disease/details/DIS9T3AO)).
- **OMIM:** 619680 ([KEGG H02728](https://www.kegg.jp/entry/H02728+-ja); DrugMap; PanelApp).
- **UMLS CUI:** C5562050; **NCBI MedGen** concept C5562050 ([git.lsit MedGen mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/src/branch/main/www.ncbi.nlm.nih.gov/medgen/C5562050/index.html)).
- **Gene:** PRKAR1B, HGNC:9390, NCBI Gene ID 5575, Ensembl ENSG00000188191 ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/19085); [Atlas of Genetics Oncology](https://atlasgeneticsoncology.org/gene/41850/)).
- **Orphanet / ICD-11:** NORD links to an Orphanet summary, but I could **not retrieve a specific ORPHA number or an ICD-11 code** in this session — these remain to be confirmed from Orphanet/WHO directly.
- **MeSH:** No dedicated MeSH descriptor was retrieved; the condition is indexed under the broader neurodevelopmental disorder terms.

**Synonyms:** MASNS; PRKAR1B-related Marbach-Schaaf neurodevelopmental syndrome; PRKAR1B-related neurodevelopmental disorder; "neurodevelopmental disorder with autism spectrum disorder, apraxia, and insensitivity to pain" (descriptive title from the founding paper).

**Data source type:** Information is derived from **aggregated small case series of individually described patients** (6 + 7 + 12 individuals across three papers), not from EHR-scale or disease-level epidemiological registries. The knowledge base is built from deep-phenotyped individual patients reported in the genetics literature.

---

## 2. Etiology

**Primary cause — genetic.** MASNS is a monogenic disorder caused by heterozygous pathogenic variants in **PRKAR1B**. Two molecular mechanisms are now recognized:
1. **De novo missense variants** clustering in the cyclic nucleotide-binding (CNB) A and B domains (the original and dominant mechanism) ([PMID 33833410](https://www.pubmed.gov/33833410/)).
2. **Whole-gene/heterozygous deletions** including PRKAR1B, reported in 2 individuals in the 2026 Burkart case series, "supporting haploinsufficiency as a possible mechanism of disease" ([PMID 41163438](https://pubmed.ncbi.nlm.nih.gov/41163438/); [Clinical Genetics 109(4):679–696](https://onlinelibrary.wiley.com/doi/10.1111/cge.70094)).

**Genetic risk factors.** The disease is caused directly by the variant; there are no established susceptibility loci or modifier genes specific to MASNS. The strongest statistical support came from large neurodevelopmental cohorts: Marbach et al. report "a significant enrichment of de novo missense variants in PRKAR1B in a large sample of 31,058 trio-exomes of children with developmental disorders and their unaffected parents" (this refers to the Kaplanis/DDD meta-analysis cohort) ([PMID 33833410](https://www.pubmed.gov/33833410/)).

**Environmental risk factors / protective factors / gene–environment interactions:** **None described.** As a de novo dominant Mendelian disorder, there are no reported environmental, lifestyle, infectious, dietary, or protective factors, and no gene–environment interaction data. (Not applicable.)

---

## 3. Phenotypes

Phenotype data come from three cohorts: Marbach 2021 (n=6; [PMID 33833410](https://www.pubmed.gov/33833410/)), Marbach 2022 (n=7, all p.Arg335Trp; [PMID 35789103](https://pubmed.ncbi.nlm.nih.gov/35789103/)), and Burkart 2026 (n=12; [PMID 41163438](https://pubmed.ncbi.nlm.nih.gov/41163438/)).

| Phenotype | Type | Frequency / notes | Suggested HPO |
|---|---|---|---|
| Global developmental delay | clinical sign | All 6/6 in founding cohort; core feature across cohorts ("Global developmental delay, autism spectrum disorder, and apraxia/dyspraxia were reported in all six") | HPO term to verify (global developmental delay) |
| Speech/language delay | clinical sign | Core feature; MedGen summary: "global developmental delay with speech delay"; NORD lists speech delay | to verify |
| Intellectual disability | clinical sign | Variable; present in subset | to verify |
| Apraxia / dyspraxia (motor planning) | clinical sign | 6/6 in founding cohort; "all patients showed delayed development of fine motor skills"; gross motor delay 4/7 (2022) | to verify |
| Reduced/absent pain sensitivity | clinical sign | 3/3 c.1003C>T carriers (2021); "appeared to varying degrees in most" of 2022 cohort; listed as variable feature in MedGen | to verify (pain insensitivity) |
| Autism spectrum disorder | behavioral | Prominent in 2021 cohort; **reappraised downward** — only 1/7 formally diagnosed in 2022 ("only one of the seven patients...was formally diagnosed with ASD, while ASD-like features were described in others") | to verify |
| Behavioral anomalies (ADHD, anxiety) | behavioral | Reported; NORD lists ADHD and anxiety | to verify |
| Muscular hypotonia | clinical sign | Neonatal hypotonia + poor suck in patients #4 and #6 (2022); **7/11 in Burkart cohort** | **HP:0001252 (muscular hypotonia)** — retrieved |
| Sleep disturbances | symptom | Listed as variable feature (MedGen) | to verify |
| Motor regression | clinical sign | 1 male patient, onset ~6 months (2022) | to verify |
| Mild/nonspecific dysmorphism | physical | "no consistent pattern"; recurrent: short/upturned nose (4), short philtrum (4), thin/small lips (4) (2022) | to verify |
| Increased body weight | physical | New finding reported in Burkart 2026 | to verify |
| Brain imaging abnormalities | lab/imaging | "some have had brain imaging abnormalities" (NORD); specific MRI findings not retrievable from the 2022 full text | to verify |

**Ontology discipline note:** Of the HPO terms above, only **HP:0001252 (muscular hypotonia)** was directly retrieved (quoted from the Burkart source). The other HPO IDs are deliberately **left unverified** rather than guessed, per the requirement to cite only looked-up identifiers.

**Onset / severity / progression:** Onset is in infancy/early childhood (developmental delay recognized in the first years). Severity is **variable** ("Presentation varies a lot between people" — NORD). The disorder is **static/non-progressive** developmentally (a neurodevelopmental, not neurodegenerative, condition) — importantly distinguishing it from the adult-onset p.Leu50Arg neurodegenerative disorder.

**Quality-of-life impact:** No formal QoL instrument (EQ-5D/SF-36/PROMIS) data were found. Impact is inferred from the need for lifelong multidisciplinary support (speech, PT, OT, behavioral therapy) and reduced pain sensitivity creating an injury-safety concern.

---

## 4. Genetic / Molecular Information

**Causal gene:** PRKAR1B (HGNC:9390; Gene ID 5575; Ensembl ENSG00000188191), located at **chromosome 7p22.3** (NC_000007.14, ~549,197–728,934, complement strand) ([NCBI GTR genes/5575](https://ncbi.nlm.nih.gov/gtr/genes/5575); [Atlas of Genetics](https://atlasgeneticsoncology.org/gene/41850/)). The protein is the **cAMP-dependent protein kinase type I-β regulatory subunit (RIβ)**, UniProt **P31321**, 381 amino acids, ~43.1 kDa ([DrugBank P31321](https://go.drugbank.com/polypeptides/P31321)).

**Pathogenic variants (MASNS):**
- **c.1003C>T; p.(Arg335Trp)** — recurrent de novo variant; transcript NM_001164760. Carried by 4/6 in 2021 and all 7/7 in 2022. This is the mutational hotspot of the syndrome ([PMID 33833410](https://www.pubmed.gov/33833410/); [PMID 35789103](https://pubmed.ncbi.nlm.nih.gov/35789103/)).
- **c.586G>A; p.(Glu196Lys)** — missense (2021).
- **c.500_501delAAinsTT; p.(Gln167Leu)** — delins (2021).
- Additional **missense variants in CNB-A and CNB-B domains** and **whole-gene deletions** (2026 Burkart) ([PMID 41163438](https://pubmed.ncbi.nlm.nih.gov/41163438/)).

**Variant classification:** Pathogenic / likely pathogenic by ACMG criteria (de novo occurrence, recurrence, functional data, absence from controls). "De novo origin...could be confirmed in five of six individuals" (2021).

**Variant type/class:** Predominantly **missense** clustering in cyclic nucleotide-binding domains; plus **copy-number loss (deletions)**.

**Allele frequency:** The causal variants are absent/ultra-rare in population databases. Gene-level constraint (gnomAD v2.1.1, via aggregators): **pLI ≈ 0.179** (LoF-tolerant), LoF observed/expected ≈ 0.26; **missense Z ≈ 2.08** (observed 171 vs expected 267, o/e ≈ 0.64 — modest missense constraint) ([genebe.net](https://genebe.net/gene/hg38/PRKAR1B); [PanelApp Australia](https://panelapp-aus.org/panels/137/gene/PRKAR1B)). This profile is consistent with a gene where **missense (not simple LoF) is the primary disease mechanism**, though the 2026 deletion cases indicate dosage sensitivity as well.

**Somatic vs germline:** Germline (constitutional, de novo). No somatic/cancer role in MASNS.

**Functional consequence:** See Section 6. In vitro, the MASNS missense variants (including p.Arg335Trp) produced **significantly decreased basal PKA enzymatic activity** — pointing to a deleterious/loss-of-function-type effect on PKA function rather than classic gain of function.

**Modifier genes / epigenetics / chromosomal abnormalities:** No MASNS-specific modifier genes, methylation episignature, or large chromosomal rearrangements beyond the reported 7p22.3 deletions have been described.

---

## 5. Environmental Information

**Not applicable.** MASNS is a de novo monogenic disorder. No environmental factors, toxins, lifestyle factors, or infectious agents are implicated in causation or triggering.

---

## 6. Mechanism / Pathophysiology

**Causal chain (initiating lesion → clinical manifestation):**

1. A **de novo heterozygous missense variant** (most often c.1003C>T → p.Arg335Trp) arises in *PRKAR1B*, or one allele is deleted → **leads to** an altered or reduced-dose RIβ regulatory subunit.
2. RIβ is the regulatory subunit that, in the inactive PKA holoenzyme, binds and inhibits the catalytic (C) subunits; cAMP binding to RIβ's two tandem CNB domains normally releases the C subunits → the variants sit within/near these **cyclic nucleotide-binding domains**, **resulting in** abnormal regulation of the catalytic subunits.
3. In vitro, this **results in significantly decreased basal PKA enzymatic activity** in lysates of HEK293 cells expressing each variant construct ("revealed significantly decreased basal PKA enzymatic activity in lysates of cells transfected with each of the three variant-harboring constructs (ANOVA, p = 0.0012)"; total cAMP-stimulated activity trend p=0.060) ([PMID 33833410](https://www.pubmed.gov/33833410/)). *The authors read this as "supporting...a deleterious effect...on PKA function."*
4. Because **RIβ is predominantly expressed in brain** — "primarily expressed in the brain...with the highest levels of expression in the cerebral cortex and hypothalamus," and "demonstrated during human embryonal development" — dysregulated PKA signaling **leads to** disordered neurodevelopment (branch: neuronal cAMP/PKA signaling affects synaptic plasticity, neurite outgrowth, and gene transcription via CREB).
5. Disrupted neuronal cAMP–PKA signaling **results in** the clinical phenotype: developmental delay, speech/motor-planning deficits, behavioral features, and altered nociceptive processing (reduced pain sensitivity) — the latter *inferred* to reflect PKA's established role in pain/nociceptor sensitization pathways, though the exact neural substrate in MASNS is **not demonstrated**.

**Branch — deletion/haploinsufficiency mechanism:** For whole-gene deletions, reduced RIβ dosage is proposed to converge on the same downstream PKA dysregulation ("supporting haploinsufficiency as a possible mechanism") ([PMID 41163438](https://pubmed.ncbi.nlm.nih.gov/41163438/)).

**Upstream vs downstream:** Upstream = the *PRKAR1B* lesion and altered RIβ; midstream = dysregulated cAMP/PKA catalytic activity and localization (RIβ normally "serves as cAMP receptor and facilitates spatial localization of PKA...by binding A-Kinase anchoring proteins (AKAPs)"); downstream = altered neuronal signaling/plasticity and clinical features.

**Molecular pathways:** cAMP–PKA signaling cascade (CHEBI concept: cyclic AMP — ID to verify). **Cell types/processes involved:** central neurons (cortex, hypothalamus); synaptic plasticity. Mouse RIβ (Prkar1b) knockouts show "a severe deficit in LTD and depotentiation at the Schaffer collateral-CA1 synapse," establishing RIβ's specific role in hippocampal synaptic plasticity ([Brandon et al., see MGI 97759](https://www.informatics.jax.org/marker/MGI%3A97759); [PMID 7568030](https://api-pubmed-ncbi.laibokeji.com/7568030)).

**Protein dysfunction:** For MASNS missense variants — impaired regulatory control of PKA (reduced basal activity). (Contrast: the *neurodegenerative* p.Leu50Arg variant acts by disrupting RIβ homodimerization → aggregation, a different mechanism — [Brain 2014, PMID 24722252](https://pubmed.ncbi.nlm.nih.gov/24722252/); [Benjamin-Zukerman et al. 2024, PMC11531844](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11531844/).)

**Metabolic / immune / omics / single-cell / CRISPR data:** None specific to MASNS were retrieved. (Not available.)

**Ontology discipline note:** GO (e.g., cAMP-dependent protein kinase activity), CL (neuron), UBERON (cerebral cortex, hypothalamus), and CHEBI (cAMP) terms are conceptually applicable but their exact IDs were **not looked up** in this session and are therefore not asserted here.

---

## 7. Anatomical Structures Affected

- **Organ/system level:** Primarily the **central nervous system / brain**; body system = nervous system. RIβ expression is highest in **cerebral cortex** and **hypothalamus** ([Protein Atlas](https://www.proteinatlas.org/ENSG00000188191-PRKAR1B/brain); quoted in [PMID 33833410](https://www.pubmed.gov/33833410/)).
- **Tissue/cell level:** Neural tissue; **neurons** (cortical and hippocampal neurons implicated by model-organism synaptic-plasticity data). The Human Protein Atlas notes "Low human brain regional specificity" at the broader regional level.
- **Secondary involvement:** Neonatal hypotonia and poor suck implicate neuromuscular tone; motor-planning circuits (apraxia); nociceptive pathways (reduced pain). No primary non-neural organ involvement is established in MASNS.
- **Subcellular level:** cAMP–PKA signaling is cytoplasmic/membrane-associated via AKAP anchoring; RIβ localizes PKA within the cell.
- **Lateralization:** Manifestations are bilateral/generalized (a diffuse neurodevelopmental process), not lateralized.

UBERON/CL CURIEs (brain, cerebral cortex, hypothalamus, neuron) are applicable but **not asserted without lookup**.

---

## 8. Temporal Development

- **Onset:** Congenital/early infancy; developmental delay recognized in the first years of life. Neonatal signs (hypotonia, poor suck) in a subset.
- **Onset pattern:** Chronic, insidious (developmental).
- **Progression:** **Static / non-progressive** neurodevelopmental disorder (not neurodegenerative). Developmental skills are delayed but the condition is not described as regressing, aside from one reported patient with early motor regression (2022).
- **Disease course/duration:** Lifelong, chronic.
- **Remission:** None (developmental disorder); no spontaneous or treatment-induced remission.
- **Critical periods:** Early childhood is the window for developmental/behavioral/therapeutic intervention (inferred from standard neurodevelopmental practice; no MASNS-specific intervention-window data).

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal dominant, **predominantly de novo** ("de novo origin...confirmed in five of six individuals") ([PMID 33833410](https://www.pubmed.gov/33833410/)).
- **Epidemiology:** **Ultra-rare**; prevalence/incidence **unknown**. Patient-facing resources describe ~25 individuals identified worldwide as of ~2025 ([NORD](https://rarediseases.org/rare-diseases/marbach-schaaf-neurodevelopmental-syndrome/)). Published cohorts total roughly 25 (6 + 7 + 12).
- **Penetrance/expressivity:** Appears highly penetrant for a neurodevelopmental phenotype in reported carriers, with **variable expressivity** (severity and feature profile differ markedly between individuals).
- **Recurrent variant:** p.Arg335Trp is a mutational hotspot (a recurrent de novo site), not a founder allele.
- **Genetic anticipation / mosaicism / consanguinity / founder effects / carrier frequency:** Not applicable / not reported (de novo dominant; no repeat expansion; no recessive carrier model).
- **Population demographics / sex ratio / geographic distribution:** No ethnic predilection, sex bias, or geographic clustering has been established given the small numbers.

---

## 10. Diagnostics

- **Primary diagnostic modality — genetic testing.** Diagnosis is molecular. Most cases were identified by **trio exome sequencing (WES)** in developmental-disorder cohorts; **whole-genome sequencing (WGS)** and **chromosomal microarray / CMA** are relevant for detecting the **whole-gene deletions** reported in 2026 ([PMID 41163438](https://pubmed.ncbi.nlm.nih.gov/41163438/) — authors conclude "both sequence and copy number variants should be considered in diagnostic testing"). **ID/autism/neurodevelopmental gene panels** including PRKAR1B are offered (the gene is on Genomics England PanelApp intellectual-disability panels — [PanelApp](https://panelapp.genomicsengland.co.uk/panels/285/gene/PRKAR1B/)). Single-gene testing is appropriate for the recurrent p.Arg335Trp or for cascade confirmation.
- **Clinical evaluation:** Developmental/cognitive assessment, speech and motor evaluation, behavioral (ASD/ADHD) assessment, and brain MRI (abnormalities in some). Reduced pain sensitivity is a clinically distinctive pointer.
- **Biomarkers / lab tests / electrophysiology / biopsy:** No disease-specific biochemical biomarker, blood test, or pathognomonic histopathology exists; PKA-activity assays are a **research** tool, not a clinical diagnostic.
- **Differential diagnosis:** Other monogenic intellectual-disability/ASD syndromes; conditions with congenital insensitivity to pain; and critically, the **adult-onset PRKAR1B neurodegenerative disorder (p.Leu50Arg)**, which is a distinct, later-onset, progressive entity.
- **Screening:** No newborn/population screening. Prenatal/cascade testing is possible once a familial variant is known (though most cases are de novo).

NCIT/LOINC CURIEs for tests are applicable but were **not looked up**.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** MASNS is **not reported to shorten life expectancy**; it is a static neurodevelopmental disorder without described disease-specific mortality.
- **Morbidity/function:** Principal burden is lifelong cognitive, speech, motor-planning, and behavioral disability, with variable severity. Reduced pain sensitivity carries an **injury/safety risk** (unrecognized injuries).
- **Disease course:** Non-progressive; complications are those of the neurodevelopmental phenotype (learning, communication, behavior) plus feeding/tone issues in infancy for some.
- **Prognostic factors:** Formal prognostic models/biomarkers are **not available** given the small cohort; outcome appears driven by baseline developmental severity.
- **QoL measures:** No validated instrument data retrieved.

---

## 12. Treatment

- **No disease-specific or curative therapy exists.** Management is **symptomatic and supportive/rehabilitative** (NORD): speech therapy, physical therapy, occupational therapy, and behavioral therapy, with **medications targeting comorbidities** — e.g., ADHD, anxiety, or seizures when present ([NORD](https://rarediseases.org/rare-diseases/marbach-schaaf-neurodevelopmental-syndrome/)).
- **Pharmacotherapy:** Symptom-directed only (no PRKAR1B-targeted drug). No pharmacogenomic guidance specific to MASNS.
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** None approved or in trials for MASNS. (Not applicable at present.)
- **Surgical/interventional:** None specific.
- **Monitoring note:** NORD mentions that endocrinology follow-up (for possible ACTH-independent Cushing syndrome) may be advised. **This should be treated with caution:** the PRKAR1B–adrenal/Cushing link rests on a single preliminary study in adrenocortical-disease patients (not MASNS patients), and I found **no evidence that MASNS patients themselves have documented cortisol/adrenal abnormalities** ([ScienceDirect, Genetics in Medicine 2021](https://www.sciencedirect.com/science/article/pii/S1098360021025156)). This recommendation appears precautionary/unverified for MASNS.
- **Experimental treatments:** No MASNS-specific ClinicalTrials.gov entries were retrieved.
- **Treatment outcomes / side effects / algorithms:** No MASNS-specific efficacy data; care follows general neurodevelopmental-disorder guidelines.

NCIT CURIEs for interventions (e.g., speech therapy, physical therapy) are applicable but **not looked up**.

---

## 13. Prevention

- **Primary prevention:** None possible for a de novo dominant disorder.
- **Secondary prevention:** Early developmental intervention/therapies to optimize function; injury-prevention measures given reduced pain sensitivity.
- **Tertiary prevention:** Management of comorbidities (behavioral, seizures); the precautionary endocrine monitoring noted above (unverified relevance).
- **Genetic counseling:** Recommended. Recurrence risk for parents of a de novo case is low but non-zero (germline mosaicism possible, as for any de novo variant). Prenatal/preimplantation testing is feasible if a familial variant is known. An affected individual would have 50% transmission risk (autosomal dominant), though reproduction data are lacking given rarity.
- **Immunization / public-health / environmental interventions:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** PRKAR1B is conserved; mouse ortholog **Prkar1b** (MGI:97759 — [MGI](https://www.informatics.jax.org/marker/MGI%3A97759)); rat ortholog *Prkar1b* ([RGD:3392](https://rgd.mcw.edu/rgdweb/report/gene/main.html?id=3392)). (NCBITaxon CURIEs applicable but not looked up.)
- **Natural disease in other species:** No naturally occurring MASNS-equivalent disorder in companion animals or wildlife was retrieved (OMIA not confirmed). (Not available.)
- **Comparative biology:** The protein and its PKA role are evolutionarily conserved across vertebrates; the mouse/rat models (below) model the gene's neural function, not a naturally occurring animal disease.
- **Zoonotic/transmission:** Not applicable (genetic disorder).

---

## 15. Model Organisms

- **Mouse (Mus musculus), Prkar1b knockout (RIβ null):** The foundational model. RIβ-null mice show **"a severe deficit in LTD and depotentiation at the Schaffer collateral-CA1 synapse"** in hippocampal slices, with "a compensatory increase in the related RIα protein and a lack of detectable changes in total PKA activity" that does not rescue hippocampal plasticity. MGI summary: homozygous nulls have "reduced LTD and LTP in specific CNS tracts, but normal neuroanatomy and behavior" ([MGI:97759](https://www.informatics.jax.org/marker/MGI%3A97759); original knockout PMID 7568030). **Model strengths:** defines RIβ's non-redundant role in synaptic plasticity. **Limitations:** the KO models loss of function/absence, whereas MASNS is largely caused by missense variants; behavior is grossly normal, so it does not fully recapitulate the human neurodevelopmental phenotype.
- **Rat (Rattus norvegicus) Prkar1b mutant:** A 2021 Scientific Reports study found mutant rats "exhibited decreased freezing time following contextual and cued fear conditioning, as well as increased exploratory behavior in the open field," suggesting "hippocampal and amygdala roles of this subunit differ between mice and rats" ([Scientific Reports 2021, DOAJ](https://doaj.org/article/5803a07e6fba4723b14dc1cd62900d0b)). Shows species-dependent behavioral consequences.
- **Note on the neurodegenerative model:** A p.Leu50Arg knock-in mouse was generated to study RIβ **aggregation** in the *neurodegenerative* disorder (Benjamin-Zukerman et al. 2024, [PMC11531844](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11531844/)) — relevant to a different PRKAR1B disease, **not** MASNS.
- **Cellular/in vitro models:** HEK293 cells transfected with wild-type vs variant PRKAR1B constructs were used for the PKA-activity (kemptide) assays underpinning the MASNS functional data ([PMID 33833410](https://www.pubmed.gov/33833410/)). No MASNS-specific iPSC/organoid model was retrieved.

---

## Key References

1. Marbach F, Schaaf CP, et al. **Variants in PRKAR1B cause a neurodevelopmental disorder with autism spectrum disorder, apraxia, and insensitivity to pain.** *Genetics in Medicine* 2021;23(8):1465–1473. PMID **33833410**; DOI 10.1038/s41436-021-01152-7. [[Nature/GIM]](https://www.nature.com/articles/s41436-021-01152-7) [[PubMed]](https://www.pubmed.gov/33833410/)
2. Marbach F, et al. **Phenotypic characterization of seven individuals with Marbach–Schaaf neurodevelopmental syndrome.** *Am J Med Genet A* 2022;188(9):2627–2636. PMID **35789103**. [[Wiley]](https://onlinelibrary.wiley.com/doi/10.1002/ajmg.a.62884)
3. Burkart S, et al. **Expansion of the Phenotypic and Genotypic Spectrum for PRKAR1B-Related Marbach–Schaaf Neurodevelopmental Syndrome: A Case Series.** *Clinical Genetics* 2026;109(4):679–696. PMID **41163438**; DOI 10.1111/cge.70094. [[Wiley]](https://onlinelibrary.wiley.com/doi/10.1111/cge.70094)
4. Wong TH, et al. **PRKAR1B mutation associated with a new neurodegenerative disorder with unique pathology.** *Brain* 2014;137(5):1361–1373. PMID **24722252** *(distinct disorder — p.Leu50Arg).* [[PubMed]](https://pubmed.ncbi.nlm.nih.gov/24722252/)
5. Benjamin-Zukerman et al. **A mutation in PRKAR1B drives pathological mechanisms of neurodegeneration across species.** *Brain* 2024. [[PMC11531844]](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11531844/) *(neurodegenerative disorder model).*
6. Berthon A, Stratakis CA, et al. **Genomic and sequence variants of PRKAR1B in patients with adrenocortical disease and Cushing syndrome.** *Genetics in Medicine* 2021. [[ScienceDirect]](https://www.sciencedirect.com/science/article/pii/S1098360021025156) *(separate, preliminary adrenal association).*
7. NORD. **Marbach-Schaaf Neurodevelopmental Syndrome** (patient-facing report, updated May 2025). [[rarediseases.org]](https://rarediseases.org/rare-diseases/marbach-schaaf-neurodevelopmental-syndrome/)
8. Brandon EP, et al. RIβ knockout mouse synaptic plasticity. MGI:97759. [[MGI]](https://www.informatics.jax.org/marker/MGI%3A97759); PMID 7568030.

**Outstanding gaps (full text not retrievable this session):** exact per-feature frequency tables and HPO-coded data from the 2022 and 2026 cohorts; MRI findings; the Orphanet ORPHA number and ICD-11 code; and residue-level CNB-domain boundaries for p.Arg335Trp. These should be confirmed directly against OMIM 619680, Orphanet, the Wiley full texts, and UniProt P31321.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 9 |
| On topic | 8 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1038/s41436-021-01152-7` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:7568030` *(abstract only)*: "reduced LTD and LTP in specific CNS tracts, but normal neuroanatomy and behavior"
  - closest text in source: "We have combined pharmacologic and genetic approaches to demonstrate that PKA activity is required for both homosynaptic LTD and depotentiation and that a specific neuronal isoform of type I regulatory subunit (RI beta) is essential"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 6 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 2 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001252` (2 mentions) - the report calls it "muscular hypotonia"; HP calls it **Hypotonia**, and lists "Muscular hypotonia" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619680` (1 mention)
- `MGI:97759` (3 mentions)
- `RGD:3392` (1 mention)

2 of 6 terms resolved to a current term; the rest could not be looked up either way.