---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-6
cached: false
start_time: '2026-12-31T19:18:41.876425'
end_time: '2026-12-31T19:29:39.915483'
duration_seconds: 658.04
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CNOT9-Related Developmental Disorder
  mondo_id: MONDO:0700353
  category: Mendelian
  causal_genes: CNOT9
  omim_id: not recorded
  synonyms: RQCD1-related neurodevelopmental disorder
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
  - claude-opus-5-6
  web_search_requests: 18
  num_turns: 36
  total_cost_usd: 2.31420306
  session_id: e23c0b72-a779-423b-9133-791ccf095252
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 205
  retrieval_calls: 203
  assistant_text_blocks: 3
citation_count: 35
reference_validation:
  total_references: 23
  verified: 22
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.043
  quotes_checked: 8
  quotes_valid: 8
  relevance_assessed: 22
  on_topic: 6
  off_topic: 1
  off_topic_references:
  - PMID:17189474
  unresolved_references:
  - PMID:28165457
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 95
  verified: 88
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 61
  labels_matching: 61
  not_configured: 3
  not_configured_terms:
  - NOT10:NOT11
  - MGI:1928902
  - NC_000002.12:218
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CNOT9-Related Developmental Disorder
- **MONDO ID:** MONDO:0700353 (if available)
- **Causal gene(s):** CNOT9
- **OMIM:** not recorded
- **Synonyms:** RQCD1-related neurodevelopmental disorder
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CNOT9-Related Developmental Disorder** covering all of the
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

I've got the curation records and most of the seven-patient cohort data. Next I'm filling in per-patient features, variant modelling and the remaining ontology terms, then I'll write the report.

# CNOT9-Related Developmental Disorder: research report

## Scope and evidence limits

**Disease and gene.** This report covers MONDO:0700353 (CNOT9-related developmental disorder with seizures), caused by heterozygous variants in **CNOT9** (HGNC:10445, formerly *RQCD1*, at 2q35).

**Evidence base.** The clinical picture rests on one seven-person cohort, von Wintzingerode et al. 2023 (PMID 37092538), plus one conference abstract. I found no other clinical report in PubMed, Europe PMC or web searches.

