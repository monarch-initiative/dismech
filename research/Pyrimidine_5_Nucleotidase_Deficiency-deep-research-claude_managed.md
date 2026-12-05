---
provider: claude_managed
model: claude-opus-5-5
cached: false
start_time: '2026-12-03T16:04:43.679913'
end_time: '2026-12-03T16:30:57.410174'
duration_seconds: 1573.74
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Pyrimidine 5-Nucleotidase Deficiency
  mondo_id: MONDO:0009946
  category: Mendelian
  causal_genes: NT5C3A
  omim_id: OMIM:266120
  synonyms: P5N deficiency; UMPH1 deficiency; anemia, congenital, nonspherocytic hemolytic,
    8; anemia, hemolytic, due to UMPH1 deficiency; hemolytic anemia due to P5N deficiency;
    hemolytic anemia due to UMPH1 deficiency; pyrimidine 5-prime nucleotidase deficiency,
    hemolytic anaemia due to; pyrimidine 5-prime nucleotidase deficiency, hemolytic
    anemia due to
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    save_artifacts: true
    artifact_max_bytes: 5242880
    artifact_keep_runtime: false
    artifact_extra_extensions: []
    artifact_include_globs: []
    artifact_exclude_globs: []
    retriever_model: claude-haiku-5-5
    writer_model: claude-sonnet-5-5
    max_iterations: 5
    max_cost_usd: 10.0
    allowed_hosts: []
    max_repair_rounds: 2
    poll_interval: 15.0
    timeout: 3600
    delete_session: false
run_metadata:
  session_id: sesn_01KyF7kgHKVz5xmTcuFyKmyV
  agent_id: agent_014QKnt2c3fVQLMzhikgFBPw
  agent_version: 1
  environment_id: env_01TXnfP2yEnQ4mfZYM9Jft1X
  retriever_model: claude-haiku-5-5
  writer_model: claude-sonnet-5-5
  stop_reason: end_turn
  outcome_result: satisfied
  workflow_runs: 4
  tool_calls: 43
  outcome_iterations: 2
  grader_explanation: "An independent grader found all criteria met:\n\n- Research\
    \ report on Pyrimidine 5'-Nucleotidase Deficiency (REPORT.md + PLAN.md + citations/)\
    \ meets rubric (met): Evidence: 77 evidence files plus findings cards. The bodies\
    \ I sampled are verbatim source text: PubMed abstracts (Valentine 1974, Kanno\
    \ 2004, Chiarelli 2006, Seip 1999, Al-Jafar 2013, Dvilansky 1984), a Chinese PMC\
    \ full text (Li 2021), and verbatim database records (IMPC Solr rows, gnomAD GraphQL\
    \ JSON, HGNC JSON). The identifiers match the source_url values. The ClinVar file\
    \ is a script-tabulated summary of esummary records, which is a minor departure\
    \ from verbatim text, but it is data rather than agent prose. Traceability: I\
    \ wrote my own checker. All 75 distinct identifiers cited in the report body resolve\
    \ to an evidence file. Of 190 quotations, all were found word-for-word in the\
    \ evidence file for the cited ID. The 10 that my regex first flagged were parsing\
    \ artefacts (a parenthetical gloss placed before the bracketed ID), and I confirmed\
    \ each one by grep. Alignment: I spot-checked numbers against the sources and\
    \ all matched. Examples: median Hb 95 (28\u2013152) g/L; jaundice 46/61 and splenomegaly\
    \ 49/62; about 1/3 gallstones; 27 ClinVar sites broken down 9/6/5/4/3; pLI 0.00013\
    \ and 39.99 expected LoF; G241R as a founder allele in 5 families; Dvilansky's\
    \ 'life-long anaemia ended'; Al-Jafar's thrombosis; Seip's 'About 50 cases'; Barasa's\
    \ 'just over 100 cases'. Disagreements are stated explicitly rather than one side\
    \ being cited: splenectomy benefit vs no benefit, residual activity vs severity,\
    \ glycolytic inhibition vs Oda/Lachant's negative results, the heterozygous p.F149del\
    \ family vs recessive inheritance, case-count discrepancies, exon count (10 vs\
    \ 11), and mouse mitochondrial vs UniProt cytoplasmic localisation. Sources are\
    \ mostly primary literature and authoritative reviews or databases, and sections\
    \ draw on several sources. Structure: the report follows the 15 sections the template\
    \ requires. The template's section structure takes precedence over the rubric's\
    \ six-to-eight-section guideline. The report states its interpretation and main\
    \ findings in the introduction, gives section 6 an ordered causal chain with demonstrated/inferred\
    \ labels and branches, and includes suggested ontology terms with caveats. It\
    \ ends with an Open Questions section and a References section giving ID, full\
    \ citation and evidence file for each source. It uses many tables and bullets,\
    \ but these are acceptable for a knowledge-base template. Coverage: all 11 PLAN\
    \ sub-questions are answered. Items I sampled from findings cards all appear in\
    \ the report: Grobosky structure, Swallow Umph-1/2, Lu lupin, Ozsoylu under-ascertainment,\
    \ IMPC MCV/RDW/cataract, Aksoy His283, Li prednisone non-response, 1\u201364%\
    \ activity, and Hossain's canine purine activity. Missing items are explicitly\
    \ flagged as not reported. I found no material gaps or misattributions."
  input_tokens: 922
  output_tokens: 537386
  cache_read_input_tokens: 24055651
  web_search_requests: 19
  web_fetch_requests: 0
  list_cost_usd: 7.4
  active_seconds: 3788.283
  evidence_check:
    evidence_files: 77
    cited_identifiers: 70
    cited_without_evidence: []
    quotes_checked: 167
    quotes_anchored: 167
    unanchored_quotes: []
  repair_rounds: 1
  repair_history:
  - evidence_files: 36
    cited_identifiers: 70
    cited_without_evidence:
    - PMC:PMC2763634
    - PMC:PMC3781615
    - PMC:PMC3878480
    - PMID:10916681
    - PMID:10942414
    - PMID:11795870
    - PMID:15238149
    - PMID:15571242
    - PMID:15968458
    - PMID:16522554
    - PMID:16611302
    - PMID:16672222
    - PMID:16956825
    - PMID:1868914
    - PMID:19623099
    - PMID:23384910
    - PMID:24385739
    - PMID:24385797
    - PMID:25153905
    - PMID:27381654
    - PMID:29463777
    - PMID:3006839
    - PMID:30951028
    - PMID:34627331
    - PMID:34889365
    - PMID:4372252
    - PMID:6091951
    - PMID:6098566
    - PMID:6262006
    - PMID:6525998
    - PMID:8375297
    - PMID:8839873
    - PMID:9264395
    - PMID:965496
    quotes_checked: 167
    quotes_anchored: 75
citation_count: 76
reference_validation:
  total_references: 71
  verified: 71
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 158
  quotes_valid: 157
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:6283951
  quotes_not_checkable: 9
  relevance_assessed: 71
  on_topic: 46
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 63
  verified: 57
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 13
  labels_matching: 12
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0009946
    reported_labels:
    - MONDO
    ontology_label: hemolytic anemia due to pyrimidine 5' nucleotidase deficiency
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - GARD
  - OD260
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  claude_managed: 1
artifacts:
- filename: PLAN.md
  path: Pyrimidine_5_Nucleotidase_Deficiency-deep-research-claude_managed_artifacts/PLAN.md
  media_type: text/plain
  source: claude_managed
  data_storage_id: file_01AzaPLhYtkETuNY9xiS22bC
  description: null
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Pyrimidine 5-Nucleotidase Deficiency
- **MONDO ID:** MONDO:0009946 (if available)
- **Causal gene(s):** NT5C3A
- **OMIM:** OMIM:266120
- **Synonyms:** P5N deficiency; UMPH1 deficiency; anemia, congenital, nonspherocytic hemolytic, 8; anemia, hemolytic, due to UMPH1 deficiency; hemolytic anemia due to P5N deficiency; hemolytic anemia due to UMPH1 deficiency; pyrimidine 5-prime nucleotidase deficiency, hemolytic anaemia due to; pyrimidine 5-prime nucleotidase deficiency, hemolytic anemia due to
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Pyrimidine 5-Nucleotidase Deficiency** covering all of the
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

# Pyrimidine 5'-Nucleotidase Deficiency (MONDO:0009946; OMIM:266120; NT5C3A): a knowledge-base review

## Introduction and scope

**Interpretation.** This review covers hereditary pyrimidine 5'-nucleotidase (P5N) deficiency, MONDO:0009946 / OMIM 266120 (ORPHA:35120). It is caused by biallelic loss-of-function variants in **NT5C3A** (HGNC:17820; NCBI Gene 51251; 7p14.3). The gene encodes cytosolic 5'-nucleotidase 3A, also known as pyrimidine 5'-nucleotidase type 1 (P5N-1, PN-I, UMPH1, cN-IIIA). The other 5'-nucleotidases (NT5E, NT5C2, NT5C3B) are discussed only where they bear on this disease. *Acquired* P5N deficiency is a phenocopy of the inherited disease, caused by lead poisoning or arising in β-thalassaemia. It is covered under etiology and environment and is clearly labelled as distinct from the Mendelian disorder. The report follows the 15 sections of the research template. Where a template item does not apply to this disease, or no evidence was retrieved for it, the section says so.

**How the evidence was gathered.** Fifteen retrieval agents worked in two rounds and saved 77 sources, each as an evidence file with a findings card, in `citations/`. The sources include PubMed abstracts, PMC full texts where available, and database records (Orphanet, MONDO, NCBI Gene, HGNC, UniProt, ClinVar, gnomAD, MGI/IMPC, ZFIN, ClinicalTrials.gov). OMIM pages could not be fetched (HTTP 403). OMIM numbers are therefore taken from the MONDO, Orphanet and NCBI Gene cross-references. Citations take one of two forms. A bracketed PubMed ID (PMID followed by the number) marks a primary or review article. A bracketed `src:` followed by an evidence-file key marks a database record, which can be found as `citations/<key>.md`. Every quotation was checked by script against the evidence file of the source it cites. Ontology IDs (HP, GO, CL, UBERON, CHEBI, NCIT) are *suggested mappings* from the writers. They were not taken from the sources and should be checked before they are loaded into a knowledge base.

**Summary of findings.**
- **Disease.** P5N deficiency is an autosomal recessive, congenital, usually mild-to-moderate chronic non-spherocytic haemolytic anaemia. Its hallmarks are prominent basophilic stippling of red cells and accumulation of pyrimidine nucleotides in erythrocytes. Valentine and colleagues first described it in 1974 in four patients from three kindreds [PMID:4372252]. Reviews call it the most frequent red-cell nucleotide-metabolism cause of hereditary non-spherocytic haemolytic anaemia [PMID:16611302], and the third most common enzymopathy of this kind after G6PD and PK deficiency [PMID:16522554] (Sections 1, 3).
- **Clinical picture.** The largest pooled data set is a 2021 literature review (Li et al., Chinese-language) [PMID:34547876]. It reports a median Hb of 95 g/L, severe anaemia in about 12% of patients, jaundice in 46/61 and splenomegaly in 49/62. About one third had gallstones and hepatomegaly, and about one sixth had neonatal jaundice. The median age at diagnosis was 15 years, with a range of 3 months to 64 years. Diagnosis is often delayed. The course is chronic and stable. Reported episodic events are parvovirus B19 aplastic crisis and, in one case, extreme thrombocytosis with portomesenteric thrombosis after splenectomy (Sections 3, 8, 11).
- **Genetics.** About 20 or more NT5C3A variants have been reported: missense, nonsense, splice-site, frameshift and in-frame deletions, mostly homozygous and often in consanguineous families. The founder allele G241R has been described in Japanese families. ClinVar lists 201 NT5C3A records (36 pathogenic, 6 likely pathogenic, 79 VUS). gnomAD shows no loss-of-function constraint (pLI ≈ 0), and reported nonsense alleles are very rare. Mutant proteins show reduced catalysis, heat instability or proteasomal degradation. Residual enzyme activity and genotype correlate poorly with clinical severity (Sections 4, 9).
- **Mechanism.** Loss of P5N-1 activity leads to the accumulation of CMP/UMP-derived pyrimidine nucleotides: total nucleotides are 3–6× normal, and include CTP, UTP, CDP-choline and CDP-ethanolamine. The steps that are proposed but not demonstrated are: retention of ribosomal RNA, seen as stippling; inhibition of G6PD and the pentose-phosphate shunt; raised Mg²⁺ with a lower intracellular pH; and reduced transketolase. Some evidence contradicts glycolytic inhibition and CDP-choline toxicity. The final cause of red-cell destruction has not been established (Section 6).
- **Modifiers and environment.** Lead inhibits P5N and produces an acquired deficiency that mimics the inherited disease. Co-inherited Hb E, α-thalassaemia, G6PD deficiency and UGT1A1 (Gilbert) variants have been reported to worsen the phenotype, each in single families (Sections 2, 5).
- **Diagnosis.** No formal diagnostic criteria exist. Diagnosis rests on chronic haemolysis, basophilic stippling, reduced P5N activity or nucleotide accumulation (spectrophotometric, HPLC or UPLC-MS/MS assays, and the OD260/OD280 screen, which misses heterozygotes), and biallelic NT5C3A variants, usually found by NGS panels or exome sequencing (Section 10).
- **Treatment.** There is no disease-specific therapy and no interventional trial. Care is supportive. Results of splenectomy conflict between case reports, and the only registry entry is an observational natural-history study (NCT06092346) (Section 12). Prevention is limited to genetic counselling and avoiding lead (Section 13).
- **Other species and models.** No naturally occurring animal disease has been reported. The only mouse data are IMPC calls for an Nt5c3 knockout: increased MCV and RDW, and cataract, with no annotated anaemia or stippling. All other models are in vitro: recombinant mutant enzymes and crystal structures of the mouse enzyme (Sections 14, 15).

## 1. Disease Information

Pyrimidine 5'-nucleotidase (P5N) deficiency is an autosomal recessive red-cell enzymopathy caused by biallelic loss-of-function variants in the gene **NT5C3A** (HGNC:17820; encoding cytosolic 5'-nucleotidase 3A, also called pyrimidine 5'-nucleotidase type 1, P5N-1/UMPH1). MONDO describes it as "characterized by mild to moderate hemolytic anemia associated with basophilic stippling and the accumulation of high concentrations of pyrimidine nucleotides within the erythrocyte." [src:mondo-undated-0009946-pk5n-deficiency] Reviews call it "the most frequent abnormality of the red cell nucleotide metabolism causing hereditary non-spherocytic haemolytic anaemia" [PMID:16611302], and the third most common enzyme abnormality of this kind after G6PD and pyruvate kinase deficiency [PMID:16522554].

### Clinical overview (brief; see the clinical sections for detail)

Patients present with variable jaundice, splenomegaly, hepatomegaly and gallstones and sometimes need transfusions; rare mild developmental delay and learning difficulties are reported [src:mondo-undated-0009946-pk5n-deficiency]. "The hallmark of this enzyme deficiency is the presence of pronounced basophylic stippling in red blood cell peripheral blood smear together with accumulation of pyrimidine nucleotides within erythrocytes." [PMID:16522554] Inheritance is autosomal recessive: "only homozygous or compound heterozygous are clinically affected", and biochemical heterozygotes are haematologically normal and hard to detect [PMID:10916681]. No specific therapy was available as of 2006 [PMID:16522554].

### Identifiers

| Resource | Identifier | Notes |
|---|---|---|
| MONDO | MONDO:0009946 | label "hemolytic anemia due to pyrimidine 5' nucleotidase deficiency" [src:mondo-undated-0009946-pk5n-deficiency] |
| OMIM (phenotype) | 266120 | exact mapping in Orphanet [src:orphanet-2026-orpha35120-hemolytic-anemia] |
| OMIM (gene) | 606224 | NT5C3A [src:ncbi-gene-51251-nt5c3a] [src:hgnc-nd-hgnc-17820-nt5c3a] |
| Orphanet | ORPHA:35120 | preferred term "Hemolytic anemia due to pyrimidine 5' nucleotidase deficiency" [src:orphanet-2026-orpha35120-hemolytic-anemia] |
| ICD-10 | D55.3 | Orphanet mapping, narrower-than (validated) [src:orphanet-2026-orpha35120-hemolytic-anemia] |
| ICD-11 | 3A10.Y | Orphanet mapping, narrower-than (validated) [src:orphanet-2026-orpha35120-hemolytic-anemia] |
| MeSH | C564859 | supplementary concept [src:mondo-undated-0009946-pk5n-deficiency] |
| UMLS | C1849507 | [src:mondo-undated-0009946-pk5n-deficiency] |
| Other xrefs | MEDGEN:341470, GARD:0016635 | [src:mondo-undated-0009946-pk5n-deficiency] |
| Gene | HGNC:17820; NCBI Gene 51251; UniProt Q9H0P0 | see section 4 |

Caveat on the ICD mappings: Orphanet records both ICD codes as *narrower-than* mappings, meaning ORPHA:35120 is more specific than the ICD category (D55.3 and 3A10.Y). ICD-10/11 therefore have no code unique to this disease, and the mapping should be used as a broader-parent link, not as an equivalence [src:orphanet-2026-orpha35120-hemolytic-anemia].

### Synonyms

MONDO and Orphanet list: "anemia, congenital, nonspherocytic hemolytic, 8" (OMIM-style name; the NCBI gene alias CNSHA8 matches), uridine 5'-monophosphate hydrolase deficiency, P5N deficiency and UMPH1 deficiency [src:mondo-undated-0009946-pk5n-deficiency] [src:orphanet-2026-orpha35120-hemolytic-anemia] [src:ncbi-gene-51251-nt5c3a]. The historical label "high ATP syndromes" arose because the accumulated pyrimidine nucleotides were first mistaken for adenine phosphates [PMID:10916681]. Gene-level aliases (UMPH1, P5N-1, PN-I, cN-III, NT5C3) are in section 4.

### First description and key reviews

Valentine and colleagues reported: "A severe deficiency of a red cell pyrimidine 5'-nucleotidase was found to be associated with hereditary hemolytic anemia in four members of three kindreds." [PMID:4372252] Their patients' cells held total nucleotides 3-6 times normal, about 80% pyrimidine, and nucleotidase activity under 14% (usually under 10%) of normal [PMID:4372252]. A review of the first 25 years dates an earlier 1972 description (non-spherocytic anaemia with high red-cell ATP) and says the disease was identified in 1974 [PMID:10916681]. That review's count was about 35 unrelated families, and it stated that the causative gene mutations were still unknown [PMID:10916681]. Later reviews: Zanella et al. 2006 (20 mutations in 30 unrelated families; mechanism of red-cell destruction "still unclear") [PMID:16611302]; Chiarelli et al. 2006 (fifteen mutations) [PMID:16522554]; Chiarelli et al. 2008 [PMID:18499901]. Reported case counts differ by source and date: "about 35 unrelated families" [PMID:10916681], "just over 100 cases" worldwide [PMID:27381654], and "100余例" (over 100 cases) in a 2021 Chinese report [PMID:34547876] (translation: over 100 cases reported worldwide).

