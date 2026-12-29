---
provider: claude_managed
model: claude-opus-5-5
cached: false
start_time: '2026-12-03T15:34:05.640689'
end_time: '2026-12-03T15:52:32.387074'
duration_seconds: 1106.75
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hemolytic Anemia Due to Adenylate Kinase Deficiency
  mondo_id: MONDO:0012967
  category: Mendelian
  causal_genes: AK1
  omim_id: OMIM:612631
  synonyms: adenylate kinase deficiency, hemolytic anaemia due to; adenylate kinase
    deficiency, hemolytic anemia due to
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
  session_id: sesn_01NfM8MYobPNYYH2obViu3Az
  agent_id: agent_014QKnt2c3fVQLMzhikgFBPw
  agent_version: 1
  environment_id: env_01TXnfP2yEnQ4mfZYM9Jft1X
  retriever_model: claude-haiku-5-5
  writer_model: claude-sonnet-5-5
  stop_reason: end_turn
  outcome_result: satisfied
  workflow_runs: 3
  tool_calls: 34
  outcome_iterations: 1
  grader_explanation: 'An independent grader found all criteria met:


    - Research report rubric (evidence, traceable/aligned citations, relevance, structure,
    coverage) (met): REPORT.md (~115 KB), PLAN.md and 62 evidence files, each with
    a findings card, are in /mnt/session/outputs. Evidence: the files I sampled hold
    real retrieved source text, not agent summaries. Toren 1994, Beutler 1983, Corrons
    2003, Dongerdiye 2019, Niizuma 2017 (title only, marked ''No abstract''), the
    Mayo catalog page and the JAX/Monarch JSON all match their identifiers and source_url.
    Where a PubMed or efetch URL is given, the PMIDs match it. Traceability: every
    PMID and src: key cited in the report resolves to an evidence file; the bundled
    checker found 0 unresolved. Of 173 quotation checks, the 4 ''fails'' are false
    positives: the checker paired text between two separate quotations. I confirmed
    quotes and numbers verbatim, including Toren''s 5/6 splenectomy remission, Hb
    8-9 vs ~6 g/dl with G6PD deficiency, Beutler''s 1/2,000 residual activity and
    17/24/74% in other cells, Dongerdiye''s 30% activity and 32 relatives, He''s neonatal
    Hb 129 g/L, Chen''s ''with the exception of case 9'' sentence, gnomAD pLI 0.009,
    and the JAX HP:6000558 6/6 annotation sourced to PMID:7947281. Alignment: claims
    match their sources and are hedged appropriately (abstract-only, secondary citation,
    snippet unverified). Disagreements are stated explicitly: whether AK deficiency
    alone causes hemolysis (Beutler, Lachant and Masuda vs Abrusci and recent cases),
    conflicting family and variant counts, Chen''s internally inconsistent severity
    statement, and neuro status for the Dongerdiye family. Relevance: most claims
    rest on primary case reports, functional studies, mouse knockouts and authoritative
    databases. Structure: follows the user-specified 15-section template with an introduction
    stating main findings and scope (AK1, not AK2), a numbered causal chain in Section
    6 with demonstrated/inferred labels and branches, ontology suggestions (HPO/GO/CL/UBERON/CHEBI/NCIT),
    Open Questions, and a References section of one line per source with identifier,
    citation and evidence file. Coverage: all 10 PLAN sub-questions are answered,
    and gaps are explicitly marked as not available. Minor flaws that do not change
    the score: (1) Fujii 1990 (PMID:2164322) has an evidence file but is never cited,
    though its finding is generic. (2) Sections 3 and 11 say gallstones were ''not
    reported in any AK1 case'', while the Mayo evidence file states homozygotes have
    ''hyperbilirubinemia and gallstones''. Section 10 cites that Mayo statement, but
    Sections 3 and 11 do not flag the conflict. (3) The introduction uses bullets
    rather than prose.'
  input_tokens: 738
  output_tokens: 445514
  cache_read_input_tokens: 16121563
  web_search_requests: 21
  web_fetch_requests: 0
  list_cost_usd: 5.44
  active_seconds: 3061.369
  evidence_check:
    evidence_files: 62
    cited_identifiers: 52
    cited_without_evidence: []
    quotes_checked: 80
    quotes_anchored: 80
    unanchored_quotes: []
  repair_rounds: 1
  repair_history:
  - evidence_files: 7
    cited_identifiers: 52
    cited_without_evidence:
    - DOI:10.1007/s12098-023-04870-9
    - PMC:PMC12031993
    - PMC:PMC8176228
    - PMC:PMC8317388
    - PMC:PMC9066714
    - PMID:11006295
    - PMID:11101510
    - PMID:11390963
    - PMID:12124227
    - PMID:12562761
    - PMID:12649162
    - PMID:12756286
    - PMID:1646049
    - PMID:17704060
    - PMID:17973952
    - PMID:19008233
    - PMID:19468337
    - PMID:22419736
    - PMID:22637533
    - PMID:2542324
    - PMID:27138040
    - PMID:28211224
    - PMID:29396846
    - PMID:29803284
    - PMID:30918013
    - PMID:31401766
    - PMID:32744313
    - PMID:34093240
    - PMID:34321014
    - PMID:34627331
    - PMID:35509045
    - PMID:37782390
    - PMID:39629328
    - PMID:40016400
    - PMID:40526104
    - PMID:41651424
    - PMID:4179026
    - PMID:42103247
    - PMID:4982580
    - PMID:5546784
    - PMID:6232925
    - PMID:6305188
    - PMID:6308059
    - PMID:7947281
    - PMID:8579052
    - PMID:8890581
    quotes_checked: 80
    quotes_anchored: 14
citation_count: 62
reference_validation:
  total_references: 53
  verified: 53
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 77
  quotes_valid: 72
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:6308059
  - PMID:34627331
  quotes_not_checkable: 3
  relevance_assessed: 53
  on_topic: 24
  off_topic: 2
  off_topic_references:
  - PMID:12756286
  - PMID:39629328
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 52
  verified: 48
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 14
  labels_matching: 8
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: MONDO:0012967
    reported_labels:
    - MONDO
    - hemolytic anemia due to adenylate kinase deficiency
    ontology_label: hemolytic anemia due to adenylate kinase deficiency
  - term_id: HP:0001081
    reported_labels:
    - no case evidence
    ontology_label: Cholelithiasis
  - term_id: CHEBI:18420
    reported_labels:
    - src:uniprot-2026-p00568-ak1
    ontology_label: magnesium(2+)
  - term_id: CL:0000540
    reported_labels:
    - for the unproven CNS branch
    ontology_label: neuron
  labels_variant: 2
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - NCBIGene
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  claude_managed: 1
artifacts:
- filename: PLAN.md
  path: Hemolytic_Anemia_Due_To_Adenylate_Kinase_Deficiency-deep-research-claude_managed_artifacts/PLAN.md
  media_type: text/plain
  source: claude_managed
  data_storage_id: file_01N1fjeCfXinoXPZKNimX8zs
  description: null
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hemolytic Anemia Due to Adenylate Kinase Deficiency
- **MONDO ID:** MONDO:0012967 (if available)
- **Causal gene(s):** AK1
- **OMIM:** OMIM:612631
- **Synonyms:** adenylate kinase deficiency, hemolytic anaemia due to; adenylate kinase deficiency, hemolytic anemia due to
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hemolytic Anemia Due to Adenylate Kinase Deficiency** covering all of the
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

# Hemolytic Anemia Due to Adenylate Kinase Deficiency (AK1; MONDO:0012967; OMIM:612631) — Disease Knowledge-Base Review

## Introduction

Hemolytic anemia due to adenylate kinase deficiency (MONDO:0012967; OMIM:612631; ORPHA:86817) is an ultra-rare autosomal-recessive, chronic non-spherocytic hemolytic anemia caused by biallelic loss-of-function variants in **AK1** (adenylate kinase 1, cytosolic; HGNC:361; NCBI Gene 203; 9q34.11). AK1 catalyses the reversible interconversion of adenine nucleotides (ATP + AMP ⇌ 2 ADP), and patients have markedly reduced or undetectable red-cell adenylate kinase activity. This review concerns that AK1 disorder only. It does not cover AK2 deficiency (reticular dysgenesis) or other adenylate kinase isoforms, except where they explain AK1 biology.

**Interpretation and scope.** The request was a knowledge-base entry following a 15-section template. Sections 1–15 below follow that template in order. Sources were collected in three retrieval rounds and saved as evidence files and findings cards in `citations/`. Each section was then written from its assigned cards only. Papers are cited by their PubMed identifier in square brackets. Database or web sources without a PMID are cited by their evidence-file key, prefixed with src. Ontology identifiers (HP, GO, CL, UBERON, CHEBI, NCIT) are suggestions for curation, not citations.

**What the review found.**
- **Evidence base.** The disease is known almost entirely from single-family case reports, starting with Szeinberg 1969 and extending to recent NGS-diagnosed cases from India and China (2019–2025). Published counts disagree: one 1994 paper lists 7 cases in 5 families, while a 2022 paper reports about 14 unrelated families with 11–13 AK1 variants. No incidence or measured prevalence exists; Orphanet classes it as <1/1,000,000.
- **Phenotype.** Reported cases show congenital or infantile onset of a moderate-to-severe chronic hemolytic anemia, often with neonatal jaundice, splenomegaly and transfusion needs. Psychomotor or intellectual impairment is reported in some families but not others.
- **Variants and function.** About 14 distinct AK1 variants have been reported, comprising missense, nonsense, frameshift and in-frame deletion changes. Recombinant-enzyme studies show that several missense and deletion mutants are essentially catalytically dead, while Tyr164Cys is a stability defect.
- **Causation is contested.** A profoundly AK-deficient sibling without hemolysis, and reviews questioning whether AK deficiency alone causes hemolysis, mean the link is not settled. Co-inherited G6PD deficiency or thalassemia worsens the anemia.
- **Diagnosis.** Diagnosis combines a red-cell AK enzyme assay with AK1 sequencing, increasingly within multi-gene NGS panels for hereditary anemias. Prenatal diagnosis has been performed in at least one family.
- **Treatment.** Treatment is supportive (transfusion). Splenectomy produced complete remission of hemolysis in 5 of 6 children in one family, and another report's title states that splenectomy resolved the anemia. No disease-specific drug, gene therapy or interventional trial exists. The only registered study that lists the disease is an observational natural-history study (NCT06092346).
- **Animal models.** Ak1 knockout mice show stress-dependent defects in muscle, heart, sperm and serum phosphotransfer. No erythrocyte or hemolysis phenotype has been reported for them, and no naturally occurring animal disease was found.

**Limitations.** Many sources are available only as abstracts or as title-only records (Szeinberg 1969, Boivin 1971, Niizuma 2017). The Orphanet and ICD-11 data were taken from search-result snippets because the primary pages could not be fetched. OMIM pages could not be accessed directly; OMIM-linked content was taken from MONDO, MedGen, Monarch/JAX and UniProt.

## 1. Disease Information

### Overview

Hemolytic anemia due to adenylate kinase deficiency (MONDO:0012967; OMIM:612631) is defined as "Hemolytic anemia due to adenylate kinase deficiency is a rare hemolytic anemia due to an erythrocyte nucleotide metabolism disorder" [src:mondo-2026-hemolytic-anemia-ak-deficiency]. The MONDO text describes a moderate-to-severe chronic nonspherocytic hemolytic anemia, with possible transfusion or splenectomy and possible psychomotor impairment [src:mondo-2026-hemolytic-anemia-ak-deficiency]. The causal gene is AK1 (HGNC:361; NCBIGene:203) at 9q34.11, with 9 exons; the RefSeq summary links a "functionally inadequate enzyme" to nonspherocytic hemolytic anemia, and the gene is highly expressed in skeletal muscle, brain and erythrocytes [src:ncbi-2026-gene-203-ak1-summary][src:monarch-2026-mondo-0012967-associations]. Inheritance is autosomal recessive [src:jax-2026-monarch-omim-612631-annotation]. Monarch classes it as a subclass of congenital nonspherocytic hemolytic anemia (MONDO:0006506) [src:monarch-2026-mondo-0012967-associations]. Orphanet gives a prevalence class below 1 per 1,000,000 and onset in the neonatal, infantile or childhood period (read from search snippets, not verified on the page) [src:orphanet-2026-orpha-86817-icd10-snippet]. This is not AK2 deficiency (reticular dysgenesis), which is a separate disease.

### Key identifiers

| Resource | Identifier | Source |
|---|---|---|
| OMIM | 612631 (gene MIM 103000) | [src:jax-2026-monarch-omim-612631-annotation][src:ncbi-2026-gene-203-ak1-summary] |
| Orphanet | ORPHA:86817 | [src:mondo-2026-hemolytic-anemia-ak-deficiency] |
| ICD-10 | D55.3 (from search snippet, unverified) | [src:orphanet-2026-orpha-86817-icd10-snippet] |
| ICD-11 | 3A10.Y, "Other specified hereditary haemolytic anaemia"; inclusion term "Haemolytic anaemia due to adenylate kinase deficiency" (mirror page snippet) | [src:findacode-2026-icd11-3a10-y-hereditary-haemolytic] |
| MeSH | C567228 (supplementary concept, introduced 2012-11-05; maps to D000743) | [src:nlm-2026-mesh-c567228-adenylate-kinase-deficiency] |
| MONDO | MONDO:0012967 | [src:mondo-2026-hemolytic-anemia-ak-deficiency] |
| MedGen / UMLS | MedGen 390802; UMLS C2675459 | [src:ncbi-2026-medgen-390802-hemolytic-anemia-ak] |
| DOID | 0051004 | [src:mondo-2026-hemolytic-anemia-ak-deficiency] |
| GARD | 0016760 | [src:mondo-2026-hemolytic-anemia-ak-deficiency] |
| SNOMED CT | 766982000 | [src:mondo-2026-hemolytic-anemia-ak-deficiency] |

MONDO's cross-references list no ICD-10 or ICD-11 code, so those two codes rest on Orphanet and ICD-11 snippets [src:mondo-2026-hemolytic-anemia-ak-deficiency].

### Synonyms

MONDO exact synonyms are "adenylate kinase deficiency, hemolytic anemia due to" and its "anaemia" spelling variant [src:mondo-2026-hemolytic-anemia-ak-deficiency]. MedGen records the OMIM phenotype name "ANEMIA, CONGENITAL, NONSPHEROCYTIC HEMOLYTIC, 3" and the abbreviation "CNSHA3" [src:ncbi-2026-medgen-390802-hemolytic-anemia-ak]. MedGen also attaches OMIM 103000 (the gene MIM) to this concept's names; this is a MedGen name mapping not confirmed by OMIM in the card [src:ncbi-2026-medgen-390802-hemolytic-anemia-ak]. "Red cell adenylate kinase deficiency" is an OMIM-sourced synonym in NCI metadata [src:ncbi-2026-medgen-479882-erythrocyte-ak-deficiency].

### Separate NCI MedGen concept

MedGen holds a second, distinct concept, "Erythrocyte Adenylate Kinase Deficiency" (MedGen 479882; NCI C3278252), defined as "An autosomal recessive disorder caused by mutation of the AK1 gene." [src:ncbi-2026-medgen-479882-erythrocyte-ak-deficiency] It is associated with moderate to severe non-spherocytic hemolytic anemia and, in some cases, intellectual disability and psychomotor impairment [src:ncbi-2026-medgen-479882-erythrocyte-ak-deficiency]. Curators should treat 390802 and 479882 as two concepts for one entity and map them deliberately.

### Provenance of the information

The database records above are aggregated resources, not patient-level data. They rest on a small number of published case reports: authors in 2022 and 2023 counted "only 14 unrelated families have been reported thus far" [PMID:35509045] and "to date described only in 14 unrelated families worldwide" [PMID:37782390]. Monarch holds only five associations for the disease, and its single frequency-qualified phenotype, reduced erythrocyte adenylate kinase activity (HP:6000558, 6/6), is sourced to one 1994 paper [src:jax-2026-monarch-omim-612631-annotation][src:monarch-2026-mondo-0012967-associations][PMID:7947281]. Patient-level details are covered in later sections.
## 2. Etiology

