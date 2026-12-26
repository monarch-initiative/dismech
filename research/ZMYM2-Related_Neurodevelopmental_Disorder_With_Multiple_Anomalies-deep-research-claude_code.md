---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T02:29:28.831337'
end_time: '2026-12-26T02:35:42.239286'
duration_seconds: 373.41
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ZMYM2-Related Neurodevelopmental Disorder With Multiple Anomalies
  mondo_id: MONDO:0859190
  category: Genetic
  causal_genes: ZMYM2
  omim_id: OMIM:619522
  synonyms: not recorded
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
  web_search_requests: 13
  num_turns: 23
  total_cost_usd: 1.2843668849999998
  session_id: 93edf8a7-c8f5-4e10-8488-8ebd68f438f4
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 110
  retrieval_calls: 108
  assistant_text_blocks: 2
citation_count: 15
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 4
  relevance_assessed: 20
  on_topic: 12
  off_topic: 2
  off_topic_references:
  - PMID:18806873
  - PMC:PMC2532748
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 102
  verified: 99
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 85
  labels_matching: 85
  not_configured: 2
  not_configured_terms:
  - OMIM:619522
  - MGI:1923257
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ZMYM2-Related Neurodevelopmental Disorder With Multiple Anomalies
- **MONDO ID:** MONDO:0859190 (if available)
- **Causal gene(s):** ZMYM2
- **OMIM:** OMIM:619522
- **Synonyms:** not recorded
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ZMYM2-Related Neurodevelopmental Disorder With Multiple Anomalies** covering all of the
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

Still gathering sources: I'm checking PubMed IDs, ontology term IDs and the HPO annotations next.

# ZMYM2-related neurodevelopmental disorder with multiple anomalies (NECRC; OMIM:619522; MONDO:0859190): research report

**Scope.** This report covers the disease with the identifiers you gave, which is caused by heterozygous variants in **ZMYM2**. The gene is HGNC:12989 (ZMYM2), formerly called ZNF198, located at 13q12.11; its OMIM gene entry is 602221. OMIM calls the disease **"Neurodevelopmental-craniofacial syndrome with variable renal and cardiac abnormalities" (NECRC)**. A related X-linked gene, ZMYM3, and the somatic ZMYM2::FGFR1 leukaemia fusion are separate entities. They are mentioned only to set them apart from NECRC.

**How the evidence was gathered and its limits:**
- **Read directly:** the PMC full text of the founding paper (partly verbatim, partly a model summary); the HPO/JAX annotation API; EBI OLS4; the HGNC REST service; and three case reports.
- **Abstract-level only:** several sources (Europe PMC records) came only as summaries because of quoting limits. Direct quotes are therefore short.
- **Not accessible:** Orphanet blocked automated access, so no ORPHA number was retrieved. gnomAD and ClinVar counts were not retrieved reliably.
- **Ontology IDs:** every ontology ID below was looked up in this session through OLS4 or the HPO API.

---

## 1. Disease information

