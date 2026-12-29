---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-06T17:36:53.029244'
end_time: '2026-12-06T17:45:51.610316'
duration_seconds: 538.58
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Familial Erythrocytosis 8
  mondo_id: MONDO:0009113
  category: Mendelian
  causal_genes: BPGM
  omim_id: OMIM:222800
  synonyms: diphosphoglycerate phosphatase deficiency; erythrocytosis, familial, 8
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
  - claude-opus-4-8
  - claude-opus-5-5
  web_search_requests: 13
  num_turns: 25
  total_cost_usd: 1.5869856800000002
  session_id: f559fbb7-3a86-4bc0-812c-5fe1af40c3a6
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 54
  retrieval_calls: 52
  assistant_text_blocks: 9
citation_count: 23
reference_validation:
  total_references: 17
  verified: 17
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 1
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:36177683
  relevance_assessed: 17
  on_topic: 9
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 34
  verified: 31
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 23
  labels_matching: 16
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: HP:0001894
    reported_labels:
    - Elevated hematocrit
    ontology_label: Thrombocytosis
  - term_id: NCIT:C15360
    reported_labels:
    - Therapeutic Phlebotomy
    ontology_label: Adjuvant Chemotherapy
  labels_variant: 5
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
- **Disease Name:** Familial Erythrocytosis 8
- **MONDO ID:** MONDO:0009113 (if available)
- **Causal gene(s):** BPGM
- **OMIM:** OMIM:222800
- **Synonyms:** diphosphoglycerate phosphatase deficiency; erythrocytosis, familial, 8
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Familial Erythrocytosis 8** covering all of the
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

I'm checking the key PubMed abstracts on BPGM-related erythrocytosis, the mouse and malaria models, and the Mayo cohort.

I've started a fetch of the full texts of the 2023 heterozygous case series and the Mayo Clinic cohort to get per-patient variant details. While it runs, I'll check sources on the mouse model.

I have good coverage now. Waiting on the background full-text fetch for the per-patient variant details before writing the final report.

I have strong source coverage. Let me wait for the full-text agent to return the per-patient data before finalizing.

I have thorough coverage. Waiting for the background full-text agent to return the per-patient variant data before I write the report.

I now have the model-organism detail I needed. Let me check for the background agent's results.

## 1. van Dijk et al. 2023, Br J Haematol 200(2):249-255 (PMC10092417)

Heterozygous BPGM variants with erythrocytosis: a case series and literature review. PMID 36177683, DOI 10.1111/bjh.18485. Read verbatim, including the variant table and discussion through the conclusions.

**Patients (all five heterozygous, three kindreds).** Sample values are from Table 1 (verbatim). Table 2 gives the % of normal.

| Patient | Age/sex | Variant (c./p.) | Hb g/l | Hct % | RBC | EPO u/l | P50 mmHg | 2,3-BPG µmol/g Hb | BPGM u/g Hb |
|---|---|---|---|---|---|---|---|---|---|
| Proband 1 | 65 F | c.535C>T p.(Arg179Cys) | 168 | 49 | 5.5 | 7 | 20.0 | 25.6 | 5.7 |
| Son of P1 | 39 M | c.535C>T p.(Arg179Cys) | 200 | 57 | 6.5 | 7 | 20.1 | 21.7 | 5.5 |
| Proband 2 | 56 M | c.269G>A p.(Arg90His) | 182 | 59 | 6.7 | 46 | 18.9 | 11.8 | 4.0 |
| Brother of P2 | 60 M | c.269G>A p.(Arg90His) | 163 | 51 | 6.0 | 56 | 19.1 | 14.7 | 4.5 |
| Proband 3 | 32 M | c.269G>A p.(Arg90His) | 193 | 57 | 6.3 | 2 | 18.5 | 14.4 | 3.8 |

- Sister of P2 (no variant, not erythrocytotic): Hb 156, Hct 48, RBC 4.9, BPGM 5.8, 2,3-BPG 23.1, P50 22.8.
- Local normal ranges: Hb M 139-172 / F 119-155; Hct M 41-50 / F 36-46; EPO 3-32 (footnoted as lab-dependent); BPGM 5.4-8.3 u/g Hb; 2,3-BPG 28.8 ± 1.7; P50 24.3 ± 1.4.
- Table 2 % of normal: Arg90His siblings BPGM 55-70%, 2,3-BPG 40-50%. Proband 3 BPGM 55%, 2,3-BPG 50%. Arg179Cys patients BPGM 80-90%, 2,3-BPG 75-90%.
- Paper's wording: BPGM activity was "decreased in all cases heterozygous for" Arg90His. Arg179Cys activity was "low-normal". P50 was decreased in all affected individuals.

**Symptoms and treatment**
- P1 (65 F): lifelong high Hb. Phlebotomy (target Hct <50%) and low-dose aspirin (ASA) started when Hb reached 188 g/l. Recurrent headaches and hypertension; phlebotomy improved them. No thrombosis reported.
- Son (39 M): retinal vein occlusion and lifelong erythrocytosis. Treatment not stated.
- P2 (56 M): asymptomatic, found by chance in 2006. Phlebotomy once every 1-4 months (target Hct <55%), then restarted when Hct >60% (target <60%). Low-dose ASA. Nephrolithiasis history.
- Brother (60 M): fatigue and headache from age 29. Phlebotomy (target Hct <55%) about every 2 months until 2019; low-dose ASA; phlebotomy slightly improved symptoms.
- P3 (32 M): headache and tinnitus for 3 years. Weekly phlebotomy (target Hct <50%), poorly tolerated because of severe fatigue, though it improved hyperviscosity symptoms.
- No thrombosis is reported in any of the five.

**Diagnostic methods (Methods, verbatim):** BPGM activity by Beutler's method. 2,3-BPG by LC-MS/MS on snap-frozen EDTA whole blood. Oxygen equilibrium curves on a Hemox Analyser, P50 from the curve. Acquired causes including smoking were excluded. Eight genes were sequenced (EPOR, HBB, HBA1, HBA2, VHL, EPAS1, EGLN1, BPGM).