### Disease causal factors
The disease is an autosomal-recessive red-cell enzymopathy caused by biallelic loss-of-function variants in *AK1*. UniProt describes "An autosomal recessive disease characterized by hemolytic" anemia and undetectable erythrocyte adenylate kinase activity [src:uniprot-2026-p00568-ak1]. The NCBI RefSeq summary says: "Certain mutations in this gene resulting in a functionally inadequate enzyme are associated with a rare genetic disorder causing nonspherocytic hemolytic anemia." [src:ncbi-2026-gene-203-ak1-summary] The enzyme "Catalyzes the reversible transfer of the terminal phosphate" between ATP and AMP [src:uniprot-2026-p00568-ak1]. Heterozygous carriers are generally healthy: in one Italian family the parents and brother "had approximately 50% normal AK activity" [PMID:9432020], and Chinese carrier parents "were asymptomatic" [PMID:35509045]. A 1994 family study found that "heterozygous state was not accompanied by disease" [PMID:7947281].

Whether AK1 deficiency alone is sufficient to cause hemolysis is disputed. A child with hemolytic anemia and severe erythrocyte AK deficiency had a sibling who was equally deficient but had no hemolysis; the cause of the proband's hemolysis was not identified, and the authors suggested another enzyme defect or an interaction (human family study, abstract only) [PMID:6308059]. A 1996 review noted that "there is doubt about the capacity of this single enzyme deficiency to produce hemolysis" [PMID:8890581]. A fifth kindred concluded "AK deficiency per se may not cause hemolytic anemia" and found undetectable AMP:GTP phosphotransferase activity in the proband and a parent, so several phosphotransferase defects together may shorten red-cell survival [PMID:1646049]. Against this, most recent case reports attribute severe transfusion-dependent anemia to AK1 variants with other common hemolysis enzymes normal, for example G6PD, PK and P5N in a Chinese patient [PMID:35509045] and G6PD and pyruvate kinase in an Indian patient [PMID:37782390]. The evidence is mostly single cases and abstract-level reports, and the question is not settled.

### Genetic risk factors
**Causal variants.** Reported variants include missense, nonsense, frameshift and in-frame deletion changes; they are tabulated in Section 4. Authors' counts differ: "only 14 unrelated families have been reported thus far" [PMID:35509045], and "Only ten mutations have been detected in the AK1 gene to date." [PMID:34321014]. Consanguinity is documented for some families, for example an American infant whose parents were first cousins [PMID:12649162], but not for others, such as Italian siblings whose parents were not consanguineous [PMID:10233365].

**Co-inherited G6PD deficiency.** In a family with AK deficiency, "Patients also deficient in G6PD suffer from a more severe haemolytic anaemia with haemoglobin levels around 6 g/dl", against 8-9 g/dl for AK deficiency alone [PMID:7947281]. A later paper, citing earlier work on an Arab family, says that in an Arab family hemolysis was "only observed in the patient with concurrent severe G6PD deficiency" [PMID:40016400]. This is secondary citation of older reports whose primary texts are not in the cards.

**Co-inherited thalassemia.** A Chinese boy with a homozygous *AK1* frameshift (c.464delA) also carried an alpha-thalassemia deletion (--SEA) and mild beta-thalassemia (βCD41-42). The authors believe the thalassemia "contributes to the exacerbation of hemolytic anemia" [PMID:40016400]. This is a single case with no comparison group, so the modifier effect is a hypothesis.

**Other modifiers.** The cards contain no evidence on modifier genes other than G6PD, thalassemia and the possible AMP:GTP phosphotransferase defect above [PMID:1646049].

### Environmental risk factors
No environmental, dietary, drug or infectious risk factors for AK1 deficiency are documented in the cards. Section 5 gives the supporting detail.

### Protective factors
*Genetic.* Residual enzyme activity may modulate severity, but the data conflict. One report, citing earlier work, states that partial residual activity of 20-50% of normal "can only exhibit mild to moderate hemolytic anemia with normal mental development" [PMID:35509045]. In contrast, a proband with activity about 60% of normal still needed transfusions, and the authors state that "the severity of anemia does not directly correlate with enzyme activity levels" [PMID:40016400]. Compensating pathways have been proposed. Red cells with undetectable spectrophotometric AK activity still incorporated 14C-adenine at about half the expected rate, "suggesting the possibility of an alternative pathway for the formation of ADP from AMP" [PMID:1646049]. In the sibling study, about 1/2,000 of normal activity could be documented by sensitive assays; this residual activity was not inhibited by N-ethylmaleimide, unlike AK1 [PMID:6308059]. A general review of red-cell enzyme deficiencies proposed that "redundancies in metabolism exist which allow the erythrocyte to compensate for the enzyme deficiency" [PMID:6232925]. These mechanisms have not been shown to explain the variable phenotype.

*Environmental.* None known.

### Gene-environment interactions
None are documented in the cards.
## 3. Phenotypes

### Overview and evidence quality

AK1 deficiency is documented almost entirely as single-patient or single-family case reports, many of them abstract-only in the evidence base. The counts below are therefore tallies of what was reported, not prevalences. Authors give different totals: "only 14 unrelated families have been reported thus far" [PMID:35509045], 14 families and 11 AK1 mutations [PMID:37782390], and a twelve-family table in the 2025 Chen paper [PMID:40016400]. Monarch lists only three HPO-annotated features: autosomal recessive inheritance, hemolytic anemia and reduced erythrocyte AK activity [src:monarch-2026-mondo-0012967-associations]. Orphanet gives an age of onset of "Childhood, Infancy, Neonatal" [src:orphanet-2026-orpha-86817-icd10-snippet]; this came from a search snippet and was not verified on the page.

### Reported cases (per-patient table)

Ages marked "(Chen)" come from Table 3 of [PMID:40016400], not from the original report. Hb is given as reported. "–" means not available in the retrieved text.

| Reference | Origin | Age at presentation | Hb | Key features | Neuro status | Treatment |
|---|---|---|---|---|---|---|
| Szeinberg 1969 [PMID:4179026] | – | – | – | Title only: erythrocyte AK deficiency | – | – |
| Boivin 1971 [PMID:5546784] | – | – | – | Congenital non-spherocytic hemolytic anemia; AK <1–13% of normal as cited by [PMID:35509045] | Intellectual disability, attributed to birth forceps delivery and resuscitation [PMID:35509045] | – |
| Beutler 1983 [PMID:6308059] | – | Child | – | Hemolytic anemia; ~1/2,000 residual AK; equally deficient sibling had no hemolysis | – | – |
| Miwa 1983 [PMID:6305188] | Japan | 10 y; anemia since neonatal period | "moderate to mild" anemia | Hepatosplenomegaly; AK 44% of normal | Normal | – |
| Matsuura 1989 [PMID:2542324] | Japan (Chen) | – | – | Arg128Trp; hemolytic anemia | – | – |
| Lachant 1991 [PMID:1646049] | – | Young female | – | Chronic hemolysis; undetectable AK; parents half-normal | – | – |
| Toren 1994 [PMID:7947281] | One family, 6 children | – | 8–9 g/dl; ~6 g/dl with G6PD deficiency (3 of 6) | Chronic non-spherocytic hemolysis | Mentally retarded | Splenectomy in 5/6: complete remission |
| Qualtieri 1997 [PMID:9432020] | Italy | Child (9 y, F; Chen) | – | AK undetectable; reticulocytes 6.9%; Tyr164Cys; splenomegaly (Chen) | – | – |
| Bianchi 1999 [PMID:10233365] | Italy, 2 siblings | 7 y M, 8 y F (Chen) | Mild anemia | AK undetectable; Arg107Stop | Psychomotor impairment (both) | – |
| Corrons 2003, pt 1 [PMID:12649162] | Spain | 2 y M (Chen) | – | Neonatal icterus, splenomegaly; Gly40Arg/Gly64Arg | No psychomotor impairment | Transfusion until age 2 y |
| Corrons 2003, pt 2 [PMID:12649162] | USA, consanguineous | 11 months (Chen) | – | Neonatal icterus, anemia; GAC deletion | No psychomotor impairment | – |
| Fermo 2004 [PMID:15315793] | S. Italy | 3 y F | – | Severe anemia; AK 22%; delG138 | – | Occasional transfusion |
| Japanese case, Arg97Trp [PMID:40016400] | Japan | 6 y F (Chen) | – | "Severe" anemia | Psychomotor retardation | – |
| Dongerdiye 2019 [PMID:30918013] | India | 6 y M | – | AK 30% of normal; 32 relatives screened | Chen lists psychomotor retardation; [PMID:35509045] states none | – |
| Dongerdiye 2021 [PMID:34321014] | India | 5 y M; severe neonatal jaundice | 5–7 g/dl | LDH 3400 U/L; retics 0.8%; liver 4 cm, spleen to umbilicus; AK 38.0 IU/gHb | No delay observed | Regular transfusion |
| He 2022 [PMID:35509045] | China | 3 y 10 mo; neonatal hyperbilirubinemia | 59 g/L | Neonatal bilirubin 516 µmol/L; retics 11.3%; LDH 3392 U/L | Mild intellectual disability | Exchange transfusion (neonate); regular transfusion, Hb ~100 g/L |
| Panda 2023 [PMID:37782390] | India (Odisha) | Symptomatic from 6 mo; seen at 8 y F | 3.0 g/dl | LDH 1775; retics 13.5%; unconjugated hyperbilirubinemia; splenohepatomegaly | Not reported | Transfusion every 1–2 months |
| Chen 2025 [PMID:40016400] | China | Pallor at 6 mo; 5–6 y M | 58 g/L | Neonatal jaundice; hepatosplenomegaly; LDH 1,428 U/L; retics 0.29 ×10^12/L; AK ~60% of normal; coinherited thalassemia | Normal | Transfusion every 3 months |
| Niizuma 2017 [PMID:28211224] | – | – | – | Title only: splenectomy resolved hemolysis | – | Splenectomy |
| Kedar 2019 [PMID:31401766] | India | – | – | One AK-deficient patient among 21 transfusion-dependent patients; no details | – | Transfusion-dependent cohort |

### Phenotype-by-phenotype findings

**Hemolytic anemia** (disease-defining; chronic; congenital). Severity varies from mild to transfusion-dependent. Toren reported 8–9 g/dl, or about 6 g/dl with G6PD deficiency [PMID:7947281]. The most severe Hb values are 3.0 g/dl [PMID:37782390], 5–7 g/dl [PMID:34321014] and 58–59 g/L [PMID:40016400][PMID:35509045]. Chen's table calls the Italian, Spanish and American cases mild or moderate and states that "with the exception of case 9, all other cases presented with mild anemia that did not necessitate blood transfusions" [PMID:40016400]. That sentence conflicts with the same table, which grades several cases moderate or severe, and with the transfusion histories above.

**Whether AK deficiency alone causes hemolysis is disputed.** Beutler described "an equally enzyme-deficient sibling had no evidence" of hemolysis, and the proband's hemolysis cause "was not identified" [PMID:6308059]. Lachant concluded "deficiency per se may not cause hemolytic anemia" and proposed multiple phosphotransferase defects [PMID:1646049]. Chen found no correlation between enzyme activity and anemia severity [PMID:40016400].

**Reticulocytosis.** Elevated in 4 cases with values: 6.9% [PMID:9432020], 11.3% [PMID:35509045], 13.5% [PMID:37782390] and 0.29 ×10^12/L, against a reference of 0.024–0.084 [PMID:40016400]. One case at Hb 5–7 g/dl had only 0.8% [PMID:34321014].

**Jaundice and hyperbilirubinemia.** Neonatal jaundice is documented in 5 patients: both Corrons patients [PMID:12649162], plus [PMID:34321014], [PMID:35509045] and [PMID:40016400]. The He neonate needed exchange transfusion (bilirubin 516 µmol/L) [PMID:35509045]. Panda's child had unconjugated hyperbilirubinemia, total/direct 6.9/0.7 [PMID:37782390]. Chen's proband had raised total, direct and indirect bilirubin [PMID:40016400].

**Splenomegaly or hepatosplenomegaly.** Reported in about 7 cases: Miwa [PMID:6305188], the Spanish boy [PMID:12649162], [PMID:34321014], [PMID:37782390], [PMID:40016400] (spleen 119 mm), and two Italian cases via Chen's table [PMID:40016400].

**Raised LDH.** 1,428 U/L [PMID:40016400], 1775 [PMID:37782390], 3392 [PMID:35509045] and 3400 U/L (reference 140–280) [PMID:34321014]. LDH was not reported in older cases.

**Reduced red-cell AK activity.** Reported in all assayed patients. Activity was undetectable in Italian cases [PMID:9432020][PMID:10233365][PMID:1646049]. It was 22% [PMID:15315793], 30% [PMID:30918013], 44% [PMID:6305188] and ~60% [PMID:40016400] of normal in others. HPO annotates this as 6/6 [src:jax-2026-monarch-omim-612631-annotation]. Heterozygous parents had intermediate activity and were asymptomatic [PMID:35509045][PMID:15315793]. Chen's proband's heterozygous mother had normal activity [PMID:40016400].

**Psychomotor or intellectual impairment (variable, inconsistent).** Impairment is reported in Toren's family [PMID:7947281], both Italian siblings [PMID:10233365], He's patient (mild, by C-WYCSI) [PMID:35509045] and the Japanese Arg97Trp case [PMID:40016400]. Normal development is reported in Miwa [PMID:6305188], both Corrons patients [PMID:12649162], [PMID:34321014] and [PMID:40016400]. Corrons states "In neither case was psychomotor" impairment observed [PMID:12649162]. The Indian p.Arg138His case is described as "without mental and psychomotor retardation" [PMID:35509045], but Chen's table lists psychomotor retardation for the same family [PMID:40016400].

**Transfusion dependence.** Regular in 4 recent cases (every 1–2 months [PMID:37782390], every three months [PMID:40016400], regular [PMID:34321014][PMID:35509045]). Corrons' patient was transfused until age 2 [PMID:12649162], and Fermo's patient only occasionally [PMID:15315793].

**Gallstones.** No individual AK1 case report in the retrieved sources documents gallstones. However, the Mayo Clinic Laboratories test description states that affected homozygotes have "hyperbilirubinemia and gallstones" [src:mayo-nd-ak-enzyme-activity]; this is a laboratory catalog statement without case-level support, so frequency is unknown. Grace lists gallstones among symptoms of PK and other glycolytic disorders, not AK [PMID:29803284].

### QoL impact

No formal quality-of-life data exist in the retrieved sources.

### Suggested HPO terms (suggestions; verify IDs before use)

Hemolytic anemia HP:0001878; reduced erythrocyte adenylate kinase activity HP:6000558 (both already annotated [src:monarch-2026-mondo-0012967-associations]); autosomal recessive inheritance HP:0000007; reticulocytosis HP:0001923; jaundice HP:0000952; hyperbilirubinemia HP:0002904; neonatal jaundice (term to be looked up); splenomegaly HP:0001744; hepatosplenomegaly HP:0001433; increased LDH (term to be looked up); intellectual disability HP:0001249; cholelithiasis HP:0001081 (no case evidence); neonatal onset HP:0003623; infantile onset HP:0003593.
## 4. Genetic/Molecular Information

### Causal gene
*AK1* (adenylate kinase 1, cytosolic) has HGNC:361, NCBI Gene 203, Ensembl ENSG00000106992 and UniProt P00568 (KAD1_HUMAN, 194 aa) [src:uniprot-2026-p00568-ak1]. The gene MIM is 103000 and the phenotype MIM is 612631 [src:uniprot-2026-p00568-ak1]. The NCBI gene record gives "Chromosome: 9; map location: 9q34.11" and the GRCh38 span NC_000009.12 127879620 to 127866479 [src:ncbi-2026-gene-203-ak1-summary]. UniProt lists MANE-Select transcript ENST00000644144.2 (ENSP00000494600.1), RefSeq NM_000476.3/NP_000467.1, and a second RefSeq NM_001318121.1/NP_001305050.1 [src:uniprot-2026-p00568-ak1]. The protein is a cytoplasmic monomer with CORE, NMP-binding (residues 38-67) and LID (131-141) domains. UniProt lists AMP-binding residues including 39, 44, 101, 138 and 149, and ATP-binding residues including 132 [src:uniprot-2026-p00568-ak1]. Expression is "highly expressed in skeletal muscle, brain and erythrocytes" [src:ncbi-2026-gene-203-ak1-summary].