### Provenance of this information

The facts here come from aggregated disease-level resources (Orphanet, MONDO, NCBI Gene, HGNC, UniProt) and from published reviews, case reports and case series. No electronic health record (EHR) data were used.

## 2. Etiology

### Primary cause: biallelic NT5C3A loss of function

P5N deficiency is caused by inherited defects of the gene encoding pyrimidine 5'-nucleotidase type I (P5'N-1, NT5C3A). One review states that "Genetic transmission is via the autosomic recessive mode, and only homozygous or compound heterozygous are clinically affected." [PMID:10916681] The molecular evidence is human genetics plus in vitro expression. Three homozygous mutations were found in four subjects from three families (Asp98Val; a codon 177 CAA>TAA nonsense; IVS9-1 G>T, which causes loss of exon 9, 201 bp, from the cDNA), and none was present in 100 normal controls [PMID:11369620]. By 2006, "20 mutations have been identified so far in 30 unrelated families, most of them at the homozygous level." [PMID:16611302] In nine Japanese families all patients were homozygous [PMID:15238149]. Compound heterozygosity is also documented: c.773T>C (p.I258T) with the novel c.830A>G (p.D277G) in a Chinese woman [PMID:34547876]. Mechanisms demonstrated in vitro include rapid proteasomal degradation of the L142P mutant, which proteasome inhibitors reversed, and lower CMP affinity of the G241R mutant [PMID:15238149].

Two findings qualify the strict recessive, loss-of-function picture. First, two brothers carried only a heterozygous in-frame deletion, c.444_446delGTT (p.F149del). "Only residual activity of pyrimidine 5'-nucleotidase in the brothers' erythrocytes could be observed when compared with the controls, including their asymptomatic father and sister." [PMID:36434495] Only the mutated transcript was present in their reticulocyte transcriptome, and the authors speculate about "negative regulation of expression of the "normal" allele." [PMID:36434495] This is a hypothesis. Other reports find that "heterozygosity does not lead to hemolysis or anemia." [PMID:35280089] Second, residual activity does not track severity: "No correlation has been found between residual activity and degree of hemolysis." [PMID:16522554] Some patients keep high residual activity, "suggesting that P5'N-1 deficiency is compensate by other nucleotidases and/or alternative pathways in nucleotide metabolism." [PMID:16522554] A Turkish series likewise found that mutations "were not correlated with any particular phenotype." [PMID:12714505]

### Acquired P5N deficiency (phenocopy)

Lead intoxication causes an acquired deficiency: "Lead intoxication is accompanied by an acquired deficiency of erythrocyte pryimidine-specific, 5'-nucleotidase." [PMID:965496] Partial acquired deficiency is also described in beta-thalassemia trait and other haematological disorders [PMID:2552730]. See section 5 for details. Basophilic stippling is not specific to P5N deficiency; it also occurs in lead poisoning and myelodysplastic syndromes [PMID:42719883].

### Genetic risk factors

Consanguinity is a recurrent feature of reported families: six Turkish patients from four unrelated consanguineous families, none of whose changes appeared in 200 healthy Turkish chromosomes [PMID:12714505]; a 12-year-old boy with homozygous c.393-394delTA and consanguineous parents [PMID:30951028]; and a father and daughter, first cousins, both homozygous for p.R56G [PMID:25153905]. A founder allele is documented in Japan: "721C, which had been identified in five unrelated families, was a founder mutation" (G241R) [PMID:15238149]. No founder effects are reported in the retrieved literature for other populations. In gnomAD v4, NT5C3A is not LoF-intolerant (pLI 0.00013; LOEUF 0.815; 23 observed vs 39.99 expected LoF variants), and the nonsense variant p.Arg56Ter (c.166C>T) is seen in 10 exome alleles (AC 10 / AN 1,460,266), consistent with rare heterozygous carriage [src:gnomad-nd-nt5c3a-constraint-frequencies]. Resequencing of NT5C3 in 240 healthy subjects found 61 polymorphisms; the His283 variant reduced enzyme activity and protein in vitro, and four SNPs were associated with expression [PMID:19623099]. Disease effect was not tested.

### Modifier and co-inherited conditions

- **Hb E.** In a Bangladeshi family, "An individual homozygous for both these conditions has a severe hemolytic anemia, whereas family members who are homozygous for Hb E are asymptomatic and those homozygous for pyrimidine 5' nucleotidase deficiency have the mild hemolytic anemia that is characteristic of this disorder." [PMID:8839873] The proposed mechanism is "a marked decrease in the stability of Hb E in pyrimidine 5' nucleotidase-deficient red blood cells (RBCs)", probably oxidant damage to a mildly unstable variant [PMID:8839873]. The same study found that in enzyme-deficient cells in which Hb E is highly unstable, "free alpha-chains, though not beta E-chains, acoumulate on the membrane" [PMID:8839873] (the typo "acoumulate" is in the source). This rests on one family. The family's P5N-I mutation is IVS8 + 1-2delGT [PMID:15571242].
- **Alpha-thalassaemia.** Three Chinese patients with alpha-thalassaemia genotypes also had reduced P5N. Two had anaemia, splenomegaly, hyperbilirubinaemia and raised LDH, and one had none of these [PMID:23384910]. Their NT5C3A genotypes are not given in the retrieved record, so the contribution of each condition is not resolved.
- **UGT1A1/Gilbert.** In the father and daughter with p.R56G, the father, homozygous for the UGT1A TA7 allele, had more severe features, including severe intrahepatic cholestasis and grade III siderosis. The authors "believe that the homozygosity of the UGT1A polymorphism was responsible for the more severe clinical features in the father" [PMID:25153905]. This is an inference from two relatives. Both patients in a Chinese report carried UGT1A1 c.211G>A (p.G71R), and one was homozygous with Gilbert syndrome [PMID:34547876].
- **G6PD deficiency.** A 30-year-old man had profoundly reduced P5N and G6PD deficiency; the authors suggest the latter "may have contributed to increased red blood cell fragility, thereby exacerbating the hemolytic phenotype of the P5N deficiency." [PMID:42719883] In vitro, P5N-deficient cells show reduced G6PD and hexose-monophosphate-shunt activity, with drastic inhibition in the lightest red-cell fractions of the more severely affected of two patients [PMID:1868914].
- **Beta-thalassaemia.** Reduced P5N is reported in heterozygous and intermediate beta-thalassaemia [PMID:24385739]. This is acquired reduction, not a co-inherited modifier of hereditary P5N deficiency. No retrieved source describes a patient with both hereditary P5N deficiency and beta-thalassaemia.

### Environmental risk factors

Lead is the principal environmental cause of reduced P5N activity (section 5). A parvovirus B19 infection precipitated aplastic crisis in two siblings with P5N deficiency: "The cause of the aplastic crisis was an acute infection with human B19 parvovirus (B19 HPV) as proven by immunoelectron microscopy and DNA hybridization." [PMID:2549757] The infection is a trigger of crisis, not a cause of the disease.

### Protective factors

None reported in the retrieved literature.

### Gene-environment interactions

No retrieved study tested lead exposure in people with hereditary NT5C3A variants; any additive effect would be inferred, since lead inhibits P5N [PMID:1184742]. The best-supported interaction is genetic with oxidant stress: Hb E becomes unstable in enzyme-deficient cells, which the authors attribute to oxidant damage [PMID:8839873]. This rests on one family. Oxidant mechanisms are also proposed for acquired deficiency in beta-thalassaemia [PMID:2552730].

## 3. Phenotypes

**Evidence base.** Almost all phenotype data are human clinical: case reports, small family series and reviews. The only aggregate figures are from the literature review in Li 2021, a Chinese-language case report with review (two patients plus pooled earlier series) [PMID:34547876]. Its denominators vary by item (e.g. 61 or 62 patients), and it says about 100 cases had been reported worldwide: "全世界累计报道仅100余例" [PMID:34547876] (translation: "only about 100 cases have been reported worldwide in total"). Seip had earlier counted "About 50 cases have been published." [PMID:10504847] and Vives Corrons reported about 35 unrelated families after 25 years [PMID:10916681]. These counts differ by date and method.

### Phenotype table

HPO IDs are my suggested mappings, not taken from the sources. Where I am not confident of an ID, the label is given without one.

| Phenotype | Type | Suggested HPO term | Frequency | Onset / severity / progression | Citations |
|---|---|---|---|---|---|
| Chronic non-spherocytic haemolytic anaemia | Sign / lab abnormality | Hemolytic anemia (HP:0001878) | Core feature. Mild-to-moderate anaemia is the main manifestation; severe anaemia in about 12%. | Congenital, lifelong. Median Hb 95 g/L (range 28–152) in the Li 2021 pooled data. | [PMID:34547876] [PMID:16611302] |
| Reduced haemoglobin, individual cases | Lab abnormality | Anemia (HP:0001903) | Case-level: Hb 7.5 g/dL in a 12-year-old; 6.7 g/dL needing transfusion in a 21-year-old (enzyme not measured); 100 g/L in a 30-year-old with coexisting G6PD deficiency; 103 g/L and 88 g/L in the two Li 2021 patients. | Variable between patients. | [PMID:30951028] [PMID:29904619] [PMID:42719883] [PMID:34547876] |
| Reticulocytosis | Lab abnormality | Reticulocytosis (HP:0001923) | Described as a usual feature. About 8% in non-splenectomised patients (pooled). Case values: 7%; 283 ×10^9/L; 15.14%. | Chronic. | [PMID:18499901] [PMID:34547876] [PMID:30951028] [PMID:42719883] |
| Basophilic stippling of red cells | Lab abnormality (smear) | Basophilic stippling (label only; ID not given) | Hallmark. 2%–12% of red cells in the pooled data. | Present throughout. Not specific to this disease. | [PMID:16522554] [PMID:34547876] [PMID:42719883] |
| Jaundice / hyperbilirubinaemia | Sign / lab abnormality | Jaundice (HP:0000952); Hyperbilirubinemia (HP:0002904) | Jaundice 46/61 patients. Indirect bilirubin 47 µmol/L (pooled). | Chronic. Part may be Gilbert-related in some patients (see below). | [PMID:34547876] [PMID:18499901] |
| Splenomegaly | Sign | Splenomegaly (HP:0001744) | 49/62 patients. | Can be massive. | [PMID:34547876] [PMID:24287477] |
| Hepatomegaly | Sign | Hepatomegaly (HP:0002240) | About one-third. | Chronic. | [PMID:34547876] |
| Gallstones | Sign / symptom | Cholelithiasis (HP:0001081) | About one-third in the pooled data. | Documented in a 15-year-old (stones found on ultrasound 8 months before presentation). Both members of a father–daughter pair developed stones. | [PMID:34547876] [PMID:25153905] |
| Neonatal jaundice | Sign | Neonatal jaundice (label only; ID not given) | About one-sixth. | Neonatal. | [PMID:34547876] |
| Iron overload | Lab abnormality / sign | Abnormality of iron homeostasis (HP:0011031) | Case-level only. Grade III siderosis in one father with p.R56G. Authors of another case plan 3-yearly follow-up for "potential" overload. | Frequency not available. | [PMID:25153905] [PMID:42719883] |
| Renal iron and haemoglobin loss | Lab abnormality | Not mapped | Single sibling pair (Norway). Iron in proximal tubular cells on kidney biopsy. | Stable over 10 years. | [PMID:10504847] |
| Raised LDH | Lab abnormality | Elevated serum LDH (label only; ID not given) | Case-level: 678 IU/L; 1064 IU/L. Two of three α-thalassaemia patients with P5N deficiency had raised LDH. | — | [PMID:30951028] [PMID:42719883] [PMID:23384910] |
| Macrocytosis | Lab abnormality | Macrocytic anemia (HP:0001972) | Case-level only: MCV 101 fL; macrocytic anaemia in a 65-year-old. Another patient had MCV 93 fL, so it is not universal. | — | [PMID:42719883] [PMID:39967523] [PMID:30951028] |
| Raised red-cell glutathione (GSH) | Lab abnormality | Not mapped | Present in the first described patients and in a Japanese family study. | Mechanism unknown. | [PMID:4372252] [PMID:6254920] |
| Accumulated red-cell pyrimidine nucleotides | Lab abnormality | Not mapped | Defining. Total nucleotides 3–6 times normal, about 80% pyrimidine. | — | [PMID:4372252] |
| Aplastic crisis (parvovirus B19) | Episodic complication | Pancytopenia (HP:0001876) | Two siblings in one report. | Febrile illness with pancytopenia. | [PMID:2549757] |
| Post-splenectomy thrombocytosis and thrombosis | Complication | Thrombocytosis (HP:0001894); Abnormal thrombosis (HP:0001977) | One case report. | After splenectomy for a traumatised massive spleen. | [PMID:24287477] |
| Developmental delay / learning difficulty | Neurodevelopmental feature; disease-level report only | Global developmental delay (HP:0001263), not asserted | Rare (no case-level counts retrieved). MONDO and Orphanet: "Rare cases of mild development delay and learning difficulties are reported." No primary case report in the retrieved set describes it in detail. | Described as mild; onset not stated. | [src:mondo-undated-0009946-pk5n-deficiency] [src:orphanet-2026-orpha35120-hemolytic-anemia] |
| Malformation | Sign | Not mapped | Single adult case. | Adult case with chronic pancytopenic evolution and dyserythropoiesis. | [PMID:26489818] |

### Notes on individual features

**Haemolytic anaemia.** Reviews describe "mild-to-moderate haemolytic anaemia associated with the accumulation of high concentrations of pyrimidine nucleotides within the erythrocyte" [PMID:16611302]. The pooled Li 2021 data give a median Hb of 95 g/L (range 28–152) and severe anaemia in about 12%: "该病主要临床表现为轻、中度贫血，重度贫血约占12％" [PMID:34547876] (translation: "the main clinical manifestation is mild to moderate anaemia, with severe anaemia accounting for about 12%"). Severity also varies between families. McMahon described one family as moderately severe and another as "well compensated" and concluded the disorder is "a heterogeneous disorder, both clinically and biochemically" [PMID:6262006].

**Basophilic stippling.** "The hallmark of this enzyme deficiency is the presence of pronounced basophylic stippling in red blood cell peripheral blood smear together with accumulation of pyrimidine nucleotides within erythrocytes." [PMID:16522554] Valentine proposed that it results from retarded ribosomal RNA degradation [PMID:4372252]. Contrary point: stippling is not specific, since it "may also be seen in conditions such as lead poisoning or myelodysplastic syndromes" [PMID:42719883]. The Köker patient's smear also showed schistocytes, elliptocytes, stomatocytes and spherocytes, so the picture can be confusing [PMID:30951028].

**Hyperbilirubinaemia and Gilbert syndrome.** In the 15-year-old Li 2021 patient, bilirubin may be partly Gilbert-related. She was homozygous for UGT1A1 c.211G>A with Gilbert syndrome: "例1为纯合子，合并Gilbert综合征" [PMID:34547876] (translation: "case 1 was homozygous, with concomitant Gilbert syndrome"). Her total bilirubin was 86.78 µmol/L [PMID:34547876]. In a father–daughter pair with p.R56G, the authors attribute the father's more severe features (cholestasis, fibrosis, grade III siderosis) to homozygosity for a UGT1A promoter polymorphism. This is the authors' inference from two patients [PMID:25153905].

**Iron overload and kidney.** Iron loading is reported only in case-level data. The Norwegian siblings had "increased excretion of iron and hemoglobin in the urine" and kidney-biopsy iron deposits in proximal tubular cells, with no progression over ten years [PMID:10504847].

**Elevated GSH.** Valentine described "marked increases above normal in red cell basophilic stippling, total nucleotides, and GSH" and said the "mechanism responsible for increased red cell GSH is unknown" [PMID:4372252].

**Malformation.** Altounian reported one adult with P5'N-1 deficiency "associated to a polymalformative syndrome", with chronic pancytopenic evolution and dyserythropoiesis [PMID:26489818]. Only the abstract was available, which does not name the malformations. A causal link to NT5C3A cannot be judged, and no other malformation reports were found in the retrieved sources.

**Developmental delay.** The feature is reported by disease-level resources as rare and mild. The MONDO record and the Orphanet record (ORPHA:35120) share a definition that says "Rare cases of mild development delay and learning difficulties are reported." [src:mondo-undated-0009946-pk5n-deficiency] [src:orphanet-2026-orpha35120-hemolytic-anemia] The UniProt disease note likewise says the condition is "possibly associated with learning difficulties" [src:uniprot-nd-q9h0p0-nt5c3a]. Frequency is therefore rare (no case-level counts retrieved). No primary case report in the retrieved set describes developmental delay or learning difficulty in detail: none of the case reports provided here describes intellectual or neurological findings, and the Altounian abstract gives none (full text not checked) [PMID:26489818]. These resources do not give the number of patients, the age at assessment or the underlying cases, so the HPO mapping is left unasserted.

**Co-inherited conditions that change the phenotype.** Homozygosity for both Hb E and P5N deficiency gave severe haemolytic anaemia, whereas Hb E homozygotes were asymptomatic and P5N homozygotes mildly affected [PMID:8839873]. Coexisting G6PD deficiency "may have contributed to increased red blood cell fragility, thereby exacerbating the hemolytic phenotype" [PMID:42719883]. Of three α-thalassaemia patients with P5N deficiency, two had anaemia, splenomegaly, hyperbilirubinaemia and raised LDH and the third had none [PMID:23384910]. Heterozygous carriers are haematologically normal [PMID:10916681].

**Diagnostic caveat.** The 21-year-old case with hepatosplenomegaly and transfusion-requiring anaemia had no enzyme assay: "Due to the lack of appropriate laboratory facilities, the enzyme levels were not tested". Her P5N deficiency is therefore unconfirmed [PMID:29904619].

### Onset, severity, progression

Disease is congenital but often recognised late. Median age at diagnosis was 15 years (range 3 months to 64 years), and diagnosis is "often delayed": "诊断亦常延误" [PMID:34547876] (translation: "diagnosis is also often delayed"). See section 8. Severity runs from well-compensated to transfusion-requiring. Residual enzyme activity does not predict it: "No correlation has been found between residual activity and degree of hemolysis." [PMID:16522554] Some patients have high residual activity, suggesting compensation by other nucleotidases or pathways [PMID:16522554]. Pooled red-cell activity was often 1%–64% [PMID:34547876]. The Turkish series likewise found mutations "not correlated with any particular phenotype" [PMID:12714505]. Progression appears stable. Seip's siblings showed no progression over ten years [PMID:10504847]. Whether splenectomy helps is disputed. McMahon and Dvilansky reported benefit [PMID:6262006] [PMID:6098566]. Pekrun stated "splenectomy is ineffective against the anaemia" [PMID:8375297]. Splenectomy has risks (see section 11).

### Quality of life

