---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-23T01:51:47.199381'
end_time: '2026-12-23T02:01:30.450712'
duration_seconds: 583.25
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: OTUD5-Related Multiple Congenital Anomalies and Neurodevelopmental
    Syndrome
  mondo_id: MONDO:0025351
  category: Mendelian
  causal_genes: OTUD5
  omim_id: OMIM:301056
  synonyms: multiple congenital anomalies-neurodevelopmental syndrome, X-linked, X-linked
    recessive; Linked syndrome; MCAND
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
  web_search_requests: 8
  num_turns: 28
  total_cost_usd: 2.1427263600000006
  session_id: 476c16f6-686c-4199-84e8-39ab400f0174
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 265
  retrieval_calls: 264
  assistant_text_blocks: 3
citation_count: 35
reference_validation:
  total_references: 21
  verified: 17
  not_found: 1
  unverifiable: 3
  confabulation_rate: 0.056
  quotes_checked: 8
  quotes_valid: 8
  relevance_assessed: 17
  on_topic: 8
  unresolved_references:
  - DOI:10.1111/cge.13873
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 114
  verified: 112
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 98
  labels_matching: 98
  not_configured: 1
  not_configured_terms:
  - MGI:1859615
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** OTUD5-Related Multiple Congenital Anomalies and Neurodevelopmental Syndrome
- **MONDO ID:** MONDO:0025351 (if available)
- **Causal gene(s):** OTUD5
- **OMIM:** OMIM:301056
- **Synonyms:** multiple congenital anomalies-neurodevelopmental syndrome, X-linked, X-linked recessive; Linked syndrome; MCAND
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **OTUD5-Related Multiple Congenital Anomalies and Neurodevelopmental Syndrome** covering all of the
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

All 82 OTUD5 PubMed articles are listed below. The esearch result reports a total count of 82 and returned all 82 PMIDs, so the PubMed fallback was not needed.

**Sources read:**
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmax=200&retmode=json&term=OTUD5
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id=<all 82 PMIDs>

The esummary response was too long for one read, so I read it in three parts. Rows 1–18 and 62–82 are from verbatim page text. Rows 19–37 are verbatim where shown, and the 39276913 title is cut off in the source. Rows 38–61 come from a model-extracted summary of the page, so their years, journals and titles are less certain than the rest. Per the source-quoting limit, titles are capped at 125 characters, and longer ones are cut with "…". The full title for any PMID is at https://pubmed.ncbi.nlm.nih.gov/<PMID>/.

