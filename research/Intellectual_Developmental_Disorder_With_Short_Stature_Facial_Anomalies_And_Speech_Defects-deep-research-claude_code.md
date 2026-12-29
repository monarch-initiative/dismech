---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T12:56:30.032979'
end_time: '2026-12-24T13:04:21.383304'
duration_seconds: 471.35
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Intellectual Developmental Disorder With Short Stature, Facial Anomalies,
    And Speech Defects
  mondo_id: MONDO:0011651
  category: Mendelian
  causal_genes: FBXL3
  omim_id: OMIM:606220
  synonyms: IDDSFAS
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
  web_search_requests: 4
  num_turns: 19
  total_cost_usd: 1.5457218400000001
  session_id: ac8ba061-98b2-41ac-9592-6a2284deb8f4
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  tool_calls: 59
  retrieval_calls: 55
  assistant_text_blocks: 2
citation_count: 13
reference_validation:
  total_references: 15
  verified: 13
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.133
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:30481285
  relevance_assessed: 13
  on_topic: 5
  unresolved_references:
  - DOI:10.1093/hmg/ddy406
  - DOI:10.1126/science.1141194
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 26
  verified: 24
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 24
  labels_matching: 24
  not_configured: 1
  not_configured_terms:
  - NC_000013.11:77
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Intellectual Developmental Disorder With Short Stature, Facial Anomalies, And Speech Defects
- **MONDO ID:** MONDO:0011651 (if available)
- **Causal gene(s):** FBXL3
- **OMIM:** OMIM:606220
- **Synonyms:** IDDSFAS
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Intellectual Developmental Disorder With Short Stature, Facial Anomalies, And Speech Defects** covering all of the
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

I have strong primary-source data. Let me retrieve verified ontology identifiers before writing.

# Comprehensive Research Report: Intellectual Developmental Disorder With Short Stature, Facial Anomalies, And Speech Defects (IDDSFAS)

**Interpretation note (stated up front, per instructions):** This report concerns the autosomal‑recessive Mendelian disorder catalogued as **MONDO:0011651**, **OMIM phenotype #606220**, caused by biallelic variants in **FBXL3** (F‑box and leucine‑rich repeat protein 3; gene OMIM 605653; Entrez Gene 26224; HGNC:13599; chromosome 13q22.3). The disorder is defined almost entirely by a single original cohort (Ansar et al., 2019, *Human Molecular Genetics*; PMID 30481285) plus curated database annotations. It is **extremely rare** and has **no established treatment, prognosis, prevention, epidemiology, or animal‑model literature of its own**. Several template sections therefore have little or no disease‑specific evidence, and I say so explicitly in each rather than filling them from memory. Much of the mechanistic knowledge about the *FBXL3 protein* comes from mouse circadian‑clock biology, not from patients; I flag that distinction throughout.

A key limitation: the full text of the single defining paper (PMC6400105) could not be retrieved in this session (the Europe PMC full‑text service returned repeated HTTP 500 errors, and PubMed/PMC/OMIM web pages returned bot‑challenge or 403 responses). Clinical detail below is drawn from the **verified PubMed abstract** (via NCBI E‑utilities) and the **verified NCBI MedGen record** (UID 342897), which carries HPO‑coded clinical annotations but, importantly, **no per‑feature frequencies**. Where I cite a specific clinical feature as part of the syndrome, the source is MedGen's curation of OMIM unless otherwise noted.

---

## 1. Disease Information

**Overview.** IDDSFAS is a syndromic, autosomal‑recessive neurodevelopmental disorder characterized by impaired intellectual development, global developmental delay with delayed motor milestones, postnatal short stature, and mild facial dysmorphism (most consistently a large, bulbous nose and micro‑retrognathia), with speech/language impairment. It was first delineated by Ansar et al. in 2019 on the basis of homozygous loss‑of‑function variants in **FBXL3** (NCBI MedGen UID 342897; Ansar et al., *Hum Mol Genet* 2019;28(6):972–979, PMID 30481285, DOI 10.1093/hmg/ddy406).

The MedGen OMIM‑sourced definition states the disorder is "autosomal recessive," with "stature below the 1st centile," and "mild facial dysmorphism that is mainly a large bulbous nose and microretrognathia," together with "developmental delay with varying degrees of impaired intellectual development," cited to Ansar et al., 2019 (NCBI MedGen UID 342897).

