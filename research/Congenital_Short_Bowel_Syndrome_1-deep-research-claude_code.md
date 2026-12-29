---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T14:07:34.764031'
end_time: '2026-12-04T14:14:23.570781'
duration_seconds: 408.81
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Congenital Short Bowel Syndrome 1
  mondo_id: MONDO:0020718
  category: Mendelian
  causal_genes: CLMP
  omim_id: OMIM:615237
  synonyms: congenital short bowel syndrome due to CLMP variation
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
  web_search_requests: 7
  num_turns: 16
  total_cost_usd: 0.8470058850000001
  session_id: 06bbf753-f7bb-483c-80e8-377adf6332f5
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 28
  retrieval_calls: 26
  assistant_text_blocks: 3
citation_count: 13
reference_validation:
  total_references: 65
  verified: 64
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.015
  relevance_assessed: 64
  on_topic: 29
  unresolved_references:
  - DOI:10.1053/j.gastro.2011.11.038
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 36
  verified: 32
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 11
  labels_matching: 5
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0020718
    reported_labels:
    - MONDO
    ontology_label: congenital short bowel syndrome, autosomal recessive
  - term_id: HP:0410286
    reported_labels:
    - verify
    ontology_label: Positive blood molindone test
  - term_id: UBERON:0002107
    reported_labels:
    - Liver, through PN-associated liver disease
    ontology_label: liver
  labels_variant: 3
  unresolvable_prefixes:
  - EXT_ID
  - OMIM
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Congenital Short Bowel Syndrome 1
- **MONDO ID:** MONDO:0020718 (if available)
- **Causal gene(s):** CLMP
- **OMIM:** OMIM:615237
- **Synonyms:** congenital short bowel syndrome due to CLMP variation
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Congenital Short Bowel Syndrome 1** covering all of the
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

I'm pulling abstracts and PMIDs through the Europe PMC API, because PubMed, PMC, and OMIM blocked automated access.

Results for all three queries are below. The raw JSON was cut off partway through each response, so records past the cut come from a model-written summary, not verbatim text. I've marked those as summary-only.

**Caveat on the summary-only material:** For query 1, the summary's record for PMID 22155368 is the only source for that record, and its "verbatim" quotes are not verifiable against the fetched text. Treat that record as unconfirmed. The summary also contradicts the fetched text on hitCount for queries 2 and 3. I used the hitCount values visible in the raw JSON (6, 284, and 18).

## Query 1: six EXT_ID lookups (hitCount 6)
URL: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:22155368%20OR%20EXT_ID:27352967%20OR%20EXT_ID:27720179%20OR%20EXT_ID:29361518%20OR%20EXT_ID:39763071%20OR%20EXT_ID:42597846&resultType=core&format=json

**PMID 42597846** (verbatim)
- DOI: 10.1002/jpr3.70221
- Title: Congenital short bowel syndrome: Clinical aspects by systematic review.
- First author: Remund B. Journal: JPGN Reports. Year: 2026
- Quotes:
  - "Genetic analysis in 35 of the 61 CSBS cases revealed a CLMP mutation in 57.1%, FLNA in 25.7%, and others in 17.1%."
  - "Nearly all cases required parenteral nutrition (PN), with 60% achieving enteral autonomy"
  - "Nine children died before the age of 2 years, six due to sepsis."
- Paraphrase: Systematic review of CSBS cases published 2000 to 2024. Consanguinity 42.4%. Nine families had affected siblings. Median small bowel length 50 cm (range 20 to 85). Malrotation in 87.2%. No intestinal malignancy reported.

**PMID 39763071** (verbatim)
- DOI: 10.1111/cge.14678
- Title: Loss-of-Function of CLMP Is Associated With Congenital Short Bowel Syndrome and Impaired Intestinal Development.
- First author: Chen S. Journal: Clinical Genetics. Year: 2025
- Quotes:
  - "Two children with CSBS had CLMP mutations, one with a c.244C>T (p.R82*) mutation and exons 3-5 deletion,"
  - "After knocking down clmp expression in zebrafish embryos, the intestinal length and the gastrointestinal motility decreased."
  - "CLMP is expected to be a potential gene therapeutic target for CSBS."
- Paraphrase: Two children, one with c.244C>T (p.R82*) and one with c.23T>A (p.L8*), both with exon 3-5 deletions. Zebrafish morpholino knockdown reduced intestinal length, motility, and smooth-muscle gene expression. clmp mRNA partly rescued the defect.

**PMID 29361518** (verbatim)
- DOI: 10.1242/dmm.032128
- Title: The IgCAM CLMP regulates expression of Connexin43 and Connexin45 in intestinal and ureteral smooth muscle contraction in mice.
- First author: Langhorst H. Journal: Disease Models & Mechanisms. Year: 2018
- Quotes:
  - "the absence of CLMP caused a severe reduction of both proteins in smooth muscle cells of the intestine"
  - "Consequently, insufficient transport of chyme and urine caused a fatal delay to thrive,"
  - "Neurotransmission and the capability of smooth muscle cells to contract in ring preparations of the intestine were not altered."
- Paraphrase: In Clmp-deficient mice, Connexin43 and Connexin45 protein fell in intestinal smooth muscle, and Connexin43 fell in the ureter. Calcium signaling was disordered and motility impaired. Knockouts had high mortality and severe hydronephrosis. Intestinal length was not reduced, but gut malrotation occurred.

**PMID 27720179** (verbatim)
- DOI: 10.1016/j.clinre.2015.12.018
- Title: Two new mutations of the CLMP gene identified in a newborn presenting congenital short-bowel syndrome.
- First author: Gonnaud L. Journal: Clinics and Research in Hepatology and Gastroenterology. Year: 2016
- Quotes:
  - "Both mutations are predicted to be pathogenic, leading to impaired splicing and the appearance of a premature stop codon"
  - "Our case is remarkable in that it concerns two heterozygous truncating mutations"
