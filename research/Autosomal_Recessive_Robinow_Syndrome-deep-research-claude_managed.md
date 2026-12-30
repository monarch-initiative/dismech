---
provider: claude_managed
model: claude-opus-5-5
cached: false
start_time: '2026-12-03T14:46:52.930829'
end_time: '2026-12-03T15:10:31.514642'
duration_seconds: 1418.58
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Robinow Syndrome
  mondo_id: MONDO:0009999
  category: Mendelian
  causal_genes: ROR2
  omim_id: OMIM:268310
  synonyms: COVESDEM syndrome; RRS; Robinow syndrome, autosomal recessive; costovertebral
    segmentation defect-mesomelia syndrome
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
  session_id: sesn_01RGu7v5VHRyDt1Gphyc6w6Q
  agent_id: agent_014QKnt2c3fVQLMzhikgFBPw
  agent_version: 1
  environment_id: env_01TXnfP2yEnQ4mfZYM9Jft1X
  retriever_model: claude-haiku-5-5
  writer_model: claude-sonnet-5-5
  stop_reason: end_turn
  outcome_result: satisfied
  workflow_runs: 3
  tool_calls: 36
  outcome_iterations: 1
  grader_explanation: "An independent grader found all criteria met:\n\n- Research\
    \ report rubric (evidence, traceable/aligned citations, relevance, structure,\
    \ coverage) (met): Deliverables are complete: REPORT.md (~143 KB), PLAN.md and\
    \ 94 evidence files, each with a findings card, in citations/. Evidence: the files\
    \ I sampled (Afzal 2000, Lima 2022, MONDO OLS JSON, gnomAD GraphQL dump, ClinVar\
    \ esummary, GTR rows, HPO hpoa rows, Gerber 2021, Nomi 2001) hold retrieved source\
    \ text or raw database output, not agent summaries. Their identifiers match their\
    \ source_url. Database tallies are labelled as the retriever's own computation.\
    \ Traceability: I re-ran the agent's checker. All 96 distinct cited IDs map to\
    \ evidence files. 245 of 247 quotations matched word for word. I checked the 2\
    \ flagged ones by hand and both were checker artefacts: the Nomi 2001 quote is\
    \ verbatim in the body, and the other was a parsing error. Alignment: I spot-checked\
    \ the 22/22 micropenis and core features, rib fusion and hemivertebrae at 86.36%,\
    \ scoliosis at 69%, adult height 128\u2013145 cm (n=5), Orphanet <1/1,000,000\
    \ and <100 cases, the Omani nonsense allele (14 patients, 7 families), and Gerber's\
    \ genital figures. All match the sources. The Gerber cohort is correctly flagged\
    \ as mixed-genotype. Where sources disagree, the report says so. It notes that\
    \ Raz calls W749X RRS-like while Witte calls it BDB1. It sets GeneReviews' finding\
    \ of no genotype\u2013phenotype correlation against the Lima missense association.\
    \ It gives both views on the timing of hCG versus deferring penile intervention.\
    \ Structure: the report follows the 15 requested sections, which takes precedence\
    \ over the 6\u20138 section guideline. Section 6 opens with a numbered causal\
    \ chain that labels evidence types, shows the branches and marks inferred steps.\
    \ The report has HPO, UBERON, GO, CL and NCIT suggestions, and states that the\
    \ non-HPO IDs are unverified. It opens with an introduction that states the interpretation\
    \ and main findings, ends with a substantive Open Questions section, and has a\
    \ References section with one line per source, giving the ID, citation and evidence\
    \ file. Coverage: all 11 PLAN sub-questions are addressed. Areas with no evidence\
    \ (environment, pharmacogenomics, trials) are explicitly set aside. The findings\
    \ I sampled (the Raz contrary result on the joint phenotype, Nomi's Ror1/Ror2\
    \ double mutants) appear in the report. Minor flaws, none serious enough to lower\
    \ the score: PMID:19640924 is listed twice in References, against two evidence\
    \ files. The UMLS row in the identifiers table has no inline source. The introduction's\
    \ main findings are given as bullets."
  input_tokens: 810
  output_tokens: 570893
  cache_read_input_tokens: 18881590
  web_search_requests: 9
  web_fetch_requests: 0
  list_cost_usd: 5.16
  active_seconds: 3693.6320000000014
  evidence_check:
    evidence_files: 94
    cited_identifiers: 74
    cited_without_evidence: []
    quotes_checked: 142
    quotes_anchored: 142
    unanchored_quotes: []
  repair_rounds: 1
  repair_history:
  - evidence_files: 0
    cited_identifiers: 74
    cited_without_evidence:
    - PMC:PMC13619162
    - PMC:PMC9177636
    - PMC:PMC9337944
    - PMID:10651906
    - PMID:10700181
    - PMID:10700182
    - PMID:10932186
    - PMID:10932187
    - PMID:10986040
    - PMID:11509854
    - PMID:11713269
    - PMID:12011143
    - PMID:12548386
    - PMID:12815588
    - PMID:12950866
    - PMID:14535914
    - PMID:15952209
    - PMID:16757917
    - PMID:17061261
    - PMID:17256787
    - PMID:17632781
    - PMID:17665217
    - PMID:18353862
    - PMID:18365018
    - PMID:18831060
    - PMID:19236432
    - PMID:19640924
    - PMID:20185829
    - PMID:20301418
    - PMID:20660756
    - PMID:20962035
    - PMID:21663658
    - PMID:21693067
    - PMID:22343533
    - PMID:24151023
    - PMID:24158497
    - PMID:24928507
    - PMID:24932600
    - PMID:25577943
    - PMID:25581697
    - PMID:26284319
    - PMID:27440078
    - PMID:28680597
    - PMID:28955595
    - PMID:29276006
    - PMID:29610615
    - PMID:31617258
    - PMID:32172608
    - PMID:32195677
    - PMID:32757781
    - PMID:32888393
    - PMID:32954672
    - PMID:32974972
    - PMID:33048444
    - PMID:33237614
    - PMID:33277809
    - PMID:33496066
    - PMID:33595708
    - PMID:34558814
    - PMID:34569147
    - PMID:35047859
    - PMID:35344616
    - PMID:35818921
    - PMID:35909981
    - PMID:36283013
    - PMID:36789910
    - PMID:36917807
    - PMID:37039156
    - PMID:37307827
    - PMID:38504427
    - PMID:38780011
    - PMID:40268059
    - PMID:40766624
    - PMID:9826209
    quotes_checked: 141
    quotes_anchored: 0
citation_count: 90
reference_validation:
  total_references: 74
  verified: 74
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 141
  quotes_valid: 117
  quotes_unsupported: 24
  unsupported_quote_references:
  - PMID:20301418
  - PMID:32172608
  - PMID:9826209
  - PMID:29610615
  - PMID:35909981
  quotes_not_checkable: 1
  relevance_assessed: 74
  on_topic: 51
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 100
  verified: 77
  not_found: 0
  obsolete: 0
  unverifiable: 23
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 1
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0032800
    reported_labels:
    - EBI OLS4 API JSON
    ontology_label: Robinow syndrome, autosomal recessive 2
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  - Gene
  - UniProt
  - MIM
  - OMIA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  claude_managed: 1
artifacts:
- filename: PLAN.md
  path: Autosomal_Recessive_Robinow_Syndrome-deep-research-claude_managed_artifacts/PLAN.md
  media_type: text/plain
  source: claude_managed
  data_storage_id: file_0153WvX3yPaVba2RiiQq4oys
  description: null
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Robinow Syndrome
- **MONDO ID:** MONDO:0009999 (if available)
- **Causal gene(s):** ROR2
- **OMIM:** OMIM:268310
- **Synonyms:** COVESDEM syndrome; RRS; Robinow syndrome, autosomal recessive; costovertebral segmentation defect-mesomelia syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Robinow Syndrome** covering all of the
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

# Autosomal Recessive Robinow Syndrome (ROR2; MONDO:0009999; OMIM:268310): A Disease Knowledge-Base Review

## Introduction and scope

**Disease and gene.** This review covers autosomal recessive Robinow syndrome (RRS; RRS1; COVESDEM syndrome; costovertebral segmentation defect–mesomelia syndrome; MONDO:0009999; OMIM:268310; ORPHA:1507). It is caused by **biallelic loss-of-function variants in *ROR2*** (receptor tyrosine kinase-like orphan receptor 2; HGNC:10257; 9q22.31; OMIM *602337) [PMID:10932186] [PMID:10932187]. Following the identifiers given, it is kept separate from the clinically similar autosomal dominant Robinow syndromes (*WNT5A*, *DVL1*, *DVL3*, *FZD2*) and from brachydactyly type B1, which is caused by heterozygous truncating *ROR2* variants. Those conditions appear only as contrast, and evidence from them is labelled as such.

**Interpretation.** The request is a 15-section knowledge-base template. Each section below follows that template. Where no evidence exists for this ultra-rare congenital disorder, the section says so rather than filling the gap with weak sources. Examples are environmental, infectious, epigenetic, metabolic and omics data, pharmacogenomics, and clinical trials. Ontology IDs (HPO, GO, CL, UBERON, NCIT) are suggestions. HPO IDs listed in the HPO annotation file come from that source; the others were added by the writers from their own knowledge and should be checked before they are loaded into the knowledge base.

**Evidence base.** The review draws on 94 sources saved in `citations/`, each with an evidence file and a findings card. They include primary clinical reports and cohorts, mouse, zebrafish, chick and *Xenopus* studies, in vitro work, and database records (OMIM excerpt, Orphanet, MONDO, HPO, ClinVar, GTR, HGNC, UniProt, MGI, ZFIN, OMIA, ClinicalTrials.gov). Knowledge of RRS is aggregated from case reports and small cohorts rather than from patient-level EHR data. The largest molecularly confirmed cohort has 22 patients [PMID:35344616].

**Main findings.**
- *Identity and epidemiology:* RRS is the severe recessive form of Robinow syndrome. Orphanet estimates prevalence at below 1 in 1,000,000, with fewer than 100 recessive cases reported. Clusters occur in consanguineous and founder populations: Turkey (shared haplotype), Oman (a nonsense founder allele in 7 families), Pakistan, India and Egypt (Sections 1, 2, 9).
- *Phenotype:* In the 22-patient biallelic *ROR2* cohort, every patient had short stature, mesomelia, brachydactyly, the fetal-face features and micropenis. Hemivertebrae and rib fusions were each seen in 86%, scoliosis in about 69%, gingival overgrowth in 77%, heart defects in 18% and kidney anomalies in 14%. Rib fusion is a useful recessive discriminator but is not pathognomonic (3 of 22 patients lacked it). Cognition is usually normal (Section 3).
- *Genetics and mechanism:* The variants are missense changes clustering in the frizzled-like cysteine-rich and kringle domains, upstream truncations, and intragenic exon 6–7 deletions. Two models explain why the same gene causes RRS and BDB1: ER retention or instability of RRS mutants, and escape from nonsense-mediated decay of distal BDB1 truncations. The pathogenic chain runs through loss of WNT5A–ROR2 noncanonical (planar-cell-polarity) signalling to defective chondrocyte differentiation and polarity in growth plates. That chain is demonstrated in mice, zebrafish and cells, and inferred in humans (Sections 4, 6).
- *Course and prognosis:* RRS is congenital and lifelong. The malformations are static, but scoliosis may progress during growth, and adult height is 128–145 cm. Congenital heart defects are the main cause of early death. No survival statistics exist (Sections 8, 11).
- *Diagnosis, treatment and prevention:* Diagnosis is clinical-radiographic plus *ROR2* testing that includes deletion/duplication analysis. Management is symptomatic: hCG or testosterone for micropenis, orthopaedic, dental and airway care, and surveillance. ClinicalTrials.gov lists no Robinow trials. Prevention rests on genetic counselling (25% recurrence), carrier testing, and prenatal or preimplantation diagnosis (Sections 10, 12, 13).
- *Models:* Ror2-null and Ror2 W749X knock-in mice recapitulate the mesomelic dwarfism, and the knock-in homozygotes resemble RRS. Conditional knockouts, zebrafish and *Xenopus* models support the pathway. No naturally occurring animal equivalent is recorded in OMIA (Sections 14, 15).

## 1. Disease Information