Exon count differs by source. NCBI gives "exon count 9" [src:ncbi-2026-gene-203-ak1-summary], whereas older and recent papers describe a 12 kb gene with 7 exons [PMID:2542324][PMID:40016400]. Exon labels in case reports (exon 4 to 7) follow the 7-exon scheme and may not match current transcript exon numbers.

### Reported variants
All cDNA positions below use NM_000476.3 numbering, with A of the initiator ATG as c.1 and Met as codon 1. UniProt numbers the chain 1..194 and notes N-acetylmethionine at position 1, so protein numbering includes the initiator Met [src:uniprot-2026-p00568-ak1]. Paper-level cDNA positions agree with this scheme (for example c.118G>A is codon 40, and c.382C>T is codon 128).

| cDNA | Protein | Type | Zygosity; family origin | Residual activity | Functional data | ClinVar | Source |
|---|---|---|---|---|---|---|---|
| c.71A>G | p.Gln24Arg | missense | compound het with c.413G>A; India | 30% of normal | in silico, modelling only | not in retrieved records | [PMID:30918013] |
| c.118G>A | p.Gly40Arg | missense | compound het with Gly64Arg; Spain | "severe" deficiency | recombinant: severely reduced activity | Pathogenic, no criteria (VCV000018266) | [PMID:12649162][PMID:17662886][src:ncbi-2026-clinvar-ak1-variant-records] |
| c.138delG (c.139del in ClinVar) | p.Val47Serfs*45 (Chen); Val47fs (ClinVar); "Glu46del" (Dongerdiye) | frameshift | homozygous; Italy | 22% of normal | none | Pathogenic, no criteria (VCV000018269) | [PMID:15315793][PMID:40016400][PMID:34321014][src:ncbi-2026-clinvar-ak1-variant-records] |
| c.190G>A | p.Gly64Arg | missense | compound het with Gly40Arg; Spain | "severe" deficiency | recombinant: severely reduced | Pathogenic, no criteria (VCV000018267) | [PMID:12649162][PMID:17662886][src:ncbi-2026-clinvar-ak1-variant-records] |
| c.223dupA | p.Met75Asnfs*19 (stop at aa 93) | frameshift | compound het with c.413G>A; China | not measured; authors speculate | none | not in retrieved records | [PMID:35509045][PMID:40016400] |
| c.289C>T | p.Arg97Trp | missense | Japan | not in cards | none in cards | not in retrieved records | secondary listing only [PMID:34321014][PMID:40016400] |
| c.301C>A | p.Gln101Lys | missense | homozygous; India | 38.0 IU/g Hb (ref 297-360) | in silico only | Pathogenic, single submitter (VCV001162194) | [PMID:34321014][src:ncbi-2026-clinvar-ak1-variant-records] |
| c.319C>T | p.Arg107Ter | nonsense | homozygous siblings; Italy ("AK Fidenza") | undetectable | none | P/LP, multiple submitters, no conflicts (VCV000018264) | [PMID:10233365][src:ncbi-2026-clinvar-ak1-variant-records] |
| c.382C>T | p.Arg128Trp | missense | proband; mutant allele maternal; Japan | not in abstract | recombinant: reduced activity, decreased solubility | Pathogenic, no criteria (VCV000018263) | [PMID:2542324][PMID:17662886][src:ncbi-2026-clinvar-ak1-variant-records] |
| c.413G>A | p.Arg138His | missense | compound het (India, with Gln24Arg; China, with c.223dupA) | India 30% or 21.2%; China not stated | modelling: diminished hydrogen bonding | not in retrieved records (c.412C>T Arg138Cys is VUS) | [PMID:30918013][PMID:35509045] |
| c.418_420delGAC | p.Asp140del (UniProt, Abrusci) / p.Asp141del (ClinVar, Chen) | in-frame deletion | homozygous; USA, parents first cousins | severe | recombinant: severely reduced | Pathogenic, no criteria (VCV000018268) | [PMID:12649162][PMID:17662886][src:ncbi-2026-clinvar-ak1-variant-records] |
| c.464delA | p.Lys155Argfs*39 | frameshift | homozygous; China | about 60% of normal (authors) | none; authors classify likely pathogenic (ACMG) | not in retrieved records | [PMID:40016400] |
| c.491A>G | p.Tyr164Cys | missense | homozygous; Italy | undetectable | recombinant: gross stability defect | Pathogenic, no criteria (VCV000018265) | [PMID:9432020][PMID:17662886][src:ncbi-2026-clinvar-ak1-variant-records] |
| c.518T>G | p.Val173Gly | missense | homozygous; India (Odisha) | not reported | none (NGS only) | not in retrieved records | [PMID:37782390] |

Residual activity values are heterogeneous (spectrophotometric activity, IU/g Hb, or percent of control) and are not directly comparable. The Chinese c.464delA proband's table reports AK in pg/ml [PMID:40016400]. Repeated transfusion complicates measurement: in the Indian Arg138His case, after repeated transfusion "AK activity detection was slightly below the normal range (92% of normal)" [PMID:35509045].

### ClinVar-only variants and database counts
ClinVar returned 158 AK1 records: "Pathogenic: 48" (many are copy-number records), 47 uncertain significance, 30 likely benign, 14 benign, 4 likely pathogenic [src:ncbi-2026-clinvar-ak1-variant-records]. These are submitted classifications, not expert-panel reviews. Records tagged with hemolytic anemia due to AK deficiency that have no paper in the cards are c.166A>T p.Lys56Ter (likely pathogenic, VCV004081098), c.44-5_48delinsC (likely pathogenic, VCV004081099), c.248A>G p.Lys83Arg (conflicting, VCV004541480), c.530G>A p.Gly177Asp (VUS, VCV002690869), c.530G>T p.Gly177Val (VUS, VCV000811970) and c.148_149delinsAA p.Gly50Asn (VUS, VCV002438949) [src:ncbi-2026-clinvar-ak1-variant-records]. c.395G>A p.Arg132His is likely pathogenic with condition "not provided" (VCV001175800) [src:ncbi-2026-clinvar-ak1-variant-records]. A heterozygous AK1 p.G50N variant was listed in a 122-patient NGS cohort, alongside a KCNN4 (Gardos channel) variant; its clinical relevance was not described [PMID:34093240]. Many intronic and synonymous records tagged with the AK deficiency condition are benign or likely benign, so a condition label in ClinVar does not itself imply pathogenicity [src:ncbi-2026-clinvar-ak1-variant-records].

gnomAD v4 variant-level frequencies for these specific variants are not available in the cards. The gnomAD record lists 11 ClinVar P/LP AK1 variants by genomic coordinate only, without protein names or allele counts [src:gnomad-nd-ak1-constraint-lof]. Gene-level data: 55 LoF-type variants with a summed allele count of 105 across genome and exome records [src:gnomad-nd-ak1-constraint-lof]. AK1 is not LoF-constrained (pLI 0.009; observed LoF 13 versus 23.9 expected; o/e 0.54, 90% CI 0.35-0.86), which is consistent with carriers being unaffected [src:gnomad-nd-ak1-constraint-lof].

### Variant classes and ACMG state
Missense changes predominate, with nonsense, frameshift and one in-frame deletion also reported. One paper notes that "missense mutations in the AK-1 gene were found to be the most prevalent form of variation" with exons 4-6 as a hotspot [PMID:40016400]. An early review noted that missense changes had been found in AK deficiency among other rare enzymopathies [PMID:8579052]. Counts of known variants differ by paper: ten [PMID:34321014], 11 [PMID:35509045][PMID:37782390], and 11 listed in the Dongerdiye table, which includes the author's own [PMID:34321014]. No ClinGen expert-panel curation appears in the cards. The ACMG evidence is a case-level assertion: the c.464delA variant was classified likely pathogenic by its authors [PMID:40016400]. The Gln101Lys authors used six in-silico tools and no functional assay [PMID:34321014].

### Germline versus somatic
All variants are germline and inherited, as shown by parental heterozygosity in several families [PMID:9432020][PMID:34321014]. No somatic AK1 variants are reported in the cards.

### Functional consequences
Recombinant human AK1 mutants expressed in E. coli showed that "Four mutant enzymes (Gly40Arg, Gly64Arg, Arg128Trp, Asp140del) were severely affected in activity", with "catalytic efficiency of four orders of magnitude lower than the wild-type", whereas "one (Tyr164Cys) was grossly perturbed in protein stability" [PMID:17662886]. Catalytic and stability defects are therefore distinct mechanisms. The authors state the findings "support the cause-effect relationship between AK1 mutations and hemolytic anemia" [PMID:17662886]. The Arg128Trp change was first characterised using the chicken equivalent mutant, which had reduced catalytic activity and decreased solubility [PMID:2542324]. UniProt records that the same change in chicken AK "shows reduced adenylate kinase activity" [src:uniprot-2026-p00568-ak1]. The Arg107Ter variant gives a "truncated protein of 107 amino acids in comparison with the 194 of the normal one" [PMID:10233365], and the siblings had undetectable AK activity [PMID:10233365]; other truncating variants have no enzyme data beyond the authors' prediction of loss of function. Computational modelling (SWISS-MODEL) of Arg138His predicts "diminished hydrogen bonding" [PMID:35509045], and Gln101 is described as an AMP-binding residue conserved across species [PMID:34321014]. These are predictions only; no recombinant data exist in the cards for Gln24Arg, Gln101Lys, Arg138His, Val173Gly or the frameshifts.

### Modifier genes, epigenetics, chromosomal abnormalities
Modifiers are co-inherited G6PD deficiency and alpha/beta-thalassemia, each documented in single reports (Section 2) [PMID:7947281][PMID:40016400]. Epigenetic mechanisms are not reported in the cards. No cytogenetic abnormality causing AK1 deficiency is reported. ClinVar holds 9q34.11-region copy-number records, but these span multiple genes and carry neurodevelopmental or unspecified conditions, so they cannot be attributed to AK1 deficiency [src:ncbi-2026-clinvar-ak1-variant-records].

### Nomenclature inconsistencies for curators
- The frameshift is written delG138 (premature stop at codon 91) [PMID:15315793], p.Val47Serfs*45 [PMID:40016400], c.139del p.Val47fs in ClinVar, and "p.Glu46del" labelled "Frameshift" [PMID:34321014]. Fermo's codon 91 stop matches Val47Serfs*45.
- The GAC deletion is c.418_420del, but Corrons places it at "nucleotide (nt) 498 to 500" and "predicting deletion of either aspartic acid" [PMID:12649162]. Residue is named 140 or 141 across sources.
- Bianchi reports a "truncated protein of 107 amino acids" for p.Arg107Ter [PMID:10233365]; standard counting would leave 106 residues.
- The original Gly40Arg/Gly64Arg pair is listed as 118G>A/190G>A [PMID:12649162], and Abrusci lists "118G>A, 190G>A, 382C>T, 418-420del, and 491A>G" without mapping each to a protein change [PMID:17662886].

### Ontology suggestions (not from the cards)
GO:0004017 (AMP kinase activity) and GO:0046034 (ATP metabolic process) are listed in UniProt [src:uniprot-2026-p00568-ak1]; CHEBI:16027 (AMP), CHEBI:16761 (ADP), CHEBI:15422 (ATP), CL:0000232 (erythrocyte) and HP:0001878 (hemolytic anemia) are suggestions.
## 5. Environmental Information

### Environmental and lifestyle factors
No environmental or lifestyle factor has been documented as a cause or modifier of AK1 deficiency in the cards. The case reports are of congenital, early-onset disease (pallor from six months of age, neonatal jaundice) that is explained by biallelic *AK1* variants rather than by exposure [PMID:40016400][PMID:34321014]. The cards report no dietary, occupational or lifestyle associations and contain no systematic search for environmental triggers, so absence of documentation is not proof of absence.

### Drugs and chemicals
No drug or chemical trigger of hemolysis is documented for AK1 deficiency. One Chinese case report records that the patient "had no known history of G6PD deficiency, infectious diseases such as hepatitis or tuberculosis, significant trauma, surgeries, or allergies to drugs or foods" [PMID:40016400]. The reports describe chronic hemolysis with transfusion requirements, and none describes an exposure-linked crisis [PMID:34321014][PMID:37782390].

### Infectious agents
No infectious trigger is documented. The same Chinese boy was admitted for "exacerbation of pallor, accompanied by a cough lasting five days" [PMID:40016400]. The authors did not describe this as an infection-triggered crisis, and the card holds no data to show that it was. The Indian proband in another report had "no history of fever and skin rashes" [PMID:34321014]. No other card addresses infection.

### Perinatal and iatrogenic factors
Perinatal events have been raised only as confounders of the neurological phenotype. A 1971 patient with severe red-cell AK deficiency had intellectual disability that was "attributed to the forceps delivery and resuscitation at birth" (as recounted in a 2022 case report, secondary citation) [PMID:35509045]. Transfusion can confound enzyme measurement: after repeated transfusion, AK activity in an Indian patient was "slightly below the normal range (92% of normal)" [PMID:35509045].

### Contrast with G6PD deficiency
G6PD deficiency is described as destabilizing red cells "leading to oxidative damage and subsequent hemolysis" [PMID:40016400]. No comparable oxidant or drug-induced trigger is documented for AK1 deficiency. The one environmental-adjacent interaction in the literature is genetic: co-inherited G6PD deficiency worsened anemia in an AK-deficient family (haemoglobin about 6 versus 8-9 g/dl) [PMID:7947281]. The cards do not say whether oxidant exposure aggravates hemolysis in AK-deficient patients.
## 6. Mechanism / Pathophysiology

**Evidence caveat.** The mechanism is only partly demonstrated. Patient data come from single-case or single-family reports, several known to us only as abstracts. Recombinant-enzyme work covers only some variants. No source we hold shows how AK1 loss shortens red-cell survival. That link is inferred from general red-cell enzymopathy principles, and several sources doubt that AK deficiency alone suffices.

### Causal chain (biallelic AK1 variant to phenotype)

