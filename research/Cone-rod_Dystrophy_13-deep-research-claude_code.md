---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-30T10:55:46.539619'
end_time: '2026-12-30T11:00:49.159157'
duration_seconds: 302.62
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cone-rod dystrophy 13
  mondo_id: MONDO:0011987
  category: Mendelian
  causal_genes: RPGRIP1
  omim_id: OMIM:608194
  synonyms: CORD13; RPGRIP1 cone-rod dystrophy; cone-rod dystrophy caused by mutation
    in RPGRIP1; cone-rod dystrophy type 13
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
  web_search_requests: 20
  num_turns: 31
  total_cost_usd: 1.4399552350000002
  session_id: 18a17050-e2a9-49e2-b8da-36bea2ae6af1
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Write
  tool_calls: 87
  retrieval_calls: 82
  assistant_text_blocks: 3
citation_count: 17
reference_validation:
  total_references: 24
  verified: 24
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 2
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:17270046
  - PMID:16339905
  - PMID:24997176
  - PMID:16806805
  quotes_not_checkable: 1
  relevance_assessed: 24
  on_topic: 19
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 39
  verified: 36
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 32
  labels_matching: 32
  not_configured: 2
  not_configured_terms:
  - OMIM:608194
  - MGI:1932134
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cone-rod dystrophy 13
- **MONDO ID:** MONDO:0011987 (if available)
- **Causal gene(s):** RPGRIP1
- **OMIM:** OMIM:608194
- **Synonyms:** CORD13; RPGRIP1 cone-rod dystrophy; cone-rod dystrophy caused by mutation in RPGRIP1; cone-rod dystrophy type 13
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cone-rod dystrophy 13** covering all of the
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

Quick update: my local shell can't reach PubMed or the ontology lookup service, so I'm doing the research through web search instead.

I have the core sources. Next I'm pulling a few primary abstracts so I can quote them directly.

# Cone-rod dystrophy 13 (CORD13; RPGRIP1-related cone-rod dystrophy): research report

**Scope.** This report covers the disease at MONDO:0011987 (cone-rod dystrophy 13) / OMIM 608194. Its causal gene is **RPGRIP1** (HGNC:13436, "RPGR interacting protein 1") on chromosome 14q11.2. The same gene also causes Leber congenital amaurosis 6 (LCA6; MONDO:0013446, OMIM 613826), and much of the RPGRIP1 literature comes from LCA6. Where this report uses LCA6 or pooled-RPGRIP1 data, it says so.

**How the research was done.** My local shell could not reach PubMed, so sources came from web search and web-page fetches. Ontology identifiers were checked against EBI OLS4 and HGNC. PubMed pages were blocked by a cookie wall and orpha.net by a bot check. As a result:
- **Quotes.** Primary abstracts were often not available verbatim. Quotes are reproduced exactly only where the text was retrieved; other abstracts are paraphrased and labelled as paraphrase.
- **Not retrieved.** No ORPHA code, ClinVar classifications, gnomAD allele frequencies or ICD codes were retrieved. These gaps are flagged in the relevant sections.

---

## 1. Disease information

