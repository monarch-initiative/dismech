---
provider: claude_managed
model: claude-opus-5-5
cached: false
start_time: '2026-12-03T13:50:40.612344'
end_time: '2026-12-03T14:11:19.450478'
duration_seconds: 1238.84
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Legius Syndrome
  mondo_id: MONDO:0012669
  category: Genetic
  causal_genes: SPRED1
  omim_id: OMIM:611431
  synonyms: NF1-like syndrome; neurofibromatosis 1-like syndrome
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
  session_id: sesn_01Cjej79dvVv2V7nHB6m2WBy
  agent_id: agent_014QKnt2c3fVQLMzhikgFBPw
  agent_version: 1
  environment_id: env_01TXnfP2yEnQ4mfZYM9Jft1X
  retriever_model: claude-haiku-5-5
  writer_model: claude-sonnet-5-5
  stop_reason: end_turn
  outcome_result: satisfied
  workflow_runs: 4
  tool_calls: 47
  outcome_iterations: 2
  grader_explanation: "An independent grader found all criteria met:\n\n- Research\
    \ report rubric (evidence, traceable/aligned citations, relevance, structure,\
    \ coverage) (met): I read PLAN.md, REPORT.md (about 115 KB, following the template's\
    \ 15 sections plus Introduction, Open Questions and References) and the 56 evidence\
    \ files and their findings cards.\n\nEvidence: the files hold retrieved source\
    \ text, not agent summaries. Examples are the PubMed abstracts (brems-2007, hirata-2024,\
    \ kim-2026), the GeneReviews full text and database API dumps (gnomAD JSON with\
    \ pLI 0.966, ClinVar esearch count 1372). Their frontmatter identifiers match\
    \ the source_url values.\n\nTraceability: a script pulled 53 cited identifiers\
    \ from the report. Every one maps to an evidence file; six apparent misses were\
    \ parsing artefacts of bracketed identifier lists and were confirmed present.\
    \ I checked 192 quoted strings against the evidence bodies and all matched; the\
    \ 6 flagged failures were quote-boundary artefacts in my script.\n\nAlignment:\
    \ I spot-checked claims against their sources and all held:\n- prevalence of 1:46,000\u2013\
    1:75,000 (GeneReviews, Legius 2021)\n- 19% SPRED1 yield in familial CALM (Messiaen\
    \ 2009)\n- UK Biobank OR 3.8, not replicated because MyCode had n=4 (Kim 2026)\n\
    - 6 of 18 SPR-domain mutants losing palmitoylation, plus knock-in cranial malformation\
    \ (Hirata 2024)\n- 9 of 20 Spred1-/- mice failing pretraining, with no MEK rescue\
    \ (Borrie 2021)\n- 89% vs 0% focal areas of signal intensity, quoted from GeneReviews\n\
    The report states where sources disagree: tumour risk, macrocephaly at 40% vs\
    \ 1/18, learning-difficulty rates, and MEK inhibition rescuing social but not\
    \ instrumental phenotypes. It also notes the 15q13.2 vs 15q14 location conflict.\n\
    \nStructure: the report opens with an interpretation of the question and its main\
    \ findings, and names SPRED1 in the first paragraph. Section 6 opens with a numbered\
    \ causal chain that marks demonstrated vs inferred steps and shows branches. Content\
    \ is mostly narrative with tables. HPO terms carry frequencies, and GO, CL and\
    \ UBERON suggestions are given. Open Questions and a References section (identifier,\
    \ citation, evidence file per line) are present.\n\nCoverage: findings in the\
    \ cards I sampled appear in the report. These include Angelova-Toshkina's 75-child\
    \ cohort, Olsson's IKZF1/SPRED1 ALL result with the multivariate caveat, Taniguchi's\
    \ double-knockout lymphatic phenotype, Chelleri's 12 novel variants and lack of\
    \ genotype-phenotype correlation, and Denayer's 2011 frequencies. All 10 PLAN\
    \ sub-questions are addressed, and gaps (OMIM blocked, OMIA incomplete, no QoL\
    \ studies) are stated.\n\nMinor shortcomings that are not enough to lower the\
    \ score:\n- NCIT intervention terms are given as labels only, with numeric codes\
    \ explicitly withheld.\n- No CHEBI terms are given, for example for PD325901,\
    \ lovastatin or spermidine.\n- Some subsections use bullet lists."
  input_tokens: 860
  output_tokens: 513595
  cache_read_input_tokens: 19653873
  web_search_requests: 6
  web_fetch_requests: 0
  list_cost_usd: 6.29
  active_seconds: 3399.013000000001
  evidence_check:
    evidence_files: 56
    cited_identifiers: 47
    cited_without_evidence: []
    quotes_checked: 125
    quotes_anchored: 125
    unanchored_quotes: []
  repair_rounds: 1
  repair_history:
  - evidence_files: 52
    cited_identifiers: 47
    cited_without_evidence:
    - PMID:19443465
    - PMID:19920235
    - PMID:27322474
    - PMID:31370276
    quotes_checked: 125
    quotes_anchored: 123
citation_count: 52
reference_validation:
  total_references: 47
  verified: 47
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 125
  quotes_valid: 82
  quotes_unsupported: 43
  unsupported_quote_references:
  - PMID:20945555
  - PMID:21089071
  - PMID:21495177
  - PMID:30385465
  - PMID:27666661
  - PMID:34012067
  relevance_assessed: 47
  on_topic: 34
  off_topic: 2
  off_topic_references:
  - PMID:11493923
  - PMID:15630138
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 56
  verified: 49
  not_found: 0
  obsolete: 0
  unverifiable: 7
  confabulation_rate: 0.0
  labels_checked: 10
  labels_matching: 7
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0012669
    reported_labels:
    - MONDO
    - Term record carries the cross-references below
    ontology_label: Legius syndrome
  - term_id: MESH:C548032
    reported_labels:
    - Supplementary concept record
    - Neurofibromatosis Type 1-Like Syndrome
    - is not associated with neurofibromas, optic gliomas, Lisch nodules, or tumor
      predisposition
    ontology_label: bevonium
  labels_variant: 1
  unresolvable_prefixes:
  - ORPHA
  - Orphanet
  - OMIM
  - NCBIGene
  - NC_000015.10
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  claude_managed: 1
artifacts:
- filename: PLAN.md
  path: Legius_Syndrome-deep-research-claude_managed_artifacts/PLAN.md
  media_type: text/plain
  source: claude_managed
  data_storage_id: file_01Xm9pgKpqr3RAFa94h7DceF
  description: null
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Legius Syndrome
- **MONDO ID:** MONDO:0012669 (if available)
- **Causal gene(s):** SPRED1
- **OMIM:** OMIM:611431
- **Synonyms:** NF1-like syndrome; neurofibromatosis 1-like syndrome
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Legius Syndrome** covering all of the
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

# Legius Syndrome (NF1-like syndrome; MONDO:0012669; OMIM #611431): a cited disease knowledge-base review

## Introduction and scope

