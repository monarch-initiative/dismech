---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T02:57:43.533638'
end_time: '2026-12-03T03:03:20.762341'
duration_seconds: 337.23
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Subdural Empyema
  mondo_id: MONDO:0006984
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Intracranial subdural empyema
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
  web_search_requests: 19
  num_turns: 26
  total_cost_usd: 1.249169165
  session_id: e84ad28a-e326-4dc5-91ee-b8b8d3aec45c
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 61
  retrieval_calls: 58
  assistant_text_blocks: 5
citation_count: 29
reference_validation:
  total_references: 29
  verified: 29
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 5
  relevance_assessed: 29
  on_topic: 16
  validator_version: 0.8.0
term_validation:
  total_terms: 6
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0006984
    reported_labels:
    - MONDO
    ontology_label: subdural empyema
  unresolvable_prefixes:
  - EXT_ID
  - PUB_YEAR
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Subdural Empyema
- **MONDO ID:** MONDO:0006984 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Intracranial subdural empyema
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Subdural Empyema** covering all of the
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


## Output

Let me try PubMed E-utilities directly for abstracts.

Still researching: PubMed pages were blocked, so I'm getting abstracts and PMIDs from Europe PMC instead.

Started a background lookup of Europe PMC abstracts. Meanwhile I'm running other searches.

**Europe PMC results (reads on 2026-12-03)**

Quotes are capped at 125 characters each, because these pages came from a non-preapproved source. So each item gives one or two short verbatim fragments instead of 2-4 full sentences. Full abstracts are at the PMIDs listed.

**1. EXT_ID:31553545. Verified.** PMID 31553545. Lundy P (first author), 2019. J Neurosurg Pediatr 24(1):14-21. "Intracranial subdural empyemas and epidural abscesses in children."
- "Sixteen children with SE and/or EA had undergone evaluation by the authors’ neurosurgical service since 2013."
- "The only fatality was associated with no surgical intervention."

**2. Nathoo 1999. Verified.** PMID 10069590. Nathoo N, 1999. Neurosurgery 44(3):529-35. "Intracranial subdural empyemas in the era of computed tomography: a review of 699 cases."
- "A morbidity rate of 25.9% (including postoperative seizures) was noted, and 85 patients died (mortality rate, 12.2%)."

**3. Nathoo 2001. Verified.** PMID 11564248. Nathoo N, 2001. Neurosurgery 49(4):872-7. Full title: "Craniotomy improves outcomes for cranial subdural empyemas: computed tomography-era experience with 699 patients."
- "Our unit has considered craniotomy the preferred method of surgical drainage for all cranial SDEs since 1988."

**4. EXT_ID:37393893. Verified.** PMID 37393893. Hall BJ, 2023. Pediatr Neurosurg 58(4):215-222. "Intracranial Empyemas in the COVID-19 Era: A New Phenomenon? A Paediatric Case Series and Review of the Literature."
- "Sixteen patients were diagnosed with intracranial empyema: n = 5 prior to 2020 and n = 11 after,"
- "3 of 4 (75%) post-COVID-19 cases developed cerebral sinus thromboses"

**5. EXT_ID:31773238. Verified.** PMID 31773238. Behbahani M, 2020. Childs Nerv Syst 36(4):755-766. "Treatment of pediatric extra-axial sinogenic infection: case series and literature review." This covers sinogenic extra-axial infection generally, not only subdural empyema.
- "The most commonly isolated organisms were S. intermedius (52.9%), S. anginosus (23.5%), and S. pyogenes (17.6%)."
- "seizures (29.4%) and focal motor deficits (17.6%)" (fragment from the long-term complications sentence)

**6. EXT_ID:34271525. Verified.** PMID 34271525. Gillard DM, 2021. Int J Pediatr Otorhinolaryngol 148:110836. "Efficacy of endoscopic sinus surgery alone versus in combination with neurosurgical intervention for the treatment of pediatric subdural empyema."
- "The ESS alone and the ESS + craniotomy subgroups each had 9 patients with similar baseline characteristics."
- "44.4% of patients in the ESS alone group eventually required neurosurgical intervention."

**7. Accorsi 2022 MMWR. Verified.** PMID 36107787. Accorsi EK, 2022. MMWR 71(37):1169-1173. "Pediatric Brain Abscesses, Epidural Empyemas, and Subdural Empyemas Associated with Streptococcus Species - United States, January 2016-August 2022."
- "no evidence of higher levels of intensive care unit (ICU) admission, mortality,"
- The abstract reports three children in California in May 2022 with Streptococcus intermedius infection. The sentence is longer than 125 characters, so I paraphrase it here.