No QoL instrument data (e.g. SF-36, PedsQL) were found in the retrieved literature. Only indirect indicators exist, such as transfusion, gallstone surgery in one patient and delayed diagnosis. Effects on work, growth or pregnancy are not reported in the retrieved sources, and effects on schooling are mentioned only through the disease-level note on rare learning difficulties (see Developmental delay).

## 4. Genetic/Molecular Information

### Gene

The causal gene is **NT5C3A** (5'-nucleotidase, cytosolic IIIA; HGNC:17820; previous symbol NT5C3). Identifiers and locus:

| Item | Value |
|---|---|
| NCBI Gene ID | 51251 [src:ncbi-gene-51251-nt5c3a] |
| Ensembl | ENSG00000122643 [src:hgnc-nd-hgnc-17820-nt5c3a] |
| OMIM gene | 606224 [src:hgnc-nd-hgnc-17820-nt5c3a] |
| Cytogenetic location | 7p14.3 [src:ncbi-gene-51251-nt5c3a] [src:hgnc-nd-hgnc-17820-nt5c3a] |
| Transcripts | MANE Select NM_001002010.5; RefSeq NM_016489 [src:hgnc-nd-hgnc-17820-nt5c3a] |
| Aliases | CNSHA8, NT5C3, P5'N-1, P5N-1, PN-I, POMP, PSN1, UMPH, UMPH1, cN-III, hUMP1, p36 [src:ncbi-gene-51251-nt5c3a] |

Exon number differs by report. Marinaki et al. wrote that the gene "consists of 10 exons with alternative splicing of exon 2, and produces proteins 286 and 297 amino acids long" [PMID:11369620]. Kanno et al. later identified an additional alternatively spliced reticulocyte mRNA form with an 87-bp insert and stated: "consequently, the P5N-I gene encodes 11 exons, which span approximately 48 kb" [PMID:15238149]. UniProt notes that isoforms 1, 3 and 4 are expressed in reticulocytes, and isoform 2 is also found in the endoplasmic reticulum [src:uniprot-nd-q9h0p0-nt5c3a]. Marinaki et al. reported that "The DNA analysis was complicated by P5'N-1 pseudogenes found on chromosomes 4 and 7." [PMID:11369620] Pseudogene names and exact coordinates are not reported in the retrieved literature. Variant numbering varies between papers (e.g. D87V in [PMID:15604219], Asp98Val in [PMID:11369620]), so I have not assumed any two entries are the same variant.

### Protein

UniProt Q9H0P0 (5NT3A_HUMAN) lists a monomeric cytoplasmic nucleotidase with activity toward CMP and m(7)GMP; "CMP seems to be the preferred substrate" [src:uniprot-nd-q9h0p0-nt5c3a]. Reported KM is 66 uM for CMP and 15 uM for m(7)GMP [src:uniprot-nd-q9h0p0-nt5c3a]. Recombinant wild-type enzyme "is a relatively stable protein and has essentially identical catalytic efficiency toward cytidine monophosphate (CMP) and uridine monophosphate (UMP)" [PMID:15604219]. The first description found that the enzyme "does not utilize purine 5'-ribonucleotides or beta-glycerophosphate as substrates" [PMID:4372252]. In vitro, the enzyme also has phosphotransferase activity between pyrimidine nucleoside monophosphates and nucleosides [PMID:15968458].

| Feature | Suggested term |
|---|---|
| Molecular function | 5'-nucleotidase activity (GO:0008253; IDA annotation in UniProt [src:uniprot-nd-q9h0p0-nt5c3a]) |
| Location | cytosol (GO:0005829); endoplasmic reticulum (GO:0005783) |
| Cell type | erythrocyte (CL:0000232); reticulocyte (CL:0000558) |

### Reported pathogenic variants (human, mostly homozygous)

All entries are germline variants from patient studies. Rows from in vitro work state when the effect was tested with recombinant enzyme.

| Variant (as reported) | Type | Zygosity | Population | Functional effect | Source |
|---|---|---|---|---|---|
| p.Asp98Val (GAT>GTT, linked to silent change at codon 92) | missense | homozygous | not stated in source | not tested | [PMID:11369620] |
| Gln177Ter (CAA>TAA) | nonsense | homozygous | not stated in source | not tested | [PMID:11369620] |
| IVS9-1G>T | splice | homozygous | not stated in source | loss of exon 9 (201 bp) from cDNA | [PMID:11369620] |
| 743-744insGG (exon 9) | frameshift | homozygous (4 patients, 2 families) | Turkish | premature termination 23 bp downstream | [PMID:12714505] |
| 543T>G, Tyr181Stop | nonsense | homozygous | Turkish | not tested | [PMID:12714505] |
| 384-385insA (exon 7) | frameshift | homozygous | Turkish | stop signal at nearby codon | [PMID:12714505] |
| c.393-394delTA | frameshift | homozygous | Turkish (consanguineous) | not tested | [PMID:30951028] |
| 425C (L142P) | missense | homozygous | Japanese | degraded faster than wild type; proteasome inhibitors restored stability | [PMID:15238149] |
| 721C (G241R) | missense | homozygous | Japanese | lower CMP affinity; founder mutation in 5 unrelated families | [PMID:15238149] |
| 339C splice; 251-insA-252; del 192-200 (9 bp) | splice; frameshift; in-frame deletion | homozygous | Japanese | not individually tested in cards | [PMID:15238149] |
| c.187T>C (C63R), c.469G>C (G157R), c.740T>C (I247T) | missense | not stated in source | not stated in source | catalytic efficiency reduced (UMP up to >200-fold); G157R heat unstable | [PMID:18499901] |
| D87V, L131P, N179S, G230R | missense | L131P and G230R patients homozygous | not stated | impaired catalysis and/or reduced thermostability | [PMID:15604219] |
| c.396-397delAG (intron 7/exon 8 junction) | splice-site deletion | not stated in source | Italian | not tested in source | [PMID:16956825] |
| c.427-429delCAA (p.Gln143del) | in-frame deletion | not stated in source | Italian | kinetics near normal; very heat unstable | [PMID:16956825] |
| IVS8+1-2delGT | splice | not stated in source | family with Hb E | not tested | [PMID:15571242] |
| p.R56G | missense | homozygous (father, daughter) | Campinas family (father and daughter, first cousins) | associated with enzyme deficiency | [PMID:25153905] |
| c.693+1G>A | splice donor | homozygous | 65-year-old woman with SLE | ACMG "possibly pathogenic" | [PMID:39967523] |
| c.773T>C (p.I258T) + c.830A>G (p.D277G) | missense | compound heterozygous | Chinese | D277G novel | [PMID:34547876] |
| c.252+1G>A | splice | homozygous | Chinese | novel; authors infer partial loss of function | [PMID:34547876] |
| c.444_446delGTT (p.F149del) | in-frame deletion | **heterozygous**, two brothers | not stated in source | only mutated transcript in reticulocytes; no protein on Western blot | [PMID:36434495] |

Kirschner et al. described a novel homozygous nonsense mutation in a Turkish family but the retrieved abstract does not give its nomenclature, and "functional tests have not been performed" [PMID:35280089]. Marinaki et al. found none of their three mutations in 100 normal controls [PMID:11369620]; Balta et al. found none of theirs in 200 control chromosomes [PMID:12714505]. Cumulative counts: 14 mutations [PMID:15604219], 15 [PMID:16522554], 20 in 30 families [PMID:16611302]. Li et al. cite 27 sites in ClinVar (9 missense, 6 deletion, 5 splice, 4 insertion, 3 nonsense) [PMID:34547876].

### Database classifications and population frequency

ClinVar (NT5C3A[gene] search) holds 201 records: 154 single nucleotide variants, 17 deletions, 6 duplications and 20 copy-number records. Germline classifications: "Pathogenic: 36", 6 Likely pathogenic, 1 Pathogenic/Likely pathogenic, 79 Uncertain significance, 28 Likely benign, 29 Benign, 3 Benign/Likely benign and 3 conflicting; only 26 records have multiple submitters without conflict [src:clinvar-nd-nt5c3a-variant-summary]. Examples: c.166C>T (p.Arg56Ter), c.440G>A (p.Trp147Ter), c.718G>T (p.Glu240Ter), c.579del (p.Val194fs), c.499_502del (p.Glu167fs) are Pathogenic, and c.693+1G>A is Likely pathogenic (single submitter). Several large pathogenic copy-number records span multi-gene 7p14.3 regions rather than NT5C3A alone [src:clinvar-nd-nt5c3a-variant-summary]. The Li 2021 variants c.252+1G>A, c.830A>G and c.773T>C were not among the retrieved ClinVar records [src:clinvar-nd-nt5c3a-variant-summary]. This sits uneasily with Li's statement that its 27 ClinVar sites include 5 splice variants [PMID:34547876]; the sources were retrieved at different times.

gnomAD v4: NT5C3A is not loss-of-function intolerant (pLI 0.00013; LOEUF 0.815; 23 observed vs 39.99 expected LoF variants, oe_lof 0.575, 90% CI 0.414-0.815; oe_mis 0.81, mis_z 1.59) [src:gnomad-nd-nt5c3a-constraint-frequencies]. This is expected for a recessive disorder, where heterozygous carriers are healthy. Pathogenic alleles are present at low frequency: p.Arg56Ter 10 exome alleles (AC 10 / AN 1460266; AF 6.85e-06), p.Trp147Ter AC 3, p.Glu240Ter 2 exome and 1 genome alleles, and c.693+1G>A AC 2 [src:gnomad-nd-nt5c3a-constraint-frequencies]. c.773T>C and c.830A>G were not in the returned gnomAD list [src:gnomad-nd-nt5c3a-constraint-frequencies].

### Germline origin, chromosomal and epigenetic information

All variants above are inherited germline variants (parents of the Turkish families were heterozygous [PMID:12714505]). A somatic disease role is Not reported in the retrieved literature. Epigenetic information (methylation, imprinting) is Not reported in the retrieved literature. No disease-associated chromosomal abnormality is reported in the literature retrieved; ClinVar contains large 7p copy-number records, but the retrieved sources give no phenotype link to P5N deficiency [src:clinvar-nd-nt5c3a-variant-summary].

### Functional consequences

The mechanism is loss of function through several routes. (1) Reduced catalysis: in three missense mutants, catalytic efficiency fell "especially towards UMP (up to more than 200 times), owing to the increased Km values (approximately, 10-25 times higher)" [PMID:18499901]. (2) Thermal instability: the G157R enzyme "lost half of its activity after about 23 min of incubation at 37 degrees C" [PMID:18499901]; Q143del was "very heat unstable even at physiological temperatures" [PMID:16956825]. (3) Degradation: L142P "was significantly faster than a wild-type control, and proteasome inhibitors restored the stability of L142P" [PMID:15238149]. (4) Abnormal splicing, e.g. loss of exon 9 [PMID:11369620]. (5) Absent protein: the heterozygous F149del brothers had no detectable 5'-nucleotidase protein, and the authors hypothesise "negative regulation of expression of the "normal" allele" [PMID:36434495]. That unexpected heterozygous case disagrees with the usual recessive model. Biochemically, patient red cells accumulate pyrimidine nucleotides (purine/pyrimidine ratio 1.07, normal 1.4 to 2.98, in one patient [PMID:30951028]).

### Genotype-phenotype correlation

The evidence is mixed. Balta et al.: "These mutations were not correlated with any particular phenotype." [PMID:12714505] Chiarelli et al. 2006: "No correlation has been found between residual activity and degree of hemolysis." [PMID:16522554] Patients homozygous for L131P or G230R had only moderately altered red-cell enzyme activity, and the authors conclude "nucleotidase activity may not be considered a prognostic indicator in patients affected by the enzymopathy" [PMID:15604219]. High residual activity may reflect compensation by other nucleotidases [PMID:16522554]. In contrast, Zanella et al. say that comparing recombinant mutants with wild type may "help to correlate genotype to clinical phenotype" [PMID:16611302]. In Li's literature review, red-cell P5'N-1 activity was often reduced to 1%-64% of normal [PMID:34547876]. No allele-specific severity rule can be drawn from the retrieved cards.

### Common polymorphisms

Aksoy et al. resequenced NT5C3 in 240 samples (60 each Caucasian-, African-, Han Chinese- and Mexican-American) and "identified 61 NT5C3 polymorphisms, 48 of which were novel" [PMID:19623099]. The His283 variant (G847C, Asp283His) showed decreased enzyme activity and protein, with unchanged Km for CMP, AraCMP and GemMP; four SNPs were associated with NT5C3 expression, two altering DNA-protein binding [PMID:19623099]. No link to P5N deficiency is shown in the card.

### Modifier genes (see section 2)

Co-inherited variants modify expression. In a Campinas father and daughter with homozygous p.R56G, the father (homozygous UGT1A promoter TA7) was more severely affected; the authors "believe that the homozygosity of the UGT1A polymorphism was responsible for the more severe clinical features in the father", an inference from two patients [PMID:25153905]. Both Li 2021 patients carried UGT1A1 c.211G>A (p.G71R) [PMID:34547876]. In a family with Hb E, "the severe phenotype results from the interaction between two genetic diseases" [PMID:15571242]. Proteomics in P5N-deficient patients found reduced transketolase: "P5N deficiency was correlated with reduced transketolase levels" [PMID:27381654].

## 5. Environmental Information

Environmental factors act on P5N deficiency mainly by lowering enzyme activity in people who are otherwise genetically normal (acquired deficiency). The one infectious trigger on record is parvovirus B19.

### Lead exposure

**In vitro and occupational evidence.** Lead inhibits the enzyme directly: "significant inhibition of pyrimidine 5'-nucleotidase occurred in the presence of lead at concentrations that had minimal effects on many other erythrocyte enzymes assayed simultaneously." [PMID:1184742] The same report found that "subjects with chronic lead intoxication secondary to industrial exposure exhibited substantial and consistent impairment of erythrocyte pyrimidine-5'-nucleotidase activity." [PMID:1184742] The authors proposed that lead-induced deficiency in maturing erythroid cells "could, if sufficiently severe, result in induction of basophilic stippling and premature erythrocyte hemolysis" [PMID:1184742]. The abstract gives no subject numbers, lead concentrations or blood lead levels. Exposure doses and per-subject enzyme values are Not reported in the retrieved literature.

**Single-patient clinical evidence.** In one lead-intoxicated patient, "Nucleotidase activity was about 25% that in normal erythrocytes and 15% or less of that expected in comparable reticulocyte-rich blood." [PMID:965496] "12% of erythrocyte nucloetides in the blood of a patient with lead intoxication contained cytidine." [PMID:965496] Pyrimidine nucleotides are virtually absent from normal erythrocytes, so this accumulation mirrors the hereditary disorder. The authors note that activity may have been much lower in subsets of cells. They conclude that "lead-induced deficiency when sufficiently severe gives rise to findings similar to the hereditary disorder." [PMID:965496] This rests on one patient plus the occupational group above, so the dose-response relationship is not defined. The evidence is human clinical and in vitro. No animal model is on the cards.

**Practical consequence.** Lead poisoning is a phenocopy: haemolysis with basophilic stippling occurs in both. The 2026 case report cites lead poisoning and myelodysplastic syndromes as other settings for stippling, which "is not specific to P5N deficiency" [PMID:42719883]. A Chinese review lists lead poisoning among conditions to exclude before diagnosing hereditary P5'N deficiency [PMID:34547876]. See the diagnostics section for testing.

### Acquired deficiency in beta-thalassaemia

"Pyrimidine 5'-nucleotidase (P5'N) partial deficiency has been described in several hematological disorders and also in the beta-thalassemic trait." [PMID:2552730] In beta-thalassaemia homozygotes and heterozygotes, separated on a density gradient, "activity in lighter cells was similar to controls and less than 50% in denser cells." [PMID:2552730] The proposed mechanism is oxidative: "The most probable mechanism for this faster inactivation involves enzyme -SH groups modification by oxidation and reaction with monofunctional aldehydes produced by membrane lipid peroxidation." [PMID:2552730] In vitro thiol challenge supports this. "HNE is the most powerful among the enzyme inhibitors tested", and P5'N was more sensitive than pyruvate kinase (PK) and adenylate kinase (AK) to -SH damage [PMID:2552730]. This is human red-cell data plus in vitro work, so the mechanism is proposed rather than proven in vivo. A later case report notes "several reports in the literature concerning reduced P5N reactivity in patients with intermediate and heterozygous β-thalassemia" [PMID:24385739].

### Infectious agents

Two siblings with chronic haemolytic anaemia from P5N deficiency "presented within a few days of each other with a febrile illness and pancytopenia." [PMID:2549757] The cause was "an acute infection with human B19 parvovirus (B19 HPV) as proven by immunoelectron microscopy and DNA hybridization." [PMID:2549757] The authors describe this as the first report linking B19-related aplastic crisis with P5N deficiency [PMID:2549757]. B19 therefore triggers transient marrow failure in an already haemolytic patient. It does not cause the deficiency. Evidence is a single sibling pair. Other infections: Not reported in the retrieved literature.

### Lifestyle and other exposures

No lifestyle, dietary, drug or occupational factors specific to hereditary P5N deficiency are reported in the retrieved literature, apart from lead. Seasonal, geographic or socioeconomic exposures: Not reported.

### Suggested ontology terms

| Entity | Suggested term | Note |
|---|---|---|
| Lead | CHEBI:25016 lead atom | Suggested mapping from my own knowledge; verify before use |
| Cell affected | CL:0000232 erythrocyte | Suggested mapping |
| Tissue of erythropoiesis | UBERON:0002371 bone marrow | Suggested mapping, relevant to aplastic crisis |

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

1. **Initiating lesion.** Biallelic loss-of-function or missense variants in *NT5C3A* (most reported at the homozygous level: "20 mutations have been identified so far in 30 unrelated families, most of them at the homozygous level." [PMID:16611302]) lead to a P5N-1 protein that is catalytically impaired, heat-unstable or degraded. *Branch (acquired route):* lead inhibits the same enzyme, with similar downstream effects (step 1b). *Demonstrated* in vitro with recombinant mutants and in patient cells.
   - 1b. Lead intoxication results in acquired enzyme deficiency: "Lead intoxication is accompanied by an acquired deficiency of erythrocyte pryimidine-specific, 5'-nucleotidase." [PMID:965496]
2. Loss of P5N-1 activity leads to failure to dephosphorylate pyrimidine 5'-monophosphates (CMP, UMP), which results in their accumulation. *Demonstrated* in patient erythrocytes (human clinical). The source of the nucleotides (rRNA degradation products) is *inferred*.
3. Nucleotide accumulation then branches (all arms below are partly *inferred*):
   - 3a. Excess pyrimidine nucleotides are postulated to lead to retarded ribosomal RNA degradation in maturing reticulocytes; persistent RNA/ribosomes result in basophilic stippling (*postulated*, not directly shown).
   - 3b. Raised CTP/UTP inhibit G6PD, which leads to decreased pentose phosphate pathway (PPP) flux in young red cells (*demonstrated in vitro and in patient cells*), which is proposed to result in oxidant vulnerability (*inferred*; GSH is actually raised).
   - 3c. CTP/UTP inhibit phosphofructokinase and pyruvate kinase in vitro, but no conclusive glycolytic block is found in patient cells (*weak/contrary*).
   - 3d. CDP-choline and CDP-ethanolamine accumulate, but have no demonstrated inhibitory effect on glycolysis/PPP (*contrary*).
   - 3e. Excess negatively charged nucleotides lead to increased cell Mg2+ and a lower intracellular pH (*demonstrated* by 31P NMR in one patient), proposed to alter oxygen affinity and glycolytic intermediates (*suggested only*).
4. These changes lead to premature red-cell destruction. The mechanism is *not established*: "The precise mechanisms leading to the destruction of P5'N deficient red cells are still unclear." [PMID:16611302] Extravascular hemolysis is indicated clinically (urinary iron and haemoglobin) [PMID:10504847]; splenic sequestration is *inferred*.
5. Premature destruction results in chronic hemolytic anemia with reticulocytosis and hyperbilirubinemia: "The disease is usually characterized by mild-to-moderate hemolytic anemia, reticulocytosis and hyperbilirubinemia." [PMID:18499901] These downstream manifestations are documented clinically in the pooled Li 2021 literature review: "黄疸和脾肿大也较常见（分别为46/61、49/62）" (translation: jaundice and splenomegaly are also common, 46/61 and 49/62 patients), and about one third had cholelithiasis [PMID:34547876]. The mechanistic links are *inferred*: the route from nucleotide accumulation to splenic removal (and so to splenomegaly) is not demonstrated (step 4), and gallstones following from chronic haemolysis (bilirubin load) is inferred, not demonstrated in P5N studies. Contrary point: part of the hyperbilirubinaemia in one Li 2021 patient may be Gilbert-related [PMID:34547876].

### 6.2 Molecular pathways

**Pyrimidine nucleotide catabolism / RNA turnover.** P5N-1 is "specific for pyrimidine nucleoside monophosphates" [PMID:11795870]; the first-description paper reported that the enzyme "does not utilize purine 5'-ribonucleotides or beta-glycerophosphate as substrates." [PMID:4372252] UniProt gives CMP as preferred substrate ("CMP seems to be the preferred substrate" [src:uniprot-nd-q9h0p0-nt5c3a]). Recombinant wild-type has "essentially identical catalytic efficiency toward cytidine monophosphate (CMP) and uridine monophosphate (UMP)" [PMID:15604219]. The original proposal for stippling: "It is postulated that the prominent basophilic stippling results from retarded ribosomal RNA degradation secondary to accumulation of degradation products, namely pyrimidine 5'-ribonucleotides." [PMID:4372252] Patient hemolysates "exhibited undiminished capacity to dephosphorylate AMP over a broad range of pH, indicating that PyrNase was not directly involved." [PMID:3006839].

**Pentose phosphate pathway.** In two patients, "The pentose phosphate shunt activity of the patients' red cells as measured by the release of 14CO2 from 14C-1-glucose was decreased compared to high reticulocyte controls." [PMID:6289944] In control hemolysates, "Glucose-6-phosphate dehydrogenase (G6PD) activity in hemolysates from control erythrocytes was inhibited 43% by 5.5 mM cytidine 5'-triphosphate (CTP) and 50% by 5.5 mM in uridine 5'-triphosphate (UTP) at pH 7.1." [PMID:6289944] CTP was competitive for G6P (Ki 1.7 mM) and noncompetitive for NADP+ (Ki 7.8 mM); glutathione peroxidase, glutathione reductase and 6-phosphogluconate dehydrogenase were unaffected [PMID:6289944]. Patients also showed raised reduced GSH, increased incubated Heinz body formation, a positive ascorbate cyanide test and lower pH [PMID:6289944]. A second study of two patients found reduced G6PD and stimulated HMS activity in whole cells, and "A drastic inhibition of stimulated HMS activity was already present in the lightest red-cell fractions from patient 1, who presented a more severe haemolytic anaemia." [PMID:1868914] A Hb E family report attributes hemolysis to pyrimidine excess plus "inhibition of the hexose monophosphate shunt activity in young erythrocytes" [PMID:8839873]; there, oxidant damage destabilised Hb E in P5N-deficient cells and double homozygosity gave severe anemia [PMID:8839873]. In the enzyme-deficient cells in which Hb E was highly unstable (human family study), "free alpha-chains, though not beta E-chains, acoumulate on the membrane" [PMID:8839873] (the typo "acoumulate" is in the source). The mechanism of raised GSH is unexplained: "The mechanism responsible for increased red cell GSH is unknown." [PMID:4372252]

**Glycolysis.** Oda 1984 (in vitro enzyme kinetics plus one patient): "CTP and UTP inhibited fructose-6-phosphate competitively for phosphofructokinase and phosphoenolpyruvate competitively for pyruvate kinase." [PMID:6091951] But "the Ki of the pyrimidine nucleotide and Km of the glycolytic substrate were above their intraerythrocytic concentrations" [PMID:6091951], and "Conclusive evidence for a metabolic block was not found." [PMID:6091951]

**CDP-choline / Kennedy pathway.** Patient cells hold large CDP-choline pools; CDP-choline and CDP-ethanolamine were identified by NMR and mass spectrometry, "accounting for 55% of the total red cell pyrimidine nucleotides in this disorder." [PMID:6320931] Swanson et al. proposed these may relate to hemolysis (untested) [PMID:6320931].

### 6.3 Protein dysfunction

P5N-1 is a 36-kDa monomer ("SUBUNIT: Monomer." [src:uniprot-nd-q9h0p0-nt5c3a]); its activity "is dependent on Mg(2+), while it is inactivated by heavy metals and by thiol-reactive reagents." [PMID:11795870] Mouse P5N-1 (92% identical to human) crystallised at 2.35 Å: "The structure revealed that P5N-1 adopts a fold similar to enzymes of the haloacid dehydrogenase superfamily." [PMID:16672222] Lead explains acquired inhibition: "Pb(II) binds within the active site in a way that compromises function of the cationic cavity" [PMID:16672222] (structural, mouse protein). Patient missense mutants: "All investigated mutant proteins display impaired catalytic properties and/or reduced thermostability" (D87V, L131P, N179S, G230R) [PMID:15604219]; for C63R, G157R and I247T efficiency fell "up to more than 200 times" for UMP and "The G157R enzyme was severely heat unstable and lost half of its activity after about 23 min of incubation at 37 degrees C." [PMID:18499901] L142P was degraded faster by proteasome, rescued by inhibitors [PMID:15238149]; G241R lowered CMP affinity [PMID:15238149]. *Not* all variants are thermolabile: Japanese cases with low activity showed "normal thermostability" [PMID:6254920].

**Residual activity vs severity (disagreement).** Chiarelli 2005 reported that red-cell activity in L131P/G230R homozygotes "exhibits moderate alterations" and concluded activity "may not be considered a prognostic indicator" [PMID:15604219]. Valentine 1974 found activity usually below 10% of normal [PMID:4372252]; Ishida 1980 reported 4.8% and 9.7% in two cases [PMID:6254920].

### 6.4 Metabolic changes

"Total nucleotides in patient cells were present in amounts 3-6 times greater than normal, and approximately 80% contained pyrimidine." [PMID:4372252] NTP 31P signals were "about twice normal" with normal 2,3-BPG; "there is a nearly proportional increase in total cell Mg2+ in the patient's cells" [PMID:6296865]; intracellular pH was about 0.2 unit lower via Donnan effects [PMID:6296865]. In lead intoxication 12% of nucleotides contained cytidine [PMID:965496]. GSH is raised (above).

### 6.5 Contrary and qualifying evidence

- **Lachant 1984:** "we were unable to demosntrate a significant inhibitory effect of 4 mmol/l CDP-choline on the activities of the enzymes of the Embden-Meyerhof and pentose phosphate pathways" [PMID:6525998] (in vitro).
- **Oda 1984:** "CDP-choline and CDP-ethanolamine had no effect on the activities of Embden-Meyerhof or pentose phosphate shunt enzymes." [PMID:6091951] Overall: "Thus, the nature of the hemolytic anemia in hereditary P5'N deficiency remains enigmatic." [PMID:6091951]
- **Paglia 1986:** PyrNase not directly involved in AMP catabolism; AMP degrades via IMP and deoxyribonucleotidase, possibly depleting adenine nucleotides in senescent cells sequestered in spleen (speculative) [PMID:3006839].
- **CDP-choline is not specific:** a proband with chronic hemolysis had CDP-choline at 15-25 times normal as "the only abnormality demonstrable" [PMID:6574471]; a family with autosomal dominant compensated hemolysis had P5N deficiency excluded and an inferred choline phosphotransferase defect [PMID:9264395].
- **Tomoda caveat:** inhibition needs millimolar nucleotide levels [PMID:6289944].
- **Heterozygous case:** two brothers with a heterozygous in-frame deletion (p.F149del) had no protein on Western blot and "only the mutated transcript was present in the reticulocyte transcriptome"; authors suggest negative regulation of the "normal" allele [PMID:36434495].

### 6.6 Proteomics, transcriptomics and other omics

Proteomics of a homozygous frameshift patient showed "unexpectedly, also decreased levels of transketolase, an enzyme involved in the nonoxidative phase of the pentose phosphate pathway" and immunoblots in other patients correlated deficiency with reduced transketolase [PMID:27381654] (human, one proteomic patient). This is consistent with, but does not prove, a PPP contribution. Reticulocyte transcriptome: only Boguslawska 2022 [PMID:36434495]; UniProt notes isoforms 1, 3 and 4 in reticulocytes [src:uniprot-nd-q9h0p0-nt5c3a]; a reticulocyte alternative-splice form (87-bp insert) was found [PMID:15238149]. Epigenetic changes, single-cell data and CRISPR screens in P5N deficiency patients: not reported in the retrieved literature. The only epigenetic-type finding is in vitro and outside P5N deficiency: NT5C3A overexpression "increased the abundance of NAD+ and the activation of the sirtuins SIRT1 and SIRT6" in cell culture, with deacetylation of histone H3 and RelA at the Il8 promoter [PMID:29463777]. In beta-thalassemia, oxidative -SH modification is proposed to inactivate the enzyme in dense cells [PMID:2552730].

### 6.7 Immune involvement and tissue damage

No immune mechanism for P5N deficiency is established in the retrieved literature. In non-erythroid cells (in vitro only), NT5C3A is interferon-inducible: it "required both an intronic IFN-stimulated response element and the IFN-stimulated transcription factor IRF1" [PMID:29463777]; it "suppressed cytokine production through inhibition of the nuclear factor" κB [PMID:29463777], an effect lost with catalytic mutants ("Overexpression of NT5C3A, but not of its catalytic mutants, suppressed IL-8 production by HEK293 cells." [PMID:29463777]), mediated by raised NAD+ and SIRT1/SIRT6 [PMID:29463777]. PN-I was reported identical to interferon-induced p36 ("We conclude that p36 and PN-I are identical proteins." [PMID:10942414]); relevance to patients is untested.

Tissue damage: urinary iron and haemoglobin losses and "iron depositions in epithelial cells in proximal kidney tubules" [PMID:10504847]. Splenic sequestration and oxidative damage to red cells are *inferred* (Paglia speculation, Hb E oxidant damage), not directly measured.

### 6.8 Suggested ontology terms (suggested mappings)

| Concept | Suggested term |
|---|---|
| 5'-nucleotidase activity (UniProt) | GO:0008253 5'-nucleotidase activity |
| Pyrimidine nucleotide catabolism | GO:0006244 pyrimidine nucleotide catabolic process |
| RNA degradation | GO:0006401 RNA catabolic process |
| Pentose phosphate pathway | GO:0006098 pentose-phosphate shunt |
| Glycolysis | GO:0006096 glycolytic process |
| CDP-choline pathway | GO:0006657 CDP-choline pathway |
| Mg binding | GO:0000287 magnesium ion binding |
| Erythrocyte maturation/homeostasis | GO:0034101 erythrocyte homeostasis |
| Oxidative stress response | GO:0006979 response to oxidative stress |
| Type I IFN response (non-erythroid) | GO:0034340 response to type I interferon |
| Cell types | CL:0000232 erythrocyte; CL:0000558 reticulocyte; CL:0000765 erythroblast; CL:0002306 epithelial cell of proximal tubule |
| Metabolites | CHEBI:37563 CTP; CHEBI:46398 UTP; CHEBI:17361 CMP; CHEBI:16695 UMP; CHEBI:16436 CDP-choline; CHEBI:16856 glutathione; CHEBI:29036 lead(2+); CHEBI:18420 magnesium(2+) |

## 7. Anatomical Structures Affected

### 7.1 Organ and system level

| Structure | Role | Evidence | Suggested term |
|---|---|---|---|
| Blood / erythrocytes | Primary site | Human clinical: "Patient erythrocytes uniquely contained large amounts of pyrimidine 5'-ribonucleotides." [PMID:4372252] | UBERON:0000178 blood |
| Spleen | Presumed site of red-cell removal | Inferred only; Paglia 1986 speculated about senescent erythrocytes "sequestered in the spleen" via adenine-nucleotide depletion [PMID:3006839]. Splenomegaly itself is documented in patients: 49/62 in the pooled Li 2021 literature review [PMID:34547876]. Individual cases include a massively enlarged spleen removed after trauma [PMID:24287477], a 30-year-old man in whom "Physical examination showed splenomegaly." [PMID:42719883], two of three α-thalassaemia patients with P5N deficiency [PMID:23384910], and a 21-year-old with hepatosplenomegaly whose enzyme level was not measured [PMID:29904619]. One of the two Li 2021 patients had no splenomegaly on ultrasound [PMID:34547876]. That the spleen is the site of red-cell removal remains inferred. | UBERON:0002106 spleen |
| Liver / biliary system | Bilirubin handling; gallstones | Hyperbilirubinemia is a recorded feature [PMID:18499901]. Jaundice was recorded in 46/61 patients, and about one third had cholelithiasis and hepatomegaly, in the pooled Li 2021 review [PMID:34547876]. In case reports, a 15-year-old had multiple gallbladder stones on ultrasound [PMID:34547876], and in a father and daughter with p.R56G "Both patients developed gallstones" and the father had surgery [PMID:25153905]. The Gilbert syndrome in the 15-year-old may explain part of her hyperbilirubinaemia [PMID:34547876]. A hepatobiliary effect secondary to haemolysis is inferred, not demonstrated. | UBERON:0002107 liver; UBERON:0002110 gallbladder |
| Kidney | Iron loss / tubular iron | Norwegian sibling pair: "found increased excretion of iron and hemoglobin in the urine" and biopsy "iron depositions in epithelial cells in proximal kidney tubules" [PMID:10504847] | UBERON:0002113 kidney; UBERON:0001285 nephron tubule (proximal tubule, suggested) |
| Bone marrow | Erythropoiesis | Reticulocytosis is characteristic [PMID:18499901]. Aplastic crisis is documented: two siblings with P5N deficiency presented with febrile illness and pancytopenia caused by acute parvovirus B19 infection [PMID:2549757]. One adult case had chronic pancytopenic evolution with dyserythropoiesis [PMID:26489818]. Erythroid hyperplasia itself was not described in the retrieved sources. Lead-induced deficiency "in maturing erythroid elements" was proposed to cause stippling and premature hemolysis [PMID:1184742]. | UBERON:0002371 bone marrow |

**Body systems.** Hematologic (primary) and hepatobiliary (secondary to hemolysis, inferred); renal involvement is a single clinical report [PMID:10504847] and reflects extravascular hemolysis with urinary iron and haemoglobin loss rather than a primary kidney defect. Suggested terms: UBERON:0002390 hematopoietic system; UBERON:0002423 hepatobiliary system. UniProt's disease note mentions "possibly associated with learning difficulties" in the OMIM-derived description [src:uniprot-nd-q9h0p0-nt5c3a]; rare mild developmental delay and learning difficulties are also reported at disease level [src:mondo-undated-0009946-pk5n-deficiency], but no primary report in the retrieved literature localises any nervous-system finding, so no nervous-system anatomy is supported.

**Lateralization:** Not applicable (systemic, non-lateralised disorder).

### 7.2 Tissue and cell level

The affected cell lineage is erythroid. Maturation matters: the first-description paper found activity in deficient cells "much less in terms of reticulocyte-rich blood, where it was consistently found to be increased" [PMID:4372252]. Pyrimidine accumulation was greatest in young cells, "with a minor accumulation in the older red cells" [PMID:1868914], and shunt inhibition in the lightest (youngest) red-cell fractions of the more severely affected of two patients [PMID:1868914]. Hemolysis is attributed in part to "inhibition of the hexose monophosphate shunt activity in young erythrocytes" [PMID:8839873]. Isoforms 1, 3 and 4 are expressed in reticulocytes [src:uniprot-nd-q9h0p0-nt5c3a], and the reticulocyte transcriptome was examined in one family [PMID:36434495] (see section 6). In the kidney, iron is deposited in proximal tubular epithelial cells [PMID:10504847].

| Cell type | Suggested term |
|---|---|
| Erythrocyte (mature red cell; stippled in disease) | CL:0000232 erythrocyte |
| Reticulocyte | CL:0000558 reticulocyte |
| Erythroblast (maturing erythroid cell; lead effect proposed here) | CL:0000765 erythroblast |
| Proximal tubule epithelial cell (iron deposits) | CL:0002306 epithelial cell of proximal tubule |

### 7.3 Subcellular level

P5N-1 is cytosolic: "SUBCELLULAR LOCATION: Cytoplasm" [src:uniprot-nd-q9h0p0-nt5c3a]; UniProt also records isoform 2 in the endoplasmic reticulum [src:uniprot-nd-q9h0p0-nt5c3a]. Basophilic stippling is postulated to reflect persistent ribosomal RNA: "It is postulated that the prominent basophilic stippling results from retarded ribosomal RNA degradation secondary to accumulation of degradation products, namely pyrimidine 5'-ribonucleotides." [PMID:4372252] This is a postulate, not a demonstrated ultrastructural finding. Suggested GO cellular component terms: GO:0005829 cytosol; GO:0005737 cytoplasm; GO:0005783 endoplasmic reticulum; GO:0022626 cytosolic ribosome (for the RNA/ribosome remnants).

### 7.4 NT5C3A tissue expression

The retrieved evidence is limited. Al-Haj & Khabar state NT5C3A "was previously thought to be restricted to blood cells" but is expressed in other cell types and induced by type I interferons (in vitro cell culture) [PMID:29463777]. In wild-type mouse tissue (MALDI mass spectrometry imaging), "we observed localizations of NT5C3 peptides in distinct regions such as the kidney cortex and colonic mucosa" [PMID:41187513]; kidney, colon and spleen were the tissues analysed [PMID:41187513]. That study reports no knockout, erythrocyte or hemolysis phenotype [PMID:41187513]. UniProt records isoform 4 as hardly detectable in bone marrow and fetal liver [src:uniprot-nd-q9h0p0-nt5c3a]. A full human tissue-expression atlas (e.g., GTEx/HPA) is Not reported in the retrieved literature. The renal tubular iron deposits [PMID:10504847] coincide with kidney expression in mouse [PMID:41187513], but the retrieved sources do not link them causally.

## 8. Temporal Development

**Evidence base.** All data are human clinical (case reports, small series, reviews). No natural-history cohort with systematic follow-up was found in the retrieved literature.

### Onset

The disease is congenital and recessively inherited: "Genetic transmission is via the autosomic recessive mode, and only homozygous or compound heterozygous are clinically affected." [PMID:10916681] Neonatal jaundice occurs in a minority, about one-sixth in the pooled review data: "约1/3的患者出现胆石症和肝肿大，约1/6的患者出现过新生儿黄疸。" [PMID:34547876] (translation: "about one-third of patients have cholelithiasis and hepatomegaly, and about one-sixth have had neonatal jaundice"). Most patients are therefore not recognised at birth.

### Age at diagnosis

Diagnosis can come at any age. In the Li 2021 pooled data the median was 15 years (range 3 months to 64 years): "中位诊断年龄为15岁（3月龄～64岁）" [PMID:34547876] (translation: "median age at diagnosis was 15 years (3 months to 64 years)"). Examples from the retrieved reports:

- A 12-year-old Turkish boy with consanguineous parents had a "delayed diagnosis" (Hb 7.5 g/dL, novel homozygous c.393-394delTA) [PMID:30951028].
- A 15-year-old woman was compound heterozygous for c.773T>C (p.I258T) and c.830A>G (p.D277G). Gallstones had been found 8 months before presentation [PMID:34547876].
- A 21-year-old woman presented with jaundice, hepatosplenomegaly and Hb 6.7 g/dL. Her mother and maternal aunt "had similar symptoms but were never diagnosed for the condition", and the enzyme was not measured, so P5N deficiency is unconfirmed [PMID:29904619].
- A 30-year-old man had chronic haemolysis attributed to G6PD deficiency until P5N activity (<1 IU/g Hb) was measured [PMID:42719883].
- A 54-year-old woman, homozygous for the novel splice variant c.252+1G>A, had no benefit from 3 months of prednisone: "曾应用泼尼松治疗3个月，贫血及黄疸无改善" [PMID:34547876] (translation: "prednisone was given for 3 months, with no improvement in anaemia or jaundice").
- A 65-year-old woman with SLE and prior splenectomy was homozygous for NT5C3A c.693+1G>A (ACMG "possibly pathogenic"). She was evaluated for "persistent hemolytic crises" [PMID:39967523].

The Li review says diagnosis is often delayed: "诊断亦常延误" [PMID:34547876] (translation: "diagnosis is also often delayed"). Misdiagnosis as hereditary spherocytosis is not documented in the retrieved sources. Other mislabels are documented: the 30-year-old's haemolysis was attributed to G6PD deficiency [PMID:42719883], and the Köker smear showed spherocytes among other abnormal forms, which can mimic other haemolytic anaemias [PMID:30951028]. The Li review lists the differential: beta-thalassaemia, haemoglobinopathies, sideroblastic anaemia and lead poisoning [PMID:34547876].

### Onset pattern and progression

The pattern is chronic haemolysis with a stable course. Seip followed a Norwegian sibling pair and found "do not indicate a progression of the disease over a ten-year period." [PMID:10504847] That is the only long follow-up in the retrieved sources, and it is a single family. No sources describe late deterioration of anaemia. Iron loading has been reported in individual patients (e.g. grade III siderosis in one man with p.R56G) [PMID:25153905], and a 3-yearly follow-up for "potential" iron overload was set up for the 30-year-old [PMID:42719883]. Whether this accumulates with age is not established.

### Episodic exacerbations

Two siblings with chronic haemolysis "presented within a few days of each other with a febrile illness and pancytopenia"; the cause was acute human B19 parvovirus infection, shown by immunoelectron microscopy and DNA hybridisation [PMID:2549757]. This was the first report of parvovirus aplastic crisis in P5N deficiency [PMID:2549757]. The 65-year-old's "persistent hemolytic crises" are described in the abstract without a trigger [PMID:39967523]. Other triggers, such as general infections or pregnancy, are not described in the retrieved sources.

### Stages, remission, critical periods

No disease stages have been defined; this is not applicable in the retrieved literature. No spontaneous remission was reported. Splenectomy effects conflict. Dvilansky reported that haemolytic anaemia was "favourably affected by splenectomy" [PMID:6098566], and McMahon found improvement in the moderately severe family [PMID:6262006]. Pekrun states that "splenectomy is ineffective against the anaemia" [PMID:8375297]. Splenectomy has also been followed by extreme thrombocytosis with portomesenteric thrombosis [PMID:24287477] (section 11). Critical periods are the neonatal period (jaundice in some) and intercurrent viral infection. Pregnancy is not covered by the retrieved sources.

## 9. Inheritance and Population

### Epidemiology

Prevalence and incidence have not been established. No retrieved source gives a population estimate or screening study. The disorder is ranked third among enzymopathies causing hereditary non-spherocytic haemolytic anaemia: it "is the third most common enzyme abnormality after glucose 6-phosphate dehydrogenase and pyruvate kinase causing hereditary non-spherocytic hemolytic anemia." [PMID:16522554] A 2016 paper repeats this ranking [PMID:27381654], as does a 2021 Chinese report: "在先天性红细胞酶病所致的溶血性贫血中，遗传性P5′N缺乏症是第三常见的疾病，排在G6PD缺乏症和丙酮酸激酶缺乏症之后" (translation: among haemolytic anaemias from congenital red-cell enzymopathies, hereditary P5'N deficiency is third most common, after G6PD and pyruvate kinase deficiency) [PMID:34547876]. A 2006 review calls it "the most frequent abnormality of the red cell nucleotide metabolism" causing such anaemia [PMID:16611302]. That is a narrower category, so the claims are compatible. The ranking comes from reviews, not from a cited population survey. Papers also call the disease rare [PMID:12714505] or "a very rare disorder" [PMID:35280089].

**Reported case counts differ by source and by unit (families vs cases):**

| Year | Count | Source |
|---|---|---|
| 1999 | "About 50 cases have been published." | [PMID:10504847] |
| 2000 | about 35 unrelated families | [PMID:10916681] |
| 2006 | 30 unrelated families, 20 mutations | [PMID:16611302] |
| 2016 | "just over 100 cases recognized and confirmed worldwide" | [PMID:27381654] |
| 2021 | about 100 cases, 27 NT5C3A mutation sites | [PMID:34547876] |

A ">60 families" figure from 2022 could not be verified in any retrieved source. The 2016 and 2021 totals are nearly identical, so later figures may be copied forward (my inference). A Turkish clinician argues for under-ascertainment: after one family, three more families and then "5 other patients also received this diagnosis", he writes "I believe that this deficiency is not very rare in this area", and he blames the lack of specialist enzymopathy centres [PMID:24385797]. Literature counts therefore reflect diagnosis as much as occurrence.

### Mode of inheritance

Inheritance is autosomal recessive, and "only homozygous or compound heterozygous are clinically affected." [PMID:10916681] The first description in four members of three kindreds found data "compatible with an autosomal, recessive mode of transmission" [PMID:4372252]. A 1999 report adds genetic heterogeneity: "It is inherited as an autosomal recessive disease, and with genetic heterogeneity." [PMID:10504847] Suggested term: HP:0000007 Autosomal recessive inheritance.

### Penetrance and expressivity

Formal penetrance estimates are Not reported in the retrieved literature. Documented homozygotes are affected, but severity varies widely (suggested term HP:0003828 Variable expressivity). Examples:
- In Li 2021's pooled data, median haemoglobin was 95 g/L (range 28–152), and severe anaemia occurred in about 12% [PMID:34547876].
- Two Irish families differed: in one the disease was moderately severe and improved with splenectomy, while "In the other family the haemolytic anaemia was well compensated." [PMID:6262006]
- Within one family study of Hb E and P5N deficiency, P5N homozygotes had mild anaemia whereas the double homozygote was severely affected [PMID:8839873].
- A father and daughter, both p.R56G homozygotes, differed in severity, which the authors link to UGT1A genotype [PMID:25153905]; this is their inference from n=2.
- In Turkish families, mutations "were not correlated with any particular phenotype." [PMID:12714505]. Residual activity does not correlate with haemolysis either [PMID:16522554].

Heterozygotes are an exception: the two brothers with only a heterozygous p.F149del in NT5C3A were symptomatic, and the deletion was inherited "most likely from their asymptomatic mother" [PMID:36434495]. This is either variable expression of a heterozygous state or an unidentified second variant.

### Anticipation, mosaicism

Anticipation: Not applicable (not described in a recessive enzymopathy; no retrieved source reports it). Germline mosaicism: Not reported in the retrieved literature.

### Carriers and carrier frequency

"Family members who are biochemically heterozygous are haematologically normal and difficult to detect." [PMID:10916681] In a Turkish family, "while heterozygosity does not lead to hemolysis or anemia." [PMID:35280089] Numeric heterozygote enzyme activity is Not reported in the retrieved literature. By contrast, affected cells show far lower activity: below 14% (usually below 10%) of normal in the first kindreds [PMID:4372252], 4.8% and 9.7% in two Japanese cases [PMID:6254920], and 1%–64% in Li's pooled summary [PMID:34547876]. A carrier frequency has not been reported in the retrieved literature. gnomAD v4 is the only population resource retrieved: LoF observed/expected is 23/39.99, and individual nonsense alleles are very rare, e.g. p.Arg56Ter with AC 10 / AN 1,460,266 (AF 6.85e-06) and p.Trp147Ter with AC 3 [src:gnomad-nd-nt5c3a-constraint-frequencies]. The Li 2021 missense variants p.Ile258Thr and p.Asp277Gly were not in the returned gnomAD list [src:gnomad-nd-nt5c3a-constraint-frequencies]. No carrier frequency is derived here.

### Founder effects and consanguinity

G241R (721C) is a documented founder mutation in Japan, found in five unrelated families of nine, all patients homozygous [PMID:15238149]. Consanguinity is common among reported families: four Turkish families with six patients [PMID:12714505], a Turkish boy [PMID:30951028], and first cousins in the p.R56G family [PMID:25153905]. No retrieved source gives an overall consanguinity rate.

### Populations and geography

Reports in the retrieved cards come from Turkey [PMID:12714505; PMID:30951028; PMID:35280089], Japan [PMID:15238149; PMID:6254920], China [PMID:34547876; PMID:23384910], Norway [PMID:10504847], Ireland [PMID:6262006] and a Bangladeshi family [PMID:8839873]. "reported in about 35 unrelated families from different parts of the world" [PMID:10916681]. Li 2021 states that no earlier Chinese literature on the causative gene was found (translation: "no Chinese report on the causative gene of this disease was retrieved") [PMID:34547876].

### Sex ratio and age

Sex ratio: Not reported in the retrieved literature; the case reports include women [PMID:34547876], a man [PMID:42719883] and a boy [PMID:30951028]. Median age at diagnosis was 15 years (range 3 months–64 years), per a pooled summary: "中位诊断年龄为15岁（3月龄～64岁）" (translation: median age at diagnosis was 15 years, 3 months to 64 years) [PMID:34547876]. About one-sixth had neonatal jaundice [PMID:34547876]. Diagnosis is often delayed, e.g. a 12-year-old with a novel homozygous deletion [PMID:30951028] and a 54-year-old woman first characterised genetically [PMID:34547876].

## 10. Diagnostics

### Summary of the diagnostic approach
No formal diagnostic criteria for P5N deficiency were found in the retrieved literature. The working definition in the reviews is a combination of phenotype and biochemistry plus genetics: "diagnosis ultimately depends upon demonstration of a reduced level of pyrimidine 5'-nucleotidase type-I (P5'N-1) activity in red cells and detection of mutations in the P5'N-1 gene." [PMID:18499901] Operationally (a synthesis, not a published criteria set): chronic haemolysis, plus stippling, plus reduced P5N activity or nucleotide accumulation, plus biallelic *NT5C3A* variants. Diagnosis is often delayed: "诊断亦常延误" (translation: diagnosis is also often delayed) [PMID:34547876].

### Routine laboratory tests
- **Blood count and haemolysis markers.** Reviews describe "mild-to-moderate hemolytic anemia, reticulocytosis and hyperbilirubinemia" [PMID:18499901]. In a Chinese literature summary, median Hb was 95 g/L (range 28–152), reticulocytes were about 8% in non-splenectomised patients, indirect bilirubin was 47 µmol/L, and severe anaemia occurred in about 12% [PMID:34547876]. Jaundice was recorded in 46/61 and splenomegaly in 49/62 patients [PMID:34547876]. One case with coexisting G6PD deficiency had Hb 100 g/L, reticulocytes 283 ×10^9/L, undetectable haptoglobin, LDH 1064 IU/L and bilirubin 66 µmol/L [PMID:42719883]; a Turkish boy had Hb 7.5 g/dL, reticulocytes 7% and LDH 678 IU/L [PMID:30951028].
- **Blood film.** "The hallmark of this enzyme deficiency is the presence of pronounced basophylic stippling in red blood cell peripheral blood smear together with accumulation of pyrimidine nucleotides within erythrocytes." [PMID:16522554] Stippled cells were 2–12% on smear in the Chinese summary [PMID:34547876]. One boy also had schistocytes, elliptocytes, stomatocytes and spherocytes [PMID:30951028].
- **Imaging.** No P5N-specific imaging protocol was retrieved. Ultrasound appears only incidentally in case reports: one woman had multiple gallbladder stones on abdominal ultrasound, and another had no splenomegaly or gallstones on ultrasound [PMID:34547876]. Splenomegaly and cholelithiasis (about one-third) are reported features [PMID:34547876]. Suggested HPO terms for findings: Hemolytic anemia (HP:0001878), Reticulocytosis (HP:0001923), Hyperbilirubinemia (HP:0002904), Splenomegaly (HP:0001744), Cholelithiasis (HP:0001081).

### Enzyme and nucleotide assays
| Method | What was reported | Evidence type |
|---|---|---|
| Spectrophotometric / ELISA-reader Pi release from UMP/CMP | "Determination of P5'N-1 activity is based on the liberation of inorganic phosphorus (Pi) after incubation with uridine monophosphate/cytidine monophosphate." [PMID:22078096] Patients: mean 4.06 ± 0.66 (ELISA reader) and 6.25 ± 1.37 (spectrophotometer), with normal controls 13.24 and 18.25 (units as reported). Heterozygotes were intermediate (6.06 and 8.06). The ELISA-reader method "avoids the use of radioactive material or HPLC". [PMID:22078096] | Human clinical, method comparison |
| HPLC anion-exchange | One procedure measures red-cell nucleotide content (20-min profile) and enzyme activity with six substrates in under 4 min. Profiles from two affected brothers and their children "agreed well with previously published values." [PMID:2832101] | Human family study, method development |
| UPLC-MS/MS multiplex (six erythrocyte enzymes including P5N) | 83 normal individuals and 13 patients with suspected enzymopathy. Intra- and inter-assay CVs were 2.5–12.1% and 2.9–14.3%. Run time was within 5 min. [PMID:28600963] No P5N-specific cut-offs were given. | Method validation |
| Radiometric assay | Not described in the retrieved literature; Warang mentions radioactive methods only as the alternative avoided. [PMID:22078096] | – |

In the original description, nucleotidase activity in deficient cells was "less than 14%, and usually less than 10%, of normal", and was higher in reticulocyte-rich blood [PMID:4372252]. This is a pitfall in itself: reticulocytosis raises measured activity. Residual activity in other series ranged from 1% to 64% [PMID:34547876] (the Chinese summary reports it as A260/A280). Residual activity does not predict severity: "No correlation has been found between residual activity and degree of hemolysis" [PMID:16522554]. Contrary to that, the same review notes that some patients keep high residual activity, suggesting compensation by other nucleotidases [PMID:16522554].

### OD260/OD280 nucleotide ratio screen
The purine/pyrimidine nucleotide ratio (OD260:OD280) is a screening test; Warang measured it alongside the enzyme assays [PMID:22078096]. A reduced ratio was seen in a Turkish boy (1.07, normal 1.4–2.98) [PMID:30951028] and in two brothers (2.5-fold reduction) [PMID:36434495]. Heterozygotes with intermediate activity "would have been missed on screening using the Purine/Pyrimidine nucleotides ratio" [PMID:22078096]. This is a limitation only for carrier detection, because heterozygotes are clinically unaffected [PMID:35280089].

### Red-cell nucleotide quantification and NMR
The first description reported total nucleotides 3–6 times normal, "approximately 80% contained pyrimidine" [PMID:4372252]. ³¹P NMR of intact cells from one patient showed NTP resonances "about twice normal due to the presence of millimolar quantities of pyrimidine phosphates", with normal 2,3-BPG, and identified cytidine diphosphocholine as one contributor [PMID:6296865]. No routine clinical use of NMR was retrieved.

### Proteomics (research biomarker)
Proteomics of a homozygous frameshift patient found reduced P5N and, "unexpectedly, also decreased levels of transketolase", and immunoblots of other patients with dissimilar mutations correlated P5N deficiency with reduced transketolase [PMID:27381654]. This is a research finding from one proteomic patient plus immunoblots, not a validated diagnostic test.

### Genetic testing
Reviews give diagnosis as dependent on mutation detection in the gene [PMID:18499901]. A 2025 meta-analysis of NGS in congenital haemolytic anaemia (10 studies, 885 patients) gave a pooled positive rate of 44.3% (95% CI 32.4–56.3%). Yield was 51.0% with family history versus 16.9% in sporadic cases, and 26.7% (18.8–35.3%) in enzymatic disorders versus 45.3% in membrane disorders [PMID:41217551]. The abstract does not name *NT5C3A* (five core genes SPTB, PKLR, ANK1, SLC4A1 and SPTA1 made up 76.82% of variants), so P5N-specific yield is not available.

Case reports show the usual workflow: NGS finding homozygous c.693+1G>A in a woman with persistent haemolysis, classed "possibly pathogenic based on ACMG criteria" [PMID:39967523]; Sanger sequencing finding homozygous c.393-394delTA [PMID:30951028]; whole-exome sequencing plus reticulocyte transcriptome and Western blot in a family with heterozygous c.444_446delGTT (p.F149del) [PMID:36434495]. Family segregation matters. In the last family two brothers carried only one detected variant and had "only the mutated transcript" in reticulocytes, with no protein on Western blot, so hidden second alleles or regulation of the "normal" allele are possible [PMID:36434495]. A Turkish family report diagnosed a homozygous nonsense variant although "functional tests have not been performed" [PMID:35280089].

ClinVar (retrieved summary) holds 201 *NT5C3A* records: 36 Pathogenic, 6 Likely pathogenic, 79 Uncertain significance, 29 Benign. Only 26 have multiple submitters without conflicts. Some pathogenic entries are large 7p14.3 copy-number records. c.693+1G>A is Likely pathogenic (single submitter); c.252+1G>A, c.830A>G and c.773T>C were not among the retrieved records [src:clinvar-nd-nt5c3a-variant-summary].

Chromosomal microarray, karyotype, FISH, mitochondrial DNA testing and repeat-expansion testing: not applicable to the disease mechanism; no reports retrieved. Multi-omic diagnostics beyond the transketolase proteomics and one reticulocyte transcriptome [PMID:36434495]: not reported in the retrieved literature.

### Differential diagnosis
| Condition | Overlap / distinguishing information from retrieved sources |
|---|---|
| Lead poisoning (acquired P5N deficiency) | Lead intoxication "is accompanied by an acquired deficiency of erythrocyte pryimidine-specific, 5'-nucleotidase" [PMID:965496]; severe cases resemble the hereditary disease [PMID:965496]. Lead inhibited P5N in vitro and chronic industrial exposure impaired activity [PMID:1184742]. Blood lead and exposure history therefore need to be checked. |
| Myelodysplastic syndromes | Stippling "is not specific to P5N deficiency and may also be seen in conditions such as lead poisoning or myelodysplastic syndromes" [PMID:42719883]. |
| Thalassaemia | Reduced P5N activity is reported in intermediate and heterozygous β-thalassaemia [PMID:24385739], a potential false-positive for enzyme assay. |
| Hereditary spherocytosis | A normal osmotic fragility test was part of excluding other causes in one P5N case [PMID:39967523]; the Turkish case showed spherocytes among other poikilocytes [PMID:30951028]. |
| G6PD / pyruvate kinase deficiency | P5N deficiency is the third most common red-cell enzymopathy of this type after these two [PMID:16522554]. G6PD can coexist with P5N deficiency and worsen haemolysis [PMID:42719883]; normal G6PD was documented in another case [PMID:39967523]. |
| Erythrocyte CDP-choline accumulation without P5N deficiency | One family had increased CDP-choline as the only erythrocyte abnormality; "the possibility of a pyrimidine 5'-nucleotidase deficiency was excluded" by ³¹P-NMR and enzymatic analysis, with an inferred choline phosphotransferase defect and autosomal dominant inheritance [PMID:9264395]. |

### Pitfalls
Stippling is a hallmark but not specific (above). Co-inherited conditions confound interpretation: concomitant Gilbert syndrome (homozygous UGT1A1 c.211G>A) may account for part of the hyperbilirubinaemia in one case [PMID:34547876]; coexisting G6PD deficiency [PMID:42719883]; and other confounders such as blood loss, nutrient deficiency, coexisting autoimmune haemolysis/PNH, and other causes of iron overload [PMID:34627331]. Transfusion effects on assay results were not found on the cards (not reported).

### Screening and cascade testing
No newborn screening programme was found. About one-sixth of patients had neonatal jaundice [PMID:34547876]. Biochemical heterozygotes "are haematologically normal and difficult to detect" [PMID:10916681] and have intermediate enzyme activity [PMID:22078096]. Once the familial variants are known, targeted testing of relatives is the logical approach (inference; no cascade-testing study retrieved).

## 11. Outcome/Prognosis

**Evidence base.** Human clinical only: reviews, small series and case reports. No prospective cohort, registry, mortality or survival analysis was found.

### Survival and mortality

Survival, life expectancy and mortality data: not reported in the retrieved literature. Adults are described: 54-year-old and 65-year-old patients [PMID:34547876] [PMID:39967523], and the pooled diagnosis range extends to 64 years [PMID:34547876]. These show survival into late adulthood for some patients, but they are not estimates of life expectancy. The usual course is mild-to-moderate haemolysis [PMID:16611302] with no progression over ten years in one family [PMID:10504847].

### Morbidity and complications

- **Anaemia.** Median Hb was 95 g/L (range 28–152), and severe anaemia occurred in about 12% [PMID:34547876]. Transfusion was used for Hb 6.7 g/dL in an unconfirmed (enzyme not measured) 21-year-old [PMID:29904619].
- **Gallstones and hepatobiliary disease.** About one-third have cholelithiasis [PMID:34547876]. In a father–daughter pair with homozygous p.R56G both developed gallstones, and the father had surgery. He also had "extremely severe intrahepatic cholestasis", fibrosis and grade III siderosis, attributed by the authors to UGT1A promoter homozygosity (n=2; their inference) [PMID:25153905].
- **Iron overload and renal iron loss.** Case-level evidence only: urinary iron and haemoglobin excretion and tubular iron deposits (Seip, no progression over 10 years) [PMID:10504847]. The 30-year-old was placed on follow-up every 3 years "to monitor for potential iron overload." [PMID:42719883] Frequency and long-term risk are not available.
- **Aplastic crisis.** Parvovirus B19 caused febrile pancytopenia in two siblings [PMID:2549757].
- **Splenectomy complications.** A case report describes splenectomy after trauma to a massively enlarged spleen, followed by "extreme sustained thrombocytosis associated with extensive portal, splenic and mesenteric vein thrombosis despite standard antithrombotic prophylaxis." [PMID:24287477] Contrary note from the same report: post-splenectomy thrombocytosis is usual, but "Usually it is transient and it rarely reaches extreme levels." this case is unusual [PMID:24287477]. One case does not give an incidence.
- **Co-inherited disease.** Homozygosity for both Hb E and P5N deficiency produced "a severe hemolytic anemia" in a Bangladeshi family, while Hb E homozygotes were asymptomatic [PMID:8839873]. Coexisting G6PD deficiency is suggested to have exacerbated haemolysis in one patient [PMID:42719883].
- **Other.** A single adult with a polymalformative syndrome had chronic pancytopenic evolution with dyserythropoiesis [PMID:26489818]. This may not be causally related to NT5C3A.

### Recovery potential and treatment effects

Recovery is not spontaneous. "No specific therapy for P5'N-1 deficiency is now available." [PMID:16522554] The retrieved sources disagree on splenectomy. Dvilansky reported that life-long anaemia ended after splenectomy, though red-cell deformability remained reduced [PMID:6098566]. McMahon: "In more severe forms splenectomy may be beneficial." [PMID:6262006] Pekrun: "There is no known causative treatment: splenectomy is ineffective against the anaemia." [PMID:8375297] These are single cases or small families, so they cannot settle the question. Prednisone for 3 months gave no improvement in a 54-year-old [PMID:34547876]. Management details belong to the treatment section.

### Prognostic factors

Residual enzyme activity does not predict severity: "No correlation has been found between residual activity and degree of hemolysis." [PMID:16522554] The Turkish series found mutations "not correlated with any particular phenotype" [PMID:12714505]. Siblings and families differ, and the disease is "a heterogeneous disorder, both clinically and biochemically" [PMID:6262006]. Candidate modifiers, each from very few patients, are Hb E [PMID:8839873], G6PD deficiency [PMID:42719883], UGT1A1 or UGT1A promoter variants [PMID:34547876] [PMID:25153905], and α-thalassaemia, where two of three patients had anaemia, splenomegaly, hyperbilirubinaemia and raised LDH and one had none [PMID:23384910]. Heterozygotes show no haemolysis or anaemia [PMID:35280089].

### Quality of life

No quality-of-life measures were reported in the retrieved literature, and none are available to cite.

## 12. Treatment

### Overview
No disease-specific pharmacotherapy exists. Reviews state "No specific therapy for P5'N-1 deficiency is now available." (2006) [PMID:16522554], and a case report states "There is no known causative treatment" [PMID:8375297]. No interventional trial was found. The only registered study retrieved is the NHGRI natural-history observational study (NCT06092346, recruiting, estimated enrolment 999) of pyrimidine and purine metabolism disorders, which lists NT5C3A / "Anemia, Hemolytic, Due to UMPH1 Deficiency" (OMIM *606224); it is not a treatment trial [src:nih-2023-nct06092346-natural-history-dppmd]. Management is therefore supportive and extrapolated from general red-cell enzymopathy guidance: "Most patients with a red blood cell enzymopathy can be managed by good supportive care, including blood transfusion, iron chelation when necessary, and splenectomy in selected cases;" [PMID:34889365]. That review is not P5N-specific.

### Supportive care
**Transfusion and anaemia.** Anaemia is usually mild to moderate (severe in about 12%; median Hb 95 g/L) [PMID:34547876], so many patients need no regular treatment. No P5N-specific transfusion thresholds or regimens were found in the retrieved literature. Transfusion is supported only through the general enzymopathy review [PMID:34889365].

**Folate.** One 30-year-old man with P5N and G6PD deficiency was started on folic acid [PMID:42719883]. This is a single-patient report with no outcome data, so folate benefit is not established.

**Iron overload and chelation.** Chelation is supported only by the general enzymopathy statement above [PMID:34889365]. The same case enrolled the patient in follow-up every 3 years "to monitor for potential iron overload." [PMID:42719883] Two Norwegian siblings had iron deposition in proximal tubular epithelial cells at kidney biopsy, with no progression over ten years [PMID:10504847]. No P5N-specific iron-loading series was retrieved.

**Corticosteroids.** A 54-year-old woman received prednisone for 3 months with no improvement in anaemia or jaundice [PMID:34547876] (case-level evidence; the source does not state the original indication).

**Cholecystectomy.** About one-third of patients have cholelithiasis [PMID:34547876]. No report on cholecystectomy outcomes in P5N deficiency was retrieved; any indication would follow general gallstone practice.

### Splenectomy: conflicting evidence
All evidence is case-level, and it disagrees.
| Source | Outcome |
|---|---|
| McMahon 1981 (3 patients, 2 Irish families) | One family had moderately severe disease and "the patient's condition was improved by splenectomy"; the other had well-compensated anaemia. Authors: "In more severe forms splenectomy may be beneficial." [PMID:6262006] |
| Dvilansky 1984 (1 patient) | "Haemolytic anaemia due to pyrimidine-5'-nucleotidase deficiency was favourably affected by splenectomy." The abstract records life-long anaemia ending, though red-cell deformability remained reduced [PMID:6098566]. |
| Pekrun 1993 (11-year-old girl, enzyme 15% of normal) | "There is no known causative treatment: splenectomy is ineffective against the anaemia." [PMID:8375297] |
| Al-Jafar 2013 (1 patient) | Splenectomy after trauma to a massively enlarged spleen was "followed by extreme sustained thrombocytosis associated with extensive portal, splenic and mesenteric vein thrombosis despite standard antithrombotic prophylaxis." The authors note that post-splenectomy thrombocytosis is common but "Usually it is transient and it rarely reaches extreme levels." [PMID:24287477] This case is therefore unusual. |
| Patir 2025 (1 patient) | A 65-year-old woman with SLE and prior splenectomy presented with persistent haemolytic crises and a homozygous NT5C3A c.693+1G>A variant [PMID:39967523]. This is consistent with incomplete benefit, but the card gives no pre/post data. |

No series comparing splenectomised and non-splenectomised patients was retrieved.

### HSCT and gene therapy
"In the absence of these, red blood cell enzymopathies are in principle amenable to hematopoietic stem cell transplantation and gene therapy/gene editing." [PMID:34889365] This is a general statement about enzymopathies. No HSCT or gene-therapy case, preclinical study or trial in P5N deficiency was found. Not reported in the retrieved literature.

### Pharmacogenomics and drug interactions (theoretical)
The enzyme (PN-I) is specific for pyrimidine nucleoside monophosphates, "including the antineoplastic agents 5'-AZTMP and 5'-Ara-CMP" [PMID:11795870] (in vitro, purified and recombinant enzyme). Recombinant NT5C3 also "catalyzed the dephosphorylation of fludarabine" [PMID:41187513] (in vitro and mouse-tissue imaging; no erythrocyte or patient data). In a resequencing study of 240 samples, the His283 (Asp283His) variant showed decreased enzyme activity and protein, while Km values for CMP, AraCMP and GemMP did not differ from wild type [PMID:19623099]. These data indicate possible relevance to the activation of nucleoside analogues in patients with NT5C3A deficiency. No clinical report of altered response or toxicity in P5N-deficient patients was retrieved, so the relevance is theoretical.

### Suggested supportive algorithm (derived from general enzymopathy guidance, not a P5N guideline)
1. Confirm the diagnosis (enzyme assay plus genetics; see section 10) and exclude acquired causes such as lead [PMID:965496].
2. Observe. Most patients have compensated mild-to-moderate haemolysis [PMID:34547876].
3. Provide transfusion support for symptomatic anaemia [PMID:34889365]. Consider folic acid (case-level only) [PMID:42719883].
4. Monitor ferritin or iron status periodically, and consider chelation "when necessary" [PMID:34889365].
5. Consider splenectomy only in selected severe cases, weighing the conflicting reports above and the thrombosis risk [PMID:6262006] [PMID:8375297] [PMID:24287477].
6. Manage gallstones per general practice.
7. HSCT or gene therapy: not established; only theoretical [PMID:34889365].

### Suggested NCIT mappings
These are suggested labels. The numeric NCIT identifiers should be confirmed before curation, since I am not confident enough to assert them: Red Blood Cell Transfusion; Splenectomy; Iron Chelation Therapy; Cholecystectomy; Folic Acid; Hematopoietic Stem Cell Transplantation (NCIT:C15431); Prednisone.

## 13. Prevention

### Primary prevention
No disease-specific primary prevention exists beyond genetic counselling; the retrieved literature describes no preventive measure for the hereditary disease. Inheritance is autosomal recessive: "only homozygous or compound heterozygous are clinically affected" [PMID:10916681]. Heterozygosity "does not lead to hemolysis or anemia" [PMID:35280089].

For acquired P5N deficiency, lead exposure is the retrieved cause: lead intoxication is "accompanied by an acquired deficiency of erythrocyte pryimidine-specific, 5'-nucleotidase" [PMID:965496], and chronic industrial exposure impaired erythrocyte activity [PMID:1184742]. Inferred, not shown in a study: avoiding lead exposure, and lead abatement as a public-health measure, would prevent acquired deficiency. It would not alter hereditary disease. No public-health programme is described in the retrieved literature.

### Secondary prevention (early detection)
Diagnosis is often delayed [PMID:34547876] (median age at diagnosis 15 years, range 3 months to 64 years), and a Turkish case also had a delayed diagnosis [PMID:30951028]. Earlier recognition of chronic non-spherocytic haemolysis with stippling and enzyme testing is the main route to earlier diagnosis (see section 10). No newborn screening was found. Testing of siblings and relatives once a familial variant is known is an inference from the family studies [PMID:36434495] [PMID:2832101], and no formal cascade-testing report was retrieved. Because heterozygotes are "difficult to detect" biochemically [PMID:10916681] and have intermediate enzyme activity that the OD260:OD280 screen would miss [PMID:22078096], genotyping is the more reliable route for carrier identification.

### Tertiary prevention (complications)
- **Gallstones:** cholelithiasis occurs in about one-third [PMID:34547876]; monitoring by ultrasound is a reasonable inference, but no surveillance protocol was retrieved.
- **Iron overload:** a case report planned follow-up every 3 years to monitor for iron overload [PMID:42719883]. Two siblings had renal iron deposition without progression over ten years [PMID:10504847].
- **Post-splenectomy thrombosis:** after splenectomy one patient developed extreme thrombocytosis and portal, splenic and mesenteric thrombosis despite standard antithrombotic prophylaxis [PMID:24287477]. This argues for caution before splenectomy (see section 12).
- **Aplastic crisis (parvovirus B19):** Rechavi et al. 1989 described two siblings with chronic P5N-deficiency haemolytic anaemia who "presented within a few days of each other with a febrile illness and pancytopenia"; the cause was "an acute infection with human B19 parvovirus (B19 HPV) as proven by immunoelectron microscopy and DNA hybridization" (human case report) [PMID:2549757]. The authors call it the first report of B19-related aplastic crisis in P5N deficiency [PMID:2549757]. As a tertiary-prevention item, patients and clinicians should be aware that parvovirus B19 infection can precipitate aplastic crisis. Monitoring blood counts during febrile illness is a suggested measure; this is an inference from this single case report, not a tested recommendation, and no vaccine or other preventive measure was described for it.

### Immunisation
Not reported in the retrieved literature for P5N deficiency. Vaccination after splenectomy is general practice that is not drawn from the retrieved sources.

### Genetic screening, prenatal diagnosis and counselling
Carrier testing is technically possible by genotyping once the familial variants are known; in one case a woman was recognised as a P5N carrier in her records during pregnancy screening [PMID:24385739]. Prenatal diagnosis and preimplantation genetic testing are feasible in principle (inference); no reports were retrieved. Counselling should state autosomal recessive inheritance [PMID:16522554]. For two carrier parents, the recurrence risk is 25% per pregnancy (standard Mendelian inference, not stated in the retrieved sources). Complicating this, one family with a single detected variant in two affected brothers raises the possibility of unrecognised second alleles or regulatory effects, so counselling should take account of incomplete genotypes [PMID:36434495]. The disease course varies: clinical heterogeneity within the same disease is described [PMID:6262006], residual activity does not predict severity [PMID:16522554], and a Norwegian sibling pair showed no progression over ten years [PMID:10504847].

## 14. Other Species / Natural Disease

### Taxonomy and orthologs

Orthologous genes are recorded in NCBI Gene (database record, computational) [src:ncbi-nd-nt5c3-gene-orthologs-mouse-rat-dog-cow]. Taxon IDs are from general knowledge.

| Species | NCBI Taxon | Gene | NCBI Gene ID | Chromosome |
|---|---|---|---|---|
| Homo sapiens (reference) | 9606 | NT5C3A | 51251 | 7 |
| Mus musculus | 10090 | Nt5c3 | 107569 | 6 |
| Rattus norvegicus | 10116 | Nt5c3a | 312373 | 4 |
| Canis lupus familiaris | 9615 | NT5C3A | 475277 | 14 |
| Bos taurus | 9913 | NT5C3A | 511858 (plus LOC534181, chr 6) | 4 |
| Danio rerio | 7955 | nt5c3a (ZDB-GENE-030131-439) | not on a card | not on a card |

The mouse record lists aliases including cN-III, Umph-1 and lupin: "otheraliases: 1600024P05Rik, 2610206B05Rik, 3110004A18Rik, Nt5c3a, Nt5y, P5'N-1, P5N-1, PN-1, PN-I, PSN1, UMPH, Umph-1, Umph1, cN-III, lupin, p36" [src:ncbi-nd-nt5c3-gene-orthologs-mouse-rat-dog-cow]. The mouse summary also annotates the protein as "Located in mitochondrion." This conflicts with the cytoplasmic location in UniProt (reviewed human entry) [src:uniprot-nd-q9h0p0-nt5c3a]. It is an annotation-level discrepancy that the retrieved sources do not resolve. ZFIN records zebrafish nt5c3a as "Orthologous to human NT5C3A (5'-nucleotidase, cytosolic IIIA)." [src:zfin-nd-nt5c3a-zebrafish-ortholog]

### Naturally occurring P5N deficiency in animals

Not reported in the retrieved literature. No retrieved source describes a spontaneous P5N deficiency in any animal, and no OMIA entry was found. The studies below are physiological surveys, not disease reports. Zoonotic potential: Not applicable (a germline enzymopathy).

### Comparative erythrocyte P5N activity (comparative animal studies)

George, Duncan and Mahaffey measured erythrocyte P5N radiometrically in six species. Gerbil was highest: "Erythrocytes of gerbils had the highest activity [1,177.1 +/- 133.6 mU/g of hemoglobin (Hb)]." [PMID:6314858] Other values were cat 327.4, dog 148.0, sheep 44.3, horse 30.0 and bovine 14.1 mU/g Hb [PMID:6314858]. Across species, "The P5N activity was approximately proportional to the reticulocyte percentage of and inversely proportional to the mean erythrocyte life span in these species." [PMID:6314858]

Hossain et al. compared dogs, cats, cattle and humans. Feline erythrocytes had the highest P5N-I-like activity, and bovine activity was lowest. "the reticulocyte count was approximately proportional to the P5N-I-like activity in these species." This suggests a role in erythrocyte maturation [PMID:12655113]. Canine cells appear to carry two isozymes resembling human P5N-I and P5N-II: "The canine enzyme preferentially catalyzed thymidine 3'-monophosphate, which is catalyzed only by human P5N-II, more strongly than the human enzyme." [PMID:12655113] A qualifying finding: "The canine and feline erythrocytes had markedly high activity and preferentially catalyzed purine 5'-monophosphate" [PMID:12655113]. This suggests a purine-specific 5'-nucleotidase, as in humans, so total activity in these species is not purely pyrimidine-specific.

**Cattle and lead.** Healthy calves (n=4) had low activity: "The erythrocytes from 4 healthy calves had much lower activity (mean of 7.1 +/- 1.6 nmols of [14C]cytidine monophosphate hydrolyzed/min/g of hemoglobin) than has been reported for human erythrocytes." [PMID:6283951] Hemorrhagic anemia raised activity 6- to 7-fold, peaking with maximum reticulocytosis. In two calves given lead per os, "the PY5'N activity decreased within 24 hours to base-line values." [PMID:6283951] Its abstract states the aim of testing whether low activity relates to basophilic stippling in cattle, and its abstract does not report the stippling result. The two bovine reports use different units (nmol/min/g Hb and mU/g Hb), so the values (7.1 and 14.1) are not directly comparable. Hossain noted "Reticulocytes were not observed in cattle." [PMID:12655113] Canine and feline P5N-I-like activity "showed less susceptibility to lead than the human P5N-I", which may explain few lead-induced anemia reports in dogs and cats [PMID:12655113].

### Rodent isozymes

Swallow et al. (electrophoresis) identified two pyrimidine 5'-nucleotide-hydrolysing isozymes in mouse, rat and Chinese hamster: "UMPH-1 appears to be specific for pyrimidine 5'-nucleotides, whereas the other, UMPH-2 has a broader substrate specificity." Expression differs between tissues. They are products of distinct loci, Umph-1 and Umph-2 [PMID:6301357]. The authors note these "have not been identified in man" and may overlap electrophoretically [PMID:6301357]. Umph-1 is an alias of mouse Nt5c3 [src:ncbi-nd-nt5c3-gene-orthologs-mouse-rat-dog-cow].

### Evolutionary conservation

Murine Lupin is homologous to human p36, later shown to be identical to PN-I [PMID:11180800] [PMID:10942414]. "Proteins closely related to Lupin exist in evolutionarily divergent species including Caenorhabditis elegans, Drosophila and zebrafish." [PMID:11180800] At least one other lupin-related gene is expressed in mouse and human [PMID:11180800]. Mouse P5N-1 shares "92% sequence identity to its human counterpart" [PMID:16672222]. Crystal structures of the mouse enzyme exist (see section 15), and fully conserved Glu96 recognises the ribose ring [PMID:22925580].

## 15. Model Organisms

### Overview

No dedicated knockout-mouse paper was found in the retrieved literature. The only systematic mouse phenotype data come from IMPC database records. Zebrafish has an ortholog but no documented disease model. Other models are in vitro, or an induced lead-poisoning model in calves.

### Mouse: IMPC Nt5c3em1(IMPC)Tcp (database record, model organism)

MGI lists "phenotypes from 1 allele in 1 genetic background" for mouse Nt5c3 (MGI:1927186). It lists 5 endonuclease-mediated, 4 gene-trapped and 2 targeted alleles. The annotated allele is homozygous Nt5c3em1(IMPC)Tcp on C57BL/6NCrl [src:mgi-nd-nt5c3-impc-phenotypes]. IMPC returns 9 significant genotype-phenotype rows, all from the TCP centre [src:impc-nd-nt5c3-tcp-genotype-phenotype].

| Phenotype (MP term) | Statistics | Suggested human-phenotype analogue (HPO) |
|---|---|---|
| increased mean corpuscular volume | p=7.97e-5, effect size 1.47 (linear mixed model) | Not mapped (ID uncertain) |
| increased red blood cell distribution width (3 rows) | p=4.45e-6, 1.72e-12, 4.76e-9; effect sizes 1.36, 1.46, 1.58 | Not mapped (ID uncertain) |
| cataract (Lens Opacity) | Fisher exact, p=1.63e-5, effect size 0.48 | Cataract (HP:0000518) |
| abnormal lens morphology | p=1.08e-5 | Abnormal lens morphology (HP:0000517) |
| enlarged lymph nodes; abnormal skin morphology | p=0.0, effect size 1.0 (supplied data) | Not mapped |

[src:impc-nd-nt5c3-tcp-genotype-phenotype] [src:mgi-nd-nt5c3-impc-phenotypes]. The HPO IDs are suggested mappings from general knowledge, not from the cards.

**Recapitulation and limitations.** None of the nine rows is an anaemia, haemoglobin, reticulocyte or basophilic-stippling term; the only haematology calls are MCV and RDW [src:impc-nd-nt5c3-tcp-genotype-phenotype]. The mouse therefore does not recapitulate the human hemolytic anemia or basophilic stippling in the annotations. The MCV and RDW changes are consistent with an erythroid effect. Cataract, lymph-node and skin findings have no counterpart in the human disease literature. The retrieved records give no detail on assay design, sample size or whether stippling was examined, so absence of an annotation is not shown to mean absence of the phenotype. Rodents also have a second isozyme, UMPH-2 [PMID:6301357]; whether it compensates was not tested in the cards.

### Zebrafish (database record)

ZFIN links nt5c3a to "congenital nonspherocytic hemolytic anemia 8" by human ortholog, but shows "No data available" for experimental disease models, and its phenotype table is empty [src:zfin-nd-nt5c3a-zebrafish-ortholog].

### In vitro models

- **Recombinant human enzyme in E. coli** (in vitro): "yielding a fully active recombinant enzyme, which was purified to homogeneity and extensively characterized" [PMID:15968458]. The enzyme has phosphotransferase activity, and patient-derived mutations were tested by site-directed mutagenesis [PMID:15968458]. Amici 2000 expressed the 286-residue PN-I in E. coli and concluded "We conclude that p36 and PN-I are identical proteins." [PMID:10942414]
- **Patient mutants** (in vitro plus human): four missense mutants (D87V, L131P, N179S, G230R) showed "impaired catalytic properties and/or reduced thermostability" [PMID:15604219]. RBC activity in L131P or G230R homozygotes showed only moderate alteration, suggesting compensation by other nucleotidases [PMID:15604219].
- **Cos-7 expression** (in vitro): in nine Japanese families, "The degradation of P5N with 425C (L142P) was significantly faster than a wild-type control, and proteasome inhibitors restored the stability of L142P." [PMID:15238149] G241R (721C) had lower CMP affinity [PMID:15238149].
- **Crystal structures of mouse enzyme** (in vitro structural): Bitto 2006 solved mouse P5N-1 at 2.35 A, with Mg(II), phosphoenzyme-analog, product-analog and Pb(II) complexes. "Pb(II) binds within the active site in a way that compromises function of the cationic cavity" [PMID:16672222]. Grobosky 2012 reported a 1.74 A structure of catalytically inactivated murine cN-III with UMP bound. It "elucidates how cN-III achieves specificity for pyrimidine 5'-nucleotides and how it selects against purine 5'-nucleotides" [PMID:22925580]. These are structural data on the mouse protein, not mouse disease models.
- **Cell-culture studies** (in vitro): Al-Haj 2018 showed NT5C3A is induced by type I interferons and that "NT5C3A expression required both an intronic IFN-stimulated response element and the IFN-stimulated transcription factor IRF1." "Overexpression of NT5C3A, but not of its catalytic mutants, suppressed IL-8 production by HEK293 cells." NT5C3A raised NAD+ and activated SIRT1 and SIRT6 [PMID:29463777]. This is non-erythroid and not a disease model.
- **Drug metabolism** (in vitro plus wild-type mouse tissue): NT5C3 "catalyzed the dephosphorylation of fludarabine"; MALDI imaging placed NT5C3 peptides in "kidney cortex and colonic mucosa" in wild-type mouse. No knockout, erythrocyte or hemolysis phenotype was reported [PMID:41187513].

### Induced model: lead-poisoned calves

Lead given to calves reduced erythrocyte PY5'N to baseline within 24 hours [PMID:6283951]. This provides an acquired-inhibition comparison (small sample, n=2 lead-treated). Whether it reproduces stippling is not stated in the card.

### Research applications and resources

Current uses are structural and mechanistic enzymology, lead-inhibition mechanism, non-erythroid inflammation signalling and nucleoside-drug metabolism. Resources: MGI (MGI:1927186) [src:mgi-nd-nt5c3-impc-phenotypes]; IMPC [src:impc-nd-nt5c3-tcp-genotype-phenotype]; ZFIN ZDB-GENE-030131-439 [src:zfin-nd-nt5c3a-zebrafish-ortholog]. Not reported in the retrieved literature: any patient-derived knock-in mouse, zebrafish mutant, or rescue or therapeutic study in an animal model.


## Open Questions

These gaps were reported by the retrieval and writing agents, or are sub-questions in the plan that the evidence covered only thinly.

1. **Epidemiology.** No population-based prevalence or incidence estimate exists. Case counts conflict across reviews (about 35 to 60 families, or about 50 to 100 cases), and a "more than 60 families" figure could not be verified in the retrieved sources. Carrier frequency, sex ratio and penetrance have not been studied systematically. Founder alleles outside Japan are not characterised.
2. **Mechanism of haemolysis.** It is not established which consequence of nucleotide accumulation actually shortens red-cell survival. The candidates are G6PD/PPP inhibition, CDP-choline, Mg²⁺/pH changes and ribosome retention. No ultrastructural or modern metabolomic, single-cell or transcriptomic study of P5N-deficient red cells was found. The source of the raised glutathione is also unexplained.
3. **Genotype-phenotype correlation.** Residual activity does not predict severity. One family with a heterozygous in-frame deletion, p.F149del, had haemolysis, which challenges strict recessive inheritance. The modifier effects of UGT1A1, Hb E, α-thalassaemia and G6PD each rest on a single family.
4. **Neurodevelopment.** MONDO mentions rare mild developmental delay and learning difficulties, but no primary report was retrieved to quantify them.
5. **Natural history and outcomes.** No data on survival, mortality, quality of life (EQ-5D, SF-36 or PROMIS), pregnancy or long-term iron overload were found. The benefit of splenectomy is contested, and there are no reports of HSCT, chelation outcomes or cholecystectomy series.
6. **Diagnostics.** The diagnostic yield of NGS specific to NT5C3A, enzyme-assay reference ranges and cut-offs, the effect of transfusion or reticulocytosis on assays, and any newborn, prenatal or cascade-screening experience were not reported.
7. **Therapy.** No disease-modifying or experimental therapy has been tested. The pharmacogenomic relevance of NT5C3A, which dephosphorylates nucleoside-analogue drugs such as Ara-CMP, AZTMP and fludarabine, remains theoretical for patients.
8. **Models.** No published, characterised Nt5c3a-null mouse exists with red-cell nucleotide, stippling or haemolysis data. There is no zebrafish model and no naturally occurring animal disease. Whether the IMPC MCV/RDW and lens phenotypes reflect the human disease is unknown.
9. **Gene-environment interaction.** No study has tested whether lead exposure worsens disease in patients or heterozygous carriers.

## References

- PMID:2832101 Adair et al. 1988. Red cell pyrimidine 5' nucleotidase deficiency: determination of nucleotidase activity and nucleotide content using HPLC. https://pubmed.ncbi.nlm.nih.gov/2832101/ evidence: citations/adair-1988-red-cell-pyrimidine-hplc.md
- PMID:24385739 Agapidou et al. 2012. Co-Existence of Hereditary Pyrimidine 5'-Nucleotidase Deficiency and Heterozygous α-Thalassemia: A Case Presentation. https://pmc.ncbi.nlm.nih.gov/articles/PMC3781615/ evidence: citations/agapidou-2012-coexistence-thalassemia.md
- PMID:19623099 Aksoy et al. 2009. Cytosolic 5'-nucleotidase III (NT5C3): gene sequence variation and functional genomics. https://pubmed.ncbi.nlm.nih.gov/19623099/ ; full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC2763634/ (PMC2763634 XML via eutils efetch db=pmc) evidence: citations/aksoy-2009-nt5c3-gene-sequence.md
- PMID:29463777 Al-Haj et al. 2018. The intracellular pyrimidine 5'-nucleotidase NT5C3A is a negative epigenetic factor in interferon and cytokine signaling. https://pubmed.ncbi.nlm.nih.gov/29463777/ evidence: citations/al-haj-2018-nt5c3a-negative-epigenetic.md
- PMID:24287477 Al-Jafar et al. 2013. Splenectomy complicated by sustained extreme thrombocytosis and extensive portosplenomesenteric vein thrombosis in pyrimidine 5'-nucleotidase deficiency. https://pmc.ncbi.nlm.nih.gov/articles/PMC3847635/ evidence: citations/al-jafar-2013-splenectomy-extreme-thrombocytosis.md
- PMID:26489818 Altounian et al. 2015. Pyrimidine 5'-nucleotidase deficiency associated to a polymalformative syndrome. https://pubmed.ncbi.nlm.nih.gov/26489818/ evidence: citations/altounian-2015-polymalformative-syndrome.md
- PMID:10942414 Amici et al. 2000. Human erythrocyte pyrimidine 5-nucleotidase, PN-I, is identical to p36, a protein associated to lupus inclusion formation in response to alpha-interferon. https://pubmed.ncbi.nlm.nih.gov/10942414/ evidence: citations/amici-2000-pn-i-identical-p36.md
- PMID:11795870 Amici et al. 2002. Human erythrocyte pyrimidine 5'-nucleotidase, PN-I. https://pubmed.ncbi.nlm.nih.gov/11795870/ evidence: citations/amici-2002-human-erythrocyte-pn-i.md
- PMID:15968458 Amici et al. 2005. Evidence for essential catalytic determinants for human erythrocyte pyrimidine 5'-nucleotidase. https://pubmed.ncbi.nlm.nih.gov/15968458/ evidence: citations/amici-2005-catalytic-determinants-pn-i.md
- PMID:12714505 Balta et al. 2003. Molecular characterization of Turkish patients with pyrimidine 5' nucleotidase-I deficiency. https://pubmed.ncbi.nlm.nih.gov/12714505/ evidence: citations/balta-2003-turkish-patients-p5n.md
- PMID:27381654 Barasa et al. 2016. Proteomics reveals reduced expression of transketolase in pyrimidine 5'-nucleotidase deficient patients. https://pubmed.ncbi.nlm.nih.gov/27381654/ evidence: citations/barasa-2016-proteomics-transketolase.md
- PMID:16672222 Bitto et al. 2006. Structure of pyrimidine 5'-nucleotidase type 1. Insight into mechanism of action and inhibition during lead poisoning. https://pubmed.ncbi.nlm.nih.gov/16672222/ evidence: citations/bitto-2006-structure-pyrimidine.md
- PMID:42719883 Bobee et al. 2026. Basophilic Stippling Unmasks Pyrimidine 5′‐Nucleotidase Deficiency in a G6PD‐Deficient Patient. https://pmc.ncbi.nlm.nih.gov/articles/PMC13742364/ evidence: citations/bobee-2026-basophilic-stippling-g6pd.md
- PMID:36434495 Boguslawska et al. 2022. A rare mutation (p.F149del) of the NT5C3A gene is associated with pyrimidine 5'-nucleotidase deficiency. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=36434495 evidence: citations/boguslawska-2022-rare-mutation.md
- PMID:15604219 Chiarelli et al. 2005. Functional analysis of pyrimidine 5'-nucleotidase mutants causing nonspherocytic hemolytic anemia. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=15604219 evidence: citations/chiarelli-2005-functional-analysis.md
- PMID:16522554 Chiarelli et al. 2006. Hereditary erythrocyte pyrimidine 5'-nucleotidase deficiency: a biochemical, genetic and clinical overview. https://pubmed.ncbi.nlm.nih.gov/16522554/ evidence: citations/chiarelli-2006-hereditary-erythrocyte.md
- PMID:16956825 Chiarelli et al. 2006. Two new mutations of the P5'N-1 gene found in Italian patients with hereditary hemolytic anemia: the molecular basis of the red cell enzyme disorder. https://pubmed.ncbi.nlm.nih.gov/16956825/ evidence: citations/chiarelli-2006-two-new-mutations-italian.md
- PMID:18499901 Chiarelli et al. 2008. Molecular basis of pyrimidine 5'-nucleotidase deficiency caused by 3 newly identified missense mutations (c.187T>C, c.469G>C and c.740T>C) and a tabulation of known mutations. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=18499901 evidence: citations/chiarelli-2008-molecular-basis.md
- src:clinvar-nd-nt5c3a-variant-summary Clinvar ClinVar records for NT5C3A (search term NT5C3A[gene]): counts by clinical significance, variation type and review status, and pathogenic/likely pathogenic records. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=NT5C3A[gene]&retmax=500 ; esummary db=clinvar evidence: citations/clinvar-nd-nt5c3a-variant-summary.md
- PMID:2552730 David et al. 1989. Pyrimidine 5'-nucleotidase acquired deficiency in beta-thalassemia: involvement of enzyme-SH groups in the inactivation process. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=2552730&rettype=abstract&retmode=text evidence: citations/david-1989-acquired-deficiency-beta-thalassemia.md
- PMID:1868914 David et al. 1991. Inhibition of hexose monophosphate shunt in young erythrocytes by pyrimidine nucleotides in hereditary pyrimidine 5' nucleotidase deficiency. https://pubmed.ncbi.nlm.nih.gov/1868914/ evidence: citations/david-1991-hmp-shunt-pyrimidine-nucleotides.md
- PMID:6098566 Dvilansky et al. 1984. Haemolytic anaemia due to pyrimidine-5'-nucleotidase deficiency. https://pubmed.ncbi.nlm.nih.gov/6098566/ evidence: citations/dvilansky-1984-haemolytic-anaemia-pyrimidine.md
- PMID:15571242 Escuredo et al. 2004. The genetic basis of the interaction between pyrimidine 5' nucleotidase I deficiency and hemoglobin E. https://pubmed.ncbi.nlm.nih.gov/15571242/ evidence: citations/escuredo-2004-hbe-p5n-genetic-basis.md
- PMID:34627331 Fattizzo et al. 2021. Confounding factors in the diagnosis and clinical course of rare congenital hemolytic anemias. https://pubmed.ncbi.nlm.nih.gov/34627331/ evidence: citations/fattizzo-2021-confounding-factors-rare-cha.md
- PMID:6283951 George et al. 1982. Pyrimidine-specific 5' nucleotidase activity in bovine erythrocytes: effect of phlebotomy and lead poisoning. https://pubmed.ncbi.nlm.nih.gov/6283951/ evidence: citations/george-1982-pyrimidine-5-nucleotidase-bovine-erythrocytes.md
- PMID:6314858 George et al. 1983. Comparison of pyrimidine 5'nucleotidase activity in erythrocytes of sheep, dogs, cats, horses, calves, and Mongolian gerbils. https://pubmed.ncbi.nlm.nih.gov/6314858/ evidence: citations/george-1983-p5n-activity-erythrocytes-species.md
- src:gnomad-nd-nt5c3a-constraint-frequencies Gnomad gnomAD v4 gene constraint (pLI, LOEUF) and allele frequencies of selected NT5C3A variants. https://gnomad.broadinstitute.org/api (GraphQL; query gene(gene_symbol: NT5C3A, reference_genome: GRCh38)) evidence: citations/gnomad-nd-nt5c3a-constraint-frequencies.md
- PMID:22925580 Grobosky et al. 2012. Structural basis of substrate specificity and selectivity of murine cytosolic 5'-nucleotidase III. https://pubmed.ncbi.nlm.nih.gov/22925580/ evidence: citations/grobosky-2012-structural-basis-murine-cn-iii.md
- src:hgnc-nd-hgnc-17820-nt5c3a Hgnc HGNC record for NT5C3A (HGNC:17820), REST fetch by symbol. https://rest.genenames.org/fetch/symbol/NT5C3A evidence: citations/hgnc-nd-hgnc-17820-nt5c3a.md
- PMID:12655113 Hossain et al. 2003. Relation between reticulocyte count and characteristics of erythrocyte 5'-nucleotidase in dogs, cats, cattle and humans. https://pubmed.ncbi.nlm.nih.gov/12655113/ evidence: citations/hossain-2003-reticulocyte-count-erythrocyte-5-nucleotidase.md
- PMID:23384910 Huang et al. 2012. [Genetic detection and enzymatic analyses in α-thalassaemia patients with pyrimidine 5' nucleotidase deficiency]. https://pubmed.ncbi.nlm.nih.gov/23384910/ evidence: citations/huang-2012-alpha-thal-p5n-coexistence.md
- src:impc-nd-nt5c3-tcp-genotype-phenotype Impc IMPC genotype-phenotype calls for Nt5c3 (MGI:1927186), allele Nt5c3em1(IMPC)Tcp, homozygous mice. https://www.ebi.ac.uk/mi/impc/solr/genotype-phenotype/select?q=marker_accession_id:"MGI:1927186 evidence: citations/impc-nd-nt5c3-tcp-genotype-phenotype.md
- PMID:6254920 Ishida et al. 1980. Pyrimidine 5'-nucleotidase deficiency: studies of five cases in two Japanese families. https://pubmed.ncbi.nlm.nih.gov/6254920/ evidence: citations/ishida-1980-five-cases-japanese.md
- PMID:15238149 Kanno et al. 2004. Molecular basis of Japanese variants of pyrimidine 5'-nucleotidase deficiency. https://pubmed.ncbi.nlm.nih.gov/15238149/ evidence: citations/kanno-2004-japanese-p5n-mutations.md
- PMID:41187513 Khan et al. 2025. Fludarabine metabolism by cytosolic 5'-nucleotidase III and its tissue-specific localization mapping using mass spectrometry imaging. https://pubmed.ncbi.nlm.nih.gov/41187513/ evidence: citations/khan-2025-fludarabine-nt5c3-mass-spectrometry-imaging.md
- PMID:35280089 Kirschner et al. 2022. Novel homozygous nonsense mutation in the P5'N-1 coding gene as an alternative cause for hereditary anemia with basophilic stippling. https://pubmed.ncbi.nlm.nih.gov/35280089/ evidence: citations/kirschner-2022-novel-homozygous-nonsense.md
- PMID:30951028 Koker et al. 2019. A New Homozygous Mutation (c.393-394del TA/c.393-394del TA) in the NT5C3 Gene Associated With Pyrimidine-5'-Nucleotidase Deficiency: A Case Report. https://pubmed.ncbi.nlm.nih.gov/30951028/ evidence: citations/koker-2019-new-homozygous-nt5c3.md
- PMID:6525998 Lachant et al. 1984. CDP-choline does not inhibit erythrocyte glycolytic or pentose phosphate pathway enzyme activity. https://pubmed.ncbi.nlm.nih.gov/6525998/ evidence: citations/lachant-1984-cdp-choline-glycolysis.md
- PMID:34547876 Li et al. 2021. [Two novel mutations (c.830A>G, c.252+1G>A) in NT5C3A associated with hereditary pyrimidine 5'-nucleotidase deficiency: two cases report and literature review]. https://pubmed.ncbi.nlm.nih.gov/34547876/ ; full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC8501278/ (PMC8501278 XML via eutils efetch db=pmc) evidence: citations/li-2021-novel-mutations-chinese.md; also citations/li-2021-novel-nt5c3a-variants.md
- PMID:11180800 Lu et al. 2000. Cloning and expression analysis of murine lupin, a member of a novel gene family that is conserved through evolution and associated with Lupus inclusions. https://pubmed.ncbi.nlm.nih.gov/11180800/ evidence: citations/lu-2000-cloning-murine-lupin.md
- PMID:34889365 Luzzatto et al. 2021. Diagnosis and clinical management of enzymopathies. https://pubmed.ncbi.nlm.nih.gov/34889365/ evidence: citations/luzzatto-2021-diagnosis-clinical-management.md
- PMID:11369620 Marinaki et al. 2001. Genetic basis of hemolytic anemia caused by pyrimidine 5' nucleotidase deficiency. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=11369620 evidence: citations/marinaki-2001-genetic-basis.md
- PMID:6262006 Mcmahon et al. 1981. Hereditary haemolytic anaemia due to red cell pyrimidine 5'-nucleotidase deficiency in two Irish families with a note on the benefit of splenectomy. https://pubmed.ncbi.nlm.nih.gov/6262006/ evidence: citations/mcmahon-1981-hereditary-haemolytic-anaemia.md
- src:mgi-nd-nt5c3-impc-phenotypes Mgi Nt5c3 (MGI:1927186) mouse gene detail and phenotype annotations: Nt5c3em1(IMPC)Tcp, MGI. https://www.informatics.jax.org/marker/phenotypes/MGI:1927186 evidence: citations/mgi-nd-nt5c3-impc-phenotypes.md
- src:mondo-undated-0009946-pk5n-deficiency Mondo MONDO:0009946 hemolytic anemia due to pyrimidine 5' nucleotidase deficiency - EBI OLS4 term record. https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0009946 evidence: citations/mondo-undated-0009946-pk5n-deficiency.md
- src:ncbi-gene-51251-nt5c3a Ncbi gene. NT5C3A 5'-nucleotidase, cytosolic IIIA (NCBI Gene 51251) - Gene summary record. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=51251&retmode=json evidence: citations/ncbi-gene-51251-nt5c3a.md
- src:ncbi-nd-nt5c3-gene-orthologs-mouse-rat-dog-cow Ncbi NCBI Gene records for NT5C3/Nt5c3 orthologs: mouse 107569, rat 312373, dog 475277, cattle 511858, human 51251 (esummary). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=107569,312373,475277,511858,51251 evidence: citations/ncbi-nd-nt5c3-gene-orthologs-mouse-rat-dog-cow.md
- src:nih-2023-nct06092346-natural-history-dppmd Nih 2023. A Natural History Study Seeks to Understand the Clinical, Genomic, Pharmacological, Laboratory, and Dietary Determinates of Pyrimidine and Purine Metabolism Disorders. https://clinicaltrials.gov/study/NCT06092346 evidence: citations/nih-2023-nct06092346-natural-history-dppmd.md
- PMID:6091951 Oda et al. 1984. Hemolytic anemia in hereditary pyrimidine 5'-nucleotidase deficiency. II. Effect of pyrimidine nucleotides and their derivatives on glycolytic and pentose phosphate shunt enzyme activity. https://pubmed.ncbi.nlm.nih.gov/6091951/ evidence: citations/oda-1984-p5n-glycolysis-pyrimidine-nucleotides.md
- src:orphanet-2026-orpha35120-hemolytic-anemia Orphanet 2026. Hemolytic anemia due to pyrimidine 5' nucleotidase deficiency (Orphanet ORPHA:35120) - Orphadata cross-referencing record. https://api.orphadata.com/rd-cross-referencing/orphacodes/35120 evidence: citations/orphanet-2026-orpha35120-hemolytic-anemia.md
- PMID:24385797 Ozsoylu et al. 2013. About Pyrimidine 5'-Nucleotidase Deficiency. https://pmc.ncbi.nlm.nih.gov/articles/PMC3878480/ evidence: citations/ozsoylu-2013-about-pyrimidine.md
- PMID:1184742 Paglia et al. 1975. Effects of low-level lead exposure on pyrimidine 5'-nucleotidase and other erythrocyte enzymes. Possible role of pyrimidine 5'-nucleotidase in the pathogenesis of lead-induced anemia. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=1184742&rettype=abstract&retmode=text evidence: citations/paglia-1975-low-level-lead-exposure.md
- PMID:6574471 Paglia et al. 1983. Selective accumulation of cytosol CDP-choline as an isolated erythrocyte defect in chronic hemolysis. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=6574471&rettype=medline&retmode=text evidence: citations/paglia-1983-cdp-choline-accumulation.md
- PMID:3006839 Paglia et al. 1986. Mechanisms of adenosine 5'-monophosphate catabolism in human erythrocytes. https://pubmed.ncbi.nlm.nih.gov/3006839/ evidence: citations/paglia-1986-amp-catabolism-erythrocytes.md
- PMID:28600963 Park et al. 2017. Ultra-performance liquid chromatography-tandem mass spectrometry-based multiplex enzyme assay for six enzymes associated with hereditary hemolytic anemia. https://pubmed.ncbi.nlm.nih.gov/28600963/ evidence: citations/park-2017-uplc-ms-multiplex-enzyme.md
- PMID:39967523 Patir et al. 2025. Pyrimidine-5'-Nucleotidase Deficiency: a New Homozygous NT5C3A Mutation (c.693+1G>A variant). https://pubmed.ncbi.nlm.nih.gov/39967523/ evidence: citations/patir-2025-new-homozygous-nt5c3a.md
- PMID:8375297 Pekrun et al. 1993. [Pyrimidine 5'-nucleotidase deficiency as the congenital cause of nonspherocytic hemolytic anemia]. https://pubmed.ncbi.nlm.nih.gov/8375297/ evidence: citations/pekrun-1993-pyrimidine-5-nucleotidase-deficiency.md
- PMID:9264395 Petersen et al. 1997. A family with chronic haemolysis and selective accumulation of erythrocyte CDP-choline. https://pubmed.ncbi.nlm.nih.gov/9264395/ evidence: citations/petersen-1997-family-erythrocyte-cdp-choline.md
- PMID:2549757 Rechavi et al. 1989. Aplastic crisis due to human B19 parvovirus infection in red cell pyrimidine-5'-nucleotidase deficiency. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=2549757&rettype=abstract&retmode=text evidence: citations/rechavi-1989-aplastic-crisis-parvovirus.md
- PMID:8839873 Rees et al. 1996. Interaction of hemoglobin E and pyrimidine 5' nucleotidase deficiency. https://pubmed.ncbi.nlm.nih.gov/8839873/ evidence: citations/rees-1996-interaction-hbe-p5n.md
- PMID:25153905 Santos et al. 2014. Pyrimidine-5'-nucleotidase Campinas, a new mutation (p.R56G) in the NT5C3 gene associated with pyrimidine-5'-nucleotidase type I deficiency and influence of Gilbert's Syndrome on clinical expression. https://pubmed.ncbi.nlm.nih.gov/25153905/ evidence: citations/santos-2014-campinas-ugt1a-p5n-r56g.md
- PMID:10504847 Seip et al. 1999. [Pyrimidine-5'-nucleotidase deficiency--congenital hemolytic anemia with basophilic stippling of erythrocytes]. https://pubmed.ncbi.nlm.nih.gov/10504847/ evidence: citations/seip-1999-pyrimidine-5-nucleotidase-deficiency.md
- PMID:29904619 Sonaye et al. 2018. A Case Report of Congenital Non-spherocytic Hemolytic Anemia in a Patient from India. https://pmc.ncbi.nlm.nih.gov/articles/PMC5999388/ evidence: citations/sonaye-2018-congenital-non-spherocytic.md
- PMID:6301357 Swallow et al. 1983. Isozymes of rodent 5'-nucleotidase: evidence for two independent structural loci Umph-1 and Umph-2. https://pubmed.ncbi.nlm.nih.gov/6301357/ evidence: citations/swallow-1983-isozymes-rodent-5-nucleotidase.md
- PMID:6296865 Swanson et al. 1983. 31P NMR study of erythrocytes from a patient with hereditary pyrimidine-5'-nucleotidase deficiency. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=6296865&rettype=medline&retmode=text evidence: citations/swanson-1983-31p-nmr-erythrocytes.md
- PMID:6320931 Swanson et al. 1984. Identification of cytidine diphosphodiesters in erythrocytes from a patient with pyrimidine nucleotidase deficiency. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=6320931&rettype=medline&retmode=text evidence: citations/swanson-1984-cytidine-diphosphodiesters.md
- PMID:6289944 Tomoda et al. 1982. Hemolytic anemia in hereditary pyrimidine 5'-nucleotidase deficiency: nucleotide inhibition of G6PD and the pentose phosphate shunt. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=6289944&rettype=medline&retmode=text evidence: citations/tomoda-1982-nucleotide-inhibition-g6pd.md
- src:uniprot-nd-q9h0p0-nt5c3a Uniprot UniProt/Swiss-Prot entry Q9H0P0 (5NT3A_HUMAN, Cytosolic 5'-nucleotidase 3A): function, subcellular location, disease, GO terms. https://rest.uniprot.org/uniprotkb/Q9H0P0.txt evidence: citations/uniprot-nd-q9h0p0-nt5c3a.md
- PMID:4372252 Valentine et al. 1974. Hereditary hemolytic anemia with human erythrocyte pyrimidine 5'-nucleotidase deficiency. https://pubmed.ncbi.nlm.nih.gov/4372252/ evidence: citations/valentine-1974-hereditary-hemolytic.md
- PMID:965496 Valentine et al. 1976. Lead poisoning: association with hemolytic anemia, basophilic stippling, erythrocyte pyrimidine 5'-nucleotidase deficiency, and intraerythrocytic accumulation of pyrimidines. https://pubmed.ncbi.nlm.nih.gov/965496/ evidence: citations/valentine-1976-lead-poisoning.md
- PMID:10916681 Vives et al. corrons. Chronic non-spherocytic haemolytic anaemia due to congenital pyrimidine 5' nucleotidase deficiency: 25 years later. https://pubmed.ncbi.nlm.nih.gov/10916681/ evidence: citations/vives-corrons-2000-chronic-non.md
- PMID:22078096 Warang et al. 2012. A new simple approach for the determination of pyrimidine 5'-nucleotidase activity in human erythrocytes using an ELISA reader. https://pubmed.ncbi.nlm.nih.gov/22078096/ evidence: citations/warang-2012-p5n-elisa-reader.md
- PMID:41217551 Xie et al. 2025. The application of next-generation sequencing technology in congenital haemolytic anaemia: a systematic review and meta-analysis. https://pubmed.ncbi.nlm.nih.gov/41217551/ evidence: citations/xie-2025-ngs-congenital-haemolytic-anaemia.md
- PMID:16611302 Zanella et al. 2006. Hereditary pyrimidine 5'-nucleotidase deficiency: from genetics to clinical manifestations. https://pubmed.ncbi.nlm.nih.gov/16611302/ evidence: citations/zanella-2006-hereditary-pyrimidine.md
- src:zfin-nd-nt5c3a-zebrafish-ortholog Zfin ZFIN gene record nt5c3a (ZDB-GENE-030131-439), zebrafish ortholog of NT5C3A. https://zfin.org/ZDB-GENE-030131-439 evidence: citations/zfin-nd-nt5c3a-zebrafish-ortholog.md


## Artifacts

- [PLAN.md](Pyrimidine_5_Nucleotidase_Deficiency-deep-research-claude_managed_artifacts/PLAN.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 71 |
| Resolved | 71 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 158 |
| Quoted claims found in source | 157 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 9 |
| References weighed for topical relevance | 71 |
| On topic | 46 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:6283951` *(abstract only)*: "The erythrocytes from 4 healthy calves had much lower activity (mean of 7.1 +/- 1.6 nmols of [14C]cytidine monophosphate hydrolyzed/min/g of hemoglobin) than has been reported for human erythrocytes."
  - closest text in source: "The erythrocytes from 4 healthy calves had much lower activity (mean of 7.1 +/- 1.6 nmols of [14C]cytidine monophosphate hydrolyzed/min/g of hemoglobin) than has been reported for human erythrocytes."

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:42719883`: "may have contributed to increased red blood cell fragility, thereby exacerbating the hemolytic phenotype of the P5N deficiency."
  - Reference resolved but exposes no abstract or full text to search
- `PMID:42719883`: "may also be seen in conditions such as lead poisoning or myelodysplastic syndromes"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:42719883`: "may have contributed to increased red blood cell fragility, thereby exacerbating the hemolytic phenotype"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:42719883`: "is not specific to P5N deficiency"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:24385739`: "several reports in the literature concerning reduced P5N reactivity in patients with intermediate and heterozygous β-thalassemia"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:42719883`: "Physical examination showed splenomegaly."
  - Reference resolved but exposes no abstract or full text to search
- `PMID:42719883`: "is not specific to P5N deficiency and may also be seen in conditions such as lead poisoning or myelodysplastic syndromes"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:42719883`: "to monitor for potential iron overload."
  - Reference resolved but exposes no abstract or full text to search
- `PMID:42719883`: "to monitor for potential iron overload."
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 63 |
| Resolved | 57 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Terms whose name was checked | 13 |
| Terms named correctly | 12 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0009946` (6 mentions) - the report calls it "MONDO"; MONDO calls it **hemolytic anemia due to pyrimidine 5' nucleotidase deficiency**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MGI:1927186` - called "src:impc-nd-nt5c3-tcp-genotype-phenotype Impc IMPC genotype-phenotype calls for Nt5c3", "src:mgi-nd-nt5c3-impc-phenotypes Mgi Nt5c3"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `GARD`, `OD260`, `MGI`.