1. Biallelic *AK1* variants (missense, nonsense, frameshift, in-frame deletion) lead to a catalytically dead, unstable or truncated AK1 protein. **Demonstrated** in vitro for five patient variants: four mutants had "catalytic efficiency of four orders of magnitude lower than the wild-type" and Tyr164Cys was "grossly perturbed in protein stability" [PMID:17662886]. The Arg107Stop allele gives "a truncated protein of 107 amino acids in comparison with the 194 of the normal one" [PMID:10233365]. Frameshift alleles are only **inferred** to be loss-of-function [PMID:40016400] [PMID:35509045].
2. The protein defect results in undetectable or near-absent erythrocyte AK activity. **Demonstrated** in patients: a proband at 38.0 IU/g Hb against a control range of 297-360, with heterozygous parents at 192.0 and 208.0 [PMID:34321014]; undetectable activity with "approximately 50% normal AK activity" in the family of a Tyr164Cys proband [PMID:9432020]. UniProt defines the disease (CNSHA3) as "An autosomal recessive disease characterized by hemolytic" anemia with undetectable erythrocyte AK activity [src:uniprot-2026-p00568-ak1].
3. Loss of AK1 leads to loss of ATP + AMP ⇌ 2 ADP interconversion in a cell that has no other energy source. This results in disturbed adenine-nucleotide homeostasis. **Inferred.** The red cell "depends solely on the anaerobic conversion of glucose by the Embden-Meyerhof pathway for the generation and storage of high-energy phosphates" [PMID:16051738]. Patient nucleotide measurements are inconsistent (see Metabolic changes).
4. Disturbed nucleotide homeostasis, possibly with additional phosphotransferase defects, leads to reduced red-cell integrity and survival. **Inferred.** Red-cell enzymopathies in general "disturb the erythrocyte's integrity, shorten its cellular survival, and result in hemolytic anemia" [PMID:16051738]. Lachant proposed "multiple phosphotransferases" defects as the deleterious lesion [PMID:1646049].
5. Shortened survival results in chronic non-spherocytic hemolytic anemia (neonatal jaundice, splenomegaly, transfusion need in severe cases, raised LDH and bilirubin). **Demonstrated clinically** [PMID:12649162] [PMID:34321014] [PMID:40016400]. In the largest family, homozygotes had Hb 8-9 g/dl [PMID:7947281]. Splenic extravascular clearance is **inferred**: splenectomy "resulted in complete remission of the haemolytic process" in five of six family members [PMID:7947281].
6. **Branch A, neurological impairment in some patients.** Reduced AK1 activity in neurons may lead to AMPK dysregulation and neurodegeneration, resulting in psychomotor impairment or intellectual disability. **Inferred and unproven.** Some patients had it: Italian siblings [PMID:10233365], "mentally retarded" children in one family [PMID:7947281], and a boy with "intellectual disability and severe haemolytic anaemia" [PMID:35509045]. He et al. propose "Decreased AK1 protein enzyme activity causes AMPK dysregulation and thereby GSK3b activation, leading to neurodegeneration" [PMID:35509045]. Others had none: "In neither case was psychomotor" impairment seen in two patients [PMID:12649162], and neurological evaluation was normal in another [PMID:40016400].
7. **Branch B, enzyme-deficient without hemolysis.** In some deficient individuals, compensation prevents hemolysis. **Demonstrated as an observation, mechanism not identified.** A sibling "equally enzyme-deficient" had no hemolysis [PMID:6308059]; Beutler 1983 reviewed deficiencies tolerated because of metabolic "redundancies" [PMID:6232925].

### Molecular pathway: adenine nucleotide interconversion and AMP signalling

UniProt: AK1 "Catalyzes the reversible transfer of the terminal phosphate" group between ATP and AMP, is a monomer, and has a role in cellular energy homeostasis and adenine nucleotide metabolism [src:uniprot-2026-p00568-ak1]. Mg2+ is a cofactor (CHEBI:18420) [src:uniprot-2026-p00568-ak1]. The recombinant KM for AMP is 2.4 mM with ATP as donor [src:uniprot-2026-p00568-ak1]. Beyond the red cell, AK isoforms form a network (AK1-AK7) across compartments and body fluids, and AMP levels are proposed energy-sensing signals [PMID:19468337]. Disease links reviewed there are AK1 with hemolytic anemia, AK2 with reticular dysgenesis, and AK7 with ciliary dyskinesia [PMID:19468337]. Mouse and human serum work shows most circulating ADP is handled by the AK1 reaction [PMID:22637533]. AK1-knockout mouse muscle (animal model, not red cell) cannot sustain nucleotide ratios despite upregulated phosphoryl flux [PMID:11101510]. Whether AK1 loss changes AMP-sensing in red cells is **not reported**. Dzeja 2003 does not address erythrocytes [PMID:12756286].

### Protein dysfunction: catalytic versus stability mutants

Four patient variants (Gly40Arg, Gly64Arg, Arg128Trp, Asp140del) are catalytic-dead, and Tyr164Cys is a stability mutant [PMID:17662886]. The classes overlap. Arg128Trp also showed "a reduced catalytic activity as well as a decreased" solubility [PMID:2542324]. The Arg107Stop truncation and the frameshift alleles (p.Lys155Argfs*39; p.Met75Asnfs*19) are expected to remove the protein, but no protein data exist for them [PMID:10233365] [PMID:40016400] [PMID:35509045]. Modelling of p.Arg138His showed diminished hydrogen bonding, which is computational only [PMID:35509045]. For p.Gln101Lys no functional assay was done; six in silico tools predicted damage [PMID:34321014]. UniProt describes a LID domain that closes over the phosphoryl-transfer site on ATP binding, so mutations there plausibly impair catalysis [src:uniprot-2026-p00568-ak1]. This is inference. Missense variants are said to be the most common, with exons 4-6 a hotspot [PMID:40016400].

### Metabolic changes in patients

| Patient / source | AK finding | Other nucleotide data |
|---|---|---|
| Arg107Stop siblings [PMID:10233365] | undetectable | 2,3-DPG raised in both; AMP decreased "in one only" [PMID:10233365] |
| Tyr164Cys proband [PMID:9432020] | undetectable | 2,3-DPG and GSH normal; ATP raised, attributed to reticulocytosis (6.9%) |
| Beutler proband [PMID:6308059] | about 1/2,000 residual | 14C-adenine incorporated into ADP and ATP; leukocytes, fibroblasts, lymphoblasts kept about 17, 24, 74% of control AK |
| Lachant proband [PMID:1646049] | undetectable | 14C-adenine incorporated at about 50% of expected rate; AMP:GTP phosphotransferase undetectable |

Thus 2,3-DPG was raised in one report and normal in another, and ATP was raised, probably as a reticulocyte effect. No consistent signature (for example a low ATP or high AMP pattern) is established. Lachant suggests an alternative route for ADP formation from AMP [PMID:1646049]. Beutler's explanations for the residual activity are AK2 or guanylate kinase using AMP; that is the authors' speculation [PMID:6308059]. In the Tyr164Cys proband, raised pyruvate kinase and G6PD activities were attributed to the high reticulocyte count [PMID:9432020].

### Cellular processes, tissues and cell types

The primary affected cells are erythrocytes (mature) and and reticulocytes (reticulocytes were raised in one proband [PMID:9432020]). Hemolysis is non-spherocytic; enzymopathies are "commonly associated with normocytic normochromic hemolytic anemia" [PMID:24750686]. The spleen is the presumed site of destruction, consistent with splenomegaly [PMID:12649162] [PMID:40016400] and a spleen "up to the umbilicus" [PMID:34321014]. Neuronal involvement is a hypothesis. He et al. state AK1 expression "is uniquely confined to neurons, including Purkinje cells" in the cerebellum, but this is a discussion-section statement [PMID:35509045]. Alternative explanations for intellectual disability exist. A 1971 case's disability was attributed to forceps delivery and resuscitation, and the authors suggest only that intellectual disability "may be positively correlated with AK enzyme activity" [PMID:35509045].

### Modifiers and conflicting evidence

Whether AK deficiency alone causes hemolysis is contested. "AK deficiency per se may not cause hemolytic anemia" [PMID:1646049]. One review doubts "the capacity of this single enzyme deficiency to produce hemolysis" [PMID:8890581]. Beutler's proband had an unidentified cause of hemolysis [PMID:6308059]. Against this, normal G6PD, PK and P5N in one patient [PMID:35509045], and normal G6PD, PK and GPI in another [PMID:34321014], make a co-cause less likely. Authors of the recombinant study conclude the data "support the cause-effect relationship between AK1 mutations and hemolytic anemia" [PMID:17662886]. Modifiers: co-existing G6PD deficiency lowered Hb to about 6 g/dl [PMID:7947281]; co-inherited thalassemia "contributes to the exacerbation of hemolytic anemia" [PMID:40016400]. Severity varies: all but one earlier case had mild anemia without transfusion [PMID:40016400].

### Immune, epigenetic, omics and advanced technologies

- **Immune involvement:** none documented. One patient had negative direct and indirect Coombs tests [PMID:34321014].
- **Epigenetic changes:** not reported in the cards.
- **Molecular profiling in patients:** no transcriptomic, proteomic or metabolomic profiling. Targeted NGS or WES was used for diagnosis only [PMID:34321014] [PMID:40016400].
- **Advanced technologies:** only homology modelling [PMID:35509045] and recombinant kinetics [PMID:17662886].
- **Non-deficiency model:** AK1 overexpression worsens tau pathology in *Drosophila* and AK1 is raised in Alzheimer's disease brains [PMID:22419736]. This is a gain-of-expression model and does not model deficiency.

### Upstream versus downstream

Upstream: *AK1* variant, protein loss, near-zero erythrocyte AK activity (demonstrated). Midstream: altered nucleotide handling and secondary phosphotransferase defects (inferred, inconsistent). Downstream: shortened survival, hemolysis, splenic clearance (partly demonstrated). Neurological and absent-hemolysis branches are unresolved.

### Ontology suggestions

- **GO molecular function** (from UniProt cross-references): GO:0004017 (labelled "AMP kinase activity" there), GO:0050145 nucleoside monophosphate kinase activity, GO:0047506 dAMP kinase activity, GO:0004550 nucleoside diphosphate kinase activity, GO:0005524 ATP binding [src:uniprot-2026-p00568-ak1].
- **GO biological process** (UniProt): GO:0006172 ADP biosynthetic process, GO:0046033 AMP metabolic process, GO:0046034 ATP metabolic process, GO:0015949 nucleobase-containing small molecule interconversion, GO:0009142 nucleoside triphosphate biosynthetic process [src:uniprot-2026-p00568-ak1]. Suggested, not on cards: GO:0009117 nucleotide metabolic process.
- **GO cellular component:** GO:0005737 cytoplasm, GO:0005829 cytosol, GO:0070062 extracellular exosome [src:uniprot-2026-p00568-ak1].
- **CL (suggestions):** erythrocyte CL:0000232, reticulocyte CL:0000558, neuron CL:0000540 (for the unproven CNS branch).
- **CHEBI:** ATP CHEBI:30616, AMP CHEBI:456215, ADP CHEBI:456216, Mg2+ CHEBI:18420 [src:uniprot-2026-p00568-ak1]; 2,3-bisphosphoglycerate CHEBI:17720 is a suggestion not on the cards.
## 7. Anatomical Structures Affected

**Evidence caveat.** Anatomical data in the cards are clinical observations from single-case or small-family reports. No imaging, histology or tissue-level AK1 expression study in AK1-deficient patients is in the cards. Sites other than blood are therefore described as reported findings or inferences, not as demonstrated mechanisms.

### Organ level

| Organ / system | Finding | Evidence type | UBERON suggestion |
|---|---|---|---|
| Blood (erythrocytes) | Chronic non-spherocytic hemolytic anemia with undetectable or near-absent erythrocyte AK activity [src:uniprot-2026-p00568-ak1]. Hb 5-7 g/dl in one boy [PMID:34321014] and 58 g/L in another [PMID:40016400]; Hb 8-9 g/dl in a family [PMID:7947281]. | Human case reports and a family study | blood UBERON:0000178 |
| Spleen | Splenomegaly in a Spanish boy [PMID:12649162] and a spleen "up to the umbilicus" in an Indian boy [PMID:34321014]. Spleen 119 mm on ultrasound in another [PMID:40016400]. Splenectomy "resulted in complete remission of the haemolytic process" in five of six patients [PMID:7947281]. The spleen is the likely site of red-cell clearance (inferred). | Human case reports | spleen UBERON:0002106 |
| Liver | Hepatomegaly (liver 4 cm) with the splenomegaly [PMID:34321014]. Examination showed "palpable hepatosplenomegaly" in another patient [PMID:40016400]. | Human case reports | liver UBERON:0002107 |
| Central nervous system | Psychomotor impairment or intellectual disability in some patients only [PMID:10233365] [PMID:7947281] [PMID:35509045]. It was absent in others [PMID:12649162] [PMID:40016400] [PMID:34321014]. Brain imaging is not reported. | Human case reports | brain UBERON:0000955 |
| Bone marrow | Reticulocytosis is documented (6.9% in one proband [PMID:9432020]; 0.8% in an Indian boy [PMID:34321014]). Marrow morphology is not reported. | Human case reports | bone marrow UBERON:0002371 |
| Gallbladder | Not reported for AK1 deficiency in the cards. Gallstones are named in a review for pyruvate kinase and other glycolytic enzyme disorders, not AK [PMID:29803284]. | Review (abstract only) | not supported |

A Chinese proband had "thalassemic facies", but also co-inherited thalassemia, a confounder [PMID:40016400].

### Body systems

The principal system is hematopoietic (blood and reticuloendothelial clearance in the spleen). The nervous system is variably involved. The disease is systemic in that every erythrocyte lacks the enzyme.

### Tissue and cell level

Erythrocyte (CL:0000232) is the principal affected cell, and reticulocyte (CL:0000558) is the immature form, whose count was raised in one proband [PMID:9432020] [src:uniprot-2026-p00568-ak1]. Other cell types retain more activity than erythrocytes. In the proband of Beutler et al., leukocytes, fibroblasts and lymphoblasts kept "about 17, 24, and 74%, respectively, of the activity of the concurrent controls" [PMID:6308059]. The authors attribute this to AK2, an untested proposal [PMID:6308059]. Neuron (CL:0000540) is a suggested term for the CNS branch only. One report states that AK1 expression "is uniquely confined to neurons, including Purkinje cells" in the cerebellum, a discussion-section claim [PMID:35509045]. Purkinje cell (CL:0000121) is a suggestion. Human muscle involvement is not reported in the cards; mouse AK1 knockout work addressed skeletal muscle energetics [PMID:11101510].

### Subcellular localization

UniProt lists the subcellular location as cytoplasm [src:uniprot-2026-p00568-ak1]. Its GO cellular component annotations are GO:0005737 cytoplasm, GO:0005829 cytosol and GO:0070062 extracellular exosome [src:uniprot-2026-p00568-ak1]. AK1 is also active in cell-free serum, where most circulating ADP was metabolized by the AK1 reaction [PMID:22637533]. AK1 is a monomer [src:uniprot-2026-p00568-ak1].

### Lateralization

Not applicable. No laterality is reported. The defect is systemic.

## 8. Temporal Development

### Onset

Onset is congenital, usually neonatal or in infancy. Orphanet lists age of onset as "Childhood, Infancy, Neonatal" (search snippet, not verified on the page) [src:orphanet-2026-orpha-86817-icd10-snippet]. Neonatal presentation is documented in individual reports:

- Both patients of Corrons had neonatal icterus [PMID:12649162].
- An Indian boy had severe neonatal jaundice and later regular transfusions [PMID:34321014].
- A Chinese boy was hospitalized for severe neonatal hyperbilirubinemia and improved after exchange transfusion; his Hb was 129 g/L as a neonate and 59 g/L at 3 years [PMID:35509045].
- A Japanese girl showed "moderate to mild hemolytic anemia since the neonatal period" [PMID:6305188].
- Two children became symptomatic at 6 months: "She became symptomatic from 6 mo of age" [PMID:37782390] and "initially presented with pallor at six months of age" [PMID:40016400].
- Fermo's patient was first reported at age 3 with a history of severe anemia [PMID:15315793].

The disease is chronic from the outset. No acute-onset presentation is described in the retrieved sources.

### Progression and course pattern

The course is described as chronic and lifelong in effect, but no source gives longitudinal data on a defined cohort. Chen's proband had progressive pallor and "recurrent pallor" with transfusions every three months [PMID:40016400]. Panda's patient needed transfusions every 1–2 months [PMID:37782390]. Corrons' Spanish patient needed transfusions only until age 2 [PMID:12649162], which suggests that some patients become less transfusion-dependent with age. That is a single case, and the mechanism is unknown. The reported patients are children; ages in the retrieved cases are about 11 months to 10 years. Adult course, late complications and survival are not available in the cards. Hemolytic or aplastic crises are not described in any retrieved source, so a crisis pattern cannot be confirmed or excluded. The 2018 Grace review lists neonatal jaundice and gallstones for glycolytic enzymopathies in general, not AK [PMID:29803284].

### Stages

No staging system, classification of severity or natural-history staging exists for AK1 deficiency. Severity is described informally as mild, moderate or severe [PMID:40016400].

### Remission patterns