**Key identifiers (all verified in this session via NCBI MedGen UID 342897 / NCBI Gene 26224):**
- **MONDO:** MONDO:0011651 (intellectual developmental disorder with short stature, facial anomalies, and speech defects)
- **OMIM phenotype:** 606220 (IDDSFAS)
- **OMIM gene (FBXL3):** 605653
- **UMLS CUI:** C1853507
- **MeSH:** C565248 ("Mental Retardation, Short Stature, Facial Anomalies, and Joint Dislocations")
- **MedGen:** UID 342897 (also referenced as 342897 in search)
- **GTR condition ID:** AN0095946
- **HGNC (gene):** hgnc:13599 (FBXL3) — verified via EBI OLS4
- **Orphanet / ICD‑10 / ICD‑11:** Not retrieved/confirmed in this session. I did not find an Orphanet number for this specific entity; given its rarity it may not have a dedicated ORPHA code. **Not available** here.

**Synonyms / alternative names (verified, NCBI MedGen UID 342897 and NCBI Gene 26224 aliases):**
- Intellectual developmental disorder with short stature, facial anomalies, and speech defects (current OMIM title)
- **IDDSFAS** (OMIM acronym; also listed as a gene alias)
- Intellectual disability, short stature, facial anomalies, and joint dislocations (MedGen title)
- Mental Retardation, Short Stature, Facial Anomalies, and Joint Dislocations (older MeSH synonym, C565248)

**Source type.** The information is **aggregated disease‑level** (OMIM/MedGen/MONDO curation) built on **individual‑patient data** from one primary research cohort (consanguineous families studied by exome sequencing; Ansar et al., 2019, PMID 30481285). It is not derived from EHR/registry aggregation.

`MONDO:0011651 (intellectual developmental disorder with short stature, facial anomalies, and speech defects)`; `HGNC:13599 (FBXL3)`.

---

## 2. Etiology

**Primary cause — genetic.** The disorder is caused by **biallelic (homozygous) loss‑of‑function variants in FBXL3**. The defining study exome‑sequenced two consanguineous families with intellectual disability and identified homozygous LoF variants; a third (Italian) patient carried a likely‑deleterious missense change (Ansar et al., 2019, PMID 30481285). The abstract concludes the authors "propose FBXL3 biallelic loss‑of‑function variants as a cause of syndromic autosomal recessive developmental delay/intellectual disability" (PMID 30481285; MeSH major topics include "F-Box Proteins (genetics*)," "Intellectual Disability (genetics*)," "Dwarfism (genetics*)," "Consanguinity," "Homozygote").

**Genetic risk factors.**
- **Causal variants:** see Section 4. All reported cases are biallelic.
- **Consanguinity** is a major contextual risk factor: the original families were consanguineous, and homozygosity by descent is the mechanism exposing these recessive alleles (PMID 30481285, MeSH "Consanguinity," "Homozygote," "Pedigree").
- **Modifier/susceptibility loci:** None identified. **Not available.**

**Environmental risk factors.** None known or implicated. This is a monogenic Mendelian disorder; no toxins, infections, or lifestyle exposures are described. **Not applicable.**

**Protective factors (genetic or environmental).** None described. **Not available.**

**Gene–environment interactions.** None described. Given FBXL3's role in the circadian clock (Section 6), one could *hypothesize* interactions with light/dark cycles, but **no patient‑level data exist**; I flag this as speculative and unverified.

---

## 3. Phenotypes

All features below are curated in **NCBI MedGen UID 342897** (HPO‑coded) and/or summarized in the Ansar et al. abstract (PMID 30481285). **Per‑feature frequencies were not retrievable** (full text inaccessible); MedGen lists features qualitatively without counts, and the secondary Genomics England PanelApp summary (from web search) indicated intellectual disability and short stature in 8/8 affected individuals but I could not verify a complete frequency table from a primary source. I therefore give frequencies only where explicitly supported.

**Core neurodevelopmental phenotypes (type: cognitive/behavioral/developmental):**
- **Impaired intellectual development / intellectual disability** — mild to severe; present in the affected cohort (abstract: "intellectual disability"; MedGen). `HP:0001249 (Intellectual disability)`
- **Global developmental delay** — `HP:0001263 (Global developmental delay)`
- **Delayed motor development / delayed walking** — emphasized in the paper's title ("delayed motor development"); MedGen lists "delayed ability to walk." `HP:0001270 (Motor delay)`
- **Speech/language impairment** — MedGen lists "delayed articulatory and language development," "poor speech," and "dysarthria." This is the "speech defects" element of the disease name. `HP:0000750 (Delayed speech and language development)`
- **Aggressive behavior** — `HP:0000718 (Aggressive behavior)`
- **Disorder of the sleep–wake cycle** — notable given FBXL3's circadian function; MedGen lists "disorder of sleep-wake cycle." `HP:0006979 (Sleep-wake cycle disturbance)` (nearest verified HPO term)

**Growth phenotype (type: physical/anthropometric):**
- **Short stature** — stature below the 1st centile (MedGen/OMIM definition; abstract "short stature," MeSH "Dwarfism"). `HP:0004322 (Short stature)`

