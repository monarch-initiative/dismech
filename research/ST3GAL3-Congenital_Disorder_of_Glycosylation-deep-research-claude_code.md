---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T19:56:09.214128'
end_time: '2026-12-22T20:05:44.569550'
duration_seconds: 575.36
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ST3GAL3-Congenital Disorder of Glycosylation
  mondo_id: MONDO:0979317
  category: Mendelian
  causal_genes: ST3GAL3
  omim_id: not recorded
  synonyms: ST3GAL3-CDG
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
  total_cost_usd: 1.9108607350000006
  session_id: abfcd6c5-d700-4276-8a8c-91660ddb12b3
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  - Write
  tool_calls: 213
  retrieval_calls: 207
  assistant_text_blocks: 3
citation_count: 55
reference_validation:
  total_references: 49
  verified: 47
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.041
  quotes_checked: 14
  quotes_valid: 11
  quotes_unsupported: 3
  unsupported_quote_references:
  - DOI:10.3389/fped.2021.715151
  - PMID:42511980
  relevance_assessed: 47
  on_topic: 21
  unresolved_references:
  - DOI:10.3390/biomedicines14071506
  - DOI:10.1016/j.ajhg.2011.08.008
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 93
  verified: 86
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 74
  labels_matching: 74
  not_configured: 6
  not_configured_terms:
  - CCID:006279
  - EXT_ID:42511980
  - EXT_ID:21907012
  - OMIM:615006
  - MGI:1316659
  - RGD:68414
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ST3GAL3-Congenital Disorder of Glycosylation
- **MONDO ID:** MONDO:0979317 (if available)
- **Causal gene(s):** ST3GAL3
- **OMIM:** not recorded
- **Synonyms:** ST3GAL3-CDG
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ST3GAL3-Congenital Disorder of Glycosylation** covering all of the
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

Still waiting on the ClinGen case table and glycan-testing lookups; meanwhile I'm getting the iPSC and double-null mouse papers from other sources.

Items 1 to 6 are done, with some gaps: two full texts returned HTTP 500, and the item 6 search returned a different paper than the one requested.

**Source notes**
- Failed, not retried (HTTP 500, not a retryable status): `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3169827/fullTextXML` (Hu 2011) and `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10585812/fullTextXML` (Francisco 2023). Sending either again would likely fail the same way.
- The MDPI URL was not fetched. I used the Europe PMC full text of the same article (PMC13405802).
- Where a page was truncated, my reading of the unread part comes from a model summary, not verbatim text. Two of those summaries said ST3GAL3 was absent, but the verbatim text I did read mentions it (Fan 2026 and Ünsal 2026), so I treat those summaries as unreliable.
- Quotes from the non-preapproved sources are kept under 125 characters.

---

## 1) ClinGen gene-validity assertion (CCID:006279)

URL read: `https://search.clinicalgenome.org/kb/gene-validity/CGGV:assertion_e151129d-46fc-4f7e-a434-e423a3fb644b-2026-09-09T100000.000Z`

**Header:** ST3GAL3, HGNC:10866. Disease: complex neurodevelopmental disorder (MONDO:0100038). Classification **Definitive**, dated 09/09/2026, SOP v12, autosomal recessive. Expert panel: Intellectual Disability and Autism GCEP. Replication over time: YES. Contradictory evidence: NO. Originally evaluated 3 June 2020 as Moderate.

**Case-level variants table (9 probands, 11 variants).** The table has no zygosity column, so zygosity is "not stated" unless the text implies it. All probands are "Not Hispanic or Latino", and none is de novo.

| Proband label | PMID (year) | Variant(s), NM_006279.5 | Zygosity | Sex, age | Phenotypes (HPO) | Counted points |
|---|---|---|---|---|---|---|
| Khamirani proband | 34022416 (2021) | c.891+1del (splice); gDNA NC_000001.11:g.43920551del | not stated | M, 12 y | aggressive behavior, autistic behavior, delayed speech, global DD, hypotonia, seizure, severe ID | 2 (capped) |
| Farajollah proband (V.2) | 32666583 (2020) | c.1046C>T (p.Thr349Met), other type | not stated | F, 31 y | aggressive behavior, delayed speech, gait disturbance, language impairment, moderate ID (IQ 40) | 1 |
| Patient 1 of twin siblings | 31584066 (2020) | c.660C>A (p.Tyr220Ter), null | not stated | M, 18 mo | EEG abnormality, epileptic encephalopathy, global DD, hypotonia, seizure | 2 (capped) |
| Family M319, patient 381 (V:1) | 21907012 (2011) | c.1108G>T (p.Asp370Tyr), other type | not stated | M, 17 y | moderate ID (IQ 40) | 1 |
| Whitney proband | 37067065 (2023) | c.781C>T (p.Arg261Ter), null; c.302+1del (splice) | not stated | M, 12 y | absent speech, delayed speech, EEG abnormality, epileptic encephalopathy, global DD, hypotonia, inability to walk, seizure, strabismus, tube feeding | 2 (capped; raw 1 + 1) |
| Mahdiannasser patient DRE-6 | 36127562 (2022) | c.801del (p.Glu268ArgfsTer?), null | not stated | F, 2 y | EEG abnormality, frontal cortical atrophy, global DD, microcephaly, seizure | 2 (capped) |
| Family M096, patient VI:8 | 21907012 (2011) | c.38C>A (p.Ala13Asp), other type | not stated | F, 35 y | moderate ID (IQ 40) | 1 |
| Hu 2024 proband | 37938134 (2024) | c.809G>A (p.Arg270Gln), other type (0.5); c.921dup (p.Thr308AspfsTer8), null (1.5) | not stated (title says "biallelic") | M, 17 mo | EEG abnormality, epileptic encephalopathy, seizure, severe global DD, vesicoureteral reflux; normal brain MRI | 2 (capped) |
| Patient 4696 | 23252400 (2013) | c.958G>C (p.Ala320Pro), other type | not stated (homozygosity mapping in a consanguineous family) | M, 2 y | epileptic encephalopathy, epileptic spasms, hypotonia, hypsarrhythmia, seizure, severe global DD | 1 |

- Total proband points: 14.00 raw, 12.00 counted (the case-level maximum).
- Several entries say "consanguineous" in the free text (Khamirani, Farajollahi, M319, M096, Patient 4696).

**Entry for PMID 36127562 (Mahdiannasser et al., 2022):**
- Proband "Mahdiannasser patient DRE-6". Variant NM_006279.5(ST3GAL3):c.801del (p.Glu268ArgfsTer?), predicted null.
- Female, age 2 years. HPO: EEG abnormality, frontal cortical atrophy, global DD, microcephaly, seizure.
- Free text: "Cohort study of drug-resistant epilepsy in Iran". "Negative metabolic screening".
- Method: exome sequencing. Functional data: No. De novo: No. Score 2 (raw 3), capped at 2.
- Per the summary, this case is one of five new cases added at the 2026 reevaluation.