Autosomal recessive Robinow syndrome (RRS; RRS1) is a skeletal dysplasia with short-limb dwarfism, costovertebral segmentation defects and head, face and genital abnormalities. It is caused by homozygous or compound heterozygous loss-of-function variants in the gene *ROR2* (HGNC:10257, 9q22.31) [HGNC:10257]. OMIM defines it as "caused by homozygous or compound heterozygous mutations in the ROR2 gene (602337)" [OMIM:268310]. MONDO calls it "the less common type of Robinow syndrome (RS)" [MONDO:0009999]. Orphanet adds that signs "are generally far more severe in recessive cases of RS than in the dominant form, particularly skeletal abnormalities", and that rib fusions are considered characteristic [URL:https://orpha.net/consor/cgi-bin/OC_Exp.php?Expert=1507].

### Key identifiers

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0009999 (autosomal recessive Robinow syndrome) | [MONDO:0009999] |
| MONDO child, RRS1 | MONDO:1060325, "Any autosomal recessive Robinow syndrome in which the cause of the disease is a mutation in the ROR2 gene." | [MONDO:0009999] |
| OMIM | 268310, ROBINOW SYNDROME, AUTOSOMAL RECESSIVE 1; RRS1 | [OMIM:268310] |
| OMIM (RRS2) | 618529 | [MONDO:0009999] |
| Orphanet | ORPHA:1507 (clinical subtype, under Robinow syndrome) | [ORPHA:1507] |
| ICD-10 | Q87.1 | [ORPHA:1507] |
| ICD-11 | LD24.A (Orphanet); MONDO cross-reference icd11.foundation:793292660 | [ORPHA:1507] |
| MeSH | C535863 | [MONDO:0009999] |
| UMLS | C1849334 | [ORPHA:1507] |
| MedGen | Not available in the reviewed sources | – |
| Gene | ROR2, HGNC:10257; OMIM gene 602337; UniProt Q01974; NCBI Gene 4920; MGI:1347521 | [HGNC:10257] |

The ICD and UMLS values come from a search-result excerpt of the Orphanet page, not a full page fetch.

### Synonyms

MONDO lists "COVESDEM syndrome" and "costovertebral segmentation defect-mesomelia syndrome" as synonyms [MONDO:0009999]. OMIM records that Robinow (1987) "suggested that the term COVESDEM syndrome be removed from the literature to avoid confusion of terminology" [OMIM:268310]. The cases were to be regarded as a recessive form of Robinow syndrome. Other names are Robinow syndrome, autosomal recessive 1, and RRS1 [OMIM:268310].

### Nosology and relation to other disorders

Orphanet places ORPHA:1507 as a "Subtype of disorder" with typology "Clinical subtype" [ORPHA:1507] under the umbrella Robinow syndrome (ORPHA:97360), a "Malformation syndrome" [ORPHA:97360]. Orphanet states of the umbrella that "Transmission is autosomal dominant or recessive" [ORPHA:97360].

MONDO separates RRS1, defined by ROR2 variants, from MONDO:0032800 "Robinow syndrome, autosomal recessive 2" (RRS2). RRS2 is linked to OMIM:618529, and its record has no description and no ROR2 link [MONDO:0009999]. The cards do not state the causal gene for RRS2. OMIM:618529 is also listed with ORPHA:1507 in the Orphanet excerpt [ORPHA:1507]. One reviewed source proposes biallelic *NXN* variants as a "novel autosomal recessive RS locus" [PMID:33048444]. That is heterogeneity, not RRS1 (see Section 2).

Contrast, not part of this disease:
- Autosomal dominant Robinow syndrome (ADRS) is diagnosed by "identification of a heterozygous pathogenic variant in DVL1, DVL3, or WNT5A" [PMID:25577943]. Orphanet notes WNT5A variants in fewer than 10% of dominant cases [ORPHA:97360]. FZD2 is covered in Section 2.
- *ROR2* is also the gene for autosomal dominant brachydactyly type B1 (BDB1), caused by heterozygous variants: "The same gene, ROR2, has been shown to cause autosomal dominant brachydactyly B" [PMID:12011143]. The two phenotypes are allelic (see Section 9).

### Historical description

Robinow et al. (1969) described "a syndrome of mesomelic shortening, hemivertebrae, genital hypoplasia" with fetal facies [PMID:12011143]. OMIM notes that a recessive form "was suggested by the reports of Wadia (1978, 1979) and Wadlington et al. (1973)" [OMIM:268310]. Bain et al. (1986) proposed that the discriminating feature was multiple rib and vertebral anomalies in the recessive form [OMIM:268310]. In 2000, Afzal et al. and van Bokhoven et al. independently identified *ROR2* as the recessive gene [OMIM:268310]. Van Bokhoven mapped it to 9q21-q22 [OMIM:268310]. Both papers reported ROR2 mutations in affected families [PMID:10932186] [PMID:10932187]. By 2002, "Over 100 cases have now been reported" for Robinow syndrome overall [PMID:12011143].

### Nature of the knowledge base

Knowledge of RRS is aggregated from individual case reports and small cohorts, plus database curation by Orphanet, OMIM, MONDO and HGNC. No large registry or population study was found in the cards. Orphanet's recessive page says "Fewer than 100 cases of this type have been reported in the literature to date" [ORPHA:1507]. Its umbrella page says "About 200 cases have been reported to date" for all Robinow syndrome [ORPHA:97360]. The largest cohort among the cards has 22 patients from 21 families [PMID:35344616]. Orphanet figures date from about 2011, so current case numbers are likely higher. Evidence types are marked throughout the report.
## 2. Etiology

### Causal factor: biallelic ROR2 loss of function

RRS is a monogenic disease. Diagnosis requires "biallelic ROR2 pathogenic variants identified on molecular genetic testing" in a proband with typical findings [PMID:20301418]. Afzal and colleagues concluded from consanguineous families that "The nature of these mutations suggests that RRS is caused by loss of ROR2 activity." [PMID:10932186] Their evidence was human clinical genetics, with homozygous missense variants in intracellular and extracellular ROR2 domains in 3 unrelated consanguineous families. Frizzled-like, kringle and tyrosine kinase motifs were affected, and a nonsense mutation "that removes the tyrosine kinase domain and all subsequent 3' regions of the gene" occurred in 14 patients from 7 Omani families [PMID:10932186].

Van Bokhoven et al. mapped the gene to 9q21-q23 in 11 families and found that "The ROR2 mutations present in RRS result in premature stop codons and predict nonfunctional proteins." [PMID:10932187] A later review concluded "homozygous loss-of-function mutations in this gene are responsible for RRS." [PMID:12815588] The same review noted that in the mouse, "knocking out the mouse Ror2 gene causes mesomelic dwarfism in the homozygous state" [PMID:12815588]. This is model-organism support for a recessive loss-of-function mechanism.

Not every variant is a truncation. Cohort and family reports include missense changes, for example p.C182Y, p.G76D and p.C223Y in three unrelated Indian probands [PMID:24932600]. They also include intragenic deletions. One example is a deletion of exons 6 and 7 that "could not be detected by sequencing" in two sib pairs [PMID:18831060]. Another is a homozygous ~9 kb deletion of exons 6 and 7 in a woman with ARRS, found by exome sequencing and aCGH [PMID:35909981]. A Pakistani family carried a homozygous frameshift, c.1353_1360del (p.(Met452Alafs*4)) [PMID:34569147]. That report states that "Over 30 biallelic variants dispersed throughout the gene are known in ROR2-related RS, with no genotype-phenotype correlation for specific RRS1 features." [PMID:34569147] In contrast, a 22-patient cohort found cryptorchidism, abnormal heart morphology and kidney abnormalities "more prevalent in patients with bi-allelic missense variants" than in loss-of-function carriers [PMID:35344616]. The two sources disagree. The cohort comparison was small (7 patients per subgroup). Variant detail is covered in the gene and variant section.

No cause outside the genome is documented in the cards. There is no evidence of an environmental, infectious or teratogenic cause.

### Genetic risk factors

- **Carrier parents.** Each pregnancy of two carriers carries a 25% risk of an affected child, a 50% chance of a carrier and a 25% chance of an unaffected non-carrier. The carrier is "usually asymptomatic" [PMID:20301418].
- **Consanguinity.** The key RRS families were consanguineous: 3 consanguineous families with missense changes [PMID:10932186], 7 consanguineous Egyptian families with 11 patients [PMID:26284319], and a consanguineous Pakistani kinship with five affected members [PMID:34569147]. Consanguinity raises the chance that both parents carry the same allele. Section 9 gives population detail.
- **Founder populations.** Omani patients shared one nonsense mutation (14 patients, 7 families) [PMID:10932186]. Three Turkish families shared a haplotype in a "4. 9-cM interval" [PMID:10932187], and RRS is "particularly frequent in Turkey" [PMID:10932187]. Authors of the Egyptian series suggest a founder effect [PMID:26284319]. See Section 9.
- **Modifiers.** The cards identify none. Variable expression within families is documented (see Section 9) [PMID:18831060], but no study in the cards tested modifiers.

### Environmental risk factors, protective factors and gene-environment interaction

No environmental, lifestyle or infectious risk factor for RRS was found in the reviewed sources (see Section 5). The cards contain no genetic or environmental protective factor. No gene-environment interaction has been reported for RRS in the cards. Evidence of absence is not shown by this; it only reflects that no study addressed these questions.

### Other genes: heterogeneity and differential diagnosis (contrast only)

Other genes cause Robinow-like phenotypes and must not be mistaken for RRS1. Biallelic *NXN* variants were found in two families, with FZD2 variants in four other families, and "both FZD2 and NXN are relevant protein partners in the WNT5A interactome" [PMID:29276006]. One NXN nonsense variant, c.817C > T (p.Gln273*), was found in trans with an ~1 Mb 17p deletion containing NXN. The authors propose "a novel autosomal recessive RS locus" [PMID:33048444]. In an HPO-based analysis, biallelic NXN probands showed "no phenotypic distinction between the NXN-autosomal recessive and dominant forms of RS" [PMID:35047859]. By contrast, the same analysis placed ROR2, WNT5A and FZD2 phenotypes in one cluster, apart from non-Robinow paralogs [PMID:35047859]. Heterozygous variants in DVL1, DVL3 and WNT5A cause dominant disease [PMID:25577943]. A study of four Indian families found ROR2, DVL1 and DVL3 variants [PMID:33496066], so molecular testing is needed to tell the forms apart. Heterozygous ROR2 truncations cause BDB1 [PMID:12011143], not RRS.
## 3. Phenotypes

Evidence base: the main quantitative source is a human clinical cohort of 22 patients (12 males, 10 females) from 21 families with biallelic ROR2 variants [PMID:35344616]. Older data come from a clinical cohort of 38 examined patients plus 50 literature cases (88 total; 37 classified recessive, 51 dominant, using rib fusion plus familial inheritance) [PMID:17256787]. The HPO annotation set for OMIM:268310 (a database; 107 rows in the 2026-09-02 phenotype.hpoa file) mostly re-uses these two cohorts [OMIM:268310]. Most signs are congenital sign-type phenotypes; "onset" is congenital unless stated. HPO IDs are suggestions unless they come from the HPO card.

### 3.1 Main phenotype table (autosomal recessive Robinow syndrome, ROR2)

| Phenotype (type) | Frequency in AR-RS (source) | Suggested HPO term | Notes |
|---|---|---|---|
| Short stature (sign) | 22/22 [PMID:35344616]; HPO 22/22 [OMIM:268310] | HP:0004322 Short stature; HP:0008873 Disproportionate short-limb short stature | Present at all ages; adult height 128-145 cm (<3rd centile, n=5) [PMID:35344616] |
| Mesomelia (sign) | 22/22 [PMID:35344616] | HP:0003027 Mesomelia | Bilateral, symmetric |
| Brachydactyly (sign) | all patients; HPO 24/24 [PMID:35344616; OMIM:268310] | HP:0001156 Brachydactyly | Minimal distal phalangeal shortening to absent distal and middle phalanges |
| Clinodactyly (sign) | 81.8% text / 80.95% Table 2 [PMID:35344616] | HP:0030084 Clinodactyly | Text and table differ |
| Short palms (sign) | >75% [PMID:35344616] | HP:0004279 Short palm | |
| Syndactyly (sign) | 28.6% [PMID:35344616] | HP:0001159 Syndactyly | |
| Hemivertebrae / vertebral segmentation defect (sign) | 86.36% [PMID:35344616]; HPO 21/24 [OMIM:268310]; Orphanet very frequent (99-80%) [ORPHA:1507] | HP:0002937 Hemivertebrae; HP:0003422 Vertebral segmentation defect | >75% AR vs <25% AD [PMID:17256787] |
| Rib fusion (sign) | 86.36% [PMID:35344616] | HP:0000902 Rib fusion | 3 patients lacked it |
| Scoliosis (sign) | 69% text / 68.18% Table 2 [PMID:35344616] | HP:0002650 Scoliosis | >75% AR vs <25% AD [PMID:17256787] |
| Prominent forehead, hypertelorism, short nose, nasal-tip abnormality (sign) | 22/22 [PMID:35344616]; hypertelorism HPO 23/24 [OMIM:268310] | HP:0011220 Prominent forehead; HP:0000316 Hypertelorism; HP:0003196 Short nose | |
| Midface retrusion, wide nasal bridge, anteverted nares, downturned mouth corners (sign) | >75% [PMID:35344616]; downturned corners 77.27%; anteverted nares HPO 22/24 [OMIM:268310] | HP:0011800 Midface retrusion; HP:0000431 Wide nasal bridge; HP:0000463 Anteverted nares; HP:0002714 Downturned corners of mouth | |
| Bifid tongue (sign) | 77.27% [PMID:35344616] | HP:0010297 Bifid tongue | |
| Tongue hypoplasia (sign) | 35% [PMID:35344616] | HP:0010295 Aplasia/Hypoplasia of the tongue | Novel AR feature per Lima |
| Gingival overgrowth (sign) | 77.27% [PMID:35344616] | HP:0000212 Gingival overgrowth | |
| Dentition abnormality (sign) | 75% [PMID:35344616] | HP:0000164 Abnormality of the dentition | |
| Tooth agenesis (sign) | 30.00% [PMID:35344616] | HP:0000668 Hypodontia | |
| Micropenis (sign) | 12/12 males; HPO 12/12 [PMID:35344616; OMIM:268310] | HP:0000054 Micropenis | |
| Cryptorchidism (sign) | 50% of males [PMID:35344616]; Orphanet frequent (79-30%) [ORPHA:1507] | HP:0000028 Cryptorchidism | |
| Female genital hypoplasia (sign) | <50% of females [PMID:35344616] | HP:0000059 Hypoplastic labia majora | |
| Abnormal heart morphology (sign) | 18.18% [PMID:35344616]; 15% [PMID:20301418]; VSD occasional (29-5%) [ORPHA:1507] | HP:0001627 Abnormal heart morphology; HP:0001629 Ventricular septal defect | |
| Kidney abnormality (sign) | 14.28% [PMID:35344616] | HP:0012210 Abnormal renal morphology; HP:0000075 Renal duplication | Renal duplication in HPO without frequency [OMIM:268310] |
| Inguinal hernia (sign) | 15.78% [PMID:35344616] | HP:0000023 Inguinal hernia | Umbilical hernia not reported in this cohort |
| Intellectual disability / developmental delay (sign) | HPO: no frequency [OMIM:268310] | HP:0001249 Intellectual disability; HP:0001263 Global developmental delay | See 3.7 |
| Macroglossia (sign) | HPO: no frequency [OMIM:268310] | HP:0000158 Macroglossia | Inconsistent with bifid/hypoplastic tongue data; unresolved |

No laboratory-type (biomarker) phenotype is established; the only endocrine data are in 3.4.

### 3.2 Craniofacial (fetal-face) features and mouth

Lima reports that "Prominent forehead, hypertelorism, short nose, abnormality of the nasal tip, brachydactyly, mesomelic limb shortening, short stature and micropenis were present in all patients." [PMID:35344616]. A separate craniofacial series of 13 DRS or RRS patients found gingival hyperplasia "nearly ubiquitous in all patients" [PMID:33237614]. The same series found hypertelorism, short anteverted nares, triangular mouth, cleft palate, macrocephaly and frontal bossing were "not observed in all individuals" [PMID:33237614]. This contradicts the 100% prominent forehead in the biallelic ROR2 cohort. The 13-patient series pools the two inheritance modes and does not separate them [PMID:33237614]. Three-dimensional CT in AR-RS children showed "early closure of the metopic and the squamosal sutures of skull bones" [PMID:32172608]. The AD group in that series had no craniosynostosis [PMID:32172608]. A single case with ROR2 c.233C>T p.Thr78Met had hydrocephalus at 3 months and pan-synostosis. Zygosity was not stated and the authors call this "not usually associated" with Robinow syndrome [PMID:33595708].

**Course:** facial features "are very prominent in early childhood, but become less pronounced in adulthood" [PMID:35344616]. A case report of two adults states that "The facial phenotype in both patients remained distinctive into adulthood." [PMID:15952209]. The two sources differ in emphasis.

### 3.3 Skeleton: limbs, hands, spine, ribs, stature

Mesomelia and brachydactyly are universal in the Lima cohort [PMID:35344616]. Across a 13-patient pooled AR/AD case series, all patients had limb shortening, "the most common of which was mesomelia", and eight distinct hand anomalies were seen in 12 patients, mainly brachydactyly, broad thumbs and clinodactyly [PMID:32974972]. In AR-RS, 3D CT of a 5-year-old girl showed bilateral radioulnar dislocation (Madelung-like deformity, HP:0003067 Madelung deformity) with camptodactyly (HP:0012385 Camptodactyly). No mesomelia or camptodactyly was seen in the AD (WNT5A) children in the same series [PMID:32172608].

Vertebral and rib defects are the main AR-versus-AD discriminator: "Hemivertebrae and scoliosis were present in more than 75% of patients with the recessive form, but in less than 25% of patients with the dominant form." [PMID:17256787]. GeneReviews repeats this (>75% vs <25%) [PMID:20301418]. Severity varies, with "some patients having a single hemivertebrae while others have all vertebrae involved with a major impact on prognosis" [PMID:35344616]. A 9-year-old with AR-RS had "massive spondylothoracic malsegmentation associated with rib fusions and bifid ribs" (HP:0000892 Bifid ribs) [PMID:32172608]. Rib fusion was used by Mazzeu et al. as diagnostic of the recessive form [PMID:17256787]. Lima found three patients without rib fusion and wrote that this sign was "formerly considered pathognomonic for AR-RS", so its absence does not exclude AR-RS [PMID:35344616]. Scoliosis "progresses with age"; patients without it were mostly very young, except one adult woman [PMID:35344616]. Short stature is present at all ages. A paediatric endocrine study of 14 recessive patients reported first-year growth velocity of 13.1+/-2.1 cm/yr, a GV SDS of -2.17+/-0.83 in childhood, and an adequate GH response to clonidine [PMID:9826209].

### 3.4 Genital, endocrine, renal/urological and cardiac

Genital hypoplasia was present in all males but under 50% of females [PMID:35344616]. In a mixed-genotype male cohort (examined n=9-10, mean age 19.9 years), penile transposition occurred in 9/9, buried penis in 7/9, testicular atrophy in 5/9, hypospadias in 5/8 and undescended testes in 4/10 [PMID:33277809]. Genital phenotype "was not shown to correlate with the specific gene" [PMID:33277809]. Males followed into adulthood reported normal erection and significant penile growth after puberty [PMID:35344616]. In recessive boys, basal testosterone and testosterone response to hCG were low in childhood and early adolescence [PMID:9826209]. Two girls had normal estradiol but high LH and FSH responses to GnRH [PMID:9826209]. GeneReviews says endocrine investigations are "usually normal" [PMID:20301418]. One adult AR-RS patient had elevated gonadotropins and severe spinal involvement [PMID:15952209].

Renal and cardiac involvement are minority features: heart 18.18% and kidney 14.28% in Lima, and congenital heart defects in 15% per GeneReviews [PMID:35344616; PMID:20301418]. Reported urological lesions are diverse. These include horseshoe kidney with grade II vesicoureteral reflux (HP:0000076 Vesicoureteral reflux), kidney duplication with a posterior urethral diverticulum [PMID:36283013], and incomplete bladder duplication [PMID:35818921]. The genotype of these boys was not stated in the abstracts. One AR-RS adult developed "hydronephrosis, nephrocalcinosis, and renal failure" [PMID:15952209]. Lima found cryptorchidism, abnormal heart morphology and kidney abnormality more prevalent in biallelic missense than loss-of-function carriers (7 per subgroup) [PMID:35344616].

### 3.5 Hernias, AR versus AD

Inguinal hernia was 15.78% in Lima's AR cohort [PMID:35344616]. "Umbilical hernia (32.3%) and supernumerary teeth (10.3%) were found exclusively in patients with the dominant form." [PMID:17256787]. Hemivertebra and scoliosis frequencies are also higher in AR (see 3.3). Midface hypoplasia, mesomelia, brachydactyly, clinodactyly, micropenis and short stature exceed 75% in both forms [PMID:17256787]. Lima's text says most frequencies matched Mazzeu's, with minor discrepancies [PMID:35344616]. In 7 patients with osteosclerotic Robinow (one ROR2, four DVL1, one WNT5A, one GPC4), cranial osteosclerosis was seen only in DVL1 (4/4) and GPC4 (1/1) [PMID:32888393].

### 3.6 Respiratory

Primary lung function is normal, but chest-wall and thoracic vertebral changes "may reduce cough effort and predispose to respiratory infections" [PMID:20301418]. A 26-year-old with Robinow kyphoscoliosis had FEV1 1.12 L (27%) and FVC 1.53 L (32%) with hypercapnic failure (HP:0002091 Restrictive lung disease) [PMID:25581697].

### 3.7 Cognition and development

Intellectual disability and developmental delay appear in HPO without frequency [OMIM:268310]. A literature estimate cites delay in 10-15% of Robinow patients [PMID:32954672]. In a formal cross-sectional assessment (n=13, ages 4-51, DRS and RRS), estimated intellectual functioning was average (M=97.4, SS range 79-117) and only one participant scored in the very low range [PMID:32954672]. The authors conclude "average neurocognitive functioning in RRS" [PMID:32954672]. Learning disability was reported by 4/12 (33%) [PMID:32954672]. Adaptive functioning was average in RRS and low average in DRS [PMID:32954672]. The RRS group was small (n=3 in the bullying comparison), so this is weak evidence for AR-RS alone.

### 3.8 Quality-of-life impact

Genital anomalies "do not have a major impact on female patients but are a major concern for males" [PMID:35344616]. Of the male cohort, 78% answered a pilot questionnaire that identified "diminished sexuality, sexual function, and self-perception" [PMID:33277809]. Psychosocial problems were common in children but not adults [PMID:32954672]. No validated quality-of-life instrument data specific to AR-RS were found in the reviewed sources.
## 4. Genetic/Molecular Information

### 4.1 Causal gene and protein

Autosomal recessive Robinow syndrome (RRS; MONDO:0009999; [OMIM:268310]) is caused by biallelic loss-of-function variants in *ROR2*, "ROR family WNT receptor 2" [HGNC:10257]. HGNC places the gene at 9q22.31 [HGNC:10257] and lists the previous symbols NTRKR2, BDB and BDB1 [HGNC:10257]. Cross-references are OMIM gene entry 602337, UniProt Q01974, Entrez Gene 4920, MGI:1347521 and Ensembl ENSG00000169071 [HGNC:10257]. The NCBI record gives GRCh38.p14 NC_000009.12, minus strand, 91950228 to 91722601, and the MANE Select/canonical transcript NM_004560.4 with 9 exons; the protein NP_004551.2 is 943 residues [NCBI Gene:4920].

UniProt Q01974 describes a single-pass type I membrane receptor tyrosine kinase [UniProt:Q01974]. Its annotated layout is: Ig-like C2-type domain 55–145; frizzled (FZ, i.e. cysteine-rich, CRD) domain 169–303; Kringle domain 316–394; transmembrane helix 404–424; cytoplasmic region 425–943; protein kinase domain 473–746 [UniProt:Q01974]. UniProt annotates no proline-rich (PRD) domain [UniProt:Q01974]. It records homodimerisation [UniProt:Q01974], and it notes that ROR2 "has also been shown to have very little" tyrosine kinase activity in vitro [UniProt:Q01974]. UniProt lists RRS1 (MIM:268310) and brachydactyly B1 (BDB1, MIM:113000) as the disease associations [UniProt:Q01974]. Suggested GO molecular function terms already on the entry are GO:0004714 transmembrane receptor protein tyrosine kinase activity and GO:0017147 Wnt-protein binding [UniProt:Q01974].

### 4.2 Pathogenic variants

ClinVar holds 987 records with ROR2 as the gene term. Of these, 101 are germline Pathogenic, Likely pathogenic or Pathogenic/Likely pathogenic: 65 sequence-level (NM_004560.4) and 35 region-level copy-number records [ClinVar]. The two figures sum to 100, not 101, and the card does not explain the difference. A further 86 sequence-level records have "Conflicting classifications of pathogenicity", and 472 single-nucleotide records are of uncertain significance, the largest class [ClinVar]. The counts cover ROR2 as a whole and are not split by RRS versus BDB1.

Representative variants (human clinical sources unless noted):

| Variant (HGVS / as reported) | Type | Domain (UniProt coordinates) | ClinVar class | Population / origin | Source |
|---|---|---|---|---|---|
| c.550C>T p.Arg184Cys | missense | FZ/CRD (169–303) | Likely pathogenic | Listed by UniProt as an RRS1 variant (Cys-184) | [ClinVar]; [UniProt:Q01974] |
| c.1096C>T p.Arg366Trp | missense | Kringle (316–394) | Likely pathogenic | Listed by UniProt as an RRS1 variant (Trp-366) | [ClinVar]; [UniProt:Q01974] |
| c.1504C>T p.Gln502Ter | nonsense | Kinase (473–746) | Pathogenic | not on card | [ClinVar] |
| c.950A>G p.(Tyr317Cys), NM_004560.3 | missense | Kringle | not on card | homozygous; both parents heterozygous; extremely preterm infant | [PMID:34558814] |
| c.G545A p.C182Y (exon 5); also p.G76D, p.C223Y | missense | FZ (182, 223); Ig-like (76) | not on card | three unrelated Indian probands, each homozygous | [PMID:24932600] |
| c.1324C>T p.R441X | nonsense | cytoplasmic, before kinase domain | not on card | one patient: RRS features plus severe recessive brachydactyly | [PMID:19640924] |
| c.1353_1360del p.(Met452Alafs*4) | frameshift | cytoplasmic, before kinase domain | not on card | consanguineous Pakistani kinship, five affected, homozygous | [PMID:34569147] |
| p.(Arg441Thrfs*16); p.(Arg442*) | frameshift; nonsense | cytoplasmic | not on card | homozygous case in a family whose heterozygous members have BDB1; separate sporadic homozygous p.(Arg442*) | [PMID:34569147] |
| nonsense removing the kinase domain and all 3' regions (HGVS not on card) | nonsense | truncates kinase and C-terminus | not on card | 14 patients, 7 Omani families | [PMID:10932186] |
| deletion of exons 6 and 7 (intragenic) | exon deletion | not on card | not on card | two sib pairs in one extended family; "could not be detected by sequencing" | [PMID:18831060] |
| homozygous ~9 kb deletion of exons 6 and 7 | exon deletion | not on card | not on card | woman with three pregnancies, found by exome sequencing and aCGH | [PMID:35909981] |

Domains are my mapping of residue positions onto the UniProt coordinates above. The two exon 6–7 deletions may or may not be the same allele; the cards do not say.

### 4.3 Variant classes

**Missense.** Afzal et al. found homozygous missense changes "in both intracellular and extracellular domains" in 3 unrelated consanguineous families and concluded that "RRS is caused by loss of ROR2 activity" (Frizzled-like, kringle and tyrosine kinase motifs) [PMID:10932186]. Ali et al. report that two novel CRD missense changes are retained in the ER of HeLa cells and that "all the missense mutations causing Robinow syndrome in ROR2 are retained in the endoplasmic reticulum" (in vitro) [PMID:17665217]. Clustering in the CRD "suggests a stringent requirement for the correct folding of this domain" before export [PMID:17665217]. Griffiths et al. (crystal structure and in vitro assays) report that Robinow mutations in the CRD and adjacent Kringle domain "impair ROR2 secretion and function" [PMID:38780011]. (Mechanism: Section 6.)

**Nonsense and frameshift.** In the van Bokhoven cohort, "The ROR2 mutations present in RRS result in premature stop codons and predict nonfunctional proteins" [PMID:10932187]. RRS truncations lie upstream of the BDB1 truncations [PMID:10932187].

**Splice.** The cards give no RRS splice variant; a splice mutation is reported only in BDB families (contrast; [PMID:10986040]).

**Exon and whole-gene deletions.** Intragenic deletions of exons 6–7 are reported in two families (table). Sequencing alone can miss such alleles [PMID:18831060]. No whole-gene ROR2 deletion in RRS is described in the cards; heterozygous 9q22 deletions are in 4.7.

**Overall.** Over 30 biallelic variants "dispersed throughout the gene" are known [PMID:34569147]. The cards give no overall tally by class.

### 4.4 Allele frequency and germline origin

In gnomAD v4, one derived summary of ROR2 high-confidence LoF variants gives 125 variants, 87 with allele count above 0, and a summed LoF allele count of 233 with 1 homozygote. The card's author converts this to an allele-level carrier burden of order 1 in ~3,000 individuals (the card's own calculation, not a gnomAD figure) [ENSEMBL:ENSG00000169071]. The aggregate is not RRS-specific; for example, a C-terminal frameshift (p.Leu932AlafsTer36) has 42 alleles and one homozygote ("exome ac 23 an 1461622 hom 1") and may not be disease-causing [ENSEMBL:ENSG00000169071]. No per-variant frequency for the table variants is on the cards.