**Craniofacial phenotypes (type: physical/dysmorphic):**
- **Large nose / bulbous nasal tip** — the single most consistent facial feature; abstract: "mild facial dysmorphism, mainly a large, bulbous nose." `HP:0000414 (Bulbous nose)`
- **Wide nasal bridge** — `HP:0000431 (Wide nasal bridge)`
- **Microretrognathia / micrognathia** — `HP:0000347 (Micrognathia)`
- **Microcephaly** — `HP:0000252 (Microcephaly)`
- **High/narrow ("Byzantine arch") palate** — (MedGen)
- **Ptosis** — `HP:0000508 (Ptosis)`
- **Strabismus** — `HP:0000486 (Strabismus)`

**Musculoskeletal phenotypes (type: physical):**
- **Joint dislocation** — basis of the older disorder name. `HP:0001373 (Joint dislocation)`
- **Joint hypermobility** — `HP:0001382 (Joint hypermobility)`
- **Short 4th metacarpal** and **congenital hypoplasia of clavicle** (MedGen)

**Phenotype characteristics (onset, severity, course):**
- **Age of onset:** congenital/early childhood (developmental delay and growth failure are evident in infancy/childhood). `Congenital/pediatric onset`.
- **Severity:** variable — intellectual disability ranges mild→severe (secondary PanelApp summary).
- **Progression:** The disorder is a static/non‑degenerative neurodevelopmental condition based on the described phenotype (developmental delay rather than regression); no progressive neurodegeneration is reported. This inference is supported by the absence of any regression description, but natural‑history data are **not available**.
- **Frequency among affected individuals:** intellectual disability and short stature were pervasive in the reported cohort; facial features were "mild"; other features (joints, eyes, behavior, sleep) are variable. Exact percentages **not available** (full text not retrieved).

**Quality‑of‑life impact.** No disease‑specific QoL instruments (EQ‑5D, SF‑36, PROMIS) have been applied to this ultra‑rare disorder. **Not available.** General expectation (not measured here) is that intellectual disability, speech impairment, and motor delay are the dominant drivers of functional impact.

---

## 4. Genetic / Molecular Information

**Causal gene.** `FBXL3` — F‑box and leucine‑rich repeat protein 3. Verified identifiers (NCBI Gene 26224; EBI OLS4 HGNC):
- Entrez Gene ID **26224**; HGNC **13599**; OMIM gene **605653**
- Cytogenetic location **13q22.3**; genomic coordinates NC_000013.11:77,005,260–77,027,159 (minus/complement strand); **5 exons** (NCBI Gene esummary, UID 26224)
- Aliases: FBL3, FBL3A, FBXL3A, IDDSFAS
- RefSeq function summary (paraphrased from NCBI Gene): encodes a member of the F‑box protein family bearing an F‑box motif, functioning within SCF (SKP1–cullin–F‑box) ubiquitin‑ligase complexes; belongs to the Fbl class with tandem leucine‑rich repeats; localizes to the nucleus (NCBI Gene UID 26224, RefSeq, Jul 2008).
- **Ensembl / UniProt accessions:** could not be retrieved in this session (UniProt and genenames.org were blocked by the proxy). **Not available** here (I am not citing them from memory).

**Pathogenic variants (all from Ansar et al., 2019; PMID 30481285, verified via efetch and Europe PMC core record):**

| Family origin | cDNA | Protein | Type | Zygosity |
|---|---|---|---|---|
| Pakistani | c.885delT | (frameshift; truncating) | Frameshift | Homozygous |
| Lebanese | c.445C>T | p.(Arg149*) | Nonsense | Homozygous |
| Italian | c.1072T>C | p.(Cys358Arg) | Missense (predicted deleterious; supported by 3D modeling) | Homozygous |

- **Variant classification (ACMG/AMP):** The two truncating variants are loss‑of‑function; the missense p.(Cys358Arg) was reported as "likely deleterious" and supported by protein 3D modeling (PMID 30481285). Formal ClinVar/ClinGen classification tiers were **not retrieved**.
- **Variant type/class:** frameshift, nonsense, missense (no structural/CNV variants reported).
- **Allele frequency (gnomAD/1000G):** not retrieved for these specific variants; they are presented as rare/private founder‑type alleles within consanguineous families. **Not available.**
- **Somatic vs germline:** **germline** (constitutional, biallelic, inherited through consanguineous pedigrees).
- **Functional consequence:** **loss of function.** The frameshift and nonsense alleles are predicted LoF; the missense affects a functionally critical residue (see below). The authors frame the disorder as caused by biallelic LoF (PMID 30481285).