**Segregation (3 families, total LOD 13.71, 3 points):**
- M319 (Hu 2011): 4 affected, 3 unaffected, published LOD 4.2.
- Palestinian family (Edvardson 2013, PMID 23252400): 4 affected, 4 unaffected, calculated LOD 2.31.
- M096 (Hu 2011): 8 affected, published LOD 7.2.

**Experimental evidence (2.5 points):**
- Yoo 2015, PMID 25846372 (St3gal3-null mice): 1 point of 2.
- van Diepen 2018, PMID 30089820 (patient iPSC, A320P): 1 point.
- Penati 2026, PMID 41751318 (enzymatic assay): 0.5 point.
- Penati's assay found "no detectable enzymatic activity" for the variants tested, except p.A13D, which "retains approximately 10%" of normal activity.

**Evidence summary (short quotes):**
- "Eleven variants (5 missense, 2 nonsense, 2 splice, and 2 frameshift)... reported in nine probands in eight publications"
- "cannot be formally documented in the curation because the report lacks a PMID" (the homozygous frameshift case, Manoochehri 2024)
- "the classification increased from Moderate to Definitive with the addition of five new cases"
- The lumping rationale notes "Assertion, Phenotypic Variability" and says the GCEP chose "Complex neurodevelopmental disorder" because of the wide phenotypic range.
- Typo: the lumping PMID list shows "233252400" for 23252400.

---

## 2) Montavoci et al. 2026 (PMID 42511980)

- Title: "Congenital Disorders of Glycosphingolipid Biosynthesis: Ultrarare Severe Syndromes or Relatively Frequent Mild Neurocognitive Illnesses?" Biomedicines 2026; 14(7):1506. doi 10.3390/biomedicines14071506.
- PMCID PMC13405802. Open access, CC BY. Authors: Montavoci L, Dei Cas M, Penati S, Trinchera M.
- Abstract mentions ST3GAL3 once, saying "Defective variants of the sialyltransferase ST3GAL3... have been reported and proposed to impair GSL biosynthesis."

**ST3GAL3 content (verbatim body text, read in full):**
- Variants: none named (no HGVS).
- Patients: none counted.
- Diagnosis: "ST3GAL3-CDG, a rare but well-characterized epileptic encephalopathy, arises from defective variants in the sialyltransferase ST3GAL3."
- "ST3GAL3-CDG is most commonly reported as a severe developmental epileptic encephalopathy associated with complete loss of enzyme activity."
- One milder case: "a patient carrying a variant retaining measurable activity... presented only non-syndromic intellectual disability."
- The review notes ST3GAL3 KO mice "appear largely healthy" and that "Do carriers of partially active ST3GAL3 manifest solely intellectual disability?" is an open question.
- Transferrin: not mentioned.
- Therapy: not mentioned.
- The cited ST3GAL3 papers (refs 25 to 27) are Hu 2024 (PMID 37938134), Whitney 2023 (PMID 37067065), and Penati 2026 (PMID 41751318). I took these from the model-summarized reference list.

---

## 3) Europe PMC search "ST3GAL3-CDG" (12 hits, all returned)

1. 41751318, Penati S et al., 2026. "Specific Detection of Sialyltransferase ST3GAL3 Towards Lipid Acceptors by Liquid Chromatography Coupled with Tandem Mass Spectrometry Indicates Total Loss of Enzyme Activity in ST3GAL3 Pathogenic Variants." PMCID PMC12938345.
2. 42511980, Montavoci L et al., 2026. "Congenital Disorders of Glycosphingolipid Biosynthesis..." PMCID PMC13405802.
3. 42511652, Mól AR et al., 2026. "Diagnosis of Congenital Disorders of Glycosylation Type II Subtypes Through Comprehensive N-Glycan Profiling by Mass Spectrometry." PMCID PMC13411261.
4. 33554500, Jaeken J, 2020. "Congenital disorders of glycosylation: A multi-genetic disease family with multiple subcellular locations." PMCID PMC8518092.
5. 35955863, Brasil S et al., 2022. "Systematic Review: Drug Repositioning for Congenital Disorders of Glycosylation (CDG)." PMCID PMC9369176.
6. 33440761, Paprocka J et al., 2021. "Congenital Disorders of Glycosylation from a Neurological Perspective." PMCID PMC7827962.
7. 31284408, Indellicato R, Trinchera M, 2019. "The Link between Gaucher Disease and Parkinson's Disease Sheds Light on Old and Novel Disorders of Sphingolipid Metabolism." PMCID PMC6651136.
8. 40576648, Jáñez Pedrayes A et al., 2025. "Glycosphingolipid synthesis is impaired in SLC35A2-CDG and improves with galactose supplementation." PMCID PMC12204976.
9. 39975416, Ünsal Y, Özön ZA, 2026. "Endocrine Implications of Congenital Disorders of Glycosylation." PMCID PMC12989901.
10. 38653092, Ng BG et al., 2024. "Clinical and biochemical footprints of congenital disorders of glycosylation: Proposed nosology." PMCID PMC11251693.
11. 30740408, Chang IJ, He M, Lam CT, 2018. "Congenital disorders of glycosylation." PMCID PMC6331365.
12. 24643038, Krasnewich D, 2014. "Human glycosylation disorders." PMCID PMC12928325.

Most of these are general CDG reviews. None of the search hits is the Hu 2011 paper or the ClinGen-cited Manoochehri 2024 paper.

---

## 4) Transferrin, treatment, and patient numbers in ST3GAL3-CDG reviews