All reported RRS variants are germline and inherited from heterozygous carrier parents. McDermott et al. confirmed both parents of their infant were heterozygous [PMID:34558814]. Zhang et al. report that the partner of the woman with the exon 6–7 deletion was of normal stature and her children (obligate heterozygotes) showed no Robinow features [PMID:35909981]. No somatic or mosaic ROR2 variants in RRS appear in the cards.

### 4.5 Functional consequence and BDB1 allelism

RRS is attributed to loss of function: "homozygous loss-of-function mutations in this gene are responsible for RRS" [PMID:12815588]. Heterozygous truncations cause BDB1, the contrasting dominant condition (not RRS). Oldridge et al. found three heterozygous BDB1 mutations (2 nonsense, 1 frameshift) "within a 7-amino-acid segment of the 943-amino-acid protein" and inferred "a specific gain of function" [PMID:10700182]. Schwabe et al. found that BDB mutations suggest an effect "that cannot be explained by simple haploinsufficiency and that is distinct from that in Robinow syndrome" [PMID:10986040]. Two patients with heterozygous 9q22 deletions including ROR2 "do not exhibit BDB" [PMID:10700182].

Two non-exclusive models explain how allelic truncations give different phenotypes and inheritance:

- **NMD model (in vitro plus published-case correlation).** BDB1 mutations "result from heterozygous premature termination codons (PTCs) in downstream exons"; heterozygous missense mutations and upstream-exon PTCs give RRS carrier status. Experiments show that "triggering or escaping NMD may cause different phenotypes with a distinct mode of inheritance" [PMID:19236432].
- **Stability gradient model (in vitro and mouse).** "RRS mutant proteins were less abundant and retained intracellularly, although BDB1 mutants were stable and predominantly located at the cell membrane." The p.R441X mutant showed "an intermediate pattern with membrane localization but also high endoplasmic reticulum retention", and RRS×BDB1 double heterozygous mice had an intermediate phenotype [PMID:19640924].

One concerns mRNA surveillance, the other protein trafficking; the cards do not test them against each other. Mouse data complicate the gain-of-function idea: Ror2 W749FLAG heterozygotes are normal and homozygotes resemble RRS [PMID:18353862]. Witte et al., however, call the homozygous W749X mouse a BDB1 model [PMID:20660756]. In vitro, the BDB-deleted C-terminus is needed to recruit Src, so BDB mutant receptors are "defective in kinase activation" [PMID:18365018].

### 4.6 Genotype–phenotype correlation

Evidence for a correlation is limited and partly contradictory.
- Lima et al. found cryptorchidism, broad hallux, broad thumbs, abnormal heart morphology, kidney abnormalities, short neck and upslanted palpebral fissures "more prevalent in patients with bi-allelic missense variants" (n=7 per subgroup, so low power) [PMID:35344616].
- Malik et al. state there is "no genotype-phenotype correlation for specific RRS1 features" [PMID:34569147].
- A homozygous proximal BDB1-type 5-bp deletion produced extreme brachydactyly, vertebral anomalies and a ventricular septal defect, reminiscent of Robinow syndrome [PMID:10986040]; R441X gave RRS features plus severe recessive brachydactyly [PMID:19640924].
- In the exon 6–7 deletion family, cleft lip, cleft palate and cardiac findings varied between affected members [PMID:18831060]. One Indian proband had fetal facies and micropenis but "unusually mild skeletal features" [PMID:24932600].

### 4.7 Modifier genes, epigenetics and chromosomal findings

**Modifiers.** No modifier gene for RRS is established in the reviewed sources. The only genetic-interaction evidence is in mice: mRor1/mRor2 double mutants show "markedly enhanced skeletal abnormalities compared with mRor2 mutant mice", plus a sternal defect, pubic symphysis dysplasia and transposition of the great arteries [PMID:11713269]. In zebrafish ror1 single mutants look wild type but ror1/ror2 doubles are more severe, "indicating partial redundancy" [PMID:37039156]. No human ROR1 modifier effect is reported.

**Epigenetics.** No epigenetic mechanism for RRS is reported. ROR2 promoter hypermethylation is documented only in cancer: ROR2 was downregulated in 76.7% (23/30) of colorectal cancer cell lines [PMID:27440078], and promoter CpG methylation silences it in several carcinomas including colorectal, gastric and breast [PMID:24158497]. These are somatic tumour data and are not evidence about RRS.

**Chromosomal abnormalities (9q22 deletions; heterozygous, not RRS).** A 5.3 Mb 9q22.2q22.32 microdeletion containing ROR2 but not PTCH1 occurred in two sisters and their cognitively normal father (n=3), arising de novo in the father; variable phenotype included funnel chest and unilateral hypoplastic kidney in the father and dysarthria and recurrent infections in all three [PMID:21693067]. A paternal de novo del(9)(q22.31-q31.2) in one child included PTCH and ROR2, with features of both Gorlin and Robinow/BDB1 attributed to haploinsufficiency [PMID:12548386]. A 7.7 Mb 9q22.1-q22.32 deletion in a girl included ROR2 and PTCH; the authors only "speculate" ROR2 haploinsufficiency may contribute to pulmonary valve stenosis [PMID:17632781]. Phenotypes are inconsistent across these reports, and none reproduces RRS. A point variant in trans with a deletion is described only for NXN, not ROR2 [PMID:33048444].
## 5. Environmental Information

### Environmental, lifestyle and infectious factors

Not applicable. RRS is a monogenic recessive disorder caused by biallelic *ROR2* loss of function [PMID:20301418] [PMID:10932186]. No environmental exposure, lifestyle factor, dietary factor, infectious agent or teratogen was reported as a cause or modifier in any card reviewed. No evidence was found, and the question appears not to have been studied. There are also no reported gene-environment interactions or protective environmental factors. The case-report literature in the cards focuses on genotype and clinical features, for example the pregnancy report in a woman with a homozygous ROR2 deletion [PMID:35909981]. None of these reports analyses environmental exposures.

### ROR2 expression regulation by hypoxia and methylation (not causal for RRS)

The following findings come from cancer or cell-line contexts. They are in vitro or tumour evidence on ROR2 expression regulation. They do not show an environmental cause of RRS, in which the defect is a germline loss-of-function variant (see Section 2).

- **Hypoxia and HIF (in vitro, tumour cells).** In renal cell carcinoma models, "Ror2 is dependent on pathologic stabilization of either HIF-1alpha or HIF-2alpha." [PMID:20185829] "HIF-2alpha and its dimerization partner, aryl hydrocarbon nuclear transferase localize to the ROR2 promoter via a cryptic transcriptional element." [PMID:20185829] In colon cancer cell lines, hypoxia raised ROR1 or ROR2 expression "depending on the Wnt cellular context" [PMID:40268059]. Silencing HIF-2α and HIF-3α, but not HIF-1α, reduced ROR1 and ROR2 protein [PMID:40268059]. That study also had a xenograft mouse arm in which ROR2 silencing blocked metastatic ability [PMID:40268059].
- **Promoter methylation (tumour and cell lines).** ROR2 was "frequently silenced by promoter CpG methylation in multiple carcinomas including nasopharyngeal, esophageal, gastric, colorectal, hepatocellular, lung, and breast cancers" [PMID:24158497]. In colorectal cancer, ROR2 expression was downregulated in 23 of 30 cell lines (76.7%) and correlated with promoter hypermethylation [PMID:27440078].

No evidence was found of ROR2 promoter methylation or hypoxia signalling being altered in RRS tissues or patient cells. No evidence was found that either mechanism alters risk for RRS or modifies its severity.
## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain (biallelic ROR2 variant to phenotype)

Evidence type is given for each step. "Inferred" means not demonstrated in RRS patients.

1. Biallelic loss-of-function ROR2 variants (missense in the extracellular CRD/Kringle region, or truncations upstream of the BDB1 region) lead to a mutant receptor that is retained and degraded rather than exported. Human genetics shows the variants [PMID:10932186; PMID:10932187]. The retention and instability were shown in transfected cells (in vitro) [PMID:17665217; PMID:19640924]. For premature stop codons, escape from or triggering of NMD is a proposed, in vitro-supported explanation [PMID:19236432].
2. ER retention and instability result in too little ROR2 reaching the plasma membrane, so the receptor cannot serve as a WNT5A co-receptor (in vitro; applied to patients by inference) [PMID:19640924; PMID:38780011].
3. Loss of membrane ROR2 leads to loss of WNT5A–ROR signalling to its intracellular targets, namely Dishevelled phosphorylation (mouse) and Src-dependent ROR2 phosphorylation (in vitro) [PMID:22343533; PMID:18365018]. This step is inferred for human RRS.
4. Loss of this signalling results in disturbed noncanonical Wnt/PCP signalling, de-repressed Wnt/β-catenin signalling in distal limb mesenchyme, and reduced BMP/TGF-β signalling (all mouse; inferred for human) [PMID:20962035; PMID:20660756; PMID:37307827].
5. These signalling changes branch into tissue-specific defects:
   - **Limb/growth plate branch:** reduced chondrogenic commitment, proliferation and differentiation with loss of chondrocyte polarity leads to foreshortened endochondral bones, seen clinically as mesomelic shortening, short stature and brachydactyly (mouse and zebrafish for the cellular steps; human for the phenotype) [PMID:10700181; PMID:20660756; PMID:37307827; PMID:35344616].
   - **Axial/vertebral branch:** loss of Ror signalling truncates the caudal axis and shortens vertebrae in mice, and is proposed to underlie human hemivertebrae and rib fusions (inferred; no somite-level mechanism in the reviewed sources) [PMID:22343533; PMID:10651906; PMID:35344616].
   - **Craniofacial branch:** disrupted cartilage polarity and shortened facial structures lead to the facial dysmorphism (zebrafish, mouse; human link inferred) [PMID:37039156; PMID:10651906].
   - **Cardiac branch:** loss of Ror2 results in septal defects in mice, matching the minority of patients with heart anomalies (mouse; human inferred) [PMID:10651906; PMID:35344616].
   - **Genital branch:** micropenis is present in every male, but no reviewed source gives a mechanism, so this branch is unresolved [PMID:35344616].

### 6.2 Molecular pathways

