---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-25T06:23:09.909226'
end_time: '2026-12-25T06:29:13.979434'
duration_seconds: 364.07
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Nonsyndromic Hearing Loss 61
  mondo_id: MONDO:0013471
  category: Mendelian
  causal_genes: SLC26A5
  omim_id: OMIM:613865
  synonyms: DFNB61; deafness, autosomal recessive 61; autosomal recessive nonsyndromic
    deafness 61; SLC26A5-related nonsyndromic hearing loss; prestin-related hearing
    loss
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
  web_search_requests: 7
  num_turns: 32
  total_cost_usd: 1.6165979350000006
  session_id: bba754f0-a14d-4667-9b08-60dffaed59f6
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Write
  tool_calls: 151
  retrieval_calls: 146
  assistant_text_blocks: 6
citation_count: 53
reference_validation:
  total_references: 40
  verified: 40
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 18
  quotes_valid: 18
  relevance_assessed: 40
  on_topic: 33
  validator_version: 0.8.0
term_validation:
  total_terms: 42
  verified: 36
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 36
  labels_matching: 36
  not_configured: 5
  not_configured_terms:
  - OMIM:613865
  - DOID:0110513
  - GARD:0022639
  - Orphanet:90636
  - MGI:1933154
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Nonsyndromic Hearing Loss 61
- **MONDO ID:** MONDO:0013471 (if available)
- **Causal gene(s):** SLC26A5
- **OMIM:** OMIM:613865
- **Synonyms:** DFNB61; deafness, autosomal recessive 61; autosomal recessive nonsyndromic deafness 61; SLC26A5-related nonsyndromic hearing loss; prestin-related hearing loss
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Nonsyndromic Hearing Loss 61** covering all of the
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

Using a Python helper script instead.

The script write and the runs that depended on it were blocked, so I'm checking whether a plain read-only request is allowed.

Direct Bash access isn't approved, but NCBI pages load through the fetch tool. I'll pull the abstracts and open full texts that way.

Abstracts are reachable with short quotes. Next: the key clinical and mouse details, structural and therapy papers, management sources, and ontology lookups.

One more round: mouse natural-history abstracts, retries of the full texts, management guidelines and ClinVar verification.

# Autosomal Recessive Nonsyndromic Hearing Loss 61 (DFNB61, SLC26A5): Disease Characteristics Report

**Scope and source limits**
- This report covers MONDO:0013471 (autosomal recessive nonsyndromic hearing loss 61), OMIM:613865. The causal gene is **SLC26A5** (HGNC:9359), which encodes prestin. It should not be confused with SLC26A4 (pendrin).
- Primary papers were read mainly as PubMed abstracts. Full texts of the key papers, the OMIM entries and the GeneReviews chapter could not be opened. Statements that rest only on search-engine extracts are marked **[search extract]**.
- Evidence types are tagged [human], [mouse], [in vitro], [computational] or [database].

## Key points for curation

