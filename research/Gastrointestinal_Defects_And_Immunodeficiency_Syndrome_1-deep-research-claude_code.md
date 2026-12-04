---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T22:38:09.876857'
end_time: '2026-12-02T22:42:21.365151'
duration_seconds: 251.49
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Gastrointestinal Defects and Immunodeficiency Syndrome 1
  mondo_id: MONDO:0800030
  category: Mendelian
  causal_genes: TTC7A
  omim_id: OMIM:243150
  synonyms: FIPA; MINAT; familial intestinal polyatresia syndrome; multiple intestinal
    atresia and/or inflammatory bowel disease with or without immunodeficiency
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
  web_search_requests: 15
  num_turns: 22
  total_cost_usd: 1.094376225
  session_id: 684eadc7-b30a-424c-812a-0d0cfe3527f5
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 38
  retrieval_calls: 36
  assistant_text_blocks: 1
citation_count: 12
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 18
  on_topic: 15
  validator_version: 0.8.0
term_validation:
  total_terms: 49
  verified: 33
  not_found: 0
  obsolete: 0
  unverifiable: 16
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0800030
    reported_labels:
    - MONDO
    ontology_label: gastrointestinal defects and immunodeficiency syndrome 1
  - term_id: HP:0004389
    reported_labels:
    - Case reports (Frontiers 2019)
    ontology_label: Intestinal pseudo-obstruction
  unresolvable_prefixes:
  - OMIM
  - MGI
  service_unreachable: 11
  obsolescence_unchecked: 5
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Gastrointestinal Defects and Immunodeficiency Syndrome 1
- **MONDO ID:** MONDO:0800030 (if available)
- **Causal gene(s):** TTC7A
- **OMIM:** OMIM:243150
- **Synonyms:** FIPA; MINAT; familial intestinal polyatresia syndrome; multiple intestinal atresia and/or inflammatory bowel disease with or without immunodeficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Gastrointestinal Defects and Immunodeficiency Syndrome 1** covering all of the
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

# Gastrointestinal Defects and Immunodeficiency Syndrome 1 (GIDID1; TTC7A deficiency): research report

**How this report was built:** I researched the disease identified by MONDO:0800030 and OMIM:243150. Its causal gene is **TTC7A** (tetratricopeptide repeat domain 7A), and both copies must be affected (biallelic). PubMed, OMIM, Orphanet and Monarch blocked automated access in this session. The evidence therefore comes from web search results, PMC full texts (PMC5594067, PMC3871247), J-STAGE, the Journal of Human Immunity (rupress.org), MedGen, ZFIN and PubMed search-result snippets.

**About the ontology IDs:** Wherever this report gives HPO, GO, CL, UBERON, NCIT, HGNC or NCBI Gene identifiers, I did not retrieve them in this session. They are curation suggestions and must be checked before they go into the knowledge base. PMIDs marked "unverified" were not confirmed against a PubMed record.

---

## 1. Disease information

**What it is.** GIDID1 is a recessive disorder caused by biallelic **TTC7A** variants. It affects both the intestinal epithelium and lymphocyte development. The spectrum runs from:
- **hereditary multiple intestinal atresia (HMIA/MIA)**, with or without combined immunodeficiency (MIA-CID), to
- **very-early-onset inflammatory bowel disease (VEOIBD) or apoptotic enteropathy**, with variable immunodeficiency, sometimes with alopecia and autoimmunity. This form is also called "ELA syndrome" (enteropathy–lymphocytopenia–alopecia).

