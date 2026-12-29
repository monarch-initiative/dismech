---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T16:46:49.671939'
end_time: '2026-12-24T16:58:58.667900'
duration_seconds: 729.0
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Intellectual Developmental Disorder with Severe Speech and Ambulation
    Defects
  mondo_id: MONDO:0032770
  category: Mendelian
  causal_genes: ACTL6B
  omim_id: OMIM:618470
  synonyms: ACTL6B-related BAFopathy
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
  web_search_requests: 7
  num_turns: 30
  total_cost_usd: 2.2026262549999998
  session_id: 144cb75e-78bf-4ce2-9130-17f9db2b3cb3
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  tool_calls: 113
  retrieval_calls: 109
  assistant_text_blocks: 11
citation_count: 13
reference_validation:
  total_references: 12
  verified: 10
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.167
  relevance_assessed: 10
  on_topic: 6
  unresolved_references:
  - DOI:10.1016/j.ajhg.2019.03.022
  - DOI:10.3390/children9121967
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 50
  verified: 48
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 47
  labels_matching: 47
  not_configured: 1
  not_configured_terms:
  - OMIM:618468
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Intellectual Developmental Disorder with Severe Speech and Ambulation Defects
- **MONDO ID:** MONDO:0032770 (if available)
- **Causal gene(s):** ACTL6B
- **OMIM:** OMIM:618470
- **Synonyms:** ACTL6B-related BAFopathy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Intellectual Developmental Disorder with Severe Speech and Ambulation Defects** covering all of the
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

I'll research this disease systematically, starting with the core identifiers and primary literature. Let me load the search tool and begin retrieval.

Let me retrieve the key primary sources in full.

Fetches are being blocked. Let me check the proxy guidance and try alternate retrieval routes.

Bash needs approval (non-interactive). Let me route through the fetch tool to Europe PMC's API, which isn't CAPTCHA-protected.

Now I have the key identifiers. Let me retrieve full-text details via Europe PMC's full-text API (not CAPTCHA-blocked) for the three core papers.

The 500 errors were likely transient. Let me retry the two full-text fetches, with a fallback mirror for Bell 2019.

Europe PMC's XML endpoint is erroring persistently. Let me try the Europe PMC article HTML pages and gather HPO phenotype annotations in parallel.

The proxy allowlist is restrictive (ebi.ac.uk REST worked earlier). Let me retry the full-text XML once more and run targeted searches to pin down identifiers and the HPO phenotype profile.

Good — core identifiers are confirmed. Now let me retrieve exact ontology term IDs via EBI's OLS (reachable) and get additional phenotype detail from the DEE76 case-report review.

I have strong material. Let me make a final attempt at the Cali 2025 quantitative data and pull gene-constraint/ClinVar facts, then write the report.

I now have enough well-sourced material to write the report. I'll flag where retrieval was incomplete. Writing it now.

---

# Research Report: Intellectual Developmental Disorder with Severe Speech and Ambulation Defects (ACTL6B-related)

