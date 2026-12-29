---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-29T02:56:18.758713'
end_time: '2026-12-29T03:07:05.034681'
duration_seconds: 646.28
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Kaufman Oculocerebrofacial Syndrome
  mondo_id: MONDO:0009485
  category: Mendelian
  causal_genes: UBE3B
  omim_id: OMIM:244450
  synonyms: BPIDS; blepharophimosis-ptosis-intellectual disability syndrome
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
  web_search_requests: 12
  num_turns: 42
  total_cost_usd: 2.2526012150000003
  session_id: e1a3a6ae-39dc-45bd-983d-efb367f8a1fe
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 222
  retrieval_calls: 218
  assistant_text_blocks: 3
citation_count: 43
reference_validation:
  total_references: 29
  verified: 28
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.034
  quotes_checked: 6
  quotes_valid: 6
  relevance_assessed: 28
  on_topic: 15
  off_topic: 1
  off_topic_references:
  - PMID:5006210
  unresolved_references:
  - PMID:25691420
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 113
  verified: 25
  not_found: 0
  obsolete: 0
  unverifiable: 85
  confabulation_rate: 0.0
  labels_checked: 23
  labels_matching: 23
  not_configured: 3
  not_configured_terms:
  - ORPHA:2707
  - OMIM:244450
  - MGI:1891295
  service_unreachable: 82
  obsolescence_unchecked: 10
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Kaufman Oculocerebrofacial Syndrome
- **MONDO ID:** MONDO:0009485 (if available)
- **Causal gene(s):** UBE3B
- **OMIM:** OMIM:244450
- **Synonyms:** BPIDS; blepharophimosis-ptosis-intellectual disability syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Kaufman Oculocerebrofacial Syndrome** covering all of the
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

The shell can't reach the network without approval, so I'll read pages with the foreground web-fetch tool instead.

Penn's PDF was saved locally, so I can read it directly.

# Kaufman Oculocerebrofacial Syndrome (KOS): Disease Characteristics Report

Kaufman oculocerebrofacial syndrome (MONDO:0009485; OMIM 244450) is an autosomal recessive multiple-anomaly and neurodevelopmental disorder. It is caused by biallelic loss-of-function variants in **UBE3B** (HGNC:13478, 12q24.11), which encodes a HECT-type E3 ubiquitin ligase.

## Scope and limits of this report

**Sources read**
- Full text read directly: Cheon 2019 (PNAS).
- Full or partial text read through a page-fetch tool:
  - Abdelfattah 2025, Fida 2023, Venhoranta 2014 and Ambrozkiewicz 2020 (review).
  - Flex 2013, Kariminejad 2017 and Vashisth 2026, which were truncated.
- Most other papers, including Basel-Vanagaite 2012 and 2014, were available as abstracts only.
- The GeneReviews chapter was available only as its PubMed abstract.
- OMIM and Orphanet pages were blocked.

**Quotes**
- Quotes from Cheon 2019 were read directly.
- Other quotes came through the fetch tool. Check them character-for-character against PubMed before using them as knowledge-base snippets.

**Labels**
- "[Unverified extraction]" marks values from a machine summary of a table I could not read directly.
- "[Search excerpt]" marks facts seen only in a search-result excerpt.
- "Inference" marks my own reasoning.

**Curation points needing a decision**
1. Mouse models disagree on the direction of the spine-density change (Section 6).
2. BCKDK accumulates in knockout mice, but BCAA levels do not change. KOS should not be annotated as a BCAA-elevation disorder.
3. Low cholesterol is frequent but not universal.
4. BPIDS and KOS are now treated as one entity (Section 1).
5. Two variants have conflicting notation across papers (Section 4).

---

## 1. Disease information