Search fetched: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(%22ST3GAL3%22%20AND%20transferrin%20AND%20CDG%20AND%20OPEN_ACCESS:y)&format=json&pageSize=25&resultType=lite`. It returned 13 hits, including Francisco 2023 (PMID 37858231, PMC10585812), which could not be retrieved (HTTP 500).

**Montavoci 2026 (PMID 42511980):** Verbatim text covers it fully. Transferrin: not discussed. Treatment: not discussed. Patient numbers: none. See item 2.

**Paprocka 2021 (PMID 33440761, PMC7827962):**
- Verbatim: Table 1 lists "ST3GAL3-CDG, #615006" with "ST3GAL3, EIEE-15", first described by "Edvardson et al., 2013b".
- Verbatim intro: "The basic test in the diagnosis of N-glycosylation disorders is the determination of transferrin isoforms." This is general, not ST3GAL3-specific.
- Section 2.1.8 (ST3GAL3-CDG) is known only from the model summary, and the last ~120,000 characters were not read at all. Per that summary:
  - Transferrin isoforms for ST3GAL3 are not discussed.
  - Treatment is antiseizure drugs only, chosen by seizure type. Indellicato 2020 (two siblings): "VPA and CLB turned out to be effective."
  - Edvardson 2013 (Palestinian family): three patients were treated with VGB, ACTH, VPA, CLB, or LEV.
  - Patient numbers: 2 siblings (Indellicato) and 4 family members (Edvardson), with 3 described in the treatment regimen.
  - PMIDs for these patients are not visible.

**Ünsal & Özön 2026 (PMID 39975416, PMC12989901):**
- Verbatim, in "Clinical Findings": "Some CDGs affect only a single organ system... brain in ST3GAL3-CDG, TUSC3-CDG."
- The summary claimed ST3GAL3 was absent from the text, which the verbatim text contradicts.
- Transferrin, treatment, and patient numbers for ST3GAL3: not found in the verbatim portion. The last ~92,000 characters were not read.

**Fan et al. 2026 (PMID 42689126, PMC13536898), "Glycosylation disorders in pediatric epilepsy":**
- Verbatim, Section 2.1: "defects in their biosynthesis (deficiency of glycosyltransferase ST3GAL5, ST3GAL3 and B4GALNT1) are associated with early-onset epileptic encephalopathy."
- Its Table 1 (CDG epilepsy subtypes) has no ST3GAL3 row.
- Transferrin, treatment, and patient numbers for ST3GAL3: not found. The last ~42,000 characters were not read.

Summary across the reviews: none of the readable reviews gives a serum transferrin isoform result for ST3GAL3-CDG, and none reports ST3GAL3-specific treatment beyond the antiseizure drug notes in Paprocka's summarized section.

---

## 5) Hu et al. 2011 (PMID 21907012), "ST3GAL3 mutations impair the development of higher cognitive functions"

- Metadata from Europe PMC: Am J Hum Genet 2011; 89(3):407-414. doi 10.1016/j.ajhg.2011.08.008. PMCID PMC3169827.
- Full text: not retrieved (HTTP 500). Only the abstract is available.
- Abstract: "Two different missense changes in ST3GAL3 cosegregate with the disease but were absent in more than 1000 control chromosomes."
- Abstract: the mutations "cause ER retention of the Golgi enzyme and drastically impair ST3Gal-III functionality."
- Not available from this source: transferrin/IEF tests, residual activity percentages, brain expression, and enzyme localization details.
- Secondhand (ClinGen's description, not verified): p.A13D showed catalytic activity "similar to the wild-type" in CHO cells. p.D370Y showed no activity and reduced secretion. This conflicts with Penati 2026 (about 10% for A13D) and Indellicato 2020 (25% in HEK293T).

---

## 6) Manoochehri, ST3GAL3 autistic behaviour frameshift paper (Gene Reports 2024)

The search `"Manoochehri" ST3GAL3` did **not** return the Gene Reports 2024 paper. It returned one result: Manoochehri J et al., 2021, *Hum Genome Var* 8:33 (PMID 34385424, PMCID PMC8361121, doi 10.1038/s41439-021-00164-8). That paper is about **ST3GAL5**, not ST3GAL3: "A novel frameshift pathogenic variant in ST3GAL5 causing salt and pepper developmental regression syndrome (SPDRS): A case report."

I did not construct a DOI-based query. The ClinGen page cites the Gene Reports paper as "Manoochehri et al., 2024, doi:10.1016/j.genrep.2024.101892" and says it "lacks a PMID", so it may not be indexed in Europe PMC. Its abstract is not available from this source. Searching by title on the journal's site, or using the DOI in a browser, would be the next step.

---

**URLs actually read (final):**
- https://search.clinicalgenome.org/kb/gene-validity/CGGV:assertion_e151129d-46fc-4f7e-a434-e423a3fb644b-2026-09-09T100000.000Z
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42511980&format=json&resultType=core
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13405802/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(%22ST3GAL3-CDG%22)&format=json&pageSize=50&resultType=lite
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(%22ST3GAL3%22%20AND%20transferrin%20AND%20CDG%20AND%20OPEN_ACCESS:y)&format=json&pageSize=25&resultType=lite
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7827962/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12989901/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13536898/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:21907012&format=json&resultType=core
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Manoochehri%22%20ST3GAL3&format=json&resultType=core

**Failed, not retried:**
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3169827/fullTextXML (HTTP 500)
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10585812/fullTextXML (HTTP 500)

# ST3GAL3-Congenital Disorder of Glycosylation (ST3GAL3-CDG): Research Report

**Scope.** This report covers MONDO:0979317 (ST3GAL3-congenital disorder of glycosylation), caused by biallelic germline variants in **ST3GAL3**, HGNC:10866 (ST3GAL3). The record has no direct OMIM number. I treat the two OMIM phenotypes that Orphanet maps as narrower (DEE15 and MRT12) as parts of one disease, as ClinGen does.

**Evidence limits.**
- Fewer than about 30 patients appear to be published, so all frequencies are small-number estimates.
- I read these only as abstracts or secondary summaries: Hu 2011, Edvardson 2013, Indellicato 2020, Farajollahi 2020, Khamirani 2021, van Diepen 2018 and Yoo 2015.
- I read Whitney 2023, Hu 2024 and Rivero 2021 as partial full text.
- OMIM and gnomAD pages could not be retrieved.
- Quotes are short verbatim extracts.

---

## 1. Disease Information

**Overview.** ST3GAL3-CDG is an ultra-rare autosomal recessive neurodevelopmental disorder caused by loss of the Golgi enzyme ST3Gal-III. It ranges from non-syndromic intellectual disability to a severe infantile developmental and epileptic encephalopathy (DEE) with epileptic spasms ([PMID:21907012](https://pubmed.ncbi.nlm.nih.gov/21907012/); [PMID:23252400](https://pubmed.ncbi.nlm.nih.gov/23252400/); [PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/)).

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0979317 (ST3GAL3-congenital disorder of glycosylation); parent MONDO:0017740 (disorder of protein N-glycosylation) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0979317) |
| Orphanet | 697734 | Same |
| UMLS / MedGen | C6012279 / 1897230 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1897230) |
| ICD-11 | 5C54.0 (broader category, not disease-specific) | [Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/697734) |
| OMIM phenotypes (narrower) | 615006 (DEE15); 611090 (MRT12) | [Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/697734); [UniProt Q11203](https://rest.uniprot.org/uniprotkb/Q11203.txt) |
| OMIM gene | 606494 | [HGNC](https://rest.genenames.org/fetch/symbol/ST3GAL3) |
| ICD-10, MeSH | No specific code retrieved | – |

- **Related Mondo terms:** MONDO:0014003 (developmental and epileptic encephalopathy, 15) and MONDO:0012612 (intellectual developmental disorder, autosomal recessive 12).
- **Synonyms:** ST3GAL3-CDG; ST3GAL3-related congenital disorder of glycosylation; ST3GAL3-related carbohydrate deficient glycoprotein syndrome ([Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/697734)). For the epileptic form, DEE15 and EIEE15; for the intellectual disability form, MRT12.
- **Lumping:** ClinGen curates the gene under MONDO:0100038 (complex neurodevelopmental disorder). It combines both OMIM entries because it found "no difference in molecular mechanism or inheritance pattern" ([ClinGen, 9 Sep 2026](https://search.clinicalgenome.org/kb/gene-validity/CGGV:assertion_e151129d-46fc-4f7e-a434-e423a3fb644b-2026-09-09T100000.000Z)).
- **Source of information:** published case reports and families plus aggregated resources. I found no registry, EHR cohort or natural history study.

---

## 2. Etiology

- **Cause:** monogenic, from biallelic germline loss-of-function or severely hypomorphic ST3GAL3 variants. ClinGen rates validity **Definitive** (autosomal recessive; 9 September 2026), up from Moderate in 2020. It scored 9 probands, 11 variants and 3 segregating families with a summed LOD of 13.71 ([ClinGen](https://search.clinicalgenome.org/kb/gene-validity/CGGV:assertion_e151129d-46fc-4f7e-a434-e423a3fb644b-2026-09-09T100000.000Z)).
- **Risk factors:** parental consanguinity, reported in several families including Iranian and Palestinian pedigrees (same ClinGen record; [PMID:32666583](https://pubmed.ncbi.nlm.nih.gov/32666583/)). No environmental risk factor was found.
- **Genetic protective factors:** none proven. Penati et al. hypothesize that minimal residual enzyme activity protects against the severe form ([PMID:41751318](https://doi.org/10.3390/biomedicines14020419)).
- **Environmental protective factors and gene-environment interactions:** no data found.

**Associations that are not this disease.** These concern common or heterozygous variation and should not be recorded as CDG features:
- ADHD candidate gene ([PMID:32046534](https://pubmed.ncbi.nlm.nih.gov/32046534/)).
- Gene-based hit for childhood aggression ([PMID:34330890](https://pubmed.ncbi.nlm.nih.gov/34330890/)).
- Rare-variant association with Parkinson's disease, Pfdr = 0.04 ([PMID:42272075](https://pubmed.ncbi.nlm.nih.gov/42272075/)).

---

## 3. Phenotypes

**Headline data.** A 2023 review found 24 published cases, of which 12 had seizure information. Epilepsy was diagnosed in 8 of those 12 (67%), with a median onset of 5.5 months. "Most children (n = 6, 75%) had seizures despite anti-seizure medication treatment." ([PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/)). The 67% figure excludes cases with no seizure data, so it may overestimate the true rate.

| Phenotype | HPO term | Onset, severity, course | Frequency or evidence |
|---|---|---|---|
| Intellectual disability | HP:0001249 (Intellectual disability); HP:0010864 (Severe intellectual disability) | Childhood recognition; reported IQ about 25–55 in the missense families | Core feature ([PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/)) |
| Global developmental delay | HP:0001263 (Global developmental delay); HP:0011344 (Severe global developmental delay) | Infancy; severe in DEE | 4/4 in the A320P family ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:615006)) |
| Seizures | HP:0001250 (Seizure) | Usually infancy; later onset at 2.5–5 years reported | 8/12 ([PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/)) |
| Epileptic spasms | HP:0011097 (Epileptic spasm) | Infancy; severe | 4/4 in the A320P family ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:615006)) |
| Epileptic encephalopathy | HP:0200134 (Epileptic encephalopathy) | Infancy | 4/4 in the A320P family (same) |
| Hypsarrhythmia | HP:0002521 (Hypsarrhythmia) | Infancy | All four A320P patients ([PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/)) |
| Atonic seizures | HP:0010819 (Atonic seizure) | Infancy | 2/4 ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:615006)) |
| Tonic seizures | HP:0032792 (Tonic seizure) | Infancy to childhood | 1/4 (same); also both brothers in [PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/) |
| Myoclonic seizures | HP:0032794 (Myoclonic seizure) | Infancy | 1/4 ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:615006)) |
| Bilateral tonic-clonic seizures | HP:0002069 (Bilateral tonic-clonic seizure) | Infancy | 1/4 (same) |
| Focal seizures | HP:0007359 (Focal-onset seizure) | 6 months to 5 years | Chinese patient and both brothers ([PMID:37938134](https://pubmed.ncbi.nlm.nih.gov/37938134/); [PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/)) |
| Hypotonia | HP:0001252 (Hypotonia) | Infancy | Recurrent; no denominator |
| Motor delay; inability to walk | HP:0001270 (Motor delay); HP:0002540 (Inability to walk) | Variable; one brother walks, the other cannot walk unsupported | Recurrent ([PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/)) |
| Speech impairment | HP:0000750 (Delayed speech and language development); HP:0001344 (Absent speech) | Persistent | Recurrent |
| Autistic behavior | HP:0000729 (Autistic behavior) | Childhood | c.936+1delG patient ([ClinGen](https://search.clinicalgenome.org/kb/gene-validity/CGGV:assertion_e151129d-46fc-4f7e-a434-e423a3fb644b-2026-09-09T100000.000Z)); a further frameshift report ([doi:10.1016/j.genrep.2024.101892](https://doi.org/10.1016/j.genrep.2024.101892), title only) |
| Repetitive behavior | HP:0000733 (Motor stereotypy) | Childhood | First noted in [PMID:34022416](https://pubmed.ncbi.nlm.nih.gov/34022416/) |
| Aggression | HP:0000718 (Aggressive behavior) | Childhood to adult | c.936+1delG patient and Thr235Met family ([PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/)) |
| Gait disturbance and loss of skills | HP:0001288 (Gait disturbance); HP:0002376 (Developmental regression) | Adults in one family | Thr235Met family (same) |

**Isolated findings.** Each is reported in one or two patients, and causality is unproven:
- Tremor, HP:0001337 (Tremor); spasticity, HP:0001257 (Spasticity); strabismus, HP:0000486 (Strabismus).
- Feeding difficulty needing a tube, HP:0011968 (Feeding difficulties); reflux, HP:0002020 (Gastroesophageal reflux); recurrent infections, HP:0002719 (Recurrent infections).
- Kyphosis, HP:0002808 (Kyphosis); brachydactyly, HP:0001156 (Brachydactyly).
- All of the above are from [PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/).
- Vesicoureteral reflux, HP:0000076 (Vesicoureteral reflux) ([PMID:37938134](https://pubmed.ncbi.nlm.nih.gov/37938134/)).
- Microcephaly and frontal cortical atrophy in one patient ([ClinGen](https://search.clinicalgenome.org/kb/gene-validity/CGGV:assertion_e151129d-46fc-4f7e-a434-e423a3fb644b-2026-09-09T100000.000Z), citing [PMID:36127562](https://pubmed.ncbi.nlm.nih.gov/36127562/)).

**Quality of life.** No EQ-5D, SF-36 or similar data were found. Reported impacts include dependence for daily activities, non-verbal communication, wheelchair or walker use, and gastrostomy feeding ([PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/)).

---

## 4. Genetic and Molecular Information

**Gene.** ST3GAL3 is at 1p34.1. Its MANE Select transcript is NM_006279.5, and previous symbols are SIAT6 and MRT12 ([HGNC](https://rest.genenames.org/fetch/symbol/ST3GAL3)). The protein is a 375-residue single-pass type II membrane protein of the Golgi ([UniProt Q11203](https://rest.uniprot.org/uniprotkb/Q11203.txt)).

### Reported variants

Penati et al. 2026 state that thirteen variants have been reported. They measured activity in transfected HEK-293T cells, using NM_006279.5 numbering ([PMID:41751318](https://doi.org/10.3390/biomedicines14020419)).

| Variant (as published) | Type | Clinical picture | Activity (Penati 2026) |
|---|---|---|---|
| c.38C>A, p.Ala13Asp | Missense | Non-syndromic ID; 8 patients | About 10% |
| c.1108G>T, p.Asp370Tyr | Missense | Non-syndromic ID; 4 patients | None detected |
| c.958G>C, p.Ala320Pro | Missense, sialyl motif | West syndrome evolving to Lennox-Gastaut; 4 patients | None detected |
| c.660C>A, p.Tyr220* | Nonsense | Severe infantile epilepsy; twins | None detected |
| c.704C>T, p.Thr235Met (= p.Thr349Met on NM_006279.5) | Missense | Severe ID, no seizures recorded; 4 patients | None detected |
| c.936+1delG (= c.891+1del on NM_006279.5) | Splice | ID, epilepsy, autism; 1 patient | Not shown under this name |
| c.302del, p.Phe102Serfs*34 with c.781C>T, p.Arg261* | Frameshift + nonsense | Childhood-onset, treatable epilepsy; 2 brothers | None detected for either |
| c.809G>A, p.Arg270Gln with c.921dupG, p.Thr308fs*8 | Missense + frameshift | DEE; 1 patient | None detected for either |
| c.801del, p.Glu268Argfs | Frameshift | Drug-resistant epilepsy, microcephaly; 1 patient | Not shown under this name |

Clinical sources: [PMID:21907012](https://pubmed.ncbi.nlm.nih.gov/21907012/), [PMID:23252400](https://pubmed.ncbi.nlm.nih.gov/23252400/), [PMID:31584066](https://pubmed.ncbi.nlm.nih.gov/31584066/), [PMID:32666583](https://pubmed.ncbi.nlm.nih.gov/32666583/), [PMID:34022416](https://pubmed.ncbi.nlm.nih.gov/34022416/), [PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/), [PMID:37938134](https://pubmed.ncbi.nlm.nih.gov/37938134/), [PMID:36127562](https://pubmed.ncbi.nlm.nih.gov/36127562/) and the ClinGen case table. The transcript equivalences are my mapping, made by matching the same papers across sources. Penati et al. also found no activity for p.Leu155_Cys157del and p.Glu357Argfs*14, whose clinical sources I did not trace.

**Curation cautions**
- Numbering differs between transcripts, so normalize to NM_006279.5 before loading.
- ClinGen lists the brothers' first variant as c.302+1del (splice), while Whitney et al. report c.302del (frameshift). Check this against the primary paper.

**Classification.** In the Chinese patient, p.Thr308fs*8 was rated likely pathogenic and p.Arg270Gln a variant of uncertain significance ([PMID:37938134](https://pubmed.ncbi.nlm.nih.gov/37938134/)). That rating predates the 2026 assay showing no detectable p.Arg270Gln activity. A ClinVar search returned 21 records matching the pathogenic filter among 447 ST3GAL3 records. That total may include large multi-gene deletions ([ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/?term=ST3GAL3%5Bgene%5D)).

**Allele frequency.** The two Chinese variants were absent from dbSNP, 1000 Genomes, ExAC and gnomAD ([PMID:37938134](https://pubmed.ncbi.nlm.nih.gov/37938134/)). The original missense variants were "absent in more than 1000 control chromosomes" ([PMID:21907012](https://pubmed.ncbi.nlm.nih.gov/21907012/)). I could not retrieve gene-level constraint.

**Origin and consequence.** Variants are germline and act by loss of function. No gain-of-function or dominant-negative evidence was found.

**Genotype–phenotype relationship.** This is suggestive but unproven.
- *For:* the 2026 authors link p.Ala13Asp's residual activity to its non-epileptic phenotype.
- *Against:* p.Asp370Tyr and p.Thr235Met also show no detectable activity, yet they were reported in families with non-syndromic ID. The brothers with two truncating variants had comparatively mild, treatable epilepsy. Residual activity alone therefore does not explain severity.
- *Assay conflict:* p.Ala13Asp has been described as similar to wild type in CHO cells, about 25% in HEK293T cells and about 10% in 2026. The first two values are secondhand, from ClinGen's description.

**Modifier genes, epigenetic changes, chromosomal abnormalities.** No disease-specific data were found. A birth DNA methylation probe in ST3GAL3 was linked to ADHD trajectories, but no such probe association persisted at age 7 ([PMID:27217153](https://pubmed.ncbi.nlm.nih.gov/27217153/)).

---

## 5. Environmental Information

No environmental, lifestyle or infectious cause was found. In one brother, a breakthrough seizure occurred during illness ([PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/)). This is a single observation, not an established trigger.

---

## 6. Mechanism and Pathophysiology

### Causal chain

1. **Biallelic ST3GAL3 variants** lead to absent, truncated or misfolded enzyme. *(Demonstrated genetically.)*
2. This branches by variant class:
   - **2a.** p.Ala13Asp and p.Asp370Tyr cause retention in the endoplasmic reticulum: "these mutations were shown to cause ER retention of the Golgi enzyme" ([PMID:21907012](https://pubmed.ncbi.nlm.nih.gov/21907012/)). *(Demonstrated in vitro.)*
   - **2b.** p.Ala320Pro disrupts catalysis: it "affected an essential sialyl-motif and abolished enzymatic activity" ([PMID:23252400](https://pubmed.ncbi.nlm.nih.gov/23252400/)). *(Demonstrated in vitro.)*
   - **2c.** Truncating variants are predicted to trigger nonsense-mediated decay ([PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/)). *(Inferred.)*
3. Each branch results in **loss of α2,3-sialyltransferase activity in the Golgi**. *(Demonstrated in vitro.)*
4. This leads to **reduced α2,3-sialylation of glycoproteins and selected glycolipids**. *(Supported by altered lectin staining in patient-derived neurons; the critical human substrates are unknown.)*
5. Undersialylation then has at least two proposed effects:
   - **5a. Neuronal:** altered cell-surface glycans change neuronal adhesion and reduce the number of TBR1-expressing neurons ([PMID:30089820](https://pubmed.ncbi.nlm.nih.gov/30089820/)). *(Demonstrated in one patient's iPSC-derived neurons.)*
   - **5b. Oligodendroglial:** disturbed precursor proliferation leads to dysmyelination and disrupted nodes of Ranvier ([PMID:25846372](https://pubmed.ncbi.nlm.nih.gov/25846372/)). *(Demonstrated in St3gal2/3 double-null mice; inferred for humans.)*
6. These changes result in **abnormal cortical tissue composition and network function**. *(Inferred.)*
7. This leads to **intellectual disability, motor and language impairment, and in many patients epileptic encephalopathy**. *(The link from genotype to phenotype is demonstrated; the intermediate steps are inferred.)*

### Supporting detail

**Biochemistry**
- The enzyme transfers sialic acid from CMP-sialic acid, CHEBI:57812 (CMP-N-acetyl-beta-neuraminate(2-)), to terminal galactose. It has the highest activity toward Galβ1,3GlcNAc ([UniProt](https://rest.uniprot.org/uniprotkb/Q11203.txt)).
- In the 2026 assay, ST3GAL3 used lactotetraosylceramide more than 100-fold better than ST3GAL4 or ST3GAL6, and asialo-GM1 more than 30-fold better. The authors conclude that ST3GAL4 and ST3GAL6 "cannot compensate for ST3GAL3 loss in the biosynthesis of gangliosides sialyl-Lc4 and GM1b" ([PMID:41751318](https://doi.org/10.3390/biomedicines14020419)).

**Which substrate matters is unresolved**
- The 2026 authors write that "the physiological substrates of ST3GAL3 remain unidentified".
- Compensation clearly occurs for some products. Twins lacking the enzyme "efficiently express the CA19.9 antigen in the serum" ([PMID:31584066](https://pubmed.ncbi.nlm.nih.gov/31584066/)).
- In mice, "St3gal2/3-double-null mice were >95% depleted in gangliosides GD1a and GT1b", and total brain protein sialylation fell by half ([PMID:22735313](https://pubmed.ncbi.nlm.nih.gov/22735313/)). St3gal3 loss alone was reported to have no significant effect on ganglioside synthesis ([PMC3425327](https://pmc.ncbi.nlm.nih.gov/articles/PMC3425327); search extract, not checked in the full text).
- My reading is that glycoprotein undersialylation is at least as plausible a driver as ganglioside loss in ST3GAL3-only deficiency.

**Myelin.** "St3gal2/3 double-null mice displayed dysmyelination marked by a 40% reduction in major myelin proteins". They also had 30% fewer myelinated axons and 33% thinner myelin ([PMID:25846372](https://pubmed.ncbi.nlm.nih.gov/25846372/)).

**Interneurons.** St3gal2-null mice had fewer calcium-binding interneurons. The authors implicate GD1a and GT1b in interneuron migration and maturation ([PMID:38139047](https://pubmed.ncbi.nlm.nih.gov/38139047/)). Relevance to ST3GAL3-CDG is indirect.

**Immune system.** St3gal3-deficient mice have "more intense allergic eosinophilic airway inflammation" through loss of Siglec-F ligands ([PMID:23830412](https://pubmed.ncbi.nlm.nih.gov/23830412/)). No equivalent human immune phenotype is established.

**Signaling cascades, energy metabolism, epigenetics.** No disease-specific evidence was found.

**Omics.** The iPSC study used mRNA sequencing, but its abstract gives no transcriptome results. No patient proteomic, lipidomic, single-cell, spatial or CRISPR-screen data were found.

### Suggested terms

- **GO processes:** GO:0097503 (sialylation); GO:1990743 (protein sialylation); GO:0001574 (ganglioside biosynthetic process); GO:0006487 (protein N-linked glycosylation); GO:0022010 (central nervous system myelination); GO:0070444 (oligodendrocyte progenitor proliferation); GO:0021987 (cerebral cortex development).
- **GO function:** GO:0008118 (N-acetyllactosaminide alpha-2,3-sialyltransferase activity).
- **Cell types:** CL:0010012 (cerebral cortex neuron); CL:0000128 (oligodendrocyte); CL:0002453 (oligodendrocyte precursor cell); CL:0002608 (hippocampal neuron).
- **Chemicals:** CHEBI:26667 (sialic acid); CHEBI:60913 (ganglioside GT1b).

---

## 7. Anatomical Structures Affected

- **Primary organ:** UBERON:0000955 (brain), within UBERON:0001017 (central nervous system). A 2026 CDG review lists ST3GAL3-CDG among types affecting a single organ system, the brain ([PMID:39975416](https://pubmed.ncbi.nlm.nih.gov/39975416/)).
- **Secondary involvement:** feeding, musculoskeletal and urinary findings are isolated (Section 3).
- **MRI-defined sites:**
  - The older brother had symmetric signal change with restricted diffusion in the UBERON:0002152 (middle cerebellar peduncle), UBERON:0002132 (dentate nucleus) and superior olivary nuclei, UBERON:0002128 (superior olivary complex).
  - The twins had changes in the periaqueductal grey, UBERON:0003040 (central gray substance of midbrain), posterior UBERON:0000988 (pons) and middle cerebellar peduncles ([PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/)).
- **Lateralization:** the older brother's MRI changes were symmetric.
- **Tissue level (from models):** UBERON:0000956 (cerebral cortex) and hippocampal neurons, plus white matter.
- **Subcellular:** GO:0032580 (Golgi cisterna membrane); GO:0005783 (endoplasmic reticulum) for retained mutants; GO:0033268 (node of Ranvier) in double-null mice.

---

## 8. Temporal Development

- **Onset:** infancy on average ([Orphadata](https://api.orphadata.com/rd-natural_history/orphacodes/697734)). Suggested terms are HP:0003593 (Infantile onset) and, for later seizures, HP:0011463 (Childhood onset).
- **Typical DEE sequence:** spasms began at 3–7 months in the Palestinian family ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/12030)). Infantile epileptic spasms syndrome was diagnosed at 6–12 months and Lennox-Gastaut syndrome at 2–4 years ([PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/)). Related terms are MONDO:0018097 (infantile spasms) and MONDO:0016532 (Lennox-Gastaut syndrome).
- **Course:** chronic and lifelong. Intellectual disability appears largely static in the missense families, but loss of skills was reported in the Thr235Met adults.
- **Remission:** seizure freedom for more than 5 years occurred on carbamazepine in both brothers, with later relapse in the younger one that responded to treatment adjustment (same source).
- **Staging and critical periods:** no formal staging exists. A critical neurodevelopmental window is biologically plausible but untested.

---

## 9. Inheritance and Population

| Item | Finding |
|---|---|
| Inheritance | HP:0000007 (Autosomal recessive inheritance) |
| Prevalence | <1 per 1,000,000 ([Orphadata](https://api.orphadata.com/rd-epidemiology/orphacodes/697734)); incidence unknown |
| Penetrance | Listed as complete for biallelic variants ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/25/gene/ST3GAL3)) |
| Expressivity | Markedly variable between families, and also between the two brothers |
| Reported origins | Iranian, Palestinian and Chinese, plus Canadian- and Italian-reported families. This probably reflects where consanguineous families were studied, not true prevalence |
| Founder effects | Not established; several variants are private to one family |
| Sex ratio | Both sexes affected; numbers too small for a ratio |
| Age range | Infancy to 40 years at report ([PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/)) |
| Carrier frequency, mosaicism | Not found |
| Anticipation | No evidence found; not expected for this variant type |

**Case count.** Hu et al. counted 25 patients and 8 variants ([PMID:37938134](https://pubmed.ncbi.nlm.nih.gov/37938134/)). Later or separately reported cases bring the total to somewhat under 30, by my estimate.

---

## 10. Diagnostics

**Genetic testing is the main route.**
- Trio exome sequencing, NCIT:C101295 (Whole Exome Sequencing), or genome sequencing is the most practical first test. Exome sequencing identified the Canadian, Chinese and Thr235Met cases.
- An epilepsy panel was non-diagnostic in the older brother, whose diagnosis came from exome sequencing ([PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/)). Confirm that a panel includes ST3GAL3.
- The gene is rated Green on the Genomics England CDG panel ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/25/gene/ST3GAL3)).
- Single-gene or targeted testing suits relatives once the variants are known.
- Karyotype, FISH, mitochondrial DNA and repeat-expansion testing have no specific role for this gene. Microarray may help in the general work-up of developmental delay or to find a deletion.

**Glycosylation screening**
- I found **no published transferrin isoform result specific to ST3GAL3-CDG** in the sources I could read.
- For CDG generally, "Normal serum Tf IEF profile does not exclude CDG." ([Lipiński & Tylki-Szymańska 2021](https://www.frontiersin.org/articles/10.3389/fped.2021.715151/full)). A normal result should not stop sequencing.
- Serum CA19.9 is **not** a useful marker of deficiency, because it was preserved in the twins ([PMID:31584066](https://pubmed.ncbi.nlm.nih.gov/31584066/)).
- Routine metabolic work-up was normal in the older brother.

**Functional assay.** The 2026 LC-MS/MS method tests variants expressed in cells and "enables screening and diagnostic evaluation of novel ST3GAL3 variants" ([PMID:41751318](https://doi.org/10.3390/biomedicines14020419)). It is a research assay; I found no evidence of clinical availability.

**EEG.** HP:0002353 (EEG abnormality). Findings include hypsarrhythmia, diffuse interictal discharges, frontal-central spikes and 2.5–4 Hz spike-and-slow waves ([PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/); [PMID:37938134](https://pubmed.ncbi.nlm.nih.gov/37938134/)).

**MRI.** Often normal, including in all four A320P patients. Brainstem and cerebellar peduncle signal changes are a possible clue, HP:0011931 (Abnormal cerebellar peduncle morphology).

**Clinical criteria.** No formal diagnostic criteria exist. No biopsy findings were found.

**Differential diagnosis**
- MONDO:0018274 (GM3 synthase deficiency), caused by ST3GAL5. This gene is easily confused with ST3GAL3; ST3GAL5 deficiency is associated with salt-and-pepper developmental regression syndrome ([PMID:34385424](https://pubmed.ncbi.nlm.nih.gov/34385424/)).
- MONDO:0010478 (SLC35A2-congenital disorder of glycosylation), and other epilepsy-prone CDGs such as those due to ALG13, DOLK, DPAGT1, PIGA and PIGW ([PMID:33440761](https://pubmed.ncbi.nlm.nih.gov/33440761/)).
- Other genetic causes of infantile spasms or autosomal recessive ID. Sequencing is the discriminator.

**Screening.** I found no newborn screening program. Cascade testing of relatives is appropriate after a molecular diagnosis.

---

## 11. Outcome and Prognosis

- **Survival:** no survival or life-expectancy statistics exist. Patients have been reported up to age 40. One affected woman in the Thr235Met family had died, recorded at age 22; I did not find a cause ([PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/)).
- **Function:** severe lifelong disability is common in the DEE form. One brother walks independently and signs, while the other is non-verbal and cannot walk unsupported.
- **Complications:** drug-resistant epilepsy, feeding problems, falls and behavioral disturbance.
- **Possible prognostic factors (weak evidence):** infantile spasms suggest a worse course. Seizure onset after infancy may respond better to treatment. Residual enzyme activity may be protective.
- **Prognostic biomarkers:** none validated.
- **Recovery:** I found no reports of cognitive recovery.

---

## 12. Treatment

No disease-modifying therapy was found, and a ClinicalTrials.gov search for ST3GAL3 returned no studies ([API query](https://clinicaltrials.gov/api/v2/studies?query.term=ST3GAL3)). Across CDG, "For the majority of patients, only symptomatic treatment can be offered." ([Lipiński & Tylki-Szymańska 2021](https://www.frontiersin.org/articles/10.3389/fped.2021.715151/full)).

### Antiseizure treatment, NCIT:C264 (Anticonvulsant Agent)

| Drug | Observed response |
|---|---|
| NCIT:C87611 (Vigabatrin) | Effective in 3 of 4 A320P patients with infantile spasms |
| NCIT:C341 (Carbamazepine) | Long seizure freedom in both brothers with focal or tonic seizures; ineffective in two A320P patients |
| NCIT:C29536 (Valproic Acid) | Controlled seizures in the Chinese patient and the c.936+1delG patient; ineffective in the older brother and at least two A320P patients |
| NCIT:C47581 (Levetiracetam) | Useful add-on in the younger brother; ineffective in all four A320P patients |
| NCIT:C2282 (Corticotropin) | Ineffective in the three A320P patients who received it |
| Clobazam | Ineffective in the A320P patients and the older brother |

Sources: [PMID:37067065](https://pubmed.ncbi.nlm.nih.gov/37067065/); [PMID:37938134](https://pubmed.ncbi.nlm.nih.gov/37938134/). Reports conflict on the twins' regimen: Whitney lists valproate plus ethosuximide, whereas a 2021 review credits valproate and clobazam ([PMID:33440761](https://pubmed.ncbi.nlm.nih.gov/33440761/)).

**Suggested approach.** Whitney et al. propose vigabatrin for infantile spasms, carbamazepine for focal seizures, and valproate for Lennox-Gastaut or unclassified epilepsy, pending larger studies. This rests on individual cases, not trials.

**Supportive care**
- NCIT:C15747 (Supportive Care), NCIT:C15302 (Physical Therapy), NCIT:C121351 (Occupational Therapy) and NCIT:C159273 (Speech Language Therapy), with communication aids.
- NCIT:C52006 (Gastrostomy) for severe feeding difficulty; it was used in one patient.
- Hu et al. recommend pairing seizure control with rehabilitation, because seizure control alone does not resolve developmental delay ([PMID:37938134](https://pubmed.ncbi.nlm.nih.gov/37938134/)).

**Not available or not studied.** I found no human studies in ST3GAL3-CDG of gene therapy, cell therapy, RNA therapy, sialic acid supplementation, ketogenic diet or pharmacogenomics. Galactose improved glycosphingolipid synthesis in SLC35A2-CDG ([PMID:40576648](https://pubmed.ncbi.nlm.nih.gov/40576648/)), but this should not be extrapolated: the ST3GAL3 defect is in the transferase itself, not in sugar supply.

---

## 13. Prevention

- **Primary:** NCIT:C15240 (Genetic Counseling). With two carrier parents, autosomal recessive inheritance implies a 25% recurrence risk per pregnancy. Carrier testing of relatives, prenatal testing and preimplantation testing are feasible in principle once both variants are known. I found no ST3GAL3-specific guideline or published prenatal case.
- **Secondary:** early sequencing in infants with unexplained spasms or developmental delay, with prompt spasm treatment.
- **Tertiary:** seizure control, nutrition support, fall prevention and rehabilitation.
- **Immunization, behavioral, environmental or public health measures:** none specific to this disease.

---

## 14. Other Species and Natural Disease

- **Ortholog:** mouse *St3gal3*, NCBI Gene 20441, MGI:1316659, in NCBITaxon:10090 (Mus musculus) ([MGI](https://www.informatics.jax.org/marker/MGI:1316659)). HGNC also lists a rat ortholog, RGD:68414.
- **Naturally occurring disease, breeds, veterinary relevance:** no reports surfaced in my searches. I did not query OMIA directly.
- **Conservation:** fly orthologs of the ADHD candidate genes, which included ST3GAL3, increased locomotor activity when knocked down ([PMID:32046534](https://pubmed.ncbi.nlm.nih.gov/32046534/)).
- **Transmission:** not applicable; this is a genetic disease.

---

## 15. Model Organisms

| Model | Key findings | Fit to human disease |
|---|---|---|
| St3gal3-null mouse | Later work describes cognitive deficits, reduced coordination and hyperactivity, with sialylation of sialoglycoproteins down about 50% (Yoo 2015, as summarized in [PMID:34650588](https://pubmed.ncbi.nlm.nih.gov/34650588/)) | Correct genotype; partial phenotype match |
| St3gal2/3 double-null mouse | "impaired motor coordination, disturbed gait", profound cognitive disability and dysmyelination ([PMID:25846372](https://pubmed.ncbi.nlm.nih.gov/25846372/)); "half the weight of wild-type mice at weaning" ([PMID:22735313](https://pubmed.ncbi.nlm.nih.gov/22735313/)) | Stronger phenotype, but **two genes are lost**, so it overstates ST3GAL3-only disease |
| St3gal3 heterozygous mouse | "male St3gal3 HET mice display cognitive deficits, while female HET animals show increased activity" ([PMID:34650588](https://pubmed.ncbi.nlm.nih.gov/34650588/)) | Models ADHD risk, not the recessive CDG |
| Patient iPSC-derived cortical neurons (p.Ala320Pro) | "decreased levels of neurons expressing T-box transcription factor brain 1", altered lectin staining, stronger adhesion ([PMID:30089820](https://pubmed.ncbi.nlm.nih.gov/30089820/)) | Human genotype; only one patient and one sibling control |
| HEK-293T expression system | Variant activity testing ([PMID:41751318](https://doi.org/10.3390/biomedicines14020419)) | Enzyme function only |

**Conflict on the single-null mouse.** MGI states that homozygotes "show an apparently normal phenotype", and a 2026 review says they "appear largely healthy" ([PMID:42511980](https://pubmed.ncbi.nlm.nih.gov/42511980/)). Rivero et al. instead describe null mice with "severe developmental delay, neurological deficits, including spontaneous seizures". Differences in testing depth may explain this, or single- and double-null findings may have been conflated. Check Yoo 2015 in full before recording a seizure phenotype.

**Resources.** MGI lists 16 mutations or alleles and 35 strains or lines ([MGI](https://www.informatics.jax.org/marker/MGI:1316659)). The line used by Rivero et al. is B6.129-St3gal3tm1Jxm/J.

---

## Key Points for Curation

**Well supported**
- Autosomal recessive ST3GAL3 loss of function causes the disease (ClinGen Definitive).
- The disease is a spectrum from non-syndromic ID to infantile DEE.
- Pathogenic variants abolish or severely reduce enzyme activity.

**Uncertain; flag as such**
- The critical substrate, and the relative roles of glycoproteins and gangliosides.
- Dysmyelination as a human disease mechanism.
- Residual activity as a predictor of severity.
- Transferrin isoform results, for which I found no data.
- Drug response, which rests on single cases and small families.

**Verify against primary full text**
- Transcript-normalized variant names, especially c.302del versus c.302+1del.
- The single-null mouse phenotype.
- Clinical details of the original 2011 and 2013 families.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 49 |
| Resolved | 47 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 14 |
| Quoted claims found in source | 11 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 47 |
| On topic | 21 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.3390/biomedicines14071506` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.ajhg.2011.08.008` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `DOI:10.3389/fped.2021.715151` *(abstract only)*: "Normal serum Tf IEF profile does not exclude CDG."
  - closest text in source: "Isoelectric focusing (IEF) of serum transferrin (Tf) is still the method of choice for diagnosing N-glycosylation disorders associated with sialic acid deficiency"
- `DOI:10.3389/fped.2021.715151` *(abstract only)*: "For the majority of patients, only symptomatic treatment can be offered."
  - closest text in source: "Since next-generation sequencing became more widely available, an improvement in diagnostics has been observed, with more patients and novel CDG subtypes being reported"
- `PMID:42511980` *(abstract only)*: "appear largely healthy"
  - Text part not found as substring: 'appear largely healthy' (note: only abstract available for PMID:42511980, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 93 |
| Resolved | 86 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 74 |
| Terms named correctly | 74 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `CCID:006279` (1 mention)
- `EXT_ID:42511980` (2 mentions)
- `EXT_ID:21907012` (2 mentions)
- `OMIM:615006` (5 mentions)
- `MGI:1316659` (4 mentions)
- `RGD:68414` (1 mention)

86 of 93 terms resolved to a current term; the rest could not be looked up either way.