Splenectomy is the only intervention associated with remission. In Toren's family, "Splenectomy performed in five of the six patients resulted in complete remission of the haemolytic process" [PMID:7947281]. A 2017 case report title states that splenectomy "resolves" AK-deficiency hemolytic anemia, but no details were retrievable [PMID:28211224]. After splenectomy, relapse may occur through ectopic or accessory splenic tissue, a general point in congenital hemolytic anemias and not specific to AK [PMID:34627331]. Transfusion produces only symptomatic improvement, after which Hb rose to about 100 g/L in one patient [PMID:35509045].

### Critical periods

1. **Neonatal period:** jaundice can be severe enough to need exchange transfusion (bilirubin 516 µmol/L) [PMID:35509045].
2. **Early childhood:** the period of highest documented transfusion need (every 1–3 months) [PMID:37782390][PMID:40016400].
3. **Prenatal window:** prenatal diagnosis has been done by chorionic villus sampling at 11 weeks [PMID:34321014] and by amniotic fluid testing at 24 weeks [PMID:40016400]. In both families the fetus was found not to be affected. The CVS fetus was heterozygous, and the child had "no symptoms of anemia and jaundice" at one year [PMID:34321014].
## 9. Inheritance and Population

### Epidemiology

No incidence figure and no measured prevalence appear in the cards. Orphanet gives only a prevalence class of "Prevalence: <1 / 1 000 000" (search snippet, unverified) [src:orphanet-2026-orpha-86817-icd10-snippet]. The literature count of families is small and inconsistent. In 1994 "only seven cases in five families have been described" [PMID:7947281]. Later papers say 14 unrelated families with 11 AK1 mutations [PMID:35509045][PMID:37782390]; one Indian report says "Only ten mutations have been detected in the AK1 gene to date" while its own table lists 11 [PMID:34321014]; and a 2025 report, whose Table 3 of pathogenic AK-1 variants is its own tally, concludes "AK deficiency has been documented globally, with no discernible geographical trends" [PMID:40016400]. These counts come from different authors and dates and are not reconciled in the cards.

### Inheritance pattern

The disease is autosomal recessive. In the family study, "AK deficiency was transmitted by an autosomal recessive gene" and heterozygotes were unaffected [PMID:7947281]. Parents of probands were heterozygous in several families: both parents of an Indian proband were heterozygous for c.301C>A [PMID:34321014], parents and brother of an Italian child were heterozygous at codon 164 [PMID:9432020], and Chen's Chinese proband was homozygous with heterozygous parents [PMID:40016400]. Orphanet and the HPO annotation agree (HP:0000007) [src:orphanet-2026-orpha-86817-icd10-snippet][src:jax-2026-monarch-omim-612631-annotation]. In a 1983 Japanese case, the inheritance was described as "The mode of inheritance of this case is obscure." [PMID:6305188]

### Penetrance, heterozygotes and expressivity

Heterozygous carriers are "predominantly asymptomatic" and show a normal phenotype, with "Carriers have normal to only mildly decreased enzyme activity (1)." [src:mayo-nd-ak-enzyme-activity] Measured parental activity supports this: about half of normal in an Italian family [PMID:9432020] and in a US family ("half-normal AK activity") [PMID:1646049]; 192.0 and 208.0 IU/g Hb in the parents of an Indian proband whose activity was 38.0 IU/g Hb against a control range of 297-360 [PMID:34321014].

Penetrance of homozygous deficiency is incompletely defined. Beutler described a child with hemolytic anemia and severe erythrocyte AK deficiency whose "equally enzyme-deficient sibling had no evidence" of hemolysis; the cause of the proband's hemolysis was not identified, and the title describes a "hereditary enzyme defect without hemolytic anemia" [PMID:6308059]. This is an abstract-only report and a contrary finding to the simple view that AK deficiency alone causes hemolysis. Expressivity varies. Mayo reports AK activity from 0% to 44% in affected patients [src:mayo-nd-ak-enzyme-activity]. Chen's table says that "with the exception of case 9, all other cases presented with mild anemia that did not necessitate blood transfusions", yet several recent probands were transfusion-dependent [PMID:40016400][PMID:34321014][PMID:37782390]. Co-inherited G6PD deficiency was found in three of six children in one series, with more severe anaemia [PMID:7947281]; co-inherited thalassemia was thought to worsen hemolysis in the Chinese proband [PMID:40016400]. Psychomotor impairment is reported in only some cases ("only 3 cases of psychomotor impairment") [PMID:35509045], and Dongerdiye's authors state both that it is seen "in few cases" and that there is "no evidence of mental retardation or psychomotor impairment" [PMID:34321014].

### Anticipation, mosaicism, founder effects, consanguinity

Anticipation, germline mosaicism and founder effects are not reported in any card. The reported variants differ between families, including two different Italian families [PMID:10233365][PMID:9432020], which does not suggest one shared founder variant, but no study tested this. Consanguinity is documented in one family: a US infant born to "parents who were first cousins" [PMID:12649162]. The Italian siblings' parents "were not consanguineous" [PMID:10233365]. Consanguinity is not stated on the cards for the other families.

### Carrier frequency and population genetics

No carrier-frequency study exists in the cards. In gnomAD v4, AK1 is not LoF-constrained (pLI 0.009; observed LoF 13 vs expected 23.9; o/e 0.54, 90% CI 0.35-0.86), as expected for a recessive gene [src:gnomad-nd-ak1-constraint-lof]. gnomAD lists 55 LoF-type AK1 variants with a summed allele count of 105 across genome and exome, most at allele count 0-3 of about 1.46M exome alleles, and 11 ClinVar pathogenic or likely pathogenic AK1 variants [src:gnomad-nd-ak1-constraint-lof]. A carrier frequency was not derived from these counts because many LoF variants may not cause disease. ClinVar holds 158 AK1 records, of which 48 are Pathogenic and 4 Likely pathogenic [src:ncbi-2026-clinvar-ak1-variant-records].

### Reported families by country

| Country or region | Report | Variant or finding |
|---|---|---|
| Japan | 10-year-old girl [PMID:6305188] | Biochemical report; variant not on card |
| Italy | Siblings (AK Fidenza) [PMID:10233365] | p.Arg107Ter (c.319C>T) [src:ncbi-2026-clinvar-ak1-variant-records] |
| Italy | Child [PMID:9432020] | Homozygous A>G at codon 164 |
| Spain | Boy, neonatal icterus [PMID:12649162] | Compound heterozygous, two missense |
| USA | White infant, first-cousin parents [PMID:12649162] | Homozygous in-frame GAC deletion |
| India | Family, 32 relatives screened [PMID:30918013] | Compound heterozygous c.71A>G and c.413G>A [PMID:34321014] |
| India | 5-year-old boy [PMID:34321014] | Homozygous c.301C>A (p.Gln101Lys) |
| India (Odisha) | 8-year-old girl [PMID:37782390] | Homozygous c.518T>G (p.Val173Gly) |
| China | Proband [PMID:35509045] | c.413G>A with c.223dupA |
| China (Guangxi) | Boy [PMID:40016400] | Homozygous c.464delA |

Country of origin is not stated on the cards for the 1969 and 1971 reports (PMID:4179026, PMID:4982580 and PMID:5546784 are title-only records), for the Beutler family, or for the 1994 series. In this small sample India has the most reports, and Dongerdiye called the 2019 family "the first report of the red cell AK deficiency from the Indian population" [PMID:30918013]. Kedar found one adenylate kinase deficiency case among 21 transfusion-dependent Indian patients (abstract only; AK1 not named) [PMID:31401766]. One heterozygous AK1 p.G50N entry appears in a variant table of a 105-family Italian panel cohort without a described role [PMID:34093240].

### Sex ratio and age

There are no sex-ratio or age-distribution data. Single reports include boys and girls. Onset was in the neonatal period, infancy or childhood per Orphanet [src:orphanet-2026-orpha-86817-icd10-snippet]. Individual patients were symptomatic from 6 months [PMID:37782390][PMID:40016400] or had severe neonatal jaundice [PMID:34321014]. The Monarch associations carry no frequency, onset or sex qualifiers [src:monarch-2026-mondo-0012967-associations].
## 10. Diagnostics

### Laboratory diagnosis: red-cell AK assay

Diagnosis of red-cell enzymopathies "is based on detection of reduced specific enzyme activity and molecular characterization of the defect on the DNA level" [PMID:24750686]. For AK, the Mayo Clinic Laboratories catalog gives a reference range of "≥12 months: 195-276 U/g Hb" and states that "Reference values have not been established for patients younger than 12 months", noting that neonatal activity is normally mildly to moderately lower than adult [src:mayo-nd-ak-enzyme-activity]. It reports affected activity from 0% to 44% of normal (most below 30%), and expects values "less than 30% of normal mean", to be read alongside age and other enzyme values [src:mayo-nd-ak-enzyme-activity]. The assay is "Only orderable as part of a profile" (HAEV1 or EEEV1) [src:mayo-nd-ak-enzyme-activity]. A research laboratory used a different scale: proband 38.0 IU/g Hb against control 297-360 IU/g Hb [PMID:34321014]. Reference ranges are therefore laboratory-specific. An Indian group notes that the AK assay is not commercially available there and that such cases "mandate NGS for confirmation of diagnosis" [PMID:37782390].

Residual activity can be very low but not always zero. In one proband no activity was found spectrophotometrically, yet about 1/2,000 of normal activity was documented by ATP/AMP generation, uninhibited by N-ethylmaleimide, unlike AK1 [PMID:6308059]. In a US proband, red cells still formed ADP at about 50% of the expected rate, suggesting "an alternative pathway for the formation of ADP from AMP" [PMID:1646049] (abstract-level findings).

### Carrier values

Heterozygotes show "normal to only mildly decreased enzyme activity", so activity alone may not separate carriers from patients or from normal [src:mayo-nd-ak-enzyme-activity]. Observed parental values were about half-normal in two families [PMID:9432020][PMID:1646049], 192.0 and 208.0 IU/g Hb in one Indian family [PMID:34321014], and "intermediate" in the Italian siblings' parents [PMID:10233365].

### Routine hematology and chemistry

Reported values are from individual cases. Hemoglobin was 5-7 g/dl, LDH 3400 U/L (reference 140-280), total bilirubin 2.3 mg/dl and reticulocytes 0.8% in an Indian boy [PMID:34321014]; Hb 3.0 g/dl, LDH 1775, reticulocytes 13.5% and unconjugated hyperbilirubinemia (6.9/0.7) in an Odisha girl [PMID:37782390]; Hb 58 g/L, LDH 1,428 U/L and elevated bilirubin in a Chinese boy with co-inherited thalassemia [PMID:40016400]. Reticulocyte counts therefore ranged from 0.8% to 13.5% in the two papers that gave percentages. Mayo describes Hb 8-9 g/dL, hyperbilirubinemia and gallstones in homozygotes or compound heterozygotes, and Hb 6 g/dL with concurrent G6PD deficiency [src:mayo-nd-ak-enzyme-activity]. The direct and indirect Coombs tests were negative [PMID:34321014]; DAT was non-contributory in another case [PMID:37782390]. Haptoglobin is not reported in any card. Enzymopathies commonly give "normocytic normochromic hemolytic anemia" without specific morphology [PMID:24750686]; no AK-specific morphology is documented in the cards.

### Biomarkers, imaging, omics

No biomarker beyond the AK activity itself, and no proteomic, metabolomic or other omic diagnostic test, is described in the cards. Imaging is reported only for the Chinese proband, whose abdominal ultrasound showed a splenic longitudinal diameter of 119 mm [PMID:40016400]; the Indian boy's spleen reached "spleen up to the umbilicus" on examination [PMID:34321014]. Bone marrow is not routinely examined in enzyme defects and may confound interpretation [PMID:34627331].

### Genetic testing approach

Single-gene AK1 sequencing or targeted NGS is the route used in recent reports. Sanger sequencing identified AK1 variants in an Indian family [PMID:30918013][PMID:34321014]; NGS identified c.518T>G in the Odisha girl [PMID:37782390]; whole-exome sequencing with Sanger confirmed c.464delA in the Chinese proband [PMID:40016400]. Panel studies show wider utility, but the cards give limited AK1-specific data. A 76-gene panel diagnosed 17 of 21 transfusion-dependent Indian patients, including "one case of adenylate kinase deficiency" (abstract; AK1 not named) [PMID:31401766]. A 43-gene panel had sensitivity of 74% in families already diagnosed and 35% in unexplained anemia [PMID:34093240]; panels of 34 and 71 genes reached 64.9% overall yield and changed the original diagnosis in 45.8% [PMID:29396846]. Neither abstract states AK1-specific yield; AK1 coverage by these panels is not stated for Russo. Whole-genome sequencing is not addressed. Chromosomal microarray, karyotype, FISH, mitochondrial DNA and repeat-expansion testing are not applicable to the established mechanism, which involves small AK1 variants. ClinVar nonetheless lists copy-number losses spanning 9q34.11, without a specified AK-deficiency condition [src:ncbi-2026-clinvar-ak1-variant-records]. Variant interpretation should consider that most ClinVar AK1 missense records are of uncertain significance [src:ncbi-2026-clinvar-ak1-variant-records].

### Prenatal diagnosis

Prenatal testing has been done after a proband's variant was known. In the Indian family, chorionic villus sampling at 11 weeks showed a heterozygous fetus, and the child had "no symptoms of anemia and jaundice" over one year [PMID:34321014]. In the Chinese family, the fetus at 24 weeks was AK1 wild type [PMID:40016400].

### Clinical criteria

No formal diagnostic criteria are in the cards. Orphanet's snippet mentions clinical practice guidelines (English, 2017, Haematologica) and genetic-testing guidance, not verified [src:orphanet-2026-orpha-86817-icd10-snippet]. In practice, diagnosis combines chronic nonspherocytic hemolysis, low red-cell AK activity and biallelic AK1 variants.

### Differential diagnosis

| Condition | Evidence in cards and distinguishing features |
|---|---|
| PK deficiency | Most common enzymopathy with G6PD [PMID:24750686]. PK was normal in AK cases [PMID:37782390][PMID:34321014]. Enzyme defects, mainly PKLR, were found in 45.5% of probands first classified as CDA [PMID:29396846]. |
| G6PD deficiency | Normal in AK1 probands [PMID:37782390][PMID:34321014]; can co-occur and worsen anemia (three of six children [PMID:7947281]; Hb 6 g/dL [src:mayo-nd-ak-enzyme-activity]). |
| P5'N-1 deficiency | Not covered by the cards. |
| GPI deficiency | GPI activity normal in the Indian proband [PMID:34321014]; GPI is assayed in routine enzyme work-up [PMID:34093240]. |
| Membranopathies | EMA normal (980 MCF) in the Indian boy [PMID:34321014]; "cytoskeleton defects are well detected by conventional tools, deserving t-NGS to atypical cases" [PMID:34093240]. |
| Thalassemia | Co-inheritance of SEA alpha-thalassemia deletion and mild beta-thalassemia worsened hemolysis [PMID:40016400]; neonatal screening showed abnormal hemoglobin components [PMID:40016400]. HPLC was normal in the Odisha family [PMID:37782390]. |

Clinical suspicion alone is unreliable: "Despite 54.2% of cases showed conclusive diagnosis fitting well to the clinical suspicion" implies mismatch in the rest [PMID:29396846].

### Screening

No newborn screening for AK deficiency, no population carrier screening and no cascade-testing guideline appear in the cards. Cascade testing was done in practice: 32 relatives of an Indian proband were screened by enzyme assay and sequencing [PMID:30918013].
## 11. Outcome/Prognosis

### Survival, morbidity and quality of life

No survival or mortality data exist in the retrieved sources. The reports are almost all paediatric single cases, with no cohort follow-up or adult data. No formal quality-of-life, disability or functional-outcome measure has been reported for AK1 deficiency. Morbidity is described only anecdotally: severe cases need regular transfusion from infancy [PMID:37782390][PMID:40016400], and some patients have intellectual or psychomotor impairment [PMID:35509045][PMID:10233365][PMID:7947281]. For one patient, the authors write "The patient recovered after regular blood transfusion therapy" [PMID:35509045]. The authors of that report also state that "the current approach primarily focuses on symptomatic treatment" [PMID:40016400].