**Overview.** MedGen summarises the OMIM entry as follows: NECRC is "an autosomal dominant disorder characterized by dysmorphic craniofacial features associated with mild developmental delay, mildly impaired intellectual function"; about half of patients have "congenital anomalies of the kidney and urinary tract (CAKUT) and/or congenital cardiac defects" ([MedGen C5561984](https://ncbi.nlm.nih.gov/medgen/C5561984)).

The disorder was defined by Connaughton et al. 2020, *Am J Hum Genet* 107:727–742, "Mutations of the Transcriptional Corepressor ZMYM2 Cause Syndromic Urinary Tract Malformations" (PMID:32891193; DOI 10.1016/j.ajhg.2020.08.013; [PMC7536580](https://pmc.ncbi.nlm.nih.gov/articles/PMC7536580/)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0859190 (neurodevelopmental-craniofacial syndrome with variable renal and cardiac abnormalities). OLS4 lists the exact synonym "ZMYM2-related neurodevelopmental disorder with multiple anomalies". |
| OMIM (phenotype) | 619522 |
| OMIM (gene) | 602221 |
| MedGen | C5561984 |
| Orphanet | Not retrieved (site blocked automated access) |
| ICD-10 / ICD-11 / MeSH | No disease-specific code found. Generic codes would apply, e.g. ICD-10 Q87.8 (not verified in this session). |

**Synonyms:** NECRC; ZMYM2-related neurodevelopmental disorder with multiple anomalies; ZMYM2 deficiency (Pollini 2025); "syndromic CAKUT due to ZMYM2".

**Source of the data.** The evidence comes from aggregated case-level literature: about 19 patients from 15–16 families in the founding cohort, plus roughly 6 later individual case reports. HPO annotations are derived from PMID:32891193. There are no EHR or registry data.

## 2. Etiology

- **Cause.** The cause is heterozygous germline loss-of-function (LoF) variants in ZMYM2: nonsense, frameshift and canonical splice variants. Most arise de novo, and a minority are inherited from an affected parent (PMID:32891193). A 2.1-Mb de novo 13q12.11 deletion that includes ZMYM2 has also been reported with developmental delay (Der Kaloustian 2011, cited by Pollini 2025). That deletion included other genes too.
- **Genetic risk and modifiers.**
  - No modifier genes are known.
  - ZMYM2 is also one of 32 SCHEMA schizophrenia risk genes at FDR <5%. Singh et al. 2022 studied 24,248 cases and 97,322 controls (*Nature* 604:509–516, PMID:35396579). Huang et al. 2025 ([bioRxiv 10.1101/2025.02.18.638656](https://www.biorxiv.org/content/10.1101/2025.02.18.638656v1.full)) state that ZMYM2 is among the six SCHEMA genes "implicated in epigenetic regulation".
  - One NECRC patient had psychosis (HP:0000709, 1/19 in HPO).
- **Environmental risk factors, protective factors, gene–environment interactions:** none described. Not applicable to a monogenic developmental disorder on current evidence.

## 3. Phenotypes

The frequencies below are the HPO counts from PMID:32891193, with denominator n=19 (n=8 for male-only terms), retrieved from the [HPO API](https://ontology.jax.org/api/network/annotation/OMIM:619522).

- **Onset:** HP:0003593 (Infantile onset).
- **Severity:** mostly mild to moderate.
- **Course:** a static neurodevelopmental course, except for the progressive orthopaedic and neurological issues noted below.

**Neurodevelopmental and behavioural features**

| Feature | HPO term | Frequency |
|---|---|---|
| Global developmental delay | HP:0001263 (Global developmental delay) | 9/19 (most frequent feature) |
| Autistic behaviour | HP:0000729 (Autistic behavior) | 5/19 |
| Delayed speech and language | HP:0000750 (Delayed speech and language development) | 4/19 |
| ADHD | HP:0007018 (Attention deficit hyperactivity disorder) | 3/19 |
| Intellectual disability | HP:0001249 (Intellectual disability) | 2/19 |
| Mild intellectual disability | HP:0001256 (Mild intellectual disability) | 2/19 |
| Motor stereotypy | HP:0000733 (Motor stereotypy) | 2/19 |
| Seizures | HP:0001250 (Seizure) | 2/19 |
| Hypotonia | HP:0001252 (Hypotonia) | 3/19 |
| Microcephaly | HP:0000252 (Microcephaly) | 4/19 |
| Exaggerated startle | HP:0002267 (Exaggerated startle response) | 1/19 |
| Psychosis | HP:0000709 (Psychosis) | 1/19 |
| Tethered cord | HP:0002144 (Tethered cord) | 1/19 |

**Renal and urogenital features.** CAKUT was present in about half of patients (MedGen). The paper summary gives 7 of 14 families.

| Feature | HPO term | Frequency |
|---|---|---|
| Renal agenesis | HP:0000104 (Renal agenesis) | 2/19 |
| Pelvic kidney | HP:0000125 (Pelvic kidney) | 1/19 |
| Hydronephrosis | HP:0000126 (Hydronephrosis) | 1/19 |
| Ureteropelvic junction obstruction | HP:0000074 (Ureteropelvic junction obstruction) | 1/19 |
| Grade III vesicoureteral reflux | HP:0033737 (Grade III vesicoureteral reflux) | 1/19 |
| Hypospadias | HP:0000047 (Hypospadias) | 1/19 |
| Chordee | HP:0000041 (Chordee) | 1/19 |
| Urethral stricture | HP:0012227 (Urethral stricture) | 1/19 |
| Cryptorchidism | HP:0000028 (Cryptorchidism) | 1/8 males |
| Hydrocele | HP:0000034 (Hydrocele testis) | 1/8 males |
| Imperforate hymen with hematocolpos | HP:0030011 (Imperforate hymen); HP:0031923 (Hematocolpos) | 1/19 |
| Urinary incontinence or enuresis | HP:0000020 (Urinary incontinence); HP:0000805 (Enuresis) | 1/19 each |

There is no single HPO term for "CAKUT" (OLS4 found none). Use the specific terms above, or HP:0000076 (Vesicoureteral reflux) where it applies.

**Cardiac features**

| Feature | HPO term | Frequency |
|---|---|---|
| Atrial septal defect | HP:0001631 (Atrial septal defect) | 4/19 |
| Patent ductus arteriosus | HP:0001643 (Patent ductus arteriosus) | 2/19 |
| Ventricular septal defect | HP:0001629 (Ventricular septal defect) | 1/19 |
| Bicuspid aortic valve (one family, per the paper table) | HP:0001647 (Bicuspid aortic valve) | 1 family |

**Craniofacial features.** The overall picture is described by HP:0001999 (Abnormal facial shape).

| Feature | HPO term | Frequency |
|---|---|---|
| Epicanthus | HP:0000286 (Epicanthus) | 6/19 |
| Hypertelorism | HP:0000316 (Hypertelorism) | 3/19 |
| Microtia | HP:0008551 (Microtia) | 2/19 |
| Low-set ears | HP:0000369 (Low-set ears) | 2/19 |
| Other, each 1/19 | HP:0000506 (Telecanthus); HP:0000494 (Downslanted palpebral fissures); HP:0000431 (Wide nasal bridge); HP:0000414 (Bulbous nose); HP:0000218 (High palate); HP:0000325 (Triangular face); HP:0002714 (Downturned corners of mouth) | 1/19 each |

**Limb features**

| Feature | HPO term | Frequency |
|---|---|---|
| Fifth-finger clinodactyly | HP:0004209 (Clinodactyly of the 5th finger) | 2/19 |
| Short fingers | HP:0009381 (Short finger) | 2/19 |
| Abnormal palmar crease | HP:0010490 (Abnormal palmar crease morphology) | 2/19 |
| Single transverse palmar crease | HP:0000954 (Single transverse palmar crease) | 1/19 |
| Short foot | HP:0001773 (Short foot) | 1/19 |
| Hypoplastic toenails | HP:0001800 (Hypoplastic toenails) | 1/19 |
| Joint hypermobility | HP:0001382 (Joint hypermobility) | 2/19 |

The paper describes small hands and feet with hypoplastic nails as recurrent.

**Growth and other features**

| Feature | HPO term | Frequency |
|---|---|---|
| Short stature | HP:0004322 (Short stature) | 1/19 |
| Fetal growth restriction | HP:0001511 (Fetal growth restriction) | 1/19 |
| Feeding difficulties | HP:0011968 (Feeding difficulties) | 2/19 |
| Hypermetropia | HP:0000540 (Hypermetropia) | 1/19 |
| Scoliosis | HP:0002650 (Scoliosis) | 1/19 |
| Obstructive sleep apnoea | HP:0002870 (Obstructive sleep apnea) | 1/19 |

**Phenotypes added by later case reports:**
- **Cortical myoclonus.** Pollini et al. 2025, *Mov Disord* 40:2839–41 (PMID:40990086; [PMC13001705](https://pmc.ncbi.nlm.nih.gov/articles/PMC13001705/)), describe "the first case of ZMYM2 deficiency associated with prominent neurological phenotype and cortical myoclonus". The patient had stimulus-sensitive limb jerks of cortical origin; HP:0040148 (Cortical myoclonus).
  - The same patient had generalized tonic-clonic and focal seizures from age 3.
  - He also had severe kyphoscoliosis with thoracic myelopathy, which led to asymmetrical spastic paraplegia by age 18.
  - The authors note "no renal or cardiac involvement".
- **Rett-like presentation.** Politano et al. 2025, *Brain Dev* 47:104351 (PMID:40112685), report a 13-year-old girl with Rett-like features, precocious puberty, short stature, facial dysmorphism and spastic diplegia (abstract-level information).
- **Synpolydactyly and malnutrition.** Li et al. 2023, *World J Clin Cases* 11:3891 (PMID:37383123), report a right-foot synpolydactyly and moderate malnutrition. Developmental quotient (Gesell) fell from 80 to 60.2 between 6.9 and 18.5 months, and renal ultrasound and echocardiography were normal.
- **Neuropsychiatric features.** A Mol Biol Rep 2026 case (PMID:42053849) describes intellectual disability, ADHD, motor stereotypies, short stature, microcephaly, epiblepharon, pectus excavatum, pes planus and fifth-finger clinodactyly, without renal or cardiac findings.

**Quality of life.** No QoL instrument data (EQ-5D, SF-36 or similar) have been published. The main drivers of impact are intellectual disability and autism/ADHD, which affect independence and schooling; recurrent urinary tract problems; and, in single cases, seizures, myoclonus and spastic paraparesis.

## 4. Genetic and molecular information

- **Gene.** ZMYM2: HGNC:12989; Entrez 7750; Ensembl ENSG00000121741; UniProt Q9UBW7; MANE Select NM_197968.4 / ENST00000610343.5; aliases ZNF198, RAMP, FIM, MYM (HGNC REST).
- **Variant classes.** All reported variants are protein-truncating: nonsense, frameshift and canonical splice. No pathogenic missense variants have been established.
- **Variants in the founding cohort** (PMC7536580, Table 1; inheritance per the summary):

| Variant | Inheritance |
|---|---|
| c.622C>T p.(Arg208*) | Mosaic, about 20% |
| c.766_767dupGT p.(Gly257*) | De novo |
| c.1192C>T p.(Gln398*) | De novo |
| c.1367dupA p.(Tyr456*) | De novo |
| c.1607delG p.(Cys536Leufs*13) | Parental DNA not available |
| c.1618C>T p.(Arg540*) | De novo in one family; parental DNA not available in a second family |
| c.1623_1627del p.(Cys543Valfs*3) | De novo |
| c.2165T>A p.(Leu722*) | Inherited from affected mother |
| c.2338C>T p.(Arg780*) | De novo |
| c.2434_2437del p.(Lys812Aspfs*18) | De novo; 2 affected individuals |
| c.2494-1G>A (splice) | Inherited from affected mother; 3 affected individuals |
| c.3130_3131dupAA p.(Gly1045Argfs*33) | Paternal wild type; maternal not available |
| c.3176dupA p.(Asp1059Glufs*2) | De novo |
| c.3246G>A p.(Trp1082*) | Maternal |

- **Variants from later case reports:**
  - c.2090_2091del p.(Ser697TrpfsTer3), de novo; classified by the authors as pathogenic under ACMG (PVS1 + PS2_Moderate + PM2_Supporting) (PMID:37383123).
  - c.421C>T p.(Arg141Ter), de novo, likely pathogenic (PMID:40990086).
  - c.1293_1296del p.(Thr432ArgfsTer11), de novo (PMID:42053849).
- **ClinVar:** variants are submitted under MONDO:0859190 ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/859190)). Exact counts were not reliably retrieved.
- **Gene panels:** PanelApp Australia lists ZMYM2 as Green (high evidence) ([PanelApp-AUS](https://panelapp-aus.org/panels/250/gene/ZMYM2/)). Genomics England PanelApp lists ZMYM2 on its intellectual disability panel.
- **Allele frequency:** pathogenic variants are absent from gnomAD (PM2 cited in PMID:37383123). gnomAD constraint scores were not retrieved.
- **Origin:** germline, with one parental mosaic.
  - Somatic ZMYM2::FGFR1 fusions from t(8;13)(p11;q12) cause 8p11 myeloproliferative syndrome. This is a distinct, oncogenic, gain-of-function mechanism through zinc-finger-mediated oligomerization of the kinase (PMID:9425908).
- **Functional consequence:**
  - **Main mechanism: haploinsufficiency.** Nonsense-mediated decay is predicted for most alleles.
  - **Dominant-negative possibility.** In Xenopus, p.Lys812Aspfs*18 mRNA worsened the morphant phenotype, which raises a possible dominant-negative effect for some alleles. Truncated proteins (p.Gly257*, p.Gln398*, p.Arg540*) mislocalised to the cytoplasm and lost binding to FOXP1/FOXP2 (PMID:32891193).
- **Modifier genes:** none known.
- **Epigenetics:** see section 6. No patient-derived DNA methylation episignature has been reported.
- **Chromosomal abnormalities:** 13q12.11 microdeletion including ZMYM2 (see section 2).

## 5. Environmental information

No environmental, lifestyle or infectious contributors are known or expected. Not applicable.

## 6. Mechanism and pathophysiology

**Causal chain** (steps established in humans, inferred, or shown only in models are marked as such):

1. A heterozygous truncating ZMYM2 variant **leads to** NMD of the mutant transcript and roughly 50% less ZMYM2 protein. NMD is inferred in humans. Heterozygous mice show about 50% less RNA and protein in brain (Huang 2025 preprint).
   - **Branch:** some truncated proteins that escape NMD lose nuclear localisation and partner binding, which **may result in** a dominant-negative effect (Xenopus; PMID:32891193).
2. Less ZMYM2 **results in** impaired assembly or stability of corepressor complexes on chromatin.
   - ZMYM2 stabilises the LSD1–CoREST–HDAC1 complex through its MYM-type zinc fingers. It binds SUMOylated HDAC1, and the zinc fingers do not bind DNA themselves (Gocke & Yu 2008, PMID:18806873; in vitro).
   - Proximity labelling (BioID) found 123 high-confidence partners, including LSD1, CoREST, HDAC1/2, SETDB1–ATF7IP, E2F6/PRC1.6, ChAHP (ADNP–CHD4), TFIIIC, and the tissue transcription factors FOXP1 and FOXP2 (PMID:32891193).
   - ZMYM2–ADNP complexes act at SINEs, and ZMYM2–TRIM28 complexes act at LTR elements (Owen 2023, eLife, PMID:37934570).
3. Loss of corepressor targeting **leads to** H3K4 hypermethylation at target loci and failure to establish DNA methylation at germline gene promoters and young LINE-1 elements during early embryogenesis.
   - Mouse evidence: ZMYM2 is recruited "to germline genes through the non-canonical PRC1.6 complex and to transposons through the TRIM28 complex". Without it, "histone H3 lysine 4 hypermethylation" creates "a chromatin landscape unfavourable for establishment of DNA methylation" (Graham-Paquin 2023, *Nucleic Acids Res* 51:7314, PMID:37395395).
   - In ESCs, ZMYM2 loss reactivates silenced imprinted alleles and impairs differentiation. ZMYM2-null hESCs overgrow, resist differentiation and fail to form teratomas (PMID:32559458).
4. Dysregulated developmental gene expression **results in** abnormal organogenesis:
   - **Kidney and urinary tract:** abnormal pronephros and cloaca in Xenopus; hydroureter, duplex or cystic kidneys and VUR in Zmym2+/- mice. This links to CAKUT, but the specific target genes are unknown and are inferred to involve FOXP1-dependent programmes.
   - **Neural crest and craniofacial:** craniofacial cartilage defects in 73% of Xenopus morphants versus 3% of controls. This links to dysmorphic facial features.
   - **Heart:** septal defects and PDA. The mechanism has not been studied.
5. In brain, reduced ZMYM2 **leads to** histone-modification pathway dysregulation (HDAC1 protein raised about 50%), de-repression of germline and meiosis genes, a transient rise in LINE-1, reduced activity-regulated genes in prefrontal cortex and striatum, changes in neurofilament and synaptic proteins, and a sphingomyelin-to-ceramide shift.
   - These changes **are associated with** altered EEG (higher delta and lower theta power) and juvenile hyperactivity in mice (Huang 2025 preprint, not peer-reviewed).
   - **Link to patients (inferred):** developmental delay, intellectual disability, ASD/ADHD, seizures and psychosis risk.

**Ontology terms**
- **GO processes:** GO:0045892 (negative regulation of DNA-templated transcription); GO:0006325 (chromatin organization); GO:0010526 (transposable element silencing); GO:0001822 (kidney development); GO:0001657 (ureteric bud development); GO:0007507 (heart development); GO:0007399 (nervous system development).
- **GO function and complex:** GO:0032183 (SUMO binding); GO:0000118 (histone deacetylase complex).
- **GO cellular components:** GO:0005634 (nucleus); GO:0016605 (PML body).
- **Cell types:** CL:0002322 (embryonic stem cell); CL:4030066 (ureteric bud cell); CL:0011012 (neural crest cell); CL:0000540 (neuron); CL:0000679 (glutamatergic neuron), used here for prefrontal excitatory neurons in the mouse snRNA-seq.
- **Not reported in the disease:** immune, metabolic or tissue-injury mechanisms. Human transcriptomic, proteomic or single-cell data from patients are also absent.

## 7. Anatomical structures affected

- **Primary structures:** UBERON:0000955 (brain); UBERON:0000956 (cerebral cortex), implicated by cortical myoclonus; UBERON:0002113 (kidney); UBERON:0000081 (metanephros); UBERON:0000056 (ureter); UBERON:0001255 (urinary bladder); UBERON:0000057 (urethra); UBERON:0000948 (heart); UBERON:0001456 (face); UBERON:0002398 (manus).
- **Secondary involvement:** spine (scoliosis and kyphoscoliosis with myelopathy); genital tract.
- **Laterality:** renal agenesis can be unilateral; the paper does not detail laterality. The phenotype is otherwise bilateral or systemic.
- **Subcellular:** ZMYM2 is nuclear, and the truncated mutants are cytoplasmic (PMID:32891193).

## 8. Temporal development

- **Onset:** congenital malformations. Developmental delay is evident in infancy; in one case delay was noted at about 6 months (PMID:37383123).
- **Course:** lifelong and largely static.
  - In one patient, developmental quotient (DQ) fell relative to age over the first 18 months.
  - Seizures can begin in childhood, at age 3 in one case.
  - Progressive kyphoscoliosis led to spastic paraparesis by adolescence in one case (PMID:40990086).
- **Remission and staging:** no remission and no staging system.
- **Critical window:** early embryogenesis, when germline and transposon methylation is established (mouse model; PMID:37395395).

## 9. Inheritance and population

- **Inheritance:** autosomal dominant (HP:0000006). Most cases are de novo.
- **Penetrance and expressivity:** incomplete penetrance and variable expressivity are suggested.
  - Variants inherited from affected mothers show intrafamilial variability.
  - About half of patients lack CAKUT.
  - Several later cases have no renal or cardiac findings.
- **Mosaicism:** one parental mosaic (about 20%) is documented, so germline mosaicism is relevant to recurrence risk.
- **Anticipation, founder effects, consanguinity:** none described.
- **Prevalence:** unknown, and the disorder is ultra-rare. In the discovery cohort, 551 CAKUT probands were exome-sequenced before cohort expansion through matchmaking (PMID:32891193).
- **Reported patients:** fewer than 30 published individuals, from the USA/Europe cohort and from China, Italy and Turkey. Both sexes are affected; no sex ratio is established.

## 10. Diagnostics

- **Genetic testing (key test):**
  - Trio exome sequencing, NCIT:C101295 (Whole Exome Sequencing), or genome sequencing in children with developmental delay or intellectual disability plus CAKUT, congenital heart disease or dysmorphism.
  - ZMYM2 is on intellectual disability and CAKUT panels (PanelApp).
  - Chromosomal microarray detects 13q12.11 deletions.
  - Karyotype was normal in the reported case (PMID:37383123).
  - Single-gene or familial testing is used for cascade testing.
- **Baseline work-up after diagnosis** (inferred from the phenotype spectrum; there are no guidelines):
  - Renal ultrasound, NCIT:C159885 (Renal Ultrasound), with voiding cystourethrogram if indicated.
  - Echocardiography, NCIT:C16525 (Echocardiography Test).
  - Developmental and behavioural assessment.
  - EEG if events occur. Neurophysiology (jerk-locked back-averaging, corticomuscular coherence) confirmed cortical myoclonus in one case.
  - Ophthalmology review (hypermetropia).
  - Spine follow-up.
- **Biomarkers:** no biochemical biomarker. Metabolic screens were normal (PMID:37383123), and no methylation episignature has been reported.
- **Differential diagnosis:** other syndromic CAKUT and neurodevelopmental disorders, for example:
  - X-linked ZMYM3 disorder (a paralogue with about 68% interactome overlap)
  - 22q11.2 deletion
  - Rett syndrome (for the Rett-like case)
  - other chromatin-regulator disorders
- **Screening:** no newborn or population screening.

## 11. Outcome and prognosis

- **Survival:** no mortality data. No deaths are reported in the case literature, and life expectancy is presumed near normal apart from complications (not formally studied).
- **Morbidity:** mainly intellectual disability, autism/ADHD and urological complications (VUR, obstruction, incontinence). In single cases, seizures, cortical myoclonus and spinal-cord compression from kyphoscoliosis occurred.
- **Outcome after early intervention:** the authors of PMID:37383123 report persistent motor and language lag at 6-month follow-up despite early rehabilitation. They conclude that early diagnosis and rehabilitation "may not improve long-term outcomes".
- **Prognostic factors:** none established, including no genotype–phenotype correlation.

## 12. Treatment

There is no disease-specific therapy, no clinical trial, and no pharmacogenomic guidance.

- **Supportive and rehabilitative care:**
  - NCIT:C15302 (Physical Therapy)
  - NCIT:C121351 (Occupational Therapy)
  - Speech-language therapy (OLS4 found no exact NCIT match)
  - Behavioural and educational support for ASD/ADHD
- **Antiseizure medication** for seizures: NCIT:C264 (Anticonvulsant Agent). No drug-specific response data have been published.
- **Surgery:** urological surgery for CAKUT (e.g. obstruction, hypospadias, VUR) as clinically indicated; cardiac repair for septal defects; spinal surgery for kyphoscoliosis (PMID:40990086).
- **Reported drug trials in a single case** (PMID:37383123): lysine hydrochloride, "poor effect"; zinc gluconate, "ineffective"; oxiracetam, "mildly effective". This is anecdotal.
- **Gene, RNA or cell therapy:** none. Haploinsufficiency would make upregulating the remaining allele a theoretical approach, but nothing has been reported.

## 13. Prevention

- **Primary prevention:** not applicable. Most cases are de novo.
- **Genetic counselling,** NCIT:C15240 (Genetic Counseling):
  - Recurrence risk is 50% for an affected parent.
  - For de novo cases the risk is low but above background, because of possible parental mosaicism (documented once).
  - Prenatal or preimplantation testing is feasible once the familial variant is known.
- **Tertiary prevention** (inferred): renal and urological surveillance to prevent infection and renal damage; cardiac evaluation; scoliosis surveillance (PMID:40990086); seizure monitoring.

## 14. Other species and natural disease

- **No naturally occurring animal disease** was found (OMIA not checked directly).
- **Orthologues:** mouse Zmym2 (MGI:1923257, from the HGNC record) in NCBITaxon:10090 (Mus musculus); zmym2 in NCBITaxon:8364 (Xenopus tropicalis).
- **Conservation:** kidney and craniofacial roles are conserved between frog and mouse, and germline/transposon silencing is conserved between mouse and human ESCs (PMID:32891193, 37395395, 37934570).
- **Zoonotic potential:** not applicable.

## 15. Model organisms

| Model | Genotype | Recapitulation | Source |
|---|---|---|---|
| Mouse, NCBITaxon:10090 (Mus musculus) | Zmym2+/- (CRISPR frameshift mimicking p.Gly257*) | CAKUT with high penetrance: hydroureter (HP:0000072), duplex kidney (HP:0000081 Duplicated collecting system), cystic kidneys, and VUR in about 25% of newborns (n=37 heterozygotes vs 35 wild type) | PMID:32891193 |
| Mouse | Zmym2-/- | Embryonic lethal by E10.5; germline gene and LINE-1 hypomethylation and de-repression; models the molecular mechanism, not the clinical disease | PMID:37395395 |
| Mouse | Zmym2+/- (KOMP/IMPC allele, C57BL/6NJ) | Body and brain weight about 5–10% lower; juvenile hyperactivity; NREM EEG changes; brain transcriptome, proteome and lipid changes. Behavioural and neuro model; renal not examined. Preprint | bioRxiv 10.1101/2025.02.18.638656 |
| Frog, NCBITaxon:8364 (Xenopus tropicalis) | Morpholino knockdown | Pronephric defects, cloacal malformation (33%), craniofacial cartilage defects (73%). Rescued by wild-type but not truncated human ZMYM2 mRNA, which makes it a variant-testing platform | PMID:32891193 |
| Human ESCs and mouse ESCs | ZMYM2 knockout | Overgrowth, failed differentiation, imprinting de-repression, transposon de-repression | PMID:32559458, 37934570, 37395395 |

**Limitations of the models:**
- Mice show no overt craniofacial or cardiac phenotype in the reports retrieved.
- No mouse model examines both renal and neurobehavioural features together.
- No iPSC-derived neuron or organoid models from patients have been reported.
- Zebrafish (NCBITaxon:7955, Danio rerio) models were not found.

**Resources:** MGI (MGI:1923257), IMPC/KOMP allele Zmym2^em1(IMPC)J, GEO GSE214232 (WGBS data for PMID:37395395).

---

## Key references

1. Connaughton DM et al. *Am J Hum Genet* 2020;107:727–742. PMID:32891193. https://pmc.ncbi.nlm.nih.gov/articles/PMC7536580/
2. Li Y et al. *World J Clin Cases* 2023;11:3891–3898. PMID:37383123. https://pmc.ncbi.nlm.nih.gov/articles/PMC10294165/
3. Pollini L et al. *Mov Disord* 2025;40:2839–2841. PMID:40990086. https://pmc.ncbi.nlm.nih.gov/articles/PMC13001705/
4. Politano D et al. *Brain Dev* 2025;47:104351. PMID:40112685. https://pubmed.ncbi.nlm.nih.gov/40112685
5. Mol Biol Rep 2026 (de novo c.1293_1296del case). PMID:42053849. https://link.springer.com/article/10.1007/s11033-026-11841-8
6. Zhonghua Er Ke Za Zhi 2024 (2 Chinese NECRC cases; no abstract retrieved). PMID:39429088
7. Graham-Paquin AL et al. *Nucleic Acids Res* 2023;51:7314–7329. PMID:37395395. https://pmc.ncbi.nlm.nih.gov/articles/PMC10415128/
8. Owen DJ et al. *eLife* 2023;12:RP86669. PMID:37934570. https://elifesciences.org/articles/86669
9. Lezmi E et al. *Stem Cell Reports* 2020;15:1275–1286. PMID:32559458. https://pubmed.ncbi.nlm.nih.gov/32559458/
10. Gocke CB, Yu H. *PLoS One* 2008;3:e3255. PMID:18806873. https://pmc.ncbi.nlm.nih.gov/articles/PMC2532748/
11. Singh T et al. (SCHEMA). *Nature* 2022;604:509–516. PMID:35396579
12. Xiao S et al. *Nat Genet* 1998;18:84–87 (somatic ZNF198-FGFR1 fusion). PMID:9425908. https://pubmed.ncbi.nlm.nih.gov/9425908/
13. Huang WC et al. bioRxiv 2025, 10.1101/2025.02.18.638656 (preprint). https://www.biorxiv.org/content/10.1101/2025.02.18.638656v1.full
14. MedGen C5561984: https://ncbi.nlm.nih.gov/medgen/C5561984. HPO annotations: https://ontology.jax.org/api/network/annotation/OMIM:619522

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 20 |
| On topic | 12 |
| Off topic | 2 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:18806873` (2 mentions) - ZNF198 stabilizes the LSD1-CoREST-HDAC1 complex on chromatin through its MYM-type zinc fingers.
  - shared terms: gene
- `PMC:PMC2532748` (2 mentions) - ZNF198 stabilizes the LSD1-CoREST-HDAC1 complex on chromatin through its MYM-type zinc fingers.
  - shared terms: gene

Weighed against this report's own most characteristic terms: `zmym2`, `renal`, `gene`, `cakut`, `patient`, `cardiac`, `germline`, `phenotype`, `variant`, `developmental`, `intellectual`, `disorder`, `kidney`, `hpo`, `seizure`, `delay`, `disease`, `novo`, `found`, `disability`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 102 |
| Resolved | 99 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 85 |
| Terms named correctly | 85 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619522` (4 mentions)
- `MGI:1923257` (2 mentions)

99 of 102 terms resolved to a current term; the rest could not be looked up either way.