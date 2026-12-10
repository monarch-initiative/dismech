---
provider: claude_managed
model: claude-opus-5-5
cached: false
start_time: '2026-12-03T13:51:41.050463'
end_time: '2026-12-03T14:16:14.877600'
duration_seconds: 1473.83
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Severe Congenital Neutropenia 1, Autosomal Dominant
  mondo_id: MONDO:0042490
  category: Mendelian
  causal_genes: ELANE
  omim_id: OMIM:202700
  synonyms: neutropenia, severe congenital 1, autosomal dominant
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
    max_cost_usd: 20.0
    allowed_hosts: []
    max_repair_rounds: 2
    poll_interval: 15.0
    timeout: 3600
    delete_session: false
run_metadata:
  session_id: sesn_01JHP8DwFCYX7j3Bqpe3gYuU
  agent_id: agent_014QKnt2c3fVQLMzhikgFBPw
  agent_version: 1
  environment_id: env_01TXnfP2yEnQ4mfZYM9Jft1X
  retriever_model: claude-haiku-5-5
  writer_model: claude-sonnet-5-5
  stop_reason: end_turn
  outcome_result: satisfied
  workflow_runs: 3
  tool_calls: 33
  outcome_iterations: 1
  grader_explanation: "An independent grader found all criteria met:\n\n- Research\
    \ report rubric (evidence, traceable/aligned citations, relevance, structure,\
    \ coverage) (met): I checked the files directly. There are 157 evidence files,\
    \ and each has frontmatter (key, title, identifiers, source_url) followed by the\
    \ retrieved abstract or record text, not a summary. The PubMed URLs match their\
    \ PMIDs. A script found 107 distinct identifiers cited in the body of REPORT.md\
    \ (PMIDs and src: keys), and all of them map to an evidence file. All 236 quotations\
    \ of the form \"...\" [ID] appear word for word in the cited evidence bodies.\
    \ I checked these numbers against their sources: sepsis mortality 0.9%/yr, MDS/AML\
    \ 21% at 10 y, and the hazard rising from 2.9% to 8.0%/yr (PMID:16497969); the\
    \ 2.3%/yr plateau (PMID:20456363); EBMT 3-year OS 82% (PMID:26185129); sperm mosaicism\
    \ 46.01%; Iran 4 ELANE of 27 (PMID:23454784); 11.3% of 670 congenital patients\
    \ and median age 16.2 y (PMID:35476051); gnomAD pLI 0.006; 13% after 8 y (PMID:12555210);\
    \ French registry 2.7%. All of them match. The report states where sources disagree:\
    \ the rising versus plateauing MDS/AML hazard, ELANE status versus the G214R/C151Y\
    \ high-risk variants, conflicting G-CSF dose\u2013risk data, and the no-UPR findings\
    \ in several models. It labels pooled-genotype data throughout. The structure\
    \ follows the 15-section template the task requires, which takes precedence over\
    \ the 6\u20138-section guideline. It has an introduction with a summary that names\
    \ ELANE and states the interpretation (SCN1 versus SCN2\u20134 and allelic cyclic\
    \ neutropenia), ontology term tables, the ordered causal chain the task asks for\
    \ in Section 6, an Open Questions section, and a References section that gives\
    \ each source's identifier, full citation and evidence file. I sampled about 12\
    \ findings cards (Klimiankou, Babol-Pokora, Dobrewa, Findik, Caka, Beaupain, Evans,\
    \ Belaaouaj, Choi and others), and their key findings appear in the report: 0.01%\
    \ detection, 43% ELANE in Poland, 36% antibody positivity, PRECISE base editing,\
    \ 12.9% mortality, pegfilgrastim bone pain, TREC and Gram-negative sepsis in knockout\
    \ mice. All 11 plan sub-questions are answered, and gaps are explicitly set aside\
    \ in Open Questions. Minor flaws, not enough to lower the score: the bullet summary\
    \ in the introduction has no inline citations, although the same content is cited\
    \ in the body. It also says adults reported worse 'depression than controls',\
    \ but the Michniacki source compares depression with children, not controls. The\
    \ body text states this correctly."
  input_tokens: 922
  output_tokens: 639767
  cache_read_input_tokens: 24355795
  web_search_requests: 13
  web_fetch_requests: 0
  list_cost_usd: 7.15
  active_seconds: 4096.4490000000005
  evidence_check:
    evidence_files: 110
    cited_identifiers: 94
    cited_without_evidence: []
    quotes_checked: 223
    quotes_anchored: 223
    unanchored_quotes: []
  repair_rounds: 1
  repair_history:
  - evidence_files: 13
    cited_identifiers: 93
    cited_without_evidence:
    - PMC:PMC10065839
    - PMC:PMC12001981
    - PMID:10581030
    - PMID:11001877
    - PMID:11519978
    - PMID:11957196
    - PMID:12384420
    - PMID:12387964
    - PMID:12555210
    - PMID:12897784
    - PMID:14962902
    - PMID:15642668
    - PMID:16497969
    - PMID:16584360
    - PMID:16822461
    - PMID:17053055
    - PMID:17436313
    - PMID:18028488
    - PMID:19618456
    - PMID:19775295
    - PMID:20301705
    - PMID:20331518
    - PMID:20456363
    - PMID:20582973
    - PMID:21285438
    - PMID:21595885
    - PMID:21796505
    - PMID:22080845
    - PMID:22371884
    - PMID:22624626
    - PMID:23454784
    - PMID:23463630
    - PMID:24184683
    - PMID:24523240
    - PMID:24997149
    - PMID:25162927
    - PMID:25284454
    - PMID:25427142
    - PMID:25642312
    - PMID:26185129
    - PMID:26193632
    - PMID:27485710
    - PMID:28593997
    - PMID:28754797
    - PMID:28875503
    - PMID:29230955
    - PMID:30386760
    - PMID:30592023
    - PMID:31248972
    - PMID:32299910
    - PMID:32325141
    - PMID:33415666
    - PMID:33456332
    - PMID:33587282
    - PMID:33968054
    - PMID:34340247
    - PMID:34968504
    - PMID:36734404
    - PMID:36897312
    - PMID:37008163
    - PMID:37053506
    - PMID:38286463
    - PMID:38556793
    - PMID:38600884
    - PMID:39436283
    - PMID:39499404
    - PMID:39560992
    - PMID:39653038
    - PMID:40092100
    - PMID:40242664
    - PMID:41383606
    - PMID:41384228
    - PMID:41438873
    - PMID:41560052
    - PMID:42178347
    - PMID:42310651
    - PMID:42817075
    - PMID:8490166
    - PMID:9386665
    - PMID:9585238
    quotes_checked: 223
    quotes_anchored: 21
citation_count: 110
reference_validation:
  total_references: 98
  verified: 98
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 223
  quotes_valid: 192
  quotes_unsupported: 31
  unsupported_quote_references:
  - PMID:33968054
  - PMID:35476051
  - PMID:37008163
  - PMID:21595885
  - PMID:40242664
  relevance_assessed: 98
  on_topic: 84
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 73
  verified: 62
  not_found: 0
  obsolete: 0
  unverifiable: 11
  confabulation_rate: 0.0
  labels_checked: 20
  labels_matching: 15
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0042490
    reported_labels:
    - MONDO
    - src:orphanet-2026-orphadata-elane-disorders
    ontology_label: neutropenia, severe congenital, 1, autosomal dominant
  - term_id: DOID:0080625
    reported_labels:
    - src:mondo-2026-mondo-0042490-scn1
    ontology_label: severe congenital neutropenia 1
  - term_id: HP:0002718
    reported_labels:
    - Sign/symptom
    ontology_label: Recurrent bacterial infections
  labels_variant: 2
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  - Chr10
  - OMIA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  claude_managed: 1
artifacts:
- filename: PLAN.md
  path: Severe_Congenital_Neutropenia_1_Autosomal_Dominant-deep-research-claude_managed_artifacts/PLAN.md
  media_type: text/plain
  source: claude_managed
  data_storage_id: file_01NPdpikpFKQwcwpWzwkthmF
  description: null
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Severe Congenital Neutropenia 1, Autosomal Dominant
- **MONDO ID:** MONDO:0042490 (if available)
- **Causal gene(s):** ELANE
- **OMIM:** OMIM:202700
- **Synonyms:** neutropenia, severe congenital 1, autosomal dominant
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Severe Congenital Neutropenia 1, Autosomal Dominant** covering all of the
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

# Severe Congenital Neutropenia 1, Autosomal Dominant (SCN1; ELANE-related severe congenital neutropenia): Disease Characteristics Review

**Target:** MONDO:0042490 · OMIM:202700 · causal gene **ELANE** (neutrophil elastase; HGNC:3309; OMIM *130130; chromosome 19p13.3) · Category: Mendelian

## Introduction and scope

This review covers severe congenital neutropenia 1, autosomal dominant (SCN1), the form of severe congenital neutropenia caused by heterozygous pathogenic variants in **ELANE**, the gene for neutrophil elastase. The disease was researched by its identifiers (MONDO:0042490, OMIM:202700) and by its causal gene. It was kept separate from the similarly numbered SCN entries caused by other genes: SCN2 (GFI1), SCN3 (HAX1, the original "Kostmann" family), SCN4 (G6PC3) and others. Cyclic neutropenia (OMIM:162800) is allelic: it is also caused by ELANE variants. It is discussed where it shares mechanisms, differential diagnosis or genotype–phenotype data with SCN1, and is not reviewed for its own sake.

**How to read this review.** Many clinical figures in this field come from registries that pool every SCN genotype. These include the Severe Chronic Neutropenia International Registry (SCNIR), the French registry, the EBMT and national cohorts. The sections say each time whether a number is ELANE-specific or pooled. Citations are given as PMIDs, or, for database records without a PMID, as `src:<evidence-file key>`. The full text behind each citation is saved in `citations/`. Quotations are verbatim from the saved source text. Ontology term IDs that are not taken from a cited record (HPO, GO, CL, UBERON, CHEBI, NCIT) are labelled as suggestions for curator verification.

### Summary of findings

- **Genetics.** SCN1 is caused by heterozygous ELANE variants, either inherited or de novo, that act through a dominant, toxic gain-of-function. ELANE has 5 exons and encodes a 267-aa serine protease stored in azurophil granules.
  - The variants are mostly missense, but splice, frameshift, nonsense, in-frame and start-codon variants also occur. More than 230 have been described.
  - Haploinsufficiency is argued against: whole-gene deletion causes no neutropenia, and gnomAD shows no loss-of-function constraint (pLI 0.006).
  - ELANE accounts for about 34–56% of SCN in registries from Europe, North America and Israel (Sweden, North America, Poland, Israel). Its share is lower in consanguineous populations, where autosomal recessive HAX1 and G6PC3 forms predominate (Iran 4/27 and 4/37).
  - Paternal germline mosaicism is documented, with 18% and 46.01% of sperm carrying the variant in two families.
- **Mechanism.** The evidence points to three non-exclusive branches, all leading to death and maturation arrest of promyelocytes in the bone marrow:
  - mutant elastase misfolds and triggers the unfolded protein response (UPR) and apoptosis;
  - mutant elastase is mislocalized through AP3-dependent trafficking;
  - start-codon variants cause alternative translation into truncated elastase, which aggregates.

  The evidence is partly contradictory. Mouse knock-ins are not neutropenic, and one inducible cell model showed arrested differentiation without UPR. A separate, treatment-era branch leads to leukemia, through acquired CSF3R mutations followed by RUNX1 mutations.
- **Clinical picture.** Onset is at birth or in infancy, with profound neutropenia and infections. Omphalitis may be the first sign; skin abscesses, pneumonia and sepsis follow. Other features are:
  - oral ulcers and periodontitis, which is more severe in ELANE than in HAX1 patients in a Swedish series;
  - monocytosis and eosinophilia;
  - osteopenia/osteoporosis, in up to half of patients in pooled SCN cohorts.

  Quality-of-life data are sparse and not ELANE-specific. Adults with chronic severe neutropenia reported worse quality of life, fatigue, physical and cognitive function and pain than controls, and worse depression scores than affected children [PMID:33587282].
- **Diagnosis.** Diagnosis rests on the absolute neutrophil count (ANC), serial counts to exclude cycling, and a bone marrow that shows promyelocyte/myelocyte maturation arrest. ELANE sequencing comes first, then NGS panels or exomes (2023 EHA/EuNet guideline). Antineutrophil antibodies can be falsely positive in ELANE patients and should not delay genetic testing.
- **Prognosis.** In SCNIR (pooled SCN on G-CSF), sepsis mortality was about 0.9% per year, and the cumulative MDS/AML incidence was 21% at 10 years. The MDS/AML hazard plateaus at about 2.3% per year after 10 years. The French registry reported lower rates, and GeneReviews gives 15–25% at 15 years.
  - ELANE mutation status alone did not change MDS/AML risk in one SCNIR analysis (36% vs 25% at 15 years, P = 0.96). However, G214R and C151Y are reported as high-risk variants.
  - Poor response to G-CSF and high G-CSF doses mark the worst outcomes.
- **Treatment.** G-CSF (filgrastim) is first-line, and more than 90% of pooled SCN patients respond. ELANE patients, and especially those with start-codon variants, may respond poorly.
  - Hematopoietic stem cell transplantation (HSCT) is the only cure: 3-year overall survival was 82% in the EBMT series (pooled SCN, n = 136).
  - Gene editing and cell-permeable elastase inhibitors restore granulopoiesis in iPSC, HSPC and zebrafish models, but no ELANE-specific clinical trial was found. These approaches include CRISPR knockout, ELANE promoter editing (MILESTONE), adenine base editing and allele-specific repair; the inhibitors include sivelestat and MK0339 (alvelestat).
- **Prevention and models.** Prevention consists of genetic counselling, prenatal testing or preimplantation genetic testing (PGT), infection prophylaxis, vaccination with inactivated vaccines, and annual marrow and NGS surveillance for clonal evolution.
  - No mouse model reproduces the neutropenia. Patient-derived iPSC systems are the main disease models.
  - Canine cyclic hematopoiesis in gray collies is caused by AP3B1, not ELANE. It is a trafficking phenocopy, not a natural ELANE disease.

## 1. Disease Information

### Overview
Severe congenital neutropenia 1, autosomal dominant (SCN1; MONDO:0042490; OMIM:202700) is caused by heterozygous pathogenic variants in *ELANE*, which encodes neutrophil elastase (HGNC:3309; chromosome 19p13.3) [src:ncbi-gene-2026-elane-1991; src:orphanet-2026-orphadata-elane-disorders]. GeneReviews states that "ELANE-related neutropenia includes congenital neutropenia and cyclic neutropenia, both of which are primary hematologic disorders" [PMID:20301705]. Cyclic neutropenia (OMIM:162800) is therefore allelic. Inheritance is autosomal dominant: "One parent of a proband is usually affected." [PMID:20301705]. De novo variants occur at an unknown frequency, and omphalitis soon after birth may be the first sign [PMID:20301705]. Diagnosis rests on suggestive clinical findings plus a heterozygous pathogenic *ELANE* variant [PMID:20301705].

*ELANE* is the most frequent single cause, not the only one. MedlinePlus says "About half of all cases of severe congenital neutropenia are caused by variants in the" [src:medlineplus-2026-severe-congenital-neutropenia] ELANE gene, with roughly 10% due to HAX1 (same source). A North American repository found "Mutations of ELANE were found in 90 of 162 patients (55.6%)." [PMID:19775295] It also found that "no mutations of HAX1 were detected" [PMID:19775295]. By 2017, "24 distinct genes have been associated with CN" [PMID:28875503].

### Key identifiers
| Resource | Identifier | Note |
|---|---|---|
| OMIM | 202700 (disease); 130130 (gene) | Cross-referenced by MONDO and Orphanet [src:mondo-2026-mondo-0042490-scn1; src:orphanet-2026-orphadata-elane-disorders] |
| MONDO | MONDO:0042490 | Cross-references MeSH C565969, UMLS C1859966, MedGen 348506, GARD 0025849, DOID:0080625 [src:mondo-2026-mondo-0042490-scn1] |
| MeSH | C565969 | Supplementary record, mapped to D009503 with the genetics qualifier [src:nlm-mesh-2026-c565969-neutropenia-severe-congenital] |
| Orphanet | ORPHA:486 | *ELANE*, germline, status Assessed; ICD-10 D70, ICD-11 4B00.00, UMLS C4749612, GARD 9558 [src:orphanet-2026-orphadata-elane-disorders] |
| Orphanet (related) | ORPHA:2686 cyclic neutropenia (OMIM:162800, *ELANE*); ORPHA:42738 SCN (clinical group) | [src:orphanet-2026-orphadata-elane-disorders] |
| Gene | HGNC:3309; GeneID 1991; 19p13.3 | Aliases include ELA2, HLE, HNE, SCN1 [src:ncbi-gene-2026-elane-1991] |

**Mappings to flag**
- *MONDO:* Orphanet maps ORPHA:486 to MONDO:0008742, not MONDO:0042490 [src:orphanet-2026-orphadata-elane-disorders]. Curators should reconcile the two.
- *OMIM:* ORPHA:486 also lists OMIM 257100, 613107 and 619813 besides 202700. This suggests a broader grouping than SCN1, and the retrieved sources do not say what those entries are [src:orphanet-2026-orphadata-elane-disorders].
- *ICD-10:* Orphanet gives D70, not the more specific D70.0, which appears in no retrieved source and is unverified. ICD-11 4B00.00 is shared by several entities, including cyclic neutropenia (ORPHA:2686) and Kostmann syndrome (ORPHA:99749) [src:orphanet-2026-orphadata-elane-disorders].
- *MeSH:* the scope note reads "PROM mutation in the neutrophil elastase gene ELANE" [src:nlm-mesh-2026-c565969-neutropenia-severe-congenital], which is terse and unexplained.

### Synonyms and historical usage
MONDO synonyms are 'SCN1' and the spelled-out OMIM title [src:mondo-2026-mondo-0042490-scn1]. Orphanet's name is *autosomal dominant severe congenital neutropenia*. MedlinePlus lists Kostmann disease, congenital agranulocytosis and infantile genetic agranulocytosis as other names for SCN generally [src:medlineplus-2026-severe-congenital-neutropenia].

'Kostmann' is a historical label and should not be equated with SCN1. Orphanet lists Kostmann syndrome separately (ORPHA:99749), with the synonym 'Severe congenital neutropenia type 3', and maps it to OMIM:610738. The retrieval notes identifies that as the autosomal recessive HAX1 disorder, but the Orphanet extract does not name the gene [src:orphanet-2026-orphadata-elane-disorders]. The label has still been used loosely: one surviving member of the original Kostmann family had "a heterozygous mutation in the neutrophil elastase gene" [PMID:16584360].

### Provenance of knowledge
Registry-derived individual patient data underlie most clinical numbers. These include the SCN International Registry (307 patients with 104 distinct *ELANE* mutations [PMID:25427142]; 1752 patients, 333 congenital with *ELANE* mutations [PMID:35476051]), the French registry (143 ELANE-related patients, 94 SCN and 49 cyclic [PMID:34340247]) and the Canadian registry [PMID:42817075]. Many registry totals pool genotypes or neutropenia types, and later sections label this. Aggregated resources (GeneReviews, MedlinePlus, Orphanet, MONDO, MeSH, HPO) supply disease-level statements. The HPO set for OMIM:202700 has 12 terms with no frequencies [src:hpo-2026-omim-202700-annotations]. The MedlinePlus incidence estimate of 1 in 200,000 individuals is a disease-level figure for SCN overall, not *ELANE*-specific [src:medlineplus-2026-severe-congenital-neutropenia].


## 2. Etiology

### Disease causal factors

