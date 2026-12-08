---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-05T17:23:57.796199'
end_time: '2026-12-05T17:45:37.202025'
duration_seconds: 1299.41
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Kinase-Altered Spindle Cell Neoplasm
  mondo_id: ''
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: NTRK-rearranged spindle cell neoplasm; Tyrosine kinase-altered spindle
    cell neoplasm; Kinase fusion-positive spindle cell neoplasm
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
  - claude-haiku-4-5-20251001
  - claude-opus-5[1m]
  web_search_requests: 18
  num_turns: 92
  total_cost_usd: 7.255477500000001
  session_id: b6d5f4d3-600b-4a0f-92d0-1cbcf4fe3d89
  stop_reason: end_turn
  tool_calls: 91
  retrieval_calls: 91
  assistant_text_blocks: 3
citation_count: 50
reference_validation:
  total_references: 72
  verified: 72
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 72
  on_topic: 61
  validator_version: 0.8.0
term_validation:
  total_terms: 50
  verified: 34
  not_found: 0
  obsolete: 0
  unverifiable: 16
  confabulation_rate: 0.0
  labels_checked: 23
  labels_matching: 15
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: NCIT:C188964
    reported_labels:
    - Childhood NTRK-Rearranged Spindle Cell Neoplasm
    - childhood
    ontology_label: Childhood NTRK-Rearranged Spindle Cell Neoplasm
  - term_id: NCIT:C207263
    reported_labels:
    - Skin NTRK-Rearranged Spindle Cell Neoplasm
    - skin
    ontology_label: Skin NTRK-Rearranged Spindle Cell Neoplasm
  labels_variant: 6
  service_unreachable: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Kinase-Altered Spindle Cell Neoplasm