**8. Wong 2004 AJNR. Not reached.** The search timed out (no data after 30 s) on the first attempt and again on retry. Sending the same query again would likely fail the same way; retry later only if needed.

**9. "subdural empyema" AND anginosus (42-children study). Not reached.** Timed out twice, as in item 8.

**10. Nationwide incidence (Denmark/Bodilsen). Not found.** The query returned 3 hits, none of them an incidence study. Bodilsen appears only as a co-author on PMID 42081068 (2026 UK survey, Eur J Clin Microbiol Infect Dis 45(8):2521-2529). No incidence per 100,000 or mortality figure was found.

**11. Adult subdural empyema, mortality/outcome, 2015-2025. Not reached.** Timed out twice.

**12. Lumbar puncture / Wentworth LP-risk paper. Not reached.** Timed out twice.

**13. Subdural empyema with seizures/epilepsy long-term outcome. Searched, no match.** 136 hits. I read only the top 5, which were all 2026 case reports or reviews with no long-term seizure outcome data. Examples: PMID 42156026 (Hanaya, Japanese review), PMID 42804802 (Lear, MMA-embolization case), PMID 42721625 (Ucar, emergency-department case). No long-term seizure outcome study appeared in the top 5.

**14. Subdural empyema with dexamethasone/corticosteroids OR venous thrombosis. Searched, partial.** 635 hits. As written, the query parses as (TITLE AND (dexamethasone OR corticosteroids)) OR "venous thrombosis", so the second clause is not title-restricted. Relevant top-5 items:
- PMID 41814236 (Xiao H, 2026, BMC Pediatr 26:348). "The patient also received dexamethasone in the beginning."
- PMID 42820022 (Malesevic-Lepir M, 2026, Case Rep Surg). Patient was "on steroids for pemphigus" (fragment).
- PMID 42542731 (Doğan EÇ, 2026, Sudan J Paediatr). Subdural empyema with sinus venous thrombosis, in a 2-year-old.