- Paraphrase: Newborn with CSBS, intestinal malrotation, and chronic intestinal pseudo-obstruction. Compound heterozygous CLMP variants: c.28+1G>C (intron 1) and c.502C>T (p.R168X, exon 4). Small intestine 35 cm. Good outcome, with substantial enteral intake at 8 months.

**PMID 27352967** (verbatim)
- DOI: 10.1038/ejhg.2016.58
- Title: Genetic screening of Congenital Short Bowel Syndrome patients confirms CLMP as the major gene involved in the recessive form of this disorder.
- First author: Alves MM. Journal: European Journal of Human Genetics. Year: 2016
- Quotes:
  - "novel inherited variants in CLMP in three CSBS patients derived from two unrelated families"
  - "confirming CLMP as the major gene involved in the development of the recessive form of CSBS."
- Paraphrase: Brief report of three CSBS patients from two unrelated families carrying novel inherited CLMP variants.

**PMID 22155368** (summary-only, unverified)
- DOI: 10.1053/j.gastro.2011.11.038
- Title: "CLMP is required for intestinal development, and loss-of-function mutations cause congenital short-bowel syndrome."
- First author: Van Der Werf CS. Journal: Gastroenterology. Year: 2012
- The summary reports homozygosity mapping of five patients, loss-of-function CLMP mutations, and zebrafish knockdown. I did not see the abstract text itself, so I cannot give verbatim quotes for this record.

## Query 2: CLMP AND (ACAM OR ASAM OR "tight junction" OR adipocyte OR "CAR-like") (hitCount 284, pageSize 15)
URL: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=CLMP%20AND%20(ACAM%20OR%20ASAM%20OR%20%22tight%20junction%22%20OR%20adipocyte%20OR%20%22CAR-like%22)&resultType=core&pageSize=15&format=json

Verbatim records:
- **PMID 36982793**: "The IgSF Cell Adhesion Protein CLMP and Congenital Short Bowel Syndrome (CSBS)." DOI 10.3390/ijms24065719. First author Rathjen FG. Int J Mol Sci, 2023. Quote: "CSBS is characterized by a defect in intestinal elongation during embryonic development and impaired peristalsis." Review comparing human CSBS with the Clmp knockout mouse, linking reduced connexin43/45 to impaired peristalsis.
- **PMID 40871639**: "Claudin Proteins: Their Potential Role in Obesity and Adipose Tissue Signaling, Physiology and Disease." DOI 10.3390/nu17162611. First author Fernández-García P. Nutrients, 2025. Quote: "Claudins are the main proteins that form tight junctions (TJs)". Review of claudins in obesity. CLMP is not evident in the visible abstract.
- **PMID 42233030**: "The immune-endothelial axis in neurovascular pathophysiology: a framework for targeted interventions." DOI 10.3389/fimmu.2026.1809878. First author Li C. Front Immunol, 2026. Quote: "The cerebrovascular endothelium has been reconceptualized from a mere passive barrier". Review of immune-endothelial interactions. CLMP is not evident in the visible abstract.
- **PMID 37944525**: "CLMP is a tumor suppressor that determines all-trans retinoic acid response in colorectal cancer." DOI 10.1016/j.devcel.2023.10.006. First author Wu Z. Dev Cell, 2023. Quotes: "CLMP is a tight junction-associated protein whose mutation is associated with congenital short bowel syndrome (CSBS),"; "CLMP recruits β-catenin to cell membrane, independent of cadherin proteins." Paraphrase: CLMP loss accelerated colorectal tumorigenesis and ATRA resistance in mouse models. CYP26A1 was upregulated, and a CYP26A1 inhibitor reversed the resistance.
- **PMID 39763071**: same record as in query 1.

Summary-only records (not verbatim-verified; no quotes given):
- PMID 41552515, Rocha GG, "Novel Copper(II) Complexes Containing β-Diketones and Imines..." DOI 10.1021/acsomega.5c06920. ACS Omega, 2026. Triple-negative breast cancer cell study. CLMP is not evident in the summary's abstract.
- PMID 37716376, Luissint AC, "CXADR-Like Membrane Protein Regulates Colonic Epithelial Cell Proliferation and Prevents Tumor Growth." Gastroenterology, 2024. Verbatim in query 3 (see below).
- PMID 39313816, Yaba A, "The role of cell-cell and cell-matrix junctional complexes in sebaceous gland homeostasis and differentiation." DOI 10.1186/s12964-024-01835-z. Cell Communication and Signaling, 2024. Review of sebocyte junctions.
- PMID 41658181, Takeuchi MG, "Anti-Campylobacter Activity of Ternary Copper(II) Complexes..." DOI 10.1021/acsomega.5c06248. ACS Omega, 2026. Antibacterial study.
- PMID 41153420, Campos MAF, "Genome-Wide Association Study of Morphological Defects in Nellore Cattle..." DOI 10.3390/genes16101204. Genes (Basel), 2025.
- PMID 41178880, Ma LL, "Experience in enteral and parenteral nutrition schemes for familial congenital short bowel syndrome: Two case reports." DOI 10.4240/wjgs.v17.i10.106689. World J Gastrointest Surg, 2025. Two siblings with FLNA-associated CSBS.
- PMID 40221787, Yaman Y, "Discovery of host genetic factors through multi-locus GWAS against toxoplasmosis in sheep..." DOI 10.1186/s12917-025-04719-7. BMC Vet Res, 2025. CLMP is among nine candidate genes.
- PMID 39754686, Deng J, "Causal associations between circulating protein ratios and drug resistance in papillary thyroid cancer..." DOI 10.1007/s12672-025-01758-2. Discover Oncology, 2025. Mendelian randomization study; CLMP not evident.
- PMID 41141622, Yu CJ, "Smooth muscle cell (SMC)-Specific SNRK deletion in mouse causes congenital short bowel syndrome and premature death." DOI 10.1016/j.bbrep.2025.102298. Biochem Biophys Rep, 2025.
- PMID 40671745, Kucukakcali Z, "Prediction of genomic biomarkers for endometriosis using the transcriptomic dataset." DOI 10.12998/wjcc.v13.i20.104556. World J Clin Cases, 2025. CLMP is among ten proposed biomarkers.