- **MONDO ID:**  (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** NTRK-rearranged spindle cell neoplasm; Tyrosine kinase-altered spindle cell neoplasm; Kinase fusion-positive spindle cell neoplasm
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Kinase-Altered Spindle Cell Neoplasm** covering all of the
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

I'll research this disease now. Let me start by loading the search tools.

Now let me begin research with parallel searches.

**Interpretive note (stated up front, as required):** The template supplies no MONDO ID, no causal gene, and no OMIM entry. I searched MONDO directly and found **no MONDO term** for "kinase-altered spindle cell neoplasm" or "NTRK-rearranged spindle cell neoplasm" (EBI OLS4 query against `mondo`, `numFound = 0`; a broader `spindle cell neoplasm` query returned only generic terms such as MONDO:0020664 *spindle cell neoplasm* and MONDO:0002927 *spindle cell sarcoma*). I likewise found **no Orphanet (ORDO) entry**. I have therefore anchored this report on the **NCI Thesaurus concept NCIT:C178426 "NTRK-Rearranged Spindle Cell Neoplasm"** (synonyms per NCIT include *Lipofibromatosis-Like Neural Tumor*, *NTRK-Rearranged Mesenchymal Tumor*, *SCN-NTRK*), which matches the supplied synonym list exactly, and on the WHO 5th-edition soft-tissue "emerging entity" of the same name, extended to the broader kinase-fusion family (NTRK1/2/3 plus BRAF, RAF1, RET, MET, ALK, ROS1, EGFR, ABL1, FGFR1) that the name "kinase-altered" implies. **Causal genes: NTRK1 (HGNC:8031), NTRK2 (HGNC:8032), NTRK3 (HGNC:8033), and the related kinase genes BRAF (HGNC:1097), RAF1 (HGNC:9829) and RET (HGNC:9967)**, altered by *somatic* gene fusion — not by germline mutation.

---

# Kinase-Altered Spindle Cell Neoplasm (NTRK-Rearranged Spindle Cell Neoplasm)
## A comprehensive disease-characteristics research report

---

## 1. Disease Information

### 1.1 Overview

Kinase-altered spindle cell neoplasm is a **somatically acquired, molecularly defined mesenchymal (soft tissue) tumour** driven by an in-frame gene fusion that constitutively activates a protein kinase — most often **NTRK1, NTRK2 or NTRK3**, and in a minority of cases **BRAF, RAF1, RET, MET, ALK, ROS1, EGFR, ABL1 or FGFR1**. The prototype and best-characterised member is the **NTRK-rearranged spindle cell neoplasm**, which the 5th edition of the *WHO Classification of Soft Tissue and Bone Tumours* (2020) admitted as an **"emerging entity"** under tumours of uncertain differentiation.

Sbaraglia, Bellan & Dei Tos (*Pathologica* 2021; PMID 33179614; DOI 10.32074/1591-951X-213) describe the decision verbatim: *"NTRK-rearranged soft tissue tumours are now listed as an 'emerging entity' also in consideration of the recent therapeutic developments in terms of NTRK inhibition. This decision has been source of a passionate debate regarding the definition of 'tumour entity' as well as the consequences of a 'pathology agnostic' approach to precision oncology."*

NCIT defines the entity (NCIT:C178426) as *"An emerging rare group of soft tissue tumors, usually characterized by a monomorphic spindle cell infiltrate, stromal hyalinization, and frequent coexpression of S100 and CD34"* harbouring NTRK fusion genes, typically in extremities, trunk and head/neck.

The unifying concept of a **kinase-fusion family** — rather than an NTRK-only entity — rests on the observation that tumours with BRAF, RAF1, RET, MET, ALK, ROS1, EGFR and ABL1 fusions are morphologically and immunophenotypically indistinguishable from the NTRK-fused cases (Suurmeijer et al., *Genes Chromosomes Cancer* 2018, PMID 30276917; Kao et al., *Genes Chromosomes Cancer* 2020, PMID 32506523; Davis et al., *Histopathology* 2022, PMID 34958503; Baranov & Hornick, CAP *"Emerging Family of Spindle Cell Neoplasms with Kinase Fusions"*, https://www.cap.org/member-resources/articles/emerging-family-of-spindle-cell-neoplasms-with-kinase-fusions).

### 1.2 Key identifiers (retrieved this session)

| Resource | Identifier | Status |
|---|---|---|
| **NCI Thesaurus** | **NCIT:C178426** — NTRK-Rearranged Spindle Cell Neoplasm | ✅ Verified (EBI OLS4) |
| NCI Thesaurus (paediatric) | NCIT:C188964 — Childhood NTRK-Rearranged Spindle Cell Neoplasm | ✅ Verified |
| NCI Thesaurus (cutaneous) | NCIT:C207263 — Skin NTRK-Rearranged Spindle Cell Neoplasm | ✅ Verified |
| NCI Thesaurus (lesion attribute) | NCIT:C171043 — NTRK Gene Rearrangement; NCIT:C212856 — NTRK Family Fusion Gene | ✅ Verified |
| **MONDO** | **None** | ❌ Absent (OLS4 `mondo` search, 0 hits) |
| **Orphanet / ORDO** | **None** | ❌ Absent (OLS4 `ordo` search; only ORDO:715694 *Infant-type hemispheric glioma NTRK-altered* returned, a different disease) |
| **OMIM (disease)** | **None** | ❌ No OMIM disease entry; OMIM carries only the *genes* (see §4) |
| **ICD-10 / ICD-11 / ICD-O** | **No dedicated code** | ❌ Web search of coding guidance found no specific ICD-O/ICD-10/ICD-11 code; SEER-related guidance surfaced in search recommends coding to **spindle cell sarcoma, 8801/3**. *Flagged as low-confidence — I could not retrieve the primary SEER Inquiry record itself.* |
| **MeSH** | No specific descriptor retrieved | ⚠️ Not found in this session |

**Closest MONDO parents for knowledge-base placement:** MONDO:0020664 (spindle cell neoplasm), MONDO:0020663 (malignant spindle cell neoplasm), MONDO:0002927 (spindle cell sarcoma).

### 1.3 Synonyms and alternative names

- NTRK-rearranged spindle cell neoplasm (WHO 2020 preferred term)
- Spindle cell neoplasm, NTRK-rearranged; **SCN-NTRK** (NCIT synonym, used by Tauziède-Espariat et al. 2023)
- NTRK-rearranged mesenchymal tumour / NTRK-rearranged soft tissue neoplasm
- **Lipofibromatosis-like neural tumour (LPF-NT)** — the original 2016 descriptive name for the low-grade, fat-infiltrating variant (Agaram et al., PMID 27259011); now regarded as one morphologic pole of the spectrum
- NTRK-positive tumour resembling peripheral nerve sheath tumour (NCIT synonym)
- Kinase fusion-positive spindle cell neoplasm; spindle cell tumour with kinase gene fusion
- **CNS kinase-altered spindle cell neoplasm** — the intracranial counterpart (Malik et al., *Neuropathol Appl Neurobiol* 2025; PMID 41340365)

> **Terminology caveat for the knowledge base:** the supplied synonym *"Tyrosine kinase-altered spindle cell neoplasm"* is only partly accurate. NTRK1-3, RET, ALK, ROS1, MET, EGFR and ABL1 encode tyrosine kinases, but **BRAF and RAF1 are serine/threonine kinases** (HGNC names: *"B-Raf proto-oncogene, serine/threonine kinase"*; *"Raf-1 proto-oncogene, serine/threonine kinase"*). "Kinase-altered"/"kinase fusion-positive" is the correct umbrella term.

### 1.4 Data provenance

Essentially **all** published knowledge is **individual-patient-level, derived from institutional pathology case series and case reports**, aggregated post hoc. There is no disease registry, no natural-history cohort, and no EHR-derived phenotype cohort. The largest aggregations are:
- A **164-case pooled literature review** (Wu et al., *Front Oncol* 2025; DOI 10.3389/fonc.2025.1526281)
- A **systematic review of 18,077 sarcoma patients across 136 studies** for NTRK alterations (Hamran et al., *Future Oncol* 2025; PMID 41400063; DOI 10.1080/14796694.2025.2597405)
- A **real-world genomic database of 295,676 patients** (Westphalen et al., *NPJ Precis Oncol* 2021; PMID 34285332)

---

## 2. Etiology

### 2.1 Disease causal factors

**Primary cause: a single somatic, clonal, structural genomic rearrangement.** The 3′ kinase-domain-encoding portion of *NTRK1/2/3* (or *BRAF/RAF1/RET/MET/ALK/ROS1/EGFR/ABL1/FGFR1*) is fused in-frame to the 5′ portion of a partner gene. The partner supplies (i) an active promoter and (ii) a dimerisation/oligomerisation motif, while the receptor's extracellular ligand-binding and transmembrane domains are lost — producing a **ligand-independent, constitutively active kinase** (Agaram et al. 2016, PMID 27259011; Suurmeijer et al. 2018, PMID 30276917; Hamran et al. 2025, PMID 41400063).

Hamran et al. (2025) state the mechanism directly: NTRK1-3 fusions lead to *"the overexpression of TRK proteins through the fusion of a part of the NTRK1-3 genes with different partner genes, resulting in constitutive activation of the TRK signaling."*

**Not every detected NTRK fusion is causal.** Yakoub et al. (*J Pathol Clin Res* 2026; PMID 42543793; DOI 10.1002/2056-4538.70111) analysed 48 NTRK-fusion-positive mesenchymal cases and found *"only two-thirds of NTRK fusions detected were functional drivers"* (33/48, 69%); the remainder were **fusions of uncertain significance (FUS)**, e.g. passenger events in well-/de-differentiated liposarcoma. Pan-TRK IHC was positive in oncogenic cases but negative in FUS cases — an important practical discriminator.

### 2.2 Risk factors

#### Genetic risk factors
- **No germline predisposition has been established.** No causal germline variants, susceptibility loci, or modifier genes are known. I retrieved **no GWAS Catalog, ClinGen or ClinVar germline association** for this entity.
- **Important negative:** germline *loss-of-function* variants in *NTRK1* cause an entirely different, non-neoplastic disease — **congenital insensitivity to pain with anhidrosis (CIPA / HSAN IV, OMIM #256800)**, an autosomal recessive neuropathy. This is mechanistically opposite (LOF vs GOF) and must not be conflated in the knowledge base.
- **Ancestry — weak signal only.** Westphalen et al. (2021; PMID 34285332) report for NTRK fusions pan-cancer: *"Prevalence of NTRK fusions was marginally higher in patients with primarily Asian (East and South Asian) ancestry (0.40%) compared with Central/South American (0.37%), African (0.34%) or European (0.28%) ancestry."* This is a pan-cancer observation, not specific to this entity, and the differences are small.
- **Age is the strongest demographic correlate** (see §9).

#### Environmental risk factors
**None identified.** I found no study implicating radiation, chemical exposure, occupational exposure, infection, diet, smoking, or alcohol. Searches of the toxicogenomic/epidemiologic literature returned nothing; the consensus statement in the reviews is that the etiology is unknown and the tumours arise sporadically. **Record as "not established" rather than "absent"** — the entity is too rare and too recently defined for analytic epidemiology.

### 2.3 Protective factors

**No genetic or environmental protective factors have been reported.** No gnomAD protective-allele analysis exists for this disease. This section should be recorded as **not applicable / no data**.

### 2.4 Gene–environment interactions

**No data.** No CTD, PheGenI or GxE-database evidence was retrievable. The only "interaction" documented is **gene–drug**: the fusion genotype determines targeted-therapy response (§12).

---

## 3. Phenotypes

Because this is a localised neoplasm rather than a systemic genetic syndrome, "phenotype" means **tumour-related clinical presentation**. HPO coverage is sparse; the terms below are the closest verified matches (all confirmed via EBI OLS4 against the `hp` ontology).

### 3.1 Core presenting phenotypes

| Phenotype | Type | Suggested HPO | Frequency / evidence |
|---|---|---|---|
| **Slowly enlarging, painless soft-tissue mass** (subcutis ± dermis ± skeletal muscle) | Physical manifestation | HP:0001482 (Subcutaneous nodule); HP:6000840 (Localized soft-tissue swelling on extremity) | Dominant presentation in soft-tissue cases. Kao et al. 2020 (PMID 32506523): *most involved subcutaneous adipose tissue, with or without extension to dermis or skeletal muscle* |
| **Soft tissue sarcoma / spindle cell sarcoma** | Clinical sign (neoplasm) | HP:0030448 (Soft tissue sarcoma); HP:0100242 (Sarcoma) | Entity-defining |
| **Fibrosarcoma-like high-grade tumour** | Pathological | HP:0100244 (Fibrosarcoma) | 74% of visceral cases showed MPNST/fibrosarcoma-like high-grade morphology (Wu et al. 2025) |
| **MPNST-like morphology** | Pathological | HP:0100697 (Malignant peripheral nerve sheath tumor) | 8/13 cases in the Chinese series (Yin et al. 2023, PMID 36641377) |
| **Abnormal uterine / vaginal bleeding** (cervicouterine tumours) | Symptom | HP:0100608 (Metrorrhagia); HP:0033840 (Postmenopausal bleeding) | Uterus = 51.6% (50/97) of visceral cases (Wu et al. 2025); 14/15 of Costigan's series arose in cervix (PMID 35713627) |
| **Gastrointestinal mass / bleeding / obstruction** | Symptom | HP:0100833 (Neoplasm of the small intestine) | GI tract = 28.9% (28/97) of visceral cases (Wu et al. 2025); Atiq et al. 2021, PMID 32669612 |
| **Pulmonary mass / metastasis** | Clinical sign | — (no precise HPO retrieved) | Lung = 13.4% (13/97) visceral primaries (Wu et al. 2025); lung is the dominant **metastatic** site: 7/8 metastatic patients (88%) in Spano et al. 2024 (PMID 38631176) |
| **Intracranial mass with meningioangiomatosis-like growth** | Clinical sign | — | CNS kinase-altered spindle cell neoplasm (Malik et al. 2025, PMID 41340365) |

### 3.2 Phenotype characteristics

**Age of onset — bimodal but paediatric-weighted.**
- Kao et al. 2020 (PMID 32506523), n=36 with LPF-NT pattern: age range **0–77 years, mean 15.7, median 12**; **69% children**, 22% young adults ≤30 y, **19% congenital or infantile**.
- Wu et al. 2025 pooled 164 cases: **median 30 years, range 1 month–77 years**.
- Yin et al. 2023 (PMID 36641377): *"Ten of the 13 (77%) patients were children without sex differences."*
- Costigan et al. 2022 (PMID 35713627), uterine: *"Median patient age was 35 years (range: 16 to 61)."*
- Davis et al. 2019 (PMID 30585824), paediatric: presentation *from birth to 15 years (median 4 months)*.

**Severity — highly variable; this is the entity's defining clinical problem.** Morphology spans benign-appearing fat-containing lesions to high-grade sarcoma. Critically, Davis et al. (*Histopathology* 2022; PMID 34958503) note these tumours *"lack clear associations between traditional histologic grading features and outcome."*

**Progression — generally slow/indolent with a minority undergoing high-grade transformation.** Tumour size at presentation: **0.6–25 cm, median 5.2 cm** (Wu et al. 2025). Most described as *"ill-defined or infiltrative tumors."*

**Frequency among affected individuals (immunophenotypic/morphologic features), from the 164-case pooled analysis (Wu et al. 2025):**
- Pan-TRK positive: **99% (101/102)** — 87.3% diffuse, 11.3% focal
- S100 positive: **81.9% (104/127)**
- CD34 positive: **79.5% (101/127)** — higher in soft tissue (89.6%) than viscera (73.4%), *P*=0.009
- CD34+/S100+ **co-expression: 69.3% (88/127)**
- SOX10, STAT6, desmin, CD117, DOG-1, AE1/AE3: negative

From Kao et al. 2020 (n=36 with LPF-NT morphology): CD34 positive in **92%** of hybrid and **89%** of pure LPF-NT cases; S100 in **89%** and **64%** respectively. Accompanying features: lymphocytic infiltrates (74% hybrid / 50% pure), staghorn vessels (61%/30%), perivascular hyalinisation (38%/20%); **81% had <4 mitoses/10 HPF**.

### 3.3 Quality-of-life impact

**No disease-specific QoL data exist.** I found no EQ-5D, SF-36, PROMIS or disease-specific PRO study for this entity. Inferred, non-quantified impacts documented in case literature:
- **Limb morbidity from surgery.** Nahal et al. (*Appl Immunohistochem Mol Morphol* 2026; PMID 42522692) describe a 17-year-old whose palmar tumour, serially misdiagnosed, required **midforearm amputation**.
- **Avoidance of mutilating surgery via targeted therapy** is the principal QoL argument for TRK inhibition. Xiao, Guo & Yang (*Pharmaceuticals* 2026; PMID 43093273) report that TRK inhibition enabled *"surgical conversion in a proportion of patients whose tumours had initially been deemed unresectable,"* permitting *"limb-sparing and organ-preserving surgery rather than solely as palliative systemic treatment."*
- **Fertility preservation** is achievable in cervical cases with conservative surgery (reported in the cervical literature; see §12).
- **On-treatment toxicity**: weight gain, dizziness and fatigue are class on-target TRK-inhibitor effects (Xiao et al. 2026).

---

## 4. Genetic / Molecular Information

### 4.1 Causal genes (all identifiers verified via HGNC REST this session)

| Gene | HGNC ID | OMIM (gene) | Entrez | Ensembl | UniProt | Cytoband | Kinase class |
|---|---|---|---|---|---|---|---|
| **NTRK1** | HGNC:8031 | 191315 | 4914 | ENSG00000198400 | P04629 (TrkA) | 1q23.1 | Receptor tyrosine kinase |
| **NTRK2** | HGNC:8032 | 600456 | 4915 | ENSG00000148053 | Q16620 (TrkB) | 9q21.33 | Receptor tyrosine kinase |
| **NTRK3** | HGNC:8033 | 191316 | 4916 | ENSG00000140538 | Q16288 (TrkC) | 15q25.3 | Receptor tyrosine kinase |
| **BRAF** | HGNC:1097 | 164757 | 673 | ENSG00000157764 | P15056 | 7q34 | Serine/threonine kinase |
| **RAF1** | HGNC:9829 | 164760 | 5894 | ENSG00000132155 | P04049 | 3p25.2 | Serine/threonine kinase |
| **RET** | HGNC:9967 | 164761 | 5979 | ENSG00000165731 | P07949 | 10q11.21 | Receptor tyrosine kinase |

Additional kinase genes implicated in the family (HGNC verified): **ALK** HGNC:427, **ROS1** HGNC:10261, **MET** HGNC:7029. Also reported: **EGFR** (MYH9::EGFR; PMID 36849873), **ABL1** (GAB1::ABL1; Hiemcke-Jiwa et al., *Int J Mol Sci* 2026, PMID 42794529), **FGFR1** (FGFR1::PARD6B, FGFR1::EBF2; Warmke et al., *Genes Chromosomes Cancer* 2023, PMID 37265193), **LTK** (PMID via *Genes Chromosomes Cancer* 10.1002/gcc.23227).

Common 5′ partner genes (HGNC verified): **ETV6** HGNC:3495, **LMNA** HGNC:6636, **TPM3** HGNC:12012, **TPR** HGNC:12017, **NCOA4** HGNC:7671.

### 4.2 Pathogenic variants

**Variant class: somatic structural variants — balanced/unbalanced translocations, intrachromosomal inversions and interstitial deletions producing in-frame fusion transcripts.** Point mutations, frameshifts, nonsense and splice variants are **not** the disease mechanism (except as secondary resistance mutations, §6.6, and as co-operating events in *TP53*/*CDKN2A*).

**Functional consequence: GAIN OF FUNCTION** — constitutive, ligand-independent kinase activation.

**Somatic vs germline: exclusively SOMATIC.** No germline origin is documented.

**Allele frequency in population databases: not applicable.** These are acquired somatic rearrangements; gnomAD/1000G/TOPMed frequencies do not apply. Record as "N/A — somatic structural variant."

**ACMG/AMP germline classification: not applicable.** These should be classified under **AMP/ASCO/CAP somatic variant tiers** (Tier I, strong clinical significance, given FDA-approved targeted therapy).

#### Fusion-partner distribution

**Pooled 164-case review (Wu et al. 2025, *Front Oncol*, DOI 10.3389/fonc.2025.1526281):**
- NTRK1: **68.9% (111/161)**; NTRK3: **29.2% (47/161)**; NTRK2: **1.9% (3/161)**
- Tissue-specific skew: *"NTRK1 gene fusion rate was higher in soft tissues than in viscera"* (79.1% vs 61.7%, *P*=0.019); *"NTRK3 gene fusion rate was significantly higher in viscera than soft tissues"* (36.2% vs 19.4%, *P*=0.021)
- NTRK1 partners: **TPM3 (47 cases), LMNA (29), TPR (10), IRF2BP2 (4)**
- NTRK3 partners: **ETV6 (17), SPECC1L (6), EML4 (5), STRN (4), TFG (3)**

**Across all sarcomas (Hamran et al. 2025, systematic review, PMID 41400063):** of 18,077 sarcoma patients, *"821 patients had a genomic alteration in one of the NTRK1-3 genes (4.54%)"*; *"551 patients with sarcoma tested positive for NTRK1-3 gene fusions, primarily involving NTRK1 and NTRK3 (~93%)."* NTRK1 fusions (n=251) were with **TPM3 (91; 36.25%)** or **LMNA (89; 35.46%)**; NTRK3 fusions (n=259) predominantly with **ETV6 (174; 67.18%)**.

**Pan-cancer context (Westphalen et al. 2021, PMID 34285332):** *"88 unique fusion partner pairs were identified, of which 65.9% (n=58/88) were not previously reported"*; most common were *"ETV6:NTRK3 (27.2%, n=95/349), TPM3:NTRK1 (21.5%, n=75/349) and LMNA:NTRK1 (9.5%, n=33/349)."*

**Non-NTRK kinase fusions reported in this family:** PDZRN3–RAF1, FMR1–RAF1, PAK2::RAF1, QKI–RAF1, MAP4–RAF1; CDC42SE2–BRAF, KIAA1549–BRAF; NCOA4–RET, MYH10–RET, KIAA1217–RET, CLIP2–RET; TFG–MET; MYH9::EGFR; GAB1::ABL1; FGFR1::PARD6B, FGFR1::EBF2.

**Novel/unusual fusions documented:** CPSF6–NTRK1, GAS2L1–NTRK1, IGR(downstream PMVK)–NTRK1, SQSTM1–NTRK1 (Yin et al. 2023, PMID 36641377); NUMA1::NTRK1 (cervix, PMC11021316); NTRK1::TIMP3 (uterine corpus, Corbin et al., *Int J Gynecol Pathol* 2026, PMID 41217387); SPECC1L–NTRK3 (thoracic spine, PMC11634941); SQSTM1–NTRK3 (heart) and TPM3–NTRK1 (pleura, prostate) (Tsai et al. 2022, PMID 35149769).

### 4.3 Co-operating / secondary genomic alterations (progression drivers)

**CDKN2A/CDKN2B homozygous deletion is the single most important secondary event.**
- Tsai et al. 2022 (PMID 35149769, verbatim abstract): *"CDKN2A homozygous deletion with concomitant p16 loss occurred in 4/7."*
- Wu et al. 2025: *"Copy number reduction of CDKN2A/2B (24 cases, 77.4%) was the most common"* genomic co-alteration, associated with **high-grade morphology**.
- Yakoub et al. 2026 (PMID 42543793): CDKN2A/B deletions occurred in **71% of oncogenic NTRK1-fusion cases**, whereas MDM2/CDK4 amplifications characterised the "uncertain significance" (passenger) group.
- Tauziède-Espariat et al. 2023 (PMID 36413100): tumours in the novel methylation class *"frequently displayed a CDKN2A deletion."*

**TP53 mutation** — Tsai et al. 2022: *"Whole-exome sequencing identified TP53 mutation (c.672+2T>C, involving a splice site, with concomitant protein loss) in a cervical sarcoma, limited to its heterologous liposarcomatous component"* — a direct demonstration that TP53 loss accompanies high-grade transformation. Costigan et al. 2022 also found TP53 mutation in an unclassifiable-morphology uterine case.

**Secondary fusions:** Yin et al. 2023 report one tumour that *"concurrently harboured a second EWSR1-PBX1 fusion, which has never been reported."*

**Parallel evidence from kinase-fusion spitzoid neoplasms** (Ren et al., *Mod Pathol* 2026; PMID 42556472) reinforces the model: malignant kinase-fusion spitzoid melanomas invariably harboured *"concurrent pathogenic secondary alterations, demonstrating profound reliance on CDKN2A/B, TP53, and CDK4"* aberrations, distinguishing them from indolent fusion-only lesions.

**Gene symbols for annotation:** CDKN2A (HGNC:1787), TP53, CDKN2B, CDK4, MDM2, ARID1A (ARID1A mutation reported in the pancreatic case, Wu et al. 2025).

### 4.4 Modifier genes

No formally designated modifier genes. **Functionally**, the **5′ fusion partner itself acts as a modifier of aggressiveness** — two lines of evidence:
- Gui et al. (*Cancer Biol Ther* 2026; PMID 42240026) built isogenic lines and found **MYH10::RET showed ~3-fold higher kinase activity** and significantly greater proliferation, migration and invasion than CCDC6::RET, concluding that *"distinct RET fusion partners substantially contribute to clinical heterogeneity."*
- Schmid et al. (*Cell Rep* 2024; PMID 39365700, verbatim): *"The NTRK variant, N-terminal fusion partners, and resistance-associated point mutations all influence tumour histology and aggressiveness. Additional tumor suppressor losses greatly enhance tumor aggressiveness."* **TPM3-NTRK1-driven tumours were the most aggressive** in that model system.

### 4.5 Epigenetic information

**This entity has a distinct DNA methylation class.** Tauziède-Espariat et al. (*Histopathology* 2023;82(4):596–607; PMID 36413100; DOI 10.1111/his.14842) profiled 16 kinase-fusion mesenchymal tumours: *"Unsupervised t-distributed stochastic neighbour embedding analysis showed that 11 cases (two CNS tumours and nine extra-CNS) formed a unique and new methylation cluster,"* while tumours diagnosed as infantile fibrosarcoma clustered in a **separate** methylation class. The authors conclude SCN-NTRK *"combine an infiltrative pattern, distinct epigenetic and transcriptomic profiles, and ultrastructural evidence of a myofibroblastic lineage."*

**Epigenetic classification is diagnostically actionable.** Hiemcke-Jiwa et al. 2026 (PMID 42794529) used methylation profiling for GAB1::ABL1 spindle cell tumours: they clustered near DFSP with **low-confidence matches to NTRK-rearranged neoplasms**, establishing them as a related-but-distinct kinase-driven type.

**Epigenetic mimicry can mislead:** S100+/CD34+ cervical spindle cell tumours with *EGFR* mutation are *"phenotypically and epigenetically overlapping with 'NTRK-rearranged spindle cell neoplasms' of the uterus"* (PMID 39387892) — a methylation-class pitfall.

No specific DNA-methyltransferase, histone-modifier or chromatin-remodeller mutations are recurrent in this entity. **H3K27me3 is retained** (Yin et al. 2023: *"H3K27me3 intact"*), a key discriminator from MPNST.

### 4.6 Chromosomal abnormalities

- **Interchromosomal translocations**: e.g. t(12;15) generating ETV6::NTRK3; TPM3 (1q21) to NTRK1 (1q23) is an **intrachromosomal event**.
- **Intrachromosomal interstitial deletion**: LMNA (1q22) to NTRK1 (1q23.1) arises by a ~0.7 Mb deletion — explicitly engineered as such by Vanoli et al. (*Oncogenesis* 2023; PMID 36801905), who created the fusion *"via interstitial deletion (~0.7 Mb) using homology-directed repair (HDR) or non-homologous end joining (NHEJ)."*
- **Gene amplification superimposed on rearrangement**: Suurmeijer et al. 2019 (PMID 31112350): *"FISH revealed rearrangements in NTRK3 accompanied by NTRK3 amplification in two cases."*
- **Homozygous deletion of 9p21 (CDKN2A/CDKN2B)** — see §4.3.
- Karyotypes are otherwise relatively simple; these are **"simple-genome" fusion-driven sarcomas**, not complex-karyotype sarcomas. Consistent with this, Westphalen et al. 2021 found NTRK fusions **mutually exclusive** with common drivers such as KRAS and TP53 across cancers, while showing *"significant co-occurrence of NTRK gene fusions with alterations in 14 genes, including ETV6, RNF43, IGF1R, CDKN2B and CDK4."*

---

## 5. Environmental Information

- **Environmental factors:** **None identified.** No toxin, radiation, pollution or occupational exposure has been linked to this entity. (Searches of the toxicogenomic/epidemiologic literature returned no relevant studies. Record as "not established.")
- **Lifestyle factors:** **None identified.** No smoking, diet, exercise or alcohol association reported.
- **Infectious agents:** **Not applicable.** No viral, bacterial, fungal or parasitic agent is implicated. (Contrast with e.g. EBV-associated smooth-muscle tumours or HHV8/Kaposi sarcoma — no analogous association exists here.)

The entity should be annotated as **sporadic, of unknown proximate cause**, with the fusion arising as a stochastic somatic event.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain (initiating lesion → clinical manifestation)

1. **A stochastic somatic DNA double-strand break and illegitimate repair** (translocation, inversion, or ~0.7 Mb interstitial deletion) **joins** the 5′ exons of a partner gene (LMNA, TPM3, TPR, ETV6, SPECC1L, IRF2BP2, EML4, STRN, TFG, QKI, PDZRN3, MYH10…) **to** the 3′ kinase-domain-encoding exons of NTRK1/2/3 (or BRAF/RAF1/RET/MET/ALK/ROS1/EGFR/ABL1/FGFR1) → **results in** an in-frame chimeric gene. *[Demonstrated — RNA-seq/FISH/NGS across all series; engineered directly by CRISPR in Vanoli et al. 2023, PMID 36801905.]*
2. **The chimeric transcript is driven by the partner's promoter and lacks the receptor's extracellular ligand-binding and transmembrane domains, while gaining the partner's coiled-coil/oligomerisation motif** → **leads to** constitutive, ligand-independent dimerisation/oligomerisation of the chimeric kinase in the cytoplasm. *[Demonstrated structurally/biochemically for TRK fusions; mechanism stated in Hamran et al. 2025, PMID 41400063.]*
3. **Forced dimerisation leads to** trans-autophosphorylation of the kinase activation loop → **results in** constitutive catalytic activity. *[Demonstrated — Vanoli et al. 2023 detected constitutive TRKA phosphorylation; reversed by entrectinib at 5 nM and larotrectinib at 100 nM.]*
4. **The active kinase phosphorylates adaptor proteins and activates three canonical downstream arms**: **RAS→RAF→MEK→ERK (MAPK)**, **PI3K→AKT**, and **PLCγ**. *[MAPK arm demonstrated in the mesenchymal model — Vanoli et al.: "phosphorylation of ERK1/2 is constitutively induced… and is reduced to the level of the isogenic clone 3 after a short treatment." PI3K-AKT and PLCγ arms are the canonical TRK outputs (Reactome R-HSA-166520 "Signaling by NTRKs"; R-HSA-187037 "Signaling by NTRK1 (TRKA)") but were **not** explicitly characterised in that mesenchymal model — inferred for this tumour type.]*
   - *Branch:* **BRAF/RAF1 fusions enter the same cascade one step lower** (RAF→MEK→ERK), bypassing the receptor entirely — which is why they are MEK-inhibitor-sensitive rather than TRK-inhibitor-sensitive (§12).
5. **Sustained ERK1/2 activation in a permissive mesenchymal cell leads to** proliferation, survival and migratory/invasive capacity. *[Demonstrated — Vanoli et al. 2023 showed phosphorylation and transformation only in **mesenchymal progenitors**, not in undifferentiated hES cells: "phosphorylation of TRKA… can be detected only in mesenchymal progenitors." This establishes **cell-of-origin dependence** as a mechanistic requirement.]*
6. **The transformed cell adopts a myofibroblastic programme with partial neural/neural-crest gene activation** → **results in** the characteristic S100+/CD34+/SOX10− immunophenotype. *[Myofibroblastic lineage demonstrated by electron microscopy + methylation + RNA-seq (Tauziède-Espariat et al. 2023, PMID 36413100: "ultrastructural analyses evidenced a myofibroblastic differentiation"). Neural programme demonstrated transcriptomically by Vanoli et al. 2023: "upregulation of NESTIN, S100, and genes associated with Ewing sarcoma and soft tissue sarcoma pathways, supporting neural lineage activation." The two findings are **partly in tension**; the S100 positivity is now best explained as an activated transcriptional programme rather than true Schwannian differentiation, given SOX10 negativity. **This reconciliation is an inference, not a demonstrated fact.**]*
7. **Clonal expansion produces an infiltrative, monomorphic spindle cell proliferation that permeates subcutaneous fat (lipofibromatosis-like pattern), deposits keloidal stromal collagen and perivascular hyaline** → **manifests clinically as** a slowly enlarging, often painless, ill-defined mass. *[Demonstrated morphologically — Agaram et al. 2016; Suurmeijer et al. 2018: "monomorphic spindle cell proliferation with stromal and perivascular keloidal collagen."]*
8. **BRANCH A — indolent course (majority).** The tumour remains low grade; infiltrative margins **lead to** local recurrence when excision is incomplete; metastasis is rare. *[Demonstrated — Kao et al. 2020: local recurrence 5/19 (26%), distant metastasis 1/19 (3%), no disease-related deaths.]*
9. **BRANCH B — high-grade progression (minority).** Acquisition of **CDKN2A/CDKN2B homozygous deletion** (± **TP53** mutation) → **results in** loss of p16^INK4a^ and p14^ARF^ → **releases** the CDK4/6–RB1 and MDM2–p53 checkpoints → **leads to** unrestrained cell cycling, increased mitotic index, necrosis, lymphovascular invasion, heterologous differentiation, and **metastasis (predominantly to lung)**. *[Associative/demonstrated at the correlative level — Tsai et al. 2022 (4/7 CDKN2A-deleted, all high-grade-containing); Wu et al. 2025 (CDKN2A/B loss in 77.4% of co-altered cases, associated with high-grade morphology); Costigan et al. 2022 identified mitotic index ≥8/10 HPF, LVI, necrosis and NTRK3 fusion as adverse. **Causality is inferred from correlation; no functional knockout experiment in this tumour type was retrieved.**]*
   - *Sub-branch:* **heterologous differentiation** — Tsai et al. 2022: *"Abrupt high-grade transformation into pleomorphic liposarcoma was found in another cervical tumour, while the pleural tumour contained intermixed rhabdomyoblasts."*
10. **BRANCH C — acquired therapeutic resistance** (under TRK-inhibitor pressure). **On-target:** secondary kinase-domain substitutions — **solvent-front (NTRK1 G595R; NTRK3 G623R)**, **gatekeeper (NTRK1 F589L)**, **xDFG motif (NTRK1 G667C)** → **sterically block** first-generation inhibitor binding → **leads to** progression. **Off-target:** MAPK pathway reactivation and bypass-receptor (MET) signalling. *[Demonstrated — Xiao et al. 2026 (PMID 43093273) catalogue these three structural classes, solvent-front being "most frequently reported"; Hamran et al. 2025 describe "off-target bypass activation of alternative pathways like MAPK and MET"; Schmid et al. 2024 (PMID 39365700) demonstrated in vivo that "ERK activation promotes resistance to TRK kinase inhibition and identify MEK inhibition as a potential combination therapy."]*
    - *Sub-branch (lineage switch):* Gui et al. 2026 (PMID 42240026) report a MYH10::RET tumour that responded to RET inhibition then **relapsed by acquiring an NTRK1 fusion** — resistance via acquisition of a second kinase fusion.

### 6.2 Molecular pathways (with suggested terms)

| Pathway | Identifier | Role |
|---|---|---|
| Neurotrophin TRK receptor signalling | **GO:0048011** | Hijacked, constitutively on |
| Neurotrophin signalling pathway | **GO:0038179** | Parent process |
| MAPK cascade | **GO:0000165** | Principal effector arm |
| Positive regulation of MAPK cascade | **GO:0043410** | Direction of dysregulation |
| Signaling by NTRKs | **Reactome R-HSA-166520** | Canonical pathway map |
| Signaling by NTRK1 (TRKA) | **Reactome R-HSA-187037** | Most frequently altered receptor |
| PI3K–AKT, PLCγ arms | *(no verified GO ID retrieved)* | Canonical TRK outputs; **inferred** for this tumour |

### 6.3 Cellular processes
Proliferation, survival (apoptosis evasion — Vanoli et al. used **Annexin V** as the readout of TRK-inhibitor-induced apoptosis), migration and invasion (Gui et al. 2026), and **cell-cycle checkpoint loss** via CDKN2A deletion. Infiltrative growth into adipose tissue and skeletal muscle is the signature cellular behaviour.

### 6.4 Protein dysfunction
**Chimeric gain-of-function kinase.** Loss of the autoinhibitory extracellular/transmembrane module plus gain of a constitutive dimerisation module. UniProt references: **P04629** (NTRK1/TrkA), **Q16620** (NTRK2/TrkB), **Q16288** (NTRK3/TrkC), **P15056** (BRAF), **P04049** (RAF1), **P07949** (RET). No misfolding or aggregation mechanism is involved.

### 6.5 Metabolic, immune, tissue-damage and biochemical considerations
- **Metabolic changes:** no metabolomic or lipidomic study of this entity was retrievable. **No data.** Of indirect clinical note, **TRKB inhibition in the hypothalamus** is the proposed mechanism of treatment-associated **weight gain** (Xiao et al. 2026) — a drug effect, not a disease effect.
- **Immune involvement:** no autoimmunity or immunodeficiency. The only immune feature is a **stromal lymphocytic infiltrate**, present in 74% of hybrid and 50% of pure LPF-NT cases (Kao et al. 2020) — of unknown functional significance.
- **Tissue damage mechanisms:** **mass effect and infiltrative destruction**, plus **tumour necrosis** in high-grade cases (an adverse prognostic feature, Costigan et al. 2022). No oxidative-stress, ischaemic or fibrotic primary mechanism is described; the "keloidal collagen" is tumour-derived matrix, not reactive fibrosis.
- **Biochemical abnormalities:** no enzyme deficiency, ion-channel defect or circulating biochemical marker. The lesion is purely a kinase-signalling defect.

### 6.6 Molecular profiling

- **Transcriptomics:** Tauziède-Espariat et al. 2023 — *"All the tumours except one formed a single cluster within the hierarchical clustering of whole RNA-sequencing data."* Vanoli et al. 2023 — RNA-seq of the engineered LMNA::NTRK1 mesenchymal model showed *"enrichment in neuronal and neural crest developmental pathways"* with NESTIN and S100 upregulation.
- **Epigenomics:** a **distinct methylation class**, separable from infantile fibrosarcoma (§4.5).
- **Ultrastructure:** myofibroblastic differentiation by electron microscopy (Tauziède-Espariat et al. 2023).
- **Proteomics / metabolomics / lipidomics / spatial transcriptomics / single-cell:** **no studies retrieved.** Record as no data. (The only "proteomic" data in routine use is immunohistochemistry.)
- **Functional genomics screens (CRISPR/RNAi):** no DepMap or genome-wide screen specific to this entity was retrieved. CRISPR was used **constructively** (to build fusion models) rather than as a screen (Vanoli et al. 2023).

### 6.7 Cell types and anatomical context (ontology suggestions)

- **Cell of origin:** **myofibroblast cell — CL:0000186** (per ultrastructural/epigenomic evidence, Tauziède-Espariat et al. 2023). A fibroblastic/mesenchymal progenitor is the experimentally validated permissive context (Vanoli et al. 2023, hES-derived mesenchymal progenitors).
- **Biological processes:** GO:0048011, GO:0038179, GO:0000165, GO:0043410.
- **Note:** despite S100 expression, **SOX10 is consistently negative** (Suurmeijer et al. 2018; Yin et al. 2023), arguing **against** a Schwann-cell (true neural crest) origin — this is a key annotation distinction from MPNST and from melanocytic tumours.

---

## 7. Anatomical Structures Affected

### 7.1 Organ level

**Pooled anatomical distribution of 164 reported cases (Wu et al. 2025, *Front Oncol*, DOI 10.3389/fonc.2025.1526281):**
- **Viscera: 59.1% (97/164)** — uterus **51.6% (50/97)**, gastrointestinal tract **28.9% (28/97)**, lung **13.4% (13/97)**, liver **2.1% (2/97)**, other **4.1% (4/97)**
- **Soft tissue: 40.9% (67/164)** — limbs **50.8% (34/67)**, trunk **32.8% (22/67)**, head and neck **16.4% (11/67)**

**Age–site interaction:** *"Patients aged ≥21 years showed a higher incidence of visceral NTRK-RSCNs, whereas those under 21 years had"* a higher prevalence of soft-tissue tumours (*P*=0.000).

**Soft-tissue-predominant series (Kao et al. 2020, PMID 32506523, n=36):** extremities 25, trunk 9, scalp 2.

**Rare and unprecedented primary sites documented:**
- **Heart and pleura** — Tsai et al. 2022 (PMID 35149769): SQSTM1-NTRK3 in heart; TPM3-NTRK1 in pleura. The authors highlight *"the unprecedented cardiac and pleural locations."*
- **Prostate** — second reported NTRK-rearranged "prostatic stromal sarcoma" (Tsai et al. 2022)
- **Pancreas** — ETV6::NTRK3 with sclerosing epithelioid fibrosarcoma morphology (Wu et al. 2025)
- **Kidney, breast** — Spano et al. 2024 (PMID 38631176)
- **Bone / thoracic spine** — SPECC1L-NTRK3 (PMC11634941)
- **Salivary gland, skin, bone of head & neck** — Xu et al. 2023 (PMID 36638315): *"The anatomic locations were broad involving all tissue planes"*
- **Central nervous system** — Malik et al. 2025 (PMID 41340365): *"CNS kinase-altered spindle cell neoplasm is a CNS tumour of mesenchymal origin similar to its peripheral counterpart and with a meningioangiomatosis-like growth pattern, co-expression of CD34 and S100, and kinase gene rearrangements."*
- **Colon presenting as a polyp**, managed by polypectomy (PMC12522387)

**Body systems involved:** integumentary/musculoskeletal (primary), female reproductive, digestive, respiratory, cardiovascular, urinary, nervous (CNS variant).

### 7.2 Tissue and cell level

- **Tissue types:** connective/fibrous tissue, **subcutaneous adipose tissue** (infiltrated, not transformed — the fat is entrapped, producing the "lipofibromatosis-like" pattern), dermis, skeletal muscle (secondary infiltration), visceral smooth-muscle walls and submucosa, cervical stroma.
- **Cell population:** **myofibroblast cell (CL:0000186)** / mesenchymal fibroblastic progenitor.
- **Negative annotations (important):** not Schwann cells (SOX10−), not melanocytes, not interstitial cells of Cajal (KIT−/DOG1−), not smooth muscle (desmin− in the classic phenotype; note the exception reported by Corbin et al. 2026, PMID 41217387, of a uterine case *"diffusely positive for desmin and PR, negative for CD34 and S100"*).

### 7.3 Subcellular level

- **Plasma membrane / cytosol** — the chimeric kinase loses its transmembrane anchor and typically localises to the cytoplasm (or, for LMNA fusions, is tethered by the lamin A/C N-terminus). *Inferred from fusion architecture; no dedicated localisation study for this tumour retrieved.*
- **Nucleus** — relevant to IHC interpretation: Rudzinski et al. 2018 (PMID 29683818) — *"NTRK1 or NTRK2 rearrangements showed cytoplasmic staining, whereas NTRK3 showed nuclear +/- cytoplasmic staining,"* a direct readout of fusion-partner-determined subcellular localisation.
- No mitochondrial, lysosomal or ER pathology is implicated.

### 7.4 Localisation (UBERON terms, all verified via OLS4)

| Site | UBERON |
|---|---|
| Subcutaneous adipose tissue | **UBERON:0002190** |
| Hypodermis | **UBERON:0002072** |
| Limb | **UBERON:0002101** |
| Uterine cervix | **UBERON:0000002** |
| Uterus | **UBERON:0000995** |
| Superficial fascia | **UBERON:0011818** |

**Lateralisation:** **unilateral and solitary** in essentially all reported cases. No bilateral, symmetric or multifocal presentation is characteristic (multifocality, when present, reflects metastasis).

---

## 8. Temporal Development

### 8.1 Onset

- **Age:** congenital to the eighth decade. Kao et al. 2020: **0–77 years (mean 15.7, median 12)**, with **19% congenital or infantile**. Wu et al. 2025 pooled: **median 30 years, range 1 month–77 years**. Davis et al. 2019 (paediatric cohort, PMID 30585824): **birth to 15 years, median 4 months**.
- **Onset pattern:** **insidious and chronic** in the typical low-grade case — a painless, slowly enlarging mass. **Subacute/rapid** in the high-grade subset: Nahal et al. 2026 (PMID 42522692) describe *"rapid palmar mass growth"* in a 17-year-old.

### 8.2 Progression

**Staging:** there is no entity-specific staging system. In practice, **AJCC soft-tissue sarcoma staging** and **FNCLCC grading** are applied, but Davis et al. 2022 (PMID 34958503) caution that these tumours *"lack clear associations between traditional histologic grading features and outcome."*

**De facto morphologic stages/grades:**
1. **Lipofibromatosis-like neural tumour (LPF-NT) pattern** — low grade, fat-infiltrating, <4 mitoses/10 HPF in 81% (Kao et al. 2020); 4/13 cases in Yin et al. 2023
2. **Low-to-intermediate grade spindle cell neoplasm** with S100/CD34 co-expression
3. **High-grade MPNST-like / fibrosarcoma-like sarcoma** — 8/13 in Yin et al. 2023; **74% of visceral cases** (Wu et al. 2025); 5/7 in Suurmeijer et al. 2019
4. **High-grade transformation with heterologous elements** (pleomorphic liposarcoma, rhabdomyoblasts) — Tsai et al. 2022

**Progression rate:** variable; mostly slow. Recurrences have occurred as late as years after resection ("late recurrence" reports, e.g. PMC12446684).

**Disease course pattern:** **locally recurrent-progressive**; a minority become metastatic. Not episodic or relapsing-remitting.

**Duration:** chronic. Cured by complete excision in the majority; lifelong surveillance warranted given late recurrences.

### 8.3 Patterns

- **Remission:** **treatment-induced only.** No spontaneous regression is reported. Complete excision is curative in most low-grade cases: Kang et al. 2020 (PMID 32957984) report five ETV6-NTRK3 cases with *"excellent prognosis with no evidence of disease for an average of 11.7 years"* after complete resection.
- **Critical intervention windows:**
  1. **At initial diagnosis** — correct molecular classification before definitive surgery. Nahal et al. 2026 document a case misdiagnosed twice (synovial sarcoma, then fibrosarcomatous DFSP), treated with ineffective multiagent chemotherapy, and progressing to amputation before TPM3::NTRK1 was identified.
  2. **Neoadjuvant window** — TRK inhibition can convert unresectable tumours to resectable, enabling organ/limb preservation (ADVL1823 experience cited by Xiao et al. 2026).
  3. **Before high-grade transformation** — i.e. before CDKN2A/B loss.
  4. **At TRK-inhibitor resistance** — switch to a next-generation inhibitor (repotrectinib) or add MEK inhibition.

---

## 9. Inheritance and Population

### 9.1 Epidemiology

**No incidence or prevalence per 100,000 has been published for this entity.** It is not tracked in SEER, GBD, Orphanet or any national registry. What is available is *molecular* prevalence and *case-count* data:

**Molecular prevalence of NTRK fusions (Westphalen et al. 2021, PMID 34285332; n=295,676 FoundationCORE patients):**
- *"From 295,676 patients, NTRK gene fusions were found in 889 (prevalence = 0.30%)"* across 45 cancer types and 134 histological subtypes
- *"it was 0.28% in adults (aged ≥18 years) and 1.34% in paediatric patients (aged <18 years)"*
- *"children <5 years demonstrating the highest incidence of 2.28%"*
- **Soft tissue sarcoma specifically: 1.27% (79/6,216)** in adults
- Highest of any tumour type: **salivary gland tumours, 2.62%**

**Within sarcoma (Hamran et al. 2025, PMID 41400063; 18,077 sarcoma patients, 136 studies):** NTRK1-3 genomic alteration in **4.54% (821/18,077)**; confirmed fusions in 551. Most-represented categories: unclassified soft tissue sarcomas **11.09%**, gynaecological sarcomas **5.64%**, liposarcomas **3.37%**.

**Cumulative reported cases of the entity itself:** **164 cases** in the world literature as of the 2025 pooled review (Wu et al. 2025). Within sub-sites: **61 cases** in the female genital tract; Costigan et al. 2022 (PMID 35713627) assembled the then-largest uterine series at **15 cases**.

### 9.2 Inheritance and germline genetics

| Parameter | Status |
|---|---|
| Inheritance pattern | **Not heritable — somatic/sporadic.** No Mendelian or multifactorial inheritance. |
| Penetrance | **Not applicable** (no germline allele) |
| Expressivity | **Not applicable** as a germline concept; phenotypic variability is driven by fusion partner, kinase gene, and secondary CDKN2A/TP53 events |
| Genetic anticipation | **Not applicable** |
| Germline mosaicism | **Not reported** |
| Founder effects | **None reported** |
| Consanguinity | **No role** |
| Carrier frequency | **Not applicable** |

### 9.3 Population demographics

**Sex ratio — differs sharply by cohort composition, driven by the uterine contribution:**
- **Pooled all-sites (Wu et al. 2025, n=164): female predominance 2.2:1 (111 F : 53 M)** — driven by uterus/cervix being the single commonest visceral site
- **Soft-tissue-only (Kao et al. 2020, n=36): essentially equal — 19 M : 17 F**
- **Imaging cohort (Spano et al. 2024, n=12): 8 F : 4 M**
- **Paediatric Chinese cohort (Yin et al. 2023, n=13): "without sex differences"**
- **Paediatric (Davis et al. 2019, n=30): "equal sex distribution"**

→ **Annotation recommendation:** record sex ratio as **approximately 1:1 for soft-tissue tumours** and **strongly female-predominant for the overall reported series because of uterine/cervical cases**.

**Age distribution:** bimodal-skewed toward youth. 69% children in the soft-tissue LPF-NT cohort (Kao et al. 2020); 77% children in Yin et al. 2023; median 35 years in the uterine cohort (Costigan et al. 2022); median 30 years pooled across all sites.

**Geographic distribution:** **global, no endemic area.** Series have been reported from the USA (Memorial Sloan Kettering, Brigham and Women's, St Jude), Europe (France, Netherlands, Austria, Italy), China (Yin et al. 2023 — the largest Chinese series, 13 cases), Taiwan (Tsai et al. 2022), Korea (Kang et al. 2020) and Japan. No variant shows geographic clustering.

---

## 10. Diagnostics

### 10.1 Biopsy, histopathology and immunohistochemistry (the diagnostic core)

**Gross/microscopic:** ill-defined, infiltrative mass. Classic microscopic triad (Suurmeijer et al. 2018, PMID 30276917; NCIT:C178426 definition):
1. **Monomorphic/monotonous spindle cells** in vague fascicles or haphazard arrays
2. **Infiltration of subcutaneous fat** (the lipofibromatosis-like pattern), entrapping adipocytes
3. **Stromal and perivascular keloidal collagen / hyalinisation**

Ancillary features (Kao et al. 2020): lymphocytic infiltrate, staghorn (haemangiopericytoma-like) vessels, low mitotic activity. Kao et al. recognised **two presentations**: *"Pure LPFNT (n=12): monotonous spindle cells forming vague fascicles intervening between and admixed with the subcutaneous adipose tissue"* and *"Hybrid morphology (n=24): alternating LPFNT and solid components."*

**Immunohistochemistry panel:**

| Marker | Expected | Frequency |
|---|---|---|
| **Pan-TRK** (clone EPR17341 preferred) | Positive | **99% (101/102)**; 87.3% diffuse (Wu et al. 2025) |
| **CD34** | Positive | **79.5%** overall; 89.6% soft tissue vs 73.4% viscera |
| **S100 protein** | Positive | **81.9%** |
| **CD34 + S100 co-expression** | — | **69.3%** |
| **SOX10** | **Negative** | Consistently negative — key discriminator |
| **H3K27me3** | **Retained/intact** | Yin et al. 2023 — discriminates from MPNST |
| STAT6, desmin, CD117, DOG-1, AE1/AE3 | Negative | Wu et al. 2025 |
| CD30, nestin | Variably positive | Kang et al. 2020 reported nestin positivity |

**Pan-TRK IHC performance (SNOMED/CAP-relevant):**
- Hechtman et al., *Am J Surg Pathol* 2017 (PMID 28719467): **95.2% sensitivity, 100% specificity** for transcribed NTRK fusions
- Rudzinski et al., *Am J Surg Pathol* 2018 (PMID 29683818): **97% sensitive, 98% specific** in paediatric mesenchymal tumours; TrkA alone was *"100% sensitive and 63% specific"*
- Hung, Fletcher & Hornick, *Histopathology* 2018 (PMID 29863809): *"Pan-TRK was positive in all 15 (100%) infantile fibrosarcomas"*, diffuse in 93%; **8% of mimics false-positive**
- **Meta-analysis** — Hondelink et al., *Eur J Cancer* 2022 (PMID 35933886): pooled sensitivity **82%** across 224 NTRK-rearranged cases; *"NTRK3 fusions had more false negatives (27%) compared to NTRK1 (6%) and NTRK2 (14%)"*
- **Specificity caveat (critical)** — Tsai et al. 2022 (PMID 35149769, verbatim): *"At least moderate pan-TRK immunoreactivity was present in varying proportions of potential pathologic mimics, with BCOR-positive sarcoma (56%, 5/9), undifferentiated uterine sarcoma (50%, 3/6), and spindle cell/sclerosing rhabdomyosarcoma (33%, 2/6) being among the most frequent. This underscored the unsatisfactory specificity of pan-TRK immunohistochemistry and warranted molecular confirmation."*
- **Clone matters** — Haberecker et al., *Histopathology* 2023 (PMID 36759438): EPR17341 detected all NTRK1-3 rearrangements; other clones missed NTRK2/3; best specificity with A7H6R
- Cocchi et al., *Pathologica* 2026 (PMID 42157735), n=92 sarcomas: *"diffuse pan-TRK immunoreactivity in NTRK-wild-type tumours highlights the need for cautious interpretation"*
- Optimised pan-TRK IHC in the 2026 review (Xiao et al., PMID 43093273): **"94.36% sensitivity and 79.89% specificity"** — *"positive results still require molecular confirmation"*

### 10.2 Molecular/genetic testing

**Recommended algorithm (synthesised from Hamran et al. 2025, PMID 41400063; Surrey & Davis, *Cancer Genet* 2022, PMID 34794069; Xiao et al. 2026, PMID 43093273):**

- **High clinical/morphologic suspicion → go directly to RNA-based NGS.** Hamran et al.: *"RNA-based genomic sequencing provides the highest sensitivity and specificity in detecting NTRK1-3 fusions, with specificity reaching up to 100%."*
- **Lower suspicion / screening context → pan-TRK IHC first, then confirm positives by RNA-based NGS.**
- **RNA-based NGS is preferred over DNA-based** because NTRK intronic regions are large and repetitive, and because RNA sequencing identifies the **partner gene** and confirms an in-frame, kinase-domain-retaining transcript (relevant to the "fusion of uncertain significance" problem, Yakoub et al. 2026).

**Modality utility for this disease:**

| Test | Utility |
|---|---|
| **RNA-based NGS (fusion panel / anchored multiplex PCR)** | **First-line confirmatory.** Highest yield; identifies partner |
| **DNA hybrid-capture NGS** | Useful; also detects CDKN2A/B deletion and TP53 — **prognostically valuable** |
| **FISH (break-apart)** | Rapid, widely available, but partner-blind and interpretation-limited. Yin et al. 2023: NTRK1 rearrangement *"positive (7/13, 54%) or suspicious for positivity (6/13, 46%)"* — i.e. **46% gave non-classic signal patterns**; authors recommend NGS *"for highly suspected cases in which FISH signal patterns are not discernible as classic positive patterns, particularly if targeted therapy is considered."* Cocchi et al. 2026: FISH 23.5% vs NGS 25% positivity in 92 sarcomas |
| **RT-PCR / Sanger** | Confirmatory for known fusions |
| **DNA methylation array profiling** | **Emerging and powerful** — defines the entity's own methylation class (Tauziède-Espariat et al. 2023). Useful in morphologically ambiguous cases |
| **Whole exome sequencing (WES)** | Research/secondary — used by Tsai et al. 2022 to identify TP53 splice-site mutation |
| **Whole genome sequencing (WGS)** | Not routine; would resolve complex breakpoints |
| **Chromosomal microarray (CMA)** | Limited; detects CDKN2A/B loss but not balanced fusions |
| **Karyotyping** | Historical interest only |
| **Single gene testing / repeat expansion / mtDNA testing** | **Not applicable** |
| **Germline testing** | **Not indicated** — no hereditary predisposition |

**Omics-based diagnostics:** RNA-seq (routine, see above) and methylation profiling (emerging) are established. **Proteomics and metabolomics have no diagnostic role.** **Liquid biopsy**: plasma ctDNA fusion detection is used in other NTRK-fusion cancers and for tracking resistance mutations, but **no sarcoma-specific validation for this entity was retrieved** — record as unvalidated.

### 10.3 Imaging

Spano et al., *Clin Imaging* 2024 (PMID 38631176; DOI 10.1016/j.clinimag.2024.110134) provide the **only dedicated imaging series (n=12)**:
- **MRI (n=4):** *"All four tumors displayed masses with partially or well-circumscribed borders, linear hypointense signal foci"* with contrast enhancement; haemorrhage in 2/4; fluid–fluid levels in 1; a "tail sign" in 1
- **CT (n=4):** non-calcified soft-tissue-density masses, well-circumscribed, **no intralesional fat**
- **Ultrasound (n=2):** hypoechoic, well-marginated, with internal vascular flow
- **PET (n=5):** **primary tumours mostly non-FDG-avid; metastases uniformly FDG-avid (4/4, mean SUVmax 14)** — clinically important: a non-avid primary does not exclude the diagnosis, but FDG-PET is useful for metastatic staging

Note the apparent paradox: imaging borders often look circumscribed even though histology is infiltrative.

### 10.4 Laboratory tests, biomarkers, functional tests, electrophysiology

- **Laboratory tests (blood/urine):** **none diagnostic.** No specific enzyme assay, serum marker or urinary metabolite. LOINC-codable tests contribute only to general oncologic workup.
- **Biomarkers:** the **NTRK/kinase fusion itself is the only validated biomarker** — it is simultaneously diagnostic and **predictive** (FDA companion-diagnostic context for larotrectinib/entrectinib/repotrectinib). **Prognostic biomarkers:** CDKN2A/B homozygous deletion and NTRK3 (vs NTRK1) fusion (see §11).
- **Functional tests / electrophysiology (EEG, EMG, ECG, NCS, PFT):** **not applicable** except as site-specific perioperative assessment (e.g. ECG/echocardiography for the cardiac primary reported by Tsai et al. 2022).

### 10.5 Clinical criteria and differential diagnosis

**There are no formal consensus diagnostic criteria** (DSM/society guideline equivalents do not exist for this entity). Diagnosis is **integrative**: compatible morphology + CD34/S100 co-expression + SOX10 negativity + pan-TRK positivity + **molecularly confirmed in-frame kinase fusion**. Sbaraglia et al. 2021 frame the principle: *"Pathologic diagnosis represents the integration of morphologic, immunohistochemical and molecular characteristics."*

**Differential diagnosis with distinguishing features:**

| Mimic | Distinguishing feature |
|---|---|
| **Lipofibromatosis (classic)** | No NTRK rearrangement; Agaram et al. 2016 found NTRK1 fusions in **71%** of LPF-NT but in classic lipofibromatosis they were absent |
| **Infantile fibrosarcoma** | ETV6::NTRK3 in up to 90%; densely cellular primitive fascicular pattern; **separate DNA methylation class** (Tauziède-Espariat et al. 2023); typically infants |
| **MPNST** | **H3K27me3 LOSS** (retained in kinase-altered SCN); SOX10 may be positive; NF1 context |
| **DFSP (incl. fibrosarcomatous)** | CD34+ but S100−; COL1A1::PDGFB. **Pitfall:** PDGFD-rearranged DFSP can express **both pan-TRK and S100** (Podesta et al., *J Cutan Pathol*; PMID 42549563) |
| **Inflammatory myofibroblastic tumour** | ALK (60%), SMA/desmin+; myxoid, inflammatory |
| **Solitary fibrous tumour** | STAT6 nuclear positive (negative here) |
| **GIST** | KIT/DOG1 positive (negative here) |
| **Spindle cell/sclerosing rhabdomyosarcoma** | Myogenin/MyoD1+; **33% show ≥moderate pan-TRK staining** (Tsai et al. 2022) |
| **BCOR-rearranged sarcoma** | **56% pan-TRK false-positive** (Tsai et al. 2022); BCOR IHC/fusion |
| **Undifferentiated uterine sarcoma** | **50% pan-TRK false-positive** (Tsai et al. 2022) |
| **Synovial sarcoma** | SS18::SSX fusion; TLE1+ |
| **S100+/CD34+ cervical tumour with EGFR mutation** | Phenotypically and epigenetically overlapping but **EGFR-mutant, not fusion-driven** (PMID 39387892) |
| **GAB1::ABL1 spindle cell tumour** | Separate methylation position near DFSP; benign behaviour (PMID 42794529) |
| **FGFR1-fusion paediatric mesenchymal tumour** | CD34+ but **S100−, pan-TRK−, ALK−** (Warmke et al., PMID 37265193) |
| **Meningioangiomatosis (for CNS cases)** | CNS kinase-altered SCN has a *"meningioangiomatosis-like growth pattern"* but carries kinase fusions (Malik et al. 2025) |

### 10.6 Screening

**No screening exists or is indicated.** There is no newborn screening, no carrier screening, and no cascade screening — because the disorder is somatic and sporadic. The only analogous activity is **reflex molecular testing of difficult-to-classify spindle cell neoplasms**; Baranov & Hornick (CAP) state: *"Pathologists should have a low threshold to recommend molecular diagnostics to identify a kinase fusion in difficult-to-classify histologically uniform spindle cell neoplasms."*

---

## 11. Outcome / Prognosis

### 11.1 Survival and mortality

**No population-level survival statistics exist** (no SEER/registry capture). Available cohort data:

| Cohort | Outcome |
|---|---|
| Kao et al. 2020, soft tissue, n=19 with follow-up (PMID 32506523) | **No disease-related deaths**; 15/19 (79%) disease-free; local recurrence 5/19 (26%); distant metastasis 1/19 (3%) |
| Spano et al. 2024, imaging cohort, n=12 (PMID 38631176) | **9/12 (75%) alive** at review; 8/12 developed metastases |
| Costigan et al. 2022, uterine, n=15 (PMID 35713627) | Follow-up in 9 patients, of whom **3 died of disease** |
| Kang et al. 2020, paediatric ETV6-NTRK3, n=5 (PMID 32957984) | *"Excellent prognosis with no evidence of disease for an average of 11.7 years"* |
| Wu et al. 2025 pooled, n=122 with follow-up | **26.1% (30/122) developed recurrence or metastasis**, at 1–60 months |
| Yin et al. 2023, n=13 (PMID 36641377) | *"Four patients developed local recurrence and two of them suffered metastasis"* |
| Davis et al. 2019, paediatric (PMID 30585824) | Recurrence **11% (classic ETV6-NTRK3)** vs **40% (variant fusions)**; metastasis **18%** vs **25%** — *"No statistical differences emerged between classic and variant cohorts"* |
| Suurmeijer et al. 2019, NTRK3 series (PMID 31112350) | **Two of five high-grade cases developed lung metastases** |

**Worked example of an aggressive course:** Cao et al., *Front Oncol* 2024 (DOI 10.3389/fonc.2024.1308916) — a 50-year-old with an 8.6×11.4×12.4 cm pelvic TPM3-NTRK1 tumour (Ki-67 ~60%, with TP53, CDKN2A and CDKN2B mutations); imatinib and sunitinib failed, tumour doubled in 2 months, liver and lung metastases developed after total pelvic resection, and the patient **died of multi-organ failure ~1.5 months post-surgery**. The authors note that *"NTRK inhibitors, including Entrectinib and Larotrectinib, showed efficacy and safety in treating advanced TRK fusion sarcomas,"* though this patient never received one — illustrating the cost of delayed molecular diagnosis.

**Metastatic pattern:** **lung-dominant.** Spano et al. 2024: pulmonary metastases in **7/8 (88%)** of metastatic patients; also liver, bone, soft tissue, lymph nodes, pancreas, colon and cerebellum.

**Disease-specific mortality:** not quantifiable at population level. Deaths occur predominantly in high-grade, CDKN2A-deleted, visceral/uterine tumours.

### 11.2 Morbidity and function

- **Local recurrence is the dominant morbidity** (26% in Kao et al.; 26.1% recurrence-or-metastasis pooled).
- **Surgical morbidity**: amputation and mutilating resections in extremity cases, particularly after misdiagnosis.
- **Disability outcomes / ICF-coded data:** **none published.**
- **Quality-of-life measures:** **none published** (no EQ-5D/SF-36/PROMIS study).

### 11.3 Complications
Local destructive growth; metastasis (lung first); organ-specific complications by site (uterine bleeding, GI obstruction/bleeding, airway or cardiac compromise in rare sites); surgical complications; TRK-inhibitor toxicities (§12.6); acquired resistance.

### 11.4 Prognostic factors — the best-validated set

**Costigan et al. 2022 (PMID 35713627, uterine, verbatim):** *"By incorporating outcome data of previously reported tumors, adverse prognostic features were identified, including a **mitotic index ≥8 per 10 high-power fields, lymphovascular invasion, necrosis, and NTRK3 fusion**. Patients with tumors which lacked any of these 4 features had an excellent prognosis."*

**Additional prognostic factors:**
- **CDKN2A/CDKN2B homozygous deletion** → high-grade morphology and worse outcome (Wu et al. 2025; Tsai et al. 2022; Yakoub et al. 2026)
- **Positive surgical margins** (Wu et al. 2025)
- **Visceral location** — 74% of visceral cases are high-grade vs the soft-tissue predominance of LPF-NT (Wu et al. 2025)
- **TP53 mutation** (Costigan et al. 2022; Tsai et al. 2022)
- **Fusion partner identity** — MYH10::RET more aggressive than CCDC6::RET (Gui et al. 2026); TPM3-NTRK1 most aggressive in vivo (Schmid et al. 2024)
- **Access to TRK inhibition** — the most modifiable prognostic factor

**Prognostic caution:** conventional grading underperforms here (Davis et al. 2022, PMID 34958503).

---

## 12. Treatment

### 12.1 Surgery — the backbone

**Complete surgical resection with negative margins is first-line and often curative for localised disease.** Wu et al. 2025: **156/164 patients underwent resection**; 16.7% received adjuvant radiotherapy or targeted therapy. Positive margins predict recurrence.

Site-specific/conservative approaches are documented: **fertility-sparing conservative surgery for cervical tumours in young women** (PMC10319898) and **polypectomy alone for a low-grade colonic polyp presentation** (PMC12522387).

*Suggested NCIT intervention terms: surgical resection / wide local excision (NCIT codes not verified in this session).*

### 12.2 Targeted therapy — TRK inhibitors (the transformative development)

**First-generation, highly selective TRK inhibitors**

| Drug | NCIT | Regulatory status (per sources retrieved) |
|---|---|---|
| **Larotrectinib** (Vitrakvi) | **NCIT:C115977** (sulfate: NCIT:C156895) | Tissue-agnostic **accelerated FDA approval November 2018**; full approval reported April 2025 |
| **Entrectinib** (Rozlytrek) | **NCIT:C114984** | Tissue-agnostic **FDA approval August 2019**; also ROS1/ALK active; documented **intracranial activity** |
| **Repotrectinib** (Augtyro, TPX-0005) | **NCIT:C133821** | **Accelerated FDA approval June 2024** for patients ≥12 y with locally advanced/metastatic NTRK fusion-positive solid tumours |
| **Selitrectinib** (LOXO-195) | **NCIT:C138160** | Next-generation; *"development subsequently… deprioritized by the sponsor"* (Xiao et al. 2026) |

*Approval dates were retrieved from web-search summaries of "Tissue-Agnostic Targeting of Neurotrophic Tyrosine Receptor Kinase Fusions: Current Approvals and Future Directions" (Cancers 2024; DOI 10.3390/cancers16193395; PMC11475940) and the Pharmaceuticals 2026 review (PMID 43093273). I did not fetch the FDA label pages directly — treat the dates as high- but not maximal-confidence.*

**Efficacy data (sarcoma-specific and pan-tumour):**

- **Kummar et al., *Cancer* 2023 (PMID 37769113; DOI 10.1002/cncr.35036)** — the key sarcoma dataset, verbatim: *"At the data cutoff, 36 adult patients with TRK fusion sarcomas had initiated larotrectinib therapy: two (6%) patients had bone sarcomas, four (11%) had gastrointestinal stromal tumors, and 30 (83%) had soft tissue sarcomas. All patients were evaluable for response and demonstrated an **objective response rate of 58% (95% confidence interval, 41-74)**. Patients responded well to larotrectinib regardless of number of prior lines of therapy."* Conclusion: *"Larotrectinib demonstrated robust and durable responses, extended survival benefit, and a favorable safety profile in adult patients with TRK fusion sarcomas with longer follow-up."*
- **Median PFS in that adult sarcoma population: 28.3 months (95% CI, 7.6–55.7)** (Xiao et al. 2026, PMID 43093273)
- **Pan-tumour pooled larotrectinib ORR: 75% (95% CI 61–85)** in the original 55-patient pooled analysis; **94% ORR in newly diagnosed infantile fibrosarcoma** (Xiao et al. 2026)
- **Entrectinib: 57% ORR** in the NTRK fusion-positive primary efficacy population, with intracranial activity (Xiao et al. 2026)
- **Systematic review across sarcomas (Hamran et al. 2025, PMID 41400063):** larotrectinib in 142 patients — response **83.80% (119/142)**, mortality **2.82% (4/142)**, recurrence **2.11% (3/142)**, metastasis **8.45% (12/142)**. Entrectinib in 33 patients — response **63.64% (21/33)**
- **Wu et al. 2025 pooled entity-level figures:** larotrectinib ORR **69%**, CR **27%**, median PFS **30.8 months**; entrectinib PR **45.4%**, CR **15.7%**, median PFS **13.8 months**
- **Repotrectinib (TRIDENT-1):** ORR **59% in TKI-naive (n=51)** and **48% in TKI-pretreated (n=69)**; **53%** in patients with solvent-front mutations (Xiao et al. 2026)
- **In the dedicated imaging cohort**, 4/12 patients received a TRK inhibitor: *"all four patients showed an initial improvement in disease burden on imaging"*; response duration 4–61 months; 2 sustained, 2 developed resistance (Spano et al. 2024)

### 12.3 Targeted therapy for non-NTRK kinase fusions

- **RAF1/BRAF fusions → MEK inhibition.** **Trametinib (NCIT:C77908)** produced *"prolonged clinical benefit and metabolic response on imaging"* in a spindle cell sarcoma with **QKI-RAF1** fusion (*JCO Precis Oncol*; DOI 10.1200/PO.21.00303). A paediatric **MAP4-RAF1** solid tumour was successfully treated with MEK inhibition in the adjuvant setting (*npj Precis Oncol* 2025; DOI 10.1038/s41698-025-00996-5). RAF1 fusions are also reported sensitive to the pan-RAF inhibitor LY3009120 and to cobimetinib.
- **ALK / ROS1 fusions → crizotinib** (Baranov & Hornick, CAP).
- **RET fusions → selective RET inhibitors** (Davis et al. 2020, PMID 31994201: lesions were *"responsive to kinase inhibitor therapy"*; Gui et al. 2026 describe sequential third-generation RET and NTRK inhibitors).
- **Summary from CAP (Baranov & Hornick):** *"Larotrectinib and entrectinib for NTRK fusions; Trametinib for BRAF and RAF1-rearranged tumors; Crizotinib for ALK and ROS1-rearranged IMTs."*

### 12.4 Treatment strategy / algorithm

1. **Localised, resectable, low-grade** → complete excision with negative margins; surveillance. Adjuvant therapy generally **not** indicated.
2. **Localised but unresectable or resectable only with major morbidity** → **neoadjuvant TRK inhibitor** to enable organ/limb-sparing surgery (ADVL1823 precedent; Xiao et al. 2026).
3. **Advanced/metastatic, NTRK-fused** → first-generation TRK inhibitor (larotrectinib or entrectinib; entrectinib preferred for CNS disease given intracranial activity).
4. **On-target resistance (solvent-front/gatekeeper/xDFG)** → **repotrectinib**.
5. **Off-target/ERK-mediated resistance** → consider **TRK + MEK combination** — supported by in vivo evidence: Schmid et al. 2024 (PMID 39365700) *"show that ERK activation promotes resistance to TRK kinase inhibition and identify MEK inhibition as a potential combination therapy."*
6. **Non-NTRK kinase fusion** → genotype-matched agent (§12.3).
7. **Conventional cytotoxic chemotherapy** has limited and unproven benefit; multiple reports describe progression through multiagent chemotherapy (Nahal et al. 2026, PMID 42522692) and through non-matched TKIs (imatinib, sunitinib — Cao et al. 2024).

**Radiotherapy:** used adjuvantly in a minority (part of the 16.7% receiving adjuvant RT/targeted therapy, Wu et al. 2025). No dedicated evidence base.

### 12.5 Personalised medicine

This entity is a **paradigm case of genotype-directed, tissue-agnostic oncology**. Hamran et al. 2025 conclude: *"NTRK1-3 fusions are rare in soft tissue sarcomas. TRK inhibitors show high efficacy in sarcomas, emphasizing the necessity of genomic testing in all cases."* Kummar et al. 2023 conclude: *"testing for NTRK gene fusions should be incorporated into the clinical management of adult patients with various types of sarcomas."*

### 12.6 Adverse events and pharmacogenomics

- **Kummar et al. 2023 (verbatim):** *"Adverse events (AEs) were mostly grade 1/2. Grade 3 treatment-emergent AEs (TEAEs) occurred in 15 (42%) patients. There were no grade 4 TEAEs. Two grade 5 TEAEs were reported, neither of which were considered related to larotrectinib. Four (11%) patients permanently discontinued treatment due to TEAEs."*
- **Class on-target toxicities** (Xiao et al. 2026): **weight gain** (attributed to *"TRKB inhibition in the hypothalamus"*), **dizziness**, **fatigue**, **elevated transaminases**. Managed by *"dose modification and supportive care."*
- **Pharmacogenomics:** no PharmGKB/CPIC germline pharmacogenomic guideline specific to TRK inhibitors was retrieved. The actionable "pharmacogenomics" here is **somatic**: the fusion predicts response; the secondary kinase-domain mutation predicts resistance.

### 12.7 Advanced therapeutics not applicable
- **Gene therapy, gene editing, cell therapy (CAR-T), RNA-based therapeutics (ASO/siRNA/mRNA):** **no clinical programmes identified for this entity.** CRISPR has been used only to *build models* (Vanoli et al. 2023).
- **Immunotherapy (checkpoint inhibitors):** no evidence base specific to this entity. Of note, the Children's Oncology Group Novel Agents Working Group for paediatric non-rhabdomyosarcoma STS identified *"immune checkpoint inhibitors and tyrosine kinase inhibitors"* as priority candidate classes for future phase 2/3 trials (Crane et al., *Eur J Cancer* 2025; PMID 40651390).

### 12.8 Experimental treatments / trials (NCT identifiers retrieved from ClinicalTrials.gov API)

| NCT | Title / agent | Status | Phase |
|---|---|---|---|
| **NCT02576431** | Larotrectinib in adults and children with NTRK-fusion-positive solid tumours (NAVIGATE) | Completed (start 2015-09-30) | 2 |
| **NCT02122913** | Larotrectinib first-in-human safety study in adults | — | 1 |
| **NCT02637687** | Larotrectinib in children (SCOUT) | — | 1/2 |
| **NCT02568267** | Entrectinib basket study (STARTRK-2) | Completed (start 2015-11-19) | 2 |
| **NCT03213704** | Larotrectinib in relapsed/refractory advanced solid tumours (COG/NCI-paediatric) | Active, not recruiting (start 2017-08-23) | 2 |
| **NCT05236257** | Larotrectinib vs standard of care, infantile fibrosarcoma | Completed (start 2022-03-10) | — |
| **NCT04901806** | PBI-200 in NTRK-fusion-positive solid tumours | **Terminated** (start 2021-07-20) | 1 |
| NCT03834961 | Larotrectinib in previously untreated TRK fusion solid tumours and TRK fusion relapsed acute leukaemia | — | — |

**Supportive care and rehabilitation:** standard oncologic principles (pain control, nutrition, physiotherapy/occupational therapy after extremity surgery). **No disease-specific supportive-care guideline exists.**

---

## 13. Prevention

**This section is largely "not applicable" and should be annotated as such.** Because the disease arises from a stochastic somatic rearrangement with no known heritable or environmental cause, conventional prevention does not apply.

- **Primary prevention:** **None available or indicated.** No modifiable risk factor is known; no vaccination or risk-factor modification strategy exists.
- **Secondary prevention (early detection):** **No population screening.** The practical equivalent is **diagnostic vigilance** — maintaining a low threshold for pan-TRK IHC and RNA-based NGS in unclassifiable spindle cell neoplasms (Baranov & Hornick, CAP; Nahal et al. 2026, PMID 42522692, explicitly recommend *"incorporating pan-TRK testing early in workup"* after documenting a case that reached amputation through serial misdiagnosis).
- **Tertiary prevention (preventing complications in affected patients):**
  - **Negative-margin resection** to prevent local recurrence (positive margins are a documented adverse factor — Wu et al. 2025)
  - **Long-term surveillance imaging** — late recurrences are documented (PMC12446684); chest imaging is warranted given lung-dominant metastasis (88% of metastatic patients — Spano et al. 2024)
  - **Serial molecular monitoring on targeted therapy** to detect resistance mutations early — Gui et al. 2026 emphasise *"the necessity for continuous genomic monitoring to identify resistance mechanisms"*
  - **Neoadjuvant TRK inhibition** to prevent mutilating surgery
- **Immunisation:** **Not applicable** — no infectious etiology.
- **Genetic screening (carrier screening, PGD, prenatal testing):** **Not applicable** — no germline predisposition.
- **Genetic counselling:** **Not indicated for recurrence risk.** Counselling should instead clarify, when families ask, that the fusion is **somatic and non-heritable**, and must explicitly distinguish this from germline *NTRK1* loss-of-function disease (CIPA/HSAN IV, OMIM #256800), which is autosomal recessive and heritable.
- **Public health / environmental interventions, prophylactic medication:** **None applicable.**
- **Risk stratification (for management, not prevention):** apply the Costigan 4-factor model (mitotic index ≥8/10 HPF, lymphovascular invasion, necrosis, NTRK3 fusion) plus CDKN2A/B status.

---

## 14. Other Species / Natural Disease

**This is the weakest-evidenced section; most entries must be recorded as "no data."**

- **Taxonomy:** No naturally occurring animal counterpart of kinase-altered spindle cell neoplasm has been reported. I searched specifically for **canine NTRK-fusion sarcoma** and found **no reports**. Species relevant to this entity are therefore experimental: *Homo sapiens* (NCBI:txid9606) and *Mus musculus* (NCBI:txid10090) as a model.
- **Breed (VBO):** **No data** — no breed predisposition exists because no natural animal disease is documented.
- **Orthologous genes:** mouse orthologues *Ntrk1*, *Ntrk2*, *Ntrk3*, *Braf*, *Raf1*, *Ret* exist and are functionally conserved (the receptors are deeply conserved across vertebrates), but **I did not retrieve specific NCBI Gene IDs for the mouse orthologues in this session** — these should be verified before entry into the knowledge base.
- **Natural disease in other species / OMIA:** **No OMIA entry retrieved.** Veterinary relevance is currently nil.
- **Comparative biology:** Canine sarcomas are a well-established comparative-oncology platform — human-similar gene fusions have been found in canine cancers (e.g. a canine DFSP-like tumour with an equivalent *COL3A1-PDGFB* fusion; AACR *Cancer Res* 2017, "Discovery of Human-Similar Gene Fusions in Canine Cancers") — so a canine counterpart is **plausible but unreported**. Record as a research gap.
- **Evolutionary conservation of mechanism:** The TRK neurotrophin signalling axis is conserved across vertebrates, and RAS-MAPK signalling across metazoa; the *mechanism* (fusion-driven constitutive RTK activation → MAPK output) is generic and conserved. The *specific disease* is not.
- **Zoonotic potential / cross-species transmission:** **Not applicable.** This is a non-transmissible somatic neoplasm.

---

## 15. Model Organisms

### 15.1 In vitro / cellular models — the best-developed resource

**Vanoli et al., *Oncogenesis* 2023 (PMID 36801905; DOI 10.1038/s41389-023-00454-6)** — *"Generating in vitro models of NTRK-fusion mesenchymal neoplasia as tools for investigating kinase oncogenic activation and response to targeted therapy."* This is the **reference isogenic model system** for this entity.

- **Platform:** human embryonic stem (hES) cells and hES-derived **mesenchymal progenitors (hES-MP)**
- **Models built by CRISPR engineering:**
  - **LMNA::NTRK1** — generated via **interstitial deletion (~0.7 Mb)** using HDR or NHEJ after CRISPR-induced double-strand breaks; clones 1.14, 3.3, 13
  - **ETV6::NTRK3** — generated as a **balanced t(12;15) translocation** by HDR with a selectable marker; clone G2-6
- **Key mechanistic finding (cell-of-origin dependence):** *"Expression of LMNA::NTRK1 or ETV6::NTRK3 fusions… did not affect cell proliferation"* in hES cells, and *"phosphorylation of TRKA… can be detected only in mesenchymal progenitors."*
- **Signalling:** *"phosphorylation of ERK1/2 is constitutively induced… and is reduced to the level of the isogenic clone 3 after a short treatment"*
- **Transcriptome:** enrichment of neuronal/neural-crest developmental pathways; upregulation of **NESTIN, S100**
- **Drug sensitivity:** entrectinib reduced TRKA phosphorylation at **5 nM**; larotrectinib at **100 nM**; *"Entrectinib induces the same levels of Annexin V as Larotrectinib at a concentration 10 times lower."* Continuous 7-day exposure showed dose-dependent sensitivity in fusion-positive but not isogenic control lines
- **Stated purpose:** a *"tool to study the tumor-acquired resistance to TRK inhibitors and to identify druggable targets"*

**Patient-derived models:** a **patient-derived LMNA::NTRK1-rearranged soft tissue sarcoma cell model** with **acquired resistance** to TRK inhibition has been established ex vivo (surfaced in literature search; primary citation not fully retrieved — flagged for verification).

**Isogenic fusion-partner comparison:** Gui et al. 2026 (PMID 42240026) established **isogenic lines expressing MYH10::RET vs CCDC6::RET**, demonstrating ~3-fold higher kinase activity and greater proliferation/migration/invasion for MYH10::RET.

### 15.2 In vivo models

**Schmid et al., *Cell Reports* 2024 (PMID 39365700; DOI 10.1016/j.celrep.2024.114829)** — *"ERK signaling promotes resistance to TRK kinase inhibition in NTRK fusion-driven glioma mouse models."* Verbatim abstract: *"Here, we develop a series of genetically engineered mouse models of treatment-naive and -experienced NTRK1/2/3 fusion-driven gliomas. **All tested NTRK fusions are oncogenic in vivo.** The NTRK variant, N-terminal fusion partners, and resistance-associated point mutations all influence tumor histology and aggressiveness. Additional tumor suppressor losses greatly enhance tumor aggressiveness. Treatment with TRK kinase inhibitors significantly extends the survival of NTRK fusion-driven glioma mice, but fails to fully eradicate tumors, leading to recurrence upon treatment discontinuation. Finally, we show that ERK activation promotes resistance to TRK kinase inhibition and identify MEK inhibition as a potential combination therapy. These models will be invaluable tools to study therapy resistance of NTRK fusion tumors."*

- **Model type:** genetically engineered mouse model, **RCAS/tv-a somatic gene transfer**
- **Fusions modelled:** nine NTRK fusions cloned into the RCAS retroviral vector, including **TPM3-NTRK1 (TN1)** and **CHTOP-NTRK1 (CN1)**; TPM3-NTRK1-induced tumours were the most aggressive
- **Phenotype recapitulated:** fusion-driven tumorigenesis, TKI sensitivity, TKI resistance, tumour-suppressor-loss-accelerated aggressiveness
- **Critical limitation for this disease entry:** these are **glioma** models, not soft-tissue spindle cell neoplasm models. They faithfully model the **kinase-signalling and resistance biology** but **not** the mesenchymal/myofibroblastic lineage, the LPF-NT morphology, the fat-infiltrating growth pattern, or the anatomical distribution.

### 15.3 Model types available vs absent

| Model type | Status |
|---|---|
| **CRISPR knock-in isogenic human mesenchymal progenitors** (LMNA::NTRK1; ETV6::NTRK3) | ✅ Available — Vanoli et al. 2023 |
| **Isogenic RET-fusion cell lines** | ✅ Available — Gui et al. 2026 |
| **RCAS/tv-a GEMM (NTRK1/2/3 fusions, glioma context)** | ✅ Available — Schmid et al. 2024 |
| **Patient-derived cell model with acquired TRK-inhibitor resistance** | ✅ Reported (verification needed) |
| **GEMM of mesenchymal/soft-tissue NTRK-fusion spindle cell neoplasm** | ❌ **None retrieved — a clear gap** |
| **Patient-derived xenograft (PDX) of this entity** | ❌ None retrieved |
| **Organoid / iPSC-derived disease model** | ❌ None (the hES-MP system is the nearest) |
| **Zebrafish, Drosophila, C. elegans, yeast models** | ❌ None retrieved |
| **Conditional / humanised / knockout mouse lines specific to this entity** | ❌ None retrieved |
| **Induced (drug/surgical/environmental) models** | ❌ Not applicable — no environmental etiology to induce |

### 15.4 Research applications supported by existing models
Mechanism of oncogenic kinase activation; cell-of-origin permissiveness; downstream MAPK dependency; TRK-inhibitor pharmacodynamics and comparative potency; acquired-resistance mechanisms (on-target mutations and ERK-mediated bypass); rational combination-therapy testing (TRK + MEK).

### 15.5 Model databases to query
MGI, IMPC, KOMP, IMSR, EMMA, MMRRC (mouse); Cellosaurus and ATCC (cell lines); DepMap (dependency screens); Alliance of Genome Resources (orthology). **Note:** I did not retrieve entity-specific records from any of these in this session; they should be queried directly when populating the knowledge base.

---

## Summary of ontology term suggestions (all IDs verified in this session unless marked)

**Disease:** NCIT:C178426 (NTRK-Rearranged Spindle Cell Neoplasm); NCIT:C188964 (childhood); NCIT:C207263 (skin). *MONDO: none exists — recommend a new MONDO term xrefed to NCIT:C178426, parented under MONDO:0020663 (malignant spindle cell neoplasm) / MONDO:0002927 (spindle cell sarcoma).*

**Genes (HGNC):** NTRK1 HGNC:8031 · NTRK2 HGNC:8032 · NTRK3 HGNC:8033 · BRAF HGNC:1097 · RAF1 HGNC:9829 · RET HGNC:9967 · ALK HGNC:427 · ROS1 HGNC:10261 · MET HGNC:7029 · CDKN2A HGNC:1787 · ETV6 HGNC:3495 · LMNA HGNC:6636 · TPM3 HGNC:12012 · TPR HGNC:12017 · NCOA4 HGNC:7671

**OMIM (gene):** NTRK1 191315 · NTRK2 600456 · NTRK3 191316 · BRAF 164757 · RAF1 164760 · RET 164761

**UniProt:** P04629 · Q16620 · Q16288 · P15056 · P04049 · P07949

**GO (biological process):** GO:0048011 · GO:0038179 · GO:0000165 · GO:0043410

**Reactome:** R-HSA-166520 · R-HSA-187037

**CL:** CL:0000186 (myofibroblast cell)

**UBERON:** UBERON:0002190 · UBERON:0002072 · UBERON:0011818 · UBERON:0002101 · UBERON:0000002 · UBERON:0000995

**HPO:** HP:0100242 · HP:0030448 · HP:0100244 · HP:0100697 · HP:0001482 · HP:6000840 · HP:0100608 · HP:0033840 · HP:0100833

**NCIT (interventions):** Larotrectinib NCIT:C115977 · Larotrectinib sulfate NCIT:C156895 · Entrectinib NCIT:C114984 · Repotrectinib NCIT:C133821 · Selitrectinib NCIT:C138160 · Trametinib NCIT:C77908

**CHEBI:** no CHEBI identifiers were retrieved this session — the TRK inhibitors should be CHEBI-mapped separately before entry.

---

## Explicit statements of what could NOT be retrieved

For knowledge-base honesty, the following were searched for and **not found**, rather than omitted:
- MONDO ID, Orphanet ID, OMIM disease entry, MeSH descriptor, dedicated ICD-10/ICD-11/ICD-O code
- Any incidence or prevalence per 100,000; any registry or natural-history cohort
- Any QoL instrument data (EQ-5D, SF-36, PROMIS) for this entity
- Any environmental, lifestyle, infectious, or gene–environment risk factor study
- Any protective factor (genetic or environmental)
- Any germline predisposition or modifier-gene study
- Proteomic, metabolomic, lipidomic, single-cell or spatial-transcriptomic profiling of this entity
- CRISPR/RNAi functional genomics screens specific to this entity
- Any naturally occurring animal counterpart (including canine), OMIA entry, or VBO breed association
- Any mesenchymal-lineage GEMM or PDX of this specific tumour type
- Full text of the Malik et al. 2025 CNS case series (only the abstract was retrievable; Wiley returned HTTP 403), the Pathology Outlines topic page (HTTP 429), Radiopaedia (HTTP 402), and the Springer oral/maxillofacial pooled analysis (authentication redirect)

---

## Sources

- [Agaram NP et al., Recurrent NTRK1 Gene Fusions Define a Novel Subset of Locally Aggressive Lipofibromatosis-like Neural Tumors, Am J Surg Pathol 2016, PMID 27259011](https://journals.lww.com/ajsp/Abstract/2016/10000/Recurrent_NTRK1_Gene_Fusions_Define_a_Novel_Subset.14.aspx)
- [Suurmeijer AJH et al., A novel group of spindle cell tumors defined by S100 and CD34 co-expression…, Genes Chromosomes Cancer 2018, PMID 30276917](https://onlinelibrary.wiley.com/doi/10.1002/gcc.22671)
- [Suurmeijer AJ et al., The histologic spectrum of soft tissue spindle cell tumors with NTRK3 gene rearrangements, Genes Chromosomes Cancer 2019, PMID 31112350](https://onlinelibrary.wiley.com/doi/10.1002/gcc.22767)
- [Kao YC et al., Soft tissue tumors characterized by a wide spectrum of kinase fusions share a lipofibromatosis-like neural tumor pattern, Genes Chromosomes Cancer 2020, PMID 32506523](https://pmc.ncbi.nlm.nih.gov/articles/PMC8215617/)
- [Tsai JW et al., Adult NTRK-rearranged spindle cell neoplasms of the viscera, Mod Pathol 2022, PMID 35149769](https://www.nature.com/articles/s41379-021-01005-3)
- [Tauziède-Espariat A et al., NTRK-rearranged spindle cell neoplasms are ubiquitous tumours of myofibroblastic lineage with a distinct methylation class, Histopathology 2023, PMID 36413100](https://pubmed.ncbi.nlm.nih.gov/36413100/)
- [Costigan DC et al., NTRK-Rearranged Uterine Sarcomas, Am J Surg Pathol 2022, PMID 35713627](https://pmc.ncbi.nlm.nih.gov/articles/PMC9481736/)
- [Yin L et al., NTRK-rearranged spindle cell neoplasms: 13 cases in China, Pathology 2023, PMID 36641377](https://pubmed.ncbi.nlm.nih.gov/36641377/)
- [Davis JL et al., Expanding the Spectrum of Pediatric NTRK-Rearranged Mesenchymal Tumors, Am J Surg Pathol 2019, PMID 30585824](https://pubmed.ncbi.nlm.nih.gov/30585824/)
- [Davis JL et al., Mesenchymal neoplasms with NTRK and other kinase gene alterations, Histopathology 2022, PMID 34958503](https://pubmed.ncbi.nlm.nih.gov/34958503/)
- [Surrey LF & Davis JL, NTRK-rearranged soft tissue neoplasms, Cancer Genet 2022, PMID 34794069](https://www.sciencedirect.com/science/article/abs/pii/S2210776221002180)
- [Atiq MA et al., Mesenchymal tumors of the GI tract with NTRK rearrangements, Mod Pathol 2021, PMID 32669612](https://pubmed.ncbi.nlm.nih.gov/32669612/)
- [Davis JL et al., Recurrent RET gene fusions in paediatric spindle mesenchymal neoplasms, Histopathology 2020, PMID 31994201](https://pubmed.ncbi.nlm.nih.gov/31994201/)
- [Xu B et al., Head and Neck Mesenchymal Tumors with Kinase Fusions, Am J Surg Pathol 2023, PMID 36638315](https://pubmed.ncbi.nlm.nih.gov/36638315/)
- [Spano M et al., NTRK-rearranged spindle cell neoplasm: imaging appearance and clinicopathologic correlation, Clin Imaging 2024, PMID 38631176](https://pmc.ncbi.nlm.nih.gov/articles/PMC11586688/)
- [Wu X et al., Primary pancreas NTRK-rearranged neoplasm… and comprehensive review of the literature, Front Oncol 2025](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2025.1526281/full)
- [Hamran S et al., NTRK1-3 fusions in sarcomas: prevalence, significance, and clinical implications, Future Oncol 2025, PMID 41400063](https://pmc.ncbi.nlm.nih.gov/articles/PMC12931729/)
- [Xiao M, Guo C, Yang Q, TRK Inhibitors in NTRK-Fusion Sarcomas, Pharmaceuticals 2026, PMID 43093273](https://pmc.ncbi.nlm.nih.gov/articles/PMC13807171/)
- [Kummar S et al., Larotrectinib efficacy and safety in adult patients with TRK fusion sarcomas, Cancer 2023, PMID 37769113](https://pubmed.ncbi.nlm.nih.gov/37769113/)
- [Westphalen CB et al., Genomic context of NTRK1/2/3 fusion-positive tumours from a large real-world population, NPJ Precis Oncol 2021, PMID 34285332](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8292342/)
- [Sbaraglia M, Bellan E, Dei Tos AP, The 2020 WHO Classification of Soft Tissue Tumours, Pathologica 2021, PMID 33179614](https://pubmed.ncbi.nlm.nih.gov/33179614/)
- [Vanoli F et al., Generating in vitro models of NTRK-fusion mesenchymal neoplasia, Oncogenesis 2023, PMID 36801905](https://pmc.ncbi.nlm.nih.gov/articles/PMC9938185/)
- [Schmid S et al., ERK signaling promotes resistance to TRK kinase inhibition in NTRK fusion-driven glioma mouse models, Cell Rep 2024, PMID 39365700](https://www.cell.com/cell-reports/fulltext/S2211-1247(24)01180-X)
- [Kang J et al., Clinicopathological findings of pediatric NTRK fusion mesenchymal tumors, Diagn Pathol 2020, PMID 32957984](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7507612/)
- [Malik F et al., Central Nervous System Kinase-Altered Spindle Cell Neoplasm, Neuropathol Appl Neurobiol 2025, PMID 41340365](https://onlinelibrary.wiley.com/doi/10.1111/nan.70048)
- [Yakoub MA et al., Not all NTRK fusions in mesenchymal neoplasia are driver events, J Pathol Clin Res 2026, PMID 42543793](https://pubmed.ncbi.nlm.nih.gov/42543793/)
- [Hiemcke-Jiwa LS et al., Spindle Cell Tumors with a GAB1::ABL1 Fusion, Int J Mol Sci 2026, PMID 42794529](https://pmc.ncbi.nlm.nih.gov/articles/PMC13607277)
- [Warmke LM et al., FGFR1 gene fusions in pediatric mesenchymal tumors, Genes Chromosomes Cancer 2023, PMID 37265193](https://pubmed.ncbi.nlm.nih.gov/37265193/)
- [Cocchi S et al., Detection of NTRK gene fusions in sarcomas, Pathologica 2026, PMID 42157735](https://pubmed.ncbi.nlm.nih.gov/42157735/)
- [Baranov E & Hornick JL, Emerging Family of Spindle Cell Neoplasms with Kinase Fusions, College of American Pathologists](https://www.cap.org/member-resources/articles/emerging-family-of-spindle-cell-neoplasms-with-kinase-fusions)
- [Nahal A et al., A High-Grade CD34-Positive Spindle Cell Sarcoma of the Palm Revealing an Unexpected TPM3::NTRK1 Fusion, Appl Immunohistochem Mol Morphol 2026, PMID 42522692](https://pubmed.ncbi.nlm.nih.gov/42522692/)
- [Corbin H et al., NTRK-Rearranged Spindle Cell Neoplasm of the Uterus, Int J Gynecol Pathol 2026, PMID 41217387](https://pubmed.ncbi.nlm.nih.gov/41217387/)
- [Cao et al., Adult NTRK-rearranged spindle cell neoplasms with TPM3-NTRK1 fusion in the pelvis, Front Oncol 2024](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2024.1308916/full)
- [Gui Q et al., RET fusion partners dictate oncogenic potential in undifferentiated spindle cell sarcomas, Cancer Biol Ther 2026, PMID 42240026](https://pubmed.ncbi.nlm.nih.gov/42240026/)
- [Ren M et al., Integrative analysis of spitzoid neoplasms with kinase fusions, Mod Pathol 2026, PMID 42556472](https://pubmed.ncbi.nlm.nih.gov/42556472/)
- [Hondelink LM et al., Sensitivity of pan-TRK immunohistochemistry in solid tumours: a meta-analysis, Eur J Cancer 2022, PMID 35933886](https://pubmed.ncbi.nlm.nih.gov/35933886/)
- [Rudzinski ER et al., Pan-Trk IHC identifies NTRK rearrangements in pediatric mesenchymal tumors, Am J Surg Pathol 2018, PMID 29683818](https://pubmed.ncbi.nlm.nih.gov/29683818/)
- [Hechtman JF et al., Pan-Trk IHC is an efficient and reliable screen for NTRK fusions, Am J Surg Pathol 2017, PMID 28719467](https://pubmed.ncbi.nlm.nih.gov/28719467/)
- [Haberecker M et al., Systematic comparison of pan-Trk IHC assays, Histopathology 2023, PMID 36759438](https://pubmed.ncbi.nlm.nih.gov/36759438/)
- [S100/CD34-positive spindle cell tumors of the uterine cervix with EGFR mutation, PMID 39387892](https://pubmed.ncbi.nlm.nih.gov/39387892/)
- [Sustained Response to Trametinib in a Spindle Cell Sarcoma Harboring a QKI-RAF1 Gene Fusion, JCO Precis Oncol](https://ascopubs.org/doi/10.1200/PO.21.00303)
- [MEK inhibitors as adjuvant therapy in pediatric MAP4-RAF1 fusion-positive solid tumor, npj Precis Oncol 2025](https://www.nature.com/articles/s41698-025-00996-5)
- [Tissue-Agnostic Targeting of NTRK Fusions: Current Approvals and Future Directions, Cancers 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11475940/)
- [ClinicalTrials.gov — NCT02576431 (larotrectinib NAVIGATE)](https://clinicaltrials.gov/study/NCT02576431)
- [ClinicalTrials.gov — NCT02568267 (entrectinib STARTRK-2)](https://clinicaltrials.gov/study/NCT02568267)
- [ClinicalTrials.gov — NCT02122913 (larotrectinib phase 1)](https://clinicaltrials.gov/study/NCT02122913)
- [EBI OLS4 — ontology term verification (MONDO, NCIT, HP, GO, UBERON, CL, ORDO)](https://www.ebi.ac.uk/ols4/)
- [HGNC REST — gene identifier verification](https://rest.genenames.org/)
- [Reactome ContentService — pathway identifier verification](https://reactome.org/ContentService/)
- [Europe PMC REST — abstract retrieval](https://www.ebi.ac.uk/europepmc/webservices/rest/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 72 |
| Resolved | 72 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 72 |
| On topic | 61 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 50 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 16 |
| Terms whose name was checked | 23 |
| Terms named correctly | 15 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCIT:C188964` (2 mentions) - the report calls it "Childhood NTRK-Rearranged Spindle Cell Neoplasm", "childhood"; NCIT calls it **Childhood NTRK-Rearranged Spindle Cell Neoplasm**
- `NCIT:C207263` (2 mentions) - the report calls it "Skin NTRK-Rearranged Spindle Cell Neoplasm", "skin"; NCIT calls it **Skin NTRK-Rearranged Spindle Cell Neoplasm**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0048011` (3 mentions) - the report calls it "Neurotrophin TRK receptor signalling"; GO calls it **neurotrophin TRK receptor signaling pathway**
- `GO:0038179` (3 mentions) - the report calls it "Neurotrophin signalling pathway"; GO calls it **neurotrophin signaling pathway**
- `CL:0000186` (3 mentions) - the report calls it "Cell population:** **myofibroblast cell", "myofibroblast cell"; CL calls it **myofibroblast cell**
- `NCIT:C114984` (2 mentions) - the report calls it "Entrectinib** (Rozlytrek)"; NCIT calls it **Entrectinib**
- `NCIT:C133821` (2 mentions) - the report calls it "Repotrectinib** (Augtyro, TPX-0005)"; NCIT calls it **Repotrectinib**
- `NCIT:C138160` (2 mentions) - the report calls it "Selitrectinib** (LOXO-195)"; NCIT calls it **Selitrectinib**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCIT:C188964` - called "Childhood NTRK-Rearranged Spindle Cell Neoplasm", "childhood"
- `NCIT:C207263` - called "Skin NTRK-Rearranged Spindle Cell Neoplasm", "skin"
- `CL:0000186` - called "Cell population:** **myofibroblast cell", "myofibroblast cell"

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `ORDO:715694` (1 mention)