| # | PMID | Year | Journal | Title |
|---|---|---|---|---|
| 1 | 43205816 | 2026 | Cancer Lett | "OTUD5 acts as a molecular brake restricting RAS-ERK signaling and NSCLC progression." |
| 2 | 42888217 | 2026 | Exp Mol Med | "Cardiomyocyte-enriched OTUD5 alleviates pathological myocardial hypertrophy by deubiquitinating STAT3 and modulating…" |
| 3 | 42774718 | 2026 | Med J Armed Forces India | "DNA methylation profiling in diabetic nephropathy: A pilot study." |
| 4 | 42627060 | 2026 | Mol Med Rep | "Deubiquitinating enzymes in kidney diseases: Molecular mechanisms, pathological roles and therapeutic opportunities (Review)." |
| 5 | 42595111 | 2026 | J Biol Chem | "OTUD5 maintains STAT1/2 stability and promotes IFNγ-driven intestinal inflammation." |
| 6 | 42437953 | 2026 | Clin Transl Med | "Cardiomyocyte-enriched OTUD5 alleviates septic cardiomyopathy by promoting NLRP3 deubiquitination and…" |
| 7 | 42413687 | 2026 | J Mol Cell Cardiol | "The Deubiquitinase OTUD5 regulates cardiac hypertrophy by stabilizing TNF receptor associated factor 2." |
| 8 | 42385430 | 2026 | Phytomedicine | "Bushen Huoxue Decoction alleviates osteoporosis by promoting the osteogenic differentiation of BMSCs by…" |
| 9 | 42333513 | 2026 | Cell Cycle | "OTUD5 promotes AML progression by stabilizing SLC7A11 to suppress ferroptosis." |
| 10 | 42262137 | 2026 | mBio | "Opposing roles of deubiquitinases in the regulation of IRF7 transcriptional activity." |
| 11 | 42232518 | 2026 | Front Genet | "Comparative DCMS analysis reveals a novel breed-specific X-linked selection signature in Changthangi sheep." |
| 12 | 42185242 | 2026 | Cell Death Dis | "OTUD5-TIF1γ-SMAD3/4 positive feedback loop inhibits TGF-β-induced EMT and metastasis in NSCLC." |
| 13 | 42171907 | 2026 | Mol Biol Rep | "Deubiquitinases at the crossroads of ferroptosis and cancer therapy: mechanisms and therapeutic potential." |
| 14 | 42009663 | 2026 | Nat Commun | "Disruption of the SAGA CORE triggers collateral degradation of KAT2A." |
| 15 | 41937022 | 2026 | Int J Biol Macromol | "Grouper deubiquitinating enzyme ovarian tumor domain-containing protein 5 (OTUD5) stabilizes stimulator of…" |
| 16 | 41851816 | 2026 | Stem Cell Res Ther | "A novel OTUD5 variant disrupts neural progenitor cell homeostasis: mechanistic insights from HEK293T cell-based analyses." |
| 17 | 41838201 | 2026 | Neurogenetics | "OTUD5-related rare X-linked multiple congenital anomalies and neurodevelopmental syndrome: clinical…" |
| 18 | 41689797 | 2026 | Cell Rep | "Proteasome activity maintains cell-type-specific gene expression." |
| 19 | 41687749 | 2026 | Free Radic Biol Med | "Saquinavir induces pyroptosis through the OTUD5-JAK1-GSDME axis in hepatocellular carcinoma." |
| 20 | 41650163 | 2026 | PLoS One | "A multifaceted analysis of OTUD5 integrated MAVS in innate immunity of Primary Biliary Cholangitis." |
| 21 | 41497110 | 2026 | Ann Med Surg (Lond) | "Toward precision correction of OTUD5-mediated deubiquitylation defect in LINKED syndrome: a gene-editing…" |
| 22 | 41324862 | 2026 | Mol Cell Biochem | "Deubiquitinase OTUD5 facilitates stiffness-induced hepatic stellate cell activation by stabilizing YAP." |
| 23 | 41225566 | 2025 | BMC Med Genomics | "Epigenetic profiles of response to transcranial magnetic stimulation in treatment resistant depression." |
| 24 | 41155222 | 2025 | Int J Mol Sci | "Roles of Deubiquitinases OTUD3 and OTUD5 in Inflammatory Bowel Diseases." |
| 25 | 41115073 | 2025 | Autophagy | "Entrectinib binds to HMGB1 and activates cardiomyocyte autophagy by inhibiting OTUD5-MTORC1 signaling to…" |
| 26 | 41076333 | 2026 | Nutr Metab Cardiovasc Dis | "Overexpression of OTUD5 in IPSCs-derived extracellular vesicles promotes angiogenesis after myocardial…" |
| 27 | 41050073 | 2025 | Oncol Res | "Deubiquitinating Enzyme OTUDs: Focus on Cancers and Antiviral Response." |
| 28 | 40663270 | 2025 | Mol Neurobiol | "Ubiquitination in the Nervous System: From Molecular Mechanisms to Disease Implications." |
| 29 | 40513425 | 2025 | Tissue Cell | "OTUD5 enhances activation of multiple cell death pathways and hyperoxia-induced lung injury by stabilizing…" |
| 30 | 40156957 | 2025 | Redox Biol | "Extracellular vesicle-packaged GBP2 from macrophages aggravates sepsis-induced acute lung injury by…" |
| 31 | 40128189 | 2025 | Nat Commun | "Combinatorial ubiquitin code degrades deubiquitylation-protected substrates." |
| 32 | 40070026 | 2025 | Clin Transl Med | "p53 inhibits OTUD5 transcription to promote GPX4 degradation and induce ferroptosis in gastric cancer." |
| 33 | 39994679 | 2025 | J Neuroinflammation | "THBS1 in macrophage-derived exosomes exacerbates cerebral ischemia-reperfusion injury by inducing…" |
| 34 | 39721018 | 2025 | Adv Sci (Weinh) | "OTUD5 Protects Dopaminergic Neurons by Promoting the Degradation of α-Synuclein in Parkinson's Disease Model." |
| 35 | 39420004 | 2024 | Nat Commun | "OTUD5 promotes end-joining of deprotected telomeres by promoting ATM-dependent phosphorylation of KAP1(S824)." |
| 36 | 39293571 | 2024 | Eur J Pharmacol | "Dapagliflozin suppressed gastric cancer growth via regulating OTUD5 mediated YAP1 deubiquitination." |
| 37 | 39276913 | 2024 | Cancer Lett | "The deubiquitinase OTUD5 stabilizes SLC7A11 to promote progression and reduce paclitaxel sensitivity in…" |
| 38 | 38937512 | 2024 | Nat Commun | "Podocyte OTUD5 alleviates diabetic kidney disease through deubiquitinating TAK1 and reducing podocyte…" |
| 39 | 38658981 | 2024 | Biol Direct | "OTUD5 promotes the growth of hepatocellular carcinoma by deubiquitinating and stabilizing SLC38A1." |
| 40 | 38605168 | 2024 | Cell Death Differ | "OTUD5 promotes the inflammatory immune response by enhancing MyD88 oligomerization and Myddosome formation." |
| 41 | 38558058 | 2024 | Carcinogenesis | "CacyBP promotes the development of lung adenocarcinoma by regulating OTUD5." |
| 42 | 38364946 | 2024 | Int J Radiat Oncol Biol Phys | "USP11 Exacerbates Radiation-Induced Pneumonitis by Activating Endothelial Cell Inflammatory Response via…" |
| 43 | 38110369 | 2023 | Nat Commun | "Autophagy of OTUD5 destabilizes GPX4 to confer ferroptosis-dependent kidney injury." |
| 44 | 38037881 | 2024 | Mol Genet Genomic Med | "A novel missense variant in OTUD5 causes X-linked multiple congenital anomalies-neurodevelopmental syndrome." |
| 45 | 38036082 | 2024 | Cell Mol Gastroenterol Hepatol | "Hepatocyte Deubiquitinating Enzyme OTUD5 Deficiency is a Key Aggravator for Metabolic Dysfunction-Associated…" |
| 46 | 37897511 | 2023 | Cell Mol Life Sci | "Deubiquitinase OTUD5 promotes hepatitis B virus replication by removing K48-linked ubiquitination of HBV…" |
| 47 | 37713620 | 2023 | Nucleic Acids Res | "OTUD5 limits replication fork instability by organizing chromatin remodelers." |
| 48 | 37552043 | 2023 | Adv Sci (Weinh) | "Deubiquitinase OTUD5 as a Novel Protector against 4-HNE-Triggered Ferroptosis in Myocardial Ischemia/Reperfusion…" |
| 49 | 37523412 | 2023 | PLoS Pathog | "The transcriptome of HTLV-1-infected primary cells following reactivation reveals changes to host gene…" |
| 50 | 37190070 | 2023 | Cells | "The Regulation and Double-Edged Roles of the Deubiquitinase OTUD5." |
| 51 | 37127324 | 2023 | J Rheumatol | "Argonaute, Vault, and Ribosomal Proteins Targeted by Autoantibodies in Systemic Lupus Erythematosus." |
| 52 | 36879111 | 2023 | Eur J Hum Genet | "Skewed X-chromosome inactivation in unsolved neurodevelopmental disease cases can guide re-evaluation for…" |
| 53 | 36085200 | 2022 | Cell Death Dis | "Deubiquitinase OTUD5 modulates mTORC1 signaling to promote bladder cancer progression." |
| 54 | 35913115 | 2022 | eLife | "Hypoxia-induced proteasomal degradation of DBC1 by SIAH2 in breast cancer progression." |
| 55 | 35765958 | 2022 | Bosn J Basic Med Sci | "Mechanism of OTUD5 in non-small cell lung cancer cell proliferation, invasion, and migration." |
| 56 | 34992238 | 2022 | Mol Psychiatry | "Epigenome-wide meta-analysis of PTSD symptom severity in three military cohorts implicates DNA methylation…" |
| 57 | 34232309 | 2022 | J Crohns Colitis | "The Deubiquitinating Enzyme OTUD5 Sustains Inflammatory Cytokine Response in Inflammatory Bowel Disease." |
| 58 | 33748114 | 2021 | Front Cell Dev Biol | "OTUD5 Variants Associated With X-Linked Intellectual Disability and Congenital Malformation." |
| 59 | 33675743 | 2021 | Gastroenterology | "X Chromosome Contribution to the Genetic Architecture of Primary Biliary Cholangitis." |
| 60 | 33587979 | 2021 | Cancer Lett | "OTUD5-mediated deubiquitination of YAP in macrophage promotes M2 phenotype polarization and favors…" |
| 61 | 33523931 | 2021 | Sci Adv | "Linkage-specific deubiquitylation by OTUD5 defines an embryonic pathway intolerant to genomic variation." |
| 62 | 33417762 | 2021 | Biochemistry | "Conformational Dynamics of Deubiquitinase A and Functional Implications." |
| 63 | 33131077 | 2021 | Clin Genet | "An X-linked syndrome with severe neurodevelopmental delay, hydrocephalus, and early lethality caused by…" |
| 64 | 33110214 | 2021 | Cell Death Differ | "Deubiquitinase OTUD5 is a positive regulator of mTORC1 and mTORC2 signaling pathways." |
| 65 | 32879469 | 2021 | Cell Mol Immunol | "OTUD5 promotes innate antiviral and antitumor immunity through deubiquitinating and stabilizing STING." |
| 66 | 32826889 | 2020 | Nat Commun | "OTUD5 cooperates with TRIM25 in transcriptional regulation and tumor progression via deubiquitination activity." |
| 67 | 32655987 | 2020 | PeerJ | "Analysis of deubiquitinase OTUD5 as a biomarker and therapeutic target for cervical cancer by…" |
| 68 | 32248621 | 2020 | Chem Biol Drug Des | "OTU deubiquitinase 5 inhibits the progression of non-small cell lung cancer via regulating p53 and PDCD5." |
| 69 | 32071088 | 2020 | J Biol Chem | "Modulation of conformational equilibrium by phosphorylation underlies the activation of deubiquitinase A." |
| 70 | 31075090 | 2019 | Med Sci Monit | "Effect of Deubiquitinase Ovarian Tumor Domain-Containing Protein 5 (OTUD5) on Radiosensitivity of Cervical…" |
| 71 | 30980112 | 2019 | Cell Mol Life Sci | "The deubiquitinase OTUD5 regulates Ku80 stability and non-homologous end joining." |
| 72 | 30508113 | 2019 | Nucleic Acids Res | "The OTUD5-UBR5 complex regulates FACT-mediated transcription at damaged chromatin." |
| 73 | 29511557 | 2018 | United European Gastroenterol J | "Bach2 repression mediates Th17 cell induced inflammation and associates with clinical features of advanced…" |
| 74 | 29049012 | 2017 | OMICS | "Transcriptome Profiling Uncovers Potential Common Mechanisms in Fetal Trisomies 18 and 21." |
| 75 | 26775586 | 2016 | Biochim Biophys Acta | "Cellular functions of programmed cell death 5." |
| 76 | 25499082 | 2015 | Cancer Lett | "Deubiquitinase OTUD5 mediates the sequential activation of PDCD5 and p53 in response to genotoxic stress." |
| 77 | 25470037 | 2015 | Nature | "Deubiquitinase DUBA is a post-translational brake on interleukin-17 production in T cells." |
| 78 | 24143256 | 2013 | PLoS One | "OTUD5 regulates p53 stability by deubiquitinating p53." |
| 79 | 22245969 | 2012 | Nat Struct Mol Biol | "Phosphorylation-dependent activity of the deubiquitinase DUBA." |
| 80 | 20560428 | 2010 | Seikagaku | "[Cellular functions of the deubiquitylating enzyme family]." (Japanese-language article) |
| 81 | 18703349 | 2008 | Cytokine | "Negative regulation of cytoplasmic RNA-mediated antiviral signaling." |
| 82 | 17991829 | 2007 | Science | "DUBA: a deubiquitinase that regulates type I interferon production." |

The two queries returned 85 hits (query 1) and 25 hits (query 2). I could not produce a complete list for query 1, and several requested papers are not in either result set. Details are below.

**Completeness**
- **Query 1** (`TITLE_ABS:OTUD5`, hitCount 85): the page was truncated. I read about 47 records verbatim. The remaining records were available only as a model-extracted summary, which I could not verify, and I could not reach the rest of the 85. The summary also contained off-topic and possibly mismatched entries, so I have not included those.
- **Query 2** (hitCount 25): I accounted for all 25 records. For about 17 of them I read the record directly. For the rest, the fields come from a model-extracted summary (marked "summary"). I did not read the abstracts of most records in the table.