The next page of results is at the nextPageUrl in the response. I did not fetch it.

## Query 3: "congenital short bowel" AND CLMP AND PUB_YEAR 2019 to 2024 (hitCount 18, pageSize 15)
URL: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22congenital%20short%20bowel%22%20AND%20CLMP%20AND%20(PUB_YEAR:[2019%20TO%202024])&resultType=core&pageSize=15&format=json

Verbatim records:
- **PMID 39173431**: "Congenital short bowel syndrome: Cases series in the same family and review of literature." DOI 10.1016/j.ijscr.2024.110135. First author Nhan VT. Int J Surg Case Rep, 2024. Quotes: "This article reports on siblings carrying the Filamin A (FLNA) genetic mutation with CSBS"; "Bowel lengthening procedures have not been recommended for infants with CSBS." Paraphrase: Two siblings and their mothers carry an FLNA mutation. The first sibling died after four surgeries with 60 cm of small bowel left.
- **PMID 39486130**: "Partial midgut agenesis in a premature neonate: A case report and literature review of small bowel agenesis." DOI 10.1016/j.ijscr.2024.110546. First author Jabareen M. Int J Surg Case Rep, 2024. Quote: "Small bowel agenesis (SBA) is a rare congenital abnormality characterized by the absence of part or all". Single 32-week neonate with partial midgut agenesis who died within about 1.5 weeks. CLMP is not evident in the visible abstract.
- **PMID 37716376**: "CXADR-Like Membrane Protein Regulates Colonic Epithelial Cell Proliferation and Prevents Tumor Growth." DOI 10.1053/j.gastro.2023.09.012. First author Luissint AC. Gastroenterology, 2024. Quotes: "Loss of CLMP enhanced IEC proliferation and, conversely, CLMP overexpression reduced proliferation."; "Pathogenic variants in CLMP gene have been associated with congenital short bowel syndrome". Paraphrase: Inducible intestinal epithelial Clmp deletion, organoids, xenografts, and AOM/DSS model. CLMP loss increased tumor growth, and CLMP was reduced in human colorectal cancer. The mechanism involved mTOR-Akt-β-catenin signaling.
- **PMID 37944525**: same record as query 2.
- **PMID 36982793**: same record as query 2.
- **PMID 35111702**: "Congenital Short-Bowel Syndrome Is Associated With a Novel Deletion Mutation in the CLMP Gene: Mutations in CLMP Caused CSBS." DOI 10.3389/fped.2021.778859. First author Ou FF. Front Pediatr, 2021. The abstract was cut off in the fetched text, so no abstract quotes. The summary reports two siblings with a homozygous CLMP exon 3-5 deletion, but I did not see that text in the raw JSON.

Summary-only records (not verbatim-verified; no quotes given):
- PMID 33384711, Chuang YH, "Whole-Exome Sequencing Identified Novel CLMP Mutations in a Family With Congenital Short Bowel Syndrome..." DOI 10.3389/fgene.2020.574943. Front Genet, 2020. Two siblings; compound heterozygous variants: exon 3-5 deletion and c.235C>T (p.Q79*).
- PMID 36579202, Naik D, "Congenital Short Bowel Syndrome With Annular Pancreas Presenting as Neonatal Intestinal Obstruction." DOI 10.7759/cureus.31802. Cureus, 2022. Single six-week-old boy; 20 cm intestine.
- PMID 32278545, Negri E, "Congenital short bowel syndrome: systematic review of a rare condition." DOI 10.1016/j.jpedsurg.2020.03.009. J Pediatr Surg, 2020. Systematic review of 61 patients; malrotation in 98.4%; of 18 genetically tested, 61.1% CLMP and 38.8% FLNA.
- PMID 33464596, Wang Y, "Congenital Short-Bowel Syndrome: Clinical and Genetic Presentation in China." DOI 10.1002/jpen.1974. JPEN, 2021. Nine infants; CLMP variants in five, including one exon 3-5 deletion; one FLNA variant.
- PMID 31061750, Gharesouran J, "First Report of Congenital Short Bowel Syndrome in an Iranian Patient Caused by a Mutation in the CLMP Gene." DOI 10.1055/s-0038-1675339. J Pediatr Genet, 2019. Homozygous CLMP exon 5 variant p.R222X.
- PMID 33084169, Han X, "CXADR-like membrane protein protects against heart injury by preventing excessive pyroptosis after myocardial infarction." DOI 10.1111/jcmm.15955. J Cell Mol Med, 2020. Cardiac study, not CSBS.
- PMID 35802600, Powel JE, "Genetics of non-isolated hemivertebra..." DOI 10.1111/cge.14188. Clin Genet, 2022. Off-topic.
- PMID 33964893, Li GS, "Genome-wide association study reveals novel loci associated with feeding behavior in Pekin ducks." DOI 10.1186/s12864-021-07668-1. BMC Genomics, 2021. Off-topic.
- PMID 34439758, Priyadharshini VS, "Transcriptome Analysis Identifies... DMRT3 in Nasal Polyp Epithelial Cells..." DOI 10.3390/biom11081092. Biomolecules, 2021. Off-topic.

Several of these matches (for example 39486130, 40871639, 42233030) do not show CLMP in the visible abstract. They may match through full text. The CLMP term is not confirmed in their abstracts.

# Congenital Short Bowel Syndrome 1 (CSBS1; CLMP-related): Disease Knowledge-Base Research Report