### Complications

- **Transfusion burden:** transfusions every 1–3 months in several children [PMID:37782390][PMID:40016400]. Iron overload and chelation are not reported for any AK1 patient in the retrieved sources.
- **Splenectomy risks:** Fattizzo states that "splenectomy is accompanied by an infectious and thrombotic risk and has a greater risk in the elderly" [PMID:34627331]. This is a general statement about congenital hemolytic anemias, not AK-specific.
- **Gallstones:** not documented in individual AK1 case reports, although the Mayo laboratory catalog lists "hyperbilirubinemia and gallstones" in affected homozygotes [src:mayo-nd-ak-enzyme-activity]. A general review indicates cholecystectomy is indicated for symptomatic lithiasis in congenital hemolytic anemias [PMID:34627331].
- **Neurodevelopmental impairment:** reported in some cases, but not in others, so the risk is unquantified. Counts: impairment in Toren's family [PMID:7947281], two Italian siblings [PMID:10233365] and one Chinese boy [PMID:35509045]. Normal development in [PMID:6305188], [PMID:12649162] (two patients), [PMID:34321014] and [PMID:40016400]. Authors counted "only 3 cases of psychomotor impairment" up to 2022 [PMID:35509045], a figure that does not match the table in [PMID:40016400], which lists five cases.

### Recovery potential

Complete hematological remission after splenectomy is reported in 5 of 6 patients in one family [PMID:7947281] and in a case report whose details were not retrievable [PMID:28211224]. These are the only outcome data. Marrow involvement and accessory spleens may reduce splenectomy efficacy or cause relapse [PMID:34627331]. Spontaneous improvement has not been shown, although one patient needed transfusion only until age 2 [PMID:12649162].

### Prognostic factors

**Co-inherited conditions.** G6PD deficiency is associated with worse anemia: about 6 g/dl, versus 8–9 g/dl in AK deficiency alone [PMID:7947281]. In Chen's proband, concurrent SEA alpha-thalassemia and mild beta-thalassemia were thought to contribute "to the exacerbation of hemolytic anemia" [PMID:40016400].

**Genotype.** No validated genotype-phenotype relationship exists. Chen noted that three of five cases with neuromotor disorders had premature-termination variants [PMID:40016400]. He suggested that c.223dupA might relate to neuropathogenicity [PMID:35509045]. But Fermo's delG138 frameshift [PMID:15315793] and Chen's own frameshift proband had no reported neurological disease [PMID:40016400]. Truncating variants are therefore not reliably predictive.

**Residual activity.** This is contested. He proposed that intellectual disability "may be positively correlated with AK enzyme activity", a phrase that is ambiguous in direction [PMID:35509045]. In the same paper, patients with 20–50% residual activity are said to have mild-to-moderate hemolysis with normal development (citing earlier work) [PMID:35509045]. Chen found that anemia severity "does not directly correlate with enzyme activity levels", with a proband at ~60% activity needing regular transfusion [PMID:40016400]. Bianchi's siblings had undetectable activity but only mild anemia [PMID:10233365]. Beutler's equally deficient sibling had no hemolysis [PMID:6308059].

### Prognostic biomarkers

None are validated. Hb, reticulocytes, bilirubin and LDH track disease activity in individual reports [PMID:37782390][PMID:40016400]. Because enzyme activity does not predict severity, it is a diagnostic rather than a prognostic marker. Panda notes that the AK assay is not commercially available, so NGS is recommended for confirmation [PMID:37782390]. Heterozygous carriers have intermediate activity and are asymptomatic [PMID:35509045][PMID:15315793].
## 12. Treatment

### Evidence base

No AK1-specific treatment trial, guideline or comparative study exists in the retrieved sources. Management is symptomatic and drawn from case reports, supplemented by general congenital hemolytic anemia literature. Orphanet's snippet says clinical practice guidelines exist (English 2017, Haematologica), but their content was not retrieved [src:orphanet-2026-orpha-86817-icd10-snippet].

### Pharmacotherapy and pharmacogenomics

No AK-specific drug therapy is reported. Folic acid is mentioned in the retrieved material only for hereditary spherocytosis ("Clinical management of HS mostly relies on folic acid supplementation") and is not evidenced for AK deficiency [PMID:34627331]. No pharmacogenomic data exist for AK1. Co-inherited G6PD deficiency has been documented to worsen hemolysis (Hb about 6 g/dl) [PMID:7947281]. Whether any drug-avoidance advice follows is not addressed in the cards. Suggested NCIT label: Folic Acid (context only).

### Supportive care: transfusion

Red-cell transfusion is the mainstay in severe cases:

- An Indian boy with Hb 5–7 g/dl needed regular transfusions [PMID:34321014].
- An 8-year-old girl (Hb 3.0 g/dl) was transfused every 1–2 months [PMID:37782390].
- A Chinese proband was transfused every three months before diagnosis, and "After diagnosis, the patient received regular blood transfusions, leading to an improvement in anemia symptoms and overall condition" [PMID:40016400].
- He's patient had neonatal exchange transfusion and later regular transfusion, with Hb rising to about 100 g/L [PMID:35509045].
- Mildly affected patients did not need transfusion, according to Chen's summary of earlier cases [PMID:40016400]; that summary is inconsistent with its own severity grades (see Section 3).

Chelation and iron overload management are not reported for AK1 patients in the cards. Suggested NCIT labels: Red Blood Cell Transfusion; Exchange Transfusion; Iron Chelation Therapy (no AK1 evidence).

### Surgical: splenectomy and cholecystectomy

Splenectomy is the only intervention reported to induce remission. Toren (human family study, six children, three with co-existing G6PD deficiency) found that "Splenectomy performed in five of the six patients resulted in complete remission of the haemolytic process" [PMID:7947281]. A further case report is titled "Splenectomy resolves hemolytic anemia caused by adenylate kinase deficiency", but no abstract or data could be retrieved [PMID:28211224]. The 2021 Indian report wrote that "Splenectomy may be recommended for severe transfusion-dependent AK deficient patients", but did not perform it [PMID:34321014]. Risks and limits:

- "splenectomy is accompanied by an infectious and thrombotic risk and has a greater risk in the elderly" [PMID:34627331].
- Accessory spleens may account for relapse [PMID:34627331].
- Marrow involvement can "reduce the efficacy of splenectomy" [PMID:34627331].

Cholecystectomy is indicated for symptomatic gallstones in congenital hemolytic anemias and is often combined with splenectomy [PMID:34627331]. No AK1 patient with gallstones is reported. Suggested NCIT labels: Splenectomy; Cholecystectomy.

### Advanced therapeutics

**AK1-specific: none reported.** No hematopoietic stem cell transplantation, gene therapy or small-molecule activator is reported for AK1 deficiency in any retrieved source.

**Context only (pyruvate kinase deficiency and other diseases, not AK1):**

- Mouse model: lentiviral PKLR gene therapy of hematopoietic stem cells in PK-deficient mice "normalized the erythroid compartment" and reverted organ pathology, with "no evidence of genotoxicity" in transplanted animals [PMID:27138040]. The authors note that allogeneic bone marrow transplantation is curative for PK deficiency [PMID:27138040]. Preclinical PK evidence cannot be extrapolated to AK1.
- Human trials: a systematic review of 7 studies (206 patients, 166 on mitapivat) in PK deficiency, sickle cell disease and thalassemia reported hemoglobin response in 38.0–80.0% of mitapivat recipients, and 23.4% of adverse events graded 3 or higher [PMID:40526104]. There were no AK1 patients and no basis to predict benefit in AK deficiency.

Suggested NCIT labels: Allogeneic Hematopoietic Stem Cell Transplantation; Gene Therapy; Mitapivat (all context only).

### Experimental and research protocols

The only AK1-related registered study found is ClinicalTrials.gov NCT06092346. It is an observational natural-history study of disorders of purine and pyrimidine metabolism. It lists "AK1, OMIM *103000, Adenylate Kinase Deficiency" as a condition, is "RECRUITING", started 2023-12-19 and states no treatment intervention in the retrieved fields [src:nhgri-2023-dppm-natural-history-nct06092346]. Participants "will come to the clinic once a year" [src:nhgri-2023-dppm-natural-history-nct06092346]. Suggested NCIT label: Natural History Study (observational).

### Treatment outcomes

Reported outcomes are anecdotal: remission after splenectomy in 5 of 6 patients [PMID:7947281]; symptomatic improvement with transfusion [PMID:40016400][PMID:35509045]. No controlled outcomes, long-term follow-up or adverse-event data for AK1 patients were found. Prenatal diagnosis allowed an unaffected child to be born in one family [PMID:34321014].

### Suggested management algorithm (synthesis, not a guideline)

1. Confirm the diagnosis with RBC AK activity and AK1 sequencing, after excluding G6PD and PK deficiency [PMID:37782390][PMID:35509045]. Panda notes the AK assay is not commercially available, so NGS is advised [PMID:37782390].
2. Screen family members and offer genetic counselling and prenatal testing [PMID:34321014][PMID:40016400].
3. Give transfusion support according to Hb and symptoms [PMID:40016400].
4. Consider splenectomy for severe transfusion-dependent disease, weighing infection and thrombosis risk [PMID:34321014][PMID:34627331].
5. Consider cholecystectomy if symptomatic stones occur [PMID:34627331].
6. Consider enrolment in natural-history research [src:nhgri-2023-dppm-natural-history-nct06092346].
## 13. Prevention

The cards contain no prevention guidelines for AK1 deficiency. What follows is limited to what individual reports show.

### Primary prevention and genetic counseling

Because the disease is autosomal recessive, with heterozygous parents unaffected [PMID:7947281], each pregnancy of two carrier parents carries the general 25% recurrence risk for an affected child; this is a standard inference from the inheritance pattern, not a figure from a card. Carriers are "predominantly asymptomatic" but may have only mildly decreased enzyme activity, so genotyping is more reliable than enzyme assay to identify them [src:mayo-nd-ak-enzyme-activity]. Prenatal diagnosis by chorionic villus sampling at 11 weeks was done in one Indian family once the familial variant was known, and the child born had no anemia or jaundice at one year [PMID:34321014]. A 24-week fetus in a Chinese family was tested for AK1 and found wild type [PMID:40016400].

### Screening and early detection

No newborn or population screening programme for AK deficiency is documented. Cascade screening of relatives has been reported (32 relatives in an Indian family) [PMID:30918013]. Because "Such cases mandate NGS for confirmation of diagnosis" where the enzyme assay is unavailable, genetic testing is the practical way to confirm [PMID:37782390]. Neonatal jaundice and splenomegaly were seen in some patients, and onset by 6 months is described [PMID:40016400][PMID:37782390].

### Risk stratification

Co-inherited G6PD deficiency was associated with more severe anaemia [PMID:7947281], and co-inherited thalassemia was thought to worsen hemolysis [PMID:40016400]; testing for both is reasonable on this evidence. Enzyme level does not fully predict phenotype: an enzyme-deficient sibling had no hemolysis [PMID:6308059] (abstract only).

### Secondary and tertiary prevention

Management is described as symptomatic; the Chinese proband received regular transfusions with improvement [PMID:40016400]. Splenectomy in five of six patients in a 1994 series "resulted in complete remission" [PMID:7947281], and splenectomy "may be recommended for severe transfusion-dependent AK deficient patients" [PMID:34321014]. Complications to anticipate include gallstones (cholecystectomy is indicated for symptomatic lithiasis, often with splenectomy) [PMID:34627331], and splenectomy "is accompanied by an infectious and thrombotic risk" [PMID:34627331]. Relapse after splenectomy may reflect accessory spleens [PMID:34627331].

### Immunization, behavioral measures, public health, prophylaxis

Pre-splenectomy vaccination, avoidance of oxidant drugs or triggers, infection prophylaxis and folate supplementation are not documented for AK1 deficiency in the cards; any such advice would be general hemolytic-anemia practice. The only supplementation statement concerns hereditary spherocytosis, not AK deficiency [PMID:34627331]. No public-health measures are described, and given the disease's rarity (Orphanet prevalence class below 1 per 1,000,000, unverified snippet) [src:orphanet-2026-orpha-86817-icd10-snippet], none is expected.
## 14. Other Species / Natural Disease

### Taxonomy and orthologs

The cards do not give NCBI Taxon IDs or NCBI Gene IDs for the non-human AK1 orthologs. The mouse, rat, zebrafish, *Drosophila*, yeast and *E. coli* Gene IDs listed in the brief came from retriever notes. They cannot be cited, so they are omitted. The human reference is NCBI Gene 203 on chromosome 9, map location 9q34.11 [src:ncbi-2026-gene-203-ak1-summary]. UniProt P00568 (KAD1_HUMAN, 194 aa) is the human protein record [src:uniprot-2026-p00568-ak1]. As an uncited suggestion, a curator could use NCBITaxon:9606 (human), NCBITaxon:10090 (mouse) and NCBITaxon:7955 (zebrafish). These are ontology suggestions only.

Species with AK1 data on the cards:
- Mouse: knockout lines, discussed in Section 15 [PMID:11101510].
- Zebrafish: *ak1* proteomics in embryos [PMID:42103247].
- *Drosophila*: transgenic expression of human AK1 [PMID:22419736].
- *Saccharomyces cerevisiae*: *ADK1* knockout in a thermotolerance screen [PMID:39629328].
- Chordates: AK1 enzymes from 11 species [PMID:41651424].
- Chicken: the same R128W change reduces activity in chicken AK (UniProt annotation) [src:uniprot-2026-p00568-ak1].

### Breeds

Not applicable. No domestic-animal breeds with AK1 deficiency are described on the cards.

### Naturally occurring disease

No naturally occurring AK1-deficiency hemolytic anemia in any animal was reported in the cards. Absence of a card is not proof that OMIA or the literature has no such case. The OMIA search itself is not documented in the cards, so I cannot confirm it. The only animal AK1-deficiency states on the cards are engineered knockouts (Section 15).

### Comparative biology and conservation

The cards support three points about conservation.

1. **Temperature adaptation.** AK1 optimum temperatures track body temperature. The study used enzymatic assays and structural-dynamics analyses of intact and mutant AK1 from 11 chordate species. It found that "The optimum temperatures of AK1s were shown to be closely correlated with the normal body temperature of each chordate (11 species)" [PMID:41651424]. This is in vitro and computational work.
2. **Phylogeny does not predict it.** The same study reported the contrary result: "In contrast, sequence similarity and molecular phylogenetic relationships did not correlate with the optimum temperatures of chordate AK1s." [PMID:41651424] Orthologs therefore share the reaction but differ in thermal properties that sequence similarity does not predict.
3. **Cross-species variant effects.** UniProt notes that the R128W change in the chicken enzyme gives reduced activity. This is a cross-species hint that the human disease residue is functionally conserved [src:uniprot-2026-p00568-ak1].

In yeast, *ADK1* knockout was identified as one of the key factors for adaptive evolution of thermotolerance: "ADK1, DOC1, or MET7 were the key factors for the adaptive evolution of thermotolerance" [PMID:39629328]. In zebrafish embryos exposed to valproate, Ak1 fell dose-dependently with Ampd1, Pkmb and Ck [PMID:42103247]. None of these studies concerns hemolysis.

AK1 is one member of a network. A review describes isoforms AK1 to AK7 across intracellular compartments, interstitial space and body fluids [PMID:19468337]. Mouse hearts and muscles lacking AK1 retain residual activity from other isoforms. For example, muscle AK activity was about 2081 in controls versus 37 in AK1-/- muscle (micromol min-1 g dry wt-1) [PMID:17973952]. Whether red cells of other species depend on AK1 in the same way is not addressed in the cards.

### Zoonotic potential

Not applicable. This is an inherited metabolic enzymopathy, and the cards describe no infectious or animal-transmission aspect.
## 15. Model Organisms

### Overview