**Query 2: all 25 records (`resultType=core`)**

| PMID | First author | Year | Journal | Title (abbreviated) | Source |
|---|---|---|---|---|---|
| 42437953 | Jiang Y | 2026 | Clin Transl Med | OTUD5 alleviates septic cardiomyopathy via NLRP3 deubiquitination | verbatim |
| 41851816 | Xu N | 2026 | Stem Cell Res Ther | A novel OTUD5 variant disrupts neural progenitor cell homeostasis | verbatim |
| 41838201 | Eroğlu A | 2026 | Neurogenetics | OTUD5-related X-linked MCAND: clinical findings and review | verbatim |
| 42413687 | Zhao W | 2026 | J Mol Cell Cardiol | OTUD5 regulates cardiac hypertrophy by stabilizing TRAF2 | verbatim |
| 33131077 | Tripolszki K | 2021 | Clin Genet | X-linked syndrome with neurodevelopmental delay, hydrocephalus, early lethality | verbatim |
| 33748114 | Saida K | 2021 | Front Cell Dev Biol | OTUD5 variants with X-linked intellectual disability and congenital malformation | verbatim |
| 34232309 | Dinallo V | 2022 | J Crohns Colitis | OTUD5 sustains inflammatory cytokine response in IBD | verbatim |
| 32879469 | Guo Y | 2021 | Cell Mol Immunol | OTUD5 promotes antiviral and antitumor immunity by stabilizing STING | verbatim |
| 38037881 | Tian W | 2024 | Mol Genet Genomic Med | A novel missense variant in OTUD5 causes XL-MCAND | summary |
| 42385430 | Chen X | 2026 | Phytomedicine | Bushen Huoxue Decoction and the OTUD5/PDCD5/p53 pathway | summary |
| 41497110 | Amjad A | 2026 | Ann Med Surg (Lond) | Precision correction of OTUD5 defect in LINKED syndrome (letter) | summary |
| 38937512 | Zhao Y | 2024 | Nat Commun | Podocyte OTUD5 alleviates diabetic kidney disease via TAK1 | summary |
| 39721018 | Song X | 2025 | Adv Sci | OTUD5 protects dopaminergic neurons in a Parkinson's model | summary |
| 40156957 | Li Z | 2025 | Redox Biol | EV-packaged GBP2 aggravates sepsis-induced lung injury | summary |
| 39994679 | Liu C | 2025 | J Neuroinflammation | THBS1 in macrophage exosomes exacerbates cerebral I/R injury | summary |
| 38036082 | Dai J | 2024 | Cell Mol Gastroenterol Hepatol | OTUD5 deficiency aggravates MASH | summary |
| 38364946 | Tang Y | 2024 | Int J Radiat Oncol Biol Phys | USP11 exacerbates radiation pneumonitis via OTUD5-STING | summary |
| 38605168 | Liu Y | 2024 | Cell Death Differ | OTUD5 promotes MyD88 oligomerization and Myddosome formation | summary |
| 35913115 | Liu Q | 2022 | eLife | Hypoxia-induced proteasomal degradation of DBC1 by SIAH2 | summary |
| 33523931 | Beck DB | 2021 | Sci Adv | Linkage-specific deubiquitylation by OTUD5 defines an embryonic pathway | summary |
| 36879111 | Giovenino C | 2023 | Eur J Hum Genet | Skewed X-chromosome inactivation in unsolved NDD cases | summary |
| 29511557 | Sasikala M | 2018 | United Eur Gastroenterol J | Bach2 repression mediates Th17 inflammation in chronic pancreatitis | summary (unrelated to OTUD5 biology) |
| PPR441075 | Liu Q | 2022 | bioRxiv (preprint) | DBC1 ubiquitination by SIAH2 and OTUD5 | summary |
| PPR567455 | Brusco A | 2022 | Research Square (preprint) | Skewed X-chromosome inactivation in NDD cases | summary |
| PPR110010 | Beck DB | 2020 | bioRxiv (preprint) | Regulation of human development by ubiquitin chain editing | summary |

**Query 1: records read verbatim (partial list, not complete)**

These are the query 1 records I read directly. Titles are abbreviated. PMIDs are as returned.

- 43205816, Li R, 2026, Cancer Lett: OTUD5 and RAS-ERK signaling in NSCLC
- 42888217, Ye B, 2026, Exp Mol Med: cardiomyocyte OTUD5 and STAT3 in myocardial hypertrophy
- 42595111, Guan H, 2026, J Biol Chem: OTUD5 maintains STAT1/2 stability in intestinal inflammation
- 42333513, Chen X, 2026, Cell Cycle: OTUD5 stabilizes SLC7A11 in AML
- 42185242, Wang Y, 2026, Cell Death Dis: OTUD5-TIF1γ-SMAD3/4 loop in NSCLC
- 41324862, Jia S, 2026, Mol Cell Biochem: OTUD5 and YAP in hepatic stellate cells
- 41650163, Chen R, 2026, PLoS One: OTUD5 and MAVS in primary biliary cholangitis
- 42262137, Fan S, 2026, mBio: deubiquitinases and IRF7
- 41076333, Lu D, 2025, Nutr Metab Cardiovasc Dis: OTUD5 EVs and endothelial ferroptosis
- 41155222, Watanabe T, 2025, Int J Mol Sci: OTUD3 and OTUD5 in IBD (review)
- 40513425, Gu X, 2025, Tissue Cell: OTUD5 and TRAF4 in hyperoxic lung injury
- 41937022, Wu S, 2026, Int J Biol Macromol: grouper OTUD5 stabilizes STING (fish, not zebrafish)
- 40070026, Zhang J, 2025, Clin Transl Med: p53 represses OTUD5 and promotes GPX4 degradation in gastric cancer
- 41687749, Yao L, 2026, Free Radic Biol Med: saquinavir and OTUD5-JAK1-GSDME pyroptosis
- 40128189, Morita M, 2025, Nat Commun: combinatorial ubiquitin code (OTUD5 substrates)
- 38658981, Yang Y, 2024, Biol Direct: OTUD5 and SLC38A1 in HCC
- 39276913, Liu X, 2024, Cancer Lett: OTUD5 and SLC7A11 in TNBC
- 39420004, Lam SY, 2024, Nat Commun: OTUD5 and KAP1 phosphorylation at telomeres
- 38558058, Bai M, 2024, Carcinogenesis: CacyBP and OTUD5 in lung adenocarcinoma
- 38037881, Tian W, 2024, Mol Genet Genomic Med: novel OTUD5 missense variant (XL-MCAND)
- 37897511, Lou B, 2023, Cell Mol Life Sci: OTUD5 and HBV replication
- 37713620, de Vivo A, 2023, Nucleic Acids Res: OTUD5 limits replication fork instability
- 38110369, Chu LK, 2023, Nat Commun: autophagy of OTUD5 destabilizes GPX4, kidney injury
- 40156957 and 39994679 (listed above)
- 37552043, Liu L, 2023, Adv Sci: OTUD5 protects against 4-HNE ferroptosis in myocardial I/R
- 37190070, Fu L, 2023, Cells: regulation and roles of OTUD5 (review)
- 39293571, Ren K, 2024, Eur J Hum Genet?—no; Eur J Pharmacol: dapagliflozin, OTUD5 and YAP1 in gastric cancer
- 42627060, Li Q, 2026, Mol Med Rep: DUBs in kidney disease (review)
- 41497110 (listed above), 42385430 (listed above)
- Off-topic or unclear fit: 42232518 (sheep selection signature), 42774718 (diabetic nephropathy methylation), 42009663 (SAGA/KAT2A), 41689797 (proteasome and gene expression)

Query 1 also returned about 32 further records (with PMIDs such as 22245969, 25499082, 30980112, 30508113, 33110214, 32826889, 24143256) only in the model-extracted summary. I have not listed them as verified.

**Requested topics**