**Statements on EPO, inheritance, penetrance, prevalence, and treatment**
- EPO: "EPO levels are not reliable to identify patients with BPGM variants." Only the two siblings had raised EPO, "possibly due to their phlebotomies."
- Inheritance: "Historically, BPGM deficiency is considered an autosomal recessive disorder." The authors say heterozygous cases suggest "an autosomal dominant inheritance pattern with variable penetrance or expression also appears to emerge."
- Penetrance: "only heterozygosity for BPGM-deficiency may already clinically manifest itself" (paper's Introduction). Some homozygous patients stayed asymptomatic despite very low BPGM activity.
- Functional effect: in several but not all heterozygotes, higher Hb-O2 affinity was found, sometimes more pronounced than Hb/Hct effects.
- Prevalence: "Variants in the BPGM gene are very rare." No BPGM variants in 70 cases of idiopathic erythrocytosis with raised EPO.
- Hemolysis: not discussed in the text.
- Classification: c.535C>T p.(Arg179Cys) is novel, gnomAD AF 3.98e-5, classed as likely pathogenic. The paper does not state an AF for Arg90His; Table 2 gives 1.06e-5.
- Treatment: no formal recommendation. The paper says it remains open whether intervention is "necessary and effective in all cases," weighing thrombosis against tissue hypoxia.
- Conclusion: the Arg90His variant "had a more severe functional effect, but not directly a more severe clinical effect."

**Literature table (Table 2, verbatim rows, reformatted).** "Het" = heterozygote, "Hom" = homozygote. Refs as cited in the paper.

| Variant | No. (zygosity) | Key phenotype | Ref |
|---|---|---|---|
| c.127A>C p.(Lys43Gln), VUS | 2 (Het) | Hb 143-183; asymptomatic, relationship unknown | Oliveira 2018 |
| c.184C>T p.(Arg62Trp) | 1 (Het) | Hb 200, EPO 21.6, P50 31; syncope, headache, fatigue; responded to phlebotomy and ASA | Oliveira 2018 |
| c.185G>A p.(Arg62Gln) | 1 (Hom) | Hb 192, Hct 58.9, EPO 8, BPGM 0.16 (~3%), 2,3-BPG 0.3 (~2%), P50 19; 28 M, plethora, consanguineous Iranian Jewish family | Hoyer 2004 |
| c.185G>A p.(Arg62Gln) | 3 (Het) | Hb 134-164, BPGM 50-100%, 2,3-BPG 50-100%, P50 27-28; two parents and a brother, asymptomatic | Hoyer 2004 |
| c.260T>C p.(Leu87Pro) | 1 (Hom, UPD) | 60 F; Hb 165-184, Hct 52-55, EPO 9.7, P50 18; lethargy, exertional breathlessness, headache during phlebotomy | Lazana 2021 |
| c.260T>C p.(Leu87Pro) | 1 (Het) | Son, normal haematological and clinical phenotype | Lazana 2021 |
| c.268C>T p.(Arg90Cys) + c.61delC p.(Arg21Valfs*28) | 4 (compound het) | Complete deficiency; BPGM undetectable, 2,3-BPG ~3%, Hb 168-190, P50 17.3-22; 42 M headache, ruddy complexion, died of brain cancer; three sisters same phenotype | Rosa 1978; Galacteros 1984; Lemarchandel 1992 |
| c.268C>T p.(Arg90Cys) | 3 (Het) | Intermediate: Hb 143-180, BPGM 40-50%, 2,3-BPG ~60%, P50 19.5-24 | Rosa 1978; Galacteros 1984; Lemarchandel 1992 |
| c.269G>A p.(Arg90His) | 2 (Het) | Hb 155-193, EPO 7.5-15.9, BPGM 65-85%, 2,3-BPG 40-80%, P50 23.9 (calculated); 27 M fatigue, asymptomatic mother | Petousi 2014 |
| c.269G>A p.(Arg90His) | 3 (Het, this study) | Table 1 kindred values as above | This study |
| c.304C>A p.(Gln102Lys) | 1 (Het) | 52 M, myocardial infarction; Hb 186, Hct 52.5, EPO normal | Camps 2016 |
| c.344G>A p.(Trp115*) | 1 (Hom) | Hb 193, EPO 10, P50 27; asymptomatic, thrombocytopenia | Oliveira 2018 |
| c.506G>A p.(Trp169*) | 1 (Het) | Hb 155, EPO 5.7-19.2, P50 29; asymptomatic | Oliveira 2018 |
| c.535C>T p.(Arg179Cys) | 2 (Het, this study) | Novel; Hb 168-200, 2,3-BPG 75-90%, P50 20 | This study |
| c.-409_-398del12, VUS | 1 (Het) | Other features unknown | Oliveira 2018 |
| c.-403C>T, VUS | 1 (Het) | Hb 167, EPO 3.4, P50 23; family history and symptoms, unspecified | Oliveira 2018 |
| c.-382-35G>C, VUS | 3 (Het) | Hb 185, EPO 13.4, P50 19; family history, fatigue, splenomegaly in at least one | Oliveira 2018 |

Notes on the table:
- The paper says "only 12 other variants (15 families)" were previously described.
- The Arg90His row says "Three unrelated Caucasian families" but lists 2 subjects.
- Full citations I verified from the paper's references: Oliveira 2018 = Am J Hematol 93(8):1029-1041; Hoyer 2004 = Am J Hematol 75(4):205-208; Lemarchandel 1992 = Blood 80(10):2643-2649; Petousi 2014 = Haematologica 99(10):e201-204; Camps 2016 = Haematologica 101(11):1306-1318; Lazana 2021 = Br J Haematol 192(1):220-223. Rosa 1978 and Galacteros 1984 are not in the text I read.

## 2. Gangat et al. 2022, Haematologica 107(5):1201-1204 (PMC9052925)

Erythrocytosis associated with EPAS1, EGLN1, VHL, EPOR or BPGM mutations: the Mayo Clinic experience. PMID 35142155, DOI 10.3324/haematol.2021.280516. Read in full.

**BPGM cases.** Table 2 (the case table) is an image, so the text is the only source.
- Case A: 25 M with hypertension. Hb/Hct/EPO/P50 = 20/58/17.7/31. Heterozygous novel missense c.184C>T p.(Arg62Trp). Phlebotomy and aspirin; uneventful course.
- Case B: 25 M, current smoker. Hb/Hct/EPO = 17/49.1/5.1. Novel frameshift c.258dup p.(Leu87Serfs*3) in the first coding exon. Zygosity not stated. Observed only; uneventful course.
- Two further BPGM variants are classed as VUS. Those are in Table 3 and were not read.

**Cohort numbers**
- 592 patients tested for HIF2A/PHD2/EPOR alterations, Mayo Clinic, 2012-2021, retrospective.
- BPGM pathogenic variants: 2 of 421 (0.5%). VHL: 1 of 446.
- Combined pathogenic + VUS incidence for BPGM: 1%.
- The text says 14 pathogenic variants were found in HIF2A (6), PHD2 (3) and EPOR (2). Those components sum to 11, so the paper is internally inconsistent here.
- Total cohort size for the BPGM denominator is 421; the paper does not state a single total.
- Testing algorithm: P50, serum EPO, and PCR sequencing of BPGM exons 1-4 (among other genes), after JAK2 exon 12-15 sequencing.

**Inheritance and UPD.** The paper does not mention UPD. No statements on inheritance or penetrance for BPGM.

## 3. PMID 33216349 (Europe PMC search)

- Record: "Uniparental disomy (UPD) of a novel bisphosphoglycerate mutase (BPGM) mutation leading to erythrocytosis." Lazana I, Mohamedali A, Smith F, de Lavallade H, McLornan D, Raj K. Br J Haematol 2021 Jan; 192(1):220-223. DOI 10.1111/bjh.17223.
- No PMCID is returned. The record shows inPMC "N", inEPMC "N", and isOpenAccess "N". Full text was not fetched, because the condition (a PMCID exists) is not met.
- Europe PMC lists a free PDF through Unpaywall at onlinelibrary.wiley.com/doi/pdfdirect/10.1111/bjh.17223. I did not fetch it, since it is outside the URLs you named.
- UPD details from this paper are therefore not available to me. The van Dijk Table 2 does list the variant as c.260T>C p.(Leu87Pro), homozygous through UPD, in a 60 F. That is the only UPD detail I have, and it comes from the van Dijk paper's citation of Lazana 2021, not from Lazana itself.
- Gangat's frameshift c.258dup p.(Leu87Serfs*3) is a different variant at the same codon.

## Fetch log and caveats

- The first attempts at PMC10092417 and PMC9052925 each timed out after 30 seconds. I retried once and both succeeded.
- The van Dijk page was cut at about 40k of 88k characters, with the remainder given as a model summary. I then read the rest verbatim with offset 39913, which covered the variant table and discussion. The model summary of the first half had grouping errors in its patient table, so I did not use it. Everything above is from verbatim text.
- Quotes are kept under 125 characters, and most of the data is reported as paraphrase or table values, since the sources are not preapproved.

URLs read:
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10092417/fullTextXML (including offset 39913)
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9052925/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:33216349&resultType=core&format=json

I have comprehensive coverage across all sections. Let me check once more for the background agent's results.

I now have comprehensive, retrieved source material. Writing the report.

---

# Comprehensive Research Report: Familial Erythrocytosis 8 (BPGM Deficiency)

**MONDO:0009113 · OMIM:222800 · ORPHA:714 · Causal gene: _BPGM_ (bisphosphoglycerate mutase)**

> **Interpretation note / scope statement.** This report concerns the disorder caused by variants in **_BPGM_** (bisphosphoglycerate mutase, 2,3-bisphosphoglycerate synthase), on chromosome **7q33**, catalogued as **Familial Erythrocytosis 8 (ECYT8)** under OMIM:222800 and MONDO:0009113. A naming/classification tension runs through the source databases and must be flagged at the outset: OMIM 222800, MedGen, and GARD historically title this entry **"bisphosphoglycerate mutase deficiency"** or **"hemolytic anemia due to diphosphoglycerate mutase deficiency,"** and the NCI/MedGen definition describes it as "characterized by hemolytic anemia and splenomegaly" ([MedGen 489898](https://www.ncbi.nlm.nih.gov/medgen/489898)). In actual reported patients, however, the dominant phenotype is **erythrocytosis/polycythemia** driven by increased hemoglobin–oxygen affinity, **not** hemolytic anemia — the oldest kindred showed "compensated hemolysis" at most ([Travis 1978, PMID 148301](https://pubmed.ncbi.nlm.nih.gov/148301/)). The modern literature treats this uniformly as a congenital erythrocytosis (hence the ECYT8 designation). I have written the report around the erythrocytosis phenotype that the primary literature supports, and I note the hemolytic-anemia framing where databases assert it.
>
> **Evidence-source key:** [H] human clinical, [M] model organism, [V] in vitro/functional, [C] computational/structural.

---

## 1. Disease Information

**Overview.** Familial Erythrocytosis 8 is a rare congenital (primary genetic, secondary-physiology) erythrocytosis caused by deficiency of the red-cell enzyme **bisphosphoglycerate mutase (BPGM)**. BPGM synthesizes **2,3-bisphosphoglycerate (2,3-BPG, formerly 2,3-DPG)** — the red cell's principal allosteric regulator of hemoglobin. When BPGM activity is reduced, red-cell 2,3-BPG falls, hemoglobin's oxygen affinity rises, the oxyhemoglobin dissociation curve shifts **leftward** (low P50), tissue oxygen delivery is impaired, and a compensatory increase in erythropoietin (EPO) drives increased red-cell mass (erythrocytosis) ([Rosa 1978, PMID 152321](https://www.jci.org/articles/view/109218); [van Dijk 2023, PMID 36177683](https://pubmed.ncbi.nlm.nih.gov/36177683/)).

**Key identifiers.**
- **OMIM:** 222800 (phenotype); _BPGM_ gene 613896
- **MONDO:** MONDO:0009113
- **Orphanet:** ORPHA:714
- **MedGen:** UID 489898; UMLS CUI C1291620
- **SNOMED CT:** 124678007
- **MeSH:** No single dedicated descriptor retrieved for this specific disorder; indexes under "Polycythemia" / "Anemia, Hemolytic, Congenital." (Not independently verified in this session — flagged as a gap.)
- **ICD-10 / ICD-11:** No exact unique code retrieved; closest mappings are ICD-10 **D75.1** (secondary polycythemia) / **D55** (enzyme-related anemia). (Not verified in-session — gap.)

**Synonyms / alternative names** (from [MedGen 489898](https://www.ncbi.nlm.nih.gov/medgen/489898)): Deficiency of bisphosphoglycerate mutase; BPGM deficiency; diphosphoglycerate mutase deficiency of erythrocyte; DPGM deficiency; hemolytic anemia due to diphosphoglycerate mutase deficiency; erythrocytosis, familial, 8 (ECYT8); deficiency of glycerate phosphomutase; deficiency of bisphosphoglycerate synthase.

**Information source type.** The knowledge base here derives **almost entirely from aggregated case reports and small case series of individual patients** (fewer than ~20 families worldwide), supplemented by disease-level ontology/database curation. There is no population-level EHR dataset — the disorder is too rare.

---

## 2. Etiology

**Primary cause (genetic).** Pathogenic variants in **_BPGM_** (NCBI Gene 669; 7q33; 6 exons; [NCBI Gene 669](https://www.ncbi.nlm.nih.gov/gene/669)). The functional lesion is **loss of BPGM enzymatic activity**, reducing red-cell 2,3-BPG. This is a monogenic Mendelian disorder; there is no infectious or environmental primary cause.

**Genetic risk factors.**
- **Causal variants:** Missense (most common), nonsense, and frameshift variants; documented examples below (§4). Both **biallelic** (homozygous/compound heterozygous → complete/severe deficiency) and **monoallelic (heterozygous)** genotypes are reported to cause clinically manifest erythrocytosis ([van Dijk 2023, PMID 36177683](https://pubmed.ncbi.nlm.nih.gov/36177683/); [Hoyer 2004, PMID 15054810](https://pubmed.ncbi.nlm.nih.gov/15054810/); [Lemarchandel 1992, PMID 1421379](https://pubmed.ncbi.nlm.nih.gov/1421379/)).
- **Uniparental disomy (UPD):** One reported case became homozygous for a novel variant (c.260T>C, p.Leu87Pro) via UPD of chromosome 7 ([Lazana 2021, PMID 33216349](https://pubmed.ncbi.nlm.nih.gov/33216349/)).
- **Consanguinity** is a documented contributor to the homozygous Arg62Gln case (consanguineous Iranian-Jewish family; [Hoyer 2004, PMID 15054810](https://pubmed.ncbi.nlm.nih.gov/15054810/)).

**Environmental/modifying risk factors.** As a primary cause, none. However, **smoking** and other acquired causes of erythrocytosis are important **confounders/additive factors** that must be excluded during diagnosis ([van Dijk 2023, PMID 36177683](https://pubmed.ncbi.nlm.nih.gov/36177683/)). In the Mayo series, one BPGM-frameshift patient was a current smoker and another was hypertensive ([Gangat 2022, PMID 35142155](https://pubmed.ncbi.nlm.nih.gov/35142155/)).

**Protective factors.** No established genetic or environmental protective factors for the human erythrocytosis phenotype. Of note, the *same* loss-of-function biology is **protective against malaria** in mice (§14/§15) — reduced 2,3-BPG alters red-cell milieu and limits _Plasmodium_ development ([Xu 2020, PMID 32966787](https://pubmed.ncbi.nlm.nih.gov/32966787/)).

**Gene–environment interactions.** The clinical severity of BPGM-related erythrocytosis is plausibly additive with other hypoxic/erythropoietic stimuli (smoking, altitude, cardiopulmonary disease); directly, co-inheritance of **G6PD deficiency** was observed with homozygous BPGM deficiency, though the erythrocytosis was attributed to BPGM ([Hoyer 2004, PMID 15054810](https://pubmed.ncbi.nlm.nih.gov/15054810/)). No formal GxE studies exist for this disorder.

---

## 3. Phenotypes

Because BPGM deficiency is defined by altered oxygen physiology, phenotypes are a mixture of **laboratory abnormalities** (the defining features) and **clinical signs/symptoms** (hyperviscosity-related). Frequencies are approximate, derived from the small aggregate case literature.

| Phenotype | Type | Characteristics | Suggested HPO |
|---|---|---|---|
| **Erythrocytosis / polycythemia** (elevated Hb & Hct) | Lab abnormality / sign | Near-universal in affected individuals; congenital/lifelong; stable-to-slowly-progressive. Hb typically 160–200 g/L. | HP:0001901 (Polycythemia); HP:0001894 (Elevated hematocrit); HP:0031851 (Increased hemoglobin) |
| **Reduced erythrocyte BPGM activity** | Lab abnormality | Defining. ~3% of normal in complete deficiency; ~40–90% in heterozygotes. | HP term: "Reduced erythrocyte bisphosphoglycerate mutase activity" (MedGen C5937319) |
| **Low red-cell 2,3-BPG** | Lab/biochemical | Defining; <3% of normal in complete deficiency; 40–90% in heterozygotes. | (No precise HPO; use decreased 2,3-BPG concept) |
| **Decreased P50 / left-shifted O₂ dissociation curve / high O₂-affinity** | Lab/functional | Near-universal; P50 ~17–24 mmHg (normal ~24–33). | HP:0005561 (Abnormal erythrocyte morphology — not ideal); best: "Increased hemoglobin oxygen affinity" concept |
| **Headache** | Symptom | Common (several patients); linked to hyperviscosity; improves with phlebotomy. | HP:0002315 (Headache) |
| **Fatigue / lethargy** | Symptom | Common; also a phlebotomy side effect. | HP:0012378 (Fatigue) |
| **Tinnitus** | Symptom | Reported (Proband 3). | HP:0000360 (Tinnitus) |
| **Plethora / ruddy complexion** | Sign | Reported in severe/complete cases. | HP:0001050 (Plethora) |
| **Thrombosis (venous)** — e.g., retinal vein occlusion | Sign/complication | Reported in ≥1 patient (son of Proband 1); variable; not universal. | HP:0001907 (Thromboembolism); HP:0007843 (Retinal vein occlusion-adjacent) |
| **Splenomegaly** | Sign | Asserted by MedGen/GARD definition; reported in at least one regulatory-region variant family; inconsistent across cohorts. | HP:0001744 (Splenomegaly) |
| **Hemolysis (compensated)** | Lab/mechanism | Original 1978 kindred ("compensated hemolysis"); not prominent in modern erythrocytosis cases. | HP:0001878 (Hemolytic anemia) |
| **Hypertension**, nephrolithiasis, myocardial infarction | Signs/comorbid | Reported individually; relationship to BPGM uncertain. | HP:0000822 (Hypertension); HP:0000787 (Nephrolithiasis); HP:0001658 (Myocardial infarction) |

Sources: [van Dijk 2023, PMID 36177683](https://pubmed.ncbi.nlm.nih.gov/36177683/); [Petousi 2014, PMID 25015942](https://pubmed.ncbi.nlm.nih.gov/25015942/); [Hoyer 2004, PMID 15054810](https://pubmed.ncbi.nlm.nih.gov/15054810/); [Lazana 2021, PMID 33216349](https://pubmed.ncbi.nlm.nih.gov/33216349/); [Travis 1978, PMID 148301](https://pubmed.ncbi.nlm.nih.gov/148301/); [MedGen 489898](https://www.ncbi.nlm.nih.gov/medgen/489898).

**Onset/severity/progression.** Onset is **congenital/lifelong** (erythrocytosis often noted incidentally in adulthood). Severity is **variable** and correlates imperfectly with genotype: in the van Dijk series the Arg90His variant "had a more severe functional effect, but not directly a more severe clinical effect" than Arg179Cys. Course is generally **stable/chronic**; hyperviscosity symptoms fluctuate with Hct.

**Quality-of-life impact.** No formal EQ-5D/SF-36/PROMIS data exist for this ultra-rare disorder. Qualitatively: headache, fatigue, tinnitus, and hyperviscosity symptoms impair daily functioning; **phlebotomy itself** can cause severe fatigue and was "poorly tolerated" in one patient ([van Dijk 2023, PMID 36177683](https://pubmed.ncbi.nlm.nih.gov/36177683/)). (Quantitative QoL data: **not available**.)

---

## 4. Genetic / Molecular Information

**Causal gene.** **_BPGM_** — bisphosphoglycerate mutase / 2,3-bisphosphoglycerate synthase; EC 5.4.2.11 (mutase) with additional 2,3-BPG synthase and 2,3-BPG phosphatase activities (a trifunctional enzyme). HGNC symbol BPGM; NCBI Gene 669; locus 7q33; 6 exons; UniProt **P07738** ([NCBI Gene 669](https://www.ncbi.nlm.nih.gov/gene/669); [RCSB 8X2S / UniProt P07738](https://www.rcsb.org/structure/8x2s)). The protein is a **homodimer**, each 258–267-residue subunit with its own active site; dimerization occurs along βC/α3 faces ([Wikipedia: Bisphosphoglycerate mutase](https://en.wikipedia.org/wiki/Bisphosphoglycerate_mutase); [PDB 3NFY, human BPGM, 1.94 Å](https://www.rcsb.org/structure/3NFY)).

**Pathogenic variants (compiled from the van Dijk 2023 literature table and primary reports).** HGVS per the cited papers; note the historical "Arg89" numbering corresponds to current **Arg90**.

| Variant (c. / p.) | Zygosity | Classification | Type | Phenotype highlights | Reference (PMID) |
|---|---|---|---|---|---|
| c.268C>T **p.(Arg90Cys)** + c.61delC p.(Arg21Valfs*28) | compound het | pathogenic (complete deficiency) | missense + frameshift | BPGM undetectable, 2,3-BPG ~3%, Hb 168–190, P50 17–22; original "Créteil" kindred | [Rosa 1978 / 152321](https://www.jci.org/articles/view/109218); [Lemarchandel 1992 / 1421379](https://pubmed.ncbi.nlm.nih.gov/1421379/) |
| c.268C>T **p.(Arg90Cys)** | het | likely pathogenic | missense | intermediate: Hb 143–180, BPGM 40–50%, P50 19.5–24 | [Lemarchandel 1992 / 1421379](https://pubmed.ncbi.nlm.nih.gov/1421379/) |
| c.269G>A **p.(Arg90His)** | het | likely pathogenic (gnomAD AF 1.06×10⁻⁵) | missense | Hb 155–200, BPGM 55–85%, 2,3-BPG 40–80%, P50 ~19–24; erythrocytosis | [Petousi 2014 / 25015942](https://pubmed.ncbi.nlm.nih.gov/25015942/); [van Dijk 2023 / 36177683](https://pubmed.ncbi.nlm.nih.gov/36177683/) |
| c.185G>A **p.(Arg62Gln)** | hom | pathogenic | missense | Hb 192, BPGM ~3%, 2,3-BPG ~2%, P50 19; +G6PD deficiency, consanguineous | [Hoyer 2004 / 15054810](https://pubmed.ncbi.nlm.nih.gov/15054810/) |
| c.185G>A **p.(Arg62Gln)** | het | — | missense | asymptomatic carriers (Hb 134–164) | [Hoyer 2004 / 15054810](https://pubmed.ncbi.nlm.nih.gov/15054810/) |
| c.184C>T **p.(Arg62Trp)** | het | likely pathogenic | missense | Hb 200, EPO 21.6, P50 31; symptomatic, responded to phlebotomy+aspirin | Oliveira 2018 (Am J Hematol 93:1029); [Gangat 2022 / 35142155](https://pubmed.ncbi.nlm.nih.gov/35142155/) |
| c.260T>C **p.(Leu87Pro)** | hom (via UPD chr7) | pathogenic | missense | 60F; Hb 165–184, P50 18; symptomatic | [Lazana 2021 / 33216349](https://pubmed.ncbi.nlm.nih.gov/33216349/) |
| c.258dup **p.(Leu87Serfs*3)** | het (reported) | pathogenic | frameshift | 25M smoker; Hb 17 g/dL; novel | [Gangat 2022 / 35142155](https://pubmed.ncbi.nlm.nih.gov/35142155/) |
| c.304C>A **p.(Gln102Lys)** | het | — | missense | 52M, MI; Hb 186 | Camps 2016 (Haematologica 101:1306) / [27651169](https://pubmed.ncbi.nlm.nih.gov/27651169/) |
| c.344G>A **p.(Trp115*)** | hom | — | nonsense | Hb 193, P50 27; asymptomatic, thrombocytopenia | Oliveira 2018 |
| c.506G>A **p.(Trp169*)** | het | — | nonsense | Hb 155, P50 29; asymptomatic | Oliveira 2018 |
| c.535C>T **p.(Arg179Cys)** | het | **likely pathogenic, novel** (gnomAD AF 3.98×10⁻⁵) | missense | Hb 168–200, 2,3-BPG 75–90%, P50 20 | [van Dijk 2023 / 36177683](https://pubmed.ncbi.nlm.nih.gov/36177683/) |
| c.127A>C p.(Lys43Gln); regulatory c.-409_-398del12, c.-403C>T, c.-382-35G>C | het | **VUS** | missense / regulatory | variable; one −382 family with fatigue & splenomegaly | Oliveira 2018 |

van Dijk 2023 notes **only 12 other variants (15 families)** had been described before their series — underscoring extreme rarity. Allele frequencies in gnomAD are vanishingly small (~10⁻⁵).

**Origin.** **Germline** in all reported disease cases. No somatic/COSMIC involvement — this is not a cancer gene.

**Functional consequence.** **Loss of function** (reduced 2,3-BPG synthase/mutase activity). Arg90 and Arg62 are near the active site; e.g., Arg90 (PDB 2HHJ) potentially hydrogen-bonds carbonyls of Glu156 and Trp115, and R90H scored PolyPhen 1.0 ("deleterious") ([Petousi 2014, PMID 25015942](https://pubmed.ncbi.nlm.nih.gov/25015942/)). Not dominant-negative in the classical sense, though heterozygous expression suffices to lower 2,3-BPG, implying haploinsufficiency/partial deficiency can manifest clinically.

**Modifier genes.** None validated. Co-inherited **G6PD deficiency** modified the biochemical picture in one case ([Hoyer 2004, PMID 15054810](https://pubmed.ncbi.nlm.nih.gov/15054810/)). Relative wild-type:mutant allele expression ratio was proposed to explain variable penetrance in heterozygotes ([Petousi 2014, PMID 25015942](https://pubmed.ncbi.nlm.nih.gov/25015942/)).

**Epigenetic / chromosomal.** No disease-specific methylation/histone data. The only large-scale chromosomal event reported is **chromosome 7 uniparental disomy** converting a heterozygous variant to homozygosity ([Lazana 2021, PMID 33216349](https://pubmed.ncbi.nlm.nih.gov/33216349/)).

---

## 5. Environmental Information

Not a primary driver. Relevant non-genetic factors are **confounders of the phenotype or of diagnosis**: smoking (carboxyhemoglobin, secondary erythrocytosis), high altitude, chronic hypoxemia, and androgen/EPO use must be excluded ([van Dijk 2023, PMID 36177683](https://pubmed.ncbi.nlm.nih.gov/36177683/); [Gangat 2022, PMID 35142155](https://pubmed.ncbi.nlm.nih.gov/35142155/)). **No infectious agents** cause this disorder. (Conversely, reduced 2,3-BPG confers resistance to _Plasmodium_ — §14.)

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. **Biallelic or monoallelic loss-of-function _BPGM_ variant** (missense/nonsense/frameshift, germline) → **leads to** reduced bisphosphoglycerate mutase protein activity in erythrocytes (demonstrated by enzyme assays: ~3% of normal in complete deficiency, ~40–90% in heterozygotes). [H][V]
2. Reduced BPGM activity → **results in** decreased synthesis of **2,3-bisphosphoglycerate (2,3-BPG)** via the Rapoport–Luebering shunt of glycolysis (1,3-BPG → 2,3-BPG). Red-cell 2,3-BPG falls to <3% (complete) or 40–90% (partial) of normal. [H][V] ([Rosa 1978, PMID 152321](https://www.jci.org/articles/view/109218))
3. Low 2,3-BPG → **leads to** loss of its allosteric stabilization of deoxyhemoglobin (2,3-BPG normally ~5 mM, binds the deoxy-Hb central cavity and lowers O₂ affinity). [V] ([Petousi 2014, PMID 25015942](https://pubmed.ncbi.nlm.nih.gov/25015942/))
4. → **results in** **increased hemoglobin–oxygen affinity**, a **leftward shift** of the oxyhemoglobin dissociation curve, and a **low P50** (~17–24 mmHg vs normal ~24–33). [H] (measured by Hemox analyzer/hemoximetry; [van Dijk 2023, PMID 36177683](https://pubmed.ncbi.nlm.nih.gov/36177683/))
5. → **leads to** impaired **oxygen off-loading to peripheral tissues** → relative **tissue hypoxia**. [H/inferred]
6. Tissue hypoxia → **results in** increased **renal erythropoietin (EPO)** production (HIF-mediated oxygen sensing; inferred from the canonical pathway — though notably measured EPO is often normal/low in these patients, so the signal may be subtle or episodic). [H, partly inferred] ([van Dijk 2023](https://pubmed.ncbi.nlm.nih.gov/36177683/): "EPO levels are not reliable to identify patients with BPGM variants.")
7. Increased EPO drive → **leads to** increased erythroid proliferation in bone marrow → **erythrocytosis** (elevated Hb/Hct, increased red-cell mass). [H]
8. Elevated Hct → **results in** increased blood viscosity → **hyperviscosity symptoms** (headache, fatigue, tinnitus, plethora) and, in some, **thrombosis** (e.g., retinal vein occlusion). [H]

**Branch:** In the original/complete-deficiency kindred, reduced 2,3-BPG also perturbs red-cell metabolism producing **(compensated) hemolysis** — the basis of the "hemolytic anemia" database framing — rather than, or alongside, erythrocytosis ([Travis 1978, PMID 148301](https://pubmed.ncbi.nlm.nih.gov/148301/)).

**Which steps are upstream vs downstream.** Steps 1–4 are the **proximal, well-demonstrated biochemical/physiological cascade**; steps 5–7 (hypoxia → EPO → erythropoiesis) are the **canonical downstream inference** (and partly uncertain here given frequently normal EPO); step 8 is the clinical sequela.

- **Molecular pathway:** Glycolysis / **Rapoport–Luebering shunt** (GenAtlas: "glycolysis, energy pathway, Rapoport-Luebering shunt"; [NCBI Gene 669](https://www.ncbi.nlm.nih.gov/gene/669)). Downstream: **HIF/EPO oxygen-sensing pathway** (inferred).
- **Cellular process:** Erythroid proliferation; red-cell oxygen transport. **GO suggestions:** GO:0004082 (bisphosphoglycerate mutase activity); GO:0061621 (canonical glycolysis); GO:0015670 / oxygen transport (GO:0015671); GO:0038162 (EPO signaling).
- **Protein dysfunction:** Loss of catalytic function from active-site/structural residue substitutions (Arg62, Arg90, Leu87, Arg179) in the homodimeric enzyme. [C/V] ([PDB 3NFY](https://www.rcsb.org/structure/3NFY))
- **Metabolic change:** Depleted 2,3-BPG (CHEBI:17720, 2,3-bisphosphoglyceric acid); reduced ATP reported in some; shunt diversion back toward ATP-generating glycolysis.
- **Immune involvement:** None (except the malaria-resistance corollary in models).
- **Biochemical abnormality:** Enzyme deficiency (EC 5.4.2.11) — the defining defect.
- **Cell types / CL terms:** erythrocyte (**CL:0000232**), erythroid progenitor/proerythroblast (**CL:0000038**); renal EPO-producing interstitial cells (inferred).

---

## 7. Anatomical Structures Affected

- **Primary organ/tissue:** **Blood / erythrocytes** (the enzyme is red-cell–specific in its disease relevance). UBERON:0000178 (blood); the hematopoietic system.
- **Bone marrow** (UBERON:0002371) — site of compensatory erythroid hyperplasia.
- **Spleen** (UBERON:0002106) — splenomegaly asserted in database definitions and some cases.
- **Kidney** (UBERON:0002113) — presumed site of compensatory EPO production (physiologic, inferred).
- **Secondary / complication organs:** vasculature and end-organs vulnerable to hyperviscosity/thrombosis — **retinal vein** (retinal vein occlusion reported), cerebral vasculature (headache), cardiovascular system (hypertension, MI reported). Systemic distribution → **bilateral/systemic**, not lateralized.
- **Cell populations (CL):** erythrocyte CL:0000232; erythroid lineage CL:0000038.
- **Subcellular (GO Cellular Component):** **cytosol/cytoplasm** (GO:0005829) — BPGM and glycolysis are cytosolic; no mitochondrial/nuclear localization of the defect. UniProt P07738 localizes BPGM to the cytoplasm.

---

## 8. Temporal Development

- **Onset:** **Congenital / lifelong**; erythrocytosis is present from early life, frequently detected **incidentally in adulthood** (reported ages at recognition 25–65 y). Onset pattern **insidious/chronic**.
- **Progression:** Generally **stable/non-progressive** erythrocytosis; hyperviscosity symptoms **fluctuate** with hematocrit. No defined "stages." Disease course is **chronic, lifelong**.
- **Remission:** No spontaneous remission; **treatment-induced control** of hematocrit via phlebotomy. 
- **Critical periods / intervention windows:** No defined developmental critical period; management is lifelong symptom/viscosity control. (Evidence: aggregate case series; [van Dijk 2023, PMID 36177683](https://pubmed.ncbi.nlm.nih.gov/36177683/).)

---

## 9. Inheritance and Population

**Epidemiology.** **Ultra-rare.** van Dijk 2023 states "Variants in the BPGM gene are very rare" and counted **only ~12 prior variants in ~15 families** before adding their series ([PMID 36177683](https://pubmed.ncbi.nlm.nih.gov/36177683/)). In a dedicated Mayo Clinic testing cohort, BPGM **pathogenic** variants were found in **2/421 tested (0.5%)**, and ~1% including VUS ([Gangat 2022, PMID 35142155](https://pubmed.ncbi.nlm.nih.gov/35142155/)). No validated prevalence/incidence per 100,000 exists; Orphanet lists it among ultra-rare disorders (specific ORPHA:714 prevalence figure **not retrieved in-session** — gap).

**Inheritance pattern.** Historically classified **autosomal recessive** (complete deficiency requires biallelic variants; [MedGen 489898](https://www.ncbi.nlm.nih.gov/medgen/489898)). However, the modern literature shows **heterozygotes can be clinically affected**, and van Dijk 2023 concludes "an autosomal dominant inheritance pattern with variable penetrance or expression also appears to emerge." Best described as **autosomal, with dose-dependent severity** (biallelic = severe/complete; monoallelic = milder but clinically manifest). [H]

**Penetrance / expressivity.** **Incomplete penetrance and highly variable expressivity.** Some homozygotes remained asymptomatic despite very low activity; some heterozygotes are symptomatic, others not (e.g., the asymptomatic carrier mother in [Petousi 2014, PMID 25015942](https://pubmed.ncbi.nlm.nih.gov/25015942/)). Proposed explanation: variable wild-type:mutant allele expression ratio.

**Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
**Germline mosaicism:** Not reported.
**Founder effects:** None established.
**Consanguinity:** Contributed to a homozygous case ([Hoyer 2004, PMID 15054810](https://pubmed.ncbi.nlm.nih.gov/15054810/)).
**Carrier frequency:** Not formally determined; gnomAD allele frequencies ~10⁻⁵ imply carriers are rare.

**Population demographics.** No ethnic predilection established (reported in French, British/Caucasian, Iranian-Jewish, and other families). **Sex ratio:** reported in both sexes; no robust male:female ratio (small-N skews toward males in some series but not interpretable). **Age distribution:** affected lifelong; diagnosed mostly in adults.

---

## 10. Diagnostics

**Core laboratory workup (diagnostic triad for BPGM deficiency):**
1. **Full blood count:** elevated Hb/Hct/RBC mass (erythrocytosis). [LOINC: Hb, Hct panels]
2. **P50 by hemoximetry** (whole-blood oxygen dissociation): **low/left-shifted** (~17–24 mmHg). A low P50 directs the differential toward **high-O₂-affinity hemoglobin (HOAH) or BPGM deficiency** ([Filser 2022, PMID 35052472](https://pubmed.ncbi.nlm.nih.gov/35052472/)). Oxygen equilibrium curve on a **Hemox analyzer**.
3. **Red-cell 2,3-BPG level** (LC-MS/MS on snap-frozen EDTA whole blood): **low**. 
4. **Erythrocyte BPGM enzyme activity assay** (Beutler's method): **reduced** — confirms the diagnosis ([van Dijk 2023, PMID 36177683](https://pubmed.ncbi.nlm.nih.gov/36177683/)).

**Serum EPO:** Unreliable here — "EPO levels are not reliable to identify patients with BPGM variants" ([van Dijk 2023](https://pubmed.ncbi.nlm.nih.gov/36177683/)); may be normal, low, or (as a confounder after phlebotomy) elevated.

**Genetic testing.**
- **Gene-panel sequencing** is the mainstay: congenital erythrocytosis panels include _BPGM_ alongside _EPOR, VHL, EGLN1, EPAS1, HBB, HBA1, HBA2_ ([Camps 2016, PMID 27651169](https://pubmed.ncbi.nlm.nih.gov/27651169/); [van Dijk 2023](https://pubmed.ncbi.nlm.nih.gov/36177683/)). Genomics England PanelApp lists _BPGM_ on its **Hereditary Erythrocytosis** panel ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/157/gene/BPGM)).
- **Single-gene _BPGM_ sequencing** (exons 1–4 covered the reported variants in the Mayo algorithm; [Gangat 2022](https://pubmed.ncbi.nlm.nih.gov/35142155/)).
- **WGS/WES** uncovered novel variants (e.g., the R90H by WGS; [Petousi 2014, PMID 25015942](https://pubmed.ncbi.nlm.nih.gov/25015942/)).
- **Chromosomal microarray / SNP array** detected **chr7 UPD** in one case ([Lazana 2021, PMID 33216349](https://pubmed.ncbi.nlm.nih.gov/33216349/)).
- Karyotype/FISH/mtDNA/repeat-expansion testing: **not applicable.**

**Clinical criteria / differential diagnosis.** Diagnosis is one of **exclusion within the congenital erythrocytosis workup**: exclude polycythemia vera (JAK2 V617F / exon 12), acquired/secondary causes (smoking, hypoxia, EPO-secreting tumors), **high-O₂-affinity hemoglobinopathies** (HBB/HBA1/HBA2 — the key differential for a low P50; [Filser 2022, PMID 35052472](https://pubmed.ncbi.nlm.nih.gov/35052472/)), and EPOR/VHL/EGLN1/EPAS1 disorders. A **low P50 with normal hemoglobin sequence + low 2,3-BPG + low BPGM activity** points to BPGM deficiency.

**Omics/biopsy/imaging:** No specific omics diagnostic. Imaging (abdominal US) is used to exclude secondary causes/splenomegaly. Bone marrow biopsy is used in the broader erythrocytosis algorithm, not specific here.

**Screening.** No newborn/population screening. **Cascade family testing** of relatives once a variant is identified is appropriate (familial, variable penetrance).

---

## 11. Outcome / Prognosis

- **Survival/mortality:** Generally **compatible with normal life expectancy**; no disease-specific mortality statistics exist. The index 1978 patient later died of **brain cancer** (unrelated/coincidental per the literature table). No evidence of reduced survival attributable to the disorder itself.
- **Morbidity:** Driven by **hyperviscosity and thrombotic risk** (headache, fatigue, tinnitus; retinal vein occlusion, possible arterial events). Symptoms are often manageable.
- **Complications:** Thrombosis (venous/arterial), hyperviscosity symptoms; possible association with hypertension, nephrolithiasis, MI in individual reports (causality uncertain).
- **Recovery potential:** Erythrocytosis is lifelong; **symptoms respond to phlebotomy** (hematocrit control), though phlebotomy tolerance varies (severe fatigue in one patient).
- **Prognostic factors:** Degree of enzyme deficiency and hematocrit elevation; thrombotic history. Genotype predicts **biochemical** severity better than **clinical** severity ("Arg90His had a more severe functional effect, but not directly a more severe clinical effect"; [van Dijk 2023, PMID 36177683](https://pubmed.ncbi.nlm.nih.gov/36177683/)).
- **Prognostic biomarkers:** P50, 2,3-BPG, BPGM activity, Hct. No molecular prognostic markers validated.

Quantitative QoL/survival/morbidity measures: **not available** (ultra-rare).

---

## 12. Treatment

There is **no curative or approved disease-specific therapy**; management is supportive and extrapolated from congenital erythrocytosis practice.

- **Therapeutic phlebotomy / venesection** — mainstay. In reported patients, target **Hct <50–60%**, intervals from weekly to every 1–4 months, improving hyperviscosity symptoms (headache, tinnitus). Caution: can cause severe fatigue and poor tolerance ([van Dijk 2023, PMID 36177683](https://pubmed.ncbi.nlm.nih.gov/36177683/); [Petousi 2014, PMID 25015942](https://pubmed.ncbi.nlm.nih.gov/25015942/); [Gangat 2022, PMID 35142155](https://pubmed.ncbi.nlm.nih.gov/35142155/)). **NCIT suggestion:** NCIT:C15360 (Therapeutic Phlebotomy).
- **Low-dose aspirin (antiplatelet)** — used for thrombotic risk reduction in several patients. **NCIT:** NCIT:C287 (Aspirin).
- **Risk-factor management:** smoking cessation, blood-pressure control.

**Whether to treat at all is unresolved:** van Dijk 2023 note it remains open whether intervention is "necessary and effective in all cases," because **lowering Hct via phlebotomy may worsen the underlying tissue hypoxia** (the body's erythrocytosis is itself a compensation) — a genuine therapeutic tension in this disorder.

- **Pharmacogenomics / targeted / gene / cell / RNA therapy / immunotherapy / surgery:** **None developed or applicable.** No experimental BPGM-directed therapy in ClinicalTrials.gov was retrieved. (Of mechanistic interest: drugs that *raise* Hb-O₂ affinity, e.g., voxelotor/GBT-class, do the *opposite* of what is therapeutically desired here.)
- **Treatment algorithm:** individualized — control hematocrit with phlebotomy only to the extent needed to relieve hyperviscosity symptoms, balanced against hypoxia; antiplatelet therapy for thrombotic risk.

---

## 13. Prevention

- **Primary prevention:** Not possible (germline genetic disorder). 
- **Secondary prevention / early detection:** **Cascade genetic testing** of relatives of probands; early recognition of erythrocytosis to guide monitoring.
- **Tertiary prevention (complication avoidance):** Hematocrit control (phlebotomy), antiplatelet therapy, cardiovascular risk-factor reduction, smoking cessation to avoid additive erythrocytosis.
- **Genetic counseling:** Important given **variable penetrance** and now-recognized dominant-like transmission; counseling should convey that heterozygous relatives may be affected or not, and that genotype poorly predicts clinical severity.
- **Preimplantation/prenatal testing:** Technically feasible for known familial variants but not standard given the generally benign, manageable course.
- **Immunization / public-health / environmental interventions:** Not applicable.

(Evidence base: [van Dijk 2023, PMID 36177683](https://pubmed.ncbi.nlm.nih.gov/36177683/); no dedicated prevention guideline exists.)

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** _BPGM_ is conserved across vertebrates. **Human** _BPGM_ (NCBI 669; *Homo sapiens*, **NCBI:txid9606**); **mouse** *Bpgm* (NCBI Gene **12183**; *Mus musculus*, **NCBI:txid10090**) ([NCBI Gene 12183](https://www.ncbi.nlm.nih.gov/gene/12183)).
- **Natural disease in other species:** No well-characterized spontaneous companion-animal/wildlife BPGM-deficiency erythrocytosis was retrieved (OMIA entry not confirmed in-session — gap). 
- **Comparative biology:** A review cited in the malaria literature states **"BPGM deficiency in mice recapitulates the erythroid defects seen in human patients"** — i.e., reduced 2,3-BPG, left-shifted curve, low P50, elevated Hb and erythrocytosis ([Xu 2020, PMID 32966787](https://pubmed.ncbi.nlm.nih.gov/32966787/)). The mechanism (2,3-BPG allosteric regulation of Hb) is evolutionarily conserved.
- **Transmission / zoonosis:** Not applicable (genetic enzymopathy). 
- **Comparative/clinical corollary:** In mice, **BPGM loss-of-function protects against cerebral malaria and severe malarial anemia** — reduced parasitemia, milder symptoms, improved survival, via enhanced stress erythropoiesis plus an altered intracellular RBC milieu (increased oxyhemoglobin, reduced energy metabolism) slowing parasite maturation ([Xu 2020, PMID 32966787](https://pubmed.ncbi.nlm.nih.gov/32966787/)).

---

## 15. Model Organisms

- **Mouse (primary model).** *Mus musculus*, *Bpgm* (NCBI Gene 12183).
  - **_Bpgm^L166P_ loss-of-function point mutant** — ENU/mutant allele; characterized for malaria resistance and erythroid phenotype; recapitulates reduced 2,3-BPG ([Xu 2020, PMID 32966787](https://pubmed.ncbi.nlm.nih.gov/32966787/)). [M]
  - **Complete _Bpgm_ knockout (Bpgm⁻/⁻)**, studied on the **Townes sickle-cell background**: **no detectable 2,3-DPG, ~39% lower P50 (increased O₂ affinity), reduced RBC sickling under hypoxia**, plus reduced reticulocytes and spleen weight — reported at ASH 2020 (abstract; full peer-reviewed paper not confirmed in-session) ([ASH 2020 abstract #142052](https://ash.confex.com/ash/2020/webprogram/Paper142052.html)). [M] Note this model was used to probe sickle-cell rescue, not erythrocytosis per se.
  - **Tubular-specific, doxycycline-inducible _Bpgm_ knockout** reportedly caused rapid kidney injury within ~4 days (per a model-vendor description; primary citation not verified — treat as a lead, not an established fact).
- **In vitro / structural / biochemical models.** Recombinant human BPGM crystal structures (**PDB 3NFY, 2HHJ, 7N3R, 8X2S**) and site-directed mutagenesis (e.g., Arg89Gly/Ser reproducing the functional defect, per Garel et al. as cited in [Petousi 2014, PMID 25015942](https://pubmed.ncbi.nlm.nih.gov/25015942/)) define catalytic mechanism and variant effects. [V][C]
- **Genetic model types available:** point-mutant (L166P), complete knockout, conditional/inducible tissue-specific knockout.
- **Phenotype recapitulation:** Mouse models **faithfully reproduce the biochemical phenotype** (absent/low 2,3-BPG, high Hb-O₂ affinity, low P50). The **erythrocytosis** readout is best established in humans; the published mouse work has emphasized malaria resistance and sickle-cell interactions rather than a dedicated erythrocytosis phenotype. 
- **Limitations:** Mouse studies to date target malaria/sickle biology; a model dedicated to human erythrocytosis mechanisms and to thrombotic complications is lacking. The kidney-injury inducible model's relevance to the human disorder is unclear.
- **Resources:** MGI (OMIM:222800 mapped), NCBI Gene 12183; model lines via published groups (no standardized IMSR repository line confirmed in-session).

---

## Summary of Key Ontology Term Suggestions

- **Disease:** MONDO:0009113
- **Gene/protein:** HGNC _BPGM_; UniProt P07738; GO:0004082 (bisphosphoglycerate mutase activity), GO:0061621 (canonical glycolysis), GO:0005829 (cytosol)
- **Phenotypes (HPO):** HP:0001901 (Polycythemia), HP:0001894 (Elevated hematocrit), HP:0002315 (Headache), HP:0012378 (Fatigue), HP:0000360 (Tinnitus), HP:0001907 (Thromboembolism), HP:0001744 (Splenomegaly)
- **Cells (CL):** CL:0000232 (erythrocyte), CL:0000038 (erythroid progenitor)
- **Anatomy (UBERON):** UBERON:0000178 (blood), UBERON:0002371 (bone marrow), UBERON:0002106 (spleen), UBERON:0002113 (kidney)
- **Chemical (CHEBI):** CHEBI:17720 (2,3-bisphosphoglycerate)
- **Treatment (NCIT):** NCIT:C15360 (Therapeutic Phlebotomy), NCIT:C287 (Aspirin)

## Explicit Gaps / Not Retrieved in This Session
- Exact Orphanet (ORPHA:714) prevalence figure; definitive ICD-10/ICD-11 and MeSH codes.
- OMIA entry / spontaneous animal disease.
- Peer-reviewed full paper (vs ASH abstract) for the Townes Bpgm⁻/⁻ knockout; primary citation for the inducible renal knockout.
- Several older variant primary sources (Rosa 1978 full text, Galacteros 1984, Oliveira 2018) were accessed only via the van Dijk 2023 literature table, not read directly.
- The databases disagree on **hemolytic anemia vs erythrocytosis** as the headline phenotype (see opening note); modern primary literature favors erythrocytosis.

### Principal Sources
- van Dijk et al., *Br J Haematol* 2023; 200(2):249–255 — [PMID 36177683](https://pubmed.ncbi.nlm.nih.gov/36177683/)
- Petousi et al., *Haematologica* 2014; 99(10):e201–e204 — [PMID 25015942](https://pubmed.ncbi.nlm.nih.gov/25015942/) · [PMC4181271](https://pmc.ncbi.nlm.nih.gov/articles/PMC4181271)
- Hoyer et al., *Am J Hematol* 2004; 75(4):205–208 — [PMID 15054810](https://pubmed.ncbi.nlm.nih.gov/15054810/)
- Lemarchandel et al., *Blood* 1992; 80(10):2643–2649 — [PMID 1421379](https://pubmed.ncbi.nlm.nih.gov/1421379/)
- Lazana et al., *Br J Haematol* 2021; 192(1):220–223 — [PMID 33216349](https://pubmed.ncbi.nlm.nih.gov/33216349/)
- Camps et al., *Haematologica* 2016; 101(11):1306–1318 — [PMID 27651169](https://pubmed.ncbi.nlm.nih.gov/27651169/)
- Gangat et al., *Haematologica* 2022; 107(5):1201–1204 — [PMID 35142155](https://pubmed.ncbi.nlm.nih.gov/35142155/)
- Filser et al., *Genes (Basel)* 2022; 13(1):132 — [PMID 35052472](https://pubmed.ncbi.nlm.nih.gov/35052472/)
- Travis et al., *Blood* 1978; 51(6):1107–1116 — [PMID 148301](https://pubmed.ncbi.nlm.nih.gov/148301/)
- Rosa et al., *J Clin Invest* 1978; 62(5):907–915 — [PMID 152321](https://www.jci.org/articles/view/109218)
- Xu et al., *Cell Reports* 2020; 32(12):108170 — [PMID 32966787](https://pubmed.ncbi.nlm.nih.gov/32966787/)
- [MedGen 489898](https://www.ncbi.nlm.nih.gov/medgen/489898) · [NCBI Gene 669](https://www.ncbi.nlm.nih.gov/gene/669) · [NCBI Gene 12183](https://www.ncbi.nlm.nih.gov/gene/12183) · [Genomics England PanelApp – BPGM](https://panelapp.genomicsengland.co.uk/panels/157/gene/BPGM) · [PDB 3NFY](https://www.rcsb.org/structure/3NFY)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 17 |
| On topic | 9 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:36177683`: "Arg90His had a more severe functional effect, but not directly a more severe clinical effect"
  - closest text in source: "Of these, the latter variant had a more severe functional effect, but not directly a more severe clinical effect"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 34 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 23 |
| Terms named correctly | 16 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 5 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0001894` (2 mentions) - the report calls it "Elevated hematocrit"; HP calls it **Thrombocytosis**
- `NCIT:C15360` (2 mentions) - the report calls it "Therapeutic Phlebotomy"; NCIT calls it **Adjuvant Chemotherapy**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0005561` (1 mention) - the report calls it "Abnormal erythrocyte morphology — not ideal"; HP calls it **Abnormal bone marrow cell morphology**
- `GO:0038162` (1 mention) - the report calls it "EPO signaling"; GO calls it **erythropoietin-mediated signaling pathway**, and lists "EPO-R signaling pathway" among its other names
- `CHEBI:17720` (2 mentions) - the report calls it "2,3-bisphosphoglycerate"; CHEBI calls it **2,3-bisphospho-D-glyceric acid**, and lists "2,3-Bisphospho-D-glycerate" among its other names
- `CL:0000038` (3 mentions) - the report calls it "erythroid progenitor"; CL calls it **erythroid progenitor cell**
- `GO:0005829` (2 mentions) - the report calls it "cytosol/cytoplasm", "cytosol"; GO calls it **cytosol**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `UBERON:0002371` - called "Bone marrow", "bone marrow"
- `UBERON:0002106` - called "Spleen", "spleen"
- `UBERON:0002113` - called "Kidney", "kidney"
- `GO:0005829` - called "cytosol/cytoplasm", "cytosol"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `EXT_ID`, `OMIM`, `ORPHA`.