**Scope.** This report covers the disease with MONDO:0020718 and OMIM:615237. That is the autosomal recessive form of congenital short bowel syndrome caused by biallelic loss-of-function variants in **CLMP** (CXADR-like membrane protein; HGNC:24039; NCBI Gene 79827; 11q24.1). The X-linked form caused by FLNA is a different entity. It is mentioned here only for differential diagnosis.

**Sources and access.** PubMed, PMC and OMIM web pages blocked automated access during this run (reCAPTCHA or HTTP 403). The evidence below therefore comes from Europe PMC REST abstract records, web search snippets and one PMC full text (PMID 31061750).

- **Quote length:** abstract quotes are shown only where they were retrieved verbatim, and the fetch tool capped most of them at about 125 characters.
- **Not retrieved:** the OMIM clinical synopsis, ClinVar variant-level classifications, gnomAD allele frequencies and HPO annotation frequencies. The sections that would use them say so.
- **Ontology IDs:** IDs for HPO, GO, CL, UBERON and NCIT terms are suggestions from general ontology knowledge. They were not checked against the ontologies in this session and should be confirmed before import.

---

## 1. Disease Information

**Overview.** CSBS is a rare congenital neonatal disorder. The small intestine is markedly short at birth, and nearly all patients also have intestinal malrotation. The 2023 review by Rathjen et al. (PMID 36982793) describes it this way: *"CSBS is characterized by a defect in intestinal elongation during embryonic development and impaired peristalsis."*