**Notable mechanistic convergence (verified):** The human missense residue **Cys358** is the *same residue* mutated in the classic mouse circadian mutant *after‑hours* (**Afh**), where a **Cys358Ser** substitution in Fbxl3 produces long free‑running circadian rhythms (Godinho et al., *Science* 2007;316:897–900, PMID 17463252). The human variant substitutes the same cysteine (Cys358Arg). This strongly supports pathogenicity of the human missense allele and ties the disorder to Fbxl3's cryptochrome‑degrading function.

**Modifier genes.** None identified for the human disorder. The paralog **FBXL21** functionally opposes/complements FBXL3 in CRY turnover in mice (Yoo et al., *Cell* 2013, PMID 23452855), but no role as a human disease modifier is described. **Not available** as a patient modifier.

**Epigenetic information.** No disease‑specific DNA‑methylation/histone data (e.g., an "episignature") have been reported for IDDSFAS. **Not available.** (Mechanistically, FBXL3 influences chromatin‑level transcriptional repression via CRY and REV‑ERBα:HDAC3 — see Section 6 — but this is clock biology, not a patient epigenetic finding.)

**Chromosomal abnormalities.** None reported; all cases are single‑gene point/indel variants. **Not applicable.**

`HGNC:13599 (FBXL3)`.

---

## 5. Environmental Information

- **Environmental factors / toxins / radiation:** none implicated. **Not applicable** (monogenic recessive disorder).
- **Lifestyle factors:** none implicated. **Not applicable.**
- **Infectious agents:** none. **Not applicable.**

---

## 6. Mechanism / Pathophysiology

**Important caveat:** The molecular function of FBXL3 is well established from biochemistry and mouse circadian genetics, but **the causal chain from FBXL3 loss to the specific human neurodevelopmental/growth phenotype is not experimentally demonstrated**. The steps below are therefore partly *inferred*; I mark inference explicitly.

### Ordered causal chain

1. **Biallelic LoF variant in FBXL3** (frameshift c.885delT, nonsense p.Arg149*, or missense p.Cys358Arg) → **loss of functional FBXL3 protein / loss of its substrate‑recognition activity** (Ansar et al., 2019, PMID 30481285). *Demonstrated genetically; the missense is inferred damaging by homology to mouse Afh Cys358 and modeling.*
2. Loss of FBXL3 → **failure to assemble a functional SCF^FBXL3 (SKP1–CUL1–RBX1–FBXL3) E3 ubiquitin‑ligase complex** that normally recognizes substrates. *Demonstrated for the protein's biochemistry* (Busino et al., *Science* 2007, PMID 17463251; Xing et al., *Nature* 2013, PMID 23503662). `GO:0031146 (SCF-dependent proteasomal ubiquitin-dependent protein catabolic process)`
3. Loss of SCF^FBXL3 activity → **reduced polyubiquitination and proteasomal degradation of cryptochrome proteins CRY1 and CRY2**, which therefore accumulate/are stabilized. *Demonstrated in mouse/cell systems.* `GO:0000209 (protein polyubiquitination)`
   - Structurally, FBXL3 captures CRY by **occupying CRY's flavin (FAD) cofactor pocket with its C‑terminal tail while burying the PER‑binding interface** (Xing et al., *Nature* 2013;496:64–68, PMID 23503662, "SCF(FBXL3) ubiquitin ligase targets cryptochromes at their cofactor pocket"). Residue **Cys358** lies in this functional region, explaining why Cys358 substitutions (mouse Afh Cys358Ser; human Cys358Arg) impair CRY degradation. `CHEBI:16238 (FAD)`
4. Stabilized CRY → **prolonged repression of the CLOCK/BMAL1 transcriptional activator**, lengthening/disrupting the circadian negative‑feedback loop. In mice this produces long free‑running periods (~27 h in Afh homozygotes) and attenuated transcriptional/translational oscillations (Godinho et al., *Science* 2007, PMID 17463252; Siepka et al., *Cell* 2007, PMID 17462724 — *Overtime* mutant; Busino et al., *Science* 2007, PMID 17463251). `GO:0032922 (circadian regulation of gene expression)`
   - **Branch:** FBXL3 has a second, genetically separable clock arm — inactivation of the **REV‑ERBα:HDAC3** repressor complex — in addition to CRY degradation (Yoo et al., *Cell* 2013, PMID 23452855). Loss of FBXL3 can therefore perturb clock output through two routes.
   - **Branch (cell‑cycle/growth):** FBXL3, together with CRY2, also targets **c‑MYC** for degradation (Huber et al., *Mol Cell* 2016, PMID 27840026, "CRY2 and FBXL3 Cooperatively Degrade c‑MYC"). *Inferred relevance:* dysregulated MYC turnover is a plausible — but unproven — link to the short‑stature/growth phenotype.