Severe congenital neutropenia 1, autosomal dominant (SCN1; MONDO:0042490; OMIM:202700) is caused by heterozygous pathogenic variants in *ELANE*, the gene for neutrophil elastase. The Nature Reviews Disease Primers review states that "The most frequent pathogenic defects are autosomal dominant mutations in ELANE, which encodes neutrophil elastase" [PMID:28593997]. UniProt (database record) likewise states that the disease "is caused by variants affecting the gene represented in this" entry [src:uniprot-2026-p08246-elne-human]. In a registry study of 25 congenital neutropenia patients, 22 carried "18 different heterozygous mutations" in the gene, then called ELA2 [PMID:11001877]. The mechanism is not simple loss of enzyme: whole-gene deletion does not cause neutropenia, and the authors of a review state that biallelic loss of function argues against haploinsufficiency ("This excludes the NE haploinsufficiency as a pathomechanism of SCN") [PMID:33968054]. Most variants instead alter protein structure so that it misfolds [src:medlineplus-elane-gene-summary]. Section 6 covers the causal chain; the mechanisms "are not fully understood" [PMID:28593997].

### Genetic risk factors

**Causal variants.** Heterozygous missense variants dominate, with frameshift, nonsense, in-frame indel and splice variants also described; more than 230 *ELANE* mutations are in genetic databases [PMID:33968054]. In a German cohort *ELANE* mutations were found in 162 of 395 (41%) congenital neutropenia patients and 51 of 92 (55%) cyclic neutropenia patients [PMID:23463630]. Cyclic neutropenia (OMIM 162800) is allelic.

**High-risk variants for progression.** In the SCNIR-derived review, "Specific mutations (i.e. G214R or C151Y) had a high risk for evolution to AML" [PMID:25427142]. Counter-evidence: the same review reports that "one of the 'benign' mutations was associated with two cases of acute myeloid leukemia" [PMID:25427142]. The German cohort concluded that "Specific ELANE mutations have limited predictive value for leukemogenesis; the risk for leukemia was correlated with disease severity rather than with occurrence of an ELANE mutation" [PMID:23463630]. In an SCNIR cohort (n=82) on long-term G-CSF, "There was no significant difference in the risk of MDS/AML in patients with mutant versus wild-type ELA2" (cumulative incidence at 15 years 36% vs 25%, P=0.96) [PMID:18028488]. The germline genotype therefore only partly stratifies leukaemia risk, and the cohorts disagree. The German cohort did report that acquired *CSF3R* mutations, malignant transformation and the need for stem cell transplantation were significantly more frequent in *ELANE*-mutant than in mutation-negative patients [PMID:23463630].

**Modifier genes.** Direct evidence is limited. A kindred with the same S97L variant in one cyclic and seven SCN patients led the authors to infer "a role for modifying genes in determination of congenital neutropenia disease phenotypes" [PMID:20582973]. No specific modifier gene is identified in the retrieved sources.

**Acquired somatic mutations.** Acquired *CSF3R* and later *RUNX1* mutations are risk factors for leukaemic progression, not for the neutropenia itself. *CSF3R* mutations were found in 18 of 23 (78%) congenital neutropenia patients with signs of malignant transformation, and are "not a necessary condition" but "highly predictive" [PMID:16985178]. *RUNX1* mutations were present in 20 of 31 (64.5%) congenital neutropenia patients who developed leukaemia/MDS, and 80.5% of those also had acquired *CSF3R* mutations; the authors describe them as late events [PMID:24523240]. Highly clonal *CSF3R* haematopoiesis "did not inevitably show a rapid progression to leukemia" [PMID:16985178]. These cohorts pool congenital neutropenia genotypes and are not ELANE-specific.

### Environmental risk factors

None is established for the neutropenia. The condition is monogenic [PMID:21595885]. G-CSF treatment exposure is discussed as a risk factor for MDS/leukaemia (below and Section 5).

### Protective factors

No genetic or environmental protective factor has been established in the retrieved sources. Two related observations are prognostic associations rather than proven protection: p.Ser126Leu and p.Pro139Leu "are associated with a good prognosis" [PMID:33968054], and SCN patients who responded well to G-CSF had lower 10-year MDS/AML (11%) and sepsis death (4%) than less-responsive patients (40% and 14%) [PMID:16497969].

### Gene-environment interactions

*G-CSF exposure x genotype.* In the French registry (231 patients, all SCN/neutropenia types pooled, not ELANE-specific), risk factors for MDS/AL were "the diagnostic category, the severity of neutropenia, younger age at diagnosis, and strong exposure to G-CSF" [PMID:15642668]. In the SCNIR cohort (374 SCN, not ELANE-specific), MDS/AML hazard rose "from 2.9% per year after 6 years to 8.0% per year after 12 years on G-CSF" [PMID:16497969]. Because dose tracks disease severity, whether G-CSF itself is causal is unresolved; evidence strength is low to moderate (observational registries). No retrieved sources test an ELANE-variant x G-CSF interaction directly.

*Infection exposure.* Neutropenic hosts have infection risk, and p.Gly214Arg (about 5% of a French ELANE registry of 143) "was associated with infections but not the overall genotype" [PMID:34340247]. No retrieved source gives a formal gene x infection-exposure analysis.


## 3. Phenotypes

This section covers SCN1 (*ELANE*), noting cyclic neutropenia where it differs. Many numbers come from cohorts that pool SCN genotypes or all chronic neutropenia, and each is labelled. The HPO annotation set for OMIM:202700 has 12 terms, all with an empty frequency field, so HPO does not quantify how common each feature is [src:hpo-2026-omim-202700-annotations].

### Summary table
| Phenotype | Type | HPO term (from HPO record) | Onset | Frequency among affected | Source |
|---|---|---|---|---|---|
| Neutropenia / agranulocytosis | Lab abnormality | HP:0001875; HP:0005541 | Congenital onset (HP:0003577 on the HPO annotation) | Defining feature; pre-G-CSF mean ANC 0.34 x10^9/L (pooled) | [src:hpo-2026-omim-202700-annotations; PMID:12555210] |
| Recurrent bacterial infections | Sign/symptom | HP:0002718 | Infantile (HP:0003593) | Not quantified in HPO; pooled data below | [src:hpo-2026-omim-202700-annotations] |
| Omphalitis | Sign | none in HPO record | Immediately after birth | May be the first sign; no percentage given | [PMID:20301705] |
| Gingivitis / periodontitis, oral ulcers | Sign/symptom | none in HPO record; suggested HP:0000230, HP:0000704, HP:0000155 | Often early childhood | Small series only | [PMID:16584360; PMID:21796505] |
| Increased monocytes; increased eosinophils | Lab abnormality | HP:0012311; HP:0001880 | Not given | Not quantified | [src:hpo-2026-omim-202700-annotations] |
| Osteopenia / osteoporosis | Sign | none in HPO record; suggested HP:0000938, HP:0000939 | Before G-CSF in some | 15/30 (SCN); about 40% (MedlinePlus, SCN overall) | [PMID:9386665; src:medlineplus-2026-severe-congenital-neutropenia] |
| MDS / AML | Neoplasm | HP:0004845 (acute monocytic leukemia); suggested HP:0002863, HP:0004808 | Median 16.2 y at diagnosis (pooled SCNIR) | 11.3% of 670 congenital patients (pooled genotypes) | [src:hpo-2026-omim-202700-annotations; PMID:35476051] |
| Anemia; thrombocytosis; growth abnormality; raised immunoglobulin | Lab/sign | HP:0001903; HP:0001894; HP:0001507; HP:0010702 | Not given | Not quantified | [src:hpo-2026-omim-202700-annotations] |

### Neutropenia
Neutropenia is the defining laboratory abnormality. HPO annotates decreased total neutrophil count (HP:0001875, onset HP:0003577) and congenital agranulocytosis (HP:0005541) [src:hpo-2026-omim-202700-annotations]. The retrieved sources give no diagnostic ANC cut-off. In 853 registry patients on G-CSF, "G-CSF treatment increased the ANC overall from 0.34 x 10(9)/L +/- 0.018 pre-treatment to 3.70 x 10(9)/L +/- 0.18 during the first year of treatment." [PMID:12555210]. This registry pools congenital, cyclic and idiopathic neutropenia. Cyclic neutropenia, by contrast, "is usually diagnosed within the first year of life based on approximately three-week intervals of fever and oral ulcerations" [PMID:20301705].

The same *ELANE* variant can give different phenotypes. In one kindred, "One patient with CN had the same S97L ELANE mutation as seven patients with the SCN phenotype." [PMID:20582973]. Here CN means cyclic neutropenia, and the authors invoke modifying genes, so variant identity alone does not fix severity [PMID:20582973]. In the SCNIR, "All frame-shift mutations (19/19) were associated with the SCN." [PMID:25427142].

### Infections
*Human clinical evidence.* "In congenital neutropenia, omphalitis immediately after birth may be the first sign" [PMID:20301705]. HPO lists recurrent bacterial infections with infantile onset [src:hpo-2026-omim-202700-annotations]. Infection data in the retrieved sources mostly pool aetiologies.
- *Turkish single-centre cohort (109 chronic neutropenia patients, all causes; ELANE n=10 of 69 genetically diagnosed):* presenting symptoms were "upper respiratory tract infections(URTI)(31.1%), oral aphthae(23.6%), skin infections(23.6%), pneumonia(20.8%), and recurrent abscesses(12.3%)." [PMID:39499404] During follow-up, pneumonia occurred in 33% and skin infections in 25.6% [PMID:39499404].
- *Canadian registry (89 genetic or suspected genetic neutropenia; 27 SCN; ELANE the commonest gene, n=30):* "Febrile neutropenia occurred more frequently in SCN (59.3%) than in other subtypes" [PMID:42817075]. Across all 89 patients, 45 (50.6%) developed severe infections [PMID:42817075].
- *French registry (143 ELANE-related patients, 94 SCN):* "Only the p.Gly214Arg variant (5% of the patients) was associated with infections but not the overall genotype" [PMID:34340247].
- *SCNIR (1752 patients, pooled):* "As expected, infections were the most common cause of death" [PMID:35476051].

### Oral disease
Oral ulcers accompany the fever cycles of cyclic neutropenia [PMID:20301705]. In congenital neutropenia, periodontal disease persists despite treatment. In the original Kostmann family (4 survivors, case series), patients "frequently still have recurrent gingivitis and even severe periodontitis, often starting in early childhood." [PMID:16584360]. Three of four had periodontal disease despite normal ANC, including the patient with a heterozygous neutrophil elastase mutation; the transplanted patient had none [PMID:16584360]. Six congenital neutropenia patients had neutrophils "deficient in cathelin-LL-37" [PMID:12387964].

The *ELANE*-specific signal comes from a small Swedish study of 14 patients: "ELANE mutations correlated with more severe periodontal status than the HAX1 or unknown mutations in patients with SCN." [PMID:21796505]. The ELANE-mutant subjects also had "higher levels of IL-1β in GCF" [PMID:21796505]. In the Turkish cohort, dental problems were "three times more common in patients with known genetic mutations" [PMID:39499404]. Oral ulcers decreased overall in eight SCN patients switched to pegfilgrastim [PMID:41384228].

### Monocytosis, eosinophilia and other blood findings
HPO lists increased monocyte count (HP:0012311), increased eosinophil count (HP:0001880), anemia, thrombocytosis, growth abnormality and increased circulating immunoglobulin, all without frequencies [src:hpo-2026-omim-202700-annotations]. The retrieved sources give no quantitative data for these. Thrombocytopenia developed in 4% of long-term G-CSF patients in the pooled SCNIR [PMID:12555210], and one of 8 patients on pegfilgrastim showed progressive splenomegaly [PMID:41384228].

### Bone: osteopenia and osteoporosis
In 30 SCN patients on G-CSF (human clinical, genotype not stratified), "Of the 30 patients investigated, 15 had evidence of osteopenia/osteoporosis" [PMID:9386665]. Six of nine patients with pre-treatment radiographs already showed deformation or reduced bone mass, and the authors favoured the underlying disease as the cause [PMID:9386665]. A six-centre Turkish study of 76 SCN patients (HAX1 n=46, ELANE n=15) found "Among patients evaluated by DXA, 30 (39.5%) had low BMD" [PMID:42178347]. "Osteoporosis was detected in 11 adult patients (29.7%)." [PMID:42178347]. BMD did not differ between HAX1 and ELANE carriers (p=0.60), and G-CSF dose and duration were unrelated to BMD [PMID:42178347]. The authors note the low ELANE share limits ELANE-specific inference [PMID:42178347]. MedlinePlus gives "Approximately 40 percent of affected people have decreased bone density" [src:medlineplus-2026-severe-congenital-neutropenia] for SCN overall.

### MDS / AML
Myeloid malignancy is the most consequential late phenotype in congenital neutropenia. GeneReviews gives a MDS/AML risk of "approximately 15%-25%" [PMID:20301705] after 15 years of G-CSF. This is not ELANE-restricted. In the SCNIR, "Overall, MDS or AML has occurred in 77/1752 (4.4%) of the SCNIR-enrolled patients; 11.3% of the 670 congenital patients developed MDS/AML." [PMID:35476051]. Median age at diagnosis was 16.2 years [PMID:35476051]. An earlier analysis (35 of 387 congenital patients, 13% at 8 years) found the event occurred "without a predictable relationship to the duration or dose of G-CSF treatment" [PMID:12555210]. The later analysis found a higher mean G-CSF dose in patients who progressed, and patients needing the largest doses may be at greatest risk [PMID:35476051]. Both are observational.

*ELANE-specific signals.* Mutation pattern matters: severe adverse events (MDS, AML, transplant, death) were more frequent in SCN than in cyclic neutropenia or overlapping mutations, and "Specific mutations (i.e. G214R or C151Y) had a high risk for evolution to AML." [PMID:25427142]. *Contrary:* "one of the 'benign' mutations was associated with two cases of acute myeloid leukemia" [PMID:25427142]. The single ELANE/cyclic SCNIR patient with AML had also had long-term immunosuppression for an unrelated illness [PMID:35476051]. GeneReviews states "Cyclic neutropenia is not associated with risk of malignancy or conversion to leukemia." [PMID:20301705]. Somatic CSF3R mutations, then others such as RUNX1, accompany progression [PMID:28593997].

### Pregnancy outcomes
The European SCNIR branch reported "A total of 38 pregnancies in 21 women with chronic neutropenia" [PMID:24997149]. Neutropenia "was passed on to the newborn in 58% from female and in 62% from male patients with ELANE mutations" [PMID:24997149]. *Contrary:* it also passed to some newborns of parents with an unknown gene mutation [PMID:24997149]. G-CSF in pregnancy produced "No major differences" [PMID:24997149] between treated and untreated women in pregnancy outcome, newborn complications and infections.

### Quality of life
No ELANE-specific QoL data were found, and no generic EQ-5D or SF-36 data appear in the retrieved sources. The available instruments and populations are pooled.
- *Michniacki 2021* (electronic surveys, chronic severe neutropenia, all causes): "There is a significantly negative impact of a chronic severe neutropenia disorder on QOL, fatigue, physical function, cognitive function and pain in adult patients when compared to controls." [PMID:33587282] Children "had comparable QOL to controls" [PMID:33587282].
- *Movahedi 2025* (8 SCN patients, prospective, FACT-N): "Quality of life (QoL) significantly improved in six patients (p = 0.016)." [PMID:41384228]. Bone pain was common on pegfilgrastim [PMID:41384228].
- *Karadas 2023* (caregiver survey, 31 patients from 25 families): the authors report improved survival and quality of life with infection prevention and G-CSF, and propose, without direct measurement, that better disease knowledge would improve quality of life [PMID:36897312].
- *Carlsson 2001* (6 Kostmann-family cases): "most patients now enjoy a normal life span and a greatly improved quality of life." [PMID:11519978]. Infections, especially chronic gingivitis and periodontitis, persisted [PMID:11519978].


## 4. Genetic/Molecular Information

### Causal gene

| Item | Value | Source |
|---|---|---|
| Symbol | *ELANE* (previous symbol *ELA2*, elastase 2, neutrophil); NCBI aliases include SCN1 | [src:hgnc-2026-elane-gene-record; src:ncbi-gene-2026-elane-1991] |
| HGNC / NCBI Gene / OMIM gene | HGNC:3309 / 1991 / 130130 | [src:hgnc-2026-elane-gene-record] |
| Cytogenetic location | 19p13.3 | [src:hgnc-2026-elane-gene-record] |
| Ensembl gene | ENSG00000197561, chr19:850951-856247 (GRCh38), forward strand, protein-coding; record version 9 (UniProt cross-reference cites version .8) | [src:ensembl-2026-elane-gene-transcript; src:uniprot-2026-p08246-elne-human] |
| Transcript | MANE Select ENST00000263621.2 / RefSeq NM_001972.4; canonical ELANE-201, 5 exons, 909 bp; 4 transcripts in Ensembl | [src:hgnc-2026-elane-gene-record; src:ensembl-2026-elane-gene-transcript] |
| Protein | UniProt P08246 (ELNE_HUMAN), 267 aa; signal peptide 1-27, propeptide 28-29, mature chain 30-267; active-site residues annotated at 70, 117 and 202 | [src:uniprot-2026-p08246-elne-human] |

UniProt describes a serine protease with microbicidal activity in neutrophils that hydrolyses elastin ("Hydrolysis of proteins, including elastin"), localizes to azurophil granules (GO:0042582, direct assay) and translocates to the nucleus in NET formation; tissue specificity is bone marrow cells and neutrophils [src:uniprot-2026-p08246-elne-human]. The entry lists 48 GO annotation lines and 38 PDB records. A 1999 linkage study describes the mature protein as "a 240-aa mature protein" [PMID:10581030]; this differs slightly from the 30-267 chain boundaries in UniProt. *ELANE* sits beside proteinase 3 and azurocidin genes at 19p13.3 [PMID:21595885].

### Pathogenic variants: classes and proportions

Disease-causing alleles are heterozygous and mostly missense: "The vast majority of pathogenic defects are single amino acid substitutions, but there are also some frameshifts, nonsense, inframe indels as well as splice junction loss", with over 230 mutations described [PMID:33968054]. In the SCNIR (307 patients, 104 distinct mutations), 65 were single amino-acid substitutions, 94% of the missense predicted damaging by PolyPhen-2, and "All frame-shift mutations (19/19) were associated with the SCN" [PMID:25427142]. The German cohort found 116 different mutations in 162 of 395 (41%) congenital neutropenia patients and 26 in 51 of 92 (55%) cyclic neutropenia patients, 69 novel [PMID:23463630]. The French register found that "the mutational spectrum encompasses not only the region encoding the mature enzyme but also the prodomains and promoter region" [PMID:14962902]. Start-codon variants were not described in the retrieved sources supplied, so no figure is given here.

### Recurrent variants

Within the SCNIR, "Specific mutations (i.e. G214R or C151Y) had a high risk for evolution to AML" [PMID:25427142]; in the French ELANE registry p.Gly214Arg (about 5% of patients) was associated with infections [PMID:34340247]. p.Gly214Arg causes NE mislocalization "predominantly to the nuclear and plasma membranes" (review) [PMID:33968054]. p.Ser126Leu and p.Pro139Leu are associated with a good prognosis [PMID:33968054].

| Variant | Detail | Evidence | Source |
|---|---|---|---|
| c.640G>A p.Gly214Arg (alias G185R) | ClinVar VCV000016748, Pathogenic, multiple submitters, no conflicts; dbSNP rs137854451; UniProt VAR_038625 | database; high AML risk (SCNIR) | [src:clinvar-2026-elane-recurrent-scn-variants; PMID:25427142] |
| c.377C>T p.Ser126Leu | VCV000016745, Pathogenic | good prognosis (review) | [src:clinvar-2026-elane-recurrent-scn-variants; PMID:33968054] |
| c.416C>T p.Pro139Leu | VCV000016743, Pathogenic/Likely pathogenic | familial cyclic neutropenia, two mother-daughter pairs | [src:clinvar-2026-elane-recurrent-scn-variants; PMID:41560052] |
| c.597+1G>A | VCV000242287, Pathogenic (intronic +1 position by HGVS name) | database | [src:clinvar-2026-elane-recurrent-scn-variants] |
| p.Cys151Tyr (C151Y) | high AML risk (3/4 patients in SCNIR) | registry review | [PMID:25427142] |
| p.Ser97Leu (S97L) | one cyclic and seven SCN carriers in one kindred; gonadal mosaicism in sperm donor | family study | [PMID:20582973] |
| c.248T>A p.Val83Asp | de novo; 46.01% of father's sperm mutant | case report | [PMID:34968504] |

