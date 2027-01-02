---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-31T08:29:34.758949'
end_time: '2026-12-31T08:36:15.946374'
duration_seconds: 401.19
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Dominant Nonsyndromic Hearing Loss 80
  mondo_id: MONDO:0030998
  category: Mendelian
  causal_genes: GREB1L
  omim_id: OMIM:619274
  synonyms: DFNA80; deafness, autosomal dominant 80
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
  web_search_requests: 3
  num_turns: 13
  total_cost_usd: 1.1485165700000004
  session_id: db3df517-239f-4a9e-9fe5-d71ec1e7033a
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 103
  retrieval_calls: 101
  assistant_text_blocks: 2
citation_count: 12
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 20
  on_topic: 19
  validator_version: 0.8.0
term_validation:
  total_terms: 45
  verified: 29
  not_found: 0
  obsolete: 0
  unverifiable: 14
  confabulation_rate: 0.0
  labels_checked: 24
  labels_matching: 24
  not_configured: 2
  not_configured_terms:
  - DOID:0070602
  - MGI:3576497
  service_unreachable: 13
  obsolescence_unchecked: 9
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Dominant Nonsyndromic Hearing Loss 80
- **MONDO ID:** MONDO:0030998 (if available)
- **Causal gene(s):** GREB1L
- **OMIM:** OMIM:619274
- **Synonyms:** DFNA80; deafness, autosomal dominant 80
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Dominant Nonsyndromic Hearing Loss 80** covering all of the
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

Status: I've gathered the main DFNA80/GREB1L papers (Schrauwen 2018/2020, Kim 2022). Next I'm fetching the original 2018 paper, the Ghana report, the organoid preprint, and the ontology IDs.

**Scope:** This report covers **MONDO:0030998 (hearing loss, autosomal dominant 80)**, also called DFNA80 (OMIM #619274). It is caused by heterozygous variants in **GREB1L**: HGNC:31042, "GREB1 like retinoic acid receptor coactivator", chromosome 18q11.1-q11.2, OMIM gene 617782, NCBI Gene 80000. It is not about any other "DFNA" gene. The same gene also causes renal hypodysplasia/aplasia 3 (RHDA3, OMIM 617805; MONDO:0024520 per GenCC). Kidney data are used here only where they explain the mechanism.

**Limits of this report:**
- Direct database calls (curl to PubMed or NCBI) were blocked in this session. Sources were read through web search and page fetches.
- Some quotes from Europe PMC pages were limited to short fragments.
- I could not retrieve Orphanet, ICD-10/11, MeSH or ClinVar records for this disease. Those gaps are stated where they occur.

---

## 1. Disease information

**Overview.** OMIM, via MedGen, defines the disease as: *"DFNA80 is characterized by nonsyndromic congenital deafness associated with absent or malformed cochleae and eighth cranial nerves (Schrauwen et al., 2018; Schrauwen et al., 2020)."* ([MedGen 1779667](https://www.ncbi.nlm.nih.gov/medgen/1779667))
- The hallmark is a rare, severe inner-ear malformation. This is cochlear aplasia, often with a dilated vestibule, a common cavity, or absent cochlear nerves.
- The hearing loss is congenital, bilateral (rarely one-sided) and profound.

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0030998 (hearing loss, autosomal dominant 80); synonym DFNA80 | EBI OLS4 |
| OMIM (phenotype) | 619274 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1779667) |
| OMIM (gene) | 617782 (GREB1L) | HGNC REST |
| UMLS / MedGen | C5543289 / 1779667 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1779667) |
| Disease Ontology | DOID:0070602 | [disease-ontology.org](https://disease-ontology.org/term/DOID:0070602) |
| LOVD disease | #06991 | [LOVD](https://databases.lovd.nl/shared/diseases/06991) |
| Orphanet, ICD-10, ICD-11, MeSH | Not retrieved; MedGen showed no Orphanet or MeSH ID | — |

- **Parent term:** MONDO:0019587 (autosomal dominant nonsyndromic hearing loss), which sits under MONDO:0019497 (nonsyndromic genetic hearing loss).
- **Synonyms:** DFNA80; deafness, autosomal dominant 80; hearing loss, autosomal dominant 80.
- **Type of evidence:** Disease-level, aggregated from case and family reports (OMIM, MedGen, GenCC). No EHR or registry data exist.

**Gene–disease validity (GenCC, retrieved from [thegencc.org](https://thegencc.org/genes/HGNC:31042)):**
- Strong (AD) from PanelApp Australia, evaluated 01/2025.
- Limited (AD) from Labcorp/Invitae, evaluated 11/2022.
- ClinGen has published no curation yet: "ClinGen has not yet published curations for GREB1L (HGNC:31042)" ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:31042)).
- Genomics England PanelApp lists GREB1L as green (high evidence) and monoallelic on its hearing-loss panel, citing PMIDs 29955957 and 32585897 ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/126/gene/GREB1L/)).