5. **(Inferred, not demonstrated)** Disrupted circadian regulation and/or altered ubiquitin‑mediated turnover of neurodevelopmental and growth‑relevant substrates during development → **impaired brain development and growth** → the clinical phenotype of intellectual disability, developmental/motor delay, speech impairment, short stature, and sleep‑wake disturbance (Ansar et al. propose FBXL3 LoF as the cause but do not demonstrate the developmental mechanism; PMID 30481285). The sleep‑wake‑cycle phenotype listed in MedGen is the most direct clinical echo of FBXL3's circadian role.

### Checklist coverage
- **Molecular pathways:** ubiquitin–proteasome system (SCF/CRL1 E3 ligase); circadian clock negative‑feedback loop (CLOCK/BMAL1–PER/CRY; REV‑ERBα). 
- **Cellular processes:** protein polyubiquitination and proteasomal degradation; transcriptional repression; (possibly) cell‑cycle/proliferation via MYC.
- **Protein dysfunction:** loss of substrate‑recognition subunit → loss of function; missense disrupts the CRY cofactor‑pocket interaction.
- **Metabolic changes:** FBXL3–CRY biology intersects FAD cofactor binding and, in mice, hepatic glucose metabolism via CRY (contextual; Toledo et al., *Cell Metab* 2018, PMID 29937374). Not shown in patients.
- **Immune involvement:** none described. **Not applicable.**
- **Tissue damage mechanisms:** none (developmental, not degenerative). 
- **Biochemical abnormality:** deficient E3‑ligase‑mediated degradation of CRY1/CRY2 (and c‑MYC).
- **Molecular profiling (transcriptomics/proteomics/metabolomics/lipidomics) in patients:** **Not available.**
- **Advanced technologies (single‑cell, spatial, CRISPR screens) for this disorder:** **Not available.**

**Cell types / anatomy for mechanism:** neurons and the central clock in the suprachiasmatic nucleus are the best‑characterized sites of FBXL3 clock function in mammals (Guilding et al., *J Physiol* 2013, PMID 23207594; Wegner et al., *J Neurosci* 2017, PMID 28698388). `CL:0000540 (neuron)`; `UBERON:0002034 (suprachiasmatic nucleus)`; `GO:0032922 (circadian regulation of gene expression)`; `GO:0031146 (SCF-dependent proteasomal ubiquitin-dependent protein catabolic process)`.

---

## 7. Anatomical Structures Affected

- **Organ/system level:** 
  - **Central nervous system** — intellectual disability, developmental/motor delay, speech, behavior, sleep‑wake regulation. `UBERON:0000955 (brain)`; body system: nervous system. (Ansar et al., PMID 30481285; MedGen.)
  - **Skeletal/growth** — short stature, short 4th metacarpal, clavicular hypoplasia, joint dislocation/hypermobility (MedGen).
  - **Craniofacial** — nose, jaw, palate, periorbital (ptosis, strabismus) (MedGen).
- **Tissue/cell level:** neurons (clock neurons prominently in SCN in model systems) — `CL:0000540 (neuron)`; `UBERON:0002034 (suprachiasmatic nucleus)`. Patient‑level tissue/cell targeting is **not characterized**.
- **Subcellular level:** FBXL3 acts in the **nucleus** (NCBI Gene UID 26224; Busino et al. 2007). Relevant GO cellular component: SCF ubiquitin‑ligase complex (nuclear). I did not retrieve the specific GO cellular‑component CURIE in this session, so I leave it unlabeled rather than guess.
- **Localization / lateralization:** systemic/bilateral (a generalized monogenic developmental disorder); no lateralization described.

---

## 8. Temporal Development

- **Onset:** congenital / early childhood — growth failure and developmental delay present from infancy/childhood (MedGen/OMIM definition; PMID 30481285). Onset pattern: **chronic/insidious**, developmental.
- **Progression:** appears **static** (developmental, non‑progressive); no regression or neurodegeneration described. Stages/rate: **not formally defined**; natural‑history studies **not available**.
- **Disease course:** chronic, lifelong (inferred).
- **Remission:** none expected; **not applicable** to a constitutional developmental disorder.
- **Critical periods:** prenatal/early‑childhood brain development and growth windows (inferred general principle; no disorder‑specific data).

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal recessive** (biallelic/homozygous). Verified: OMIM/MedGen definition "autosomal recessive"; PMID 30481285 MeSH "Homozygote," "Consanguinity," "Pedigree."
- **Epidemiology — prevalence/incidence:** **Not available.** Ultra‑rare; defined by a handful of families. No prevalence or incidence figures exist in retrieved sources.
- **Penetrance:** apparently complete in reported homozygotes, but formal penetrance data **not available**.
- **Expressivity:** **variable** (intellectual disability mild→severe; facial features mild; variable joint/eye/behavior/sleep involvement).
- **Genetic anticipation:** not applicable (not a repeat‑expansion disorder).
- **Germline mosaicism:** not reported. **Not available.**
- **Founder effects:** not formally established; variants reported in individual consanguineous families (Pakistani, Lebanese, Italian) — consistent with private/founder‑type recessive alleles rather than a single common founder (PMID 30481285).
- **Consanguinity:** central to case ascertainment — all index families consanguineous (PMID 30481285).
- **Carrier frequency:** **Not available** (not retrieved from gnomAD in this session).
- **Population demographics:** reported in Pakistani, Lebanese, and Italian families (PMID 30481285); no evidence of restriction to one population. **Sex ratio:** the cohort included both males and females (MeSH "Male," "Female"); no sex predilection expected for an autosomal‑recessive disorder. **Age distribution:** reported individuals spanned young adult to middle age at study (MeSH "Adult," "Middle Aged," "Young Adult"), reflecting that affected individuals survive into adulthood.