1. **The human evidence is thin.** ClinGen's Hearing Loss expert panel rates SLC26A5 for autosomal recessive nonsyndromic hearing loss as **Limited** (26 Jan 2022) ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:9359)). This is despite very strong mouse and biophysical evidence.
2. **The first reported "mutation" should not be curated as pathogenic.** IVS2-2A>G (c.-53-2A>G) is now **Benign/Likely benign** in ClinVar, with multiple submitters and no conflicts ([ClinVar 5289](https://www.ncbi.nlm.nih.gov/clinvar/variation/5289/)).
3. **The best-documented human genotype is p.Trp70Ter/p.Arg130Ser**, found in two Japanese-reported sisters (PMID:26824437). A homozygous splice variant, c.1311+1G>T, was reported in a Moroccan family in 2026 (PMID:42387562).
4. **Outer hair cells may be progressively lost.** Mouse data suggest a limited window for treatment (PMID:38431907).

---

## 1. Disease information

**Overview.** DFNB61 is a recessive sensorineural hearing loss caused by biallelic SLC26A5 variants. Prestin is the voltage-driven motor protein of cochlear outer hair cells (OHCs), and its loss removes cochlear amplification. As one abstract puts it: "DFNB61 is a recessively inherited nonsyndromic hearing loss caused by mutations in SLC26A5" ([PMID:38431907](https://pubmed.ncbi.nlm.nih.gov/38431907/), 2024).

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0013471 (autosomal recessive nonsyndromic hearing loss 61) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0013471) |
| Mondo parent | MONDO:0019588 (hearing loss, autosomal recessive) | same |
| OMIM phenotype / gene | 613865 / 604943 | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0013471), [HGNC](https://rest.genenames.org/fetch/symbol/SLC26A5) |
| Disease Ontology, GARD, MedGen, UMLS | DOID:0110513, GARD:0022639, 462580, C3151230 | OLS record above |
| Orphanet | No DFNB61-specific cross-reference in Mondo; the parent maps to Orphanet:90636 | OLS record above |
| ICD-10/11, MeSH | No disease-specific code was retrieved | n/a |

**Synonyms (Mondo).** DFNB61; autosomal recessive deafness 61; autosomal recessive nonsyndromic deafness 61; deafness, autosomal recessive 61; SLC26A5 autosomal recessive nonsyndromic deafness.

**Data provenance.** Human information comes from a very small number of family reports plus aggregated resources (ClinVar, ClinGen, UniProt). No registry or EHR-derived cohort was found.

---

## 2. Etiology

**Causal factor.** Biallelic germline loss or severe reduction of prestin function.

**Genetic risk factors**
- Causal variants are listed in Section 4.
- In a population-scale study, rare coding variants in SLC26A5 were also associated with **adult** hearing loss: "SLC26A5 (gene burden; OR = 1.96, P = 2.8 × 10-17)" [human]. The study had 108,415 cases and 329,581 controls ([PMID:35661827](https://pubmed.ncbi.nlm.nih.gov/35661827/), 2022). This is a gene-level association and is distinct from DFNB61.

**Environmental risk factors.** None have been established for DFNB61. Salicylate is mechanistically relevant because it "can cause reversible hearing loss" and competes for prestin's anion-binding site ([PMID:34695838](https://pubmed.ncbi.nlm.nih.gov/34695838/)). No study was found testing it in DFNB61.

**Protective factors.** No human protective variants or exposures were found. In mice carrying a different prestin mutation (V499G/Y501H), the FVB background improved OHC survival. An antioxidant diet helped only slightly, and better survival "had little effect on hearing phenotype" ([PMID:26682723](https://pubmed.ncbi.nlm.nih.gov/26682723/)).

**Gene-environment interactions.** No data were found.

---

## 3. Phenotypes

The core clinical source is Matsunaga & Morimoto 2016, describing two sisters who were both compound heterozygous for p.W70X/p.R130S ([PMID:26824437](https://pubmed.ncbi.nlm.nih.gov/26824437/)) [human]. Frequencies below are counts from this sibship and are **not** population estimates.

| Phenotype | HPO term | Frequency | Details |
|---|---|---|---|
| Bilateral sensorineural hearing loss | HP:0008619 (Bilateral sensorineural hearing impairment) | 2/2 | "two sisters with bilateral sensorineural hearing loss who were compound heterozygotes" |
| Congenital onset | HP:0008527 (Congenital sensorineural hearing impairment) | 1/2 | Younger sister, hearing loss from birth |
| Prelingual onset | HP:0000399 (Prelingual sensorineural hearing impairment) | Authors' summary for both | Elder sister identified before age 6 |
| Moderate loss, flat audiogram | HP:0008504 (Moderate sensorineural hearing impairment) | 1/2 | Younger sister, no progression |
| Profound loss, worst at middle and high frequencies | HP:0001757 (High-frequency sensorineural hearing impairment) | 1/2 | Elder sister, "with little progression" |
| Slow progression | HP:0000408 (Progressive sensorineural hearing impairment) | Variable | Summarized as slowly progressive or nonprogressive |
| Nonprogressive course | HP:0003680 (Nonprogressive) | 1/2 | Younger sister |

**Severity wording varies.** The clinical report and the 2024 mouse paper say moderate to profound, while the 2016 functional study says moderate to severe (PMID:26824437, PMID:38431907, PMID:27041369).

**Reduced otoacoustic emissions.** These are expected from the mechanism and are seen in mouse models. No human DFNB61 emissions data were retrieved, and HPO search returned no matching term.

**Speech and language.** HP:0000750 (Delayed speech and language development) is a plausible consequence of prelingual loss. It was not documented in the abstracts reviewed, so it should not be annotated as observed.

**Non-auditory features.** None were described. Audiogenic seizures occur in hypofunctional-prestin mice (PMID:40555520) but have not been reported in patients in the sources reviewed.

**Quality of life.** No DFNB61-specific data were found.

---

## 4. Genetic and molecular information

### Gene

SLC26A5 (HGNC:9359) lies at 7q22.1. Its identifiers are NCBI Gene 375611, Ensembl ENSG00000170615 and UniProt P58743 ([HGNC](https://rest.genenames.org/fetch/symbol/SLC26A5)). The protein has 744 amino acids and sits in the lateral membrane of OHCs ([UniProt P58743](https://rest.uniprot.org/uniprotkb/P58743.txt)).

### Variants (NM_198999.3)

| Variant | Type | ClinVar status | Evidence |
|---|---|---|---|
| c.209G>A (p.Trp70Ter), rs431905518 | Nonsense | Pathogenic, no assertion criteria (2013) ([97021](https://www.ncbi.nlm.nih.gov/clinvar/variation/97021/)) | Treated as nonfunctional; found in the two sisters (PMID:26824437, PMID:38431907) |
| c.390A>C (p.Arg130Ser), rs431905517 | Missense | Pathogenic, no assertion criteria (2013); gnomAD exomes 0.00000 as displayed ([97020](https://www.ncbi.nlm.nih.gov/clinvar/variation/97020/)) | Slow motor kinetics, reduced targeting, OHC loss (PMID:27041369, PMID:38431907) |
| c.1311+1G>T | Splice donor | Likely pathogenic, single submitter ([1501910](https://www.ncbi.nlm.nih.gov/clinvar/variation/1501910/)) | Homozygous in a Moroccan family with co-segregation; no functional assay mentioned in the abstract (PMID:42387562) |
| c.949del (p.Val317fs), rs770663172 | Frameshift | Pathogenic, multiple submitters, no conflicts, DFNB61 ([1236171](https://www.ncbi.nlm.nih.gov/clinvar/variation/1236171/)) | gnomAD exome AF 3.98×10⁻⁶, no homozygotes ([MyVariant](https://myvariant.info/v1/query?q=clinvar.variant_id:1236171&fields=gnomad_genome.af,gnomad_exome.af,gnomad_exome.hom,dbsnp.rsid)) |
| c.355C>T (p.Pro119Ser) | Missense | Likely pathogenic, no assertion criteria (2026) ([5048560](https://www.ncbi.nlm.nih.gov/clinvar/variation/5048560/)) | Reduced membrane expression; mice deaf from birth (PMID:40555520) |
| p.Ala100Thr | Missense | Not retrieved | Same study and mechanism as P119S (PMID:40555520) |
| c.2146del (p.Arg716fs) | Frameshift | Conflicting ([2505543](https://www.ncbi.nlm.nih.gov/clinvar/variation/2505543/)) | n/a |
| c.449G>A-type change, p.Arg150Gln | Missense | Not retrieved; cDNA position inferred, only the protein change was reported | Heterozygous in one patient **and** the normal-hearing father; ~15 mV hyperpolarizing shift. Not evidence for recessive disease (PMID:17786286) |
| **c.-53-2A>G (IVS2-2A>G), rs116900495** | Splice acceptor, 5'UTR | **Benign/Likely benign** ([5289](https://www.ncbi.nlm.nih.gov/clinvar/variation/5289/)) | See below |

ClinVar also contains other truncating and splice variants classified pathogenic or likely pathogenic, mostly from single submitters with the condition "not provided". They support a loss-of-function spectrum but do not document patients with DFNB61.

### Why IVS2-2A>G should be excluded

- **Original claim (2003):** the variant was called "responsible for recessive non-syndromic deafness in two unrelated families" ([PMID:12719379](https://pubmed.ncbi.nlm.nih.gov/12719379/)).
- **Case-control data (2005):** it was found in 4 of 74 hearing-impaired subjects and 4 of 150 controls ([PMID:16086836](https://pubmed.ncbi.nlm.nih.gov/16086836/)).
- **Estonian families (2009):** heterozygosity "may not, by itself, be sufficient to cause hearing loss" ([PMID:19027966](https://pubmed.ncbi.nlm.nih.gov/19027966/)).
- **Knock-in mice (2016):** splicing was abnormal but hearing was normal. "Thus, the IVS2-2A>G mutation in the Slc26a5 gene is insufficient to cause hearing loss in mice." ([PMID:27232762](https://pubmed.ncbi.nlm.nih.gov/27232762/)).
- **Population frequency:** gnomAD genome AF is about 0.0082 overall and 0.0119 in non-Finnish Europeans, with 2 homozygotes and none in East Asians ([MyVariant](https://myvariant.info/v1/query?q=rs116900495&fields=gnomad_genome.af,gnomad_exome.af,gnomad_genome.hom,gnomad_exome.hom,clinvar.rcv,dbsnp.rsid)).

### Other genetic points

- **Origin:** germline. No somatic role was found.
- **Functional class:** loss of function or hypomorphic. No dominant-negative disease mechanism is established.
- **Modifier genes:** none are known for DFNB61. A 2009 study did not support SLC26A5 as a modifier of GJB2-related hearing loss ([PMID:19492055](https://pubmed.ncbi.nlm.nih.gov/19492055/)).
- **Expression regulators:** thyroid hormone enhances prestin expression through TRβ (PMID:16803873). Helios (Ikzf2) mutant mice have reduced Slc26a5 (PMID:30464345).
- **Epigenetic and chromosomal abnormalities:** no disease-specific data were found.
- **Predictor caveat:** AlphaMissense scores correlated well with functional assays, "however, some variants were misclassified" ([PMID:38474007](https://pubmed.ncbi.nlm.nih.gov/38474007/)).

---

## 5. Environmental information

DFNB61 is a monogenic disorder. No toxins, lifestyle factors or infectious agents were found to cause it. Infectious agents are not applicable.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **Biallelic SLC26A5 variants lead to** absent, mislocalized or kinetically slow prestin. *Demonstrated in vitro and in mice.*
   - **Branch A, null (p.W70X):** a premature stop **results in** no functional prestin. *Nonfunctional status is stated by the authors (PMID:38431907).*
   - **Branch B, slow motor (p.R130S):** the missense change **leads to** less efficient membrane targeting and greatly reduced high-frequency motor activity. *Demonstrated in vitro (PMID:27041369).*
   - **Branch C, low abundance (p.A100T, p.P119S):** fast motor function is preserved, but reduced membrane expression **leads to** a 70–80% fall in electromotility. *Demonstrated in mice (PMID:40555520).*
   - **Branch D, splicing (c.1311+1G>T):** donor-site loss **is predicted to lead to** aberrant transcript. *Inferred; no RNA study found.*
2. **Loss of prestin motor function results in** loss of voltage-driven OHC length changes. *Demonstrated in knockout mice (PMID:12239568).*
3. **Loss of electromotility leads to** failure of cochlear amplification. *Demonstrated in mice (PMID:12239568, PMID:36893263).*
4. **Failed amplification results in** a 40–60 dB loss of cochlear sensitivity. *Demonstrated in mice, before hair cells are lost (PMID:12239568, PMID:15207913).*
5. **Prestin deficiency also leads to** progressive OHC death. *Demonstrated in mice (PMID:15207913, PMID:38431907). The molecular trigger is unknown.*
6. **Steps 4 and 5 together result in** congenital or prelingual sensorineural hearing loss in humans. *Inferred from mouse to human. OHC loss has not been shown in patients.*
7. **Mouse-only branch:** reduced prestin function **leads to** altered central gain and audiogenic seizures (PMID:40555520). *Human relevance unknown.*

### Supporting detail

**Protein function and structure**
- "We conclude that prestin is the motor protein of the cochlear outer hair cell." ([PMID:10821263](https://pubmed.ncbi.nlm.nih.gov/10821263/), 2000) [in vitro].
- Cryo-EM of human prestin with chloride (contracted) or salicylate (expanded) shows that the protein deforms the surrounding membrane ([PMID:34390643](https://pubmed.ncbi.nlm.nih.gov/34390643/), 2021).
- Dolphin prestin was resolved in six states, supporting a conformational cycle that changes membrane area ([PMID:34695838](https://pubmed.ncbi.nlm.nih.gov/34695838/), 2021).
- "Transition from CS to ES is dominated by the translational-rotational movement of prestin's transport domain" ([PMID:37932294](https://pubmed.ncbi.nlm.nih.gov/37932294/), 2023) [computational, in vitro].
- Membrane thinning drives dolphin prestin from a compact to an expanded state ([PMID:43231551](https://pubmed.ncbi.nlm.nih.gov/43231551/), 2026).

**Motor speed matters more than anion transport**
- Restoring motor kinetics in a slowed-prestin mouse supported the importance of fast motor action for amplification.
- Separately, "the potential weak anion transport of prestin is not essential in the mammalian cochlea" ([PMID:36893263](https://pubmed.ncbi.nlm.nih.gov/36893263/), 2023) [mouse].

**A non-linear dose-response**
- About 50% loss of electromotility barely affects cochlear function, whereas a 70–80% loss causes congenital hearing loss (PMID:40555520) [mouse].
- This is consistent with recessive inheritance and implies a functional threshold.

**OHC death**
- In knockout mice, "no significant hair-cell loss occurred before postnatal day 28", by which time thresholds were already raised ([PMID:15207913](https://pubmed.ncbi.nlm.nih.gov/15207913/)).
- With R130S as the only prestin allele, "this missense change results in progressive outer hair cell loss in addition to its effects on prestin's motor action" (PMID:38431907).

**Molecular profiling**
- Single-cell RNA-seq of OHCs from knockout and V499G/Y501H mice "did not reveal common pathways associated with OHC loss".
- Lipid metabolism and cell-death genes were upregulated in knockout cells ([PMID:34987016](https://pubmed.ncbi.nlm.nih.gov/34987016/)) [mouse].
- No human DFNB61 transcriptomic, proteomic, metabolomic, lipidomic or spatial data were found.

**Immune and metabolic involvement.** No evidence was found of a primary immune or systemic metabolic mechanism.

### Suggested ontology terms

- **Biological process:** GO:0007605 (sensory perception of sound); GO:0099129 (cochlear outer hair cell electromotile response); GO:0072659 (protein localization to plasma membrane); GO:1905584 (outer hair cell apoptotic process); GO:0000398 (mRNA splicing, via spliceosome), for the splice-variant branch
- **Molecular function:** GO:0042803 (protein homodimerization activity); GO:0140900 (chloride:bicarbonate antiporter activity)
- **Cell type:** CL:0000601 (cochlear outer hair cell), primary; CL:0000589 (cochlear inner hair cell), lost later than OHCs in knockout mice
- **Chemical:** CHEBI:17996 (chloride); CHEBI:30762 (salicylate)

---

## 7. Anatomical structures affected

| Level | Structure | Term |
|---|---|---|
| Organ | Inner ear | UBERON:0001846 (internal ear) |
| Organ part | Cochlea | UBERON:0001844 (cochlea) |
| Tissue | Organ of Corti | UBERON:0002227 (spiral organ of cochlea) |
| Cell | Outer hair cell | CL:0000601 (cochlear outer hair cell) |
| Subcellular | OHC lateral wall membrane | GO:0016328 (lateral plasma membrane) |

- **Body system:** auditory. No vestibular or other organ involvement was described.
- **Laterality:** bilateral in both sisters (PMID:26824437).
- **Structural effect in mice:** lack of prestin shortens OHCs "to approximately 60% of wild-type" length ([PMID:17664869](https://pubmed.ncbi.nlm.nih.gov/17664869/)). Stereocilia, lateral wall and synapses looked normal by electron microscopy (PMID:15207913).

---

## 8. Temporal development

- **Onset:** congenital or prelingual (PMID:26824437). Relevant terms are HP:0003577 (Congenital onset) and HP:0011463 (Childhood onset).
- **Course:** lifelong, and either stable or slowly progressive (PMID:26824437). No staging system exists.
- **Remission:** none reported.
- **Mouse timeline:** knockout thresholds were raised about 25 dB at P14 and about 50 dB at high frequencies at P21, with hair-cell apoptosis beginning at P28 (PMID:15207913).
- **Critical period:** the R130S mouse work "identifies a limited time window for potential clinical intervention" (PMID:38431907). The equivalent human window is unknown.

---

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance). An early suggestion of a semi-dominant effect (PMID:12719379) rested on the variant now considered benign.
- **Prevalence and incidence:** not established. Only isolated families were found.
- **Background figures:** about 80% of prelingual hearing loss is genetic, and about 80% of nonsyndromic genetic cases are autosomal recessive ([GeneReviews NBK1434](https://www.ncbi.nlm.nih.gov/books/NBK1434/)) **[search extract]**.
- **Penetrance:** no non-penetrant biallelic individuals were found, but there are too few cases to estimate it.
- **Expressivity:** variable. The same genotype produced moderate loss in one sister and profound loss in the other (PMID:26824437).
- **Carrier frequency:** not established for the pathogenic alleles as a group.
- **Founder effects, anticipation, germline mosaicism:** no evidence found.
- **Consanguinity:** three of the nine families in the Moroccan study were consanguineous ([Hum Genomics 2026](https://link.springer.com/article/10.1186/s40246-026-01010-0)) **[search extract]**. Whether the SLC26A5 family was one of them was not confirmed.
- **Geography:** reported families come from a Japanese research group and from Morocco. SLC26A5 was also a candidate gene in a Japanese panel study of 15 families ([PMID:24164807](https://pubmed.ncbi.nlm.nih.gov/24164807/)). That report comes from the same group and may describe the same family.
- **Sex ratio and age distribution:** cannot be estimated.

---

## 10. Diagnostics

**Clinical testing**
- Audiometry establishes degree, configuration and laterality. DFNB61 has no pathognomonic audiogram, since flat and mid/high-frequency patterns both occur (PMID:26824437).
- OHC dysfunction should reduce otoacoustic emissions and raise auditory brainstem response thresholds. In Slc26a5 mutant mice, emission deficits matched the brainstem response findings, and endocochlear potentials were normal ([PMID:39241555](https://pubmed.ncbi.nlm.nih.gov/39241555/)).
- No diagnostic imaging, biopsy or laboratory abnormality is known.

**Genetic testing**
- Comprehensive sequencing (panel, exome or genome) is the practical route, because the phenotype is nonspecific. The Moroccan case was found by exome sequencing with Sanger confirmation (PMID:42387562), and a Japanese study used an 84-gene panel (PMID:24164807).
- The ACMG resource notes that "identifying the etiology of hearing loss may affect clinical management, improve prognostic accuracy" ([PMID:35802133](https://pubmed.ncbi.nlm.nih.gov/35802133/), 2022).
- Practical interpretation steps (this report's inference):
  - confirm that the two variants are in trans;
  - do not count c.-53-2A>G as a disease allele;
  - be cautious with missense variants lacking functional data.
- No role was found for karyotyping, FISH, repeat-expansion or liquid-biopsy testing. Mitochondrial testing is relevant only to exclude other causes.

**Blood prestin is not a DFNB61 test**
- A 2026 review of 21 studies (6 animal, 15 human) found potential as a marker of *acute cochlear damage*, with no pediatric studies ([PMID:42086993](https://pubmed.ncbi.nlm.nih.gov/42086993/)).
- A mouse validation study disagreed: "Prestin from OHCs is not a sensitive and reliable serological biomarker for detecting cochlear damage in mice" ([PMID:39000390](https://pubmed.ncbi.nlm.nih.gov/39000390/)).

**Differential diagnosis.** Other genetic, syndromic and acquired causes of childhood sensorineural loss must be considered.
- GJB2-related loss is the most common cause of congenital severe-to-profound nonprogressive loss in many populations ([GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK1434/)) **[search extract]**.
- The Japanese panel study excluded GJB2, the m.1555A>G and m.3243A>G mitochondrial variants, enlarged vestibular aqueduct and auditory neuropathy before testing rarer genes (PMID:24164807).

**Screening.** Newborn hearing screening can detect congenital cases, but milder loss may be missed (inference). Cascade testing is possible once familial variants are known.

---

## 11. Outcome and prognosis

- **Survival:** no DFNB61 mortality data were found. As an isolated hearing disorder, a normal life expectancy is expected (inference).
- **Hearing outcome:** loss is permanent. One sister was stable and the other progressed little (PMID:26824437).
- **Disability and quality of life:** no disease-specific measures were found. Effects on communication and language would be expected with untreated prelingual loss (inference).
- **Prognostic factors:** no genotype-phenotype correlation is established. In mice, A100T and P119S retained relatively low thresholds at low frequencies (PMID:40555520), which suggests that residual motor function may matter.

---

## 12. Treatment

**No approved drug or disease-modifying therapy for DFNB61 was found.** No pharmacogenomic guidance specific to DFNB61 was found either.

### Supportive care

General guidance for genetic hearing loss includes improving access to sound with hearing aids or cochlear implants ([GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK1434/)) **[search extract]**. No DFNB61-specific outcome data were found.

| Intervention | NCIT term | Comment |
|---|---|---|
| Hearing aids | NCIT:C183182 (Hearing Aid) | Logical for moderate loss |
| Cochlear implant | NCIT:C157820 (Cochlear Implant) | Option for severe-to-profound loss; the lesion is upstream of the auditory nerve, so benefit is plausible (inference) |
| Speech and language support | NCIT:C159273 (Speech Language Therapy) | For prelingual loss |
| Genetic counseling | NCIT:C15240 (Genetic Counseling) | For the family |
| Gene therapy | NCIT:C15238 (Gene Therapy) | Preclinical only |

### Experimental gene therapy [mouse]

- **2022:** "AAV-ie-K558R can partially restore the hearing loss in Prestin KO mice" ([PMID:35449181](https://pubmed.ncbi.nlm.nih.gov/35449181/)).
- **2025:** an engineered OHC-specific enhancer, B8, "successfully restored hearing of Slc26a5 knockout mice" ([PMID:40262614](https://pubmed.ncbi.nlm.nih.gov/40262614/)). One author has a declared commercial interest.
- **Dose implication:** "a small augmentation of OHC electromotility could benefit those with DFNB61 hearing loss" ([PMID:40555520](https://pubmed.ncbi.nlm.nih.gov/40555520/)).
- **Constraint:** treatment would need to precede OHC loss (PMID:38431907). A 2024 commentary also addresses considerations for gene therapy (PMID:38843436; no abstract available).

### Trials

- A ClinicalTrials.gov search for SLC26A5, prestin or DFNB61 returned no relevant study ([query](https://clinicaltrials.gov/api/v2/studies?query.term=SLC26A5+OR+prestin+OR+DFNB61&pageSize=20&fields=NCTId,BriefTitle,OverallStatus,Condition)).
- Proof of principle exists for a *different* gene. In a six-child trial of AAV1-hOTOF for DFNB9, "Five children had hearing recovery" ([PMID:38280389](https://pubmed.ncbi.nlm.nih.gov/38280389/), 2024). That does not show efficacy in DFNB61, where the target cell differs and degenerates in mice.

---

## 13. Prevention

- **Primary:** no means of preventing disease in someone with biallelic variants. Genetic counseling applies, with a 25% recurrence risk per pregnancy when both parents are carriers (standard autosomal recessive expectation).
- **Reproductive testing:** prenatal and preimplantation testing are technically possible once both familial variants are confirmed. The Limited ClinGen rating warrants careful variant review first.
- **Secondary:** early hearing screening, diagnosis and intervention. The GJB2 GeneReviews chapter recommends screening by one month, genetic diagnosis by three months and intervention by six months **[search extract]**. This target is for GJB2 loss and is applied here by analogy.
- **Tertiary:** audiologic monitoring, because slow progression can occur (PMID:26824437). Avoiding noise and ototoxic drugs is prudent general practice, not DFNB61-specific evidence.
- **Population carrier screening:** no recommendation specific to SLC26A5 was found.
- **Immunization, vector control, drug prophylaxis:** not applicable.

---

## 14. Other species and natural disease

- **Natural disease:** OMIA lists no phenotype records for SLC26A5 ([OMIA](https://www.omia.org/results/?search_type=advanced&gene_symbol=SLC26A5)). No affected breeds were found.
- **Transmission:** not applicable.

| Species | Term | NCBI Gene |
|---|---|---|
| Mouse | NCBITaxon:10090 (Mus musculus) | 80979 |
| Rat | NCBITaxon:10116 (Rattus norvegicus) | 83819 |
| Zebrafish | NCBITaxon:7955 (Danio rerio) | 322846 |

Source: [NCBI Gene](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=80979,83819,322846).

**Comparative biology**
- Zebrafish prestin has about 70% sequence similarity to mammalian prestin. It moves charge more slowly and is not associated with electromotility ([PMID:17272340](https://pubmed.ncbi.nlm.nih.gov/17272340/)).
- Chicken and zebrafish orthologs act as sulfate or oxalate/chloride exchangers, unlike mammalian prestin ([PMID:17442754](https://pubmed.ncbi.nlm.nih.gov/17442754/)).
- Echolocating bats show convergent evolution and "evidence that Prestin has undergone Darwinian selection" ([PMID:18776049](https://pubmed.ncbi.nlm.nih.gov/18776049/)).

---

## 15. Model organisms

MGI lists 28 Slc26a5 alleles and associates the gene with DFNB61 ([MGI:1933154](http://www.informatics.jax.org/marker/MGI:1933154)).

| Model | Main findings | Relevance | PMID |
|---|---|---|---|
| Slc26a5 knockout | No electromotility; 40–60 dB sensitivity loss. Heterozygotes: about 6 dB | Models null alleles | [12239568](https://pubmed.ncbi.nlm.nih.gov/12239568/) |
| Knockout time course | Threshold rise precedes hair-cell loss, which begins at P28 | Separates dysfunction from degeneration | [15207913](https://pubmed.ncbi.nlm.nih.gov/15207913/) |
| R130S/− | Progressive OHC loss | **Closest model of human W70X/R130S** | [38431907](https://pubmed.ncbi.nlm.nih.gov/38431907/) |
| A100T and P119S knock-ins | 70–80% less electromotility, congenital loss, audiogenic seizures | Models hypomorphic alleles | [40555520](https://pubmed.ncbi.nlm.nih.gov/40555520/) |
| V499G/Y501H knock-in | OHC death faster than in knockouts | Mechanistic, not a patient allele | [26682723](https://pubmed.ncbi.nlm.nih.gov/26682723/) |
| Exon 17–18 deletion (ΔIDR) | No prestin protein detected; behaves like a knockout | STAS domain function | [31053797](https://pubmed.ncbi.nlm.nih.gov/31053797/) |
| Slc26a5 tm1Cre | Stable raised thresholds, 3–42 kHz | Also a caution when used as a Cre line, since heterozygotes have raised high-frequency thresholds | [39241555](https://pubmed.ncbi.nlm.nih.gov/39241555/) |
| IVS2-2A>G knock-in | Abnormal splicing, normal hearing | Argues against pathogenicity | [27232762](https://pubmed.ncbi.nlm.nih.gov/27232762/) |
| Heterologous cell lines | Capacitance and membrane-targeting assays | Variant interpretation | [27041369](https://pubmed.ncbi.nlm.nih.gov/27041369/), [38474007](https://pubmed.ncbi.nlm.nih.gov/38474007/) |

**How well the models fit.** Mice reproduce early-onset recessive hearing loss and OHC dysfunction. The main mismatches are:
- progressive OHC loss in mice has no confirmed human counterpart;
- seizure susceptibility has not been reported in patients;
- one human sister had profound loss, which exceeds the roughly 50 dB shift expected from prestin loss alone. OHC or wider cochlear degeneration, or an additional factor, could explain this (inference).

---

## Main evidence gaps

1. Very few human families, with no prevalence, penetrance or long-term natural history data.
2. No retrieved human otoacoustic emission, imaging or temporal bone data for DFNB61.
3. The clinical origin of p.A100T and p.P119S, and the clinical details of the Moroccan SLC26A5 family, could not be checked without full texts.
4. The trigger for OHC death is unknown, and so is the human treatment window.
5. ClinGen's rating dates from January 2022. It predates the R130S and A100T/P119S mouse studies and the 2026 Moroccan report, so re-evaluation may be warranted.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 40 |
| Resolved | 40 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 18 |
| Quoted claims found in source | 18 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 40 |
| On topic | 33 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 42 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 36 |
| Terms named correctly | 36 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:613865` (1 mention)
- `DOID:0110513` (1 mention)
- `GARD:0022639` (1 mention)
- `Orphanet:90636` (1 mention)
- `MGI:1933154` (3 mentions)

36 of 42 terms resolved to a current term; the rest could not be looked up either way.