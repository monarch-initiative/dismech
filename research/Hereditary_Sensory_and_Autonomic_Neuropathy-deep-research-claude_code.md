---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T21:23:49.152397'
end_time: '2026-12-04T21:31:03.681882'
duration_seconds: 434.53
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hereditary Sensory and Autonomic Neuropathy
  mondo_id: MONDO:0015364
  category: Mendelian
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: HSAN; hereditary sensory neuropathy; hereditary sensory peripheral neuropathy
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
  web_search_requests: 17
  num_turns: 27
  total_cost_usd: 1.2592044499999997
  session_id: 2c98d289-bf51-444b-8965-6adc25035123
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Write
  tool_calls: 133
  retrieval_calls: 128
  assistant_text_blocks: 2
citation_count: 16
reference_validation:
  total_references: 32
  verified: 32
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 23
  quotes_valid: 21
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:16969157
  - PMID:21194679
  quotes_not_checkable: 1
  relevance_assessed: 32
  on_topic: 20
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 5
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0015364
    reported_labels:
    - MONDO (group)
    ontology_label: hereditary sensory and autonomic neuropathy
  unresolvable_prefixes:
  - ORPHA
  - OMIA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hereditary Sensory and Autonomic Neuropathy
- **MONDO ID:** MONDO:0015364 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** HSAN; hereditary sensory neuropathy; hereditary sensory peripheral neuropathy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hereditary Sensory and Autonomic Neuropathy** covering all of the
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

I'm gathering sources. The shell can't reach the network here, so I'm switching to web search.

# Hereditary Sensory and Autonomic Neuropathy (HSAN; MONDO:0015364): research report

