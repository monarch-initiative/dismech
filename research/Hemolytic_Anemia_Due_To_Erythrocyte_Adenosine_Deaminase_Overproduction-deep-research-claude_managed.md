---
provider: claude_managed
model: claude-opus-5-5
cached: false
start_time: '2026-12-03T16:05:11.680249'
end_time: '2026-12-03T16:32:35.007888'
duration_seconds: 1643.61
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hemolytic Anemia Due to Erythrocyte Adenosine Deaminase Overproduction
  mondo_id: MONDO:0020458
  category: Mendelian
  causal_genes: GATA1
  omim_id: OMIM:102730, OMIM:301083
  synonyms: adenosine deaminase, elevated, hemolytic anaemia due to; adenosine deaminase,
    elevated, hemolytic anemia due to; anemia, congenital, nonspherocytic hemolytic,
    9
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
  session_id: sesn_0182wEHqtuU5HLU6xAfDrM1n
  agent_id: agent_014QKnt2c3fVQLMzhikgFBPw
  agent_version: 1
  environment_id: env_01TXnfP2yEnQ4mfZYM9Jft1X
  retriever_model: claude-haiku-5-5
  writer_model: claude-sonnet-5-5
  stop_reason: end_turn
  outcome_result: satisfied
  workflow_runs: 5
  tool_calls: 83
  outcome_iterations: 3
  grader_explanation: "An independent grader found all criteria met:\n\n- Research\
    \ report on Hemolytic Anemia due to Erythrocyte ADA Overproduction (MONDO:0020458,\
    \ GATA1) meets the research-report rubric (evidence, traceable/aligned citations,\
    \ relevance, structure, coverage) (met): I read PLAN.md, REPORT.md (about 118\
    \ KB, 535 lines), 56 evidence files and 57 findings cards.\n\nEvidence: the bodies\
    \ are retrieved source text, not summaries. Examples are the Ludwig 2022 PMC full\
    \ text, PubMed abstracts for Valentine 1977, Fujii 1982, Kanno 1988 and Chen 1994,\
    \ and the MedGen, ClinVar and OMIM esummary JSON. Identifiers match source_url\
    \ (for example PMID:35030251 with PMC9029090, PMID:836588 with its PubMed URL).\
    \ Some files lack a `key` line or `---` delimiters, which the rubric does not\
    \ penalize.\n\nTraceability: I ran the agent's checker and verified its output\
    \ by hand. Every [PMID/DOI/OMIM/ORPHA/MONDO/HGNC/UniProt/MGI/NCBIGene/URL] identifier\
    \ in the report appears in an evidence file's identifiers. All 170 quoted strings\
    \ appear word for word in the matching evidence bodies. Inline citations are dense\
    \ across all sections.\n\nAlignment: I spot-checked these claims and each matched\
    \ its source:\n- Fargo eADA in DBA: 84% sensitivity, 95% specificity.\n- Ludwig:\
    \ 40% reduction in nuclear GATA1; higher ADA mRNA; R307C binding at the ADA locus;\
    \ PolyPhen 0.998 and CADD >30; GSE133417.\n- Hetzer: ACMG/AMP classification as\
    \ \"pathogenic\"; megaloblastic features.\n- Chen 1994: transgenic CAT results.\n\
    - Kanno: 110-fold elevation and 2.6-fold CAT activity.\n- Xie meta-analysis: 44.3%\
    \ and 76.82%.\n- Fox: 36.7%.\n- Utsugisawa: about 80% of DBA patients with elevated\
    \ ADA.\n- MedGen: features and statement on carrier females.\n\nConflicts are\
    \ stated rather than hidden: autosomal dominant inheritance (Orphanet and older\
    \ kindreds) versus X-linked (MONDO, HPO, Ludwig); the ClinVar VUS classification\
    \ versus the literature's causal claim; translational versus mRNA-level versus\
    \ no-mRNA-increase models of overproduction; and mild versus severe severity.\
    \ One small error: the report calls the original description \"1980s\". Ludwig\
    \ says \"more than 40 years ago\", and Valentine was 1977, which the report gives\
    \ correctly elsewhere. This is not material.\n\nRelevance: most claims rest on\
    \ primary case reports, the Ludwig functional study and authoritative databases.\
    \ No section depends on a single source when more are available.\n\nStructure:\
    \ the report follows the template's prescribed sections 1\u201315, so per the\
    \ rubric the template overrides the six-to-eight-section guide. It has an introduction\
    \ with main findings and states how it interpreted the question (GATA1 per the\
    \ identifiers; ADA-SCID excluded). Section 6 opens with a numbered causal chain,\
    \ marks each step demonstrated or inferred, and shows branches. Ontology suggestions\
    \ (HPO, GO, CL, UBERON, CHEBI) are given and labelled as suggestions. NCIT terms\
    \ are named, but IDs are explicitly withheld, which is transparent. The writing\
    \ is mostly narrative, with tables and a few bullet lists. There is an Open Questions\
    \ section, and the References section gives one line per source with identifier,\
    \ citation and evidence file.\n\nCoverage: findings from the sampled cards appear\
    \ in the report, including:\n- Gata1s mice, IE-null mice and GATA-1(low)/TPO mice.\n\
    - Zebrafish T301K and vlt alleles.\n- Ishihara foamy cells and Di Pierro R216W\
    \ CEP.\n- The Chottiner mRNA-level conclusion and the Miwa mother's normal hematology.\n\
    - Ogura 39.7 and 7.40 IU/gHb.\n- The OMIM 102730 move to 301083.\n- The Novelli\
    \ negative result (4-fold ADA rise without hemolysis).\n\nEvery PLAN sub-question\
    \ (identifiers, genetics, mechanism, phenotype, DBA/GATA1 overlap, diagnostics,\
    \ treatment/prognosis, epidemiology, models) is answered or explicitly marked\
    \ not available with a reason."
  input_tokens: 958
  output_tokens: 551561
  cache_read_input_tokens: 23931421
  web_search_requests: 17
  web_fetch_requests: 0
  list_cost_usd: 9.38
  active_seconds: 3976.9600000000005
  evidence_check:
    evidence_files: 56
    cited_identifiers: 48
    cited_without_evidence: []
    quotes_checked: 80
    quotes_anchored: 80
    unanchored_quotes: []
  repair_rounds: 1
  repair_history:
  - evidence_files: 35
    cited_identifiers: 48
    cited_without_evidence:
    - DOI:10.1016/j.bcmd.2024.102838
    - DOI:10.1111/bjh.17483
    - DOI:10.1182/blood.V128.22.400.400
    - GEO:GSE133417
    - PMID:14691578
    - PMID:22915449
    - PMID:23252420
    - PMID:2752123
    - PMID:3348207
    - PMID:33937978
    - PMID:34526430
    - PMID:34627331
    - PMID:34889365
    - PMID:35871033
    - PMID:37460606
    - PMID:38413287
    - PMID:38961467
    - PMID:39532107
    - PMID:42149207
    - PMID:6254919
    quotes_checked: 80
    quotes_anchored: 64
citation_count: 56
reference_validation:
  total_references: 49
  verified: 49
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 78
  quotes_valid: 60
  quotes_unsupported: 18
  unsupported_quote_references:
  - PMID:35030251
  quotes_not_checkable: 2
  relevance_assessed: 49
  on_topic: 16
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 48
  verified: 34
  not_found: 0
  obsolete: 0
  unverifiable: 14
  confabulation_rate: 0.0
  labels_checked: 20
  labels_matching: 16
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0020458
    reported_labels:
    - Other cells and tissues are not affected
    - MONDO / Monarch
    - mild
    - mild, chronic
    ontology_label: hemolytic anemia due to erythrocyte adenosine deaminase overproduction
  - term_id: CHEBI:15422
    reported_labels:
    - suggested
    - ATP
    ontology_label: ATP
  - term_id: CL:0000235
    reported_labels:
    - macrophage (splenic, inferred from foamy cells)
    ontology_label: macrophage
  labels_variant: 1
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  - NCBIGene
  - GARD
  - UniProt
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  claude_managed: 1
artifacts:
- filename: PLAN.md
  path: Hemolytic_Anemia_Due_To_Erythrocyte_Adenosine_Deaminase_Overproduction-deep-research-claude_managed_artifacts/PLAN.md
  media_type: text/plain
  source: claude_managed
  data_storage_id: file_01KYLoC6zCPYaLu6tLbv1C77
  description: null
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hemolytic Anemia Due to Erythrocyte Adenosine Deaminase Overproduction
- **MONDO ID:** MONDO:0020458 (if available)
- **Causal gene(s):** GATA1
- **OMIM:** OMIM:102730, OMIM:301083
- **Synonyms:** adenosine deaminase, elevated, hemolytic anaemia due to; adenosine deaminase, elevated, hemolytic anemia due to; anemia, congenital, nonspherocytic hemolytic, 9
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hemolytic Anemia Due to Erythrocyte Adenosine Deaminase Overproduction** covering all of the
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

# Hemolytic Anemia Due to Erythrocyte Adenosine Deaminase Overproduction (MONDO:0020458; causal gene GATA1)

## Introduction and Scope

This review covers the Mendelian disorder recorded as MONDO:0020458, OMIM:301083 ("Anemia, congenital, nonspherocytic hemolytic, 9"; CNSHA9; OMIM:102730 now redirects to it) and Orphanet ORPHA:99138. The causal gene is **GATA1** (HGNC:4170, Xp11.23). It encodes the erythroid master transcription factor GATA-1, not the adenosine deaminase gene *ADA*. Ludwig et al. (2022) reported GATA1 missense variants p.R307C and p.R307H in families with X-linked hemolytic anemia and elevated erythrocyte ADA [PMID:35030251].

**How we read the question.** The identifiers supplied (MONDO:0020458, OMIM:301083, GATA1) define the disease. We kept ADA-deficiency SCID out of scope. Diamond-Blackfan anemia (DBA) and other GATA1-related disorders (X-linked thrombocytopenia/dyserythropoietic anemia, congenital erythropoietic porphyria) appear only as differential diagnoses, allelic comparisons or sources of model data. All evidence comes from published case reports, family studies, in vitro work and database records. There are no cohort, registry or EHR-derived data for this disease.

**Main findings.** The disorder was first described in 1977 as a dominantly transmitted hemolytic anemia affecting 12 members of one family over three generations. Affected members had a 45- to 70-fold increase in red-cell ADA and red-cell ATP about half of normal [PMID:836588]. Later probands, including Japanese cases, had 40- to 110-fold elevations (70- to 100-fold in one kindred [PMID:3029177]) of a structurally normal enzyme [PMID:736030]; [PMID:3164080]; [PMID:7139940]. The excess was confined to the erythroid lineage and arose in erythroid precursors [PMID:7104226]; [PMID:2622927].

Two genetic explanations have never been fully reconciled. Studies of an autosomal dominant kindred between 1987 and 1994 pointed to a cis-acting change at the *ADA* locus [PMID:8213817]; [PMID:7919352]. The 2022 GATA1 work instead points to an X-linked, trans-acting mechanism. The R307C/H variants lie in the C-terminal intrinsically disordered region of GATA1 and partly impair its nuclear localization. They also selectively change where GATA1 binds chromatin, as shown in primary patient cells and in G1E rescue experiments [PMID:35030251]. Ludwig and colleagues placed earlier families, including the Miwa family, within their study [PMID:35030251]. However, the original autosomal dominant American kindred has not been shown to carry a GATA1 variant.

The databases disagree on inheritance. Orphanet still records autosomal dominant inheritance [ORPHA:99138], whereas MONDO, following OMIM and HPO, records X-linked recessive inheritance [MONDO:0020458]. ClinVar classifies both R307 variants as "Uncertain significance" [URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/1399872/], which conflicts with the causal assignment in the literature.

Severity is variable: a 1982 review calls the hemolysis mild or subclinical [PMID:7186478], whereas the 85-fold case of Pérignon et al. was described as "suffering from severe hemolytic disease" [PMID:7139940]; low ATP in that patient was attributed to both reduced adenylate synthesis from adenosine and excessive AMP catabolism [PMID:7139940]. In Ludwig's families, "the mothers in the cases seemed to have mildly elevated eADA" [PMID:35030251]. A de novo R307H variant was found in a boy with severe fetal anemia, but his ADA was not measured [PMID:35580337]. Diagnosis rests on erythrocyte ADA activity together with GATA1 sequencing. Elevated erythrocyte ADA is also a Diamond-Blackfan anemia biomarker, with 84% sensitivity and 95% specificity, so it is not specific to this disease [PMID:23252420].

No disease-specific treatment, prognosis data or clinical trial exists. Management evidence comes from other GATA1-related cytopenias, for example haploidentical stem-cell transplantation [PMID:37460606]. The available Gata1 mouse and zebrafish models do not reproduce elevated erythrocyte ADA with hemolysis [MGI:95661].

Sections 1–15 follow the knowledge-base template. Each suggests ontology terms (HPO, GO, CL, UBERON, CHEBI, NCIT). These suggestions are labelled as such and are not claims drawn from the sources.

## 1. Disease Information