The CLMP-related form was defined by van der Werf et al. in 2012 (PMID 22155368, Gastroenterology 142:453–462). They used homozygosity mapping and found loss-of-function CLMP mutations. They concluded that the mutations cause CSBS *"likely by interfering with tight-junction formation, which disrupts intestinal development"* (abstract wording via the [RUG](https://research.rug.nl/en/publications/clmp-is-required-for-intestinal-development-and-loss-of-function-/) and [Erasmus](https://repub.eur.nl/pub/71322) repositories).

Alves et al. 2016 (PMID 27352967) later reported more families and *"confirm[ed] CLMP as the major gene involved in the development of the recessive form of CSBS."*

**Identifiers**

| Resource | ID | Notes |
|---|---|---|
| MONDO | MONDO:0020718 | As provided in the template |
| OMIM (phenotype) | 615237 (CSBS1, AR) | OMIM page blocked (HTTP 403) |
| Gene | CLMP; HGNC:24039; NCBI Gene 79827; UniProt Q9H6B4; Ensembl ENSG00000166250 | [NCBI Gene](https://https.ncbi.nlm.nih.gov/gene/79827), [HPA](https://www.proteinatlas.org/ENSG00000166250-CLMP) |
| Orphanet | ORPHA:2301 (congenital short bowel syndrome, all genetic forms) | [PhenoDis mirror](https://mips.helmholtz-muenchen.de/phenodis/disease/show/2498) |
| ICD-10 | Q41.8 (other specified congenital absence, atresia and stenosis of small intestine) is the closest fit | Not verified against an authoritative mapping |
| ICD-11 / MeSH | No disease-specific code found | MeSH "Short Bowel Syndrome" is the broader heading |

**Synonyms.** CSBS1; congenital short bowel syndrome, autosomal recessive; congenital short bowel syndrome due to CLMP variation; CSBS. Gene aliases include ACAM, ASAM, CSBM and CSBS ([GTR](https://ncbi.nlm.nih.gov/gtr/genes/79827)).

**Evidence base.** All evidence is aggregated from published case reports, small case series and systematic reviews. No registry or EHR-derived cohort exists.

---

## 2. Etiology

**Primary cause.** The disease is monogenic, caused by biallelic (homozygous or compound heterozygous) loss-of-function variants in CLMP.

- PMID 22155368: homozygosity mapping in five patients identified the variants.
- PMID 27352967: *"novel inherited variants in CLMP in three CSBS patients derived from two unrelated families."*
- PMID 27720179: Gonnaud 2016 reported a compound heterozygous case.
- PMID 31061750: Gharesouran 2019 reported a homozygous case in an Iranian patient.
- PMIDs 33384711, 35111702, 33464596 and 39763071 add families from Taiwan and China. Several carry an exon 3–5 deletion.

**Genetic risk factors**

- **Consanguinity.** Consanguinity was present in 42.4% of published CSBS cases across all genes (Remund 2026, PMID 42597846). The Iranian proband was born to first-cousin parents (PMID 31061750).
- **Genetic heterogeneity.**
  - Remund 2026 (PMID 42597846): *"Genetic analysis in 35 of the 61 CSBS cases revealed a CLMP mutation in 57.1%, FLNA in 25.7%, and others in 17.1%."*
  - Negri 2020 (PMID 32278545; summary-level only): among 18 genetically tested cases, 61.1% had CLMP variants and 38.8% had FLNA variants.
- **Modifier genes, GWAS loci and protective variants.** None are reported.

**Environmental risk factors.** None are known. The disease is not linked to any toxin, infection or lifestyle exposure.

**Protective factors.** None are known for disease occurrence.

**Gene–environment interactions.** None are reported. One possible link, not studied in CSBS: CLMP loss changes the colorectal cancer response to all-trans retinoic acid (Wu 2023, PMID 37944525).

---

## 3. Phenotypes

Frequencies come from systematic reviews of CSBS of all genetic causes (PMIDs 42597846 and 32278545) unless a CLMP-specific source is given.

| Phenotype | Suggested HPO term | Onset | Frequency and evidence |
|---|---|---|---|
| Short small intestine | HP:0002578 Short small intestine (verify) | Congenital | Defining feature. Median small bowel length 50 cm (range 20–85) (PMID 42597846). Examples: 35 cm (PMID 27720179), 70 cm (PMID 31061750). The normal term length is about 250 cm. |
| Intestinal malrotation | HP:0002566 | Congenital | 87.2% (PMID 42597846); 98.4% (PMID 32278545) |
| Intestinal pseudo-obstruction / dysmotility | HP:0004389 | Neonatal | Reported in the Gonnaud case (PMID 27720179). Consistent with the dysmotility seen in the mouse model (PMID 29361518). |
| Vomiting | HP:0002013 | Neonatal | Case reports (PMID 31061750) |
| Diarrhea | HP:0002014 | Neonatal | Case reports (PMID 31061750) |
| Dehydration and metabolic acidosis | HP:0001944; HP:0001942 | Neonatal | Case reports (PMID 31061750) |
| Failure to thrive | HP:0001508 | Infancy | Common. Mouse knockouts show a *"fatal delay to thrive"* (PMID 29361518). |
| Dependence on parenteral nutrition (intestinal failure) | HP:0410286 (verify) | Neonatal | *"Nearly all cases required parenteral nutrition (PN), with 60% achieving enteral autonomy"* (PMID 42597846) |
| Sepsis | HP:0100806 | Infancy | Six of the nine deaths before age 2 were from sepsis (PMID 42597846) |
| Hepatosplenomegaly and cholestasis (PN-associated) | HP:0001433 | Infancy | Case report (PMID 31061750) |
| Prematurity, polyhydramnios, dilated bowel on prenatal ultrasound | HP:0001622; HP:0001561 | Prenatal | Reported in the CSBS literature but not quantified in the abstracts retrieved here |
| Hydronephrosis (ureteral dysmotility) | HP:0000126 | — | Severe and bilateral in Clmp knockout mice (PMID 29361518). Not established in human CLMP patients in the sources retrieved. |

**Phenotypic scope.** Remund 2026 found *"no intestinal malignancy reported"* (PMID 42597846). Per Gharesouran 2019 (PMID 31061750), CLMP-related disease has *"phenotypes mostly limited to the intestinal failure."* FLNA-related CSBS, by contrast, shows *"multiple congenital abnormalities."*

**Quality of life.** No EQ-5D, SF-36 or PedsQL data specific to CSBS were found. The main burdens are long-term parenteral nutrition, central-line care, repeated hospital stays and sepsis risk. These are inferred from course descriptions, not measured.

---

## 4. Genetic and Molecular Information

**Gene.** CLMP encodes a type I transmembrane protein of the CTX subgroup of the immunoglobulin superfamily, which includes CAR, ESAM and BT-IgSF. Raschperger 2004 (PMID 14573622) describes it as *"373 amino acids including an extracellular part containing a V- and a C2-type domain, a transmembrane region and a cytoplasmic tail."* The cytoplasmic tail carries a C-terminal PDZ-binding motif. CLMP *"colocalized with ZO-1 and occludin"* and *"induced aggregation of non-polarized CHO cells"* (PMID 14573622, [PubMed](https://pubmed.ncbi.nlm.nih.gov/14573622/)).

**Reported pathogenic variants.** Variant names are as printed in the papers. The reference transcript was not verified.

| Variant | Type | Zygosity and patients | Source |
|---|---|---|---|
| c.664C>T, p.(Arg222*) | Nonsense, exon 5 | Homozygous in a Canadian family (2 patients) and an Iranian proband | PMIDs 22155368, 31061750 |
| V124D (p.Val124Asp) | Missense, Ig V-domain | One CSBS patient in the van der Werf series | [Erasmus repository](https://repub.eur.nl/pub/40862); PMID not verified |
| c.28+1G>C and c.502C>T, p.(Arg168*) | Splice donor + nonsense | Compound heterozygous | PMID 27720179 |
| c.508C>T | Exon 4 (likely nonsense) | Homozygous in 2 siblings, consanguineous family | PMID 27352967 (as cited in PMID 31061750) |
| c.410G>A and c.29-2A>G | Missense or nonsense + splice acceptor | Compound heterozygous | PMID 27352967 (as cited in PMID 31061750) |
| Exon 3–5 deletion | Multi-exon deletion (CNV) | Homozygous in 2 Chinese siblings (PMID 35111702). Also found with c.235C>T p.(Gln79*) (PMID 33384711), c.244C>T p.(Arg82*) and c.23T>A p.(Leu8*) (PMID 39763071) | Several Chinese and Taiwanese reports |

- **Class.** Almost all variants are truncating: nonsense, canonical splice site or exon deletion. In functional work, mutant CLMP failed to localize to the cell membrane (PMID 22155368).
- **Mechanism.** Loss of function. No gain-of-function or dominant-negative mechanism has been described.
- **Origin.** Germline, recessive. Parents tested in published reports were heterozygous (PMIDs 31061750, 35111702).
- **ClinVar.** ClinVar Miner lists 8 variants for "congenital short bowel syndrome, autosomal recessive" ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-condition/Congenital%20short%20bowel%20syndrome%2C%20autosomal%20recessive/significance/any)). The individual ACMG classifications were not retrieved.
- **Founder effect (possible).** The exon 3–5 deletion recurs in Chinese and Taiwanese patients (PMIDs 33384711, 35111702, 33464596, 39763071). This suggests a founder allele in East Asian populations, but no haplotype analysis was retrieved.
- **Allele frequencies.** gnomAD was not accessible.

**Modifier genes, epigenetics and chromosomal abnormalities.** None are reported. The exon 3–5 deletion is the only structural variant described.

---

## 5. Environmental Information

No environmental, lifestyle or infectious causes are known. Sepsis is a complication of central venous catheters, not a cause of the disease (PMID 42597846).

---

## 6. Mechanism and Pathophysiology

**Causal chain**

1. Biallelic truncating or missense variants in CLMP **lead to** absent or mislocalized CLMP protein. Mutant CLMP *"prevented its normal localization to the cell membrane"* (in vitro; PMID 22155368).
2. Loss of CLMP at cell–cell junctions **results in** defective homophilic adhesion and junction assembly. In epithelium this means tight junctions (in vitro; PMIDs 14573622, 22155368).
3. **Branch A, elongation (human and zebrafish evidence):** loss of CLMP during embryonic gut development **leads to** failure of the midgut to elongate. The result is a congenitally short small intestine and, presumably through abnormal midgut rotation, malrotation.
   - Zebrafish clmp knockdown produced *"shortening of the intestine and the absence of goblet cells"* (PMID 22155368, via [ZFIN](https://zfin.org/ZDB-PUB-120105-13)).
   - In a second zebrafish study, *"the intestinal length and the gastrointestinal motility decreased,"* with reduced smooth-muscle gene expression that was partly rescued by clmp mRNA (PMID 39763071).
   - The link from junction loss to impaired elongation is **inferred, not demonstrated**.
4. **Branch B, motility (mouse evidence):** loss of CLMP in visceral smooth muscle **leads to** sharply lower Connexin43 (GJA1) and Connexin45 (GJC1) protein, while their mRNA is unchanged. Gap-junction coupling is lost, and this **results in** disordered intercellular Ca²⁺ signaling and uncoordinated peristalsis of the intestine and ureter (PMID 29361518).
   - *"the absence of CLMP caused a severe reduction of both proteins in smooth muscle cells of the intestine."*
   - Neurotransmission and smooth-muscle contractility were not altered, which places the defect at cell–cell coupling.
5. A short absorptive surface plus dysmotility **result in** intestinal failure: malabsorption, vomiting, diarrhea, dehydration and failure to thrive.
6. Treatment with long-term parenteral nutrition **leads to** secondary complications: catheter sepsis and PN-associated liver disease. Death mostly comes from sepsis (PMID 42597846).

**Species caveat.** Clmp knockout mice do not have a shortened intestine. Deletion *"did not lead to a reduced length of the intestine ... but provoked malrotation"* (PMID 29361518). The elongation branch is therefore supported mainly by human and zebrafish evidence.

**Further mechanistic details**

- **Pathways.**
  - Cell adhesion and tight-junction assembly.
  - Gap-junction communication (Reactome "Gap junction trafficking and regulation").
  - Wnt/β-catenin and mTOR–Akt: shown only in a colorectal cancer context. CLMP *"recruits β-catenin to cell membrane, independent of cadherin proteins"* (PMID 37944525). Epithelial Clmp loss *"enhanced IEC proliferation"* (PMID 37716376). Whether these pathways matter in CSBS is not established.
- **Suggested GO Biological Process terms (verify):** cell-cell adhesion (GO:0098609); bicellular tight junction assembly (GO:0070830); gap junction assembly (GO:0016264); smooth muscle contraction (GO:0006939); digestive tract development (GO:0048565); regulation of intestinal motility.
- **Suggested GO Cellular Component terms (verify):** bicellular tight junction (GO:0005923); plasma membrane (GO:0005886); cell–cell junction (GO:0005911).
- **Suggested CL cell types (verify):** enterocyte (CL:0000584); intestinal goblet cell (CL:1000320); visceral smooth muscle cell (CL:0008000); intestinal epithelial cell (CL:0002563).
- **Immune, metabolic and epigenetic changes.** None are primary. Metabolic findings such as acidosis and hypocalcemia (PMID 31061750) follow from intestinal failure.
- **Omics and single-cell data.** No CSBS-specific transcriptomic, proteomic, single-cell or spatial datasets were found.

---

## 7. Anatomical Structures Affected

- **Primary organ.** Small intestine (UBERON:0002108), especially the midgut-derived jejunum and ileum. Malrotation affects the mesentery and midgut (UBERON:0001045).
- **Secondary organs.**
  - Liver, through PN-associated liver disease (UBERON:0002107).
  - Bloodstream, through catheter sepsis.
  - Ureter and kidney (UBERON:0000056, UBERON:0002113) in mice; human involvement is not established.
  - Colon epithelium: CLMP loss promotes colon tumors in mice (PMID 37716376), but no human CSBS malignancy has been reported (PMID 42597846).
- **Body system.** Digestive system.
- **Tissues.** Intestinal epithelium, and the circular smooth-muscle layer of the muscularis externa (PMIDs 29361518, 36982793).
- **Subcellular.** Tight junctions and the lateral plasma membrane (PMID 14573622). Smooth-muscle gap junctions are affected indirectly (PMID 29361518).
- **Lateralization.** Not applicable, since the intestine is midline and malrotation is an anomaly of midgut rotation. The mouse hydronephrosis was bilateral.

---

## 8. Temporal Development

- **Onset.** Congenital. The short bowel forms during embryonic midgut elongation, and symptoms appear in the neonatal period (vomiting, feeding intolerance, obstruction).
- **Course.** Lifelong anatomic deficit, but function can improve through intestinal adaptation: 60% of patients reach enteral autonomy (PMID 42597846). The Gonnaud patient took substantial enteral feeds by 8 months despite only 35 cm of small bowel (PMID 27720179).
- **Critical periods.**
  - The first 2 years carry the highest risk: *"Nine children died before the age of 2 years, six due to sepsis"* (PMID 42597846).
  - Gharesouran (PMID 31061750) states that PN *"should be continued for the first 2 years of life."*
- **Remission.** Partial or complete weaning from PN through adaptation, which is treatment-supported.

---

## 9. Inheritance and Population

- **Inheritance.** Autosomal recessive (OMIM 615237; PMIDs 22155368, 27352967).
- **Penetrance and expressivity.** Penetrance appears complete in biallelic carriers. Expressivity is variable: one Taiwanese family had two affected siblings who *"present[ed] differently"* (PMID 33384711). Heterozygous carriers are unaffected.
- **Not reported:** anticipation and germline mosaicism.
- **Consanguinity.** Important (42.4% of CSBS overall; PMID 42597846).
- **Prevalence.**
  - Unknown. Orphanet lists no prevalence data ([PhenoDis](https://mips.helmholtz-muenchen.de/phenodis/disease/show/2498)).
  - Gharesouran's table gives about "1 in a million" for short bowel syndrome as a whole (PMID 31061750).
  - About 61 CSBS cases of all genetic causes were published between 2000 and 2024 (PMID 42597846).
  - Patients with CLMP variants: 7 by 2016 (PMID 27352967), with roughly 15–20 more since. This tally of published reports is approximate.
- **Populations.** Patients have been reported from Canada and Europe (PMIDs 22155368, 27352967, 27720179), Iran (PMID 31061750), Taiwan (PMID 33384711) and mainland China (PMIDs 33464596, 35111702, 39763071).
- **Sex ratio.** Equal is expected for an autosomal recessive disease. This contrasts with FLNA-related CSBS, which mainly affects males.
- **Carrier frequency.** Not determined; gnomAD was not accessed.

---

## 10. Diagnostics

**Clinical and surgical diagnosis**

- Upper GI contrast study shows malrotation.
- Small bowel length is measured at laparotomy (for example, 70 cm in PMID 31061750).
- Prenatal ultrasound may show dilated bowel or polyhydramnios. These features are described in the CSBS literature but were not quantified in the sources retrieved.
- Histology is generally normal, which helps exclude Hirschsprung disease. The Iranian patient was first misdiagnosed with Hirschsprung disease and Noonan syndrome (PMID 31061750).

**Laboratory tests.** Electrolytes, acid–base status, liver function (for PN-associated liver disease) and blood cultures. There are no disease-specific biomarkers.

**Genetic testing**

- Recommended approach: whole-exome sequencing or a gene panel covering CLMP and FLNA, with copy-number analysis.
- The recurrent exon 3–5 deletion can be missed by sequencing alone. Exome-based CNV calling, MLPA or qPCR is needed (PMIDs 33384711, 35111702, 39763071).
- Exome sequencing was diagnostic in PMIDs 31061750, 33384711 and 39763071.
- Not relevant: karyotype, mtDNA testing and repeat-expansion testing.

**Differential diagnosis**

| Condition | Distinguishing features |
|---|---|
| FLNA-related X-linked CSBS (OMIM 300048) | Male predominance; cardiac, neurologic and skeletal anomalies (PMIDs 31061750, 41555926) |
| Acquired short bowel syndrome | Follows necrotizing enterocolitis, volvulus, atresia or gastroschisis resection |
| Small bowel atresia or agenesis | PMID 39486130 |
| Hirschsprung disease | Aganglionosis on biopsy |
| Chronic intestinal pseudo-obstruction (e.g., ACTG2, MYH11) | Normal bowel length |

**Screening.** No newborn screening exists. Cascade carrier testing and prenatal or preimplantation diagnosis are possible once familial variants are known (PMID 35111702).

---

## 11. Outcome and Prognosis

- **Mortality.** Across CSBS of all causes, 9 of 61 published children (about 15%) died before age 2, six of them from sepsis (PMID 42597846). Gharesouran calls CSBS a disorder *"with a high mortality rate"* (PMID 31061750).
- **Enteral autonomy.** Reached by 60% (PMID 42597846).
- **Morbidity.** Prolonged PN dependence, catheter infections, PN-associated liver disease and growth failure.
- **Prognostic factors.** Residual small bowel length and early PN management are inferred to matter. Some patients with very short bowel did well (35 cm; PMID 27720179). CLMP-related cases are thought to have fewer extra-intestinal problems than FLNA-related cases (PMID 31061750).
- **Long-term outcome.** Adult outcomes are poorly documented. No intestinal malignancy has been reported (PMID 42597846).

---

## 12. Treatment

There is no disease-specific or genotype-directed therapy. Management follows pediatric intestinal-failure care.

| Intervention | Suggested NCIT concept (verify) | Evidence |
|---|---|---|
| Parenteral nutrition (early, total) | Parenteral Nutrition (C15295?) | Nearly universal (PMID 42597846). Early TPN is recommended (PMID 41178880, a FLNA family). |
| Gradual enteral nutrition advancement | Enteral Nutrition | 60% reach autonomy (PMID 42597846) |
| Ladd procedure / surgery for malrotation or obstruction | Ladd Procedure | Case series (PMIDs 31061750, 39173431) |
| Bowel lengthening (STEP, Bianchi) | Intestinal lengthening procedure | *"Bowel lengthening procedures have not been recommended for infants with CSBS"* (PMID 39173431) |
| Intestinal transplantation | Small Intestine Transplantation | For irreversible intestinal failure. No CLMP-specific data retrieved. |
| Supportive care: central-line infection prevention, liver-sparing lipid strategies, antidiarrheals, possibly GLP-2 analogues such as teduglutide | — | General intestinal-failure practice. No CLMP-specific trials were found. |

- **Gene therapy.** Chen 2025 (PMID 39763071) suggests CLMP *"is expected to be a potential gene therapeutic target for CSBS,"* based on rescue with clmp mRNA in zebrafish. This is preclinical only.
- **Clinical trials.** No CLMP-specific trials were identified.
- **Pharmacogenomics.** Not applicable.

---

## 13. Prevention

- **Primary prevention.** Genetic counseling for families with an affected child (25% recurrence risk per pregnancy). Prenatal and preimplantation diagnosis are possible once the familial variants are known (PMID 35111702). Counseling about consanguinity may also be relevant.
- **Secondary prevention.** Prenatal ultrasound may detect dilated bowel loops. Early molecular diagnosis allows planned perinatal care.
- **Tertiary prevention.** Central-line care to prevent sepsis, the leading cause of death (PMID 42597846). Monitoring for PN-associated liver disease. Multidisciplinary intestinal rehabilitation.
- **Not applicable:** vaccines, prophylactic drugs and environmental or public-health measures specific to this disease.

---

## 14. Other Species and Natural Disease

- **Natural disease.** No naturally occurring CLMP-related short bowel disease was found in domestic animals. OMIA was not searched successfully.
- **Orthologs.**
  - Mouse *Clmp*: used in knockout studies (PMID 29361518).
  - Zebrafish *clmpa* (ZFIN morpholino MO1-clmpa; [ZFIN](https://zfin.org/ZDB-PUB-120105-13)).
  - The NCBI Gene IDs for these orthologs were not retrieved.
- **Unrelated association.** CLMP appears among candidate genes in livestock GWAS for unrelated traits, such as sheep toxoplasmosis (PMID 40221787). This is not relevant to CSBS.
- **Conservation.** Gut shortening and loss of motility in zebrafish (PMIDs 22155368, 39763071) suggest a conserved role in vertebrate intestinal development.
- **Zoonotic potential.** Not applicable.

---

## 15. Model Organisms

| Model | Type | Recapitulation | Limitations | Source |
|---|---|---|---|---|
| Zebrafish *clmp(a)* morpholino knockdown | Transient knockdown | Shorter intestine, no goblet cells (marker of the midintestine), general developmental defects | Morpholino off-target and toxicity concerns; transient | PMID 22155368 |
| Zebrafish clmp knockdown with mRNA rescue | Knockdown + rescue | Reduced intestinal length and motility; lower smooth-muscle gene expression; partial rescue | Morpholino-based | PMID 39763071 |
| *Clmp*⁻/⁻ mouse (Rathjen lab, MDC Berlin) | Constitutive knockout | Malrotation; impaired, uncoordinated intestinal peristalsis; loss of Cx43/Cx45 protein; high mortality and failure to thrive | **No shortening of the intestine.** Severe bilateral hydronephrosis, not established in humans. | PMIDs 29361518, 36982793 |
| Inducible intestinal-epithelial *Clmp* deletion; organoids | Conditional knockout; in vitro | Increased epithelial proliferation; tumor promotion in the AOM/DSS model | Studies colon cancer, not development | PMID 37716376 |
| Smooth-muscle *Snrk* knockout | Related CSBS-like mouse model (not CLMP) | Shortened intestine, reduced smooth-muscle proliferation | Different gene | PMID 41141622 |
| Polarized cell lines (Caco-2, MDCK, CHO) | In vitro | CLMP localization to tight junctions; homophilic adhesion; mislocalization of mutant protein | No tissue context | PMIDs 14573622, 22155368 |

**Uses.** Intestinal elongation (zebrafish), gap-junction-dependent motility (mouse), epithelial proliferation (organoids) and possible gene-therapy rescue (zebrafish mRNA).

**Resources.** MGI and IMPC entries for *Clmp* were not retrieved. ZFIN records cover the zebrafish morpholinos.

---

## Key References (PMIDs retrieved in this session)

- 14573622: Raschperger et al. J Biol Chem 2004. CLMP is a new component of epithelial tight junctions.
- 22155368: van der Werf et al. Gastroenterology 2012. Discovery of CLMP as the CSBS gene.
- 26282049: van der Werf et al. Biochim Biophys Acta 2015. Review of CSBS genetics and intestinal elongation.
- 27352967: Alves et al. Eur J Hum Genet 2016. Confirms CLMP as the major recessive gene.
- 27720179: Gonnaud et al. Clin Res Hepatol Gastroenterol 2016. Compound heterozygous case.
- 29361518: Langhorst et al. Dis Model Mech 2018. Knockout mouse; connexins; motility.
- 31061750: Gharesouran et al. J Pediatr Genet 2019. Homozygous p.R222X in Iran.
- 32278545: Negri et al. J Pediatr Surg 2020. Systematic review of 61 patients.
- 33384711: Chuang et al. Front Genet 2020. Taiwanese family with exon 3–5 deletion and p.Q79*.
- 33464596: Wang et al. JPEN 2021. Chinese cohort of 9 infants (5 with CLMP).
- 35111702: Ou et al. Front Pediatr 2021. Homozygous exon 3–5 deletion.
- 36982793: Rathjen et al. Int J Mol Sci 2023. Review of CLMP and CSBS.
- 37716376: Luissint et al. Gastroenterology 2024. CLMP restrains colonic epithelial proliferation.
- 37944525: Wu et al. Dev Cell 2023. CLMP as a tumor suppressor; β-catenin; retinoic acid response.
- 39173431: Nhan et al. Int J Surg Case Rep 2024. FLNA family; position against bowel lengthening.
- 39763071: Chen et al. Clin Genet 2025. CLMP loss of function; zebrafish knockdown and rescue.
- 42597846: Remund et al. JPGN Rep 2026. Systematic review of 61 CSBS cases.

**Gaps that need manual follow-up**

- OMIM 615237 clinical synopsis.
- ClinVar ACMG classifications for each variant.
- gnomAD allele and carrier frequencies.
- HPO annotation frequencies.
- MGI and IMPC *Clmp* allele IDs and NCBI ortholog Gene IDs.
- The PMID for the V124D follow-up paper.
- Verification of all ontology IDs marked "verify."

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 65 |
| Resolved | 64 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 64 |
| On topic | 29 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1053/j.gastro.2011.11.038` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 36 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 11 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0020718` (2 mentions) - the report calls it "MONDO"; MONDO calls it **congenital short bowel syndrome, autosomal recessive**
- `HP:0410286` (1 mention) - the report calls it "verify"; HP calls it **Positive blood molindone test**
- `UBERON:0002107` (1 mention) - the report calls it "Liver, through PN-associated liver disease"; UBERON calls it **liver**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0004389` (1 mention) - the report calls it "Intestinal pseudo-obstruction / dysmotility"; HP calls it **Intestinal pseudo-obstruction**
- `HP:0001433` (1 mention) - the report calls it "Hepatosplenomegaly and cholestasis (PN-associated)"; HP calls it **Hepatosplenomegaly**
- `HP:0000126` (1 mention) - the report calls it "Hydronephrosis (ureteral dysmotility)"; HP calls it **Hydronephrosis**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `EXT_ID`, `OMIM`, `ORPHA`.