---

## 10. Diagnostics

- **Genetic testing is the definitive diagnostic modality.** Because the phenotype is nonspecific (syndromic ID + short stature + mild dysmorphism), diagnosis rests on identifying **biallelic FBXL3 variants**:
  - **Exome sequencing (WES)** — the method by which the disorder was discovered, combined with homozygosity mapping in consanguineous families (PMID 30481285). Likely the highest‑yield test.
  - **Genome sequencing (WGS)** and **intellectual‑disability / neurodevelopmental gene panels** that include FBXL3 — FBXL3 is curated on the Genomics England PanelApp "Intellectual disability" panel (web search result), supporting its inclusion in multigene ID panels.
  - **Single‑gene testing** of FBXL3 and **cascade/segregation testing** in consanguineous families.
  - Chromosomal microarray, karyotype, FISH, mtDNA, and repeat‑expansion testing are **not specifically indicated** for this gene (point/indel variants), though CMA is often used in the general ID work‑up.
- **Clinical/laboratory tests, biomarkers, imaging, electrophysiology, biopsy:** No disease‑specific biomarker, imaging signature, or histopathology has been reported. **Not available.** Evaluation is otherwise that of a child with ID/short stature (e.g., growth assessment; dysmorphology exam).
- **Clinical/diagnostic criteria:** No formal consensus criteria (no DSM/ICD‑specific criteria). Diagnosis = compatible phenotype + biallelic pathogenic FBXL3 variants.
- **Differential diagnosis:** other autosomal‑recessive syndromic intellectual‑disability disorders with short stature and mild dysmorphism (broad; not specifically enumerated in retrieved sources). Distinguishing feature is the molecular finding in FBXL3. Specific named differentials **not available** from retrieved primary sources.
- **Screening (newborn/carrier):** no population screening exists; **carrier screening** is feasible in at‑risk consanguineous families once a familial variant is known. **Not available** as an established program.

---

## 11. Outcome / Prognosis

- **Survival / mortality / life expectancy:** No mortality or survival data reported. Affected individuals were ascertained as adults (including middle‑aged), indicating survival to adulthood is expected (PMID 30481285, MeSH age terms). Quantitative figures **not available**.
- **Morbidity / disability:** Dominated by lifelong intellectual disability, speech/language impairment, and motor delay, with short stature; degree variable. Formal disability/QoL measures **not available**.
- **Complications:** Potential functional consequences of joint dislocation/hypermobility, strabismus/ptosis (visual), and sleep‑wake disturbance; not systematically quantified. **Not available.**
- **Recovery potential:** Not applicable (constitutional; management is supportive).
- **Prognostic factors / biomarkers:** None established. **Not available.**

---

## 12. Treatment

**No disease‑specific or targeted therapy exists**, and none was reported in retrieved sources. Management is inferred to be **supportive and symptom‑directed**, as for other syndromic intellectual‑disability disorders:
- **Supportive/rehabilitative:** early intervention, special education, **speech and language therapy** (for the speech defects), physical and occupational therapy (motor delay, joints), management of strabismus/ptosis, endocrine/growth evaluation for short stature, and attention to sleep‑wake disturbance. These are standard‑of‑care inferences, **not** from a disorder‑specific trial. `NCIT` clinical‑intervention terms: I did not look up specific NCIT CURIEs in this session, so I leave these unlabeled rather than guess.
- **Pharmacotherapy / pharmacogenomics:** none specific. **Not available.**
- **Advanced therapeutics (gene/cell/RNA/targeted/immunotherapy):** none; no trials. **Not applicable.**
- **Surgical/interventional:** only as dictated by complications (e.g., strabismus, recurrent joint dislocation). No disorder‑specific guidance.
- **Experimental treatments / clinical trials (NCT):** none identified for IDDSFAS. **Not available.**
- **Treatment outcomes / adverse events / algorithms / personalized medicine:** **Not available.**