The 2026 EBMT study describes it as a disease that "causes intestinal disease and a poorly characterized immunodeficiency, with poor long-term survival" (Prunotto et al., J Hum Immun 2026, PMID 42421851, from a PubMed snippet; https://rupress.org/jhi/article/2/5/e20250271/282803/TTC7A-deficiency-A-retrospective-international).

**Identifiers**

| Resource | Identifier | Status |
|---|---|---|
| MONDO | MONDO:0800030 | Given in the brief |
| OMIM | 243150 | Retrieved via MedGen. MedGen UID 1872649 is "Combined immunodeficiency, enteropathy spectrum" (CUI C5968858). MedGen UID 65090 is "Multiple gastrointestinal atresias" (C0220744), linked to OMIM 243150 and 609332 (https://www.ncbi.nlm.nih.gov/medgen/?term=243150) |
| Related entry | GIDID2 (OMIM 619708), caused by **PI4KA** (OMIM 600286) | MedGen, retrieved. Shows the condition is genetically heterogeneous |
| Orphanet | "Multiple intestinal atresia" | Orphanet's site blocked automated access, so the ORPHA number, ICD-10/ICD-11 codes and MeSH term were not retrieved |

**Synonyms:** GIDID1; TTC7A deficiency; familial intestinal polyatresia syndrome (FIPA); multiple intestinal atresia (MINAT / MIA / HMIA); multiple intestinal atresia with combined immunodeficiency (MIA-CID / CID-MIA); immunodeficiency-related enteropathy–lymphocytopenia–alopecia syndrome (ELA); and "multiple intestinal atresia and/or IBD with or without immunodeficiency."

**Evidence base:** Everything here comes from aggregated case reports and series, not from EHR data. The largest datasets are:
- 49 patients (Lien 2017, PMID 28936210)
- 83 patients (Busolin 2024, PMID 38836179)
- 87 patients (Am J Med Genet A 2025, PMID 40685546)
- 61 patients with outcome data (Prunotto 2026, PMID 42421851)

---

## 2. Etiology

**Cause:** The disease is monogenic. Loss of TTC7A function from biallelic germline variants is necessary and sufficient. TTC7A was found by:
- exome sequencing in French-Canadian HMIA families (Samuels et al., J Med Genet 2013;50:324–329, **PMID 23423984**; https://pmc.ncbi.nlm.nih.gov/articles/PMC3625823)
- exome sequencing in CID-MIA patients (Chen et al., J Allergy Clin Immunol 2013;132:656–664, **PMID 23830146**)

The Chen paper identified "deleterious TTC7A mutations in 8 unrelated patients with CID-MIA."

**Genetic risk factors:** The only one is carrying biallelic TTC7A variants. Parental consanguinity and founder alleles increase risk (see Section 9). No GWAS susceptibility loci or modifier genes have been reported.

**Environmental risk factors:** None are described. Infections are the main cause of death but do not cause the disease (Prunotto 2026).

**Protective factors:** No protective variants or exposures are known. Genotype acts as a modifier of severity: having two missense alleles (rather than null alleles) is linked to a milder, IBD-predominant course and longer survival (see Section 4).

**Gene–environment interactions:** None have been described. One inference: the epithelial barrier defect and lymphopenia together likely leave patients open to microbial invasion and sepsis. This has not been formally studied.

---

## 3. Phenotypes

**Frequencies, where available.** In the 49-patient review (Lien 2017, PMID 28936210), the phenotype groups were:
- MIA plus CID: 16
- IBD plus CID: 14
- MIA alone: 8
- MIA plus IBD plus CID: 8
- IBD alone: 3

From these counts, about 65% had an atresia-containing phenotype, about 51% had an IBD-containing phenotype, and about 78% had CID.

**Findings from the other cohorts**
- **Busolin 2024 (83 patients):**
  - mean gestational age 34.8 weeks
  - antenatal signs in 30 patients, including 14 with polyhydramnios
  - ELA syndrome occurred only in the group with immunodeficiency plus enteropathy and no atresia
- **Prunotto 2026 (61 patients):**
  - 31 HMIA and 30 IBD/enteropathy
  - T-cell lymphopenia in 92% of the HMIA group vs 66% of the IBD group
  - infections in 70% vs 87%
  - autoimmunity in 28% overall, most often cytopenias, thyroiditis and alopecia
  - malignancy in 4 patients

  These breakdowns come from a tool-extracted summary of the full text, not from the verbatim abstract.

| Phenotype | Type | Onset | Severity / course | Frequency | Suggested HPO |
|---|---|---|---|---|---|
| Multiple intestinal atresia (pyloric, duodenal, jejunal, ileal, colonic; "string of sausages") | Malformation | Prenatal / neonatal | Severe; needs repeated surgery | ~51–65% | HP:0005211 Multiple small intestinal atresias; HP:0011100 Intestinal atresia |
| Polyhydramnios | Prenatal sign | Fetal | — | 14/83 | HP:0001561 |
| Prematurity | — | Birth | — | Mean gestational age 34.8 weeks | HP:0001622 |
| VEOIBD / apoptotic enterocolitis, intractable diarrhea | Symptom | Infancy | Severe, chronic, refractory | ~49–51% | HP:0002583 Colitis; HP:0002028 Chronic diarrhea; HP:0100280 Crohn-like disease |
| Exfoliative apoptotic enteropathy (biopsy) | Histology | Infancy | — | IBD group | — |
| Intestinal pseudo-obstruction | Sign | Infancy/childhood | Episodic | Case reports (Frontiers 2019) | HP:0004389 |
| Dependence on parenteral nutrition, intestinal failure, failure to thrive | — | Neonatal | Chronic | PN at presentation: 97% HMIA, 50% IBD (Prunotto) | HP:0001508 Failure to thrive |
| T-cell lymphopenia / combined immunodeficiency | Lab | Infancy | Progressive in ELA | 66–92% | HP:0005403 Decreased T cell count; HP:0005387 Combined immunodeficiency |
| Hypogammaglobulinemia, sometimes with raised IgE | Lab | Infancy | — | Common; exact % not retrieved | HP:0004313 Decreased Ig; HP:0003212 Increased IgE |
| Poor lymphocyte proliferation to mitogens | Lab | — | — | Most patients tested (Bigorgne) | HP:0002843 |
| Thymic hypoplasia | Imaging/pathology | Congenital | — | Reported (Bigorgne) | HP:0000778 |
| Recurrent bacterial and viral infections, sepsis | Symptom | Infancy | Main cause of death | 70–87% | HP:0002719 Recurrent infections; HP:0100806 Sepsis |
| Autoimmunity (cytopenias, thyroiditis) | — | Childhood | — | 28% | HP:0002960 Autoimmunity; HP:0001890 Autoimmune hemolytic anemia |
| Alopecia, hair abnormalities | Physical | Childhood | — | ELA subgroup | HP:0001596 Alopecia |
| Follicular keratosis, palmoplantar pachyderma | Physical | Childhood | — | Case reports (PMID 35627206; Bigorgne) | HP:0007502 Follicular hyperkeratosis |
| Cholestasis / PN-associated liver disease | Complication | Infancy | — | Reported; not quantified here | HP:0001396 |

**Quality of life:** No QoL instrument data (EQ-5D, PedsQL and similar) were found. The disease burden comes from long-term parenteral nutrition, repeated surgery, ICU stays (32% in the HMIA group in Prunotto) and infections.

---

## 4. Genetic and molecular information

**Gene:** TTC7A, tetratricopeptide repeat domain 7A, on chromosome 2p21. I did not retrieve HGNC, NCBI Gene or OMIM gene IDs this session; the commonly cited ones (HGNC:19750, NCBI Gene 57217, OMIM 609332) need checking. MedGen links OMIM 609332 to the atresia concept.

**Variant spectrum.** Lien 2017 tallied 98 alleles:
- 47 missense, 32 deletions, 9 splice, 9 nonsense, 1 insertion
- clustered in exon 2 (40 alleles), exon 7 (12) and exon 20 (10)

Recurrent or founder alleles:
- **c.211G>A (p.Glu71Lys, E71K):** 26 alleles, all from one large consanguineous family with 13 patients and an IBD+CID phenotype. This is the Lemoine 2014 ELA kindred.
- **4-bp intronic deletion next to the exon 7 splice donor (AAGT del):** a French-Canadian founder allele. Samuels 2013 reports it causes "skipping of the attendant upstream coding exon, thereby leading to a predicted severe protein truncation" (PMID 23423984).
- **p.Leu823Pro:** found in compound heterozygosity with the founder deletion (Samuels 2013).
- **p.Ser539Leu**, plus an intronic variant that causes exon 12 skipping (Bigorgne 2014).

**Classification:** I could not retrieve ClinVar or ACMG classifications this session. Founder and truncating alleles are reported as pathogenic in the literature.

**Mechanism of the variants:** All are loss of function. Bigorgne et al. (JCI 2014;124:328–337, PMID 24292712, unverified) found "10 mutations in TTC7A, all of which potentially abrogate TTC7A expression." The E71K missense lowers TTC7A RNA and protein and is absent from the chromatin fraction (El-Daher et al., Cell Discov 2018, PMC6232119; Shojaei Jeshvaghani et al., Hum Mol Genet 2025;34:313–326, PMID 39675053). The 2025 HMG study tested 11 missense variants in TTC7A-knockout Caco-2 cells. Five showed molecular phenotypes and six showed no significant change, which supports a severity-based way of classifying variants.

**Genotype–phenotype correlations**
- **Busolin 2024 (PMID 38836179):** two nonsense alleles were associated with ID/MIA (77.8%); two missense alleles with ID/enteropathy (73.7%).
- **Lien 2017:** all 14 IBD+CID patients had two missense alleles. Prognosis was better with two missense alleles (p=0.0168) and with intact TPR domains (p=0.0311).
- **Am J Med Genet A 2025 (PMID 40685546; 87 patients):** median survival was 9 months with at least one loss-of-function allele vs 33.5 months with two missense alleles.

**Origin:** germline. No somatic disease has been described.

**Modifier genes:** none reported.

**Epigenetics:** TTC7A itself binds chromatin. Losing it causes "decrease in chromatin compaction, unbalanced cellular distribution of histones" and changes at regulatory elements (El-Daher 2018, PMC6232119). This is a disease mechanism, not an epigenetic cause.

**Chromosomal abnormalities:** none described. Large deletions of TTC7A have not been characterized in the sources I retrieved.

---

## 5. Environmental information

No environmental, lifestyle or infectious cause is known. Infections are complications, not triggers. Bacterial sepsis and viral pneumonia are the leading causes of death (Lien 2017: sepsis in 10, obstruction in 8, viral pneumonia in 4; Prunotto 2026: "Infections represent the leading cause of death").

---

## 6. Mechanism and pathophysiology

**Causal chain**
1. Biallelic TTC7A loss-of-function variants **lead to** absent or unstable TTC7A protein, or a mislocalized missense protein (Bigorgne 2014; Shojaei Jeshvaghani 2025; El-Daher 2018).
2. **Branch A (lipid-kinase scaffold).** TTC7A is an adaptor in the PI4KIIIα (PI4KA)–EFR3–FAM126A complex at the plasma membrane. Its loss **results in** less PI4KA binding and less phosphatidylinositol-4-phosphate (PI4P). Avitzur 2014 showed reduced PI4K binding by mutant TTC7A and reduced PI4P after knockdown (Gastroenterology 2014;146:1028–1039, **PMID 24417819**). The complex architecture comes from Baskin et al., Nat Cell Biol 2016 (https://www.nature.com/articles/ncb3271). Disease relevance is supported by PI4KA variants causing GIDID2.
3. **Branch B (cytoskeleton).** TTC7A loss **leads to** RhoA/ROCK hyperactivation. Patient organoids and fibroblasts show more phosphorylated ERM and myosin light chain; ROCK and Rho levels are normal (Bigorgne 2014). The link between step 2 and step 3 (PI4P loss causing ROCK activation) is **inferred**, not shown.
4. **Branch C (nucleus).** Loss of nuclear TTC7A **results in** chromatin decompaction, changes in transcription and genome instability (El-Daher 2018). Its contribution to the disease is inferred.
5. In intestinal epithelial cells, ROCK hyperactivity **disrupts** apicobasal polarity: patient organoids have inverted polarity, no lumen, less proliferation and more differentiation. A ROCK inhibitor (Y-27632) reverses this (Bigorgne 2014). Separately, TTC7A loss **increases** epithelial apoptosis and reduces adhesion, with low pAKT/XIAP and high cleaved caspase-3 (Avitzur 2014; Jardine 2020).
6. **Developmental branch.** Abnormal fetal epithelial polarity and apoptosis **lead to** loss of gut lumen continuity, which gives multiple atresias and a pseudostratified epithelium. That this is the developmental mechanism is inferred from organoid and zebrafish data.
7. **Postnatal branch.** Ongoing apoptosis and a broken barrier **lead to** exfoliative apoptotic enterocolitis, VEOIBD and intractable diarrhea. The result is intestinal failure and dependence on parenteral nutrition.
8. **Immune branch.** In thymus and lymphocytes, TTC7A loss **leads to** abnormal proliferation, adhesion and migration through overactive RhoA. Lemoine 2014 showed this is corrected by wild-type TTC7A or a ROCK inhibitor (J Allergy Clin Immunol 2014;134:1354–1364, DOI 10.1016/j.jaci.2014.07.019; PMID not verified). The thymus is also hypoplastic, with CK5+ epithelial cells in the wrong place (Bigorgne 2014). Together these **result in** T-cell lymphopenia, hypogammaglobulinemia and CID, and **lead to** sepsis and viral infections. Immune dysregulation also produces autoimmunity in 28%.
9. Steps 7 and 8 together **result in** early death in about two-thirds of patients.

**Key quotes**
- Bigorgne 2014: "TTC7A deficiency results in increased Rho kinase activity, which disrupts polarity, growth, and differentiation of intestinal epithelial cells, and which impairs immune cell homeostasis, thereby promoting MIA-CID development."
- Avitzur 2014: "knockdown of TTC7A in human intestinal-like cell lines reduced adhesion, increased apoptosis, and decreased production of phosphatidylinositol 4-phosphate."

**Suggested GO terms:** establishment or maintenance of apical/basal cell polarity (GO:0035088); regulation of Rho protein signal transduction (GO:0035023); negative regulation of Rho-dependent kinase activity (inferred); phosphatidylinositol phosphate biosynthesis (GO:0046854); intrinsic apoptotic process; T cell differentiation in thymus (GO:0033077); chromatin organization (GO:0006325). Cellular components: plasma membrane, cytosol, nucleus/chromatin.

**Suggested CL terms:** enterocyte (CL:0000584); intestinal epithelial cell (CL:0002563); goblet cell (CL:0000160); thymic epithelial cell (CL:0002293); T cell (CL:0000084); B cell (CL:0000236); fibroblast (CL:0000057).

**Omics data:**
- Transcriptome and epigenome profiling of TTC7A-deficient cells (El-Daher 2018)
- Expression profiling of missense variants in Caco-2 cells (Shojaei Jeshvaghani 2025)
- A high-throughput drug screen of 3,760 compounds with a 0.4% hit rate (Jardine 2020)

No single-cell, spatial, proteomic or metabolomic patient datasets were found.

---

## 7. Anatomical structures affected

**Organs**
- Primary: small intestine (duodenum, jejunum, ileum) and stomach/pylorus, with atresias; colon, with atresia or colitis; thymus.
- Secondary: liver (PN-associated cholestasis), lungs (infections, bronchiectasis in Bigorgne patient C3), skin and hair, blood (autoimmune cytopenias), thyroid (thyroiditis).
- Body systems: digestive, immune/lymphoid, integumentary.

**Tissues and cells:** intestinal epithelium, which is pseudostratified with scarce villi, apoptotic and infiltrated by eosinophils and macrophages; thymic epithelium; lymphocytes.

**Subcellular sites:** plasma membrane (the PI4KA complex), cytosol, nucleus and chromatin (El-Daher 2018), and the actin cytoskeleton.

**Suggested UBERON terms:** small intestine (UBERON:0002108), duodenum (UBERON:0002114), jejunum (UBERON:0002115), ileum (UBERON:0002116), colon (UBERON:0001155), pylorus (UBERON:0001166), intestinal epithelium (UBERON:0001277), thymus (UBERON:0002370), skin (UBERON:0002097).

**Laterality:** not applicable; involvement is multifocal along the gut.

---

## 8. Temporal development

- **Onset:** congenital, often detectable before birth (polyhydramnios, dilated bowel) in the atresia form. The enteropathy form starts in the neonatal period or early infancy.
- **Course:**
  - MIA: atresias at birth, then often recurrent stenosis or new strictures and persistent intestinal failure.
  - ELA/IBD: chronic, refractory and progressive. Lemoine 2014 describes "progressive immune deficiency."
- **Survival by phenotype (Lien 2017 median survival):**
  - MIA alone: 0.17 months
  - MIA+IBD+CID: 11.5 months
  - MIA+CID: 19 months
  - IBD+CID: 168 months
- **Remission:** no spontaneous remission is reported. HSCT restores immunity, but "refractory diarrhea persisted" (Lien 2017).
- **Critical window:** the neonatal and infant period, when surgery, nutrition, infection prophylaxis and transplant decisions all fall. Mean age at death is 11.8 months (Busolin 2024).

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive. Patients are homozygous or compound heterozygous, and heterozygous carriers are asymptomatic (Bigorgne 2014; Samuels 2013).
- **Penetrance:** appears complete for biallelic null alleles. Expressivity varies a great deal by allele class, and also within families.
- **Anticipation:** none. **Germline mosaicism:** not reported.
- **Consanguinity:** frequent. Lien 2017 counted 11 consanguineous families. The E71K kindred was large and consanguineous (Lemoine 2014). Chen 2013 included an Arab consanguineous family.
- **Founder effects:**
  - French-Canadian (Quebec) 4-bp splice-donor deletion
  - E71K in a single large consanguineous kindred
- **Prevalence/incidence:** no population prevalence was retrieved. About 90+ patients have been reported in total (83 in Busolin 2024; 87 in the 2025 AJMG review). The disease is ultra-rare. Carrier frequency from gnomAD was not retrieved.
- **Sex ratio:** roughly equal, 32 male to 29 female (Prunotto 2026, extracted summary).
- **Geography:** reported worldwide, including Canada, Europe, the Middle East, Taiwan/China and Australia.

---

## 10. Diagnostics

**Before birth:** ultrasound showing polyhydramnios or dilated bowel loops.

**After birth:**
- Abdominal radiography and contrast studies showing multiple atresias, sometimes with intraluminal calcifications ("string of beads" appearance; described in the classic MIA literature, not retrieved here).
- Surgical findings of multiple atresias.

**Histopathology:** apoptotic enterocolitis, a pseudostratified epithelium with villous atrophy, and eosinophil and macrophage infiltration (Avitzur 2014; Bigorgne 2014). The thymus is small, with abnormal corticomedullary organization.

**Immunology tests:**
- lymphocyte subsets: T-cell lymphopenia, plus milder B- and NK-cell lymphopenia
- immunoglobulins: low IgG/IgA/IgM, sometimes high IgE
- mitogen proliferation: low
- TREC newborn screening can be abnormal (Chen 2013 included a patient identified through newborn SCID screening; noted in the paper's author list, not separately verified)

**Genetic testing:**
- Exome sequencing found the gene and is the main diagnostic tool.
- TTC7A is on VEOIBD and IEI/SCID gene panels.
- Targeted testing for the founder allele makes sense in French-Canadian families.
- WGS is useful for deep intronic or splice variants; one example is the exon 12-skipping intronic variant in Bigorgne 2014.
- CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant.

**Functional confirmation of VUS:** options include RNA studies of splicing, TTC7A protein level, and assays in TTC7A-knockout Caco-2 cells (Shojaei Jeshvaghani 2025).

**Differential diagnosis:**
- Sporadic intestinal atresia, which usually involves a single segment and no immunodeficiency
- GIDID2 due to PI4KA
- Other VEOIBD monogenic causes: IL10/IL10RA/IL10RB, XIAP, IPEX/FOXP3, LRBA, CTLA4
- SCID
- Tufting enteropathy (EPCAM)
- Microvillus inclusion disease (MYO5B)

**Screening:** no dedicated program exists. Options are cascade and carrier testing in families, prenatal or preimplantation testing, and possible detection through TREC newborn SCID screening.

---

## 11. Outcome and prognosis

- **Overall mortality:**
  - 65.8%, with mean age at death 11.8 months and 197.1 deaths per 1,000 patient-years (Busolin 2024)
  - 29 of 49 died (Lien 2017)
- **By phenotype (Busolin 2024):** 91.6% (immunodeficiency with atresia only), 47.3% (immunodeficiency with enteropathy only), 55.5% (both); p=0.03.
- **Most recent cohort (Prunotto 2026, 61 patients):** "Overall survival was 64% (median follow-up 4.2 years)," with survival of 80% in the IBD group vs 48% in the HMIA group (P<0.05). The higher survival here, compared with older reviews, may reflect selection of patients treated at transplant centers.
- **Causes of death:** sepsis and infections, intestinal obstruction, viral pneumonia, transplant complications and multi-organ failure.
- **Better-prognosis factors (Lien 2017):** two missense alleles, intact TPR domains, presence of autoimmune disease, and an IBD phenotype rather than atresia.
- **Morbidity:** long-term PN dependence (only 4 of 16 HSCT recipients were PN-independent at last follow-up), repeated surgery, ICU stays, and malignancy in 4 patients (Prunotto 2026).
- **Prognostic biomarkers:** none validated beyond genotype class.

---

## 12. Treatment

**There is no standard of care.** The 2026 cohort states that "currently, no standard of care exists for TTC7A deficiency."

**Treatments in use**

| Intervention | Evidence and outcome | Suggested NCIT concept |
|---|---|---|
| Surgical repair of atresias (resection/anastomosis, stomas) | Needed in 90% of HMIA vs 10% of IBD patients at presentation; often repeated (Prunotto) | Bowel resection |
| Parenteral nutrition | 97% of HMIA, 50% of IBD | Parenteral Nutrition |
| Immunoglobulin replacement | Widely used (71–85% in Prunotto summary; figures inconsistent in source) | Intravenous Immunoglobulin |
| Antimicrobial prophylaxis (e.g., co-trimoxazole) | Supportive; not separately quantified in retrieved data | Antibiotic prophylaxis |
| Immunosuppression for IBD and autoimmunity | Named among the most relevant therapies (Busolin) | Immunosuppressive therapy |
| Allogeneic HSCT | 16 patients: 7 transplant-related deaths (44%), acute GVHD in 50%, survival 57% with reduced-intensity vs 37.5% with myeloablative conditioning (P=0.6) (Prunotto). HSCT "restored immunity... however, refractory diarrhea persisted" (Lien 2017) | Allogeneic Hematopoietic Stem Cell Transplantation |
| Intestinal or combined liver–intestinal transplantation | 2 HMIA patients in Prunotto: both died. Lien 2017 cites improvement in one child with CID-MIA of unknown genetic cause | Intestinal transplantation |

**Experimental and repurposed drugs**
- **Leflunomide** (dihydroorotate dehydrogenase inhibitor) came out of a 3,760-compound screen. It cut caspase-3/7 activity by 96%, raised pAKT and XIAP, and in ttc7a-mutant zebrafish "restores gut motility, reduces intestinal tract narrowing, and increases intestinal cell survival." It also improved survival, polarity and transport in patient colonoids (Jardine et al., Gastroenterology 2020;158:1000–1015, **PMID 31743734**; ZFIN ZDB-PUB-191120-12).
  - SickKids announced an n-of-1 trial (https://www.sickkids.ca/en/news/archive/2019/research-shows-potential-drug-therapy-reduces-effects-ttc7a-deficiency/), but I found no NCT number.
  - Busolin 2024 reports leflunomide was **not effective in one patient**.
- **ROCK inhibitors** (Y-27632) rescue organoids and lymphocytes in vitro only (Bigorgne 2014; Lemoine 2014). This is preclinical.
- **Gene therapy, RNA therapies and pharmacogenomics:** none reported.

**Practical strategy (synthesized from the sources):**
1. Surgery and parenteral nutrition for atresias.
2. Immunoglobulin replacement and infection prophylaxis for CID.
3. Immunosuppression for VEOIBD and autoimmunity.
4. Consider HSCT for severe CID, with reduced-intensity conditioning favored, while counseling that it does not fix the epithelial defect.
5. Consider intestinal transplantation for intestinal failure, which carries high risk.

The genotype class (two null alleles vs two missense alleles) can guide expectations.

---

## 13. Prevention

- **Primary prevention:** genetic counseling for families, with a 25% recurrence risk per pregnancy. Options include carrier testing, prenatal testing and preimplantation testing. Founder-allele carrier screening could be considered for French-Canadian groups and consanguineous kindreds; this is an inference, and no formal program was found.
- **Secondary prevention:** early genetic diagnosis of neonates with atresias plus lymphopenia, and TREC newborn screening.
- **Tertiary prevention:** infection prophylaxis, immunoglobulin replacement, careful line care on PN, monitoring for autoimmunity and malignancy, and choosing appropriate HSCT conditioning.
- **Vaccines:** live vaccines should be avoided in patients with CID. This is a general IEI principle and is not specific to the sources retrieved.

---

## 14. Other species and natural disease

- **Mouse (Mus musculus, NCBI Taxon 10090):** the *Ttc7* gene (MGI:1920999) has spontaneous alleles.
  - **flaky skin (fsn)** is an ETn retrotransposon inserted into intron 14 (MGI:1856879).
  - **hea** is a deletion.
  - **fsn-Jic** is an in-frame TPR deletion (MGI:3692528).

  These mice have psoriasiform dermatitis, anemia, hyper-IgE and anti-dsDNA autoantibodies (Helms et al., Exp Biol Med 2005;230:659–667; White et al., Genomics 2005).
- **Naturally occurring disease in domestic or wild animals (OMIA):** none found.
- **Zoonotic potential:** none (genetic disease).
- **Conservation:** TPR-domain adaptor function in the PI4KIIIα complex is conserved (yeast Ypp1 is the related protein, per the Baskin 2016 framework). The zebrafish ortholog *ttc7a* exists.

---

## 15. Model organisms

| Model | Type | Recapitulation | Limitations / uses |
|---|---|---|---|
| *Ttc7* fsn, hea and fsn-Jic mice | Spontaneous mouse mutants | Recapitulate immune dysregulation (autoantibodies, hyper-IgE), anemia and skin disease; Ttc7 is most abundant in germinal-center B cells and hematopoietic stem cells | Do **not** reproduce intestinal atresia; the hypomorphic fsn allele has milder gut findings. Used to study immune and skin phenotypes |
| *ttc7a* CRISPR mutant zebrafish (Danio rerio, Taxon 7955) | Knockout | Narrowed intestinal bulb, stratified epithelium, apoptosis, abnormal goblet cells, poor motility, loss of pAKT | No adaptive-immunity readout at larval stages. Used for drug screening (leflunomide; also cyanocobalamin, tiaprofenic acid, fenbufen) (Jardine 2020) |
| Patient-derived intestinal organoids and colonoids | Ex vivo human | Inverted apicobasal polarity, no lumen, ROCK hyperactivity, apoptosis; rescued by Y-27632 or leflunomide | Few lines; limited expansion (Bigorgne 2014; Jardine 2020) |
| TTC7A-knockout or knockdown Caco-2 and intestinal-like cell lines | In vitro | Apoptosis, reduced adhesion, low PI4P; used for missense-variant functional classification | Cancer-derived cells (Avitzur 2014; Shojaei Jeshvaghani 2025) |
| Patient fibroblasts and lymphocytes | Primary cells | ROCK/ERM/MLC hyperactivation; abnormal lymphocyte migration and adhesion; rescued by wild-type TTC7A | — (Bigorgne 2014; Lemoine 2014) |
| TTC7A-deficient cell lines (nuclear studies) | In vitro | Chromatin decompaction, genome instability | Disease relevance is inferred (El-Daher 2018) |

Resources: MGI, ZFIN, JAX.

---

## Key references

| Reference | PMID / location |
|---|---|
| Samuels ME et al. J Med Genet 2013;50:324–9 | 23423984; https://pmc.ncbi.nlm.nih.gov/articles/PMC3625823 |
| Chen R et al. J Allergy Clin Immunol 2013;132:656–64 | 23830146; https://pmc.ncbi.nlm.nih.gov/articles/PMC3759618 |
| Bigorgne AE et al. J Clin Invest 2014;124:328–37 | 24292712 (unverified); https://pmc.ncbi.nlm.nih.gov/articles/PMC3871247 |
| Avitzur Y et al. Gastroenterology 2014;146:1028–39 | 24417819 |
| Lemoine R et al. J Allergy Clin Immunol 2014;134:1354–64 | DOI 10.1016/j.jaci.2014.07.019; PMID not verified |
| Baskin JM et al. Nat Cell Biol 2016 | https://www.nature.com/articles/ncb3271 |
| Lien R et al. Front Immunol 2017;8:1066 | 28936210; https://pmc.ncbi.nlm.nih.gov/articles/PMC5594067 |
| El-Daher MT et al. Cell Discov 2018 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6232119 |
| Jardine S et al. Gastroenterology 2020;158:1000–15 | 31743734; https://pmc.ncbi.nlm.nih.gov/articles/PMC7062591 |
| Diociaiuti A et al. Genes 2022;13:821 | 35627206 |
| Busolin A et al. Intractable Rare Dis Res 2024;13:89–98 | 38836179; https://www.jstage.jst.go.jp/article/irdr/13/2/13_2023.01109/_article |
| Shojaei Jeshvaghani Z et al. Hum Mol Genet 2025;34:313–26 | 39675053 |
| Imhoff J et al. Am J Med Genet A 2025;197:e64189 | 40685546 |
| Prunotto G et al. J Hum Immun 2026;2:e20250271 | 42421851; https://rupress.org/jhi/article/2/5/e20250271/282803/TTC7A-deficiency-A-retrospective-international |
| Helms C et al. Exp Biol Med 2005;230:659–67 | PMID not retrieved; https://mouseion.jax.org/stfb2000_2009/1223 |
| MedGen record for OMIM 243150 | https://www.ncbi.nlm.nih.gov/medgen/?term=243150 |
| SickKids news release on leflunomide (2019) | https://www.sickkids.ca/en/news/archive/2019/research-shows-potential-drug-therapy-reduces-effects-ttc7a-deficiency/ |

**Gaps to fill before database entry:**
- Orphanet number, ICD-10/ICD-11 and MeSH codes
- ClinVar classifications and gnomAD carrier frequencies
- Verified HGNC/NCBI Gene IDs and all ontology term IDs
- PMIDs for Lemoine 2014, Bigorgne 2014 and Helms 2005
- An NCT number for the leflunomide n-of-1 trial

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 18 |
| On topic | 15 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 49 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 16 |
| Terms whose name was checked | 2 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0800030` (2 mentions) - the report calls it "MONDO"; MONDO calls it **gastrointestinal defects and immunodeficiency syndrome 1**
- `HP:0004389` (1 mention) - the report calls it "Case reports (Frontiers 2019)"; HP calls it **Intestinal pseudo-obstruction**

### Terms the ontology service could not be reached for

11 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0011100` (1 mention)
- `HP:0001622` (1 mention)
- `HP:0005403` (1 mention)
- `HP:0005387` (1 mention)
- `HP:0004313` (1 mention)
- `HP:0003212` (1 mention)
- `HP:0001890` (1 mention)
- `HP:0001396` (1 mention)
- `UBERON:0001277` (1 mention)
- `UBERON:0002370` (1 mention)
- `UBERON:0002097` (1 mention)

### Terms whose obsolescence could not be checked

5 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0001561` (1 mention)
- `HP:0002583` (1 mention)
- `HP:0001508` (1 mention)
- `HP:0002843` (1 mention)
- `HP:0100806` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`.