- **Human disease cases.** Eroğlu 2026 (41838201) reports a premature male with a hemizygous p.Arg399Trp variant who died at 1.5 years. The abstract says: "Despite supportive management, the patient died at 1.5 years of age due to pneumonia complicated by sepsis." Tripolszki 2021 (33131077) describes 13 males in one three-generation family with a p.Glu200Lys variant. Its abstract opens: "We describe an X-linked syndrome in 13 male patients from a single family with three generations affected." Saida 2021 (33748114) reports three males with missense variants, one of which is novel (p.Asn293Ile). Its abstract says: "the adult brothers with the novel missense OTUD5 variant have lived into their forties." Xu 2026 (41851816) reports a p.Val233Met variant in two NDD patients; the variant reduced GSK3β-directed deubiquitination. Tian 2024 (38037881) and the Amjad 2026 letter (41497110) were not read in full.
- **DUBA/TRAF3 type I IFN (Kayagaki 2007).** Not found in either result set.
- **Phosphorylation structure (Huang 2012).** Summary only: 22245969, "Phosphorylation-dependent activity of the deubiquitinase DUBA," Nat Struct Mol Biol, 2012. Abstract not read.
- **UBR5/RORγt/IL-17 Th17 (Rutz 2015).** Not found. The Sasikala 2018 Bach2 Th17 paper (29511557) is unrelated.
- **TRIM25 mTORC1 (Cho/Kim).** Summary only: Cho JH 2021 (33110214) and Li F 2020 (32826889). Abstracts not read.
- **STING.** Guo 2021 (32879469), verbatim: "the deubiquitinase OTUD5 interacts with STING, cleaves its K48-linked polyubiquitin chains." The paper shows that OTUD5 deletion speeds STING turnover and impairs type I IFN signaling.
- **SPT16/FACT DNA damage (de Vivo).** de Vivo 2023 (37713620): title only, abstract not read. de Vivo 2019 (30508113) appears in the summary only.
- **Ku80.** Li F 2019 (30980112), summary only.
- **PDCD5/p53.** Park 2015 (25499082) and Luo 2013 (24143256), summary only. Bushen Huoxue (42385430) is in the title list only.
- **GPX4/ferroptosis kidney.** Chu LK 2023 (38110369), title only: "Autophagy of OTUD5 destabilizes GPX4 to confer ferroptosis-dependent kidney injury." Abstract not read.
- **BTR.** I could not identify what BTR refers to. No record I read contains the term. Please clarify.
- **Mouse, zebrafish or Drosophila models.** Mouse models are described in 42437953 (cardiomyocyte-specific OTUD5 knockout, LPS and CLP sepsis), 42413687 (TAC and cardiomyocyte TRAF2 knockdown), and 32879469 (Lyz2-Cre and CD11-Cre Otud5 fl/Y mice, HSV-1 and melanoma). 38036082 (hepatocyte OTUD5 deficiency, MASH) is in the summary only. I found no zebrafish or Drosophila model.

**Sources**
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:OTUD5&format=json&resultType=lite&pageSize=200
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(OTUD5%20AND%20(neurodevelopmental%20OR%20syndrome%20OR%20mice%20OR%20zebrafish%20OR%20knockout%20OR%20variant))&format=json&resultType=core&pageSize=60 (read at offsets 0 and 139760)

I've finished gathering sources (PubMed, Europe PMC, ClinVar, Monarch and OLS) and am now writing the report.

---

# OTUD5-Related Multiple Congenital Anomalies and Neurodevelopmental Syndrome (MCAND / LINKED syndrome)

**Causal gene: OTUD5.** This report covers the X-linked recessive disorder MONDO:0025351 (multiple congenital anomalies-neurodevelopmental syndrome, X-linked), OMIM 301056. It is caused by hemizygous germline variants in *OTUD5* (HGNC:25402, Xp11.23), which encodes a deubiquitinase.

**Scope and access limits**
- I read these largely or fully: Beck 2021 (main text only), Saida 2021, Tian 2024, Xu 2026.
- I read only the abstracts of Tripolszki 2021, Eroğlu 2026 and Giovenino 2023.
- OMIM, Orphanet, gnomAD and ClinicalTrials.gov could not be opened. Data from them are quoted second-hand or marked as missing.
- "Derived" marks my own calculation or inference.

**Key points**
- About 30 affected males are published. Severity ranges from death in utero to survival into the late 40s.
- Core features are global developmental delay, CNS anomalies, hypotonia, short stature, dysmorphism, and cardiac and genitourinary malformations.
- The best-supported mechanism is loss of OTUD5's K48-linked deubiquitination. Chromatin regulators are then degraded and neuroectodermal differentiation fails.
- No disease-specific treatment was found.

---

## 1. Disease Information