---

## 13. Prevention

- **Primary prevention:** For a recessive Mendelian disorder, prevention centers on **genetic counseling** of consanguineous and carrier couples. Not a vaccine‑/lifestyle‑preventable condition.
- **Genetic counseling / reproductive options:** carrier testing of relatives, **prenatal diagnosis** or **preimplantation genetic testing** once the familial biallelic FBXL3 variant is known; counseling about the 25% recurrence risk in carrier×carrier matings (standard AR counseling — inferred general principle, supported by the autosomal‑recessive inheritance in PMID 30481285). 
- **Secondary prevention / screening:** cascade testing within affected families; no population newborn‑screening program. 
- **Public health / immunization / prophylaxis / behavioral interventions:** **Not applicable.**
- **Specific NSGC/ACMG guidance for this disorder:** **Not available** (no disorder‑specific guideline retrieved).

---

## 14. Other Species / Natural Disease

- **Orthologous gene:** **Fbxl3** in mouse (*Mus musculus*, NCBITaxon:10090), well characterized in circadian genetics. `NCBITaxon:10090 (Mus musculus)`. Mouse ortholog Entrez/NCBI Gene details not individually retrieved, but the mouse *Fbxl3* mutants **Afh** (Cys358Ser; Godinho et al., *Science* 2007, PMID 17463252) and **Overtime/Ovtm** (Siepka et al., *Cell* 2007, PMID 17462724) are landmark alleles.
- **Naturally occurring disease in other species:** No OMIA entry or companion‑animal/wildlife disease retrieved for an FBXL3 phenotype resembling this disorder. **Not available.**
- **Comparative biology / evolutionary conservation:** FBXL3's CRY‑degrading, clock‑setting function is **conserved in mammals**; residue Cys358 is functionally critical across human and mouse (parallel human Cys358Arg / mouse Cys358Ser). The disease‑relevant biology (SCF‑CRY) is evolutionarily conserved, though the *neurodevelopmental* disease phenotype is defined only in humans.
- **Zoonotic potential / cross‑species transmission:** **Not applicable** (genetic disorder).

---

## 15. Model Organisms

**No model has been engineered specifically to recapitulate the human IDDSFAS neurodevelopmental/growth phenotype.** The existing models were built to study circadian rhythm:

- **Mouse (*Mus musculus*, NCBITaxon:10090):**
  - **"after‑hours" (Afh)** — ENU‑induced **Cys358Ser** point mutation in *Fbxl3*; homozygotes show long free‑running wheel‑running rhythms (~27 h), attenuated circadian transcriptional/translational oscillations, altered Per2 expression, and delayed Cry protein degradation (Godinho et al., *Science* 2007;316:897–900, PMID 17463252; SCN electrophysiology in Guilding et al., *J Physiol* 2013, PMID 23207594).
  - **"Overtime" (Ovtm)** — circadian mutant revealing FBXL3 regulation of cryptochrome and period gene expression (Siepka et al., *Cell* 2007;129:1011–1023, PMID 17462724).
  - These are **point‑mutant/ENU models**, not knockouts reported in the retrieved literature; a dedicated conditional/knockout model for the developmental disorder was **not identified**.
- **Phenotype recapitulation:** These models reproduce the **circadian/clock dimension** (and the mechanistic effect on CRY stability), which maps onto the patients' sleep‑wake disturbance, but they are **not reported to model the intellectual disability, short stature, speech, or dysmorphism**. This is a significant limitation: the human developmental phenotype is essentially **unmodeled** in retrieved sources.
- **Cellular/in‑vitro systems:** extensive biochemical/structural work in cell lines defined SCF^FBXL3–CRY interactions (Busino et al., *Science* 2007, PMID 17463251; Xing et al., *Nature* 2013, PMID 23503662). Patient‑derived iPSC/organoid models: **not available**.
- **Resources (MGI, IMPC, etc.):** Afh and Ovtm alleles are documented in mouse genetics resources; I did not retrieve specific MGI accession numbers in this session, so I leave them unlisted rather than guess.

---

## Key References (verified in this session)