All animal evidence on the cards concerns engineered AK1 loss or altered expression, mainly in mice. None of it is a model built from the human hemolytic-anemia variants. The patient variants were studied only as recombinant enzymes. The cards report no erythrocyte or hemolysis phenotype for Ak1-/- mice, and I cannot say whether red cells were examined, so the mouse should not be assumed to recapitulate the human hemolytic disease.

### Ak1 knockout mouse: muscle

In the Janssen 2000 mouse study, "genetic disruption of AK1-catalyzed ss-phosphoryl transfer in mice decreases the potential of myofibers to sustain nucleotide ratios despite up-regulation of high-energy phosphoryl flux" [PMID:11101510]. Metabolic stress aggravated this: "Metabolic stress further aggravated the energetic cost in AK1(-/-) muscles." [PMID:11101510] Contractile performance was maintained, but with a higher ATP turnover rate [PMID:11101510].

Later work found fiber-type-specific remodeling. Fast-twitch gastrocnemius, but not slow-twitch soleus, had more ANT and mitochondrial creatine kinase protein. Intermyofibrillar mitochondrial volume doubled [PMID:12562761].

Muscle glucose uptake was identical in control and Ak1-/- mice at baseline: "Muscle glucose uptake in the basal state was identical between control and AK(-/-) mice" [PMID:17973952]. A surprise was that "AMPK activity and phosphorylation were similar in the two groups in the basal state and, surprisingly, after contraction as well" [PMID:17973952].

### Ak1 knockout mouse: heart, vessels and KATP

In Ak1-null hearts "total AK activity and beta-phosphoryl transfer was reduced by 94% and 36%, respectively" [PMID:11006295]. Remaining AK isoforms and 3-phosphoglycerate kinase compensated [PMID:11006295]. At rest there was no gross abnormality [PMID:11006295]. Under hypoxia, AK1-deficient hearts had "a blunted AK-catalyzed phosphotransfer response, lowered intracellular ATP levels" and suppressed adenosine generation [PMID:11006295].

In ischemia-reperfusion, knockout hearts lost contractile force faster [PMID:12124227]. They also had lower ATP, GTP, ADP and GDP on reperfusion. Even so, post-ischemic contractile recovery was maintained at wild-type levels, which is a partial contrary finding [PMID:12124227]. In a later study, "AK1 gene deletion blunted vascular adenylate kinase phosphotransfer, compromised the contractility-coronary flow relationship, and precipitated inadequate coronary reflow following ischemia-reperfusion." [PMID:17704060] Adenosine treatment bypassed the deficiency and restored post-ischemic flow to wild-type levels [PMID:17704060].

A related PNAS paper reports that deleting the adenylate kinase gene impeded communication between mitochondria and KATP channels. The card says the abstract does not name the species or isoform, so I treat it as a probable mouse AK1 study only [PMID:11390963].

### Serum ADP

Serum phosphotransfer "was diminished markedly in serum from knockout mice lacking the major AK isoform, AK1, and in human serum immunodepleted of AK1" [PMID:22637533]. This ties Ak1-/- mice to circulating nucleotide handling. It is mouse and human serum biochemistry in vitro.

### Sperm

Ak1 knockout mice showed no defects in testis, spermatogenesis, or sperm morphology and motility under physiological conditions [PMID:32744313]. "When only ADP was available, Ak1 disruption largely compromised sperm motility" [PMID:32744313]. The same paper reports reduced AK1 in testis biopsies from nonobstructive azoospermia patients [PMID:32744313].

### Cell and invertebrate models

- **Knockout MEFs.** Ak1-knockout mouse embryonic fibroblasts were complemented with AK1 carrying location tags. Focal-contact-targeted AK1 enhanced motility and spreading most; membrane-targeted or cytosolic AK1 gave intermediate enhancement [PMID:19008233].
- **Drosophila.** Human AK1 expressed in the retina "severely exacerbates rough eye phenotype". Neural expression shortened lifespan in tau transgenic flies. AK1 knockdown reduced Abeta42-induced tau hyperphosphorylation [PMID:22419736]. This is an overexpression model for Alzheimer-type tauopathy, not a deficiency model.
- **Recombinant mutant enzymes.** Five patient-derived AK1 variants were expressed in *E. coli*. Gly40Arg, Gly64Arg, Arg128Trp and Asp140del were "severely affected in activity", with catalytic efficiency of "four orders of magnitude lower than the wild-type". Tyr164Cys was "grossly perturbed in protein stability" [PMID:17662886]. The authors conclude the data "support the cause-effect relationship between AK1 mutations and hemolytic anemia" [PMID:17662886]. This is the only direct functional model of the human variants on the cards.
- **Zebrafish.** Valproate-exposed embryos showed a dose-dependent fall in Ak1 protein by proteomics [PMID:42103247].
- **Yeast and chordate enzymes.** These are covered in Section 14 [PMID:39629328] [PMID:41651424].

### Table of models

| Model | Type | Main finding | Source |
|---|---|---|---|
| Ak1-/- mouse, skeletal muscle | Knockout, in vivo | Higher energetic cost, preserved contraction | [PMID:11101510] |
| Ak1-/- mouse, muscle remodeling | Knockout, tissue | Fiber-type transcript changes, doubled mitochondrial volume | [PMID:12562761] |
| Ak1-/- mouse, glucose uptake | Knockout, isolated muscle | Normal basal uptake, similar AMPK activation | [PMID:17973952] |
| Ak1-/- mouse heart | Knockout, ex vivo | 94% fall in AK activity, stress-dependent defects | [PMID:11006295] |
| Ak1-/- mouse heart, ischemia | Knockout, ex vivo | Faster force loss, recovery preserved | [PMID:12124227] |
| Ak1-/- mouse, coronary flow | Knockout, ex vivo | Poor reflow, rescued by adenosine | [PMID:17704060] |
| Ak1-/- mouse sperm | Knockout | Normal under physiological conditions, impaired with ADP only | [PMID:32744313] |
| Ak1-/- mouse serum | Knockout, in vitro | Reduced serum phosphotransfer | [PMID:22637533] |
| Ak1-/- MEFs | Cell model | Location-dependent motility rescue | [PMID:19008233] |
| Human AK1 in Drosophila | Transgenic overexpression | Worse tau phenotypes | [PMID:22419736] |
| Recombinant patient mutants | In vitro | Severe activity or stability loss | [PMID:17662886] |
| Zebrafish embryos | Drug exposure, proteomics | Ak1 decreased | [PMID:42103247] |

### Limitations

No card reports red-cell data from the mice. Other AK isoforms compensate: residual muscle activity was 37 versus 2081 units in controls [PMID:17973952]. Several phenotypes appear only under stress, such as hypoxia, ischemia or ADP-only sperm conditions [PMID:11006295] [PMID:32744313]. Patient evidence conflicts on whether AK deficiency alone causes hemolysis, and these models do not resolve it. The *Drosophila* and zebrafish work is overexpression or correlative proteomics, not deficiency.

### Research applications and resources

These models are used to study energy and adenosine signaling, coronary flow, sperm energetics and AK1 positioning. A review links AK1, AK2 and AK7 mutations to hemolytic anemia, reticular dysgenesis and ciliary dyskinesia [PMID:19468337]. The cards do not name repository allele records. Curators should look for Ak1 alleles in MGI, IMPC and MMRRC, and I give no allele IDs here. A red-cell phenotype check in those lines would address the main evidence gap.
## Open Questions

- **Does AK1 deficiency alone cause hemolysis?** Several observations argue against a simple link. A sibling with profound AK deficiency had no hemolysis (PMID:6308059). Lachant 1991 (PMID:1646049) and Masuda 1996 (PMID:8890581) also question it. Recent cases with normal G6PD and PK activity point the other way. No study has measured red-cell survival or nucleotide flux in patient cells to show how AK1 loss shortens red-cell lifespan.
- **Neurological involvement.** Psychomotor or intellectual impairment appears in some families (Toren 1994, Bianchi 1999, He 2022) and is absent in others (Corrons 2003, Dongerdiye 2021, Chen 2025). Its frequency, its mechanism (an AMPK/GSK3β hypothesis exists) and any genotype correlation are unknown.
- **Case census and nomenclature.** Published counts of families and variants disagree, and the same variants appear under conflicting protein and cDNA numbering. A curated registry and an HGVS-normalised variant list on NM_000476.3 are needed. Most literature variants lack ClinVar entries, and gnomAD frequencies for the individual patient alleles were not retrieved.
- **Epidemiology.** No incidence, birth prevalence, carrier frequency, sex ratio or age-distribution data exist. The Orphanet class (<1/1,000,000) and the ICD-11 code (3A10.Y) should be checked against the primary Orphanet and WHO pages.
- **Natural history and outcomes.** There are no data on survival, adult outcomes, quality of life, iron overload or gallstones specific to AK1 deficiency. NCT06092346 is the only prospective natural-history study found that lists the disease.
- **Treatment evidence.** Long-term splenectomy outcomes rest on a single family and a title-only report. Hematopoietic stem cell transplantation, gene therapy and pharmacological activators are untested in AK1 deficiency. Evidence from PK deficiency is context only.
- **Models.** No Ak1-/- mouse erythrocyte phenotype, and no AK1-deficient erythroid or iPSC model, has been reported. A red-cell-focused analysis of existing knockout mice would address whether the mouse recapitulates hemolysis.
- **Early literature not accessible.** Primary clinical details could not be retrieved for Szeinberg 1969 (PMID:4179026; PMID:4982580), Boivin 1971 (PMID:5546784), Niizuma 2017 (PMID:28211224) and Kedar 2019 (PMID:31401766).

## References