**Final URLs read** (all under https://www.ebi.ac.uk/europepmc/webservices/rest/search, with resultType=core&format=json&pageSize=5):
- query=EXT_ID:31553545, EXT_ID:37393893, EXT_ID:31773238, EXT_ID:34271525
- query="intracranial subdural empyemas in the era of computed tomography"
- query="Craniotomy improves outcomes for cranial subdural empyemas"
- query=Accorsi AND "brain abscess" AND children
- query=AUTH:"Wong" AND "subdural empyema" AND PUB_YEAR:2004 (timed out)
- query="subdural empyema" AND anginosus AND children (timed out)
- query="intracranial epidural abscess" AND "subdural empyema" AND incidence AND (Denmark OR nationwide OR population-based)
- query=TITLE:"subdural empyema" AND (mortality OR outcome) AND PUB_YEAR:[2015 TO 2025] (timed out)
- query="lumbar puncture" AND "subdural empyema" AND Wentworth (timed out)
- query=TITLE:"subdural empyema" AND (seizures OR epilepsy)
- query=TITLE:"subdural empyema" AND (dexamethasone OR corticosteroids) OR "venous thrombosis"

# Subdural Empyema (MONDO:0006984): Research Report for a Disease Knowledge Base

**How this report was scoped:** Subdural empyema (SDE) is an acquired bacterial infection. It has **no causal gene**, which agrees with the template's "Causal gene(s): not recorded", and no OMIM entry. I researched the infectious condition defined by MONDO:0006984, which MedGen maps to UMLS C0038539. Sections that apply only to Mendelian disease (germline variants, inheritance, penetrance, genetic testing) are marked **not applicable**.

**Retrieval limits:** PubMed pages returned a browser-check block during this session. I verified PMIDs and abstract text through the Europe PMC REST API, PMC and publisher pages instead. A PMID I could not verify is labelled as such, and claims I could not retrieve are flagged rather than filled in from memory.

---

## 1. Disease information

**Definition (MeSH/MONDO):** "An intracranial or rarely intraspinal suppurative process invading the space between the inner surface of the DURA MATER and the outer surface of the ARACHNOID." ([MeSH D013354](https://meshb.nlm.nih.gov/record/ui?ui=D013354); [MedGen C0038539](https://ncbi.nlm.nih.gov/medgen/C0038539))

It is a neurosurgical emergency. Osborn & Steinberg (PMID 17182345, *Lancet Infect Dis* 2007) wrote that "The case shows the rapid progression of subdural empyema, which represents a true neurosurgical emergency" and that "A high index of suspicion is necessary to identify these serious complications."

**Identifiers**

| System | ID | Source / status |
|---|---|---|
| MONDO | MONDO:0006984 | [MedGen](https://ncbi.nlm.nih.gov/medgen/C0038539); [SAIL concept library](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0006984/) |
| MeSH | D013354, "Empyema, Subdural". Tree numbers C01.207.709.300, C01.830.305.330, C10.228.228.709.300, C23.550.470.756.305.500 | [MeSH](https://meshb.nlm.nih.gov/record/ui?ui=D013354). The tree numbers come from the search snippet of this record. |
| UMLS | C0038539 | MedGen |
| SNOMED CT | 37660004 | MedGen, as reported in a search snippet |
| ICD-10 | G06.2 (extradural and subdural abscess, unspecified) | **Not verified in this session.** Check against the WHO ICD-10 browser. |
| ICD-11 | Listed as a synonym under 1D03.Y "Other specified site of infectious abscess of the central nervous system" | [FindACode](https://www.findacode.com/icd-11/code-1483190070/other.html), a third-party site. Confirm in the WHO ICD-11 browser. |
| OMIM / Orphanet | None found | Not applicable to an acquired infection |

**Synonyms:** subdural empyema; intracranial subdural empyema (ISDE); subdural abscess; intracranial subdural abscess; subdural empyemas (MeSH entry terms). Related but distinct entities are spinal subdural empyema, intracranial epidural abscess and brain abscess.

**Source of the information:** Everything here is aggregated disease-level knowledge from published case series, surveillance reports and reviews. None of it comes from individual EHR data.

---

## 2. Etiology

### Causes
SDE is a bacterial infection of the subdural space. The main routes into that space are:

- **Spread from a nearby infected site.** This is most often the paranasal sinuses, especially the frontal sinus, and less often the middle ear or mastoid. MedLink reports that 40–80% of patients have otorhinologic infections, especially of the sinuses ([MedLink](https://www.medlink.com/articles/intracranial-subdural-empyema)).
- **After neurosurgery or head trauma.** StatPearls attributes up to 20% of cases to this route ([StatPearls](https://www.statpearls.com/point-of-care/29622)). In some modern series it is the leading source. French et al. (PMID 24940128) wrote: "The most common source of infection was a neurosurgical procedure, followed by sinusitis and otogenic sources." In that series the split was 44% neurosurgical, 28% sinusitis and 14% otogenic.
- **As a complication of bacterial meningitis.** This is the main route in infants. Children's age splits the routes: SDE "is usually a complication of purulent meningitis in young children," but "commonly secondary to direct extension from contiguous foci in older children" ([MedLink](https://www.medlink.com/articles/intracranial-subdural-empyema)). A neonatal series also exists ([PMC11047628](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11047628/)).
- **Less common sources:** spread through the blood from a distant site, and dental infection ([PMC10505088](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10505088/)).

### Risk factors
- **Genetic:** No germline susceptibility loci, ClinVar variants or GWAS associations for SDE were found. **Not applicable / no data.**
- **Age and sex:** Cases cluster in older children, adolescents and young adults, and males predominate ([MedLink](https://www.medlink.com/articles/intracranial-subdural-empyema)). Infants form a second peak, driven by meningitis ([Thieme review](https://thieme-connect.de/products/ejournals/html/10.1055/s-0045-1801861)).
- **Sinusitis or otitis, especially if inadequately treated:** sinusitis is the dominant source in children (PMID 31553545; PMID 31773238).
- **Prior cranial surgery:** this includes evacuation of a chronic subdural hematoma ([population-based Swedish cohort, PMC12102136](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12102136/)).
- **Respiratory viral waves:** these appear to be a recent factor. CDC reported a peak in winter 2022–2023 and suggested heavy respiratory-virus circulation may have contributed ([CDC HCP guidance](https://archive.cdc.gov/www_cdc_gov/ncird/investigation/streptococcus/hcp.html)). In the MMWR data, 18.2% of cases had COVID-19 in the 6 weeks before admission, and 26.0% had sinusitis ([MMWR, PMID 36107787](https://www.cdc.gov/mmwr/volumes/71/wr/mm7137a2.htm)).

### Protective factors
- **Genetic:** none known.
- **Environmental:** Prompt treatment of complicated sinusitis and otitis is protective, though this is an inference from the route of spread rather than a trial result. So is vaccination against meningitis pathogens (Hib, pneumococcus). Vaccination lowers meningitis rates, but **no study was found that directly measures its effect on SDE**.

### Gene–environment interactions
None described.

---

## 3. Phenotypes

The suggested HPO terms below are term names only. Their IDs were **not retrieved in this session** and should be mapped in the HPO browser. Frequencies come from the cited series.

| Phenotype | Type | Suggested HPO term | Frequency / notes |
|---|---|---|---|
| Fever | Sign | Fever | Common (classic presentation). No pooled percentage retrieved. |
| Headache | Symptom | Headache | Common. No percentage retrieved. |
| Decreased consciousness | Sign | Reduced consciousness / Coma | GCS ≤8 was an independent predictor of poor outcome in children (Konar 2019, PMID 31370020) |
| Focal motor deficit (hemiparesis) | Sign | Hemiparesis | Independent predictor of poor outcome in a 113-patient adult series ([springermedicine](https://www.springermedicine.com/pyogenic-brain-abscess-and-subdural-empyema-presentation-managem/22236732)). Long-term focal motor deficit in 17.6% of pediatric sinogenic cases (PMID 31773238). |
| Seizures | Sign | Seizure | Independent predictor of poor outcome in adults (same 113-patient series). Long-term seizures in 29.4% (PMID 31773238). New-onset seizures in 4.1% (PMID 31370020). |
| Meningism / neck stiffness | Sign | Nuchal rigidity | Common. No percentage retrieved. |
| Signs of raised intracranial pressure | Sign | Increased intracranial pressure | Reason SDE is treated as an emergency ([PMC9641731](https://pmc.ncbi.nlm.nih.gov/articles/PMC9641731)) |
| Sinusitis | Antecedent sign | Sinusitis | 26.0% in CDC data. Dominant source in children. |
| Frontal scalp swelling (Pott's puffy tumor) | Sign | (map in HPO; no exact term confirmed) | Associated frontal osteomyelitis in sinogenic cases. Not quantified in the sources retrieved. |
| Cerebral venous thrombosis | Complication | Cerebral venous thrombosis | 10.2% in children (PMID 31370020). 3 of 4 post-COVID cases (PMID 37393893). |
| Cerebral infarction | Complication | Cerebral infarction | 6.1% (PMID 31370020) |
| Leukocytosis and raised inflammatory markers | Laboratory | Leukocytosis; Elevated C-reactive protein level | Expected, but no figures were retrieved |

- **Onset:** acute to subacute, over days. It occurs in infancy (after meningitis), in childhood and adolescence (sinogenic, the peak) and in adults (often after surgery). In the 113-patient adult series the median age was 53.
- **Severity:** severe.
- **Course:** rapidly progressive if untreated.
- **Quality of life:** No EQ-5D or SF-36 data were found. Disability comes mainly from epilepsy and focal motor deficits. In adults, 31% had long-term disability (113-patient series).

---

## 4. Genetic / molecular information
**Not applicable.** No causal genes, pathogenic germline or somatic variants, modifier genes, epigenetic signatures or chromosomal abnormalities have been described for SDE. Searching for such data found nothing.

The relevant "molecular" information concerns the pathogens (Section 5).

---

## 5. Environmental information and infectious agents

**Infectious agents.** NCBI Taxon IDs are not given here because they were not retrieved in this session.

- **Streptococcus anginosus group (S. intermedius, S. anginosus, S. constellatus).** These are the most common pathogens in sinogenic and otogenic cases. In pediatric sinogenic extra-axial infection: "The most commonly isolated organisms were S. intermedius (52.9%), S. anginosus (23.5%), and S. pyogenes (17.6%)" (Behbahani 2020, PMID 31773238). In the post-COVID pediatric series, every post-2020 case grew *S. intermedius* ([PMC10614506](https://pmc.ncbi.nlm.nih.gov/articles/PMC10614506); PMID 37393893).
- **Other streptococci**, including *S. pyogenes* and *S. pneumoniae*, and anaerobes from the sinus or ear flora. Anaerobic involvement is the reason metronidazole is part of empiric therapy.
- ***Staphylococcus aureus*** (including MRSA) and coagulase-negative staphylococci, mainly after surgery or trauma.
- ***Haemophilus influenzae*** and pneumococcus in infants with meningitis. For example, *H. influenzae* type f meningitis has been reported with bilateral SDE in a fully immunized infant ([PMC6684117](https://pmc.ncbi.nlm.nih.gov/articles/PMC6684117)).
- **Dental pathogens** have been reported in individual cases ([PMC10505088](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10505088/)).

**Lifestyle and environmental toxins:** None established for SDE itself.

---

## 6. Mechanism / pathophysiology

### Causal chain
1. **Initiating infection.** Bacterial sinusitis (mainly frontal), otitis media/mastoiditis, meningitis in infants, or contamination during surgery or trauma **leads to** bacteria close to the cranial vault. This is supported by human clinical series (PMID 24940128; 31553545).
2. **Spread into the cranium.** Bacteria cross into the intracranial compartment by two routes:
   - **2a. Through the veins.** Infection and septic thrombophlebitis spread through the **valveless diploic veins of Breschet** into the dural venous system. This **results in** seeding of the subdural space ([StatPearls](https://www.statpearls.com/point-of-care/29622)). This route is anatomically reasoned rather than proven experimentally in humans.
   - **2b. By direct extension.** Osteomyelitis of the posterior frontal sinus wall or mastoid erodes through the bone, then an epidural infection penetrates the dura. The same pathway produces a concurrent epidural abscess and Pott's puffy tumor.
   - **2c. Directly or through the blood.** Surgical inoculation, or meningitis spreading across the arachnoid in infants.
3. **Pus collects in the subdural space.** The subdural space has no natural barrier between the dura and arachnoid, so bacterial multiplication and neutrophil influx **lead to** pus that spreads widely over the convexity, along the falx (interhemispheric collections) and under the tentorium ([falcotentorial SDE series, PMID 20505960](https://pubmed.ncbi.nlm.nih.gov/20505960/), title only retrieved). The tendency to spread widely is inferred from this anatomy.
4. **Mass effect and cerebral swelling** **lead to** raised intracranial pressure, falling consciousness and herniation. This explains why the disease is "rapidly fatal if not recognized early" (Nathoo 1999 summary).
5. **Inflammation of the adjacent cortex and cortical-vein thrombophlebitis** **lead to** cortical irritation, which presents as **seizures**, and to venous congestion. The sequence is inferred from clinical association.
6. **Septic thrombosis of cortical veins or venous sinuses** **leads to** venous infarction, which presents as **focal deficits** and poor outcome. Infarction can also come from "thrombosis of the cortical veins or cavernous sinuses" ([StatPearls](https://www.statpearls.com/point-of-care/29622)). In multivariable analysis of the pediatric series, CVT (p=0.02) and infarction (p=0.04) independently predicted an unfavourable outcome (PMID 31370020).
7. **Outcome.** If untreated, the course ends in death. If treated, the patient recovers, sometimes with **lasting epilepsy or focal deficits** (PMID 31773238; 10069590).

**Upstream to downstream:** the source infection and its route of spread (steps 1–2) come first, then pus accumulation (step 3), then mass effect and ICP (step 4) alongside the parallel branch of venous thrombosis and infarction (steps 5–6), then the clinical result (step 7).

**Checklist categories**
- **Cellular and immune processes.** Neutrophil-driven purulent inflammation, innate immune response to bacteria, and blood coagulation/thrombosis in the venous branch. Suggested GO terms: *neutrophil chemotaxis*, *inflammatory response*, *defense response to Gram-positive bacterium*, *blood coagulation*. These are suggestions; the GO IDs were not retrieved.
- **Cell types.** Suggested CL terms: *neutrophil*, *macrophage*, *microglial cell*, *endothelial cell* (venous), *neuron* (cortex). Also arachnoid and dural fibroblasts. CL IDs were not retrieved.
- **Tissue damage.** Ischemia and venous infarction, cortical inflammation, and osteomyelitis of the skull bone or bone flap (4.1% in PMID 31370020).
- **Molecular pathways, protein dysfunction, metabolic changes, epigenetics, omics, single-cell and spatial data, CRISPR screens:** **No SDE-specific data found.**

---

## 7. Anatomical structures affected
- **Primary site:** the subdural space, between the dura mater and the arachnoid mater. UBERON terms to map: *subdural space*, *dura mater*, *arachnoid mater*.
- **Common locations:** over the convexity (frontal and parietal), along the falx (interhemispheric), and less often infratentorial or posterior fossa ([PMID 20505960](https://pubmed.ncbi.nlm.nih.gov/20505960/), title only).
- **Organs involved secondarily:** cerebral cortex and hemisphere (cerebritis, infarction), cortical veins and dural venous sinuses, paranasal sinuses (frontal sinus), middle ear and mastoid, frontal bone. It may coexist with epidural abscess or brain abscess.
- **Body systems:** nervous system, plus the upper respiratory tract and ear as the source.
- **Laterality:** usually unilateral and on the same side as the source. Bilateral SDE occurs, especially with meningitis in infants ([PMC6684117](https://pmc.ncbi.nlm.nih.gov/articles/PMC6684117)).
- **Subcellular (GO cellular component):** not applicable.

---

## 8. Temporal development
- **Onset:** acute or subacute, typically days after the sinus or ear infection or surgery. Post-operative SDE can appear weeks after the operation.
- **Progression:** rapid. The term "rapid progression" comes from PMID 17182345.
- **Stages:** no formal staging system exists. A practical sequence is: source infection, then early SDE (fever, headache), then focal signs or seizures, then falling consciousness and herniation.
- **Duration:** self-limited with treatment, which takes weeks of antibiotics (Section 12). Recurrence or re-accumulation after surgery is common. 14% of patients needed readmission and a second craniotomy (PMID 24940128). Among children treated with endoscopic sinus surgery alone, 44.4% eventually needed neurosurgery (PMID 34271525).
- **Critical window:** the time from presentation to drainage. Pre-operative neurological status (GCS), age and time to treatment determine outcome (Konar 2019; adult series; review cited in the search results).

---

## 9. Inheritance and population
- **Inheritance, penetrance, anticipation, mosaicism, founder effects, carrier frequency:** **not applicable** (non-genetic).
- **Incidence:** **no population-based incidence per 100,000 was found** for SDE specifically. Data from related populations:
  - In Durban, SDE made up 699 of 4,623 admissions for intracranial sepsis (15%) between 1983 and 1997 (Nathoo 1999, PMID 10069590).
  - In a Danish nationwide brain-abscess cohort of 485 adults (2007–2020), 31 (6%) had subdural or epidural empyema ([OUP](https://academic.oup.com/view-large/403093393)).
  - At a single UK pediatric centre, the annual rate of intracranial empyema rose from about 0.3% to about 1.2% after 2020. The centre had 5 cases before 2020 and 11 after (PMID 37393893).
- **US surveillance (MMWR, PMID 36107787):** pediatric hospitalizations for brain abscess and empyema peaked in March 2022, then returned to baseline. CDC found "no evidence of higher levels of intensive care unit (ICU) admission, mortality," and read the pattern as a seasonal redistribution of cases.
- **Sex:** male predominance (MedLink; adult series "male preponderance").
- **Age:** mean 10.9 years in a pediatric cohort of 98 (PMID 31370020). Median 53 years in the 113-patient adult and mixed series.
- **Geography:** large series come from sub-Saharan Africa ([Durban](https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/48803575); [Nigeria, PMC9641731](https://pmc.ncbi.nlm.nih.gov/articles/PMC9641731)). This is consistent with untreated sinus and ear infections there, but that link is an inference.

---

## 10. Diagnostics
- **Imaging**
  - **MRI with gadolinium, including DWI,** is the preferred study ([StatPearls](https://www.statpearls.com/point-of-care/29622)). Wong et al. 2004 studied 10 children ([AJNR 25:1016](https://www.ajnr.org/content/25/6/1016.abstract); PMID not verified): the empyema "was hyperintense on DWIs in nine patients," and its ADC values were "lower than those of normal cortical gray matter and much lower than those of reactive subdural effusions." In a 2003 study, 7 of 8 subdural empyemas showed restricted diffusion ([Neuroradiology](https://link.springer.com/doi/10.1007/s00234-003-1035-8)).
  - **Contrast CT** can miss small collections.
  - **CT or MR venography** looks for cerebral venous thrombosis.
  - **Sinus and temporal-bone CT** identifies the source.
  - Children with focal deficits, seizures or sinusitis should be presumed to have SDE until imaging, ideally MRI, rules it out (PMID 31553545).
- **Laboratory:** blood count, CRP, ESR and blood cultures, plus Gram stain, aerobic and anaerobic culture, and possibly 16S rRNA PCR of the drained pus. No validated biomarkers specific to SDE were found.
- **Lumbar puncture is generally avoided.** The Durban group reported that LP "contributes little to diagnosis while significantly increasing the risk of clinical deterioration and even death" (search snippet; PMID not retrieved).
- **EEG:** used to manage seizures. It is not diagnostic.
- **Differential diagnosis:**
  - Reactive or sterile subdural effusion (no or little restricted diffusion)
  - Subdural hematoma, especially chronic
  - Epidural abscess (lens-shaped and limited by sutures)
  - Brain abscess
  - Meningitis without empyema
  - Cerebral venous sinus thrombosis
  - Subdural spread of a tumor
- **Genetic and omics testing:** **not applicable.**
- **Screening:** none, beyond a high index of suspicion in complicated sinusitis.

---

## 11. Outcome and prognosis

| Series | n | Mortality | Morbidity / disability |
|---|---|---|---|
| Nathoo 1999, Durban (PMID 10069590) | 699 | "85 patients died (mortality rate, 12.2%)" | "A morbidity rate of 25.9% (including postoperative seizures)" |
| Mixed SDE / brain-abscess series, two centres, 2010–2016 ([link](https://www.springermedicine.com/pyogenic-brain-abscess-and-subdural-empyema-presentation-managem/22236732)) | 113 | 5% | 31% long-term disability; 64% good outcome |
| Steve Biko Hospital, South Africa ([repository](https://repository.up.ac.za/items/db0acf72-060c-477c-9b49-c3a9ab90809d)) | — | 15.0% (none after craniotomy) | 65% good outcome |
| Lundy 2019, pediatric (PMID 31553545) | 16 | "The only fatality was associated with no surgical intervention." | — |
| Behbahani 2020, pediatric sinogenic (PMID 31773238) | — | — | Seizures 29.4%; focal motor deficits 17.6% |

- **Complications:** cerebral venous thrombosis, infarction, epilepsy, hemiparesis, bone-flap osteomyelitis, re-accumulation needing repeat surgery, hydrocephalus and coexisting brain abscess.
- **Prognostic factors**
  - In children, independent predictors of an unfavourable outcome were GCS ≤8 (p=0.01), CVT (p=0.02) and infarction (p=0.04) (Konar 2019, PMID 31370020).
  - In adults, a reduced GCS, focal deficit and seizures at presentation independently predicted death or disability (113-patient series).
  - *S. anginosus* group isolates predicted a more complicated post-operative course in a series of 42 children (search snippet only; PMID not verified).
- **Prognostic biomarkers:** none validated.
- **Recovery:** good with early drainage plus antibiotics. Untreated SDE is rapidly fatal.
- **Quality-of-life instruments:** no data.

---

## 12. Treatment

NCIT terms are suggestions; the codes were not retrieved.

**Surgery (the mainstay)**
- **Craniotomy** (NCIT: *Craniotomy*). The Durban unit "has considered craniotomy the preferred method of surgical drainage for all cranial SDEs since 1988" (Nathoo 2001, PMID 11564248). French et al.: "Compared with burr hole, craniotomy is associated with less recurrence of ISDE" (PMID 24940128).
- **Burr-hole drainage and washout:** an option for small collections or unstable patients. One Nigerian comparison reported outcomes similar to craniotomy ([PMC9641731](https://pmc.ncbi.nlm.nih.gov/articles/PMC9641731)).
- **Treating the source:** endoscopic sinus surgery or mastoidectomy. In children, endoscopic sinus surgery alone often fails: "44.4% of patients in the ESS alone group eventually required neurosurgical intervention" (Gillard 2021, PMID 34271525).

**Antibiotics**
- **Empiric therapy:** a third-generation cephalosporin (ceftriaxone or cefotaxime) plus metronidazole for anaerobes, with vancomycin added for suspected MRSA or post-operative infection. Therapy is then narrowed to the culture results. NCIT terms: *Ceftriaxone*, *Metronidazole*, *Vancomycin*. CHEBI terms: ceftriaxone, metronidazole, vancomycin.
- **Duration:**
  - After surgical drainage: about 2–4 weeks in one reference, 4–6 weeks total in an Italian consensus, and about 4 weeks per NHS Lothian.
  - Without drainage: 6–8 weeks.
  - NHS Lothian caps metronidazole at 4 weeks because of neuropathy risk ([NHS Lothian](https://www.rightdecisions.scot.nhs.uk/antimicrobial-prescribing-nhs-lothian/specialty-guidelines/neurosurgical-infections/community-infections/cerebral-abscesssubdural-empyema); [Children's Mercy pathway, 4–8 weeks](https://www.childrensmercy.org/siteassets/media-documents-for-depts-section/documents-for-health-care-providers/block-clinical-practice-guidelines/mobileview/intracranial-focal-infections.pdf)).
- **Non-surgical management:** antibiotics alone can be considered for small collections in stable patients. Enlargement despite antibiotics calls for surgery ([MedLink](https://www.medlink.com/articles/intracranial-subdural-empyema)).

**Supportive and adjunctive care**
- Antiseizure medication (NCIT: *Anticonvulsant*).
- ICP management.
- Anticoagulation for CVT is debated. No trial data were retrieved.
- Corticosteroids are controversial. Only case-level use was found.
- Rehabilitation (physical, occupational and speech therapy) for patients with deficits.

**Not applicable:** gene, cell, RNA, targeted and immune therapies, and pharmacogenomics. **No SDE-specific registered trials (NCT numbers) were found.**

**Treatment algorithm:**
1. Urgent MRI.
2. Empiric IV antibiotics.
3. Early neurosurgical drainage, with craniotomy preferred for large, loculated or interhemispheric collections.
4. Treat the ENT source in the same operation or a staged one.
5. Repeat imaging for clinical worsening.
6. Prolonged antibiotics tailored to cultures.

---

## 13. Prevention
- **Primary prevention:** timely treatment of acute bacterial sinusitis and otitis media. Hib and pneumococcal conjugate vaccination reduces bacterial meningitis, the infant route, but its effect on SDE is **inferred, not measured**. Sterile technique and antibiotic prophylaxis in cranial surgery.
- **Secondary prevention:** early neuroimaging in sinusitis with headache, focal signs, seizures or frontal swelling (PMID 31553545). CDC issued clinician guidance on pediatric intracranial streptococcal infections ([CDC](https://archive.cdc.gov/www_cdc_gov/ncird/investigation/streptococcus/hcp.html)).
- **Tertiary prevention:** surveillance imaging for re-accumulation, CVT management and seizure prophylaxis or treatment.
- **Genetic counseling and screening:** not applicable.

---

## 14. Other species / natural disease
- **Dog:** "Presumptive subdural empyema in a dog" (Horikawa et al., *JAAHA* 2014, PMID 24855089). A 13-month-old mixed-breed dog developed SDE secondary to a retrobulbar abscess and recovered on antibiotics alone. The authors note SDE "has been infrequently reported in small animals (six reports in cats and one report in a dog)" with "an extremely high mortality rate."
- **Cat:** a cerebellar SDE in a 14-year-old domestic shorthair was treated surgically, with planning aided by a 3D-printed model ([Front Vet Sci 2025, PMC12477031](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12477031/)).
- **Comparison with humans:** the pathogenesis is similar, with spread from a nearby pericranial infection.
- **Not applicable:** zoonotic transmission, OMIA entries and orthologous genes.

---

## 15. Model organisms
- **No dedicated SDE animal model was found.**
- **Closest models**
  - A rat model of post-craniotomy intracranial infection with *S. aureus* produced epidural or subdural collections together with brain abscess, confirmed on MRI ([Sci Rep, srep07849](https://www.nature.com/articles/srep07849)).
  - Rodent *S. aureus* brain-abscess models "closely mimic human disease" in their staged progression ([PMC100070](https://pmc.ncbi.nlm.nih.gov/articles/PMC100070); [PMC1850136](https://pmc.ncbi.nlm.nih.gov/articles/PMC1850136)).
  - Rabbit meningitis models use injection into the cisterna magna, not the subdural space.
- **Limitations:** none of these models reproduces spread from the sinuses, the predominance of *S. anginosus*-group pathogens, or subdural spread confined by the falx and tentorium.
- **Genetic models (MGI/IMPC):** not applicable.

---

## Key evidence (verified PMIDs)

| PMID | Citation | Evidence type |
|---|---|---|
| 10069590 | Nathoo N et al., *Neurosurgery* 1999;44:529–35. Review of 699 cases. | Human case series |
| 11564248 | Nathoo N et al., *Neurosurgery* 2001;49:872–7. "Craniotomy improves outcomes…" | Human case series |
| 24940128 | French H et al., *Ochsner J* 2014;14:188–94. 36 patients over 10 years. | Human case series |
| 17182345 | Osborn MK, Steinberg JP, *Lancet Infect Dis* 2007;7:62–7 | Review / case |
| 31553545 | Lundy P et al., *J Neurosurg Pediatr* 2019;24:14–21. 16 children. | Human case series |
| 31370020 | Konar S et al., *Neurosurg Focus* 2019;47:E17. 98 children. | Human cohort |
| 31773238 | Behbahani M et al., *Childs Nerv Syst* 2020;36:755–66 | Human case series and review |
| 34271525 | Gillard DM et al., *Int J Pediatr Otorhinolaryngol* 2021;148:110836 | Human retrospective comparison |
| 37393893 | Hall BJ et al., *Pediatr Neurosurg* 2023;58:215–22 | Human case series |
| 36107787 | Accorsi EK et al., *MMWR* 2022;71:1169–73 | Surveillance |
| 24855089 | Horikawa T et al., *JAAHA* 2014 (dog) | Veterinary case |

**Gaps to resolve:**
- Check ICD-10 G06.2 and the ICD-11 1D03.Y mapping in the WHO browsers.
- Verify the PMID for Wong 2004 (AJNR 25:1016) and for the Durban lumbar-puncture paper.
- No population incidence per 100,000 exists for SDE in the literature retrieved here.
- HPO, GO, CL, UBERON, CHEBI and NCIT IDs are suggested term names only. Map them to IDs in the respective browsers.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 29 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 29 |
| On topic | 16 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 6 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0006984` (5 mentions) - the report calls it "MONDO"; MONDO calls it **subdural empyema**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `EXT_ID`, `PUB_YEAR`.