Suggested ontology terms (curator to verify; not from cited sources): SO:0001583 missense variant; SO:0001575 splice donor variant.

### ClinVar and population data

The ClinVar *ELANE* gene query returned 1023 records: Pathogenic 69, Likely pathogenic 69, Pathogenic/Likely pathogenic 14 (computed sum 152), uncertain significance 446, likely benign 283 and conflicting classifications 69; trait SCN1 appears in 556 records and cyclical neutropenia in 529 [src:clinvar-2026-elane-gene-summary]. Conflicting calls are as numerous as Pathogenic calls. In gnomAD v4 the gene is not loss-of-function constrained: pLI 0.006, LOEUF 0.94, observed LoF 12 vs 20.64 expected; missense observed 388 vs 395.2 expected (Z 0.15); v2.1.1 gives pLI 0.001, LOEUF 1.129 [src:gnomad-2026-elane-constraint]. This lack of constraint is compatible with (an inference, not a stated finding) the non-haploinsufficiency mechanism. Population allele frequencies for individual variants were not in the retrieved sources.

### Germline versus somatic

Most cases are sporadic: in the French register "two thirds of whom had sporadic forms" among 31 mutation-positive patients [PMID:14962902]; in a Chinese series "no mutation carriers were identified among the parents or siblings, even in a family with 2 affected offspring" [PMID:25162927]. Mosaicism and double de novo variants are covered in Section 9 [PMID:34968504; PMID:17436313]. Somatic acquired *CSF3R* mutations (78% of transformed congenital neutropenia, 18/23) and *RUNX1* mutations (20/31) arise in haematopoietic clones, are not part of the inherited genotype, and are not ELANE-specific cohorts [PMID:16985178; PMID:24523240]. The Skokowa review recommends yearly marrow monitoring for "monosomy 7 and trisomy 21" [PMID:28593997]; these are acquired abnormalities, not causal.

### Functional consequences

Evidence argues against haploinsufficiency, which implies a dominant toxic effect of the mutant protein (our inference; the retrieved sources do not use the term gain-of-function): whole-gene deletion does not cause neutropenia and biallelic loss of function yields functional neutrophils with normal counts [PMID:33968054]. Most variants "alter the structure of neutrophil elastase, causing it to fold into an incorrect 3-dimensional shape" [src:medlineplus-elane-gene-summary]. NMD rules: "Mutations introducing premature termination codons (PTCs) upstream of the 50th nucleotide position in early exons of ELANE (1–4 exons) trigger NMD", whereas PTCs in exons 4-5 escape NMD and disrupt the C-terminal disulphide domain [PMID:33968054]. Cellular elastase activity was reduced in CN/CyN neutrophils "irrespective of the mutation status" [PMID:23463630], so reduced activity is not mutation-specific. Mouse gene targeting "has thus far failed to recapitulate neutropenia in mice" [PMID:17053055].

### Genotype-phenotype correlation

Cyclic neutropenia mutations "appeared to cluster near the active site of the molecule" while congenital neutropenia mutations predominantly affect the opposite face [PMID:11001877]. The two groups differ significantly in mutation pattern, but some mutations overlap [PMID:25427142]; up to a dozen overlap [PMID:33968054]. Germeshausen found CyN mutations predicted more benign, "but the mutation severity largely overlapped" [PMID:23463630]. Sources disagree on correlation: the French register concluded that "ELA2 mutations correlate with more severe expression of neutropenia, specifically in patients diagnosed with SCN" [PMID:14962902], whereas a review says "no clear genotype-phenotype correlation exists" [PMID:33968054]. The same S97L variant gave both CN and SCN [PMID:20582973]. Frameshifts were all SCN [PMID:25427142].

### Modifier genes, epigenetics, chromosomal abnormalities

A role for modifier genes is inferred from the S97L kindred but none is identified [PMID:20582973]. No epigenetic data were in the retrieved sources. No constitutional chromosomal abnormality is described as causal; monosomy 7 and trisomy 21 are acquired abnormalities monitored at the MDS stage [PMID:28593997].


## 5. Environmental Information

### Environmental and lifestyle factors

SCN1 is a monogenic disorder caused by heterozygous *ELANE* variants, and the retrieved sources identify no environmental or lifestyle cause. A review describes congenital neutropenias as having "monogenic inheritance" (excepting the mild ethnic neutropenia) [PMID:21595885]. No exposure, dietary, geographic or occupational risk factor for development of ELANE neutropenia was found in any retrieved source. Section 2 gives the genetic risk factors.

### Infectious agents

Infection is a complication of the neutropenia, not a cause of it. In a Turkish single-centre cohort of 109 chronic neutropenia patients (all causes pooled, ELANE in 10 of 69 genetically diagnosed), infections during follow-up were upper respiratory tract infections (56.8%), pneumonia (33%), skin infections (25.6%), gastroenteritis (18.3%) and recurrent abscesses (14.6%) [PMID:39499404]. The French registry authors advise *ELANE* screening to identify patients at risk of "severe bacterial infections and/or acute myeloid leukemia/myelodysplasia" [PMID:14962902]. Cyclic neutropenia carries a similar cumulative risk of serious infection by age 20 as permanent neutropenia [PMID:21595885]. The retrieved sources in this section do not name specific bacterial or fungal pathogens in ELANE patients, so none are listed here.

### Treatment-related exposure: G-CSF

"Daily subcutaneous G-CSF administration is the treatment of choice and leads to a substantial increase in blood neutrophil count" [PMID:28593997]. It is also an environmental-type exposure linked to leukaemic risk: in 231 French registry patients (pooled genotypes) "strong exposure to G-CSF" was a risk factor for MDS/AL [PMID:15642668], and in the SCNIR cohort the MDS/AML hazard rose with years on G-CSF while sepsis mortality was stable at 0.9% per year [PMID:16497969]. Causality is not established because G-CSF dose tracks disease severity.

### Evidence limits

No data on lifestyle, diet, toxins or geographic environmental modifiers were available.


## 6. Mechanism / Pathophysiology

### 6.1 Causal chain (initiating lesion to clinical manifestation)

1. **Heterozygous pathogenic *ELANE* variant** (more than 230 variants described, "The vast majority of pathogenic defects are single amino acid substitutions" [PMID:33968054]) **leads to** a structurally abnormal neutrophil elastase (NE) protein, or, for start-codon variants, to an N-terminally truncated NE isoform. Dominant-negative or toxic gain-of-function is the working model. Loss of function is excluded as the cause: whole-gene deletion does not cause neutropenia, which "excludes the NE haploinsufficiency as a pathomechanism of SCN" [PMID:33968054] (human genetics, review).
2. **Branch A, misfolding / UPR.** Mutant NE is abnormally processed and accumulates in the cytoplasm, so it does not reach azurophil granules. This **results in** ER stress and UPR activation (BiP, XBP1 splicing, CHOP) and **leads to** apoptosis of granulocytic precursors [PMID:16551967; PMID:17761833] (in vitro plus patient cells). Whether UPR is demonstrated in vivo or is required is disputed (see 6.4).
3. **Branch B, mislocalization.** Altered AP3-dependent trafficking **results in** NE retained on membranes (nuclear and plasma membrane for G185R) instead of granules, which **leads to** accelerated apoptosis of differentiating cells [PMID:12897784; PMID:15657182] (in vitro). The link between mislocalization and UPR is inferred by the authors of the iPSC study [PMID:26193632].
4. **Branch C, alternative translation / truncation / aggregation.** Start-codon variants **force** translation from downstream in-frame ATGs, **producing** truncated NE that forms nuclear/cytoplasmic aggregates and **triggers** proapoptotic aggrephagy and G-CSF-resistant precursor death, with SERF1 upregulation [PMID:24184683; PMID:39560992] (iPSC, in vitro).
5. **Convergence.** Branches A–C **result in** promyelocyte death and differentiation arrest at the promyelocyte stage [PMID:26193632] (patient-derived iPSCs). Which branch dominates for a given variant is inferred, not demonstrated in patients.
6. **Transcriptional branch.** Mutant-NE-expressing cells show reduced *Gfi1*, *Cebpd*, *Cebpe*, *Spi1*, *Csf3r* [PMID:32299910]; arrested promyelocytes from congenital-neutropenia (CN) patients show reduced LEF-1, which **lowers** C/EBPα [PMID:17063141] (pooled CN, not ELANE-specific). Whether this lies upstream or downstream of mutant NE is unresolved. The NAMPT–SIRT1–C/EBPα/β axis downstream of G-CSF is a parallel pathway [PMID:19182797].
7. **Reduced neutrophil output leads to neutropenia** (absolute count below 0.5 x 10(9)/l [src:uniprot-2026-p08246-elne-human]) and deficiency of granule antimicrobial peptides (LL-37, α-defensins; Kostmann cohort, not ELANE-confirmed) [PMID:12387964]. **Infection branch:** neutropenia **leads to** recurrent bacterial infections (HP:0002718 listed in HPO as "Recurrent bacterial infections" [src:hpo-2026-omim-202700-annotations]) and severe periodontal disease [PMID:12387964].
8. **G-CSF/leukemia branch.** G-CSF therapy raises neutrophil counts [PMID:28593997]. Acquired *CSF3R* mutations arise in multipotent progenitors and expand clonally [PMID:19020310]; later *RUNX1* and other mutations **result in** MDS/AML [PMID:24523240; PMID:28593997]. That G-CSF exposure selects these clones is inferred; the retrieved sources show co-occurrence and sequence, not causation.

### 6.2 Molecular and cellular detail

**Protein level.** NE is a 267-residue serine protease; signal peptide 1–27, propeptide 28–29, mature chain 30–267, active-site residues 70, 117, 202 [src:uniprot-2026-p08246-elne-human]. Variants do not alter activity consistently: "Over 20 different mutations of neutrophil elastase have been identified, but their consequences are elusive, because they confer no consistent effects on enzymatic activity." [PMID:12897784] Contrarily, G185R "diminishes enzymatic activity" [PMID:32299910].

**Trafficking.** C-terminal processing of NE exposes an AP3 signal that redirects it "from membranes to granules" [PMID:12897784]. Most cyclic-neutropenia (allelic, OMIM 162800) mutations prevent membrane localization, "whereas most mutations in ELA2 that cause SCN lead to exclusive membrane localization." [PMID:12897784] Kollner 2006 instead found cytoplasmic accumulation: "we found an identical pattern of intracellular accumulation of mutant HNE protein in the cytoplasm" [PMID:16551967]. G185R expression "appeared to alter the subcellular distribution and expression of adaptor protein 3 (AP3)" [PMID:15657182]. These localization reports differ by mutant and system.

**UPR, ERAD, apoptosis.** "Expression of mutant NE but not wild-type NE strongly induced BiP/GRP78 mRNA expression and XBP1 mRNA splicing" and UPR magnitude "correlated with its associated clinical phenotype" [PMID:17761833]. Mutant NE in primary precursors induced apoptosis "in a protease-independent fashion" [PMID:17761833]. SCN bone-marrow progenitors show "accelerated apoptosis" versus 11 controls, and NE mutations were found in 9 of 12 patients [PMID:12763135]. G185R accelerates apoptosis "of differentiating but not of proliferating cells" [PMID:15657182]. In G193X mice, ERAD inhibition with a proteasome inhibitor "resulted in marked neutropenia" [PMID:21285438], so ERAD may buffer mutant protein.

**Aggrephagy.** ELANE start-codon mutation "resulted in NE aggregates and activated proapoptotic aggrephagy, as determined by downregulated BAG1 expression, decreased BAG1/BAG3 ratio" [PMID:39560992]. A 2026 review adds ROS accumulation as part of this proteotoxic response [PMID:42310651] (abstract only).

**Differentiation arrest and transcription factors.** In iPSCs, sivelestat restored NE localization, "increasing expression of CEBPA, but not CEBPB" [PMID:26193632]; high-dose G-CSF rescued via C/EBPβ-dependent emergency granulopoiesis [PMID:26193632]. LEF-1 knockdown induced apoptosis of normal CD34+ progenitors, and "C/EBPalpha, a key transcription factor in granulopoiesis, was directly regulated by LEF-1." [PMID:17063141] The *ELA2* promoter is itself positively regulated by LEF-1 or C/EBPα, and plasma NE and *ELA2* mRNA were "markedly reduced" in CN with *ELA2* or *HAX1* mutations [PMID:19620402]. NAMPT mediates G-CSF-triggered granulopoiesis and plasma NAMPT/NAD(+) rose on G-CSF in healthy and CN subjects [PMID:19182797].

**Immune involvement and tissue damage.** Kostmann-patient neutrophils "were deficient in cathelin-LL-37", none was detectable in plasma or saliva, while "Lactoferrin concentrations and oxidative burst were normal" [PMID:12387964] (6 patients vs 22 controls; genotype not stated, so not ELANE-specific). Periodontal disease followed. Bone loss: 15 of 30 SCN patients on G-CSF had osteopenia/osteoporosis; 6 of 9 with pre-treatment films already had reduced bone mass or deformation, suggesting disease rather than G-CSF as cause (pooled genotypes) [PMID:9386665]. Normal NE has an antibacterial role: knockout mice are more susceptible to Gram-negative sepsis [PMID:9585238]; this concerns NE loss, not the SCN mechanism.

**Biochemical abnormalities.** Reduced plasma NE protein [PMID:19620402]; deficient LL-37/α-defensins [PMID:12387964]; HPO lists increased immunoglobulin, monocyte, eosinophil counts, thrombocytosis and anemia without frequencies [src:hpo-2026-omim-202700-annotations].

**Leukemic evolution.** 20% leukemia/MDS risk in CN [PMID:24523240]. Of 31 CN patients with leukemia/MDS, "Twenty (64.5%) of the 31 patients had mutations in RUNX1", mostly late events, 80.5% with acquired CSF3R mutations, in the same clone by single-cell analysis [PMID:24523240]. In a single SCN patient (n=1), CSF3R, LLGL2 and ZC3H18 mutations co-occurred early; RUNX1, ASXL1, SUZ12, EP300 mutations appeared only in AML [PMID:22371884]. Acquired G-CSFR mutations "may initiate signaling events that override the pro-apoptotic effect of mutant NE in primitive progenitor cells" [PMID:12763135]. Pooled-CN figures; not ELANE-only.

### 6.3 Epigenetic, omics and screening data

No constitutional epigenetic (methylation/chromatin) change in SCN1 is described in the retrieved sources. The only chromatin-related finding is somatic: acquired SUZ12 and EP300 mutations in one AML [PMID:22371884]. Genome-wide single-cell atlases or pooled CRISPR functional screens are not in the retrieved sources. What exists: single-cell clonal analyses of CSF3R/RUNX1 [PMID:19020310; PMID:24523240], targeted expression changes [PMID:32299910], and iPSC-based modelling [PMID:26193632; PMID:39560992].

### 6.4 Contrary evidence

- Garg 2020: G185R in 32D and NB4 cells reduced differentiation "without significantly affecting cell proliferation, cell death, or UPR induction", which the authors say challenges the model "that SCN results from mutant ELANE, which triggers endoplasmic reticulum stress, UPR, and apoptosis." [PMID:32299910]
- Nanua 2011 (mouse): G193X precursors lacked "significant basal UPR activation"; "Basal and stress granulopoiesis after myeloablative therapy are normal in these mice." [PMID:21285438]
- Start-codon mutations "are incompatible with either the mislocalization or misfolding hypotheses, which require mutant protein for pathogenicity" [PMID:24184683]; "Some ELANE mutations, therefore, appear to cause neutropenia via the production of amino-terminally deleted NE isoforms" [PMID:24184683].
- Overall: "The pathophysiological mechanisms of these conditions are the object of extensive research and are not fully understood." [PMID:28593997]

### 6.5 Suggested ontology terms (curator to verify; IDs not from cited sources unless marked)

| Type | Term | ID | Source status |
|---|---|---|---|
| GO BP | defense response to bacterium | GO:0042742 | UniProt card |
| GO BP | neutrophil-mediated killing of gram-negative bacterium | GO:0070945 | UniProt card |
| GO BP | neutrophil extracellular trap formation | GO:0140645 | UniProt card |
| GO BP | proteolysis | GO:0006508 | UniProt card |
| GO BP | apoptotic process | GO:0006915 | suggested |
| GO BP | response to endoplasmic reticulum stress / unfolded protein response | GO:0034976 / GO:0030968 | suggested |
| GO BP | ERAD pathway | GO:0036503 | suggested |
| GO BP | granulocyte differentiation / neutrophil differentiation | GO:0030851 / GO:0030223 | suggested |
| GO BP | aggrephagy | GO:0035973 | suggested |
| CL | promyelocyte | CL:0000836 | suggested |
| CL | neutrophil | CL:0000775 | suggested |
| CL | myeloblast | CL:0000835 | suggested |
| CL | hematopoietic stem cell | CL:0000037 | suggested |


## 7. Anatomical Structures Affected

SCN1 is a systemic haematopoietic disorder with no lateralization (not applicable). Evidence below is limited to what the retrieved sources support.

### 7.1 Organ level

**Bone marrow (primary site).** UniProt lists tissue specificity of NE as "Bone marrow cells. Neutrophil" [src:uniprot-2026-p08246-elne-human]. UniProt defines SCN1 as a disorder with maturation arrest of granulopoiesis at the promyelocyte stage [src:uniprot-2026-p08246-elne-human]. Patient marrow progenitors show "impaired proliferative characteristics and accelerated apoptosis" [PMID:12763135] (12 SCN patients, NE mutations in 9; human cell study).

**Peripheral blood.** The neutropenia itself is the blood manifestation (neutrophil count below 0.5 x 10(9)/l [src:uniprot-2026-p08246-elne-human]). HPO annotates decreased total neutrophil count (HP:0001875) and congenital agranulocytosis (HP:0005541) [src:hpo-2026-omim-202700-annotations].

**Secondary sites.**
- *Oral cavity / periodontium:* "All patients with morbus Kostmann had severe periodontal disease, apart from the individual who had had a bone-marrow transplant" [PMID:12387964] (6 patients, genotype not stated; not ELANE-specific).
- *Bone:* 15 of 30 SCN patients on G-CSF had evidence of osteopenia/osteoporosis; 6 of 9 with pre-treatment spine films already showed osteoporotic deformation or reduced bone mass [PMID:9386665] (pooled SCN genotypes).
- *Skin, lungs, umbilicus, spleen:* the retrieved sources give no anatomical findings for these sites. They are listed in the template, but no claim is made here.

### 7.2 Tissue and cell level

The affected lineage is myeloid, with the lesion at the promyelocyte-to-neutrophil transition: "Pathogenesis of ELANE point mutations was the result of promyelocyte death and differentiation arrest" [PMID:26193632] (iPSC model). Primitive CD34+ and CD33+/CD34- progenitors with acquired G-CSFR mutations showed normal survival, while more differentiated CD15+ cells kept accelerated apoptosis [PMID:12763135]. CSF3R mutations are acquired in multipotent progenitors and are "also detectable in lymphoid cells, although at a much lower percentage" [PMID:19020310].

### 7.3 Subcellular level

NE normally "Localizes to azurophil granules" [src:uniprot-2026-p08246-elne-human]; UniProt also lists phagosome, lysosome, cytolytic granule and nucleus (nuclear translocation in NET formation) [src:uniprot-2026-p08246-elne-human]. Mutant NE is mislocalized: cytoplasmic accumulation preventing transport to azurophil granules [PMID:16551967]; "nuclear and plasma membranes" for G185R [PMID:15657182]; exclusive membrane localization for most SCN mutants [PMID:12897784]; nuclear truncated NE with start-codon variants [PMID:39560992]. The ER is the site of UPR activation (BiP up-regulation) [PMID:16551967], and AP3 is a Golgi-to-endosome trafficking protein whose distribution G185R altered [PMID:15657182].