- PMID:17662886 Abrusci et al. 2007. Erythrocyte adenylate kinase deficiency: characterization of recombinant mutant forms and relationship with nonspherocytic hemolytic anemia. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17662886&retmode=xml evidence: citations/abrusci-2007-recombinant-ak1-mutants.md
- PMID:40526104 Ahmed SH et al. 2025. Efficacy and safety of pyruvate kinase activator in treating hemolytic anemias: a systematic review. https://pubmed.ncbi.nlm.nih.gov/40526104/ evidence: citations/ahmed-2025-pyruvate-kinase-activator.md
- PMID:6308059 Beutler E et al. 1983. Metabolic compensation for profound erythrocyte adenylate kinase deficiency. A hereditary enzyme defect without hemolytic anemia. https://pubmed.ncbi.nlm.nih.gov/6308059/ evidence: citations/beutler-1983-metabolic-compensation-adenylate.md
- PMID:6232925 Beutler E 1983. Red cell enzyme deficiencies as non-disease. https://pubmed.ncbi.nlm.nih.gov/6232925/ evidence: citations/beutler-1983-red-cell-enzyme-non-disease.md
- PMID:10233365 Bianchi et al. 1999. A case of complete adenylate kinase deficiency due to a nonsense mutation in AK-1 gene (Arg 107 --> Stop, CGA --> TGA) associated with chronic haemolytic anaemia. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=10233365&retmode=xml evidence: citations/bianchi-1999-ak1-nonsense-arg107stop.md
- PMID:5546784 Boivin et al. 1971. [A new erythroenzymopathy: congenital non-spherocytic hemolytic anemia and hereditary erythrocytic adenylate kinase deficiency]. https://pubmed.ncbi.nlm.nih.gov/5546784/ evidence: citations/boivin-1971-new-erythroenzymopathy.md
- PMID:11390963 Carrasco et al. 2001. Adenylate kinase phosphotransfer communicates cellular energetic signals to ATP-sensitive potassium channels. https://pubmed.ncbi.nlm.nih.gov/11390963/ evidence: citations/carrasco-2001-ak-phosphotransfer-katp-channels.md
- PMID:40016400 Chen L et al. 2025. Novel AK-1 gene variants combined with thalassemia causing rare hereditary non-spherocytic hemolytic anemia in a Chinese family. https://pmc.ncbi.nlm.nih.gov/articles/PMC12031993/ evidence: citations/chen-2025-novel-ak-1.md
- PMID:12649162 Corrons JL et al. 2003. Red cell adenylate kinase deficiency: molecular study of 3 new mutations (118G>A, 190G>A, and GAC deletion) associated with hereditary nonspherocytic hemolytic anemia. https://pubmed.ncbi.nlm.nih.gov/12649162/ evidence: citations/corrons-2003-red-cell-adenylate.md
- PMID:30918013 Dongerdiye et al. 2019. Red cell adenylate kinase deficiency in India: identification of two novel missense mutations (c.71A>G and c.413G>A). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=30918013&rettype=abstract&retmode=xml evidence: citations/dongerdiye-2019-ak-india-mutations.md
- PMID:34321014 Dongerdiye et al. 2021. Rare hereditary nonspherocytic hemolytic anemia caused by a novel homozygous mutation, c.301C > A, (Q101K), in the AK1 gene in an Indian family https://pmc.ncbi.nlm.nih.gov/articles/PMC8317388/ evidence: citations/dongerdiye-2021-ak1-q101k-india.md
- PMID:12756286 Dzeja et al. 2003. Phosphotransfer networks and cellular energetics. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=12756286&rettype=abstract&retmode=text evidence: citations/dzeja-2003-phosphotransfer-networks-cellular.md
- PMID:17704060 Dzeja et al. 2007. Defective metabolic signaling in adenylate kinase AK1 gene knock-out hearts compromises post-ischemic coronary reflow. https://pubmed.ncbi.nlm.nih.gov/17704060/ evidence: citations/dzeja-2007-defective-metabolic-signaling-ak1-heart.md
- PMID:19468337 Dzeja et al. 2009. Adenylate kinase and AMP signaling networks: metabolic monitoring, signal communication and body energy sensing. https://pubmed.ncbi.nlm.nih.gov/19468337/ evidence: citations/dzeja-2009-adenylate-kinase-amp-signaling-review.md
- PMID:34627331 Fattizzo B et al. 2021. Confounding factors in the diagnosis and clinical course of rare congenital hemolytic anemias. https://pubmed.ncbi.nlm.nih.gov/34627331/ evidence: citations/fattizzo-2021-confounding-factors-congenital.md
- PMID:15315793 Fermo et al. 2004. A new variant of adenylate kinase (delG138) associated with severe hemolytic anemia. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=15315793&retmode=xml evidence: citations/fermo-2004-delg138-adenylate-kinase.md
- PMID:34093240 Fermo et al. 2021. Targeted Next Generation Sequencing and Diagnosis of Congenital Hemolytic Anemias: A Three Years Experience Monocentric Study https://pmc.ncbi.nlm.nih.gov/articles/PMC8176228/ evidence: citations/fermo-2021-targeted-next-generation.md
- src:findacode-2026-icd11-3a10-y-hereditary-haemolytic findacode (ICD-11 MMS mirror) 2026. 3A10.Y Other specified hereditary haemolytic anaemia - ICD-11 MMS (findacode mirror, search snippet) https://www.findacode.com/icd-11/code-1909380523/other.html evidence: citations/findacode-2026-icd11-3a10-y-hereditary-haemolytic.md
- PMID:27138040 Garcia-Gomez M et al. 2016. Safe and Efficient Gene Therapy for Pyruvate Kinase Deficiency. https://pubmed.ncbi.nlm.nih.gov/27138040/ evidence: citations/garcia-gomez-2016-safe-efficient-gene.md
- src:gnomad-nd-ak1-constraint-lof gnomAD consortium n.d.. gnomAD v4 gene record for AK1 (adenylate kinase 1): constraint, LoF variant counts, ClinVar classifications https://gnomad.broadinstitute.org/api (GraphQL query for gene AK1, GRCh38) evidence: citations/gnomad-nd-ak1-constraint-lof.md
- PMID:29803284 Grace et al. 2018. Red Blood Cell Enzyme Disorders. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=29803284&rettype=abstract&retmode=text evidence: citations/grace-2018-red-blood-cell-enzyme.md
- PMID:35509045 He et al. 2022. Red cell adenylate kinase deficiency in China: molecular study of 2 new mutations (413G > A, 223dupA) https://pmc.ncbi.nlm.nih.gov/articles/PMC9066714/ evidence: citations/he-2022-ak1-deficiency-china.md
- PMID:11101510 Janssen et al. 2000. Adenylate kinase 1 gene deletion disrupts muscle energetic economy despite metabolic rearrangement. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=11101510&retmode=xml evidence: citations/janssen-2000-ak1-gene-deletion-muscle.md
- PMID:12562761 Janssen et al. 2003. Adenylate kinase 1 deficiency induces molecular and structural adaptations to support muscle energy metabolism. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=12562761&retmode=xml evidence: citations/janssen-2003-ak1-deficiency-muscle-remodeling.md
- src:jax-2026-monarch-omim-612631-annotation Monarch Initiative / JAX HPO, 2026. Monarch/JAX disease annotation for OMIM:612631 (Adenylate kinase deficiency, hemolytic anemia due to) https://ontology.jax.org/api/network/annotation/OMIM:612631 evidence: citations/jax-2026-monarch-omim-612631-annotation.md
- PMID:31401766 Kedar et al. 2019. Study of pathophysiology and molecular characterization of congenital anemia in India using targeted next-generation sequencing approach. https://pubmed.ncbi.nlm.nih.gov/31401766/ evidence: citations/kedar-2019-congenital-anemia-india-ngs.md
- PMID:24750686 Koralkova et al. 2014. Rare hereditary red blood cell enzymopathies associated with hemolytic anemia - pathophysiology, clinical aspects, and laboratory diagnosis. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24750686&retmode=xml evidence: citations/koralkova-2014-rare-hereditary-red-cell.md
- PMID:1646049 Lachant NA et al. 1991. Hereditary erythrocyte adenylate kinase deficiency: a defect of multiple phosphotransferases? https://pubmed.ncbi.nlm.nih.gov/1646049/ evidence: citations/lachant-1991-hereditary-erythrocyte-adenylate.md
- PMID:8890581 Masuda et al. 1996. [Hemolytic anemia due to abnormalities in erythrocyte nucleotide metabolism]. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=8890581&rettype=abstract&retmode=text evidence: citations/masuda-1996-hemolytic-anemia-erythrocyte-nucleotide.md
- PMID:2542324 Matsuura S et al. 1989. Human adenylate kinase deficiency associated with hemolytic anemia. A single base substitution affecting solubility and catalytic activity of the cytosolic adenylate kinase. https://pubmed.ncbi.nlm.nih.gov/2542324/ evidence: citations/matsuura-1989-human-adenylate-kinase.md
- src:mayo-nd-ak-enzyme-activity Mayo Clinic Laboratories, undated. Adenylate Kinase Enzyme Activity, Blood (Non-Orderable) - Mayo Clinic Laboratories | Hematology Catalog https://hematology.testcatalog.org/show/AKC evidence: citations/mayo-nd-ak-enzyme-activity.md
- PMID:6305188 Miwa et al. 1983. Red cell adenylate kinase deficiency associated with hereditary nonspherocytic hemolytic anemia: clinical and biochemical studies. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=6305188&rettype=abstract&retmode=xml evidence: citations/miwa-1983-japanese-girl-ak.md
- PMID:8579052 Miwa et al. 1996. Molecular basis of erythroenzymopathies associated with hereditary hemolytic anemia: tabulation of mutant enzymes. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=8579052&rettype=abstract&retmode=text evidence: citations/miwa-1996-molecular-basis-erythroenzymopathies.md
- src:monarch-2026-mondo-0012967-associations Monarch Initiative 2026. Monarch Initiative association API for MONDO:0012967 (hemolytic anemia due to adenylate kinase deficiency): all 5 associations https://api-v3.monarchinitiative.org/v3/api/association?subject=MONDO:0012967&limit=200 evidence: citations/monarch-2026-mondo-0012967-associations.md
- src:mondo-2026-hemolytic-anemia-ak-deficiency MONDO consortium via EBI OLS, 2026. Hemolytic anemia due to adenylate kinase deficiency (MONDO:0012967) - OLS term record https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0012967 evidence: citations/mondo-2026-hemolytic-anemia-ak-deficiency.md
- src:ncbi-2026-clinvar-ak1-variant-records NCBI ClinVar 2026. ClinVar records for gene AK1 (adenylate kinase 1): all records retrieved by gene-symbol query, with germline classification, review status and condition https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=AK1[gene]  (and esummary.fcgi?db=clinvar, JSON, all returned UIDs) evidence: citations/ncbi-2026-clinvar-ak1-variant-records.md
- src:ncbi-2026-gene-203-ak1-summary NCBI Gene 2026. AK1 adenylate kinase 1 [Homo sapiens] - NCBI Gene record summary (esummary) https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=203&retmode=json evidence: citations/ncbi-2026-gene-203-ak1-summary.md
- src:ncbi-2026-medgen-390802-hemolytic-anemia-ak NCBI MedGen, 2026. Hemolytic anemia due to adenylate kinase deficiency - MedGen record 390802 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=medgen&id=390802&retmode=json evidence: citations/ncbi-2026-medgen-390802-hemolytic-anemia-ak.md
- src:ncbi-2026-medgen-479882-erythrocyte-ak-deficiency NCBI MedGen, 2026. Erythrocyte Adenylate Kinase Deficiency - MedGen record 479882 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=medgen&id=479882&retmode=json evidence: citations/ncbi-2026-medgen-479882-erythrocyte-ak-deficiency.md
- src:nhgri-2023-dppm-natural-history-nct06092346 NHGRI 2023 (ClinicalTrials.gov NCT06092346). A Natural History Study Seeks to Understand the Clinical, Genomic, Pharmacological, Laboratory, and Dietary Determinates of Pyrimidine and Purine Metabolism Disorders https://clinicaltrials.gov/api/v2/studies/NCT06092346 evidence: citations/nhgri-2023-dppm-natural-history-nct06092346.md
- PMID:28211224 Niizuma H et al. 2017. Splenectomy resolves hemolytic anemia caused by adenylate kinase deficiency. https://pubmed.ncbi.nlm.nih.gov/28211224/ evidence: citations/niizuma-2017-splenectomy-resolves-ak.md
- src:nlm-2026-mesh-c567228-adenylate-kinase-deficiency NLM MeSH, 2026. Adenylate Kinase Deficiency, Hemolytic Anemia Due To - MeSH supplementary concept C567228 https://id.nlm.nih.gov/mesh/C567228.json evidence: citations/nlm-2026-mesh-c567228-adenylate-kinase-deficiency.md
- src:orphanet-2026-orpha-86817-icd10-snippet Orphanet (via web search snippet), 2026. Orphanet: Hemolytic anemia due to adenylate kinase deficiency (ORPHA:86817) - search-result snippet https://www.orpha.net/en/disease/detail/86817 evidence: citations/orphanet-2026-orpha-86817-icd10-snippet.md
- PMID:37782390 Panda et al. 2023. Severe Hemolytic Anemia due to Erythrocyte Adenylate Kinase Deficiency due to a Novel Missense Mutation (c.518T>G). https://doi.org/10.1007/s12098-023-04870-9 evidence: citations/panda-2023-ak1-c518t-odisha.md
- PMID:22419736 Park et al. 2012. Neuropathogenic role of adenylate kinase-1 in Aβ-mediated tau phosphorylation via AMPK and GSK3β. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22419736&retmode=xml evidence: citations/park-2012-ak1-tau-phosphorylation-drosophila.md
- PMID:11006295 Pucar et al. 2000. Compromised energetics in the adenylate kinase AK1 gene knockout heart under metabolic stress. https://pubmed.ncbi.nlm.nih.gov/11006295/ evidence: citations/pucar-2000-compromised-energetics-ak1-heart.md
- PMID:12124227 Pucar et al. 2002. Adenylate kinase AK1 knockout heart: energetics and functional performance under ischemia-reperfusion. https://pubmed.ncbi.nlm.nih.gov/12124227/ evidence: citations/pucar-2002-ak1-knockout-heart-ischemia.md
- PMID:39629328 Qi et al. 2024. Elucidation and engineering mitochondrial respiratory-related genes for improving bioethanol production at high temperature in Saccharomyces cerevisiae. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=39629328&retmode=xml evidence: citations/qi-2024-yeast-adk1-thermotolerance.md
- PMID:9432020 Qualtieri et al. 1997. Severe erythrocyte adenylate kinase deficiency due to homozygous A-->G substitution at codon 164 of human AK1 gene associated with chronic haemolytic anaemia. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=9432020&retmode=xml evidence: citations/qualtieri-1997-ak1-codon164-tyr-cys.md
- PMID:29396846 Russo et al. 2018. Multi-gene panel testing improves diagnosis and management of patients with hereditary anemias https://pubmed.ncbi.nlm.nih.gov/29396846/ evidence: citations/russo-2018-multi-gene-panel.md
- PMID:42103247 Sürmen et al. 2026. Proteomic profiling of valproic acid-treated zebrafish embryos highlights dysregulation in energy and purine metabolism, and microtubule dynamics: Implications for autism spectrum disorder. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=42103247&retmode=xml evidence: citations/surmen-2026-zebrafish-valproate-ak1-proteomics.md
- PMID:4179026 Szeinberg et al. 1969. Erythrocyte adenylate-kinase deficiency. https://pubmed.ncbi.nlm.nih.gov/4179026/ evidence: citations/szeinberg-1969-erythrocyte-adenylate-kinase.md
- PMID:4982580 Szeinberg et al. 1969. Hereditary deficiency of adenylate kinase in red blood cell. https://pubmed.ncbi.nlm.nih.gov/4982580/ evidence: citations/szeinberg-1969-hereditary-deficiency-adenylate.md
- PMID:7947281 Toren A et al. 1994. Congenital haemolytic anaemia associated with adenylate kinase deficiency. https://pubmed.ncbi.nlm.nih.gov/7947281/ evidence: citations/toren-1994-congenital-haemolytic-anaemia-ak.md
- src:uniprot-2026-p00568-ak1 UniProt Consortium 2026. UniProtKB P00568 (KAD1_HUMAN) Adenylate kinase isoenzyme 1 - flat file https://rest.uniprot.org/uniprotkb/P00568.txt evidence: citations/uniprot-2026-p00568-ak1.md
- PMID:19008233 van Horssen et al. 2009. Modulation of cell motility by spatial repositioning of enzymatic ATP/ADP exchange capacity. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=19008233&retmode=xml evidence: citations/van-horssen-2009-ak1-spatial-positioning-motility.md
- PMID:16051738 van Wijk et al. 2005. The energy-less red blood cell is lost: erythrocyte enzyme abnormalities of glycolysis. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16051738&retmode=xml evidence: citations/van-wijk-2005-energy-less-red-blood.md
- PMID:32744313 Xie et al. 2020. Adenylate kinase 1 deficiency disrupts mouse sperm motility under conditions of energy stress†. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=32744313&retmode=xml evidence: citations/xie-2020-ak1-deficiency-sperm-motility.md
- PMID:41651424 Yamamoto et al. 2026. Hydrophobic interactions determine the optimum temperature of a housekeeping enzyme. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=41651424&retmode=xml evidence: citations/yamamoto-2026-chordate-ak1-optimum-temperature.md
- PMID:22637533 Yegutkin et al. 2012. Metabolism of circulating ADP in the bloodstream is mediated via integrated actions of soluble adenylate kinase-1 and NTPDase1/CD39 activities. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22637533&retmode=xml evidence: citations/yegutkin-2012-soluble-ak1-serum-adp.md
- PMID:17973952 Zhang et al. 2008. Activation of glucose transport and AMP-activated protein kinase during muscle contraction in adenylate kinase-1 knockout mice. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17973952&retmode=xml evidence: citations/zhang-2008-ak1-knockout-glucose-uptake-ampk.md


## Artifacts

- [PLAN.md](Hemolytic_Anemia_Due_To_Adenylate_Kinase_Deficiency-deep-research-claude_managed_artifacts/PLAN.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 53 |
| Resolved | 53 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 77 |
| Quoted claims found in source | 72 |
| Quoted claims **not** found in source | 5 |
| Quoted claims with nothing to check against | 3 |
| References weighed for topical relevance | 53 |
| On topic | 24 |
| Off topic | 2 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:6308059` *(abstract only)*: "hereditary enzyme defect without hemolytic anemia"
  - closest text in source: "A child with hemolytic anemia was found to have severe erythrocyte adenylate kinase (AK) deficiency, but an equally enzyme-deficient sibling had no evidence of hemolysis"
- `PMID:34627331` *(abstract only)*: "splenectomy is accompanied by an infectious and thrombotic risk and has a greater risk in the elderly"
  - closest text in source: "Notably, several confounders may further challenge the diagnostic workup, including concomitant blood loss, nutrients deficiency, alterations of hemolytic markers due to other causes (alloimmunization, infectious agents, rare metabolic disorders), coexistence of other hemolytic disorders (autoimmune hemolytic anemia, paroxysmal nocturnal hemoglobinuria, etc.)"
- `PMID:34627331` *(abstract only)*: "splenectomy is accompanied by an infectious and thrombotic risk and has a greater risk in the elderly"
  - closest text in source: "Notably, several confounders may further challenge the diagnostic workup, including concomitant blood loss, nutrients deficiency, alterations of hemolytic markers due to other causes (alloimmunization, infectious agents, rare metabolic disorders), coexistence of other hemolytic disorders (autoimmune hemolytic anemia, paroxysmal nocturnal hemoglobinuria, etc.)"
- `PMID:34627331` *(abstract only)*: "reduce the efficacy of splenectomy"
  - Text part not found as substring: 'reduce the efficacy of splenectomy' (note: only abstract available for PMID:34627331, full text may contain this excerpt)
- `PMID:34627331` *(abstract only)*: "is accompanied by an infectious and thrombotic risk"
  - closest text in source: "Notably, several confounders may further challenge the diagnostic workup, including concomitant blood loss, nutrients deficiency, alterations of hemolytic markers due to other causes (alloimmunization, infectious agents, rare metabolic disorders), coexistence of other hemolytic disorders (autoimmune hemolytic anemia, paroxysmal nocturnal hemoglobinuria, etc.)"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:12756286` (3 mentions) - Phosphotransfer networks and cellular energetics.
  - shared terms: enzyme, kinase
- `PMID:39629328` (5 mentions) - Elucidation and engineering mitochondrial respiratory-related genes for improving bioethanol production at high temperature in Saccharomyces cerevisiae.
  - shared terms: activity

Weighed against this report's own most characteristic terms: `ak1`, `deficiency`, `src`, `card`, `patient`, `anemia`, `activity`, `hemolytic`, `variant`, `enzyme`, `family`, `disease`, `kinase`, `proband`, `transfusion`, `erythrocyte`, `indian`, `documented`, `hemolysis`, `severe`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:37782390`: "to date described only in 14 unrelated families worldwide"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:37782390`: "She became symptomatic from 6 mo of age"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:37782390`: "mandate NGS for confirmation of diagnosis"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 52 |
| Resolved | 48 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 14 |
| Terms named correctly | 8 |
| Terms named as a **different** term | 4 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0012967` (8 mentions) - the report calls it "MONDO", "hemolytic anemia due to adenylate kinase deficiency"; MONDO calls it **hemolytic anemia due to adenylate kinase deficiency**
- `HP:0001081` (1 mention) - the report calls it "no case evidence"; HP calls it **Cholelithiasis**
- `CHEBI:18420` (2 mentions) - the report calls it "src:uniprot-2026-p00568-ak1"; CHEBI calls it **magnesium(2+)**
- `CL:0000540` (2 mentions) - the report calls it "for the unproven CNS branch"; CL calls it **neuron**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0004017` (2 mentions) - the report calls it "AMP kinase activity", "labelled "AMP kinase activity" there"; GO calls it **AMP kinase activity**, and lists "5'-AMP-kinase activity" among its other names
- `CHEBI:16027` (1 mention) - the report calls it "AMP"; CHEBI calls it **adenosine 5'-monophosphate**, and lists "AMP" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0012967` - called "MONDO", "hemolytic anemia due to adenylate kinase deficiency"
- `GO:0004017` - called "AMP kinase activity", "labelled "AMP kinase activity" there"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `NCBIGene`.
