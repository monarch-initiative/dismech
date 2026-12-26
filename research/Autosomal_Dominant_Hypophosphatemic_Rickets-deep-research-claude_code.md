---
provider: claude_code
cached: false
start_time: '2026-12-23T19:48:56.479243'
end_time: '2026-12-23T19:56:06.351736'
duration_seconds: 429.87
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Dominant Hypophosphatemic Rickets
  mondo_id: MONDO:0008660
  category: Mendelian
  causal_genes: FGF23
  omim_id: OMIM:193100
  synonyms: ADHR; autosomal dominant hereditary hypophosphatemic rickets; autosomal
    dominant hypophosphatemia; hereditary hypophosphatemic rickets, autosomal dominant;
    hypophosphatemic rickets, autosomal dominant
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
  web_search_requests: 13
  num_turns: 30
  total_cost_usd: 1.8447761200000004
  session_id: 63cf2c99-fadc-4038-be2c-105b5d6772af
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - mcp__plugin_pubmed_PubMed__search_articles
  tool_calls: 297
  retrieval_calls: 292
  assistant_text_blocks: 2
citation_count: 19
reference_validation:
  total_references: 45
  verified: 45
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 19
  quotes_valid: 19
  relevance_assessed: 45
  on_topic: 39
  validator_version: 0.8.0
term_validation:
  total_terms: 96
  verified: 83
  not_found: 0
  obsolete: 0
  unverifiable: 9
  confabulation_rate: 0.0
  labels_checked: 82
  labels_matching: 82
  not_configured: 4
  not_configured_terms:
  - ORPHA:89937
  - DOID:0050948
  - OMIA:003104
  - MGI:5305729
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Dominant Hypophosphatemic Rickets
- **MONDO ID:** MONDO:0008660 (if available)
- **Causal gene(s):** FGF23
- **OMIM:** OMIM:193100
- **Synonyms:** ADHR; autosomal dominant hereditary hypophosphatemic rickets; autosomal dominant hypophosphatemia; hereditary hypophosphatemic rickets, autosomal dominant; hypophosphatemic rickets, autosomal dominant
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Dominant Hypophosphatemic Rickets** covering all of the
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

The shell and PubMed calls were not permitted, so I'll use web search instead.

# Autosomal Dominant Hypophosphatemic Rickets (ADHR): Disease Characteristics Report

**Scope.** This report covers MONDO:0008660 (autosomal dominant hypophosphatemic rickets), OMIM 193100. The disease is caused by heterozygous gain-of-function variants in **FGF23**, HGNC:3680 (FGF23). A similarly named dominant disorder attributed to *SGK3* is a differential diagnosis here, not the subject.

**How the evidence was read**
- Most PubMed papers were read as abstracts through Europe PMC. Text in quotation marks is copied from those abstracts.
- Four papers were read in full or in large part: PMC7027502, PMC3219119, PMC8392413 and PMC13625649. Seton & Jüppner (PMC5103613) was read through NCBI's text service.
- Items marked † come from automated extraction of a page, not wording I confirmed. Check them before curation.
- gnomAD, GeneReviews and the Orphanet web page could not be read.

**Key points**
- ADHR variants make FGF23 resistant to inactivating cleavage. That alone is often not enough to cause disease.
- Iron deficiency raises FGF23 production and is the main known trigger. This explains incomplete penetrance, onset at menarche or around pregnancy, and remission.
- Oral iron normalized FGF23 in a five-completer pilot trial, making iron status both a diagnostic and a treatment target.
- Fewer than about 50 cases are published, so nearly all frequencies are imprecise.

---

## 1. Disease Information