### 7.4 Suggested ontology terms (curator to verify)

| Level | Term | ID | Status |
|---|---|---|---|
| UBERON | bone marrow | UBERON:0002371 | suggested |
| UBERON | blood | UBERON:0000178 | suggested |
| UBERON | gingiva / oral cavity | UBERON:0001828 / UBERON:0000167 | suggested |
| UBERON | vertebral column | UBERON:0001130 | suggested |
| UBERON | skin; lung; spleen | UBERON:0002097; UBERON:0002048; UBERON:0002106 | suggested, no retrieved source support |
| CL | promyelocyte; neutrophil; myeloblast | CL:0000836; CL:0000775; CL:0000835 | suggested |
| GO CC | azurophil granule | GO:0042582 | UniProt card |
| GO CC | azurophil granule lumen; cytolytic granule; nucleus; cell surface | GO:0035578; GO:0044194; GO:0005634; GO:0009986 | UniProt card |
| GO CC | endoplasmic reticulum; Golgi apparatus; lysosome; plasma membrane | GO:0005783; GO:0005794; GO:0005764; GO:0005886 | suggested |


## 8. Temporal Development

### Onset
HPO annotates OMIM:202700 with infantile onset (HP:0003593), but gives no frequency values [src:hpo-2026-omim-202700-annotations]. In ELANE-related congenital neutropenia "omphalitis immediately after birth may be the first sign" [PMID:20301705] (GeneReviews). In the US Severe Chronic Neutropenia International Registry (SCNIR), symptoms of congenital and cyclic neutropenia were usually present soon after birth, but diagnosis often followed a series of febrile episodes [PMID:35476051] (registry, all genotypes pooled). Cyclic neutropenia is reported as usually diagnosed "within the first year of life" [PMID:20301705] by GeneReviews, whereas a review places diagnosis in the second year of life or later [PMID:21595885]. A single case (19-month-old, ELANE-related cyclic neutropenia) had "an infection every 14-47 days" [PMID:40092100]. In a Turkish SCN cohort (76 patients; HAX1 60.5%, ELANE 19.7%, so not ELANE-specific) median age at diagnosis was 18.5 months [PMID:42178347].

### Course pattern: persistent versus cyclic
SCN1 is a lifelong disease; no retrieved source describes spontaneous remission. Neutropenia is called chronic if it lasts more than 3 months [PMID:21595885]. Cycling is not clean-cut: the classic definition is "cyclic if episodes occur about every 21 days" [PMID:21595885], yet in the one serial-count study cited, regular periods were found in only 3 of 10 patients labelled cyclic, and the authors regard the two forms as "part of a continuum of the same disease" [PMID:21595885]. Unlike congenital neutropenia, "Cyclic neutropenia is not associated with risk of malignancy or conversion to leukemia." [PMID:20301705]

### Clonal evolution rather than classic stages
No clinical staging system is described; the documented progression is molecular. Acquired CSF3R mutations arise early: "acquisition of a CSF3R mutation is an early event in leukemogenesis that has to be accompanied by cooperating molecular events" [PMID:16985178] (in multipotent progenitors [PMID:19020310]). In a one-patient sequencing study, CSF3R, LLGL2 and ZC3H18 mutations were present in the early SCN phase, while RUNX1, ASXL1, SUZ12 and EP300 mutations appeared only in AML cells [PMID:22371884]. Across 31 congenital neutropenia patients with leukemia/MDS, 20 (64.5%) carried RUNX1 mutations, and "RUNX1 mutations to be late events in leukemic transformation" [PMID:24523240]. Progression is not inevitable or fast: "even a highly clonal hematopoiesis did not inevitably show a rapid progression to leukemia" [PMID:16985178]. In the SCNIR, median age at AML/MDS diagnosis was 16.2 years, usually "several years after the start of G-CSF" [PMID:35476051].

### Hazard over time and critical periods
In the SCNIR cohort of 374 SCN patients (all genotypes) on G-CSF, the MDS/AML hazard rose "from 2.9% per year after 6 years to 8.0% per year after 12 years" [PMID:16497969], while sepsis mortality was stable at 0.9% per year [PMID:16497969]. The updated analysis found the annual risk "attained a plateau (2.3%/year after 10 years)" [PMID:20456363]; the two reports differ on whether the hazard keeps rising.

Infancy before G-CSF is the high-risk period for infection: in the French registry, 8 septic deaths occurred, all in patients not receiving G-CSF, and none during G-CSF therapy [PMID:15642668] (pooled cohort). Surveillance windows begin before treatment: marrow examination "should be initiated before granulocyte-colony stimulating factor (G-CSF) treatment" [PMID:37008163] and then annually in congenital neutropenia [PMID:37008163].

### Treatment-induced response
Remission is only treatment-induced. In 853 registry patients (pooled) G-CSF raised mean ANC "from 0.34 x 10(9)/L +/- 0.018 pre-treatment to 3.70 x 10(9)/L +/- 0.18 during the first year of treatment" [PMID:12555210]. In a Canadian registry (89 patients, ELANE most common) the G-CSF response rate was 90.0% in 60 treated [PMID:42817075]. SCN1 shows a poorer response than cyclic neutropenia [PMID:38286463].


## 9. Inheritance and Population

### Epidemiology

**Incidence.** The only population-based incidence in the retrieved sources is Swedish: SCN incidence 1987-2006 was "1·0 per 100,000 live births" (21 SCN or probable SCN patients; all genotypes pooled), and the authors judged it "higher than previously estimated", possibly because genetic testing identifies previously idiopathic cases [PMID:22624626]. MedlinePlus (aggregated database) gives "1 in 200,000 individuals" for severe congenital neutropenia [src:medlineplus-2026-severe-congenital-neutropenia]. For congenital neutropenia as a whole (not ELANE-specific), a review gives a minimal prevalence of "6 cases per million inhabitants", based on the French survey [PMID:21595885]. No ELANE-specific incidence or prevalence is available in the retrieved sources.

**Share of SCN due to ELANE.** Estimates vary with country, registry and denominator (table). MedlinePlus says "About half of all cases of severe congenital neutropenia are caused by variants in the" ELANE gene [src:medlineplus-2026-severe-congenital-neutropenia]; a review states ELANE is mutated "in over half of the SCN cases" [PMID:33968054], while another gives about 40% to 55% [PMID:21595885].

| Cohort (country) | ELANE finding | Denominator / note | Source |
|---|---|---|---|
| North American SCN repository | 90/162 (55.6%) | SCN; ~40% unexplained | [PMID:19775295] |
| German registry cohort | 162/395 (41%) CN; 51/92 (55%) CyN | CN and CyN | [PMID:23463630] |
| SCNIR (North America) | 307 patients, 104 distinct mutations | ELANE-mutated patients | [PMID:25427142] |
| France, register 2004 | mutations in 31/81 | 54 SCN, 27 CN | [PMID:14962902] |
| France, registry 2011 | 30% of registry (20% SCN, 10% CyN) | all congenital neutropenia types incl. SDS | [PMID:21595885] |
| France, 2021 | 143 (94 SCN, 49 CyN) | ELANE-related patients | [PMID:34340247] |
| Sweden | 9/21 (43%); HAX1 4 (19%) | SCN | [PMID:22624626] |
| Poland | 43% | 102 patients in 80 families, SCN or related syndromes | [PMID:41383606] |
| Israel 2015 | 11/32 (34%), 10 kindreds; G6PC3 8 (25%) | SCN | [PMID:25284454] |
| Israel 2024 | 15 of 51 SCN (34 genetically diagnosed); 7/7 CyN | SCN registry | [PMID:38600884] |
| Iran 2013 | 4/27; HAX1 11 | SCN | [PMID:23454784] |
| Iran registry 2023 | 4/37; HAX1 4 | SCN, 19 parents consanguineous | [PMID:37053506] |
| Turkey | ELANE 10, HAX1 26 | 69 genetically diagnosed of 109 chronic neutropenia (all causes) | [PMID:39499404] |
| China | 7 of 39 children had SCN mutations (ELANE, G6PC3) | severe neutropenia >6 months; ELANE share not given | [PMID:30386760] |

Case series such as the Chinese series of seven (all novel heterozygous ELANE variants) are selected and give no population share [PMID:25162927]. The Polish figures also reflect ascertainment: an information campaign "significantly increased the number of referred patients from 10.5 per year to 72.75 per year" [PMID:41383606].

**Geography, ancestry, sex, age.** ELANE-related disease has been reported in North America, Europe, Israel, Iran, Turkey and China (table). No sex ratio is available beyond a Chinese series of 4 males and 3 females [PMID:25162927]. A review notes cyclic neutropenia is usually diagnosed in the second year of life or later [PMID:21595885]; age-of-onset data for SCN are not in these cards.

### Inheritance

ELANE-related SCN is autosomal dominant: MedlinePlus describes inheritance in an "autosomal dominant pattern" [src:medlineplus-2026-severe-congenital-neutropenia]. Cyclic neutropenia is also autosomal dominant with 21-day periodicity, linked to 19p13.3 in 13 families [PMID:10581030].

**De novo fraction.** In the French register, mutations were found in 31 patients, "two thirds of whom had sporadic forms" [PMID:14962902]. In the Chinese series no carriers were found among parents or siblings, "even in a family with 2 affected offspring" [PMID:25162927]. Sporadic cases "can result from new mutations not inherited from either parent" [PMID:17436313].

**Germline mosaicism.** Ying 2022 (case report, China): a proband with de novo c.248T>A (p.V83D), absent from asymptomatic parents, whose father had normal neutrophil count yet "46.01% of his father's sperm cells had the same mutation" - reported as the first paternal semen mosaicism of an ELANE mutation, relevant to preimplantation genetic diagnosis [PMID:34968504]. Newburger 2010 (family study): eight S97L carriers (one CN, seven SCN) from one sperm donor; the mutant allele was 18% of the ELANE gene pool in sperm but absent "from his lymphocytes, neutrophils, or buccal mucosa, indicating gonadal mosaicism" [PMID:20582973]. Salipante 2007 (case study plus in vitro): two patients (one cyclic, one SCN) each carried two new ELA2 mutations that "both arise nonmosaically and in cis from the paternally-inherited allele" [PMID:17436313]. Together these show recurrent paternal-origin de novo events; no frequency estimate is available.

### Penetrance, expressivity, anticipation, founder effects