**WNT5A–ROR2 and Dishevelled.** Mouse loss-of-function experiments show that Ror receptors mediate Wnt5a-dependent processes: "The absence of Ror signaling leads to defects that mirror phenotypes observed in Wnt5a null mutant mice", and Dishevelled phosphorylation is "a physiological target" (the card's wording is "identify Dishevelled phosphorylation as a physiological target of Wnt5a-Ror signaling") [PMID:22343533]. The ROR2 FZ/CRD "is required and minimally sufficient to promote WNT5A signaling"; it lacks the hydrophobic lipid-binding pocket of other CRDs, and Frizzled receptors take part in WNT5A–ROR signalling (in vitro, crystal structure) [PMID:38780011]. UniProt notes that ROR2 may act as a WNT5A receptor, possibly inhibiting WNT3A-mediated signalling [UniProt:Q01974].

**PCP.** In mouse limb, Wnt5a/Ror2 is proposed to signal through the PCP pathway. A Vangl2 mutation causes BDB1-like digit defects, and halving Wnt5a dosage in Vangl2 mutants "causes long bone defects reminiscent of RRS" [PMID:20962035]. Altered limb bud shape (wider and thicker, shorter) perturbs the Fgf/Bmp balance [PMID:20962035].

**Src and kinase.** ROR2 shows "dimerisation-induced tyrosine kinase activity", is phosphorylated at eight Src-dependent sites, and is internalised into Rab5-positive endosomes (in vitro) [PMID:18365018]. UniProt reports very little intrinsic kinase activity [UniProt:Q01974]. In zebrafish, the proline-rich domain, not the kinase domain, rescued ror2-/- mutants ("Surprisingly"), which conflicts with a kinase-centred model; UniProt annotates no proline-rich domain, so the domain boundary is unconfirmed here [PMID:37039156].

**Canonical Wnt/β-catenin.** In mouse distal limb mesenchyme ROR2 inhibits WNT/β-catenin signalling and acts upstream of BMP signalling in the phalanx-forming region [PMID:20660756]. In colorectal cancer lines ROR2 knockdown lowered the β-catenin-independent targets JNK and NFATC1 [PMID:27440078]. That is cancer cell-line data, not RRS data. No card shows JNK activation in RRS tissue.

**BMP/TGF-β, Ihh, Gdf5.** Prx1cre-driven Ror2 loss in mouse embryos reduced BMP/TGF-β signalling (decreased p-smad1/5/8) and disrupted growth plate polarity [PMID:37307827]. Halving Bmp4 partly suppressed phalanx loss in Vangl2 mutants [PMID:20962035]. Homozygous Ror2 W749FLAG and Ror2 TMlacZ mice lack the P2/P3 joint, with absent Gdf5 at the interzone, suggesting a joint-specification defect [PMID:18353862]. Witte et al. studied the Ror2 W749X homozygous mouse (labelled BDB1 by the authors, whereas Raz et al. describe the same truncation as RRS-like) alongside an Ihh brachydactyly model; the card gives no mechanism linking ROR2 to Ihh in RRS [PMID:20660756].

### 6.3 Protein dysfunction

Missense changes cluster in the extracellular CRD and Kringle domains, and "Robinow mutations in the CRD and the adjacent Kr impair ROR2 secretion and function" [PMID:38780011]. In Schwarzer et al., RRS mutants are scarce and intracellularly retained; BDB1 mutants are stable and at the membrane; R441X is intermediate, with the relative amount reaching the membrane proposed to set RRS versus BDB1 [PMID:19640924]. Chick limb overexpression of truncating BDB and RS Ror2 mutants "led to a disturbance of growth plate architecture and a severe block of chondrocyte differentiation" [PMID:17061261]. This is an overexpression result, so it probably does not model recessive loss (my inference). Mouse homozygous W749FLAG mutants resemble RRS and heterozygotes are normal, "In contrast to the human situation" [PMID:18353862]. Because the P2/P3 joint defect is absent in full knockouts, the mutant protein appears to retain some activity [PMID:18353862]. The cards give no experimental test of NMD for RRS alleles in patient cells.

### 6.4 Cellular processes

- **Chondrocytes.** Ror2 is expressed selectively in chondrocytes of all developing cartilage anlagen and is "required for normal expansion" of proliferating growth-plate chondrocytes (null mouse) [PMID:10700181]. Ror2-null bones are foreshortened or misshapen, and distal limbs show almost no calcification [PMID:10700181; PMID:10651906].
- **Polarity.** ror2-/- zebrafish show "disruptions of chondrocyte polarity" [PMID:37039156]. Mouse Prx1cre;Ror2 growth plates show disrupted polarity [PMID:37307827].
- **Progenitors.** Impaired digit elongation reflects reduced chondrogenic commitment of undifferentiated distal mesenchymal cells [PMID:20660756].
- **Osteoblasts and marrow fat.** Osx-cre loss reduced osteoblast differentiation, and Ror2 mutant mice had more bone marrow adipogenesis; FK506 partly rescued the skeletal dysplasia (mouse) [PMID:37307827]. No human RRS evidence on these points was found.
- **Convergent extension.** No reviewed card addresses convergent extension in RRS or ROR2 models; no evidence was found.

### 6.5 Shared pathway with autosomal dominant Robinow genes (contrast only)

Robinow syndrome involves "six genes in the WNT/planar cell polarity (PCP) signaling pathway" [PMID:40766624]. HPO phenotype-similarity clustering placed WNT5A, FZD2 and ROR2 together, apart from non-RS paralogs [PMID:35047859]. ROR2 is the receptor and WNT5A the ligand, so WNT5A and FZD2 act at or near the same receptor complex, and DVL1/DVL3 act downstream; this ordering follows from the pathway data above and is not stated in a single card. FZD2 and NXN are WNT5A interactome partners, and biallelic NXN variants cause a recessive Robinow-like disease [PMID:29276006; PMID:33048444]. In an in vitro preprint, DVL frameshift mutants (dominant RS) fail to relocalise with WNT3A and fail to activate canonical TOPFlash signalling, but this is a canonical readout, not a ROR2 pathway test [PMID:40766624]. Heterozygous ROR2 truncations cause BDB1, which differs from RRS (see Section 4).

### 6.6 Cell types and ontology suggestions

Ontology IDs are my suggestions.

| Category | Suggested terms |
|---|---|
| CL | CL:0000138 chondrocyte; CL:0000062 osteoblast; CL:0008019 mesenchymal cell; CL:0000136 adipocyte |
| GO biological process | GO:0035567 non-canonical Wnt signaling pathway; GO:0060071 Wnt signaling pathway, planar cell polarity pathway; GO:0090090 negative regulation of canonical Wnt signaling pathway; GO:0002062 chondrocyte differentiation; GO:0030509 BMP signaling pathway; GO:0030335 positive regulation of cell migration (on UniProt entry) [UniProt:Q01974] |
| GO molecular function / component | GO:0004714 transmembrane receptor protein tyrosine kinase activity; GO:0017147 Wnt-protein binding; GO:0005886 plasma membrane [UniProt:Q01974] |
| UBERON | UBERON:0002418 cartilage tissue; UBERON:0002101 limb; UBERON:0002412 vertebra |

### 6.7 Other categories

- **Metabolic.** No metabolic mechanism for RRS was found. In mice, homozygous W749FLAG animals show altered body composition [PMID:18353862] and Ror2 mutants show increased marrow adipogenesis [PMID:37307827]; their relevance to humans is unestablished.
- **Immune.** No immune mechanism was found. Recurrent middle ear and respiratory infections occurred in carriers of a heterozygous 9q22 deletion that includes ROR2, a different condition [PMID:21693067].
- **Tissue damage/inflammation.** No evidence found.
- **Epigenetic.** None for RRS; ROR2 promoter methylation is described only in cancers [PMID:24158497] (see Section 4).
- **Omics.** The only transcriptomic data are bulk RNA-seq of mouse Prx1cre;Ror2 embryos, which revealed decreased BMP/TGF-β signalling [PMID:37307827]. No human RRS proteomic, single-cell or metabolomic data were found.
- **Genetic interaction.** Mouse mRor1/mRor2 double mutants have enhanced skeletal defects and cardiac outflow anomalies [PMID:11713269]; zebrafish ror1/ror2 doubles are more severe, resembling wnt5b mutants [PMID:37039156].
## 7. Anatomical Structures Affected

### 7.1 Organ level

**Primary: skeleton.** Autosomal recessive Robinow syndrome (AR-RS) is mainly a skeletal dysplasia. Cohort evidence (human clinical, 22 biallelic ROR2 patients) shows mesomelic limb shortening (UBERON:0002101 limb), brachydactyly (UBERON:0002398 manus), hemivertebrae and rib fusion in the large majority [PMID:35344616]. The axial skeleton (UBERON:0001130 vertebral column; UBERON:0002228 rib) is involved far more often than in dominant disease: "Hemivertebrae and scoliosis were present in more than 75% of patients with the recessive form, but in less than 25% of patients with the dominant form." [PMID:17256787]. Skull findings include metopic and squamosal suture closure on 3D CT of AR-RS children [PMID:32172608] (UBERON:0003129 skull).

**Craniofacial.** The face (UBERON:0001456 face) shows hypertelorism, a short nose with anteverted nares and midface retrusion. The mouth is also affected: gingival overgrowth in 77.27%, bifid tongue in 77.27%, abnormal dentition in 75% and tooth agenesis in 30% [PMID:35344616] (UBERON:0001828 gingiva; UBERON:0001091 tooth; UBERON:0001723 tongue). A 13-patient pooled DRS/RRS series found gingival hyperplasia "nearly ubiquitous in all patients" [PMID:33237614]. Midface hypoplasia can make intubation difficult [PMID:20301418].

**External genitalia.** Micropenis is present in all males, and cryptorchidism in 50% [PMID:35344616] (UBERON:0000989 penis; UBERON:0001300 scrotum; UBERON:0000473 testis). A mixed-genotype male cohort had penile transposition in 9/9 and buried penis in 7/9 [PMID:33277809]. Female genital hypoplasia occurs in under 50% [PMID:35344616].

**Secondary organs.** Heart (UBERON:0000948) abnormalities occur in 18.18% and kidney (UBERON:0002113) abnormalities in 14.28% [PMID:35344616]. GeneReviews gives congenital heart defects in 15% [PMID:20301418]. Urinary tract lesions in case reports include horseshoe kidney, kidney duplication and vesicoureteral reflux [PMID:36283013], and incomplete bladder duplication (UBERON:0001255 urinary bladder) [PMID:35818921]. Lungs (UBERON:0002048) are affected indirectly: "Primary lung function is normal, but changes in the chest wall and thoracic vertebrae may reduce cough effort and predispose to respiratory infections" [PMID:20301418]. Restrictive disease with hypercapnic failure has been reported in kyphoscoliosis [PMID:25581697]. The brain (UBERON:0000955) shows hydrocephalus in one case with ROR2 c.233C>T p.Thr78Met [PMID:33595708]. Empty sella was reported in all 14 recessive children in an endocrine study [PMID:9826209].

### 7.2 Body systems

Affected systems are the musculoskeletal system, the craniofacial and oral system, the genitourinary system, and secondarily the cardiovascular, respiratory and nervous systems. A suggested HPO anchor is HP:0000924 Abnormality of the skeletal system. No evidence on other systems was found in the reviewed sources.

### 7.3 Tissue and cell level

Evidence for the tissue and cell basis is from mouse models, not from human AR-RS tissue. Ror2-null mice have "essentially all endochondrally derived bones foreshortened or misshapen" [PMID:10700181]. In that model Ror2 is "selectively expressed in the chondrocytes of all developing cartilage anlagen" and is required for normal expansion of proliferating chondrocytes in mature growth plates [PMID:10700181]. Suggested terms are UBERON:0002418 cartilage tissue and CL:0000138 chondrocyte. In conditional knockouts, Prx1cre-driven Ror2 loss gave RS-like short stature, an arched skull, inhibited chondrocyte differentiation and proliferation, and disrupted growth-plate cell polarity [PMID:37307827]. Osx-cre-driven loss in osteoblast lineage cells reduced osteoblast differentiation (CL:0000062 osteoblast), and bone marrow adipogenesis increased [PMID:37307827]. UniProt describes ROR2 as possibly involved in early chondrocyte formation and cartilage and growth plate development (by similarity) [UniProt:Q01974]. UniProt also says ROR2 is expressed at high levels in early embryonic development and at only very low levels in adult tissues [UniProt:Q01974].

### 7.4 Subcellular localization

ROR2 is a single-pass type I membrane protein of the cell membrane [UniProt:Q01974] (GO:0005886 plasma membrane, annotated in UniProt). The extracellular region contains Ig-like (55-145), frizzled (169-303) and Kringle (316-394) domains, followed by a transmembrane helix (404-424) and a cytoplasmic region (425-943) [UniProt:Q01974]. A cell-culture study (in vitro, HeLa cells) showed that two novel Robinow missense variants in the frizzled-like CRD are retained in the endoplasmic reticulum and "failure to reach the plasma membrane" [PMID:17665217]. The same paper cites earlier work that all Robinow-causing ROR2 missense mutations are ER-retained [PMID:17665217]. Suggested GO CC terms are GO:0005783 endoplasmic reticulum for the mutant protein and GO:0005886 plasma membrane for the wild type. The ER retention mechanism is not covered for truncating variants in the reviewed cards.

### 7.5 Lateralization and symmetry

Limb shortening is described as mesomelic across patients [PMID:35344616]; the cards give no left-right asymmetry data for the limbs. Radioulnar dislocation was bilateral in the 5-year-old girl with AR-RS [PMID:32172608]. Vertebral malformations (hemivertebrae, rib fusions) are segmental and variable. Scoliosis arises from "multiple vertebral anomalies" [PMID:35344616]. Whether vertebral defects are asymmetric is an inference from hemivertebra morphology, not a statement in the cards. Unilateral renal findings are reported in single cases (right vesicoureteral reflux in one boy, left in another) [PMID:36283013].
## 8. Temporal Development

### 8.1 Onset and prenatal detection

AR-RS is congenital. Its malformations form during embryonic and fetal skeletal development, and no later-onset form is described in the reviewed cards. ROR2 shows high levels in early embryonic development and very low levels in adult tissues [UniProt:Q01974]. In Ror2-null mice the gene is required "during initial growth and patterning" of cartilage anlagen [PMID:10700181]. Both statements come from non-human or database sources.

Prenatal detection reports are individual cases (human clinical):
- A first-trimester ultrasound at 12+4 weeks showed "shortening of extremities and increased nuchal translucency thickness" [PMID:11509854]. This was in a nonconsanguineous Turkish couple with two affected pregnancies, and autopsy after termination showed typical facial features, shortened forearms and ambiguous genitalia [PMID:11509854].
- Fetal ultrasound at 24+3/7 weeks showed macrocephaly, brachycephaly, lower thoracic hemivertebrae, digital abnormalities and micropenis. Trio exome sequencing found compound heterozygous ROR2 variants (c.1366dup p.(Leu456Profs*3), c.1324C>T p.(Arg442*)) [PMID:38504427].
- In a consanguineous couple, a reduced humerus and femur length was found at 33 weeks [PMID:16757917].
- A mother with ARRS had a 20-week loss and two preterm (36-week) caesareans; one fetus had mild ventriculomegaly at 26 weeks [PMID:35909981]. Her children were heterozygous carriers without features [PMID:35909981].

Limb shortening is thus detectable from 12+ weeks in the earliest report, while spine and genital findings were seen by 24 weeks. These are three reports, so no general detection rate can be derived. An extremely preterm infant with butterfly vertebrae, posterior rib fusion and brachydactyly was diagnosed by rapid trio exome sequencing [PMID:34558814].

### 8.2 Onset pattern, progression and stages

Skeletal malformations are present at birth and are structurally static. Their functional consequences change with growth. Scoliosis "progresses with age", and patients without scoliosis were mostly very young [PMID:35344616]. GeneReviews advises "Surveillance for evidence of scoliosis until growth is completed" [PMID:20301418]. Short stature is present at all ages. Five adults reached 128-145 cm (<3rd centile) [PMID:35344616]. In recessive boys, growth velocity was 13.1+/-2.1 cm/yr in year one and the SDS remained low (-2.17+/-0.83) in childhood [PMID:9826209].

Facial features "are very prominent in early childhood, but become less pronounced in adulthood" [PMID:35344616]. Another report found the facial phenotype "remained distinctive into adulthood" in two adults [PMID:15952209]. Some complications emerge later: hydrocephalus at 3 months with pan-synostosis found six months after shunting (one case, zygosity not stated) [PMID:33595708]. A 26-year-old with kyphoscoliosis developed hypercapnic respiratory failure and had had repeated respiratory infections since childhood [PMID:25581697]. One adult developed hydronephrosis, nephrocalcinosis and renal failure [PMID:15952209]. No formal disease stages are defined in the reviewed sources.

### 8.3 Genital development and critical periods for treatment

Males have micropenis and buried penis at birth. Adults followed "have reported normal erection and significant growth of the penis after puberty" [PMID:35344616]. Hormonal data suggest that "HCG and/or testosterone therapy during infancy may improve the severe micropenis" [PMID:9826209]. A pilot paper holds that penile-lengthening intervention should be "postponed until puberty to allow for maximal natural phallic growth" (authors' opinion) [PMID:33277809]. These two timing views differ and are not reconciled in the cards. GeneReviews recommends dental evaluation every six months to one year [PMID:20301418].

### 8.4 Duration and remission

The disorder is lifelong, as shown by adult cases with persistent features and complications [PMID:15952209; PMID:35344616]. No remission or spontaneous resolution is described in the reviewed sources. Critical windows suggested by the cards are embryonic skeletal patterning (mouse data [PMID:10700181]), the growth period for scoliosis surveillance [PMID:20301418], and infancy versus puberty for genital management (see above).
## 9. Inheritance and Population

### Epidemiology

Orphanet gives a prevalence for autosomal recessive Robinow syndrome (ORPHA:1507) of "Prevalence: <1 / 1 000 000" [ORPHA:1507]. It also states that "Fewer than 100 cases of this type have been reported in the literature to date." [ORPHA:1507] For Robinow syndrome overall, Orphanet says "Exact prevalence is unknown. About 200 cases have been reported to date." [ORPHA:97360] Both are database estimates from around 2011 and are not population-based. No incidence figure, registry or newborn-screening datum was found in the reviewed sources. The largest published ROR2 cohort in the cards has 22 patients from 21 families [PMID:35344616].

### Inheritance pattern

RRS is autosomal recessive. Siblings of an affected child have a 25% risk of being affected, a 50% chance of being a carrier who is "usually asymptomatic", and a 25% chance of being unaffected and not a carrier [PMID:20301418]. Variants are homozygous (consanguineous families) or compound heterozygous [OMIM:268310]. Autosomal dominant Robinow syndrome (DVL1, DVL3, WNT5A) is a separate entity (contrast only) [PMID:25577943]. A study of four Indian families found ROR2, DVL1 and DVL3 variants, and "Both autosomal dominant and recessive patterns of inheritance are observed with many causative genes." [PMID:33496066]

### Penetrance and expressivity

No penetrance estimate was found in the reviewed sources. The cards give no statement on incomplete penetrance.

Expressivity varies. In a Lima et al. cohort (human clinical, 22 patients), prominent forehead, hypertelorism, short nose, nasal tip abnormality, brachydactyly, mesomelic shortening, short stature and micropenis "were present in all patients" [PMID:35344616]. Rib fusion and hemivertebrae each occurred in 86.36%, and "Three patients did not present rib fusions, a sign formerly considered pathognomonic for AR-RS" [PMID:35344616]. This is contrary to Orphanet's statement that rib fusions are "characteristic of the autosomal recessive form" [URL:https://orpha.net/consor/cgi-bin/OC_Exp.php?Expert=1507]. Vertebral involvement ranged from "a single hemivertebrae" in some patients to "all vertebrae involved" in others [PMID:35344616]. Genital hypoplasia was present in all males but in less than 50% of females [PMID:35344616].

Intrafamilial variability is documented. In two sib pairs sharing a ROR2 exon 6-7 deletion, cleft lip, cleft palate and cardiac findings varied. One patient had syringomyelia, "which has not been previously reported in Robinow syndrome" [PMID:18831060]. An Indian proband had fetal facies and micropenis but "unusually mild skeletal features" [PMID:24932600]. Facial features are prominent in early childhood and "become less pronounced in adulthood" [PMID:35344616].

### Anticipation and germline mosaicism

No evidence of anticipation or germline mosaicism was found. This is absence of evidence, not a documented negative.

### Founder effects and consanguinity

| Population | Finding | Evidence type | Source |
|---|---|---|---|
| Turkey | Three Turkish families shared a haplotype, localising the gene to a 4.9-cM interval on 9q21-q23; RRS "particularly frequent in Turkey" | Human linkage, 11 families | [PMID:10932187] |
| Oman | A nonsense mutation removing the tyrosine kinase domain in 14 patients from 7 Omani families | Human clinical | [PMID:10932186] |
| Pakistan | Five affected members of one consanguineous kinship; homozygous c.1353_1360del, p.(Met452Alafs*4) | Human, family study | [PMID:34569147] |
| India | Three unrelated probands, homozygous p.C182Y (c.G545A), p.G76D, p.C223Y | Human clinical, n=3 | [PMID:24932600] |
| Egypt | 11 patients, 7 consanguineous families; novel G326A, D166H, S677F, R528Q plus Y192D; authors suggest a founder effect | Human clinical, abstract only | [PMID:26284319] |
| Not specified | ROR2 exon 6-7 deletion in two sib pairs; a separate woman with homozygous ~9 kb deletion of exons 6 and 7 | Human clinical | [PMID:18831060] [PMID:35909981] |

The Omani families share one nonsense mutation, and the Turkish haplotype sharing suggests a common ancestral origin. The cards give no specific nucleotide change for either. The Egyptian founder claim is the authors' suggestion from an abstract. Consanguinity is common in these reports: 3 families in [PMID:10932186], 7 in [PMID:26284319], and the Pakistani kinship [PMID:34569147]. Over 30 biallelic variants are described, scattered through the gene [PMID:34569147]. The cards do not quantify how many alleles are recurrent. Lima et al. described a multinational cohort [PMID:35344616]. The cards give no country breakdown for it.

### Carrier frequency

No published carrier frequency was found. A gnomAD v4 query by the retriever (the team's own aggregation, not a gnomAD-published figure) found 125 high-confidence LoF ROR2 variants. Of these, 87 had allele count above 0, with a summed LoF allele count of 233 and one homozygote. This corresponds to an allele-level carrier burden of order 1 in about 3,000 individuals [ENSEMBL:ENSG00000169071]. This is a rough, unadjusted figure and should not be read as a disease carrier rate. It includes variants that may not cause disease. One C-terminal frameshift, p.Leu932AlafsTer36, has 42 alleles and a homozygote, which the retriever's note says may not be disease-causing [ENSEMBL:ENSG00000169071]. Ancestry-specific frequencies were not provided in the cards.

### Heterozygous carrier phenotypes

Carriers are usually unaffected: "usually asymptomatic" [PMID:20301418]. A woman homozygous for a ROR2 exon 6-7 deletion had a partner of normal stature, and "her children did not exhibit any phenotypic features suggestive of RS" (obligate carriers) [PMID:35909981]. A review states that "heterozygous mutations in ROR2 have recently been shown to give rise to autosomal dominant brachydactyly type B1 (BDB1)" [PMID:12815588]. In the Pakistani report, a case homozygous for p.(Arg441Thrfs*16) came from a family "where heterozygous members have brachydactyly type B1" [PMID:34569147]. A sporadic case homozygous for p.(Arg442*) was also reported [PMID:34569147]. So some truncating alleles produce BDB1 in carriers and RRS in homozygotes, but the allele-by-allele rule is not defined in the cards. In an Indian family, the proband's mother had mild short stature, but the card does not record her genotype, so this is not established as a carrier effect [PMID:24932600].

### Sex ratio and age distribution

Lima et al. reported 12 males and 10 females [PMID:35344616]. A neurocognitive study of 13 participants aged 4-51 years included 10 males but mixed dominant and recessive patients, so that ratio is not specific to RRS [PMID:32954672]. No sex-specific penetrance is documented. Genital features differ by sex (above). The disorder "is recognizable at birth or in early childhood" [PMID:20301418]. Adult survivors exist: five adults had a final height of 128-145 cm [PMID:35344616]. No age-of-onset distribution beyond this was found.

### Geographic distribution

Reported families come from Turkey [PMID:10932187], Oman [PMID:10932186], Egypt [PMID:26284319], Pakistan [PMID:34569147] and India [PMID:24932600]. A 2020 Turkish case series reports novel ROR2 variants, but the card has no abstract or details [PMID:32195677]. The distribution probably reflects both consanguineous communities and where studies took place, not true incidence.
## 10. Diagnostics

### Diagnostic frame and clinical criteria
No formal consensus clinical diagnostic criteria for autosomal recessive Robinow syndrome (RRS; MONDO:0009999) were found in the reviewed sources. GeneReviews defines diagnosis operationally as a proband with typical findings plus "biallelic ROR2 pathogenic variants identified on molecular genetic testing" [PMID:20301418]. The same source states the disorder "is recognizable at birth or in early childhood" [PMID:20301418].

Rib fusion has served as the recessive discriminator. In the Mazzeu cohort (38 examined patients plus 50 from the literature, n=88) the authors worked "Using the presence of rib fusions as diagnostic of the recessive variant" [PMID:17256787], classifying 37 patients as recessive and 51 as dominant [PMID:17256787]. Hemivertebrae and scoliosis were >75% in the recessive form but <25% in the dominant form [PMID:17256787]; GeneReviews gives the same contrast for vertebral anomalies and scoliosis (<25% AD vs >75% AR) [PMID:20301418]. The limitation is circularity and sensitivity: in a later cohort of 22 patients with biallelic ROR2 variants, rib fusion was 86.36% and "Three patients did not present rib fusions, a sign formerly considered pathognomonic for AR-RS (Mazzeu et al. 2007)." [PMID:35344616]. Rib fusion therefore supports but cannot exclude RRS, and molecular confirmation is needed. Features in all 22 were prominent forehead, hypertelorism, short nose, nasal tip abnormality, brachydactyly, mesomelia, short stature and micropenis [PMID:35344616]. Facial features are "very prominent in early childhood, but become less pronounced in adulthood" [PMID:35344616], so the diagnostic window favours childhood assessment. One Indian proband had fetal facies and micropenis but "unusually mild skeletal features" [PMID:24932600], a further caution against skeletal-only criteria.

### Clinical tests

**Imaging.** GeneReviews initial evaluation includes spine/rib radiographs, renal ultrasound and echocardiogram, with endocrine and urology consultations [PMID:20301418]. Congenital heart defects are seen in 15% and are the major cause of early death [PMID:20301418]; in the 22-patient cohort abnormal heart morphology was 18.18% and kidney abnormality 14.28% [PMID:35344616]. Three-dimensional CT (imaging series of 7 children with AR-RS (ROR2) or AD-RS (WNT5A)) showed in the AR group early closure of the metopic and squamosal sutures [PMID:32172608]; one 9-year-old with AR-RS had "massive spondylothoracic malsegmentation associated with rib fusions and bifid ribs seen adjacent to the malsegmented spine segments" [PMID:32172608], and a 5-year-old girl had bilateral radioulnar dislocation (Madelung-like) with camptodactyly [PMID:32172608]. The same authors suggest "tomographic studies could replace the high cost of molecular and genetic tests in RS patients" [PMID:32172608]; this is an opinion from a small series, whereas GeneReviews requires molecular confirmation. One newborn (reported ROR2 c.233C>T p.Thr78Met, zygosity not stated) developed hydrocephalus and pan-synostosis, "not usually associated" with Robinow syndrome [PMID:33595708]. Two 4-year-old boys with Robinow syndrome (genotype not stated) had horseshoe kidney, duplication, vesicoureteral reflux and urethral diverticulum, supporting renal and urinary tract imaging [PMID:36283013].

**Endocrine testing.** GeneReviews says "Endocrine investigations are usually normal" (low testosterone reported by Soliman et al.) [PMID:20301418]. In 14 children with recessive Robinow syndrome, "boys with Robinow syndrome had low basal testosterone and a low testosterone response to HCG stimulation" in childhood and early adolescence [PMID:9826209]. The hCG test used "3,000 IU/m2/d intramuscularly [IM] for 3 days" [PMID:9826209]. GH response to clonidine was adequate despite empty sella in all patients [PMID:9826209]. Two girls had normal estradiol but high LH and FSH responses to GnRH [PMID:9826209]. No diagnostic cut-offs were found.

**Prenatal ultrasound (including 3D).** Reported prenatal presentations include limb shortening at 33 weeks with reduced humerus and femur length in a consanguineous couple [PMID:16757917]; shortened extremities and increased nuchal translucency at 12+4 weeks in a nonconsanguineous Turkish couple, with autopsy confirming typical face, short forearms and ambiguous genitalia [PMID:11509854]; and, at 24+3/7 weeks, macrocephaly, brachycephaly, lower thoracic hemivertebrae, digital abnormalities and micropenis, confirmed by fetal autopsy as mesomelic shortening and hemivertebra [PMID:38504427]. A hypothesis article proposes 3D ultrasound can detect both forms prenatally: "it is possible to detect and diagnose both the autosomal recessive and dominant forms prenatally using ultrasound" [PMID:28680597]. A serial-sonography case at 23.1 weeks was autosomal dominant and is cited here only as contrast [PMID:24151023]. No sensitivity data were found.

**Functional tests and pathology.** No clinically validated functional assay was found. In a research fetus (compound heterozygous c.613C>T and c.904C>T), "ror2 expression level of the proband in osteochondral tissue significantly increased" versus control [PMID:31617258] (human fetal tissue, in silico plus protein/IHC). Fetal autopsy is described above; no biopsy-based diagnostic was found.

### Biomarkers and omics
No diagnostic biomarker, and no omics-based (proteomic, metabolomic, methylation/episignature) diagnostic, was found in the reviewed sources; not available.

### Genetic testing approach
**Sequencing plus deletion/duplication analysis.** ROR2 sequencing alone can miss disease alleles. An intragenic ROR2 deletion of exons 6 and 7 in two sib pairs "could not be detected by sequencing" [PMID:18831060]. A homozygous ~9 kb deletion of exons 6 and 7 was later found in a woman with ARRS by exome sequencing and aCGH [PMID:35909981]. Deletion/duplication analysis (e.g., MLPA or exon-level array) should therefore accompany sequencing; the cards do not name the specific platform in routine use.

**Exome/genome and prenatal trio.** Trio exome sequencing on amniocytes found two pathogenic compound heterozygous ROR2 variants, c.1366dup p.(Leu456Profs*3) (apparently de novo) and c.1324C>T p.(Arg442*) (maternal) [PMID:38504427]. WES in another fetus is proposed as "a promising strategy for prenatal diagnosis of cases with ambiguous multiple deformities" [PMID:31617258]. Rapid trio exome in an extremely preterm infant found homozygous ROR2 c.950A>G p.(Tyr317Cys) with both parents heterozygous, and the authors argue it aids management and counselling [PMID:34558814]. Exome in a Robinow cohort also revealed phenocopy genes, including the first DVL2 variant [PMID:35047859].

**CMA, karyotype, FISH.** Chromosomal microarray detects 9q22 deletions that include ROR2: a 5.3 Mb 9q22.2q22.32 microdeletion (30 other genes, not PTCH1) occurred in two affected sisters and their cognitively normal father, "de novo" in the father, with FISH on blood lymphocytes not suggesting mosaicism [PMID:21693067]. That heterozygous deletion produced a variable phenotype and is not RRS. No evidence was found for a diagnostic role of karyotype or FISH in RRS beyond this confirmation use.

**Panels and GTR.** GTR lists 24 clinical test records for Autosomal recessive Robinow syndrome (MIM 268310; condition ID C5399974) and 95 for the ROR2 gene (NCBI Gene 4920) [NCBI Gene:4920]. The card holds no methods or sensitivity data, so panel composition is not characterised.

**Not applicable.** Mitochondrial DNA testing and repeat-expansion testing are not applicable to this nuclear-gene recessive disorder (no evidence in the sources; stated from the disease mechanism, [MONDO:0009999]).

### Differential diagnosis

| Condition | Gene / inheritance | Discriminating points from the cards | Evidence type |
|---|---|---|---|
| Autosomal dominant Robinow syndrome | DVL1, DVL3, WNT5A (also FZD2) / AD | Fewer vertebral anomalies and scoliosis (<25%) [PMID:20301418]; no craniosynostosis, few Wormian bones, no upper-limb mesomelia or camptodactyly in AD cases [PMID:32172608]; umbilical hernia (32.3%) and supernumerary teeth (10.3%) only in the dominant form [PMID:17256787] | human clinical (contrast) |
| DVL1 osteosclerotic variant | DVL1 / AD | "characterized by normal stature, persistent macrocephaly" [PMID:25577943] | review (contrast) |
| NXN-related recessive Robinow | NXN / AR | In HPO clustering, biallelic NXN probands showed "no phenotypic distinction between the NXN-autosomal recessive and dominant forms of RS" [PMID:35047859]; molecular testing is required | human clinical |
| Brachydactyly type B1 (BDB1) | heterozygous ROR2 truncations / AD | Distinct syndrome with "a small phenotypic overlap" [PMID:32172608]; a homozygous BDB case (5-bp deletion) had vertebral anomalies, brachymelia and VSD "reminiscent of Robinow syndrome" [PMID:10986040] | human clinical (contrast) |
| 9q22 microdeletion including ROR2 | contiguous deletion | Variable, cognitively normal carrier [PMID:21693067] | human clinical |

The cards do not cover other skeletal dysplasias (for example other mesomelic or spondylocostal conditions) as differentials; no evidence was found in the reviewed sources.

### Screening
No newborn screening programme for RRS was found in the reviewed sources; not available. Prenatal diagnosis and cascade testing are covered in Section 13.
## 11. Outcome/Prognosis

### 11.1 Survival and mortality

Quantitative survival data for AR-RS were not found in the reviewed sources. The 22-patient ROR2 cohort reports no mortality, survival or fertility data [PMID:35344616], so life expectancy and age at death are not established there. The only general statements come from GeneReviews, a review: "Congenital heart defects are seen in 15%." and "Congenital heart defects are the major cause of early death." [PMID:20301418]. GeneReviews gives no numbers on early deaths. In the cohort, abnormal heart morphology was 18.18% [PMID:35344616]. In the other direction, a patient with Robinow syndrome had mitral valve replacement at 15 and was alive and treated at 26 [PMID:25581697]. Adults with AR-RS are documented, including five followed to adult height [PMID:35344616] and two adult case reports [PMID:15952209], so survival into adulthood is documented. A case report of an extremely preterm infant with homozygous ROR2 p.(Tyr317Cys) gives no survival outcome in its card [PMID:34558814].

### 11.2 Morbidity and disability

**Stature.** Marked short stature is universal (22/22), and the final heights of five adults were 128-145 cm (<3rd centile) [PMID:35344616]. Lima describes "More pronounced skeletal involvement and marked short stature" in AR than AD disease [PMID:35344616]. Endocrine testing in 14 recessive children found adequate GH response to clonidine and normal IGF-I [PMID:9826209]. No GH-treatment outcome is reported.

**Spine.** Vertebral anomalies range from one hemivertebra to all vertebrae, "with a major impact on prognosis" [PMID:35344616]. Scoliosis occurs in 69% and progresses with age [PMID:35344616]. GeneReviews lists surgery for "Severe scoliosis secondary to hemivertebrae and rib abnormalities" [PMID:20301418]. One adult AR-RS patient had severe spinal involvement [PMID:15952209].

**Respiratory.** Primary lung function is normal, but thoracic changes may predispose to infections [PMID:20301418]. A 26-year-old male with Robinow syndrome and kyphoscoliosis (genotype and inheritance not given) had restrictive lung disease (FEV1 27%, FVC 32% predicted) and acute hypercapnic respiratory failure, which "was successfully treated with non-invasive mechanical ventilation" [PMID:25581697]. This is a single case.

**Renal and urological.** Kidney abnormality was 14.28% in the cohort [PMID:35344616]. One AR-RS adult developed "hydronephrosis, nephrocalcinosis, and renal failure" [PMID:15952209]. Two 4-year-old boys had horseshoe kidney or duplex kidney with reflux, voiding dysfunction and recurrent UTI. The authors conclude patients "require multidisciplinary care" including nephrology-urology [PMID:36283013]. A further 4-year-old had incomplete bladder duplication [PMID:35818921]. Genotypes of these three boys were not stated in the abstracts.

**Dental and craniofacial.** Gingival overgrowth, dentition abnormalities (75%) and tooth agenesis (30%) are frequent [PMID:35344616]. GeneReviews says "Orthodontic treatment is usually required." [PMID:20301418]. One infant (ROR2 p.Thr78Met, zygosity not stated) needed shunting and posterior vault distraction for hydrocephalus and pan-synostosis, gaining 15.4% intracranial space [PMID:33595708]. The authors call it a first documented case.

### 11.3 Quality of life and psychosocial outcomes

In a neurocognitive study of 13 participants aged 4-51 years (DRS and RRS), intellectual functioning was in the average range (M=97.4) and the authors concluded "average neurocognitive functioning in RRS" [PMID:32954672]. Adaptive functioning was average in RRS but low average in DRS. Learning disability was reported by 4/12 (33%). Psychosocial problems were more common in children than adults [PMID:32954672]. The RRS group was small (3 in the bullying comparison) [PMID:32954672]. Males show a more notable burden: 78% of a mixed-genotype male cohort reported diminished sexuality, sexual function and self-perception [PMID:33277809]. Lima notes that genital anomalies are "a major concern for males" but that adults reported normal erection and significant penile growth after puberty [PMID:35344616].

### 11.4 Complications of note

**Obstetric.** In one woman with a homozygous ~9 kb ROR2 exon 6-7 deletion, three pregnancies gave a 20-week loss and two preterm caesareans at 36 weeks. Complications included subchorionic haematoma, cerclage, previable PPROM and intrahepatic cholestasis [PMID:35909981]. The authors note that reduced thoracoabdominal volume "may still portend to an increased risk of cardiopulmonary compromise" and that some patients with normal pelvic conjugates delivered vaginally, so delivery mode should be individualised [PMID:35909981]. This is a single case.

**Airway and anaesthesia.** GeneReviews advises preoperative vertebral and rib imaging and cardiac evaluation, and notes "Awareness that endotracheal intubation may be difficult as a result of midface hypoplasia" [PMID:20301418]. An anaesthetic case review states that "As there is a potential for airway problems related to the facial features, such as midface hypoplasia and micrognathia, perioperative management of these patients is important." [PMID:12950866]. The extremely preterm infant above had a difficult intubation [PMID:34558814].

### 11.5 Recovery potential and treatment response

The malformations are structural and have no cure. Corrective surgery, orthodontics, scrotal transposition and hormone therapy are listed as treatment of manifestations [PMID:20301418] (see Section 12). In recessive boys, four weeks of hCG (2,500 IU/m2 IM twice weekly) in three patients "increased the penile length and testicular volume" [PMID:9826209]. GeneReviews notes there may not be clinical trials [PMID:20301418]. Preclinical (mouse) work found that FK506 "partially rescued the skeletal dysplasia" in a conditional Ror2 knockout [PMID:37307827]. This is not a human treatment.

### 11.6 Prognostic factors and biomarkers

No validated prognostic biomarker was found in the reviewed sources. Candidate prognostic factors are:
- the extent of vertebral involvement, which has a "major impact on prognosis" [PMID:35344616]; and
- the presence of a congenital heart defect, the main cause of early death per GeneReviews [PMID:20301418].

Genotype-phenotype notes are weak. In Lima's cohort, cryptorchidism, broad hallux, broad thumbs, abnormal heart morphology, kidney abnormality, short neck and upslanted palpebral fissures were "more prevalent in patients with bi-allelic missense variants" than in loss-of-function carriers (7 per subgroup) [PMID:35344616]. Genital phenotype in males did not correlate with the gene involved in a mixed-gene cohort [PMID:33277809]. The Egyptian cohort (11 patients, 7 families) reported ROR2 variants G326A, D166H, S677F, R528Q and Y192D, and a possible founder effect, but no outcome data [PMID:26284319]. Rib fusion is not an obligate sign [PMID:35344616].
## 12. Treatment

No disease-modifying therapy for autosomal recessive Robinow syndrome (RRS; MONDO:0009999) was found in the reviewed sources. Management is symptomatic and multidisciplinary. GeneReviews summarises treatment of manifestations as: "Corrective surgery for limb and spine defects and for facial abnormalities; orthodontic treatment as needed; surgery for males with scrotal transposition as needed; hormone therapy as needed for the treatment of micropenis." [PMID:20301418]. Most outcome evidence below is from single case reports; where the gene is not stated, this is flagged.

### Pharmacotherapy
**hCG and testosterone for micropenis.** In 14 children with recessive Robinow syndrome (human clinical), "Four weeks of HCG therapy (2,500 IU/m2 IM twice weekly) in three boys with Robinow syndrome increased the penile length and testicular volume" [PMID:9826209]. The authors suggest "HCG and/or testosterone therapy during infancy may improve the severe micropenis in these patients." [PMID:9826209]. GeneReviews repeats this evidence (three boys with severe micropenis) and states "Hormone therapy should be monitored by a pediatric endocrinologist." [PMID:20301418]. Boys also had low basal testosterone and a low response to hCG stimulation [PMID:9826209] (see Section 10). The evidence is three treated boys; no long-term adult penile-length outcome or dose-finding data were found.

**Growth hormone.** In the recessive cohort, GH response to clonidine was adequate despite empty sella, and first-year growth velocity was markedly slow (13.1+/-2.1 cm/yr) with GV SDS low (-2.17+/-0.83) [PMID:9826209]; no GH therapy trial in ROR2-confirmed RRS was found. The only GH treatment outcome in the cards is a 13-year-old with growth hormone deficiency, congenital heart disease and craniofacial dysmorphia treated from age 4 at 0.7 U/kg/week, "increasing his height from the < 1st percentile to the 44th percentile" [PMID:36917807]. This is contrary evidence for applicability: "The genetic study identified an unreported variant of the WNT5A gene." [PMID:36917807], i.e. an autosomal dominant case, with the mother having the same phenotype; it cannot be extrapolated to ROR2-RRS. A case report cites growth hormone therapy as occasionally used, without data [PMID:29610615]. Final adult height in five adults with biallelic ROR2 variants was 128-145 cm (<3rd centile) [PMID:35344616].

**Pharmacogenomics.** No pharmacogenomic evidence was found; not available.

### Advanced therapeutics
No gene, cell, RNA, targeted or immunotherapy approach for RRS was found. As an experimental contrast only (mouse model, not ROR2, not recessive Robinow): in Fzd2 CRISPR alleles modelling FZD2-associated autosomal dominant Robinow syndrome, homozygotes showed cleft palate, shortened limbs and perinatal lethality, and "In utero treatment with IIIC3a (a DKK inhibitor) normalized the limb lengths in Fzd2D4 homozygotes." [PMID:36789910]. The authors say they "present evidence for a potential therapeutic intervention" [PMID:36789910]. Applicability to ROR2 loss of function is not demonstrated.

### Experimental trials
ClinicalTrials.gov: "query.cond=Robinow returned 0 studies." [URL:https://clinicaltrials.gov/api/v2/studies?query.cond=Robinow]. The ROR2 term query returned four studies, all oncology trials of ROR2-directed agents, none about Robinow syndrome [URL:https://clinicaltrials.gov/api/v2/studies?query.cond=Robinow]. GeneReviews likewise notes "There may not be clinical trials for this disorder." [PMID:20301418].

### Surgical management
**Spine and thorax.** GeneReviews lists severe scoliosis secondary to hemivertebrae and rib abnormalities among conditions that may need surgery [PMID:20301418], with surveillance until growth is complete. Scoliosis occurred in 69% of 22 ROR2 patients and progresses with age [PMID:35344616]. No spinal fusion outcome series was found.

**Cranial vault and hydrocephalus.** A 16-year-old with osteosclerotic Robinow syndrome (gene not stated) with refractory intracranial hypertension and calvarial thickening of 2.5 cm underwent endocranial burr contouring during decompressive craniectomy, giving "a 9% cranial vault expansion while preserving an overall normal head size"; there were no immediate complications and at >3 years she had reduced headaches and adequate shunt function [PMID:32757781]. In a newborn girl with a reported ROR2 variant (c.233C>T p.Thr78Met, zygosity not stated), hydrocephalus at 3 months was treated by ventriculoperitoneal shunting, and later pan-synostosis by posterior cranial vault distraction with foramen magnum decompression, which gained 15.4% (+196 cc) of intracranial space and improved tonsillar herniation [PMID:33595708].

**Facial, dental and orthodontic.** A 17-year-old Egyptian male (single case, gene not stated) had lip muscle repair (VY technique), closed rhinoplasty, and zygomatic augmentation using an autogenous chin bone block "to avoid tissue interaction or the possibility of body rejection" [PMID:29610615]; "There was a noticeable improvement in the facial features and profile appearance as well as the positive psychological impact" [PMID:29610615], with orthodontic treatment ongoing and further ear and digit surgery needed [PMID:29610615]. GeneReviews states "Orthodontic treatment is usually required." [PMID:20301418] and recommends dental evaluation every six months to one year [PMID:20301418]. In a 26-year-old with gingival hyperplasia, impacted teeth and caries (single case), periodontal surgery, oral hygiene and visits three times per year gave tissues with no hyperplasia at 9 months; asymptomatic impacted molars were left untreated [PMID:28955595]. GeneReviews also lists cleft lip/palate repair and syndactyly correction [PMID:20301418].

**Genital and urological.** In an adult cohort (human clinical, n=9-10, average age 19.9 years), penile transposition occurred in all 9 males examined, with buried penis in 7/9, hypospadias 5/8, testicular atrophy 5/9 and undescended testes 4/10 [PMID:33277809]. Authors' opinion: "intervention to provide the appearance of penile lengthening be postponed until puberty to allow for maximal natural phallic growth." [PMID:33277809]. Genital phenotype did not correlate with the gene involved [PMID:33277809]. Scrotal transposition downward improved the cosmetic appearance of a buried penis in one earlier report, though the crura insertion could not be detached [PMID:20301418]. Two 4-year-old boys had complex urinary tract malformations (horseshoe kidney, duplication, VUR, urethral diverticulum), and the authors conclude patients "require multidisciplinary care" [PMID:36283013] (genotype not stated).

**Cardiac.** Congenital heart defects (15%) are the major cause of early death [PMID:20301418], and preoperative cardiac evaluation is advised [PMID:20301418]. No cardiac surgical outcome data specific to RRS were found; one adult had mitral valve replacement at age 15 [PMID:25581697].

### Anaesthetic and airway considerations
GeneReviews advises preoperative radiologic assessment of vertebrae and ribs for "the risk for respiratory complications", preoperative cardiac evaluation, and "Awareness that endotracheal intubation may be difficult as a result of midface hypoplasia" [PMID:20301418]. Anaesthetic case reports concur: "there is a potential for airway problems related to the facial features, such as midface hypoplasia and micrognathia" [PMID:12950866]; a second report reviews perioperative workup [PMID:14535914]. An extremely preterm infant with a homozygous ROR2 missense variant required intubation in the NICU, described as difficult [PMID:34558814]. Obstetric: a woman with a homozygous ROR2 exon 6-7 deletion had a 20-week loss and two preterm caesareans; delivery mode should be individualised, as some patients with normal pelvic conjugates delivered vaginally [PMID:35909981].

### Supportive and rehabilitative care
Primary lung function is normal, but "changes in the chest wall and thoracic vertebrae may reduce cough effort and predispose to respiratory infections" [PMID:20301418]. A 26-year-old man with kyphoscoliosis, restrictive lung disease (FEV1 1.12 L (27%), FVC 1.53 L (32%)) and acute hypercapnic respiratory failure was "successfully treated with non-invasive mechanical ventilation" (BiPAP, 10 hours per day), with improved blood gases at 24 hours [PMID:25581697] (single case; gene not stated). Pilot questionnaire data in adult males showed 78% with diminished sexuality, sexual function and self-perception [PMID:33277809], and facial surgery had a reported positive psychological impact [PMID:29610615]; psychological support is therefore reasonable, though no intervention trial was found. Physiotherapy and rehabilitation: no evidence was found in the reviewed sources.

### Treatment strategy and surveillance
GeneReviews initial evaluation: endocrine consultation for micropenis, urology consultation for cryptorchidism or penoscrotal transposition, spine/rib radiographs, renal ultrasound and echocardiogram, plus "Surveillance for evidence of scoliosis until growth is completed" [PMID:20301418]. A case report cites a prognosis of "more than 80% of patients having normal intelligence" [PMID:29610615] (secondary citation, not derived from ROR2-specific data).

### Personalised approaches and suggested NCIT terms
No genotype-guided therapy exists; the Lima cohort found some features (cryptorchidism, heart, kidney anomalies) more prevalent in biallelic missense than loss-of-function patients [PMID:35344616], which might refine surveillance but has not been tested. Suggested NCIT intervention terms (labels only; codes not asserted): Hormone Therapy; Chorionic Gonadotropin; Testosterone; Orthodontic Therapy; Scoliosis Surgery; Noninvasive Ventilation; Genetic Counseling.
## 13. Prevention

### Primary prevention
No primary prevention measure (environmental, nutritional or pharmacological) that avoids autosomal recessive Robinow syndrome (RRS; MONDO:0009999) was found in the reviewed sources; not applicable. Consanguinity is a recognised context: a prenatally diagnosed case arose in a consanguineous couple [PMID:16757917], and five affected members of a consanguineous Pakistani kinship shared homozygous ROR2 c.1353_1360del p.(Met452Alafs*4) [PMID:34569147]. It is not required: a nonconsanguineous Turkish couple had an affected fetus (clinical diagnosis only) [PMID:11509854]. A case report of a woman with a homozygous ~9 kb ROR2 exon 6-7 deletion (three pregnancies) concludes that "genetic counseling and testing, preferably in the preconception period, is crucial" [PMID:35909981].

### Genetic counselling
GeneReviews states: "At conception, each sib of an affected individual has a 25% chance of being affected with Robinow syndrome" [PMID:20301418]. Each sib also has "a 50% chance of being a heterozygote (carrier) and usually asymptomatic" and a 25% chance of being unaffected and not a carrier [PMID:20301418]. The usually-asymptomatic qualifier is supported by the obstetric case, in which the partner was of normal stature and the children (obligate heterozygotes) showed no features suggestive of Robinow syndrome [PMID:35909981].

Carrier phenotype is variant-dependent and needs care in counselling. Heterozygous ROR2 truncating variants are the cause of the distinct autosomal dominant brachydactyly type B1 (BDB1, OMIM:113000): "Heterozygous mutations in the ROR2 gene is also associated with a distinct syndrome, the autosomal dominant brachydactyly type B1" [PMID:32172608] (contrast condition). Specifically, in a family homozygous for p.(Arg441Thrfs*16), heterozygous members have brachydactyly type B1 [PMID:34569147]. A homozygous BDB1-type 5-bp deletion proximal to the TK domain gave a child with vertebral anomalies, brachymelia and VSD, "reminiscent of Robinow syndrome" [PMID:10986040]. Carrier findings thus depend on the allele; the cards do not quantify this by variant. A separate heterozygous scenario is a large 9q22 deletion including ROR2 (5.3 Mb, 30 other genes, not PTCH1): the deletion was de novo in the father, and "The phenotype and penetrance are variable and the deletion found in the cognitively normal normal father poses a challenge in genetic counseling." [PMID:21693067]. In one fetus, c.1366dup p.(Leu456Profs*3) was "apparently de novo" and c.1324C>T p.(Arg442*) maternal [PMID:38504427]; the cards give no quantified recurrence risk for such cases. Recessive NXN-related disease is not phenotypically distinguishable from dominant forms by HPO clustering [PMID:35047859], so molecular confirmation should precede counselling.

### Carrier testing and cascade screening
"Carrier testing for at-risk family members, prenatal diagnosis for pregnancies at increased risk, and preimplantation genetic testing are possible" once the family's ROR2 pathogenic variants are identified [PMID:20301418]. An exon 6-7 deletion in two sib pairs "could not be detected by sequencing" [PMID:18831060], so family variant identification should include deletion analysis. Among three Indian families with homozygous ROR2 variants (p.C182Y, p.G76D, p.C223Y), the molecular basis "served to provide accurate counseling and prenatal diagnosis to the families" [PMID:24932600]. No population carrier-screening programme for ROR2 was found.

### Secondary prevention: prenatal detection
**Ultrasound.** Prenatal ultrasound findings in reported pregnancies include shortened extremities and increased nuchal translucency at 12+4 weeks [PMID:11509854], reduced humerus and femur length at 33 weeks [PMID:16757917], and macrocephaly, brachycephaly, lower thoracic hemivertebrae, digital abnormalities and micropenis at 24+3/7 weeks [PMID:38504427]. A hypothesis article proposes 3D ultrasound can detect both forms, allowing "counseling for the consideration of terminating the pregnancy" [PMID:28680597]; this is a proposal, not validated detection data. No detection rates were found.

**Prenatal molecular diagnosis.** Prenatal diagnosis in an ongoing pregnancy in one Indian family showed "the fetus was confirmed to be unaffected." [PMID:24932600]. Trio exome sequencing on amniocytes found compound heterozygous pathogenic ROR2 variants after ultrasound abnormalities (termination and fetal autopsy followed) [PMID:38504427]. WES in a fetus with c.613C>T and c.904C>T is proposed as "a promising strategy for prenatal diagnosis of cases with ambiguous multiple deformities" [PMID:31617258]. An affected mother had one 20-week loss and two preterm caesareans at 36 weeks [PMID:35909981].

**Preimplantation genetic testing.** PGT is stated as possible once variants are known [PMID:20301418]; no reported PGT cycle for RRS was found in the reviewed sources.

### Tertiary prevention: surveillance to limit complications
Surveillance recommended by GeneReviews includes "Surveillance for evidence of scoliosis until growth is completed" and dental evaluation "every six months to one year" [PMID:20301418], with initial renal ultrasound, echocardiogram and endocrine and urology review [PMID:20301418]. Rationale: scoliosis in 69%, heart anomalies 18.18% and kidney anomalies 14.28% in a 22-patient cohort [PMID:35344616]; congenital heart defects are "the major cause of early death" [PMID:20301418]. One adult with kyphoscoliosis presented with hypercapnic respiratory failure [PMID:25581697]. See Section 12 for perioperative planning.

### Other categories
Newborn screening: no programme including RRS was found; not available. Immunization, prophylactic drugs, and public health or environmental interventions: none identified; not applicable.
## 14. Other Species / Natural Disease

### Taxonomy and orthologous genes

No naturally occurring animal disease equivalent to autosomal recessive Robinow syndrome (RRS; [MONDO:0009999]; [OMIM:268310]) was found in the reviewed sources. The orthologues of human ROR2 ([HGNC:10257]; NCBI Gene 4920) are catalogued below from NCBI Gene (evidence type: database). Taxon IDs are those embedded in the OMIA identifiers or well-established (NCBITaxon:10090 mouse, 10116 rat, 7955 zebrafish, 8364 *Xenopus tropicalis*, 8355 *Xenopus laevis*, 9031 chicken, 9615 dog, 9913 cattle).

| Species | Gene | NCBI Gene ID | Notes | Source |
|---|---|---|---|---|
| Mouse | Ror2 | 26564 | alias Ntrkr2; MGI:1347521 | [NCBI Gene:26564]; [MGI:1347521] |
| Rat | Ror2 | 306782 | | [NCBI Gene:306782] |
| Zebrafish | ror2 | 561183 | chromosome 10; second record 692066 is unplaced; ZFIN:ZDB-GENE-060427-5 | [NCBI Gene:561183]; [ZFIN:ZDB-GENE-060427-5]; [NCBI Gene:692066] |
| *X. tropicalis* | ror2 | 548551 | chromosome 1; alias Xror2 | [NCBI Gene:548551] |
| *X. laevis* | ror2.L | 398399 | L homeolog | [NCBI Gene:398399] |
| Chicken | ROR2 | 769516 | recorded on chromosome Z | [NCBI Gene:769516] |
| Dog | ROR2 | 484193 | | [NCBI Gene:484193] |

Pitfall flagged on the orthologue card: NCBI Gene 19883 is *Rora* (RAR-related orphan receptor alpha), not *Ror2*; its aliases list ROR1 and ROR2, which invites mis-mapping: "RAR-related orphan receptor alpha" [NCBI Gene:26564]. The mouse protein is UniProt Q9Z138 [MGI:1347521].

### Breeds

No breed-specific information is applicable for RRS; none of the reviewed cards describes a breed with an RRS-like phenotype.

### Naturally occurring disease (OMIA)

OMIA searches for robinow and for ROR2 each returned two phene records; "neither search returned an animal phene for autosomal recessive Robinow syndrome (OMIM:268310)." [OMIA:002223-9913]. The card notes this absence is limited to these simple searches. The related entries below are not the same disease and should not be mapped to MONDO:0009999 as equivalents.

| OMIA entry | Species | Gene | Relationship to RRS |
|---|---|---|---|
| Robinow syndrome, DVL1-related [OMIA:002654-9031] | Chicken (*Gallus gallus*) | DVL1 | Related to the dominant (DVL1) form, not ROR2 |
| Screw tail [OMIA:002186-9615] | Dog | DVL2 | Related only by shared Wnt/PCP pathway |
| Interdigital hyperplasia, predisposition to [OMIA:002223-9913] | Cattle (*Bos taurus*) | ROR2 (candidate) | Linked by OMIA to OMIM 268310 and gene 602337 |
| Short beak [OMIA:001308-8932] | Pigeon | ROR2 search hit | Listed only as a ROR2 search result; no details on the card |

The cattle record is the only animal entry tied to ROR2. OMIA links it to "602337 (gene) , 113000 (trait) , 268310 (trait)" [OMIA:002223-9913], but records it as "Single-gene trait/disorder: no Mode of inheritance: Multifactorial" [OMIA:002223-9913]. A GWAS "on 91 Holsteins, each genotyped with the BovineSNP50 BeadChip" mapped a QTL on BTA8 with a marker downstream of ROR2; a ROR2 missense variant ENSBTAP00000053765.2:p.Trp9Arg was associated with the disorder and "accounting for 32.2% of the variance in type" [OMIA:002223-9913]. This is a complex-trait association in a small cohort, not a monogenic recessive loss-of-function disease.

### Veterinary relevance and comparative pathology

No veterinary clinical relevance for RRS itself was found in the reviewed sources. Comparative pathology comes from engineered mouse, zebrafish, Xenopus and chick models, not natural disease (see Section 15). MGI lists "Human Disease Modeled: autosomal recessive Robinow syndrome" for mouse Ror2, and ZFIN links zebrafish ror2 to the same disease through its human orthologue [MGI:1347521]; [ZFIN:ZDB-GENE-060427-5].

### Evolutionary conservation

ROR2 orthologues exist in mammals, bird, amphibian and teleost (table above), and functional conservation is supported by Wnt5/Wnt11-Ror2 convergent-extension phenotypes in zebrafish and Xenopus (Section 15). ZFIN summarises zebrafish ror2 as acting "upstream of or within convergent extension involved in gastrulation" [ZFIN:ZDB-GENE-060427-5]. No formal conservation scores or phylogenetic analyses were found on the cards.

### Transmission and zoonotic potential

Not applicable: RRS is an inherited autosomal recessive developmental disorder, not an infectious disease.

## 15. Model Organisms

### Overview

Models of ROR2 loss of function exist in mouse, zebrafish, Xenopus and chick, plus cell lines. MGI lists mouse Ror2 with "Human Disease Modeled: autosomal recessive Robinow syndrome" and also "Human Disease Modeled: brachydactyly type B1", and reports "138 phenotypes" from 7 alleles and "3 with human ROR2 associations" [MGI:1347521]. For the BDB1 entry MGI states: "No similarity to the expected human disease phenotype was found." [MGI:1347521]. ZFIN records zebrafish ror2 (ZDB-GENE-060427-5) with RRS ("Robinow syndrome, autosomal recessive 1") and BDB1 associations via the human orthologue [ZFIN:ZDB-GENE-060427-5]. No allele or phenotype counts for ZFIN were on the card. Induced (chemical or environmental) models: no evidence was found in the reviewed sources.

### Mouse models

**Ror2 null.** In the DeChiara study, "disruption of mouse Ror2 leads to profound skeletal abnormalities, with essentially all endochondrally derived bones foreshortened or misshapen, albeit to differing degrees" [PMID:10700181]. Ror2 is expressed in chondrocytes of all cartilage anlagen and in proliferating growth-plate chondrocytes [PMID:10700181]. Takeuchi et al. reported that "Mice with a homozygous mutation in mRor2 died just after birth, exhibiting dwarfism, severe cyanosis, and short limbs and tails." and cardiac septal defects, mainly ventricular septal defect [PMID:10651906]; distal limbs showed "almost no calcification" [PMID:10651906].

**Ror1/Ror2 double mutants.** mRor1-deficient mice "have no apparent skeletal or cardiac abnormalities" [PMID:11713269] but die soon after birth of respiratory dysfunction; double mutants "show markedly enhanced skeletal abnormalities compared with mRor2 mutant mice" and additionally show sternal defect, pubic symphysis dysplasia and complete transposition of the great arteries [PMID:11713269].

**Ror2 W749X knock-in.** Raz et al. made a BDB-linked truncation knock-in (Ror2 W749FLAG). "In contrast to the human situation, mice heterozygous for Ror2(W749FLAG) are normal and do not develop brachydactyly, whereas homozygous mice exhibit features resembling RRS." [PMID:18353862]. Homozygotes lack the P2/P3 joint with absent Gdf5 at the interzone; this is absent in full knockouts, so the truncated protein retains some activity (a contrary finding versus simple null) [PMID:18353862]. Homozygotes survive to adulthood with altered body composition and reduced male fertility, unlike perinatally lethal knockouts [PMID:18353862]. Note the labelling discrepancy: Witte et al. call the same homozygous genotype a BDB1 model: "We used a mouse model for BDB1 (Ror2(W749X/W749X)) lacking middle phalanges" [PMID:20660756]. In that model ROR2 inhibits WNT/β-catenin signalling in distal limb mesenchyme, with reduced chondrogenic commitment of distal mesenchymal cells [PMID:20660756].

**RRS x BDB1 double heterozygotes.** Crosses of RRS and BDB1 mouse models gave double heterozygotes "that exhibited an intermediate phenotype." [PMID:19640924]. This supports a gradient model in which "the RRS versus the BDB1 phenotype is determined by the relative degree of protein retention/degradation and the amount of mutant protein reaching the plasma membrane." [PMID:19640924].

**Conditional knockouts.** In Prx1cre;Ror2 flox/flox mice, "we observed RS-like skeletal abnormities, including short stature and an arched skull" with inhibited chondrocyte differentiation and proliferation [PMID:37307827]. Osx-cre loss reduced osteoblast differentiation, and mutants had increased bone-marrow adipogenesis [PMID:37307827]. RNA-seq showed decreased BMP/TGF-β signalling and p-smad1/5/8, with disrupted growth-plate polarity; "Pharmacological treatment using FK506 partially rescued the skeletal dysplasia" [PMID:37307827]. This is experimental, not clinical, therapy.

**Wnt5a-Ror and PCP models.** Ror loss-of-function in mice gives "defects that mirror phenotypes observed in Wnt5a null mutant mice", including truncation of caudal axis, limbs and face, and identifies Dishevelled phosphorylation as a target [PMID:22343533]. In Vangl2 mutants, digit defects resemble BDB1 with loss of phalanges; "Halving the dosage of Wnt5a in Vangl2 mutants enhances the severity and penetrance of the digit defects and causes long bone defects reminiscent of RRS" [PMID:20962035]; halving Bmp4 partially suppresses phalanx loss [PMID:20962035].

**Contrast (dominant RS).** A mouse Fzd2 allele series models FZD2-associated autosomal dominant Robinow syndrome, not ROR2 RRS: homozygous deletion alleles showed cleft palate, shortened limbs and perinatal lethality, and in utero IIIC3a (DKK inhibitor) "normalized the limb lengths in Fzd2D4 homozygotes." [PMID:36789910]. Label as dominant-form evidence.

### Zebrafish, Xenopus, chick

Zebrafish ror2-/- mutants "have craniofacial skeletal defects, including disruptions of chondrocyte polarity."; ror1-/- mutants look wild type, but the double mutant is worse (partial redundancy), resembling wnt5b-/- [PMID:37039156]. Rescue required the proline-rich domain, "but not its kinase domain" [PMID:37039156]. Dominant-negative ror2-TM mRNA caused convergence and extension defects and incompletely separated eyes, synergised with a wnt11 morpholino, and Ror2 physically interacts with Wnt11 [PMID:24928507]. In Xenopus, "depletion of Wnt5a or Ror2 which are also expressed in the otocyst phenocopies the PAPC morphant phenotype" (otic placode invagination) [PMID:21663658]. In chick, overexpression of truncating BDB and RS Ror2 mutants in the limb caused "a severe block of chondrocyte differentiation" [PMID:17061261].

### Cell-line models

In HeLa cells, two novel Robinow missense variants in the frizzled-like CRD were retained in the ER: "We establish the retention of the mutated proteins in the endoplasmic reticulum of HeLa cells and therefore failure to reach the plasma membrane." [PMID:17665217]. In stably transfected lines, "RRS mutant proteins were less abundant and retained intracellularly, although BDB1 mutants were stable and predominantly located at the cell membrane." [PMID:19640924]; p.R441X (c.1324C>T) was intermediate [PMID:19640924]. Structural/functional work shows "Robinow mutations in the CRD and the adjacent Kr impair ROR2 secretion and function." [PMID:38780011].

### Summary table

| Model | Genotype | Phenotype recapitulation | Limitations | Evidence |
|---|---|---|---|---|
| Ror2 null mouse | homozygous knockout | Foreshortened endochondral bones, short limbs/tails, VSD; neonatal death | Perinatal lethality; null, not the human missense/truncation spectrum | [PMID:10700181]; [PMID:10651906] |
| Ror1/Ror2 double mutant | double knockout | Enhanced skeletal defects, sternal defect, transposition of great arteries | Ror1 is not an RRS gene; phenotype exceeds RRS | [PMID:11713269] |
| Ror2 W749X/W749FLAG knock-in | homozygous | RRS-like features; survives; altered body composition, reduced male fertility | Heterozygotes normal (human BDB1 dominant); same genotype labelled BDB1 elsewhere | [PMID:18353862]; [PMID:20660756] |
| RRS x BDB1 | double heterozygous | Intermediate phenotype | Gradient model only | [PMID:19640924] |
| Prx1cre / Osx-cre Ror2 cKO | conditional flox/flox | RS-like short stature, arched skull; FK506 partial rescue | Tissue-restricted; rescue experimental | [PMID:37307827] |
| Wnt5a-Ror LOF | Ror loss | Mirrors Wnt5a null | Pathway-level model | [PMID:22343533] |
| Vangl2 x Wnt5a(+/-) | compound | BDB1-like digits; RRS-like long bone defects | Not a ROR2 allele | [PMID:20962035] |
| Zebrafish ror2-/-, ror1/2 | mutants | Craniofacial defects, chondrocyte polarity | Craniofacial only | [PMID:37039156] |
| Zebrafish ror2-TM / wnt11 MO | injection | Convergence-extension defects | Dominant-negative overexpression | [PMID:24928507] |
| Xenopus morpholinos | ror2 / wnt5a / PAPC | Otic invagination defects | Not skeletal | [PMID:21663658] |
| Chick overexpression | BDB/RS mutants | Block of chondrocyte differentiation | Overexpression | [PMID:17061261] |
| HeLa / stable lines | RRS missense/truncations | ER retention, reduced abundance | Overexpression in non-target cells | [PMID:17665217]; [PMID:19640924] |

### Research applications

These models are used to test WNT5A-ROR2 noncanonical/PCP signalling, genotype-phenotype gradients between RRS and BDB1, and candidate rescue (FK506) [PMID:37307827]. No MGI/ZFIN allele-level counts beyond those above, and no gene-targeted therapy trials in an RRS-specific model, were found in the reviewed sources.



## Open Questions

These gaps were reported by the section writers or remained uncovered by retrieval:

- **Epidemiology:** No population-based prevalence or incidence study exists. Orphanet figures are estimates. No published carrier frequency exists; the gnomAD figure in Section 9 is a retriever's own aggregation of predicted loss-of-function alleles and includes variants unlikely to be pathogenic. Founder alleles in Turkey and Oman have not been defined at nucleotide level in the reviewed sources.
- **Natural history:** No survival, life-expectancy or mortality-rate data exist. There are no longitudinal growth curves, no fertility data, and no validated quality-of-life instruments applied to RRS specifically. Psychosocial and neurocognitive studies pool recessive and dominant cases, with an RRS subgroup of n=3.
- **Genotype–phenotype:** Sources conflict. GeneReviews reports no correlation, while Lima 2022 (n=7 per group) found more cardiac, renal and cryptorchidism findings with missense variants. Several case reports do not state genotype or zygosity.
- **Nosology:** MONDO lists a separate RRS2 term (OMIM:618529) whose causal gene is not stated in the reviewed sources. The recessive *NXN*-related Robinow syndrome is a related entity, and its place relative to MONDO:0009999 needs curation.
- **Mechanism:** The following have not been shown in human tissue: the cellular basis of vertebral segmentation defects and genital hypoplasia; JNK involvement in RRS; NMD of RRS truncations in patient cells. Sources disagree on whether ROR2 kinase activity or its proline-rich domain is required. The Ror2 W749X homozygous mouse is labelled RRS-like by one group and a BDB1 model by another. No transcriptomic, proteomic, metabolomic, single-cell or epigenomic data from patients exist; the only omics study is mouse bulk RNA-seq.
- **Diagnostics:** No formal diagnostic criteria exist. The yield of exome or genome sequencing and the sensitivity of prenatal ultrasound are not quantified. The content of GTR panels was not retrieved.
- **Treatment:** Growth hormone has not been evaluated in biallelic *ROR2* patients; the only report concerns a *WNT5A* case. There are no outcome series for spinal, cardiac or genital surgery, no data on rehabilitation, and no clinical trials. Experimental pathway modulation (a Dkk inhibitor in *Fzd2* mice; FK506 in conditional *Ror2* mice) has not been tested in humans.
- **Other species:** No naturally occurring recessive Robinow-like disease is recorded in OMIA. The cattle interdigital hyperplasia association with ROR2 p.Trp9Arg is multifactorial and has not been replicated.
- **Retrieval limits:** The full OMIM entries and the OMIM clinical synopsis could not be fetched; OMIM content rests on a search excerpt and database cross-references. Several sources are abstract-only.

## References

- PMID:10651906 Takeuchi et al. 2000. Mouse Ror2 receptor tyrosine kinase is required for the heart development and limb formation. https://pubmed.ncbi.nlm.nih.gov/10651906/ evidence: citations/takeuchi-2000-mouse-ror2-heart-limb.md
- PMID:10700181 DeChiara et al. 2000. Ror2, encoding a receptor-like tyrosine kinase, is required for cartilage and growth plate development. https://pubmed.ncbi.nlm.nih.gov/10700181/ evidence: citations/dechiara-2000-ror2-cartilage-growth-plate.md
- PMID:10700182 Oldridge et al. 2000. Dominant mutations in ROR2, encoding an orphan receptor tyrosine kinase, cause brachydactyly type B. https://pubmed.ncbi.nlm.nih.gov/10700182/ evidence: citations/oldridge-2000-ror2-dominant-bdb.md
- PMID:10932186 Afzal et al. 2000. Recessive Robinow syndrome, allelic to dominant brachydactyly type B, is caused by mutation of ROR2. https://pubmed.ncbi.nlm.nih.gov/10932186/ evidence: citations/afzal-2000-ror2-recessive-robinow.md
- PMID:10932187 van Bokhoven et al. 2000. Mutation of the gene encoding the ROR2 tyrosine kinase causes autosomal recessive Robinow syndrome. https://pubmed.ncbi.nlm.nih.gov/10932187/ evidence: citations/vanbokhoven-2000-ror2-recessive-robinow.md
- PMID:10986040 Schwabe et al. 2000. Distinct mutations in the receptor tyrosine kinase gene ROR2 cause brachydactyly type B. https://pubmed.ncbi.nlm.nih.gov/10986040/ evidence: citations/schwabe-2000-ror2-distinct-bdb.md
- PMID:11509854 Percin EF et al. 2001. First-trimester diagnosis of Robinow syndrome. https://pubmed.ncbi.nlm.nih.gov/11509854/ evidence: citations/percin-2001-first-trimester-robinow.md
- PMID:11713269 Nomi et al. 2001. Loss of mRor1 enhances the heart and skeletal abnormalities in mRor2-deficient mice: redundant and pleiotropic functions of mRor1 and mRor2 receptor tyrosine kinases. https://pubmed.ncbi.nlm.nih.gov/11713269/ evidence: citations/nomi-2001-mror1-loss-enhances-mror2.md
- PMID:12011143 Patton et al. 2002. Robinow syndrome. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=12011143&rettype=abstract&retmode=text evidence: citations/patton-2002-robinow-syndrome-review.md
- PMID:12548386 Olivieri et al. 2003. Interstitial deletion of chromosome 9, int del(9)(9q22.31-q31.2), including the genes causing multiple basal cell nevus syndrome and Robinow/brachydactyly 1 syndrome. https://pubmed.ncbi.nlm.nih.gov/12548386/ evidence: citations/olivieri-2003-interstitial-deletion-9q22-31-q31.md
- PMID:12815588 Afzal et al. 2003. One gene, two phenotypes: ROR2 mutations in autosomal recessive Robinow syndrome and autosomal dominant brachydactyly type B. https://pubmed.ncbi.nlm.nih.gov/12815588/ evidence: citations/afzal-2003-one-gene-two-phenotypes.md
- PMID:12950866 Sleesman et al. 2003. Anaesthetic implications of the child with Robinow syndrome. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=12950866&rettype=xml&retmode=xml evidence: citations/sleesman-2003-anaesthetic-child-robinow.md
- PMID:14535914 Lirk et al. 2003. Anaesthetic implications of Robinow syndrome. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=14535914&rettype=xml&retmode=xml evidence: citations/lirk-2003-anaesthetic-implications-robinow.md
- PMID:15952209 Tufan et al. 2005. Clinical and molecular characterization of two adults with autosomal recessive Robinow syndrome. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=15952209&rettype=abstract&retmode=text evidence: citations/tufan-2005-two-adults-arrs.md
- PMID:16757917 Guven MA et al. 2006. Prenatal and postnatal findings in a case with the autosomal recessive type of Robinow syndrome. https://pubmed.ncbi.nlm.nih.gov/16757917/ evidence: citations/guven-2006-prenatal-postnatal-recessive.md
- PMID:17061261 Stricker S et al. 2006. Cloning and expression pattern of chicken Ror2 and functional characterization of truncating mutations in Brachydactyly type B and Robinow syndrome. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17061261&rettype=abstract&retmode=text evidence: citations/stricker-2006-chicken-ror2-truncating.md
- PMID:17256787 Mazzeu et al. 2007. Clinical characterization of autosomal dominant and recessive variants of Robinow syndrome. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17256787&rettype=abstract&retmode=text evidence: citations/mazzeu-2007-clinical-characterization-dominant-recessive.md
- PMID:17632781 Nowakowska et al. 2007. A girl with deletion 9q22.1-q22.32 including the PTCH and ROR2 genes identified by genome-wide array-CGH. https://pubmed.ncbi.nlm.nih.gov/17632781/ evidence: citations/nowakowska-2007-girl-9q22-deletion-ptch-ror2.md
- PMID:17665217 Ali BR et al. 2007. Novel Robinow syndrome causing mutations in the proximal region of the frizzled-like domain of ROR2 are retained in the endoplasmic reticulum. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17665217&rettype=abstract&retmode=text evidence: citations/ali-2007-novel-robinow-ror2.md
- PMID:18353862 Raz R et al. 2008. The mutation ROR2W749X, linked to human BDB, is a recessive mutation in the mouse, causing brachydactyly, mediating patterning of joints and modeling recessive Robinow syndrome. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=18353862&rettype=abstract&retmode=text evidence: citations/raz-2008-ror2w749x-recessive-mouse.md
- PMID:18365018 Akbarzadeh S et al. 2008. The deleted in brachydactyly B domain of ROR2 is required for receptor activation by recruitment of Src. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=18365018&rettype=abstract&retmode=text evidence: citations/akbarzadeh-2008-deleted-brachydactyly-b.md
- PMID:18831060 Brunetti-Pierri et al. 2008. Robinow syndrome: phenotypic variability in a family with a novel intragenic ROR2 mutation. https://pubmed.ncbi.nlm.nih.gov/18831060/ evidence: citations/brunetti-pierri-2008-ror2-family-variability.md
- PMID:19236432 Ben-Shachar S et al. 2009. Dominant versus recessive traits conveyed by allelic mutations - to what extent is nonsense-mediated decay involved?. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=19236432&rettype=abstract&retmode=text evidence: citations/ben-shachar-2009-dominant-recessive-nmd.md
- PMID:19640924 Schwarzer W et al. 2009. A gradient of ROR2 protein stability and membrane localization confers brachydactyly type B or Robinow syndrome phenotypes. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=19640924&rettype=abstract&retmode=text evidence: citations/schwarzer-2009-gradient-ror2-stability.md
- PMID:19640924 Schwarzer et al. 2009. A gradient of ROR2 protein stability and membrane localization confers brachydactyly type B or Robinow syndrome phenotypes. https://pubmed.ncbi.nlm.nih.gov/19640924/ evidence: citations/schwarzer-2009-ror2-stability-gradient.md
- PMID:20185829 Wright et al. 2010. Identification of Ror2 as a hypoxia-inducible factor target in von Hippel-Lindau-associated renal cell carcinoma. https://pubmed.ncbi.nlm.nih.gov/20185829/ evidence: citations/wright-2010-ror2-hif-target-vhl-renal.md
- PMID:20301418 Bacino CA et al. (GeneReviews) 1993. ROR2-Related Robinow Syndrome. https://pubmed.ncbi.nlm.nih.gov/20301418/ evidence: citations/bacino-1993-ror2-related-robinow.md
- PMID:20301418 Bacino CA et al. 1993. ROR2-Related Robinow Syndrome (GeneReviews, full page as retrieved). https://www.ncbi.nlm.nih.gov/books/NBK1240/ evidence: citations/bacino-1993-ror2-robinow-management.md
- PMID:20660756 Witte et al. 2010. Receptor tyrosine kinase-like orphan receptor 2 (ROR2) and Indian hedgehog regulate digit outgrowth mediated by the phalanx-forming region. https://pubmed.ncbi.nlm.nih.gov/20660756/ evidence: citations/witte-2010-ror2-indian-hedgehog-digit.md
- PMID:20962035 Wang B et al. 2011. Disruption of PCP signaling causes limb morphogenesis and skeletal defects and may underlie Robinow syndrome and brachydactyly type B. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=20962035&rettype=abstract&retmode=text evidence: citations/wang-2011-disruption-pcp-signaling.md
- PMID:21663658 Jung et al. 2011. PAPC and the Wnt5a/Ror2 pathway control the invagination of the otic placode in Xenopus. https://pubmed.ncbi.nlm.nih.gov/21663658/ evidence: citations/jung-2011-papc-wnt5a-ror2-otic-xenopus.md
- PMID:21693067 Siggberg et al. 2011. 9q22 Deletion--first familial case. https://pubmed.ncbi.nlm.nih.gov/21693067/ evidence: citations/siggberg-2011-9q22-deletion-first-familial.md
- PMID:22343533 Ho et al. 2012. Wnt5a-Ror-Dishevelled signaling constitutes a core developmental pathway that controls tissue morphogenesis. https://pubmed.ncbi.nlm.nih.gov/22343533/ evidence: citations/ho-2012-wnt5a-ror-dishevelled-morphogenesis.md
- PMID:24151023 Castro S et al. 2014. Prenatal diagnosis of Robinow syndrome: a case report. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24151023&rettype=abstract&retmode=text evidence: citations/castro-2014-prenatal-diagnosis-robinow.md
- PMID:24158497 Li et al. 2014. Epigenetic identification of receptor tyrosine kinase-like orphan receptor 2 as a functional tumor suppressor inhibiting β-catenin and AKT signaling but frequently methylated in common carcinomas. https://pubmed.ncbi.nlm.nih.gov/24158497/ evidence: citations/li-2014-ror2-epigenetic-tumor-suppressor.md
- PMID:24928507 Bai et al. 2014. Ror2 receptor mediates Wnt11 ligand signaling and affects convergence and extension movements in zebrafish. https://pubmed.ncbi.nlm.nih.gov/24928507/ evidence: citations/bai-2014-ror2-wnt11-zebrafish.md
- PMID:24932600 Tamhankar PM et al. 2014. Identification of novel ROR2 gene mutations in Indian children with Robinow syndrome. https://pubmed.ncbi.nlm.nih.gov/24932600/ evidence: citations/tamhankar-2014-novel-ror2-indian.md
- PMID:25577943 Roifman M et al. (GeneReviews) 2015. Autosomal Dominant Robinow Syndrome. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=25577943&rettype=abstract&retmode=text evidence: citations/roifman-2015-autosomal-dominant-robinow.md
- PMID:25581697 Ciftci F et al. 2014. Respiratory failure in Robinow syndrome was treated with non-invasive mechanical ventilation for the first time (Turkish-language journal letter, Tuberk Toraks 2014;62(4):319-321; English text retrieved). http://www.tuberktoraks.org/managete/fu_folder/2014-04/html/2014-62-04-319-321.htm evidence: citations/ciftci-2014-respiratory-failure-niv-robinow.md
- PMID:26284319 Aglan et al. 2015. Clinical and molecular characterization of seven Egyptian families with autosomal recessive robinow syndrome: Identification of four novel ROR2 gene mutations. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=26284319&rettype=abstract&retmode=text evidence: citations/aglan-2015-egyptian-arrs.md
- PMID:27440078 Ma et al. 2016. ROR2 is epigenetically inactivated in the early stages of colorectal neoplasia and is associated with proliferation and migration. https://pubmed.ncbi.nlm.nih.gov/27440078/ evidence: citations/ma-2016-ror2-epigenetically-inactivated-colorectal.md
- PMID:28680597 Jeppesen BF et al. 2017. Prenatal diagnosis of autosomal recessive Robinow syndrome using 3D ultrasound. https://pubmed.ncbi.nlm.nih.gov/28680597/ evidence: citations/jeppesen-2017-prenatal-3d-ultrasound.md
- PMID:28955595 Basman et al. 2017. Dental management and orofacial manifestations of a patient with Robinow Syndrome. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5573473&rettype=xml evidence: citations/basman-2017-dental-management-robinow.md
- PMID:29276006 White et al. 2018. WNT Signaling Perturbations Underlie the Genetic Heterogeneity of Robinow Syndrome. https://pubmed.ncbi.nlm.nih.gov/29276006/ evidence: citations/white-2018-wnt-signaling-perturbations-robinow.md
- PMID:29610615 Mossaad et al. 2018. Surgical Management of Facial Features of Robinow Syndrome: A Case Report. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5874380&rettype=xml evidence: citations/mossaad-2018-surgical-facial-robinow.md
- PMID:31617258 Yang K et al. 2020. Whole-exome sequencing identified compound heterozygous variants in ROR2 gene in a fetus with Robinow syndrome. https://pubmed.ncbi.nlm.nih.gov/31617258/ evidence: citations/yang-2020-wes-compound-ror2-fetus.md
- PMID:32172608 Kaissi AA et al. 2020. Tomographic Study of the Malformation Complex in Correlation With the Genotype in Patients With Robinow Syndrome: Review Article. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=32172608&rettype=abstract&retmode=text ; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7074505&retmode=xml evidence: citations/kaissi-2020-tomographic-malformation-complex.md
- PMID:32195677 Kirat E 2020. Autosomal recessive Robinow syndrome with novel ROR2 variants: distinct cases exhibiting the clinical variability. https://pubmed.ncbi.nlm.nih.gov/32195677/ evidence: citations/kirat-2020-ar-robinow-novel-ror2.md
- PMID:32757781 Herman et al. 2021. Decompressive Cranial Vault Remodeling in Osteosclerotic Robinow Syndrome. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=32757781&rettype=xml&retmode=xml evidence: citations/herman-2021-cranial-vault-osteosclerotic-robinow.md
- PMID:32888393 Shayota BJ 2020. Characterization of the Robinow syndrome skeletal phenotype, bone micro-architecture, and genotype-phenotype correlations with the osteosclerotic form. https://pubmed.ncbi.nlm.nih.gov/32888393/ evidence: citations/shayota-2020-robinow-skeletal-osteosclerotic.md
- PMID:32954672 Schwartz et al. 2021. Neurocognitive, adaptive, and psychosocial functioning in individuals with Robinow syndrome. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMC13619162&retmode=xml evidence: citations/schwartz-2021-neurocognitive-robinow.md
- PMID:32974972 Abu-Ghname A 2021. Extremity anomalies associated with Robinow syndrome. https://pubmed.ncbi.nlm.nih.gov/32974972/ evidence: citations/abu-ghname-2021-extremity-anomalies-robinow.md
- PMID:33048444 Zhang et al. 2021. Novel pathogenic genomic variants leading to autosomal dominant and recessive Robinow syndrome. https://pubmed.ncbi.nlm.nih.gov/33048444/ evidence: citations/zhang-2021-novel-pathogenic-genomic-variants-robinow.md
- PMID:33237614 Conlon et al. 2021. Craniofacial phenotypes associated with Robinow syndrome. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=33237614&rettype=abstract&retmode=text evidence: citations/conlon-2021-craniofacial-phenotypes-robinow.md
- PMID:33277809 Gerber et al. 2021. Robinow syndrome: Genital analysis, genetic heterogeneity, and associated psychological impact. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=33277809&rettype=xml&retmode=xml evidence: citations/gerber-2021-robinow-genital-psychological.md
- PMID:33496066 Rai et al. 2021. Clinical and molecular characterization of four patients with Robinow syndrome from different families. https://pubmed.ncbi.nlm.nih.gov/33496066/ evidence: citations/rai-2021-four-patients-robinow.md
- PMID:33595708 Sakamoto K 2021. Robinow syndrome in a newborn presenting with hydrocephalus and craniosynostosis. https://pubmed.ncbi.nlm.nih.gov/33595708/ evidence: citations/sakamoto-2021-robinow-hydrocephalus-craniosynostosis.md
- PMID:34558814 McDermott H 2022. Robinow syndrome in an extremely preterm infant: Novel homozygous ROR2 variant detected by rapid exome sequencing. https://pubmed.ncbi.nlm.nih.gov/34558814/ evidence: citations/mcdermott-2022-robinow-extremely-preterm-ror2.md
- PMID:34569147 Malik et al. 2022. A homozygous ROR2 variant in a family with atypical Robinow syndrome and tetramelic transverse deficiency of autopods. https://pubmed.ncbi.nlm.nih.gov/34569147/ evidence: citations/malik-2022-homozygous-ror2-pakistani.md
- PMID:35047859 Zhang et al. 2022. Novel pathogenic variants and quantitative phenotypic analyses of Robinow syndrome: WNT signaling perturbation and phenotypic variability. https://pubmed.ncbi.nlm.nih.gov/35047859/ evidence: citations/zhang-2022-novel-pathogenic-variants-robinow.md
- PMID:35344616 Lima et al. 2022. Phenotypic and mutational spectrum of ROR2-related Robinow syndrome. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMC9177636&rettype=xml evidence: citations/lima-2022-ror2-robinow-spectrum-fulltext.md
- PMID:35344616 Lima et al. 2022. Phenotypic and mutational spectrum of ROR2-related Robinow syndrome. https://pmc.ncbi.nlm.nih.gov/articles/PMC9177636/ evidence: citations/lima-2022-ror2-robinow-spectrum.md
- PMID:35818921 Demirkan H 2022. A very rare syndrome and its rare urological complication: Incomplet bladder duplication in Robinow syndrome. https://pubmed.ncbi.nlm.nih.gov/35818921/ evidence: citations/demirkan-2022-bladder-duplication-robinow.md
- PMID:35909981 Zhang Y 2022. Obstetrical Challenges in Robinow Syndrome. https://pmc.ncbi.nlm.nih.gov/articles/PMC9337944/ evidence: citations/zhang-2022-obstetrical-challenges-robinow.md
- PMID:36283013 Wabik AM 2022. Nephrological and urological symptoms in patients with Robinow syndrome - a report of two cases. https://pubmed.ncbi.nlm.nih.gov/36283013/ evidence: citations/wabik-2022-nephrological-urological-robinow.md
- PMID:36789910 Liegel et al. 2023. Successful therapeutic intervention in new mouse models of frizzled 2-associated congenital malformations. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=36789910&rettype=xml&retmode=xml evidence: citations/liegel-2023-fzd2-mouse-therapeutic-intervention.md
- PMID:36917807 Goitia-Cárdenas et al. 2023. Robinow syndrome and its response to growth hormone treatment: a case report and review of the literature. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=36917807&rettype=xml&retmode=xml evidence: citations/goitia-cardenas-2023-robinow-growth-hormone.md
- PMID:37039156 Dranow DB et al. 2023. The non-canonical Wnt receptor Ror2 is required for cartilage cell polarity and morphogenesis of the craniofacial skeleton in zebrafish. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=37039156&rettype=abstract&retmode=text evidence: citations/dranow-2023-ror2-cartilage-polarity-zebrafish.md
- PMID:37307827 Yao Y et al. 2024. ROR2-Related Skeletal Dysplasia Reveals Disrupted Chondrocyte Polarity through Modulation of BMP/TGF-β Signaling. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=37307827&rettype=abstract&retmode=text evidence: citations/yao-2024-ror2-skeletal-dysplasia-chondrocyte.md
- PMID:38504427 Yang L et al. 2024. Prenatal diagnosis of ROR-2 related Robinow syndrome presenting with fetal ultrasound findings of mesomelia, vertebral, digital and genital abnormalities. https://pubmed.ncbi.nlm.nih.gov/38504427/ evidence: citations/yang-2024-prenatal-diagnosis-ror2.md
- PMID:38780011 Griffiths SC et al. 2024. Structure and function of the ROR2 cysteine-rich domain in vertebrate noncanonical WNT5A signaling. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=38780011&rettype=abstract&retmode=text evidence: citations/griffiths-2024-ror2-cysteine-rich-domain.md
- PMID:40268059 Alvarado-Ortiz et al. 2025. Non-canonical Wnt co-receptors ROR1/ROR2 are differentially regulated by hypoxia in colon cancer cells. https://pubmed.ncbi.nlm.nih.gov/40268059/ evidence: citations/alvarado-ortiz-2025-ror1-ror2-hypoxia-colon.md
- PMID:40766624 Zhang C et al. 2025. Pathogenic DVL frameshifting variants in Robinow syndrome disrupt WNT signaling and cellular dynamics. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=40766624&rettype=abstract&retmode=text evidence: citations/zhang-2025-dvl-frameshifting-robinow.md
- PMID:9826209 Soliman et al. 1998. Recessive Robinow syndrome: with emphasis on endocrine functions. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=9826209&rettype=xml&retmode=xml evidence: citations/soliman-1998-recessive-robinow-endocrine.md
- ClinVar NCBI ClinVar (National Center for Biotechnology Information) 2026. ClinVar records for ROR2 (NCBI Gene 4920): classification summary and example variants. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=ROR2[gene]&retmax=2000 evidence: citations/clinvar-2026-ror2-variant-records.md
- ENSEMBL:ENSG00000169071 gnomAD consortium 2024. gnomAD v4 ROR2 protein-truncating (HC LoF) variant allele counts. https://gnomad.broadinstitute.org/api (GraphQL gene(gene_symbol: ROR2) variants(dataset: gnomad_r4)) evidence: citations/gnomad-2024-ror2-lof-variants.md
- ENSEMBL:ENSG00000169071 HUGO Gene Nomenclature Committee (HGNC) 2026. HGNC gene record: ROR2 (ROR family WNT receptor 2), HGNC:10257. https://rest.genenames.org/fetch/symbol/ROR2 evidence: citations/hgnc-2026-ror2-gene-record.md
- HGNC:10257 NCBI Gene (National Center for Biotechnology Information) 2026. NCBI Gene record: ROR2 ROR family WNT receptor 2 [Homo sapiens] (Gene ID 4920). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=4920&retmode=text&rettype=gene_table evidence: citations/ncbi-gene-2026-ror2-human-4920.md
- HGNC:10257 UniProt Consortium 2026. UniProtKB/Swiss-Prot entry Q01974 (ROR2_HUMAN): Tyrosine-protein kinase transmembrane receptor ROR2. https://rest.uniprot.org/uniprotkb/Q01974.txt evidence: citations/uniprot-2026-q01974-ror2.md
- MGI:1347521 Mouse Genome Informatics (MGI) 2026. MGI Mouse Gene Detail: Ror2 (receptor tyrosine kinase-like orphan receptor 2), MGI:1347521. https://www.informatics.jax.org/marker/MGI:1347521 evidence: citations/mgi-2026-ror2-mouse-gene-detail.md
- MONDO:0009999 Human Phenotype Ontology consortium (HPO annotation project) 2026. Human Phenotype Ontology annotations for OMIM:268310 (Robinow syndrome, autosomal recessive): phenotype.hpoa rows and JAX annotation API. https://purl.obolibrary.org/obo/hp/hpoa/phenotype.hpoa ; https://ontology.jax.org/api/network/annotation/OMIM:268310 evidence: citations/hpo-2026-omim-268310-annotations.md
- MONDO:0009999 MONDO Consortium (EBI OLS4) n.d.. MONDO term records: MONDO:0009999 autosomal recessive Robinow syndrome, with MONDO:1060325 and MONDO:0032800 (EBI OLS4 API JSON). https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0009999 evidence: citations/mondo-nd-0009999-autosomal-recessive-robinow.md
- NCBI Gene:26564 NCBI Gene (National Center for Biotechnology Information) 2026. NCBI Gene esummary records for ROR2 orthologues: mouse Ror2 (26564), rat Ror2 (306782), zebrafish ror2 (561183, 692066), Xenopus tropicalis ror2 (548551), Xenopus laevis ror2.L (398399), chicken ROR2 (769516), dog ROR2 (484193). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=4920,19883,26564,306782,561183,692066,398399,548551,780120,769516,484193&retmode=json (subset: orthologue IDs; human 4920 and non-ROR2 IDs omitted) evidence: citations/ncbi-gene-2026-ror2-orthologues.md
- NCBI Gene:4920 NCBI Genetic Testing Registry (National Center for Biotechnology Information) 2026. NCBI Genetic Testing Registry: ROR2 gene and Autosomal recessive Robinow syndrome condition test records. https://ftp.ncbi.nlm.nih.gov/pub/GTR/data/test_condition_gene.txt evidence: citations/gtr-2026-ror2-test-condition-gene.md
- NCBI Gene:561183 Zebrafish Information Network (ZFIN) 2026. ZFIN Gene Detail: ror2 (zebrafish), ZDB-GENE-060427-5. https://zfin.org/ZDB-GENE-060427-5 evidence: citations/zfin-2026-ror2-zebrafish-gene.md
- OMIA:001308-8932 Nicholas FW 2026. OMIA search for Robinow and ROR2: animal phene records. https://omia.org/results/?query=robinow&search_type=simple&phene=on ; https://omia.org/results/?query=ROR2&search_type=simple&phene=on evidence: citations/omia-2026-robinow-ror2-phene-search.md
- OMIA:002223-9913 Nicholas FW 2026. OMIA:002223-9913 Interdigital hyperplasia, predisposition to, in Bos taurus (taurine cattle): ROR2 candidate. https://omia.org/OMIA002223/9913/ evidence: citations/omia-2026-ror2-bovine-interdigital-hyperplasia.md
- OMIM:268310 OMIM n.d.. OMIM #268310 ROBINOW SYNDROME, AUTOSOMAL RECESSIVE 1; RRS1 (search-result excerpt; omim.org not fetchable). https://omim.org/entry/268310 evidence: citations/omim-nd-268310-rrs1-excerpt.md
- OMIM:268310 Orphanet 2016. Orphanet ORPHA:1507 Autosomal recessive Robinow syndrome: classification and HPO phenotype frequencies (Orphadata API). https://api.orphadata.com/rd-phenotypes/orphacodes/1507 evidence: citations/orphanet-2016-1507-autosomal-recessive-robinow.md
- OMIM:268310 Orphanet n.d.. Orphanet ORPHA:1507 web excerpt with ICD-10, ICD-11, OMIM, UMLS and MeSH codes (search-result excerpt). https://orpha.net/consor/cgi-bin/OC_Exp.php?Expert=1507&lng=en evidence: citations/orphanet-nd-1507-icd-excerpt.md
- ORPHA:97360 Orphanet 2016. Orphanet ORPHA:97360 Robinow syndrome: classification, HPO phenotype frequencies and source PMIDs (Orphadata API). https://api.orphadata.com/rd-phenotypes/orphacodes/97360 evidence: citations/orphanet-2016-97360-robinow-api-record.md
- ORPHA:97360 Orphanet 2011. Orphanet: Robinow syndrome. https://www.orpha.net/en/disease/detail/97360 evidence: citations/orphanet-robinow-ror2-prevalence-page.md
- URL:https://clinicaltrials.gov/api/v2/studies?query.cond=Robinow U.S. National Library of Medicine (ClinicalTrials.gov) 2026. ClinicalTrials.gov API v2 query for Robinow syndrome and ROR2. https://clinicaltrials.gov/api/v2/studies?query.cond=Robinow evidence: citations/clinicaltrials-2026-robinow-query.md
- URL:https://orpha.net/consor/cgi-bin/OC_Exp.php?Expert=1507 Orphanet 2011. Orphanet: Autosomal recessive Robinow syndrome. https://orpha.net/consor/cgi-bin/OC_Exp.php?Expert=1507&lng=en evidence: citations/orphanet-autosomal-recessive-robinow-expert-page.md


## Artifacts

- [PLAN.md](Autosomal_Recessive_Robinow_Syndrome-deep-research-claude_managed_artifacts/PLAN.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 74 |
| Resolved | 74 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 141 |
| Quoted claims found in source | 117 |
| Quoted claims **not** found in source | 24 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 74 |
| On topic | 51 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:20301418` *(abstract only)*: "may reduce cough effort and predispose to respiratory infections"
  - Text part not found as substring: 'may reduce cough effort and predispose to respiratory infections' (note: only abstract available for PMID:20301418, full text may contain this excerpt)
- `PMID:20301418` *(abstract only)*: "Primary lung function is normal, but changes in the chest wall and thoracic vertebrae may reduce cough effort and predispose to respiratory infections"
  - closest text in source: "Skeletal abnormalities include short stature, mesomelic or acromesomelic limb shortening, hemivertebrae with fusion of thoracic vertebrae, and brachydactyly"
- `PMID:20301418` *(abstract only)*: "Surveillance for evidence of scoliosis until growth is completed"
  - Text part not found as substring: 'Surveillance for evidence of scoliosis until growth is completed' (note: only abstract available for PMID:20301418, full text may contain this excerpt)
- `PMID:32172608` *(abstract only)*: "massive spondylothoracic malsegmentation associated with rib fusions and bifid ribs seen adjacent to the malsegmented spine segments"
  - closest text in source: "In the autosomal recessive (AR) group, the main clinical presentations were intellectual, disability, poor schooling achievement, episodes of headache/migraine, and poor fine motor coordinative skills, in addition to massive restrictions of the spine biomechanics causing effectively the development of kyposcoliosis and frequent bouts of respiratory infections"
- `PMID:32172608` *(abstract only)*: "tomographic studies could replace the high cost of molecular and genetic tests in RS patients"
  - closest text in source: "We wish to stress that little information is available in the literature regarding the exact pathology of the cranial bones, axial, and appendicular malformations in correlation with the variable clinical presentations in patients with the 2 types of Robinow syndrome."
- `PMID:9826209` *(abstract only)*: "3,000 IU/m2/d intramuscularly [IM] for 3 days"
  - closest text in source: "3,000 IU/m2/d intramuscularly [IM] for 3 days"
- `PMID:32172608` *(abstract only)*: "a small phenotypic overlap"
  - Text part not found as substring: 'a small phenotypic overlap' (note: only abstract available for PMID:32172608, full text may contain this excerpt)
- `PMID:20301418` *(abstract only)*: "Congenital heart defects are the major cause of early death."
  - closest text in source: "MANAGEMENT: Treatment of manifestations: Corrective surgery for limb and spine defects and for facial abnormalities; orthodontic treatment as needed; surgery for males with scrotal transposition as needed; hormone therapy as needed for the treatment of micropenis"
- `PMID:20301418` *(abstract only)*: "Severe scoliosis secondary to hemivertebrae and rib abnormalities"
  - closest text in source: "Skeletal abnormalities include short stature, mesomelic or acromesomelic limb shortening, hemivertebrae with fusion of thoracic vertebrae, and brachydactyly"
- `PMID:20301418` *(abstract only)*: "Orthodontic treatment is usually required."
  - closest text in source: "MANAGEMENT: Treatment of manifestations: Corrective surgery for limb and spine defects and for facial abnormalities; orthodontic treatment as needed; surgery for males with scrotal transposition as needed; hormone therapy as needed for the treatment of micropenis"
- `PMID:20301418` *(abstract only)*: "Awareness that endotracheal intubation may be difficult as a result of midface hypoplasia"
  - closest text in source: "Craniofacial features include macrocephaly, broad prominent forehead, low-set ears, ocular hypertelorism, prominent eyes, midface hypoplasia, short upturned nose with depressed nasal bridge and flared nostrils, large and triangular mouth with exposed incisors and upper gums, gum hypertrophy, misaligned teeth, ankyloglossia, and micrognathia"
- `PMID:20301418` *(abstract only)*: "Hormone therapy should be monitored by a pediatric endocrinologist."
  - closest text in source: "MANAGEMENT: Treatment of manifestations: Corrective surgery for limb and spine defects and for facial abnormalities; orthodontic treatment as needed; surgery for males with scrotal transposition as needed; hormone therapy as needed for the treatment of micropenis"
- `PMID:20301418` *(abstract only)*: "There may not be clinical trials for this disorder."
  - closest text in source: "CLINICAL CHARACTERISTICS: ROR2-related Robinow syndrome is characterized by distinctive craniofacial features, skeletal abnormalities, and other anomalies"
- `PMID:29610615` *(abstract only)*: "to avoid tissue interaction or the possibility of body rejection"
  - Text part not found as substring: 'to avoid tissue interaction or the possibility of body rejection' (note: only abstract available for PMID:29610615, full text may contain this excerpt)
- `PMID:29610615` *(abstract only)*: "There was a noticeable improvement in the facial features and profile appearance as well as the positive psychological impact"
  - closest text in source: "CONCLUSION: Improvement of facial features and a good psychological impact on the patient and his family."
- `PMID:20301418` *(abstract only)*: "Orthodontic treatment is usually required."
  - closest text in source: "MANAGEMENT: Treatment of manifestations: Corrective surgery for limb and spine defects and for facial abnormalities; orthodontic treatment as needed; surgery for males with scrotal transposition as needed; hormone therapy as needed for the treatment of micropenis"
- `PMID:20301418` *(abstract only)*: "Awareness that endotracheal intubation may be difficult as a result of midface hypoplasia"
  - closest text in source: "Craniofacial features include macrocephaly, broad prominent forehead, low-set ears, ocular hypertelorism, prominent eyes, midface hypoplasia, short upturned nose with depressed nasal bridge and flared nostrils, large and triangular mouth with exposed incisors and upper gums, gum hypertrophy, misaligned teeth, ankyloglossia, and micrognathia"
- `PMID:20301418` *(abstract only)*: "changes in the chest wall and thoracic vertebrae may reduce cough effort and predispose to respiratory infections"
  - closest text in source: "Skeletal abnormalities include short stature, mesomelic or acromesomelic limb shortening, hemivertebrae with fusion of thoracic vertebrae, and brachydactyly"
- `PMID:20301418` *(abstract only)*: "Surveillance for evidence of scoliosis until growth is completed"
  - Text part not found as substring: 'Surveillance for evidence of scoliosis until growth is completed' (note: only abstract available for PMID:20301418, full text may contain this excerpt)
- `PMID:29610615` *(abstract only)*: "more than 80% of patients having normal intelligence"
  - Text part not found as substring: 'more than 80% of patients having normal intelligence' (note: only abstract available for PMID:29610615, full text may contain this excerpt)
- `PMID:35909981` *(abstract only)*: "genetic counseling and testing, preferably in the preconception period, is crucial"
  - Text part not found as substring: 'genetic counseling and testing, preferably in the preconception period, is crucial' (note: only abstract available for PMID:35909981, full text may contain this excerpt)
- `PMID:32172608` *(abstract only)*: "Heterozygous mutations in the ROR2 gene is also associated with a distinct syndrome, the autosomal dominant brachydactyly type B1"
  - closest text in source: "Seven children with Robinow syndrome were enrolled in this study (autosomal recessive caused by homozygous mutations in the ROR2 gene on chromosome 9q22, and the autosomal dominant caused by heterozygous mutation in the WNT5A gene on chromosome 3p14)"
- `PMID:20301418` *(abstract only)*: "every six months to one year"
  - Text part not found as substring: 'every six months to one year' (note: only abstract available for PMID:20301418, full text may contain this excerpt)
- `PMID:20301418` *(abstract only)*: "the major cause of early death"
  - closest text in source: "The disorder is recognizable at birth or in early childhood"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:25581697`: "was successfully treated with non-invasive mechanical ventilation"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 100 |
| Resolved | 77 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 23 |
| Terms whose name was checked | 2 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0032800` (2 mentions) - the report calls it "EBI OLS4 API JSON"; MONDO calls it **Robinow syndrome, autosomal recessive 2**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `OMIM:268310` - called "caused by homozygous or compound heterozygous mutations in the ROR2 gene (602337)", "suggested that the term COVESDEM syndrome be removed from the literature to avoid confusion of terminology", "was suggested by the reports of Wadia (1978, 1979) and Wadlington et al. (1973)", "a database; 107 rows in the 2026-09-02 phenotype.hpoa file", "Renal duplication in HPO without frequency", "HPO: no frequency", "Robinow syndrome, autosomal recessive"
- `ORPHA:1507` - called "clinical subtype, under Robinow syndrome", "Clinical subtype", "Fewer than 100 cases of this type have been reported in the literature to date", "Prevalence: <1 / 1 000 000"
- `MGI:1347521` - called "3 with human ROR2 associations", "No similarity to the expected human disease phenotype was found"
- `ORPHA:97360` - called "Malformation syndrome", "Transmission is autosomal dominant or recessive", "Exact prevalence is unknown. About 200 cases have been reported to date"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`, `Gene`, `UniProt`, `MIM`, `OMIA`.