**Interpretation.** This review covers Legius syndrome (MONDO:0012669; OMIM #611431; ORPHA:137605), the autosomal dominant RASopathy caused by heterozygous germline loss-of-function variants in **SPRED1** (HGNC:20249; 15q14), which encodes Sprouty-related EVH1 domain-containing protein 1, a negative regulator of Ras–MAPK signalling. Neurofibromatosis type 1 (NF1 gene) and Noonan-spectrum disorders appear only as differential diagnoses or mechanistic comparators. NF1 data are labelled as such wherever they appear. The report follows the 15-section template of the research request. Where the retrieved evidence is silent (for example environmental factors, infectious agents, survival data, natural animal disease or epigenetics), the report says so rather than filling the gap. Ontology IDs not stated by a source are marked as curator suggestions. Citations use PMIDs, or database record identifiers for database sources. Every quotation is copied verbatim from the evidence files in `citations/`.

**What the review found.** Legius syndrome was first described by Brems et al. in 2007 [PMID:17704776]. It is defined by multiple café-au-lait macules (CALMs), with or without intertriginous freckling and macrocephaly. It lacks the tumour manifestations of NF1: neurofibromas, Lisch nodules, symptomatic optic pathway glioma and the typical NF1 osseous lesions. In young children it often cannot be told apart from NF1 clinically, so molecular testing is central. The 2021 international consensus criteria require ≥6 CALMs plus a heterozygous pathogenic SPRED1 variant [PMID:34012067].

- **Epidemiology.** Prevalence is known only indirectly. GeneReviews gives an estimate of about 1:46,000–1:75,000 (cited in §9). The share of patients carrying a SPRED1 variant depends on how the cohort was selected: 0.5–2.8% of NF1-criteria or mixed cohorts, about 8% of children with ≥6 CALMs and no other features, and 19% of familial CALM-only probands.
- **Genetics.** The variant spectrum is dominated by truncating variants, together with missense variants and copy-number changes. ClinVar holds 1,372 SPRED1 records. gnomAD constraint is consistent with loss-of-function intolerance (pLI 0.966).
- **Mechanism.** In vitro and structural studies show that the SPRED1 EVH1 domain binds the GAP-related domain of neurofibromin and recruits it to the plasma membrane. Loss of SPRED1 therefore raises Ras-GTP and ERK output. A somatic second hit in CALM melanocytes links this to the pigmentary lesions.
- **Neurocognitive phenotype.** Mean IQ in affected people is within the normal range. Learning difficulties and ADHD are reported at very different rates across series. Epilepsy is somewhat more frequent than in the general population.
- **Animal models.** Homozygous *Spred1*⁻/⁻ mice show hippocampal learning deficits and social-behaviour changes. MEK inhibition reverses some of these.
- **Management.** There is no disease-specific therapy. Management is supportive and follows GeneReviews expert opinion. Tumour surveillance is generally not recommended. One unreplicated biobank signal of raised cancer prevalence in SPRED1 heterozygotes is flagged as an open question.

**Data provenance.** All information here is aggregated from disease-level resources: published cohorts, case series, reviews and curated databases (OMIM, Orphanet, MONDO, HPO, ClinVar, gnomAD, UniProt, HGNC, NCBI Gene, MGI). None of it comes from individual-patient EHR data.

## 1. Disease Information

**Overview.** Legius syndrome (NF1-like syndrome) is an autosomal dominant RASopathy caused by heterozygous loss-of-function variants in *SPRED1*. Published GeneReviews text describes it as "characterized by multiple café au lait macules without neurofibromas or other tumor manifestations of neurofibromatosis type 1 (NF1)" [PMID:20945555]. Additional features commonly reported include intertriginous freckling, lipomas, macrocephaly, learning disabilities, ADHD and developmental delay [PMID:20945555]. GeneReviews is explicit about the classification: "Legius syndrome is not a form of neurofibromatosis, although it is a RASopathy." [PMID:20945555] A 2012 variant-database review states that "Legius syndrome is caused by germline loss-of-function SPRED1 mutations, resulting in overactivation of the RAS-MAPK signal transduction cascade." [PMID:22753041] Orphanet classifies it typologically as a malformation syndrome and defines it as a rare genetic skin pigmentation disorder with multiple café-au-lait macules [Orphanet:137605].

**Key identifiers** (as stated in the retrieved database records)

| Resource | Identifier | Notes |
|---|---|---|
| MONDO | MONDO:0012669 | Term record carries the cross-references below [MONDO:0012669] |
| OMIM | 611431 (#611431) | Cross-referenced by MONDO, Orphanet, MeSH and the HPO annotation record [MONDO:0012669] [Orphanet:137605] [MESH:C548032] [HPO:annotations-OMIM-611431] |
| Orphanet | ORPHA:137605 | Preferred term "Legius syndrome"; OMIM mapping 611431 (exact) [Orphanet:137605] |
| ICD-10 | Q85.0 | Assigned by Orphanet; the ORPHAcode is narrower than the ICD-10 code (relation NTBT) [Orphanet:137605] |
| ICD-11 | LD27.5 (Orphanet mapping); foundation entity 1025118245 (MONDO cross-reference) | Orphanet mapping is also narrower than the ICD target [Orphanet:137605] [MONDO:0012669] |
| MeSH | C548032 | Supplementary concept record [MESH:C548032] |
| GARD | 10714 | Listed among the Orphanet record identifiers [Orphanet:137605] |
| Gene | SPRED1 | HGNC:20249; cytogenetic location 15q14 [HGNC:20249] |

**Synonyms.** MONDO lists "neurofibromatosis type 1 like syndrome" as an exact synonym, alongside NF1-like syndrome [MONDO:0012669]. Orphanet lists "Nonmosaic Legius syndrome" and NF1-like syndrome [Orphanet:137605]. MeSH gives the entry term "Neurofibromatosis Type 1-Like Syndrome" [MESH:C548032]. The MeSH scope note describes it as "A hereditary autosomal dominant disorder that shows some similarities to NEUROFIBROMATOSIS 1 (OMIM: 162200) but is less severe." and adds that it "is not associated with neurofibromas, optic gliomas, Lisch nodules, or tumor predisposition." [MESH:C548032] One caveat: the MONDO definition text in the retrieved record is garbled, so Orphanet's wording is used above [MONDO:0012669].

**History of discovery.** The retrieved evidence documents the founding gene report. Brems and colleagues reported "germline loss-of-function mutations in SPRED1 in a newly identified autosomal dominant human disorder" whose features "resemble those of neurofibromatosis type 1 and consist of multiple café-au-lait spots, axillary freckling and macrocephaly." [PMID:17704776] That report also found that melanocytes from a café-au-lait spot carried, in addition to the germline mutation, "an acquired somatic mutation in the wild-type SPRED1 allele" (human genetic study) [PMID:17704776]. Two further 2009 reports broadened the picture. Pasmant and colleagues described five French families and argued that NIH NF1 criteria "must be revised" to allow specific genetic counselling [PMID:19366998]. Messiaen and colleagues studied 23 SPRED1-mutation probands and found that 20 of 42 SPRED1-positive individuals (48%) met NIH NF1 criteria [PMID:19920235]. By 2012 the LOVD database held 89 different mutations in 146 unrelated probands [PMID:22753041], and by 2013 it tabulated 209 patients [PMID:24334617]. The retrieved evidence does not give the original naming history of the term "Legius syndrome", and they do not give the discovery year other than through the 2007 report cited here.

**Source basis of this report.** This report does not describe an individual patient. It aggregates published cohorts and case series (human clinical and genetic studies), expert-authored reviews (GeneReviews; the LOVD-based reviews) and disease-level database records (MONDO, Orphanet, MeSH, an HPO annotation record). The HPO annotations for OMIM:611431 are themselves partly derived from the 2007 cohort [HPO:annotations-OMIM-611431]. NF1 and Noonan syndrome appear only as comparators or differentials, and data from NF1 cohorts are labelled as such wherever they are used.
## 2. Etiology

**Causal factor (genetic).** Legius syndrome is a monogenic, autosomal dominant disorder: "Legius syndrome is inherited in an autosomal dominant manner." [PMID:20945555] The cause is heterozygous loss of function of *SPRED1*. The original report described "germline loss-of-function mutations in SPRED1 in a newly identified autosomal dominant human disorder" (human genetic study) [PMID:17704776]. A later LOVD-based review states that "Legius syndrome is caused by germline loss-of-function SPRED1 mutations, resulting in overactivation of the RAS-MAPK signal transduction cascade." [PMID:22753041]

**Mechanistic summary (detail in section 6).** SPRED1 recruits neurofibromin, a RasGAP, to the plasma membrane. This is shown by in vitro structural and biochemical work: "Spred1 enhances Ras inactivation by recruiting neurofibromin from the cytosol to membrane-anchored Ras." [PMID:31401120] Loss of SPRED1 therefore removes a brake on RAS-MAPK signalling. At the cellular level, melanocytes from a café-au-lait spot carried, "in addition to the germline SPRED1 mutation, an acquired somatic mutation in the wild-type SPRED1 allele" (human tissue study, one patient/family) [PMID:17704776]. This suggests a second-hit mechanism for the pigmentary lesions.

**Genetic risk factors.**
- *Causal variants:* heterozygous *SPRED1* pathogenic variants, including missense, frameshift, nonsense, splice and copy-number changes (details in section 4) [PMID:22753041]. De novo variants occur: "six of 23 probands" in one clinical cohort, though "The proportion of individuals with Legius syndrome caused by a *de novo* pathogenic variant is unknown." [PMID:20945555]
- *Mosaicism:* parental gonadal mosaicism is considered, with a sib recurrence risk of about 1% when neither parent carries the variant in leukocyte DNA [PMID:20945555]. Postzygotic mosaic cases are also reported (section 4).
- *Susceptibility loci and modifier genes:* none are reported in the retrieved evidence. GeneReviews finds that "No clinically relevant genotype-phenotype correlations have been identified." [PMID:20945555] Reduced penetrance in a heterozygous parent is mentioned as a possibility, but its cause is not explained [PMID:20945555].
- *Population-level signal (contrary to the no-tumour-risk view):* a human biobank analysis found increased cancer prevalence in adult SPRED1 heterozygotes in UK Biobank (OR 3.8, 95% CI 2.48-8.64). This was not replicated in MyCode, which had only 4 heterozygotes. The authors write "There may be an increased cancer risk for adult SPRED1 heterozygotes." [PMID:41904680] This is a risk modifier at most, and it is unreplicated. A clinical cohort paper by contrast describes "an inherent lack of tumor risk" [PMID:39031930].

**Environmental risk factors.** None established; the retrieved evidence reports no environmental trigger or exposure for Legius syndrome.

**Protective factors (genetic or environmental).** None known in the retrieved evidence.

**Gene-environment interactions.** None known in the retrieved evidence.

**Related somatic observation (not causal for the syndrome).** Sporadic mucosal and acral melanomas "frequently contain a somatic variant in" *SPRED1*, but this predisposition is not heritable [PMID:20945555].
## 3. Phenotypes

Evidence is human clinical (cohorts, case series, expert reviews) unless stated. HPO IDs are curator suggestions, not from the sources, except HP:0000006, which the HPO annotation record states [HPO:annotations-OMIM-611431]. Frequencies come from several overlapping cohorts, so denominators differ. The HPO record draws on OMIM:611431 and the Brems 2007 cohort [HPO:annotations-OMIM-611431]. Excluded means HPO negated annotation (phenotypic abnormality excluded).

### Phenotype table

| Phenotype | Type | Suggested HPO term | Frequency (numerator/denominator; source) | Onset | Severity / progression |
|---|---|---|---|---|---|
| Café-au-lait macules (CALMs) | sign | Café-au-lait spot HP:0000957 | HPO record 62/62 [HPO:annotations-OMIM-611431]. Denayer: all individuals had more than 5 CALM except two adults from one family with none (30 individuals) [PMID:21089071]. GeneReviews: only 3 adults and 1 child reported without CALM [PMID:20945555] | Infancy or early childhood; the number increases with age in infants [PMID:20945555] | Can fade in older individuals; some adolescents or young adults show only 2-3 CALM [PMID:20945555]. Fewer than six CALM does not exclude the diagnosis [PMID:34012067] |
| Freckling (skinfold/intertriginous) | sign | Freckling HP:0001480 | HPO record 14/43 [HPO:annotations-OMIM-611431]; Denayer 10/27 [PMID:21089071] | Age of penetrance not established [PMID:20945555] | Axillary 10/18 and inguinal 9/18 in the HPO record [HPO:annotations-OMIM-611431] (curator to confirm HPO IDs for axillary and inguinal freckling) |
| Macrocephaly | sign | Macrocephaly HP:0000256 | HPO record 7/49 [HPO:annotations-OMIM-611431]. Brems cohort about 40% at or above the 97th centile; Pasmant 1 of 18 above the 95th centile (contrary) [PMID:20945555]. Denayer 1/24, plus relative macrocephaly 2/24 [PMID:21089071]. Messiaen: relative macrocephaly 27% (as cited) [PMID:21089071] | Not reported in the retrieved evidence | Cohorts disagree on frequency |
| Noonan-like facial features | sign | Hypertelorism HP:0000316; Downslanted palpebral fissures HP:0000494 (listed without frequency in the HPO record [HPO:annotations-OMIM-611431]) | "Noonan facial gestalt" in 14% (Brems 2007) and 40% (Denayer 2011a) [PMID:20945555]; Denayer: 12 of 30 (subset) [PMID:21089071]. Contrary: not observed in Pasmant 2009 [PMID:19366998] | Not reported in the retrieved evidence | Limited description of features [PMID:20945555] |
| Pectus / sternal anomalies | sign | Pectus excavatum HP:0000767 | 7/30 [PMID:20945555]; HPO record pectus excavatum 3/40 [HPO:annotations-OMIM-611431] | Not reported in the retrieved evidence | Not reported in the retrieved evidence |
| Subcutaneous lipomas | sign | Multiple lipomas HP:0001012 | 32% in the initial series, all but one adult [PMID:20945555]; HPO record 11/40 [HPO:annotations-OMIM-611431]; Denayer 2/15 adults [PMID:21089071]. Contrary: not frequently reported in later series [PMID:20945555] | Mainly adults | Not reported in the retrieved evidence |
| Learning disability | symptom/behavioural | Specific learning disability HP:0001328 | Denayer 14/25 (56%) [PMID:21089071]. Pooled with literature 26/142 (18.3%) [PMID:21089071]. HPO record: annotated without frequency [HPO:annotations-OMIM-611431]. Contrary: none noted in Spurlock probands [PMID:20945555] | School age | Likely milder than NF1 [PMID:20945555], though "serious problems can be present such as learning difficulties" [PMID:21089071] |
| ADHD / attention problems | behavioural | Attention deficit hyperactivity disorder HP:0007018 | Denayer 3 ADHD plus 1 ADD of 25 [PMID:21089071]; pooled hyperactivity/attention/ADHD 14/142 (9.9%) [PMID:21089071]; HPO record 2/40 [HPO:annotations-OMIM-611431] | Childhood | Management by behavioural and/or pharmacologic therapy [PMID:20945555] |
| Developmental delay (motor, speech) | symptom | Delayed speech and language development HP:0000750; Motor delay HP:0001270 | Denayer: motor delay 5 and delayed speech 5 (of 17 with information) [PMID:21089071]; pooled psychomotor delay 13/142 (9.2%), mostly speech-specific [PMID:21089071]. Messiaen: all 6 children with developmental abnormalities had speech/language delay as the primary or only delay [PMID:20945555] | Early childhood | Not reported in the retrieved evidence |
| Seizures / epilepsy | symptom | Seizure HP:0001250 | Seven individuals; "appear to be more common" than in the general population, on limited data [PMID:20945555]. Reported epilepsy incidence 3.3%-5% vs about 0.5%-1% in the general population [PMID:38268057] | Childhood in two case-series probands [PMID:38268057] | Prognosis appears generally good (self-limited or pharmacoresponsive) [PMID:38268057] |
| Scoliosis | sign | Scoliosis HP:0002650 | Six individuals [PMID:20945555] (denominator not stated) | Not reported in the retrieved evidence | Not reported in the retrieved evidence |
| Postaxial polydactyly | sign | Postaxial polydactyly HP:0100259 | 3/142, vs EUROCAT maximal birth prevalence 15/10000 (p=.0014) [PMID:21089071] | Congenital | Not applicable |
| Short stature | sign | Short stature HP:0004322 | 31% in Denayer 2011a; absolute short stature not frequent overall; height above the 50th centile in 52% (Brems 2007) [PMID:20945555] | Not reported in the retrieved evidence | Not reported in the retrieved evidence |
| Hearing loss | symptom | Hearing impairment HP:0000365 | Four individuals; frequency unknown [PMID:20945555] | Not reported in the retrieved evidence | Not reported in the retrieved evidence |
| Pulmonic stenosis | sign | Pulmonic stenosis HP:0001642 | Four individuals [PMID:20945555]; HPO record 1/40 as supravalvar pulmonary stenosis [HPO:annotations-OMIM-611431] | Not reported in the retrieved evidence | Not reported in the retrieved evidence |
| T2 hyperintense brain MRI foci | sign (imaging) | not suggested | 2 patients in Denayer [PMID:21089071]; 0% (Legius n=16) vs 89% (NF1 n=130) in the GeneReviews summary of a 2025 study [PMID:20945555] | Not reported in the retrieved evidence | Not reported in the retrieved evidence |

### Features characteristically absent (HPO "excluded" framing)

| Excluded phenotype | Suggested HPO term | Evidence |
|---|---|---|
| Neurofibromas (cutaneous, plexiform) | Neurofibromas HP:0001067; Plexiform neurofibroma HP:0009732 | HPO record: neurofibroma at 0/18 [HPO:annotations-OMIM-611431]. "None of the 42 SPRED1-positive individuals (0%; 95% CI, 0%-7%) had discrete cutaneous or plexiform neurofibromas, typical NF1 osseous lesions, or symptomatic optic pathway gliomas." [PMID:19920235] |
| Lisch nodules | Lisch nodules HP:0009737 | "Lisch nodules were systematically absent in those patients who had been investigated ophthalmologically (17/30)." [PMID:21089071]. Contrary: reported in two individuals from one family (Bixel 2020) [PMID:20945555]. Another group suggests increased iris pigment that could be mistaken for Lisch nodules [PMID:20179001] |
| Optic pathway glioma | Optic glioma HP:0009734 | No symptomatic optic pathway gliomas in 42 individuals [PMID:19920235]; systematically absent [PMID:22753041] |
| Typical NF1 osseous lesions | not suggested | None in 42 individuals [PMID:19920235]; bone abnormalities systematically absent [PMID:22753041]. Counterpoint: scoliosis was reported in six individuals [PMID:20945555] |
| Malignant peripheral nerve sheath tumour | not suggested | Systematically absent [PMID:22753041] |

Tumour data are not uniform. Single reports include vestibular schwannoma and desmoid tumour (causal relation unclear) [PMID:21089071], and one p.Arg16Stop patient developed monoblastic acute leukaemia [PMID:19366998]. The GeneReviews summary reports that "One group suggested that individuals with Legius syndrome are at an increased risk for leukemia" [PMID:20945555]. Others describe "an inherent lack of tumor risk" [PMID:39031930]. These are single case reports and a cohort claim, not a quantified risk.

### Cognitive and behavioural phenotype

The only formal IQ study retrieved (preliminary, cross-sectional) assessed 15 Legius patients against 7 unaffected relatives, and compared them with 103 NF1 children [PMID:21495177]. Mean full-scale IQ was 101.57 and did not differ from controls: "We report a mean full scale IQ of 101.57 in patients with Legius syndrome, which does not differ from the control group." [PMID:21495177] In the subgroup of children aged 6-16 (8 affected, 6 unaffected), FSIQ was 95.25 vs 113.33, a difference that was not significant (p=0.069) [PMID:21495177]. GeneReviews summarises this as a lower performance IQ in affected children than in unaffected relatives, with full-scale IQ not differing [PMID:20945555]. Compared with NF1, "the FSIQ and VIQ are significantly lower in patients with NF1 than in those with Legius syndrome" [PMID:21495177], while NF1 performance IQ did not differ [PMID:21495177]. Educational outcomes were still affected: two affected children had mathematics problems in regular classrooms, and 2 were in special education and 3 in vocational education [PMID:21495177]. The authors concluded that the cognitive phenotype is milder than in NF1 and other RAS-MAPK syndromes [PMID:21495177].

On behaviour, parent-rated CBCL, YABCL and ASR showed no significant difference on any syndrome scale; one suspected autism-spectrum case had clinical-range social and attention subscores [PMID:21495177]. The cohorts conflict on prevalence. Learning difficulties were found in 56% of Denayer's 25 patients but 18.3% of the pooled 142 [PMID:21089071], and Spurlock's cohort of 12 noted no learning or developmental problems in probands [PMID:20945555]. Denayer states that a specific neurocognitive profile "warrants further investigation" [PMID:21089071]. The small sample (n=15) and the possible ascertainment effect of clinic-based series limit all of these figures. No genotype-phenotype correlation has been identified [PMID:20945555] [PMID:39031930].

### Quality-of-life impact

No quality-of-life instrument data (for example, validated QoL scores) were found in the retrieved evidence, for any phenotype. The retrieved material supports only indirect statements. Learning difficulties are described as potentially serious [PMID:21089071]. The suggested management for each is an individualized education plan for learning disorders, behavioural and/or pharmacologic therapy for ADHD, therapies for developmental delay, dermatology referral for lipomas, and standard seizure treatment [PMID:20945555]. A correct diagnosis matters because Legius syndrome is not characterized by increased tumour risk [PMID:32147744]. Review authors suggest that patients who meet NF1 pigmentary criteria but carry SPRED1 rather than NF1 variants "may benefit from altered medical surveillance" [PMID:20179001].
## 4. Genetic/Molecular Information

### Causal gene and identifiers
| Item | Value | Source |
|---|---|---|
| Symbol / name | *SPRED1*, sprouty related EVH1 domain containing 1 (aliases FLJ33903, PPP1R147, SPRED-1; NCBI also lists LGSS, NFLS) | [HGNC:20249] [NCBIGene:161742] |
| HGNC | HGNC:20249 | [HGNC:20249] |
| NCBI Gene | 161742 | [NCBIGene:161742] |
| Ensembl | ENSG00000166068 | [HGNC:20249] |
| UniProt | Q7Z699 (Swiss-Prot reviewed, 444 aa) | [UniProt:Q7Z699] |
| OMIM | gene 609291; Legius syndrome 611431 (autosomal dominant) | [UniProt:Q7Z699] |
| Location | 15q14 (GRCh38 NC_000015.10:38252835-38357248, 10 exons) | [HGNC:20249] [NCBIGene:161742] |
| Transcript | MANE Select ENST00000299084.9 / RefSeq NM_152594.3 | [HGNC:20249] |

Both HGNC and NCBI give 15q14. The 15q13.2 location given in one review [PMID:34928431] is not supported by either record [NCBIGene:161742]. Mouse Spred1 is NCBI Gene 114715 (MGI:2150016) [NCBIGene:161742] [HGNC:20249].

### Protein and domains (UniProt, curated database)
The protein is annotated as "Tyrosine kinase substrate that inhibits growth-factor-" mediated activation of MAP kinase [UniProt:Q7Z699]. Domains:
- **EVH1 (UniProt label WH1)**: residues 6-123. UniProt uses the label "WH1/EVH1_dom." (InterPro IPR000697), not "EVH1" [UniProt:Q7Z699].
- **KBD (Sprouty-related, c-Kit-binding domain)**: residues 233-285 [UniProt:Q7Z699].
- **SPR (Sprouty-related) domain**: residues 334-442 [UniProt:Q7Z699].
- Residues 333-444 are annotated as "Required for interaction with TESK1"; 123-151 is disordered [UniProt:Q7Z699].
- Palmitoylated by ZDHHC17/HIP14, phosphorylated on tyrosine; located at the cell membrane, caveolae and nucleus [UniProt:Q7Z699].
- PDB structures: 3SYX (2.45 Å, residues 13-131), 6V65 and 6V6F (residues 13-125) [UniProt:Q7Z699].

### Pathogenic variant spectrum
**LOVD review (2012, human genetic data).** The database held "89 different mutations identified in 146 unrelated probands" [PMID:22753041]. By class: 29 missense, 28 frameshift, 19 nonsense, 8 copy-number changes, 2 splicing, 1 silent, 1 in-frame deletion and 1 initiation-codon mutation [PMID:22753041]. 63 were definitely or most likely pathogenic, 8 probably benign rare variants, and 17 missense variants were unclassified [PMID:22753041]. By 2013 LOVD tabulated 209 patients [PMID:24334617]. So truncating variants (frameshift plus nonsense, 47 of 89) are the largest group, with missense next.

**GeneReviews detection yield.** Sequence analysis detects about 89% of pathogenic variants and deletion/duplication analysis about 10%. Sequence analysis misses whole-gene deletions, and about 1-2% may be deep intronic variants not yet reported [PMID:20945555].

**ClinVar (database, queried 2026).** 1372 records match SPRED1[gene] [ClinVar:SPRED1-record-count]. By clinical significance: Pathogenic 154, Likely pathogenic 72, Uncertain significance 691, Likely benign 350, Benign 64 [ClinVar:SPRED1-classification-counts]. These are record counts, not unique variants, and "counts are ClinVar records" so one variant can contribute several [ClinVar:SPRED1-classification-counts]. Germline-specific tagged counts were not used because the tag failed.

**Example variants (HGVS where reported in the retrieved evidence).** In 85 patients with a mild NF1 phenotype, SPRED1 variants were found in 6. Five were novel: "3 nonsense (R16X, E73X, R262X), 2 frameshift (c.1048_c1049 delGG, c.149_1152del 4 bp), and a single missense mutation (V44D)" (human cohort) [PMID:19443465]. In a French screen of 61 index cases with an NF1 clinical diagnosis but no identifiable NF1 mutation (human cohort), five families carried SPRED1 variants: one known, c.190C>T (p.Arg64Stop, nonsense), and four novel, c.637C>T (p.Gln213Stop, nonsense), c.2T>C (p.Met1Thr, initiation codon), c.46C>T (p.Arg16Stop, nonsense) and c.1048_1060del (p.Gly350fs, frameshift) [PMID:19366998]. UniProt lists two Legius missense variants, W31C and V44D (dbSNP rs121434318 for V44D) [UniProt:Q7Z699]. A 2024 cohort reported "12 novel SPRED1 damaging variants segregating with the phenotype in all families" [PMID:39031930]; individual variants are not listed in the retrieved abstract. A clinical-testing cohort reported 34 different variants in 43 probands among 1318 individuals, of which 27 were pathogenic (34 probands) and 7 were probable nonpathogenic missense (9 probands) [PMID:19920235].

### gnomAD constraint
gnomAD v4 gives pLI 0.966 and LOEUF 0.511, with 18 observed against 52.28 expected LoF variants (o/e 0.344) [gnomAD:SPRED1-constraint-v4]. Missense Z is 1.20 [gnomAD:SPRED1-constraint-v4], so missense constraint is weak. This is consistent with loss of function being the mechanism and with the large unclassified missense burden. Population allele frequencies for specific variants are not reported in the retrieved evidence.

### Germline versus somatic origin, mosaicism
The disorder is germline [PMID:22753041]. Somatic second hit: café-au-lait melanocytes carried "an acquired somatic mutation in the wild-type SPRED1 allele" [PMID:17704776]. De novo variants: 6 of 23 probands in one cohort [PMID:20945555]. Parental gonadal mosaicism is estimated to give a 1% sib recurrence risk [PMID:20945555]. A child of an individual with postzygotic mosaic SPRED1 variant "has up to a 50% chance of inheriting the pathogenic variant", and segmental CALM from somatic mosaicism was seen in two individuals but is very rare [PMID:20945555]. A case report bears the title "Mosaicism for a SPRED1 deletion revealed in a patient with clinically suspected mosaic neurofibromatosis" [PMID:27423141]; only the title was retrievable (no abstract), so this is weak, unverified support for somatic mosaicism. Sporadic mucosal/acral melanomas "frequently contain a somatic variant in" SPRED1, which is not heritable [PMID:20945555].

### Functional consequences
**Loss of function.** The disease mechanism is loss of function with RAS-MAPK overactivation [PMID:22753041]. SPRED1 binds neurofibromin's GAP-related domain and recruits it to membrane-anchored Ras (in vitro) [PMID:31401120] [PMID:32697994].

**EVH1 missense (in vitro).** The Legius-associated T102R in the EVH1 domain "weakens the interaction with neurofibromin by about 3 orders of magnitude without perturbing the protein fold" [PMID:31401120]. T102 lies within the UniProt EVH1 span (6-123) [UniProt:Q7Z699]. A crystal structure of neurofibromin GRD with SPRED1 EVH1 and KRAS "provides a rationale for mutations observed in Legius syndrome" [PMID:32697994]. EGFR(L858R) signalling phosphorylates SPRED1 on serine 105 and disrupts the complex [PMID:32697994].

**SPR-domain palmitoylation (in vitro).** "Among the 18 mutations we examined, six (C368S, M369L, V408E, P415A, P415L, and P422R) have defects in the palmitoylation of the SPRED1 protein, losing plasma membrane localization and forming cytoplasmic granular aggregates." [PMID:39510187] So 12 of 18 SPR missense mutants did not show this defect in that assay.

**Knock-in mice.** Spred1 P415A, P415V and M417Afs*4 mice all had cranial malformations. P415A and P415V, but not M417Afs*4, developed cerebellar ataxia and Purkinje cell loss; the aggregating mutants differ from the diffusely cytoplasmic frameshift [PMID:39510187]. Spermidine rescued ataxia and Purkinje loss in P415A mice [PMID:39510187].

### Genotype-phenotype correlation
None clinically relevant: "No clinically relevant genotype-phenotype correlations have been identified." [PMID:20945555] A 2024 cohort agrees: "No clear genotype-phenotype correlations could be observed in the current cohort and previously reported patients" [PMID:39031930]. The mouse data above show allele-dependent differences, but this has not been shown in humans.

### Modifier genes, epigenetics
Modifier genes: none identified in the retrieved evidence. In the mild-NF1 study, 44 double-negative patients were also screened for SPRED2-3 and SPRY1-4, but the result is not reported in the retrieved abstract [PMID:19443465]. Epigenetic information: not reported in the retrieved evidence.

### Chromosomal abnormalities / CNVs
Eight copy-number changes were in the LOVD spectrum [PMID:22753041]. Whole-gene deletions need deletion/duplication analysis [PMID:20945555]. "Short direct or inverted repeats detected immediately adjacent to some SPRED1 mutations may have led to the formation of the microdeletions and base pair substitutions." [PMID:19443465] A named 15q14 microdeletion syndrome with extra features is not reported in the retrieved evidence.

### Suggested GO terms (curator suggestions, not from sources)
- negative regulation of MAPK cascade (GO:0043409)
- negative regulation of Ras protein signal transduction (GO:0046580)
- protein kinase binding (GO:0019901)
- plasma membrane (GO:0005886); caveola (GO:0005901)
- protein palmitoylation (GO:0018345)
## 5. Environmental Information

**Environmental factors, lifestyle factors and infectious agents.** The retrieved evidence reports none for Legius syndrome. No source in the evidence set identifies an environmental exposure, lifestyle factor, diet, medication or infectious agent that causes the disorder, modifies its expression or protects against it.

This is expected for a germline monogenic disorder. Legius syndrome is "inherited in an autosomal dominant manner" and is caused by heterozygous loss-of-function variants in *SPRED1* [PMID:20945555]. The disease mechanism that the sources describe is genetic: germline *SPRED1* loss of function [PMID:22753041]. For the café-au-lait lesions, the sources describe a second, acquired somatic mutation in the wild-type *SPRED1* allele [PMID:17704776]. The retrieved evidence does not say what causes that somatic event, so no environmental contribution can be asserted.

The one population-level observation that bears on later-life health is not environmental. A biobank study reported increased cancer prevalence in adult SPRED1 heterozygotes in UK Biobank only. It did not identify any exposure, and it was not replicated in a second cohort [PMID:41904680].

Gene-environment interactions, protective environmental factors and exposure-based prevention strategies are not reported in the retrieved evidence.
## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

Evidence types: human = patient genetics/clinical; mouse = model organism; in vitro = cell-free or cell-based. Mouse models discussed here are mostly homozygous knockouts, whereas patients are heterozygous, so extrapolation is a caveat throughout [PMID:19118178][PMID:34311771].

1. **Initiating lesion:** a germline heterozygous SPRED1 loss-of-function variant leads to reduced functional SPRED1 protein in every cell. *Demonstrated (human genetics)*: "We report germline loss-of-function mutations in SPRED1 in a newly identified autosomal dominant human disorder." [PMID:17704776]
2. **Loss of the adaptor:** reduced SPRED1 results in less recruitment of neurofibromin from cytosol to the plasma membrane. *Demonstrated (in vitro)*: "Spred1 recruits the major GTPase activating protein (GAP) neurofibromin from the cytosol to the membrane in order to inactivate the small G protein Ras." [PMID:28831766]. Cell-based work shows "Spred1 binding induces the plasma membrane localization of NF1, which subsequently down-regulates Ras-GTP levels." [PMID:22751498]. That loss of this step occurs in patient cells is *inferred* from these experiments.
3. **Missense variants act on the same step:** the Legius-associated T102R change in the EVH1 domain leads to weaker neurofibromin binding, "by about 3 orders of magnitude without perturbing the protein fold" [PMID:31401120] (*demonstrated, in vitro*). Six of 18 SPR-domain missense mutants lose palmitoylation and plasma membrane localization and form cytoplasmic aggregates [PMID:39510187] (*demonstrated, in vitro*).
4. **Less membrane-proximal GAP action:** loss of neurofibromin targeting results in higher Ras-GTP and downstream Raf–MEK–ERK activity. *Inferred* from steps 2–3 for patient tissue; *demonstrated in mouse* at the ERK level: increased ERK phosphorylation in Spred1-/- hippocampal slices [PMID:19118178].
5. **Branch A – melanocyte/CALM:** the germline hit plus an acquired somatic hit in the remaining allele leads to complete SPRED1 inactivation in a melanocyte clone, which results in a café-au-lait macule. *Demonstrated in one patient lesion (human)*: "Melanocytes from a café-au-lait spot showed, in addition to the germline SPRED1 mutation, an acquired somatic mutation in the wild-type SPRED1 allele" [PMID:17704776]. The downstream pigmentary mechanism (why increased ERK signalling produces hyperpigmentation) is *inferred*, not shown in the retrieved evidence. Axillary/inguinal freckling is *associated* but no mechanism is reported in the retrieved evidence.
6. **Branch B – neuronal/hippocampal:** SPRED1 deficiency leads to ERK hyperactivation, which leads to altered hippocampal synaptic plasticity and reduced learning. *Demonstrated (mouse, Spred1-/-)*; translation to human learning difficulties/ADHD is *inferred*. Cerebellar Purkinje loss in some knock-in lines is a separate, mouse-only branch (6.3).
7. **Branch C – skull:** Spred1 C-terminal knock-in mutations result in cranial malformation in mice [PMID:39510187] (*demonstrated, mouse*); the link to human macrocephaly is *inferred*, with no mechanism in the retrieved evidence.
8. **Branch D – haematopoietic:** loss of the second SPRED1 allele in a haematopoietic cell may lead to leukaemia. *Demonstrated in a single human case*: blasts "showed a SPRED1 loss of heterozygosity" [PMID:24469042]; absolute risk is low ("acute leukaemias are rare complications of the Legius syndrome") [PMID:24469042].

### 6.2 Molecular pathways

**Ras–MAPK/ERK feedback.** SPRED1 is a tyrosine kinase substrate that inhibits growth-factor-mediated MAP kinase activation [UniProt:Q7Z699]; "Like Sprouty, Spred inhibited growth-factor-mediated activation of MAP kinase." [PMID:11493923] Because loss of function releases this brake, Legius syndrome is classified as a RASopathy: "Legius syndrome is not a form of neurofibromatosis, although it is a RASopathy." [PMID:20945555]

**SPRED1–neurofibromin complex (upstream node).** Neurofibromin is "a Spred1-interacting protein that is necessary for Spred1's inhibitory function" [PMID:22751498]. The EVH1 domain binds the noncatalytic GAPex portion of the neurofibromin GRD [PMID:27313208]; binding "is compatible with simultaneous binding of Ras and does not interfere with GAP activity" [PMID:27313208]. The C-terminal Sprouty-related (SPR) domain targets membrane [PMID:28831766]. The authors propose this as "a molecular bridge for understanding the overlapping pathophysiology of NF1 and Legius syndrome" [PMID:22751498], which explains the clinical overlap (NF1 data are a comparator only).

**A point of disagreement on the site of action.** An earlier cell study found that Spred "constitutively associated with Ras but did not prevent activation of Ras or membrane translocation of Raf", instead inhibiting Raf phosphorylation and activation [PMID:11493923]. Later structural and cell work places the main action at neurofibromin recruitment to Ras [PMID:32697994][PMID:22751498]. The retrieved sources do not reconcile these; both may contribute.

**Membrane recruitment.** UniProt lists SPRED1 as a cell-membrane peripheral protein, also in caveola and nucleus, in "cholesterol-rich membrane raft/caveola fractions", and palmitoylated by ZDHHC17/HIP14 [UniProt:Q7Z699]. Domains: EVH1/WH1 6–123, KBD 233–285, SPR 334–442; Legius missense entries include W31C and V44D [UniProt:Q7Z699].

**KIT and VEGFR signalling.** In KIT-mutant melanoma cells, "SPRED1 knockdown caused MAPK activation, increased cell proliferation, and conferred resistance to drugs inhibiting KIT tyrosine kinase activity" [PMID:30385465] (in vitro; tumour context, not Legius germline). In mouse embryos lacking both Spred-1 and Spred-2, "Spred-1/2-deficient cells were extremely sensitive to VEGFR-3 signaling" [PMID:17438136]; the lymphatic phenotype was reported only for double knockout, not Spred-1 alone [PMID:17438136].

### 6.3 Cellular processes

- *Differentiation:* endogenous Spred "regulates differentiation" of neuronal cells and myocytes (dominant-negative and antibody microinjection, in vitro) [PMID:11493923].
- *Proliferation:* Spred-1/2 suppressed lymphatic endothelial proliferation and/or differentiation in an ex vivo colony assay; LYVE-1-positive lymphatic vessels increased in double-knockout embryos [PMID:17438136].
- *Cytoskeleton:* UniProt records attenuation of actin stress fibre formation through inhibition of TESK1-mediated cofilin phosphorylation [UniProt:Q7Z699].
- *Synaptic plasticity:* Spred1-/- slices show "a disequilibrium between long-term potentiation (LTP) and long-term depression in CA1 region" [PMID:19118178].
- *Social behaviour (mouse):* Spred1-/- mice have increased social dominance and reduced adult ultrasonic vocalisations; acute MEK inhibitor PD325901 reversed the dominance and improved nesting [PMID:34311771]. By contrast, in a separate study of instrumental (touchscreen) learning in Spred1-/- mice, acute MEK inhibition with PD325901 did not improve learning [PMID:33624414]; the MEK-responsive and MEK-unresponsive behavioural domains therefore differ (model-organism evidence).
- *Autophagy/proteostasis:* P415A and P415V knock-in mice develop ataxia and Purkinje cell loss; spermidine rescued this in P415A mice [PMID:39510187]. Contrary subgroup: M417Afs*4 mice (diffuse cytoplasmic protein) did not develop ataxia, so aggregation of the C-terminal-bearing mutant protein, not simple loss of function, appears necessary for Purkinje loss [PMID:39510187].

### 6.4 Protein dysfunction (structural studies)

The Spred1 EVH1 domain has seven β-strands and a C-terminal α-helix (NMR, consistent with the crystal structure) [PMID:28831766]; PDB entries 3SYX, 6V65 and 6V6F are listed [UniProt:Q7Z699]. A neurofibromin GRD–SPRED1 EVH1–KRAS complex structure shows how membrane targeting "allows simultaneous interaction with activated KRAS" and gives a rationale for Legius missense mutations and for why SPRED1 binds neurofibromin "but no other RasGAPs" [PMID:32697994]. Oncogenic EGFR(L858R) phosphorylates SPRED1 on serine 105, disrupting the complex [PMID:32697994] (in vitro, a possible acquired route to the same defect, not shown in Legius).

### 6.5 Metabolic, immune, tissue-damage, biochemical and epigenetic aspects

- *Metabolic changes:* not reported in the retrieved evidence.
- *Immune involvement:* no immune mechanism is reported. The only haematological/lymphoid findings are leukaemia in one patient [PMID:24469042] and the mouse lymphatic-vessel phenotype [PMID:17438136]. SPRED1 RNA and protein were "significantly decreased" in the majority of paediatric AMLs at diagnosis versus normal or remission marrow (sporadic leukaemia, not Legius) [PMID:24469042].
- *Tissue damage:* Purkinje cell loss in P415A/P415V mice [PMID:39510187]. In patients, brain MRI shows no focal T2 signal: "89% of individuals with NF1 had focal areas of signal intensity compared to 0% of individuals with Legius syndrome" [PMID:20945555].
- *Biochemical abnormalities:* elevated ERK phosphorylation (mouse) [PMID:19118178]; Ras-GTP regulation [PMID:22751498]; loss of palmitoylation in SPR-domain mutants [PMID:39510187].
- *Epigenetic changes:* not reported in the retrieved evidence.
- *Tumour-related:* in 43 mucosal melanomas "37% of the 43 mucosal melanomas we examined showed evidence of SPRED1 loss of function", and 7/23 SPRED1-loss cases also carried KIT alterations [PMID:30385465]. NF1 biallelic loss (12%) was mutually exclusive with SPRED1 loss, but this "did not reach statistical significance" [PMID:30385465]. In zebrafish spred1 plus tp53 targeting "did not result in melanoma formation within a year postinjection" [PMID:30385465]: SPRED1 loss is a weaker driver. Sporadic mucosal/acral melanomas often have somatic, non-heritable SPRED1 variants [PMID:20945555].

### 6.6 Molecular profiling and advanced technologies

No transcriptomic, proteomic, single-cell or methylation profiling of Legius patient tissue is in the retrieved evidence. Available: targeted somatic sequencing and IHC of mucosal melanomas [PMID:30385465]; SPRED1 RNA/protein in leukaemias [PMID:24469042]; NMR and complex structures [PMID:28831766][PMID:32697994]. Genotype–phenotype: "No clinically relevant genotype-phenotype correlations have been identified." [PMID:20945555]

### 6.7 Upstream vs downstream

Upstream: SPRED1 dosage, EVH1 binding to neurofibromin GAPex, SPR-domain palmitoylation/membrane targeting. Midstream: neurofibromin at the membrane, Ras-GTP level. Downstream: Raf/MEK/ERK output, then tissue-specific consequences (melanocyte clonal expansion; hippocampal plasticity; lymphatic/KIT/VEGFR-3 sensitivity).

### 6.8 Curator suggestions (not from the sources)

| Type | Suggested term |
|---|---|
| GO BP | negative regulation of Ras protein signal transduction (GO:0046580); negative regulation of MAPK cascade (GO:0043409); regulation of ERK1 and ERK2 cascade (GO:0070372); regulation of synaptic plasticity (GO:0048167); lymph vessel development (GO:0001945); protein palmitoylation (GO:0018345) |
| CL | melanocyte (CL:0000148); neuron (CL:0000540); Purkinje cell (CL:0000121); hematopoietic stem cell (CL:0000037); lymphatic endothelial cell (CL:0002138) |
## 7. Anatomical Structures Affected

### 7.1 Organ and system level

**Skin (primary).** Café-au-lait macules are the defining sign: "Almost invariably, individuals with Legius syndrome present with café au lait macules." [PMID:20945555] HPO annotations give café-au-lait spot in 62/62, freckling 14/43, axillary freckling 10/18 and inguinal freckling 9/18 patients; neurofibroma is annotated at 0/18 [HPO:annotations-OMIM-611431]. Multiple lipomas (subcutaneous) were reported in 11/40 [HPO:annotations-OMIM-611431]; GeneReviews notes 32% in the initial series but "in subsequent series, lipomas were not frequently reported" [PMID:20945555].

**Brain/CNS.** Learning difficulties (14 of 25 in one series), ADHD and speech/language delay are reported [PMID:20945555]; ADHD is 2/40 in the HPO record [HPO:annotations-OMIM-611431]. Brain MRI lacks the focal T2 signal intensity seen in NF1 (0% of Legius vs 89% of NF1) [PMID:20945555]. In Spred1-/- mice the hippocampal CA1 region shows plasticity defects [PMID:19118178]; in some knock-in mice the cerebellum (Purkinje cells) degenerates [PMID:39510187]. Seizures are reported in seven individuals, from limited data [PMID:20945555].

**Head/skull.** Macrocephaly is variable: head circumference ≥97th centile in about 40% in one cohort but above the 95th centile in only 1 of 18 in another [PMID:20945555]; HPO gives 7/49 [HPO:annotations-OMIM-611431]. Knock-in mice show cranial malformations [PMID:39510187].

**Other systems (limited, mostly case-level).** Pectus/sternal abnormalities in 7 of 30; postaxial polydactyly in four; scoliosis in six; pulmonic valve stenosis in four; hearing loss in four; vascular anomalies in a few, with incomplete descriptions [PMID:20945555]. Lymphatic vasculature is affected in double Spred-1/Spred-2 knockout mouse embryos only [PMID:17438136]. Haematopoietic system: one Legius patient with leukaemia [PMID:24469042].

### 7.2 Tissue and cell level (CL terms are curator suggestions)

- Melanocytes (CL:0000148): somatic second hit demonstrated in a CALM [PMID:17704776].
- Neurons (CL:0000540), including hippocampal CA1 neurons and Purkinje cells (CL:0000121): mouse data [PMID:19118178][PMID:39510187]. Endogenous Spred regulates neuronal differentiation in vitro [PMID:11493923].
- Haematopoietic cells/leukaemic blasts (CL:0000037 for progenitor): LOH in one patient's blasts [PMID:24469042].
- Lymphatic endothelial cells (CL:0002138): mouse double knockout [PMID:17438136].
- Not reported in the retrieved evidence: fibroblast, bone/cartilage or cardiac cell-level mechanisms.

### 7.3 Subcellular level (GO CC terms are curator suggestions)

UniProt places SPRED1 at the cell membrane as a peripheral membrane protein, plus membrane caveola and nucleus, and in cholesterol-rich raft/caveola fractions [UniProt:Q7Z699]. Suggested: plasma membrane (GO:0005886), caveola (GO:0005901), membrane raft (GO:0045121), cytoplasm (GO:0005737), nucleus (GO:0005634). Functionally, neurofibromin is recruited "from the cytosol to the membrane" [PMID:28831766], and palmitoylation-defective mutants lose membrane localization and form "cytoplasmic granular aggregates" [PMID:39510187].

### 7.4 Localization (UBERON suggestions, not from sources)

The HPO annotations support axillary and inguinal freckling [HPO:annotations-OMIM-611431] ; beyond the diagnostic criterion of ≥5 CALM "bilaterally" [PMID:20945555], no body-site distribution of CALMs is reported. Suggested terms: skin of body (UBERON:0002097), axilla (UBERON:0009472), brain (UBERON:0000955), hippocampus (UBERON:0002421), cerebellum (UBERON:0002037), skull (UBERON:0003129), bone marrow (UBERON:0002371), lymphatic vessel (UBERON:0001473). Specific site frequencies for CALM (e.g. trunk) are not reported in the retrieved evidence.

### 7.5 Lateralization and mosaicism

The diagnostic criterion is bilateral (≥5 CALM bilaterally) [PMID:20945555]. Segmental CALM from somatic mosaicism "has been observed in two individuals but is very rare" [PMID:20945555]. A child of a person with postzygotic mosaic SPRED1 variant has up to a 50% chance of inheriting it [PMID:20945555]. No left–right predominance is reported in the retrieved evidence.
## 8. Temporal Development

**Onset.** CALMs are the presenting sign. They are present almost invariably [PMID:20945555], and the HPO record annotates them at 62/62 patients [HPO:annotations-OMIM-611431]. Onset is in infancy or early childhood: the number of CALM increases with age in infants, as in NF1, and some very young children may not yet have developed them [PMID:20945555]. The one child reported without CALM was possibly too young to show them [PMID:20945555]. Freckling appears later: in NF1 (the comparator, not Legius data) the youngest patients exhibiting freckles are 2-3 years old [PMID:34928431]. For Legius syndrome "the age of penetrance of these pigmentary features is not established" [PMID:20945555]. Ages of onset for macrocephaly, lipomas, pectus anomalies and ADHD are not reported in the retrieved evidence. Lipomas were reported mainly in adults in the initial series (all but one adult) [PMID:20945555]. Learning difficulties and speech delay are described in children [PMID:21089071]. Epilepsy began in childhood in two case-series probands, and one proband's mother had now-resolved childhood epilepsy [PMID:38268057].

**Onset pattern and progression.** No formal staging system was retrieved. Pigmentation can regress: "in older individuals the café au lait macules may have faded away" [PMID:20945555], and some adolescents or young adults show only two or three, so the syndrome may be underdiagnosed [PMID:20945555]. Review authors state that LGSS "has a different natural history" from NF1 [PMID:34012067]. No individual with LGSS has developed Lisch nodules, neurofibromas or other NF1 complications [PMID:34012067], in contrast with NF1, where diagnostic signs such as Lisch nodules (around 3-5 years) and choroidal anomalies (detectable from about 2 years) appear progressively [PMID:34928431]. Whether Legius features worsen over time was not formally studied in the retrieved evidence. Cross-sectional IQ data show no global deficit [PMID:21495177].

**Disease course and remission.** The course is chronic and lifelong, as expected for a germline autosomal dominant condition [PMID:20945555]. Reports describe a milder phenotype than NF1 [PMID:21089071], without the tumour manifestations of NF1 [PMID:20945555]. Epilepsy, when present, has a generally good prognosis, with self-limited or pharmacoresponsive courses [PMID:38268057]. Hearing loss frequency is unknown [PMID:20945555]. Long-term longitudinal follow-up data are not reported in the retrieved evidence.

**Critical periods.**
- *Early childhood (diagnostic window).* "Distinguishing Legius syndrome from NF1 is sometimes impossible on the basis of clinical features alone in a young child" [PMID:20945555]. In young children with sporadic multiple CALMs and no other NF1 features, the two cannot be differentiated clinically, and molecular analysis is usually needed [PMID:32147744]. The 1988 criteria cannot separate them in this setting [PMID:34928431]. In NF1, about 46% of patients diagnosed later do not meet NIH criteria by age 1 year [PMID:34928431]. Legius-specific age thresholds are not reported. One NF-clinic series suggests the likelihood of a SPRED1 mutation rises with age if multiple nonpigmentary NF1 findings are absent [PMID:20179001].
- *Developmental and school age.* GeneReviews advises monitoring "developmental progress, educational needs, and behavioral assessment at each visit" [PMID:20945555], with individualized education plans and therapies as needed [PMID:20945555].
- *Adulthood.* Surveillance for pigmentary lesions, lipomas, scoliosis and new-onset seizures continues at each visit [PMID:20945555].
## 9. Inheritance and Population

### Epidemiology

Population prevalence has not been measured directly. GeneReviews gives an estimate: "The prevalence of Legius syndrome is estimated at 1:46,000-1:75,000" [PMID:20945555]. GeneReviews explains that this estimate is derived from the fraction of children with a SPRED1 variant in neurofibromatosis clinic cohorts, so it is an indirect, clinic-based figure. Incidence, birth prevalence and carrier frequency are not reported in the retrieved evidence. GeneReviews also warns that the syndrome "may be underdiagnosed" [PMID:20945555]. In a single-centre retrospective cohort of 118 genotype-confirmed paediatric RASopathy patients, Legius syndrome was the third most common clinical diagnosis after Noonan and NF-Noonan syndrome. The abstract gives no Legius-specific count [PMID:42261585].

### SPRED1 yield in NF1-like and café-au-lait cohorts

| Study | Population (as reported) | n | SPRED1 yield |
|---|---|---|---|
| Messiaen 2009 [PMID:19920235] | Probands with familial CALM, no other NF1 features | 94 | 18 (19%; 95% CI 12%-29%); 69 (73%) had NF1 mutation |
| Messiaen 2009 [PMID:19920235] | Anonymous NF1-suspected samples | 1318 | 43 probands with 34 different mutations; 34 probands with 27 pathogenic mutations; 1.9% (95% CI 1.2%-2.9%) of those with clinical NIH-criteria NF1 |
| Evans 2016 [PMID:27322474] | Age 0-20 with ≥6 CAL, no non-pigmentary criterion | 71 | 6 (8.5%); 47 (66.2%) NF1, 18 (25.3%) no variant |
| Evans 2016 [PMID:27322474] | Classical NF1 criteria, no NF1 variant | 13 | 0 |
| Spurlock 2009 [PMID:19443465] | Mild NF1 phenotype | 85 | 6 (about 7%) |
| Pasmant 2009 [PMID:19366998] | NF1 clinical diagnosis, no NF1 mutation (French) | 61 | 0.5% of NF1 patients overall; 5% of those with NF1-like phenotype |
| Giugliano 2019 [PMID:31370276] | Mostly paediatric: 150 NF1, 95 pigmentary-only, 36 other | 281 | 2.8% SPRED1 (NF1 73.3%) |
| Bianchessi 2020 [PMID:32575496] | Italian, suspected NF1; NIH-criteria subgroup | 250; 171 | 1 of 171 (0.58%) meeting NF1 criteria |
| Muram-Zborovski 2010 [PMID:20179001] | NIH-criteria NF1, Utah clinic | 151 | 2 (1.3%) |
| Brems 2013 review [PMID:24334617] | Individuals with multiple CALM | not stated | "about 1-4%" |

Yield depends strongly on how the cohort was selected. It is highest in children with pigmentary-only presentations and lowest in cohorts that required full NIH NF1 criteria. Pasmant's 0.5% was in NF1 patients overall, against 5% in the NF1-like subset [PMID:19366998]. Messiaen found 19% among familial-CALM probands but 1.9% among NIH-criteria NF1 [PMID:19920235]. Evans 2016 found 8.5% in children with ≥6 CAL and no other criterion [PMID:27322474], which GeneReviews restates as about 8% [PMID:20945555]. Giugliano's abstract gives a 69.5% molecular diagnosis rate in pigmentary-only cases but no SPRED1 share for that subgroup [PMID:31370276]. The Evans 2016 cohort found no SPRED1 variants in 13 individuals with classical NF1 criteria, consistent with SPRED1 being rare when full criteria are met [PMID:27322474]. Bianchessi cite other studies with yields from 1.9% upward in NF1-criteria cohorts [PMID:32575496]. The population of Giugliano and Evans is not specified on the cards.

### Inheritance pattern

"Legius syndrome is inherited in an autosomal dominant manner." [PMID:20945555] Each child of an affected individual with a germline variant has a 50% chance of inheriting it [PMID:20945555]. HPO annotates autosomal dominant inheritance for OMIM:611431 (HP:0000006, from the record) [HPO:annotations-OMIM-611431]. At the cellular level, the 2007 study found complete SPRED1 inactivation in a café-au-lait spot: a germline mutation plus a somatic mutation in the wild-type allele [PMID:17704776]. This was shown in melanocytes from a café-au-lait spot, so the evidence comes from a single human sample. The variant spectrum in LOVD (as of 2012) was 29 missense, 28 frameshift, 19 nonsense, eight copy-number changes, two splicing, one silent, one in-frame deletion and one initiation-codon change [PMID:22753041]. GeneReviews reports that sequence analysis detects 89% of pathogenic variants and deletion/duplication analysis 10% [PMID:20945555]. No clinically relevant genotype-phenotype correlation has been identified [PMID:20945555].

### De novo rate, mosaicism and recurrence

The proportion of de novo cases "is unknown" [PMID:20945555]. The only reported figure is that six of 23 probands with SPRED1 variants in Messiaen's clinical cohort were reported as de novo, as cited by GeneReviews [PMID:20945555]. For a proband whose variant is not found in either parent's leukocyte DNA, GeneReviews estimates sib recurrence risk at 1%, "because of the possibility of parental gonadal mosaicism" [PMID:20945555]. It also asks that reduced penetrance in a heterozygous parent be considered when the parents are untested [PMID:20945555]. Somatic mosaicism is supported mainly by GeneReviews, which notes segmental café-au-lait macules from somatic mosaicism (see next sentence) [PMID:20945555]. A case report is titled as describing a mosaic SPRED1 deletion in a patient with clinically suspected mosaic neurofibromatosis [PMID:27423141]; only the title was retrievable, so its details (tissue, variant allele fraction, phenotype) cannot be verified and it is treated here as weak, unconfirmed support. Segmental café-au-lait macules from somatic mosaicism are noted in two individuals and called very rare. A child of a person with postzygotic mosaicism has up to a 50% risk [PMID:20945555]. Sporadic mucosal and acral melanomas frequently contain a somatic SPRED1 variant. This is not heritable predisposition [PMID:20945555].

### Penetrance and expressivity

Penetrance is not quantified. Nearly all reported individuals show café-au-lait macules: GeneReviews counts only three adults and one child with a presumed SPRED1 variant who lacked them, and says the age of penetrance of pigmentary features is not established [PMID:20945555]. Denayer found more than 5 CALM in all individuals except two adults from one family who had none (30 individuals, 14 families) [PMID:21089071]. Café-au-lait macules may be absent in very young children and fade in older people [PMID:20945555]. Expressivity is variable and generally milder than NF1. In Messiaen's cohort, 48% of SPRED1-positive individuals met NIH NF1 criteria, yet none of 42 had cutaneous or plexiform neurofibromas, typical NF1 osseous lesions or symptomatic optic pathway gliomas [PMID:19920235]. Learning difficulties were reported in 14 of 25 (56%) in Denayer's series [PMID:21089071], but in 18.3% (26 of 142) when pooled with the literature [PMID:21089071]. Spurlock's probands showed no learning or developmental problems [PMID:20945555]. Reports differ on macrocephaly: about 40% in Brems 2007 against one of 18 in Pasmant 2009 [PMID:20945555].

### Not reported in the retrieved evidence

Anticipation, founder effects, consanguinity, population carrier frequency and sex ratio are not reported in the retrieved evidence. Geographic distribution can be inferred only from cohort locations: French families [PMID:19366998], Italian patients [PMID:32575496] and a Utah clinic [PMID:20179001]. Cohorts elsewhere are not described in the retrieved evidence. Age data are limited to cohort designs (Evans 0-20 years [PMID:27322474]) and the statement that the likelihood of a SPRED1 mutation among NF1-criteria patients "increases with age if multiple, nonpigmentary NF1 findings are absent" [PMID:20179001]. Muram-Zborovski also found a common SPRED1 haplotype allele in 17.9% of their NF1 clinic cohort, compared with 12.5% in an unselected population. This is a haplotype observation, not a carrier frequency [PMID:20179001].
## 10. Diagnostics

### Clinical tests, imaging and pathology

Legius syndrome is diagnosed clinically and molecularly. Laboratory biomarkers, electrophysiology and biopsy/pathology are not reported in the retrieved evidence and are not applicable to diagnosis. The main non-genetic tests are examinations that look for NF1 features. GeneReviews says the disorder "Lacks the nonpigmentary clinical diagnostic manifestations of neurofibromatosis type 1 (NF1)" such as Lisch nodules, neurofibromas, optic pathway glioma, sphenoid wing dysplasia and long bone dysplasia. Lisch nodules were reported in two individuals from one family but not in the vast majority [PMID:20945555]. A Utah clinic cohort suggested that people with Legius syndrome may have "increased pigment deposits in the iris", which could be mistaken for Lisch nodules [PMID:20179001]. The 2021 NF1 criteria added two or more choroidal abnormalities (OCT/near-infrared imaging), partly for the ability to "differentiate NF1 from LGSS" [PMID:34012067]. In NF1 children these can be detected from about 2 years, earlier than Lisch nodules [PMID:34928431]. Their use in Legius syndrome itself is not reported in the retrieved evidence.

Brain MRI is not a criterion; adding FASI to the NF1 criteria had "no consensus" [PMID:34012067]. GeneReviews cites a 2025 comparison (NF1 n=130, Legius n=16): "89% of individuals with NF1 had focal areas of signal intensity compared to 0% of individuals with Legius syndrome" [PMID:20945555]. This is human imaging evidence and only an indirect diagnostic pointer.

### Genetic testing approach

GeneReviews lists single-gene sequence analysis of SPRED1 (missense, nonsense, splice-site and small indels). If it finds nothing, the next step is deletion/duplication analysis (quantitative PCR, long-range PCR, MLPA or gene-targeted microarray). It also lists multigene panels, and exome or genome sequencing, which may detect deletions/duplications but with "sensitivity can be lower than gene-targeted deletion/duplication analysis" [PMID:20945555]. A review of NF1-like syndromes calls exome and genome sequencing "a cost-effective approach for molecular diagnosis" [PMID:27666661]. By method (GeneReviews Table 1, HGMD-derived), sequence analysis identifies 89% of pathogenic variants and deletion/duplication analysis 10%. About 1%–2% may be deep intronic variants that sequencing misses, "however, this has not been reported" [PMID:20945555]. The 2012 LOVD database held 89 variants in 146 unrelated probands (29 missense, 28 frameshift, 19 nonsense, eight copy-number changes). Of these, 63 were definitely or most likely pathogenic and 17 missense variants were unclassified [PMID:22753041]. A SPRED1 VUS "does not establish or rule out the diagnosis" [PMID:20945555]. No clinically relevant genotype–phenotype correlations are identified [PMID:20945555].

**Testing order and yield (human cohorts).** NF1 RNA analysis found a presumed causative NF1 variant in 166/171 familial and 182/190 sporadic cases. Of 71 individuals aged 0–20 with ≥6 café-au-lait macules (CAL) and no non-pigmentary criterion, 47 (66.2%) had an NF1 variant, 6 (8.5%) a SPRED1 variant and 18 (25.3%) neither. After negative NF1 RNA analysis, the chance of constitutional NF1 fell "from 2/3 to 1/9" [PMID:27322474]. Among 94 probands with familial CALM and no other NF1 features, 73% had an NF1 and 19% a SPRED1 variant; 1.9% of anonymous NIH-criteria NF1 diagnoses had Legius syndrome [PMID:19920235]. Other cohorts found SPRED1 in 2 of 151 NIH-criteria patients (1.3%) [PMID:20179001] and 1 of 171 (0.58%) [PMID:32575496]. A French study found 0.5% in NF1 patients and 5% in those with an NF1-like phenotype [PMID:19366998]. A 281-patient mostly paediatric cohort reported SPRED1 mutated in 2.8% [PMID:31370276]. A Chinese-cohort-based review proposed NF1 first for CALM-only patients, and SPRED1 plus NF1 with skin-fold freckling and family history [PMID:27666661].

**Mosaicism and VAF.** The consensus criteria require a variant allele fraction of 50% in normal tissue such as white blood cells. A mosaic Legius route needs a fraction "significantly less than 50%" plus six or more CALM, or an identical SPRED1 variant in two independent affected tissues, or segmental CALM with an affected child; "mosaic LGSS is very rare" [PMID:34012067]. GeneReviews counts segmental CALM from SPRED1 mosaicism in two individuals, and notes parental leukocyte testing can miss mosaicism [PMID:20945555]. In sporadic multiple CALM, melanocyte-only NF1 or SPRED1 mosaicism may explain negative blood tests [PMID:34928431].

**Not applicable or not reported.** Karyotype, FISH, mtDNA and repeat-expansion testing are not applicable; the retrieved evidence reports no such mechanism. RNA analysis is described only for NF1 [PMID:27322474]. Omics diagnostics are not reported in the retrieved evidence.

### Diagnostic criteria

**2021 international consensus (Delphi)** [PMID:34012067]. For an individual without an affected parent, both are required:
- six or more CALM, "bilaterally distributed and no other NF1-related diagnostic criteria except for axillary or inguinal freckling" [PMID:34012067];
- "A heterozygous pathogenic variant in SPRED1 with a variant allele fraction of 50% in apparently normal tissue such as white blood cells" [PMID:34012067].

A child of a parent meeting these needs only one criterion. "The presence of fewer than six café-au-lait spots does not exclude Legius syndrome." The genetic criterion was added to NF1 criteria "without implying that genetic testing is required or recommended for diagnosis" [PMID:34012067].

GeneReviews differs: "The diagnostic criteria for Legius syndrome are met if at least two of the following criteria are present:" five or more bilateral CALM without other NF1 criteria except freckling; a SPRED1 variant "in 100% of cells from unaffected tissue"; or an affected parent [PMID:20945555]. It adds that the diagnosis "cannot be established clinically with certainty without identification of a" SPRED1 pathogenic variant [PMID:20945555]. The performance of the new Legius criteria is not reported; the consensus paper itself calls for studies of their "diagnostic properties" [PMID:34012067].

### Differential diagnosis

| Condition | Distinguishing features | Source |
|---|---|---|
| NF1 | Neurofibromas, optic glioma, Lisch/choroidal abnormalities, bowing, sphenoid dysplasia. About half of Legius patients meet NIH criteria (20/42, 48%); none of 42 had neurofibromas, typical osseous lesions or symptomatic optic glioma | [PMID:20945555] [PMID:19920235] |
| CMMRD (AR; MLH1/MSH2/MSH6/PMS2) | Childhood malignancies, pilomatricomas; NF1-like signs precede tumours, so "a legitimate differential diagnosis" if NF1/SPRED1 testing is negative | [PMID:20945555] [PMID:30415209] |
| Noonan syndrome with multiple lentigines | Lentigines, hypertrophic cardiomyopathy; PTPN11 in 85%; molecular diagnosis "relatively reliable". Noonan-like features reported in some Legius series (14%, 40%), absent in another. Before molecular diagnosis in the 14-family Denayer cohort, "In 7 patients the diagnosis of Noonan syndrome was considered previously and in 20 patients the diagnosis of NF1 was suspected." [PMID:21089071] | [PMID:20945555] [PMID:27666661] |
| Familial CALM / familial progressive hyperpigmentation | Hard to separate from NF1 early by skin alone | [PMID:27666661] |
| McCune-Albright (GNAS) | Fibrous dysplasia, precocious puberty, irregular-bordered hyperpigmentation | [PMID:20945555] |
| Others | Bloom, Fanconi anemia, Costello, CFC, Bannayan-Riley-Ruvalcaba, tuberous sclerosis; piebaldism may give CALM | [PMID:20945555] [PMID:27666661] |

### Age-related diagnostic issues

"Distinguishing Legius syndrome from NF1 is sometimes impossible on the basis of clinical features alone in a young child", because neurofibromas and Lisch nodules usually arise later; re-evaluation after adolescence or molecular testing may be needed [PMID:20945555]. About 8% of children with six or more CALM and no other NF1 feature have Legius syndrome [PMID:20945555]. In the consensus paper's subset of 1,098 individuals under seven, the NIH criteria had sensitivity 58.2% and specificity 88.6% for an NF1 or SPRED1 variant [PMID:34012067]. About 46% of patients later diagnosed with NF1 do not meet NIH criteria by age 1, and none of 50 children with fewer than six CALM aged 29 months or older were diagnosed with NF1 [PMID:34928431]. In a 75-child paediatric cohort, 56 met the revised and 44 the NIH criteria at first suspicion, and nonpigmentary NF1 features appeared later in 9 of 31 pigmentary-only children [PMID:35713653]. In that same cohort of children with suspected NF1, "In 1 patient a heterozygous variant of uncertain significance was identified in SPRED1." [PMID:35713653] Only one of the 75 had a SPRED1 variant, and it was a VUS, so it cannot on its own establish Legius syndrome, which fits the GeneReviews statement that a VUS does not establish or rule out the diagnosis [PMID:20945555]; the card gives no follow-up classification for this variant. Conversely, SPRED1 likelihood rises with age if nonpigmentary findings stay absent [PMID:20179001]. The age of penetrance of pigmentary features "is not established" [PMID:20945555].

### Screening and cascade testing

Inheritance is autosomal dominant, with a 50% risk to each child of an affected individual; examining parents may help diagnosis [PMID:20945555]. About 65% of patients have a family history [PMID:34928431]. Once the variant is known in an affected relative, prenatal and preimplantation testing are possible, and sib recurrence risk is about 1% if neither parent carries it, from gonadal mosaicism [PMID:20945555]. Formal cascade-testing protocols are not described in the retrieved evidence (GeneReviews only refers to a separate section). Newborn or population screening is not reported in the retrieved evidence and is not applicable.
## 11. Outcome/Prognosis

**Survival and mortality.** Life expectancy, standardised mortality and cause-of-death data for Legius syndrome are not reported in the retrieved evidence. The nearest statement is indirect: Legius syndrome "is not characterized by an increased risk of tumours" (human clinical review) [PMID:32147744], and no individuals with Legius syndrome (LGSS) "have developed Lisch nodules, neurofibromas, or other complications of NF1" (consensus review) [PMID:34012067]. These are statements about NF1-type complications, not survival data.

**Morbidity and disability.** The disease is mostly mild, and the features that cause disability are neurobehavioural. The core phenotype is "multiple café au lait macules without neurofibromas or other tumor manifestations of neurofibromatosis type 1 (NF1)", with learning disabilities, ADHD and developmental delay as additional features [PMID:20945555]. In 42 SPRED1-positive individuals from a clinical cohort, none (0%; 95% CI 0%-7%) had "discrete cutaneous or plexiform neurofibromas, typical NF1 osseous lesions, or symptomatic optic pathway gliomas" (human cohort) [PMID:19920235]. Quality-of-life instruments and disability scores are not reported in the retrieved evidence.

**Cognition and behaviour (human).** Reported frequencies vary between series. GeneReviews cites learning difficulties in 14 of 25 individuals, ADHD in 3, motor delay in 5 and speech delay in 5 (Denayer 2011a), but notes that one 12-person series found "no learning or developmental problems were noted in the probands" [PMID:20945555]. In a preliminary cross-sectional study of 15 Legius patients and 7 unaffected relatives, mean full-scale IQ was 101.57, which "does not differ from the control group" [PMID:21495177]. In the 8 affected versus 6 unaffected children aged 6-16, FSIQ was 95.25 versus 113.33, "but this difference was not significant (p=0.069, Mann-Withney test)" [PMID:21495177]. GeneReviews reports lower performance IQ in affected children with no full-scale difference [PMID:20945555]. Parent-rated behaviour checklists showed no significant difference on any syndrome scale [PMID:21495177]. The authors conclude the cognitive phenotype is milder than in NF1 and other RAS-MAPK syndromes (a preliminary conclusion; NF1 comparator children n=103) [PMID:21495177]. GeneReviews agrees that cognitive issues "are likely milder than those observed in NF1" [PMID:20945555].

**Epilepsy.** Seizures are described in seven individuals and "appear to be more common" than in the general population "but this is based on limited data" [PMID:20945555]. A two-proband case series with literature review gives a reported epilepsy incidence of 3.3%-5% against about 0.5%-1% in the general population, and concludes that "the epilepsy prognosis appears to be generally good, with patients having either self-limited or pharmacoresponsive courses" [PMID:38268057]. Both probands had childhood-onset focal seizures with normal brain MRI, and one proband's mother had now-resolved childhood epilepsy [PMID:38268057]. This is a small-series view; no long-term cohort is retrieved.

**Lipomas and other complications.** Subcutaneous lipomas were reported in 32% of the initial series (all but one adult), but "in subsequent series, lipomas were not frequently reported" [PMID:20945555]. Hearing loss (four individuals), pulmonic valve stenosis (four) and scoliosis (six) are single-series observations [PMID:20945555]. Brain MRI showed focal T2 signal in 0% of Legius versus 89% of NF1 patients (n=16 vs 130) [PMID:20945555].

**Malignancy: how the evidence weighs up.** The evidence has three tiers, and they do not agree.

1. *Case reports and small tumour series (human).* A French family study noted that one patient with p.Arg16Stop "developed a monoblastic acute leukaemia" [PMID:19366998]. Screening of 230 paediatric lymphoblastic and acute myeloblastic leukaemias found a loss-of-function frameshift SPRED1 variant in one patient with Legius syndrome, whose blasts showed SPRED1 loss of heterozygosity; the authors state that "acute leukaemias are rare complications of the Legius syndrome" [PMID:24469042]. GeneReviews records that one group suggested increased leukaemia risk, and lists single reports of other tumours (Wilms tumour, NSCLC, tenosynovial giant cell tumour, desmoid, vestibular schwannoma) [PMID:20945555].
2. *Population biobank data (human, genomic ascertainment).* In UK Biobank, SPRED1 heterozygotes had higher cancer prevalence (OR 3.8, 95% CI 2.48-8.64; P=1.2e-3) [PMID:41904680]. This was not replicated in Geisinger MyCode, where only four SPRED1 heterozygotes existed, and the elevation began "in the 50s" [PMID:41904680]. The authors conclude "There may be an increased cancer risk for adult SPRED1 heterozygotes" and that this "complements the case reports about increased leukemia risk in Legius syndrome", while flagging need for replication [PMID:41904680]. These heterozygotes were ascertained by sequencing, not by clinical Legius diagnosis, and the retrieved abstract does not specify tumour types. The same study found no increased risk in Noonan, CBL or CFC heterozygotes [PMID:41904680].
3. *Expert review.* A review cited in GeneReviews "concluded that tumor surveillance was not recommended" [PMID:20945555], and Denayer 2020 states Legius syndrome is not characterised by increased tumour risk [PMID:32147744].

Taken together: the tumour burden is far below NF1, leukaemia reports are rare, and a single-biobank signal of adult cancer excess is unreplicated. Whether the cancer risk is clinically meaningful remains unresolved.

**Somatic SPRED1 in leukaemia and melanoma (not germline Legius data).** In a cohort of 307 uniformly treated paediatric B-cell precursor ALL cases, somatic SPRED1 deletions were associated with decreased 10-year event-free survival and, with IKZF1, "poor overall survival" in univariate analysis; IKZF1 abnormalities were the independent multivariate risk factor, and SPRED1 is not stated as independent [PMID:23823658]. SPRED1 expression was significantly decreased in the majority of AMLs at diagnosis versus remission marrow [PMID:24469042]. In melanoma, SPRED1 inactivation conferred resistance to BRAFV600E inhibition in human cell lines and zebrafish (in vitro/model organism), and biallelic deletion was seen in one patient with acquired resistance [PMID:33306107]. These describe somatic tumour biology and prognostic markers in sporadic cancers; they do not give prognosis for germline heterozygotes.

**Recovery potential.** Not reported for patients. In Spred1-/- mice (a homozygous model; patients are heterozygous), acute MEK inhibition "did not improve their instrumental learning", and the authors concluded the model has "severe cognitive impairments that cannot be reversed in adulthood" [PMID:33624414]. Cutaneous: CALM may fade in older individuals and may be absent in young children [PMID:20945555].

**Prognostic factors and biomarkers.** "No clinically relevant genotype-phenotype correlations have been identified" [PMID:20945555]. Penetrance age for pigmentary features is not established [PMID:20945555]. No validated prognostic biomarker for germline Legius syndrome is in the retrieved evidence.
## 12. Treatment

**Overall position.** There is no disease-specific therapy for Legius syndrome in the retrieved evidence. GeneReviews states "No clinical practice guidelines for Legius syndrome have been published", and its management recommendations rest on the authors' personal experience (expert review) [PMID:20945555]. The GeneReviews abstract lists no MEK inhibitor, statin or other disease-modifying drug [PMID:20945555]. No Legius-specific registered clinical trial appears in the retrieved evidence.

**Management of manifestations (GeneReviews, expert opinion).** Per the review, treatment of manifestations includes:

| Manifestation | Recommended approach [PMID:20945555] |
|---|---|
| ADHD | "Consideration of behavioral modification and/or pharmacologic therapy for those with ADHD" [PMID:20945555] |
| Learning disorders | "individualized education plans for those with learning disorders" [PMID:20945555] |
| Developmental delay | physical, speech and occupational therapy |
| Lipomas | "referral to dermatologist as needed for lipoma management" [PMID:20945555] |
| Seizures | standard treatment per an experienced neurologist |

**Pharmacotherapy and pharmacogenomics.** No Legius-specific pharmacotherapy or pharmacogenomic data are reported. For epilepsy, "Many ASMs may be effective; none has been demonstrated effective specifically for this disorder." [PMID:20945555] A case series with literature review describes epilepsy courses as "either self-limited or pharmacoresponsive" [PMID:38268057], which supports conventional antiseizure treatment but is not a drug trial. For ADHD, the specific agents are not named in the retrieved evidence.

**Advanced therapeutics (gene, cell, RNA, targeted, immuno).** None has been tested in humans with Legius syndrome in the retrieved evidence. The preclinical data below come from mouse models and are comparators only.

*Spred1 mouse (model organism; homozygous knockout, whereas patients are heterozygous).* Spred1-/- mice show "decreased learning and memory performance in the Morris water maze and visual-discrimination T-maze" with defects in hippocampal CA1 plasticity and increased ERK phosphorylation, attributed to Ras/ERK hyperactivation [PMID:19118178]. The MEK inhibitor PD325901 gave **discordant results** in two studies from the same group:
- Social phenotype (contrary to the cognitive result): "Acute MEK inhibitor treatment in adulthood with PD325901 reversed the enhanced social dominance in Spred1-/- mice to normal levels, and improved nesting behavior in adult Spred1-/- mice." [PMID:34311771] Dosing was acute only, and the authors note the model is homozygous [PMID:34311771].
- Cognitive phenotype: 9 of 20 Spred1-/- mice failed touchscreen pretraining, and "MEK inhibition did not improve their instrumental learning" [PMID:33624414]. The authors conclude the impairments "cannot be reversed in adulthood" [PMID:33624414].

So acute adult MEK inhibition rescued social behaviour but not instrumental learning in this model. Whether chronic or earlier dosing would differ is not reported in the retrieved evidence.

*Nf1+/- mouse (comparator, not Spred1).* Lovastatin "decreased the enhanced brain p21Ras-MAPK activity of the nf1+/- mice, rescued their LTP deficits, and reversed their spatial learning and attention impairments" [PMID:16271875]. This is an NF1 model finding. No lovastatin or statin data in Spred1 models or Legius patients are in the retrieved evidence, and it must not be read as evidence for statin efficacy in Legius syndrome.

*Somatic SPRED1 loss and targeted therapy (a caution, not a treatment).* In melanoma cell lines and zebrafish, SPRED1 inactivation conferred resistance to BRAFV600E inhibition by reactivating MAPK activity, and biallelic SPRED1 deletion was seen in one patient with acquired resistance to MAPK-targeted therapy [PMID:33306107]. This concerns sporadic tumours, not Legius management; it does suggest that SPRED1 status could matter for MAPK-pathway drugs, but no such implication is tested in germline carriers.

**Surgical.** Lipoma excision is implied by the GeneReviews recommendation of dermatology referral for lipoma management [PMID:20945555]; outcomes and recurrence are not reported in the retrieved evidence. Lipomas were reported in 32% of the initial series but "not frequently reported" in later ones [PMID:20945555].

**Supportive and rehabilitative.** Surveillance of "developmental progress, educational needs, and behavioral assessment at each visit" supports early referral for educational, speech, occupational and physical therapy and behavioural intervention [PMID:20945555]. Cognition is described as likely milder than in NF1 [PMID:20945555], and mean FSIQ was 101.57 in one 15-patient study [PMID:21495177], so many patients may need only modest supports; this is an inference. Hearing evaluation is advised as needed [PMID:20945555].

**Treatment outcomes.** No treatment outcome data in Legius patients are reported in the retrieved evidence, other than the favourable but uncontrolled course of epilepsy in a two-proband series [PMID:38268057].

**Treatment algorithm (synthesised from the GeneReviews recommendations; expert opinion).**
1. Confirm the diagnosis (SPRED1 testing; see Section 13).
2. At each visit, review development, schooling, behaviour, pigmentary lesions, lipomas, scoliosis and new-onset seizures [PMID:20945555].
3. Treat each problem as in the table above, using standard care.
4. No tumour surveillance is recommended [PMID:20945555], although a biobank study suggests possible excess adult cancer risk that needs replication [PMID:41904680].
5. Consider disease-modifying drugs only in a research setting; none is established.

**Curator-suggested NCIT intervention terms (not from the sources; verify IDs before use).** Suggested labels: behavioural therapy; special education/individualized education programme; speech therapy; occupational therapy; physical therapy; antiseizure drug therapy; surgical excision (lipoma); central nervous system stimulant therapy (ADHD). For preclinical comparators: MEK inhibitor (PD325901) and lovastatin (HMG-CoA reductase inhibitor). I have not supplied numeric NCIT codes because I am not confident of them.
## 13. Prevention

**Primary prevention.** None is possible. Legius syndrome "is inherited in an autosomal dominant manner" and the cause is a heterozygous SPRED1 pathogenic variant [PMID:20945555]. Reproductive options are prenatal and preimplantation genetic testing: "Once the SPRED1 pathogenic variant has been identified in an affected family member, prenatal and preimplantation genetic testing are possible." [PMID:20945555] GeneReviews adds that the optimal time to discuss risk and these options is before pregnancy [PMID:20945555].

**Secondary prevention (early diagnosis).** Early diagnosis matters mainly to avoid mislabelling as NF1. "Distinguishing Legius syndrome from NF1 is sometimes impossible on the basis of clinical features alone in a young child" [PMID:20945555], and molecular analysis of NF1 and SPRED1 "is usually needed to differentiate the 2 conditions" [PMID:32147744]. Yield data support testing children with multiple CALMs: about 8% of children with six or more CALM and no other NF1 features have Legius syndrome (Evans 2016, as cited) [PMID:20945555]. SPRED1 variants account for 1% of sporadic and 19% of familial cases with pigmentary features only [PMID:34012067]. In a clinical cohort of 94 probands with familial CALMs and no other NF1 features, 18 (19%) had a pathogenic SPRED1 mutation and 69 (73%) an NF1 mutation [PMID:19920235]. The 2021 consensus criteria require six or more bilateral CALM plus a heterozygous pathogenic SPRED1 variant with variant allele fraction of 50% in normal tissue, and "The presence of fewer than six café-au-lait spots does not exclude Legius syndrome." [PMID:34012067] A caution: a diagnosis of NF1 by NIH criteria would be met by 48% of SPRED1-positive individuals [PMID:19920235], so a clinical NF1 label can be wrong.

**Genetic screening, cascade and prenatal testing.** Sequence analysis detects 89% and deletion/duplication analysis 10% of SPRED1 pathogenic variants; sequence analysis misses whole-gene deletions [PMID:20945555]. Once the familial variant is found, testing of at-risk relatives (cascade testing) is logical. The retrieved evidence describes prenatal and preimplantation testing but give no cascade-testing programme data, so this is inference. Parents of a proband with a de novo-appearing variant should be considered for testing because of reduced penetrance and mosaicism (below) [PMID:20945555].

**Tertiary prevention and surveillance.** There are no published guidelines; the GeneReviews recommendations are expert opinion [PMID:20945555]. At each visit one should "Monitor developmental progress, educational needs, and behavioral assessment" and assess pigmentary lesions, lipomas, scoliosis and new-onset seizures, with hearing evaluation as needed [PMID:20945555]. Surveillance is less intensive than in NF1. Brain MRI showed focal T2 signal in 0% of Legius versus 89% of NF1 patients [PMID:20945555], and no Legius individual had NF1 complications such as neurofibromas or Lisch nodules in the consensus review [PMID:34012067]. Tumour surveillance is not recommended per a review cited in GeneReviews [PMID:20945555]. The comparison with the NF1 surveillance schedule itself is not detailed in the retrieved evidence. Conflicting signal: a UK Biobank analysis found raised cancer prevalence in SPRED1 heterozygotes (OR 3.8, 95% CI 2.48-8.64), unreplicated in a second cohort with 4 heterozygotes, and the authors say it needs replication [PMID:41904680]. This does not yet support a surveillance change.

**Risk stratification.** "No clinically relevant genotype-phenotype correlations have been identified." [PMID:20945555] No variant-based stratification is possible. Age of penetrance of pigmentary features is not established [PMID:20945555].

**Genetic counselling.**
- Recurrence: "Each child of an individual with Legius syndrome caused by a germline SPRED1 pathogenic variant has a 50% chance of inheriting the pathogenic variant." [PMID:20945555]
- De novo: six of 23 probands in one clinical cohort were de novo; the overall proportion "is unknown" [PMID:20945555].
- Parental mosaicism: if the variant is not detected in either parent's leukocyte DNA, sib recurrence risk is estimated at 1% from possible gonadal mosaicism [PMID:20945555]. A parent with postzygotic mosaic SPRED1 variant has up to 50% risk per child [PMID:20945555]. Mosaic Legius is "very rare" [PMID:34012067].
- Reduced penetrance in a heterozygous parent should be considered for sibs of probands with untested parents [PMID:20945555].
- Sporadic mucosal/acral melanomas often carry a somatic, non-heritable SPRED1 variant [PMID:20945555].

**Behavioural interventions, immunization, public health, prophylaxis.** Behavioural and educational support is covered under Section 12. Immunization, public-health programmes and chemoprophylaxis: not applicable, and not reported in the retrieved evidence.
## 14. Other Species / Natural Disease

**Species with SPRED1 orthologs.** The retrieved evidence documents three species with a SPRED1 gene record. Taxon IDs are curator suggestions, not from the sources.

| Species (NCBI Taxon, curator suggestion) | Gene | NCBI Gene ID | Location | Evidence basis |
|---|---|---|---|---|
| *Homo sapiens* (9606) | SPRED1 | 161742 | 15q14; 10 exons | database record [NCBIGene:161742] |
| *Mus musculus* (10090) | Spred1 | 114715 | chromosome 2, 2 59.03 cM | database record [NCBIGene:161742] |
| *Danio rerio* (7955) | spred1 | 406513 | chromosome 17 | database record, computationally predicted [NCBIGene:161742] |

The human gene record gives "maplocation": "15q14" [NCBIGene:161742]. The NCBI record does not support the 15q13.2 location given in one review [PMID:34928431]; HGNC also places it at 15q14 [HGNC:20249]. The mouse record has no MIM entry [NCBIGene:161742]. Mouse Spred1 has multiple transcript variants, and "Alternative splicing results in multiple transcript variants." [NCBIGene:161742]

**Comparative biology and conservation.** The retrieved evidence gives no sequence-identity or phylogenetic analysis. Conservation can therefore be supported only at the level of gene records and function. The mouse record describes the protein as "a negative regulator of the mitogen-activated protein (MAP) kinase signaling pathway." [NCBIGene:161742] The human record says the protein can act "as a homodimer or as a heterodimer with SPRED2 to regulate activation of the MAP kinase cascade." [NCBIGene:161742] The zebrafish record is computational (Alliance of Genome Resources annotation). It says "Predicted to enable protein kinase binding activity." and "Predicted to be located in membrane." It also says "Human ortholog(s) of this gene implicated in Legius syndrome." [NCBIGene:161742] Experimental work in zebrafish does exist. Zebrafish *spred1* was targeted by CRISPR in melanoma models, but this was a cancer-context study, not a study of conserved Legius biology (see Section 15) [PMID:30385465].

Functional conservation in mouse is supported by the knockout phenotypes in Section 15. These include learning deficits with ERK hyperactivation [PMID:19118178]. They also include a pathway-specific role in the lymphatic system when Spred2 is also deleted [PMID:17438136].

**Naturally occurring disease in non-human species.** None is documented in the retrieved evidence. An OMIA search made during evidence retrieval returned no SPRED1 or Legius entry, but that search result was not saved as an evidence file, so absence is unconfirmed. Spontaneous or breed-associated SPRED1 disease in animals is not reported in the retrieved evidence.

**Breed.** Not applicable.

**Transmission / zoonotic aspects.** Not applicable. Legius syndrome is inherited in an autosomal dominant manner and is not infectious. "Legius syndrome is inherited in an autosomal dominant manner." [PMID:20945555]

**Curator note.** Mouse and zebrafish are research models only. A spontaneous animal counterpart of Legius syndrome would be a new finding, because none is recorded in these sources.
## 15. Model Organisms

All evidence in this section is from model organisms or in vitro work unless stated. It is not human patient evidence.

### Systems and key findings

**Spred1 knockout mouse (learning, plasticity, ERK).** *Spred1*-/- mice "show decreased learning and memory performance in the Morris water maze and visual-discrimination T-maze, but normal basic neuromotor and sensory abilities." [PMID:19118178] Hippocampal slices showed "defects in short- and long-term synaptic hippocampal plasticity, including a disequilibrium between long-term potentiation (LTP) and long-term depression in CA1 region." [PMID:19118178] ERK phosphorylation was higher 4 h after LTP induction: "increased ERK-phosphorylation in Spred1(-/-) slices compared with those of wild-type littermates." [PMID:19118178] The authors attribute the deficits to "hyperactivation of the Ras/ERK pathway." [PMID:19118178] MGI lists this knockout allele, Spred1<tm1Hiin>, with 16 annotation rows. Seven cite PMID:15630138 and nine cite PMID:19118178 [MGI:2150016].

**Social behaviour and MEK inhibition.** *Spred1*-/- mice "have robust increases in social dominance in the automated tube test and reduced adult ultrasonic vocalizations during social communication." Neonatal vocalization spectral properties were also altered, and nesting was impaired [PMID:34311771]. Acute adult treatment with the MEK inhibitor PD325901 "reversed the enhanced social dominance in Spred1-/- mice to normal levels, and improved nesting behavior in adult Spred1-/- mice." [PMID:34311771]

**Instrumental learning (contrary result).** In a touchscreen battery, "a large subgroup (n = 9/20) failing to reach the standard criterion on touchscreen operant pretraining, precluding further cognitive testing." [PMID:33624414] Acute MEK inhibition did not rescue this: "However, MEK inhibition did not improve their instrumental learning." [PMID:33624414] The authors conclude the mice "can model severe cognitive impairments that cannot be reversed in adulthood." [PMID:33624414] MEK inhibition therefore rescued social phenotypes but not instrumental learning. Both studies used acute dosing in adults [PMID:34311771; PMID:33624414].

**Spred1/Spred2 double knockout (lymphatic).** "the deletion of both Spred-1 and Spred-2 resulted in embryonic lethality at embryonic days 12.5 to 15.5". Embryos had subcutaneous hemorrhage, edema and dilated lymphatic vessels filled with erythrocytes [PMID:17438136]. LYVE-1-positive lymphatic vessels and lymphatic endothelial cells increased while blood vessel number did not differ. Mechanistically, "Spred-1/2-deficient cells were extremely sensitive to VEGFR-3 signaling." [PMID:17438136] The phenotype is reported only for the combined deletion, not for Spred-1 alone [PMID:17438136].

**Airway eosinophilia.** In Spred-1-deficient mice, "Spred-1 negatively regulates allergen-induced airway eosinophilia and hyperresponsiveness, without affecting helper T cell differentiation." [PMID:15630138] Biochemically it suppresses IL-5-dependent proliferation and ERK activation [PMID:15630138].

**CML model.** In SCLtTA/BCR-ABL mice, Spred1 knockout, global or restricted to hematopoietic stem cells (HSCs) or endothelial cells (ECs), "led to transformation of chronic phase (CP) CML into AP/BC CML." [PMID:34564700] Subgroup difference: the phenotypes were attenuated in HSC- and EC-restricted knockouts compared with global knockout [PMID:34564700]. Spred1 knockout in either compartment increased miR-126 in LSKs [PMID:34564700]. This is a cancer-context model, not a Legius model. The same paper reports human clinical-sample evidence that Spred1 is lower in advanced disease: "In chronic myelogenous leukemia (CML), Spred1 is reduced in patients with accelerated phase (AP) or blast crisis (BC) CML" [PMID:34564700]. The card describes this as suggesting that the deficit contributes to disease transformation; it is an association in patient samples, not a Legius finding.

**SPR-domain knock-in mice.** Knock-in alleles Spred1 P415A, P415V and M417Afs*4: "All these KI mice exhibited cranial malformations, a characteristic feature of Legius syndrome." [PMID:39510187] "Spred1P415A and Spred1P415V mice, but not Spred1M417Afs∗4 mice, developed cerebellar ataxia and Purkinje cell loss with age." [PMID:39510187] In cells, P415A and P415V formed granular aggregates, whereas M417Afs*4 was diffusely cytoplasmic [PMID:39510187]. Spermidine, an autophagy inducer, "rescued the ataxia phenotypes and Purkinje cell loss in Spred1P415A mice." [PMID:39510187] In vitro, six of 18 SPR-domain Legius missense mutants lost palmitoylation and membrane localization [PMID:39510187].

**Zebrafish.** In a zebrafish mucosal melanoma model, "SPRED1 functions as a tumor suppressor, particularly in the context of KIT mutations" [PMID:30385465]. The same study notes: "Targeting of spred1 in combination with tp53 did not result in melanoma formation within a year postinjection" [PMID:30385465]. SPRED1 loss is a weaker driver than KIT, BRAF or NRAS mutation [PMID:30385465]. Separately, SPRED1 inactivation in human melanoma lines and primary zebrafish melanoma "conferred resistance to BRAFV600E inhibition in vitro and in vivo." [PMID:33306107] The mechanism was MAPK reactivation [PMID:33306107]. These are somatic cancer models, not germline Legius models.

### Alleles and resources

MGI holds 67 genotype-phenotype rows for Spred1 across three alleles [MGI:2150016]: Spred1<tm1Hiin> (16 rows, C57BL/6 background); Spred1<tm1.1Ayos> (2 rows, citing PMID:21668589, mixed 129 x C57BL/6 x SJL); and the IMPC allele Spred1<em1(IMPC)Ccpcz> (49 rows). The IMPC rows cite no PMID, so their support is database-level only. The retrieved MGI extract lists MP terms as IDs only, and the IMPC phenotypes are not interpreted here [MGI:2150016]. Genetic model types in the evidence: conventional knockout (tm1Hiin), double knockout with Spred2, tissue-restricted knockout (HSC, EC; CML), CRISPR knock-in point/frameshift alleles, and zebrafish CRISPR targeting.

### Recapitulation of human features

| Human feature | Model evidence | Comment |
|---|---|---|
| Learning difficulties (14 of 25 in one cohort; other cohorts differ) [PMID:20945555] | Water maze, T-maze and touchscreen deficits in Spred1-/- [PMID:19118178; PMID:33624414] | Mouse deficit appears more severe than the human one, which is "likely milder than those observed in NF1" [PMID:20945555] |
| Altered behaviour / ADHD | Social dominance, vocalization, nesting changes [PMID:34311771] | Human social phenotype not documented in the retrieved evidence |
| Cranial/head features | Cranial malformations in KI mice [PMID:39510187] | Human macrocephaly varies by cohort (about 40% in one, 1 of 18 in another) [PMID:20945555] |
| Cafe-au-lait macules | Not reported in the retrieved model evidence | Gap |
| Cerebellar ataxia | In P415A/P415V mice only [PMID:39510187] | Not listed among human features in GeneReviews |
| Leukemia risk suggested in some humans | CML transformation in knockout [PMID:34564700] | GeneReviews: surveillance not recommended [PMID:20945555] |

### Limitations

The behavioural knockouts are homozygous, "whereas patients carry heterozygous mutations." [PMID:34311771] Heterozygous Spred1 mouse phenotypes are not reported in the retrieved evidence. The double knockout is embryonic lethal and is not a patient genotype. The cancer studies are somatic. Dosing in the MEK studies was acute and in adults only, so developmental rescue was not tested [PMID:34311771; PMID:33624414].

### Research applications

The models support testing of Ras/ERK pathway inhibitors (PD325901 in Spred1-/-) and of autophagy induction (spermidine in P415A). For the statin question, the only retrieved data come from an NF1 comparator: lovastatin "decreased the enhanced brain p21Ras-MAPK activity of the nf1+/- mice, rescued their LTP deficits, and reversed their spatial learning and attention impairments." [PMID:16271875] This was not tested in a Spred1 model in the retrieved evidence.

## Open Questions

These gaps were reported by the section writers and retrievers. They mark where the retrieved evidence could not answer the template.

- **Epidemiology.** There is no population-based incidence or birth-prevalence study. Carrier frequency, sex ratio, founder variants, geographic distribution and a quantified penetrance figure are also missing. The overall de novo rate is unknown (6 of 23 probands in one cohort).
- **Phenotype frequencies.** Rates differ widely between cohorts: macrocephaly is about 40% in one cohort and 1 of 18 in another, and learning difficulties are 14/25 in one series and absent in another. No large, systematically phenotyped cohort reconciles these figures. Ages of onset for freckling, lipomas and macrocephaly are not established for Legius syndrome specifically.
- **Quality of life.** No study using an instrument such as EQ-5D, SF-36 or PedsQL was found for Legius syndrome.
- **Cancer risk.** Leukaemia case reports, including a Legius patient whose leukaemic blasts showed SPRED1 loss of heterozygosity, and a UK Biobank signal (OR 3.8, not replicated in MyCode) contrast with expert statements that tumour risk is not increased. A prospective cohort is needed.
- **Mechanism in humans.** The somatic second-hit model rests on CALM melanocytes from the original report. The pathway linking ERK hyperactivation to pigmentation, macrocephaly and cognition has not been shown in human tissue. No transcriptomic, proteomic, metabolomic, epigenomic or single-cell data from patient tissue were found.
- **Models.** Most mouse work uses homozygous *Spred1*⁻/⁻ animals, whereas patients are heterozygous. No model reproduces CALMs. Data on heterozygous mice are missing.
- **Genetics resources.** No ClinGen gene–disease validity curation was retrieved. ClinVar counts are record counts, not unique variants. The OMIM clinical synopsis could not be fetched because access was blocked. OMIA could not be queried properly, so the absence of natural animal disease rests on an incomplete search.
- **Treatment.** No Legius-specific therapeutic clinical trial was identified in the retrieved evidence. Whether MEK inhibition helps human cognition is untested.
- **Criteria.** The performance (sensitivity and specificity) of the 2021 Legius criteria has not been measured. The criteria also differ from the GeneReviews operational criteria.

## References

- PMID:17704776 Germline loss-of-function mutations in SPRED1 cause a neurofibromatosis 1-like phenotype. 2007. https://pubmed.ncbi.nlm.nih.gov/17704776/ evidence: citations/brems-2007-germline-loss-of-function-spred1.md
- PMID:34012067 Revised diagnostic criteria for neurofibromatosis type 1 and Legius syndrome: an international consensus recommendation. 2021. https://pubmed.ncbi.nlm.nih.gov/34012067/ evidence: citations/legius-2021-revised-diagnostic-criteria.md
- PMID:20945555 Legius Syndrome 2010 (initial posting; last update 2025-12-04). https://www.ncbi.nlm.nih.gov/sites/books/NBK47312/ evidence: citations/stevenson-genereviews-legius-fulltext.md (also: citations/adam-1993-legius-syndrome-genereviews-management.md, citations/stevenson-1993-legius-syndrome-genereviews.md)
- PMID:22753041 Review and update of SPRED1 mutations causing Legius syndrome. 2012. https://pubmed.ncbi.nlm.nih.gov/22753041/ evidence: citations/brems-2012-review-update-spred1-mutations.md
- Orphanet:137605 Orphanet ORPHA137605 Legius syndrome - cross-referencing record (orphadata API) not stated (record dated 2026-06-23 in JSON). https://api.orphadata.com/rd-cross-referencing/orphacodes/137605 evidence: citations/orphanet-2026-legius-syndrome-orpha137605.md (also: citations/mondo-2026-legius-syndrome-record.md, citations/hpo-2026-legius-omim-611431-annotations.md)
- MONDO:0012669 Legius syndrome (MONDO:0012669) - ontology term record not stated (record retrieved 2026). https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0012669 evidence: citations/mondo-2026-legius-syndrome-record.md (also: citations/hpo-2026-legius-omim-611431-annotations.md)
- MESH:C548032 Legius syndrome [Supplementary Concept] MeSH C548032 (esummary, UID 67548032) not stated. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=mesh&id=67548032&retmode=json evidence: citations/mesh-2026-legius-syndrome-c548032.md (also: citations/orphanet-2026-legius-syndrome-orpha137605.md, citations/mondo-2026-legius-syndrome-record.md)
- HPO:annotations-OMIM-611431 Human Phenotype Ontology annotations for Legius syndrome (OMIM:611431), JAX HPO annotation network API 2026 (accessed). https://ontology.jax.org/api/network/annotation/OMIM:611431 evidence: citations/hpo-2026-legius-omim-611431-annotations.md
- HGNC:20249 HGNC gene symbol report: SPRED1 (HGNC:20249), sprouty related EVH1 domain containing 1 2026 (accessed; date_modified 2024-01-17 in record). https://rest.genenames.org/fetch/symbol/SPRED1 evidence: citations/hgnc-2026-spred1-hgnc-20249.md (also: citations/uniprot-2026-spred1-q7z699.md)
- PMID:19366998 SPRED1 germline mutations caused a neurofibromatosis type 1 overlapping phenotype. 2009. https://pubmed.ncbi.nlm.nih.gov/19366998/ evidence: citations/pasmant-2009-spred1-nf1-overlap.md
- PMID:19920235 Clinical and mutational spectrum of neurofibromatosis type 1-like syndrome. 2009. https://pubmed.ncbi.nlm.nih.gov/19920235/ evidence: citations/messiaen-2009-nf1-like-spectrum.md
- PMID:24334617 Legius syndrome, an Update. Molecular pathology of mutations in SPRED1. 2013. https://pubmed.ncbi.nlm.nih.gov/24334617/ evidence: citations/brems-2013-legius-syndrome-update-spred1.md
- PMID:31401120 Pathogenic Mutations Associated with Legius Syndrome Modify the Spred1 Surface and Are Involved in Direct Binding to the Ras Inactivator Neurofibromin. 2019. https://pubmed.ncbi.nlm.nih.gov/31401120/ evidence: citations/fuhrer-2019-legius-mutations-spred1-surface.md
- PMID:41904680 Cancer risk in adults with pathogenic germline variants in RAS/MAPK genes using genomic ascertainment. 2026. https://pubmed.ncbi.nlm.nih.gov/41904680/ evidence: citations/kim-2026-cancer-risk-rasopathy-genes-biobank.md
- PMID:39031930 Novel causative variants in Legius syndrome: SPRED1 Genotype spectrum expansion. 2024. https://pubmed.ncbi.nlm.nih.gov/39031930/ evidence: citations/chelleri-2024-novel-spred1-variants-legius.md
- PMID:21089071 Legius Syndrome in Fourteen Families 2011. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3038325/fullTextXML evidence: citations/denayer-2011-legius-fourteen-families.md
- PMID:38268057 Epilepsy in Legius syndrome: Coincidence or causation? 2024. https://pubmed.ncbi.nlm.nih.gov/38268057/ evidence: citations/medinalemus-2024-epilepsy-in-legius-syndrome.md
- PMID:20179001 SPRED 1 mutations in a neurofibromatosis clinic. 2010. https://pubmed.ncbi.nlm.nih.gov/20179001/ evidence: citations/muram-zborovski-2010-spred1-neurofibromatosis-clinic.md
- PMID:21495177 Observations on Intelligence and Behavior in 15 Patients with Legius Syndrome 2011. https://pmc.ncbi.nlm.nih.gov/articles/PMC3081633/ evidence: citations/denayer-2011-legius-intelligence-behavior.md
- PMID:32147744 Legius Syndrome and its Relationship with Neurofibromatosis Type 1 2020. https://pubmed.ncbi.nlm.nih.gov/32147744/ evidence: citations/denayer-2020-legius-syndrome-relationship-nf1.md
- NCBIGene:161742 NCBI Gene records: human SPRED1 (Gene ID 161742), mouse Spred1 (114715), zebrafish spred1 (406513) 2026 (accessed; RS_2026_11 annotation release). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=161742&retmode=json ; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=114715,406513&retmode=json evidence: citations/ncbi-2026-spred1-gene-orthologs.md (also: citations/hgnc-2026-spred1-hgnc-20249.md)
- UniProt:Q7Z699 UniProtKB/Swiss-Prot entry Q7Z699 (SPRED1_HUMAN), Sprouty-related EVH1 domain-containing protein 1 2026 (entry version 182, 04-NOV-2026). https://rest.uniprot.org/uniprotkb/Q7Z699.txt evidence: citations/uniprot-2026-spred1-q7z699.md (also: citations/hgnc-2026-spred1-hgnc-20249.md)
- PMID:34928431 Challenges in the diagnosis of neurofibromatosis type 1 (NF1) in young children facilitated by means of revised diagnostic criteria including genetic testing for pathogenic NF1 gene variants. 2022. https://pubmed.ncbi.nlm.nih.gov/34928431/ evidence: citations/kehrer-sawatzki-2022-nf1-young-children-revised.md
- ClinVar:SPRED1-record-count ClinVar (NCBI E-utilities esearch) record count for SPRED1[gene] 2026 (accessed). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=SPRED1%5Bgene%5D&retmode=json evidence: citations/clinvar-2026-spred1-gene-record-count.md
- ClinVar:SPRED1-classification-counts ClinVar record counts for SPRED1 by clinical significance (NCBI E-utilities esearch, db=clinvar) 2026 (accessed). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=SPRED1%5Bgene%5D evidence: citations/clinvar-2026-spred1-classification-counts.md
- PMID:19443465 SPRED1 mutations (Legius syndrome): another clinically useful genotype for dissecting the neurofibromatosis type 1 phenotype. 2009. https://pubmed.ncbi.nlm.nih.gov/19443465/ evidence: citations/spurlock-2009-spred1-mild-nf1.md
- gnomAD:SPRED1-constraint-v4 gnomAD v4 gene constraint record for SPRED1 (GraphQL API response) 2026 (accessed). https://gnomad.broadinstitute.org/api (query gene(gene_symbol: SPRED1, reference_genome: GRCh38) gnomad_constraint) evidence: citations/gnomad-2026-spred1-lof-constraint.md
- PMID:27423141 Mosaicism for a SPRED1 deletion revealed in a patient with clinically suspected mosaic neurofibromatosis. 2017. https://pubmed.ncbi.nlm.nih.gov/27423141/ evidence: citations/jobling-2017-mosaic-spred1-deletion.md
- PMID:32697994 Structural Insights into the SPRED1-Neurofibromin-KRAS Complex and Disruption of SPRED1-Neurofibromin Interaction by Oncogenic EGFR. 2020. https://pubmed.ncbi.nlm.nih.gov/32697994/ evidence: citations/yan-2020-structural-insights-spred1-neurofibromin-kras.md
- PMID:39510187 Legius syndrome mutations in the Ras-regulator SPRED1 abolish its membrane localization and potentially cause neurodegeneration. 2024. https://pubmed.ncbi.nlm.nih.gov/39510187/ evidence: citations/hirata-2024-legius-mutations-spred1-membrane.md
- PMID:19118178 Spred1 is required for synaptic plasticity and hippocampus-dependent learning. 2008. https://pubmed.ncbi.nlm.nih.gov/19118178/ evidence: citations/denayer-2008-spred1-hippocampal-learning.md (also: citations/mgi-2026-spred1-genepheno-annotations.md)
- PMID:34311771 MEK inhibition ameliorates social behavior phenotypes in a Spred1 knockout mouse model for RASopathy disorders. 2021. https://pmc.ncbi.nlm.nih.gov/articles/PMC8314535/ evidence: citations/borrie-2021-spred1-social-behavior-mea.md
- PMID:28831766 NMR resonance assignments of the EVH1 domain of neurofibromin's recruitment factor Spred1. 2017. https://pubmed.ncbi.nlm.nih.gov/28831766/ evidence: citations/fuhrer-2017-nmr-spred1-evh1-assignments.md
- PMID:22751498 A shared molecular mechanism underlies the human rasopathies Legius syndrome and Neurofibromatosis-1. 2012. https://pubmed.ncbi.nlm.nih.gov/22751498/ evidence: citations/stowe-2012-shared-mechanism-legius-nf1.md
- PMID:24469042 SPRED1, a RAS MAPK pathway inhibitor that causes Legius syndrome, is a tumour suppressor downregulated in paediatric acute myeloblastic leukaemia. 2015. https://pubmed.ncbi.nlm.nih.gov/24469042/ evidence: citations/pasmant-2015-spred1-paediatric-aml.md
- PMID:11493923 Spred is a Sprouty-related suppressor of Ras signalling. 2001. https://pubmed.ncbi.nlm.nih.gov/11493923/ evidence: citations/wakioka-2001-spred-sprouty-related-ras.md
- PMID:27313208 The neurofibromin recruitment factor Spred1 binds to the GAP related domain without affecting Ras inactivation. 2016. https://pubmed.ncbi.nlm.nih.gov/27313208/ evidence: citations/dunzendorfer-matt-2016-spred1-gapex-neurofibromin.md
- PMID:30385465 Human tumor genomics and zebrafish modeling identify SPRED1 loss as a driver of mucosal melanoma. 2018. https://pubmed.ncbi.nlm.nih.gov/30385465/ evidence: citations/ablain-2018-spred1-mucosal-melanoma.md
- PMID:17438136 Spreds are essential for embryonic lymphangiogenesis by regulating vascular endothelial growth factor receptor 3 signaling. 2007. https://pubmed.ncbi.nlm.nih.gov/17438136/ evidence: citations/taniguchi-2007-spreds-lymphangiogenesis.md
- PMID:33624414 Impaired instrumental learning in Spred1-/- mice, a model for a rare RASopathy 2021. https://pubmed.ncbi.nlm.nih.gov/33624414/ evidence: citations/borrie-2021-spred1-instrumental-learning-mice.md (also: citations/borrie-2021-spred1-instrumental-learning.md)
- PMID:42261585 Clinical and Molecular Portraits of Pediatric RASopathies: A Study of 118 Genotype-Confirmed Cases. 2026. https://pubmed.ncbi.nlm.nih.gov/42261585/ evidence: citations/genc-2026-pediatric-rasopathies-118-cases.md
- PMID:27322474 Comprehensive RNA Analysis of the NF1 Gene in Classically Affected NF1 Affected Individuals Meeting NIH Criteria has High Sensitivity and Mutation Negative Testing is Reassuring in Isolated Cases With Pigmentary Features Only. 2016. https://pubmed.ncbi.nlm.nih.gov/27322474/ evidence: citations/evans-2016-nf1-rna-analysis-spred1.md
- PMID:31370276 Clinical and Genetic Findings in Children with Neurofibromatosis Type 1, Legius Syndrome, and Other Related Neurocutaneous Disorders. 2019. https://pubmed.ncbi.nlm.nih.gov/31370276/ evidence: citations/giugliano-2019-children-nf1-legius.md
- PMID:32575496 Simultaneous Detection of NF1, SPRED1, LZTR1, and NF2 Gene Mutations by Targeted NGS in an Italian Cohort of Suspected NF1 Patients. 2020. https://pubmed.ncbi.nlm.nih.gov/32575496/ evidence: citations/bianchessi-2020-ngs-italian-suspected-nf1.md
- PMID:27666661 Molecular screening strategies for NF1-like syndromes with café-au-lait macules (Review). 2016. https://pubmed.ncbi.nlm.nih.gov/27666661/ evidence: citations/zhang-2016-molecular-screening-nf1-like.md
- PMID:30415209 Constitutional mismatch repair deficiency as a differential diagnosis of neurofibromatosis type 1: consensus guidelines for testing a child without malignancy. 2019. https://pubmed.ncbi.nlm.nih.gov/30415209/ evidence: citations/suerink-2019-cmmrd-differential-nf1.md
- PMID:35713653 Neurofibromatosis type 1: A comparison of the 1997 NIH and the 2021 revised diagnostic criteria in 75 children and adolescents. 2022. https://pubmed.ncbi.nlm.nih.gov/35713653/ evidence: citations/angelova-toshkina-2022-nf1-nih-vs-revised.md
- PMID:23823658 Deletions of IKZF1 and SPRED1 are associated with poor prognosis in a population-based series of pediatric B-cell precursor acute lymphoblastic leukemia diagnosed between 1992 and 2011. 2014. https://pubmed.ncbi.nlm.nih.gov/23823658/ evidence: citations/olsson-2014-ikzf1-spred1-all-prognosis.md
- PMID:33306107 SPRED1 deletion confers resistance to MAPK inhibition in melanoma. 2021. https://pubmed.ncbi.nlm.nih.gov/33306107/ evidence: citations/ablain-2021-spred1-melanoma-mapk-resistance.md
- PMID:16271875 The HMG-CoA reductase inhibitor lovastatin reverses the learning and attention deficits in a mouse model of neurofibromatosis type 1. 2005. https://pubmed.ncbi.nlm.nih.gov/16271875/ evidence: citations/li-2005-lovastatin-nf1-learning.md
- MGI:2150016 MGI mouse genotype-phenotype annotations for Spred1 (MGI:2150016), extracted from MGI_GenePheno.rpt 2026 (accessed). https://www.informatics.jax.org/downloads/reports/MGI_GenePheno.rpt evidence: citations/mgi-2026-spred1-genepheno-annotations.md (also: citations/hgnc-2026-spred1-hgnc-20249.md)
- PMID:15630138 Spred-1 negatively regulates allergen-induced airway eosinophilia and hyperresponsiveness. 2005. https://pubmed.ncbi.nlm.nih.gov/15630138/ evidence: citations/inoue-2005-spred1-airway-eosinophilia.md (also: citations/mgi-2026-spred1-genepheno-annotations.md)
- PMID:34564700 Spred1 deficit promotes treatment resistance and transformation of chronic phase CML. 2022. https://pmc.ncbi.nlm.nih.gov/articles/PMC9134843/ evidence: citations/qiao-2022-spred1-cml-transformation.md


## Artifacts

- [PLAN.md](Legius_Syndrome-deep-research-claude_managed_artifacts/PLAN.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 47 |
| Resolved | 47 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 125 |
| Quoted claims found in source | 82 |
| Quoted claims **not** found in source | 43 |
| References weighed for topical relevance | 47 |
| On topic | 34 |
| Off topic | 2 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

41 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:20945555` *(abstract only)*: "Legius syndrome is not a form of neurofibromatosis, although it is a RASopathy."
  - closest text in source: "Author information: (1)Stanford University, Stanford, California (2)University of Leuven, Leuven, Belgium CLINICAL CHARACTERISTICS: Legius syndrome is characterized by multiple café au lait macules without neurofibromas or other tumor manifestations of neurofibromatosis type 1 (NF1)"
- `PMID:20945555` *(abstract only)*: "The proportion of individuals with Legius syndrome caused by a *de novo* pathogenic variant is unknown."
  - closest text in source: "Each child of an individual with Legius syndrome caused by a germline SPRED1 pathogenic variant has a 50% chance of inheriting the pathogenic variant"
- `PMID:20945555` *(abstract only)*: "No clinically relevant genotype-phenotype correlations have been identified."
  - closest text in source: "Once the SPRED1 pathogenic variant has been identified in an affected family member, prenatal and preimplantation genetic testing are possible"
- `PMID:21089071` *(abstract only)*: "serious problems can be present such as learning difficulties"
  - closest text in source: "Legius syndrome presents as an autosomal dominant condition characterized by café-au-lait macules with or without freckling and sometimes a Noonan-like appearance and/or learning difficulties"
- `PMID:21089071` *(abstract only)*: "Lisch nodules were systematically absent in those patients who had been investigated ophthalmologically (17/30)."
  - closest text in source: "Clinical details in the 14 families confirmed the absence of neurofibromas, and Lisch nodules, and the absence of a high prevalence of central nervous system tumors"
- `PMID:20945555` *(abstract only)*: "One group suggested that individuals with Legius syndrome are at an increased risk for leukemia"
  - closest text in source: "Many individuals diagnosed with Legius syndrome have an affected parent"
- `PMID:21495177` *(abstract only)*: "the FSIQ and VIQ are significantly lower in patients with NF1 than in those with Legius syndrome"
  - closest text in source: "We find a significantly lower Performance IQ in children with Legius syndrome compared to their unaffected family members"
- `PMID:21089071` *(abstract only)*: "warrants further investigation"
  - Text part not found as substring: 'warrants further investigation' (note: only abstract available for PMID:21089071, full text may contain this excerpt)
- `PMID:20945555` *(abstract only)*: "No clinically relevant genotype-phenotype correlations have been identified."
  - closest text in source: "Once the SPRED1 pathogenic variant has been identified in an affected family member, prenatal and preimplantation genetic testing are possible"
- `PMID:20945555` *(abstract only)*: "Legius syndrome is not a form of neurofibromatosis, although it is a RASopathy."
  - closest text in source: "Author information: (1)Stanford University, Stanford, California (2)University of Leuven, Leuven, Belgium CLINICAL CHARACTERISTICS: Legius syndrome is characterized by multiple café au lait macules without neurofibromas or other tumor manifestations of neurofibromatosis type 1 (NF1)"
- `PMID:20945555` *(abstract only)*: "89% of individuals with NF1 had focal areas of signal intensity compared to 0% of individuals with Legius syndrome"
  - closest text in source: "Author information: (1)Stanford University, Stanford, California (2)University of Leuven, Leuven, Belgium CLINICAL CHARACTERISTICS: Legius syndrome is characterized by multiple café au lait macules without neurofibromas or other tumor manifestations of neurofibromatosis type 1 (NF1)"
- `PMID:30385465` *(abstract only)*: "did not reach statistical significance"
  - Text part not found as substring: 'did not reach statistical significance' (note: only abstract available for PMID:30385465, full text may contain this excerpt)
- `PMID:30385465` *(abstract only)*: "did not result in melanoma formation within a year postinjection"
  - Text part not found as substring: 'did not result in melanoma formation within a year postinjection' (note: only abstract available for PMID:30385465, full text may contain this excerpt)
- `PMID:20945555` *(abstract only)*: "No clinically relevant genotype-phenotype correlations have been identified."
  - closest text in source: "Once the SPRED1 pathogenic variant has been identified in an affected family member, prenatal and preimplantation genetic testing are possible"
- `PMID:20945555` *(abstract only)*: "Almost invariably, individuals with Legius syndrome present with café au lait macules."
  - closest text in source: "Author information: (1)Stanford University, Stanford, California (2)University of Leuven, Leuven, Belgium CLINICAL CHARACTERISTICS: Legius syndrome is characterized by multiple café au lait macules without neurofibromas or other tumor manifestations of neurofibromatosis type 1 (NF1)"
- `PMID:20945555` *(abstract only)*: "in subsequent series, lipomas were not frequently reported"
  - closest text in source: "Additional clinical manifestations commonly reported include intertriginous freckling, lipomas, macrocephaly, and learning disabilities, attention-deficit/hyperactivity disorder (ADHD), and developmental delays"
- `PMID:20945555` *(abstract only)*: "has been observed in two individuals but is very rare"
  - closest text in source: "Many individuals diagnosed with Legius syndrome have an affected parent"
- `PMID:20945555` *(abstract only)*: "the age of penetrance of these pigmentary features is not established"
  - closest text in source: "DIAGNOSIS/TESTING: The diagnosis of Legius syndrome is established in a proband with suggestive findings and a heterozygous pathogenic variant in SPRED1 identified by molecular genetic testing"
- `PMID:20945555` *(abstract only)*: "in older individuals the café au lait macules may have faded away"
  - closest text in source: "Author information: (1)Stanford University, Stanford, California (2)University of Leuven, Leuven, Belgium CLINICAL CHARACTERISTICS: Legius syndrome is characterized by multiple café au lait macules without neurofibromas or other tumor manifestations of neurofibromatosis type 1 (NF1)"
- `PMID:20945555` *(abstract only)*: "Distinguishing Legius syndrome from NF1 is sometimes impossible on the basis of clinical features alone in a young child"
  - closest text in source: "Author information: (1)Stanford University, Stanford, California (2)University of Leuven, Leuven, Belgium CLINICAL CHARACTERISTICS: Legius syndrome is characterized by multiple café au lait macules without neurofibromas or other tumor manifestations of neurofibromatosis type 1 (NF1)"
- `PMID:20945555` *(abstract only)*: "The prevalence of Legius syndrome is estimated at 1:46,000-1:75,000"
  - closest text in source: "DIAGNOSIS/TESTING: The diagnosis of Legius syndrome is established in a proband with suggestive findings and a heterozygous pathogenic variant in SPRED1 identified by molecular genetic testing"
- `PMID:20945555` *(abstract only)*: "may be underdiagnosed"
  - Text part not found as substring: 'may be underdiagnosed' (note: only abstract available for PMID:20945555, full text may contain this excerpt)
- `PMID:20945555` *(abstract only)*: "because of the possibility of parental gonadal mosaicism"
  - Text part not found as substring: 'because of the possibility of parental gonadal mosaicism' (note: only abstract available for PMID:20945555, full text may contain this excerpt)
- `PMID:20945555` *(abstract only)*: "89% of individuals with NF1 had focal areas of signal intensity compared to 0% of individuals with Legius syndrome"
  - closest text in source: "Author information: (1)Stanford University, Stanford, California (2)University of Leuven, Leuven, Belgium CLINICAL CHARACTERISTICS: Legius syndrome is characterized by multiple café au lait macules without neurofibromas or other tumor manifestations of neurofibromatosis type 1 (NF1)"
- `PMID:20945555` *(abstract only)*: "sensitivity can be lower than gene-targeted deletion/duplication analysis"
  - Text part not found as substring: 'sensitivity can be lower than gene-targeted deletion/duplication analysis' (note: only abstract available for PMID:20945555, full text may contain this excerpt)
- `PMID:27666661` *(abstract only)*: "a cost-effective approach for molecular diagnosis"
  - closest text in source: "The present review aims to provide an overview of these 'NF1‑like' inherited diseases and recommend a cost‑effective strategy for making a clear diagnosis among these diseases with an ambiguous borderline."
- `PMID:20945555` *(abstract only)*: "however, this has not been reported"
  - closest text in source: "Additional clinical manifestations commonly reported include intertriginous freckling, lipomas, macrocephaly, and learning disabilities, attention-deficit/hyperactivity disorder (ADHD), and developmental delays"
- `PMID:20945555` *(abstract only)*: "does not establish or rule out the diagnosis"
  - closest text in source: "DIAGNOSIS/TESTING: The diagnosis of Legius syndrome is established in a proband with suggestive findings and a heterozygous pathogenic variant in SPRED1 identified by molecular genetic testing"
- `PMID:34012067`: "bilaterally distributed and no other NF1-related diagnostic criteria except for axillary or inguinal freckling"
  - closest text in source: "12) bilaterally distributed and no other NF1-related diagnostic criteria except for axillary or inguinal frecklinga | | • A heterozygous pathogenic variant in SPRED1 with a variant allele fraction of 50% in apparently normal tissue such as white blood cells | | B: A child of a parent who meets the diagnostic criteria specified in A merits a diagnosis of Legius syndrome if one or more of the criteria in A are present | aThe presence of fewer than six café-au-lait spots does not exclude Legius syndrome"
- `PMID:21089071` *(abstract only)*: "In 7 patients the diagnosis of Noonan syndrome was considered previously and in 20 patients the diagnosis of NF1 was suspected."
  - closest text in source: "We report white matter T2 hyperintensities on brain MRI scans in 2 patients and a potential association between postaxial polydactyly and Legius syndrome."
- `PMID:20945555` *(abstract only)*: "no learning or developmental problems were noted in the probands"
  - closest text in source: "MANAGEMENT: Treatment of manifestations: Consideration of behavioral modification and/or pharmacologic therapy for those with ADHD; physical, speech, and occupational therapy for those with identified developmental delays; individualized education plans for those with learning disorders; referral to dermatologist as needed for lipoma management; treatment of pectus excavatum and scoliosis per orthopedist; standard treatment for seizures per experienced neurologist; referral to otolaryngologist for those with identified hearing loss"
- `PMID:21495177` *(abstract only)*: "but this difference was not significant (p=0.069, Mann-Withney test)"
  - Text part not found as substring: 'but this difference was not significant (p=0.069, Mann-Withney test)' (note: only abstract available for PMID:21495177, full text may contain this excerpt)
- `PMID:20945555` *(abstract only)*: "are likely milder than those observed in NF1"
  - closest text in source: "Author information: (1)Stanford University, Stanford, California (2)University of Leuven, Leuven, Belgium CLINICAL CHARACTERISTICS: Legius syndrome is characterized by multiple café au lait macules without neurofibromas or other tumor manifestations of neurofibromatosis type 1 (NF1)"
- `PMID:20945555` *(abstract only)*: "but this is based on limited data"
  - Text part not found as substring: 'but this is based on limited data' (note: only abstract available for PMID:20945555, full text may contain this excerpt)
- `PMID:20945555` *(abstract only)*: "in subsequent series, lipomas were not frequently reported"
  - closest text in source: "Additional clinical manifestations commonly reported include intertriginous freckling, lipomas, macrocephaly, and learning disabilities, attention-deficit/hyperactivity disorder (ADHD), and developmental delays"
- `PMID:20945555` *(abstract only)*: "concluded that tumor surveillance was not recommended"
  - closest text in source: "Surveillance: Monitor developmental progress, educational needs, and behavioral assessment at each visit; assess for pigmentary lesions, lipomas, scoliosis, and new-onset seizures at each visit; hearing evaluation as needed"
- `PMID:20945555` *(abstract only)*: "No clinically relevant genotype-phenotype correlations have been identified"
  - closest text in source: "Once the SPRED1 pathogenic variant has been identified in an affected family member, prenatal and preimplantation genetic testing are possible"
- `PMID:20945555` *(abstract only)*: "Many ASMs may be effective; none has been demonstrated effective specifically for this disorder."
  - closest text in source: "Additional clinical manifestations commonly reported include intertriginous freckling, lipomas, macrocephaly, and learning disabilities, attention-deficit/hyperactivity disorder (ADHD), and developmental delays"
- `PMID:20945555` *(abstract only)*: "Distinguishing Legius syndrome from NF1 is sometimes impossible on the basis of clinical features alone in a young child"
  - closest text in source: "Author information: (1)Stanford University, Stanford, California (2)University of Leuven, Leuven, Belgium CLINICAL CHARACTERISTICS: Legius syndrome is characterized by multiple café au lait macules without neurofibromas or other tumor manifestations of neurofibromatosis type 1 (NF1)"
- `PMID:34012067`: "The presence of fewer than six café-au-lait spots does not exclude Legius syndrome."
  - closest text in source: "12) bilaterally distributed and no other NF1-related diagnostic criteria except for axillary or inguinal frecklinga | | • A heterozygous pathogenic variant in SPRED1 with a variant allele fraction of 50% in apparently normal tissue such as white blood cells | | B: A child of a parent who meets the diagnostic criteria specified in A merits a diagnosis of Legius syndrome if one or more of the criteria in A are present | aThe presence of fewer than six café-au-lait spots does not exclude Legius syndrome"
- `PMID:20945555` *(abstract only)*: "No clinically relevant genotype-phenotype correlations have been identified."
  - closest text in source: "Once the SPRED1 pathogenic variant has been identified in an affected family member, prenatal and preimplantation genetic testing are possible"
- `PMID:30385465` *(abstract only)*: "Targeting of spred1 in combination with tp53 did not result in melanoma formation within a year postinjection"
  - closest text in source: "These findings provide a rationale for MAPK inhibition in SPRED1-deficient melanomas and introduce a zebrafish modeling approach that can be used more generally to dissect genetic interactions in cancer."
- `PMID:20945555` *(abstract only)*: "likely milder than those observed in NF1"
  - closest text in source: "Author information: (1)Stanford University, Stanford, California (2)University of Leuven, Leuven, Belgium CLINICAL CHARACTERISTICS: Legius syndrome is characterized by multiple café au lait macules without neurofibromas or other tumor manifestations of neurofibromatosis type 1 (NF1)"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:11493923` (7 mentions) - Spred is a Sprouty-related suppressor of Ras signalling.
  - shared terms: cell
- `PMID:15630138` (6 mentions) - Spred-1 negatively regulates allergen-induced airway eosinophilia and hyperresponsiveness.
  - shared terms: cell

Weighed against this report's own most characteristic terms: `spred1`, `legius`, `patient`, `syndrome`, `nf1`, `variant`, `cohort`, `individual`, `phenotype`, `learning`, `human`, `mutation`, `somatic`, `calm`, `caf`, `loss`, `feature`, `clinical`, `diagnosis`, `cell`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 56 |
| Resolved | 49 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 7 |
| Terms whose name was checked | 10 |
| Terms named correctly | 7 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0012669` (10 mentions) - the report calls it "MONDO", "Term record carries the cross-references below"; MONDO calls it **Legius syndrome**
- `MESH:C548032` (5 mentions) - the report calls it "Supplementary concept record", "Neurofibromatosis Type 1-Like Syndrome", "is not associated with neurofibromas, optic gliomas, Lisch nodules, or tumor predisposition"; MESH calls it **bevonium**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CL:0002138` (2 mentions) - the report calls it "Lymphatic endothelial cells"; CL calls it **endothelial cell of lymphatic vessel**, and lists "lymphatic endothelial cell" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0012669` - called "MONDO", "Term record carries the cross-references below"
- `MESH:C548032` - called "Supplementary concept record", "Neurofibromatosis Type 1-Like Syndrome", "is not associated with neurofibromas, optic gliomas, Lisch nodules, or tumor predisposition"
- `NCBIGene:161742` - called "database record", "database record, computationally predicted", "Alternative splicing results in multiple transcript variants", "a negative regulator of the mitogen-activated protein (MAP) kinase signaling pathway", "Human ortholog(s) of this gene implicated in Legius syndrome"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `Orphanet`, `OMIM`, `NCBIGene`, `NC_000015.10`, `MGI`.