**How sources were read.**
- **Cohort paper:** I read the abstract from NCBI. The publisher page and both repository PDFs refused access. Per-patient details marked **†** come from search-tool extracts of the [full text](https://www.gimjournal.org/article/S1098-3600(23)00872-9/fulltext) and the [Baylor/TMC repository copy](https://digitalcommons.library.tmc.edu/cgi/viewcontent.cgi?article=6051&context=baylor_docs). Table 1 was partly scrambled in those extracts. **Check every † item against the PDF before curating it.**
- **Other papers:** read as abstracts unless stated.
- **Quotes:** exact quotes are from abstracts or database records.

**Points to decide at curation**

| Issue | Detail |
|---|---|
| Gene–disease validity | ClinGen rates it **Limited**, Gene2Phenotype **moderate**, and Genomics England PanelApp is effectively Green |
| Mechanism | Gene2Phenotype records "loss of function". No retrieved study shows this for the patient variants |
| Severity | MONDO says moderate to severe ID. The cohort table lists three severe, three mild and one unclassified† |
| Name | The MONDO label includes "with seizures", but two of seven cohort patients had none |

---

## 1. Disease information

**Overview.** This is an autosomal dominant neurodevelopmental disorder, de novo in every published cohort case. The core features are developmental delay or intellectual disability with prominent speech delay. Seizures, hypotonia, facial dysmorphism and behavioural abnormalities are variable ([PMID 37092538](https://pubmed.ncbi.nlm.nih.gov/37092538/)).

> "All affected persons have developmental delay/intellectual disability, with 5 of them showing seizures." (PMID 37092538)

**Identifiers**

| Resource | Entry |
|---|---|
| MONDO | MONDO:0700353 (CNOT9-related developmental disorder with seizures); no synonyms or OMIM/Orphanet cross-references ([OLS4](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0700353&ontology=mondo)) |
| OMIM | Gene entry 612054 only. A [CNOT9 search](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=omim&term=CNOT9&retmode=json) returned no phenotype entry |
| Gene2Phenotype | G2P03501 ([record](https://www.ebi.ac.uk/gene2phenotype/api/search/?query=CNOT9)) |
| Orphanet, ICD-10/11, MeSH | Not searched directly; no code found |

**Alternative names**
- "CNOT9-associated neurodevelopmental disorder" and "CNOT9-related disorder" are ClinVar condition labels ([ClinVar](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&retmode=json&id=1707500,1706475)).
- "RQCD1-related neurodevelopmental disorder" was supplied in the request. I did not find it in a source.

**Lump/split call.** ClinGen curated CNOT9 under the broad term MONDO:0100038 (complex neurodevelopmental disorder), not MONDO:0700353 ([GenCC](https://thegencc.org/submissions/GENCC_000102-HGNC_10445-MONDO_0100038-HP_0000006-GENCC_100004)). A search by the gene-specific ID will miss that assertion.

**Data source type.** Individual patients in a case series, plus aggregated curation databases.

## 2. Etiology

- **Cause:** heterozygous germline missense variants in CNOT9 (PMID 37092538).
- **Statistical support:** de novo missense variants were enriched in a developmental-delay cohort (n = 60,000; observed/expected 4.89; P = .000708)†.
- **Genetic risk or protective modifiers:** none found.
- **Environmental risk, protective factors and gene–environment interaction:** none found.

### Gene–disease validity

| Source | Rating | Date |
|---|---|---|
| [ClinGen ID/Autism expert panel, via GenCC](https://thegencc.org/submissions/GENCC_000102-HGNC_10445-MONDO_0100038-HP_0000006-GENCC_100004) | **Limited**, autosomal dominant | Evaluated 31 Mar 2025; approved 1 Apr 2025 |
| [Gene2Phenotype](https://www.ebi.ac.uk/gene2phenotype/api/search/?query=CNOT9), DD panel | **Moderate**, monoallelic autosomal, "loss of function" | Gene record updated 4 Mar 2025 |
| [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/CNOT9/?format=json) | Confidence level 3 ("Expert Review Green") on the ID, epilepsy and DDG2P panels | Panel versions Dec 2026 |

All three rely on the 2023 cohort. ClinGen also cites two biochemical papers (PMIDs 24768540, 30309886). They are not independent clinical replications.

## 3. Phenotypes

### Per-individual summary†

| # | Sex, age | Variant | ID | Speech and walking | Seizures | EEG / MRI |
|---|---|---|---|---|---|---|
| 1 | M, 18 y | p.(Arg46Gly) | Mild (IQ 60) | Sentences; walked at 23 mo | Generalized, from 1.5 y | EEGs unremarkable; MRI normal at 3 y |
| 2 | F, 22 y | p.(Pro131Leu), assignment inferred | Severe | A few words | None reported | MRI: vermis hypoplasia, anterior commissure agenesis |
| 3 | F, 11 y | p.(Arg227His) | Mild in table (IQ 52 at 7 y) | Expressive language affected; gross motor near normal | None | Neither performed |
| 4 | F, 25 y | p.(Arg292Trp) | Severe | Never spoke; walked at 3.5 y | Complex partial; seizure-free since 15 y | Multiple epileptiform discharges; MRI normal at 20 y |
| 5 | M, 7 y | p.(Arg292Trp) | Not classified | Single words at 7 y; walked at 4 y | Myoclonic, from 3 mo, often with fever | Infrequent generalized spikes; MRI unremarkable |
| 6 | F, 6 y | p.(Arg292Trp) | Severe | Severely delayed; walked at 2.5 y | Epileptic spasms from 3 mo with regression, then focal | Hypsarrhythmia; MRI not retrieved |
| 7 | F, 10 y | p.(Arg292Trp) | Mild | First words at 2 y; walked at 22 mo | Complex febrile | Not retrieved |

**Severity conflicts within the paper†**
- The table lists three severe, three mild and one unclassified for ID. The text describes four with severe and three with moderate developmental delay. These are different measures, but they are easily conflated.
- One extract of the narrative reportedly calls individual 3's ID severe, against "mild" in the table.

### Phenotype frequencies

Counts are out of seven. Bold counts are from the abstract. The others were tallied from † extracts and should be treated as provisional.

| Phenotype | HPO term | Frequency | Notes |
|---|---|---|---|
| Developmental delay / ID | HP:0001263 (Global developmental delay); HP:0001249 (Intellectual disability) | **7/7** | Mild to severe |
| Speech delay | HP:0000750 (Delayed speech and language development) | Prominent across the cohort | Ranges from sentences to no speech |
| Absent speech | HP:0001344 (Absent speech) | 1/7 | Individual 4 |
| Late walking | HP:0031936 (Delayed ability to walk) | At least 5/7 | 22 months to 4 years in individuals 1, 4, 5, 6 and 7; whether 22–23 months counts as delayed is a curation call |
| Seizures | HP:0001250 (Seizure) | **5/7** | Onset from 3 months |
| Hypotonia | HP:0001252 (Hypotonia) | 5/7 | Individuals 1, 3, 5, 7; individual 4 in infancy |
| Facial dysmorphism | HP:0001999 (Abnormal facial shape) | Discrepant | Text says all; table lists none for individual 5 |
| Strabismus | HP:0000486 (Strabismus) | 3/7 | Individuals 2, 6, 7 |
| Myopia | HP:0000545 (Myopia); HP:0011003 (High myopia) | 2/7 | High in individual 2 |
| Autism spectrum disorder | HP:0000729 (Autistic behavior) | 2/7 | Individuals 1 and 5 |
| Scoliosis | HP:0002650 (Scoliosis) | 1/7 | Individual 4 |
| Sleep disturbance | HP:0002360 (Sleep disturbance) | 1/7 | Individual 6 |

**Seizure subtypes†, one individual each**
- HP:0002197 (Generalized-onset seizure)
- HP:0002384 (Focal impaired awareness seizure)
- HP:0032794 (Myoclonic seizure)
- HP:0011097 (Epileptic spasm), with HP:0002521 (Hypsarrhythmia) and later HP:0007359 (Focal-onset seizure)
- HP:0011172 (Complex febrile seizure)

**Behaviour†.** Per-feature counts were not recoverable except where stated.
- HP:0000739 (Anxiety)
- HP:0100710 (Impulsivity)
- HP:0000752 (Hyperactivity)
- HP:0000733 (Motor stereotypy) and HP:0000712 (Emotional lability), both in individual 4

**Facial features†.** No consistent gestalt was apparent in the extracts, and no photographs were available for objective review.
- **Individual 1:** HP:0000316 (Hypertelorism), HP:0000582 (Upslanted palpebral fissure), HP:0000426 (Prominent nasal bridge), HP:0000322 (Short philtrum), HP:0000154 (Wide mouth).
- **Individual 2:** HP:0000280 (Coarse facial features), HP:0000212 (Gingival overgrowth), HP:0008551 (Microtia).

**Brain imaging†.** Individual 2 had HP:0001320 (Cerebellar vermis hypoplasia) and HP:0030302 (Agenesis of the anterior commissure). MRI was normal in individuals 1, 4 and 5.

**Growth†.** Individual 2 reportedly had short stature and a large head circumference. A second search did not reproduce this, so treat it as unconfirmed.

**Adult case (conference abstract).** Owens and Ibrahim described a 51-year-old woman ([AAN abstract 63631](https://aan.com/MSA/Public/Events/AbstractDetails/63631)). The abstract does not name her variant.
- She had intellectual disability, well-controlled epilepsy and a janitorial job.
- Facial features were almond-shaped eyes, HP:0007874 (Almond-shaped palpebral fissure), and prominent teeth.
- Increasing HP:0000718 (Aggressive behavior) and difficulty dressing raised concern for cognitive decline. Her MMSE was 12/30.
- Counting her with the seven earlier cases, the authors report seizures in 6 of 8.

**Quality of life.** No formal measures were found.

## 4. Genetic and molecular information

**Gene.** CNOT9: HGNC:10445, OMIM 612054, NCBI Gene 9125, UniProt Q92600, MANE transcript NM_005444.3 ([GeneBe](https://genebe.net/gene/hg38/CNOT9)).

### Reported disease variants

Classifications are from [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/?term=CNOT9%5Bgene%5D) (retrieved via NCBI E-utilities).

| Variant (NM_005444.3) | ClinVar | Classification | Review status |
|---|---|---|---|
| c.136C>G, p.(Arg46Gly) | VCV001707499 | Likely pathogenic | Single submitter |
| c.392C>T, p.(Pro131Leu) | VCV000074445 | Likely pathogenic | Single submitter |
| c.680G>A, p.(Arg227His) | VCV001707500 | Pathogenic/Likely pathogenic | Multiple submitters, no conflicts |
| c.874C>T, p.(Arg292Trp) | VCV001706475 | Pathogenic | Multiple submitters, no conflicts |

- **Recurrence:** p.(Arg292Trp) occurred in four unrelated individuals (PMID 37092538).
- **Fifth candidate:** p.Arg46Gln (VCV002503367) is Likely pathogenic from one submitter, with condition "not provided".
- **Truncating and splice variants:** all five classified records are VUS: p.Arg238Ter, p.Tyr23fs, p.Asp241fs, c.640-2_640-1del and c.541-1G>T. A sixth, p.Glu36Ter, has no classification. This matters for the loss-of-function question.
- **Structural variants:** no single-gene copy-number records were among the 36 I read. ClinVar reported 37, so one was not seen.

**Population data**
- p.(Arg46Gly), p.(Pro131Leu) and p.(Arg227His) are absent from gnomAD†. I did not retrieve a gnomAD count for p.(Arg292Trp); ClinVar lists its TOPMed frequency as 0.00000.
- CNOT9 is constrained for both classes. Missense Z is 3.28 (o/e 0.29) and loss-of-function o/e is 0.06, with 1 observed against 17.3 expected ([GeneBe](https://genebe.net/gene/hg38/CNOT9)). The cohort paper gives pLI 0.99†.

**In silico caution.** REVEL and CADD did not predict p.(Arg292Trp) to be deleterious†. Filtering on these scores could discard the most common pathogenic variant.

**Possible second diagnosis.** Individual 1 reportedly also carried other candidate variants, including one in NAV2†.

**Germline versus somatic: keep separate**
- The same substitution, P131L, is a recurrent *somatic* change in cutaneous melanoma, MONDO:0005105 (melanoma), at about 4% of 715 primary tumours ([PMID 25544760](https://pubmed.ncbi.nlm.nih.gov/25544760/)).
- I found no report of melanoma or other cancer predisposition in people with germline CNOT9 variants. The cohort is far too small and young to exclude it.

**Modifier genes, epigenetic signature, recurrent chromosomal abnormality.** None found.

## 5. Environmental information

No environmental, lifestyle or infectious contributor was found. This section is effectively not applicable.

## 6. Mechanism and pathophysiology

### Causal chain

1. A heterozygous de novo missense variant arises in CNOT9. **Demonstrated** (PMID 37092538).
2. The variant is predicted to alter CNOT9 by one of three routes. **Mostly modelled:**
   - **2a. Reduced stability.** p.(Pro131Leu) is modelled to clash with Leu82, Thr83 and Ser87†. The cohort paper cites prior evidence of reduced protein stability†.
   - **2b. Impaired nucleic-acid binding.** Arg46 and Arg227 lie at a positively charged cleft. p.(Arg227His) also loses a contact with Glu176†.
   - **2c. Altered partner recognition.** p.(Arg292Trp) sits in a flexible C-terminal region. The new tryptophan may mimic a motif that occupies a tryptophan-binding pocket†. This is the authors' hypothesis and is untested.
3. These changes lead to abnormal recruitment or activity of the CCR4-NOT complex at target mRNAs. **Inferred.**
4. This results in altered deadenylation, decay or miRNA-mediated repression of some transcripts. **Inferred;** no patient-cell data were found.
5. Dysregulated transcripts disturb neurodevelopment. **Inferred,** partly by analogy with CNOT1, CNOT2 and CNOT3 disorders.
6. This leads to developmental delay/ID, speech delay, hypotonia, behavioural problems and, in most patients, seizures. **The clinical association is observed; the link from step 5 is inferred.**

### What CNOT9 normally does

- **Scaffold and recruitment.** CNOT9 binds the DUF3819 domain of CNOT1 and forms tandem tryptophan-binding pockets for TNRC6/GW182, linking miRNA targets to the complex ([PMID 24768540](https://pubmed.ncbi.nlm.nih.gov/24768540/); [PMID 24768538](https://pubmed.ncbi.nlm.nih.gov/24768538/)).
- **Stimulating deadenylation.** The CNOT1 central region with CNOT9 stimulates the nuclease module ([PMID 30309886](https://pubmed.ncbi.nlm.nih.gov/30309886/)). In the reconstituted human complex:
  > "CAF40 and the NOT10:NOT11 module both bind RNA directly and stimulate deadenylation in a partially redundant manner." ([PMID 31320642](https://pubmed.ncbi.nlm.nih.gov/31320642/); CAF40 is CNOT9)
- **RNA-binding protein adaptor.** Tristetraprolin uses the same tryptophan pockets ([PMID 29291391](https://pubmed.ncbi.nlm.nih.gov/29291391/)). NOT4 binds a conserved CAF40 surface ([PMID 30692204](https://pubmed.ncbi.nlm.nih.gov/30692204/)).
- **Nucleic-acid binding.** The protein has six armadillo repeats forming a positively charged cleft:
  > "Mutation of an arginine residue within the cleft strongly reduced or abolished oligonucleotide binding." ([PMID 17189474](https://pubmed.ncbi.nlm.nih.gov/17189474/))
- **Transcriptional co-activation.** CNOT9 enhances ligand-dependent nuclear hormone receptor activity ([PMID 18180299](https://pubmed.ncbi.nlm.nih.gov/18180299/)). Relevance to this disorder is unknown.

### Limits of the functional evidence

- **p.(Pro131Leu).** The cohort abstract cites earlier studies as showing a pathogenic effect. However, a pentameric complex containing P131L supported deadenylation *similarly to wild type* (PMID 30309886). Any defect is therefore more likely in stability or recruitment than catalysis, which is my inference.
- **p.(Arg227His).** The experimental data concern a *different* substitution, R227E, which abolishes nucleic-acid binding ([UniProt Q92600](https://rest.uniprot.org/uniprotkb/Q92600.txt); PMID 17189474). It is not a direct test of the patient variant.
- **p.(Arg46Gly) and p.(Arg292Trp).** No direct functional data were found.

### Loss of function or something else?

This is unresolved.

- **For loss of function:** strong constraint, the predicted destabilization, the Gene2Phenotype assertion, and the related genes. CNOT3 haploinsufficiency "appears to be the most likely mechanism of action" ([PMID 31201375](https://pubmed.ncbi.nlm.nih.gov/31201375/)). CNOT1 variants are described as "haploinsufficient hypomorph or neomorph, rather than dominant negative" ([PMID 32553196](https://pubmed.ncbi.nlm.nih.gov/32553196/)).
- **Against assuming it:** every cohort variant is missense, one recurs in four of seven people, and truncating variants remain VUS. Heterozygous knockout mice had no detectable phenotype (section 15).

I suggest recording the mechanism as uncertain.

### Ontology suggestions

| Concept | Term |
|---|---|
| Complex | GO:0030014 (CCR4-NOT complex); GO:0030015 (CCR4-NOT core complex) |
| Processes | GO:0000289 (nuclear-transcribed mRNA poly(A) tail shortening); GO:0035195 (miRNA-mediated post-transcriptional gene silencing); GO:0061157 (mRNA destabilization) |
| Cell types (inferred, not shown) | CL:0000540 (neuron); CL:0011020 (neural progenitor cell) |

**Not available.** I found no patient transcriptomic, proteomic, metabolomic, single-cell, spatial or multi-omic data. I also found no evidence of immune, metabolic or tissue-injury mechanisms in patients.

## 7. Anatomical structures affected

- **Primary organ:** brain, UBERON:0000955 (brain), within UBERON:0001017 (central nervous system). This is inferred from the phenotype.
- **Specific sites, one individual†:** UBERON:0004720 (cerebellar vermis) and UBERON:0000935 (anterior commissure).
- **Other systems†:** eye (strabismus, myopia) and skeleton (scoliosis). ClinGen's summary also notes ophthalmological and skeletal abnormalities ([GenCC](https://thegencc.org/submissions/GENCC_000102-HGNC_10445-MONDO_0100038-HP_0000006-GENCC_100004)).
- **Subcellular:** GO:0005829 (cytosol), GO:0005634 (nucleus) and GO:0000932 (P-body), the last two by similarity ([UniProt Q92600](https://rest.uniprot.org/uniprotkb/Q92600.txt)).
- **Lateralization:** no data found.

## 8. Temporal development

- **Onset:** infancy or early childhood. The earliest documented seizures began at 3 months, and walking was delayed to between 22 months and 4 years†.
- **Course:** apparently chronic and lifelong. No staged natural history exists.
- **Regression:** individual 6 had psychomotor regression with epileptic spasms, suggestive of West syndrome†.
- **Seizure remission:** reported in some patients, including individual 4 from age 15†.
- **Adulthood:** possible cognitive decline at 51 in one woman ([AAN abstract](https://aan.com/MSA/Public/Events/AbstractDetails/63631)). One case cannot establish that the disorder is progressive.
- **Critical period:** no human data found.

## 9. Inheritance and population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance). All seven cohort variants were de novo (PMID 37092538).
- **Prevalence and incidence:** not established. About eight people are described in the clinical literature. ClinVar submissions suggest additional unpublished cases.
- **Penetrance:** unknown. The AAN authors state that penetrance, fertility and adult natural history are not known.
- **Possible familial case:** the 51-year-old's mother reportedly had similar intellectual function but was never tested. This is not evidence of transmission.
- **Expressivity:** variable, even among the four people with p.(Arg292Trp), whose ID ranges from mild to severe†.
- **Sex:** two males and six females across eight cases (AAN abstract). The numbers are too small to infer a bias.
- **Age at report:** 6 to 51 years, median 14.5 (AAN abstract).
- **Mosaicism, founder effects, anticipation, consanguinity, ancestry:** no data found. Carrier frequency is not applicable.

## 10. Diagnostics

**Genetic testing**
- ACMG guideline: "We strongly recommend that ES/GS be considered as a first- or second-tier test for patients with CA/DD/ID." ([PMID 34211152](https://pubmed.ncbi.nlm.nih.gov/34211152/)). This is general to DD/ID, not specific to CNOT9.
- Cohort variants were found by exome or genome sequencing (PMID 37092538): NCIT:C101295 (Whole Exome Sequencing) and NCIT:C101294 (Whole Genome Sequencing).
- Trio analysis is especially useful because de novo status is key evidence here (my inference).
- CNOT9 is on the Genomics England intellectual disability and epilepsy panels ([PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/CNOT9/?format=json)).
- Microarray, karyotype and FISH would not detect the reported missense variants. Repeat-expansion and mitochondrial testing have no specific role.

**Clinical tests**
- EEG for suspected seizures. Findings ranged from normal to hypsarrhythmia†.
- Brain MRI was usually normal where a result was retrieved†.
- No biochemical marker, biopsy finding, episignature or formal diagnostic criteria were found.

**Differential diagnosis.** The clinical features are nonspecific, so sequencing makes the distinction.

| Disorder | Gene | Distinguishing points |
|---|---|---|
| MONDO:0033618 (Vissers-Bodmer syndrome) | CNOT1 (HGNC:7877) | 39 people with ID, motor and speech delay, seizures, hypotonia and behavioural problems ([PMID 32553196](https://pubmed.ncbi.nlm.nih.gov/32553196/)) |
| CNOT1 p.Arg535Cys phenotype | CNOT1 | Holoprosencephaly with pancreatic agenesis ([PMID 31006513](https://pubmed.ncbi.nlm.nih.gov/31006513/)) |
| MONDO:0032832 (intellectual developmental disorder with nasal speech, dysmorphic facies, and variable skeletal anomalies) | CNOT2 (HGNC:7878) | Haploinsufficiency; overlaps 12q15 deletion ([PMID 36224108](https://pubmed.ncbi.nlm.nih.gov/36224108/)) |
| MONDO:0032864 (intellectual developmental disorder with speech delay, autism, and dysmorphic facies) | CNOT3 (HGNC:7879) | 51 patients: ID in 87%, "typically mild to moderate"; epilepsy in only 10% ([PMID 40562808](https://pubmed.ncbi.nlm.nih.gov/40562808/); a 2026 erratum exists, PMID 41927804, contents not seen) |

Epilepsy looks more common with CNOT9 (5/7) than CNOT3 (10%). With seven patients and likely ascertainment bias, that comparison is only suggestive.

**Screening.** I found no newborn or carrier screening programme for this disorder.

## 11. Outcome and prognosis

- **Survival:** no survival or mortality data. No deaths were noted in the sources read, and one patient was alive at 51.
- **Function:** ranges from sentences with mild ID to no speech with severe ID†. The 51-year-old held a job.
- **Epilepsy:** variable, from well controlled to difficult to treat†.
- **Prognostic factors:** none established. p.(Arg292Trp) does not predict severity in the four reported carriers†.
- **Quality-of-life scores:** none found.

## 12. Treatment

No CNOT9-specific treatment was found, and [ClinicalTrials.gov](https://clinicaltrials.gov/api/v2/studies?query.term=CNOT9) returned no studies for CNOT9.

**Anti-seizure treatment in the cohort†.** These are uncontrolled single-patient observations and do not support choosing one drug over another.

| Individual | Seizure type | Treatment and response |
|---|---|---|
| 1 | Generalized | Responded to valproate plus lamotrigine; later seizure-free on carbamazepine |
| 4 | Complex partial | Poor drug response; some benefit from ketogenic diet; seizure-free since 15 y |
| 5 | Myoclonic | Good response to levetiracetam plus ketogenic diet |
| 6 | Epileptic spasms, then focal | Spasms responded to steroids; focal seizures responded poorly to phenobarbital and zonisamide; remission at 12 mo after vigabatrin |
| 7 | Complex febrile | Had been on levetiracetam and oxcarbazepine; response not retrieved |

One search extract assigned the vigabatrin response to individual 5. Two others, one of them more detailed, assign it to individual 6.

**Supportive care.** These suggestions are inferred from the phenotype. No CNOT9 guideline or outcome data were found.
- NCIT:C159273 (Speech Language Therapy)
- NCIT:C15302 (Physical Therapy)
- NCIT:C121351 (Occupational Therapy)
- NCIT:C159269 (Special Education)
- NCIT:C15184 (Behavioral Intervention)
- NCIT:C264 (Anticonvulsant Agent), including NCIT:C87611 (Vigabatrin) / CHEBI:63638 (vigabatrin)
- Ophthalmology review and scoliosis checks are reasonable given the reported findings.

**Not found:** surgery, pharmacogenomics, gene, cell or RNA therapy, or a treatment algorithm.

## 13. Prevention

- **Primary prevention:** none known.
- **Secondary prevention:** early molecular diagnosis, developmental intervention, and prompt EEG if spasms are suspected (inferred from the cohort).
- **Genetic counselling:** NCIT:C15240 (Genetic Counseling).
  - Parental testing establishes whether a variant is de novo. Residual recurrence risk then comes from parental germline mosaicism, for which I found no CNOT9-specific figure.
  - An affected person would have a 50% chance of transmitting the variant, as expected for autosomal dominant inheritance. No confirmed transmission was found.
- **Reproductive testing:** technically possible once a familial variant is known. No CNOT9-specific experience was found.
- **Tumour surveillance:** I found no evidence supporting it, despite somatic P131L in melanoma.
- **Immunization, public health and prophylaxis:** not applicable.

## 14. Other species and natural disease

- **Mouse ortholog:** *Cnot9*, NCBI Gene 58184, MGI:1928902, in NCBITaxon:10090 (Mus musculus) ([MGI](https://www.informatics.jax.org/marker/MGI:1928902)).
- **Conservation:** CAF40-binding motifs are described in *Drosophila* Bag of marbles and Roquin as well as metazoan NOT4 ([PMID 30692204](https://pubmed.ncbi.nlm.nih.gov/30692204/)).
- **Naturally occurring animal disease:** none seen in the literature retrieved. OMIA was not searched.
- **Transmission:** not applicable.

## 15. Model organisms

| Model | Finding | Source |
|---|---|---|
| *Cnot9* null mouse | "CNOT9 null mice appear normal by the onset of gastrulation (E7.0)", then "exhibit growth and differentiation defects accompanied by extensive cell death by embryonic day 9.5 (E9.5)" | [Sarmah et al. 2020](https://www.biorxiv.org/content/10.1101/2020.04.27.063172v1), **preprint** |
| Epiblast knockout (Sox2-Cre) | "almost identical phenotype with brief delay in onset and progression" | Same preprint |
| Heterozygous knockout mouse | No detectable phenotype under normal breeding conditions | [Sarmah thesis, OIST 2020](https://oist.repo.nii.ac.jp/record/1533/files/Full%20Text.pdf), read as search extract |
| ENU-induced allele, homozygous | "abnormal nervous system and brain morphology, cranioedema, and caudal body truncation" | [MGI](https://www.informatics.jax.org/marker/MGI:1928902) |
| Reconstituted human complexes | CNOT1–CNOT9 stimulates deadenylation; P131L is similar to wild type | [PMID 30309886](https://pubmed.ncbi.nlm.nih.gov/30309886/) |

**Mechanistic finding.** "Lefty2 mRNA expression is post-transcriptionally regulated by CNOT9." (Sarmah et al. preprint). This links CNOT9 to GO:0007369 (gastrulation), in UBERON:0002532 (epiblast (generic)).

**Phenotype recapitulation: poor.**
- Homozygous loss is embryonic lethal, whereas patients are heterozygous for missense variants.
- Heterozygous mice looked normal. I

I have enough sourced material. Writing the report now.

# Comprehensive Research Report: CNOT9-Related Developmental Disorder (MONDO:0700353)

**Scope note / interpretation:** This report covers the Mendelian neurodevelopmental disorder caused by heterozygous (monoallelic) variants in **CNOT9** (`HGNC:10445`, previously *RQCD1*/*CAF40*), as distinguished from the somatic *RQCD1* changes seen in cancer, which I keep separate throughout. MONDO:0700353 resolves in the current MONDO release to the label **"CNOT9-related developmental disorder with seizures"** (definition cited to PMID 30309886, PMID 37092538, and gene2phenotype; term tracker monarch-initiative/mondo#9633) — this matches the gene and template, so I researched that entity.

A central limitation of this report must be stated up front: **the only primary clinical publication is a single 2023 case series of seven individuals** (von Wintzingerode et al., *Genetics in Medicine*, PMID 37092538, DOI 10.1016/j.gim.2023.100859). Its full text (publisher, ScienceDirect, UCLouvain and Baylor open-access copies) could not be retrieved cleanly during this session — all attempts failed with HTTP 403/429 or connection resets. Per-individual clinical detail below is therefore reconstructed from the PubMed abstract (retrieved verbatim via NCBI efetch) plus indexed search excerpts of the full text and its figures/tables. **Where the table was extracted in garbled form, I flag the specific data point as uncertain and needing verification against the PDF.** This is a provenance gap I am acknowledging rather than smoothing over.

---

## 1. Disease Information

**Overview.** CNOT9-related developmental disorder is a rare autosomal dominant neurodevelopmental disorder caused by de novo missense variants in **CNOT9**, the gene encoding CCR4-NOT transcription complex subunit 9 (also called CAF40 or RCD-1). CNOT9 is a core subunit of the cytoplasmic CCR4-NOT deadenylase complex, the principal machine for mRNA poly(A) tail shortening and a hub for microRNA-mediated silencing. The clinical core is developmental delay/intellectual disability in all reported individuals, with epilepsy in a majority, plus muscular hypotonia, nonspecific facial dysmorphism, and behavioral abnormalities (PMID 37092538, abstract: *"All affected persons have developmental delay/intellectual disability, with 5 of them showing seizures."*).

**Key identifiers.**
- MONDO: `MONDO:0700353` ("CNOT9-related developmental disorder with seizures"); a separate curation uses `MONDO:0100038` (`complex neurodevelopmental disorder`) for the ClinGen/GenCC assertion (see §9).
- Causal gene: CNOT9, `HGNC:10445`; NCBI Gene 9125; Ensembl ENSG00000144580; UniProt Q92600; OMIM **gene** 612054. **No OMIM phenotype (# ) MIM number exists** — an NCBI OMIM search on CNOT9 returned only the gene entry 612054, no phenotype entry. This is consistent with the template's "OMIM: not recorded."
- Gene2Phenotype: stable ID **G2P03501**, disease name "CNOT9-related developmental disorder with seizures."
- Orphanet / ICD-10 / ICD-11 / MeSH: **No disease-specific code retrieved.** The MONDO record carried no OMIM/Orphanet xref. This disorder is too new and too rare to have dedicated ICD or Orphanet codes as of this search.

**Synonyms.** "RQCD1-related neurodevelopmental disorder"; "CNOT9-associated neurodevelopmental disorder" (the dominant ClinVar condition label); "CNOT9-related disorder." RQCD1 and CAF40 are the main gene-level aliases; others in NCBI Gene: CT129, RCD-1, RCD1.

**Information source.** Derived from a mix of **individual-patient data** (one 7-patient series, PMID 37092538; one single-patient conference abstract) and **aggregated disease-level resources** (ClinVar, Gene2Phenotype, GenomicsEngland PanelApp, ClinGen/GenCC, MONDO).

---

## 2. Etiology

**Causal factor.** Monogenic. Heterozygous **de novo missense** variants in CNOT9 (PMID 37092538). All seven index individuals had confirmed or presumed de novo variants; no inherited cases and no biallelic cases are reported. The disorder is not infectious, environmental, or multifactorial.

**Genetic risk factors.** The variant itself is the cause, not a susceptibility allele. Four variants are reported, all missense (NM_005444.3):
- c.136C>G p.(Arg46Gly)
- c.392C>T p.(Pro131Leu)
- c.680G>A p.(Arg227His)
- c.874C>T p.(Arg292Trp) — **recurrent in 4 unrelated individuals** (the mutational hotspot).

CNOT9 is strongly constrained against missense change, which is the population-genetic underpinning of pathogenicity: gnomAD missense Z = **3.28**, observed/expected = 0.287 (CI 0.23–0.36), and the paper reports pLI ≈ 0.99; LoF o/e ≈ 0.058 (gnomAD via GeneBe; PMID 37092538 reported the same Z and o/e). The authors found a **significant enrichment of de novo missense variants** in a DD cohort of ~60,000 (observed/expected = 4.89; P = 0.000708, DenovolyzeR model).

**Environmental risk / protective / lifestyle factors; gene–environment interactions.** **Not applicable / none reported.** This is a de novo monogenic disorder; no environmental, dietary, infectious, occupational, or protective modifiers have been studied. The only "trigger" phenomenon reported is febrile illness precipitating seizures in individual 5 and febrile seizures in individual 7 (PMID 37092538) — a nonspecific seizure susceptibility, not an etiologic environmental factor.

**Modifier genes.** None established. One individual (individual 1) carried additional candidate variants (reported in *NAV2* and *SPTBN5*), which the authors noted complicates attribution; this is a confounder, not a validated modifier (PMID 37092538 full-text excerpt).

---

## 3. Phenotypes

All frequencies are out of the single n=7 series (PMID 37092538) unless noted; a separate literature review in a 2026 AAN conference abstract pooled 8 cases (the 7 plus 1 new). These are small denominators — treat percentages as descriptive, not epidemiologic.

| Phenotype | Type | HPO suggestion | Frequency (n=7) | Notes |
|---|---|---|---|---|
| Developmental delay / intellectual disability | sign | `HP:0001263` (Global developmental delay); `HP:0001249` (Intellectual disability) | 7/7 (100%) | Severity mixed; see below |
| Moderate–severe DD | sign | `HP:0002342` (Moderate intellectual disability); `HP:0010864` (Severe intellectual disability) | 4 severe DD, 3 moderate DD per text | Text: "four severe, three moderate" DD |
| Delayed/absent speech | sign | `HP:0000750` (Delayed speech and language development); `HP:0001344` (Absent speech) | prominent in all; absent speech in several (indiv. 2, 4) | Speech delay described as a prominent cross-cohort feature |
| Seizures / epilepsy | sign | `HP:0001250` (Seizure) | 5/7 (≈71%); 6/8 lifetime in the pooled review | See seizure subtypes below |
| Muscular hypotonia | sign | `HP:0001252` (Hypotonia) | ≥4/7 | indiv. 1,3,5,7; indiv. 4 in infancy |
| Facial dysmorphism | physical | `HP:0001999` (Abnormal facial shape) | described in all (text); table incomplete | No photographs available — authors flag this as a limitation |
| Behavioral abnormalities | behavioral | `HP:0000708` (Atypical behavior) | multiple | anxiety, impulsivity, hyperactivity, stereotypy, mood swings |
| Motor delay / delayed walking | sign | `HP:0001270` (Motor delay); `HP:0031936` (Delayed ability to walk) | most | walking 22 mo–4 yr |
| Autism spectrum / autistic behavior | behavioral | `HP:0000717` (Autism); `HP:0000729` (Autistic behavior) | indiv. 1 and 5 | |

**Seizure semiology (per individual, PMID 37092538 full-text excerpts):**
- **Generalized seizures** (`HP:0002197`) — individual 1, onset ~1.5 yr; controlled on valproate+lamotrigine, later seizure-free on carbamazepine.
- **Complex partial / focal impaired awareness seizures** (`HP:0002384`) — individual 4, drug-resistant, partial benefit from ketogenic diet; seizure-free since age 15; EEG with multiple epileptiform discharges.
- **Myoclonic seizures** (`HP:0032794` / generalized myoclonic `HP:0002123`) — individual 5, onset 3 months, worse with febrile illness; good response to levetiracetam + ketogenic diet; EEG infrequent generalized spikes (`HP:0011198`, EEG with generalized epileptiform discharges).
- **Epileptic spasms / West syndrome** (`HP:0011097` epileptic spasm; `HP:0002521` hypsarrhythmia) — individual 6, onset 3 months with psychomotor regression; later **focal seizures** (`HP:0007359`); spasms responded to steroids, focal seizures poorly responsive to phenobarbital/zonisamide, remission with **vigabatrin** by 12 months.
- **Complex febrile seizures** (`HP:0011172`) — individual 7; on levetiracetam and oxcarbazepine.

**Facial / dysmorphic and other features (full-text excerpts; verify against PDF):**
- Individual 1: hypertelorism (`HP:0000316`), upslanted palpebral fissures (`HP:0000582`), prominent/high nasal bridge (`HP:0000426`), short philtrum (`HP:0000322`), wide mouth (`HP:0000154`).
- Individual 2: coarse facial features (`HP:0000280`), gingival overgrowth (`HP:0000212`), microtia (`HP:0008551`), high myopia (`HP:0011003`); MRI with cerebellar vermis hypoplasia (`HP:0001320`) and agenesis of the anterior commissure (`HP:0030302`).
- Individual 7: alternating esotropia (`HP:0001137`) with myopia (`HP:0000545`).
- Individual 4: scoliosis (`HP:0002650`); stereotypic behavior and mood swings.
- Eye involvement overall: `HP:0000478` (Abnormality of the eye); skeletal: `HP:0000924` (Abnormality of the skeletal system).

**Behavioral spectrum:** anxiety (`HP:0000739`), impulsivity (`HP:0100710`), hyperactivity (`HP:0000752`), motor stereotypy (`HP:0000733`), emotional lability/mood swings (`HP:0000712`), sleep disturbance (`HP:0002360`, individual 6). The 2026 AAN single-case abstract adds increased **aggressive behavior** (`HP:0000718`) and cognitive decline in a 51-year-old (MMSE 12/30) — note this is conference-abstract evidence, not peer-reviewed.

**Severity / progression.** Variable severity (mild to severe ID). Course is largely static (neurodevelopmental), though the AAN abstract raises a question of late cognitive decline in one older adult — unconfirmed. Seizures are often treatable and some individuals became seizure-free.

**Quality-of-life impact.** No formal QoL instruments (EQ-5D/SF-36/PROMIS) have been applied. Qualitatively: ID, absent/limited speech, and epilepsy imply substantial lifelong dependence; the 51-year-old retained a janitorial job with support (AAN abstract). **No validated QoL data available.**

**Internal discrepancy to flag:** The extracted table labels individual 3 (11-year-old girl, p.Arg227His) ID as **mild, IQ 52 at age 7**, while one narrative fragment described a girl with "severe ID, IQ 52" — these conflict and the mild-vs-severe assignment per individual should be checked against the published Table 1. The variant→individual mapping (indiv. 1 = Arg46Gly; indiv. 2 = Pro131Leu [inferred]; indiv. 3 = Arg227His; indiv. 4–7 = Arg292Trp) is partly inferred from garbled table text and is **not fully certain**.

---

## 4. Genetic / Molecular Information

**Causal gene.** CNOT9 (`HGNC:10445`), chromosome **2q35**, GRCh38 NC_000002.12:218,568,838–218,597,079, 11 exons; MANE transcript **NM_005444.3**; protein UniProt **Q92600** (201 aa armadillo-repeat protein). OMIM gene 612054.

**Pathogenic variants (ClinVar, NM_005444.3):**

| Variant | Protein | ClinVar classification | Review status | Condition | VCV |
|---|---|---|---|---|---|
| c.874C>T | p.(Arg292Trp) | **Pathogenic** | multiple submitters, no conflicts (2★) | CNOT9-related/associated NDD | VCV001706475 |
| c.680G>A | p.(Arg227His) | **Pathogenic/Likely pathogenic** | multiple submitters, no conflicts (2★) | CNOT9-associated NDD | VCV001707500 |
| c.136C>G | p.(Arg46Gly) | Likely pathogenic | single submitter | CNOT9-associated NDD | VCV001707499 |
| c.392C>T | p.(Pro131Leu) | Likely pathogenic | single submitter | CNOT9-associated NDD | VCV000074445 |

- **Variant class:** all four disease variants are **missense**. No pathogenic truncating, splice, or single-gene CNV variant is yet associated with disease. ClinVar does contain CNOT9 nonsense/frameshift/splice variants (e.g., p.Glu36Ter, p.Arg238Ter, p.Tyr23fs, c.541-1G>T) but these are currently **VUS or unclassified** — a notable point given the proposed loss-of-function mechanism (see §6).
- **Allele frequency:** p.(Arg292Trp), p.(Arg46Gly), p.(Pro131Leu), p.(Arg227His) are **absent from gnomAD** (TOPMed AF for Arg292Trp = 0.00000); consistent with de novo pathogenic variants.
- **Somatic vs germline:** The disease variants are **germline de novo**. Separately — and to keep this distinct — **p.Pro131Leu is also a recurrent *somatic* mutation in cutaneous melanoma** (~4% of 715 primary melanomas; PMID 25544760, *Oncotarget* 2015, under the gene's old name RQCD1). The same amino-acid position thus appears in two unrelated disease contexts (germline NDD vs somatic melanoma); they should not be conflated.
- **Functional consequence:** Proposed **loss/reduction of function** via reduced protein stability or impaired partner binding (see §6). Gene2Phenotype lists mechanism = **"loss of function"**, allelic requirement monoallelic_autosomal.

**Modifier genes / epigenetics / chromosomal abnormalities.** None established. No DNA-methylation episignature, no recurrent CNV, no translocation reported for this disorder.

---

## 5. Environmental Information

**Not applicable.** No environmental, lifestyle, toxic, or infectious contributors are described for this de novo monogenic disorder. Febrile illness as a seizure precipitant (individuals 5, 7) is a nonspecific trigger, not an etiologic exposure.

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. A **de novo missense variant** arises in one CNOT9 allele (e.g., p.Arg46Gly, p.Pro131Leu, p.Arg227His, p.Arg292Trp) — demonstrated (PMID 37092538).
2. The altered residue **reduces CNOT9 protein stability and/or impairs its recognition of interaction partners** → lower functional CNOT9 levels within the CCR4-NOT complex. For p.(Pro131Leu), modeling predicts steric clashes with Leu82/Thr83/Ser87 and functional work showed **reduced protein stability**; for p.(Arg227His), modeling predicts loss of a stabilizing contact with Glu176 (and Arg227 neutralization abolishes oligonucleotide binding, PMID 17189474); for p.(Arg46Gly), the residue lies in the nucleic-acid-binding cleft (Garces, PMID 17189474) so binding may be impaired — *inferred, not directly tested*. For p.(Arg292Trp), the residue is in a flexible C-terminal region "rather dispensable for structure," and the authors propose the Trp may create a motif that aberrantly occupies a tryptophan-binding pocket and interferes with partner recognition — **explicitly a hypothesis** (the variant is benign-predicted by REVEL and CADD) (PMID 37092538; modeling on PDB 4CRV from PMID 24768540).
3. **Reduced CNOT9 function within CCR4-NOT** → impaired recruitment/activity of the deadenylase module. CNOT9 binds the DUF3819 domain of CNOT1 and stimulates deadenylation by the Caf1–Ccr4 nuclease module (PMID 30309886); CNOT9 also carries tandem tryptophan-binding pockets that dock GW182/TNRC6 and tristetraprolin, linking miRNA targeting and ARE-mediated decay to the complex (PMID 24768540; PMID 24768538; PMID 29291391). — demonstrated biochemistry.
4. **Dysregulated mRNA poly(A) tail shortening / deadenylation-dependent decay and miRNA-mediated silencing** → altered stability of target transcripts (`GO:0000289` nuclear-transcribed mRNA poly(A) tail shortening; `GO:0035195` miRNA-mediated post-transcriptional gene silencing; `GO:0061157` mRNA destabilization). — inferred for the human disease; demonstrated in the mouse (Lefty2 target, see below).
5. **Perturbed post-transcriptional control during neurodevelopment** → abnormal neuronal proliferation/differentiation and network excitability → **developmental delay/ID, seizures, hypotonia, behavioral phenotype**. — the step from molecular defect to CNS phenotype is **inferential**; no human neuronal or brain functional data exist for CNOT9 specifically.

**Branch point:** Mechanistically the disease variants could act by (a) **haploinsufficiency/hypomorph** (reduced dose of functional CNOT9) or (b) a **gain/neomorph or dominant-negative** effect on the complex. The paper frames the pathomechanism as reduced protein levels or altered protein–protein interactions and G2P codes it "loss of function," but **does not definitively resolve LoF vs dominant-negative**, and the absence of confirmed pathogenic truncating variants (ClinVar truncating variants remain VUS) leaves haploinsufficiency formally unproven. By analogy, the paralog disorders differ: CNOT1 variants were judged "haploinsufficient hypomorph or neomorph, rather than dominant negative" (PMID 32553196), and CNOT3 "haploinsufficiency appears to be the most likely mechanism" (PMID 31201375).

**Molecular pathway / complex.** CCR4-NOT deadenylase complex (`GO:0030014` CCR4-NOT complex; `GO:0030015` CCR4-NOT core complex), bridging to the miRNA-RISC machinery (`GO:0016442` RISC complex). CNOT9 additionally acts as a transcriptional coactivator for nuclear hormone receptors via NIF-1/ZNF335 and down-regulates MYB- and JUN-dependent transcription (UniProt Q92600; PMID 18180299; PMID 15209511).

**Cellular / subcellular.** CNOT9 is predominantly cytoplasmic, concentrating in **P-bodies** (`GO:0000932`), with nuclear coactivator roles (`GO:0005634` nucleus; `GO:0005829` cytosol) (UniProt Q92600; mouse data below). Cell types implicated by phenotype: neurons (`CL:0000540`) and neural progenitor cells (`CL:0011020`) — inferred from the NDD phenotype, not directly demonstrated.

**Protein dysfunction.** CNOT9 is an armadillo-repeat (six ARM repeats) protein forming a positively charged cleft that binds nucleic acids in vitro (PMID 17189474); it homodimerizes and is destabilized in the absence of CNOT1 (PMID 24768540). Disease variants are predicted to destabilize the fold or disrupt partner interfaces (PMID 37092538).

**Metabolic / immune / tissue-damage / biochemical.** No specific metabolic, immune, oxidative-stress, fibrosis, enzyme-deficiency, or ion-channel mechanisms are described. **Not applicable** as understood.

**Molecular profiling.** The mouse knockout work (preprint) used transcriptomics to identify upregulated CCR4-NOT targets (Lefty1, Lefty2, Nodal, Crypto-1, Noto). No human transcriptomic/proteomic/metabolomic disease signature exists.

GO biological-process suggestions: `GO:0000289`, `GO:0035195`, `GO:0061157`, `GO:0000288` (nuclear-transcribed mRNA catabolic process, deadenylation-dependent decay), `GO:0007369` (gastrulation, from the mouse model).

---

## 7. Anatomical Structures Affected

- **Organ / system:** Primarily the **central nervous system** (`UBERON:0001017`) / **brain** (`UBERON:0000955`) — nervous system is the dominant system. Secondary involvement: ocular (strabismus, myopia), skeletal (scoliosis), and craniofacial structures.
- **Specific brain structures (from individual 2's MRI):** **cerebellar vermis** (`UBERON:0004720`) — hypoplasia; **anterior commissure** (`UBERON:0000935`) — agenesis. These are single-patient findings, not consistent across the cohort (MRIs were normal/unremarkable in individuals 1, 4, 5).
- **Tissue / cell level:** nervous tissue; implicated cell types neuron (`CL:0000540`) and neural progenitor cell (`CL:0011020`) — inferred.
- **Subcellular:** cytoplasm/**P-body** (`GO:0000932`) and nucleus (`GO:0005634`) (UniProt Q92600).
- **Lateralization:** Brain malformations where present (individual 2) are midline (vermis, commissure). No consistent lateralization.

---

## 8. Temporal Development

- **Onset:** Congenital/early infantile neurodevelopmental onset. Seizure onset ranged from **3 months** (individuals 5 and 6, including infantile spasms/West syndrome) to ~1.5 years (individual 1). Developmental delay evident from infancy.
- **Onset pattern:** chronic/insidious for the developmental component; seizures can present acutely in infancy.
- **Progression:** Largely **static** neurodevelopmental disorder. Seizures in several individuals were controllable or remitted (individual 4 seizure-free from age 15; individual 6 remission on vigabatrin by 12 months). The 2026 AAN abstract raises a possibility of **adult cognitive decline** (51-year-old, MMSE 12/30, increasing aggression) — single case, conference-level evidence only, unconfirmed.
- **Disease course / duration:** chronic, lifelong.
- **Critical period / intervention window:** infantile epilepsy (especially spasms) is the clearest window for intervention; vigabatrin and steroids were effective for spasms in individual 6.

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal dominant**, caused by **de novo** variants (`HP:0000006` Autosomal dominant inheritance; G2P monoallelic_autosomal; PanelApp "MONOALLELIC … NOT imprinted"). No inherited or biallelic cases reported.
- **Penetrance / expressivity:** Presumed high/complete for carriers of pathogenic de novo variants, but **formally unknown** — the AAN abstract explicitly notes penetrance and fertility are unknown, and the 51-year-old's mother reportedly had similar intellectual function but was never tested. Expressivity is **variable** (mild to severe ID; epilepsy in ~70%).
- **Anticipation, germline mosaicism, founder effects, consanguinity, carrier frequency:** **Not applicable / not reported** (de novo dominant disorder; no repeat expansion, no founder allele, no carrier screening concept). Recurrence risk for parents is low (de novo), with a small residual risk from possible parental germline mosaicism — a general genetic-counseling principle, not specifically documented here.
- **Epidemiology:** **No prevalence or incidence estimates exist.** Fewer than ~10 individuals are reported worldwide (7 in PMID 37092538; 1 additional in the 2026 AAN abstract). Ultra-rare.
- **Demographics:** Pooled review (8 cases): 2 male, 6 female; median age 14.5 years (range 6–51) (AAN abstract). This female preponderance is almost certainly a small-sample artifact and not a true sex bias — **no established sex ratio**. No ethnic or geographic clustering (cases from multiple centers internationally).

**Gene–disease validity (important for KB confidence):**
- **ClinGen** (Intellectual Disability and Autism GCEP, SOP v11, classified 2025-03-31/approved 2025-04-01): **LIMITED** for CNOT9 — complex neurodevelopmental disorder (`MONDO:0100038`), autosomal dominant, via GenCC (SGC-107197.3). Supporting PMIDs cited: 24768540, 30309886, 37092538. The Limited rating reflects a single clinical publication plus mainly modeling/protein-interaction evidence.
- **Genomics England PanelApp:** **GREEN** (high evidence, confidence level 3) on three panels — Intellectual disability (`MONDO:0001071`), Early-onset/syndromic epilepsy (`MONDO:0005027`), and DDG2P ("CNOT9-related developmental disorder with seizures"), all monoallelic/not imprinted, citing PMID 37092538.
- **Gene2Phenotype (DD panel):** confidence **"moderate."**

The split between ClinGen "Limited" and PanelApp "Green" is worth surfacing: it reflects different curation frameworks applied to the same single primary report.

---

## 10. Diagnostics

- **Primary diagnostic modality:** **Genetic testing.** Diagnosis rests on identifying a de novo pathogenic CNOT9 missense variant. There is no biochemical marker, biomarker, or imaging finding specific to the disorder.
- **Recommended approach:** Exome or genome sequencing (ideally trio, to establish de novo status). This aligns with the 2021 ACMG evidence-based guideline: *"We strongly recommend that ES/GS be considered as a first- or second-tier test for patients with CA/DD/ID"* (Manickam et al., PMID 34211152). Suggested NCIT terms: `NCIT:C101295` (Whole Exome Sequencing), `NCIT:C101294` (Whole Genome Sequencing).
  - **WES/WGS:** first-line; trio design identified the de novo variants in the index cohort.
  - **Multigene NDD/epilepsy panels:** CNOT9 is included on Genomics England ID, early-onset/syndromic epilepsy, and DDG2P panels (Green).
  - **Single-gene testing:** rarely a first step given the nonspecific phenotype.
  - **Chromosomal microarray/karyotype/FISH:** no single-gene CNV reported; CMA is standard in the general DD/ID workup but will not detect the causative SNVs.
  - **mtDNA / repeat-expansion testing:** not applicable.
- **Clinical/laboratory tests:** EEG (to characterize seizures — findings ranged from hypsarrhythmia to generalized spikes to multifocal epileptiform discharges; `HP:0011198`), and brain MRI (usually normal; occasionally midline anomalies — vermis hypoplasia, anterior commissure agenesis in individual 2). No specific blood/urine/enzyme test.
- **Diagnostic criteria:** None formalized. Diagnosis = compatible phenotype + pathogenic de novo CNOT9 variant.
- **Differential diagnosis:** Other CCR4-NOT subunit disorders with overlapping DD/ID/hypotonia/behavioral phenotypes — **CNOT1**-related (Vissers-Bodmer syndrome, `MONDO:0033618`; PMID 32553196; also a distinct holoprosencephaly–pancreatic-agenesis syndrome with the specific p.Arg535Cys allele, PMID 31006513/31006510), **CNOT2**-related IDNADFS (`MONDO:0032832`; PMID 36224108), and **CNOT3**-related IDDSADF (`MONDO:0032864`; PMID 31201375, PMID 40562808). The authors argue phenotypic overlap with these CNOT1–3 disorders supports CNOT9 as a genuine NDD gene. Broader differential = the large class of de novo dominant NDDs with epilepsy, distinguished only by sequencing.
- **Screening:** No newborn or carrier screening (de novo, no OMIM phenotype, ultra-rare). Not a screening target.

---

## 11. Outcome / Prognosis

- **Survival / mortality:** No disease-specific mortality data. No reported early mortality; the oldest reported individual is 51 (AAN abstract) and a 25-year-old (individual 4) is described. Life expectancy appears not markedly shortened based on the few cases, but this is **not formally established.**
- **Morbidity:** Lifelong intellectual disability (mild to severe), frequent epilepsy, speech impairment (often severe/absent), hypotonia, and behavioral difficulties drive substantial disability and dependence.
- **Disease course:** Static developmental disability; epilepsy often responsive to treatment (several became seizure-free). One unconfirmed report of adult cognitive decline.
- **Prognostic factors:** None validated. Severity of ID and epilepsy burden are the obvious functional determinants. No molecular prognostic biomarker; genotype–phenotype correlation is unestablished given the small sample (though p.Arg292Trp carriers span mild to severe).
- **QoL measures:** none applied.

---

## 12. Treatment

There is **no disease-specific or targeted therapy**; management is symptomatic and supportive.

- **Pharmacotherapy — anti-seizure medications** (`NCIT:C264` Anticonvulsant Agent): effective regimens in the cohort included valproate + lamotrigine then carbamazepine (individual 1); **vigabatrin** (`NCIT:C87611`; `CHEBI:63638`) for infantile spasms/focal seizures (individual 6); steroids for spasms (individual 6); levetiracetam + ketogenic diet (individual 5); levetiracetam/oxcarbazepine (individual 7). Treatment follows standard epilepsy/epileptic-spasm algorithms, not a CNOT9-specific protocol.
- **Dietary:** ketogenic diet gave partial/good benefit in individuals 4 and 5.
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** **None.** No gene therapy, ASO, or targeted agent exists or is in trials. **ClinicalTrials.gov returned zero studies for CNOT9.**
- **Pharmacogenomics:** none specific.
- **Supportive / rehabilitative:** developmental and behavioral support — physical therapy (`NCIT:C15302`), occupational therapy (`NCIT:C121351`), speech-language therapy (`NCIT:C159273`), special education (`NCIT:C159269`), behavioral intervention (`NCIT:C15184`). (Note: "Speech Therapy" has no exact NCIT label; `NCIT:C159273` "Speech Language Therapy" is the closest valid term.)
- **Surgical/interventional:** none specific to the disorder.
- **Treatment outcomes / adverse events:** not systematically reported beyond the individual seizure responses above.

---

## 13. Prevention

- **Primary prevention:** Not applicable — de novo variants cannot be prevented. 
- **Secondary prevention:** Early developmental surveillance and prompt EEG/epilepsy management (especially recognition and treatment of infantile spasms, where early vigabatrin/steroid therapy matters).
- **Genetic counseling** (`NCIT:C15240`): Appropriate for families after diagnosis. Key points supported by the literature: the disorder is de novo/autosomal dominant with **low recurrence risk** for the parents (small residual risk from potential parental germline mosaicism), and **penetrance/expressivity and adult natural history are unknown** (AAN abstract). Prenatal/preimplantation testing is technically feasible for a known familial variant but rarely relevant given de novo origin.
- **Immunization / behavioral / public-health / environmental / prophylaxis measures:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** Human CNOT9 (`NCBITaxon:9606`; NCBI Gene 9125) has a mouse ortholog **Cnot9** (`NCBITaxon:10090`; MGI:1928902; NCBI Gene 58184; Ensembl ENSMUSG00000026174; synonyms Rqcd1, Caf40, 2610007F23Rik, FL10), located on mouse Chr1. The gene is deeply conserved across metazoa (CAF40 in *Drosophila*, NTL-9 in *C. elegans*, Rcd-1 in yeast; NOT9B homolog in plants), reflecting the ancient CCR4-NOT complex.
- **Naturally occurring disease in other species:** None reported (no OMIA entry retrieved). This is an engineered-model gene, not a recognized spontaneous veterinary disease.
- **Comparative biology:** CCR4-NOT is functionally conserved; multiple subunits (Cnot1, Cnot3, Cnot8) are embryonic-lethal when knocked out in mouse (PMID 31924127 for Cnot7/8; preprint for Cnot9), indicating conserved essentiality.
- **Zoonotic potential:** Not applicable.

---

## 15. Model Organisms

The main model is the **mouse**, and the key limitation is that it models **complete loss of function (embryonic lethality)**, not the heterozygous missense human disease.

- **Cnot9 knockout mouse** (Sarmah et al., bioRxiv preprint, DOI 10.1101/2020.04.27.063172; OIST PhD thesis, Yamamoto lab, 2020 — **preprint/thesis, not peer-reviewed**): homozygous null embryos appear normal at gastrulation onset (~E7.0) but develop growth and differentiation defects with extensive cell death by E9.5 → **embryonic lethality**; no homozygous pups are born. Mechanistically, CNOT9 is mainly cytoplasmic and **bridges the CCR4-NOT complex to the miRNA-RISC machinery**; **Lefty2** mRNA is post-transcriptionally regulated by CNOT9 (a Lefty2 3′-UTR reporter is stabilized by mutant CNOT9), with Lefty1/Nodal/Crypto-1/Noto among upregulated targets — placing CNOT9 in Nodal-signaling control during gastrulation (`GO:0007369`).
- **Heterozygotes:** `Cnot9+/LacZ` and the floxed heterozygotes are **phenotypically normal** under normal conditions (thesis) — so the KO mouse does not directly recapitulate the human heterozygous NDD.
- **Conditional/epiblast-specific KO:** Sox2-Cre epiblast deletion reproduced an almost identical lethal phenotype with slightly delayed onset (epiblast-dominant defect).
- **MGI allele data:** MGI:1928902 lists 66 alleles (4 targeted, 58 gene-trapped, 1 ENU, others). "Mice carrying a targeted allele exhibit embryonic lethality." A separate **ENU-induced allele** causes "abnormal nervous system and brain morphology, cranioedema, and caudal body truncation" in homozygous embryos — the closest existing model hint of a CNS phenotype, though still a homozygous, non-missense allele.
- **Model limitations:** No published mouse (or other organism) carrying the human missense alleles; no adult/neural conditional model of the heterozygous state; embryonic lethality of the null precludes studying postnatal brain phenotypes without conditional strategies. **Phenotype recapitulation of the human NDD is therefore currently poor/indirect.**
- **Other organisms:** CAF40 function is characterized biochemically/structurally in *Drosophila* and in vitro (e.g., PMID 28165457 Roquin, PMID 29255063 Bag-of-marbles, PMID 30692204 NOT4), informing complex architecture but not the disease phenotype.
- **Resources:** MGI (MGI:1928902); IMPC/IMSR for allele availability (not individually verified this session).

---

## Evidence summary and provenance caveats

- **Only one peer-reviewed primary clinical report exists** (von Wintzingerode et al., *Genet Med* 2023, **PMID 37092538**; 18 authors incl. Abou Jamra, Oppermann, Sticht). The second human account is a **2026 AAN conference abstract** (Owens & Ibrahim, Marshall University) — low evidence tier.
- **Mouse functional data are from a 2020 bioRxiv preprint and an OIST thesis (Sarmah/Yamamoto)** — not confirmed peer-reviewed; treat Lefty2/gastrulation findings as preprint-level.
- **CCR4-NOT biochemistry/structure** (PMIDs 24768540, 24768538, 30309886, 31320642, 17189474, 29291391, 30692204, 18180299) is well-established primary literature and supports the molecular mechanism but is not disease-specific.
- **The 2023 full text could not be retrieved cleanly in this session;** per-individual table details (variant→individual mapping, ID severity labels, growth parameters, exact ACMG per-variant calls) are reconstructed from abstract + indexed excerpts and carry a flagged uncertainty. For KB population, the Table 1 of PMID 37092538 should be read directly to confirm: (a) which individual carries each variant, (b) per-individual ID severity, (c) seizure type/onset per individual, and (d) the ACMG classification assigned to each variant.
- **ClinGen = Limited; PanelApp = Green; G2P = moderate** — surface this classification split in the KB confidence field.
- Suggested top-level MONDO term for the entry: `MONDO:0700353`; gene `HGNC:10445`; mechanism GO `GO:0030014` / `GO:0000289`; inheritance `HP:0000006`.

**Sources (URLs):**
- [De novo variants in CNOT9 cause a neurodevelopmental disorder with or without epilepsy — PubMed (PMID 37092538)](https://pubmed.ncbi.nlm.nih.gov/37092538/) · [Genetics in Medicine full text](https://www.gimjournal.org/article/S1098-3600(23)00872-9/fulltext) · [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1098360023008729) · [Baylor/TMC repository copy](https://digitalcommons.library.tmc.edu/cgi/viewcontent.cgi?article=6051&context=baylor_docs)
- [GenCC/ClinGen submission (CNOT9, MONDO:0100038, Limited)](https://thegencc.org/submissions/GENCC_000102-HGNC_10445-MONDO_0100038-HP_0000006-GENCC_100004)
- [Genomics England PanelApp — CNOT9 (Intellectual disability panel)](https://panelapp.genomicsengland.co.uk/panels/285/gene/CNOT9/) · [DDG2P panel entry](https://panelapp.genomicsengland.co.uk/panels/484/gene/CNOT9/)
- [GeneBe CNOT9 (constraint, ClinVar summary)](https://genebe.net/gene/hg38/CNOT9)
- [NCBI Gene 58184 (mouse Cnot9) / MGI:1928902](https://www.informatics.jax.org/marker/MGI:1928902)
- [UniProt Q92600 (CNOT9_HUMAN)](https://rest.uniprot.org/uniprotkb/Q92600.txt)
- [bioRxiv: Loss of CNOT9 begets impairment in gastrulation leading to embryonic lethality](https://www.biorxiv.org/content/10.1101/2020.04.27.063172v1) · [OIST thesis (Sarmah 2020)](https://oist.repo.nii.ac.jp/record/1533/files/Full%20Text.pdf)
- [AAN 2026 abstract — Natural History of CNOT9 Mutation-related Neurodevelopmental Disease](https://aan.com/MSA/Public/Events/AbstractDetails/63631)
- [ACMG ES/GS guideline, Manickam 2021 (PMID 34211152)](https://pubmed.ncbi.nlm.nih.gov/34211152/)
- Paralog disorders: [CNOT1 Vissers 2020 (PMID 32553196)](https://pubmed.ncbi.nlm.nih.gov/32553196/) · [CNOT3 Martin 2019 (PMID 31201375)](https://pubmed.ncbi.nlm.nih.gov/31201375/) · [CNOT3 cohort 2025 (PMID 40562808)](https://pubmed.ncbi.nlm.nih.gov/40562808/) · [CNOT2 IDNADFS (PMID 36224108)](https://pubmed.ncbi.nlm.nih.gov/36224108/)
- CCR4-NOT biochemistry: [PMID 24768540](https://pubmed.ncbi.nlm.nih.gov/24768540/) · [PMID 24768538](https://pubmed.ncbi.nlm.nih.gov/24768538/) · [PMID 30309886](https://pubmed.ncbi.nlm.nih.gov/30309886/) · [PMID 31320642](https://pubmed.ncbi.nlm.nih.gov/31320642/) · [PMID 17189474](https://pubmed.ncbi.nlm.nih.gov/17189474/) · [PMID 29291391](https://pubmed.ncbi.nlm.nih.gov/29291391/) · [PMID 18180299](https://pubmed.ncbi.nlm.nih.gov/18180299/)
- Somatic (melanoma, keep separate): [RQCD1 P131L in melanoma, PMID 25544760](https://pubmed.ncbi.nlm.nih.gov/25544760/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 23 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 22 |
| On topic | 6 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:28165457` (1 mention) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:17189474` (9 mentions) - Atomic model of human Rcd-1 reveals an armadillo-like-repeat protein with in vitro nucleic acid binding properties.
  - shared terms: complex

Weighed against this report's own most characteristic terms: `variant`, `cnot9`, `individual`, `gene`, `disorder`, `seizure`, `cohort`, `developmental`, `found`, `complex`, `novo`, `phenotype`, `disease`, `abstract`, `epilepsy`, `missense`, `arg292trp`, `dominant`, `patient`, `clinical`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 95 |
| Resolved | 88 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 61 |
| Terms named correctly | 61 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `NOT10:NOT11` (1 mention)
- `MGI:1928902` (9 mentions), reported as "Resources:** MGI"
- `NC_000002.12:218` (1 mention)

88 of 95 terms resolved to a current term; the rest could not be looked up either way.