**Overview.** ADHR is a hereditary renal phosphate-wasting disorder characterized by hypophosphatemia with rickets and/or osteomalacia ([Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0008660)). The defining description states: "Affected individuals have isolated renal phosphate wasting and inappropriately normal serum calcitriol concentrations." (PMID:9024275, 1997). It differs from X-linked hypophosphatemia (XLH) by incomplete penetrance, variable age at onset and occasional loss of the phosphate-wasting defect ([MedGen 83346](https://www.ncbi.nlm.nih.gov/medgen/83346)).

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0008660 (autosomal dominant hypophosphatemic rickets) | Monarch |
| OMIM (disease / gene) | 193100 / 605380 | Monarch; [HGNC](https://rest.genenames.org/fetch/symbol/FGF23) |
| Orphanet | ORPHA:89937 | Monarch |
| ICD-10 | E83.3 (broader code) | [Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/89937) |
| ICD-11 | 5C63.22 (broader code) | Orphadata |
| MeSH | C562791 | Monarch, Orphadata |
| UMLS / SNOMED CT | C0342642 / 237889002 | MedGen |
| DOID / GARD | DOID:0050948 / 0016781 | Monarch |

- **Parent term:** MONDO:0000044 (hereditary hypophosphatemic rickets).
- **Synonyms:** ADHR; autosomal dominant hypophosphatemia; autosomal dominant hereditary hypophosphatemic rickets; hereditary hypophosphatemic rickets, autosomal dominant; hypophosphatemic rickets, autosomal dominant (Monarch). MedGen also lists "vitamin D-resistant rickets, autosomal dominant".
- **Data provenance:** The information combines aggregated resources (OMIM, Orphanet, HPO) with kindred studies, small cohorts and case reports. None of it comes from EHR-scale data.

---

## 2. Etiology

**Primary cause.** The cause is genetic. The ADHR Consortium reported: "We identified missense mutations in a gene encoding a new member of the fibroblast growth factor (FGF) family, FGF23." (PMID:11062477, 2000).

**Genetic risk factors**
- Heterozygous *FGF23* variants at or next to the proteolytic cleavage site are causal (Section 4).
- Variant position influences severity: R179 variants present earlier than R176 variants (PMID:31486862).
- I found no validated modifier genes or GWAS loci.

**Environmental and physiological risk factors**
- **Iron deficiency** is the dominant factor. In a Chinese series, 7 of 11 symptomatic patients were iron deficient at onset (PMID:31486862).
- In a later analysis: "Ten patients had iron deficiency at the onset of ADHR, coinciding with menarche, menorrhagia, pregnancy" (PMID:32995940). Two further patients presented after abortion and pregnancy. Fourteen symptomatic patients were analysed.
- **Female sex** is over-represented among symptomatic carriers: 10 of 11 (90.9%) in PMID:31486862. Menstrual and pregnancy-related iron loss is the likely reason, which is an inference.

**Protective factors**
- Iron sufficiency appears protective (Sections 6 and 12).
- No protective genetic variants were found.

**Gene-environment interaction.** This is one of the clearest examples in Mendelian bone disease. From the knock-in mouse study: "late-onset ADHR is the product of gene-environment interactions" (PMID:22006328).

---

## 3. Phenotypes

Frequency categories are from the [HPO annotations for ORPHA:89937](https://ontology.jax.org/api/network/annotation/ORPHA:89937). OMIM-derived annotations carry no frequencies.

| Phenotype | Type | Frequency (Orphanet) | HPO term |
|---|---|---|---|
| Hypophosphatemia | Laboratory | Very frequent | HP:0002148 (Hypophosphatemia) |
| Increased urinary phosphate | Laboratory | Very frequent | HP:0003109 (Hyperphosphaturia) |
| Renal phosphate wasting | Laboratory | Not stated | HP:0000117 (Renal phosphate wasting) |
| Raised alkaline phosphatase | Laboratory | Frequent | HP:0003155 (Elevated circulating alkaline phosphatase concentration) |
| Low vitamin D | Laboratory | Frequent | HP:0100512 (Decreased circulating vitamin D concentration) |
| Iron deficiency anemia | Laboratory/clinical | Frequent | HP:0001891 (Iron deficiency anemia) |
| Rickets | Sign | Frequent | HP:0002748 (Rickets) |
| Osteomalacia | Sign | Frequent | HP:0002749 (Osteomalacia) |
| Leg bowing | Sign | Frequent | HP:0002979 (Bowing of the legs) |
| Growth delay | Sign | Frequent | HP:0001510 (Growth delay) |
| Short stature | Sign | Not stated | HP:0004322 (Short stature) |
| Bone pain | Symptom | Frequent | HP:0002653 (Bone pain) |
| Muscle weakness | Symptom | Frequent | HP:0001324 (Muscle weakness) |
| Fatigue | Symptom | Frequent | HP:0012378 (Fatigue) |
| Tooth abscess | Sign | Frequent | HP:0030757 (Tooth abscess) |
| Bone fracture | Sign | Occasional | HP:0020110 (Bone fracture) |
| Hypocalcemia | Laboratory | Very rare | HP:0002901 (Hypocalcemia) |

**Additional phenotypes from primary reports**
- HP:6000407 (Elevated circulating fibroblast growth factor 23 concentration). This is not constant: C-terminal FGF23 was at least 2 SD above normal in 10 of 42 mutation carriers (24%), and intact FGF23 in 3 of 34 (9%) (PMID:17227222).
- HP:0003701 (Proximal muscle weakness), with bilateral femoral neck and pubic insufficiency fractures, in a 22-year-old woman (PMID:30949368).
- HP:0001252 (Hypotonia), with length −4.08 SD, in a 17-month-old girl (PMID:34444516).
- HP:0004349 (Reduced bone mineral density). Mean Z-scores in symptomatic patients were −1.3 at L1–L4, −2.1 at the femoral neck and −1.85 at the total hip (PMID:36347435).
- HP:0001363 (Craniosynostosis). ADHR was among the causes in a 10-patient series of hypophosphatemic rickets with craniosynostosis (PMID:26824597). The abstract gives no ADHR-specific count.

**Genotype-specific frequencies** (PMID:31486862; Chinese patients pooled with seven earlier families)

| Feature | R179 variants | R176 variants | p |
|---|---|---|---|
| Median onset, years (range) | 1.0 (0.9–37.0) | 24.5 (1.2–57.0) | <0.05 |
| Rickets | 11/13 (84.6%) | 5/20 (25.0%) | <0.01 |
| Lower-limb deformity | 10/13 (76.9%) | 6/19 (31.6%) | <0.01 |

**Onset, severity and progression**
- Two groups were defined in the original kindred. Group 1 presented in adolescence or adulthood; group 2 presented in childhood, and some of its members lost the defect after puberty (PMID:9024275).
- Relevant terms are HP:0003593 (Infantile onset), HP:0011463 (Childhood onset), HP:0003621 (Juvenile onset) and HP:0003581 (Adult onset).
- Severity varies and can fluctuate with FGF23 and iron status.

**Quality of life**
- I found no ADHR-specific EQ-5D, SF-36 or PROMIS data.
- Case reports show substantial impact, including a year of lumbar pain before bilateral sacral insufficiency fractures were found (PMID:41165099) and loss of independent walking (PMID:42819971).

---

## 4. Genetic and Molecular Information

**Gene.** *FGF23*: HGNC:3680 (FGF23), NCBI Gene 8074, UniProt Q9GZV9, 12p13.32, MANE transcript NM_020638.3 ([HGNC](https://rest.genenames.org/fetch/symbol/FGF23)). Linkage first placed the locus on 12p13 in an 18-cM interval (PMID:9389727).

**Reported pathogenic variants** (all germline, heterozygous)

| Variant | Type | ClinVar classification | Evidence |
|---|---|---|---|
| c.526C>T, p.Arg176Trp | Missense | Pathogenic, single submitter (VCV001072118) | PMID:41165099 (de novo); PMID:42819971 |
| c.527G>A, p.Arg176Gln | Missense | Pathogenic, single submitter (VCV000005025) | PMID:23174215; PMID:12519781 |
| c.535C>T, p.Arg179Trp | Missense | Pathogenic/Likely pathogenic, multiple submitters (VCV000005026) | PMID:11737582 |
| c.536G>A, p.Arg179Gln | Missense | Pathogenic, multiple submitters (VCV000036135) | PMID:26186302; PMID:34444516 (de novo per full text) |
| p.Ser180Ile | Missense | No ClinVar record found | PMID:38493780 |
| c.515_529del, p.(Pro172_Arg176del) | In-frame deletion | Likely pathogenic, single submitter (VCV002681728) | PMID:42483273 (de novo) |
| chr12:4,370,559 G>T | Not specified in abstract | Not checked | PMID:40745420 (two sisters) |

ClinVar data were retrieved through [NCBI E-utilities](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=FGF23[gene]+AND+hypophosphatemic+rickets&retmode=json&retmax=50). The listing is not exhaustive.

**Functional consequence: gain of function through increased stability**
- "mutant FGF-23 proteins found in ADHR were resistant to the cleavage" (PMID:12130585; in vitro and in vivo).
- "missense mutations from ADHR kindreds are gain-of-function mutations that retain and increase" (PMID:12519781; excerpt from a longer sentence on biological potency).
- Ser180Ile "is the first pathogenic variant found outside the typical furin recognition sequence." (PMID:38493780). The Pro172_Arg176 deletion removes Arg176.

One point of disagreement: PMID:12519781 found the mutant more potent at comparable circulating levels. PMID:12130585 found similar potency after a single dose, which favors longer survival of the hormone over higher intrinsic activity.

**Other items**
- **Allele frequency:** gnomAD could not be queried, so no figure is given.
- **Modifier genes:** none established. *GALNT3* and *FAM20C* regulate FGF23 cleavage (Section 6) but I found no evidence that they modify ADHR.
- **Epigenetic information:** none found.
- **Chromosomal abnormalities:** not a recognized cause.

---

## 5. Environmental Information

- **Environmental factors:** iron deficiency, whatever its cause (Section 2). I found no evidence for toxins, radiation or occupational exposures.
- **Lifestyle:** dietary iron intake is plausibly relevant, but I found no dietary study in ADHR.
- **Iatrogenic exposure:** intravenous ferric carboxymaltose can cause severe, prolonged hypophosphatemia, and experts advise avoiding it in ADHR ([PMID:31834957](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7027502/)). In a trial of iron deficiency anemia without ADHR, phosphate fell below 2.0 mg/dL in 50.8% of ferric carboxymaltose recipients ([Wolf et al., JCI Insight, 2018](https://insight.jci.org/articles/view/124486/pdf)).
- **Infectious agents:** not applicable.

---

## 6. Mechanism and Pathophysiology

### Ordered causal chain

1. A heterozygous *FGF23* variant alters the R176-X-X-R179/S180 motif, which **leads to** loss of efficient cleavage by furin-type proteases. *Demonstrated in vitro* (PMID:11737582, PMID:12130585).
2. Reduced cleavage **results in** persistence of intact, active hormone. *Demonstrated in vitro and in animals.* At baseline this may cause no biochemical abnormality, because FGF23 production can be down-regulated. *Compensation is inferred*, supported by normal FGF23 in many carriers (PMID:17227222).
3. Iron deficiency **increases** *FGF23* transcription in bone. *Demonstrated in mice and cell culture* (PMID:22006328).
4. **Branch point:**
   - **4a. Normal FGF23:** the extra hormone is cleaved, so C-terminal fragments rise while intact FGF23 and phosphate stay normal.
   - **4b. ADHR variant:** cleavage fails, so intact FGF23 **rises**. *Demonstrated in mice* (PMID:22006328) *and supported by human correlations* (PMID:21880793).
5. Intact FGF23 **activates** the Klotho–FGFR1 receptor complex in the kidney. *Demonstrated* (PMID:17086194).
6. Receptor signaling **branches in the proximal tubule**:
   - **6a.** It **reduces** the sodium-phosphate cotransporter NaPi-2a, which causes renal phosphate wasting.
   - **6b.** It **suppresses** *Cyp27b1* and **induces** *Cyp24a1*, which lowers calcitriol or keeps it inappropriately normal. *Both demonstrated in mice* (PMID:22006328, PMID:15040831).
7. Both branches **converge on** chronic hypophosphatemia. The contribution of reduced intestinal phosphate absorption is *inferred*.
8. Hypophosphatemia **branches by tissue**:
   - **8a. Growth plate (children):** impaired apoptosis of hypertrophic chondrocytes **leads to** rickets, bowing and growth delay. *Demonstrated in other hypophosphatemic mouse models, inferred for ADHR* (PMID:15976027).
   - **8b. Mineralizing bone (all ages):** osteoid accumulates, which **causes** osteomalacia, pain and insufficiency fractures. *Demonstrated in ADHR mice; clinical link is inferred.*
   - **8c. Muscle:** weakness and fatigue. *Mechanism inferred.*
9. Iron repletion **reduces** FGF23 production, which **restores** phosphate in iron-deficient patients. *Demonstrated in a small trial* (PMID:31652009).

### Supporting detail

**Protein processing**
- "Fam20C directly phosphorylates FGF23 on Ser(180)" (PMID:24706917). This blocks O-glycosylation by GalNAc-T3 and promotes furin cleavage.
- GalNAc-T3 glycosylation has the opposite, protective effect: "the secretion of the phosphaturic factor fibroblast growth factor 23 (FGF23) requires O-glycosylation" (PMID:16638743).
- *GALNT3* loss causes the mirror-image disorder, familial tumoral calcinosis.
- Genes: HGNC:8568 (FURIN), HGNC:4125 (GALNT3), HGNC:22140 (FAM20C).
- Processes: GO:0016485 (protein processing), GO:0006493 (protein O-linked glycosylation).

**Iron sensing**
- In UMR-106 cells, the iron chelator deferoxamine raised *Fgf23* mRNA 12- and 20-fold at 48 hours (25 and 50 µM). MEK inhibition blocked more than 70% of the rise ([PMID:22006328](https://pmc.ncbi.nlm.nih.gov/articles/PMC3219119)).
- HIF-1α is also implicated by cell studies ([PMC5240191](https://pmc.ncbi.nlm.nih.gov/articles/PMC5240191), seen as a search summary only).
- Processes: GO:0010106 (cellular response to iron ion starvation), GO:0000165 (MAPK cascade).

**Receptor signaling.** "the concerted action of Klotho and FGFR1(IIIc) reconstitutes the FGF23 receptor." (PMID:17086194).
- Genes: HGNC:6344 (KL), HGNC:3688 (FGFR1).
- Process: GO:0008543 (fibroblast growth factor receptor signaling pathway).

**Phosphate and vitamin D**
- "FGF-23 regulates NaPi-2a independently of PTH and the serum 1,25(OH)2D level" (PMID:15040831; animal study).
- Processes: GO:0097291 (renal phosphate ion absorption), GO:0055062 (phosphate ion homeostasis), GO:0042359 (vitamin D metabolic process).
- Genes: HGNC:11019 (SLC34A1), HGNC:2606 (CYP27B1), HGNC:2602 (CYP24A1).

**Human iron–FGF23 relationship** (PMID:21880793; 37 ADHR subjects, 158 controls)

| Correlation with serum iron | ADHR | Controls |
|---|---|---|
| C-terminal FGF23 | r = −0.386, P<0.05 | r = −0.276, P<0.001 |
| Intact FGF23 | r = −0.602, P<0.0001 | No relationship |

This matches step 4: only ADHR subjects carry the iron effect through to the active hormone.

**Skeletal effect**
- HR-pQCT showed "decreased trabecular vBMD (-62.9 %, p = 0.003)" at the distal tibia in untreated patients (PMID:36347435; n=5).
- Processes: GO:0030282 (bone mineralization), GO:0001958 (endochondral ossification).

**Cell types:** CL:0000137 (osteocyte), CL:0000062 (osteoblast), CL:0002306 (epithelial cell of proximal tubule), CL:0000743 (hypertrophic chondrocyte).

**Not established.** I found no evidence for primary immune involvement. I found no ADHR-specific proteomic, metabolomic, lipidomic, single-cell, spatial or CRISPR-screen data.

---

## 7. Anatomical Structures Affected

| Level | Structure | Role |
|---|---|---|
| Organ, primary | UBERON:0002481 (bone tissue) | Source of FGF23 and main site of damage |
| Organ, primary | UBERON:0002113 (kidney) | Target organ; phosphate wasting |
| Organ, secondary | UBERON:0001091 (calcareous tooth) | Dental abscesses |
| Organ, secondary | UBERON:0001132 (parathyroid gland) | Possible hyperparathyroidism; seen in a mouse model (PMID:12519781) |
| System | UBERON:0001434 (skeletal system) | Rickets, osteomalacia, fractures |
| Tissue | UBERON:0004134 (proximal tubule) | Phosphate reabsorption |
| Tissue | UBERON:0004129 (growth plate cartilage) | Rachitic change in children |
| Tissue | UBERON:0008883 (osteoid) | Accumulates in osteomalacia |

- **Fracture sites reported:** UBERON:0000981 (femur), UBERON:0007119 (neck of femur), UBERON:0001275 (pubis) and the sacrum (PMID:30949368, PMID:41165099, PMID:42819971).
- **Subcellular sites:** GO:0005794 (Golgi apparatus), where cleavage regulation is thought to occur; GO:0005576 (extracellular region); GO:0031526 (brush border membrane), the usual site of NaPi-2a. These assignments draw on general biology, not on ADHR-specific localization studies.
- **Lateralization:** limb deformity is systemic. Bilateral femoral neck and bilateral sacral fractures are documented. No formal laterality data were found.

---

## 8. Temporal Development

**Onset**
- Orphadata lists infancy, childhood, adolescence and adulthood ([Orphadata](https://api.orphadata.com/rd-natural_history/orphacodes/89937)).
- Onset is usually insidious. Reported ages run from under 1 year to 57 years (PMID:31486862).

**Course**
- Chronic, variable and often fluctuating. There is no formal staging system.
- FGF23 and phosphate track disease activity: "Elevated FGF23 concentrations are associated with hypophosphatemia in ADHR" (PMID:17227222).

**Remission**
- *Spontaneous:* "After 4 years of treatment, at 5 years of age, the patient's ADHR resolved spontaneously." (PMID:34444516). That child also received oral iron, so iron may have contributed (inference).
- *Treatment-induced:* "We report an association between iron supplementation and a complete loss of biochemical ADHR phenotype" (PMID:26186302).
- *Relapse:* the same girl became severely hypophosphatemic (0.25 mmol/L) after iron was stopped in adolescence and menstrual loss developed ([PMID:31834957](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7027502/)).

**Critical periods:** early childhood growth, menarche, heavy menstrual bleeding, pregnancy and the period afterwards.

---

## 9. Inheritance and Population

**Epidemiology**

| Measure | Value | Source |
|---|---|---|
| Point prevalence | <1 per 1,000,000 | [Orphadata](https://api.orphadata.com/rd-epidemiology/orphacodes/89937) |
| Published cases | About 49 (2021); fewer than 50 (2025) | PMID:34444516 (full text); PMID:40745420 |
| Published pediatric cases | 11 (2021) | PMID:34444516 |
| Published kindreds | 13 (as of 2019) | PMID:31834957 |
| Incidence | No ADHR-specific estimate found | n/a |

A Japanese survey estimated 117 new cases per year of all FGF23-related hypophosphatemic disease combined (95% CI 75–160). Most were tumor-induced osteomalacia or XLH (PMID:26135520). True ADHR prevalence is probably underestimated, because carriers can be unaffected and some cases may be treated as simple osteomalacia. This is an inference.

**Inheritance:** HP:0000006 (Autosomal dominant inheritance). De novo variants are well documented (PMID:41165099, PMID:42483273).

**Penetrance:** HP:0003829 (Typified by incomplete penetrance).
- Of 20 Chinese carriers, 11 were symptomatic (55%, my calculation; PMID:31486862).
- A later series from the same first author analysed 14 symptomatic patients among 23 people with *FGF23* mutations. The series may overlap (PMID:32995940).
- Penetrance depends on age and iron status, so a single figure is misleading.

**Expressivity:** HP:0003828 (Variable expressivity). In a mother and son with R176Q: "Expression of this germ line mutation was strikingly different in both individuals" (PMID:23174215).

**Other items**
- **Sex ratio:** symptomatic disease is skewed toward females (10 of 11 in PMID:31486862). In the original kindred, all adult-onset patients were women† ([OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/193100)).
- **Geography:** cases are reported from North America, Europe, China, Japan, Turkey and elsewhere, with no clear ethnic predilection.
- **Anticipation, founder effects, germline mosaicism, consanguinity:** no evidence found. Consanguinity is not expected to matter for a dominant disorder.

---

## 10. Diagnostics

**Laboratory findings**

| Test | Typical result in active ADHR | Example |
|---|---|---|
| Serum phosphate | Low | 0.47 ± 0.14 mmol/L (R179); 0.57 ± 0.17 (R176) (PMID:31486862) |
| Tubular phosphate reabsorption | Low | 61.2% (PMID:42483273); 69% (PMID:34444516) |
| Alkaline phosphatase | High | 1453 IU/L in a toddler (PMID:42483273) |
| Calcium | Normal | 9.8 mg/dL (PMID:42483273) |
| 1,25-(OH)₂ vitamin D | Inappropriately normal | 47 pg/mL (PMID:42483273) |
| PTH | Often normal | 54.2 pg/mL (PMID:42483273) |
| Intact FGF23 | High or inappropriately normal in active disease; normal in remission | Median 172 pg/mL at trial baseline (PMID:31652009) |
| Iron, ferritin, transferrin saturation | Often low | Serum iron vs phosphate r = 0.7689 (PMID:32995940) |

**Interpretation of FGF23.** Measure FGF23 while the patient is hypophosphatemic, and interpret C-terminal results alongside iron status. In iron-deficient women without ADHR, "Iron deficiency was associated with markedly elevated cFGF23" while intact FGF23 was not raised (PMID:23505057). A normal FGF23 in a well carrier does not exclude ADHR.

**Imaging**
- Radiographs show rickets in children and insufficiency fractures in adults.
- DXA quantifies bone density. HR-pQCT has been used in research.
- NCIT terms: NCIT:C17262 (X-Ray), NCIT:C48789 (Dual X-ray Absorptiometry).

**Biopsy and electrophysiology.** Neither is routinely needed. In ADHR mice, osteoid surface was about 9-fold higher (PMID:22006328).

**Genetic testing**
- A multigene panel or exome covering the hypophosphatemia genes is a sensible first-line choice in isolated cases. Exome sequencing identified the 2026 in-frame deletion (PMID:42483273).
- Targeted *FGF23* testing suits relatives of a known carrier.
- Suggested genes: *FGF23, PHEX, DMP1, ENPP1, FAM20C, SLC34A1, SLC34A3, FGFR1, SGK3*. This list is my synthesis of the differential below.
- Karyotype, FISH, microarray, mitochondrial and repeat-expansion tests have no established role.
- NCIT terms: NCIT:C15709 (Genetic Testing), NCIT:C101295 (Whole Exome Sequencing).

**Clinical criteria.** I found no ADHR-specific consensus criteria. A practical working definition is renal phosphate wasting, plus non-suppressed FGF23, plus a pathogenic *FGF23* variant.

**Differential diagnosis**

| Condition | Distinguishing feature |
|---|---|
| MONDO:0020720 (X-linked hypophosphatemic rickets) | *PHEX*; X-linked; no typical late onset or remission |
| MONDO:0017324 (autosomal recessive hypophosphatemic rickets) | *DMP1* or *ENPP1*; recessive |
| MONDO:0018124 (Oncogenic osteomalacia) | Acquired; tumor present. ADHR should be tested for when no tumor is found, especially with iron deficiency (PMID:40745420) |
| MONDO:0009431 (hereditary hypophosphatemic rickets with hypercalciuria) | *SLC34A3*; high calcitriol, hypercalciuria, normal or low-normal FGF23 (PMID:16358215) |
| *SGK3*-associated dominant rickets | One kindred with five patients; no *FGF23* variant (PMID:31821448) |
| MONDO:0018919 (McCune-Albright syndrome) | Fibrous dysplasia; acquired FGF23 excess (PMID:38467164) |
| Intravenous iron- or alcohol-induced disease | Recovers after stopping the exposure (PMID:38467164) |

**Screening.** ADHR was not identified in any newborn screening program in this search. Cascade testing of relatives is reasonable because carriers can be protected by iron monitoring.

---

## 11. Outcome and Prognosis

- **Survival:** I found no survival or mortality statistics. Published cases do not suggest high mortality, and one patient was followed to age 85 (PMID:23174215).
- **Morbidity:** pain, fractures, deformity, short stature and reduced mobility. The 85-year-old had leg osteotomies in childhood and severe osteomalacia at 37 ([PMC5103613](https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC5103613/unicode)).
- **Recovery:** good potential when the trigger is corrected. One adult had "complete resolution of patient's symptoms and laboratory abnormalities" on calcitriol and phosphate (PMID:30949368).
- **Complications:** insufficiency fracture, fracture nonunion, dental abscess and treatment-related effects.
- **Prognostic factors:**
  - R179 versus R176 position (PMID:31486862).
  - Iron status. Serum phosphate correlated with ferritin (r = 0.5312) and transferrin saturation (r = 0.7875) (PMID:32995940).
  - Life stage, especially menarche and pregnancy.

---

## 12. Treatment

No drug was found to be licensed specifically for ADHR. Evidence consists of one small open-label trial, case reports and expert opinion.

### Oral iron
NCIT:C29049 (Ferrous Sulfate); CHEBI:75832 (iron(2+) sulfate (anhydrous))

**Pilot trial** (PMID:31652009; [NCT02233322](https://clinicaltrials.gov/study/NCT02233322), completed)
- Six adults enrolled and five completed 12 months. The registry lists an enrollment of eight.
- "The primary outcome was met by 4 of 5 (80%) subjects all by month 4" (at least a 20% fall in intact FGF23).
- Median intact FGF23 fell from 172 to 47 pg/mL at month 4 and 42 pg/mL at month 12.
- Median ferritin rose from 18.6 to 78.0 ng/mL.
- "Oral iron repletion normalized FGF23 and phosphorus in symptomatic, iron-deficient ADHR subjects."
- Limitations: no control group, very small, no posted registry results.

**Published dosing suggestions** (expert opinion, [PMID:31834957](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7027502/))

| Situation | Elemental iron |
|---|---|
| Carrier at risk, normal phosphate | 1–2 mg/kg for 3 months per year |
| Hypophosphatemic and iron deficient | 3–6 mg/kg, maximum 200 mg/day, for 3 months |

Ferritin is the suggested monitoring marker. Two trial participants who were already iron sufficient gained nothing, and their ferritin exceeded 200 µg/L, so iron should not be given without testing.

### Phosphate and active vitamin D
NCIT:C29288 (Potassium Phosphate/Sodium Phosphate); NCIT:C330 (Calcitriol); NCIT:C80258 (Alfacalcidol); CHEBI:17823 (calcitriol); CHEBI:31186 (alfacalcidol)

- This is conventional therapy. It replaces what is lost but does not correct FGF23 excess.
- Doses are borrowed from pediatric XLH guidance†: phosphate 20–60 mg/kg/day, calcitriol 20–50 ng/kg/day, alfacalcidol 25–40 ng/kg/day (PMID:39960858, 2025).
- In XLH, nephrocalcinosis is reported in 20–100% of conventionally treated children†, and hyperparathyroidism is a known risk (PMID:39960858). ADHR-specific rates were not found.
- "reduction and withdrawal of rickets medication should be attempted only after iron status has been optimized." (PMID:26186302).

### Burosumab
NCIT:C119744 (Burosumab); CHEBI:755802 (burosumab)

- An anti-FGF23 monoclonal antibody licensed for XLH but not for ADHR (PMID:31834957).
- The first full-length ADHR report describes a 19-year-old woman with R176W, iron-deficiency anemia and femoral nonunion (PMID:42819971, 2026):
  - Dose was 1 mg/kg every 4 weeks.
  - Outcome was "restoration of independent ambulation within four months".
  - Bone density rose by 11.7% (spine) and 14.2% (hip) at 5 months.
  - Transient hyperphosphatemia (1.61 mmol/L) followed a dose increase, and the dose was reduced.
- Revision surgery and iron treatment confound this result.
- An [Endocrine Abstracts case](https://www.endocrine-abstracts.org/ea/0110/ea0110ep191) by the same authors is probably the same patient and should not be counted twice.

### Surgery and supportive care
- Osteotomy for deformity, NCIT:C51903 (Osteotomy), and fixation of fractures. One adolescent needed bilateral sacroiliac fixation (PMID:41165099).
- Physiotherapy, NCIT:C15302 (Physical Therapy), and dental care are reasonable. No ADHR-specific outcome data were found.

### Suggested approach
This is a synthesis of the sources above, not a published guideline.
1. Confirm renal phosphate wasting and the *FGF23* variant.
2. Measure ferritin, serum iron and transferrin saturation in every patient, and look for a cause of iron loss.
3. If iron deficient, give oral iron. Avoid ferric carboxymaltose.
4. If symptoms or rickets are significant, add phosphate and active vitamin D. Taper as iron and phosphate recover, to avoid overtreatment.
5. Consider off-label burosumab only for severe, refractory disease in a specialist center.

**Gene, cell and RNA therapies; pharmacogenomics:** I found no ADHR trials or data.

---

## 13. Prevention

- **Primary prevention:** the variant cannot be prevented, but clinical disease may be. Experts propose keeping carriers iron replete (PMID:31834957). No trial has tested this.
- **Secondary prevention:** cascade genetic testing, then periodic phosphate, alkaline phosphatase and ferritin checks. Extra attention is warranted in infancy, at menarche, with heavy periods and around pregnancy. These intervals are my inference from the triggers.
- **Tertiary prevention:** treat iron deficiency early, monitor for treatment complications and avoid ferric carboxymaltose.
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling). Each child of a heterozygous carrier has a 50% chance of inheriting the variant, which follows from autosomal dominant inheritance. Clinical severity cannot be predicted reliably from a parent's course.
- **Prenatal or preimplantation testing:** technically possible once the familial variant is known. I found no ADHR-specific guidance.
- **Immunization, public health and vector measures:** not applicable.

---

## 14. Other Species and Natural Disease

- **Natural ADHR in animals:** none found. OMIA's only *FGF23* record is the opposite phenotype, hyperphosphatemic tumoral calcinosis in the Eurasian lynx, *Lynx lynx* (OMIA:003104-13125, first reported 2026; [OMIA search](https://omia.org/results?search_type=advanced&gene_symbol=FGF23)).
- **Orthologs** ([Monarch](https://api.monarchinitiative.org/v3/api/search?q=Fgf23&category=biolink:Gene&limit=20)):

| Species | NCBI Gene ID |
|---|---|
| NCBITaxon:10090 (Mus musculus) | 64654 |
| NCBITaxon:10116 (Rattus norvegicus) | 170583 |
| NCBITaxon:7955 (Danio rerio) | 494456 |
| Dog | 611773 |

- **Conservation:** the mouse protein carries the orthologous R176 residue, and mutating it reproduces the disease (PMID:22006328).
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

| Model | Type | Key findings | Source |
|---|---|---|---|
| *Fgf23*<sup>tm1.1Kew</sup> (R176Q) mouse | Knock-in | Needs a low-iron diet to develop hypophosphatemic osteomalacia | PMID:22006328; [MGI:5305729](https://www.informatics.jax.org/allele/MGI:5305729) |
| R176Q mouse, neonatal iron deficiency | Knock-in plus diet | Bone *Fgf23* mRNA rose more than 50-fold; phosphate lower than in wild-type pups | PMID:23873717 |
| Collagen-promoter *FGF23* mouse | Transgenic | Phosphate 1.91 vs 2.75 mmol/L; growth retardation, osteomalacia | PMID:14988389 |
| *Fgf23*-null mouse | Knockout | High phosphate and calcitriol; short lifespan | PMID:14966565 |
| Mutant FGF23 tumors in nude mice | Xenograft | Hypophosphatemia, low calcitriol, secondary hyperparathyroidism | PMID:12519781 |
| CHO, HEK293, UMR-106 cells | In vitro | Cleavage resistance; iron-chelation response | PMID:12130585; PMID:11737582; PMID:22006328 |

**Phenotype recapitulation.** "the ADHR mice on the low-iron diet had elevated intact and C-terminal Fgf23 with hypophosphatemic osteomalacia" (PMID:22006328). In the full text, osteoid surface was 56.6% against 6.2% in other groups, renal *Cyp27b1* fell 72.5% and *Cyp24* rose 10.8-fold. In neonates, "Iron repletion normalized most abnormalities." (PMID:23873717).

**Limitations**
- The strongest effects were in homozygous mice. Human disease is heterozygous, and heterozygous mice had milder hypophosphatemia.
- Severe dietary iron restriction may not match human deficiency.
- In neonates, wild-type pups also became hypophosphatemic, so that model is less specific to ADHR.
- Menstruation-related triggers cannot be modelled directly.

**Applications:** iron regulation of FGF23, FGF23 cleavage biology and testing of iron or anti-FGF23 therapies. MGI listed no strains of this allele as available through IMSR when checked.

---

## Recent Developments (2023–2026)

- **Bone microarchitecture (2023):** trabecular damage is most marked at weight-bearing sites (PMID:36347435).
- **Broader variant spectrum:** Ser180Ile (online 2024, PMID:38493780), a novel variant in two sisters (2025, PMID:40745420) and an in-frame deletion (2026, PMID:42483273). Laboratories should not restrict testing to residues 176 and 179.
- **First detailed burosumab report (2026):** PMID:42819971.
- **Expert review (2026):** "in autosomal dominant hypophosphatemic rickets due to FGF23 variants, iron deficiency drives the phenotype" (PMID:42412262).

---

## Evidence Gaps

- No reliable prevalence, penetrance, survival or quality-of-life estimates.
- No controlled trial of iron, phosphate plus calcitriol, or burosumab in ADHR.
- No tested protocol for monitoring or prophylactic iron in unaffected carriers.
- Mechanism of remission in childhood is unresolved beyond the iron hypothesis.
- **To verify before curation:** gnomAD frequencies, the protein-level name of chr12:4,370,559 G>T, and all items marked †.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 45 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 19 |
| Quoted claims found in source | 19 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 45 |
| On topic | 39 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 96 |
| Resolved | 83 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 9 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 82 |
| Terms named correctly | 82 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:89937` (4 mentions), reported as "Orphanet"
- `DOID:0050948` (1 mention)
- `OMIA:003104` (1 mention)
- `MGI:5305729` (3 mentions)

83 of 96 terms resolved to a current term; the rest could not be looked up either way.