**Overview.** GeneReviews (expert review; [PMID:27763745](https://pubmed.ncbi.nlm.nih.gov/27763745/), 2016, updated 28 July 2022) characterizes KOS by developmental delay, severe intellectual disability and distinctive craniofacial features. It states: "Most affected children have prenatal-onset microcephaly, hypotonia, and growth deficiency."

**History**
- 1971: Kaufman described four affected of seven sibs ([PMID:5006210](https://pubmed.ncbi.nlm.nih.gov/5006210/)).
- 2012: Biallelic UBE3B variants were found in "four patients from three unrelated families" with a blepharophimosis-ptosis-ID syndrome ([PMID:23200864](https://pubmed.ncbi.nlm.nih.gov/23200864/)).
- 2013: UBE3B was tied to classical KOS: "provide evidence that KOS is caused by UBE3B loss of function" ([PMID:23687348](https://pubmed.ncbi.nlm.nih.gov/23687348/)).

**Lump/split.** Basel-Vanagaite 2014 proposed the single name "Kaufman oculocerebrofacial syndrome" ([PMID:24615390](https://pubmed.ncbi.nlm.nih.gov/24615390/)). That series included two sibs previously diagnosed with Toriello-Carey syndrome and a patient published in 1990 as a "new" syndrome. MONDO also lists BPIDS as an exact synonym. Caution applies to clinically diagnosed cases from before 2012, because their genotype is unknown.

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0009485 (oculocerebrofacial syndrome, Kaufman type) | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0009485) |
| OMIM phenotype / gene | 244450 / 608047 | OLS4; [HGNC](https://rest.genenames.org/fetch/symbol/UBE3B) |
| Orphanet | ORPHA:2707 | OLS4 |
| MeSH | C537013 | OLS4 |
| UMLS / GARD / SNOMED CT / DOID | C1855663 / 0003084 / 722056009 / 0111456 | OLS4 |
| ICD-10 | Q87.0 [Search excerpt] | Search results only |
| ICD-11 | Not found | – |

**Synonyms:** KOS; BPIDS; blepharophimosis-ptosis-intellectual disability syndrome; oculocerebrofacial syndrome, Kaufman type.

**Type of evidence.** The literature consists of case reports and small family series, plus aggregated resources. I found no registry or EHR-derived cohort.

---

## 2. Etiology

- **Cause:** Germline biallelic UBE3B loss of function. ClinGen (structured database) classifies the gene-disease relationship as **Definitive**, autosomal recessive (Syndromic Disorders GCEP, 30 July 2021; [ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:13478)).
- **Risk factors:** Two carrier parents. Consanguinity recurs across reports from Italy, Iran, Saudi Arabia, Bahrain and Jordan ([PMID:23687348](https://pubmed.ncbi.nlm.nih.gov/23687348/); [PMID:28003643](https://pubmed.ncbi.nlm.nih.gov/28003643/); [PMID:38410982](https://pubmed.ncbi.nlm.nih.gov/38410982/); [PMID:37745637](https://pubmed.ncbi.nlm.nih.gov/37745637/); [PMID:41318572](https://pubmed.ncbi.nlm.nih.gov/41318572/)).
- **Modifier genes, protective factors, gene-environment interactions:** I found no support for any of these.

---

## 3. Phenotypes

### Frequency data

The available frequencies come from small, overlapping sources and should not be pooled.

- **A.** HPO annotations for the four patients in PMID:23200864 ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:244450)).
- **B.** Zaki 2020, nine Egyptian patients ([PMID:32949109](https://pubmed.ncbi.nlm.nih.gov/32949109/), abstract).
- **C.** Kariminejad 2017, Table 1, 15 molecularly confirmed patients ([PMID:28003643](https://pubmed.ncbi.nlm.nih.gov/28003643/)). **All C values are [Unverified extraction].**

| Phenotype | HPO term | A | B | C |
|---|---|---|---|---|
| **Neurodevelopmental** | | | | |
| Severe ID | HP:0010864 (Severe intellectual disability) | 4/4 | characteristic | 15/15 (DD/ID) |
| Motor delay | HP:0001270 (Motor delay) | 4/4 | – | – |
| Absent speech | HP:0001344 (Absent speech) | 4/4 | – | 13/15 |
| Hypotonia | HP:0008936 (Axial hypotonia); HP:0001252 (Hypotonia) | 4/4 | – | 15/15 |
| Microcephaly | HP:0000252 (Microcephaly) | listed | characteristic | 13/15 |
| Seizures | HP:0001250 (Seizure) | – | – | 9/15 |
| Autistic features | HP:0000729 (Autistic behavior) | – | 4/9 | – |
| Corpus callosum defect | HP:0002079 (Hypoplasia of the corpus callosum); HP:0001274 (Agenesis of corpus callosum) | – | all 7 imaged | 11/13 (any brain anomaly) |
| **Craniofacial** | | | | |
| Blepharophimosis | HP:0000581 (Blepharophimosis) | 4/4 | characteristic | 15/15 |
| Ptosis | HP:0000508 (Ptosis) | 3/4 | characteristic | 7/15 |
| Telecanthus | HP:0000506 (Telecanthus) | 4/4 | – | – |
| Epicanthus | HP:0000286 (Epicanthus) | – | characteristic | 15/15 |
| Upslanted fissures | HP:0000582 (Upslanted palpebral fissure) | 2/4 | characteristic | 10/15 |
| Sparse eyebrow | HP:0045075 (Sparse eyebrow) | 4/4 | – | 14/15 |
| Anteverted nares | HP:0000463 (Anteverted nares) | 4/4 | – | 13/15 |
| Narrow mouth | HP:0000160 (Narrow mouth) | 4/4 | – | 14/15 |
| Micrognathia | HP:0000347 (Micrognathia) | 4/4 | characteristic | 11/15 |
| Low-set or dysplastic ears | HP:0000369 (Low-set ears) | 4/4 | – | 14/15 |
| Cleft palate | HP:0000175 (Cleft palate) | – | 2/9 | – |
| **Growth, feeding, respiratory** | | | | |
| Failure to thrive | HP:0001508 (Failure to thrive) | 4/4 | – | – |
| Feeding difficulty | HP:0008872 (Feeding difficulties in infancy) | 4/4 | – | 14/14 |
| Neonatal respiratory distress | HP:0002643 (Neonatal respiratory distress) | 2/4 | – | 9/15 |
| Recurrent infections | HP:0002719 (Recurrent infections) | 3/4 | – | – |
| **Sensory and organ** | | | | |
| Hearing loss | HP:0000365 (Hearing impairment) | – | 2/9 | 10/15 |
| Microphthalmia | HP:0000568 (Microphthalmia) | – | – | 5/15 |
| Congenital heart disease | HP:0001631 (Atrial septal defect) | 2/4 (ASD) | 5/9 | – |
| Genital anomalies | HP:0008665 (Clitoral hypertrophy); HP:0000059 (Hypoplastic labia majora) | – | 5/9 | 8/15 |
| Renal anomalies | HP:0000107 (Renal cyst) | – | 1/9 | 6/15 |
| Talipes | HP:0001762 (Talipes equinovarus) | – | 5/9 | – |
| Constipation | HP:0002019 (Constipation) | 2/4 | – | – |
| **Laboratory** | | | | |
| Low cholesterol | HP:0003146 (Hypocholesterolemia) | 2/4 | – | 8/15 |

"Listed" means annotated without a frequency. "Characteristic" means named as typical in the abstract, without a count.

**Additional frequency data**
- **Speech:** Cheon 2019 cites complete lack of speech in "~89%" of KOS patients ([PMID:30808755](https://pubmed.ncbi.nlm.nih.gov/30808755/)).
- **Respiratory:** GeneReviews says breathing problems prolonged the birth hospitalization in "more than half of individuals" ([PMID:27763745](https://pubmed.ncbi.nlm.nih.gov/27763745/)).
- **Pre-molecular cases:** The "KOS" column of Flex 2013 Table 1 gives respiratory distress 7/7, delayed psychomotor development 8/8, microbrachycephaly 7/7, laryngeal stridor 3/4 and epicanthal folds 4/7. This column appears to count clinically diagnosed, ungenotyped patients (inference), so I would not merge it with UBE3B-confirmed frequencies ([PMID:23687348](https://pubmed.ncbi.nlm.nih.gov/23687348/)).

### Further features

- **Eye:** GeneReviews lists microcornea or microphthalmia, coloboma, optic nerve hypoplasia, refractive error, strabismus and entropion. Relevant terms are:
  - HP:0000482 (Microcornea)
  - HP:0000589 (Coloboma)
  - HP:0000609 (Optic nerve hypoplasia)
  - HP:0000545 (Myopia)
  - HP:0000486 (Strabismus)
- **Eye, single reports:** HP:0000647 (Sclerocornea) with severe visual impairment ([PMID:37745637](https://pubmed.ncbi.nlm.nih.gov/37745637/)), and HP:0034375 (Spherophakia) ([PMID:32949109](https://pubmed.ncbi.nlm.nih.gov/32949109/)).
- **Airway:** HP:0001601 (Laryngomalacia) and stridor are described as common ([PMID:31162149](https://pubmed.ncbi.nlm.nih.gov/31162149/)).
- **Heart:** HP:0001682 (Subvalvular aortic stenosis) ([PMID:32949109](https://pubmed.ncbi.nlm.nih.gov/32949109/)).
- **Distal limb and nail:** Absent terminal phalanx and nail, HP:0001798 (Anonychia) ([PMID:28003643](https://pubmed.ncbi.nlm.nih.gov/28003643/)). Hypoplastic nails and terminal phalanges were also seen in the Egyptian series.
- **Facial and limb additions:** Yilmaz 2018 proposed adding cheek prominence and limb anomalies to the phenotype ([PMID:29160006](https://pubmed.ncbi.nlm.nih.gov/29160006/)).
- **OAVS-like presentation:** Two sibs had epibulbar dermoid, HP:0008551 (Microtia) and multiple preauricular tags ([PMID:34012380](https://pubmed.ncbi.nlm.nih.gov/34012380/)).
- **Habitus:** Follow-up showed a "rather marfanoid body habitus" in one Saudi family ([PMID:38410982](https://pubmed.ncbi.nlm.nih.gov/38410982/)).

### Lipids: a feature needing care

- Low cholesterol is reported repeatedly ([PMID:23200864](https://pubmed.ncbi.nlm.nih.gov/23200864/); [PMID:24615390](https://pubmed.ncbi.nlm.nih.gov/24615390/)).
- It is not universal. A confirmed 16-year-old had normal total cholesterol (127 mg/dL) with low HDL (25 mg/dL) ([PMID:28003643](https://pubmed.ncbi.nlm.nih.gov/28003643/)).
- A 2026 neonate had the opposite pattern: severe HP:0002155 (Hypertriglyceridemia), high cholesterol and lipemia retinalis. The authors state: "Direct association cannot be established." ([PMID:42320594](https://pubmed.ncbi.nlm.nih.gov/42320594/)). I would not annotate this as a KOS phenotype.

### Onset, severity and quality of life

- Onset is congenital: HP:0003577 (Congenital onset), 4/4 in the HPO annotation.
- Impact on communication, feeding, vision, hearing and mobility can be inferred from the features above. I found no study using EQ-5D, SF-36 or a similar instrument.

---

## 4. Genetic and molecular information

**Gene and protein.** UBE3B is HGNC:13478, NCBI Gene 89910, UniProt [Q7Z3V4](https://rest.uniprot.org/uniprotkb/Q7Z3V4.txt), with 1,068 residues. UniProt annotates an IQ domain (29–58), a HECT domain (702–1068) and catalytic Cys1036. The MANE Select transcript is NM_130466.4.

**Variant spectrum.** All reported disease alleles are germline. They include nonsense, frameshift, splice, start-loss, missense and single-residue in-frame deletions.

| Variant | Type | Source |
|---|---|---|
| c.1A>G (p.Met1?) + c.1773delC (p.Phe591fs) | Start-loss + frameshift, compound heterozygous | [PMID:25691420](https://pubmed.ncbi.nlm.nih.gov/25691420/) |
| c.256delC (p.Leu86TyrfsX19) + c.941-1G>A | Frameshift + splice acceptor | [PMID:30808755](https://pubmed.ncbi.nlm.nih.gov/30808755/) |
| c.518C>A (p.Ser173Ter); c.2569-1G>C | Nonsense; splice | [PMID:31162149](https://pubmed.ncbi.nlm.nih.gov/31162149/) |
| c.545-2A>G + c.2223_2224delAG | Splice + frameshift | [PMID:23687348](https://pubmed.ncbi.nlm.nih.gov/23687348/), Table 1 |
| c.556C>T (p.Arg186Ter); c.1166G>A (p.Trp389Ter) | Nonsense, each homozygous | [PMID:23687348](https://pubmed.ncbi.nlm.nih.gov/23687348/) |
| c.630+1G>T; c.1692_1694delCTC (p.Ser565del); c.2975C>T (p.Pro992Leu) | Splice; in-frame deletion; HECT missense | [PMID:38410982](https://pubmed.ncbi.nlm.nih.gov/38410982/) |
| c.1076G>A (p.Trp359Ter) | Nonsense, likely Egyptian founder | [PMID:32949109](https://pubmed.ncbi.nlm.nih.gov/32949109/) |
| c.1741+2T>C | Splice donor, homozygous | [PMID:41318572](https://pubmed.ncbi.nlm.nih.gov/41318572/) |
| c.1925A>G (p.Gln642Arg) + c.2887G>A (p.Asp963Asn) | Missense, compound heterozygous | [PMID:30808755](https://pubmed.ncbi.nlm.nih.gov/30808755/) |
| c.1956+1G>A | Splice donor; ClinVar P/LP | [ClinVar 521558](https://www.ncbi.nlm.nih.gov/clinvar/variation/521558/) |
| c.2180A>C (p.Gln727Pro) | HECT missense | [PMID:23687348](https://pubmed.ncbi.nlm.nih.gov/23687348/), Table 1 |
| c.2990G>C (p.Arg997Pro) | HECT missense; ClinVar P/LP | [ClinVar 208729](https://www.ncbi.nlm.nih.gov/clinvar/variation/208729/) |
| c.3139_3141del (p.Lys1047del) | In-frame deletion near Cys1036 | [PMID:28003643](https://pubmed.ncbi.nlm.nih.gov/28003643/) |

**Notation conflicts**
- **c.1741+2:** Flex 2013 Table 1 prints c.1741+2**G**>C for a Basel-Vanagaite 2012 patient. Abdelfattah 2025 uses c.1741+2**T**>C and attributes the earlier ClinVar record to the same 2012 group. A canonical GT donor has T at +2, so G>C is probably a typographical error (inference).
- **p.Arg157Ter:** Fida 2023 gives c.469C>T in the text and c.496C>T in its table. Position 469 is the first base of codon 157, so c.469C>T is consistent (inference) ([PMID:37745637](https://pubmed.ncbi.nlm.nih.gov/37745637/)).

**Missense caution.** UniProt records p.Gln642Arg and p.Asp963Asn as of uncertain significance. In that patient, lymphoblastoid UBE3B protein levels were unchanged, whereas both sibs with truncating or splice alleles had complete loss ([PMID:30808755](https://pubmed.ncbi.nlm.nih.gov/30808755/)).

**Population frequency**
- Cheon 2019 reports gnomAD frequencies of 0.0137% for the p.Asp963Asn allele and 0.0016% for the c.256delC allele.
- ClinVar lists c.2990G>C at 0.00001 in TOPMed.
- I did not retrieve gnomAD gene constraint or an aggregate carrier frequency.

**ClinVar volume.** A query for UBE3B with the pathogenic property returned 64 records. This may include large multigene CNVs, so it is not a count of KOS alleles.

**Structural variants**
- GeneReviews reported no UBE3B deletion in individuals with a firm KOS diagnosis [Search excerpt].
- A laboratory marketing case study describes a 219-bp partial-exon deletion in trans with an indel. It was missed by microarray and exome and found by genome sequencing ([Variantyx](https://www.variantyx.com/resources/case-studies/ube3b-deletion-kaufman-oculocerebrofacial-syndrome/)). This is not peer-reviewed.

**Genotype-phenotype correlation**
- No firm correlation was found.
- Homozygous missense changes outside the HECT domain were reported in a mildly dysmorphic patient ([PMID:24615390](https://pubmed.ncbi.nlm.nih.gov/24615390/)).
- Abdelfattah 2025 says hypomorphic alleles may be milder but gives no citation for it.

**Dosage.** ClinGen haploinsufficiency score is 30 (autosomal recessive gene) and triplosensitivity is 0.

**Epigenetic signature.** I found no KOS methylation signature or primary epigenetic mechanism.

---

## 5. Environmental information

I found no evidence for environmental, lifestyle or infectious causes. Recurrent infections are a consequence of the disease, not a trigger.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **Biallelic UBE3B variants lead to** loss or impairment of the ligase. *Demonstrated* as protein loss in two sibs' cells ([PMID:30808755](https://pubmed.ncbi.nlm.nih.gov/30808755/)). Mutating Cys1036 or deleting the HECT domain abolishes ubiquitylation activity in vitro ([PMID:28003368](https://pubmed.ncbi.nlm.nih.gov/28003368/)).
2. **Loss of ligase activity results in** reduced substrate ubiquitination and substrate accumulation. *Demonstrated* in mouse tissue and neural stem cells. The mechanism then branches.

   **Branch A: metabolic (BCKDK)**
   - A1. Loss of UBE3B **causes** BCKDK (HGNC:16902) to accumulate in cortex, liver and muscle without a change in mRNA. *Demonstrated in mouse.*
   - A2. In skeletal muscle, excess BCKDK **leads to** increased BCKDHA phosphorylation and a ~2.55-fold fall in ketoacid-driven respiration. *Demonstrated in mouse muscle; not seen in liver.*
   - A3. This **is proposed to cause** weakness and hypotonia. *Inferred by the authors.*
   - A4. Altered TCA-cycle and nucleotide metabolites in mice and in three patients **are proposed to contribute to** brain dysfunction. *Association only.*

   **Branch B: synaptic (calcineurin and synaptic proteins)**
   - B1. Loss of Ube3b **causes** failure to ubiquitinate Ppp3cc, the calcineurin γ catalytic subunit (HGNC:9316). *Demonstrated in mouse.*
   - B2. Excess Ppp3cc **leads to** abnormal spine density; its overexpression "phenocopies Ube3b loss" in this respect ([PMID:32249816](https://pubmed.ncbi.nlm.nih.gov/32249816/)).
   - B3. In parallel, 116 proteins showed higher abundance with less ubiquitination in knockout neural stem cells ([PMID:41844341](https://pubmed.ncbi.nlm.nih.gov/41844341/)).
   - B4. Abnormal dendrites and synapses **result in** learning, social and vocal deficits in mice. *Supported by conditional knockouts.*
   - B5. The same process **is presumed to cause** human ID and absent speech. *Inferred.*

   **Branch C: growth and cholesterol**
   - C1. Ube3b disruption **leads to** reduced body and brain size and lower cholesterol synthesis in mice ([PMID:23200864](https://pubmed.ncbi.nlm.nih.gov/23200864/)). *The substrate linking UBE3B to cholesterol is unknown.*

   **Branch D: craniofacial, ocular, cardiac and limb malformation**
   - D1. *No substrate or developmental pathway has been demonstrated.* This is a genuine knowledge gap.

### Evidence detail

**BCKDK and metabolism** ([PMID:30808755](https://pubmed.ncbi.nlm.nih.gov/30808755/); mouse, in vitro and three patients)
- Proteomics identified 22 high-confidence interactors, including BCKDK, BCKDHA and DBT.
- UBE3B ubiquitinated BCKDK. Ubiquitination of BCKDHA or DBT was not detected.
- **Key negative result:** "we did not observe any significant changes in BCAAs or their metabolites in plasma and cortex from Ube3b−/− mice or in plasma from KOS patients."
- The authors conclude "that KOS is not a phenocopy of MSUD."
- Patient plasma showed reduced guanine, adenosine, NAD and glucose 6-phosphate. The comparison was three affected people against three unaffected relatives, so this is preliminary.
- BCKDK was mutated in the opposite direction in a separate disorder, MONDO:0013970 (branched-chain keto acid dehydrogenase kinase deficiency). Cheon 2019 notes that loss-of-function BCKDK variants cause ID, autism and epilepsy.

**Conflict: direction of synaptic change**

| Model | Finding | Source |
|---|---|---|
| Constitutive knockout | Spine density ~28–31% lower; dendritic length ~34–42% lower | [PMID:30808755](https://pubmed.ncbi.nlm.nih.gov/30808755/) |
| CNS-wide (nestin-Cre) knockout | Spine density ~43% lower; excitatory synapses ~53% lower | [PMID:41844341](https://pubmed.ncbi.nlm.nih.gov/41844341/) |
| Brain-specific knockout, young adult hippocampus | Excitatory synapse density lower | [PMID:36623761](https://pubmed.ncbi.nlm.nih.gov/36623761/) |
| Dorsal forebrain (Emx1) knockout | Spine density **higher**, with abnormal morphology | [PMID:32249816](https://pubmed.ncbi.nlm.nih.gov/32249816/) |

Simplified dendrites are consistent across models, but the spine-density direction is not. Region, age, Cre driver or method could explain the difference (inference). I recommend annotating "abnormal spine density" without a direction, or recording both findings.

**Regulation of UBE3B**
- Calmodulin binds the IQ motif, and removing the motif increases ligase activity in vitro ([PMID:28003368](https://pubmed.ncbi.nlm.nih.gov/28003368/)). A 2026 structural study confirmed high-affinity apo-calmodulin binding ([PMID:42925016](https://pubmed.ncbi.nlm.nih.gov/42925016/)).
- "self-ubiquitylation of UBE3B on K665 induces oligomerization" and inactivates the enzyme ([PMID:34599943](https://pubmed.ncbi.nlm.nih.gov/34599943/)).
- KOS missense proteins p.Gly779Arg and p.Arg997Pro failed to rescue dendritic defects in mouse neurons (review, [PMID:33182779](https://pubmed.ncbi.nlm.nih.gov/33182779/)).

**Mitochondria: also conflicting**
- "Knockdown of UBE3B in human cells induces changes in mitochondrial morphology and physiology" ([PMID:28003368](https://pubmed.ncbi.nlm.nih.gov/28003368/)).
- Neural stem cells from knockout mice showed no change in mitochondrial morphology ([PMID:30808755](https://pubmed.ncbi.nlm.nih.gov/30808755/)).

**Immune involvement.** I found no primary immune defect described.

**Advanced profiling.** Proteomics, metabolomics and bulk cortical RNA-seq exist in mouse. I found no patient single-cell, spatial or organoid study.

### Suggested ontology terms

- **GO process:**
  - GO:0006511 (ubiquitin-dependent protein catabolic process)
  - GO:0000209 (protein polyubiquitination)
  - GO:0051865 (protein autoubiquitination)
  - GO:0048813 (dendrite morphogenesis)
  - GO:0060996 (dendritic spine development)
  - GO:0050808 (synapse organization)
  - GO:0006695 (cholesterol biosynthetic process)
  - GO:0071625 (vocalization behavior)
  - GO:0035176 (social behavior)
  - GO:0007612 (learning)
  - GO:0009083 (branched-chain amino acid catabolic process), only with the BCAA caveat above
- **GO function:** GO:0061630 (ubiquitin protein ligase activity); GO:0005516 (calmodulin binding)
- **CL:**
  - CL:0010012 (cerebral cortex neuron)
  - CL:0002608 (hippocampal neuron)
  - CL:0000598 (pyramidal neuron)
  - CL:0008002 (skeletal muscle fiber)
- **CHEBI:** CHEBI:16113 (cholesterol); CHEBI:22918 (branched-chain amino acid); CHEBI:29108 (calcium(2+))

---

## 7. Anatomical structures affected

| Level | Structures |
|---|---|
| Primary organs | Brain, UBERON:0001456 (face), UBERON:0000970 (eye) |
| Brain regions | UBERON:0002336 (corpus callosum), UBERON:0000956 (cerebral cortex), UBERON:0002421 (hippocampal formation), UBERON:0004086 (brain ventricle) |
| Mouse-specific | UBERON:0008930 (somatosensory cortex) thinner; primary motor cortex preserved |
| Other systems | UBERON:0001737 (larynx), UBERON:0000948 (heart), UBERON:0001134 (skeletal muscle tissue), ear, urogenital tract, distal limb |
| Subcellular | GO:0005739 (mitochondrion), GO:0014069 (postsynaptic density), GO:0043197 (dendritic spine) |

- In mouse brain, Ube3b expression is highest in the hippocampus and cortical layers II/III and V. Across all tissues it is highest in testis ([PMID:30808755](https://pubmed.ncbi.nlm.nih.gov/30808755/)).
- UniProt assigns mitochondrion by direct assay and postsynaptic density by similarity to mouse.
- I found no systematic data on lateralization. Unilateral findings occur, such as one non-functioning kidney ([PMID:28003643](https://pubmed.ncbi.nlm.nih.gov/28003643/)).

---

## 8. Temporal development

- **Onset:** Prenatal or congenital, with prenatal-onset microcephaly in most ([PMID:27763745](https://pubmed.ncbi.nlm.nih.gov/27763745/)).
- **Neonatal period and infancy:** Respiratory distress, stridor, poor feeding and failure to thrive dominate.
- **Childhood onward:** Severe, lifelong developmental disability with absent or minimal speech.
- **Course:** Galarreta 2019 describes a "relatively homogenous natural history" ([PMID:31162149](https://pubmed.ncbi.nlm.nih.gov/31162149/)). I found no evidence of neurodegeneration or regression, and no formal staging.
- **Growth can improve.** One confirmed boy was at the 5th centile for birth weight but reached the 50th centile for height and 25th–50th for head circumference at 16 years ([PMID:28003643](https://pubmed.ncbi.nlm.nih.gov/28003643/)).
- **Critical period:** Unknown in humans. Mouse data suggest Ube3b is also needed to *maintain* synapses in young adulthood ([PMID:36623761](https://pubmed.ncbi.nlm.nih.gov/36623761/)). A treatment window extending past birth is speculative.

---

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Penetrance:** I found no formal estimate and no report of an unaffected person with confirmed biallelic pathogenic variants.
- **Carriers:** Parents in the reports reviewed were unaffected. Heterozygous mice were indistinguishable from wild type.
- **Expressivity:** Variable for organ malformations, more consistent for ID and facial features.
- **Prevalence and incidence:** Unknown. MedlinePlus states "The prevalence of Kaufman oculocerebrofacial syndrome is unknown" ([MedlinePlus](https://medlineplus.gov/genetics/condition/kaufman-oculocerebrofacial-syndrome/), updated January 2017).

**Reported case counts**
- Galarreta 2019 reviewed 26 published cases and added 5.
- Zaki 2020 counted 24 worldwide before adding 9, so counting methods differ between reviews.
- Eight Saudi patients followed in 2024, plus several single cases and sib pairs.
- My rough tally is about 50 published patients. This is an estimate with possible overlap, not a published figure.

**Founder effect.** c.1076G>A was found in "three patients from two unrelated families who shared similar haplotype", suggesting an Egyptian founder allele ([PMID:32949109](https://pubmed.ncbi.nlm.nih.gov/32949109/)).

**Sex ratio.** Fida 2023 notes that most reported cases are female but that no study confirms an association. With a recessive autosomal gene and small numbers, ascertainment bias is likely (inference).

**Not applicable or not found:** anticipation (not expected); germline mosaicism (no reports found).

---

## 10. Diagnostics

**Criteria.** No formal clinical diagnostic criteria have been published (GeneReviews [Search excerpt]). Diagnosis requires developmental delay or ID plus biallelic pathogenic UBE3B variants ([PMID:27763745](https://pubmed.ncbi.nlm.nih.gov/27763745/)).

**Genetic testing (suggested approach; synthesis, not a guideline)**
1. Exome or genome sequencing, NCIT:C101295 (Whole Exome Sequencing), as first-line testing. Most recent reports reached the diagnosis this way.
2. Chromosomal microarray remains useful for the differential but will not detect the typical UBE3B lesion.
3. If only one pathogenic allele is found and the phenotype fits, look for a small exon-level deletion or a non-coding variant with genome sequencing.
4. RNA analysis may help classify splice variants.
5. Confirm phase in the parents.

Karyotype, mitochondrial DNA and repeat-expansion testing have no specific role in confirming KOS.

**Laboratory.** A lipid profile is reasonable, but normal cholesterol does not exclude KOS. No validated biomarker exists, and the metabolomic findings are research-grade.

**Imaging and functional tests**
- NCIT:C16809 (Magnetic Resonance Imaging) of the brain: all seven patients imaged in the Egyptian series had callosal hypogenesis or near-complete agenesis. A normal MRI is possible ([PMID:41318572](https://pubmed.ncbi.nlm.nih.gov/41318572/)).
- Echocardiogram, renal ultrasound, ophthalmology and audiology assessments. EEG if seizures are suspected.

**Differential diagnosis**

| Condition | Relationship to KOS | Source |
|---|---|---|
| MONDO:0011365 (blepharophimosis - intellectual disability syndrome, SBBYS type) | KAT6B, heterozygous; long thumbs and great toes | [Search excerpt] |
| MONDO:0009583 (blepharophimosis - intellectual disability syndrome, Ohdo type) | Overlapping blepharophimosis and ID | [PMID:23687348](https://pubmed.ncbi.nlm.nih.gov/23687348/) |
| MONDO:0010035 (Smith-Lemli-Opitz syndrome) | Overlapping features | [PMID:23687348](https://pubmed.ncbi.nlm.nih.gov/23687348/) |
| MONDO:0009124 (Dubowitz syndrome) | Initial suspicion in one confirmed patient | [PMID:28003643](https://pubmed.ncbi.nlm.nih.gov/28003643/) |
| Marden-Walker syndrome | Overlapping features | [PMID:23687348](https://pubmed.ncbi.nlm.nih.gov/23687348/) |
| MONDO:0009021 (Toriello-Carey syndrome) | Earlier diagnosis in two UBE3B-positive sibs | [PMID:24615390](https://pubmed.ncbi.nlm.nih.gov/24615390/) |
| MONDO:0009079 (DOORS syndrome) | Nail and phalangeal overlap; blepharophimosis, microcornea and long face argue against it | [PMID:28003643](https://pubmed.ncbi.nlm.nih.gov/28003643/) |
| MONDO:0015452 (Coffin-Siris syndrome) | Nail hypoplasia overlap; different facial gestalt | [PMID:28003643](https://pubmed.ncbi.nlm.nih.gov/28003643/) |
| Oculoauriculovertebral spectrum | Epibulbar dermoid, microtia, tags | [PMID:34012380](https://pubmed.ncbi.nlm.nih.gov/34012380/) |
| MED25-related eye-ID syndrome | Homozygous MED25 variant; abstract compares it with KOS | [PMID:25792360](https://pubmed.ncbi.nlm.nih.gov/25792360/) |

I could not read the GeneReviews differential diagnosis table, so this list may be incomplete.

**Screening.** I found no newborn screening program. Cascade carrier testing is possible once familial variants are known.

---

## 11. Outcome and prognosis

- **Life expectancy:** "Affected individuals can live into adulthood; however, their average life expectancy is unknown." ([MedlinePlus](https://medlineplus.gov/genetics/condition/kaufman-oculocerebrofacial-syndrome/)). One molecularly studied patient was 20 years old at report ([PMID:30808755](https://pubmed.ncbi.nlm.nih.gov/30808755/)). Adult phenotypes are described in [PMID:24615390](https://pubmed.ncbi.nlm.nih.gov/24615390/).
- **Mortality:** No survival rate is available. An untested, similarly affected sister of a confirmed patient died of pneumonia at 18 months ([PMID:28003643](https://pubmed.ncbi.nlm.nih.gov/28003643/)). The neonatal deaths in the 2025 Jordanian family were not confirmed as KOS and should not be counted.
- **Function:** Severe ID and absent speech imply lifelong dependence (inference). The confirmed 16-year-old was non-verbal but understood simple commands and had "a cheerful and friendly disposition."
- **Complications:** Respiratory disease, feeding failure, seizures, contractures, scoliosis, and vision and hearing loss.
- **Prognostic factors:** None validated. Early airway and respiratory severity is a plausible driver of early mortality (inference).

---

## 12. Treatment

There is no disease-specific treatment. Fida 2023 notes that no clinical guideline for KOS exists. A [ClinicalTrials.gov](https://clinicaltrials.gov/api/v2/studies?query.term=UBE3B%20OR%20%22Kaufman%20oculocerebrofacial%22) query for UBE3B or the disease name returned **zero studies**.

**Supportive management** (GeneReviews abstract, [PMID:27763745](https://pubmed.ncbi.nlm.nih.gov/27763745/), unless noted)

| Need | Intervention | NCIT term |
|---|---|---|
| Overall care | Multidisciplinary, symptom-directed | NCIT:C15747 (Supportive Care) |
| Communication | Speech therapy from infancy | NCIT:C159273 (Speech Language Therapy) |
| Learning | Educational intervention from infancy | NCIT:C159269 (Special Education) |
| Motor function | Physical and occupational therapy (my suggestion; not named in the abstract) | NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy) |
| Seizures | Standard anti-seizure medication | NCIT:C264 (Anticonvulsant Agent) |
| Feeding and growth | Early feeding support; high-calorie formula in one case ([PMID:41318572](https://pubmed.ncbi.nlm.nih.gov/41318572/)) | NCIT:C15433 (Nutritional Support) |
| Hearing loss | Routine management | NCIT:C183182 (Hearing Aid) |
| Cleft palate | Repair at 2 years improved feeding in one patient ([PMID:28003643](https://pubmed.ncbi.nlm.nih.gov/28003643/)) | NCIT:C168380 (Palatorrhaphy) |
| Cardiac, urogenital, skeletal, ocular | Routine specialty and surgical care | NCIT:C15329 (Surgical Procedure) |

**Lipids.** I found no evidence for cholesterol supplementation in KOS. In the neonate with severe hypertriglyceridemia, a fat-restricted diet plus NCIT:C29047 (Fenofibrate) normalized lipids and the fundus within one month ([PMID:42320594](https://pubmed.ncbi.nlm.nih.gov/42320594/)). That treated the co-occurring lipid disorder, not KOS.

**Experimental directions (preclinical only)**
- **BCKDK targeting:** "Treatment strategies designed to target BCKDK may have beneficial clinical effects in KOS." This is author opinion with no efficacy data. The same authors caution that maple syrup urine disease therapies such as diet modification and liver transplantation may not work ([PMID:30808755](https://pubmed.ncbi.nlm.nih.gov/30808755/)).
- **Calcineurin pathway:** A theoretical target. I found no in vivo rescue data.
- **Gene, cell or RNA therapy; pharmacogenomics:** Nothing found.

---

## 13. Prevention

- **Primary:** Reproductive options only. NCIT:C15240 (Genetic Counseling) should cover the 25% recurrence risk when both parents are carriers. Carrier, prenatal and preimplantation testing are possible once familial variants are known ([PMID:27763745](https://pubmed.ncbi.nlm.nih.gov/27763745/)).
- **Secondary:** Early sequencing of infants with microcephaly, hypotonia, blepharophimosis and feeding or airway problems, especially with parental consanguinity.
- **Tertiary, surveillance** ([PMID:27763745](https://pubmed.ncbi.nlm.nih.gov/27763745/)):

| Domain | Interval |
|---|---|
| Development, growth, vision, hearing | At least annually |
| Contractures, scoliosis | At least annually |
| Seizures, respiratory issues | Every visit |

I found no KOS-specific immunization or drug prophylaxis guidance. Population screening and environmental prevention are not applicable.

---

## 14. Other species and natural disease

**Cattle, NCBITaxon:9913 (Bos taurus): PIRM syndrome** ([PMID:25306138](https://pubmed.ncbi.nlm.nih.gov/25306138/); [OMIA 001934](https://omia.org/OMIA001934/9913/))
- PIRM stands for ptosis, intellectual disability, retarded growth and mortality. It is an autosomal recessive disease of Ayrshire cattle.
- The cause is rs475678587, a G>A change at the last base of UBE3B exon 23. It is nominally synonymous (p.E692E) but causes in-frame skipping of exon 23.
- The predicted protein lacks 40 amino acids, 20 of them in the HECT domain. No protein assay was reported.
- All 18 affected animals tested were homozygous.
- Carrier frequency was 17.1% among 129 Finnish Ayrshire AI bulls.
- The variant tracks with the AH1 fertility haplotype (26.1% frequency in US Ayrshire). The 2014 authors called this link probable, while OMIA treats PIRM and AH1 as one entry.
- The authors conclude: "The bovine phenotype resembles human Kaufman oculocerebrofacial syndrome."

**Orthologs:** mouse *Ube3b* (NCBI Gene 117146; MGI:1891295), and *C. elegans oxi-1* as the probable ortholog. Zoonotic transmission is not applicable.

---

## 15. Model organisms

| Model | Key phenotype | Matches KOS | Limits |
|---|---|---|---|
| Mouse gene-trap / disrupted *Ube3b* ([PMID:23200864](https://pubmed.ncbi.nlm.nih.gov/23200864/); [MGI](https://www.informatics.jax.org/marker/MGI:1891295)) | Reduced viability, weight, brain size and cholesterol synthesis; impaired hearing and eye inflammation per MGI | Growth, brain size, lipids, hearing | Early lethality |
| Mouse constitutive knockout ([PMID:30808755](https://pubmed.ncbi.nlm.nih.gov/30808755/)) | ~30% lower weight, ~10% shorter, near-absent vocalization, weak grip, callosal hypoplasia, large ventricles | Growth, speech, hypotonia, MRI | Reduced grooming and marble burying, not an increase in repetitive behavior |
| Mouse CNS-wide knockout ([PMID:41844341](https://pubmed.ncbi.nlm.nih.gov/41844341/)) | Few vocalizations, ~58% less social interaction, impaired learning, ~40% fewer cortical UP states | Cognition, social, speech | Does not model peripheral disease |
| Mouse dorsal forebrain knockout ([PMID:32249816](https://pubmed.ncbi.nlm.nih.gov/32249816/)) | Impaired spatial learning, altered social interaction, repetitive behavior | Cognition, behavior | Opposite spine-density direction |
| *C. elegans oxi-1* ([PMID:23200864](https://pubmed.ncbi.nlm.nih.gov/23200864/)) | Ubiquitin-proteasome function, needed under oxidative stress | Molecular role only | No syndromic phenotype |
| Human cell knockdown ([PMID:28003368](https://pubmed.ncbi.nlm.nih.gov/28003368/)) | Mitochondrial change, "severe suppression of cellular proliferation" | Cellular role | Not patient neurons |

**Viability differs between alleles.** The 2012 line had reduced viability. The 2019 knockout was born in "expected Mendelian ratios". A bioRxiv preprint reports its conventional knockouts died at about three weeks [Search excerpt] ([bioRxiv 672923](https://www.biorxiv.org/content/10.1101/672923.full.pdf)).

**Species terms:** NCBITaxon:10090 (Mus musculus); NCBITaxon:6239 (Caenorhabditis elegans).

**Resources.** MGI lists 13 Ube3b alleles and links the tm1a(EUCOMM)Hmgu homozygote to KOS.

**Main gap.** The models inform brain, growth, muscle and metabolism. None I found explains the facial, ocular, cardiac or distal limb malformations.

---

## Recent developments (2023–2026)

- **2023:** Loss of excitatory synapses in young adult knockout hippocampus ([PMID:36623761](https://pubmed.ncbi.nlm.nih.gov/36623761/)). A case with two splice variants ([PMID:36444497](https://pubmed.ncbi.nlm.nih.gov/36444497/)). A Bahraini case with sclerocornea ([PMID:37745637](https://pubmed.ncbi.nlm.nih.gov/37745637/)).
- **2024:** Eight Saudi patients and three novel variants ([PMID:38410982](https://pubmed.ncbi.nlm.nih.gov/38410982/)).
- **2025:** Detailed phenotype for c.1741+2T>C ([PMID:41318572](https://pubmed.ncbi.nlm.nih.gov/41318572/)). Despite its title, the article contains no tabulated overview of reported patients.
- **2026:** Synaptic proteome and cortical network defects ([PMID:41844341](https://pubmed.ncbi.nlm.nih.gov/41844341/)). UBE3B variants found in one child in an exome study of persistent tachypnea of infancy ([PMID:42140483](https://pubmed.ncbi.nlm.nih.gov/42140483/)) and in an Egyptian anophthalmia/microphthalmia cohort ([PMID:41953648](https://pubmed.ncbi.nlm.nih.gov/41953648/)).

UBE3B is also studied in cancer, for example breast cancer ([PMID:37783786](https://pubmed.ncbi.nlm.nih.gov/37783786/)). That work concerns somatic tumor biology. I found no evidence that germline KOS predisposes to cancer.

## Priority checks before curation

1. Read Table 1 of [PMID:28003643](https://pubmed.ncbi.nlm.nih.gov/28003643/) directly. Its microcornea count (2/15 as extracted) conflicts with the paper's own text (1/14).
2. Read the full GeneReviews chapter ([NBK390670](https://www.ncbi.nlm.nih.gov/books/NBK390670/)) for frequencies, prevalence and the differential table.
3. Read the full text of [PMID:23200864](https://pubmed.ncbi.nlm.nih.gov/23200864/) for cholesterol values, variant notation and mouse survival.
4. Read the full text of [PMID:31162149](https://pubmed.ncbi.nlm.nih.gov/31162149/), the largest literature review I found, for better pooled frequencies.
5. Retrieve gnomAD data for carrier frequency.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 29 |
| Resolved | 28 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 28 |
| On topic | 15 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:25691420` (3 mentions) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:5006210` (3 mentions) - An oculocerebrofacial syndrome.
  - shared terms: disease, gene

Weighed against this report's own most characteristic terms: `found`, `ube3b`, `kos`, `variant`, `patient`, `phenotype`, `cholesterol`, `disease`, `mouse`, `loss`, `growth`, `severe`, `confirmed`, `carrier`, `feature`, `speech`, `change`, `feeding`, `gene`, `hearing`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 113 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 85 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 23 |
| Terms named correctly | 23 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:2707` (1 mention), reported as "Orphanet"
- `OMIM:244450` (2 mentions)
- `MGI:1891295` (3 mentions)

### Terms the ontology service could not be reached for

82 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0010864` (1 mention)
- `HP:0008936` (1 mention)
- `HP:0000729` (1 mention)
- `HP:0001274` (1 mention)
- `HP:0000581` (1 mention)
- `HP:0000506` (1 mention)
- `HP:0000286` (1 mention)
- `HP:0045075` (1 mention)
- `HP:0000463` (1 mention)
- `HP:0000160` (1 mention)
- `HP:0000369` (1 mention)
- `HP:0001508` (1 mention)
- `HP:0002643` (1 mention)
- `HP:0000365` (1 mention)
- `HP:0001631` (1 mention)
- `HP:0008665` (1 mention)
- `HP:0000059` (1 mention)
- `HP:0000107` (1 mention)
- `HP:0000486` (1 mention)
- `HP:0000647` (1 mention)
- `HP:0034375` (1 mention)
- `HP:0001601` (1 mention)
- `HP:0008551` (1 mention)
- `HP:0003577` (1 mention)
- `GO:0006511` (1 mention)
- `GO:0000209` (1 mention)
- `GO:0051865` (1 mention)
- `GO:0048813` (1 mention)
- `GO:0060996` (1 mention)
- `GO:0050808` (1 mention)
- `GO:0006695` (1 mention)
- `GO:0071625` (1 mention)
- `GO:0035176` (1 mention)
- `GO:0007612` (1 mention)
- `GO:0009083` (1 mention)
- `GO:0061630` (1 mention)
- `GO:0005516` (1 mention)
- `CL:0010012` (1 mention)
- `CL:0002608` (1 mention)
- `CL:0000598` (1 mention)
- `CL:0008002` (1 mention)
- `CHEBI:16113` (1 mention)
- `CHEBI:22918` (1 mention)
- `CHEBI:29108` (1 mention)
- `UBERON:0001456` (1 mention)
- `UBERON:0000970` (1 mention)
- `UBERON:0002336` (1 mention)
- `UBERON:0000956` (1 mention)
- `UBERON:0002421` (1 mention)
- `UBERON:0004086` (1 mention)
- `UBERON:0008930` (1 mention)
- `UBERON:0001737` (1 mention)
- `UBERON:0000948` (1 mention)
- `UBERON:0001134` (1 mention)
- `GO:0005739` (1 mention)
- `GO:0014069` (1 mention)
- `GO:0043197` (1 mention)
- `HP:0000007` (1 mention)
- `NCIT:C101295` (1 mention)
- `NCIT:C16809` (1 mention)
- `MONDO:0011365` (1 mention)
- `MONDO:0009583` (1 mention)
- `MONDO:0010035` (1 mention)
- `MONDO:0009124` (1 mention)
- `MONDO:0009021` (1 mention)
- `MONDO:0009079` (1 mention)
- `MONDO:0015452` (1 mention)
- `NCIT:C15747` (1 mention)
- `NCIT:C159273` (1 mention)
- `NCIT:C159269` (1 mention)
- `NCIT:C15302` (1 mention)
- `NCIT:C121351` (1 mention)
- `NCIT:C264` (1 mention)
- `NCIT:C15433` (1 mention)
- `NCIT:C183182` (1 mention)
- `NCIT:C168380` (1 mention)
- `NCIT:C15329` (1 mention)
- `NCIT:C29047` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:9913` (1 mention)
- `NCBITaxon:10090` (1 mention)
- `NCBITaxon:6239` (1 mention)

### Terms whose obsolescence could not be checked

10 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0001252` (1 mention)
- `HP:0001250` (1 mention)
- `HP:0002079` (1 mention)
- `HP:0000582` (1 mention)
- `HP:0008872` (1 mention)
- `HP:0002719` (1 mention)
- `HP:0003146` (1 mention)
- `HP:0000545` (1 mention)
- `HP:0002155` (1 mention)
- `MONDO:0013970` (1 mention)

25 of 113 terms resolved to a current term; the rest could not be looked up either way.