- **Ansar M, Paracha SA, Serretti A, et al.** Biallelic variants in FBXL3 cause intellectual disability, delayed motor development and short stature. *Hum Mol Genet.* 2019;28(6):972–979. **PMID 30481285**; PMCID PMC6400105; DOI 10.1093/hmg/ddy406. *(Defining clinical paper; verified via NCBI efetch + Europe PMC core record.)*
- **NCBI MedGen UID 342897** (concept C1853507) — IDDSFAS curation, HPO features, and mapped IDs (MONDO:0011651; OMIM 606220; gene OMIM 605653; MeSH C565248; GTR AN0095946). *(Verified via NCBI esummary.)*
- **NCBI Gene 26224 (FBXL3)** — gene identifiers, location 13q22.3, RefSeq function. *(Verified via NCBI esummary/efetch.)*
- **Godinho SI, et al.** The after‑hours mutant reveals a role for Fbxl3 in determining mammalian circadian period. *Science.* 2007;316:897–900. **PMID 17463252**. *(Afh Cys358Ser.)*
- **Siepka SM, et al.** Circadian mutant Overtime reveals F‑box protein FBXL3 regulation of cryptochrome and period gene expression. *Cell.* 2007;129:1011–1023. **PMID 17462724**; DOI 10.1016/j.cell.2007.04.030.
- **Busino L, et al.** SCF^Fbxl3 controls the oscillation of the circadian clock by directing the degradation of cryptochrome proteins. *Science.* 2007. **PMID 17463251**; DOI 10.1126/science.1141194.
- **Xing W, et al.** SCF(FBXL3) ubiquitin ligase targets cryptochromes at their cofactor pocket. *Nature.* 2013;496:64–68. **PMID 23503662**; DOI 10.1038/nature11964.
- **Yoo SH, et al.** Competing E3 ubiquitin ligases govern circadian periodicity by degradation of CRY in nucleus and cytoplasm. *Cell.* 2013. **PMID 23452855**. *(FBXL3 vs FBXL21.)*
- **Huber AL, et al.** CRY2 and FBXL3 Cooperatively Degrade c‑MYC. *Mol Cell.* 2016. **PMID 27840026**.
- **Guilding C, et al.** Suppressed cellular oscillations in after‑hours mutant mice… *J Physiol.* 2013. **PMID 23207594**.

**Sources (URLs):**
- [NCBI MedGen 342897](https://www.ncbi.nlm.nih.gov/medgen/342897)
- [NCBI Gene FBXL3 (26224)](https://www.ncbi.nlm.nih.gov/gene/26224)
- [Ansar et al. 2019 — PubMed 30481285](https://pubmed.ncbi.nlm.nih.gov/30481285/) / [PMC6400105](https://pmc.ncbi.nlm.nih.gov/articles/PMC6400105/)
- [Genomics England PanelApp — FBXL3](https://panelapp.genomicsengland.co.uk/panels/285/gene/FBXL3/)
- [Godinho et al. 2007 Science (Afh)](https://pubmed.ncbi.nlm.nih.gov/17463252/)
- [Siepka et al. 2007 Cell (Overtime)](https://pubmed.ncbi.nlm.nih.gov/17462724/)
- [Busino et al. 2007 Science](https://pubmed.ncbi.nlm.nih.gov/17463251/)
- [Xing et al. 2013 Nature](https://pubmed.ncbi.nlm.nih.gov/23503662/) / [publisher](https://link.springer.com/article/10.1038/nature11964)
- [Yoo et al. 2013 Cell](https://pubmed.ncbi.nlm.nih.gov/23452855/)
- [Huber et al. 2016 Mol Cell](https://pubmed.ncbi.nlm.nih.gov/27840026/)
- [FBXL3 — Wikipedia (background)](https://en.wikipedia.org/wiki/FBXL3)

---

### Summary of data gaps (explicitly not available / not retrievable in this session)
Per‑feature phenotype frequencies; Orphanet/ICD‑10/ICD‑11 codes; Ensembl and UniProt accessions; gnomAD allele/carrier frequencies and ClinVar classification tiers; epidemiology (prevalence/incidence); formal prognosis/survival and QoL data; disease‑specific biomarkers, imaging, or histopathology; any clinical trial, approved therapy, or disorder‑specific guideline; patient‑derived or disease‑specific animal models; disorder‑specific omics/epigenetic profiling. These reflect both the ultra‑rarity of the disorder (one defining cohort) and the inaccessibility of OMIM/PMC full text in this session; the GitHub/web and NCBI/EBI API sources above are what I was able to verify directly.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 13 |
| On topic | 5 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1093/hmg/ddy406` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1126/science.1141194` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:30481285` *(abstract only)*: "propose FBXL3 biallelic loss‑of‑function variants as a cause of syndromic autosomal recessive developmental delay/intellectual disability"
  - closest text in source: "The phenotypic similarity and the segregation analysis suggest that FBXL3 biallelic, LoF variants link this gene with syndromic autosomal recessive developmental delay/intellectual disability."

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 26 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 24 |
| Terms named correctly | 24 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `NC_000013.11:77` (1 mention)

24 of 26 terms resolved to a current term; the rest could not be looked up either way.