**How I read the request.** MONDO:0015364 is a **grouping term**, not a single-gene disease. The GARD record for "Hereditary sensory and autonomic neuropathy" lists MONDO:0015364 and ORPHA:140471 and calls it a rare disease grouping ([GARD](https://rarediseases.org/gard-rare-disease/hereditary-sensory-and-autonomic-neuropathy/); [GARD JSON](https://rarediseases.info.nih.gov/assets/singles/12688.json)). No single causal gene applies, which matches "causal gene(s): not recorded" in the template. The causal genes I could confirm from primary papers in this session are:

- **SPTLC1** (HSAN1/HSN1A)
- **ATL1** (HSN1D)
- **RAB7** (HSN1C/CMT2B)
- **WNK1/HSN2** exon (HSAN2A)
- **RETREG1/FAM134B** (HSAN2B)
- **ELP1/IKBKAP** (HSAN3, familial dysautonomia)
- **NTRK1** (HSAN4, CIPA)
- **SCN9A** (congenital insensitivity to pain)
- **DNMT1** (HSN1E)
- **SPTLC2** (HSAN1C)

I name other genes (NGF, DST, PRDM12, SCN11A) with explicit caveats. The report covers the whole group and points out where facts apply only to one subtype.

**Sourcing limits.** PubMed, GeneReviews (NCBI Bookshelf) and the Nature and Springer review pages blocked automated access during this session. I got abstracts through the Europe PMC REST API and web search. Where I could not retrieve verbatim abstract text or a PMID, I say so. **I give HPO, GO, CL, UBERON and NCIT terms as labels only.** I did not retrieve their numeric IDs, so they need to be looked up before entry.

---

## 1. Disease information

**Overview.** HSANs are inherited neuropathies that mainly affect sensory, and to a varying degree autonomic, neurons. They are classified by "mode of inheritance, genetic mutation, and phenotype" (Schwartzlow & Kazamel 2019, PMID 31222456). That review notes that "three more HSAN types were added to the classification" and that "Obtaining genetic testing leads to accurate diagnosis" (PMID 31222456). A 2006 review said that "the identification of eight loci and six disease-causing genes… has shown that this present classification has to be refined" (PMID 16969157, via search snippet).

**HSAN type I** (Auer-Grumbach 2008, PMID 18348718) is "a slowly progressive neurological disorder characterised by prominent predominantly distal sensory loss, autonomic disturbances, autosomal dominant inheritance, and juvenile or adulthood disease onset".

**Identifiers retrieved in this session**

| Item | Identifier | Source |
|---|---|---|
| MONDO (group) | MONDO:0015364 | GARD |
| Orphanet (group) | ORPHA:140471 | GARD |
| HSAN1 | ORPHA:36386; ICD-10 G60.8 | PhenoDis/Orphanet mirror ([link](https://iegext02.helmholtz-munich.de/phenodis/disease/show/5413)) |
| HSAN2 | ORPHA:970; ICD-10 G60.8 | PhenoDis ([link](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7681)) |
| HSN IA (SPTLC1) | OMIM 162400 | PMID 18348718, Table 2 |
| HSN IB | OMIM 608088 | PMID 18348718 |
| HSN IC / CMT2B (RAB7) | OMIM 600882 | PMID 18348718 |
| CIPA / HSAN IV | OMIM 256800 | OMIM mirror |

I did not find a group-level ICD-10, ICD-11 or MeSH code. G60.8 ("other hereditary and idiopathic neuropathies") was confirmed only for the subtype records.

**Synonyms:** HSAN; hereditary sensory neuropathy (HSN); hereditary sensory peripheral neuropathy. Subtype synonyms include Riley–Day syndrome / familial dysautonomia (HSAN3) and congenital insensitivity to pain with anhidrosis (CIPA, HSAN4).

**Evidence type.** All information here comes from aggregated, disease-level resources and published cohorts, not from individual patient records.

## 2. Etiology

**Causes.** The group is monogenic (germline Mendelian). Proven gene discoveries:

- **SPTLC1:** "Mutations in SPTLC1, encoding serine palmitoyltransferase, long chain base subunit-1, cause hereditary sensory neuropathy type I". "Mutation screening revealed 3 different missense mutations" (Dawkins 2001, PMID 11242114).
- **ATL1:** "We detected a missense mutation (c.1065C>A, p.Asn355Lys) in atlastin-1 (ATL1)… This study highlights an unexpected major role for atlastin-1 in the function of sensory neurons" (Guelly 2011, PMID 21194679).
- **FAM134B/RETREG1 (HSAN2B):** loss-of-function mutations in a newly identified Golgi protein (Kurth 2009, Nat Genet 41:1179, PMID 19838196; title and PMID retrieved, abstract not quoted).
- **ELP1/IKBKAP (HSAN3):** "These findings demonstrate that mutations in the gene encoding IKAP are responsible for FD" (Anderson 2001, PMID 11179021). "Almost all cases of FD are caused by an unusual splice defect that displays tissue-specific expression" (Slaugenhaupt 2001, PMID 11179008).
- **NTRK1 (HSAN4/CIPA):** "Our findings strongly suggest that defects in TRKA cause CIPA" (Indo 1996, PMID 8696348).
- **SCN9A (congenital inability to experience pain):** "SCN9A is an essential and non-redundant requirement for nociception in humans" (Cox 2006, PMID 17167479).
- **DNMT1 (HSN1E):** "Mutations in DNMT1 cause hereditary sensory neuropathy with dementia and hearing loss" (Klein 2011, PMID 21532572).
- **WNK1/HSN2 (HSAN2A):** Lafreniere 2004, Am J Hum Genet 74:1064–73. The citation came from MedlinePlus; I did not retrieve the PMID.
- **Not retrieved as primary papers:** NGF (HSAN5), DST (HSAN6), PRDM12 and SCN11A. A 2026 Neurol Genet paper (PMID 41630927) reports that "PRDM12 variants explained CIP in both families". A 2025 report (PMID 40938507) describes a novel DST variant in HSAN-VI.

**Diagnostic yield and remaining genetic gaps.** In a large genotype–phenotype screen, "disease-associated mutations were found in 19% of the studied patient group" (Rotthier 2009, PMID 19651702). A 2015 review likewise said the gene is unknown in about 80% of patients ([Acta Neurobiol Exp](https://ane.pl/index.php/ane/article/download/2023/2020/2040)).

**Risk factors**

- **Genetic:** Ashkenazi Jewish ancestry for ELP1 c.2204+6T>C (see §9). Consanguinity matters for recessive types: all three of Indo's original CIPA patients had consanguineous parents ([OMIM 256800 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/256800)).
- **Environmental:** none cause the disease. Mechanical trauma, pressure and infection drive the complications (ulcers, osteomyelitis); see §5.

**Protective factors**

- **Dietary serine (HSAN1, mechanistic):** L-serine lowers production of toxic 1-deoxysphingolipids (PMIDs 22045570, 30626650).
- **Modifier genes:** none established.
- **Leaky ELP1 splicing:** the FD splice mutation allows some normal splicing, which partly protects some tissues (PMID 11179008).

**Gene–environment interaction (HSAN1).** The mutant SPT enzyme uses L-alanine or glycine instead of L-serine. Serine availability from diet or supplements therefore changes how much toxic metabolite is made (PMID 20097765; PMID 22045570).

## 3. Phenotypes

The HPO terms below are suggestions (labels only; IDs not verified).

| Phenotype (HPO label) | Subtype | Onset / course | Frequency / notes | Source |
|---|---|---|---|---|
| Distal sensory loss / impaired pain sensation | HSAN1 | 2nd–5th decade; slowly progressive | Cardinal feature | PMID 18348718 |
| Dissociated sensory loss (pain/temperature lost, vibration spared) | HSAN1 (SPTLC1) | Early | Typical of SPTLC1 | PMID 18348718 |
| Skin ulcer / chronic foot ulcers | HSAN1, HSAN2 | Progressive | "Characteristic" | PMID 18348718 |
| Painless burns / impaired temperature sensation | HSAN1 | Early symptom | — | PMID 18348718 |
| Lancinating / burning pain | HSAN1 | Episodic | More common with SPTLC1 | PMID 18348718 |
| Distal muscle weakness, steppage gait | HSAN1, CMT2B | Variable | Absent to severe | PMID 18348718 |
| Hypohidrosis (sweating disturbance) | HSAN1 | — | "Invariably observed" | PMID 18348718 |
| Osteomyelitis, spontaneous fractures, neuropathic arthropathy, amputation | HSAN1/2 | Late complications | — | PMID 18348718 |
| Sensorineural hearing loss; chronic cough; gastroesophageal reflux | HSN1 subtypes | — | "Rarely" | PMID 18348718 |
| Dementia + hearing loss | HSN1E (DNMT1) | Adult | Defining feature | PMID 21532572 |
| Congenital insensitivity to pain; anhidrosis; recurrent fever; intellectual disability | HSAN4 (NTRK1) | Birth/infancy | Core features | MedlinePlus; GeneReviews snippets |
| Congenital inability to experience pain | SCN9A | Congenital | Core feature | PMID 17167479 |
| Dysautonomic crises (vomiting, hypertension); blood-pressure lability (afferent baroreflex failure) | HSAN3 (FD) | Congenital; progressive | Core features | NCT02553265; PMC3662326 |
| Sudden death in sleep; aspiration pneumonia | HSAN3 | Lifelong | Leading causes of death | PMID 12378191 and secondary sources |
| Gait ataxia; retinal degeneration | HSAN3 | Progressive | Seen in the FD mouse model; human ataxia modeled | bioRxiv 2022.11.04.515198; PMID 38996985 |

**Quality of life.** HSN1 "does not influence life expectancy but is often severely disabling after a long duration" (PMID 18348718). I retrieved no EQ-5D or SF-36 data specific to HSAN.

## 4. Genetic and molecular information

- **SPTLC1 (9q22.1–q22.3), dominant.** Recurrent missense variants (e.g., C133W) alter the enzyme's substrate preference. Penno 2010: "HSAN1 is caused by a gain of function mutation, which results in the formation of two atypical and neurotoxic sphingolipid metabolites" (PMID 20097765). Auer-Grumbach (2008) described them as "dominant inactivating" (PMID 18348718); the field now regards them as gain of function. Separately, *other* monoallelic SPTLC1 variants cause **childhood ALS**: "11 patients from seven independent families with four dominantly acting, monoallelic, pathogenic variants in SPTLC1" (Mohassel 2021, Nat Med, doi:10.1038/s41591-021-01346-1; PMID not retrieved). SPTLC2 variants likewise cause childhood ALS through "Gain-of-function mutations" (PMID 40849231).
- **ELP1, recessive.** c.2204+6T>C (formerly IVS20+6T>C) is a splice-site variant that causes tissue-specific skipping of exon 20. It "accounts for >99.5% of disease chromosomes" in Ashkenazi Jewish patients and is leaky, leaving some full-length protein (GeneReviews NBK1180 via search; PMID 11179008).
- **NTRK1, recessive.** The original variants were a deletion, a splice-site change and a missense change in the tyrosine kinase domain (PMID 8696348). GeneReviews (via search) reports p.Arg554GlyfsTer104 in more than 50% of pathogenic alleles, c.851-33T>A in 13% and p.Asp674Tyr in 10%. These are loss-of-function variants.
- **ATL1:** p.Asn355Lys, dominant (PMID 21194679).
- **RETREG1:** loss of function, recessive (PMID 19838196).
- **SCN9A:** recessive loss of function in congenital pain insensitivity (PMID 17167479).
- **DNMT1:** dominant. Mutations "cause the aberrant methylation implicated in complex pathogenesis" (PMID 21532572).

**Other categories**

- **Origin:** all variants are germline; somatic variants are not relevant.
- **Variant classification and allele frequency:** I did not retrieve ClinVar or gnomAD data. Population carrier frequencies are in §9.
- **Epigenetics:** the DNMT1 subtype is the only epigenetic mechanism.
- **Chromosomal abnormalities:** none reported for human HSAN. A 6.47 Mb inversion disrupting FAM134B causes the canine form (§14).

## 5. Environmental information

There are no environmental, lifestyle or infectious causes. In insensate limbs, mechanical trauma and pressure lead to ulcers, and secondary bacterial infection leads to osteomyelitis (PMID 18348718). Management therefore borrows diabetic-foot principles (PMID 18348718).

## 6. Mechanism and pathophysiology

### Causal chains

**A. HSAN1 (SPTLC1/SPTLC2): sphingolipid branch**

1. Dominant missense mutation in SPTLC1 or SPTLC2 **leads to** altered substrate specificity of serine palmitoyltransferase: lower affinity for L-serine, higher for L-alanine and glycine (PMID 20097765; JCI 57549).
2. This **results in** synthesis of atypical, non-degradable 1-deoxysphinganine and 1-deoxymethylsphinganine (gain of function; PMID 20097765).
3. Accumulating 1-deoxysphingolipids **lead to** toxicity in sensory neurons and axons. This is shown in vitro and in mice; the specific human subcellular target is inferred.
4. This **results in** length-dependent degeneration of sensory and autonomic axons, with loss of myelinated fibers on sural biopsy (PMID 18348718).
5. That **leads to** distal sensory loss, painless injuries, ulcers, osteomyelitis and amputations (PMID 18348718).

Evidence that the toxic metabolite, not the mutant protein itself, drives disease: wild-type SPTLC1 overexpression rescues the C133W mouse ("mutant SPTLC1 protein is not inherently toxic"; PMID 19923297 via search). Oral L-serine lowers deoxysphingolipids in mice and humans (PMID 22045570).

**B. HSAN3 (familial dysautonomia, ELP1)**

1. ELP1 c.2204+6T>C **leads to** tissue-specific exon-20 skipping, which is most severe in neurons (PMID 11179008).
2. This **results in** reduced ELP1, the scaffold subunit of the Elongator complex (a tRNA-modification function; inferred here, not retrieved).
3. That **leads to** failed development and survival of sensory and autonomic neurons, which is congenital and continues throughout life (GeneReviews via search; Morini 2016 humanized mouse, HMG 25:1116).
4. Loss of baroreceptor afferents **leads to** afferent baroreflex failure, causing blood-pressure surges and drops. During crises, catecholamines (norepinephrine and dopamine) are released and **lead to** dysautonomic crises with vomiting (NCT02553265; PMC3662326).
5. **Branch:** cerebellar and retinal involvement causes ataxia and vision loss (PMID 38996985; bioRxiv 2022).

**C. HSAN4/5 (NTRK1/NGF): neurotrophin branch**

1. Loss-of-function NTRK1 (TrkA) variants **lead to** absent NGF/TrkA signaling, described as "the first human genetic disorder implicated in the neurotrophin signal transduction system" (Indo 1996 via search).
2. During development, this **results in** failed survival of NGF-dependent small-fiber nociceptors and sympathetic neurons, including those to sweat glands. The developmental timing is inferred from the TrkA-knockout mouse that motivated the candidate-gene study.
3. That **leads to** congenital insensitivity to pain, anhidrosis and fever (and intellectual disability).

**D. Channelopathy (SCN9A).** Loss of Nav1.7 function **leads to** failure of action-potential initiation in nociceptors, which **results in** congenital inability to feel pain with otherwise preserved neurons (PMID 17167479).

**E. Membrane-shaping and organelle-quality branch (ATL1, RETREG1, RAB7).**

- ATL1 encodes an ER-shaping GTPase (PMID 21194679).
- RETREG1/FAM134B encodes a Golgi/ER protein needed for sensory neuron survival (PMID 19838196); its ER-phagy receptor function is inferred.
- RAB7 regulates late endosomes (PMID 18348718).

All three are thought to **lead to** failure of long sensory axons. This is inferred.

**F. Epigenetic branch (DNMT1).** Mutations **lead to** aberrant DNA methylation, which **results in** central and peripheral neurodegeneration (PMID 21532572).

### Other checklist items

**GO biological process terms (labels):** sphingolipid biosynthetic process; serine C-palmitoyltransferase activity; tRNA wobble uridine modification; nerve growth factor signaling pathway; detection of temperature stimulus involved in sensory perception of pain; sodium ion transmembrane transport; endoplasmic reticulum organization; reticulophagy; DNA methylation; sensory neuron axon guidance.

**CL cell type terms (labels):** sensory neuron of dorsal root ganglion; nociceptor; sympathetic neuron; Schwann cell (secondary myelinopathy in mice).

**Metabolic, molecular profiling and immune findings**

- **Metabolomics:** plasma 1-deoxysphingolipids (1-deoxySA) are the key biomarker in HSAN1 (PMIDs 20097765, 30626650).
- **Proteomics:** a 2025 preprint profiles Elp1-deficient trigeminal ganglia ([bioRxiv 10.64898/2025.12.05.692685](https://www.biorxiv.org/content/10.64898/2025.12.05.692685.full.pdf)).
- **Single-cell and spatial data:** I retrieved none.
- **Immune involvement:** none is established, apart from secondary infection.

## 7. Anatomical structures affected

**UBERON labels**

- **Primary:** peripheral nervous system; dorsal root ganglion; sympathetic ganglion; sural nerve.
- **Secondary:** skin of foot and hand; bones of the foot (osteomyelitis); sweat gland; cochlea (HSN1E); cerebellum and retina (FD); brain (DNMT1 dementia); arterial baroreceptor.

**Body systems:** nervous (peripheral sensory and autonomic), integumentary, skeletal, cardiovascular (FD), gastrointestinal (FD; reflux in HSN1B).

**Subcellular level (GO cellular component labels):**

- endoplasmic reticulum membrane (SPT complex; ATL1; RETREG1)
- Golgi apparatus (FAM134B; PMID 19838196)
- late endosome (RAB7)
- axon
- nucleus (DNMT1)
- cytosol (Elongator)

**Laterality:** bilateral, symmetric and length-dependent (distal more than proximal; PMID 18348718).

## 8. Temporal development

- **HSAN1:** onset in the 2nd–5th decade, insidious and slowly progressive (PMID 18348718).
- **HSAN2, 3 and 4 and SCN9A-related pain insensitivity:** congenital or infantile. FD "neuronal degeneration progresses throughout life" (GeneReviews via search).
- **Remission:** none occurs spontaneously.
- **Critical window:** the developmental period is critical for the NGF/TrkA types. In HSAN1, early foot care prevents complications (PMID 18348718).
- **Staging:** I retrieved no formal staging system. The CMT Neuropathy Score v2 (CMTNS) is used as an outcome measure (PMID 30626650).

## 9. Inheritance and population

**Inheritance:** HSAN1 (SPTLC1, SPTLC2, ATL1, RAB7, DNMT1) is autosomal dominant. HSAN2–5 and SCN9A-related pain insensitivity are autosomal recessive (PMIDs 18348718, 8696348; OMIA/Orphanet).

**Prevalence**

- **Group:** I found no figure. For HSN1, "No detailed epidemiological data are currently available" (PMID 18348718).
- **HSAN2:** Orphanet mirror lists about "35 cases".
- **Referral cohort:** in a 2026 Serbian adult hereditary-neuropathy cohort, "HSAN was final diagnosis in 2 (0.6%) patients" (PMID 42476530).

**Familial dysautonomia (founder effect)**

- Incidence is about 1 in 3,700 in Ashkenazi Jews ([MedlinePlus](https://medlineplus.gov/genetics/condition/familial-dysautonomia)), or about 1/3,600 live births.
- Carrier frequency is 1 in 32 among 2,518 New York Ashkenazi Jewish individuals, and 1 in 27.5 in Dor Yeshorim screening (search results; e.g., [PMC1274473](https://pmc.ncbi.nlm.nih.gov/articles/PMC1274473)).

**CIPA:** consanguinity plays a role (OMIM 256800).

**Penetrance and expressivity:** penetrance is generally high. Expressivity varies in HSAN1 (motor involvement absent to severe; women often keep sensory potentials in the arms; PMID 18348718).

**Not found:** I found no data on anticipation, germline mosaicism or sex ratio.

## 10. Diagnostics

**Clinical and electrophysiological diagnosis**

- HSN1 diagnosis is clinical, supported by family history, nerve conduction studies and imaging when infection or necrosis is suspected (PMID 18348718).
- Nerve conduction shows a predominantly axonal sensory > motor pattern. Sensory potentials are usually absent in the legs and often preserved in the arms. CMT2B can show mixed axonal and demyelinating features (PMID 18348718).
- Sural biopsy shows loss of myelinated fibers (PMID 18348718).

**Biomarker:** plasma 1-deoxysphinganine in HSAN1, which falls with L-serine treatment (PMID 30626650).

**Genetic testing**

- Multigene neuropathy panels or exome sequencing are the practical approach, given heterogeneity and a historical diagnostic yield of about 19% (PMID 19651702).
- Targeted testing for ELP1 c.2204+6T>C first in Ashkenazi Jewish patients (GeneReviews via search).
- Diagnosis of NTRK1 CIPA requires biallelic variants.
- Microarray, karyotyping, mitochondrial DNA and repeat-expansion testing are not indicated.

**Differential diagnosis** (PMID 18348718): HSAN2; diabetic foot; alcoholic neuropathy; amyloidosis; CMT2; and other acquired sensory neuropathies.

**Screening:** Ashkenazi Jewish carrier screening for FD (§13).

## 11. Outcome and prognosis

- **HSN1:** life expectancy is unaffected; disability is severe after long disease duration. "If patients with HSN I receive appropriate counselling and treatment, the prognosis is good" (PMID 18348718).
- **Familial dysautonomia** (Axelrod 2002, PMID 12378191):
  - "Mortality increased by 3% per year" with age at entry.
  - In the later cohort, mortality "was 73% that of cohort 1 even after adjustment for age at entry".
  - Causes of death were unchanged; sleep deaths and sudden deaths remained frequent.
  - Secondary sources cite a roughly 50% chance of surviving to age 40, versus 50% mortality before age 5 before 1960 ([eMedicine](https://www.emedicine.com/oph/topic678.htm)). I could not check this against the primary abstract.
  - Leading causes of death are aspiration, chronic pneumonia and sudden death in sleep.
- **CIPA:** "with careful medical attention, affected individuals can live into adulthood" (MedlinePlus).
- **Prognostic factors:** age (FD); quality of foot care (HSAN1).

## 12. Treatment

NCIT intervention labels are given in brackets; IDs were not verified.

- **L-serine, HSAN1 [Dietary Supplement / L-Serine].** Fridman 2019, PMID 30626650, NCT01733407: randomized, placebo-controlled, 400 mg/kg/day for 1 year, then an open-label extension.
  - Results: "After 1 year, the l-serine group experienced improvement in CMTNS relative to the placebo group" (−1.5 units, 95% CI −2.8 to −0.1). Deoxysphinganine fell.
  - Safety: "High-dose oral l-serine supplementation appears safe in patients with HSAN1". The authors report Class I evidence that it slows progression.
  - The earlier pilot found that "In a pilot study with 14 HSAN1 patients, L-serine supplementation similarly reduced dSL levels" (PMID 22045570).
- **Antisense oligonucleotides (preclinical).**
  - SPTLC1 HSN1 mouse ASOs reduced 1-deoxySL (Meng 2026, Brain, PMID 41124364).
  - Allele-specific siRNAs normalized sphingolipids in SPTLC1-ALS cells (Mohassel 2021).
- **Familial dysautonomia**
  - **Carbidopa:** reduced nausea and retching versus placebo in 12 patients (NCT01212484). A crossover trial of 300 vs 600 mg/day for hypertensive surges in afferent baroreflex failure has been completed (NCT02553265; I did not retrieve published results).
  - **Dexmedetomidine** (IV or intranasal) for refractory adrenergic crisis (titles only retrieved).
  - **Splicing modulators:**
    - Kinetin "could alter mRNA splicing in FD subjects", but only at very high doses (PMID 17206408; PMC6451698).
    - PTC258 restores ELP1 splicing and rescues ataxia and retinal degeneration in FD mice (bioRxiv 2022).
    - BPN-15477 and BPN-36964 are preclinical; a BioWorld report from Oct 2026 covers BPN-36964.
- **Supportive care**
  - HSAN1/2: diabetic-foot-style care — offloading pressure, eradicating infection, protective footwear, and surgery or amputation for osteomyelitis (PMID 18348718).
  - CIPA: temperature control, injury prevention and dental care.
- **Not available:** no approved gene or cell therapy. Pharmacogenomics is not applicable.

## 13. Prevention

- **Primary prevention:** Ashkenazi Jewish carrier screening. Programs "established shortly after the disease-causing mutations were identified, have almost completely eliminated the birth of children with this disorder" (Rubin & Anderson 2017 review, [PMC5735983](https://pmc.ncbi.nlm.nih.gov/articles/PMC5735983)).
- **Prenatal and preimplantation diagnosis:** possible once familial variants are known. For HSN1, Auer-Grumbach states termination "is not recommended" given the adult onset and normal lifespan (PMID 18348718).
- **Tertiary prevention:** foot inspection, footwear, early treatment of infection (PMID 18348718); aspiration precautions in FD.
- **Genetic counseling:** 50% recurrence risk for dominant types, 25% for recessive types.
- **Not applicable:** vaccines and public-health or environmental interventions.

## 14. Other species and natural disease

**Dog (*Canis lupus familiaris*)**

- **Border Collie:** sensory neuropathy caused by an inversion disrupting FAM134B: "An inversion disrupting the candidate gene FAM134B was identified" (Forman 2016, G3, PMID 27527794).
- **Mixed-breed family:** HSAN with the RETREG1 c.656C>T (p.P219L) variant (Gutierrez-Quintana 2021, PMID 34387380). OMIA lists this as OMIA:002032-9615, "Neuropathy, sensory, RETREG1-related", autosomal recessive ([OMIA](https://www.omia.org/OMIA002032/9615)).
- **German Spitz:** RETREG1-related HSAN/acral mutilation (search snippet).
- **Comparative biology:** canine and human RETREG1 disease are conserved — recessive loss of function causing acral mutilation.
- **Zoonotic potential:** none.

**Not retrieved:** NCBI Taxon and Gene IDs and VBO IDs.

## 15. Model organisms

- **Mouse, SPTLC1 C133W transgenic.** Shows "reduction in SPT activity and hyperpathia at 10 months", later distal small-fiber neuropathy and myelinopathy. Rescued by wild-type SPTLC1 overexpression and by L-serine (PMID 19923297 via search; PMID 22045570).
  - Heterozygous Sptlc1 knockout mice are otherwise normal; the knock-in C133W raises 1-deoxySL with a weak neuropathy (search; [PMC9170831](https://pmc.ncbi.nlm.nih.gov/articles/PMC9170831)).
  - Limitation: the phenotype is milder than in humans.
- **Mouse, humanized ELP1 FD model.** Shows sensory and autonomic deficits (Morini 2016, HMG 25:1116). A phenotypic FD mouse with gait ataxia and retinal degeneration was used for PTC258.
  - Conditional Elp1 knockouts exist: in cerebellar progenitors, "Elp1cKO resulted in ataxia by 8 weeks of age" (PMID 38996985); others target the neural crest.
- **TrkA-null mouse:** was the basis for picking NTRK1 as a candidate gene in CIPA (OMIM 256800).
- **Natural dog models:** see §14.
- **Not retrieved:** zebrafish, Drosophila and iPSC models.

---

### Key sources (retrieved this session)

- **HSAN1 / sphingolipid branch:** PMID 18348718 (Auer-Grumbach 2008); 11242114 (Dawkins 2001); 20097765 (Penno 2010); 22045570 (Garofalo 2011); 30626650 (Fridman 2019); 21194679 (Guelly 2011); 21532572 (Klein 2011); 41124364 (Meng 2026 ASO); 40849231 (SPTLC2 childhood ALS)
- **Classification and genotype–phenotype:** 31222456 (Schwartzlow 2019); 19651702 (Rotthier 2009)
- **Familial dysautonomia:** 11179021 (Anderson 2001); 11179008 (Slaugenhaupt 2001); 12378191 (Axelrod 2002); 38996985 (Arnskötter 2024)
- **Pain insensitivity:** 8696348 (Indo 1996); 17167479 (Cox 2006); 41630927 (PRDM12 2026)
- **HSAN2 / dog:** 19838196 (Kurth 2009); 27527794 (Forman 2016); 34387380 (Gutierrez-Quintana 2021)
- **Epidemiology:** 42476530 (Serbian cohort 2026)
- **Trials:** NCT01733407, NCT02553265, NCT01212484
- **Web:** [GARD](https://rarediseases.org/gard-rare-disease/hereditary-sensory-and-autonomic-neuropathy/), [MedlinePlus FD](https://medlineplus.gov/genetics/condition/familial-dysautonomia), [MedlinePlus CIPA](https://medlineplus.gov/genetics/condition/congenital-insensitivity-to-pain-with-anhidrosis), [OMIA](https://www.omia.org/OMIA002032/9615), [GeneReviews FD (NBK1180)](https://www.ncbi.nlm.nih.gov/books/NBK1180/) and [CIPA (NBK1769)](https://www.ncbi.nlm.nih.gov/books/NBK1769) (the two GeneReviews were seen only through search snippets)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 32 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 23 |
| Quoted claims found in source | 21 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 32 |
| On topic | 20 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:16969157` *(abstract only)*: "the identification of eight loci and six disease-causing genes… has shown that this present classification has to be refined"
  - closest text in source: "The identification of eight loci and six disease-causing genes for this group of disorders, however, has shown that this present classification has to be refined"
- `PMID:21194679` *(abstract only)*: "We detected a missense mutation (c.1065C>A, p.Asn355Lys) in atlastin-1 (ATL1)… This study highlights an unexpected major role for atlastin-1 in the function of sensory neurons"
  - closest text in source: "This study highlights an unexpected major role for atlastin-1 in the function of sensory neurons and identifies HSN I and SPG3A as allelic disorders."

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1038/s41591-021-01346-1`: "11 patients from seven independent families with four dominantly acting, monoallelic, pathogenic variants in SPTLC1"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 5 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0015364` (4 mentions) - the report calls it "MONDO (group)"; MONDO calls it **hereditary sensory and autonomic neuropathy**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `OMIA`.