**Interpretation note (read first):** The target disease — `MONDO:0032770 (intellectual developmental disorder with severe speech and ambulation defects)`, OMIM **618470** — is caused by **monoallelic (de novo, heterozygous) variants in the *ACTL6B* gene** (`HGNC:160`, actin-like 6B, also known as BAF53b), confirmed via NCBI Gene, LOVD, GeneCards, and MedGen ([NCBI Gene 51412](https://www.ncbi.nlm.nih.gov/gene/51412); [GeneCards ACTL6B](https://www.genecards.org/card/ACTL6B)). *ACTL6B* causes **two distinct but overlapping OMIM phenotypes**, and they are easy to confuse: OMIM **618470** is the **autosomal dominant / de novo** disorder named in this template (IDDSSAD), whereas OMIM **618468** = `MONDO:0032768 (developmental and epileptic encephalopathy, 76)` (DEE76) is the **autosomal recessive / biallelic** disorder. A 2025 cohort study argues the two are ends of a single *ACTL6B*-related spectrum ([Cali et al. 2025, PMID 39275948](https://pubmed.ncbi.nlm.nih.gov/39275948/)). This report centers on **618470 (dominant)** but covers the recessive counterpart throughout, because most quantitative natural-history data in the literature derive from the recessive cohort.

**Retrieval limitations encountered this session:** OMIM, MedGen, pmc.ncbi.nlm.nih.gov interactive pages, europepmc.org, jax.org/Monarch, and gnomAD were blocked (403/CAPTCHA/proxy refusal) through the available fetch route. The Europe PMC full-text XML endpoint returned persistent HTTP 500 for the two pivotal *ACTL6B* clinical papers (Bell 2019, Cali 2025), so **exact per-group phenotype percentages from Cali 2025 could not be retrieved** — I use its abstract-level qualitative contrasts plus quantitative data from retrievable sources (the Han 2022 DEE76 review and the Wenderski 2020 PNAS paper). Ontology IDs below were looked up live via the EBI OLS4 API; gene identifiers via NCBI/GeneCards/Ensembl search results. Sections lacking data are marked explicitly.

---

## 1. Disease Information

**Overview.** IDDSSAD (OMIM 618470) is a neurodevelopmental disorder beginning in infancy/early childhood. Per the MedGen definition retrieved for C5193115, affected individuals have **global developmental delay, impaired intellectual development, absent speech, and usually cannot walk independently**, with dysmorphic features including a **prominent forehead and wide mouth** ([MedGen C5193115](https://ncbi.nlm.nih.gov/medgen/C5193115)). It derives from **de novo heterozygous *ACTL6B* variants**, most often the recurrent c.1027G>A (p.Gly343Arg) ([Bell et al. 2019, AJHG, PMID 31031012](https://pubmed.ncbi.nlm.nih.gov/31031012/)). The recessive counterpart DEE76 (OMIM 618468) is a more severe epileptic encephalopathy.

**Key identifiers (retrieved):**
- **OMIM (phenotype):** 618470 (dominant, IDDSSAD); companion recessive entry 618468 (DEE76). *(OMIM pages themselves returned 403; numbers confirmed via NCBI/MedGen/GeneCards search results.)*
- **OMIM (gene):** *ACTL6B* 612458.
- **MONDO:** `MONDO:0032770 (intellectual developmental disorder with severe speech and ambulation defects)`; recessive form `MONDO:0032768 (developmental and epileptic encephalopathy, 76)` (both confirmed via OLS4).
- **MedGen UMLS CUI:** C5193115 (618470); C5193113 (618468).
- **HGNC:** `hgnc:160 (ACTL6B)`.
- **Orphanet / ICD-10 / ICD-11 / MeSH:** **Not retrieved** this session (Orphanet not reachable; no specific ORPHA/ICD code confirmed — do not populate from memory).

**Synonyms / alternative names:** IDDSSAD; ACTL6B-related BAFopathy; ACTL6B-related neurodevelopmental disorder; (recessive form:) developmental and epileptic encephalopathy 76, DEE76, EIEE76. "BAFopathy" refers to disorders of the BAF (BRG1/BRM-associated factor, mammalian SWI/SNF) chromatin-remodeling complex.

**Information source type.** Aggregated from **individual-patient case series/cohorts** (Bell 2019: 20 individuals; Han 2022 review: 18; Cali 2025: 105) synthesized into disease-level resources (OMIM, MedGen, MONDO). Not EHR-derived.

---

## 2. Etiology

**Primary cause — genetic.** The disease is **monogenic (Mendelian), caused by pathogenic variants in *ACTL6B*** (`hgnc:160`). Two mechanisms map to two phenotypes:
- **De novo heterozygous variants → dominant IDDSSAD (618470).** Bell et al. reported 10 individuals with de novo heterozygous mutations, **9 of 10 carrying the identical c.1027G>A (p.Gly343Arg)** variant ([Bell 2019, PMID 31031012](https://pubmed.ncbi.nlm.nih.gov/31031012/)).
- **Biallelic (homozygous/compound heterozygous) loss-of-function variants → recessive DEE76 (618468)** ([Bell 2019](https://pubmed.ncbi.nlm.nih.gov/31031012/); [Wenderski et al. 2020, PNAS, PMID 32312822](https://pubmed.ncbi.nlm.nih.gov/32312822/)).

**Genetic risk factors.** The causal variant *is* the disease (high penetrance); no separate susceptibility loci or modifier genes have been established. For the recessive form, **consanguinity** is a contributing factor in some populations — Wenderski et al. identified biallelic *ACTL6B* in "**six families representing 4.4% of the SRAC cohort**" (Simons Recessive Autism Cohort, consanguineous marriages) ([Wenderski 2020](https://pubmed.ncbi.nlm.nih.gov/32312822/)). However, the specific DEE76 case reported by Han et al. occurred in a **non-consanguineous ("a normal couple without close relatives")** couple ([Han et al. 2022, Children, PMC9777507](https://pmc.ncbi.nlm.nih.gov/articles/PMC9777507/)).

**Environmental risk factors / protective factors / gene–environment interactions.** **None established.** This is a monogenic disorder with no reported environmental, infectious, lifestyle, dietary, or protective modifiers. No GxE data exist. (Marked not-applicable rather than filled from memory.)

---

## 3. Phenotypes

Evidence type: human clinical case series. The **dominant (618470)** profile (Bell 2019 de novo cohort, n=10) emphasizes developmental delay, absent speech, and ambulation failure with less prominent epilepsy; the **recessive (618468/DEE76)** profile emphasizes early intractable epilepsy. Where I have numerators/denominators they come from the **recessive-weighted** review of Han et al. 2022 (18 patients from 14 families) ([PMC9777507](https://pmc.ncbi.nlm.nih.gov/articles/PMC9777507/)) — these frequencies should **not** be read as exact for 618470.

| Phenotype | Type | Suggested HPO term | Frequency / notes |
|---|---|---|---|
| Global developmental delay | clinical sign | `HP:0001263 (Global developmental delay)` | 18/18 (100%) in Han review; universal in both forms |
| Severe intellectual disability | clinical sign | `HP:0010864 (Severe intellectual disability)` | 12/18 severe (Han); dominant form moderate-to-severe (Cali) |
| Absent speech | clinical sign | `HP:0001344 (Absent speech)` | Core feature of 618470; 10/15 "clearly unable to talk or walk" at last assessment (Han) |
| Inability to walk / ambulation defect | clinical sign | `HP:0002540 (Inability to walk)` | Defining feature of 618470 ("ambulation deficits," Bell 2019) |
| Seizures | clinical sign | `HP:0001250 (Seizure)` | Universal and early in recessive (≤1 yr in 12/13, Han); **less frequent in dominant** (Cali) |
| Epileptic encephalopathy | clinical sign | `HP:0200134 (Epileptic encephalopathy)` | Hallmark of recessive DEE76 |
| Epileptic/infantile spasms | clinical sign | `HP:0012469 (Infantile spasms)` | 3–4/10–18 (Han) |
| Hypertonia / spasticity | clinical sign | `HP:0001257 (Spasticity)` | Hypertonia 18/18 (Han); "mild spasticity" (Wenderski) |
| Axial hypotonia | clinical sign | `HP:0008936 (Axial hypotonia)` | 15/18 (83%, Han); generalized hypotonia noted in dominant (Bell) `HP:0001290 (Generalized hypotonia)` |
| Dystonia | clinical sign | `HP:0001332 (Dystonia)` | More frequent in biallelic; less in dominant (Cali) |
| Microcephaly | physical | `HP:0000252 (Microcephaly)` | 12/18 (67%, Han) |
| Autistic behavior | behavioral | `HP:0000729 (Autistic behavior)` | Prominent in dominant form and recessive ASD cohort (Wenderski) |
| Motor stereotypies (Rett-like) | behavioral | `HP:0000733 (Motor stereotypy)` | De novo cohort showed "Rett-like stereotypies" (Bell) |
| Hyperactivity | behavioral | `HP:0000752 (Hyperactivity)` | Reported in biallelic ASD (Wenderski) |
| Feeding difficulties | clinical sign | `HP:0011968 (Feeding difficulties)` | 9/18 (50%, Han) |
| Prominent forehead | physical | `HP:0011220 (Prominent forehead)` | Dominant dysmorphism (MedGen) |
| Wide mouth | physical | `HP:0000154 (Wide mouth)` | Dominant dysmorphism (MedGen; Bell notes wide mouth, diastema, bulbous nose) |
| Thin corpus callosum | imaging/structural | `HP:0033725 (Thin corpus callosum)` | Corpus callosum hypoplasia 10/18 (56%, Han); callosal hypoplasia in human + mouse (Wenderski) |
| Delayed myelination | imaging | `HP:0012448 (Delayed myelination)` | 10/18 (56%, Han) |
| Cerebral atrophy | imaging | `HP:0002059 (Cerebral atrophy)` | Cerebral/cerebellar atrophy 6/18 (33%, Han) |

**Phenotype characteristics:** onset is **neonatal to early childhood** (recessive seizures often within the first month; Han case had seizures "one hour after birth"). Severity is **severe-to-profound (biallelic)** vs **moderate-to-severe (de novo)** per Cali 2025. Course is largely **static/non-progressive at the developmental level** but with ongoing/intractable epilepsy in the recessive form; progressive microcephaly (`HP:0000253`) can occur.

**Quality-of-life instruments (EQ-5D, SF-36, PROMIS):** **No disease-specific QoL data retrieved** — not available. Impact is nonetheless profound: most affected individuals are nonverbal, non-ambulatory, and fully dependent.

---

## 4. Genetic / Molecular Information

**Causal gene.** *ACTL6B* — `hgnc:160`, NCBI Gene **51412**, Ensembl **ENSG00000077080**, OMIM gene **612458**, UniProt **O94805**, cytoband **7q22.1** (GRCh38 NC_000007.14 ~100,643,097–100,656,448, minus strand) ([GeneCards](https://www.genecards.org/card/ACTL6B); [NCBI Gene 51412](https://www.ncbi.nlm.nih.gov/gene/51412); [Ensembl](https://grch37.ensembl.org/Homo_sapiens/Gene/Summary?g=ACTL6B)).

**Pathogenic variants.**
- **Recurrent dominant variant:** **c.1027G>A (p.Gly343Arg)** — missense; carried by **9 of 10** de novo individuals (Bell 2019), i.e., the principal cause of 618470. This is the key variant to annotate for the dominant disorder.
- **Variant classes:** de novo heterozygous = **missense**; biallelic (recessive) = predominantly **loss-of-function** (nonsense, frameshift, splice-site, and at least one multi-exon deletion). Han et al. reported "**17 sites, 14 of them loss-of-function**" across 18 recessive patients, including a novel exon 1–4 deletion (chr7:g.100252621_100254104del) and splice variant c.1017+3G>T ([Han 2022, PMC9777507](https://pmc.ncbi.nlm.nih.gov/articles/PMC9777507/)).
- **ACMG/AMP classification:** c.1027G>A and the recurrent LoF alleles are classified **pathogenic/likely pathogenic** in ClinVar (ACTL6B has ClinVar RCV entries for both 618468 and 618470) ([ClinVar via GTR 51412](https://ncbi.nlm.nih.gov/gtr/genes/51412)). *(Exact per-variant ClinVar star ratings not individually retrieved.)*
- **Population frequency / constraint (gnomAD, via genebe mirror):** causal variants are **absent/ultra-rare** in gnomAD/ExAC/Greater Middle East Variome ([Wenderski 2020](https://pubmed.ncbi.nlm.nih.gov/32312822/)). Gene constraint: **pLI ≈ 0.0003, pRec ≈ 0.999** (not LoF-intolerant under a dominant model, intolerant under recessive — consistent with recessive LoF disease), **missense z ≈ 3.27** (missense-constrained, observed/expected ≈ 0.44), from gnomAD v2.1.1 (125,748 exomes) as mirrored by [genebe.net/gene/hg38/ACTL6B](https://genebe.net/gene/hg38/ACTL6B). *Verify directly against gnomAD before formal use.*
- **Somatic vs germline:** **germline** (de novo for dominant; inherited biallelic for recessive). No somatic/cancer role established.

**Functional consequences — the crux of this gene.** Bell et al. concluded a **dual mechanism**: "**biallelic mutations mimic [the engineered knockout] deficits while heterozygous mutations do not**," interpreting biallelic variants as **loss-of-function** and the recurrent heterozygous p.Gly343Arg as **gain-of-function** ([Bell 2019 abstract, PMID 31031012](https://pubmed.ncbi.nlm.nih.gov/31031012/)). This GoF interpretation for the dominant allele is the mechanistic basis separating 618470 from 618468.

**Modifier genes / epigenetic info / chromosomal abnormalities:** No specific modifier genes identified. *ACTL6B* itself encodes a **chromatin-remodeling (epigenetic machinery) subunit** — so the disease *is* an epigenetic-regulation disorder (see §6), but no recurrent DNA-methylation signature ("episignature") was retrieved. One recessive case involved a **multi-exon intragenic deletion** (structural); no recurrent large chromosomal abnormality.

---

## 5. Environmental Information

**No environmental, lifestyle, toxic, or infectious contributors** are known or implicated for this monogenic disorder. Not applicable. (No CTD/exposure data to report.)

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

**Dominant form (618470), recurrent p.Gly343Arg — proposed gain-of-function:**
1. De novo heterozygous **c.1027G>A (p.Gly343Arg)** missense variant in *ACTL6B* **→** produces an altered BAF53b protein that is incorporated into the neuronal BAF (nBAF) complex (`GO:0071565 (nBAF complex)`). *(Inferred from GoF interpretation; Bell 2019.)*
2. The altered subunit **leads to increased genomic binding of the BAF complex** in mutant progenitors and neurons **→** dysregulated transcription (`GO:0006357 (regulation of transcription by RNA polymerase II)`), **including altered expression of cytoskeletal genes TPPP and FSCN1** ([Bell 2019 abstract](https://pubmed.ncbi.nlm.nih.gov/31031012/)).
3. Dysregulated cytoskeletal gene expression **results in** impaired **dendrite development** (`GO:0016358 (dendrite development)`, `GO:0048813 (dendrite morphogenesis)`) in neurons. *(Demonstrated for biallelic/KO; inferred to be the shared downstream node.)*
4. Impaired dendritic arborization/synaptic connectivity **leads to** failure of cortical network formation **→** global developmental delay, absent speech, inability to walk, and autistic behavior (clinical manifestation).

**Recessive form (618468/DEE76), biallelic loss-of-function — demonstrated:**
1. Biallelic LoF variants **→ loss of BAF53b protein** (patient mutations "destabilized ACTL6B protein in neurons," [Wenderski 2020](https://pubmed.ncbi.nlm.nih.gov/32312822/)).
2. Loss of BAF53b **blocks the normal developmental subunit switch** in which **ACTL6A (BAF53a) is exchanged for neuron-specific ACTL6B (BAF53b)** as neurons exit the cell cycle (`GO:0071564 (npBAF complex)` → `GO:0071565 (nBAF complex)`) **→** nBAF complexes aberrantly retain ACTL6A and show reduced chromatin association ([Wenderski 2020](https://pubmed.ncbi.nlm.nih.gov/32312822/)).
3. This **relieves repression of immediate-early / early-response genes** — "mutation of Actl6b relieved repression of early response genes including AP1 transcription factors (**Fos, Fosl2, Fosb, and Junb**)" and **increased chromatin accessibility at AP-1 binding sites** (`GO:0006338 (chromatin remodeling)`; verbatim, [Wenderski 2020 abstract](https://pubmed.ncbi.nlm.nih.gov/32312822/)). RNA-seq in resting KO neurons: 503 up / 383 down; additional derepressed genes include **Npas4, Arc, Egr1/2/4, Nr4a2**.
4. Independently, loss of BAF53b **→ engineered KO in human neurons causes profound dendrite-development deficits**, rescued by genetic repair or ACTL6B re-expression (`GO:0016358`; [Bell 2019](https://pubmed.ncbi.nlm.nih.gov/31031012/)).
5. **A newly described branch (Cali 2025):** ACTL6B also localizes to the **nucleolus** (`GO:0005730 (nucleolus)`) and functions in **ribosome biogenesis** (`GO:0042254 (ribosome biogenesis)`), specifically **pre-rRNA processing** (`GO:0006364 (rRNA processing)`) — defective processing **→** the authors propose these conditions be regarded as **ribosomopathies** ([Cali 2025, PMID 39275948](https://pubmed.ncbi.nlm.nih.gov/39275948/)). *(This branch is additional to, not a replacement for, the chromatin mechanism.)*
6. Combined chromatin-repression failure (IEG derepression), dendritic/synaptic deficits, and impaired ribosome biogenesis **→** corpus callosum hypoplasia, epileptic encephalopathy, and severe-to-profound developmental impairment.

### Supporting detail
- **Molecular pathways:** ATP-dependent chromatin remodeling by the nBAF (SWI/SNF) complex (`GO:0140658 (ATP-dependent chromatin remodeler activity)`, `GO:0031491 (nucleosome binding)`); activity-dependent IEG/AP-1 transcriptional program; ribosome biogenesis/pre-rRNA processing.
- **Cellular processes:** neuron differentiation (`GO:0030182 (neuron differentiation)`, `GO:0045664 (regulation of neuron differentiation)`); activity-dependent dendritic arborization; synapse/dendritic-spine formation.
- **Protein dysfunction:** actin-related protein BAF53b (UniProt O94805) — LoF destabilization (recessive) vs altered-function GoF (dominant p.Gly343Arg).
- **Metabolic / immune / infectious involvement:** none established (not applicable); the "metabolic" angle is the ribosome-biogenesis/rRNA defect above.
- **Transcriptomics (evidence, model + patient):** Wenderski RNA-seq/ATAC-seq (503↑/383↓ genes; 843 sites↑ accessibility); Bell patient-neuron expression changes (TPPP, FSCN1). **Proteomics/metabolomics/lipidomics/single-cell/spatial:** limited proteomics in Wenderski (nBAF interactome: reduced histone H1, Kat6a, Adnp; increased Wiz); no dedicated metabolomic/lipidomic/spatial studies retrieved.

**Suggested GO/CL terms:** processes `GO:0006338`, `GO:0016358`, `GO:0006357`, `GO:0042254`, `GO:0006364`, `GO:0030182`; cell types `CL:0000540 (neuron)`, `CL:0000679 (glutamatergic neuron)`, `CL:0000617 (GABAergic neuron)`.

---

## 7. Anatomical Structures Affected

- **Organ/system:** primarily the **central nervous system** (`UBERON:0001017 (central nervous system)`) / **brain** (`UBERON:0000955 (brain)`); body system = nervous system. Secondary involvement: musculoskeletal (tone abnormalities, non-ambulation), GI (feeding difficulties/dysphagia), respiratory (terminal respiratory failure in severe cases, Han 2022).
- **Specific structures:** **corpus callosum** (`UBERON:0002336 (corpus callosum)`) — hypoplasia/thinning (human and mouse; Wenderski reported ~20% thinner callosum in KO mice); **cerebral cortex** (`UBERON:0000956 (cerebral cortex)`) — atrophy, deep sulci, reduced white matter; cerebral/cerebellar atrophy; delayed myelination (white matter).
- **Tissue/cell level:** nervous tissue; **postmitotic neurons** are the key targeted population (`CL:0000540`), given the ACTL6A→ACTL6B switch occurs at cell-cycle exit; cortical glutamatergic/GABAergic neurons.
- **Subcellular compartments:** **nucleus** (chromatin/`GO:0071565 (nBAF complex)`) and **nucleolus** (`GO:0005730 (nucleolus)`, ribosome biogenesis); plus the **dendrite/dendritic spine** cytoskeleton.
- **Lateralization:** **bilateral/symmetric** CNS involvement (e.g., bilateral occipital EEG discharges, Han 2022).

---

## 8. Temporal Development

- **Onset:** **congenital to early infancy.** Recessive DEE76 seizures frequently start in the **neonatal period** (Han case: ~1 hour after birth; seizure onset ≤1 year in **92.3%, 12/13**). Dominant 618470 presents as **early-childhood** developmental delay with later-recognized absent speech/ambulation failure.
- **Onset pattern:** developmental features are insidious/static; epilepsy is acute and often intractable.
- **Progression:** developmentally **largely static** (not neurodegenerative), but epilepsy can be **refractory**; microcephaly may be **progressive**. Disease is **chronic/lifelong**.
- **Disease course / critical period:** the **ACTL6A→ACTL6B subunit switch at neuronal cell-cycle exit** is the key developmental window; the defect is set during early neural differentiation, limiting the window for hypothetical intervention.
- **Remission:** no spontaneous remission of the neurodevelopmental phenotype. Seizures occasionally brought under partial control (see §12), but often refractory.

---

## 9. Inheritance and Population

- **Inheritance:** **autosomal dominant, essentially all de novo** for 618470 (`ACTL6B` p.Gly343Arg recurrent). **Autosomal recessive** (homozygous or compound heterozygous) for 618468/DEE76. Wenderski: biallelic inheritance was "**fully penetrant recessive**" in the six families ([PMID 32312822](https://pubmed.ncbi.nlm.nih.gov/32312822/)).
- **Penetrance:** **complete/high** for both forms (no unaffected carriers of biallelic genotype; de novo variant is causal).
- **Expressivity:** **variable** across the spectrum (severe-to-profound biallelic vs moderate-to-severe de novo; Cali 2025).
- **Carrier frequency / founder effects / anticipation / mosaicism:** causal alleles are **ultra-rare**; no founder effect, anticipation, or germline mosaicism specifically documented in retrieved sources. gnomAD **pRec ≈0.999** supports a recessive carrier model ([genebe mirror](https://genebe.net/gene/hg38/ACTL6B)).
- **Consanguinity:** relevant to recessive cases in consanguineous cohorts (Wenderski SRAC), though not universal (Han case non-consanguineous).
- **Epidemiology (prevalence/incidence):** **No formal prevalence or incidence estimate was retrieved** — the disorder is **ultra-rare**, known from ~100+ reported individuals worldwide (Cali 2025 aggregated **105**, including 39 previously reported) ([PMID 39275948](https://pubmed.ncbi.nlm.nih.gov/39275948/)). Orphanet prevalence class not retrieved.
- **Sex ratio:** Wenderski reported males and females "similarly affected." The Han review skewed female (13/18, 72%), but this likely reflects small-sample ascertainment, not a true ratio.
- **Geographic distribution:** reported across diverse populations — French-Canadian, Sicilian/Italian, Finnish, Middle Eastern, and East Asian individuals (Wenderski; Han) — no endemic concentration.

---

## 10. Diagnostics

- **Primary diagnostic modality — genetic testing.** Diagnosis rests on identifying *ACTL6B* variants. **Exome (WES) or genome (WGS) sequencing** is the standard route (these disorders were discovered via WES; Simons Recessive Autism Cohort). **Epilepsy / intellectual-disability / neurodevelopmental multigene panels** that include *ACTL6B* are appropriate (e.g., *ACTL6B* appears on [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/402/gene/ACTL6B/)). **Single-gene testing / targeted variant testing** (e.g., for the recurrent c.1027G>A) and **cascade testing** of parents (to confirm de novo status vs biallelic inheritance) follow. **Chromosomal microarray** can detect the rare intragenic/multi-exon deletions (Han case). Karyotype/FISH/mtDNA/repeat-expansion testing are **not applicable**.
- **Supporting clinical tests (not diagnostic on their own):**
  - **EEG:** multifocal epileptiform discharges, generalized slowing, generalized discharges; in Han review (16 EEGs): multifocal 9, slowing 7, generalized 4.
  - **Brain MRI:** thin/hypoplastic corpus callosum, delayed myelination, cerebral/cerebellar atrophy, reduced white matter (MRI abnormal in ~15/16 in Han review).
  - **Biomarkers / laboratory / biopsy:** **no specific biochemical biomarker** exists; diagnosis is molecular. Omics-based diagnostics (RNA-seq, proteomics, metabolomics, methylation episignature) are **research-only/not established**.
- **Clinical criteria:** no DSM/ICD-specific criteria; diagnosis = compatible neurodevelopmental/epilepsy phenotype **+** confirmed *ACTL6B* genotype.
- **Differential diagnosis:** other BAFopathies (e.g., Coffin–Siris syndrome genes *ARID1B, SMARCA4, SMARCB1, ARID1A*), Rett syndrome (*MECP2* — note the "Rett-like stereotypies" in Bell's de novo cohort and one Rett diagnosis in the recessive literature), *CDKL5*/*STXBP5*-type developmental and epileptic encephalopathies, and other genetic DEEs. Distinguishing feature: molecular confirmation of *ACTL6B*.
- **Screening:** no population newborn screening. **Carrier screening / prenatal / preimplantation genetic testing** is feasible once a familial variant is known (relevant mainly to the recessive form).

---

## 11. Outcome / Prognosis

Evidence: recessive-weighted natural history (Han 2022).
- **Mortality / survival:** significant early mortality in the **recessive/DEE76** form. In the Han review of 18 patients: **4 died**, at **median age 3.5 years (range 2–5)**; the index case died at **2 years 10 months** from central respiratory failure following pneumonia and seizures ([Han 2022, PMC9777507](https://pmc.ncbi.nlm.nih.gov/articles/PMC9777507/)). Cali 2025 reports **increased lethality specifically in the biallelic group** ([PMID 39275948](https://pubmed.ncbi.nlm.nih.gov/39275948/)). The mouse KO also shows "poor survival." The **dominant 618470** form appears **less lethal** (no systematic mortality figure retrieved).
- **Morbidity / function:** severe lifelong disability — most individuals are **nonverbal and non-ambulatory**; in Han's cohort, of 15 with final assessments, **all had developmental delay and 10 were clearly unable to talk or walk**. Median age at last assessment 4.25 years (range 5 months–10 years).
- **Complications:** intractable epilepsy, aspiration/pneumonia, feeding difficulty/dysphagia, respiratory failure.
- **Prognostic factors:** **genotype is the main prognostic determinant** — biallelic LoF → severe-to-profound, early intractable seizures, higher mortality; de novo monoallelic → moderate-to-severe, fewer seizures (Cali 2025). No molecular prognostic biomarker beyond genotype.
- **QoL measures (EQ-5D/SF-36/PROMIS):** none reported.

---

## 12. Treatment

**No disease-specific or curative therapy exists. Management is symptomatic, supportive, and multidisciplinary.**

- **Pharmacotherapy — antiseizure medicines** (`NCIT:C264 (Anticonvulsant Agent)`). The Han case received, in sequence, **phenobarbital, pyridoxine (vitamin B6), levetiracetam, midazolam, oxcarbazepine, valproate, topiramate, nitrazepam, lacosamide** — epilepsy was often **drug-resistant** ([Han 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9777507/)). Wenderski noted recessive-ASD seizures "generally responded to anticonvulsant medication," indicating variability.
- **Non-pharmacologic seizure therapies:** **ketogenic diet** (possible benefit in isolated cases) and **ACTH** (limited response) were tried ([Han 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9777507/)).
- **Spasticity/tone:** **baclofen** reduced muscle tension in the Han case.
- **Supportive & rehabilitative care** (`NCIT:C15747 (Supportive Care)`): **physical therapy** (`NCIT:C15302 (Physical Therapy)`), **occupational therapy** (`NCIT:C121351 (Occupational Therapy)`), speech/communication therapy, nutritional support (gastrostomy for feeding difficulty), and respiratory care.
- **Pharmacogenomics / gene therapy / cell therapy / RNA therapy / targeted & immunotherapy / surgery:** **none established or in trials** that were retrieved. Mouse rescue-of-memory by reintroducing BAF53b into adult hippocampus ([Vogel-Ciernia et al. 2013, Nat Neurosci, doi:10.1038/nn.3359](https://dx.doi.org/10.1038/nn.3359)) is a **preclinical proof-of-principle only**, not a therapy.
- **Experimental treatments (ClinicalTrials.gov NCT identifiers):** **none retrieved** for ACTL6B-related disorder.

---

## 13. Prevention

- **Primary prevention:** not possible (de novo genetic origin for 618470). For the recessive form, **genetic counseling** and **reproductive options** (carrier testing, prenatal diagnosis, preimplantation genetic testing) apply once a familial variant is identified.
- **Secondary/tertiary prevention:** early developmental intervention, seizure control, aspiration/pneumonia prevention, nutritional and respiratory support to reduce complications and mortality.
- **Genetic counseling:** de novo dominant → low recurrence risk (with caveat of possible parental gonadal mosaicism); recessive → **25% recurrence risk** per pregnancy for carrier couples.
- **Immunization / public-health / environmental / behavioral interventions:** not applicable (non-communicable monogenic disorder).

---

## 14. Other Species / Natural Disease

- **Human:** `NCBITaxon` Homo sapiens (*ACTL6B* `hgnc:160`). *(NCBI Taxon IDs not individually re-retrieved this session; stated as species names only.)*
- **Orthologues / model species with orthologous gene:** mouse (*Actl6b*/*Baf53b*), and *Drosophila melanogaster* (Wenderski used the fly olfactory system to show mutant ACTL6B "rerouted dendrites to the wrong glomerulus"). ([Wenderski 2020](https://pubmed.ncbi.nlm.nih.gov/32312822/))
- **Naturally occurring disease in companion animals/wildlife (OMIA):** **none retrieved** — no natural *ACTL6B* animal disease reported; the disorder is studied via engineered models, not spontaneous animal disease.
- **Comparative biology / zoonosis:** the ACTL6A→ACTL6B neuronal subunit switch is **evolutionarily conserved** (demonstrated in human, mouse, and fly neurons), supporting cross-species mechanistic relevance. **No zoonotic/transmission aspect** (not infectious).

---

## 15. Model Organisms

- **Mouse (*Actl6b* / *Baf53b*):**
  - **Knockout (*Actl6b⁻/⁻*):** viable but with **poor survival** (~12% of pups to adulthood per a cited review); exhibits **ASD-related behaviors — social and memory impairments, repetitive behaviors, hyperactivity**, on two genetic backgrounds; **~20% thinner corpus callosum**; molecular derepression of AP-1/IEGs with increased AP-1-site chromatin accessibility ([Wenderski 2020, PMID 32312822](https://pubmed.ncbi.nlm.nih.gov/32312822/)). Barnes-maze and T-maze memory deficits.
  - **Transgenic dominant-negative / heterozygous (BAF53bΔHD; *Baf53b⁺/⁻*):** deficits in **long-term hippocampus-dependent memory** (object-location, contextual fear) with intact amygdala-dependent memory; defects attributed to abnormal spine structure/function; **reintroducing BAF53b into adult hippocampus rescued memory** ([Vogel-Ciernia et al. 2013, Nat Neurosci, doi:10.1038/nn.3359](https://dx.doi.org/10.1038/nn.3359)). Later work tied BAF53b to actin/cofilin regulation at spines and LTP.
  - **Phenotype recapitulation:** strong for the **autism/memory/corpus-callosum** aspects; captures chromatin-level mechanism. **Limitations:** mouse epilepsy phenotype and the severe human motor/speech/ambulation deficits are less fully modeled; survival issues complicate behavioral testing.
- ***Drosophila melanogaster*:** olfactory-neuron dendrite-targeting assay demonstrated mis-wiring with patient ACTL6B mutations ([Wenderski 2020](https://pubmed.ncbi.nlm.nih.gov/32312822/)).
- **Human cellular models:** **iPSC-/ESC-derived neurons and brain organoids** with CRISPR knockout or patient variants — showed **dendrite-development deficits rescued by genetic repair or ACTL6B re-expression**, and increased BAF genomic binding with TPPP/FSCN1 changes ([Bell 2019, PMID 31031012](https://pubmed.ncbi.nlm.nih.gov/31031012/)); cell-based assays in Cali 2025 implicated **nucleolar ribosome biogenesis/pre-rRNA processing** ([PMID 39275948](https://pubmed.ncbi.nlm.nih.gov/39275948/)). These in-vitro human models best recapitulate the dendritic/chromatin pathology.
- **Model databases (suggested, not individually queried this session):** MGI (mouse *Actl6b*), FlyBase (*Drosophila* orthologue), Cellosaurus/iPSC lines. *(Specific accession IDs not retrieved.)*

---

## Key sources (retrieved this session)

- Bell S, Rousseau J, Peng H, … Campeau PM. **Mutations in ACTL6B Cause Neurodevelopmental Deficits and Epilepsy and Lead to Loss of Dendrites in Human Neurons.** *Am J Hum Genet.* 2019. **PMID [31031012](https://pubmed.ncbi.nlm.nih.gov/31031012/)**; PMC6507050; DOI 10.1016/j.ajhg.2019.03.022.
- Wenderski W, Wang L, Krokhotin A, … Gleeson JG. **Loss of the neural-specific BAF subunit ACTL6B relieves repression of early response genes and causes recessive autism.** *PNAS.* 2020. **PMID [32312822](https://pubmed.ncbi.nlm.nih.gov/32312822/)**; PMC7211998; DOI 10.1073/pnas.1908238117.
- Cali E, Quirin T, Rocca C, … Houlden H, Maroofian R. **Clinical and genetic delineation of autosomal recessive and dominant ACTL6B-related developmental brain disorders.** *Genet Med.* 2025;27(4):101251. **PMID [39275948](https://pubmed.ncbi.nlm.nih.gov/39275948/)**; PMC12042808; DOI 10.1016/j.gim.2024.101251.
- Han X, et al. **Developmental and Epileptic Encephalopathy 76: Case Report and Review of Literature.** *Children (Basel).* 2022;9(12):1967. **[PMC9777507](https://pmc.ncbi.nlm.nih.gov/articles/PMC9777507/)**; DOI 10.3390/children9121967.
- Vogel-Ciernia A, et al. **The neuron-specific chromatin regulatory subunit BAF53b is necessary for synaptic plasticity and memory.** *Nat Neurosci.* 2013. DOI [10.1038/nn.3359](https://dx.doi.org/10.1038/nn.3359).
- Resource records: [MedGen C5193115](https://ncbi.nlm.nih.gov/medgen/C5193115) · [NCBI Gene 51412](https://www.ncbi.nlm.nih.gov/gene/51412) · [GeneCards ACTL6B](https://www.genecards.org/card/ACTL6B) · [Ensembl ENSG00000077080](https://grch37.ensembl.org/Homo_sapiens/Gene/Summary?g=ACTL6B) · [GTR genes/51412](https://ncbi.nlm.nih.gov/gtr/genes/51412) · [PanelApp ACTL6B](https://panelapp.genomicsengland.co.uk/panels/402/gene/ACTL6B/) · [genebe ACTL6B constraint](https://genebe.net/gene/hg38/ACTL6B) · [MGI/Informatics OMIM:618468](https://www.informatics.jax.org/disease/OMIM:618468). Ontology IDs (HPO/GO/CL/UBERON/NCIT/MONDO/HGNC) verified via the EBI OLS4 API.

**Principal data gaps (not filled from memory):** exact per-phenotype frequencies specific to the **dominant 618470** cohort and the precise biallelic-vs-de novo percentages in Cali 2025 (full text unreachable — HTTP 500); Orphanet ORPHA code, ICD-10/ICD-11, and MeSH identifiers; formal prevalence/incidence; validated QoL data; and NCBI Taxon/MGI accession numbers.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| References weighed for topical relevance | 10 |
| On topic | 6 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.ajhg.2019.03.022` (1 mention) - Identifier did not resolve to a record
- `DOI:10.3390/children9121967` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 50 |
| Resolved | 48 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 47 |
| Terms named correctly | 47 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618468` (3 mentions)

48 of 50 terms resolved to a current term; the rest could not be looked up either way.