**Overview.** In 2021 Beck et al. wrote: "we identify 10 patients with multiple congenital anomalies caused by hemizygous variants in OTUD5" ([PMID:33523931](https://pubmed.ncbi.nlm.nih.gov/33523931/)). They named the disorder LINKED: LINKage-specific deubiquitylation deficiency-induced Embryonic Defects. Tripolszki et al. independently described "an X-linked syndrome in 13 male patients from a single family with three generations affected" ([PMID:33131077](https://pubmed.ncbi.nlm.nih.gov/33131077/)).

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0025351 (multiple congenital anomalies-neurodevelopmental syndrome, X-linked) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0025351) |
| OMIM phenotype | 301056 (equivalent to the MONDO term) | same |
| MedGen / UMLS | 1788942 / C5542341 | same |
| OMIM gene | 300713 | [NCBI Gene 55593](https://www.ncbi.nlm.nih.gov/gene/55593) |
| Orphanet | No disease-specific code confirmed. UniProt cross-references the generic code 528084, "Non-specific syndromic intellectual disability" | [UniProt Q96G74 via EBI](https://www.ebi.ac.uk/proteins/api/proteins/Q96G74) |
| ICD-10/11, MeSH | None retrieved | – |

**Synonyms.** MCAND; Linked syndrome; "multiple congenital anomalies-neurodevelopmental syndrome, X-linked, X-linked recessive" ([OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0025351)).

**Evidence base.** Data come from individual case reports and small family series, plus databases that aggregate them. I found no registry or natural history study.

---

## 2. Etiology

**Causal factor.** The cause is monogenic: hemizygous *OTUD5* variants, nearly all missense. Of the 10 variants known before Tian et al., only one was an in-frame deletion ([PMID:38037881](https://pubmed.ncbi.nlm.nih.gov/38037881/)).

**Genetic risk factors**
- Male sex and a carrier mother. In pooled cases, 20/24 (83.33%) were maternally inherited and 4/24 were de novo ([PMID:38037881](https://pubmed.ncbi.nlm.nih.gov/38037881/)).
- Maternal mosaicism, documented in one family ([PMID:33748114](https://pubmed.ncbi.nlm.nih.gov/33748114/)).

**Protective factors.** Heterozygous females are generally unaffected. Skewed X-inactivation was seen in tested carriers and is the proposed explanation ([PMID:33523931](https://pubmed.ncbi.nlm.nih.gov/33523931/)). No protective alleles are reported.

**Environmental factors and gene–environment interactions.** None were found. Infection affects outcome (Section 11) but is not a cause.

---

## 3. Phenotypes

Onset is congenital: affected males present prenatally or neonatally ([PMID:33131077](https://pubmed.ncbi.nlm.nih.gov/33131077/)).

### 3a. Pooled frequencies

The first count column is from Saida et al. 2021, Table 2, which pools 26 patients from three reports ([PMID:33748114](https://pubmed.ncbi.nlm.nih.gov/33748114/)). The second is the HPO annotation of the Beck cohort ([Monarch](https://monarchinitiative.org/MONDO:0025351), sourced to PMID:33523931). The two overlap and must not be added together.

| Phenotype | HPO term | Pooled (Saida) | Beck cohort (HPO) |
|---|---|---|---|
| Global developmental delay | HP:0001263 (Global developmental delay) | 24/24 (100%) | 10/10 |
| Intellectual disability | HP:0001249 (Intellectual disability) | – | 7/7 |
| CNS anomaly | HP:0002060 (Abnormal cerebral morphology) | 18/19 (95%) | – |
| Ventriculomegaly | HP:0002119 (Ventriculomegaly) | – | 8/10 |
| Short stature | HP:0004322 (Short stature) | 18/20 (90%) | 7/10 |
| Hypotonia | HP:0001252 (Hypotonia) | 20/23 (87%) | 7/9 |
| Distinctive face | HP:0001999 (Abnormal facial shape) | 13/15 (87%) | – |
| Feeding difficulty | HP:0011968 (Feeding difficulties) | 19/23 (83%) | 4/10 (in infancy) |
| Intrauterine growth restriction | HP:0001511 (Fetal growth restriction) | 12/16 (75%) | 8/10 |
| Congenital cardiac anomaly | HP:0001627 (Abnormal heart morphology) | 16/25 (64%) | – |
| Hypospadias | HP:0000047 (Hypospadias) | 12/19 (63%) | 5/10 |
| Seizure/epilepsy | HP:0001250 (Seizure) | 10/21 (48%) | 2/10 |
| Cryptorchidism | HP:0000028 (Cryptorchidism) | 8/19 (42%) | see note |
| Microcephaly | HP:0000252 (Microcephaly) | 5/16 (31%) | 5/10 |
| Hirsutism | HP:0001007 (Hirsutism) | 5/25 (20%; printed as 16%) | see note |
| Polydactyly | HP:0100259 (Postaxial polydactyly) | 4/26 (15%) | 4/10 (foot), 3/10 (hand) |

**Notes on conflicting counts**
- Beck's own Table 1 gives hirsutism in 6/10, more than Saida's pooled 5/25 for all cohorts.
- Beck's Table 1 lists seizures nowhere. Saida credits that cohort with 4/7, while HPO gives 2/10.
- HPO lists cryptorchidism as 5/20 and hirsutism as 8/20. A denominator of 20 exceeds the 10-patient cohort, so these look like annotation artefacts.

**Later pooled review (27 patients; [PMID:38037881](https://pubmed.ncbi.nlm.nih.gov/38037881/)).** Global developmental delay 25/25; congenital heart disease 13/24 (54.17%); genitourinary abnormality 26/27 (96.30%); skeletal abnormality 8/27 (29.63%); unusual facies 16/19 (84.21%). The genitourinary figure is hard to reconcile with Saida's statement that the two Asn293Ile brothers had no genitourinary anomalies.

### 3b. Additional features in the Beck cohort

All counts are HPO annotations of PMID:33523931 ([Monarch](https://monarchinitiative.org/MONDO:0025351)).

- **Brain:** HP:0002079 (Hypoplasia of the corpus callosum) 3/10; HP:0001274 (Agenesis of corpus callosum) 2/10; HP:0001321 (Cerebellar hypoplasia) 1/10; HP:0100702 (Arachnoid cyst) 1/10.
- **Craniofacial:** HP:0011800 (Midface retrusion) 6/10; HP:0000316 (Hypertelorism) 5/10; HP:0000278 (Retrognathia) 4/9; HP:0000369 (Low-set ears) 4/7; HP:0000358 (Posteriorly rotated ears) 3/7; HP:0001363 (Craniosynostosis) 3/10; HP:0000668 (Hypodontia) 3/10.
- **Cardiac:** HP:0001629 (Ventricular septal defect) 6/10; HP:0001642 (Pulmonic stenosis), HP:0004935 (Pulmonary artery atresia) and HP:0001719 (Double outlet right ventricle), each 2/10.
- **Genitourinary:** HP:0000054 (Micropenis) 5/10; HP:0000126 (Hydronephrosis) 1/10; HP:0000076 (Vesicoureteral reflux) 1/10.
- **Skeletal and limb:** HP:0003316 (Butterfly vertebrae) 3/10; HP:0002804 (Arthrogryposis multiplex congenita) 1/10; HP:0001762 (Talipes equinovarus) 1/10.
- **Prenatal:** HP:0001561 (Polyhydramnios) 5/9; HP:0001518 (Small for gestational age) 7/9.
- **Sensory and behavioural:** HP:0000365 (Hearing impairment) 2/10; HP:0000639 (Nystagmus) 2/10; HP:0000729 (Autistic behavior) 2/10.
- **Laboratory:** each 2/10: HP:0001873 (Thrombocytopenia), HP:0001882 (Decreased total leukocyte count), HP:0003236 (Elevated circulating creatine kinase activity), HP:0002910 (Elevated circulating hepatic transaminase concentration).

### 3c. Features from other reports

- **Hydrocephalus:** HP:0000238 (Hydrocephalus) is a headline feature of the Glu200Lys family ([PMID:33131077](https://pubmed.ncbi.nlm.nih.gov/33131077/)).
- **Refractory epilepsy:** two adult brothers had generalized seizures despite drugs, with HP:0030048 (Colpocephaly) or a thin corpus callosum ([PMID:33748114](https://pubmed.ncbi.nlm.nih.gov/33748114/)).
- **Heart and endocrine:** one child had HP:0001636 (Tetralogy of Fallot), HP:0002020 (Gastroesophageal reflux) and growth hormone deficiency ([PMID:33748114](https://pubmed.ncbi.nlm.nih.gov/33748114/)).
- **Sensorineural hearing loss:** one infant had bilateral HP:0000407 (Sensorineural hearing impairment), HP:0032807 (Neonatal seizure) and HP:0010557 (Overlapping fingers). The authors say hearing loss may be an under-recognized feature that needs validation ([PMID:41838201](https://pubmed.ncbi.nlm.nih.gov/41838201/)).
- **Mild end of the spectrum:** a 9-year-old with Ser435Arg had clinically diagnosed autism, mild cerebral palsy and hydronephrosis. His Wechsler scores were 77 and 80, and he attended a conventional school with help ([PMID:38037881](https://pubmed.ncbi.nlm.nih.gov/38037881/)).
- **Severe cognitive impairment:** two brothers with Val233Met had IQ below 40 and loss of speech ([PMID:41851816](https://pubmed.ncbi.nlm.nih.gov/41851816/)).

**Severity and progression.** Severity varies widely, HP:0003812 (Phenotypic variability). Malformations are static. No longitudinal data show whether the neurological disease progresses.

**Quality of life.** I found no EQ-5D, SF-36 or similar data. Function ranges from never walking to supported mainstream schooling ([PMID:33748114](https://pubmed.ncbi.nlm.nih.gov/33748114/); [PMID:38037881](https://pubmed.ncbi.nlm.nih.gov/38037881/)).

---

## 4. Genetic and Molecular Information

**Gene and protein.** OTUD5 (alias DUBA): HGNC:25402, NCBI Gene 55593, ENSG00000068308, UniProt Q96G74. The protein has 571 amino acids, with an OTU domain at residues 213–341, active-site Cys224 and His334, and nuclear localization. MANE Select is NM_001136157.2. Crystal structures are 3PFY, 3TMO and 3TMP ([UniProt via EBI](https://www.ebi.ac.uk/proteins/api/proteins/Q96G74)).

> **Curation warning: two numbering systems.** Papers mostly use NM_017602 (571 aa), while ClinVar uses NM_001136157.2. Beyond the N-terminal part, the second runs 5 residues and 15 nucleotides lower. So Gly494Ser = Gly489Ser and Leu352Pro = Leu347Pro. By the same offset, the "Arg399Trp" of Eroğlu et al. is the known Arg404Trp, not a new variant (derived).

### Published variants (NM_017602 numbering)

| cDNA | Protein | Origin | Outcome or notes | PMID |
|---|---|---|---|---|
| c.482_490del | p.161_164del | Maternal | Alive at 5 y | 33523931 |
| c.598G>A | p.Glu200Lys | Maternal | 13 males; mostly infantile death | 33131077 |
| c.697G>A | p.Val233Met | Maternal | 2 brothers; severe ID | 41851816 |
| c.766G>A | p.Asp256Asn | De novo | Alive at 4 y | 33523931 |
| c.820C>T | p.Arg274Trp | Maternal | Alive at 14 y; partly mislocalized to cytoplasm | 33523931 |
| c.878A>T | p.Asn293Ile | Unknown | Brothers alive at 47 and 49 y; rated VUS by InterVar | 33748114 |
| c.1055T>C | p.Leu352Pro | De novo | Died at 1 y; K48-selective defect | 33523931 |
| c.1210C>T | p.Arg404Trp | Maternal; one mother mosaic | Recurrent: three families (derived); one death at 1.5 y | 33523931, 33748114, 41838201 |
| c.1305T>A | p.Ser435Arg | De novo | Mild; likely pathogenic | 38037881 |
| c.1480G>A | p.Gly494Ser | Maternal | Three affected brothers: one died in utero, two at 1 and 4 mo | 33523931 |
| c.1558C>T | p.Arg520Trp | De novo | Alive at 13 y | 33523931 |

Two points on this table:
- Tian's review table lists the Leu352Pro patient as alive at 1 year. Beck, the primary source, reports death at that age.
- Giovenino et al. found a further *OTUD5* variant in a family with skewed X-inactivation, but its details are not in the abstract ([PMID:36879111](https://pubmed.ncbi.nlm.nih.gov/36879111/)).

**ClinVar.** [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/?term=OTUD5%5Bgene%5D) holds 343 records overlapping the gene. My search found five single-gene pathogenic entries:
- c.1477C>T (p.Gln493Ter), VCV 1174501
- c.1195C>T (p.Arg399Trp), 996326
- c.1040T>C (p.Leu347Pro), 996324
- c.1465G>A (p.Gly489Ser), 996323
- c.598G>A (p.Glu200Lys), 996322

Only the Gly489Ser entry had assertion criteria provided. There were 78 single-gene VUS. My likely-pathogenic query failed, so that class is not counted.

**Population frequency and constraint.** Beck reported the cohort variants as absent from gnomAD. Constraint is strong: pLI = 1, loss-of-function o/e = 0, missense Z = 3.99, missense o/e = 0.21 ([PMID:33523931](https://pubmed.ncbi.nlm.nih.gov/33523931/)).

**Origin.** Disease variants are germline. Somatic *OTUD5* changes are studied separately in cancer. One cancer-associated missense change in the ubiquitin-interacting motif abolishes FACT binding ([PMID:30508113](https://pubmed.ncbi.nlm.nih.gov/30508113/)).

**Functional consequences**
- **Partial loss of function is the leading model.** Beck described an "inverse correlation between residual biochemical activity and phenotype severity" ([PMID:33523931](https://pubmed.ncbi.nlm.nih.gov/33523931/)).
- **Gly494Ser** sits at a 5′ splice site and causes intron retention, with reduced mRNA and protein in patient fibroblasts (same source).
- **Leu352Pro** "specifically impaired cleavage of K48- but not K63-ubiquitin chains" (same source).
- **Val233Met** lowers enzyme activity without changing OTUD5 protein level. Its authors state that gain-of-function or dominant-negative effects are not excluded ([PMID:41851816](https://pubmed.ncbi.nlm.nih.gov/41851816/)).

**Genotype–phenotype.** Gly494Ser and Leu352Pro are the most severe alleles ([PMID:33523931](https://pubmed.ncbi.nlm.nih.gov/33523931/)). Asn293Ile appears milder ([PMID:33748114](https://pubmed.ncbi.nlm.nih.gov/33748114/)). Prediction is unreliable, because the Glu200Lys family ranges from infant death to adult survival ([PMID:38037881](https://pubmed.ncbi.nlm.nih.gov/38037881/)).

**Modifier genes, disease methylation signature, recurrent chromosomal abnormality.** None were found. ClinVar's gene-wide "pathogenic" count (160) greatly exceeds the five single-gene entries. The remainder are presumably multigene copy-number variants (derived), and should not be read as evidence for this disorder.

---

## 5. Environmental Information

No environmental, lifestyle or infectious cause was found. Infections are complications, not triggers. Fatal pneumonia and sepsis recur across reports ([PMID:33131077](https://pubmed.ncbi.nlm.nih.gov/33131077/); [PMID:41838201](https://pubmed.ncbi.nlm.nih.gov/41838201/)).

---

## 6. Mechanism and Pathophysiology

### Ordered causal chain

1. **Hemizygous *OTUD5* variant** leads to reduced OTUD5 activity, amount or nuclear localization. *Demonstrated in vitro and in patient cells; mechanism differs by allele.*
2. **Reduced OTUD5 function** results in impaired removal of K48-linked ubiquitin chains from substrates. *Demonstrated.*
3. This branches:
   - **Branch A (best supported).** Excess K48 ubiquitin **leads to** proteasomal degradation of ARID1A/B, HDAC2 and HCF1 during differentiation. *Demonstrated in human embryonic stem cells (hESCs).*
   - **Branch B (single study).** Excess K48 ubiquitin **leads to** faster GSK3β degradation. *Demonstrated in HEK293T cells and patient-derived neural progenitors.*
   - **Branch C (hypothesis).** Altered innate immune signalling **may lead to** infection susceptibility. *Not demonstrated in patients.*
4. **A: loss of chromatin regulators** results in less accessible neuroectodermal enhancers and lower *PAX6* and *SEMA3A* expression. *Demonstrated.*
5. **A: reduced enhancer activation** leads to defective neural and neural crest differentiation. *Demonstrated in hESCs and patient iPSCs.*
   **B: loss of GSK3β** results in more proliferation and fewer neurons. *Association shown in patient cells; the causal link is partly inferred.*
6. **Defective neural precursors** lead to brain malformation, developmental delay and seizures. *Inferred.*
   **Defective neural crest** leads to craniofacial and some cardiac malformations. *Inferred.*
7. **Genitourinary, limb and growth defects** follow by an unknown route. *No direct evidence found.*

### Evidence for Branch A ([PMID:33523931](https://pubmed.ncbi.nlm.nih.gov/33523931/); human cells, in vitro)

- **Core claim:** "OTUD5 controls neuroectodermal differentiation through cleaving K48-linked ubiquitin chains".
- **Purpose:** this acts "to counteract degradation of select chromatin regulators (e.g., ARID1A/B, histone deacetylase 2, and HCF1)".
- **Differentiation defect:** neural conversion of patient iPSCs or OTUD5-depleted hESCs lost the neural crest markers SOX10 and SNAIL2, lowered PAX6 and raised FOXG1. Pluripotency markers were unchanged.
- **Rescue:** wild-type OTUD5 rescued the defect. Catalytically dead C224S, K48-deficient L352P and a C-terminal deletion that cannot bind chromatin regulators did not.
- **Proteomics:** about 40 candidate substrates were found, with chromatin remodelers the most enriched class.
- **ATAC-seq:** 2,181 regions lost accessibility by day 3 of conversion, more than half of them enhancers. They were enriched for OTX2 and SOX-family motifs.
- **Specificity:** the K63 substrates TRIM25 and TRAF3 were dispensable for this phenotype.

### Evidence for Branch B ([PMID:41851816](https://pubmed.ncbi.nlm.nih.gov/41851816/), 2026)

- The abstract states that "wild-type OTUD5 stabilized GSK3β by removing K48-linked ubiquitin chains". The Val233Met variant shortened GSK3β half-life by 40%.
- Patient-derived neural progenitors showed a 1.8-fold increase in Ki67+ cells, release of G1 arrest and a 60% reduction in Tuj+ neurons, relative to controls.
- **Limits:** the study used two brothers from one family, and most mechanistic work was done in HEK293T cells. I found no β-catenin experiments in the results text, so a Wnt effect is untested. The paper also contradicts itself on inheritance (maternal versus de novo) and CADD score (32.7 versus 28.7).

### Evidence for Branch C and wider OTUD5 biology

These findings are not from patients. The direction of effect depends on cell type.

| Pathway | Finding | PMID |
|---|---|---|
| Type I interferon | OTUD5 removes K63 chains from TRAF3 and dampens interferon | 17991829 |
| STING | Myeloid *Otud5* deletion raised susceptibility to HSV-1 and sped melanoma growth | 32879469 |
| MyD88 | OTUD5 promotes Myddosome formation; deficient mice were *less* susceptible to experimental sepsis | 38605168 |
| IL-17 | T cell OTUD5 loss raised IL-17 output, acting through UBR5 and RORγt | 25470037 |
| mTORC1/2 | OTUD5 stabilizes βTrCP1, promoting DEPTOR degradation | 33110214 |
| DNA repair | OTUD5 stabilizes Ku80 and supports non-homologous end joining | 30980112 |
| Replication | OTUD5 assembles FACT, HDAC1 and HDAC2 at replication forks | 37713620 |

The MyD88 result argues against simply assuming that OTUD5 loss causes sepsis. Hypotonia, feeding problems and severe disability are equally plausible contributors to fatal pneumonia (derived).

**Activation.** OTUD5 activity requires phosphorylation at a single residue, Ser177 ([PMID:22245969](https://pubmed.ncbi.nlm.nih.gov/22245969/)). Activating phosphorylation was unchanged in the tested patient variants ([PMID:33523931](https://pubmed.ncbi.nlm.nih.gov/33523931/)).

**Not found:** patient metabolomics, lipidomics, single-cell, spatial or methylation studies.

**Ontology terms**
- *GO process:* GO:0071108 (protein K48-linked deubiquitination); GO:0070536 (protein K63-linked deubiquitination); GO:0043161 (proteasome-mediated ubiquitin-dependent protein catabolic process); GO:0006338 (chromatin remodeling); GO:0014033 (neural crest cell differentiation); GO:0061351 (neural precursor cell proliferation); GO:0007399 (nervous system development); GO:0032480 (negative regulation of type I interferon production)
- *GO function:* GO:0004843 (cysteine-type deubiquitinase activity)
- *Cell types:* CL:0011020 (neural progenitor cell); CL:0011012 (neural crest cell); CL:0000133 (neurectodermal cell); CL:0000540 (neuron)

---

## 7. Anatomical Structures Affected

| Level | Structures | Basis |
|---|---|---|
| Primary organ | UBERON:0000955 (brain), including UBERON:0002336 (corpus callosum) and UBERON:0002285 (telencephalic ventricle) | CNS anomaly in 18/19 (PMID:33748114) |
| Craniofacial | UBERON:0001456 (face); UBERON:0003129 (skull) | 8/10 (PMID:33523931) |
| Cardiovascular | UBERON:0000948 (heart) | 16/25 (PMID:33748114) |
| Genitourinary | UBERON:0004176 (external genitalia); UBERON:0002113 (kidney) | Hypospadias 12/19; renal anomaly 6/19 (PMID:33748114) |
| Limb | UBERON:0002101 (limb) | Polydactyly 4/26 (PMID:33748114) |
| Embryonic tissue | UBERON:0002346 (neuroectoderm); UBERON:0002342 (neural crest) | Cell models (PMID:33523931) |
| Subcellular | GO:0005634 (nucleus); GO:0000785 (chromatin) | PMID:33523931 |

**Secondary involvement.** The lungs are affected through pneumonia.

**Laterality.** No consistent pattern is reported. Hearing loss and cryptorchidism were bilateral in one infant ([PMID:41838201](https://pubmed.ncbi.nlm.nih.gov/41838201/)).

---

## 8. Temporal Development

- **Onset:** prenatal or neonatal, with growth restriction and ventriculomegaly as early signs ([PMID:33131077](https://pubmed.ncbi.nlm.nih.gov/33131077/)).
- **Course:** chronic and lifelong. No formal stages exist. Early infancy carries the greatest risk of death in severe families.
- **Milestones:** variable. One boy walked at 20 months ([PMID:38037881](https://pubmed.ncbi.nlm.nih.gov/38037881/)), while one adult never walked ([PMID:33748114](https://pubmed.ncbi.nlm.nih.gov/33748114/)).
- **Remission:** not described.
- **Critical period:** early embryonic neural differentiation (inferred). OTUD5 loss mattered more in differentiating than in self-renewing stem cells ([PMID:33523931](https://pubmed.ncbi.nlm.nih.gov/33523931/)).

---

## 9. Inheritance and Population

**Epidemiology.** Prevalence and incidence are unknown. In 2026 Eroğlu et al. wrote that "fewer than 30 cases have been reported worldwide" ([PMID:41838201](https://pubmed.ncbi.nlm.nih.gov/41838201/)). My count is about 30: 27 in Tian's review, two in Xu, one in Eroğlu, plus the Giovenino family (derived).

| Feature | Finding |
|---|---|
| Inheritance | HP:0001419 (X-linked recessive inheritance) |
| Sex | All published detailed cases are male |
| Penetrance | Appears complete in hemizygous males; not formally estimated |
| Expressivity | Highly variable, even within one family (PMID:38037881) |
| Carrier females | Asymptomatic (PMID:33131077). Saida cites that study for 100% inactivation of the maternally inherited X in four carriers (PMID:33748114) |
| Mosaicism | One mosaic mother reported (PMID:33748114) |
| Anticipation, founder effect, carrier frequency | No evidence or data found |
| Consanguinity | Parents of the Asn293Ile brothers were second cousins (PMID:33748114). This is not a mechanism for X-linked disease |

**Geography.** Reports include families from China and Türkiye. Numbers are too small to infer any population enrichment.

---

## 10. Diagnostics

**Genetic testing is the definitive test.** Exome or genome sequencing found the variants in the published families, for example [PMID:33131077](https://pubmed.ncbi.nlm.nih.gov/33131077/) (genome) and [PMID:41838201](https://pubmed.ncbi.nlm.nih.gov/41838201/) (exome). No disorder-specific guideline was found, so the approach below is a synthesis:

1. **First line:** trio NCIT:C101295 (Whole Exome Sequencing) or NCIT:C101294 (Whole Genome Sequencing).
2. **Chromosomal microarray** in parallel, to exclude copy-number causes of multiple anomalies.
3. **Segregation testing** in the mother and maternal relatives, with possible mosaicism in mind.
4. **X-inactivation study** in the mother. Re-analysis of exomes in families with skewed inactivation solved 7 of 28, one through *OTUD5* ([PMID:36879111](https://pubmed.ncbi.nlm.nih.gov/36879111/)).
5. **RNA analysis** for variants near splice sites, since Gly494Ser looks like a missense change but disrupts splicing.

Mitochondrial DNA, repeat-expansion, FISH and karyotype testing have no specific role here.

**Baseline clinical evaluation** (inferred from the phenotype)
- NCIT:C16809 (Magnetic Resonance Imaging) of the brain
- NCIT:C16525 (Echocardiography Test)
- Renal ultrasound and genital examination
- Hearing and eye assessment
- EEG if seizures are suspected
- Blood count, transaminases and creatine kinase
- Growth and endocrine review

**Biomarkers and biopsy.** No validated circulating biomarker, pathognomonic histology or formal clinical criteria were found.

**Differential diagnosis**

| Condition | Why considered | Distinguishing point |
|---|---|---|
| MONDO:0015452 (Coffin-Siris syndrome) | Overlap stated by Beck et al.; shares ARID1A/B biology | Molecular testing |
| MONDO:0016033 (Cornelia de Lange syndrome) | Overlap stated by Beck et al. | Molecular testing |
| MONDO:0017140 (L1 syndrome) | X-linked hydrocephalus in males (my suggestion) | Molecular testing |
| MONDO:0010035 (Smith-Lemli-Opitz syndrome) | Polydactyly with genital anomalies (my suggestion) | Sterol analysis and molecular testing |
| MONDO:0008965 (CHARGE syndrome) | Heart, ear and genital anomalies (my suggestion) | Molecular testing |

Rows marked "my suggestion" are clinical reasoning, not claims from retrieved papers.

**Screening.** No newborn screening programme was found. Cascade testing of maternal relatives is the practical option.

---

## 11. Outcome and Prognosis

**Mortality**
- Pooled mortality was 16/26 (62%). By report it was 4/10 in Beck, 12/13 in Tripolszki and 0/3 in Saida ([PMID:33748114](https://pubmed.ncbi.nlm.nih.gov/33748114/)).
- One severe family contributes 12 of the 16 deaths, so 62% should not be quoted as a general risk. Outside that family it was 4/13 (31%, derived).
- No survival curves or life-expectancy estimates exist.

**Causes of death.** In the largest family, "The disease is typically fatal during infancy, mainly due to sepsis (pneumonias)" ([PMID:33131077](https://pubmed.ncbi.nlm.nih.gov/33131077/)). A Turkish infant also died at 1.5 years of pneumonia complicated by sepsis ([PMID:41838201](https://pubmed.ncbi.nlm.nih.gov/41838201/)). Relevant terms are HP:0002090 (Pneumonia) and HP:0100806 (Sepsis).

**Long survival.** "the adult brothers with the novel missense OTUD5 variant have lived into their forties" ([PMID:33748114](https://pubmed.ncbi.nlm.nih.gov/33748114/)).

**Complications.** Refractory epilepsy, feeding difficulty, infection, and consequences of cardiac or renal malformation.

**Prognostic factors.** The specific variant is the best available guide, though a weak one. Lower residual enzyme activity tracks with worse disease ([PMID:33523931](https://pubmed.ncbi.nlm.nih.gov/33523931/)). There are no validated prognostic biomarkers.

---

## 12. Treatment

**No disease-specific therapy was found, and care is supportive.** No trials, treatment response rates or guidelines were retrieved. ClinicalTrials.gov was inaccessible, so absence of trials is unconfirmed.

| Intervention | NCIT term | Evidence in this disorder |
|---|---|---|
| Supportive care | NCIT:C15747 (Supportive Care) | Used; the infant still died (PMID:41838201) |
| Antiseizure drugs | NCIT:C264 (Anticonvulsant Agent) | Two brothers remained refractory (PMID:33748114) |
| Cardiac surgery | NCIT:C157806 (Cardiac Surgery) | Tetralogy of Fallot repaired at 7 months; alive at 2 y (PMID:33748114) |
| Renal surgery | – | Performed at 4 months in one child (PMID:38037881) |
| Rehabilitation | NCIT:C15315 (Rehabilitation) | Used in one child (PMID:38037881) |
| Physical, occupational and speech therapy | NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy); NCIT:C159273 (Speech Language Therapy) | Inferred from phenotype |
| CSF shunting | NCIT:C168483 (Ventriculoperitoneal Shunt Placement) | Inferred, if hydrocephalus requires it |
| Feeding tube | NCIT:C52006 (Gastrostomy) | Inferred, if feeding is unsafe |
| Undescended testes | NCIT:C111066 (Orchiopexy) | Inferred |
| Hearing support | NCIT:C183182 (Hearing Aid) | Inferred |
| Prompt infection treatment | NCIT:C15620 (Antibiotic Therapy) | Inferred; close infection monitoring is advised (PMID:41838201) |

**Experimental approaches**
- **GSK3β-targeted therapy:** the authors say only that their iPSC model "provides a platform for testing GSK3β-targeted therapies in OTUD5-related NDDs" ([PMID:41851816](https://pubmed.ncbi.nlm.nih.gov/41851816/)). In that model GSK3β is *reduced*, so GSK3 inhibitors would be expected to worsen the defect (derived).
- **Gene editing:** NCIT:C15238 (Gene Therapy). A two-page item proposes precision correction for LINKED syndrome ([PMID:41497110](https://pubmed.ncbi.nlm.nih.gov/41497110/)). It has no abstract and appears to be commentary, so it is not efficacy evidence.
- **Biological caution:** the disorder begins in the embryo, so postnatal correction may not reverse malformations (inferred).

**Pharmacogenomics, cell therapy, RNA therapy, immunotherapy.** No disease-specific data found.

---

## 13. Prevention

- **Primary prevention:** none for the variant itself. Reproductive options depend on knowing the familial variant.
- **Genetic counselling:** NCIT:C15240 (Genetic Counseling). For a heterozygous mother, X-linked inheritance gives each son a 50% chance of being affected and each daughter a 50% chance of being a carrier. An apparently de novo case still carries some recurrence risk, because maternal mosaicism has been seen ([PMID:33748114](https://pubmed.ncbi.nlm.nih.gov/33748114/)).
- **Prenatal testing:** feasible. In one family testing of a later pregnancy was normal and a healthy child was born ([PMID:38037881](https://pubmed.ncbi.nlm.nih.gov/38037881/)). Preimplantation testing is feasible in principle, but no published case was found.
- **Prenatal warning signs:** growth restriction, ventriculomegaly, polyhydramnios, and cardiac or renal anomalies.
- **Secondary prevention:** "This case emphasizes the importance of early genetic testing in patients with complex congenital anomalies" ([PMID:41838201](https://pubmed.ncbi.nlm.nih.gov/41838201/)).
- **Tertiary prevention:** infection surveillance, safe feeding and seizure control (inferred apart from infection monitoring). No immunization or antibiotic prophylaxis guidance specific to this disorder was found.
- **Behavioural, environmental and public health measures:** not applicable.

---

## 14. Other Species and Natural Disease

No naturally occurring animal counterpart was found in the literature retrieved. OMIA was not queried. Zoonotic transmission does not apply.

| Species | Orthologue | NCBI Gene |
|---|---|---|
| NCBITaxon:9606 (Homo sapiens) | *OTUD5* | [55593](https://www.ncbi.nlm.nih.gov/gene/55593) |
| NCBITaxon:10090 (Mus musculus) | *Otud5* (X chromosome) | [54644](https://www.ncbi.nlm.nih.gov/gene/54644) |
| NCBITaxon:7955 (Danio rerio) | *otud5a*, *otud5b* | [555459](https://www.ncbi.nlm.nih.gov/gene/555459), [445146](https://www.ncbi.nlm.nih.gov/gene/445146) |
| Drosophila melanogaster | *Duba* (CG6091) | [39302](https://www.ncbi.nlm.nih.gov/gene/39302) |

**Conservation.** The role in mTOR signalling was also examined by knocking down fly *Duba* ([PMID:33110214](https://pubmed.ncbi.nlm.nih.gov/33110214/)). OTUD5 from the grouper, NCBITaxon:94232 (Epinephelus coioides), stabilizes STING ([PMID:41937022](https://pubmed.ncbi.nlm.nih.gov/41937022/)).

---

## 15. Model Organisms

### Models relevant to the syndrome

| Model | Result | Limitation | PMID |
|---|---|---|---|
| *Otud5* knockout mouse (CRISPR) | Lethal | No embryonic phenotype described in the main text | 33523931 |
| Gly494Ser and Leu352Pro knock-in mice | Lethal; heterozygous females seen at E12.5 but not live-born | More severe than in humans, where carrier females are healthy | 33523931 |
| Patient iPSCs (two affected brothers and carrier mother) | Defective neural conversion, neural crest marker loss | One family | 33523931 |
| OTUD5-depleted CL:0002322 (embryonic stem cell) lines | Reproduce the defect; allow rescue tests | Knockdown, 2-D culture | 33523931 |
| Val233Met iPSC neural progenitors with corrected isogenic controls | Excess proliferation, fewer neurons | Two brothers; lacks glia and tissue context | 41851816 |

**Phenotype recapitulation.** Beck et al. state that "CRISPR-mediated knockout of OTUD5 or knock-in of p.Gly494Ser or p.Leu352Pro patient alleles was lethal in mice". This confirms that the gene is essential in development. It also means no viable animal currently reproduces the postnatal syndrome. The loss of heterozygous female mice is unexplained.

### Conditional mouse models

These bypass embryonic lethality and inform tissue roles. They do not model the syndrome.

- **Myeloid (Lyz2-Cre or CD11-Cre):** weaker antiviral and antitumour immunity ([PMID:32879469](https://pubmed.ncbi.nlm.nih.gov/32879469/)).
- **Podocyte:** worse diabetic kidney disease ([PMID:38937512](https://pubmed.ncbi.nlm.nih.gov/38937512/)).
- **Hepatocyte:** worse steatosis, inflammation and fibrosis ([PMID:38036082](https://pubmed.ncbi.nlm.nih.gov/38036082/)).
- **Dopaminergic neuron:** worse α-synuclein pathology and dyskinesia ([PMID:39721018](https://pubmed.ncbi.nlm.nih.gov/39721018/)).

**Resources.** The mouse gene is MGI:1859615. IMPC lists several alleles but no phenotype records ([IMPC](https://www.ebi.ac.uk/mi/impc/solr/gene/select?q=marker_symbol:Otud5&wt=json)). I found no zebrafish or fly model of the disease variants.

---

## Evidence Confidence and Gaps

| Claim | Confidence | Reason |
|---|---|---|
| *OTUD5* causes the disorder | High | Multiple families, segregation, de novo variants, functional rescue |
| K48/chromatin mechanism | Moderate to high | Strong cell data with rescue, mainly from one group |
| GSK3β mechanism | Low to moderate | One study, one family, internal inconsistencies |
| Immune predisposition | Low | Hypothesis; mouse data point both ways |
| Phenotype frequencies | Moderate | Small numbers, one dominant family, conflicting counts |
| Treatment effect | Very low | Case-level observations only |

**Main gaps:** prevalence, natural history, immune work-up of patients, viable animal models, formal variant curation, and clinical guidelines.

---

## Principal References

1. Beck DB et al. *Sci Adv* 2021;7(4):eabe2116. [PMID:33523931](https://pubmed.ncbi.nlm.nih.gov/33523931/), [PMC7817106](https://pmc.ncbi.nlm.nih.gov/articles/PMC7817106/)
2. Tripolszki K et al. *Clin Genet* 2021. [PMID:33131077](https://pubmed.ncbi.nlm.nih.gov/33131077/), doi:10.1111/cge.13873 (abstract only)
3. Saida K et al. *Front Cell Dev Biol* 2021. [PMID:33748114](https://pubmed.ncbi.nlm.nih.gov/33748114/), [PMC7965969](https://pmc.ncbi.nlm.nih.gov/articles/PMC7965969/)
4. Giovenino C et al. *Eur J Hum Genet* 2023;31(11):1228–1236. [PMID:36879111](https://pubmed.ncbi.nlm.nih.gov/36879111/) (abstract only)
5. Tian W et al. *Mol Genet Genomic Med* 2024;12(1):e2325. [PMID:38037881](https://pubmed.ncbi.nlm.nih.gov/38037881/)
6. Eroğlu A et al. *Neurogenetics* 2026;27(1):23. [PMID:41838201](https://pubmed.ncbi.nlm.nih.gov/41838201/) (abstract only)
7. Xu N et al. *Stem Cell Res Ther* 2026;17:155. [PMID:41851816](https://pubmed.ncbi.nlm.nih.gov/41851816/), [PMC13112716](https://pmc.ncbi.nlm.nih.gov/articles/PMC13112716/)
8. Amjad A et al. *Ann Med Surg (Lond)* 2026. [PMID:41497110](https://pubmed.ncbi.nlm.nih.gov/41497110/) (citation record only)
9. Fu L et al. *Cells* 2023, review of OTUD5 biology. [PMID:37190070](https://pubmed.ncbi.nlm.nih.gov/37190070/) (abstract only)

Other PMIDs cited inline for general OTUD5 biology and conditional mouse models were read at abstract level only.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 3 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 17 |
| On topic | 8 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1111/cge.13873` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 114 |
| Resolved | 112 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 98 |
| Terms named correctly | 98 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:1859615` (1 mention)

112 of 114 terms resolved to a current term; the rest could not be looked up either way.