### Overview
Hemolytic anemia due to erythrocyte adenosine deaminase (ADA) overproduction is an X-linked disorder whose causal gene in MONDO is **GATA1** (HGNC:4170) [MONDO:0020458]. MONDO defines it as a rare, genetic, hematologic disease with mild, chronic hemolytic anemia from highly elevated red-cell ADA activity, and states that "Other cells and tissues are not affected." [MONDO:0020458] MedGen, filing the same condition as congenital nonspherocytic hemolytic anemia-9 (CNSHA9), describes mild to moderate red-cell anemia beginning soon after birth or in childhood, with possible additional features of low birth weight, thrombocytopenia, hypospadias and splenomegaly. It notes that males are preferentially affected, although carrier females may show elevated erythrocyte ADA or mild features [URL:https://www.ncbi.nlm.nih.gov/medgen/400240]. The GATA1 link rests on Ludwig et al. 2022, who reported that "Novel hemolytic anemia with elevated erythrocyte adenosine deaminase levels is associated with missense mutations (p.R307C/H) in GATA1." The evidence there is human families plus in vitro functional work [PMID:35030251]. The older literature had shown a structurally normal red-cell ADA present in excess, with low red-cell ATP (see history below).

### Identifiers
The identifiers below come from database records, not primary studies. Two points need comment. OMIM:102730 is no longer a separate entry; its title reads "MOVED TO 301083" [OMIM:301083], yet the number persists in MONDO cross-references and in the 2016 Ogura abstract [DOI:10.1182/blood.V128.22.400.400]. The two UMLS concepts differ (C1863235 in MONDO and MedGen, C0340960 in Orphanet), and the cards do not explain why.

| ID | Source | Citation |
|---|---|---|
| MONDO:0020458 | MONDO / Monarch | [MONDO:0020458] |
| OMIM:301083 (CNSHA9) | OMIM via NCBI esummary; HPO links it to GATA1 (NCBIGene:2623) | [OMIM:301083] |
| OMIM:102730 (moved to 301083) | OMIM via NCBI esummary; MONDO xref | [OMIM:102730] |
| ORPHA:99138 | Orphanet | [ORPHA:99138] |
| ICD-10 D55.3 (relation NTBT: ORPHAcode narrower than the ICD-10 code) | Orphanet; no ICD-10 xref in the MONDO record | [ORPHA:99138] |
| ICD-11 3A10.1 (exact, validated) | Orphanet | [ORPHA:99138] |
| icd11.foundation:1200845933 | MONDO | [MONDO:0020458] |
| MeSH C566314; DOID:0051008; GARD:0019669 | MONDO xrefs | [MONDO:0020458] |
| MedGen 400240 | MedGen | [URL:https://www.ncbi.nlm.nih.gov/medgen/400240] |
| UMLS C1863235 | MONDO; MedGen title | [MONDO:0020458] |
| UMLS C0340960 (exact) | Orphanet | [ORPHA:99138] |
| GATA1, HGNC:4170 | MONDO causal gene | [MONDO:0020458] |

### Synonyms and alternative names
MONDO lists "anemia, congenital, nonspherocytic hemolytic, 9" as a synonym [MONDO:0020458], and OMIM gives the symbol CNSHA9 [OMIM:301083]. MedGen uses "Congenital nonspherocytic hemolytic anemia-9" [URL:https://www.ncbi.nlm.nih.gov/medgen/400240], while the HPO annotation title is "Hemolytic anemia due to elevated adenosine deaminase" [OMIM:301083]. The literature uses red cell adenosine deaminase overproduction [DOI:10.1182/blood.V128.22.400.400] and "hyperactive adenosine deaminase" [PMID:7186478]. Ogura et al. suggested that their cases could be categorized as X-linked anemia with or without neutropenia and/or platelet abnormality (XLANP, OMIM#300835). This is a classification proposal, not an adopted synonym [DOI:10.1182/blood.V128.22.400.400].

### History of descriptions
Valentine and colleagues gave the first description in 1977. They found "a dominantly transmitted disorder" affecting 12 family members across three generations, with red-cell ADA raised 45- to 70-fold (title) and red-cell ATP about half that of comparably reticulocyte-rich blood [PMID:836588]. Miwa et al. (1978) wrote "This appears to be the second report." Their 38-year-old Japanese proband had a 40-fold increase, and his mother, who had a 4-fold increase, "was hematologically normal" [PMID:736030]. Pérignon et al. (1982) described an 85-fold increase in a 10-year-old boy "suffering from severe hemolytic disease", with a catalytically and immunologically normal enzyme [PMID:7139940]. Fujii et al. (1982) studied a patient whose erythroid colony cells synthesized ADA 11-fold faster than normal cells [PMID:7104226].

Chottiner et al. (1987) reported a kindred with red-cell ADA-specific activity "70- to 100-fold normal levels" and no ADA gene amplification or major structural change, and proposed increased translation of an aberrant ADA mRNA [PMID:3029177]. A 1989 study of an autosomal dominant kindred with a 40- to 70-fold elevation found normal ADA cDNA sequence and normal ADA in B lymphoblasts, fibroblasts and granulocytes [PMID:2622927]. The companion Chottiner 1989 paper concluded that overexpression "occurs at the mRNA level" [PMID:2752123]. This conflicts with the 1987 translational model [PMID:3029177] and with Kanno et al., who found no increase of ADA mRNA by dot blot [PMID:3164080]. Kanno et al. (1988) described the "fourth case", a 10-year-old Japanese boy with a 110-fold ADA increase. A proband promoter fragment gave about 2.6-fold higher CAT activity in K562 erythroid cells but not in HL-60 or Raji cells (in vitro) [PMID:3164080]. Chen et al. (1993) found that all 11 affected members of a family, and none of 8 normal members, carried an ADA allele with 12 TAAA repeats, and concluded a "cis-acting mutation in the vicinity of the ADA gene" [PMID:8213817].

The GATA1 era began with Ogura et al. (2016, abstract). A new Japanese proband had a hemizygous GATA1 p.R307H variant and no structural ADA mutation, and a previous case carried the identical variant. The abstract counted only four independent families reported to that date [DOI:10.1182/blood.V128.22.400.400]. Ludwig et al. (2022) identified R307C/H in 3 families and re-studied families described earlier [PMID:35030251]. Reported fold increases therefore span roughly 40-fold to 110-fold across the series above. The cards do not establish which pedigrees are the same family across papers.

### Nature of the knowledge base
The record consists of case reports, small family studies, meeting abstracts and database records (MONDO, Orphanet, OMIM, MedGen, HPO, ClinVar). No registry or EHR cohort is on the cards. HPO annotations for OMIM:301083 list six phenotypes, each at 1/1 and all sourced to a single case [PMID:3164080] [OMIM:301083]. Sources conflict on inheritance. MONDO gives X-linked recessive inheritance (HP:0001419) [MONDO:0020458], but Orphanet lists autosomal dominant [ORPHA:99138], reflecting the older pedigrees [PMID:836588]. ClinVar lists R307C and R307H as "Uncertain significance" [URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/1399872/], whereas Ludwig 2022 treats them as causal [PMID:35030251].
## 2. Etiology

### Genetic causes
The best-supported cause is a germline missense variant at GATA1 residue R307. Ludwig et al. reported that "GATA1 R307C/H mutations were identified in 3 families with congenital hemolytic anemia" [PMID:35030251], and the abstract states that the "Novel hemolytic anemia with elevated erythrocyte adenosine deaminase levels is associated with missense mutations (p.R307C/H) in GATA1." [PMID:35030251] Before sequencing, "A workup for typical causes of hemolysis in these cases was unrevealing" [PMID:35030251]. The evidence is human genetics from three families plus in vitro functional work. The authors state that the mutations "cause a rare form of X-linked inherited hemolytic anemia" [PMID:35030251]. MedGen and UniProt both file the disorder as CNSHA9 [URL:https://www.ncbi.nlm.nih.gov/medgen/400240] [UniProt:P15976].

An independent Japanese report (meeting abstract) fits this. The proband had red-cell ADA of 39.7 IU/gHb, and sequencing found "no structural mutation of ADA gene" but a GATA1 c.920G>A, p.R307H variant. The proband was hemizygous and the mother heterozygous. A previously reported ADA-overproduction case carried the identical variant [DOI:10.1182/blood.V128.22.400.400]. Variant details are in Section 4.

### Historic cis-acting ADA-locus hypothesis
The first descriptions were autosomal dominant. Valentine et al. reported a family with 12 affected members over three generations, "a dominantly transmitted disorder" [PMID:836588]. Chottiner et al. studied an autosomal dominant kindred and found normal ADA cDNA sequence, normal kinetics and no gene amplification [PMID:2622927]. The competing mechanistic models from that era were not consistent. Chottiner 1987 proposed increased translation of an aberrant ADA mRNA, on the basis of normal-sized, normal-amount proband ADA mRNA [PMID:3029177]. Chottiner 1989 concluded that overexpression "occurs at the mRNA level", with more ADA mRNA in affected reticulocytes than in normal B lymphoblasts [PMID:2752123]. Kanno et al. found no ADA mRNA increase by dot blot [PMID:3164080].

Chen et al. found that all 11 affected members, and none of 8 normal members, carried an ADA allele with 12 TAAA repeats, and concluded "this disorder results from a cis-acting mutation in the vicinity of the ADA gene." [PMID:8213817] Chen's follow-up work, using reporter assays in erythroleukemia cell lines and transgenic mice, did not locate the mutation in the 5' flank or first intron. The authors suggested that the mutation might lie at some distance from the gene [PMID:7919352]. These reports conflict with the X-linked GATA1 model. Orphanet still lists autosomal dominant inheritance [ORPHA:99138]. Ludwig et al. note that earlier reports described autosomal dominant inheritance, while their own and some earlier families showed apparent X-linked inheritance [PMID:35030251]. No card states whether the Chen or Chottiner kindreds were tested for GATA1 variants, so whether the two models can be reconciled is unresolved (see Section 4).

### Mechanism
The proximate mechanism is erythroid-restricted overproduction of structurally normal ADA. In one kindred, ADA activity was 40- to 70-fold raised, with depleted red-cell ATP, but normal in B lymphoblasts, fibroblasts and granulocytes [PMID:2622927]. Valentine et al. suggested that excess ADA "may interfere with nucleotide salvage" via adenosine kinase. This was an untested hypothesis [PMID:836588]. Pérignon et al. attributed the low ATP (64% of reticulocyte-rich blood) to diminished synthesis of adenylic nucleotides from adenosine and excessive AMP catabolism [PMID:7139940]. Kanno et al. reported a 110-fold ADA increase with red-cell ATP also about 64% of reticulocyte-rich controls [PMID:3164080]. The upstream GATA1 mechanism is partial impairment of nuclear localization and altered chromatin occupancy, which changes "select genes necessary for effective terminal red cell production" [PMID:35030251]. How this raises ADA specifically is not shown in the cards.

### Genetic risk factors, modifiers and carriers
No genetic risk factors beyond the causal GATA1 variants are reported. Males are preferentially affected, "although carrier females may show elevated erythrocyte ADA or mild features" [URL:https://www.ncbi.nlm.nih.gov/medgen/400240]. In Ludwig's families "the mothers in the cases seemed to have mildly elevated eADA" (2 suspected carriers) [PMID:35030251]. One carrier mother had ADA of 7.40 IU/gHb and the father had normal ADA [DOI:10.1182/blood.V128.22.400.400]. In the 1978 Japanese family the mother's 4-fold ADA elevation came with normal hematology [PMID:736030]. This is a mild carrier phenotype, not a documented protective factor.

### Environmental factors, protective factors and gene-environment interactions
Environmental risk factors: not available / not reported for this disease. Protective factors: not available / not reported; female heterozygosity is only a milder expression, as above. Gene-environment interactions: not available / not reported.

### Acquired phenocopy
Elevated red-cell ADA can occur without a germline cause. An 85-year-old man with primary acquired sideroblastic anemia had ADA "17 times higher than that of normal control" [PMID:3348207]. His red-cell adenine nucleotides were normal, unlike the hereditary disorder, although the authors considered the mechanism similar [PMID:3348207]. A 4-fold ADA rise with 40% ATP reduction but no hemolytic anemia was seen in another patient, whose relatives had control-level ADA [PMID:3949358]. Neither case is evidence for an environmental cause of the inherited disease.
## 3. Phenotypes

### Overview and evidence base

Phenotype information for this disease rests on a handful of case reports and one three-family genetic study. HPO disease annotations for OMIM:301083 are drawn from a single case report (PMID:3164080) plus Ludwig 2022 for inheritance [OMIM:301083]. Orphanet records no HPO annotations, no average age of onset and no prevalence for ORPHA:99138 [ORPHA:99138]. The MONDO definition is "mild, chronic hemolytic anemia" with highly elevated red-cell ADA, and states "Other cells and tissues are not affected." [MONDO:0020458] This was derived mainly from the classic families; the GATA1 families (Ludwig 2022; Ogura 2016) add thrombocytopenia, hypospadias, low birth weight and splenomegaly, so the phenotypic boundary is not settled [PMID:35030251] [DOI:10.1182/blood.V128.22.400.400]. All HPO IDs below are my suggestions, not claims from the sources; where I am not sure of an ID I give none. Quality-of-life impact is not reported for this disease in any card.

### Phenotype table

| Phenotype | Type | Onset / severity / progression | Frequency in sources | Suggested HPO term (ID) | Evidence type |
|---|---|---|---|---|---|
| Hemolytic anemia | sign/lab | Mild to moderate, soon after birth or in childhood [URL:https://www.ncbi.nlm.nih.gov/medgen/400240]; variable, from subclinical [PMID:7186478] to "severe hemolytic disease" in the 85-fold boy [PMID:7139940] | HPO 1/1 [OMIM:301083]; all affected in 3 GATA1 families [PMID:35030251] | Hemolytic anemia (HP:0001878) | human clinical |
| Reticulocytosis | lab | Not reported in detail | HPO 1/1 [OMIM:301083]; "increased reticulocyte production" in the GATA1 families [PMID:35030251] | Reticulocytosis (HP:0001923) | human clinical |
| Stomatocytosis | sign (smear) | Proband "moderate stomatocytosis" [PMID:736030] | HPO 1/1 [OMIM:301083] | Stomatocytosis (ID not given) | human clinical |
| Hyperbilirubinemia | lab | Described as mild [ORPHA:99138] | HPO 1/1 [OMIM:301083] | Hyperbilirubinemia (HP:0002904); jaundice (HP:0000952) | human clinical |
| Splenomegaly | sign | Not dated | Listed by Orphanet, MedGen and Ogura (both cases) [ORPHA:99138] [URL:https://www.ncbi.nlm.nih.gov/medgen/400240] [DOI:10.1182/blood.V128.22.400.400]; not in the HPO annotation set | Splenomegaly (HP:0001744) | human clinical |
| Shortened RBC survival | lab | 51Cr half-life 12 days in the Miwa proband [PMID:736030] | Described in GATA1 families as "shortened RBC lifespan" [PMID:35030251] | No specific term identified | human clinical |
| Elevated erythrocyte ADA | lab/biomarker | Present in all patients; see below | All patients in Ludwig 2022 [PMID:35030251] | Suggest requesting a new HPO term for "increased erythrocyte adenosine deaminase activity" | human clinical |
| Reduced erythrocyte ATP | lab | Present in classic families | HPO 1/1 [OMIM:301083] | Reduced erythrocyte adenosine triphosphate concentration (ID not given); ATP is CHEBI:15422 (suggested) | human clinical |
| Bone marrow erythroid hyperplasia | lab/histology | Not reported in detail | HPO 1/1 [OMIM:301083]; GATA1 families [PMID:35030251] | Erythroid hyperplasia (ID not given) | human clinical |
| Splenic foamy cells | histology | Single patient | 1 patient [PMID:4049543] | No specific term identified; spleen UBERON:0002106 and macrophage CL:0000235 (suggested) | human clinical (histology) |
| Perinatal / fetal anemia | sign | Perinatal | Kanno proband (1 case) [PMID:3164080]; Hetzer (R307H, no ADA data) [PMID:35580337] | Anemia (HP:0001903) as parent; fetal-onset term not chosen | human clinical |
| Thrombocytopenia | lab | Variable | MedGen "may include" [URL:https://www.ncbi.nlm.nih.gov/medgen/400240]; Ogura both cases "slightly decreased platelet counts" [DOI:10.1182/blood.V128.22.400.400] | Thrombocytopenia (HP:0001873) | human clinical |
| Hypospadias; low birth weight | sign | Birth | Both Ogura cases [DOI:10.1182/blood.V128.22.400.400] | Hypospadias (HP:0000047) | human clinical |

### Core hematologic phenotype

The HPO annotation set for OMIM:301083 comprises six phenotypes (hyperbilirubinemia, stomatocytosis, hemolytic anemia, erythroid hyperplasia, reduced erythrocyte ATP, reticulocytosis). Each is at frequency "1/1", and all are sourced to the single case in PMID:3164080 [OMIM:301083]. The counts therefore carry no denominators beyond one patient and should not be read as population frequencies. MedGen describes onset of "mild to moderate red cell anemia soon after birth or in childhood" (CNSHA9) [URL:https://www.ncbi.nlm.nih.gov/medgen/400240]. Severity is therefore variable, from subclinical to severe, and the sources disagree. A 1982 review calls the ADA hemolytic syndrome of "variable severity ranging from mild or subclinical in the adenosine deaminase defect" [PMID:7186478], and the MONDO and Orphanet definitions say "mild" [MONDO:0020458] [ORPHA:99138]. In contrast, Pérignon et al. described the 85-fold patient, a 10-year-old boy, as "suffering from severe hemolytic disease" [PMID:7139940]. Progression and long-term course are not reported in the cards.

The Ludwig 2022 families (three families, GATA1 R307C/H, human genetics) are "characterized by shortened RBC lifespan, altered RBC morphology, increased reticulocyte production, and bone marrow erythroid hyperplasia with otherwise normal maturation of other blood cell lineages" [PMID:35030251]. Per-family hemoglobin, transfusion and splenectomy data are only in a figure and were not retrievable [PMID:35030251].

### Red-cell biochemistry: eADA and ATP

Elevated red-cell ADA is the defining laboratory sign. The reported fold-increases vary across reports, from about 30-fold to 110-fold: 45- to 70-fold in the Valentine family (dominantly transmitted, 12 affected members over three generations) [PMID:836588], 40-fold in the Miwa proband [PMID:736030], 85-fold [PMID:7139940] and 110-fold [PMID:3164080] in two 10-year-old boys, "70- to 100-fold normal levels" in the kindred studied by Chottiner et al. [PMID:3029177], and "over 30-fold" in the Ogura proband (39.7 IU/gHb) [DOI:10.1182/blood.V128.22.400.400]. The excess reflects "an abnormal amount of a catalytically and immunologically normal enzyme" [PMID:7139940]. Lymphocyte ADA was normal or nearly normal in the probands of Miwa and Kanno, so the overproduction is erythroid-restricted [PMID:736030] [PMID:3164080].

Red-cell ATP is reduced but modestly. It was "about half that of comparably reticulocyte-rich blood" in the Valentine family [PMID:836588], about 64% in the Kanno proband [PMID:3164080], 64% in Pérignon's case [PMID:7139940], and 628 nmoles/ml (normal 1,010-1,550) with the adenine nucleotide pool at 46% of the normal mean in the Miwa proband [PMID:736030]. Valentine and colleagues hypothesised that the excess enzyme "may interfere with nucleotide salvage" via adenosine kinase; this was not tested [PMID:836588].

Carrier females are informative but variable. Miwa's mother had 4-fold increased ADA yet "was hematologically normal" [PMID:736030]. Ogura's mother had 7.40 IU/gHb with normal father ADA [DOI:10.1182/blood.V128.22.400.400]. In Ludwig 2022, mothers "seemed to have mildly elevated eADA" [PMID:35030251]. MedGen notes that carrier females "may show elevated erythrocyte ADA or mild features" [URL:https://www.ncbi.nlm.nih.gov/medgen/400240].

A contrary point is that a milder ADA rise does not equal this disease. A patient with a 4-fold increase and 40% ATP reduction had no hemolytic anemia, and the authors concluded mild ADA increases are "neither a marker for congenital hypoplastic anaemia as previously reported nor associated with haemolytic anaemia" [PMID:3949358].

### Morphology, spleen and perinatal presentations

Stomatocytosis is the recorded smear finding in the Miwa proband [PMID:736030]. Ogura reports stomatocytosis and target cells in the new case. The earlier reported case has a rare Lu(a-b-) blood type and a low beta/alpha globin synthetic ratio [DOI:10.1182/blood.V128.22.400.400]. Splenic histology from one patient showed foamy cells "essentially similar to Gaucher-like cells described in patients with thalassemia", and the authors suggested accelerated red-cell destruction contributed [PMID:4049543].

One proband had "an episode of erythroblastosis fetalis during the perinatal period" [PMID:3164080]. Hetzer et al. describe a de novo hemizygous GATA1 R307H boy with severe fetal anemia, sustained macrothrombocytopenia and megaloblastic features, but no ADA was reported, so whether it belongs to this disease is not established [PMID:35580337]. Hydrops fetalis is not described in any card. Ogura proposed that both of their cases might fit X-linked anemia with or without neutropenia and/or platelet abnormality (XLANP, OMIM#300835) [DOI:10.1182/blood.V128.22.400.400].

### Conflicts and gaps

Inheritance is a conflict: Valentine's family was described as dominantly transmitted [PMID:836588], Orphanet lists autosomal dominant [ORPHA:99138], and Ludwig 2022 and HPO give X-linked recessive (HP:0001419) [PMID:35030251] [OMIM:301083]. Ludwig noted an "apparent autosomal dominant mode of inheritance" in the original description [PMID:35030251]. Not available / not reported for this disease: quality-of-life impact, age-specific severity, natural-history progression, transfusion or splenectomy rates, and Orphanet HPO frequencies.
## 4. Genetic/Molecular Information

### Causal gene
The causal gene is GATA1, HGNC:4170 ("GATA binding protein 1"), located at Xp11.23 on the X chromosome [HGNC:4170]. HGNC cross-references it to Entrez Gene 2623, gene MIM 305371 (the gene record, not the disease MIM 301083), UniProt P15976 and MGI:95661 [HGNC:4170]. Aliases include ERYF1, NFE1, GATA-1 and NF-E1, with previous symbol GF1 [HGNC:4170]; NCBI Gene adds CNSHA9, HAEADA, XLANP, XLTDA and XLTT, but its RefSeq summary does not mention ADA overproduction [NCBIGene:2623]. UniProt P15976 is a reviewed 413-amino-acid entry, describes the protein as a "general switch factor for erythroid development", places it in the nucleus, and lists CNSHA9 and XDAT among its diseases [UniProt:P15976]. Suggested ontology terms (suggestions only): GO:0005634 nucleus and GO:0000978 RNA polymerase II cis-regulatory region sequence-specific DNA binding, both from the UniProt annotation [UniProt:P15976]. My own suggestions, not from the cards: GO:0006606 protein import into the nucleus; SO:0001583 missense_variant; HP:0001417 X-linked inheritance; CL:0000232 erythrocyte; CHEBI:15422 ATP; CHEBI:16335 adenosine.

### Pathogenic variants and variant class
Ludwig et al. (human genetics, three families, exome and targeted-panel sequencing) found "previously unreported missense mutations at a highly conserved residue in the C-terminus of GATA1": p.R307C (chrX:48652248 C>T, hg19) and p.R307H (chrX:48652249 G>A, hg19) [PMID:35030251]. ClinVar gives the transcript-level names on NM_002049.4: c.919C>T, p.Arg307Cys (VCV000373400; GRCh37 chrX:48652248, GRCh38 chrX:48793841; OMIM allelic variant 305371.0012; dbSNP 1057518396) [URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/373400/], and c.920G>A, p.Arg307His (VCV001399872; GRCh37 chrX:48652249, GRCh38 chrX:48793842; OMIM allelic variant 305371.0013; dbSNP 1557020556) [URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/1399872/]. Both are single-nucleotide missense variants in one codon, affecting an intrinsically disordered C-terminal region [PMID:35030251]. R307H was also found independently in a Japanese proband and a previously reported ADA-overproduction case (c.920G>A) [DOI:10.1182/blood.V128.22.400.400], and as a de novo case by Hetzer et al. [PMID:35580337].

Ludwig reports that both variants are predicted damaging (PolyPhen-2 0.998; CADD PHRED >30) and lie "in a region belonging to the 97th highest percentile of constrained coding regions in the genome", with no gnomAD v2.1.1 variants within residues 297-317 [PMID:35030251]. The Figure 1 legend notes depletion of variants around R307 among 141,456 ostensibly healthy gnomAD individuals [PMID:35030251]. Hetzer reports CADD 27.3 for R307H [PMID:35580337]. The cards give no other allele-frequency figures.

### ClinVar/ACMG classification versus the literature
ClinVar classifies both variants as "Uncertain significance". R307H (VCV001399872) has a single submitter and was last evaluated 2021/10/18 [URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/1399872/]. R307C (VCV000373400) has multiple submitters with no conflicts and was last evaluated 2021/10/08 [URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/373400/]. The listed traits are Diamond-Blackfan anemia and GATA1-related thrombocytopenia with dyserythropoiesis, not CNSHA9 [URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/1399872/]. By contrast, Ludwig calls the mutations "likely causal" [PMID:35030251], and Hetzer et al. applied ACMG/AMP consensus recommendations and state the variant "was classified as pathogenic" [PMID:35580337]. A curator should record the ClinVar VUS status next to the literature's causal claim. The cards contain no formal ACMG criteria assignment for R307C.

### Germline origin, inheritance and de novo cases
Inheritance is X-linked. Ludwig's affected cases showed high erythrocyte ADA and the two suspected-carrier mothers "seemed to have mildly elevated eADA", consistent with X-linked inheritance [PMID:35030251]. In the Japanese family, the proband was hemizygous and the mother heterozygous [DOI:10.1182/blood.V128.22.400.400]. Hetzer et al. describe a boy with severe fetal anemia, sustained macrothrombocytopenia and a hemizygous R307H variant found by exome sequencing; Sanger sequencing of the patient and both parents showed the change "in the patient only", confirming a de novo mutation [PMID:35580337]. No ADA measurement is reported in that case, so whether it has the eADA phenotype is not shown [PMID:35580337].

### Functional consequences
Ludwig's functional work was done in primary R307C patient bone-marrow cells differentiated in vitro and in Gata1-null murine G1E cells and G1E-ER4 cells; this is human primary-cell and mouse cell-line evidence, not an animal model [PMID:35030251]. Patient cells showed impaired erythroblast differentiation and reduced proliferation [PMID:35030251]. In lentiviral rescue, wild-type GATA1 promoted differentiation more robustly than R307C/H, and the mutants differed from wild type in 363 up- and 327 downregulated genes (RNA-seq, adjusted P < .01) [PMID:35030251]. GATA2, KIT and RUNX1 failed to be fully repressed, while heme-metabolism, one-carbon-metabolism, membrane-protein and hemoglobin genes were under-induced [PMID:35030251]. ADA mRNA was higher in R307C/H-transduced cells than with wild-type GATA1 or empty vector [PMID:35030251]. The authors conclude the mutants retain "residual hypomorphic activity", so this is not simple loss of function [PMID:35030251]. In G1E complementation, the mutants gave reduced Ter119 induction despite equivalent mRNA and protein levels, with expression changes concordant with the human data [PMID:35030251]. Single-cell RNA-seq and ATAC-seq in patient cells confirmed failure to upregulate terminal-maturation genes and to silence GATA2 and KIT [PMID:35030251].

The mutations partially disrupt a predicted nuclear localization signal and cause a "40% reduction of GATA1 in the nucleus" with greater cytoplasmic retention [PMID:35030251]. Titrating nuclear GATA1 with estradiol in G1E-ER4 cells reproduced part of the mutant profile: the equivalent dose for poorly induced genes was 38.8 nM for the mutants versus 59.5 nM for wild type [PMID:35030251]. The authors judge this insufficient to explain all of the changes [PMID:35030251]. CUT&RUN of GATA1 in patient erythroblasts showed that about 70% to 80% of peaks were shared with controls, reduced binding at loci such as HBB, and increased binding at others, including the ADA locus [PMID:35030251]. ChIP-seq of HA-tagged GATA1 in G1E cells agreed, with 83% concordance between the direction of occupancy change and expression change [PMID:35030251]. Co-immunoprecipitation mass spectrometry kept NuRD and ZFPM1 (FOG1) interactions; 18 of 939 proteins were differentially bound, and GZF1 was depleted from the mutants [PMID:35030251]. However, CRISPR-interference knockdown of Gzf1 in G1E-ER4 cells did not affect Ter119 upregulation, so loss of GZF1 binding was judged unlikely to be a major driver [PMID:35030251]. In a separate study of R307H in K562 and Jurkat cells, the mutant showed "impaired DNA binding, absence of Ser310 phosphorylation and reduced GATA1/FOG1 affinity" [PMID:35580337]. Ludwig found ZFPM1 (FOG1) interactions largely conserved, whereas Hetzer found reduced FOG1 affinity, so the studies differ.

### Families re-studied by Ludwig and the older ADA-locus literature
Ludwig states that X-linked inheritance is shown "in families we and others have previously described" (refs 20, 22, 25) [PMID:35030251]. Ref 20 is Miwa et al., a family with "possible X-linked inheritance"; ref 22 is "a distinct family with apparent X-linked inheritance by our groups" [PMID:35030251]. Ref 25 is not characterized in the retrieved text. The original description (ref 19) and Pérignon et al. (ref 21) are listed as earlier autosomal-dominant cases, not among the re-studied families [PMID:35030251]. The text does not map Ludwig's three pedigrees to references, nor say whether any belongs to the Valentine, Chottiner, Chen or Kanno kindreds. The Miwa 1978 report (a Japanese proband whose hematologically normal mother had 4-fold raised ADA) is a plausible match for ref 20 but is not confirmed as such [PMID:736030].

Earlier work searched the ADA gene itself. Southern blots excluded ADA amplification and gross rearrangement [PMID:2622927]. Chottiner's 1987 abstract found normal-size, normal-amount ADA mRNA and read in vitro translation data as "increased translation of an aberrant ADA mRNA" [PMID:3029177]. Chottiner 1989 found a normal cDNA sequence and concluded that overexpression "occurs at the mRNA level" [PMID:2752123]. Chen reported "an increase in steady-state levels of ADA mRNA of normal sequence" [PMID:8213817]. Kanno found no ADA mRNA increase on dot blot [PMID:3164080]. These mRNA findings conflict. Two RFLPs segregated with the ADA allele [PMID:2622927], and a 12-repeat TAAA allele was present in all 11 affected and none of 8 normal relatives, leading Chen to conclude a cis-acting mutation near ADA [PMID:8213817]. A Kanno proband promoter fragment gave about 2.6-fold higher CAT activity in K562 but not HL-60 or Raji cells, judged "most likely, though not conclusive" [PMID:3164080]. Chen's erythroleukemia transfections and transgenic mice showed no normal-versus-mutant CAT difference, suggesting a distant mutation [PMID:7919352]. Ludwig notes that the basis of these cases "remained elusive" [PMID:35030251]. Linkage markers do not identify a causal variant, and the cards do not show whether the Chottiner or Chen kindreds carry GATA1 R307 variants, so the conflict between autosomal-dominant ADA-linked and X-linked GATA1 families is unresolved. Ogura's abstract says only four independent families had been reported by 2016 [DOI:10.1182/blood.V128.22.400.400].

### Allelic GATA1 disorders
Other GATA1 variants cause different phenotypes. R216Q, then the only DNA-face mutation identified, causes X-linked thrombocytopenia with thalassemia (XLTT), whereas FOG-1-face alterations cause dyserythropoietic anemia with thrombocytopenia [PMID:14691578]. R216W causes X-linked congenital erythropoietic porphyria; two patients presented with "dyserythropoietic anemia, thrombocytopenia, and hereditary persistence of fetal hemoglobin" [PMID:25251786]. Maternally inherited hemizygous c.1019delG occurred in a boy with transfusion-dependent anemia [PMID:38961467], and a maternally inherited germline GATA1 variant in twins with pancytopenia [PMID:37460606]. Ludwig contrasts the R307 disease with Diamond-Blackfan anemia, as a primary terminal erythroid defect with erythroid hyperplasia [PMID:35030251]. Ogura's abstract proposed XLANP (OMIM#300835) for two R307H cases with low birth weight, hypospadias, splenomegaly and slightly low platelets [DOI:10.1182/blood.V128.22.400.400].

### Modifiers, epigenetics, chromosomal abnormalities
No modifier genes, epigenetic mechanisms or chromosomal abnormalities are reported for R307C/H disease on the cards. A modifier effect on phenotype variability is described only for R216W porphyria [PMID:25251786].
## 5. Environmental Information

Not available / not reported for this disease. None of the cards for this disorder describes an environmental, lifestyle, dietary, drug or infectious trigger. The inherited anemia is attributed to germline GATA1 R307 variants [PMID:35030251]. The older autosomal-dominant kindreds were attributed to a cis-acting change near ADA [PMID:8213817]. No exposure data are given in either line of work.

The only related observation is a non-hereditary phenocopy: an 85-year-old man with primary acquired sideroblastic anemia had red-cell ADA 17 times control values, with normal adenine nucleotides [PMID:3348207]. The authors thought the mechanism resembled the hereditary one [PMID:3348207]. This is an acquired haematological disease, not an environmental trigger of the inherited disorder. Another patient with a 4-fold ADA rise and no hemolysis had relatives with normal ADA, and no exposure is described [PMID:3949358].

Gene-environment interactions, seasonal or climatic effects, and infection-triggered hemolytic crises are not available / not reported in these cards. A curator should not assert any environmental exposure for this entry.
## 6. Mechanism / Pathophysiology

### Causal chain (each step marked demonstrated or inferred)

1. A germline X-linked missense variant at GATA1 Arg307 (NM_002049.4:c.919C>T, p.R307C; c.920G>A, p.R307H) is the initiating lesion. This is **demonstrated** as a genetic association: the variants were found in 3 families with congenital hemolytic anemia by exome and targeted panel sequencing [PMID:35030251]. This step leads to step 2.
2. The substitution lies in a conserved, intrinsically disordered C-terminal region and partially disrupts a predicted nuclear localization signal, which results in about 40% less GATA1 in the nucleus. **Demonstrated** in murine G1E cells (in vitro); the signal disruption is a computational prediction [PMID:35030251]. This step leads to step 3.
3. Reduced nuclear GATA1 together with altered targeting by the disordered region leads to altered chromatin occupancy: reduced at some loci, increased at others, including the ADA locus. **Demonstrated** by CUT&RUN in primary R307C patient erythroblasts and by ChIP-seq in G1E cells; which feature of the region causes the misdirected binding is **inferred** [PMID:35030251].
4. Altered occupancy results in failure to silence early progenitor genes (GATA2, KIT, RUNX1) and failure to induce terminal-maturation genes. **Demonstrated** by RNA-seq and single-cell RNA-seq of primary cells and G1E cells (in vitro) [PMID:35030251].
5. Branch 5a (current model): higher ADA transcription in erythroid cells results in high erythrocyte ADA. The association is **demonstrated** (all patients had high eADA; higher ADA mRNA in mutant-transduced cells; increased R307C binding at the ADA locus) [PMID:35030251]. Direct causation by that binding is **inferred**. Branch 5b (historic cis-ADA model): a cis-acting mutation near ADA, concluded from linkage in an autosomal dominant kindred [PMID:8213817]; Branch 5c (historic translational-control model): in one kindred, proband reticulocyte ADA mRNA was normal in size and amount but in vitro translation gave an aberrant ~42,000 Da product, so the authors proposed increased translation of an aberrant ADA mRNA [PMID:3029177]; this is **proposed** from in vitro data in one kindred. How 5a, 5b and 5c relate is unresolved.
6. High ADA results in accumulation of structurally normal enzyme in red cells. **Demonstrated** in historic patients [PMID:7104226]; [PMID:7139940].
7. Excess ADA leads to red-cell ATP depletion. The correlation is **demonstrated** [PMID:836588]. The mechanism is **inferred**. Branch 7a: ADA competes with adenosine kinase for adenosine and so impairs salvage; this was proposed, not tested [PMID:836588]. Branch 7b: ATP is lost through AMP catabolism. This branch is **demonstrated** by a human biochemical study of one patient (85-fold ADA; metabolic studies on the patient's erythrocytes), which concluded that the low ATP "is due both to a diminished synthesis of adenylic nucleotides from adenosine, and to an excessive catabolism of AMP" [PMID:7139940]. Branch 7a's reduced synthesis of adenylic nucleotides from adenosine is thus supported in that one patient, whereas the Valentine kinase-competition mechanism itself was not tested [PMID:836588].
8. Branch 8a: ATP depletion leads to shortened red-cell survival (**inferred**; one patient had a 12-day 51Cr half-life, and a 4-fold ADA rise with 40% ATP loss occurred without hemolysis) [PMID:736030]; [PMID:3949358]. Branch 8b (Ludwig's model): impaired terminal erythroid maturation leads to hemolysis, **proposed** by the authors on functional data [PMID:35030251].
9. Hemolysis results in reticulocytosis and marrow erythroid hyperplasia [PMID:35030251], and in splenic foamy cells (**demonstrated** in one historic patient) [PMID:4049543].

### Variant nomenclature and database status

ClinVar lists R307C as NM_002049.4:c.919C>T (GRCh37 chrX:48652248; GRCh38 chrX:48793841; OMIM allelic variant 305371.0012) [URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/373400/]. It lists R307H as c.920G>A (GRCh37 chrX:48652249; GRCh38 chrX:48793842; OMIM 305371.0013) [URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/1399872/]. Both records carry a germline classification of Uncertain significance (R307C: multiple submitters, no conflicts; R307H: single submitter), with Diamond-Blackfan anemia and GATA1-related thrombocytopenia with dyserythropoiesis as listed traits [URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/373400/]; [URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/1399872/]. This contrasts with the causal reading in Ludwig, who calls the mutations "likely causal" in the text [PMID:35030251].

### Which previously published families were re-studied

Ludwig states that X-linked inheritance is described "in families we and others have previously described" and cites refs 20, 22 and 25 [PMID:35030251]. In the Introduction, ref 20 is Miwa et al., "a family with possible X-linked inheritance"; ref 22 is "a distinct family with apparent X-linked inheritance by our groups" [PMID:35030251]. Ref 25 is not named in the text. The three families are probably those of refs 20, 22 and 25, but the text does not state this one-to-one. Pérignon et al. (ref 21, "potential autosomal dominant inheritance") and the original autosomal dominant description (ref 19) are cited as earlier reports, and are not among the re-studied refs [PMID:35030251]. The Miwa report concerned a 38-year-old Japanese proband with 40-fold ADA elevation, whose mother had a 4-fold elevation and was hematologically normal [PMID:736030]. The text does not say which family is Miwa's, and does not identify other historic kindreds as re-studied. Mothers in the cases "seemed to have mildly elevated eADA" [PMID:35030251]. So the autosomal dominant ADA-linked kindreds [PMID:2622927]; [PMID:8213817] remain unreconciled with the X-linked GATA1 families.

### Protein dysfunction: IDR, nuclear localization, interactors

Both variants are predicted damaging (PolyPhen-2 0.998; CADD PHRED >30). The region lies in "the 97th highest percentile of constrained coding regions in the genome", and no gnomAD v2.1.1 variant lies within residues 297-317 [PMID:35030251].

Co-immunoprecipitation with mass spectrometry in G1E cells showed conserved binding to nucleosome remodeling deacetylase complex components and ZFPM1 (FOG1). Only 18 of 939 detected proteins differed, and GZF1 was depleted from the R307C/H protein. CRISPR interference of Gzf1 in G1E-ER4 cells did not affect Ter119 upregulation, so loss of GZF1 binding was judged unlikely to be a major cause [PMID:35030251]. In G1E-ER4 cells, estradiol titrates nuclear GATA1. The poorly induced gene set matched mutant-level induction at a mean of 38.8 nM estradiol versus 59.5 nM for wild type. Reduced nuclear GATA1 therefore explains some, but not all, of the expression changes [PMID:35030251]. For R307H, Hetzer found in vitro "impaired DNA binding, absence of Ser310 phosphorylation and reduced GATA1/FOG1 affinity" in a de novo case with severe fetal anemia and no ADA data [PMID:35580337]. The genotype-phenotype relationship for R307H is therefore unsettled.

### Chromatin and epigenetic data

CUT&RUN in stage-matched R307C and healthy erythroblasts (day 6 and day 12 of culture) found about 70% to 80% of GATA1 peaks shared. Binding near the SLC4A1 promoter was comparable and the beta-globin locus control region enhancer was largely intact, but binding was significantly reduced at other erythroid loci, such as HBB [PMID:35030251]. The authors also saw "increased binding of the R307C mutant in specific regions", including the ADA locus, where expression was also elevated [PMID:35030251]. ChIP-seq in G1E cells showed loci with reduced, unchanged or increased occupancy, and 83% of occupancy changes matched the direction of expression change (binomial P < 2.2e-16) [PMID:35030251]. ATAC-seq in G1E cells showed delayed gain of accessibility at known GATA1 sites, and single-cell ATAC-seq in primary cells showed both decreases and increases [PMID:35030251]. An integrated analysis found concordant changes in occupancy, accessibility and expression at 498 sites (FDR <0.1) [PMID:35030251]. Accessibility changed less than occupancy or expression, suggesting altered binding on an already accessible landscape [PMID:35030251]. No motif, DNA-shape, histone-mark or neural-network feature distinguished the differentially bound sites [PMID:35030251].

### Molecular profiling and the rescue systems

In rescue experiments in primary R307C patient cells cultured toward the erythroid lineage, wild-type GATA1 gave 549 upregulated and 546 downregulated genes versus empty vector. The R307C/H mutants differed from wild type at 363 up- and 327 downregulated genes (adjusted P < .01), with R307C and R307H highly concordant [PMID:35030251]. Clusters H1 and H2 held genes not fully repressed (GATA2, KIT, RUNX1). Clusters H3 and H4 held terminal-maturation genes (heme metabolism, one-carbon metabolism, membrane proteins, hemoglobin) not properly induced [PMID:35030251]. "In line with elevated eADA levels", ADA mRNA was higher in mutant-transduced cells than with wild type or empty vector [PMID:35030251]. In the Gata1-null G1E complementation system, mutants induced Ter119 less than wild type; of 1213 genes upregulated by wild type, 138 were higher and 329 lower with mutants. Fold changes agreed between human and mouse cells (n = 226 genes) [PMID:35030251]. Single-cell RNA-seq of patient cells confirmed failure to upregulate terminal-maturation genes and to silence GATA2 and KIT [PMID:35030251].

### Historic cis-ADA branch and conflicts

Earlier kindreds were autosomal dominant, with 40- to 70-fold erythrocyte ADA (70- to 100-fold in the kindred of Chottiner) [PMID:3029177] and depleted RBC ATP; ADA was normal in B lymphoblasts, fibroblasts and granulocytes, and the reticulocyte ADA cDNA sequence was normal [PMID:2622927]. Reports disagree on the level of overexpression. One group concluded it "occurs at the mRNA level" [PMID:2752123], and a linkage study found increased steady-state mRNA of normal sequence [PMID:8213817]. Another verified that "Red cell ADA-specific activity was verified to be 70- to 100-fold normal levels", found no ADA gene amplification or major structural change, and found proband ADA mRNA "comparable in size and amount" to control. Translation of proband reticulocyte mRNA in a rabbit reticulocyte lysate yielded a band of approximately 42,000 apparent molecular weight absent from control translation products, and the authors concluded that "the increased ADA activity in red cells in this disorder results from the increased translation of an aberrant ADA mRNA" (human kindred, in vitro translation; abstract-level evidence) [PMID:3029177]; a Japanese case showed no mRNA increase [PMID:3164080]. All 11 affected people in one kindred carried an ADA allele with 12 TAAA repeats, versus none of 8 normal people, supporting a cis-acting mutation [PMID:8213817]. A proband promoter fragment gave about 2.6-fold higher CAT activity in K562 but not HL-60 or Raji cells [PMID:3164080]. Yet a 10.6 kb 5' flank and 12.3 kb first intron did not differ between normal and mutant alleles in erythroleukemia cells or in transgenic mice. The constructs drove tissue-specific CAT expression in the transgenic mice, "with 10(2)- to 10(4)-fold higher activity in the thymus", but CAT activity in erythrocytes and bone marrow of high-copy mice did not differ between normal and mutant alleles, and the authors suggested a mutation "at some distance from the gene" [PMID:7919352]. A distant lesion would fit a trans-acting GATA1 defect, but no source tests this.

### Purine salvage, cellular processes and metabolic changes

ADA deaminates adenosine to inosine, while adenosine kinase phosphorylates adenosine to AMP. Valentine and colleagues proposed that "the greatly increased activity of the former may interfere with nucleotide salvage via the latter" [PMID:836588]. Red-cell ATP was about half that of reticulocyte-rich blood [PMID:836588] and 64% of comparably reticulocyte-rich blood in the 85-fold patient, who was described as "suffering from severe hemolytic disease" [PMID:7139940], and the adenine nucleotide pool was 46% of normal in Miwa's proband [PMID:736030]. HPLC in the mild case showed ATP down 40% with other nucleotides normal [PMID:3949358]. Adenosine, inosine and adenosine kinase activity were not reported in these sources. ADA accumulates in precursors: younger red cells had twice the ADA of older cells, indicating increased synthesis despite increased peripheral degradation [PMID:7104226]. In mouse work on the GATA1 N terminus (not R307), PKM was identified as "a direct target of GATA1" [PMID:41587073]; this is not linked to ADA.

### Upstream versus downstream, immune involvement, tissue damage

Upstream is the GATA1 lesion with reduced nuclear GATA1 and misdirected chromatin occupancy. Downstream are altered terminal-erythroid transcription, high ADA, ATP depletion and hemolysis, which together produce chronic congenital hemolytic anemia [PMID:35030251]. Ludwig describes a "primary terminal erythroid defect", with early GATA1 functions "ostensibly" spared; mild thrombocytopenia was seen, attributed to impaired megakaryopoiesis or reticuloendothelial sequestration [PMID:35030251]. No immune involvement is reported; lymphocyte ADA was normal or nearly normal [PMID:736030]; [PMID:3164080]. Splenic foamy cells "essentially similar to Gaucher-like cells described in patients with thalassemia" were found in one patient, with accelerated red-cell destruction suggested as a contributing factor [PMID:4049543].

### Suggested ontology terms (suggestions, not source claims)

| Type | Term | Suggested ID |
|---|---|---|
| CL | erythrocyte | CL:0000232 |
| CL | reticulocyte | CL:0000558 |
| CL | erythroblast | CL:0000765 |
| CL | macrophage (splenic, inferred from foamy cells) | CL:0000235 |
| GO | purine ribonucleoside salvage | GO:0006166 |
| GO | adenosine deaminase activity | GO:0004000 |
| GO | adenosine kinase activity | GO:0004001 |
| GO | erythrocyte differentiation | GO:0030218 |
| GO | protein import into nucleus | GO:0006606 |
| GO | nucleus (UniProt GATA1 [UniProt:P15976]) | GO:0005634 |
| GO | RNA polymerase II cis-regulatory region sequence-specific DNA binding (UniProt [UniProt:P15976]) | GO:0000978 |
| CHEBI | adenosine | CHEBI:16335 |
| CHEBI | inosine | CHEBI:17596 |
| CHEBI | ATP | CHEBI:15422 |
| CHEBI | AMP | CHEBI:16027 |

Evidence-type labels: human genetics and clinical case/family studies; in vitro (primary patient cells, G1E and G1E-ER4 complementation, CUT&RUN, ChIP-seq, RNA-seq, scRNA-seq, ATAC-seq); computational prediction (PolyPhen-2, CADD, NLS prediction); model organism (Chen transgenic mice; Ling mouse); database (ClinVar, UniProt). No Gata1 R307 animal model is covered by the sources.
## 7. Anatomical Structures Affected

### Organ and system level

The affected system is blood and the hematopoietic system (suggested UBERON:0000178 blood; UBERON:0002390 hematopoietic system). Patients have a hemolytic anemia with "bone marrow erythroid hyperplasia with otherwise normal maturation of other blood cell lineages" [PMID:35030251]. The bone marrow (suggested UBERON:0002371) is therefore the site of compensatory erythropoiesis. Cultured bone-marrow erythroid colony cells from a patient made ADA at 11-fold the normal rate [PMID:7104226].

The spleen (suggested UBERON:0002106) is affected through red-cell clearance. Splenic histology in one patient showed foamy cells "essentially similar to Gaucher-like cells described in patients with thalassemia" [PMID:4049543]. That is a single-patient finding. HPO annotations for OMIM:301083 list hyperbilirubinemia, sourced to a single case [PMID:3164080], which would, by inference, reflect a biliary or hepatic bilirubin load from hemolysis (liver suggested UBERON:0002107). Liver and biliary involvement beyond this annotation is not available or not reported for this disease on the cards. The 1/1 frequency rests on one patient [OMIM:301083].

### Tissue and cell level

The primary cell types are erythrocytes (suggested CL:0000232), reticulocytes (suggested CL:0000558) and erythroid precursors (erythroblast, suggested CL:0000765), where ADA overproduction occurs. The red cells show stomatocytosis in one case [PMID:736030], and the HPO annotations list stomatocytosis, reduced erythrocyte ATP and reticulocytosis [OMIM:301083]. The ADA rise is erythroid-restricted: ADA was normal in B lymphoblasts, skin fibroblasts and granulocytes [PMID:2622927], and lymphocyte ADA was normal or nearly normal [PMID:3164080]; [PMID:736030]. Splenic macrophages (suggested CL:0000235) are implicated only by inference from the foamy-cell histology.

### Subcellular level

GATA1 is a nuclear transcription factor, and UniProt lists the nucleus as its location (suggested GO:0005634, annotated IDA in UniProt) [UniProt:P15976]. The R307C/H variants "partially impairing nuclear localization" [PMID:35030251]. ADA is a soluble enzyme, so cytosol (suggested GO:0005829) is the expected location. The cards do not state the location of ADA, so this is a suggestion only. Mitochondrial or membrane involvement is not available or not reported for this disease.

### Lateralization and other sites

Lateralization is not applicable. Not available / not reported for this disease: involvement of other organs such as brain, heart or kidney. The Hetzer R307H case also showed macrothrombocytopenia [PMID:35580337], but this was not reported in the Ludwig families, and the megakaryocytic lineage was not described as affected there [PMID:35030251].
## 8. Temporal Development

### Onset
Onset is described as early. MedGen's CNSHA9 definition gives onset of mild to moderate red-cell anemia "soon after birth or in childhood" [URL:https://www.ncbi.nlm.nih.gov/medgen/400240]. Individual cases fit this. The 10-year-old Japanese proband of Kanno et al. "had an episode of erythroblastosis fetalis during the perinatal period" [PMID:3164080]. Hetzer et al. report a boy with a de novo GATA1 R307H variant and "severe fetal anemia"; that report contains no ADA measurement and is not described as this family-type disease, so it extends the R307H phenotype rather than confirming it [PMID:35580337].

Diagnosis, however, was often much later. The Miwa proband was a 38-year-old Japanese man [PMID:736030]. Ogura et al. report a new 18-year-old Japanese proband [DOI:10.1182/blood.V128.22.400.400]. The Pérignon and Kanno probands were 10 years old [PMID:7139940] [PMID:3164080]. The Valentine kindred was affected across three generations (12 members), but the cards give no age at onset or age at diagnosis for individual affected relatives [PMID:836588]. Orphanet records no average age of onset (the AverageAgeOfOnsetList is empty) [ORPHA:99138].

### Progression and course
No longitudinal data are on the cards. No natural-history cohort, serial hemoglobin series, or published follow-up is available. What the cards show is the following. Fujii et al. found that younger red cells had twice the ADA activity of older cells, with ADA synthesis in cultured erythroid colony cells 11-fold greater than normal (single patient) [PMID:7104226]. Red-cell survival is shortened: the Miwa proband had a 51Cr red-cell half-life of 12 days [PMID:736030]. The Ludwig families showed "shortened RBC lifespan" with increased reticulocyte production and bone marrow erythroid hyperplasia [PMID:35030251]. The picture is of chronic compensated hemolysis, and MONDO calls the anemia "mild, chronic" [MONDO:0020458]. Paglia's review describes the hemolytic syndrome as ranging "from mild or subclinical in the adenosine deaminase defect" [PMID:7186478]. These sources do not report the course over years in individual patients, so "chronic, lifelong" is an inference from the biochemical and family data, not a documented observation.

### Variability and non-progression
Severity varies. Carriers with raised ADA can be clinically normal: the Miwa mother had a 4-fold ADA increase and "The mother was hematologically normal." [PMID:736030] Ludwig's carrier mothers had mildly elevated eADA [PMID:35030251], and the mother in the Ogura family had ADA 7.40 IU/gHb while the proband had 39.7 IU/gHb [DOI:10.1182/blood.V128.22.400.400].

### Stages, remission and critical periods
- **Stages:** no staging system is defined. Not available / not reported for this disease.
- **Remission or spontaneous resolution:** Not available / not reported for this disease.
- **Critical periods:** the perinatal period is the only one with case support (erythroblastosis fetalis in one case [PMID:3164080]; fetal anemia in the Hetzer case without ADA data [PMID:35580337]). Ogura describes low birth weight in both cases they discuss [DOI:10.1182/blood.V128.22.400.400]. Beyond these single cases, no sources describe how intrauterine anemia relates to later disease.
- **Treatment-related change over time (transfusion, splenectomy):** per-family transfusion and splenectomy details are not in the retrieved text of Ludwig 2022 (only in its Figure 1B) [PMID:35030251]; this section cannot report them.
## 9. Inheritance and Population

### Epidemiology and number of reports
Prevalence and incidence are unknown. Orphanet records no prevalence and no average age of onset for ORPHA:99138 [ORPHA:99138]. The disease is very rare judged by the number of reports. In 2016 Ogura et al. wrote that "To date, only four independent families have been reported" [DOI:10.1182/blood.V128.22.400.400]. Ludwig et al. (2022) identified GATA1 R307C/H in "3 families with congenital hemolytic anemia" (exome and targeted-panel sequencing) [PMID:35030251]. Figure 1C compares eADA in healthy controls (n = 21), suspected carriers (n = 2) and cases (n = 3) [PMID:35030251]. The largest pedigree is Valentine's, with 12 affected members over three generations [PMID:836588]. Because Ludwig re-studied earlier families (below), the 3 families overlap with earlier reports and the counts should not be summed. No definitive total of patients can be derived from these sources.

### Mode of inheritance: conflicting sources
The older literature and Orphanet say autosomal dominant. Valentine described a "dominantly transmitted disorder" [PMID:836588]. Chottiner et al. studied a kindred with "an autosomal dominant form of chronic hemolytic anemia" and 40- to 70-fold ADA elevation [PMID:2622927]. Chen et al. concluded that the trait "is inherited as an autosomal dominant trait" and, from an Alu-linked TAAA repeat, that it arises from a cis-acting mutation near the ADA gene. All 11 affected individuals had an ADA allele with 12 TAAA repeats, and none of 8 normal individuals did [PMID:8213817]. Orphanet lists "Autosomal dominant" [ORPHA:99138].

Newer sources say X-linked. MONDO lists X-linked recessive inheritance (HP:0001419) with GATA1 as causal gene [MONDO:0020458]. HPO annotates OMIM:301083 with X-linked recessive inheritance, sourced to PMID:35030251 [OMIM:301083]. Ludwig et al. describe "X-linked inheritance of this hemolytic anemia" in the families studied and say the variants "cause a rare form of X-linked inherited hemolytic anemia" [PMID:35030251].

The earlier reports were themselves inconsistent. Ludwig describes the original description (Valentine et al. 1977) as having "an apparent autosomal dominant mode of inheritance", Miwa's family as having "possible X-linked inheritance", Pérignon's as having "potential autosomal dominant inheritance", and the authors' own earlier family as having "apparent X-linked inheritance" [PMID:35030251]. These sources do not reconcile the Chottiner/Chen cis-acting ADA-locus conclusion with GATA1 variants. The Chen abstract does not say whether its families overlap with Ludwig's [PMID:8213817]. None of them states whether male-to-male transmission was seen, so none is claimed.

### Which earlier families Ludwig re-studied
Ludwig states that it describes X-linked inheritance "in families we and others have previously described" and cites three references there, 20, 22 and 25 [PMID:35030251]. In the same text ref 20 is Miwa et al. (the "family with possible X-linked inheritance") and ref 22 is "a distinct family with apparent X-linked inheritance by our groups" [PMID:35030251]. Ref 25 is cited as a previous description, but the text available here does not say whose family it is. Pérignon (ref 21) and the original description (ref 19) are discussed as earlier cases but are not in the 20/22/25 list. Whether either was re-studied therefore cannot be established from the text, and the text does not map the 3 families one-to-one onto the earlier reports [PMID:35030251]. Separately, Ogura et al. found the identical GATA1 missense change in "a previously reported case of ADA overproduction", whose identity the abstract does not give [DOI:10.1182/blood.V128.22.400.400].

### Variant nomenclature and population constraint
Ludwig gives the variants as p.R307C (chrX:48652248 C>T, hg19) and p.R307H (chrX:48652249 G>A, hg19) [PMID:35030251]. ClinVar records R307C as NM_002049.4:c.919C>T (VCV000373400; OMIM allelic variant 305371.0012; GRCh38 chrX:48793841) [URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/373400/] and R307H as c.920G>A (VCV001399872; OMIM 305371.0013; GRCh38 chrX:48793842) [URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/1399872/]. Both are classed "Uncertain significance" in ClinVar, a classification that conflicts with Ludwig's causal interpretation [URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/373400/]. Ludwig found both predicted damaging (PolyPhen-2 0.998; CADD PHRED >30) and located "in a region belonging to the 97th highest percentile of constrained coding regions in the genome", and found no variants within residues 297-317 in gnomAD v2.1.1 [PMID:35030251]. The Figure 1D legend says the R307 region is depleted for variants, indicating coding constraint [PMID:35030251]. No carrier frequency is given in the sources.

### Functional evidence supporting X-linked GATA1 causation
Ludwig's functional work (human primary cells and mouse cell lines, not patient cohorts) supports the GATA1 attribution. Bone-marrow cells from an R307C patient showed impaired erythroid differentiation and reduced proliferation in culture [PMID:35030251]. The authors used "Complementary G1E and G1E-ER4 cells" in lentiviral complementation: Gata1-null G1E cells and a G1E-ER4 subclone with estradiol-activated GATA1 [PMID:35030251]. R307C/H partially disrupted a predicted nuclear localisation signal and gave a "40% reduction of GATA1 in the nucleus" [PMID:35030251]. RNA-seq of patient cells rescued with wild-type or mutant GATA1 showed higher ADA mRNA with the mutants, consistent with elevated eADA [PMID:35030251]. Single-cell RNA-seq and ATAC-seq, and CUT&RUN in patient and control erythroblasts, showed altered occupancy, including increased R307C binding in the ADA locus. ChIP-seq in G1E cells was concordant with expression changes (83%) [PMID:35030251]. Co-immunoprecipitation and mass spectrometry found 18 differentially bound proteins of 939, including depleted GZF1, but Gzf1 repression did not affect Ter119 upregulation, so the authors judged loss of GZF1 interaction unlikely to be a major cause [PMID:35030251].

### Penetrance, expressivity and carrier females
Ludwig reports that "all patients had high RBC erythrocyte adenosine deaminase (eADA) levels" and that "the mothers in the cases seemed to have mildly elevated eADA" (numeric values are in a figure, not in the text) [PMID:35030251]. In the Ogura family the proband was hemizygous and the mother heterozygous. She had ADA 7.40 IU/gHb and the father was normal [DOI:10.1182/blood.V128.22.400.400]. Miwa's mother had 4-fold ADA elevation but "was hematologically normal" [PMID:736030]. MedGen says carrier females "may show elevated erythrocyte ADA or mild features" [URL:https://www.ncbi.nlm.nih.gov/medgen/400240]. Expressivity in affected males varies by ADA fold-increase: 40-fold [PMID:736030], 45- to 70-fold [PMID:836588], 85-fold [PMID:7139940], 110-fold [PMID:3164080], and over 30-fold in the Ogura proband [DOI:10.1182/blood.V128.22.400.400].

### De novo occurrence, founder effect, consanguinity
Hetzer et al. report a de novo hemizygous GATA1 R307H (c.920G>A) in a boy with severe fetal anemia, with no ADA measurements [PMID:35580337]. This shows R307H can arise de novo, but not that the ADA-overproduction phenotype does. Germline mosaicism, anticipation, founder effect and consanguinity are not reported, and haplotype sharing among the families is not assessed in the available text.

### Geography, sex and age
Miwa's [PMID:736030], Kanno's [PMID:3164080] and Ogura's [DOI:10.1182/blood.V128.22.400.400] probands were Japanese. The text available here does not give the nationality of the Valentine, Pérignon or Ludwig families. Males are "preferentially affected" [URL:https://www.ncbi.nlm.nih.gov/medgen/400240], but no sex ratio is reported. Proband ages at report were 10 years (Pérignon [PMID:7139940]; Kanno [PMID:3164080]), 18 years (Ogura [DOI:10.1182/blood.V128.22.400.400]) and 38 years (Miwa [PMID:736030]). No population age distribution is available.
## 10. Diagnostics

### Clinical criteria

No standardized diagnostic criteria for this disease are present in the cards. MONDO, Orphanet and MedGen give descriptive definitions only (mild chronic hemolytic anemia with highly elevated red-cell ADA) [MONDO:0020458] [ORPHA:99138]. The practical pathway is the general one for red-cell enzymopathies. Luzzatto recommends four steps: "(1) recognizing chronic hemolytic anemia; (2) excluding acquired causes; (3) excluding hemoglobinopathies and membranopathies; (4) pinpointing which red blood cell enzyme is deficient" [PMID:34889365]. A DNA gene panel "can combine steps 3 and 4" [PMID:34889365]. That review addresses deficiencies, and nothing on the cards describes a step for enzyme excess.

### Laboratory tests and biomarkers

**Erythrocyte ADA activity** is the key biomarker. Fold-increases in reported probands were 30- to 110-fold: 45-70-fold [PMID:836588], 40-fold [PMID:736030], 85-fold [PMID:7139940], 110-fold [PMID:3164080], and 39.7 IU/gHb ("over 30-fold") [DOI:10.1182/blood.V128.22.400.400]. Pérignon showed the extra activity is "a catalytically and immunologically normal enzyme" in abnormal amount, so assays need not look for structural variants [PMID:7139940]. In Ludwig 2022, eADA was plotted for controls (n = 21), suspected carriers (n = 2) and cases (n = 3), and "all patients had high RBC erythrocyte adenosine deaminase (eADA) levels"; carrier mothers were mildly elevated [PMID:35030251]. Numeric values are only in the figure and are not available to me.

**Assay method.** A multiplex UPLC-MS/MS assay measures six erythrocyte enzymes, including ADA, G6PD, PK, P5N, HK and TPI, in under 5 minutes; intra- and inter-assay CVs were 2.5-12.1% and 2.9-14.3% [PMID:28600963]. It was tested on 83 normal individuals and 13 patients with suspected enzymopathy. The patients showed consistently lower activities, and the card reports no ADA-excess cases, so its use for this disease is untested [PMID:28600963]. The older spectrophotometric methods used in the original reports are not described in the cards.

**Other red-cell tests.** Red-cell ATP was low in the classic families: about half of reticulocyte-rich blood [PMID:836588], 64% [PMID:3164080], and 628 nmoles/ml with adenine nucleotide pool at 46% of normal [PMID:736030]. Reticulocyte-matched comparison is therefore appropriate. Chromium-51 red-cell survival was used in the Miwa proband, with half-life 12 days [PMID:736030]. Stomatocytosis on the smear [PMID:736030] and lymphocyte ADA within the normal range [PMID:3164080] help to show that the overproduction is erythroid-restricted. A general hemolysis workup is subject to confounders: blood loss, nutrient deficiency, alloimmunization, infection, and coexisting autoimmune hemolytic anemia or PNH [PMID:34627331]. Ludwig's group did a workup "for typical causes of hemolysis," including RBC membrane and enzyme disorders, and it "was unrevealing" before genomic sequencing [PMID:35030251]. The hemolysis workup is thus diagnostic by exclusion, and it was eADA together with genetic testing that identified the disease.

**eADA as a DBA biomarker.** eADA is also used in Diamond-Blackfan anemia. In a cohort of DBA and other inherited bone marrow failure patients, it had "a sensitivity of 84%, specificity 95%, and positive and negative predictive values of 91%" [PMID:23252420]. 16% of classical clinical DBA patients had normal eADA, and eADA was not associated with age, gender or other hematological parameters [PMID:23252420]. A Japanese study of 14 DBA patients found about 80% with elevated ADA [PMID:34526430]. These performance figures are for DBA, not for the present disease; no sensitivity or specificity for ADA-overproduction hemolytic anemia is reported.

### Genetic testing

**Single gene / targeted.** The causal gene is GATA1 (HGNC:4170), X-linked recessive in HPO/MONDO [MONDO:0020458] [OMIM:301083]. Ludwig 2022 found p.R307C (chrX:48652248 C>T) and p.R307H (chrX:48652249 G>A, hg19) in 3 families by exome and targeted panel sequencing. Predictions were PolyPhen-2 0.998 and CADD PHRED >30, and no gnomAD variants were seen in residues 297-317 [PMID:35030251]. Ogura used targeted capture of 67 congenital-anemia genes and found no structural ADA gene mutation but GATA1 c.920G>A, p.R307H, hemizygous in the proband and heterozygous in the mother [DOI:10.1182/blood.V128.22.400.400]. The same variant arose de novo in a fetal-anemia case found by exome sequencing (Hetzer), where no ADA was measured [PMID:35580337]. The older work on ADA structure reported: "No gene amplification or gene rearrangement was found by Southern blot analysis" [PMID:3164080] and no raised ADA mRNA by dot blot, with a promoter fragment from the patient giving about 2.6-fold higher CAT activity in K562 but not HL-60 or Raji cells [PMID:3164080]. Together these show that the older cis-acting ADA-locus view and the GATA1 view are not reconciled in the cards. Ludwig re-studied families previously described (refs 20, 22, 25), which is evidence that older kindreds can be reclassified by sequencing [PMID:35030251].

**Panels and yield.** Panels for hereditary anemia have good yield in general. A meta-analysis of 10 studies (885 patients with congenital hemolytic anemia) gave a pooled NGS detection rate of 44.3% (95% CI 32.4-56.3%), 51.0% with family history versus 16.9% in sporadic cases, and 26.7% for enzymatic disorders [PMID:41217551]. Five core genes (SPTB, PKLR, ANK1, SLC4A1, SPTA1) accounted for 76.82% of mutations, and GATA1 is not among them [PMID:41217551]. Single cohorts reported 64.9% with 34- then 71-gene panels (74 probands) [PMID:29396846] and 84% with an 86-gene panel (155 patients) [PMID:34201899]. Russo found that multi-gene analysis changed the original clinical diagnosis in 45.8% [PMID:29396846]. Whether any of these panels included GATA1 is not stated in the cards. Enzyme assay alone gave false negative/positive results in PK deficiency; combining enzyme assay and DNA "minimises false negative/positive results" [DOI:10.1111/bjh.17483].

**Exome/genome and omics.** Upfront whole-genome and transcriptome sequencing in 237 patients with suspected inherited bone marrow failure gave a molecular diagnosis in 87 (36.7%), and "targeted panels or whole exome sequencing incompletely captures the spectrum of pathogenic variation" [DOI:10.1182/blood.2026035448]. This cohort was not selected for ADA overproduction. Proteome cross-analysis was applied in DBA RBCs [PMID:34526430]; no omics diagnostics for this disease are reported. Chromosomal microarray, karyotype, FISH, mtDNA and repeat-expansion testing: not available / not reported for this disease, and no card suggests they apply.

### Differential diagnosis

- **Diamond-Blackfan anemia:** eADA is elevated in about 80% of examined patients [PMID:34526430], so raised eADA does not separate DBA from this disease; DBA differs by ribosomal-protein gene mutations (24 genes) and the DBA mechanism involves defective GATA1 translation [DOI:10.1016/j.bcmd.2024.102838]. An RPS7 variant family had mild anemia and increased eADA in the patient and two asymptomatic relatives, so eADA does not distinguish carriers from patients [PMID:35871033].
- **Other GATA1 disorders:** R216Q causes X-linked thrombocytopenia with thalassemia (XLTT) and other FOG-1-face variants cause dyserythropoietic anemia with thrombocytopenia; both share "mild dyserythropoiesis, red cell hemolysis" and macrothrombocytopenia [PMID:14691578]. GATA1 R216W caused X-linked congenital erythropoietic porphyria with "misleading hematological phenotypes" [PMID:25251786]. R307H in Hetzer's case produced severe fetal anemia with macrothrombocytopenia [PMID:35580337]. Because these GATA1 phenotypes overlap with R307 disease, thrombocytopenia alone does not exclude it; both Ogura cases had slightly decreased platelets [DOI:10.1182/blood.V128.22.400.400].
- **Red-cell enzymopathies:** G6PD and PK are the most common; pyrimidine 5'-nucleotidase deficiency is among ultra-rare defects [PMID:34627331]. Paglia grouped hyperactive ADA with adenylate kinase and pyrimidine nucleotidase deficiency as the principal nucleotide-metabolism enzyme defects [PMID:7186478]. Membrane disorders (hereditary spherocytosis, elliptocytosis, stomatocytosis) also enter the differential [PMID:34627331]. Multi-locus inheritance (15%, 23/155) can mimic hereditary spherocytosis [PMID:34201899].
- **Acquired or isolated eADA elevation:** a 17-fold rise occurred in primary acquired sideroblastic anemia, with normal adenine nucleotides [PMID:3348207]. A 4-fold increase occurred without hemolytic anemia [PMID:3949358]. Thus eADA elevation alone is neither specific nor sufficient; ATP, hemolysis and genotype are needed.

### Screening and cascade testing

Newborn screening: not available / not reported for this disease. Cascade testing is not described in any card. Evidence that bears on it is indirect: carrier mothers can have mildly elevated eADA, as in Ludwig 2022 and Ogura (7.40 IU/gHb) [PMID:35030251] [DOI:10.1182/blood.V128.22.400.400], but Miwa's mother with 4-fold ADA was hematologically normal [PMID:736030]. Where a GATA1 R307 variant is found, testing of maternal female relatives by genotype is consistent with X-linked inheritance, but this is my inference, not a finding in the cards. Orphanet lists autosomal dominant inheritance, which would imply a different recurrence logic, so the conflict should be flagged in any counselling note [ORPHA:99138].
## 11. Outcome/Prognosis

### Survival, life expectancy and mortality
Not available / not reported for this disease. None of the cards gives survival, age at death or mortality data for erythrocyte ADA overproduction or for the GATA1 p.R307C/H families. Orphanet records no average age of onset and no prevalence for ORPHA:99138 [ORPHA:99138]. The Ludwig 2022 text retrieved for the cards does not contain per-family haemoglobin, transfusion requirement or splenectomy status; these appear only in a figure [PMID:35030251].

### Clinical course and morbidity
Severity is variable, from subclinical to severe, and the sources disagree; the descriptions come from small series and a review. The milder end is the better documented. A 1982 review states that hyperactive-ADA haemolysis is of "variable severity ranging from mild or subclinical in the adenosine deaminase defect to severe in adenylate kinase deficiency" [PMID:7186478] (review evidence). In contrast, Pérignon et al. describe the 85-fold-ADA 10-year-old boy as "suffering from severe hemolytic disease" [PMID:7139940] (single human case study), so the "mild or subclinical" description does not hold for every reported patient. Orphanet describes "mild, chronic hemolytic anemia" with reticulocytosis, splenomegaly and mild hyperbilirubinaemia [ORPHA:99138]. MedGen/OMIM-derived text (database record) describes CNSHA9 as mild to moderate red-cell anaemia from soon after birth or in childhood, and lists additional features that may include low birth weight, thrombocytopenia, hypospadias and splenomegaly [URL:https://www.ncbi.nlm.nih.gov/medgen/400240]. Suggested HPO terms (suggestions, not source claims): Hemolytic anemia HP:0001878; Splenomegaly HP:0001744; Reticulocytosis HP:0001923; Thrombocytopenia HP:0001873.

The 12-member dominant kindred of Valentine et al. (human clinical, three generations) established that the disease was familial and clinically expressed, with red-cell ATP "about half that of comparably reticulocyte-rich blood" [PMID:836588]. The Japanese proband of Miwa et al., a 38-year-old man, had red-cell ADA 40-fold raised, ATP 628 nmol/ml (normal 1,010-1,550), a 51Cr red-cell half-life of 12 days and moderate stomatocytosis [PMID:736030]. A 10-year-old Japanese boy with a 110-fold ADA increase had had erythroblastosis fetalis in the perinatal period [PMID:3164080].

### Complications
Haemolysis-related findings are the best documented. Shortened red-cell lifespan, reticulocytosis and erythroid hyperplasia are recorded in the GATA1 R307C/H families, with otherwise normal maturation of other lineages [PMID:35030251]. Fujii et al. found, in one patient, younger red cells with twice the ADA activity of older cells and 11-fold greater ADA synthesis in cultured erythroid colonies [PMID:7104226]. In splenic tissue from one patient, foamy cells were "essentially similar to Gaucher-like cells described in patients with thalassemia", and accelerated red-cell destruction was suggested as one factor in their development [PMID:4049543] (single-patient histology).

Fetal anaemia is a further, more severe presentation. A de novo hemizygous GATA1 p.R307H variant was reported in a boy with severe fetal anaemia, sustained macrothrombocytopenia and megaloblastic features [PMID:35580337] (human case report plus in vitro work). That case had no ADA measurement and was not described as a hereditary haemolytic anaemia family, so its link to eADA overproduction is unestablished. It does show that R307H can produce a more severe, multilineage phenotype than the haemolysis-only families. Severe outcomes such as transfusion-dependent pancytopenia [PMID:37460606] and thrombotic-microangiopathy-like acute kidney injury [PMID:42149207] are reported for other GATA1 variants and should not be attributed to this disease.

### Heterozygous carriers
Carrier mothers show mildly elevated eADA in the GATA1 families [PMID:35030251]. In the older Japanese family, the mother with a 4-fold increase was "hematologically normal" [PMID:736030]. Carrier-female prognosis is therefore generally benign on the available evidence, though numbers are very small.

### Recovery potential
Not available / not reported for this disease.

### Prognostic factors and biomarkers
No validated prognostic factor is documented. Red-cell ADA activity is the diagnostic marker: 40- to 110-fold in probands across reports [PMID:736030] [PMID:3164080], 85-fold [PMID:7139940], 70- to 100-fold [PMID:3029177] and 45-70-fold in the original kindred [PMID:6254919]. Whether the level predicts severity is not established: the 85-fold patient was described as severely affected [PMID:7139940], whereas the 40-fold proband was an adult with a 12-day red-cell half-life [PMID:736030], and the sources do not compare them. Red-cell ATP is reduced in these cases [PMID:836588]. The variant (R307C versus R307H) may modify severity, since R307H is associated with fetal anaemia in one case [PMID:35580337], but this is a single observation.

### Quality of life
Not available / not reported for this disease.

### Source conflicts
Inheritance is recorded as autosomal dominant by Orphanet [ORPHA:99138] and by the original kindred reports, but as X-linked in Ludwig 2022 [PMID:35030251]. This matters for prognosis, because it governs which relatives are at risk.
## 12. Treatment

### Disease-specific pharmacotherapy
Not available / not reported for this disease. No card describes a drug, enzyme inhibitor, nucleotide-salvage supplement or other pharmacological therapy for erythrocyte ADA overproduction. A review abstract of the purine disorders gives no treatment, splenectomy or prognosis data for the dominantly transmitted ADA-overproduction anaemia [PMID:6254919]. Valentine et al. proposed that the very high ADA activity "may interfere with nucleotide salvage via the latter" (adenosine kinase) [PMID:836588]. This is an untested mechanistic hypothesis and is not a documented therapeutic target.

### Pharmacogenomics
Not available / not reported for this disease.

### Supportive care
No card documents transfusion, folate supplementation, iron chelation or any other supportive regimen in a patient with ADA-overproduction haemolysis or the GATA1 R307C/H families. The Ludwig 2022 text retrieved for the cards does not contain transfusion requirement; it is only in a figure [PMID:35030251]. The disease is described as mild to moderate anaemia (database record) [URL:https://www.ncbi.nlm.nih.gov/medgen/400240] or "mild, chronic hemolytic anemia" [ORPHA:99138], and the older literature calls it "mild or subclinical" in some patients [PMID:7186478]. The clinical picture therefore does not suggest routine transfusion dependence, but no card states this. Transfusion dependence is documented only for other GATA1 variants: a 6-year-old boy with a hemizygous GATA1 c.1019delG variant was "diagnosed to have transfusion-dependent anaemia" [PMID:38961467] from the age of 3 years, and twin brothers with transfusion-dependent pancytopenia carried a maternally inherited GATA1 variant [PMID:37460606].

A general diagnostic review recommends first excluding acquired causes, hemoglobinopathies and membranopathies before pinpointing the deficient enzyme, with DNA gene-panel testing able to combine steps [PMID:34889365]. Confounders such as blood loss, nutrient deficiency, alloimmunization, infection and coexisting autoimmune haemolysis or PNH may complicate the work-up [PMID:34627331]. These apply to any treatment decision for a suspected enzymopathy.

### Surgical management: splenectomy
No card reports splenectomy, or its effect on haemoglobin, in a patient with this disease. Splenomegaly is listed as a feature [URL:https://www.ncbi.nlm.nih.gov/medgen/400240] and splenic foamy cells were described histologically in one patient [PMID:4049543], but that card does not say how the tissue was obtained. Ludwig 2022 splenectomy status is not in the retrieved text [PMID:35030251]. Splenectomy benefit is unknown.

Perioperative lesson from another GATA1 defect: an 11-year-old boy with a GATA1 defect and a congenital heart defect (case report) had ventricular septal defect repair, and the authors warn that a "GATA-1 defect may complicate medical interventions due to excessive bleeding and partial or complete bone marrow failure" [PMID:22915449]. Maintaining platelets at 100 G/L and EXTEM-MCF above 50 mm "allowed repair of the congenital heart defect without bleeding or hematological complications" [PMID:22915449]. Anaemia and thrombocytopenia persisted afterwards [PMID:22915449]. This patient was not reported as having eADA overproduction; the lesson is relevant mainly to GATA1 carriers with thrombocytopenia, which is a listed but non-universal feature of CNSHA9 [URL:https://www.ncbi.nlm.nih.gov/medgen/400240].

### Advanced therapeutics
**Haematopoietic stem cell transplantation.** None is reported for this disease. In other GATA1 cytopenias, HSCT is described as "a healing therapeutic choice for GRC patients" [PMID:38961467]. Haploidentical HSCT with the father as donor led to successful haematopoietic reconstruction in twin brothers with GATA1-related pancytopenia, after early acute graft-versus-host disease, haemorrhagic cystitis and viral infection; the authors claim the twins were cured, with only 3 months of follow-up and n=2 [PMID:37460606]. A general review states red-cell enzymopathies are "in principle amenable to hematopoietic stem cell transplantation and gene therapy/gene editing" [PMID:34889365]; this is a general statement, not evidence for this disease.

**Gene therapy.** Nothing exists for this disease. A preclinical (in vitro, patient samples and models) lentiviral vector with erythroid-restricted GATA1 expression augmented erythropoiesis in Diamond-Blackfan anaemia, where ribosomal defects cause inefficient GATA1 translation; it showed no sign of premalignant clonal expansion preclinically, and a first-in-human DBA trial was proposed [PMID:39532107]. This addresses GATA1 under-translation, not the missense, nuclear-localisation and chromatin-occupancy defect of R307C/H [PMID:35030251], so its relevance is speculative.

### Experimental trials
No interventional trial for this disease was found in the cards. The NIH natural-history study NCT06092346 is recruiting and observational, with annual clinic visits and no treatment intervention [URL:https://clinicaltrials.gov/study/NCT06092346]. Its registered conditions include UMPH1 deficiency (NT5C3A), and no eADA-overproduction condition is listed there [URL:https://clinicaltrials.gov/study/NCT06092346]. It is therefore not specific to this disease.

### Outcomes and strategy
Treatment outcome data specific to this disease are not available. For a mild, compensated presentation, the evidence supports observation and diagnosis-confirmation (eADA assay plus GATA1 sequencing). The more intensive options (HSCT, transfusion programmes, perioperative platelet support) are documented only in other GATA1 phenotypes and would need individual judgement.

### Suggested NCIT terms for interventions (suggestions, not source claims)
Suggested term names only; I am not confident enough in the NCIT identifiers to give them, so check them against NCIT: Red Blood Cell Transfusion; Splenectomy; Hematopoietic Stem Cell Transplantation; Genetic Counseling; Preimplantation Genetic Testing; Gene Therapy; Folic Acid (supplement; not documented for this disease).
## 13. Prevention

### Primary prevention
No disease-specific primary prevention exists in the cards. The one documented reproductive option comes from another GATA1 disorder: a family whose son had a hemizygous GATA1 c.1019delG variant inherited from his mother used next-generation-sequencing-based preimplantation genetic testing for aneuploidy, the target mutation and HLA type; "There were 3 embryos HLA-matched to the proband", and a mosaic embryo was transferred, leading to a healthy HLA-compatible baby [PMID:38961467] (case report). The authors regard NGS-based PGT-HLA as valuable for GATA1-related cytopenia [PMID:38961467]. No card reports PGT for R307C/H or ADA-overproduction families.

### Genetic counselling and inheritance
The inheritance model is contested. Ludwig et al. report X-linked inheritance in R307C/H families, with carrier mothers having mildly elevated eADA [PMID:35030251]. MedGen states that males are preferentially affected and carrier females "may show elevated erythrocyte ADA or mild features" [URL:https://www.ncbi.nlm.nih.gov/medgen/400240]. Earlier reports described the disease as dominantly transmitted, including the 12-member, three-generation kindred [PMID:836588] [PMID:6254919], and Ludwig et al. note an "apparent autosomal dominant mode of inheritance" in the original description [PMID:35030251]. Orphanet still lists autosomal dominant inheritance [ORPHA:99138]. Counselling should therefore follow the GATA1 X-linked model for families with a confirmed R307C/H variant. The standard X-linked risks (a carrier mother has a 50% risk of an affected son and a 50% risk of a carrier daughter) are general genetics and are not stated on a card; I have not cited them. In the Japanese family, the mother of the proband had a 4-fold ADA increase and was haematologically normal, while the father had normal ADA [PMID:736030]. For a GATA1 family with a different variant, the authors' family survey "confirmed that GATA1 mutation-related pancytopenia is an X-linked recessive genetic disorder" [PMID:37460606]. GATA1 variants can also arise de novo, as in the R307H fetal anaemia case [PMID:35580337], so a negative family history does not exclude risk. Whether the older ADA-locus (cis-acting) families would be explained by GATA1 variants is not resolved in these cards; one 110-fold case showed no ADA gene amplification or rearrangement, and a patient ADA 5' promoter fragment gave about 2.6-fold higher CAT activity in K562 cells only [PMID:3164080] (in vitro). Counselling for such families should state that the cause is unconfirmed.

### Secondary prevention: cascade testing and screening
No card describes a formal screening programme. The data suggest the following. Carrier mothers had "mildly elevated eADA" [PMID:35030251], so eADA assay of maternal relatives can serve as a biochemical adjunct, although the eADA distribution comes from only 2 suspected carriers against 21 controls [PMID:35030251]. Given overlap with other congenital haemolytic anaemias, GATA1 sequencing or a gene panel is a reasonable diagnostic route [PMID:34889365]. The Ludwig 2022 text reports that earlier haemolysis work-up was unrevealing [PMID:35030251]; in practice, ADA activity needs to be requested specifically. Offering cascade testing by variant analysis to at-risk relatives is a suggested practice, not a documented programme.

### Tertiary prevention (complications)
No disease-specific guidance. The perioperative report in a GATA1 patient suggests that platelet and viscoelastic targets (platelets 100 G/L, EXTEM-MCF >50 mm) prevented bleeding during cardiac surgery [PMID:22915449]. Whether this applies to eADA overproduction patients without thrombocytopenia is unknown. Surveillance for splenic or other complications is not described.

### Immunization, behavioural, prophylaxis, public health
Immunization: not applicable / not reported. Behavioural or lifestyle prevention: not available / not reported. Drug or nutritional prophylaxis: not documented. Public health measures: none; Orphanet records no prevalence [ORPHA:99138].
## 14. Other Species / Natural Disease

### Taxonomy and orthologs
The causal gene, human GATA1 (HGNC:4170), is on Xp11.23 [HGNC:4170] and has NCBI Gene ID 2623 (taxon 9606) [NCBIGene:2623]. NCBI Gene records exist for orthologs in the species below (Gene ID, taxon, from one NCBI esummary fetch). Orthology is inferred from the matching gene symbol in these records; the cards contain no formal orthology-assertion source.

| Species | Gene | NCBI Gene ID | NCBI Taxon ID | Notes from the record |
|---|---|---|---|---|
| Mouse | Gata1 | 14460 [NCBIGene:14460] | 10090 | X chromosome; MGI:95661 [MGI:95661] |
| Rat | Gata1 | 25172 [NCBIGene:25172] | 10116 | map location Xq12 |
| Zebrafish | gata1a (alias gata1) | 30481 [NCBIGene:30481] | 7955 | chromosome 11 |
| Dog (*Canis lupus familiaris*) | GATA1 | 480906 [NCBIGene:480906] | 9615 | no NCBI summary text |
| Cat (*Felis catus*) | GATA1 | 101096209 [NCBIGene:101096209] | 9685 | no NCBI summary text |
| Cattle (*Bos taurus*) | GATA1 | 516066 [NCBIGene:516066] | 9913 | no NCBI summary text |

Source for the table: [NCBIGene:2623]. The mouse record places Gata1 on the X chromosome, as in humans, and its summary includes "regulation of definitive erythrocyte differentiation" [NCBIGene:14460]. The human summary says the protein is involved in "regulating the switch of fetal hemoglobin to adult hemoglobin" [NCBIGene:2623]. UniProt describes human GATA1 (P15976, 413 aa, reviewed) as a "general switch factor for erythroid development" [UniProt:P15976].

### Naturally occurring animal disease
No naturally occurring animal counterpart of erythrocyte ADA overproduction or of GATA1 R307C/H hemolytic anemia is documented on the cards. OMIA (Online Mendelian Inheritance in Animals) was not verified for this review and no spontaneous animal disease was found. Not available / not reported for this disease. The dog, cat and cattle GATA1 records carry no summary text [NCBIGene:2623], so these cards give no information on disease-associated variation in those species.

### Veterinary relevance
Not available / not reported for this disease. The cards contain no veterinary data on red-cell ADA activity, hemolytic anemia or GATA1 variants in domestic species.

### Comparative biology and conservation
Several lines of evidence from cards show that the erythroid role of GATA1 is conserved in vertebrates. Mouse Gata1 knock-in and exon-deletion alleles give anemia (see Section 15) [PMID:36350717]. Zebrafish gata1 point and nonsense mutants alter primitive and definitive erythropoiesis [PMID:19843882]. The human variant of interest, R307, lies in the GATA1 intrinsically disordered region [PMID:35030251]. Comparative data on conservation of the R307 residue across species are not on the cards. The comparison with orthologs is therefore limited to gene identifiers and general erythroid function. A difference worth flagging is that the zebrafish gata1a (Gene ID 30481) has "gata1" only as an alias [NCBIGene:30481], and the zebrafish alleles studied are DNA-binding-domain (T301K) and nonsense (R339X) alleles, not the R307 variants [PMID:19843882].

### Zoonotic potential
Not applicable. This is a heritable red-cell enzyme/transcription-factor disorder, not an infectious disease.
## 15. Model Organisms

No model on the evidence reviewed reproduces the defining phenotype of this disease, a markedly raised red-cell adenosine deaminase (eADA) activity with ATP depletion and hemolysis. The closest system is the cell work in Ludwig et al., which modelled GATA1 p.R307C/H in primary patient cells and murine G1E cells and found raised ADA mRNA; this is cell-culture evidence, not an animal model. Mouse and zebrafish Gata1 alleles give anemia, thrombocytopenia or myelofibrosis. The Alliance record of 89 Gata1 phenotype statements includes "anemia", but none mentions hemolysis [MGI:95661]. MGI reports "91 phenotypes from 19 alleles in 21 genetic backgrounds" and lists disease models of thrombocytopenia, myelodysplastic syndrome, myelofibrosis and transient myeloproliferative syndrome, not CNSHA9 [MGI:95661]. (Evidence type: database.)

### Variants modelled

R307C is NM_002049.4:c.919C>T (OMIM allelic variant 305371.0012) and R307H is c.920G>A (305371.0013) [URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/373400/] [URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/1399872/]. ClinVar classifies both as "Uncertain significance" and lists Diamond-Blackfan anemia and GATA1-related thrombocytopenia with dyserythropoiesis as traits [URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/373400/] [URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/1399872/], whereas Ludwig et al. treat them as likely causal [PMID:35030251]. Ludwig et al. place R307 in a region in the "97th highest percentile of constrained coding regions in the genome", with both variants predicted damaging (PolyPhen-2 0.998; CADD PHRED >30) and no gnomAD v2.1.1 variants within residues 297-317 [PMID:35030251].

### Cell models of R307C/H

Ludwig et al. used primary cells and the G1E system [PMID:35030251]. Bone marrow mononuclear cells from an R307C patient, differentiated in vitro, showed impaired formation of CD71+CD235a+ erythroblasts, reduced proliferation and altered morphology. Lentiviral wild-type GATA1 rescued differentiation more robustly than R307C/H [PMID:35030251]. In RNA-seq, mutants differed from wild-type at 363 up- and 327 downregulated genes, with GATA2, KIT and RUNX1 incompletely repressed [PMID:35030251]. The authors report "In line with elevated eADA levels, we observed higher ADA messenger RNA expression in R307C/H transduced cells" (two replicates per construct) [PMID:35030251]. No ADA enzyme activity or ATP measurement in culture is reported. Single-cell RNA-seq and ATAC-seq showed failure to upregulate terminal-maturation genes [PMID:35030251]. CUT&RUN found about 70% to 80% of GATA1 peaks shared with controls, reduced binding at loci such as HBB, and "increased binding of the R307C mutant in specific regions", including the ADA locus [PMID:35030251].

Gata1-null G1E cells, "an established complementation system" derived from Gata1-knockout mouse cells, were also transduced [PMID:35030251]. R307C/H induced Ter119 less well; of 1213 genes upregulated by wild-type, 138 were higher and 329 lower with the mutants, despite equivalent protein and mRNA levels [PMID:35030251]. ChIP-seq showed reduced, unchanged or increased occupancy by locus, with 83% concordance with expression change, and expression changes matched those in primary cells (226 shared genes) [PMID:35030251]. The mutations disrupted a predicted nuclear localization signal and reduced nuclear GATA1 by about 40%; β-estradiol titration in G1E-ER4 cells (estradiol-activated GATA1-ER) mimicked part, not all, of the expression pattern [PMID:35030251]. Co-IP mass spectrometry found conserved partners (NuRD, ZFPM1) and 18 of 939 proteins differentially bound, including GZF1; however Gzf1 knockdown did not affect Ter119 upregulation, so this was judged unlikely to be a major cause [PMID:35030251].

Hetzer et al. studied a de novo R307H in a boy with severe fetal anemia; K562 and Jurkat transfection, EMSA and co-IP showed "impaired DNA binding, absence of Ser310 phosphorylation and reduced GATA1/FOG1 affinity", with no ADA data [PMID:35580337]. (In vitro.)

### Which earlier families were re-studied

Ludwig et al. describe X-linked inheritance "in families we and others have previously described" (refs 20, 22, 25) [PMID:35030251]. Ref 20 is Miwa et al., a family with "possible X-linked inheritance", and ref 22 is "a distinct family with apparent X-linked inheritance by our groups" [PMID:35030251]. Ref 25 is not characterised in the text, and the text does not map the three studied families (cases n = 3; suspected carriers n = 2) onto the references [PMID:35030251]. The Pérignon family (ref 21, "potential autosomal dominant inheritance") and the original description (ref 19) are not in that list [PMID:35030251].

### Mouse and zebrafish alleles

Hypomorphic GATA-1(low) mice develop myelofibrosis, and TPO "restored the GATA-1 content in Mks" [PMID:15665119]. Gata1s knock-in mice show "macrocytic anemia and features of aberrant megakaryopoiesis throughout life" [PMID:36350717]; GATA1s fetal liver upregulated glycolytic genes including PKM, with no ADA or ATP measurement on the card [PMID:41587073]. Adult IE-exon deletion gave thrombocytopenia and "severe anemia with skewed erythroid maturation" [PMID:19854837]. Zebrafish gata1 (gene gata1a [NCBIGene:30481]) T301K protein bound DNA with reduced affinity, vlad tepes (R339X) homozygotes were bloodless, and compound fish "resumed hematopoiesis between 7 and 14 days after fertilization" [PMID:19843882]. None is an R307 allele.

### ADA-locus reporter and transgenic work

In a Japanese proband with 110-fold raised red-cell ADA, the patient's ADA 5' fragment gave about 2.6-fold higher CAT activity in K562 but not HL-60 or Raji cells, judged "most likely, though not conclusive" [PMID:3164080]. Chen et al. found no CAT difference between normal and mutant alleles in erythroleukemia lines, and in transgenic mice "CAT activities in erythrocytes and bone marrow of mice containing high transgene copy numbers did not differ between the normal and mutant alleles", suggesting a lesion "at some distance from the gene" [PMID:7919352]. This conflicts with Kanno's K562 result, and assumed an ADA-linked trait rather than X-linked GATA1 [PMID:7919352] [PMID:35030251].

### Limitations, applications and resources

No R307C/H knock-in mouse or zebrafish is on the cards. The patient-cell work used one R307C patient sample, with exogenous GATA1 over the endogenous mutant, and the authors consider the effects multifactorial [PMID:35030251]. G1E and G1E-ER4 therefore serve as complementation platforms, and Gata1s mice are recommended for "studies of GATA1 deficiencies" [PMID:36350717]. Ludwig's raw data are at GEO GSE133417 [PMID:35030251]. Other resources are MGI:95661 and Alliance phenotypes [MGI:95661]; NCBI Gene lists orthologs in mouse, rat, zebrafish, dog, cat and cattle [NCBIGene:14460] [NCBIGene:25172] [NCBIGene:480906]. ZFIN and IMSR availability is not on the cards.

## Open Questions

- **Is GATA1 the cause in the original kindreds?** Ludwig 2022 re-studied families "we and others have previously described" (its refs 20, 22 and 25). Ref 20 is the Miwa family and ref 22 is the authors' own family [PMID:35030251]. Its text does not show that the original autosomal dominant kindred was re-sequenced for GATA1. That kindred is the one described by Valentine 1977 and later by Chottiner and Chen, where RFLP and TAAA-repeat markers segregated with the *ADA* locus [PMID:8213817]. The Pérignon family was not re-sequenced either. So it remains open whether those families have a separate, *ADA*-linked cis-acting disorder.
- **How do GATA1 R307 variants raise ADA?** Ludwig 2022 reports increased R307C occupancy at the *ADA* locus and higher *ADA* mRNA, but it does not show that this binding drives ADA overexpression, and it reports no ADA enzyme or ATP measurements in its cell models [PMID:35030251]. The older studies also disagree on mechanism: some report raised ADA mRNA, some translational control, and some no mRNA increase.
- **How strong is the variant classification?** ClinVar lists p.R307C and p.R307H as variants of uncertain significance, which conflicts with the literature's causal assignment. An updated ACMG/ClinGen curation is needed.
- **What is the full phenotype spectrum?** We found no data on penetrance in males, how often carrier females have symptoms, or genotype–phenotype differences between R307C and R307H. The de novo R307H fetal-anemia case, where ADA was not measured, suggests the severity range may be wider than "mild hemolysis".
- **What happens over time?** There are no data on epidemiology, natural history, survival, quality of life, splenectomy, transfusion or iron overload.
- **Is there an animal disease or model?** OMIA could not be checked (the page is JavaScript-rendered). No R307 knock-in model or ADA-overexpressing hemolysis model exists.
- **Records we could not reach.** The full OMIM text could not be retrieved (blocked), and Orphanet gives no prevalence or age of onset. Per-family hematologic values in Ludwig 2022 appear only in figures.

## References

- DOI:10.1016/j.bcmd.2024.102838 Diamond-Blackfan anemia, the archetype of ribosomopathy: How distinct is it from the other constitutional ribosomopathies?. https://pubmed.ncbi.nlm.nih.gov/38413287/. evidence: citations/da-costa-2024-dba-archetype-ribosomopathy.md
- DOI:10.1111/bjh.17483 Improving the laboratory diagnosis of pyruvate kinase deficiency. https://pubmed.ncbi.nlm.nih.gov/33937978/. evidence: citations/laas-2021-improving-laboratory-diagnosis-pk.md
- DOI:10.1182/blood.2026035448 Upfront whole genome and transcriptome sequencing to improve diagnosis in inherited bone marrow failure syndromes.. https://pubmed.ncbi.nlm.nih.gov/42986897/. evidence: citations/fox-2026-upfront-whole-genome-transcriptome.md
- DOI:10.1182/blood.V128.22.400.400 The Novel Missense Mutation of GATA1 Caused Red Cell Adenosine Deaminase Overproduction Associated with Congenital Hemolytic Anemia (Blood 2016;128(22):400, meeting abstract). https://ashpublications.org/blood/article/128/22/400/114197/The-Novel-Missense-Mutation-of-GATA1-Caused-Red. evidence: citations/ogura-2016-novel-missense-gata1.md
- HGNC:4170 GATA1 gene record, HGNC:4170 (HGNC REST API fetch/hgnc_id). https://rest.genenames.org/fetch/hgnc_id/HGNC:4170. evidence: citations/hgnc-2023-gata1-hgnc-4170.md
- MGI:95661 Alliance Genome Resources: Gata1 (MGI:95661) phenotype statements, 89 total. https://www.alliancegenome.org/api/gene/MGI:95661/phenotypes. evidence: citations/agr-2026-gata1-mgi-phenotype-statements.md
- MONDO:0020458 OMIM:102730 MONDO:0020458 hemolytic anemia due to erythrocyte adenosine deaminase overproduction (Monarch Initiative API record). https://api.monarchinitiative.org/v3/api/entity/MONDO:0020458. evidence: citations/mondo-0020458-monarch-record.md
- NCBIGene:14460 MGI Mouse Gene Detail Gata1 (MGI:95661): phenotype summary and disease models (page text extract). https://www.informatics.jax.org/marker/MGI:95661. evidence: citations/mgi-2026-gata1-gene-detail.md
- NCBIGene:2623 NCBIGene:25172 NCBIGene:30481 NCBIGene:480906 NCBIGene:101096209 NCBIGene:516066 NCBI Gene esummary: human GATA1 (2623) and orthologs mouse Gata1 (14460), rat Gata1 (25172), zebrafish gata1a (30481), dog GATA1 (480906), cat GATA1 (101096209), cattle GATA1 (516066). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=2623,14460,25172,30481,480906,101096209,516066&retmode=json. evidence: citations/ncbi-2026-gata1-ortholog-gene-summaries.md
- OMIM:301083 HPO disease annotations for OMIM:301083 (Hemolytic anemia due to elevated adenosine deaminase), Jackson Laboratory ontology API. https://ontology.jax.org/api/network/annotation/OMIM:301083. evidence: citations/jax-hpo-omim-301083-annotations.md
- ORPHA:99138 Orphanet 99138: Hemolytic anemia due to erythrocyte adenosine deaminase overproduction (Orphadata records). https://api.orphadata.com/rd-cross-referencing/orphacodes/99138. evidence: citations/orphanet-99138-orphadata-record.md
- PMID:14691578 Effects of the R216Q mutation of GATA-1 on erythropoiesis and megakaryocytopoiesis. https://pubmed.ncbi.nlm.nih.gov/14691578/. evidence: citations/balduini-2004-r216q-gata1-xltt.md
- PMID:15665119 A pathobiologic pathway linking thrombopoietin, GATA-1, and TGF-beta1 in the development of myelofibrosis.. https://pubmed.ncbi.nlm.nih.gov/15665119/. evidence: citations/vannucchi-2005-thrombopoietin-gata1-tgfb1.md
- PMID:19843882 Differential requirement for Gata1 DNA binding and transactivation between primitive and definitive stages of hematopoiesis in zebrafish.. https://pubmed.ncbi.nlm.nih.gov/19843882/. evidence: citations/belele-2009-gata1-dna-binding-zebrafish.md
- PMID:19854837 Loss of the Gata1 gene IE exon leads to variant transcript expression and the production of a GATA1 protein lacking the N-terminal domain.. https://pubmed.ncbi.nlm.nih.gov/19854837/. evidence: citations/kobayashi-2010-gata1-ie-exon-loss.md
- PMID:22915449 Surgery of a cyanotic heart defect in an 11-year-old boy with thrombocytopenic thrombocytopathy and severe anemia due to a GATA-1 defect: hemostatic therapy.. https://pubmed.ncbi.nlm.nih.gov/22915449/. evidence: citations/hoefer-2012-surgery-cyanotic-heart.md
- PMID:23252420 Erythrocyte adenosine deaminase: diagnostic value for Diamond-Blackfan anaemia. https://pubmed.ncbi.nlm.nih.gov/23252420/. evidence: citations/fargo-2013-erythrocyte-ada-dba.md
- PMID:25251786 Congenital erythropoietic porphyria linked to GATA1-R216W mutation: challenges for diagnosis.. https://pubmed.ncbi.nlm.nih.gov/25251786/. evidence: citations/di-pierro-2015-congenital-erythropoietic-porphyria-gata1-r216w.md
- PMID:2622927 Erythrocyte-specific overproduction of adenosine deaminase: molecular genetic studies.. https://pubmed.ncbi.nlm.nih.gov/2622927/. evidence: citations/chottiner-1989-erythrocyte-specific-adenosine.md
- PMID:2752123 Erythrocyte adenosine deaminase overproduction in hereditary hemolytic anemia.. https://pubmed.ncbi.nlm.nih.gov/2752123/. evidence: citations/chottiner-1989-erythrocyte-ada-overproduction.md
- PMID:28600963 Ultra-performance liquid chromatography-tandem mass spectrometry-based multiplex enzyme assay for six enzymes associated with hereditary hemolytic anemia.. https://pubmed.ncbi.nlm.nih.gov/28600963/. evidence: citations/park-2017-multiplex-enzyme-assay-uplc.md
- PMID:29396846 Multi-gene panel testing improves diagnosis and management of patients with hereditary anemias.. https://pubmed.ncbi.nlm.nih.gov/29396846/. evidence: citations/russo-2018-multi-gene-panel-hereditary-anemias.md
- PMID:3029177 Elevated adenosine deaminase activity and hereditary hemolytic anemia. Evidence for abnormal translational control of protein synthesis.. https://pubmed.ncbi.nlm.nih.gov/3029177/. evidence: citations/chottiner-1987-elevated-ada-translational.md
- PMID:3164080 Adenosine deaminase (ADA) overproduction associated with congenital hemolytic anemia: case report and molecular analysis.. https://pubmed.ncbi.nlm.nih.gov/3164080/. evidence: citations/kanno-1988-adenosine-deaminase-overproduction.md
- PMID:3348207 Elevated erythrocyte adenosine deaminase activity in a patient with primary acquired sideroblastic anemia. https://pubmed.ncbi.nlm.nih.gov/3348207/. evidence: citations/kanno-1988-elevated-ada-sideroblastic-anemia.md
- PMID:34201899 Complex Modes of Inheritance in Hereditary Red Blood Cell Disorders: A Case Series Study of 155 Patients.. https://pubmed.ncbi.nlm.nih.gov/34201899/. evidence: citations/andolfo-2021-complex-modes-inheritance-red-blood.md
- PMID:34526430 Enzymatic Changes in Red Blood Cells of Diamond-Blackfan Anemia. https://pubmed.ncbi.nlm.nih.gov/34526430/. evidence: citations/utsugisawa-2021-enzymatic-changes-dba.md
- PMID:34627331 Confounding factors in the diagnosis and clinical course of rare congenital hemolytic anemias. https://pubmed.ncbi.nlm.nih.gov/34627331/. evidence: citations/fattizzo-2021-confounding-factors-cha.md
- PMID:34889365 Diagnosis and clinical management of enzymopathies. https://pubmed.ncbi.nlm.nih.gov/34889365/. evidence: citations/luzzatto-2021-diagnosis-enzymopathies.md
- PMID:35030251 Congenital anemia reveals distinct targeting mechanisms for master transcription factor GATA1. https://pmc.ncbi.nlm.nih.gov/articles/PMC9029090/. evidence: citations/ludwig-2022-congenital-anemia-gata1.md
- PMID:35580337 An R307H substitution in GATA1 that prevents Ser310 phosphorylation causes severe fetal anemia. https://pmc.ncbi.nlm.nih.gov/articles/PMC9327554/. evidence: citations/hetzer-2022-gata1-r307h-fetal-anemia.md
- PMID:35871033 Missense mutation in RPS7 causes Diamond-Blackfan anemia via alteration of erythrocyte metabolism, protein translation and induction of ribosomal stress. https://pubmed.ncbi.nlm.nih.gov/35871033/. evidence: citations/kubickova-2022-rps7-dba-erythrocyte.md
- PMID:36350717 Gata1s mutant mice display persistent defects in the erythroid lineage.. https://pubmed.ncbi.nlm.nih.gov/36350717/. evidence: citations/ling-2023-gata1s-mutant-mice.md
- PMID:37460606 Cytopenia: a report of haplo-cord transplantation in twin brothers caused by a novel germline GATA1 mutation and family survey.. https://pubmed.ncbi.nlm.nih.gov/37460606/. evidence: citations/sun-2023-cytopenia-report-haplocord.md
- PMID:38961467 A healthy live birth after mosaic blastocyst transfer in preimplantation genetic testing for GATA1-related cytopenia combined with HLA matching.. https://pubmed.ncbi.nlm.nih.gov/38961467/. evidence: citations/xu-2024-healthy-live-birth.md
- PMID:3949358 Increased erythrocyte adenosine deaminase activity without haemolytic anaemia.. https://pubmed.ncbi.nlm.nih.gov/3949358/. evidence: citations/novelli-1986-increased-erythrocyte-ada-activity.md
- PMID:39532107 Regulated GATA1 expression as a universal gene therapy for Diamond-Blackfan anemia. https://pubmed.ncbi.nlm.nih.gov/39532107/. evidence: citations/voit-2025-regulated-gata1-gene-therapy.md
- PMID:4049543 Three kinds of foamy cells in the spleen: comparative histochemical and ultrastructural studies.. https://pubmed.ncbi.nlm.nih.gov/4049543/. evidence: citations/ishihara-1985-foamy-cells-spleen.md
- PMID:41217551 The application of next-generation sequencing technology in congenital haemolytic anaemia: a systematic review and meta-analysis.. https://pubmed.ncbi.nlm.nih.gov/41217551/. evidence: citations/xie-2025-next-generation-sequencing-congenital-haemolytic.md
- PMID:41587073 The GATA1 N terminus coordinates metabolic reprogramming in erythropoiesis.. https://pubmed.ncbi.nlm.nih.gov/41587073/. evidence: citations/ling-2026-gata1-n-terminus-metabolic.md
- PMID:42149207 Thrombotic microangiopathy-like acute kidney injury revealing a germline GATA1 mutation in a child with inherited cytopenia.. https://pubmed.ncbi.nlm.nih.gov/42149207/. evidence: citations/gohary-2026-thrombotic-microangiopathylike-acute.md
- PMID:6254919 Erythrocyte disorders of purine and pyrimidine metabolism.. https://pubmed.ncbi.nlm.nih.gov/6254919/. evidence: citations/valentine-1980-erythrocyte-disorders-purine.md
- PMID:7104226 Overproduction of structurally normal enzyme in man: hereditary haemolytic anaemia with increased red cell adenosine deaminase activity.. https://pubmed.ncbi.nlm.nih.gov/7104226/. evidence: citations/fujii-1982-overproduction-structurally-normal.md
- PMID:7139940 Biochemical study of a case of hemolytic anemia with increased (85 fold) red cell adenosine deaminase.. https://pubmed.ncbi.nlm.nih.gov/7139940/. evidence: citations/perignon-1982-biochemical-study-85-fold.md
- PMID:7186478 Hereditary disorders of erythrocyte enzymes in non-glycolytic metabolic pathways.. https://pubmed.ncbi.nlm.nih.gov/7186478/. evidence: citations/paglia-1982-hereditary-disorders-erythrocyte.md
- PMID:736030 A case of red-cell adenosine deaminase overproduction associated with hereditary hemolytic anemia found in Japan.. https://pubmed.ncbi.nlm.nih.gov/736030/. evidence: citations/miwa-1978-red-cell-adenosine-deaminase.md
- PMID:7919352 Hereditary overexpression of adenosine deaminase in erythrocytes: studies in erythroid cell lines and transgenic mice.. https://pubmed.ncbi.nlm.nih.gov/7919352/. evidence: citations/chen-1994-hereditary-overexpression-ada.md
- PMID:8213817 Hereditary overexpression of adenosine deaminase in erythrocytes: evidence for a cis-acting mutation.. https://pubmed.ncbi.nlm.nih.gov/8213817/. evidence: citations/chen-1993-hereditary-overexpression-adenosine.md
- PMID:836588 Hereditary hemolytic anemia with increased red cell adenosine deaminase (45- to 70-fold) and decreased adenosine triphosphate.. https://pubmed.ncbi.nlm.nih.gov/836588/. evidence: citations/valentine-1977-hereditary-hemolytic-anemia.md
- UniProt:P15976 UniProtKB P15976 GATA1_HUMAN: function, subcellular location, disease, GO (excerpt). https://rest.uniprot.org/uniprotkb/P15976.txt. evidence: citations/uniprot-2026-gata1-p15976.md
- URL:https://clinicaltrials.gov/study/NCT06092346 A Natural History Study Seeks to Understand the Clinical, Genomic, Pharmacological, Laboratory, and Dietary Determinates of Pyrimidine and Purine Metabolism Disorders. https://clinicaltrials.gov/api/v2/studies/NCT06092346?format=json. evidence: citations/nih-2023-dppm-natural-history.md
- URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/1399872/ URL:https://www.ncbi.nlm.nih.gov/clinvar/variation/373400/ ClinVar records: NM_002049.4(GATA1):c.920G>A (p.Arg307His) and c.919C>T (p.Arg307Cys). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=1399872,373400&retmode=json. evidence: citations/clinvar-gata1-r307-variants.md
- URL:https://www.ncbi.nlm.nih.gov/medgen/400240 Hemolytic anemia due to erythrocyte adenosine deaminase overproduction (MedGen C1863235, NCBI esummary). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=medgen&retmode=json&id=400240. evidence: citations/medgen-400240-hemolytic-anemia-ada.md


## Artifacts

- [PLAN.md](Hemolytic_Anemia_Due_To_Erythrocyte_Adenosine_Deaminase_Overproduction-deep-research-claude_managed_artifacts/PLAN.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 49 |
| Resolved | 49 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 78 |
| Quoted claims found in source | 60 |
| Quoted claims **not** found in source | 18 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 49 |
| On topic | 16 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:35030251` *(abstract only)*: "the mothers in the cases seemed to have mildly elevated eADA"
  - Text part not found as substring: 'the mothers in the cases seemed to have mildly elevated eADA' (note: only abstract available for PMID:35030251, full text may contain this excerpt)
- `PMID:35030251` *(abstract only)*: "GATA1 R307C/H mutations were identified in 3 families with congenital hemolytic anemia"
  - closest text in source: "Here, we describe a form of congenital hemolytic anemia caused by missense mutations in an intrinsically disordered region of GATA1, with a poorly understood role in transcriptional regulation"
- `PMID:35030251` *(abstract only)*: "Novel hemolytic anemia with elevated erythrocyte adenosine deaminase levels is associated with missense mutations (p.R307C/H) in GATA1."
  - closest text in source: "Here, we describe a form of congenital hemolytic anemia caused by missense mutations in an intrinsically disordered region of GATA1, with a poorly understood role in transcriptional regulation"
- `PMID:35030251` *(abstract only)*: "A workup for typical causes of hemolysis in these cases was unrevealing"
  - Text part not found as substring: 'A workup for typical causes of hemolysis in these cases was unrevealing' (note: only abstract available for PMID:35030251, full text may contain this excerpt)
- `PMID:35030251` *(abstract only)*: "cause a rare form of X-linked inherited hemolytic anemia"
  - closest text in source: "Here, we describe a form of congenital hemolytic anemia caused by missense mutations in an intrinsically disordered region of GATA1, with a poorly understood role in transcriptional regulation"
- `PMID:35030251` *(abstract only)*: "shortened RBC lifespan"
  - Text part not found as substring: 'shortened RBC lifespan' (note: only abstract available for PMID:35030251, full text may contain this excerpt)
- `PMID:35030251` *(abstract only)*: "characterized by shortened RBC lifespan, altered RBC morphology, increased reticulocyte production, and bone marrow erythroid hyperplasia with otherwise normal maturation of other blood cell lineages"
  - closest text in source: "These alterations in chromatin occupancy and concordant chromatin accessibility changes alter faithful gene expression, with failure to both effectively silence and activate select genes necessary for effective terminal red cell production"
- `PMID:35030251` *(abstract only)*: "seemed to have mildly elevated eADA"
  - Text part not found as substring: 'seemed to have mildly elevated eADA' (note: only abstract available for PMID:35030251, full text may contain this excerpt)
- `PMID:35030251` *(abstract only)*: "a distinct family with apparent X-linked inheritance by our groups"
  - Text part not found as substring: 'a distinct family with apparent X-linked inheritance by our groups' (note: only abstract available for PMID:35030251, full text may contain this excerpt)
- `PMID:35030251` *(abstract only)*: "a distinct family with apparent X-linked inheritance by our groups"
  - Text part not found as substring: 'a distinct family with apparent X-linked inheritance by our groups' (note: only abstract available for PMID:35030251, full text may contain this excerpt)
- `PMID:35030251` *(abstract only)*: "seemed to have mildly elevated eADA"
  - Text part not found as substring: 'seemed to have mildly elevated eADA' (note: only abstract available for PMID:35030251, full text may contain this excerpt)
- `PMID:35030251` *(abstract only)*: "bone marrow erythroid hyperplasia with otherwise normal maturation of other blood cell lineages"
  - closest text in source: "These alterations in chromatin occupancy and concordant chromatin accessibility changes alter faithful gene expression, with failure to both effectively silence and activate select genes necessary for effective terminal red cell production"
- `PMID:35030251` *(abstract only)*: "cause a rare form of X-linked inherited hemolytic anemia"
  - closest text in source: "Here, we describe a form of congenital hemolytic anemia caused by missense mutations in an intrinsically disordered region of GATA1, with a poorly understood role in transcriptional regulation"
- `PMID:35030251` *(abstract only)*: "apparent X-linked inheritance"
  - Text part not found as substring: 'apparent X-linked inheritance' (note: only abstract available for PMID:35030251, full text may contain this excerpt)
- `PMID:35030251` *(abstract only)*: "a distinct family with apparent X-linked inheritance by our groups"
  - Text part not found as substring: 'a distinct family with apparent X-linked inheritance by our groups' (note: only abstract available for PMID:35030251, full text may contain this excerpt)
- `PMID:35030251` *(abstract only)*: "40% reduction of GATA1 in the nucleus"
  - closest text in source: "Here, we describe a form of congenital hemolytic anemia caused by missense mutations in an intrinsically disordered region of GATA1, with a poorly understood role in transcriptional regulation"
- `PMID:35030251` *(abstract only)*: "mildly elevated eADA"
  - Text part not found as substring: 'mildly elevated eADA' (note: only abstract available for PMID:35030251, full text may contain this excerpt)
- `PMID:35030251` *(abstract only)*: "a distinct family with apparent X-linked inheritance by our groups"
  - Text part not found as substring: 'a distinct family with apparent X-linked inheritance by our groups' (note: only abstract available for PMID:35030251, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:35580337`: "was classified as pathogenic"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:35580337`: "impaired DNA binding, absence of Ser310 phosphorylation and reduced GATA1/FOG1 affinity"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 48 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 14 |
| Terms whose name was checked | 20 |
| Terms named correctly | 16 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0020458` (24 mentions) - the report calls it "Other cells and tissues are not affected", "MONDO / Monarch", "mild", "mild, chronic"; MONDO calls it **hemolytic anemia due to erythrocyte adenosine deaminase overproduction**
- `CHEBI:15422` (3 mentions) - the report calls it "suggested", "ATP"; CHEBI calls it **ATP**
- `CL:0000235` (3 mentions) - the report calls it "macrophage (splenic, inferred from foamy cells)"; CL calls it **macrophage**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CHEBI:16027` (1 mention) - the report calls it "AMP"; CHEBI calls it **adenosine 5'-monophosphate**, and lists "AMP" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0020458` - called "Other cells and tissues are not affected", "MONDO / Monarch", "mild", "mild, chronic"
- `OMIM:301083` - called "MOVED TO 301083", "CNSHA9", "Hemolytic anemia due to elevated adenosine deaminase", "HPO 1/1"
- `ORPHA:99138` - called "Orphanet", "Described as mild", "Autosomal dominant", "mild, chronic hemolytic anemia"
- `HGNC:4170` - called "GATA1", "GATA binding protein 1", "HGNC REST API fetch/hgnc_id"
- `CHEBI:15422` - called "suggested", "ATP"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`, `NCBIGene`, `GARD`, `UniProt`.