---

## 2. Etiology

**Causal factors**
- The cause is genetic: heterozygous germline GREB1L variants.
- Reported classes are de novo loss-of-function (LoF) variants, maternally inherited LoF variants with incomplete penetrance, and inherited missense variants.
- The proposed mechanism is haploinsufficiency during early otic and eighth-nerve development (PMID 29955957). The first report stated the variants were *"likely a loss-of-function"*.

**Genetic risk factors**
- The causal variants are listed in Section 4.
- Constraint metrics show GREB1L is highly intolerant of LoF: pLI 1, LOEUF 0.13, %HI 9.33 ([ClinGen gene page](https://search.clinicalgenome.org/kb/genes/HGNC:31042)).
- **Parent of origin:** In the Korean cohort (Kim et al. 2022, PMID 35012281), all three probands were boys *"who always inherited the GREB1L variant from their normal-hearing mothers."* The authors suggested *"genomic imprinting of GREB1L with preferential expression of the maternal mutant allele"*, but this was not tested.
- Schrauwen et al. 2020 (PMID 32585897) reviewed reported GREB1L variants across phenotypes. They found reduced penetrance in 50% of variants where relatives were assessed, and maternal transmission in 71% of cases.

**Environmental risk factors, protective factors, gene–environment interactions**
- No environmental risk factors have been reported.
- No protective variants or modifier alleles have been reported.
- GREB1L is a coactivator of retinoic acid receptors (PMID 28739660). This suggests retinoid signalling could interact with GREB1L dosage, but no human GxE data exist. This is speculative.

---

## 3. Phenotypes

Frequencies come from the roughly 10–12 published probands with hearing loss and a GREB1L variant. These are:
- PMID 29955957: n=2.
- PMID 32585897: 2 families.
- PMID 35012281: 3.
- PMID 36357908: 1.
- PMID 39786576: 1.
- Zhao et al. 2024 (PMID 38285371) pooled 127 individuals with GREB1L variants. Of these, *five individuals had isolated SNHL*.

| Phenotype | HPO | Characteristics / frequency | Evidence |
|---|---|---|---|
| Congenital profound sensorineural hearing loss | HP:0008527 (Congenital sensorineural hearing impairment); HP:0011476 (Profound sensorineural hearing impairment); HP:0000399 (Prelingual sensorineural hearing impairment) | Present in essentially all probands. Congenital/prelingual, profound and non-progressive (no residual hearing to lose). Bilateral in almost all; one-sided in one case | 29955957; 32585897; 35012281; 36357908 |
| Cochlear aplasia | HP:0011375 (Cochlear aplasia) | Present in every proband who had imaging: both 2018 subjects (one bilateral, one right-sided with a left incomplete partition type I), the Egyptian 2020 proband, and the Korean probands with CADV | 29955957; 32585897; 35012281 |
| Common cavity malformation | No HPO term found (OLS search returned no match) | 2 of 3 Korean probands (one bilateral, one left-sided). One-sided in the Zafeer proband | 35012281; 39786576 |
| Dilated or dysplastic vestibule | HP:0011376 (Abnormal morphology of the vestibule of the inner ear); MedGen lists "Dilated vestibule of the inner ear" | Both 2018 subjects; Egyptian proband; CADV cases | 29955957; 32585897 |
| Dysplastic semicircular canals | HP:0011380 (Abnormal semicircular canal morphology) | Both 2018 subjects; Egyptian proband | 29955957; 32585897 |
| Absent cochlear / eighth nerve | HP:6000988 (Cochlear nerve aplasia) | Absent 8th nerves at surgery in both 2018 subjects. Cochlear-nerve aplasia with a preserved vestibular nerve in the Egyptian proband | 29955957; 32585897 |
| Narrow internal auditory canal | HP:0011386 (Narrow internal auditory canal) | 2018 subject 1; left side in the Egyptian proband | 29955957; 32585897 |
| Vestibular hypofunction | HP:0001756 (Vestibular hyporeflexia) | Egyptian proband: no caloric response, but cVEMP present. The Pakistani family had normal tandem gait and Romberg | 32585897 |
| Hypoplastic facial nerve | No term retrieved | Egyptian proband only | 32585897 |
| Ear tags / lop ear (wider GREB1L spectrum) | HP:0000384 (Preauricular skin tag) | Rare. Reported with other GREB1L variants, not in core DFNA80 cases | 32585897 (Table 2) |
| Kidney anomalies (overlap with RHDA3) | HP:0000104 (Renal agenesis) | Absent in DFNA80 probands who were screened (urinalysis and ultrasound in 2018; no renal phenotype in Korean, Ghanaian or Zafeer cases). A BOR-like case with hearing loss plus kidney and ear malformation has been reported | 29955957; 35012281; 41069697 |

**Inheritance and onset terms:**
- HP:0000006 (Autosomal dominant inheritance)
- HP:0003829 (Typified by incomplete penetrance)
- HP:0003577 (Congenital onset)
- HP:0012832 (Bilateral)

**Quality of life.** No disease-specific QoL data exist. The impact follows from congenital profound deafness. In addition, absent cochlear nerves limit the benefit of cochlear implants (see Section 12).

---

## 4. Genetic / molecular information

**Gene**
- GREB1L, HGNC:31042, 18q11.1-q11.2.
- Ensembl ENSG00000141449; UniProt Q9C091 (GREB1-like protein).
- The protein is 1,923 aa.
- UniProt describes it as a *"Membrane; Single-pass membrane protein"* with a helical segment at aa 1843–1862.
- UniProt function: *"Plays a major role in early metanephros and genital development."*

**Reported variants** (transcript NM_001142966.x unless noted; all heterozygous germline)

| Variant | Type | Inheritance | Frequency / scores | Classification | Phenotype | PMID |
|---|---|---|---|---|---|---|
| c.4368G>T, p.(Glu1410fs) (ENST00000424526.5) | Splice donor, predicted frameshift | De novo | Absent from gnomAD; CADD 26.1; ClinVar SCV000611707 | "likely LoF" (authors) | Right cochlear aplasia, left IP-I; absent 8th nerves | 29955957 |
| c.982C>T, p.(Arg328*) | Nonsense | De novo (2018); inherited from an unaffected mother (Korea 2022) | Absent from gnomAD; CADD 21.6–36; ClinVar SCV000611708 | Pathogenic (PVS1, PS1, PM2, PM5) | Bilateral cochlear aplasia (2018); cochlear hypoplasia type 1 plus CADV (Korea) | 29955957; 35012281 |
| c.1079T>A, p.(Leu360*) | Nonsense | Inherited from an unaffected mother | CADD 36 | Likely pathogenic (PVS1, PM2) | CADV/common cavity | 35012281 |
| c.5618T>C, p.(Leu1873Pro) | Missense | Inherited from an unaffected mother | CADD 28.9; REVEL 0.543 | VUS (PM2) | Bilateral common cavity | 35012281 |
| c.848A>G, p.(Asn283Ser) | Missense (predicted loss of a splicing enhancer site) | Autosomal dominant, Pakistani family | Absent from gnomAD and GME; CADD 10 | Likely pathogenic (PM2, PP1-moderate, PP2, PP3) | Profound prelingual SNHL; no imaging | 32585897 |
| c.347C>T, p.(Thr116Ile) | Missense | Inherited from an unaffected mother | Absent from gnomAD; CADD 30 | VUS (PM2, PP2, PP3, PP4) | Bilateral cochlear and cochlear-nerve aplasia | 32585897 |
| c.3041G>A, p.(Gly1014Glu) | Missense | Absent in the unaffected mother and brother; father unavailable. "AD or de novo" | Absent from gnomAD v3.1.2 and TOPMed; CADD 26.5 | "VUS with some pathogenic evidence" | Profound bilateral SNHL, Ghana; no imaging | 36357908 |
| c.556T>C, p.(Cys186Arg) | Missense | Not found in either hearing parent | — | VUS (ClinGen HL-EP rules) | Left-sided profound SNHL with common cavity; right ear normal | 39786576 |

**Key quotes**
- *"We identified two previously unreported de novo loss-of-function variants in GREB1L … in two affected subjects with absent cochleae and 8th cranial nerve malformations."* (PMID 29955957)
- The 2020 study reported *"autosomal dominantly inherited missense variants"*, with p.(Thr116Ile) linked to *"bilateral cochlear aplasia and cochlear nerve aplasia upon temporal bone imaging"*, *"with a high level of reduced penetrance"*. It also noted: *"So far, seven GREB1L variants (14%) have been associated with ear-related abnormalities."* (PMID 32585897)
- *"we suggest that GREB1L alterations are the major etiology of CC/CADV"*; *"GREB1L variants were exclusively detected in CADV/CC subjects"* (PMID 35012281). In that study, no convincing GREB1L variants were found among 145 other paediatric cochlear-implant recipients (Fisher's exact P<0.001).

**Other genetic features**
- **Functional consequence:** Haploinsufficiency, meaning loss of function, is favoured. The missense variants have not been functionally characterised, except for organoid evidence on p.Cys186Arg (Section 15).
- **Variant origin:** All variants are germline. There is no somatic role.
- **Modifier genes:** None identified. Parent-of-origin or imprinting effects are hypothesised (PMID 35012281).
- **Epigenetics:** No data.
- **Chromosomal abnormalities:** No DFNA80-specific data on 18q11 deletions were retrieved.

---

## 5. Environmental information

- No environmental, lifestyle or infectious factors are known.
- The disease is a congenital developmental malformation caused by a genetic variant.

---

## 6. Mechanism / pathophysiology

**Causal chain**
1. A heterozygous GREB1L LoF or deleterious missense variant (germline: de novo, or inherited mostly from the mother) **leads to** reduced GREB1L dosage, i.e. haploinsufficiency. This is inferred from LoF variants and a pLI of 1 (PMID 29955957; ClinGen).
2. Reduced GREB1L **results in** weaker coactivation of retinoic acid receptor (RAR) target genes. This is shown for kidney development, not for the ear. Brophy et al. reported *"GREB1L resides in a chromatin complex with RAR members, and our data implicate GREB1L as a coactivator for RARs"* (PMID 28739660). The step is inferred for the ear.
3. Loss of GREB1L in the craniofacial and otic tissue of the early embryo **disrupts** otic vesicle patterning and growth. Mouse Greb1l RNA *"peaks … during this time-frame (E8.5)"* in craniofacial tissue, with otic vesicle expression at E9.5 (PMID 29955957, expression data). In human iPSC inner-ear organoids, GREB1L knockout and the patient variant produced *"developmental aberrations"*: smaller organoids, fewer otic vesicles and lower expression of otic-vesicle markers (PMID 39786576).
4. Disrupted otic development **leads to** failure to form the cochlear duct. The result is cochlear aplasia, a common cavity, or a dilated vestibule, plus semicircular-canal dysplasia. This is shown by imaging in human patients.
5. **Branch A (nerve):** Loss of GREB1L in neural-crest and otic neuroblast lineages **leads to** failed eighth-nerve and cochlear-nerve formation. Evidence: *"Greb1l−/− zebrafish exhibit a loss of abnormal sensory epithelia innervation"*, with loss of the anterior crista nerve (PMID 29955957). Kari et al. describe these malformations as neurocristopathies (PMID 31985533).
6. Absent cochlear sensory epithelium and/or cochlear nerve **results in** congenital profound sensorineural deafness, with no hair-cell-to-brain signal transmission.
7. **Branch B (other organs; RHDA3, MRKH):** The same LoF variants can **cause** kidney and Müllerian agenesis through ureteric bud and metanephros defects (PMIDs 29100091, 29100090, 28739660, 31424080). Why some carriers have only ear defects, only kidney defects, or neither is unexplained. Incomplete penetrance, a possible parent-of-origin effect, and variant-specific effects are proposed but unproven.

**Checklist**

- **Pathways:** GO:0048384 (retinoic acid receptor signaling pathway). Sanna-Cherchi et al. linked GREB1L to Hoxb1 and Shha signalling in zebrafish: *"a gene implicated previously in Hoxb1 and Shha signaling in zebrafish"* (PMID 29100090).
- **Biological processes:**
  - GO:0042472 (inner ear morphogenesis)
  - GO:0090102 (cochlea development)
  - GO:0021562 (vestibulocochlear nerve development)
  - GO:0014032 (neural crest cell development)
  - GO:0001657 (ureteric bud development), for the kidney overlap only
- **Cell types:**
  - CL:0011012 (neural crest cell)
  - CL:0011113 (spiral ganglion neuron)
  - CL:4023120 (cochlea auditory hair cell). This is a secondary, downstream effect: hair cells are absent because the cochlea never forms.
  - Otic progenitor cells: no CL term was found.
- **Protein dysfunction:** Loss of function or haploinsufficiency. No structural studies exist. Adadey et al. used protein modelling to predict a structural change for p.Gly1014Glu (PMID 36357908).
- **Metabolic, immune, tissue-damage, epigenetic findings:** None reported. This is a malformation, not a degenerative process.
- **Transcriptomics:**
  - Mouse developmental expression from GSE55967 and SHIELD: spiral and vestibular ganglia peak at E13–E16, hair and supporting cells at E16 (PMID 29955957).
  - Mouse single-cell data show Greb1l expression in the developing inner ear, which falls in adulthood (PMID 36357908).
- **Proteomics, metabolomics, CRISPR screens:** None.

---

## 7. Anatomical structures affected

- **Primary organ:** the inner ear.
  - UBERON:0001844 (cochlea)
  - UBERON:0005236 (osseus labyrinth vestibule)
  - UBERON:0001840 (semicircular canal)
- **Nerves:**
  - UBERON:0001648 (vestibulocochlear nerve)
  - UBERON:0004727 (cochlear nerve)
  - UBERON:0011859 (internal acoustic meatus): narrow or malformed
- **Embryonic structure:** UBERON:0003051 (ear vesicle), i.e. the otic vesicle.
- **Body systems:** Sensory and nervous systems only. The disease is nonsyndromic by definition.
- **Related organ:** UBERON:0002113 (kidney) is involved in the allelic disorder RHDA3, not in DFNA80.
- **Subcellular location:**
  - GO:0005634 (nucleus): inferred from the RAR chromatin-complex data (PMID 28739660).
  - Membrane: per UniProt.
- **Laterality:** Usually bilateral. It can be asymmetric (e.g. right aplasia with left IP-I; CADV on one side and common cavity on the other). One case was one-sided (PMID 39786576).

---

## 8. Temporal development

- **Onset:** Congenital. The malformation arises at about E8.5–E9.5 in mouse, equivalent to roughly 4–5 weeks of human gestation; this timing is inferred (PMID 29955957).
- **Course:** Stable and lifelong, profound from birth. There are no disease stages and no remission.
- **Critical period for intervention:** The timing of auditory rehabilitation in infancy is the key window. This is general paediatric hearing-loss practice, not DFNA80-specific evidence. All Korean probands were implanted, and were identified at 5–24 months (PMID 35012281).

---

## 9. Inheritance and population

- **Prevalence:** Unknown. The disease is ultra-rare, with about 10 or fewer probands published. One source estimates that about 0.3% of children with congenital SNHL have bilateral cochlear aplasia (via [PMC7349314](https://pmc.ncbi.nlm.nih.gov/articles/PMC7349314)).
- **Inheritance:**
  - Autosomal dominant, including de novo cases.
  - Penetrance is markedly incomplete. Unaffected carrier mothers were seen in all three Korean families (PMID 35012281) and in the Egyptian family (PMID 32585897).
  - The Korean authors described the disease as "largely in a non-mendelian fashion".
- **Expressivity:** Variable, both between and within patients. Malformations range from incomplete partition to complete aplasia, and from asymmetric to one-sided. Across the wider GREB1L spectrum, phenotypes range from kidney to ear to Müllerian defects.
- **Not reported:** Anticipation, germline mosaicism or founder effects.
- **Consanguinity:** Not relevant.
- **Sex:** Male probands predominate in the Korean series (3 of 3). The 2018 and 2025 cases were also male. The numbers are too small to draw conclusions.
- **Populations:** Cases have been reported in the USA, Pakistan, Egypt, Korea, Ghana, Turkey and China (PMIDs 29955957, 32585897, 35012281, 36357908, 39786576, 41069697).

---

## 10. Diagnostics

- **Audiology:**
  - Auditory brainstem response (ABR) and cochlear microphonics are absent.
  - Behavioural testing shows no hearing.
  - Vestibular testing (calorics, cVEMP) is variable (PMID 32585897).
- **Imaging:**
  - High-resolution temporal-bone CT plus MRI of the internal auditory canal is the key test. It identifies cochlear aplasia, CADV or common cavity, and an absent cochlear nerve.
  - A strong imaging-genotype link was found: GREB1L variants occurred only in CADV/common cavity cases (PMID 35012281).
- **Kidney screening:** Urinalysis and kidney ultrasound are reasonable given the allelic RHDA3. They were done in PMIDs 29955957 and 39786576.
- **Genetic testing:**
  - Exome sequencing, ideally as a trio, has been the route to diagnosis in every published case.
  - GREB1L is on the Genomics England hearing-loss panel (green).
  - Testing the parents is important because variants are often inherited from unaffected carriers.
  - ACMG classification of missense variants is often VUS.
  - Chromosomal microarray, karyotype, mitochondrial and repeat-expansion testing have no specific role.
- **Differential diagnosis** (other causes of cochlear aplasia or nerve deficiency):
  - Labyrinthine aplasia
  - FGF3 (Michel aplasia with microtia and microdontia)
  - Branchio-oto-renal spectrum: SIX1, EYA1
  - MASP1, TAF1 (PMID 31985533)
  - CHARGE syndrome (CHD7)
  - POU3F4 (X-linked incomplete partition type III)
  - Distinguishing features: absence of syndromic features, plus the CADV/common-cavity pattern.
- **Screening:** Universal newborn hearing screening will detect profound loss. Cascade testing of relatives must account for incomplete penetrance.

---

## 11. Outcome / prognosis

- **Life expectancy:** No effect on mortality has been reported. The disease is nonsyndromic.
- **Morbidity:** Lifelong profound deafness, plus possible vestibular hypofunction.
- **Prognostic factor:** Whether the cochlear nerve is present is decisive.
  - In 2018 subject 1, a cochlear implant gave *no measurable benefit*. Both subjects had absent 8th nerves and received auditory brainstem implants (PMID 29955957).
  - The Korean probands received bilateral cochlear implants (PMID 35012281). Outcome data were not retrieved.
- **Quality-of-life data:** No QoL instruments have been reported.

---

## 12. Treatment

- **Drugs, gene therapy, RNA therapy:** None exist. No clinical trials were found.
- **Hearing technology:**
  - NCIT:C157820 (Cochlear Implant): useful only if a cochlear nerve and a cochlear or common-cavity lumen are present.
  - Auditory brainstem implant: for cases with absent cochlear nerves (PMID 29955957). No NCIT term was found.
  - NCIT:C183182 (Hearing Aid): of little use in profound aplasia.
- **Supportive care:** Sign language, educational and communication support, and vestibular assessment and rehabilitation. This is general practice, not DFNA80-specific evidence.
- **Treatment algorithm:** CT and MRI to define the anatomy and the nerve, then a choice between cochlear implant and auditory brainstem implant. This is inferred from the case reports.
- **Pharmacogenomics:** Not applicable.

---

## 13. Prevention

- **Primary prevention:** None.
- **Genetic counselling** (NCIT:C15240, Genetic Counseling) should cover:
  - 50% transmission risk for carriers.
  - Markedly incomplete penetrance, so an unaffected carrier parent can still pass on a risk to future pregnancies.
  - A possible maternal-transmission bias (PMIDs 32585897, 35012281).
  - Risk of kidney or Müllerian agenesis in carrier relatives, given allelic disorders.
- **Prenatal or preimplantation testing:** Technically possible for a known familial variant, but predicting the phenotype is uncertain.
- **Secondary prevention:** Newborn hearing screening and early imaging.
- **Not applicable:** Vaccines, behavioural or environmental measures, and prophylaxis.

---

## 14. Other species / natural disease

- **OMIA:** No naturally occurring animal disease was found. OMIA was not specifically queried.
- **Orthologs:**
  - Mouse *Greb1l*: MGI:3576497, NCBI Gene 381157 ([MGI](https://www.informatics.jax.org/marker/MGI:3576497)), in NCBITaxon:10090 (Mus musculus).
  - Zebrafish *greb1l*: ZFIN ZDB-GENE-030131-4022, from an MGI link (not confirmed on ZFIN), in NCBITaxon:7955 (Danio rerio).
- **Zoonotic potential:** None.

---

## 15. Model organisms

- **Zebrafish *greb1l* sa16374 (p.Gln408*):**
  - Mutants lose innervation of the sensory epithelium. The model-derived summary gave 17/22 mutants with loss of the anterior crista nerve; this count was not checked verbatim (PMID 29955957).
  - Zebrafish knockdown or CRISPR also causes pronephric kidney defects (PMIDs 28739660, 29100090).
  - This model recapitulates the nerve defect, which matches the human eighth-nerve phenotype.
- **Mouse *Greb1l*:**
  - CRISPR knockout is embryonic lethal. Mutants lack kidneys and have genital-tract anomalies at E13.5: *"Analysis at E13.5 revealed lack of kidneys and genital tract anomalies"* (De Tomasi 2017, PMID 29100091).
  - MGI also lists heart defects and exencephaly.
  - Heterozygous mice have mild kidney and ureter defects (cited in PMID 32585897).
  - No mouse inner-ear phenotype has been published. This is a key gap, since heterozygous mice have not been shown to model DFNA80.
- **Human iPSC inner-ear organoids** (Zafeer et al. 2025, PMID 39786576):
  - The study used GREB1L knockout lines and lines carrying the patient p.Cys186Arg variant.
  - Quotes: *"we observed developmental aberrations in knockout lines compared to their isogenic controls"*; *"Patient-specific single nucleotide variants (SNVs) showed similar abnormalities as the knockout lines"*.
  - Abnormalities included smaller organoids, fewer otic vesicles and lower otic-vesicle marker expression.
  - This is the best current system for testing missense VUS.
- **Model limitations:**
  - Knockout lethality in mouse.
  - No heterozygous ear phenotype has been characterised.
  - Organoids model early otic development only.
  - The incomplete penetrance seen in humans has not been modelled.

---

### Key references
- [Schrauwen et al. 2018, *Hum Genet* 137:459–470](https://pmc.ncbi.nlm.nih.gov/articles/PMC6082420/) (PMID 29955957)
- [Schrauwen et al. 2020, *Genes* 11:687](https://pmc.ncbi.nlm.nih.gov/articles/PMC7349314) (PMID 32585897)
- [Kim et al. 2022, *Clin Exp Otorhinolaryngol* 15:115](https://pmc.ncbi.nlm.nih.gov/articles/PMC8901951) (PMID 35012281)
- [Adadey et al. 2022, *BMC Med Genomics* 15:237](https://pmc.ncbi.nlm.nih.gov/articles/PMC9648021/) (PMID 36357908)
- [Zafeer et al. 2025, *Hum Genet* 144:375](https://pmc.ncbi.nlm.nih.gov/articles/PMC12003500/) (PMID 39786576)
- Kari et al. 2020, *Ear Hear* (PMID 31985533)
- Zhao et al. 2024, *Prenat Diagn* (PMID 38285371)
- Chen et al. 2025, *J Otol* (PMID 41069697)
- Brophy et al. 2017, *Genetics* (PMID 28739660)
- De Tomasi et al. 2017, *AJHG* (PMID 29100091)
- Sanna-Cherchi et al. 2017, *AJHG* (PMID 29100090)
- Herlin et al. 2019, *Hum Reprod* (PMID 31424080)
- Jacquinet et al. 2020, *Clin Genet* (PMID 32378186)
- Jolly et al. 2023, *HGG Adv* (PMID 37124138)

Databases:
- [MedGen 1779667](https://www.ncbi.nlm.nih.gov/medgen/1779667)
- [GenCC](https://thegencc.org/genes/HGNC:31042)
- [ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:31042)
- [PanelApp](https://panelapp.genomicsengland.co.uk/panels/126/gene/GREB1L/)
- [MGI](https://www.informatics.jax.org/marker/MGI:3576497)
- UniProt Q9C091
- HGNC:31042
- EBI OLS4, for all ontology IDs

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 20 |
| On topic | 19 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 45 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 14 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 24 |
| Terms named correctly | 24 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0070602` (3 mentions), reported as "Disease Ontology"
- `MGI:3576497` (4 mentions)

### Terms the ontology service could not be reached for

13 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0011376` (1 mention)
- `HP:0011386` (1 mention)
- `HP:0001756` (1 mention)
- `HP:0000104` (1 mention)
- `HP:0003829` (1 mention)
- `HP:0012832` (1 mention)
- `GO:0090102` (1 mention)
- `GO:0014032` (1 mention)
- `CL:0011012` (1 mention)
- `UBERON:0001840` (1 mention)
- `UBERON:0002113` (1 mention)
- `NCIT:C157820` (1 mention)
- `NCBITaxon:7955` (1 mention)

### Terms whose obsolescence could not be checked

9 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0030998` (2 mentions)
- `MONDO:0019587` (1 mention)
- `HP:6000988` (1 mention)
- `HP:0000006` (1 mention)
- `UBERON:0001648` (1 mention)
- `UBERON:0004727` (1 mention)
- `NCIT:C183182` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:10090` (1 mention)

29 of 45 terms resolved to a current term; the rest could not be looked up either way.