No penetrance estimate is given in the retrieved sources. The mosaic father in Ying 2022 was unaffected, but a mosaic is not a heterozygous carrier, so this is not evidence of reduced penetrance. Expressivity varies: S97L produced both CN and SCN phenotypes [PMID:20582973], and "the two subtypes can be considered as part of a continuum of the same disease", with family members sometimes showing both forms [PMID:21595885]. A 2026 case report described two mother-daughter pairs (China) with the same heterozygous c.416C>T (p.P139L) and familial cyclic neutropenia, "A rare case of familial transmission involving 2 instances of mother-daughter pairs" [PMID:41560052]. Anticipation is not reported in any retrieved source. A founder effect is not described; the 1999 study found seven substitutions on unique haplotypes in 13 families, which suggests independent origins [PMID:10581030] (our reading of the card's haplotype finding).

### Consanguinity and carrier frequency

Autosomal recessive genes account for more of SCN where consanguinity is high: "Autosomal recessive SCN is more common in countries with high rates of consanguinity like Iran" [PMID:37053506], and Iranian HAX1 predominance was attributed partly to ethnicity and consanguineous marriage [PMID:23454784]. In Israel, nine patients had biallelic G6PC3 variants, all of consanguineous Muslim Arab origin, while HAX1 was absent [PMID:38600884]. ELANE's relative share is therefore lower in such cohorts (4/37 and 4/27 in Iran vs 55.6% in North America; different ascertainment). Carrier frequency is not applicable for a dominant disease; gnomAD constraint data are in Section 4.


## 10. Diagnostics

### Clinical tests
**CBC/ANC thresholds.** A review defines neutropenia as an ANC below 1.5 G/L in children over 1 year and below 2 G/L between 2 and 12 months; severe is below 0.5 G/L and chronic means more than 3 months [PMID:21595885]. The EHA/EuNet guideline instead gives 1.0 x10^9/L as the lower normal limit in Caucasian children up to 1 year, and notes that neonatal limits depend on age in hours and gestational age (for example ANC <6.0-7.0 x10^9/L at 6-24 h in term newborns) [PMID:37008163]; the two sources differ for infants. No ELANE-specific ANC threshold is given in the retrieved sources.

**Serial counts and cycling.** Counts fluctuate physiologically, so "neutropenia should ideally be confirmed on three samples per week over a 6-week period" [PMID:21595885]. Cyclic neutropenia is "cyclic if episodes occur about every 21 days" [PMID:21595885], but only 3 of 10 patients labelled cyclic had regular periods (18, 20 or 30 days) in the one serial-count study cited [PMID:21595885]. The SCNIR defined cyclic neutropenia as two ANC cycles with a nadir below 0.2 x10^9/L and recovery usually above 1.0 x10^9/L at about 3-week intervals [PMID:35476051].

**Bone marrow (aspirate, trephine biopsy, cytogenetics).** "In many CN patients, the diagnostic BM shows a maturation arrest of neutrophil precursors at an early stage (promyelocyte/myelocyte)" [PMID:37008163]; promyelocytes are slightly increased, "Marrow eosinophilia is common." [PMID:37008163], and cellularity is usually normal or slightly decreased [PMID:37008163]. In cyclic neutropenia the marrow "is sometimes strictly normal" [PMID:21595885]; a 19-month-old with ELANE-related cyclic neutropenia had "no obvious abnormality in the bone marrow morphology" [PMID:40092100]. Marrow should precede G-CSF "to exclude MDS/AML and as a baseline" [PMID:37008163]. Cytogenetics here is for monitoring (karyotype; SNP array): trisomy 21 and monosomy 7 are the commonest defects at the MDS stage [PMID:37008163]. Fanconi anaemia is distinguished by karyotype [PMID:21595885].

**Antineutrophil antibodies and pitfalls.** Antibody assays are "suggestive of autoimmune, or sporadically alloimmune neutropenia, rather than severe congenital neutropenia (SCN)" [PMID:36734404], yet in 14 Polish patients with ELANE-mutated SCN or cyclic neutropenia results "were frequently positive (36%)" [PMID:36734404]. In the SCNIR (genotypes pooled) antibodies were positive in 22/88 congenital and 3/17 cyclic patients, versus 149/230 autoimmune/idiopathic [PMID:35476051]. In children, "False positive D-GIFT was shown by 12% and 22% of nonneutropenic and nonautoimmune neutropenic patients, respectively." [PMID:29230955] HLA class I alloantibodies can also cause false-positive GIFT and need MAIGA or genotyped-neutrophil confirmation [PMID:37008163]. AIN diagnosis rests on indirect antibodies whose "detection frequently remains difficult" [PMID:25642312]. Hence "the trigger for genetic studies in severe neutropenia should not be affected by antibody-positivity" [PMID:36734404].

**Biomarkers (somatic, for monitoring).** No diagnostic serum biomarker for SCN1 is established in the retrieved sources. Deep sequencing of CSF3R, RUNX1 and TP53, or an annual leukemia-predisposition NGS panel and SNP array, is recommended during follow-up [PMID:37008163]. Ultra-deep CSF3R sequencing reached "a mutant allele frequency (MAF) detection rate of 0.01%" [PMID:30891028], with peripheral-blood neutrophil cDNA most sensitive; authors propose annual ultra-deep sequencing [PMID:30891028]. CSF3R mutations are "not a necessary condition" [PMID:16985178] for transformation but are highly predictive (18/23 transformed CN patients) [PMID:16985178].

**Imaging, functional studies, electrophysiology.** Not applicable; none are described for SCN1 in the retrieved sources.

### Genetic testing approach
"Sanger sequencing of ELANE (mutated in ~45% of patients with severe CN) is recommended as the first approach to genetic diagnosis of typical cases" [PMID:37008163]; other genes are chosen by phenotype (TAZ with cardiomyopathy, G6PC3 with cardiac/genitourinary malformations, SBDS with poor growth and malabsorption) or multigene NGS is used [PMID:37008163]. Genetic testing "should be expedited" [PMID:37008163] in young children with family history, congenital anomalies or repeated severe infections [PMID:37008163]. GeneReviews establishes diagnosis by suggestive findings plus "a heterozygous pathogenic variant in ELANE" [PMID:20301705]. The yield is incomplete: 22 of 25 SCNIR congenital patients had ELA2 mutations [PMID:11001877], and the molecular cause of SCN is unknown in 30-50% [PMID:32325141]; WES found a de novo SEC61A1 p.Q92R variant in one such patient [PMID:32325141]. The ELANE spectrum is wide (104 distinct mutations in 307 SCNIR patients; all 19 frame-shifts associated with SCN rather than cyclic neutropenia) [PMID:25427142]. The retrieved source text does not support panel size, WES/WGS or trio recommendations; CMA, mtDNA and repeat testing are not relevant. No omics-based diagnostic is established.

### Clinical criteria
No ELANE-specific clinical criteria beyond GeneReviews' definition are in the retrieved sources. The SCNIR enrolled severe chronic neutropenia as ANC <0.5 x10^9/L on at least 3 occasions over at least 3 months; congenital neutropenia was diagnosed from early-childhood onset and/or genetic results [PMID:35476051]. HPO terms for OMIM:202700 include Decreased total neutrophil count (HP:0001875) and Congenital agranulocytosis (HP:0005541), without frequencies [src:hpo-2026-omim-202700-annotations].

### Differential diagnosis
| Condition | Distinguishing features (card-supported) |
|---|---|
| Cyclic neutropenia (ELANE, allelic) | Cycles ~21 days, aphthae; marrow variable or normal; no leukemia risk; same mutations can cause either form [PMID:21595885; PMID:20301705] |
| Autoimmune neutropenia | Most frequent in children under 3-4 years, usually benign and self-limited; antibodies mostly to FcγRIIIb [PMID:25642312] |
| ACKR1/Duffy-null benign neutropenia | Promoter SNP rs2814778; common benign form [PMID:30592023] |
| HAX1 | Autosomal recessive [PMID:28593997]; commonest gene in a Turkish cohort (26/69 genetically diagnosed vs ELANE 10) [PMID:39499404]; less severe periodontitis than ELANE [PMID:21796505] |
| G6PC3, SBDS (SDS), TAZ (Barth) | Cardiac/genitourinary anomalies; growth failure, malabsorption; cardiomyopathy [PMID:37008163] |
| SEC61A1 | De novo autosomal dominant SCN, also promyelocyte arrest [PMID:32325141] |
| WHIM/CXCR4 | Lymphopenia; 3/6 infants had low TREC [PMID:33415666] |
| Cystic fibrosis, Pearson syndrome, gluten intolerance | Alternative causes of presenting manifestations [PMID:21595885] |

GFI1 and drug- or infection-induced neutropenia have no verified distinguishing features in the retrieved sources.

### Screening and cascade testing
Newborn screening for SCN is not established in the retrieved sources. TREC-based screening for SCID identified low TREC in 3 of 6 WHIM infants, so "WHIM syndrome should be considered in the differential diagnosis of newborns with low NBS TREC levels" [PMID:33415666]. Relatives: family CBCs help because "neutropenia may have varying severity within the same family" [PMID:37008163]; at-risk relatives should be tested for the proband's variant [PMID:20301705], each child has "a 50% chance of inheriting the variant" [PMID:20301705], and unaffected related HSCT donors "should always undergo genetic screening" [PMID:37008163]. Newborns in families with a known variant may be tested first, which "does not replace subsequent BM evaluation" [PMID:37008163].


## 11. Outcome/Prognosis

### Survival and mortality
Most numbers come from registries that pool all SCN genotypes; ELANE-specific figures are flagged. No retrieved source gives life expectancy or an ELANE-specific survival curve.

In the SCNIR cohort of 374 SCN patients on long-term G-CSF (pooled), "In SCN, sepsis mortality was stable at 0.9% per year." [PMID:16497969] and the 10-year cumulative incidence was 8% for sepsis mortality and 21% for MDS/AML [PMID:16497969]. In the French registry (231 patients: SCN 101, cyclic 60, GSDIb 15, SDS 55) there were 8 septic deaths, none in patients on G-CSF [PMID:15642668]. The updated SCNIR report (1752 patients, 670 congenital, 333 of them with ELANE mutations; >16,000 patient-years) recorded "36 recorded deaths from infections during the 16 213 patient-years of observation" [PMID:35476051], of which 18 followed failure to respond to G-CSF, 10 insufficient and 8 inconsistent treatment [PMID:35476051]; "infections were the most common cause of death" [PMID:35476051]. Overall mortality was 12.9% in a Turkish pediatric chronic-neutropenia cohort of 109 (HAX1 the commonest gene; pooled) [PMID:39499404].

### MDS/AML incidence
Congenital neutropenia is a preleukemic state: "a 20% risk of evolving into leukemia or myelodysplastic syndrome (MDS)" [PMID:24523240]. GeneReviews gives approximately 15%-25% after 15 years of G-CSF [PMID:20301705], and a review reports a cumulative leukemia incidence above 25% after 20 years [PMID:19120359]. SCNIR figures: 35 of 387 congenital patients, cumulative risk 13% after 8 years [PMID:12555210]; 21% at 10 years [PMID:16497969]; 77/1752 (4.4%) overall and 11.3% of 670 congenital patients [PMID:35476051]. The French registry gives lower values, 2.7% at 10 years and 8.1% at 20 years, for its mixed cohort [PMID:15642668]. The hazard rose from 2.9% to 8.0% per year between 6 and 12 years [PMID:16497969], but a later SCNIR analysis found it "attained a plateau (2.3%/year after 10 years)" [PMID:20456363], similar to Fanconi anaemia and dyskeratosis congenita [PMID:20456363].

**ELANE versus wild-type (contrary finding).** In 82 SCNIR patients with ELA2 sequenced, "There was no significant difference in the risk of MDS/AML in patients with mutant versus wild-type ELA2" [PMID:18028488]; 15-year incidences were 36% and 25% (P = 0.96) [PMID:18028488]. Leukemias also occur in autosomal recessive forms [PMID:19120359]. Cyclic neutropenia is largely outside this risk: "No patients with cyclic or idiopathic neutropenia developed MDS or AML." [PMID:12555210]; the single ELANE/cyclic AML case in the SCNIR "had also received long-term immunosuppressive treatment for an unrelated illness" [PMID:35476051].

### Outcome after MDS/AML and HSCT
After transformation, "hematopoietic stem cell transplantation is the only chance for cure" [PMID:11957196]. SCNIR survivors of AML/MDS treated with chemotherapy plus HSCT were 5/19 (26%) before 2000 and 18/40 (45%) since [PMID:35476051]. In an EBMT analysis of 136 SCN patients transplanted 1990-2012 (pooled genotypes), "The 3-year overall survival (OS) was 82%, and transplant-related mortality (TRM) was 17%" [PMID:26185129]; graft failure was 10%, grade 2-4 acute GVHD 21% at day +90, and no secondary malignancies occurred after a median 4.6 years; transplant under age 10, in recent years, and from HLA-matched related or unrelated donors gave better OS [PMID:26185129].

### Morbidity, complications and quality of life
In a Canadian registry (89 genetic neutropenia patients, ELANE most common), 45 (50.6%) had severe infections and 76.4% at least one infectious complication; febrile neutropenia was commoner in SCN (59.3%) [PMID:42817075]. Other adverse events in SCNIR long-term G-CSF treatment included hepatomegaly, osteoporosis, vasculitis and glomerulonephritis, with deaths in 4 of 14 splenectomy cases, and thrombocytopenia in 4% [PMID:12555210]; growth, development and pregnancy outcome appeared unaffected by G-CSF [PMID:12555210]. Among 76 Turkish SCN patients (HAX1 60.5%, ELANE 19.7%), 39.5% of those with DXA had low bone mineral density and 29.7% of adults osteoporosis, with no BMD difference between HAX1 and ELANE [PMID:42178347]. Periodontitis is frequent: "ELANE mutations correlated with more severe periodontal status than the HAX1 or unknown mutations" [PMID:21796505] (n=14). Quality of life (pooled chronic severe neutropenia survey): adults had significantly worse QOL, fatigue and pain than controls, while children's QOL was comparable to controls [src:michniacki-2021-qol-chronic-severe-neutropenia]; see Section 3 for detail. Recovery: no spontaneous remission is described; ANC response to G-CSF is the route to remission (see Section 8).

### Prognostic factors
**G-CSF dose and response.** Patients on above-median G-CSF dose but below-median ANC response (29%) had "after 10 years, 40% developed MDS/AML and 14% died of sepsis" [PMID:16497969] versus 11% and 4% in responsive patients [PMID:16497969]. Congenital patients who evolved to MDS/AML had higher mean G-CSF dose (12.46 vs 9.6 in all congenital patients, P<.0001) [PMID:35476051]; French registry risk factors were diagnostic category, neutropenia severity, younger age and "strong exposure to G-CSF" [PMID:15642668]. Contrary: MDS/AML occurred "without a predictable relationship to the duration or dose of G-CSF treatment" [PMID:12555210] and no significant relationship to dose or duration in another SCNIR review [PMID:11957196]. SCN1 shows early promyelocyte-to-myelocyte disruption and poor G-CSF response [PMID:38286463].

**Variants.** "Specific mutations (i.e. G214R or C151Y) had a high risk for evolution to AML" [PMID:25427142]; yet "one of the 'benign' mutations was associated with two cases of acute myeloid leukemia" [PMID:25427142]. Severe adverse events were more frequent in SCN than cyclic or overlapping mutations [PMID:25427142]. In the French registry p.Gly214Arg (5% of 143 ELANE patients) was associated with infections, but not genotype overall [PMID:34340247].

**Somatic biomarkers.** Acquired CSF3R mutations were present in 18/23 (78%) transformed CN patients [PMID:16985178] and about 80% of CN patients who developed AML [PMID:19120359]; G-CSF receptor and ras mutations in 82% and 50% of transforming patients [PMID:11957196]. RUNX1 mutations were found in 20 of 31 (64.5%) leukemic/MDS CN patients versus 2.9% of de novo pediatric AML, and "The detection of both RUNX1 and CSF3R mutations could be used as a marker for identifying CN patients with a high risk" [PMID:24523240]. But high-clone CSF3R hematopoiesis may persist for years without leukemia [PMID:16985178]. Annual ultra-deep CSF3R sequencing and deep CSF3R/RUNX1/TP53 sequencing are recommended for monitoring [PMID:30891028; PMID:37008163].

### Key outcome numbers
| Outcome | Value | Scope |
|---|---|---|
| Sepsis mortality on G-CSF | 0.9%/yr; 8% at 10 y [PMID:16497969] | Pooled SCN (SCNIR, n=374) |
| MDS/AML hazard | 2.9%→8.0%/yr (6→12 y) [PMID:16497969]; plateau 2.3%/yr after 10 y [PMID:20456363] | Pooled SCN |
| MDS/AML cumulative | 21% at 10 y [PMID:16497969]; 13% at 8 y [PMID:12555210] | Pooled SCN |
| MDS/AML, mutant vs wild-type ELA2 | 36% vs 25% at 15 y, P=0.96 [PMID:18028488] | ELANE-specific comparison (n=82) |
| MDS/AL French registry | 2.7% at 10 y; 8.1% at 20 y [PMID:15642668] | Pooled (SCN, cyclic, GSDIb, SDS) |
| MDS/AML SCNIR overall | 77/1752; 11.3% of 670 congenital [PMID:35476051] | Pooled (333 ELANE among congenital) |
| HSCT 3-year OS | 82%; TRM 17% [PMID:26185129] | Pooled SCN (n=136) |
| AML/MDS survivors | 26% pre-2000; 45% since [PMID:35476051] | Pooled |


## 12. Treatment

**Scope note.** Nearly all treatment evidence comes from registries and trials that pool all severe congenital neutropenia (SCN) genotypes; *ELANE*-specific numbers are flagged where they exist. NCIT labels below are suggestions only (curator to verify); no NCIT identifiers are in the retrieved sources, so none are given.

### 12.1 Pharmacotherapy: G-CSF

**Standard of care (human clinical, registry/review).** "Daily subcutaneous G-CSF administration is the treatment of choice and leads to a substantial increase in blood neutrophil count, reduction of infections and drastic improvement of quality of life." [PMID:28593997] G-CSF (filgrastim, lenograstim; pegfilgrastim is used as an alternative preparation) raises neutrophil production. In vitro, in patient-derived iPSCs, "high-dose G-CSF (or downstream signaling through AKT/BCL2) rescues the dysgranulopoietic defect in SCN patient-derived iPSCs through C/EBPβ-dependent emergency granulopoiesis" [PMID:26193632].

**Efficacy.** In the randomized phase III trial (n=123; SCN, cyclic and idiopathic neutropenia pooled), filgrastim was given at 3.45–11.50 µg/kg/d subcutaneously, giving "approximately 50% reduction in the incidence and duration of infection-related events and almost 70% reduction in duration of antibiotic use" [PMID:8490166]; 108 of 120 treated patients reached a median ANC ≥1.5 ×10^9/L [PMID:8490166]. Registry reviews (SCNIR, >600 congenital neutropenia patients, all subtypes pooled) report that "more than 95% of these patients respond to recombinant human (rHu)G-CSF with ANCs that can be maintained above 1.0 x 10(9)/L" [PMID:16822461]; In 853 registry patients, mean ANC rose from 0.34 to 3.70 ×10^9/L in the first year [PMID:12555210]. A Canadian registry (89 genetic/suspected genetic neutropenias; ELANE most common, n=30) reported a G-CSF response rate of 90.0% in 60 treated patients, pooled across subtypes [PMID:42817075].

**Poor responders and ELANE-specific differences.** An in vitro paper's introduction states that about 15% of CN patients "do not respond to this cytokine at doses up to 50 μg/kg/day" [PMID:31248972]. For ELANE specifically, bone-marrow and clinical analysis showed "SCN1 and SCN3 presented with severe early-stage disruption between the promyelocyte and myelocyte, leading to a poor response to G-CSF" [PMID:38286463], whereas "CyN, affected at the late polymorphonuclear stage of neutrophil development, showed a strong G-CSF response" [PMID:38286463]. This sits uneasily beside the >90–95% pooled figures, and the retrieved sources do not reconcile the two. Mechanistically (in vitro, gene-edited iPSCs), "we demonstrate that ELANE start codon mutations suffice to induce G-CSF-resistant granulocytic precursor cell death and refractory SCN." [PMID:39560992] Further, "Silencing of SERF1 enhanced survival and differentiation of iPSC-derived neutrophil precursors, restoring their responsiveness to G-CSF." [PMID:39560992] This is an experimental finding, not a therapy.

**Dosing.** The retrieved sources give no standardized schedule: "Treatment with recombinant human granulocyte-colony stimulating factor (G-CSF) is not standardized and scanty data are available on the best schedule to apply." [PMID:22213173] In the US registry the median dose at AML/MDS diagnosis was 7.7 mcg/kg per day [PMID:35476051]. Guidelines state that "Instead of daily dosing, an intermittent schedule (e.g., every other day, one or two injections per week, etc.) could be applied" [PMID:40242664].

**Adverse effects.** "Asymptomatic splenic enlargement occurred frequently; adverse events frequently reported were bone pain, headache, and rash, which were generally mild and easily manageable." [PMID:8490166] Long-term registry events included "hepatomegaly, osteoporosis, vasculitis, glomerulonephritis" [PMID:12555210]; thrombocytopenia developed in 4% [PMID:12555210]. The leukaemia question is covered in 12.6.

**Pegfilgrastim.** In 17 French patients (14 switched after a median 6.9 years of G-CSF), doses ranged 50–286 µg/kg; bone pain was reported by nine, and the authors concluded it "is more difficult to use in congenital neutropenia, with more frequent adverse events and sometimes poor efficacy" [PMID:19618456]. One GSDIb patient died 15 days after a single injection [PMID:19618456]. A later 8-patient SCN cohort (switched after ≥5 years of G-CSF, 5-year follow-up) found "Pegfilgrastim significantly improved ANC levels compared to prior G-CSF treatment" [PMID:41384228] (p = 0.008). It also improved QoL in six patients (FACT-N, p = 0.016), but also "Bone pain was common, leading to discontinuation in one patient" [PMID:41384228] and "Two patients developed hip osteopenia, and one showed progressive splenomegaly" [PMID:41384228]. Evidence is thus small and mixed.

**Pharmacogenomics.** No pharmacogenomic marker of G-CSF dose or toxicity is described in the retrieved sources; none is known to this review. Genotype-linked response (above) is the nearest equivalent.

### 12.2 Prophylaxis and supportive care

Guidelines advise that "In case of recurrent infections, secondary antibacterial prophylaxis could be considered on an individual basis" [PMID:40242664] and that "primary antifungal prophylaxis is also not recommended." [PMID:40242664] Dental care is a recurring theme: periodontal disease severity is "proportional to the depth and duration of neutropenia" [PMID:40242664], and regular professional care is advised [PMID:40242664]. Even with normal ANC on G-CSF, three of four patients of the original Kostmann family had periodontal disease; one carried a heterozygous neutrophil elastase mutation and had severe disease [PMID:16584360] (case series, n=4). A single Kostmann case (ELANE not proven) had periodontal treatment and extractions under antibiotic prophylaxis [PMID:27485710]. G-CSF was "safe for mothers throughout pregnancies and for newborns without any signs of teratogenicity" [PMID:24997149].

### 12.3 Hematopoietic stem cell transplantation (HSCT)

"Hematopoietic stem cell transplantation (HSCT) is still the only treatment available for patients who are refractory to G-CSF treatment." [PMID:16822461] EBMT/SCETIDE analysed 136 SCN patients transplanted 1990–2012: "The 3-year overall survival (OS) was 82%, and transplant-related mortality (TRM) was 17%" [PMID:26185129]; graft failure 10%; grade 2–4 acute GVHD 21%; "No secondary malignancies occurred after a median follow-up of 4.6 years" [PMID:26185129] (pooled genotypes). Outcomes were better for "transplants performed under the age of 10 years, in recent years, and from HLA-matched related or unrelated donors" [PMID:26185129]. In Japan, 18 patients were transplanted for non-response or partial response; 16 were alive in complete remission at median 6.5 years, with TRM 5.6% [PMID:20331518]. A review concludes HCT "may be considered in selected low-risk patients given the life-long risk of malignancy and infection" [PMID:22080845]. Guidelines state that unaffected related donors "should always undergo genetic screening" [PMID:37008163].

### 12.4 Preclinical and investigational therapies (none in clinic)

*Gene editing (in vitro/ex vivo, patient cells).* CRISPR/Cas9 RNP *ELANE* knockout gave granulocytic differentiation "comparable to healthy individuals" [PMID:31248972], with normal phagocytosis, ROS and chemotaxis; autologous transplantation was proposed, not tested. MILESTONE (two Cas9D10A nickases at the ELANE promoter TATA box) "restored defective neutrophil differentiation of ELANE-CN CD34+ hematopoietic stem and progenitor cells (HSPCs)" [PMID:38556793], with on-target efficiencies over 90% and no off-target sites or translocations detected. Adenine base editing (PRECISE) reached editing in CN patient cells above 68% only with protein delivery: "only protein-based ABE delivery achieved over 68% editing in CN patient cells" [PMID:41438873]. A head-to-head comparison in CD34+ cells of two patients found that for all five strategies (universal/allele-specific knockout, AAV6 HDR correction, allele-specific ssODN HDR) "All strategies were not toxic, had at least 30% editing, and rescued granulopoiesis in vitro." [PMID:39436283] Allele-specific approaches had the best off-target profiles [PMID:39436283].

*NE inhibitors (in vitro).* Sivelestat "corrected dysgranulopoiesis by restoring normal intracellular NE localization in primary granules" [PMID:26193632] (in iPSCs). MK0339, a beta-lactam, promoted survival and mature neutrophil formation in three models; it is described as an agent "that had been tested in clinical trials and shown to have a favorable safety profile" [PMID:28754797] (not in SCN). Alvelestat is not on any retrieved source. Flavopiridol rescued granulopoiesis in CD34+ cells and two zebrafish models, but across different gene mutations, not ELANE-specific [PMID:39653038].

*RNA, targeted or immunotherapy:* none identified in the retrieved sources. *Trials:* no ELANE-specific NCT trial was found by the retrieval team.

### 12.5 Surgery

No retrieved source presents splenectomy as a current treatment; the registry noted "deaths in 4 of 14 cases requiring splenectomy" [PMID:12555210].

### 12.6 Outcomes, algorithm and personalization

On long-term G-CSF (374 SCN patients), sepsis mortality was stable at 0.9% per year, but MDS/AML hazard rose from 2.9% per year after 6 years to 8.0% per year after 12 years [PMID:16497969]; an update found "the annual risk of MDS/AML attained a plateau (2.3%/year after 10 years)" [PMID:20456363]. Less-responsive patients (29%) had 40% MDS/AML and 14% sepsis death at 10 years, versus 11% and 4% [PMID:16497969]. ELANE mutation status alone did not change leukaemia risk (36% vs 25% at 15 years, P=0.96; 82 patients) [PMID:18028488], yet SCNIR links G214R or C151Y to higher risk [PMID:40242664]. Dose–risk data conflict: no predictable relationship to dose or duration [PMID:12555210], versus higher doses in transformers [PMID:35476051].

**Suggested algorithm (synthesized from the retrieved sources, not a single guideline):** (1) baseline marrow before G-CSF [PMID:37008163]; (2) first-line daily or intermittent G-CSF titrated to ANC; (3) annual marrow, cytogenetics and CSF3R/RUNX1/TP53 sequencing [PMID:37008163]; (4) HSCT for poor responders needing more than 10 mcg/kg/d [PMID:40242664], clonal evolution or overt MDS/AML — "the only chance for cure" [PMID:11957196]; with soft MDS signs, reducing G-CSF is an option [PMID:11957196].

### 12.7 Treatment summary

| Treatment | Status / evidence | Suggested NCIT term (curator to verify) |
|---|---|---|
| Filgrastim | Standard; RCT, registries | Filgrastim |
| Lenograstim | Used (French registry) | Lenograstim |
| Pegfilgrastim | Small series, mixed | Pegfilgrastim |
| Antibacterial prophylaxis | Individualized | Antibiotic Prophylaxis |
| Antifungal prophylaxis | Not recommended | Antifungal Agent |
| Allogeneic HSCT | Curative; 3-yr OS 82% | Allogeneic Hematopoietic Stem Cell Transplantation |
| CRISPR/base/promoter editing | Preclinical | Gene Therapy |
| Sivelestat, MK0339 | In vitro | Neutrophil Elastase Inhibitor |
| Splenectomy | Historical, hazardous | Splenectomy |
| Dental care | Supportive | Dental Care |


## 13. Prevention

### 13.1 Primary prevention
Primary prevention of the disease is not possible: it is an autosomal dominant condition caused by *ELANE* variants. The only primary-prevention option is reproductive: "Prenatal testing for a pregnancy at increased risk and preimplantation genetic testing are possible if the family-specific pathogenic variant is known." [PMID:20301705] No PGT outcome series is in the retrieved sources.

### 13.2 Secondary prevention: early diagnosis and family testing
GeneReviews advises to "Evaluate sibs and other at-risk relatives by molecular genetic testing for the ELANE pathogenic variant found in the proband" [PMID:20301705], because previously unrecognized mild disease may benefit from treatment. European guidance notes that "neutropenia may have varying severity within the same family" [PMID:37008163] and that "Unexplained infant deaths or miscarriages can be also linked to CN" [PMID:37008163]. Genetic testing of newborns in known families "does not replace subsequent BM evaluation" [PMID:37008163]. Sanger sequencing of *ELANE* is the recommended first genetic test in typical cases (mutated in about 45% of severe CN) [PMID:37008163].

**Mosaicism caveat (human case reports).** A sperm donor carrying *ELANE* S97L had the allele in 18% of his sperm gene pool but not in lymphocytes, neutrophils or buccal mucosa (gonadal mosaicism), and fathered eight children with SCN-type or cyclic phenotypes [PMID:20582973]. In another family a de novo V83D variant was "not detected in his asymptomatic parents" [PMID:34968504], yet "46.01% of his father's sperm cells had the same mutation" [PMID:34968504]. Blood testing of unaffected parents therefore cannot exclude recurrence.

### 13.3 Tertiary prevention
*Infection prevention.* G-CSF is the main tertiary measure (see Section 12). In the US registry (pooled genotypes), infection deaths occurred mostly when G-CSF was not given, did not work, or after HSCT [PMID:35476051]. Secondary antibacterial prophylaxis may be considered individually; primary antifungal prophylaxis is not recommended [PMID:40242664].

*Malignancy surveillance.* "Those with congenital neutropenia not undergoing HSCT require surveillance for malignant transformation to MDS/AML." [PMID:20301705] Guidelines recommend "Annual BM examination (aspiration, trephine biopsy, and cytogenetic evaluation) is recommended for CN and other BM failure syndromes independent of ANC and treatment with G-CSF." [PMID:37008163] Follow-up should include "at least, deep sequencing of CSF3R, RUNX1, and TP53 should be performed." [PMID:37008163] Guidelines also advise annual NGS leukemia predisposition panel and SNP array (marrow, or peripheral myeloid cells if marrow is unavailable) [PMID:37008163]. Annual ultra-deep *CSF3R* sequencing of the critical region has also been suggested, reaching 0.01% allele frequency [PMID:30891028]. *ELANE* mutation status did not significantly alter risk in an 82-patient cohort, so "Patients with either mutant or wild-type ELA2 should be followed closely for leukaemic transformation." [PMID:18028488] Cyclic neutropenia "is not associated with risk of malignancy or conversion to leukemia." [PMID:20301705]

*Dose reduction.* With isolated soft signs of MDS, "One option is to reduce the G-CSF dosage as much as possible, and observe the tempo of progression" [PMID:11957196]; intermittent schedules may limit exposure [PMID:40242664].

### 13.4 Immunization
"There are no contraindications for inactivated vaccines in neutropenia." [PMID:33456332] "Live bacterial vaccines are contraindicated." [PMID:33456332] Live viral vaccines are generally encouraged but may be precluded if adaptive immunity is defective [PMID:33456332]. Guidance is expert opinion: "While there are virtually no studies addressing the safety and effectiveness of vaccination in neutropenia, expert opinions provide information on immunization policy" [PMID:33456332]. The 2025 European guideline states "Live viral vaccines are indicated if immunodeficiency is excluded" [PMID:40242664]; it also says routine live attenuated vaccines are indicated per national regulations in patients without additional immune defect: "routine inactivated and live attenuated vaccines against bacterial and viral diseases are indicated according to the respective national regulations" [PMID:40242664]. This differs from the bacterial-vaccine contraindication above. The sources disagree on live bacterial vaccines; the retrieved sources do not resolve this.

### 13.5 Screening programs
No retrieved source describes newborn screening for SCN or any population screening program; none is supported here. Targeted testing of at-risk relatives and newborns (13.2) is the available approach.

### 13.6 Genetic counseling and pregnancy
Inheritance is autosomal dominant; "One parent of a proband is usually affected. De novo pathogenic variants have been identified; their frequency is unknown." [PMID:20301705] "Each child of an individual with an ELANE pathogenic variant has a 50% chance of inheriting the variant." [PMID:20301705] In the European registry, "neutropenia was passed on to the newborn in 58% from female and in 62% from male patients with ELANE mutations" [PMID:24997149]. In 38 pregnancies in 21 women with chronic neutropenia, "No major differences were seen between treated and untreated women with respect to pregnancy outcome, newborn complications and infections" [PMID:24997149]. Authors conclude that "genetic counseling prior to conception and supportive care of mothers during pregnancy are crucial." [PMID:24997149]

### 13.7 Behavioral, public-health and environmental measures
Good dental hygiene with regular professional care is advised for untreated or refractory neutropenia [PMID:40242664]; normal ANC on G-CSF did not prevent periodontal disease in a 4-patient case series [PMID:16584360]. "There is no need to avoid public places, as most infections are as a result of common organisms that occur on body surfaces." [PMID:20301705] No environmental or public-health preventive measures apply, as the retrieved sources identify no environmental cause.


## 14. Other Species / Natural Disease

### 14.1 Taxonomy and orthologs

Human *ELANE* (HGNC:3309) is the disease gene. Its mouse ortholog is *Elane* ("Elane MGI Mouse Gene Detail - MGI:2679229 - elastase, neutrophil expressed"), NCBI Gene 50701, on mouse Chr10 (MGI lists Chr10:79722146-79724050) [src:mgi-2679229-elane-mouse-gene]. MGI alternative symbols include *Ela2* and *NE* [src:mgi-2679229-elane-mouse-gene], so older mouse papers use *Ela2*. Taxon IDs are not given in the retrieved sources, except that the canine OMIA record suffix 9615 corresponds to dog [src:omia-000248-canine-cyclic-neutropenia]. Suggested (curator to verify): human NCBITaxon:9606, mouse NCBITaxon:10090, dog NCBITaxon:9615, zebrafish NCBITaxon:7955.

### 14.2 Naturally occurring disease: canine cyclic hematopoiesis

Gray collies develop canine cyclic hematopoiesis, a naturally occurring cyclic neutropenia. OMIA lists it as "Mode of inheritance: Autosomal recessive", single-gene, linked to "MONDO:1012055: cyclic neutropenia, AP3B1-related, dog", with the key variant first reported in 2003 [src:omia-000248-canine-cyclic-neutropenia] (database record, OMIA:000248-9615). The causal gene is not *ELA2/ELANE*: "homozygous mutation of the gene encoding the dog adaptor protein complex 3 (AP3) beta-subunit, directing trans-Golgi export of transmembrane cargo proteins to lysosomes, causes canine cyclic hematopoiesis" and the dog disease "is not caused by mutations in ELA2 (data not shown)" [PMID:12897784].

**Relevance to NE trafficking.** The same study links the dog gene to the human disease through NE sorting: "C-terminal processing of neutrophil elastase exposes an AP3 interaction signal responsible for redirecting neutrophil elastase trafficking from membranes to granules." and "Disruption of either neutrophil elastase or AP3 perturbs the intracellular trafficking of neutrophil elastase." [PMID:12897784]. In humans, "most mutations in ELA2 that cause SCN lead to exclusive membrane localization" [PMID:12897784], whereas cyclic-neutropenia mutations mostly prevent membrane localization. The dog is thus a trafficking-defect phenocopy upstream of NE, not an *ELANE* model. The dog disease is autosomal recessive, whereas SCN1 is autosomal dominant (HP:0000006 in HPO [src:hpo-2026-omim-202700-annotations]); the two are therefore genetically distinct, though they may converge on NE mislocalization (inferred). Whether the dog shows SCN-type (non-cyclic) disease is not addressed in the retrieved sources.

### 14.3 Veterinary relevance, conservation, zoonosis

The retrieved sources cover no veterinary management, breeding programme, or prevalence data for the canine disease. Comparative biology: mouse *Elane* knockout mice are more susceptible to Gram-negative sepsis [PMID:9585238], but "Gene targeting of ELA2 has thus far failed to recapitulate neutropenia in mice" [PMID:17053055]. Sequence or domain conservation between species is not described in the retrieved sources. Zoonotic transmission is not applicable (a heritable, non-infectious disorder).


## 15. Model Organisms

### 15.1 Overview

No single model reproduces human SCN1. Mouse models carrying *Elane* mutations do not become neutropenic, so mechanism and drug work rests mainly on human iPSC and myeloid cell-line systems, with zebrafish added recently. Genotype-phenotype claims below are limited to what the abstracts state.

### 15.2 Mouse models (model organism)

- **Elane knockout (Belaaouaj 1998).** "NE-/- mice are more susceptible than their normal littermates to sepsis and death following intraperitoneal infection with Gram negative (Klebsiella pneumoniae and Escherichia coli) but not Gram positive (Staphylococcus aureus) bacteria." [PMID:9585238] Neutrophils "migrate normally to sites of infection in the absence of NE, but that NE is required for maximal intracellular killing of Gram negative bacteria" [PMID:9585238]. The abstract does not report neutrophil counts. It models loss of NE function, which is not the SCN mechanism [PMID:33968054].
- **V72M knock-in (Grenda 2002).** "Mice heterozygous and homozygous for the V72M allele have normal numbers of circulating neutrophils, and no accumulation of myeloid precursors in the bone marrow was observed." [PMID:12384420] There was no cycling, normal apoptosis and normal stress granulopoiesis; mutant NE mRNA and active protein were expressed; "To date, no cases of leukemia have been detected." [PMID:12384420]. Authors conclude V72M "is not sufficient to induce an SCN phenotype or leukemia in mice" [PMID:12384420].
- **G193X knock-in (Nanua 2011).** Truncated NE "is rapidly degraded"; precursors lack basal UPR but are sensitive to chemical ER stress; "Basal and stress granulopoiesis after myeloablative therapy are normal in these mice." [PMID:21285438] Perk inactivation had no effect on basal granulopoiesis; however, "inhibition of the ER-associated degradation (ERAD) pathway using a proteosome inhibitor resulted in marked neutropenia in G193X Elane" [PMID:21285438]. This is an induced (second-hit) neutropenia model.
- A review summarises: "Gene targeting of ELA2 has thus far failed to recapitulate neutropenia in mice" [PMID:17053055].

### 15.3 Zebrafish

Nasri 2025 reports "two zebrafish CN models in vivo" in which "low-dose flavopiridol rescued defective granulopoiesis" without toxic effects, alongside primary CD34+ cells of CN patients "with different inherited gene mutations" [PMID:39653038]. The abstract does not state that the zebrafish models are *ELANE*-specific, and the zebrafish genotypes are not stated in the retrieved abstract. Flavopiridol also restored granulopoiesis caused by diminished CEBPA expression [PMID:39653038].

### 15.4 Patient-derived iPSC models (in vitro)

Patient iPSCs "recapitulate hematopoietic and molecular phenotypes" [PMID:24184683]; normal and SCN patient iPSCs with genome editing "recapitulate the major features of granulopoiesis" [PMID:26193632]. Nayak 2015 showed promyelocyte death, NE mislocalization and UPR, rescued by sivelestat or high-dose G-CSF [PMID:26193632]. Nayak 2024 gene-edited start-codon mutations "suffice to induce G-CSF-resistant granulocytic precursor cell death", and SERF1 silencing restored G-CSF responsiveness [PMID:39560992]. Nasri 2020 used iPSCs from 2 CN patients and primary HSPCs from 4; CRISPR/Cas9 RNP ELANE knockout gave differentiation "comparable to healthy individuals" with normal phagocytosis, ROS and chemotaxis [PMID:31248972]. Nasri 2025 built an isogenic ELANE-CN iPSC model [PMID:39653038]. Limitation: abstract-level n is mostly not stated; iPSC granulopoiesis is in vitro and lacks marrow niche and infection context.

### 15.5 Cell lines and induced systems

HL-60 cells transduced with G185R show accelerated apoptosis of differentiating cells and nuclear/plasma-membrane NE [PMID:15657182]; NE mutants, not normal NE, accelerate HL-60 apoptosis [PMID:12763135]. Makaryan 2017 used iPSCs plus transient and regulated HL-60 models: "In all 3 models, the cells expressing the mutant enzyme had reduced survival", and inhibitors, particularly MK0339, "promoted cell survival and increased formation of mature neutrophils" [PMID:28754797]. Garg 2020 inducible G185R in murine 32D and human NB4 cells reduced differentiation without UPR induction [PMID:32299910] (contrary to the UPR model). Chemical ER-stress and proteasome-inhibitor challenges are induced models in mice [PMID:21285438].

### 15.6 Summary table

| Model | Type | Genotype | Phenotype recapitulation | Limitation | Source |
|---|---|---|---|---|---|
| Elane-/- mouse | knockout | NE null | impaired Gram-negative killing; migration normal | loss of function; neutrophil counts not reported in abstract | [PMID:9585238] |
| V72M knock-in mouse | knock-in | Ela2 V72M het/hom | none: normal neutrophils, no leukemia | not neutropenic | [PMID:12384420] |
| G193X knock-in mouse | knock-in | Elane G193X | neutropenia only after proteasome inhibitor | normal basal granulopoiesis | [PMID:21285438] |
| Zebrafish CN models | in vivo | not stated as ELANE-specific | drug rescue of granulopoiesis | genotype unclear in card | [PMID:39653038] |
| Patient/isogenic iPSC | in vitro | ELANE point and start-codon variants | promyelocyte death, differentiation arrest, G-CSF resistance | in vitro | [PMID:26193632; PMID:39560992; PMID:24184683] |
| HL-60 | cell line | G185R and other NE mutants | accelerated apoptosis, mislocalization | single mutants, leukemic line | [PMID:15657182; PMID:28754797] |
| 32D / NB4 | cell line | inducible G185R | impaired differentiation, no UPR | not a UPR model | [PMID:32299910] |

### 15.7 Applications and resources

Applications: NE inhibitor screening (sivelestat, MK0339) [PMID:26193632; PMID:28754797]; CRISPR gene editing [PMID:31248972]; drug repurposing (flavopiridol) [PMID:39653038]; target identification (SERF1) [PMID:39560992]. Mouse resources: MGI:2679229 [src:mgi-2679229-elane-mouse-gene]. Suggested (curator to verify): NCBITaxon:10090 mouse, NCBITaxon:7955 zebrafish; cell lines are not in the retrieved sources with RRIDs.



## Open Questions

These are the gaps the writers reported and the parts of the plan that the evidence did not cover well.

- **Identifiers.** Three mappings could not be confirmed and need curator review:
  - The ICD-10 code D70.0 is unconfirmed; Orphanet maps the entry to D70.
  - The ICD-11 code 4B00.00 rests only on the Orphanet mapping.
  - Orphanet maps ORPHA:486 to MONDO:0008742, not MONDO:0042490.

  The OMIM 202700 clinical synopsis and the GeneReviews full text could not be fetched (access blocked), so only their abstract-level content is cited.
- **ELANE-specific frequencies.** The main phenotypes have no ELANE-specific frequencies: infections, oral ulcers, periodontitis, monocytosis, eosinophilia and osteoporosis. The HPO annotations for OMIM:202700 carry no frequency values. ELANE-specific penetrance, sex ratio, age distribution and incidence or prevalence are also unknown. The only population-based incidence (Sweden, 1.0/100,000 live births) pools all genotypes.
- **Genotype–phenotype and leukemia risk.** The sources disagree. A large SCNIR review marks G214R and C151Y as high-risk variants. However, an 82-patient SCNIR analysis found no difference in MDS/AML risk by ELANE status, and one variant called 'benign' was linked to two AML cases. The role of G-CSF dose is also disputed: some registry analyses report a dose effect and others do not. No variant-level cumulative-incidence data were found.
- **G-CSF response in ELANE patients.** Pooled registries report more than 90% response. Newer ELANE-focused data suggest poorer response, especially with start-codon variants. No dose-response series limited to ELANE patients was found.
- **Mechanism.** It is unresolved how much each branch contributes: UPR/misfolding, mislocalization, and truncation with aggregation. Several systems showed no UPR: the Garg 2020 inducible cell model, the Nanua 2011 mice and the Nayak 2024 start-codon iPSCs. No constitutional epigenetic data, single-cell atlas of ELANE marrow, proteomic or metabolomic profile, or CRISPR screen was found.
- **Therapy.** No ELANE-specific clinical trials (NCT records) were found, including for gene editing or for elastase inhibitors (sivelestat, alvelestat). No pharmacogenomic data exist. NCIT intervention IDs were not retrieved and are given as suggestions only.
- **Quality of life.** No EQ-5D, SF-36 or PedsQL data specific to ELANE patients were found.
- **Models and other species.** The genotypes of the zebrafish congenital neutropenia models are not stated in the retrieved abstracts. No naturally occurring ELANE disease in animals was identified.

## References

- PMID:10581030 Horwitz M et al. 1999. Mutations in ELA2, encoding neutrophil elastase, define a 21-day biological clock in cyclic haematopoiesis. https://pubmed.ncbi.nlm.nih.gov/10581030/ evidence: citations/horwitz-1999-elane-21-day-clock.md
- PMID:11001877 Dale et al. 2000. Mutations in the gene encoding neutrophil elastase in congenital and cyclic neutropenia. https://pubmed.ncbi.nlm.nih.gov/11001877/ evidence: citations/dale-2000-elane-mutations-congenital-cyclic-neutropenia.md
- PMID:11519978 Carlsson G, Fasth A 2001. Infantile genetic agranulocytosis, morbus Kostmann: presentation of six cases from the original "Kostmann family" and a review. https://pubmed.ncbi.nlm.nih.gov/11519978/ evidence: citations/carlsson-2001-kostmann-family-six-cases-review.md
- PMID:11957196 Freedman MH et al. 2002. Risk of myelodysplastic syndrome and acute myeloid leukemia in congenital neutropenias. https://pubmed.ncbi.nlm.nih.gov/11957196/ evidence: citations/freedman-2002-mds-aml-congenital-neutropenias.md
- PMID:12384420 Grenda DS et al. 2002. Mice expressing a neutrophil elastase mutation derived from patients with severe congenital neutropenia have normal granulopoiesis. https://pubmed.ncbi.nlm.nih.gov/12384420/ evidence: citations/grenda-2002-elane-v72m-knock-in-mice.md
- PMID:12387964 Pütsep K, Carlsson G, Boman HG 2002. Deficiency of antibacterial peptides in patients with morbus Kostmann: an observation study. https://pubmed.ncbi.nlm.nih.gov/12387964/ evidence: citations/puetsep-2002-antibacterial-peptides-morbus-kostmann.md
- PMID:12555210 Dale et al. 2003. Severe chronic neutropenia: treatment and follow-up of patients in the Severe Chronic Neutropenia International Registry. https://pubmed.ncbi.nlm.nih.gov/12555210/ evidence: citations/dale-2003-scnir-treatment-followup.md
- PMID:12763135 Aprikyan Andrew A G; Kutyavin Tatyana; Stein Steven et al. 2003. Cellular and molecular abnormalities in severe congenital neutropenia predisposing to leukemia. https://pubmed.ncbi.nlm.nih.gov/12763135/ evidence: citations/aprikyan-2003-scn-leukemia-apoptosis.md
- PMID:12897784 Benson KF et al. 2003. Mutations associated with neutropenia in dogs and humans disrupt intracellular transport of neutrophil elastase. https://pubmed.ncbi.nlm.nih.gov/12897784/ evidence: citations/benson-2003-dog-ap3b1-neutrophil-elastase.md
- PMID:14962902 Bellanné-Chantelot et al. 2004. Mutations in the ELA2 gene correlate with more severe expression of neutropenia: a study of 81 patients from the French Neutropenia Register. https://pubmed.ncbi.nlm.nih.gov/14962902/ evidence: citations/bellanne-chantelot-2004-ela2-mutations-french-register.md
- PMID:15642668 Donadieu J et al. 2005. Analysis of risk factors for myelodysplasias, leukemias and death from infection among patients with congenital neutropenia. Experience of the French Severe Chronic Neutropenia Study Group. https://pubmed.ncbi.nlm.nih.gov/15642668/ evidence: citations/donadieu-2005-risk-factors-myelodysplasia-leukemia.md
- PMID:15657182 Massullo Pam; Druhan Lawrence J; Bunnell Bruce A et al. 2005. Aberrant subcellular targeting of the G185R neutrophil elastase mutant associated with severe congenital neutropenia induces premature apoptosis of differentiating promyelocytes. https://pubmed.ncbi.nlm.nih.gov/15657182/ evidence: citations/massullo-2005-g185r-elastase-targeting.md
- PMID:16497969 Rosenberg PS et al. 2006. The incidence of leukemia and mortality from sepsis in patients with severe congenital neutropenia receiving long-term G-CSF therapy. https://pubmed.ncbi.nlm.nih.gov/16497969/ evidence: citations/rosenberg-2006-leukemia-incidence-g-csf.md
- PMID:16551967 Köllner Inga; Sodeik Beate; Schreek Sabine et al. 2006. Mutations in neutrophil elastase causing congenital neutropenia lead to cytoplasmic protein accumulation and induction of the unfolded protein response. https://pubmed.ncbi.nlm.nih.gov/16551967/ evidence: citations/kollner-2006-elane-mutations-upr.md
- PMID:16584360 Carlsson G, Wahlin YB, Johansson A 2006. Periodontal disease in patients from the original Kostmann family with severe congenital neutropenia. https://pubmed.ncbi.nlm.nih.gov/16584360/ evidence: citations/carlsson-2006-periodontal-disease-kostmann-family.md
- PMID:16822461 Welte et al. 2006. Severe congenital neutropenia. https://pubmed.ncbi.nlm.nih.gov/16822461/ evidence: citations/welte-2006-severe-congenital-neutropenia-review.md
- PMID:16985178 Germeshausen M; Ballmaier M; Welte K 2007. Incidence of CSF3R mutations in severe congenital neutropenia and relevance for leukemogenesis: Results of a long-term survey. https://pubmed.ncbi.nlm.nih.gov/16985178/ evidence: citations/germeshausen-2007-csf3r-incidence-scn.md
- PMID:17053055 Horwitz et al. 2007. Neutrophil elastase in cyclic and severe congenital neutropenia. https://pubmed.ncbi.nlm.nih.gov/17053055/ evidence: citations/horwitz-2007-neutrophil-elastase-cyclic-severe-congenital.md
- PMID:17063141 Skokowa Julia; Cario Gunnar; Uenalan Murat et al. 2006. LEF-1 is crucial for neutrophil granulocytopoiesis and its expression is severely reduced in congenital neutropenia. https://pubmed.ncbi.nlm.nih.gov/17063141/ evidence: citations/skokowa-2006-lef1-scn-granulopoiesis.md
- PMID:17436313 Salipante et al. 2007. Double de novo mutations of ELA2 in cyclic and severe congenital neutropenia. https://pubmed.ncbi.nlm.nih.gov/17436313/ evidence: citations/salipante-2007-double-de-novo-elane.md
- PMID:17761833 Grenda David S; Murakami Mark; Ghatak Jhuma et al. 2007. Mutations of the ELA2 gene found in patients with severe congenital neutropenia induce the unfolded protein response and cellular apoptosis. https://pubmed.ncbi.nlm.nih.gov/17761833/ evidence: citations/grenda-2007-elane-upr-apoptosis.md
- PMID:18028488 Rosenberg PS et al. 2008. Neutrophil elastase mutations and risk of leukaemia in severe congenital neutropenia. https://pubmed.ncbi.nlm.nih.gov/18028488/ evidence: citations/rosenberg-2008-elane-mutations-leukemia-risk.md
- PMID:19020310 Germeshausen M; Welte K; Ballmaier M 2009. In vivo expansion of cells expressing acquired CSF3R mutations in patients with severe congenital neutropenia. https://pubmed.ncbi.nlm.nih.gov/19020310/ evidence: citations/germeshausen-2009-csf3r-in-vivo-expansion.md
- PMID:19120359 Zeidler C; Germeshausen M; Klein C; Welte K 2009. Clinical implications of ELA2-, HAX1-, and G-CSF-receptor (CSF3R) mutations in severe congenital neutropenia. https://pubmed.ncbi.nlm.nih.gov/19120359/ evidence: citations/zeidler-2009-clinical-implications-csf3r.md
- PMID:19182797 Skokowa Julia; Lan Dan; Thakur Basant Kumar et al. 2009. NAMPT is essential for the G-CSF-induced myeloid differentiation via a NAD(+)-sirtuin-1-dependent pathway. https://pubmed.ncbi.nlm.nih.gov/19182797/ evidence: citations/skokowa-2009-nampt-gcsf-granulopoiesis.md
- PMID:19618456 Beaupain et al. 2009. Is pegfilgrastim safe and effective in congenital neutropenia? An analysis of the French Severe Chronic Neutropenia registry. https://pubmed.ncbi.nlm.nih.gov/19618456/ evidence: citations/beaupain-2009-pegfilgrastim-congenital-neutropenia.md
- PMID:19620402 Skokowa Julia; Fobiwe John Paul; Dan Lan et al. 2009. Neutrophil elastase is severely down-regulated in severe congenital neutropenia independent of ELA2 or HAX1 mutations but dependent on LEF-1. https://pubmed.ncbi.nlm.nih.gov/19620402/ evidence: citations/skokowa-2009-elane-down-lef1.md
- PMID:19775295 Xia et al. 2009. Prevalence of mutations in ELANE, GFI1, HAX1, SBDS, WAS and G6PC3 in patients with severe congenital neutropenia. https://pubmed.ncbi.nlm.nih.gov/19775295/ evidence: citations/xia-2009-prevalence-mutations-severe-congenital.md
- PMID:20301705 Adam et al. 2018. ELANE-Related Neutropenia. https://pubmed.ncbi.nlm.nih.gov/20301705/ evidence: citations/dale-2018-elane-related-neutropenia-genereviews.md
- PMID:20331518 Oshima et al. 2010. Hematopoietic stem cell transplantation in patients with severe congenital neutropenia: an analysis of 18 Japanese cases. https://pubmed.ncbi.nlm.nih.gov/20331518/ evidence: citations/oshima-2010-hsct-scn-japan.md
- PMID:20456363 Rosenberg PS et al. 2010. Stable long-term risk of leukaemia in patients with severe congenital neutropenia maintained on G-CSF therapy. https://pubmed.ncbi.nlm.nih.gov/20456363/ evidence: citations/rosenberg-2010-stable-long-term-leukaemia-risk.md
- PMID:20582973 Newburger PE et al. 2010. Cyclic neutropenia and severe congenital neutropenia in patients with a shared ELANE mutation and paternal haplotype: evidence for phenotype determination by modifying genes. https://pubmed.ncbi.nlm.nih.gov/20582973/ evidence: citations/newburger-2010-cyclic-scn-shared-elane.md
- PMID:21285438 Nanua et al. 2011. Activation of the unfolded protein response is associated with impaired granulopoiesis in transgenic mice expressing mutant Elane. https://pubmed.ncbi.nlm.nih.gov/21285438/ evidence: citations/nanua-2011-elane-unfolded-protein-response.md
- PMID:21595885 Donadieu et al. 2011. Congenital neutropenia: diagnosis, molecular bases and patient management. https://pubmed.ncbi.nlm.nih.gov/21595885/ evidence: citations/donadieu-2011-congenital-neutropenia-diagnosis.md
- PMID:21796505 Ye Y, Carlsson G, Wondimu B 2011. Mutations in the ELANE gene are associated with development of periodontitis in patients with severe congenital neutropenia. https://pubmed.ncbi.nlm.nih.gov/21796505/ evidence: citations/ye-2011-elane-periodontitis-scn.md
- PMID:22080845 Connelly et al. 2012. Hematopoietic stem cell transplantation for severe congenital neutropenia. https://pubmed.ncbi.nlm.nih.gov/22080845/ evidence: citations/connelly-2012-hsct-scn-review.md
- PMID:22213173 Fioredda F; Calvillo M; Bonanomi S; Coliva T; Tucci F; Farruggia P; Pillon M; Martire B; Ghilardi R; Ramenghi U; Renga D; Menna G; Pusiol A; Barone A; Gambineri E; Palazzi G; Casazza G; Lanciotti M; Dufour C; 2012. Congenital and acquired neutropenias consensus guidelines on therapy and follow-up in childhood from the Neutropenia Committee of the Marrow Failure Syndrome Group of the AIEOP (Associazione Italiana Emato-Oncologia Pediatrica). https://pubmed.ncbi.nlm.nih.gov/22213173/ evidence: citations/fioredda-2012-aieop-neutropenia-guidelines.md
- PMID:22371884 Beekman R et al. 2012. Sequential gain of mutations in severe congenital neutropenia progressing to acute myeloid leukemia. https://pubmed.ncbi.nlm.nih.gov/22371884/ evidence: citations/beekman-2012-sequential-gain-mutations-aml.md
- PMID:22624626 Carlsson et al. 2012. Incidence of severe congenital neutropenia in Sweden and risk of evolution to myelodysplastic syndrome/leukaemia. https://pubmed.ncbi.nlm.nih.gov/22624626/ evidence: citations/carlsson-2012-sweden-severe-congenital-neutropenia-incidence.md
- PMID:23454784 Alizadeh et al. 2013. Different pattern of gene mutations in Iranian patients with severe congenital neutropenia (including 2 new mutations). https://pubmed.ncbi.nlm.nih.gov/23454784/ evidence: citations/iranian-2013-gene-mutations-severe-congenital-neutropenia.md
- PMID:23463630 Germeshausen M et al. 2013. The spectrum of ELANE mutations and their implications in severe congenital and cyclic neutropenia. https://pubmed.ncbi.nlm.nih.gov/23463630/ evidence: citations/germeshausen-2013-elane-spectrum.md
- PMID:24184683 Tidwell et al. 2014. Neutropenia-associated ELANE mutations disrupting translation initiation produce novel neutrophil elastase isoforms. https://pubmed.ncbi.nlm.nih.gov/24184683/ evidence: citations/tidwell-2014-elane-translation-initiation.md
- PMID:24523240 Skokowa J et al. 2014. Cooperativity of RUNX1 and CSF3R mutations in severe congenital neutropenia: a unique pathway in myeloid leukemogenesis. https://pubmed.ncbi.nlm.nih.gov/24523240/ evidence: citations/skokowa-2014-runx1-csf3r-cooperativity.md
- PMID:24997149 Zeidler C et al. 2014. Outcome and management of pregnancies in severe chronic neutropenia patients by the European Branch of the Severe Chronic Neutropenia International Registry. https://pubmed.ncbi.nlm.nih.gov/24997149/ evidence: citations/zeidler-2014-pregnancies-scn-european-registry.md
- PMID:25162927 Shu et al. 2015. Clinical characteristics of severe congenital neutropenia caused by novel ELANE gene mutations. https://pubmed.ncbi.nlm.nih.gov/25162927/ evidence: citations/shu-2015-china-novel-elane-severe-congenital-neutropenia.md
- PMID:25284454 Lebel et al. 2015. Genetic analysis and clinical picture of severe congenital neutropenia in Israel. https://pubmed.ncbi.nlm.nih.gov/25284454/ evidence: citations/lebel-2015-israel-severe-congenital-neutropenia-genetics.md
- PMID:25427142 Makaryan et al. 2015. The diversity of mutations and clinical outcomes for ELANE-associated neutropenia. https://pubmed.ncbi.nlm.nih.gov/25427142/ evidence: citations/makaryan-2015-elane-mutation-diversity.md
- PMID:25642312 Farruggia et al. 2015. Diagnosis and management of primary autoimmune neutropenia in children: insights for clinicians. https://pubmed.ncbi.nlm.nih.gov/25642312/ evidence: citations/farruggia-2015-autoimmune-neutropenia-diagnosis.md
- PMID:26185129 Fioredda et al. 2015. Stem cell transplantation in severe congenital neutropenia: an analysis from the European Society for Blood and Marrow Transplantation. https://pubmed.ncbi.nlm.nih.gov/26185129/ evidence: citations/fioredda-2015-sct-scn-ebmt.md
- PMID:26193632 Nayak et al. 2015. Pathogenesis of ELANE-mutant severe neutropenia revealed by induced pluripotent stem cells. https://pubmed.ncbi.nlm.nih.gov/26193632/ evidence: citations/nayak-2015-elane-ipsc-pathogenesis.md
- PMID:27485710 Fernandes et al. 2016. Kostmann syndrome: oral aspects and 10-year follow-up case report. https://pubmed.ncbi.nlm.nih.gov/27485710/ evidence: citations/fernandes-2016-kostmann-oral-aspects.md
- PMID:28593997 Skokowa et al. 2017. Severe congenital neutropenias. https://pubmed.ncbi.nlm.nih.gov/28593997/ evidence: citations/skokowa-2017-severe-congenital-neutropenias-review.md
- PMID:28754797 Makaryan et al. 2017. Elastase inhibitors as potential therapies for ELANE-associated neutropenia. https://pubmed.ncbi.nlm.nih.gov/28754797/ evidence: citations/makaryan-2017-elastase-inhibitors.md
- PMID:28875503 Donadieu et al. 2017. Congenital neutropenia in the era of genomics: classification, diagnosis, and natural history. https://pubmed.ncbi.nlm.nih.gov/28875503/ evidence: citations/donadieu-2017-congenital-neutropenia-genomics.md
- PMID:29230955 Porretti et al. 2018. Diagnostic value of cell bound and circulating neutrophil antibody detection in pediatric neutropenia. https://pubmed.ncbi.nlm.nih.gov/29230955/ evidence: citations/porretti-2018-d-gift-pediatric-neutropenia.md
- PMID:30386760 Gong et al. 2018. Clinical, Laboratory, and Molecular Characteristics and Remission Status in Children With Severe Congenital and Non-congenital Neutropenia. https://pubmed.ncbi.nlm.nih.gov/30386760/ evidence: citations/gong-2018-chinese-children-severe-congenital-neutropenia.md
- PMID:30592023 Rappoport et al. 2019. The Duffy antigen receptor for chemokines, ACKR1,- 'Jeanne DARC' of benign neutropenia. https://pubmed.ncbi.nlm.nih.gov/30592023/ evidence: citations/rappoport-2019-acKR1-benign-neutropenia.md
- PMID:30891028 Klimiankou M; Uenalan M; Kandabarau S; Nustede R; Steiert I; Mellor-Heineke S; Zeidler C; Skokowa J; Welte K 2019. Ultra-Sensitive CSF3R Deep Sequencing in Patients With Severe Congenital Neutropenia. https://pubmed.ncbi.nlm.nih.gov/30891028/ evidence: citations/klimiankou-2019-ultra-sensitive-csf3r-deep.md
- PMID:31248972 Nasri et al. 2020. CRISPR/Cas9-mediated ELANE knockout enables neutrophilic maturation of primary hematopoietic stem and progenitor cells and induced pluripotent stem cells of severe congenital neutropenia patients. https://pubmed.ncbi.nlm.nih.gov/31248972/ evidence: citations/nasri-2020-elane-knockout.md
- PMID:32299910 Garg et al. 2020. Inducible expression of a disease-associated ELANE mutation impairs granulocytic differentiation, without eliciting an unfolded protein response. https://pubmed.ncbi.nlm.nih.gov/32299910/ evidence: citations/garg-2020-elane-inducible-no-upr.md
- PMID:32325141 Van Nieuwenhove et al. 2020. Defective Sec61α1 underlies a novel cause of autosomal dominant severe congenital neutropenia. https://pubmed.ncbi.nlm.nih.gov/32325141/ evidence: citations/van-nieuwenhove-2020-sec61a1-scn.md
- PMID:33415666 Evans et al. 2021. TREC Screening for WHIM Syndrome. https://pubmed.ncbi.nlm.nih.gov/33415666/ evidence: citations/evans-2021-trec-screening-whim.md
- PMID:33456332 Janczar S et al. 2020. Vaccination in children with chronic severe neutropenia - review of recommendations and a practical approach. https://pubmed.ncbi.nlm.nih.gov/33456332/ evidence: citations/janczar-2020-vaccination-chronic-severe-neutropenia.md
- PMID:33587282 Michniacki TF, Merz LE, McCaffery H 2021. Quality of life and patient-reported outcomes in chronic severe neutropenia conditions. https://pubmed.ncbi.nlm.nih.gov/33587282/ evidence: citations/michniacki-2021-qol-chronic-severe-neutropenia.md
- PMID:33968054 Rydzynska Z et al. 2021. Neutrophil Elastase Defects in Congenital Neutropenia. https://pmc.ncbi.nlm.nih.gov/articles/PMC8100030/ evidence: citations/rydzynska-2021-neutrophil-elastase-defects.md
- PMID:34340247 Rotulo et al. 2021. Recurrent bacterial infections, but not fungal infections, characterise patients with ELANE-related neutropenia: a French Severe Chronic Neutropenia Registry study. https://pubmed.ncbi.nlm.nih.gov/34340247/ evidence: citations/rotulo-2021-elane-recurrent-infections-french-registry.md
- PMID:34968504 Ying et al. 2022. A patient with severe congenital neutropenia harbors a missense ELANE mutation due to paternal germline mosaicism. https://pubmed.ncbi.nlm.nih.gov/34968504/ evidence: citations/ying-2022-paternal-germline-mosaicism-elane.md
- PMID:35476051 Dale DC; Bolyard AA; Shannon JA; Connelly JA; Link DC; Bonilla MA; Newburger PE 2022. Outcomes for patients with severe chronic neutropenia treated with granulocyte colony-stimulating factor. https://pubmed.ncbi.nlm.nih.gov/35476051/ evidence: citations/dale-2022-outcomes-scn-gcsf.md
- PMID:36734404 Dobrewa et al. 2023. A high prevalence of neutrophil-specific antibodies in ELANE-mutated severe congenital neutropenia. https://pubmed.ncbi.nlm.nih.gov/36734404/ evidence: citations/dobrewa-2023-neutrophil-specific-antibodies-elane.md
- PMID:36897312 Karadaş N, Yilmaz Y, Önen Göktepe Ş 2023. Family Knowledge, Attitudes, and Practices Toward Severe Congenital Neutropenia. https://pubmed.ncbi.nlm.nih.gov/36897312/ evidence: citations/karadas-2023-family-knowledge-attitudes-scn.md
- PMID:37008163 Fioredda et al. (EHA/EuNet-INNOCHRON) 2023. The European Guidelines on Diagnosis and Management of Neutropenia in Adults and Children: A Consensus Between the European Hematology Association and the EuNet-INNOCHRON COST Action. https://pmc.ncbi.nlm.nih.gov/articles/PMC10065839/ evidence: citations/eha-eunet-2023-european-guidelines-neutropenia-diagnosis-management.md
- PMID:37053506 Spoor et al. 2023. Historical Cohort of Severe Congenital Neutropenia in Iran: Clinical Course, Laboratory Evaluation, Treatment, and Survival. https://pubmed.ncbi.nlm.nih.gov/37053506/ evidence: citations/spoor-2023-iran-severe-congenital-neutropenia.md
- PMID:38286463 Meng et al. 2024. Impact of different genetic mutations on granulocyte development and G-CSF responsiveness in congenital neutropenia. https://pubmed.ncbi.nlm.nih.gov/38286463/ evidence: citations/meng-2024-mutations-gcsf-responsiveness.md
- PMID:38556793 Nasri et al. 2024. CRISPR-Cas9n-mediated ELANE promoter editing for gene therapy of severe congenital neutropenia. https://pubmed.ncbi.nlm.nih.gov/38556793/ evidence: citations/nasri-2024-milestone-promoter-editing.md
- PMID:38600884 Yeshareem et al. 2024. Genetic backgrounds and clinical characteristics of congenital neutropenias in Israel. https://pubmed.ncbi.nlm.nih.gov/38600884/ evidence: citations/yeshareem-2024-israel-congenital-neutropenias.md
- PMID:39436283 Ritter et al. 2024. Comparison of Gene-Editing Approaches for Severe Congenital Neutropenia-Causing Mutations in the ELANE Gene. https://pubmed.ncbi.nlm.nih.gov/39436283/ evidence: citations/ritter-2024-gene-editing-comparison.md
- PMID:39499404 Caka C et al. 2024. A large cohort from an immunology reference center and an algorithm for the follow-up of chronic neutropenia. https://pubmed.ncbi.nlm.nih.gov/39499404/ evidence: citations/caka-2024-large-cohort-chronic-neutropenia.md
- PMID:39560992 Nayak et al. 2024. G-CSF resistance of ELANE-mutant neutropenia depends on SERF1-containing truncated-neutrophil elastase aggregates. https://pubmed.ncbi.nlm.nih.gov/39560992/ evidence: citations/nayak-2024-elane-g-csf-resistance-serf1.md
- PMID:39653038 Nasri M et al. 2025. Flavopiridol restores granulopoiesis in experimental models of severe congenital neutropenia. https://pubmed.ncbi.nlm.nih.gov/39653038/ evidence: citations/nasri-2025-flavopiridol-zebrafish-cn.md
- PMID:40092100 Li et al. 2025. Cyclic neutropenia: a case report and literature review. https://pubmed.ncbi.nlm.nih.gov/40092100/ evidence: citations/li-2025-cyclic-neutropenia-case.md
- PMID:40242664 Fioredda F et al. 2025. European guidelines on treatment and supportive measures in chronic neutropenias: A consensus between the European Hematology Association and EuNet-INNOCHRON COST Action. https://pmc.ncbi.nlm.nih.gov/articles/PMC12001981/ evidence: citations/fioredda-2025-european-guidelines-treatment-supportive-chronic-neutropenias.md
- PMID:41383606 Bąbol-Pokora et al. 2025. The genetic landscape of congenital neutropenia in Poland: summary of the nationwide screening campaign. https://pubmed.ncbi.nlm.nih.gov/41383606/ evidence: citations/babol-pokora-2025-poland-congenital-neutropenia.md
- PMID:41384228 Movahedi M, Moradi L, Alizadeh Z 2025. Efficacy and Safety of Pegfilgrastim in Patients With Severe Congenital Neutropenia. https://pubmed.ncbi.nlm.nih.gov/41384228/ evidence: citations/movahedi-2025-pegfilgrastim-severe-congenital-neutropenia.md
- PMID:41438873 Findik et al. 2025. Targeted inhibition of ELANE expression using adenine base editing to treat severe congenital neutropenia. https://pubmed.ncbi.nlm.nih.gov/41438873/ evidence: citations/findik-2025-adenine-base-editing.md
- PMID:41560052 Wang et al. 2026. Two rare case reports of familial cyclic neutropenia caused by ELANE gene mutation. https://pubmed.ncbi.nlm.nih.gov/41560052/ evidence: citations/familial-cyclic-neutropenia-elane-2026-case-reports.md
- PMID:42178347 Karali Y et al. 2026. Evaluation of bone mineral density in patients with severe congenital neutropenia: experience of six centers in Turkey. https://pubmed.ncbi.nlm.nih.gov/42178347/ evidence: citations/karali-2026-bone-density-scn-turkey.md
- PMID:42310651 Zhang et al. 2026. The multidimensional signaling of ELANE: from congenital hematopoietic failure to immune microenvironment crosstalk and targeted interventions. https://pubmed.ncbi.nlm.nih.gov/42310651/ evidence: citations/zhang-2026-multidimensional-elane-signaling.md
- PMID:42817075 Choi et al. 2026. Clinical outcome and infectious complications in genetic and suspected genetic neutropenia: A report from the Canadian Inherited Marrow Failure Registry. https://pubmed.ncbi.nlm.nih.gov/42817075/ evidence: citations/choi-2026-infection-genetic-neutropenia-canada.md
- PMID:8490166 Dale et al. 1993. A randomized controlled phase III trial of recombinant human granulocyte colony-stimulating factor (filgrastim) for treatment of severe chronic neutropenia. https://pubmed.ncbi.nlm.nih.gov/8490166/ evidence: citations/dale-1993-filgrastim-scn-randomized.md
- PMID:9386665 Yakisan E, Schirg E, Zeidler C 1997. High incidence of significant bone loss in patients with severe congenital neutropenia (Kostmann's syndrome). https://pubmed.ncbi.nlm.nih.gov/9386665/ evidence: citations/yakisan-1997-bone-loss-severe-congenital-neutropenia.md
- PMID:9585238 Belaaouaj A et al. 1998. Mice lacking neutrophil elastase reveal impaired host defense against gram negative bacterial sepsis. https://pubmed.ncbi.nlm.nih.gov/9585238/ evidence: citations/belaaouaj-1998-neutrophil-elastase-knockout-mice.md
- src:clinvar-2026-elane-gene-summary NCBI ClinVar (computed summary by retriever) 2026. ClinVar: all ELANE[gene] records, germline classification and condition counts (E-utilities esearch/esummary). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=ELANE[gene] evidence: citations/clinvar-2026-elane-gene-summary.md
- src:clinvar-2026-elane-recurrent-scn-variants NCBI ClinVar 2025-2026 (last_evaluated dates in records). ClinVar records VCV000016748 (p.Gly214Arg), VCV000016745 (p.Ser126Leu), VCV000016743 (p.Pro139Leu), VCV000242287 (c.597+1G>A) in ELANE. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=16745,16743,242287,16748&retmode=json evidence: citations/clinvar-2026-elane-recurrent-scn-variants.md
- src:ensembl-2026-elane-gene-transcript Ensembl (EMBL-EBI) 2026. Ensembl REST lookup: ELANE gene ENSG00000197561 and canonical transcript ENST00000263621 (GRCh38). https://rest.ensembl.org/lookup/id/ENSG00000197561?expand=1 and /lookup/id/ENST00000263621?expand=1 evidence: citations/ensembl-2026-elane-gene-transcript.md
- src:gnomad-2026-elane-constraint Karczewski KJ et al. (gnomAD); API record 2026. gnomAD gene constraint metrics for ELANE (ENSG00000197561), GraphQL API, v4 (GRCh38) and v2.1.1 (GRCh37) references. https://gnomad.broadinstitute.org/api (GraphQL gene constraint query) evidence: citations/gnomad-2026-elane-constraint.md
- src:hgnc-2026-elane-gene-record HUGO Gene Nomenclature Committee 2026. HGNC gene record HGNC:3309 ELANE (elastase, neutrophil expressed). https://rest.genenames.org/fetch/symbol/ELANE evidence: citations/hgnc-2026-elane-gene-record.md
- src:hpo-2026-omim-202700-annotations Human Phenotype Ontology (JAX) 2026. Human Phenotype Ontology disease annotations for OMIM:202700 (Neutropenia, severe congenital 1, autosomal dominant). https://ontology.jax.org/api/network/annotation/OMIM:202700 evidence: citations/hpo-2026-omim-202700-annotations.md
- src:medlineplus-2026-severe-congenital-neutropenia MedlinePlus Genetics (NLM) . Severe congenital neutropenia: MedlinePlus Genetics. https://medlineplus.gov/genetics/condition/severe-congenital-neutropenia/ evidence: citations/medlineplus-2026-severe-congenital-neutropenia.md
- src:medlineplus-elane-gene-summary MedlinePlus Genetics (NLM) . ELANE gene: MedlinePlus Genetics. https://medlineplus.gov/genetics/gene/elane/ evidence: citations/medlineplus-elane-gene-summary.md
- src:mgi-2679229-elane-mouse-gene Mouse Genome Informatics (MGI) n.d. (database). Elane MGI Mouse Gene Detail - MGI:2679229 - elastase, neutrophil expressed. https://www.informatics.jax.org/marker/MGI:2679229 evidence: citations/mgi-2679229-elane-mouse-gene.md
- src:mondo-2026-mondo-0042490-scn1 EBI OLS / Mondo Disease Ontology . MONDO:0042490 neutropenia, severe congenital, 1, autosomal dominant (MONDO release record via EBI OLS). https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0042490 evidence: citations/mondo-2026-mondo-0042490-scn1.md
- src:ncbi-gene-2026-elane-1991 NCBI Gene . NCBI Gene record 1991 (ELANE) esummary. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=1991 evidence: citations/ncbi-gene-2026-elane-1991.md
- src:nlm-mesh-2026-c565969-neutropenia-severe-congenital National Library of Medicine (MeSH) 2013. Neutropenia, Severe Congenital, Autosomal Dominant 1 (MeSH descriptor record C565969). https://id.nlm.nih.gov/mesh/C565969.json evidence: citations/nlm-mesh-2026-c565969-neutropenia-severe-congenital.md
- src:omia-000248-canine-cyclic-neutropenia OMIA (University of Sydney) n.d. (database). OMIA:000248-9615: Neutropenia, cyclic in Canis lupus familiaris (dog). https://omia.org/OMIA000248/9615/ evidence: citations/omia-000248-canine-cyclic-neutropenia.md
- src:orphanet-2026-orphadata-elane-disorders Orphanet (INSERM / orphadata.com) 2026. Orphanet (orphadata product 1 and product 6 extracts): ELANE-associated and severe congenital neutropenia disorders. https://www.orphadata.com/data/xml/en_product6.xml ; https://www.orphadata.com/data/xml/en_product1.xml evidence: citations/orphanet-2026-orphadata-elane-disorders.md
- src:uniprot-2026-p08246-elne-human UniProt Consortium 2026 (entry version 247, 04-NOV-2026). UniProtKB/Swiss-Prot entry P08246 (ELNE_HUMAN), neutrophil elastase. https://rest.uniprot.org/uniprotkb/P08246.txt evidence: citations/uniprot-2026-p08246-elne-human.md


## Artifacts

- [PLAN.md](Severe_Congenital_Neutropenia_1_Autosomal_Dominant-deep-research-claude_managed_artifacts/PLAN.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 98 |
| Resolved | 98 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 223 |
| Quoted claims found in source | 192 |
| Quoted claims **not** found in source | 31 |
| References weighed for topical relevance | 98 |
| On topic | 84 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

30 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:33968054` *(abstract only)*: "are associated with a good prognosis"
  - Text part not found as substring: 'are associated with a good prognosis' (note: only abstract available for PMID:33968054, full text may contain this excerpt)
- `PMID:35476051` *(abstract only)*: "As expected, infections were the most common cause of death"
  - closest text in source: "Progression to systemic autoimmune diseases, bone marrow (BM) failure, aplastic anemia, or nonmyeloid malignancies are not expected consequences of SCN or treatment with G-CSF."
- `PMID:35476051` *(abstract only)*: "Overall, MDS or AML has occurred in 77/1752 (4.4%) of the SCNIR-enrolled patients; 11.3% of the 670 congenital patients developed MDS/AML."
  - closest text in source: "Myelodysplasia (MDS) and acute myeloid leukemia (AML) occur infrequently and largely in patients with congenital neutropenias"
- `PMID:33968054` *(abstract only)*: "no clear genotype-phenotype correlation exists"
  - Text part not found as substring: 'no clear genotype-phenotype correlation exists' (note: only abstract available for PMID:33968054, full text may contain this excerpt)
- `PMID:33968054` *(abstract only)*: "The vast majority of pathogenic defects are single amino acid substitutions"
  - closest text in source: "The role of NE defects in myelocytes maturation arrest in bone marrow is widely investigated; however, the mechanism underlying this phenomenon has still remained unclear"
- `PMID:33968054` *(abstract only)*: "excludes the NE haploinsufficiency as a pathomechanism of SCN"
  - closest text in source: "Neutrophil elastase (NE) encoded by ELANE gene is mutated in over half of the SCN cases"
- `PMID:35476051` *(abstract only)*: "several years after the start of G-CSF"
  - closest text in source: "Progression to systemic autoimmune diseases, bone marrow (BM) failure, aplastic anemia, or nonmyeloid malignancies are not expected consequences of SCN or treatment with G-CSF."
- `PMID:37008163` *(abstract only)*: "should be initiated before granulocyte-colony stimulating factor (G-CSF) treatment"
  - closest text in source: "Therefore, experts participating in the European Network for the Innovative Diagnosis and Treatment of Chronic Neutropenias have collaborated under the auspices of the European Hematology Association to produce recommendations for the diagnosis and management of patients across the whole spectrum of chronic neutropenias"
- `PMID:21595885`: "neutropenia should ideally be confirmed on three samples per week over a 6-week period"
  - closest text in source: "Thus, neutropenia should ideally be con- firmed on three samples per week over a 6-week period"
- `PMID:37008163` *(abstract only)*: "In many CN patients, the diagnostic BM shows a maturation arrest of neutrophil precursors at an early stage (promyelocyte/myelocyte)"
  - closest text in source: "Despite the research and diagnostic advances in the field, real world evidence, arising from international neutropenia patient registries and scientific networks, has shown that the diagnosis and management of neutropenic patients is mostly based on the physicians' experience and local practices"
- `PMID:37008163` *(abstract only)*: "Marrow eosinophilia is common."
  - Text part not found as substring: 'Marrow eosinophilia is common.' (note: only abstract available for PMID:37008163, full text may contain this excerpt)
- `PMID:37008163` *(abstract only)*: "to exclude MDS/AML and as a baseline"
  - Text part not found as substring: 'to exclude MDS/AML and as a baseline' (note: only abstract available for PMID:37008163, full text may contain this excerpt)
- `PMID:37008163` *(abstract only)*: "Sanger sequencing of ELANE (mutated in ~45% of patients with severe CN) is recommended as the first approach to genetic diagnosis of typical cases"
  - closest text in source: "Despite the research and diagnostic advances in the field, real world evidence, arising from international neutropenia patient registries and scientific networks, has shown that the diagnosis and management of neutropenic patients is mostly based on the physicians' experience and local practices"
- `PMID:37008163` *(abstract only)*: "neutropenia may have varying severity within the same family"
  - closest text in source: "Neutropenia, as an isolated blood cell deficiency, is a feature of a wide spectrum of acquired or congenital, benign or premalignant disorders with a predisposition to develop myelodysplastic neoplasms/acute myeloid leukemia that may arise at any age"
- `PMID:37008163` *(abstract only)*: "should always undergo genetic screening"
  - Text part not found as substring: 'should always undergo genetic screening' (note: only abstract available for PMID:37008163, full text may contain this excerpt)
- `PMID:37008163` *(abstract only)*: "does not replace subsequent BM evaluation"
  - Text part not found as substring: 'does not replace subsequent BM evaluation' (note: only abstract available for PMID:37008163, full text may contain this excerpt)
- `PMID:35476051` *(abstract only)*: "36 recorded deaths from infections during the 16 213 patient-years of observation"
  - closest text in source: "This report summarizes findings from more than 16 000 patient-years of prospective observations for patients with congenital and acquired SCN"
- `PMID:35476051` *(abstract only)*: "infections were the most common cause of death"
  - closest text in source: "Severe chronic neutropenia (SCN), defined as blood neutrophils <0.5 × 109/L for >3 months, is an uncommon hematological condition associated with recurrent and severe bacterial infections"
- `PMID:35476051` *(abstract only)*: "had also received long-term immunosuppressive treatment for an unrelated illness"
  - closest text in source: "After short-term clinical trials showed the benefits of granulocyte colony-stimulating factor (G-CSF) treatment for SCN, SCNIR (Severe Chronic Neutropenia International Registry) opened to determine the long-term benefits and safety of this treatment"
- `PMID:40242664` *(abstract only)*: "Instead of daily dosing, an intermittent schedule (e.g., every other day, one or two injections per week, etc.) could be applied"
  - closest text in source: "Consensus-based recommendations are related to granulocyte colony-stimulating factor indications and schedule of administration, indications for hematopoietic stem cell transplantation, supportive treatments and measures, and new treatments that have been evolving over the recent years"
- `PMID:40242664` *(abstract only)*: "In case of recurrent infections, secondary antibacterial prophylaxis could be considered on an individual basis"
  - closest text in source: "The treatment of chronic neutropenias and control of neutropenia-related infections remain challenging topics for pediatric and adult hematologists"
- `PMID:40242664` *(abstract only)*: "primary antifungal prophylaxis is also not recommended."
  - Text part not found as substring: 'primary antifungal prophylaxis is also not recommended.' (note: only abstract available for PMID:40242664, full text may contain this excerpt)
- `PMID:40242664` *(abstract only)*: "proportional to the depth and duration of neutropenia"
  - closest text in source: "This article aims to fill the gap in the treatment of neutropenias and, in combination with the previously published European guidelines on diagnosis of neutropenias, gives complete and comprehensive guidance on the whole management of patients with neutropenia"
- `PMID:37008163` *(abstract only)*: "should always undergo genetic screening"
  - Text part not found as substring: 'should always undergo genetic screening' (note: only abstract available for PMID:37008163, full text may contain this excerpt)
- `PMID:37008163` *(abstract only)*: "neutropenia may have varying severity within the same family"
  - closest text in source: "Neutropenia, as an isolated blood cell deficiency, is a feature of a wide spectrum of acquired or congenital, benign or premalignant disorders with a predisposition to develop myelodysplastic neoplasms/acute myeloid leukemia that may arise at any age"
- `PMID:37008163` *(abstract only)*: "Unexplained infant deaths or miscarriages can be also linked to CN"
  - Text part not found as substring: 'Unexplained infant deaths or miscarriages can be also linked to CN' (note: only abstract available for PMID:37008163, full text may contain this excerpt)
- `PMID:37008163` *(abstract only)*: "does not replace subsequent BM evaluation"
  - Text part not found as substring: 'does not replace subsequent BM evaluation' (note: only abstract available for PMID:37008163, full text may contain this excerpt)
- `PMID:37008163` *(abstract only)*: "Annual BM examination (aspiration, trephine biopsy, and cytogenetic evaluation) is recommended for CN and other BM failure syndromes independent of ANC and treatment with G-CSF."
  - closest text in source: "In recent years, advances in diagnostic methodologies, particularly in the field of genomics, have revealed novel genes and mechanisms responsible for etiology and disease evolution and opened new perspectives for tailored treatment"
- `PMID:37008163` *(abstract only)*: "at least, deep sequencing of CSF3R, RUNX1, and TP53 should be performed."
  - Text part not found as substring: 'at least, deep sequencing of CSF3R, RUNX1, and TP53 should be performed.' (note: only abstract available for PMID:37008163, full text may contain this excerpt)
- `PMID:40242664` *(abstract only)*: "Live viral vaccines are indicated if immunodeficiency is excluded"
  - Text part not found as substring: 'Live viral vaccines are indicated if immunodeficiency is excluded' (note: only abstract available for PMID:40242664, full text may contain this excerpt)
- `PMID:40242664` *(abstract only)*: "routine inactivated and live attenuated vaccines against bacterial and viral diseases are indicated according to the respective national regulations"
  - closest text in source: "Then, according to the robustness of the evidence, consensus recommendations were elaborated and voted by an expert's panel from the Cooperation in Science and Technology European Network for the Innovative Diagnosis and Treatment of Chronic Neutropenias (https://eunet-innochron.eu/) and the Specialized Working Group on Granulocytes and Constitutional Bone Marrow Failure Syndromes of the European Hematology Association"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 73 |
| Resolved | 62 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 11 |
| Terms whose name was checked | 20 |
| Terms named correctly | 15 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0042490` (10 mentions) - the report calls it "MONDO", "src:orphanet-2026-orphadata-elane-disorders"; MONDO calls it **neutropenia, severe congenital, 1, autosomal dominant**
- `DOID:0080625` (1 mention) - the report calls it "src:mondo-2026-mondo-0042490-scn1"; DOID calls it **severe congenital neutropenia 1**
- `HP:0002718` (2 mentions) - the report calls it "Sign/symptom"; HP calls it **Recurrent bacterial infections**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003593` (2 mentions) - the report calls it "Infantile"; HP calls it **Infantile onset**
- `MONDO:1012055` (1 mention) - the report calls it "cyclic neutropenia, AP3B1-related, dog", with the key variant first reported in 2003"; MONDO calls it **cyclic neutropenia, AP3B1-related, dog**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0042490` - called "MONDO", "src:orphanet-2026-orphadata-elane-disorders"
- `MGI:2679229` - called "elastase, neutrophil expressed", "src:mgi-2679229-elane-mouse-gene"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`, `Chr10`, `OMIA`.