**Overview.** CORD13 is an autosomal recessive, non-syndromic inherited retinal dystrophy. Cone photoreceptors are affected first or most severely, followed by rods.
- **Original report.** Hameed et al. (2003) described it in consanguineous Pakistani families with homozygous RPGRIP1 missense variants (PMID 12920076; *J Med Genet* 40:616–619).
- **Symptoms.** Typical symptoms are reduced visual acuity and photophobia, followed later by night blindness and loss of peripheral vision ([MedGen 413025](https://https.ncbi.nlm.nih.gov/medgen/413025); [NORD/MONDO page](https://rarediseases.org/mondo-disease/cone-rod-dystrophy-13/)).
- **Pattern in the broader disease group.** In cone-rod dystrophies (CRD) in general, "the clinical signs of CRDs reflect the predominant involvement of cones, which leads to decreased visual acuity and loss of sensitivity in the central visual field" (Hamel 2007, PMID 17270046; [OJRD](https://ojrd.biomedcentral.com/track/pdf/10.1186/1750-1172-2-7)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0011987 (cone-rod dystrophy 13), verified in OLS. Parent concept: MONDO:0015993 (cone-rod dystrophy) |
| OMIM phenotype | 608194 (CORD13). Gene entry *605446 (RPGRIP1) ([OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/605446)) |
| MedGen | UID 413025 (surfaced in CORD13 searches) |
| LOVD | Disease #02743, "CORD13 (dystrophy, cone-rod, type 13)" ([LOVD](https://databases.lovd.nl/shared/diseases/02743)) |
| MGI disease page | OMIM:608194 ([MGI](https://www.informatics.jax.org/disease/OMIM:608194)) |
| Orphanet / ICD-10 / ICD-11 / MeSH | **Not retrieved** (orpha.net blocked). CORD13 sits under the Orphanet umbrella group "cone rod dystrophy". MeSH has no CORD13-specific heading; the generic descriptor for cone-rod dystrophies should be used. |

**Synonyms.** CORD13; cone-rod dystrophy type 13; RPGRIP1 cone-rod dystrophy; cone-rod dystrophy caused by mutation in RPGRIP1; "dystrophy, cone-rod, type 13 (CORD-13)" (LOVD).

**Data source type.** All information here is aggregated disease-level data (OMIM, MONDO, reviews) plus published case or family series. No EHR-derived data was found.

---

## 2. Etiology

**Causal factors.** The cause is genetic: biallelic germline pathogenic variants in RPGRIP1, inherited autosomal recessively.

**What separates CORD13 from LCA6 at the allele level.**
- Across 228 published RPGRIP1 patients (Beryozkin et al. 2021, PMID 34722527; [PMC8551679](https://pmc.ncbi.nlm.nih.gov/articles/PMC8551679/)):
  - "Most of the mutations are predicted to be null (363 alleles), and 93 alleles harbored missense mutations."
  - "Missense mutations were identified only in two regions: the RPGR-interacting domain and the C2 domains."
  - "biallelic missense mutations usually cause a milder disease (mostly CRD)."
- A separate review describes the less severe form, cone-rod dystrophy, as linked to missense mutations that likely keep partial function ([PMC4382728](https://pmc.ncbi.nlm.nih.gov/articles/PMC4382728)).

**Genetic risk factors**
- **Causal variants.** The founding CORD13 alleles are p.Arg827Leu and p.Ala547Ser (section 4).
- **Consanguinity.** All four index families in Hameed 2003 were consanguineous (OMIM 605446.0005/.0006).
- **Modifier genes.**
  - None has been established in humans.
  - In dogs, MAP9 and a third locus, "L3", modify onset and severity of RPGRIP1-related CRD (PMID 22193413; [PMC10281748](https://pmc.ncbi.nlm.nih.gov/articles/PMC10281748); [Takahashi et al. 2023, Front Cell Neurosci](https://www.frontiersin.org/articles/10.3389/fncel.2023.1226603)). This is animal-model evidence only.

**Environmental risk factors.** None reported.

**Protective factors.** None reported (genetic or environmental).

**Gene–environment interactions.** None reported. CTD and GxE resources were not specifically queried.

---

## 3. Phenotypes

**CORD13-specific data are sparse.** Only 13 of 228 published RPGRIP1 patients had a CRD diagnosis (Beryozkin 2021). The original Hameed 2003 abstract could not be retrieved. Frequencies below are therefore qualitative for CORD13. Pooled RPGRIP1 frequencies (mostly LCA) are labelled as such.

| Phenotype | HPO term | Notes / frequency | Source |
|---|---|---|---|
| Cone-rod dystrophy pattern | HP:0000548 (Cone-rod dystrophy) | Defining feature (obligate) | OMIM 608194; Orphanet-derived HPO listing ([phenodis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/11070)) |
| Reduced visual acuity | HP:0007663 (Reduced visual acuity) | Early, central. Pooled RPGRIP1 mean BCVA 0.06 Snellen (n=124) | Beryozkin 2021 |
| Visual impairment | HP:0000505 (Visual impairment) | Progressive | phenodis/Orphanet listing |
| Photophobia | HP:0000613 (Photophobia) | Characteristic of the cone-first phase. Pooled RPGRIP1 about 16% (not verified verbatim) | MedGen 413025; Beryozkin 2021 |
| Night blindness | HP:0000662 (Nyctalopia) | Later, as rods become involved | MedGen 413025 |
| Peripheral field loss | HP:0001133 (Constriction of peripheral visual field) | Later. In pooled data "VF were usually very constricted from early on" | MedGen 413025; Beryozkin 2021 |
| Central field loss | HP:0000603 (Central scotoma) | Expected from cone-first disease | Hamel 2007 (CRD in general) |
| Colour vision defect | HP:0007641 (Dyschromatopsia) | Typical of CRD in general; not specifically documented for CORD13 | Hamel 2007 |
| Macular degeneration / atrophy | HP:0007401 (Macular atrophy) | "Macular degeneration" appears in the Orphanet HPO annotations | phenodis |
| Abnormal ERG | HP:0000512 (Abnormal electroretinogram) | Cone responses reduced more than rod responses. In an RPGRIP1 cone-dominant patient, "Cone responses were impaired, but isolated rod responses were WNL" | Beryozkin 2021 (family MOL1124) |
| Retinal vessel attenuation | HP:0007843 (Attenuation of retinal blood vessels) | "narrowing of blood vessels was noted early in life" (pooled) | Beryozkin 2021 |
| Bone-spicule pigmentation | HP:0007737 (Spicular pigmentation of the retina) | Midperipheral, later stages (pooled) | Beryozkin 2021 |
| Hyperopia | HP:0000540 (Hypermetropia) | Pooled: "All patients but 6 had moderate hyperopia (n = 59, mean of 4.8D)" | Beryozkin 2021 |
| Nystagmus | HP:0000639 (Nystagmus) | Mainly in early-onset (LCA-like) disease; pooled about 45% (not verified verbatim) | Beryozkin 2021; Dryja 2001 |
| Optic disc pallor | HP:0000543 (Optic disc pallor) | Common in advanced CRD in general; not specifically documented for CORD13 | — |
| Inheritance | HP:0000007 (Autosomal recessive inheritance) | — | OMIM |
| Onset | HP:0011463 (Childhood onset) | See section 8 | — |

**Quality-of-life impact.** No CORD13-specific EQ-5D, NEI-VFQ-25 or other quality-of-life data were found.
- Early loss of central acuity affects reading, face recognition and education.
- Photophobia limits activity in daylight.
- Later nyctalopia and field constriction affect mobility and independence.
- These impacts are inferred from the phenotype, not measured.

---

## 4. Genetic and molecular information

**Gene.** RPGRIP1, 14q11.2.
- **Identifiers.** HGNC:13436; NCBI Gene 57096 (as given in the HGNC record; NCBI page was not accessible); mouse ortholog MGI:1932134.
- **Size.** Encoded proteins of 1,259 aa (Dryja 2001, PMID 11283794) and 1,287 aa (Gerber 2001, PMID 11528500). The gene has 24 coding exons (Gerber 2001); Dryja et al. counted 25 exons.
- **Domains.** An N-terminal coiled-coil region, central C2 domains, and a C-terminal RPGR-interacting domain (RID).
  - Roepman 2005 reported "2 central Ca(2+)-binding C2 domains, one of which is truncated" (OMIM; PMID 16339905).
  - The RID is itself a C2-fold domain: "a C2 domain with a canonical β sandwich structure that does not bind Ca(2+) and/or phospholipids and thus constitutes a unique type of protein-protein interaction module" ([PMC4519163](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4519163/)).

**CORD13 variants** (OMIM 605446; Hameed et al. 2003, PMID 12920076)

| OMIM allele | Variant | dbSNP | Type | Zygosity / population |
|---|---|---|---|---|
| .0005 | c.2480G>T, p.Arg827Leu ("CGC (arg) to CTC (leu)", exon 16) | rs28937883 | Missense | Homozygous, "all affected members of a consanguineous Pakistani family" |
| .0006 | c.1639G>T, p.Ala547Ser (exon 13) | rs10151259 | Missense | Homozygous, "In 3 Pakistani families" |

**Notes on these two variants**
- **Linkage.** A secondary summary reports linkage to 14q11 with maximum LOD 5.17 and 4.21 at D14S1023 in the two large families.
- **p.Arg827Leu also gives LCA.** A secondary summary of the Beryozkin review links the variant to LCA in McKibbin et al. 2010 and counts it in 12 published patients. This means the same allele can produce either CRD or LCA phenotypes (unverified detail).
- **p.Ala547Ser.** Its dbSNP ID (rs10151259) suggests the variant is present in population databases. Its pathogenicity should be re-examined against gnomAD frequency and current ClinVar classification, neither of which was retrieved here.

**Other RPGRIP1 variants (mostly LCA6)**
- **Dryja 2001.** Null alleles: p.Trp65*, p.Lys342fs, p.Gln893fs and p.Asp1176fs. Biallelic mutations were found in 3 of 57 LCA patients (6%) (PMID 11283794).
- **Gerber 2001.** Mutations in 8 of 142 LCA patients (5.6%), including p.Asp1114Gly (PMID 11528500).
- **Khan 2014.** Saudi founder allele c.1107delA (p.Glu370Asnfs*5; listed in OMIM as "1007delA"); "Haplotype analysis was consistent with a founder effect" (PMID 24997176).
- **Domain-specific missense variants.** p.R598Q, p.A635G, p.T806I, p.A837G and p.I838V in the C2 domains reduce NPHP4 binding ([PMC3406595](https://pmc.ncbi.nlm.nih.gov/articles/PMC3406595)).

**Classification and frequency.** ACMG/ClinVar classifications and gnomAD frequencies were **not retrieved**.

**Origin.** All variants are germline. No somatic involvement is known.

**Functional consequence.** CORD13 is loss of function, consistent with recessive inheritance. Missense alleles are presumed hypomorphic with partial function retained ([PMC4382728](https://pmc.ncbi.nlm.nih.gov/articles/PMC4382728)); this is an inference, and no direct functional assay of p.Arg827Leu or p.Ala547Ser was retrieved.

**Modifier genes.** None established in humans. MAP9 and L3 modify the canine disease (see section 2).

**Epigenetics.** None reported.

**Chromosomal abnormalities.** None reported.

---

## 5. Environmental information

- **Environmental, lifestyle and infectious factors:** none known; not applicable to this monogenic disease.
- **Light exposure:** general caution about bright-light exposure appears in inherited retinal disease care, but no evidence specific to RPGRIP1 was found.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **Mutation.** Biallelic RPGRIP1 variants (for CORD13, missense changes in C2 or RID domains) **lead to** a reduced-function or unstable RPGRIP1 protein at the photoreceptor connecting cilium. For CORD13 missense alleles specifically, this step is *inferred* from domain mapping and genotype–phenotype data (PMID 34722527).
2. **Loss of anchoring.** Loss of RPGRIP1 scaffolding **results in** failure to anchor its binding partners at the cilium:
   - **2a. RPGR.** RPGR is missing from the connecting cilium of Rpgrip1-deficient mouse photoreceptors (Zhao 2003, PMID 12651948; Hong 2001, PMID 11104772). Demonstrated in mouse.
   - **2b. NPHP4.** Disease mutations disrupt the RPGRIP1–NPHP4 interaction through the C2 domain (Roepman 2005, PMID 16339905), and NPHP4 is absent from photoreceptor cilia of Rpgrip1^nmf247 mice ([PMC3406595](https://pmc.ncbi.nlm.nih.gov/articles/PMC3406595)). Demonstrated in vitro and in mouse.
3. **Transition-zone failure.** Mislocalization of these partners **leads to** disrupted transition-zone gating and ciliary protein trafficking to the outer segment. This is *partly inferred*; it rests on the localization data in step 2.
4. **Outer-segment defects.** Defective ciliary function **results in** abnormal outer-segment disc morphogenesis:
   - With the long isoform lost (Rpgrip1^tm1Tili), discs are oversized and disorganized (Zhao 2003).
   - With all isoforms lost (nmf247), rod outer segments never form: "RPGRIP1 is essential for rod OS formation" (Won 2009, PMID 19679561).
   - Zhao et al. proposed regulation of actin cytoskeleton dynamics as one mechanism. This is a *hypothesis* based on homology with actin-fragmin kinase.
5. **Cell death.** Outer-segment failure **leads to** photoreceptor degeneration and cell death, seen as outer nuclear layer thinning on OCT in patients (Beryozkin 2021). The cell-death pathway (for example apoptosis) has not been characterized specifically.
6. **Cone-first clinical picture.** Cones are lost first or fastest, which **results in** reduced acuity, photophobia, dyschromatopsia and central scotoma. Later rod loss **leads to** nyctalopia and peripheral field constriction.
   - The reason cones are preferentially affected in CORD13 is *not established*.
   - In dogs, cone-specific (L3) and global (MAP9) modifiers shape the cone-versus-rod pattern (PMC10281748).
7. **Severity branch.** Null/null genotypes generally give LCA6 (onset in infancy, non-recordable ERG). Missense/missense genotypes generally give CRD (CORD13) (Beryozkin 2021).

### Mechanism checklist

- **Pathways.** Ciliary trafficking and transition-zone (NPHP4/RPGR module) function. No classical signalling cascade is implicated.
- **Cellular processes.**
  - GO:0060271 (cilium assembly)
  - GO:0061512 (protein localization to cilium)
  - GO:0035845 (photoreceptor cell outer segment organization)
- **Cellular components.**
  - GO:0032391 (photoreceptor connecting cilium)
  - GO:0035869 (ciliary transition zone)
  - GO:0001750 (photoreceptor outer segment)
- **Cell types.** CL:0000573 (retinal cone cell); CL:0000604 (retinal rod cell); CL:0000210 (photoreceptor cell).
- **Protein dysfunction.**
  - Loss of scaffold function.
  - Bovine RPGRIP1 undergoes constitutive limited proteolysis, and LCA mutations differentially affect the stability of its domains (Lu 2005, PMID 15800011).
  - RPGRIP1 forms homodimers and filaments in vitro (Zhao 2003).
- **Not reported.** Metabolic changes, immune involvement, epigenetic change, and transcriptomic, proteomic, single-cell or CRISPR-screen data specific to CORD13 were not found.

---

## 7. Anatomical structures affected

- **Organ.**
  - Primary: UBERON:0000970 (eye) and UBERON:0000966 (retina), with early involvement of UBERON:0000053 (macula lutea).
  - Secondary: none (non-syndromic).
  - Body system: the visual system only.
- **Tissue.** UBERON:0001787 (photoreceptor layer of retina); UBERON:0001789 (outer nuclear layer of retina).
- **Cells.** Cones, then rods (CL terms as in section 6).
- **Subcellular.** Connecting cilium / transition zone, the junction between inner and outer segments (Hong 2001: "localization of Rpgrip1 at the junction between the inner and outer segments"), and the outer segment.
- **Lateralization.** Bilateral and generally symmetric, as expected for inherited retinal dystrophy. No CORD13-specific asymmetry data were found.

---

## 8. Temporal development

- **Onset.**
  - In the pooled RPGRIP1 cohort, onset was "during early childhood (n = 133, average of 1.7 years)" (Beryozkin 2021). This figure is dominated by LCA patients.
  - CRD patients typically present later, in childhood, but no CORD13-specific age-of-onset statistics were retrieved.
  - Onset is insidious.
- **Progression.**
  - CRD stages run from cone-dominant loss to combined cone–rod loss to advanced stages with legal blindness (Hamel 2007).
  - The course is slowly progressive, chronic and lifelong.
  - Pooled data show "preservation of some (usually low) BCVA for a long period" (Beryozkin 2021).
- **Remission.** None.
- **Critical window.** Treatment would most plausibly help while photoreceptors (ONL) remain, which argues for early genetic diagnosis (Beryozkin 2021: patients "can potentially benefit from gene therapy").

---

## 9. Inheritance and population

- **Prevalence.**
  - CORD13: unknown, ultra-rare. Only a few families are documented as CRD (13 of 228 published RPGRIP1 patients had CRD).
  - All CRDs together: "Prevalence of CRDs is estimated at 1/40,000 (thus, CRDs are ten times less frequent than RP)" (Hamel 2007, PMID 17270046).
  - RPGRIP1 overall: about 5–6% of LCA (Dryja 2001; Gerber 2001; [PMC4382728](https://pmc.ncbi.nlm.nih.gov/articles/PMC4382728)).
- **Incidence.** Not available.
- **Inheritance.** Autosomal recessive. No penetrance data exist; penetrance is presumed complete for biallelic pathogenic genotypes.
- **Expressivity.** Variable: the same allele (p.Arg827Leu) is reported with both CRD and LCA.
- **Not reported.** Anticipation (not applicable) and germline mosaicism.
- **Founder effects and consanguinity.**
  - CORD13 index families were consanguineous Pakistani families. Three families sharing p.Ala547Ser suggests a possible regional founder effect, but this has not been formally shown.
  - c.1107delA is a Saudi founder allele, though it causes LCA6.
- **Carrier frequency.** Not retrieved.
- **Sex ratio.** Expected 1:1 for autosomal recessive inheritance; no data.
- **Geography.** CORD13 is reported mainly from Pakistan. Other RPGRIP1 cases come from Europe, the Middle East (Saudi, Arab-Muslim Israeli), North Africa and East Asia (Beryozkin 2021).

---

## 10. Diagnostics

**Clinical tests**
- **Electrophysiology.** Full-field ERG shows cone responses reduced more than rod responses; it is the key test for telling CRD apart from RP. Multifocal ERG and VEP may also be used; in an RPGRIP1 family, flash VEP was reduced (Beryozkin 2021).
- **Imaging.**
  - OCT shows ONL and ellipsoid-zone thinning. One patient had "relative conservation of the photoreceptor layer and the ellipsoid zone (EZ) in the foveal area" (Beryozkin 2021).
  - Fundus autofluorescence and colour fundus photography are also used.
- **Other functional tests.** Visual fields, colour vision testing, BCVA and refraction.
- **Laboratory biomarkers.** None.

**Genetic testing**
- **Recommended approach.** An inherited-retinal-disease gene panel or exome/genome sequencing, with RPGRIP1 included on all standard IRD/LCA/CRD panels.
- **WGS.** Useful for deep-intronic or structural variants.
- **Not indicated.** Single-gene testing is reasonable only for known familial variants. CMA, karyotype, FISH, mitochondrial DNA testing and repeat-expansion testing are not indicated.
- **Segregation.** Testing parents confirms that the variants are biallelic (in trans).
- **Omics-based diagnostics.** Not applicable. RNA analysis may help interpret splice variants.

**Diagnostic criteria.** No formal criteria exist. Diagnosis rests on a CRD phenotype plus biallelic pathogenic RPGRIP1 variants.

**Differential diagnosis**
- Other CRD genes: ABCA4, GUCY2D, CRX, CERKL, RPGR (X-linked), and others.
- LCA6, the more severe allelic form, with onset in infancy and nystagmus.
- RP: rod-first, with night blindness preceding acuity loss.
- Achromatopsia: stationary, with normal rods.
- Macular dystrophies.
- Syndromic ciliopathies, for example Senior-Løken syndrome (NPHP4), which have kidney involvement.

**Screening.** No newborn screening exists. Carrier and cascade testing is available for relatives of a known variant.

---

## 11. Outcome and prognosis

- **Survival.** No effect on life expectancy is reported (non-syndromic retinal disease).
- **Morbidity.** Progressive visual disability, often reaching low vision or legal blindness. Pooled RPGRIP1 mean BCVA was 0.06 Snellen, with only 10 of 124 above 0.10 (Beryozkin 2021; mostly LCA patients, so CRD outcomes are likely better).
- **Complications.** Cystoid changes or macular oedema were "relatively rare" (Beryozkin 2021).
- **Recovery.** None without treatment.
- **Prognostic factors.**
  - Genotype: missense/missense is milder than null/null (Beryozkin 2021).
  - Residual ONL/EZ on OCT, which indicates treatable photoreceptors.
- **Quality-of-life studies.** None found.

---

## 12. Treatment

- **Approved therapies.** None. No pharmacotherapy and no pharmacogenomic considerations.
- **Supportive care.**
  - Low-vision aids and visual rehabilitation.
  - Tinted or filter lenses for photophobia.
  - Refractive correction (hyperopia).
  - Orientation and mobility training, and educational support.
  - Suggested NCIT terms for these interventions were **not looked up**, so none are given.
- **Gene therapy (preclinical)**
  - **Mouse.**
    - AAV gene replacement rescued photoreceptor degeneration in Rpgrip1-null mice (Pawlyk 2005, PMID 16123399; this PMID came from a mirror site).
    - AAV8 with a human rhodopsin-kinase promoter driving **human** RPGRIP1, given subretinally in knockout mice, restored RPGR localization and improved rod and cone ERG and photoreceptor survival. The authors say the work "validates a gene therapy design for future clinical trials" (Pawlyk 2010, PMID 20384479).
  - **Dog.** Subretinal AAV5 (n=5) or AAV8 (n=2) carrying canine Rpgrip1 in RPGRIP1-deficient dogs: "cone function was significantly and stably rescued in all treated eyes up to 24 months postinjection", at 18–72% of normal, and rod function was preserved in 4 of 5 dogs (Lhériteau 2014, PMID 24091916).
  - **Development.** Odylia Therapeutics is developing an AAV RPGRIP1 therapy (reported as OT-004), with clinical-grade vector and toxicology studies planned before a trial ([Fighting Blindness, 2026](https://www.fightingblindness.org/news/leber-congenital-amaurosis-research-advances-861); [BioWorld](https://www.bioworld.com/articles/697435-ot-004-delivers-rpgrip1-gene-and-stabilizes-visual-loss-in-murine-model)).
- **Clinical trials.** **No registered RPGRIP1 trial (NCT number) was found.** ClinicalTrials.gov was not directly accessible, so this should be confirmed there.
- **Not reported.** Cell therapy, RNA-based therapy, surgical options and treatment algorithms specific to CORD13.

---

## 13. Prevention

- **Primary prevention.** Genetic counselling for families: 25% recurrence risk for each pregnancy of carrier parents. Carrier testing of relatives, and prenatal or preimplantation genetic testing once familial variants are known. Consanguinity counselling is relevant in high-consanguinity populations.
- **Secondary prevention.** Early molecular diagnosis to identify candidates for future gene therapy.
- **Tertiary prevention.** Low-vision rehabilitation, and monitoring for treatable complications such as cystoid macular changes.
- **Not applicable.** Vaccines, prophylaxis and environmental interventions.

---

## 14. Other species and natural disease

- **Dog** (NCBITaxon:9615, Canis lupus familiaris), miniature longhaired dachshund.
  - **Disease.** "Cone-rod dystrophy 1" (cord1) is caused by a 44-bp insertion in exon 2 of RPGRIP1 that creates a premature stop codon. The locus maps to CFA15. The authors titled the work as establishing the disease "as a homologue of human Leber congenital amaurosis" (Mellersh 2006, PMID 16806805).
  - **Catalogue entry.** OMIA 001432-9615, now named "RPGRIP1-CRD" ([OMIA](https://omia.org/OMIA001432/9615/)). A DNA test is available for breeding.
  - **Incomplete concordance.** In one study, 16% of controls were homozygous for the insertion and 20% of PRA cases were not ([PMC2779058](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2779058/)). This led to identification of the MAP9 and L3 modifiers (PMID 22193413; [PMC10281748](https://pmc.ncbi.nlm.nih.gov/articles/PMC10281748); Takahashi 2023).
  - **Cone-first pattern.** The dog disease is cone-first, which makes it a closer phenotypic match to CORD13 than to LCA.
- **Mouse** (NCBITaxon:10090, Mus musculus). Ortholog Rpgrip1, MGI:1932134. No natural disease reported.
- **Conservation.** The ciliary role of RPGRIP1 is conserved, but the subcellular localization of RPGR/RPGRIP isoforms differs between species: they colocalize in rod outer segments in human and bovine retina but not in mouse (Mavlyutov 2002, PMID 12140192).
- **Not applicable.** Zoonotic or transmission aspects.
- **Not retrieved.** NCBI Gene IDs for the dog and mouse orthologs.

---

## 15. Model organisms

| Model | Type | Phenotype | Reference |
|---|---|---|---|
| Rpgrip1^tm1Tili mouse | Targeted knockout (exon 14 insertion; long isoform lost) | RPGR absent from connecting cilium; oversized, disorganized discs; degeneration more severe than in Rpgr-null mice | Zhao 2003, PMID 12651948 |
| Rpgrip1^nmf247 mouse | ENU splice-acceptor mutation, intron 6 (all isoforms lost) | No rod outer segments; earlier, more severe degeneration; NPHP4 and RPGR lost from cilia | Won 2009, PMID 19679561; PMC3406595 |
| RPGRIP1^ins44 dog (MLHD) | Spontaneous | Early-onset cone-rod dystrophy with variable severity (modifiers) | Mellersh 2006; Lhériteau 2014 |

- **Uses.** Ciliary biology, testing modifier genes (dog), and AAV gene-therapy proof of concept (both species; PMIDs 20384479 and 24091916).
- **Limitations.**
  - The mouse models are null or near-null and model LCA6 better than missense CORD13.
  - Mouse retina is rod-dominant and has no macula.
  - The dog shows genotype–phenotype discordance.
- **Not found.** No CORD13 missense knock-in model, iPSC line or retinal organoid.
- **Resources.** MGI (MGI:1932134); OMIA 001432-9615.

---

## Key references

| PMID | Reference |
|---|---|
| 12920076 | Hameed A et al. *J Med Genet* 2003 — original CORD13 report |
| 11283794 | Dryja TP et al. *Am J Hum Genet* 2001 — null alleles in LCA |
| 11528500 | Gerber S et al. *Eur J Hum Genet* 2001 |
| 34722527 | Beryozkin A et al. *Front Cell Dev Biol* 2021 — 228-patient review |
| 17270046 | Hamel CP. *Orphanet J Rare Dis* 2007 — review of cone-rod dystrophies |
| 11104772 | Hong DH et al. *J Biol Chem* 2001 |
| 12651948 | Zhao Y et al. *PNAS* 2003 |
| 19679561 | Won J et al. *Hum Mol Genet* 2009 |
| 16339905 | Roepman R et al. *PNAS* 2005 |
| 15800011 | Lu X et al. *Hum Mol Genet* 2005 |
| 12140192 | Mavlyutov TA et al. *Hum Mol Genet* 2002 |
| 24997176 | Khan AO et al. *Br J Ophthalmol* 2014 |
| 16806805 | Mellersh CS et al. *Genomics* 2006 |
| 22193413 | Miyadera K et al. 2012 — canine modifier GWAS |
| 16123399 | Pawlyk BS et al. *IOVS* 2005 |
| 20384479 | Pawlyk BS et al. *Hum Gene Ther* 2010 |
| 24091916 | Lhériteau E et al. *Mol Ther* 2014 |

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 5 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 24 |
| On topic | 19 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:17270046` *(abstract only)*: "the clinical signs of CRDs reflect the predominant involvement of cones, which leads to decreased visual acuity and loss of sensitivity in the central visual field"
  - closest text in source: "CRD is characterized by primary cone involvement, or, sometimes, by concomitant loss of both cones and rods that explains the predominant symptoms of CRDs: decreased visual acuity, color vision defects, photoaversion and decreased sensitivity in the central visual field, later followed by progressive loss in peripheral vision and night blindness"
- `PMID:16339905` *(abstract only)*: "2 central Ca(2+)-binding C2 domains, one of which is truncated"
  - closest text in source: "This model revealed a potential Ca2+-binding site that was predicted to be disrupted by a missense mutation in RPGRIP1, which was previously identified in an LCA patient"
- `PMID:24997176` *(abstract only)*: "Haplotype analysis was consistent with a founder effect"
  - closest text in source: "Haplotype analysis for cases with the RPGRIP1 deletion suggested a single ancestral mutation"
- `PMID:17270046` *(abstract only)*: "Prevalence of CRDs is estimated at 1/40,000 (thus, CRDs are ten times less frequent than RP)"
  - closest text in source: "Cone rod dystrophies (CRDs) (prevalence 1/40,000) are inherited retinal dystrophies that belong to the group of pigmentary retinopathies"
- `PMID:16806805` *(abstract only)*: "as a homologue of human Leber congenital amaurosis"
  - closest text in source: "Mutations in RPGRIP1 have been shown to cause Leber congenital amaurosis, a group of retinal dystrophies that represent the most common genetic causes of congenital visual impairment in infants and children"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC4519163`: "a C2 domain with a canonical β sandwich structure that does not bind Ca(2+) and/or phospholipids and thus constitutes a unique type of protein-protein interaction module"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 39 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 32 |
| Terms named correctly | 32 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:608194` (3 mentions)
- `MGI:1932134` (3 mentions)

36 of 39 terms resolved to a current term; the rest could not be looked up either way.