---
provider: claude_managed
model: claude-opus-5-5
cached: false
start_time: '2026-12-03T15:35:11.629194'
end_time: '2026-12-03T15:55:59.122793'
duration_seconds: 1247.49
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Non-spherocytic Hemolytic Anemia Due to Hexokinase Deficiency
  mondo_id: MONDO:0009340
  category: Mendelian
  causal_genes: HK1
  omim_id: OMIM:235700
  synonyms: anemia, congenital, nonspherocytic hemolytic, 5, hexokinase deficient;
    hemolytic anaemia due to hexokinase deficiency; hemolytic anemia due to hexokinase
    deficiency; hemolytic anemia, nonspherocytic, due to hexokinase deficiency; nonspherocytic
    hemolytic anaemia due to hexokinase deficiency; nonspherocytic hemolytic anemia
    due to hexokinase deficiency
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
  session_id: sesn_01W6jFBBqt5tj8Ni81TNmRYT
  agent_id: agent_014QKnt2c3fVQLMzhikgFBPw
  agent_version: 1
  environment_id: env_01TXnfP2yEnQ4mfZYM9Jft1X
  retriever_model: claude-haiku-5-5
  writer_model: claude-sonnet-5-5
  stop_reason: end_turn
  outcome_result: satisfied
  workflow_runs: 3
  tool_calls: 31
  outcome_iterations: 1
  grader_explanation: "An independent grader found all criteria met:\n\n- Research\
    \ report on HK1 hexokinase-deficiency CNSHA (MONDO:0009340) meeting evidence,\
    \ traceability, alignment, relevance, structure and coverage rubric (met): I read\
    \ REPORT.md (647 lines), PLAN.md and 169 files in citations/ (evidence files plus\
    \ findings cards). EVIDENCE: the sampled evidence files (peters-2001, wang-2026,\
    \ ukonmaanaho-2024, kilich-2025, valentine-1967, khazal-2016, gnomad, mgi) hold\
    \ abstract or full-text source text with frontmatter whose identifiers match their\
    \ source_url. Title-only records are labelled honestly (content: title-only).\
    \ TRACEABILITY: every reference line maps identifiers to an evidence file. I ran\
    \ the agent's checker on REPORT.md and it reported 130 quotations with 0 unknown\
    \ IDs and 0 quote failures. ALIGNMENT: I spot-checked these claims against their\
    \ sources and all were supported: 41/24/16% severity, 32% jaundice, 30% splenomegaly,\
    \ 24% developmental delay, 22% splenectomy 'with good results' (Bartnik full text);\
    \ the possible South Asian founder duplication with 8 gnomAD heterozygotes, 6\
    \ of them South Asian (Kilich); 'common' c.-193A>G (Ukonmaanaho); promoter activity\
    \ at 8% and c-jun/AP-1 (de Vooght); fewer than 30, about 20, 24 and fewer than\
    \ 50 case counts; panmyelopathy and latent diabetes (OMIM/MONDO). Where sources\
    \ disagree, the report says so: it reconciles the differing case counts, and it\
    \ notes that c.-193A>G is called 'common' yet has AC=0 in gnomAD, and that the\
    \ Arg12Ter MAF differs between sources. The report also says HK1 attribution in\
    \ the Sasaki CEP290 family is uncertain. One flaw: line 32 attributes 'OMIM's\
    \ summary... describes a child with anemia present from birth' to PMID:6015552,\
    \ but that evidence file holds only the title, so this sentence is unsupported.\
    \ A smaller issue is an unsupported aside that the Wang 2026 record's PMCID/DOI\
    \ 'do not match'. STRUCTURE: the report follows the mandated 15-section template.\
    \ That overrides the 6\u20138 section guideline. It has an introduction with main\
    \ findings and states its interpretation (the gene name collides with other HK1\
    \ diseases). Section 6 opens with a numbered, branched causal chain that marks\
    \ evidence type and inferred steps. It gives HPO, GO, CL, CHEBI and NCIT suggestions,\
    \ an Open Questions section, and a References section with one line per source\
    \ giving the identifier, citation and evidence file. COVERAGE: I sampled findings\
    \ from Koralkova, Haiman, de Vooght, MGI, Rijksen, Ouwerkerk, Martinov and gnomAD.\
    \ Their key items all appear in the report: Thr600Met, c.873-2A>G, CD71, oxidized\
    \ phospholipids, free Mg2+, critical activities, pLI/oe 0.31, rs57118523, female\
    \ infertility, electrophoretic shift, Arg93Gln, GATA-1. All 10 PLAN sub-questions\
    \ are covered. Areas with no data are explicitly marked 'Not available'. The single\
    \ misattributed sentence is minor against otherwise rigorous, verified work."
  input_tokens: 756
  output_tokens: 536625
  cache_read_input_tokens: 18997705
  web_search_requests: 9
  web_fetch_requests: 0
  list_cost_usd: 5.36
  active_seconds: 3595.438
  evidence_check:
    evidence_files: 76
    cited_identifiers: 143
    cited_without_evidence: []
    quotes_checked: 102
    quotes_anchored: 102
    unanchored_quotes: []
  repair_rounds: 0
citation_count: 72
reference_validation:
  total_references: 144
  verified: 144
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 100
  quotes_valid: 71
  quotes_unsupported: 29
  unsupported_quote_references:
  - PMID:39766843
  - PMID:40862242
  - PMID:42934894
  - PMID:30358897
  - PMID:34627331
  quotes_not_checkable: 2
  relevance_assessed: 144
  on_topic: 64
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 100
  verified: 46
  not_found: 0
  obsolete: 0
  unverifiable: 54
  confabulation_rate: 0.0
  labels_checked: 19
  labels_matching: 17
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0009340
    reported_labels:
    - a very rare condition
    - MONDO
    - hemolytic anemia due to hexokinase deficiency
    - Approximately 20 cases of this condition have been described to date
    ontology_label: non-spherocytic hemolytic anemia due to hexokinase deficiency
  - term_id: HP:0011031
    reported_labels:
    - Iron overload
    ontology_label: Abnormality of iron homeostasis
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - UniProt
  - MIM
  - GeneID
  - ClinVar
  - MGI
  - Gene
  - NCBIGene
  - GARD
  - UMLS
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  claude_managed: 1
artifacts:
- filename: PLAN.md
  path: Non-spherocytic_Hemolytic_Anemia_Due_To_Hexokinase_Deficiency-deep-research-claude_managed_artifacts/PLAN.md
  media_type: text/plain
  source: claude_managed
  data_storage_id: file_01HoiuJbvKmYQxBrhUFozWP4
  description: null
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Non-spherocytic Hemolytic Anemia Due to Hexokinase Deficiency
- **MONDO ID:** MONDO:0009340 (if available)
- **Causal gene(s):** HK1
- **OMIM:** OMIM:235700
- **Synonyms:** anemia, congenital, nonspherocytic hemolytic, 5, hexokinase deficient; hemolytic anaemia due to hexokinase deficiency; hemolytic anemia due to hexokinase deficiency; hemolytic anemia, nonspherocytic, due to hexokinase deficiency; nonspherocytic hemolytic anaemia due to hexokinase deficiency; nonspherocytic hemolytic anemia due to hexokinase deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Non-spherocytic Hemolytic Anemia Due to Hexokinase Deficiency** covering all of the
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

# Non-spherocytic Hemolytic Anemia Due to Hexokinase Deficiency (HK1; MONDO:0009340; OMIM:235700): a disease knowledge-base review

## Introduction and scope

This review covers **non-spherocytic hemolytic anemia due to hexokinase deficiency** (MONDO:0009340; OMIM:235700; Orphanet ORPHA:90031; also called congenital nonspherocytic hemolytic anemia 5, CNSHA5). The **causal gene is *HK1*** (hexokinase 1; HGNC:4922; NCBI Gene 3098; UniProt P19367). The disease is an autosomal recessive red-cell glycolytic enzymopathy caused by homozygous or compound heterozygous *HK1* variants [OMIM:235700]. Most of these variants act on the erythroid-specific HK-R isoform, which is transcribed from an alternative erythroid promoter and first exon of *HK1* [PMID:10356311].

**Interpretation.** We researched the disease defined by the MONDO ID, OMIM number and gene given in the request. *HK1* also causes three unrelated disorders: Russe-type hereditary motor and sensory neuropathy (CMT4G/HMSNR), autosomal dominant retinitis pigmentosa 79 (p.Glu847Lys), and a dominant de novo neurodevelopmental disorder with visual defects. These appear only as distinct entities, for genotype–phenotype contrast and differential diagnosis. Hexokinase deficiency is ultra-rare (fewer than about 50 reported cases), and many template items have no disease-specific data. Where we used data on pyruvate kinase (PK), glucose-6-phosphate isomerase (GPI) or triosephosphate isomerase (TPI) deficiency, or on hereditary spherocytosis, they are labelled as comparators. Where the literature is silent, the report says so rather than extrapolating. Evidence type (human clinical, model organism, in vitro, computational) is given throughout. Ontology IDs (HPO, GO, CL, UBERON, CHEBI, NCIT) are suggestions for curation, not citations.

**Methods.** We split the template into 10 sub-questions (see PLAN.md). Retrieval agents saved each source's text as an evidence file in `citations/`, with a findings card of verbatim quotes. A second round filled the gaps (identifiers, HK1 gene records, further case reports) and audited every PMID, PMCID and DOI against PubMed. A script checked every direct quotation in this report: each one appears character-for-character in the evidence file of the source it cites.

**Summary of findings.**
- **Identity and frequency.** Orphanet gives a prevalence below 1 in 1,000,000. Case counts grow with the date of the source: 17 families (2000), 24 patients (2016), about 37 cases (2024) and fewer than 50 (2026). Expressivity varies widely. In the 37-case review, 41% had severe, often transfusion-dependent anemia, 24% had mild chronic hemolysis and 16% were compensated or asymptomatic [PMID:39766843].
- **Phenotype.** In that review, jaundice was reported in 32% of cases, splenomegaly in 30% and psychomotor developmental delay in 24%. Gallstones, fetal hydrocephalus or fetal death, and (in older reports) malformations and latent diabetes are rarer.
- **Genetics.** About 14 distinct pathogenic lesions are described. They include promoter variants (c.-193A>G; an upstream duplication, possibly a South Asian founder allele), missense variants (HK Utrecht p.Thr680Ser, p.His867Tyr, p.Thr905Lys, p.Gly265Arg), nonsense p.Arg12Ter, splice variants, and the HK Melzo deletion. *HK1* is strongly constrained against loss of function in gnomAD.
- **Mechanism.** Reduced HK-R amount or affinity limits the first step of red-cell glycolysis. This leads to ATP depletion, low 2,3-bisphosphoglycerate with increased hemoglobin–oxygen affinity, and impaired pentose-phosphate/glutathione defence. Hemolysis follows, together with premature removal of ageing red cells.
- **Diagnosis.** The enzyme assay is easily confounded by reticulocytosis and transfusion, and one patient with a kinetic defect had normal HK activity. Promoter and non-coding variants can escape coding-only gene panels, so genome-wide or promoter-inclusive sequencing matters.
- **Treatment and prognosis.** Treatment is supportive only: transfusion, iron chelation, splenectomy (with variable benefit), and a single reported allogeneic bone-marrow transplant. No disease-specific drug, trial, gene therapy or survival statistics exist.
- **Animal models.** The only animal model with a matching phenotype is the spontaneous *downeast anemia* (dea) mouse, which carries a transposon insertion in *Hk1* [PMID:11783948].

## 1. Disease Information

**Non-spherocytic hemolytic anemia due to hexokinase deficiency** (MONDO:0009340; OMIM:235700, CNSHA5) is a very rare, autosomal recessive red-cell enzymopathy. The causal gene is **HK1** (hexokinase 1; HGNC:4922; UniProt P19367). OMIM states the disease "is caused by homozygous or compound heterozygous mutation in the HK1 gene (142600)" [OMIM:235700]. UniProt annotates it as having hemolytic anemia as the predominant feature, with decreased red-cell hexokinase activity [UniProt:P19367].

The information in this entry comes from aggregated disease-level resources (MONDO, Orphanet, OMIM, MeSH, UniProt, gnomAD, HPO annotations) and published case reports, case series and reviews. It does not come from electronic health record (EHR) data.

### Overview

MONDO describes the disease as "a very rare condition" [MONDO:0009340]. It is characterised mainly by severe, chronic hemolysis beginning in infancy [MONDO:0009340]. Orphanet likewise records autosomal recessive transmission with severe hemolysis appearing in infancy [ORPHA:90031]. MONDO and the OMIM-derived description say that its signs are "very similar to those of pyruvate kinase deficiency but anemia is generally more severe" [MONDO:0009340; OMIM:235700]. Some affected individuals have reportedly had additional abnormalities, including multiple malformations, panmyelopathy and latent diabetes [MONDO:0009340]. Their frequency is not given in the cards.

Kanno's 2000 review calls hexokinase deficiency "a rare red cell enzyme deficiency associated with hereditary non-spherocytic haemolytic anaemia" [PMID:10916679]. The red cell depends on the Embden-Meyerhof pathway for high-energy phosphate. Glycolytic enzymopathies in general shorten red-cell survival and cause hemolytic anemia [PMID:16051738]. These two points are general review statements about red-cell glycolytic enzymopathies. They are not hexokinase-specific findings.

Hexokinase deficiency was first linked to hereditary nonspherocytic hemolytic anemia in 1967: "Hexokinase deficiency in human red blood cells was first linked to hereditary nonspherocytic hemolytic anemia by Valentine et al. in 1967" [PMID:39766843]. The original paper is Valentine et al., NEJM 1967 [PMID:6015552]. Only its title was available to the review team. OMIM's summary of that report describes a child with anemia present from birth and deficient red-cell hexokinase [OMIM:235700].

HK1 is a 917-amino-acid protein with two hexokinase domains (residues 16..458 and 464..906). It has an erythrocyte-specific isoform, isoform 2 ("Erythrocyte, R"), which differs from the common isoform in residues 1..21 [UniProt:P19367].

### Key identifiers

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0009340 | [MONDO:0009340] |
| OMIM | 235700 (CNSHA5); gene HK1 = 142600 | [OMIM:235700] |
| Orphanet | ORPHA:90031 | [ORPHA:90031] |
| MeSH | Supplementary concept C562995, "Hexokinase Deficiency Hemolytic Anemia" (term T801971) | [MESH:C562995] |
| MedGen | 461693 | [MONDO:0009340] |
| GARD | 0003672 | [MONDO:0009340] |
| DOID | 0051006 | [MONDO:0009340] |
| UMLS | C3150343 | [MONDO:0009340] |
| Gene | HK1; Ensembl ENSG00000156515; NCBI Gene 3098; UniProt P19367 | [ENSEMBL:ENSG00000156515; UniProt:P19367] |
| Reactome | R-HSA-5619056, "Defective HK1 causes hexokinase deficiency" | [UniProt:P19367] |

The MeSH record is type SCR_Disease. It was introduced on 2012-11-05 and last updated on 2013-11-06. It maps preferentially to descriptor D000743 (label not in the retrieved text) and is also mapped to D006593Q000172 [MESH:C562995]. Orphanet maps the disease to ICD-10 D55.2 (anaemia due to disorders of glycolytic enzymes), recorded as "ICD-10: D55.2 (Orphanet mapping: NTBT, narrower than the targeted code)" [ORPHA:90031]; i.e., D55.2 is a broader category that also covers other glycolytic enzymopathies. An ICD-11 code was not verified by the review team.

### Synonyms and alternative names

- non-spherocytic hemolytic anemia due to hexokinase deficiency (MONDO label) [MONDO:0009340]
- anemia, congenital, nonspherocytic hemolytic, 5, hexokinase deficient (OMIM-style title; "CNSHA5") [MONDO:0009340; OMIM:235700]
- hemolytic anemia due to hexokinase deficiency [MONDO:0009340]
- hexokinase deficiency hemolytic anemia (also the MeSH label) [MONDO:0009340; MESH:C562995]
- HK deficiency; hereditary nonspherocytic hemolytic anemia with hexokinase deficiency [PMID:10916679; PMID:6015552]

### Related but distinct HK1 diseases

UniProt lists three other HK1-associated diseases: autosomal recessive Russe-type hereditary motor and sensory neuropathy (HMSNR, MIM:605285), autosomal dominant retinitis pigmentosa 79 (RP79, MIM:617460), and a neurodevelopmental disorder with visual defects and brain anomalies (NEDVIBA, MIM:618547) [UniProt:P19367]. These are separate disease entities. They are not covered in this entry.

### Ontology suggestions

HPO annotations on OMIM:235700 include Nonspherocytic hemolytic anemia (HP:0001930), Jaundice (HP:0000952), Splenomegaly (HP:0001744), Cholelithiasis (HP:0001081), Reticulocytosis (HP:0001923), Congenital onset (HP:0003577), Reduced erythrocyte hexokinase activity (HP:6000559) and Autosomal recessive inheritance (HP:0000007) [OMIM:235700]. Frequency terms are given for only a few entries (1/1) [OMIM:235700].
## 2. Etiology

### Causal factors

Non-spherocytic hemolytic anemia due to hexokinase deficiency (MONDO:0009340; OMIM:235700; autosomal recessive, HP:0000007) is caused by biallelic germline loss-of-function variants in HK1 (HGNC:4922). UniProt annotates it as autosomal recessive, with hemolytic anemia as the predominant feature and decreased red-cell hexokinase activity [UniProt:P19367; MIM:235700]. A 2024 report states that "Hexokinase (HK) deficiency is a rare autosomal recessive inherited metabolic disorder that manifests itself as nonspherocytic hemolytic anemia." [PMID:39766843]. Patients are homozygous or compound heterozygous for coding, splice, promoter or other non-coding HK1 variants (Section 4). Evidence is human clinical and in vitro.

Mechanism. Hexokinase catalyses the first step of glycolysis, and "Hexokinase (HK) is a key enzyme of glycolysis, the only metabolic pathway able to provide the red blood cell with ATP." [PMID:27282571]. Red cells carry two products of the one gene, ubiquitous HKI and erythroid-specific HKR. HKR is the major form in the youngest red cells, with a half-life of about 10 days against about 66 days for HKI (in vitro, human red cells) [PMID:2297576]. In recombinant enzyme, the HK-Melzo Leu529Ser substitution abolished catalytic activity and the 96 bp deletion on the other allele caused a "drastic reduction" [PMID:9197463]. Multi-omic profiling of a p.Arg12Ter patient showed "disruption of glycolysis, the pentose phosphate pathway, and glutathione metabolism, accompanied by ATP depletion, impaired antioxidant defenses, susceptibility to oxidative challenge, and ongoing hemolysis." [PMID:42934894]. Hemolysis thus appears to reflect energy failure plus impaired redox defence. Total activity is not the only determinant: a severely affected p.His867Tyr homozygote had normal HK activity but reduced ATP affinity [PMID:38415930].

### Genetic risk factors

*Causal variants.* See Section 4. Genotype influences severity: four patients ranged "from mild chronic haemolytic anaemia to severe infantile-onset transfusion-dependent anaemia" [PMID:38415930]. Three had mild disease from promoter variant c.-193A>G combined with an intragenic variant [PMID:38415930].

*Modifier gene UGT1A1 (Gilbert syndrome).* A 10-year-old girl with a novel HK1 c.790G>A (p.Gly265Arg) variant was also homozygous for UGT1A1 (TA)7. She had neonatal jaundice, total bilirubin 3.56 mg/dL and gallbladder deposits, with mild chronic hemolysis and no anemia [PMID:39766843]. "To date, only two other cases of a coincidence of Gilbert syndrome and hexokinase deficiency have been described by Koralkova P et al. in 2016" [PMID:39766843]. This is a three-case observation; no cohort has tested UGT1A1 as a modifier in HK deficiency. A Nepali Gilbert cohort (75 patients) showed bilirubin rising with UGT1A1 c.-3279T>G dosage but excluded hemolysis patients, so it is Gilbert-only comparator data [PMID:41973709]. No other modifier genes are reported in the cards.

*Common HK1 variants (population level; not shown to modify HK deficiency).* In GWAS of non-deficient people, rs7072268 associated with HbA1c (P = 6.4 x 10^-9; 14,618 women, replicated in 455) [PMID:19096518]. Its T allele lowered hemoglobin (-0.054 g/dl) and "The T allele also increases risk for anemia (836 cases; odds ratio 1.13; P = 0.018)." [PMID:19651813]. HK1 rs16926246 gave P = 3.1 x 10^-54 for HbA1c in 46,368 adults, the strongest of 10 loci [PMID:20858683]. A Danish study found a type 2 diabetes odds ratio of 1.11, but after Bonferroni correction only HbA1c and fasting cholesterol remained associated [PMID:21781351]. In 12,758 REDS donors, HK1 variants rs10762276 (positive) and rs7904932 (negative) showed weak associations with osmotic hemolysis [PMID:42934894].

*Family history and consanguinity.* Inheritance is autosomal recessive. Two probands had first-cousin parents: a 4.5-year-old girl with p.Thr905Lys [PMID:33361148] and a South Asian boy with an upstream HK1 promoter duplication [PMID:40862242].

### Environmental factors and gene-environment interactions

No environmental cause is reported; environment acts on hemolysis in genetically deficient cells. The 37-patient review states that "Severe manifestation is more likely when hexokinase activity is critically reduced, when triggers such as infections or oxidative stress exacerbate hemolysis, or splenic hyperactivity worsens anemia and hemolysis." [PMID:39766843]. This is an authors' statement, not a controlled trigger study. One proband "was well till 3 months of her age post an episode of diarrhoea when she was noted to be severely anaemic and requiring regular transfusions." [PMID:33361148]; causation is not shown. Omic data support an oxidative mechanism, with impaired antioxidant defences in the p.Arg12Ter individual [PMID:42934894]. The cards name no drug or food triggers.

*Population-level epistasis.* In 3,778 nondiabetic LLFS participants (computational plus human cohort), HK1-rs17476364 interacted with GCK (rs2971670, rs4607517) and G6PC2 (rs560887) variants for HbA1c, and "All epistatic interactions between HK1 and GCK, and between HK1 and G6PC2 were replicated at p < 0.05 in at least one of two large independent studies (namely, Framingham Offspring Study; Health and Retirement Study)." [PMID:43028043].

### Protective factors

No protective factor is established. "Management of HK deficiency is variable with some patients spontaneously improving and some responding to splenectomy." [PMID:40862242]. A p.Arg12Ter homozygote was described as currently asymptomatic through compensatory erythropoiesis [PMID:42934894]. These are clinical observations, not identified protective factors.
## 3. Phenotypes

Evidence base: almost all phenotype data are human case reports and small series. The only cohort-level numbers come from a literature review of 37 patients (Bartnik 2024), so percentages below are descriptive and carry ascertainment bias. HPO annotations for this disease are sparse. Only three entries carry a frequency, each 1/1 [OMIM:235700]. No quality-of-life instruments or patient-reported outcome data were found on the cards.

### Summary table

| Phenotype | Type | Onset / course | Frequency | Suggested HPO term |
|---|---|---|---|---|
| Nonspherocytic hemolytic anemia | lab abnormality / sign | congenital or infantile; chronic; mild to severe | severe 15/37 (41%); mild chronic 9/37 (24%); compensated or asymptomatic 6/37 (16%); severity unknown 7/37; HPO 1/1 | Nonspherocytic hemolytic anemia (HP:0001930) |
| Reticulocytosis | lab abnormality | with hemolysis | no frequency; case values only | Reticulocytosis (HP:0001923) |
| Jaundice / neonatal hyperbilirubinemia | sign / lab abnormality | neonatal in some | jaundice 12/37 (32%); HPO 1/1 | Jaundice (HP:0000952); Neonatal hyperbilirubinemia (HP:0008282) |
| Splenomegaly | sign | variable | 11/37 (30%) | Splenomegaly (HP:0001744) |
| Cholelithiasis | sign | later; "less common" | no count | Cholelithiasis (HP:0001081) |
| Transfusion dependence | clinical course | infancy in severe cases | included in the 15/37 severe | label only (no ID given) |
| Fetal hydrops / fetal death | sign | prenatal | no frequency | Hydrops fetalis (HP:0001789) |
| Fetal hydrocephalus | sign | prenatal | no frequency | Hydrocephalus (HP:0000238) |
| Psychomotor developmental delay | sign | infancy | 9/37 (24%) | Global developmental delay (HP:0001263) |
| Fatigue | symptom | any | "less common", no count | Fatigue (HP:0012378) |
| Iron overload | lab abnormality / complication | after transfusion | no HK-specific data | Iron overload (HP:0011031) |
| Multiple malformations, panmyelopathy, latent diabetes | signs | not specified | no frequency | labels only |
| Thrombocytopenia | lab abnormality | birth (single patient) | 1 patient | Thrombocytopenia (HP:0001873) |
| Increased blood oxygen affinity | lab abnormality | not stated | 1 patient | label only |
| Reduced erythrocyte hexokinase activity | lab abnormality | congenital | 1/1 (HPO) | Reduced erythrocyte hexokinase activity (HP:6000559) |

### Hemolytic anemia, reticulocytosis, transfusion dependence

Hemolytic anemia is the defining sign. MONDO describes a "very rare condition" mainly of severe chronic hemolysis beginning in infancy [MONDO:0009340]. OMIM notes "Signs and symptoms of hexokinase deficiency are very similar to those of pyruvate kinase deficiency but anemia is generally more severe." [OMIM:235700]. That is a comparison with another disease, not HK-specific frequency data. The review of 37 patients found "Of the thirty-seven patients reviewed, the fifteen of them (41%), had a severe form of hemolytic anemia, often requiring continuous blood transfusions." [PMID:39766843]. It also found 9 (24%) mild chronic, 6 (16%) compensated or asymptomatic and 7 of unknown severity [PMID:39766843]. Severity is therefore a spectrum. A four-patient series likewise reported phenotypes that "varied from mild chronic haemolytic anaemia to severe infantile-onset transfusion-dependent anaemia." [PMID:38415930].

Reported severe cases give an idea of onset and course:
- A 4.5-year-old Indian girl (homozygous c.2714C>A, p.Thr905Lys) was "well till 3 months of her age post an episode of diarrhoea when she was noted to be severely anaemic and requiring regular transfusions." [PMID:33361148]
- A South Asian boy had hematocrit 25% and platelets 49,000/µL at birth. He started monthly transfusions at 3 months and had a splenectomy at 3 years for hypersplenism. On transfusion he had "reticulocytes of 15%–20% and hemoglobin of 9–9.5 g/dL" until about age 6 years [PMID:40862242].
- In a milder index patient (10-year-old girl, c.790G>A p.Gly265Arg, also UGT1A1 (TA)7 homozygous), reticulocytes were 3.4–4.23%, and there was mild chronic hemolysis without anemia [PMID:39766843].

Reticulocytosis is annotated in HPO without a frequency [OMIM:235700]. A single-patient omics study (p.Arg12Ter) reported reticulocytosis with "ongoing hemolysis" and altered redox and membrane features [PMID:42934894].

Trigger: the review's authors state that severe manifestation is more likely when HK activity is critically reduced, with infection or oxidative stress as triggers, or when splenic hyperactivity worsens hemolysis [PMID:39766843].

### Jaundice, splenomegaly, cholelithiasis

In the 37-patient review "jaundice was observed in twelve patients (32%) and spleen enlargement in eleven of them (30%), and psychomotor developmental delay was seen in nine patients (24%)." [PMID:39766843]. "Other less common symptoms presented by patients with hexokinase deficiency included fatigue and cholelithiasis." [PMID:39766843]. The review gave no counts for these. HPO lists Jaundice at 1/1 (from PMID:7655856), and Splenomegaly, Cholelithiasis, Hyperbilirubinemia and Cholecystitis without frequency [OMIM:235700]. In the 10-year-old index patient, jaundice dated from the neonatal period (total bilirubin 3.56 mg/dL) and ultrasound showed small gallbladder deposits [PMID:39766843]. Only two earlier Gilbert plus HK deficiency cases are known, both with jaundice, mild hemolysis and normal hemoglobin [PMID:39766843]. Splenomegaly or hypersplenism led to splenectomy in the Kilich patient [PMID:40862242]. Splenectomy was done in 22% of patients with severe disease "with good results" in most, though some still needed transfusions [PMID:39766843].

### Prenatal and neurodevelopmental features

The review lists fetal hydrocephalus among severe presentations [PMID:39766843]. Authors of the Thr905Lys report note "some exceptional cases showing psychomotor/mental retardation and fetus death" [PMID:33361148]. Kilich and colleagues state that AR HK1 deficiency presents with "neonatal or fetal presentation" [PMID:40862242]. HPO has no entries for hydrops fetalis, psychomotor retardation or iron overload [OMIM:235700]. Hydrops fetalis is therefore not supported by the cards as a documented HK feature; the cards say only "fetus death" and fetal hydrocephalus. Developmental outcome is heterogeneous. The Thr905Lys proband had developmental delay [PMID:33361148]. The Kilich boy, despite severe anemia, "had normal growth and development as defined by meeting developmental milestones." [PMID:40862242]. A Romani family with HK1 haemolytic anaemia and a neurological phenotype also carried a separate CEP290 Meckel-Gruber cause, so HK1 attribution of the neurological signs is not established [PMID:34532855]. HMSN-Russe/CMT4G, retinitis pigmentosa 79 and a neurodevelopmental disorder are annotated as distinct HK1 diseases and are not part of this phenotype set [UniProt:P19367].

### Other features

OMIM states "Some affected individuals reportedly have had various abnormalities in addition to NSHA including multiple malformations, panmyelopathy, and latent diabetes." [OMIM:235700]. No frequencies are given. Iron overload has no HK-specific frequency on the cards. Management of severe cases includes "multiple blood transfusions followed by iron chelation therapy" [PMID:39766843]. As a comparator only, a review of congenital hemolytic anemias in general reported iron overload in 40% of patients in a cardiac and hepatic MRI study [PMID:34627331]. That figure is not HK data.

Increased hemoglobin oxygen affinity: "The blood of a patient with a deficiency of hexokinase in the red cells and a decreased concentration of 2, 3-diphosphoglycerate in the red cells showed an increased affinity for oxygen" [PMID:5794393]. This is one patient (human clinical, 1969), contrasted with a pyruvate kinase-deficient patient who had decreased affinity.

Diagnostic note: an HK1 variant (c.2599C>T, p.His867Tyr) gave normal HK activity but reduced ATP affinity in a severely affected patient, so "kinetic studies should be considered" [PMID:38415930].

### Counts of reported patients differ

Review counts differ: "approximately 37 cases" [PMID:39766843], "only 24 patients" [PMID:27282571], fewer than 30 cases [PMID:40862242], and about 20 cases in OMIM [OMIM:235700]. Frequencies in the 37-case review are therefore approximate.
## 4. Genetic/Molecular Information

### Gene and isoforms

The causal gene is HK1 (HGNC:4922; NCBI Gene 3098 [GeneID:3098]; OMIM 142600 [MIM:142600]; Ensembl ENSG00000156515 [ENSEMBL:ENSG00000156515]). The protein is UniProt P19367 (HXK1_HUMAN, 917 amino acids) [UniProt:P19367]. The gene lies on chromosome 10: gnomAD v4 (GRCh38) places the promoter variant at 10-69288692 [ENSEMBL:ENSG00000156515], and a 2024 report gives chr10:71129298 for a coding variant (build not stated) [PMID:39766843]. The cards give no cytogenetic band. Exon count: "The HKI gene consisted of 19 exons." [PMID:10356311]. The gene spans over 67 kb (in vitro, human genomic library) [PMID:10356311].

The protein has two hexokinase domains (residues 16..458 and 464..906); catalytic activity lies at the C-terminus and regulation at the N-terminus. HK1 is inhibited by glucose 6-phosphate and sits on the outer mitochondrial membrane [UniProt:P19367]. Suggested ontology terms: hexokinase activity (GO:0004396), glycolytic process (GO:0006096), mitochondrial outer membrane (GO:0005741), erythrocyte (CL:0000232), D-glucose (CHEBI:17634), ATP (CHEBI:15422).

### Erythroid isoform HK-R and promoter

UniProt lists four isoforms; isoform 2 (Erythrocyte, R) is erythrocyte-specific and differs from the common form in residues 1..21 [UniProt:P19367]. HKR arises from the HK1 gene by an alternate promoter and splicing: "The first HKR exon was located 3 kb 5' of the first HKI exon." [PMID:10356311]. The HKR cDNA is identical to HKI except for a unique 5' end. The HKR promoter has no canonical TATA box and an inverted GATA motif at nt -177. Erythroid-specific activity maps to nt -275 to -107, and the study "identified GATA-1 as one of the interacting proteins." [PMID:10356311]. This is in vitro work with no patient data. HKR is not mitochondrial and is not found in white cells [PMID:2297576].

### Reported variants in HK deficiency

HGVS is given as reported. Numbering differs between papers: Bianchi used a different cDNA numbering, Devooght, Koralkova and Ukonmaanaho use c. numbers, and some reports use NM_033496 rather than NM_000188.3.

| Name / variant | Type; zygosity | Functional consequence | Source |
|---|---|---|---|
| HK Melzo: T1667>C (p.Leu529Ser; ClinVar c.1586T>C) plus 96 bp deletion (cDNA nt 577-672) | Missense plus in-frame deletion; double heterozygote | Recombinant Leu529Ser: complete loss of catalytic activity; deletion: drastic reduction | [PMID:7655856; PMID:9197463; ClinVar:VCV000014916] |
| HK Utrecht: c.2039C>G, p.Thr680Ser (exon 15) | Missense; homozygous | Active-site residue; altered kinetics, notably Mg(2+)-ATP binding | [PMID:12393545; ClinVar:VCV000055851] |
| c.-193A>G (with -373A>C in cis) | Promoter; paternal allele, compound heterozygous | Promoter activity 8% in K562 reporter; c-jun/AP-1 binding lost | [PMID:19608687] |
| c.278G>A, p.Arg93Gln (exon 3) | Missense with splicing effect; maternal allele | Compromised pre-mRNA processing of HK1 and red-cell HK | [PMID:19608687] |
| c.-193A>G plus intragenic variant | Promoter plus intragenic; 3 of 4 patients | Mild chronic hemolysis | [PMID:38415930] |
| c.2599C>T, p.His867Tyr | Missense; homozygous in a severe patient | Normal HK activity but reduced ATP affinity | [PMID:38415930; PMID:27282571] |
| c.1799C>T, p.Thr600Met | Missense; zygosity not on card | Pathogenic by biochemical and 3D structural analysis | [PMID:27282571] |
| c.873-2A>G | Splice acceptor; zygosity not on card | Affects pre-mRNA processing; confirmed at protein level | [PMID:27282571] |
| c.493-1G>A | Splice acceptor; zygosity not on card | Consequence not stated on card | [PMID:27282571] |
| c.2714C>A, p.Thr905Lys (exon 18) | Missense; homozygous | In silico damaging, conserved residue; severe anemia with developmental delay | [PMID:33361148] |
| c.790G>A, p.Gly265Arg (exon 7; NM_033496) | Missense; zygosity not on card | Absent from gnomAD and ClinVar; with UGT1A1 (TA)7 homozygosity | [PMID:39766843] |
| NM_033496.3:c.34C>T, p.Arg12Ter (rs756166032) | Nonsense in HK1-R-specific region; homozygous | Predicted complete loss of HK1-R; ATP depletion, oxidative susceptibility | [PMID:42934894] |
| Duplication upstream of red-cell promoter (HGVS not on card) | Promoter-region duplication; zygosity not on card | Aberrant expression from the promoter, persistence of the RBC isoform | [PMID:40862242] |
| Nonsense variant (variant not retrievable) | Nonsense | Title-level only; the title cites "ambiguity due to multiple Isoforms" [PMID:31119733] | [PMID:31119733] |

Two further truncating variants were novel in the 2024 series but are not named on the card [PMID:38415930]. As of that report "only 12 different disease-associated variants identified" [PMID:38415930]. ClinVar lists c.281G>A (p.Arg94Gln), Pathogenic/Likely pathogenic [ClinVar:VCV001438859], and c.497_591+1del, Pathogenic [ClinVar:VCV000014915]. The cards do not state whether these are the Devooght p.Arg93Gln and Melzo deletion under other numbering. The Melzo deletion was never found in 14 normal cDNAs, and the Leu529Ser substitution was absent from 10 controls [PMID:7655856]. A caveat from the Utrecht study is that the patient enzyme kinetics "contradict those obtained from a recombinant mutant brain hexokinase-I with the same Thr680Ser substitution." [PMID:12393545].

### ClinVar classification

ClinVar holds 974 HK1 records. Germline counts are 478 uncertain significance, 338 likely benign, 25 pathogenic, 23 likely pathogenic and 32 conflicting [ClinVar:VCV000014915]. These are gene-wide, submitter-level counts covering all HK1 diseases. Records with hexokinase deficiency as trait include Pathogenic c.1586T>C (p.Leu529Ser), c.2039C>G (p.Thr680Ser) and c.497_591+1del; Likely pathogenic c.1A>T (p.Met1Leu, NM_001358263.1; start-codon loss) [ClinVar:VCV001685345] and c.1114C>T (p.Gln372Ter), whose traits include CMT4G [ClinVar:VCV004845902]; uncertain-significance c.2498T>C (p.Leu833Pro) [ClinVar:VCV003359004]; and conflicting c.2551_2563del (p.Leu851fs) [ClinVar:VCV001695712]. Trait labels are unreliable. Intronic c.2219+27T>C is Benign yet lists hexokinase deficiency [ClinVar:VCV001285349], and p.Ser445Leu (Pathogenic/Likely pathogenic) lists RP79, NEDVIBA, hexokinase deficiency and autism [ClinVar:VCV000421007].

### Population frequency and constraint

In gnomAD v4 HK1 is strongly constrained for loss of function: "Constraint (gnomad_constraint): exp_lof=91.59; obs_lof=28; oe_lof=0.3057; pLI=0.99998" [ENSEMBL:ENSG00000156515]. Across transcripts it lists 64 frameshift, 30 stop-gained, 27 splice-donor and 19 splice-acceptor records among 5,405. p.Arg12Ter has 31 exome alleles of 1,461,826 and 2 genome alleles of 152,184, with no homozygotes [rs756166032]. Haiman gives a MAF of 0.005%, higher than the gnomAD figure of about 2e-5 [PMID:42934894]. The promoter variant c.-193A>G is called common in the 2024 series [PMID:38415930], yet shows exome AC=0 of 1,433,014 in this gnomAD query [ENSEMBL:ENSG00000156515]. The duplication upstream of the red-cell promoter occurs in eight gnomAD heterozygotes, six South Asian: "Two very similar duplications have been reported in GnomAD in the heterozygous state in eight individuals, six of whom were of South Asian ancestry, suggesting a possible founder effect." [PMID:40862242] The authors give a frequency of 0.6% and support carrier screening. The splice-acceptor-annotated c.-66-1G>A (rs57118523) has genome AF 0.0215 and 351 homozygotes; its clinical relevance is not established [rs57118523].

### Germline origin, functional consequences and modifiers

All reported variants are germline, constitutional and biallelic; no somatic role or mosaicism is reported. Consequences include catalytic loss (Leu529Ser), altered ATP binding (Thr680Ser, His867Tyr), aberrant splicing, and reduced erythroid transcription (promoter activity 8%) [PMID:9197463; PMID:12393545; PMID:38415930; PMID:19608687]. Authors propose that "reduced erythroid transcription of HK1 together with aberrant splicing of both hexokinase-1 and red cell specific-hexokinase results in hexokinase deficiency and mild chronic hemolysis." [PMID:19608687]. Normal HK activity does not exclude disease [PMID:38415930]. Thermolability data are not on the cards. Modifier evidence is limited to UGT1A1 (TA)7 co-inheritance in three Gilbert patients [PMID:39766843] and population-level HK1 red-cell-trait variants (Section 2).

*Epigenetic information:* none reported for HK deficiency. *Chromosomal abnormalities:* none reported for HK deficiency. Large non-coding deletions at this locus have been linked to congenital hyperinsulinemia, a distinct condition [PMID:40862242].

### Genotype-phenotype context: distinct HK1 diseases

Distinct entities with their own OMIM entries are CMT4G/HMSN-Russe (MIM:605285), RP79 (MIM:617460) and NEDVIBA (MIM:618547) [UniProt:P19367]. Variants causing isolated hemolytic anemia lie typically in the catalytic domain, whereas neurologic phenotypes are typically in the regulatory domain [PMID:40862242].

- **CMT4G.** A recessive G>C change in alternative untranslated exon AltT2, in complete linkage disequilibrium with an adjacent intronic G>A, was heterozygous in 5/790 controls [PMID:19536174]. Patient hexokinase activity showed no difference from controls: "Hexokinase activity measurement and immunohistochemistry of the peripheral nerve showed no difference between patients and controls." [PMID:19536174]. A later study of 25 patients found reduced VDAC-HK1 interaction [PMID:38673950].
- **RP79.** Dominant c.2539G>A, p.Glu847Lys, in a Louisiana family and four more families sharing a 450-kb haplotype (founder) [PMID:25190649]. "Biochemical assays showed that the E847K mutation does not affect hexokinase enzymatic activity or the protein stability" [PMID:25316723]. It accounts for 97% of 30 patients with HK1 retinal disease [PMID:40163632].
- **NEDVIBA.** Seven patients from six families carried four de novo N-terminal missense variants; red-cell hexokinase activity was normal in two [PMID:30778173].
- **Overlap.** A Romani family had HK1 hemolytic anemia with a neurological phenotype and a co-existing CEP290 Meckel-Gruber cause [PMID:34532855].
## 5. Environmental Information

### Genetic aetiology; no environmental cause known

Hexokinase (HK) deficiency is an inherited, autosomal recessive red-cell enzymopathy caused by biallelic *HK1* variants (UniProt annotation: autosomal recessive disease with "hemolytic anemia as the predominant clinical feature" [UniProt:P19367]). Reviews of red-cell glycolytic enzymopathies state: "By far the majority of these enzymopathies are hereditary in nature." [PMID:16051738] The cards report no toxin, drug, dietary, occupational or lifestyle factor that causes HK deficiency, and none that modifies its penetrance. This reflects the available evidence, not a demonstrated absence. Case reports describe affected children of consanguineous (first-cousin) parents, consistent with a purely genetic origin (human case reports) [PMID:33361148; PMID:40862242].

### Infection and oxidative stress as triggers of exacerbation (human case-level evidence, limited)

Evidence for infection-associated onset in HK deficiency is anecdotal. In one Indian family, the proband with homozygous *HK1* c.2714C>A (p.Thr905Lys) "was well till 3 months of her age post an episode of diarrhoea when she was noted to be severely anaemic and requiring regular transfusions." [PMID:33361148] This is a temporal association in a single patient; causality and pathogen are not established.

A literature review of HK-deficient patients states that "Severe manifestation is more likely when hexokinase activity is critically reduced, when triggers such as infections or oxidative stress exacerbate hemolysis, or splenic hyperactivity worsens anemia and hemolysis." [PMID:39766843] This is the authors' general statement, not a quantified finding. In the multi-omic study of an individual with *HK1* p.Arg12Ter, red cells showed susceptibility to oxidative challenge (in vitro omics, one individual) [PMID:42934894]. This is mechanistic support for oxidative stress as a plausible stressor; no clinical oxidant-drug trigger is documented on the cards.

### Comparators from other diseases (not HK-deficiency evidence)

**Parvovirus B19 aplastic crisis (hereditary spherocytosis comparator).** In a retrospective Czech cohort of 23 children with hereditary spherocytosis, parvovirus B19-induced aplastic crisis produced a mean haemoglobin of 4.93 g/dL (range 2.9-7.4) and mean transfusion requirement of 2.74 red-cell units [PMID:42174500]. No parvovirus B19 aplastic crisis in HK deficiency is documented on the cards. Whether HK-deficient patients are similarly vulnerable is an untested extrapolation.

**Pregnancy (pyruvate kinase deficiency comparator).** In PK deficiency, a case report described "increased hemolysis during pregnancy, requiring blood transfusions before and after delivery, and complicated by severe preeclampsia at term" [PMID:7360448]. A two-patient series reported hematocrit as low as 19.0% in a patient without prior splenectomy, with overall "good maternal-fetal outcomes" [PMID:17267892]. Late-onset hemolysis in heterozygous PK-deficient women has been linked to pregnancy [PMID:2049468]. No pregnancy data for HK deficiency are on the cards.

### Not available

No data are available on geographic or climatic effects, diet, or occupational exposures in HK deficiency. No gene-environment interaction study has been reported on the cards.
## 6. Mechanism / Pathophysiology

### Ordered causal chain

Evidence type is marked per step: (H) human patient/clinical, (M) mouse, (V) in vitro, (C) computational, (I) inferred and not directly demonstrated.

1. Biallelic loss-of-function or hypomorphic *HK1* variants (erythroid promoter c.-193A>G; upstream tandem duplication; missense such as p.Thr680Ser and p.Thr905Lys; nonsense p.Arg12Ter; a 96 bp deletion; aberrant splicing) lead to reduced amount or abnormal kinetics of red-cell hexokinase (H, V) [PMID:19608687; PMID:40862242; PMID:12393545; PMID:33361148; PMID:42934894; PMID:9197463].
2. Reduced red-cell hexokinase results in reduced phosphorylation of glucose to glucose 6-phosphate, the entry step of glycolysis (I from enzyme function; the card set has no measured G6P values) [UniProt:P19367].
3. Impaired glycolysis leads to ATP depletion in HK1-deficient red cells (H, omics, one individual) [PMID:42934894]. Branch 3a: ATP shortfall leads, by inference, to failure of energy-dependent maintenance, cell swelling and removal; this is modelled but not demonstrated in patient cells (C, I) [PMID:10699493].
4. Branch 3b (2,3-BPG/oxygen affinity): decreased red-cell 2,3-diphosphoglycerate results in increased haemoglobin-oxygen affinity (left-shifted curve) (H, n=1 patient) [PMID:5794393]. The step from reduced glycolytic flux to low 2,3-DPG is inferred.
5. Branch 3c (pentose phosphate/glutathione): disrupted glycolysis, pentose phosphate pathway and glutathione metabolism lead to impaired antioxidant defences and susceptibility to oxidative challenge (H, omics) [PMID:42934894]; oxidised phospholipids accumulate (membrane remodelling) [PMID:42934894].
6. Branch 3d (red-cell age): HKR, the short-lived erythroid isoform, normally predominates in the youngest cells, so reduced HKR/HKI leads to an energy-poor older-cell population that is inferred to be cleared early (V, I) [PMID:2297576; PMID:2920177].
7. Metabolic, redox and membrane damage (branches 3a-3d) result in premature red-cell destruction (hemolysis), thought to occur via splenic sequestration (I); some patients respond to splenectomy (H) [PMID:40862242; PMID:39766843].
8. Hemolysis leads to chronic nonspherocytic hemolytic anemia, with reticulocytosis and, in the mouse, extensive tissue iron deposition (H, M) [PMID:11783948; PMID:42934894].
9. Erythropoietic stress leads to reticulocytosis with features of incomplete reticulocyte maturation (H, omics) [PMID:42934894].
10. Neurological branch: psychomotor developmental delay occurs in some patients (9 of 37 reviewed, 24%) (H) [PMID:39766843]. The mechanism linking red-cell HK deficiency to neurological features is not established; the Kilich report states non-hematologic conditions are generally due to distinct mutations [PMID:40862242].

### Molecular pathways

HK1 phosphorylates D-glucose and other hexoses to hexose 6-phosphate (EC 2.7.1.1); the annotation begins "Catalyzes the phosphorylation of various hexoses, such as D-" [UniProt:P19367]. It is an allosteric enzyme inhibited by its product glucose 6-phosphate [UniProt:P19367]. The red cell "depends solely on the anaerobic conversion of glucose by the Embden-Meyerhof pathway" [PMID:16051738]. The same review covers the Rapoport-Luebering shunt, which makes 2,3-DPG [PMID:16051738]. Suggested terms: glycolytic process (GO:0006096), glucose 6-phosphate metabolic process (GO:0051156), pentose-phosphate shunt (GO:0006098), glutathione metabolic process (GO:0006749), erythrocyte homeostasis (GO:0034101); KEGG glycolysis/gluconeogenesis (hsa00010), pentose phosphate pathway (hsa00030), glutathione metabolism (hsa00480). Reactome carries the pathway "Defective HK1 causes hexokinase deficiency (HK deficiency)." [UniProt:P19367] Pentose-shunt enzymopathy, exemplified by G6PD deficiency, is a separate disease class with oxidative hemolysis [PMID:2990276].

Upstream is the HK1 lesion and reduced G6P formation; downstream are ATP, 2,3-DPG and NADPH/glutathione-dependent defences. In a human in vitro study, maximal hexose monophosphate shunt activity "showed a significant correlation with hexokinase activity, but not with glucose-6-phosphate dehydrogenase activity in all but the youngest cells" [PMID:2612618]. This links HK activity to shunt capacity in normal red cells of different ages, not in HK-deficient patients.

### Protein dysfunction

UniProt lists 917 amino acids, two hexokinase domains (16..458 and 464..906) with catalysis at the C-terminus and regulation at the N-terminus; four isoforms, including erythrocyte-specific isoform 2 (named "Erythrocyte, R" [UniProt:P19367]). HKR is made from the HK1 gene by an alternate promoter; "The first HKR exon was located 3 kb 5' of the first HKI exon." [PMID:10356311] The erythroid-specific promoter region spans nt -275 to -107, and GATA-1 binds it [PMID:10356311] (in vitro). HKR "appeared to be unique to the RBC" [PMID:2297576], "was not a mitochondrial enzyme" [PMID:2297576], and "both forms behaved kinetically as HKI" [PMID:2297576]. HKR has a half-life of about 10 days in young cells, versus about 66 days for HKI [PMID:2297576]. The promoter variant -193A>G reduced promoter activity to 8% in reporter assays and disrupted c-jun binding to an AP-1 site (K562 cells, in vitro) [PMID:19608687].

Missense effects: Thr680 is a conserved active-site residue interacting with phosphate groups of ADP, ATP and G6P; the patient enzyme showed altered kinetics "notably with respect to Mg(2+)-ATP binding." [PMID:12393545] Contrary: "These kinetic properties contradict those obtained from a recombinant mutant brain hexokinase-I with the same Thr680Ser substitution." [PMID:12393545] In recombinant enzyme, Leu529Ser abolished catalytic activity completely, while the 96 bp deletion "causes a drastic reduction of the hexokinase activity." [PMID:9197463] Another contrary case: a severely affected patient homozygous for p.His867Tyr had normal HK activity but reduced ATP affinity, so activity assays alone can miss disease [PMID:38415930]. Separately, in a haematological-disorder cohort (26 patients, not specifically HK deficiency), hexokinase was normal or increased in unseparated cells but deficient in old cells in seven cases [PMID:4052331]. No HK thermolability data are on the cards, so thermolability is not supported here. In normal red cells, the electrophoretic band shifted with cell age, and "hexokinase from the 10% youngest cells was the most labile enzyme" [PMID:409574].

### VDAC/mitochondrial binding

HK1 localises to the mitochondrial outer membrane and interacts with VDAC1 [UniProt:P19367]. Molecular dynamics and cell experiments show HKI binds a membrane-buried glutamate of VDAC1/VDAC2 (C, V) [PMID:39930004]. In rabbit brain HK-I, mitochondrially bound enzyme escapes ubiquitin-dependent proteolysis whereas soluble enzyme is degraded (V, non-erythroid) [PMID:8003523]. Because HKR is not mitochondrial [PMID:2297576], the relevance of VDAC binding to HK deficiency in mature red cells is unestablished.

### Metabolic changes and multi-omics

In 31P-NMR of red cells from one HK-deficient patient (n=2 patients total with a PK comparator), "when the cells were deoxygenated, the concentration of ATP and 2,3-DPG fell." [PMID:2920177] Free Mg2+ was also much lower than normal despite near-normal Mg-binding metabolites; this may be a cell-age effect, since reticulocyte controls also had low free Mg2+ [PMID:2920177]. The same study noted that "the predominance of young cells masked the deficiency" [PMID:2920177]. The PK-deficient comparator had 2,3-DPG almost twice normal, the opposite pattern [PMID:2920177]. Measured G6P and glutathione concentrations in HK-deficient cells are not on the cards.

The multi-omic study (one individual with HK1 p.Arg12Ter plus REDS RBC-Omics population analyses) found disruption of glycolysis, pentose phosphate pathway and glutathione metabolism with ATP depletion [PMID:42934894]. Lipidomics showed increased oxidised phospholipids, lysophospholipids, oxylipins and triglycerides; metabolomics showed elevated acylcarnitines, TCA intermediates and polyamines; flow cytometry showed increased CD235a+CD71- mitochondria-positive erythrocytes; proteomics showed redox imbalance, altered proteostasis and mitochondrial protein enrichment [PMID:42934894]. The authors conclude "HK1 deficiency extends beyond impaired glycolysis and ATP depletion to encompass altered redox homeostasis" [PMID:42934894], qualifying a purely energy-based model. Population analyses linked HK1 variants to erythrocyte metabolism and osmotic hemolysis [PMID:42934894].

### Computational model

A glycolysis/ion-balance model found that, in hexokinase or pyruvate kinase deficiency, activities in patient erythrocytes "appeared to be close to the calculated critical values." [PMID:10699493] This contrasts with PFK, GPI, TPI or PGK deficiency, where activities were well above critical values and instability was proposed [PMID:10699493]. "The criterion for cell death was an increase in its volume to the level at which it is sequestrated from the circulation or is lysed." [PMID:10699493]

### Mouse model

The downeast anemia (dea) mouse has an ETn insertion in Hk1 intron 4, markedly reduced Hk1 expression with a larger transcript, and reduced HK activity in red cells, spleen and kidney, causing "severe hemolytic anemia with extensive tissue iron deposition and marked reticulocytosis" [PMID:11783948].

### Cell types and suggested terms

Erythrocyte (CL:0000232) and reticulocyte (CL:0000558); spleen (UBERON:0002106) as presumed clearance site (inferred). Metabolites: glucose (CHEBI:17234), D-glucose 6-phosphate (CHEBI:4170), ATP (CHEBI:30616), 2,3-bisphosphoglycerate (CHEBI:17720), glutathione (CHEBI:16856), magnesium(2+) (CHEBI:18420).

### Not available

Immune involvement in HK deficiency: none known (UniProt notes an innate-immunity role for HK1 in NLRP3 activation, not linked to this disease) [UniProt:P19367]. Epigenetic data: none reported. Transcriptomic, single-cell, spatial and CRISPR data: none on the cards.
## 7. Anatomical Structures Affected

Evidence type: the anatomical picture is inferred from human clinical reports, UniProt annotation and one omics case study. No imaging, histology or autopsy series for HK deficiency is on the cards.

### Organ level

| Site | UBERON | Evidence |
|---|---|---|
| Blood (erythrocytes) | blood (UBERON:0000178) | Primary site: chronic nonspherocytic hemolysis with low red-cell HK activity [MONDO:0009340; UniProt:P19367] |
| Spleen | spleen (UBERON:0002106) | Enlargement in 11/37 (30%) [PMID:39766843]; splenectomy "for hypersplenism" in one patient [PMID:40862242] |
| Gallbladder / biliary tree | gallbladder (UBERON:0002110) | Small gallbladder deposits on ultrasound in one patient; cholelithiasis "less common" [PMID:39766843] |
| Liver | liver (UBERON:0002107) | Jaundice from hemolysis in 12/37 (32%) [PMID:39766843]; no hepatic histology on the cards |
| Bone marrow | bone marrow (UBERON:0002371) | Reticulocytosis and erythropoietic stress [PMID:42934894]; OMIM lists "panmyelopathy" in some patients [OMIM:235700] |
| Brain | brain (UBERON:0000955) | Psychomotor developmental delay in 9/37 (24%) [PMID:39766843]; fetal hydrocephalus reported [PMID:39766843] |

The brain involvement is variable and its causal link to red-cell HK deficiency is not settled. One patient with severe anemia met all developmental milestones [PMID:40862242]. In a Romani family with a neurological phenotype, a separate CEP290 Meckel-Gruber cause co-existed [PMID:34532855]. The spleen is a site of red-cell destruction: authors note "splenic hyperactivity worsens anemia and hemolysis" [PMID:39766843].

### Tissue and cell level

The affected cell is the erythrocyte (CL:0000232). The red-cell-specific HK1 isoform (isoform 2, "Erythrocyte, R") differs from the common isoform in residues 1..21 [UniProt:P19367]. UniProt records that isoform 2 is "Erythrocyte specific" [UniProt:P19367]. A multi-omic study of one person with p.Arg12Ter (predicted complete loss of HK1-R) found reticulocytosis and increased CD235a+CD71- mitochondria-positive erythrocytes, "incomplete reticulocyte maturation" [PMID:42934894]. This implicates reticulocytes (CL:0000558) and the erythroid lineage, including erythroid progenitors (CL:0000038), though the evidence is from a single individual. The OMIM summary of Valentine 1967 says the deficiency apparently did not involve leukocytes and platelets, but a later report found "associated deficiency of leukocyte hexokinase" [OMIM:235700]. Whether other blood lineages are affected is therefore contradictory. A different patient had thrombocytopenia at birth [PMID:40862242].

### Subcellular level

UniProt gives the subcellular location of HK1 as the mitochondrial outer membrane (peripheral), with relocation to the cytosol after inhibition by N-acetyl-D-glucosamine [UniProt:P19367]. Suggested GO cellular component terms: mitochondrial outer membrane (GO:0005741) and cytosol (GO:0005829). HK1 interacts with VDAC1 [UniProt:P19367]. The red-cell isoform's own location is not specified on the cards. The enzyme has two hexokinase domains (residues 16..458 and 464..906), catalytic at the C-terminus and regulatory at the N-terminus [UniProt:P19367].

### Lateralization

Not applicable. The disease is systemic and the cards report no laterality.
## 8. Temporal Development

### Onset

Onset is congenital. HPO annotates Congenital onset (HP:0003577) [OMIM:235700]. The original description concerned "a child with anemia present from birth and deficiency of red cell hexokinase." [OMIM:235700]. A recent report states AR HK1 deficiency "causes hereditary hemolytic anemia with neonatal or fetal presentation" [PMID:40862242]. In severe cases the prenatal period is involved: the 37-patient review lists fetal hydrocephalus and neonatal hyperbilirubinemia [PMID:39766843], and another report mentions "fetus death" in exceptional cases [PMID:33361148]. Onset can also be later than birth in terms of recognized severity. A Thr905Lys proband "was well till 3 months of her age post an episode of diarrhoea" before becoming severely anaemic [PMID:33361148]. In an index patient with mild disease, jaundice dated from the neonatal period [PMID:39766843]. The onset pattern is therefore congenital but variable in how early it is recognised.

### Course and stages

No formal staging exists. Hemolysis is chronic. The spectrum is mild chronic, compensated or asymptomatic, and severe transfusion-dependent (9/37, 6/37 and 15/37 respectively in the review) [PMID:39766843]. Infection or oxidative stress can exacerbate hemolysis, and splenic hyperactivity can worsen anemia [PMID:39766843]. The Thr905Lys patient's anemia was recognised after a diarrhoeal illness [PMID:33361148]. No long-term natural-history cohort is on the cards.

### Remission and improvement

Improvement occurs in some patients. Authors state "Management of HK deficiency is variable with some patients spontaneously improving and some responding to splenectomy." [PMID:40862242]. In one boy, monthly transfusions began at 3 months and splenectomy was done at 3 years. "He required chronic transfusions to maintain his hemoglobin level until 6 years of age." [PMID:40862242]. His transfusion dependence resolved at about 6 years (in 2022), with reticulocytes of 15%–20% beforehand [PMID:40862242]. The timing relative to splenectomy suggests a delayed effect, but the authors do not state a cause, and spontaneous improvement cannot be excluded. In the 37-patient review 22% of those with severe disease had splenectomy "with good results" in most; some still needed transfusions afterwards [PMID:39766843]. Bone marrow transplantation has been reported for severe disease, but the cards hold only the title [PMID:27297791].

### Critical periods

Fetal and neonatal life (hydrocephalus, fetal death, neonatal hyperbilirubinemia) and early infancy (transfusion dependence from about 3 months in two reported patients) are the periods in which severe disease declared itself [PMID:39766843; PMID:33361148; PMID:40862242]. Age-specific data for adolescence and adulthood are not available on the cards.
## 9. Inheritance and Population

### Epidemiology

Orphanet records a worldwide point prevalence of "<1 / 1 000 000" [ORPHA:90031]. No incidence figure and no birth-prevalence estimate are reported in the cards.

Counts of reported patients and families depend heavily on the date of the source:

| Source (date of count) | Count |
|---|---|
| Kanno review, 2000 | "to date, only 17 affected families have been reported" [PMID:10916679] |
| Orphanet (same family count) | 17 families worldwide: "Seventeen affected families have been reported so far." [ORPHA:90031] |
| MONDO / OMIM description (undated) | "Approximately 20 cases of this condition have been described to date." [MONDO:0009340] |
| Koralkova et al., 2016 | "To date, only 24 patients with HK deficiency have been identified." [PMID:27282571] |
| Bartnik et al., 2024 (literature review) | "Up to this date, approximately 37 cases of this disease have been reported worldwide" [PMID:39766843] |
| Haiman et al., 2026 | "fewer than 50 cases have since been described worldwide" [PMID:42934894] |

The Orphanet count of 17 families is the oldest and lowest figure. Later reviews count patients rather than families, so family and patient counts are not interchangeable. By 2024 only 12 different disease-associated HK1 variants had been identified [PMID:38415930].

### Inheritance pattern

Inheritance is autosomal recessive. OMIM attributes the disease to homozygous or compound heterozygous HK1 mutation on chromosome 10q22 [OMIM:235700]. The primary literature agrees: "Hexokinase deficiency is a rare autosomal recessive disease with a clinical phenotype of severe hemolysis." [PMID:12393545]. Kilich 2025 distinguishes autosomal recessive HK1 deficiency, which has neonatal or fetal presentation, from autosomal dominant HK1 variants linked to neurologic conditions [PMID:40862242]. The dominant conditions are distinct diseases and are not discussed here.

Case reports (human clinical) document both genotype classes. HK Utrecht is a homozygous missense mutation, c.2039C>G, in exon 15 [PMID:12393545]. A South Indian proband is homozygous for c.2714C>A (p.Thr905Lys) in exon 18 [PMID:33361148]. Three of four patients in a case series had the common HK1 promoter variant c.-193A>G combined with an intragenic HK1 variant [PMID:38415930]. A fourth, severely affected patient was homozygous for c.2599C>T, p.(His867Tyr) [PMID:38415930]. Koralkova et al. found six different HK1 mutations in six new cases, four of them novel: "c.2599C>T p.(His867Tyr), c.1799C>T p.(Thr600Met), c.873-2A>G and c.493-1G>A" [PMID:27282571]. Per-patient zygosity is not on the card.

### Penetrance and expressivity

No formal penetrance estimate is reported. Expressivity is variable. In Bartnik's 37-case review, "Nine of them (24%) presented a mild pattern of chronic hemolytic anemia, and only six patients (16%) had either a pattern of compensated HA or an asymptomatic disease course." [PMID:39766843]. Genotype contributes to the severity: the promoter c.-193A>G plus intragenic combinations gave mild hemolysis [PMID:38415930]. The homozygous p.(His867Tyr) patient was severely affected despite normal HK activity, with reduced ATP affinity [PMID:38415930]. Some individuals also had multiple malformations, panmyelopathy or latent diabetes, with no frequency given [MONDO:0009340].

A contrasting case comes from a population cohort (REDS RBC-Omics, more than 13,000 donors). An individual carrying HK1 p.Arg12Ter, which affects the erythroid-specific HK1-R isoform, was currently asymptomatic, kept so by compensatory erythropoiesis despite profound biochemical disruption [PMID:42934894]. The authors describe this state as one that "coexists with a current asymptomatic clinical state" [PMID:42934894]. The donor's zygosity is not stated on the card.

### Anticipation, germline mosaicism

No anticipation and no germline mosaicism have been reported in the cards.

### Heterozygote phenotype

Evidence is limited. In the original Valentine family (1967), "The father and one sib had low levels. The mother's level was also low but within the range of normal." [OMIM:235700]. This is enzyme data from one pedigree. No carrier clinical phenotype is documented in the cards. The same OMIM text notes that Necheles et al. (1970) found "associated deficiency of leukocyte hexokinase" [OMIM:235700], whereas the original family was thought not to have leukocyte or platelet involvement.

### Consanguinity and founder effects

The South Indian proband with p.Thr905Lys was "born of a four-degree consanguineous marriage hailing from South India" [PMID:33361148]. That is consistent with autosomal recessive inheritance. Other reports in the cards give no consanguinity data.

A possible founder effect is proposed for upstream duplications of the red-cell HK1 promoter: "Two very similar duplications have been reported in GnomAD in the heterozygous state in eight individuals, six of whom were of South Asian ancestry, suggesting a possible founder effect." [PMID:40862242]. The authors give the variant a frequency of 0.6% and cite the ACMG carrier-screening threshold of 1 in 200 [PMID:40862242]. Haiman reported the first HK1 p.Arg12Ter case in a 9-month-old boy from India [PMID:42934894].

A Romani family with HK1-deficient haemolytic anaemia has been reported with an associated neurological phenotype and a co-existing CEP290-related Meckel-Gruber syndrome [PMID:34532855]. The abstract-only card does not establish a Romani founder variant. It also does not establish that the neurological phenotype is HK1-related.

### gnomAD frequencies and constraint (population database, not patient data)

HK1 is strongly loss-of-function constrained in gnomAD v4: "Constraint (gnomad_constraint): exp_lof=91.59; obs_lof=28; oe_lof=0.3057; pLI=0.99998" [ENSEMBL:ENSG00000156515]. gnomAD lists 5,405 HK1 variant records across transcripts, including 64 frameshift, 30 stop-gained, 27 splice-donor and 19 splice-acceptor [ENSEMBL:ENSG00000156515].

For p.Arg12Ter (c.34C>T, rs756166032), gnomAD v4 shows 31 exome alleles of 1,461,826 and 2 genome alleles of 152,184, with no homozygotes recorded [ENSEMBL:ENSG00000156515]. That is about 2e-5, lower than the 0.005% MAF reported by Haiman [PMID:42934894]. The two sources are discordant, though close in order of magnitude.

The promoter variant c.-193A>G (10-69288692-A-G) has exome AC=0 of 1,433,014 and no genome record in this gnomAD query, although Ukonmaanaho calls it common [PMID:38415930] (gnomAD data: [ENSEMBL:ENSG00000156515]). The cards do not resolve this discrepancy. The 0.6% duplication frequency above refers to a different promoter lesion [PMID:40862242]. The annotated splice-acceptor variant c.-66-1G>A (rs57118523) has genome AF 0.0215 and exome AF 0.0020, with 351 homozygotes. Its clinical relevance is not established by these sources [ENSEMBL:ENSG00000156515].

No carrier frequency for the general population has been calculated in the cards.

### Not reported in the cards

Penetrance estimates, anticipation, germline mosaicism, sex ratio, age distribution at diagnosis, and a population-specific prevalence are not reported. Isolated case reports describe a 10-year-old girl, a 4.5-year-old girl, a 9-month-old boy and a male proband [PMID:39766843; PMID:33361148; PMID:42934894; PMID:40862242]. These are not summary statistics. Geographic spread is known only anecdotally, from South Indian and Romani families.
## 10. Diagnostics

### Summary of the evidence base
No HK-specific diagnostic guideline, diagnostic-criteria set or screening programme is represented in the cards. The practical workup below combines the few HK1-specific case series with consensus papers on red-cell enzyme testing and NGS in hereditary anaemias. Statements drawn from pyruvate kinase (PK) deficiency are labelled as comparators.

### Routine laboratory tests
The traditional pathway for a suspected inherited anaemia is "history and examination, full blood count, reticulocyte count, and haemolytic markers, before selecting specialised tests" [PMID:35686139] (review/expert paper, not HK-specific). Hexokinase (HK) deficiency is a non-spherocytic haemolytic anaemia, so the blood film is expected to lack spherocytes; the cards give no HK-specific film description. As a PK comparator, red-cell morphology is usually unremarkable, and dyserythropoietic features in severe cases can cause misdiagnosis as congenital dyserythropoietic anaemia [PMID:30358897]. In PK deficiency "reticulocytosis is not proportional to the severity of hemolysis" [PMID:30358897] (comparator), so a modest reticulocyte count does not exclude an enzymopathy. Specific CBC indices, bilirubin, LDH and haptoglobin values for HK deficiency are not on the cards.

### Red-cell hexokinase assay and its pitfalls
HK activity measurement is the classical confirmatory test, but several cards show it is fragile.

- **Cell age.** HK is an age-dependent enzyme and is used as a red-cell age marker in PK testing [PMID:30358897]. In 26 patients with haematological disorders (human, density-gradient age fractions), "hexokinase activity, although normal or even increased in unseparated cells, was found deficient in old cells in seven cases" [PMID:4052331]. Unseparated HK can therefore mask a deficiency; enzyme deficiencies were found in 29 old-cell fractions versus 13 unseparated samples [PMID:4052331]. Age-fractionation of red cells is thus a research or specialist tool. In vitro work on purified enzyme showed no kinetic differences among reticulocyte, youngest, unseparated and oldest cell fractions, but reticulocyte HK had much lower molecular specific activity and the electrophoretic band shifts from the second to the third band from the anode with cell age [PMID:409574].
- **Normal activity does not exclude HK1 deficiency.** One severely affected patient homozygous for HK1 c.2599C>T, p.(His867Tyr) had normal HK activity but reduced ATP affinity [PMID:38415930] (human case series). The authors advise that "kinetic studies should be considered in the functional studies of HK" [PMID:38415930].
- **PK/HK ratio.** The PK/HK ratio is proposed to correct PK assays for reticulocytosis (worked example: ratio 3.9 in a patient with 55% reticulocytes versus 18.5 in controls) [PMID:30358897]. This is a PK-diagnosis tool. In a diagnostic-accuracy study of 41 PK-deficient patients and 62 with other anaemias the ratio had 73% specificity versus 95% for PK activity alone [PMID:40943525] (contrary to the ratio's rationale). It should not be read as an HK-deficiency test.
- **Transfusion.** Donor cells cause false-normal enzyme results. One packed-cell unit in a 60 kg adult gives about 12% donor contamination (about 24% for two units), and a minimum of 50 days since the last transfusion is considered a safe period for PK testing [PMID:30358897]. These figures are PK-derived; no HK-specific interval is given. DNA analysis "is not hampered by the presence of transfused red blood cells" [PMID:30358897]. Reticulocyte-specific assays remained reliable during regular transfusion in the PK study [PMID:40943525] (comparator).
- **Storage.** HK activity fell by a median of 8% after 7 days of storage and 30% after 21 days (PK: 20% by day 7) [PMID:30358897]. Samples should be tested fresh and the transfusion history recorded.

### Intermediates, oxygen affinity and research tools
In a single HK-deficient patient, decreased red-cell 2,3-diphosphoglycerate was accompanied by increased blood oxygen affinity, whereas a PK-deficient patient had elevated 2,3-DPG and decreased affinity [PMID:5794393] (human, n=2 patients). Low 2,3-DPG with HK deficiency (versus raised upstream intermediates and 2,3-BPG in PK deficiency [PMID:30358897], comparator) is thus a potential biochemical discriminator, but it rests on one patient. 31P-NMR, broader glycolytic intermediate panels and other biomarkers for HK deficiency are not supported by the cards. Omics diagnostics for HK deficiency are not covered here.

### Imaging
No card addresses abdominal ultrasound for spleen size or gallstones in HK deficiency. For iron overload, a cardiac and hepatic MRI study in various congenital haemolytic anaemias found iron overload in 40% of patients, and ferritin >500 µg/L with transferrin saturation >60% was the best combined marker [PMID:34627331] (review; not HK-specific). Gallstones and iron overload are listed complications in PK deficiency [PMID:32702739] (comparator).

### Genetic testing
**Panels.** Targeted NGS panels for hereditary anaemia give variable yields: 64.9% in 74 probands (34- and 71-gene panels) [PMID:29396846]; 18 of 29 (62.07%) in paediatric suspected hereditary haemolytic anaemia with a 497-gene panel [PMID:37697358]; 17 of 21 transfusion-dependent patients undiagnosed by conventional work-up [PMID:31401766]. A meta-analysis of 10 studies (885 patients) reported a pooled detection rate of 44.3% (95% CI 32.4-56.3%), higher with family history (51.0%) than sporadic cases (16.9%), and lower for enzymatic disorders (26.7%) than membrane disorders (45.3%) [PMID:41217551]. None of these abstracts or cards reports an HK1 diagnosis or confirms that HK1 is on the panel, so HK1-specific yield is unknown. Agarwal et al. used a 28-gene panel covering coding, splice, deep intronic and regulatory regions in 19 samples [PMID:27292444]; whether HK1 was included is not stated. The BSH/EHA paper recommends panel testing for suspected red-cell enzyme deficiencies (grade IIB) because "the unreliability of phenotypic tests such as enzyme assays for rare enzymopathies" makes NGS far superior to single-gene Sanger sequencing [PMID:35686139].

**Promoter and non-coding variants.** HK1 haemolytic anaemia can be caused by the common promoter variant c.-193A>G combined with an intragenic variant; three of four patients in one series had mild haemolysis, and the authors stress including this promoter variant in haemolytic gene panels [PMID:38415930]. A transfusion-dependent South Asian boy had a duplication upstream of the red-cell HK1 promoter, found only by whole-genome sequencing, with aberrant transcripts on long-read RNA-seq and a possible founder effect [PMID:40862242]. Panels restricted to coding exons would miss both classes. Other reported variants include c.2714C>A, p.(Thr905Lys) (homozygous, severe anaemia with developmental delay) [PMID:33361148] and a novel exon 7 sense variant [PMID:39766843]. Fewer than 30 autosomal recessive HK1 cases had been described, only half molecularly characterised [PMID:40862242].

**Not applicable or unsupported.** Single-gene HK1 testing is reasonable once HK deficiency is suspected, though the cards give no protocol. Chromosomal microarray, karyotype, FISH, mtDNA and repeat-expansion testing are not applicable; the cards report no HK deficiency caused by these mechanisms. Copy-number analysis is not specifically addressed beyond the duplication above.

### Differential diagnosis
About 20% of congenital haemolytic anaemias remain undiagnosed after full work-up [PMID:34627331]. Comparators and distinguishing points from the cards:
- *PK deficiency* (most common enzymopathy): enzyme assay confounded by transfusion; markedly reduced reticulocyte PK activity [PMID:40943525]; PKLR variants dominate enzymatic-disorder yields [PMID:41217551]. Distinguish by PK and HK assays and genotype.
- *GPI and adenylate kinase deficiency*: found by NGS in transfusion-dependent patients (one each) [PMID:31401766].
- *Congenital dyserythropoietic anaemia*: 45.5% of probands labelled CDA had an enzymopathy, mainly PKLR [PMID:29396846].
- *Hereditary spherocytosis and membrane disorders*: often straightforward without DNA, using morphology, EMA binding or osmotic gradient ektacytometry [PMID:35686139].
- *G6PD deficiency*: pathogenic G6PD variants in 2 of 29 children [PMID:37697358].

### Screening
No newborn screening for HK deficiency is described in the cards. Because DNA testing "facilitates family screening and prenatal testing" [PMID:30358897], cascade testing of relatives and carrier testing are feasible once variants are known. Fetal or neonatal presentation occurs in autosomal recessive HK1 deficiency [PMID:40862242].

### Ontology suggestions
Hemolytic anemia (HP:0001878); Reticulocytosis (HP:0001923); Splenomegaly (HP:0001744); Cholelithiasis (HP:0001081). LOINC and NCIT assay codes are not suggested.
## 11. Outcome/Prognosis

Evidence type: human case reports, one 37-patient literature review and one small series. No cohort survival analysis, life-expectancy estimate or quality-of-life instrument exists on the cards.

### Survival and mortality

Fetal and neonatal deaths are reported only anecdotally: authors of the Thr905Lys report note "some exceptional cases showing psychomotor/mental retardation and fetus death" [PMID:33361148]. The 37-patient review lists fetal hydrocephalus as a severe presentation [PMID:39766843]. No survival statistics, death counts with denominators or age-at-death data are available. Life expectancy is not available. Reported patients have reached at least 10 years of age (index patient, mild disease) [PMID:39766843] and about 6 years with resolved transfusion dependence [PMID:40862242]. Adult outcomes are not on the cards.

### Morbidity and disability

Course is highly variable. In the 37-patient review 15 (41%) had severe hemolytic anemia "often requiring continuous blood transfusions", 9 (24%) mild chronic disease and 6 (16%) compensated or asymptomatic disease, with 7 unknown [PMID:39766843]. Developmental delay occurred in 9/37 (24%), jaundice in 12/37 (32%) and splenomegaly in 11/37 (30%) [PMID:39766843]. Developmental outcome is not uniform: one transfusion-dependent boy "had normal growth and development as defined by meeting developmental milestones" [PMID:40862242], while a Thr905Lys proband had developmental delay [PMID:33361148]. No disability scores or employment or school data are available. Quality of life: no data.

### Complications

- **Transfusion dependence and iron overload.** Severe anemia is treated with "multiple blood transfusions followed by iron chelation therapy" [PMID:39766843]. No HK-specific iron-overload frequency is on the cards, and HPO has no iron overload entry for this disease [OMIM:235700]. Comparator only (congenital hemolytic anemias in general, not HK): iron overload was found in 40% of patients in one cardiac and hepatic MRI study, and ferritin >500 ug/L plus transferrin saturation >60% was the best combination marker [PMID:34627331].
- **Gallstones.** Cholelithiasis is a "less common" feature [PMID:39766843]. Gallbladder deposits were seen in a 10-year-old with mild disease [PMID:39766843].
- **Post-splenectomy infection.** No HK-specific infection data exist. Extrapolation from a general guideline (not HK-specific): patients at risk include those with surgical splenectomy, and recommended immunisations include "Streptococcus pneumoniae (pneumococcus), Neisseria meningitidis (meningococcus) and influenza" [PMID:38600782]. That guideline also "does not address the non-infective complications of splenectomy" [PMID:38600782].
- **Diagnostic delay.** About 20% of congenital hemolytic anemias remain undiagnosed after full workup, risking inappropriate therapies such as splenectomy (general review, not HK-specific) [PMID:34627331]. One HK-deficient boy remained undiagnosed for years: stem cell transplantation was discussed but "a lack of diagnosis led him to the Undiagnosed Diseases Network" [PMID:40862242].

### Recovery potential and treatment response

There is no cure for the enzyme defect: "there is no cure for the underlying enzyme deficiency." [PMID:39766843]. Management is symptomatic. Some patients improve spontaneously and some respond to splenectomy [PMID:40862242]. Splenectomy was done in 22% of severe patients, "with good results" in most, but some still needed transfusions [PMID:39766843]. In one boy, transfusion dependence resolved at about 6 years of age, after splenectomy at 3 years [PMID:40862242]. Allogeneic bone marrow transplantation for severe HK-deficiency hemolytic anemia has been published, but the cards hold only the title, with no outcome data [PMID:27297791].

### Prognostic factors and biomarkers

Genotype-phenotype data are limited. Authors state that severe manifestation is more likely when HK activity is "critically reduced", when infection or oxidative stress exacerbates hemolysis, or when splenic hyperactivity worsens anemia [PMID:39766843]. In a four-patient series, three patients had mild disease from the common promoter variant c.-193A>G combined with an intragenic HK1 variant [PMID:38415930]. One severe patient was homozygous for c.2599C>T, p.(His867Tyr) [PMID:38415930]. Hence promoter variants combined with a second allele were associated with milder disease in that small series. In contrast, a homozygous tandem duplication upstream of the red-cell promoter (exon 1R) caused severe, transfusion-dependent disease in one boy [PMID:40862242]. A nonsense variant (p.Arg12Ter) was reported in one patient with ongoing hemolysis [PMID:42934894]. A different nonsense variant was reported with severe anaemia, but the authors frame the genetic analysis as ambiguous because of multiple isoforms, so attribution needs qualification [PMID:31119733]. Null variants as a class have no cohort-based prognostic estimate on the cards.

Residual enzyme activity is an imperfect marker. The index patient with Gly265Arg had HK 0.65 IU/gHb (normal 0.78–1.57) and mild disease [PMID:39766843]. A severe patient had normal HK activity but reduced ATP affinity, so "kinetic studies should be considered" [PMID:38415930]. In the HK Utrecht patient, kinetics contradicted those of a recombinant brain HK-I with the same substitution [PMID:12393545]. In the Kilich patient, HK level was equal in old and young red cell layers rather than age-graded [PMID:40862242]. Other markers: reticulocytes, bilirubin, LDH and low haptoglobin are hemolysis markers commonly reported in the review [PMID:39766843], and multi-omic oxidative, redox and lipid changes were seen in one patient [PMID:42934894]. None has been validated as a prognostic biomarker.
## 12. Treatment

### Overview
No disease-specific drug exists for HK deficiency. Published management is symptomatic: a review of about 37 reported cases states "there is no cure for the underlying enzyme deficiency" [PMID:39766843]. The evidence is case-level (human case reports and case series); no HK-specific trial, guideline or pharmacogenomic data are in the cards. PK-deficiency and other enzymopathy cards below are comparators only.

### Transfusion and iron chelation
Transfusion is the mainstay for severe disease: "In patients with severe anemia, the treatment is multiple blood transfusions followed by iron chelation therapy" [PMID:39766843]. Illustrative HK1 cases: a South Asian boy with a duplication upstream of the red-cell HK1 promoter began monthly transfusions at 3 months and needed them until about 6 years of age, on which he held haemoglobin at 9-9.5 g/dL with reticulocytes 15-20% [PMID:40862242]; a 4.5-year-old girl homozygous for c.2714C>A (p.Thr905Lys) needed regular transfusions from 3 months, with developmental delay [PMID:33361148]. Phenotypes range from mild chronic haemolysis to severe infantile-onset transfusion-dependent anaemia [PMID:38415930]. Iron overload is under-recognised in congenital haemolytic anaemias; MRI found it in 40% of patients in one cohort of mixed CHAs, and coexisting hereditary haemochromatosis should be considered [PMID:34627331] (comparator, not HK-specific). In PK deficiency, supportive treatment likewise comprises transfusion, splenectomy and chelation [PMID:32702739]. Specific chelators, doses and thresholds for HK deficiency are not on the cards, and folic acid supplementation is not addressed.

### Splenectomy
Evidence is anecdotal. The index boy above underwent splenectomy at 3 years for hypersplenism and was transfusion-dependent until about 6 years [PMID:40862242]; the authors state "Management of HK deficiency is variable with some patients spontaneously improving and some responding to splenectomy" [PMID:40862242]. Because his transfusion independence emerged three years after splenectomy, attribution to surgery is uncertain. About 20% of congenital haemolytic anaemias remain undiagnosed, risking "inappropriate therapies such as splenectomy" [PMID:34627331]. Response rates, haemoglobin gains and cholecystectomy outcomes in HK deficiency are not available in the cards.

### Haematopoietic stem cell transplantation
A letter reports allogeneic bone marrow transplantation for severe haemolytic anaemia attributable to hexokinase deficiency [PMID:27297791]. Only the title was retrievable: patient numbers, conditioning, engraftment and outcome cannot be stated. In the index boy, transplant "was deferred due to uncertainty of diagnosis" and transfusion dependency then resolved [PMID:40862242]. As a comparator, two unrelated 6-year-old boys with GPI deficiency and transfusion-requiring anaemia had peripheral blood stem cell allo-HSCT; "there was no anemia post-transplantation" [PMID:39836218] (human, n=2, follow-up not stated); the authors concluded it offered acceptable efficacy and improved quality of life. No HK-specific gene therapy is described.

### Enzyme-directed and repurposed therapies
PK activators (mitapivat) are for PK deficiency and other conditions. Across seven studies (206 patients) 38.0-80.0% of mitapivat recipients achieved a haemoglobin response, average rise 0.4-1.7 g/dL, with adverse events in 93.2% (23.4% grade 3 or higher) [PMID:40526104]. The conditions named were PK deficiency, sickle cell disease and thalassaemia; mitapivat has not been studied in HK deficiency in these cards. The international PK-deficiency guideline (31 recommendations) contains no HK-specific recommendation [PMID:38330977]. Misdiagnosis can also preclude "novel specific treatments such as mitapivat in PKD" [PMID:34627331].

As an example of enzymopathy-directed repurposing, in triosephosphate isomerase (TPI) deficiency the prolyl hydroxylase inhibitors vadadustat and roxadustat "significantly increased expression of the TPI mutant protein and enzymatic activity levels" in patient-derived cells and TPI E105D mice (in vitro/mouse), and compassionate vadadustat was given to one patient [PMID:42938308]. Before this, TPI therapy was purely supportive [PMID:42938308]. This approach has no evidence in HK deficiency; whether HK1 mutant proteins respond is unknown.

### Supportive care, rehabilitation, trials
Complications reported in PK deficiency, such as iron overload, gallstones, extramedullary haematopoiesis, pulmonary hypertension and thrombosis, "can occur at any age" [PMID:32702739] (comparator). Post-splenectomy infection prevention is covered in Section 13. Rehabilitation and neurodevelopmental support are not reported; severe cases have fetal hydrocephalus, neonatal hyperbilirubinaemia and developmental delay [PMID:39766843; PMID:33361148]. No HK-specific clinical trials or NCT identifiers are in the cards, and no pharmacogenomic associations are reported.

### Strategy summary
1. Confirm the diagnosis genetically, including promoter and non-coding variants, since enzyme activity can be normal (Section 10).
2. Mild disease: observe, with monitoring.
3. Severe or infantile-onset anaemia: transfuse as needed, and chelate when iron overload develops.
4. Persistent transfusion dependence or hypersplenism: splenectomy has been tried, with variable benefit; asplenia prophylaxis follows.
5. Refractory severe disease: allogeneic HSCT has been reported (one letter) as an option, with GPI deficiency as supporting comparator.
6. Spontaneous improvement may occur, so decisions should be individualised.

### Ontology suggestions
NCIT/other intervention labels: Red Blood Cell Transfusion; Splenectomy; Iron Chelation Therapy; Allogeneic Hematopoietic Stem Cell Transplantation. NCIT codes not supplied.
## 13. Prevention

### Primary prevention and genetic counselling
There is no primary prevention for HK deficiency. HK1 deficiency here is autosomal recessive [PMID:40862242], and its cases are reported with first-cousin parents [PMID:40862242], so consanguinity is a relevant counselling point. The cards do not give a numerical recurrence risk (the usual 25% per pregnancy for two carrier parents is not stated in any card used). Once variants are identified, DNA analysis "facilitates family screening and prenatal testing" and is unaffected by transfusion [PMID:30358897] (PK consensus, applicable by analogy). Counsellors should know that a fetal or neonatal presentation is described for autosomal recessive HK1 deficiency [PMID:40862242], that severity ranges from mild chronic haemolysis to severe infantile-onset transfusion dependence [PMID:38415930], and that rare cases show psychomotor retardation and fetal death [PMID:33361148]. The same genetic variant may behave differently between families; one promoter variant caused mild disease in combination with an intragenic variant [PMID:38415930].

### Secondary prevention: prenatal diagnosis and fetal monitoring
No HK-specific prenatal management is reported. By analogy with PK deficiency, a family with an affected child had an amniocentesis diagnosis in the third pregnancy; weekly middle cerebral artery Doppler detected severe fetal anaemia, and two intrauterine transfusions raised fetal Hb from 6.6 to 14.5 g/dL and from 8.9 to 15.3 g/dL, with delivery at 37 weeks (Hb 13.6 g/dL) [PMID:36349479] (human case report, comparator). The authors state "IUTs allow safer full-term delivery in cases with PK deficiency" [PMID:36349479] and recommend that fetal blood sampling before IUT for unexplained severe fetal anaemia include a search for red-cell enzymopathies [PMID:36349479]. In PK deficiency pregnancies, outcomes were good despite preeclampsia, nonreassuring fetal heart rate and growth restriction, although only four affected pregnancies had been reported since 1980 [PMID:17267892] (comparator). Pregnancy outcomes in HK deficiency are not on the cards.

### Tertiary prevention
Complications of chronic haemolysis and its treatment (iron overload, bilirubin gallstones, extramedullary haematopoiesis, pulmonary hypertension, thrombosis) occur at any age in PK deficiency [PMID:32702739] (comparator), supporting lifelong monitoring. Iron overload is under-recognised in congenital haemolytic anaemias (MRI-detected in 40% in one study), and ferritin with transferrin saturation can serve as a screening combination [PMID:34627331]. Specific surveillance schedules for HK deficiency, and gallstone screening intervals, are not in the cards.

### Asplenia: immunisation and prophylaxis
When splenectomy is performed, the BSH guideline (general, not HK-specific) says patients at risk include those with surgical or partial splenectomy, splenic embolisation, and medical conditions predisposing to functional hyposplenism [PMID:38600782]. "Immunisations should include those against Streptococcus pneumoniae (pneumococcus), Neisseria meningitidis (meningococcus) and influenza." [PMID:38600782] Hib vaccine is part of the infant schedule and "is no longer required for older hyposplenic patients" [PMID:38600782]. The guideline notes further research is needed on vaccine effectiveness [PMID:38600782]. The cards do not give the antibiotic prophylaxis regimen, and the guideline does not cover non-infective splenectomy complications [PMID:38600782]. Avoiding unnecessary splenectomy through accurate diagnosis is itself preventive, since about 20% of congenital haemolytic anaemias remain undiagnosed [PMID:34627331].

### Screening, behavioural and public health measures
No newborn screening programme for HK deficiency is described. Diagnosis in a transfusion-dependent patient is aided by DNA testing, because enzyme assays are unreliable after transfusion [PMID:35686139]. No behavioural or environmental measures, public-health programmes or HK-specific prophylaxis are reported. Environmental triggers specific to HK deficiency are not in the cards.
## 14. Other Species / Natural Disease

### Species with HK1 deficiency
The only species with a characterised HK1-deficiency phenotype in the supplied evidence is the house mouse, *Mus musculus* (NCBITaxon:10090). It carries *downeast anemia* (*dea*), a spontaneous autosomal recessive mutation arising in the A/J strain [PMID:11783948; MGI:2151848]. This is model-organism evidence (see Section 15). The authors describe *dea* as "a model of generalized hexokinase deficiency, the first such model identified to date." [PMID:11783948]

### Breeds
No breeds are reported; the only background is the inbred mouse strain A/J. MGI lists 1 mouse strain carrying Hk1<dea> [MGI:2151848].

### Orthologous genes
- Human *HK1*: NCBI Gene 3098 (OMIM 142600) [NCBI Gene:3098]. NCBI states: "Mutations in this gene have been associated with hemolytic anemia due to hexokinase deficiency." [NCBI Gene:3098]
- Mouse *Hk1*: NCBI Gene 15275, MGI:96103, on chromosome 10 [NCBI Gene:15275; MGI:96103]. NCBI states it is "Orthologous to human HK1 (hexokinase 1)." [NCBI Gene:15275]

The cards give no Gene IDs for other species (rat, dog, zebrafish and so on), so none are listed.

### Naturally occurring disease in companion or domestic animals
None was found. The supplied cards report no spontaneous HK1-deficiency disease in dogs, cats, livestock or other domestic animals, and no OMIA record is among them. The mouse *dea* mutant is the only animal counterpart documented.

### Comparative pathology
The mouse recapitulates the human phenotype. The anemia is hemolytic and nonspherocytic. "The anemia is present at birth and persists throughout life." [PMID:11783948] Red cell morphology "is consistent with a nonspherocytic hemolytic anemia, suggestive of a red cell enzymopathy." [PMID:11783948] Other features are marked reticulocytosis, extensive tissue iron deposition and reduced hexokinase activity in red cells, spleen and kidney [PMID:11783948]. MGI's phenotype summary also lists female infertility in homozygous mutants. This is not in the Peters et al. abstract, and the cards do not say whether it is seen in humans [MGI:96103]. MGI links mouse Hk1 to the human disease congenital nonspherocytic hemolytic anemia 5 (OMIM:235700) [MGI:96103].

### Evolutionary conservation
The evidence is limited to the human–mouse orthology above. NCBI lists human-ortholog disease associations for mouse Hk1 that include anemia, CMT4G, hematologic cancer, obesity and retinitis pigmentosa [NCBI Gene:15275]. CMT4G and retinitis pigmentosa are distinct HK1 diseases and not part of this entity. UniProt records that human HK1 (P19367) has 917 amino acids and an erythrocyte-specific isoform 2 [UniProt:P19367]. The cards give no cross-species sequence identity figures or alignments, so conservation beyond orthology is not quantified here.

### Zoonotic potential
Not applicable. This is an inherited enzymopathy, not an infectious disease.
## 15. Model Organisms

All evidence in this section comes from a model organism (mouse) or from model-organism database records. It is not human clinical evidence.

### Model types
The cards describe one model of hexokinase-deficient hemolytic anemia, the spontaneous *downeast anemia* (*dea*) mouse on the A/J strain [PMID:11783948]. MGI also lists 20 Hk1 mutations or alleles: "Chemically induced (other) 1; Endonuclease-mediated 8; Gene trapped 9; Radiation induced 1; Spontaneous 1; Genomic Mutations 2 involving Hk1" [MGI:96103]. In total, 57 strains or lines carry some Hk1 mutation [MGI:96103].

### The dea mouse
**Genetics.** *dea* is an autosomal recessive spontaneous mutation. "In linkage analysis, dea is nonrecombinant with the hexokinase-1 gene (Hk1) on mouse Chromosome 10." [PMID:11783948] Southern blot analysis showed about 5.5 kb of extra sequence in the 5' portion of the gene. Direct sequencing identified it "as an early transposon (ETn) insertion in intron 4." [PMID:11783948] MGI records the allele as Hk1<dea> (MGI:2151848), allele type "Spontaneous", in strain A/J, and caused by a transposon insertion [MGI:2151848].

**Molecular effect.** Expression is "markedly decreased in dea erythroid tissues, and the transcript produced is larger than normal." [PMID:11783948] MGI adds that Northern blots of homozygous spleen RNA "did not detect a wild-type size transcript, but trace amounts of a larger transcript were detected." [MGI:2151848] The mutant transcript is larger rather than absent, so *dea* is not described as a null allele. The abstract gives no quantified residual enzyme activity [PMID:11783948].

**Phenotype recapitulation.** Mutants have severe hemolytic anemia from birth, with extensive tissue iron deposition and marked reticulocytosis, and the red cells are nonspherocytic [PMID:11783948]. "Hexokinase enzyme activity is significantly decreased in dea tissues, including red cells, spleen, and kidney." [PMID:11783948] These features parallel the human nonspherocytic hemolytic anemia (OMIM:235700), which MGI links to mouse Hk1 [MGI:96103].

**Bone-marrow transfer.** "The defect is inherited as an autosomal recessive and is transferable through bone marrow stem cells." [PMID:11783948] This shows that the hematopoietic compartment carries the defect. The cards give no details of transplant design or outcome.

### Other MGI Hk1 alleles
MGI's marker page lists endonuclease-mediated (8) and gene-trapped (9) alleles, plus one chemically induced and one radiation-induced allele [MGI:96103]. The cards give no allele-level phenotypes for these. MGI's gene-level summary states that "Homozygous mutant mice exhibit hemolytic anemia with extensive tissue iron deposition and reticulocytosis and female infertility." [MGI:96103] The summary does not say which allele produces which phenotype, and the infertility finding is not in the Peters et al. abstract.

### Limitations
- The *dea* lesion is an intronic ETn insertion that reduces and alters the transcript. It is not a human-type missense or splice variant, so it does not model specific HK1 variants or their genotype–phenotype relations.
- The cards give no mouse data on the common human erythrocyte-specific isoform 2 (UniProt notes it is defined by a sequence difference in residues 1..21) [UniProt:P19367].
- The cards contain no data on survival, hematological indices, spleen weight or treatment response in *dea* mice beyond the points above.

### Zebrafish, iPSC and cell models
None were found in the cards. No zebrafish, iPSC-derived erythroid or other cell models of HK deficiency are reported.

### Research applications
The authors present *dea* as the first generalized hexokinase deficiency model [PMID:11783948]. Its marrow transferability makes it suited to studying red-cell enzymopathy and hematopoietic rescue, though the cards describe no such studies.

### Resources
Mouse Hk1 is MGI:96103 (NCBI Gene 15275) [MGI:96103]. MGI lists 1 strain carrying Hk1<dea> and 0 cell lines under allele MGI:2151848 [MGI:2151848]. No repository catalog numbers or availability details are on the cards.
## Open Questions

- **ICD-11 code and current Orphanet and OMIM text.** The Orphanet ICD-10 mapping (D55.2) was retrieved, but an ICD-11 code was not verified, and the omim.org pages could not be fetched directly. OMIM content was taken from secondary renderings.
- **True number and spectrum of patients.** Published counts conflict (17 families, about 20, 24, fewer than 30, about 37, fewer than 50 cases). No registry or systematic per-patient table was available, so sex ratio, age distribution, incidence, penetrance and geographic distribution of variants cannot be stated. Per-patient data for the 37-case review (its Table 5) and the full text of the 2024 *Br J Haematol* series were not retrievable.
- **Allele-frequency discrepancies.** The promoter variant c.-193A>G is described as "common" in one series but has 0 alleles in the gnomAD exome data retrieved. The minor allele frequency of p.Arg12Ter also differs between the original report and gnomAD. Carrier frequency for pathogenic alleles has not been estimated.
- **Variant naming.** It is unconfirmed whether ClinVar c.281G>A (p.Arg94Gln) corresponds to the published p.Arg93Gln. The same applies to ClinVar c.497_591+1del and the HK Melzo 96-bp deletion. The Jamwal 2019 nonsense variant and two truncating variants from 2024 lack retrievable HGVS descriptions.
- **Heterozygote phenotype.** Carrier enzyme levels come from one 1967 pedigree only, and whether carriers have any phenotype is unknown.
- **Mechanism.** There are no measured glucose-6-phosphate or glutathione values in HK-deficient red cells, no thermolability data, and no direct evidence on splenic sequestration. The cause of the developmental delay seen in about a quarter of reported cases is unknown: it could be a co-existing variant, an effect of the HK1 variant outside red cells, or a consequence of severe neonatal disease. No transcriptomic, single-cell, epigenetic or CRISPR-screen data exist.
- **Modifiers.** UGT1A1 (Gilbert) co-inheritance has been reported in 3 patients. The effect of common *HK1* red-cell/HbA1c variants on disease severity has not been studied.
- **Treatment evidence.** There are no outcome series for splenectomy, cholecystectomy, iron chelation or hematopoietic stem-cell transplantation in HK deficiency (the transplant report was available at title level only). No clinical trials are registered. It is untested whether glycolytic activators or other enzymopathy-directed drugs (e.g., PK activators, HIF-PHD inhibitors) have any role.
- **Natural history and quality of life.** There are no longitudinal cohort data, survival statistics, life-expectancy estimates or patient-reported outcome (EQ-5D, SF-36) data.
- **Animal and cellular models.** No natural disease is documented in domestic animals (OMIA was not checked systematically). There are no zebrafish, iPSC or erythroid cell-line models of HK1 deficiency. The phenotypes of the engineered *Hk1* mouse alleles (including the MGI female-infertility annotation) are unpublished in the retrieved literature.
## References

- PMID:27292444; DOI:10.1111/bjh.14131 Agarwal et al. 2016. Clinical utility of next-generation sequencing in the diagnosis of hereditary haemolytic anaemias. https://pubmed.ncbi.nlm.nih.gov/27292444/ evidence: citations/agarwal-2016-clinical-utility-next.md
- PMID:40526104; DOI:10.1080/17474086.2025.2522295 Ahmed SH et al. 2025. Efficacy and safety of pyruvate kinase activator in treating hemolytic anemias: a systematic review. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=40526104 evidence: citations/ahmed-2025-pyruvate-kinase-activator.md
- PMID:38330977; DOI:10.1016/S2352-3026(23)00377-0 Al-Samkari H et al. 2024. Diagnosis and management of pyruvate kinase deficiency: international expert guidelines. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=38330977 evidence: citations/al-samkari-2024-pyruvate-kinase-deficiency.md
- PMID:7360448; DOI:10.1097/00006250-198003001-00013 Amankwah et al. 1980. Hemolytic anemia and pyruvate kinase deficiency in pregnancy. https://pubmed.ncbi.nlm.nih.gov/7360448/ evidence: citations/amankwah-1980-hemolytic-anemia-pyruvate.md
- PMID:39766843; PMCID:PMC11675319; DOI:10.3390/genes15121576 Bartnik M et al. 2024. A Novel Pathogenic Sense Variant in Exon 7 of the HK1 Gene in a Patient with Hexokinase Deficiency and Gilbert Syndrome. https://pubmed.ncbi.nlm.nih.gov/39766843/ evidence: citations/bartnik-2024-novel-sense-variant-hk1.md
- PMID:7655856; DOI:10.1006/bcmd.1995.0002 Bianchi M et al. 1995. Hexokinase mutations that produce nonspherocytic hemolytic anemia. https://pubmed.ncbi.nlm.nih.gov/7655856/ evidence: citations/bianchi-1995-hexokinase-mutations-nonspherocytic.md
- PMID:9197463; DOI:10.1016/s0925-4439(96)00080-4 Bianchi M et al. 1997. Molecular bases of hexokinase deficiency. https://pubmed.ncbi.nlm.nih.gov/9197463/ evidence: citations/bianchi-1997-molecular-bases-hexokinase.md
- PMID:30358897; PMCID:PMC7344868; DOI:10.1002/ajh.25325 Bianchi et al. 2019. Addressing the diagnostic gaps in pyruvate kinase deficiency: Consensus recommendations on the diagnosis of pyruvate kinase deficiency. https://pmc.ncbi.nlm.nih.gov/articles/PMC7344868/ evidence: citations/bianchi-2019-pk-deficiency-consensus.md
- PMID:39930004; PMCID:PMC11811193; DOI:10.1038/s42003-025-07551-9 Bieker et al. 2025. Hexokinase-I directly binds to a charged membrane-buried glutamate of mitochondrial VDAC1 and VDAC2. https://pubmed.ncbi.nlm.nih.gov/39930004/ evidence: citations/bieker-2025-hexokinase-i-directly.md
- PMID:42174500; PMCID:PMC13371267; DOI:10.1186/s12879-026-13615-w Birke et al. 2026. Parvovirus B19-induced aplastic crises in children with hereditary spherocytosis in the Czech Republic: multicentre retrospective study. https://pubmed.ncbi.nlm.nih.gov/42174500/ evidence: citations/birke-2026-parvovirus-b19-aplastic.md
- PMID:19651813; PMCID:PMC2768183; DOI:10.2337/db09-0652 Bonnefond et al. 2009. Genetic variant in HK1 is associated with a proanemic state and A1C but not other glycemic control-related traits. https://pubmed.ncbi.nlm.nih.gov/19651813/ evidence: citations/bonnefond-2009-genetic-variant-hk.md
- PMID:38673950; PMCID:PMC11050395; DOI:10.3390/ijms25084364 Ceprian et al. 2024. The Hexokinase 1 5'-UTR Mutation in Charcot-Marie-Tooth 4G Disease Alters Hexokinase 1 Binding to Voltage-Dependent Anion Channel-1 and Leads to Dysfunctional Mitochondrial Calcium Buffering. https://pubmed.ncbi.nlm.nih.gov/38673950/ evidence: citations/ceprian-2024-hexokinase-utr-mutation.md
- PMID:37697358; PMCID:PMC10496260; DOI:10.1186/s12920-023-01648-y Choi et al. 2023. Diagnostic yield of targeted next-generation sequencing for pediatric hereditary hemolytic anemia. https://pubmed.ncbi.nlm.nih.gov/37697358/ evidence: citations/choi-2023-diagnostic-yield-targeted.md
- PMID:5794393; DOI:10.1126/science.165.3893.601 Delivoria-Papadopoulos et al. 1969. Oxygen-hemoglobulin dissociation curves: effect of inherited enzyme defects of the red cell. https://pubmed.ncbi.nlm.nih.gov/5794393/ evidence: citations/delivoria-papadopoulos-1969-oxygen-hemoglobin.md
- PMID:19608687; PMCID:PMC2738711; DOI:10.3324/haematol.2008.002881 de Vooght KM et al. 2009. First mutation in the red blood cell-specific promoter of hexokinase combined with a novel missense mutation causes hexokinase deficiency and mild chronic hemolysis. https://pubmed.ncbi.nlm.nih.gov/19608687/ evidence: citations/devooght-2009-first-mutation-promoter.md
- PMID:33361148; DOI:10.1136/jclinpath-2020-206960 Dongerdiye et al. 2021. Novel pathogenic variant c.2714C>A (p. Thr905Lys) in the HK1 gene causing severe haemolytic anaemia with developmental delay in an Indian family. https://pubmed.ncbi.nlm.nih.gov/33361148/ evidence: citations/dongerdiye-2021-novel-pathogenic-variant-hk1.md
- PMID:40163632; DOI:10.3928/23258160-20250214-02 Fan et al. 2025. Genotypic and Phenotypic Characterization of Hexokinase 1 p.Glu847Lys Variant Causing Autosomal Dominant Pericentral Retinitis Pigmentosa. https://pubmed.ncbi.nlm.nih.gov/40163632/ evidence: citations/fan-2025-genotypic-phenotypic-characterization.md
- PMID:34627331; PMCID:PMC8501562; DOI:10.1186/s13023-021-02036-4 Fattizzo B et al. 2021. Confounding factors in the diagnosis and clinical course of rare congenital hemolytic anemias. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&retmode=xml&id=PMC8501562 evidence: citations/fattizzo-2021-confounding-factors-rare.md
- PMID:41973709; PMCID:PMC13075680; DOI:10.1371/journal.pone.0347128 Ghimire et al. 2026. Genetic, clinical, and biochemical profiling of Gilbert syndrome in a Nepali cohort: High prevalence of the UGT1A1 c.-3279T>G polymorphism and correlation with hematological parameters. https://pubmed.ncbi.nlm.nih.gov/41973709/ evidence: citations/ghimire-2026-genetic-clinical-biochemical.md
- PMID:21781351; PMCID:PMC3161933; DOI:10.1186/1471-2350-12-99 Gjesing et al. 2011. Studies of a genetic variant in HK1 in relation to quantitative metabolic traits and to the prevalence of type 2 diabetes. https://pubmed.ncbi.nlm.nih.gov/21781351/ evidence: citations/gjesing-2011-studies-genetic-variant.md
- PMID:32702739; DOI:10.1182/blood.2019000945 Grace et al. 2020. Management of pyruvate kinase deficiency in children and adults. https://pubmed.ncbi.nlm.nih.gov/32702739/ evidence: citations/grace-2020-management-pyruvate-kinase.md
- PMID:42934894; PMCID:PMC13760524; DOI:10.1002/ajh.70538 Haiman ZB et al. 2026. Integrated Multi-Omic Characterization of Hexokinase-1 Deficiency in Red Blood Cells Reveals Altered Redox Homeostasis, Membrane Remodeling, and Features of Incomplete Erythroid Maturation. https://pubmed.ncbi.nlm.nih.gov/42934894/ evidence: citations/haiman-2026-multi-omic-hk1-deficiency.md
- PMID:19536174; PMCID:PMC2987011; DOI:10.1038/ejhg.2009.99 Hantke J et al. 2009. A mutation in an alternative untranslated exon of hexokinase 1 associated with hereditary motor and sensory neuropathy -- Russe (HMSNR). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=19536174&rettype=xml evidence: citations/hantke-2009-alternative-untranslated-exon.md
- PMID:31119733; DOI:10.1111/bjh.15981 Jamwal M et al. 2019. A nonsense variant in the Hexokinase 1 gene (HK1) causing severe non-spherocytic haemolytic anaemia: genetic analysis exemplifies ambiguity due to multiple Isoforms. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=31119733&rettype=xml evidence: citations/jamwal-2019-nonsense-variant-hk1.md
- PMID:4052331; DOI:10.1111/j.1365-2141.1985.tb04059.x Jansen et al. 1985. Age dependent behaviour of red cell glycolytic enzymes in haematological disorders. https://pubmed.ncbi.nlm.nih.gov/4052331/ evidence: citations/jansen-1985-age-dependent-behaviour.md
- PMID:10916679; DOI:10.1053/beha.1999.0058 Kanno H et al. 2000. Hexokinase: gene structure and mutations. https://pubmed.ncbi.nlm.nih.gov/10916679/ evidence: citations/kanno-2000-hexokinase-gene-structure.md
- PMID:31401766; DOI:10.1007/s12185-019-02716-9 Kedar et al. 2019. Study of pathophysiology and molecular characterization of congenital anemia in India using targeted next-generation sequencing approach. https://pubmed.ncbi.nlm.nih.gov/31401766/ evidence: citations/kedar-2019-targeted-next-generation.md
- PMID:27297791; DOI:10.1182/blood-2016-03-702860 Khazal S et al. 2016. Allogeneic bone marrow transplantation for treatment of severe hemolytic anemia attributable to hexokinase deficiency. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=27297791&rettype=xml evidence: citations/khazal-2016-allogeneic-bone-marrow.md
- PMID:40862242; PMCID:PMC12374552; DOI:10.1002/jha2.70123 Kilich et al. 2025. An Unusual Cause of Hexokinase 1 Deficiency-Case Report. https://pubmed.ncbi.nlm.nih.gov/40862242/ evidence: citations/kilich-2025-unusual-cause-hexokinase.md
- PMID:40943525; PMCID:PMC12429783; DOI:10.3390/ijms26178606 Koleva et al. 2025. Pyruvate Kinase Deficiency: Markedly Decreased Reticulocyte PK Activity and Limited Specificity of the PK/HK Ratio. https://pubmed.ncbi.nlm.nih.gov/40943525/ evidence: citations/koleva-2025-pk-deficiency-reticulocyte.md
- PMID:27282571; DOI:10.1016/j.bcmd.2016.04.002 Koralkova P et al. 2016. Molecular characterization of six new cases of red blood cell hexokinase deficiency yields four novel mutations in HK1. https://pubmed.ncbi.nlm.nih.gov/27282571/ evidence: citations/koralkova-2016-six-new-cases-hk.md
- PMID:38600782; DOI:10.1111/bjh.19361 Ladhani et al. 2024. Prevention and treatment of infection in patients with an absent or hypofunctional spleen: A British Society for Haematology guideline. https://pubmed.ncbi.nlm.nih.gov/38600782/ evidence: citations/ladhani-2024-prevention-infection-asplenia.md
- PMID:39836218; DOI:10.1007/s00109-025-02514-3 Li H et al. 2025. Hereditary non-spherocytic hemolytic anemia with GPI mutations successfully treated with allogeneic hematopoietic stem cell transplantation: a first report of two cases. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=39836218 evidence: citations/li-2025-hereditary-non-spherocytic-gpi.md
- PMID:8003523; DOI:10.1016/0167-4838(94)90206-2 Magnani et al. 1994. The soluble but not mitochondrially bound hexokinase is a substrate for the ATP- and ubiquitin-dependent proteolytic system. https://pubmed.ncbi.nlm.nih.gov/8003523/ evidence: citations/magnani-1994-soluble-mitochondrially-bound.md
- PMID:36349479; DOI:10.1111/trf.17177 Maisonneuve et al. 2023. Prenatal management of fetal anemia due to pyruvate kinase deficiency: A case report. https://pubmed.ncbi.nlm.nih.gov/36349479/ evidence: citations/maisonneuve-2023-prenatal-management-fetal.md
- PMID:10699493; DOI:10.1016/s0304-4165(99)00218-4 Martinov et al. 2000. Deficiencies of glycolytic enzymes as a possible cause of hemolytic anemia. https://pubmed.ncbi.nlm.nih.gov/10699493/ evidence: citations/martinov-2000-deficiencies-glycolytic.md
- PMID:2297576 Murakami et al. 1990. An isozyme of hexokinase specific for the human red blood cell (HKR). https://pubmed.ncbi.nlm.nih.gov/2297576/ evidence: citations/murakami-1990-hkr-red-cell-isozyme.md
- PMID:10356311; DOI:10.1006/mgme.1999.2842 Murakami et al. 1999. Human HKR isozyme: organization of the hexokinase I gene, the erythroid-specific promoter, and transcription initiation site. https://pubmed.ncbi.nlm.nih.gov/10356311/ evidence: citations/murakami-1999-hkr-erythroid-promoter.md
- PMID:30778173; PMCID:PMC6777464; DOI:10.1038/s41431-019-0366-9 Okur et al. 2019. De novo variants in HK1 associated with neurodevelopmental abnormalities and visual impairment. https://pubmed.ncbi.nlm.nih.gov/30778173/ evidence: citations/okur-2019-de-novo-variants.md
- PMID:2612618; DOI:10.1111/j.1600-0609.1989.tb00333.x Ouwerkerk et al. 1989. Hexose monophosphate shunt activity in erythrocytes related to cell age. https://pubmed.ncbi.nlm.nih.gov/2612618/ evidence: citations/ouwerkerk-1989-hexose-monophosphate-shunt.md
- PMID:2920177; DOI:10.1016/0167-4889(89)90052-9 Ouwerkerk et al. 1989. Intracellular free magnesium and phosphorylated metabolites in hexokinase- and pyruvate kinase-deficient red cells measured using 31P-NMR spectroscopy. https://pubmed.ncbi.nlm.nih.gov/2920177/ evidence: citations/ouwerkerk-1989-intracellular-free-magnesium.md
- PMID:19096518; PMCID:PMC2596965; DOI:10.1371/journal.pgen.1000312 Paré et al. 2008. Novel association of HK1 with glycated hemoglobin in a non-diabetic population: a genome-wide evaluation of 14,618 participants in the Women's Genome Health Study. https://pubmed.ncbi.nlm.nih.gov/19096518/ evidence: citations/par-2008-novel-association-hk.md
- PMID:11783948; DOI:10.1006/bcmd.2001.0454 Peters et al. 2001. Downeast anemia (dea), a new mouse model of severe nonspherocytic hemolytic anemia caused by hexokinase (HK(1)) deficiency. https://pubmed.ncbi.nlm.nih.gov/11783948/ evidence: citations/peters-2001-downeast-anemia.md
- PMID:409574; DOI:10.1016/0009-8981(77)90279-0 Rijksen et al. 1977. Properties of human erythrocyte hexokinase related to cell age. https://pubmed.ncbi.nlm.nih.gov/409574/ evidence: citations/rijksen-1977-properties-human-erythrocyte.md
- PMID:35686139; PMCID:PMC9170004; DOI:10.1097/HS9.0000000000000739 Roy et al. 2022. The Use of Next-generation Sequencing in the Diagnosis of Rare Inherited Anaemias: A Joint BSH/EHA Good Practice Paper. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9170004/fullTextXML evidence: citations/roy-2022-next-generation-sequencing-rare.md
- PMID:29396846; DOI:10.1002/ajh.25058 Russo et al. 2018. Multi-gene panel testing improves diagnosis and management of patients with hereditary anemias. https://pubmed.ncbi.nlm.nih.gov/29396846/ evidence: citations/russo-2018-multi-gene-panel.md
- PMID:34532855; DOI:10.1111/cge.14058 Sasaki E et al. 2022. HK1 haemolytic anaemia in association with a neurological phenotype and co-existing CEP290 Meckel-Gruber in a Romani family. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=34532855&rettype=xml evidence: citations/sasaki-2022-hk1-haemolytic-anaemia.md
- PMID:42938308; PMCID:PMC13704587; DOI:10.3390/genes17101192 Scalais E et al. 2026. PHD Inhibitor Vadadustat: The First Drug Therapy for Triosephosphate Isomerase Deficiency. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&retmode=xml&id=PMC13704587 evidence: citations/scalais-2026-vadadustat-triosephosphate.md
- PMID:20858683; PMCID:PMC2992787; DOI:10.2337/db10-0502 Soranzo et al. 2010. Common variants at 10 genomic loci influence hemoglobin A₁(C) levels via glycemic and nonglycemic pathways. https://pubmed.ncbi.nlm.nih.gov/20858683/ evidence: citations/soranzo-2010-common-variants-genomic.md
- PMID:25190649; PMCID:PMC4224580; DOI:10.1167/iovs.14-15419 Sullivan LS et al. 2014. A dominant mutation in hexokinase 1 (HK1) causes retinitis pigmentosa. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=25190649&rettype=xml evidence: citations/sullivan-2014-dominant-mutation-hexokinase.md
- PMID:38415930; DOI:10.1111/bjh.19368 Ukonmaanaho EM et al. 2024. Biallelic hexokinase 1 (HK1) variants causative of non-spherocytic haemolytic anaemia: A case series with emphasis on the HK1 promoter variant and literature review. https://pubmed.ncbi.nlm.nih.gov/38415930/ evidence: citations/ukonmaanaho-2024-biallelic-hk1-variants.md
- PMID:6015552; DOI:10.1056/NEJM196701052760101 Valentine WN et al. 1967. Hereditary hemolytic anemia with hexokinase deficiency. Role of hexokinase in erythrocyte aging. https://pubmed.ncbi.nlm.nih.gov/6015552/ evidence: citations/valentine-1967-hereditary-hemolytic-hexokinase.md
- PMID:2990276; DOI:10.7326/0003-4819-103-2-245 Valentine et al. 1985. Hemolytic anemias and erythrocyte enzymopathies. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=2990276&retmode=xml evidence: citations/valentine-1985-hemolytic-anemias-erythrocyte.md
- PMID:12393545; DOI:10.1182/blood-2002-06-1851 van Wijk R et al. 2003. HK Utrecht: missense mutation in the active site of human hexokinase associated with hexokinase deficiency and severe nonspherocytic hemolytic anemia. https://pubmed.ncbi.nlm.nih.gov/12393545/ evidence: citations/vanwijk-2003-hk-utrecht-missense.md
- PMID:16051738; DOI:10.1182/blood-2005-04-1622 van Wijk et al. 2005. The energy-less red blood cell is lost: erythrocyte enzyme abnormalities of glycolysis. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16051738&retmode=xml evidence: citations/vanwijk-2005-energy-less-red-blood-cell.md
- PMID:2049468; DOI:10.1007/BF01703148 Vives Corrons et al. 1991. Heterozygous pyruvate kinase deficiency and severe hemolytic anemia in a pregnant woman with concomitant, glucose-6-phosphate dehydrogenase deficiency. https://pubmed.ncbi.nlm.nih.gov/2049468/ evidence: citations/vives-corrons-1991-heterozygous-pyruvate-kinase.md
- PMID:25316723; PMCID:PMC4224578; DOI:10.1167/iovs.14-15520 Wang F et al. 2014. A missense mutation in HK1 leads to autosomal dominant retinitis pigmentosa. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=25316723&rettype=xml evidence: citations/wang-2014-missense-mutation-hk1.md
- PMID:43028043; PMCID:PMC13762841; DOI:10.3390/ijms27219797 Wang et al. 2026. Evidence of Epistatic Interactive Effects of HK1 and GCK Genes on Circulating Hemoglobin A1c Levels in Humans. https://pubmed.ncbi.nlm.nih.gov/43028043/ evidence: citations/wang-2026-evidence-epistatic-interactive.md
- PMID:17267892; DOI:10.1097/01.AOG.0000250475.70320.10 Wax et al. 2007. Pyruvate kinase deficiency complicating pregnancy. https://pubmed.ncbi.nlm.nih.gov/17267892/ evidence: citations/wax-2007-pyruvate-kinase-deficiency-pregnancy.md
- PMID:41217551; PMCID:PMC12605489; DOI:10.1007/s10238-025-01896-5 Xie et al. 2025. The application of next-generation sequencing technology in congenital haemolytic anaemia: a systematic review and meta-analysis. https://pubmed.ncbi.nlm.nih.gov/41217551/ evidence: citations/xie-2025-next-generation-sequencing.md
- ClinVar:VCV000014915; ClinVar:VCV000014916; ClinVar:VCV000040213; ClinVar:VCV000055851; ClinVar:VCV000255483; ClinVar:VCV000372693; ClinVar:VCV000421007; ClinVar:VCV000439787; ClinVar:VCV000776515; ClinVar:VCV000811462; ClinVar:VCV000915369; ClinVar:VCV000971751; ClinVar:VCV000992937; ClinVar:VCV000992938; ClinVar:VCV000994062; ClinVar:VCV000994196; ClinVar:VCV000994250; ClinVar:VCV001029035; ClinVar:VCV001030655; ClinVar:VCV001032246; ClinVar:VCV001285347; ClinVar:VCV001285348; ClinVar:VCV001285349; ClinVar:VCV001438859; ClinVar:VCV001685345; ClinVar:VCV001695712; ClinVar:VCV003359004; ClinVar:VCV004532805; ClinVar:VCV004845902; ClinVar:VCV005007723; ClinVar:VCV005007724; ClinVar:VCV005007725; ClinVar:VCV005007726; ClinVar:VCV005019694 NCBI ClinVar 2026. ClinVar HK1 (gene) variant summary: germline classification counts and hexokinase-deficiency-linked VCV records. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=HK1[gene] evidence: citations/clinvar-2026-hk1-variant-classifications.md
- ENSEMBL:ENSG00000156515; rs1052996157; rs1368252153; rs1442725980; rs2132466354; rs57118523; rs756166032; rs775082107; rs778865187 gnomAD 2024. gnomAD v4 HK1 variant records and gene constraint (gnomAD API query). https://gnomad.broadinstitute.org/api (GraphQL query for gene HK1, dataset gnomad_r4) evidence: citations/gnomad-2024-hk1-variant-frequencies.md
- MESH:C562995 NLM MeSH 2026. Hexokinase Deficiency Hemolytic Anemia (MeSH supplementary concept C562995). https://id.nlm.nih.gov/mesh/C562995.json evidence: citations/mesh-2026-c562995-hexokinase-deficiency.md
- MGI:96103; NCBIGene:15275; OMIM:235700; OMIM:605285 MGI (Mouse Genome Informatics, The Jackson Laboratory) 2026. Hk1 MGI Mouse Gene Detail - MGI:96103 - hexokinase 1. https://www.informatics.jax.org/marker/MGI:96103 evidence: citations/mgi-2026-hk1-marker-phenotypes.md
- MGI:2151848; MGI:96103 MGI (Mouse Genome Informatics, The Jackson Laboratory) 2026. Hk1dea Spontaneous Allele Detail (MGI:2151848). https://www.informatics.jax.org/allele/MGI:2151848 evidence: citations/mgi-2026-hk1dea-allele.md
- MONDO:0009340; OMIM:235700; ORPHA:90031; MESH:C562995; MEDGEN:461693; GARD:0003672; DOID:0051006; UMLS:C3150343 MONDO Disease Ontology (Monarch Initiative) 2026. non-spherocytic hemolytic anemia due to hexokinase deficiency (MONDO:0009340) - MONDO record. https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0009340 evidence: citations/mondo-2026-hexokinase-deficiency-record.md
- NCBIGene:15275; NCBIGene:3098; OMIM:142600 NCBI Gene (RefSeq; Alliance of Genome Resources) 2026. Hk1 (Mus musculus) and HK1 (Homo sapiens) gene records: NCBI Gene summaries. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=15275,3098&retmode=json evidence: citations/ncbi-2026-hk1-gene-orthologs.md
- OMIM:235700; MONDO:0009340 OMIM / Human Phenotype Ontology (JAX) 2026. Hemolytic anemia, nonspherocytic, due to hexokinase deficiency (OMIM 235700) - HPO annotation record via Monarch/JAX ontology API. https://ontology.jax.org/api/network/annotation/OMIM:235700 evidence: citations/omim-235700-hpo-annotations.md
- ORPHA:90031; OMIM:235700; MONDO:0009340 Orphanet 2026. Non-spherocytic hemolytic anemia due to hexokinase deficiency (Orphanet ORPHA:90031). https://api.orphadata.com/rd-epidemiology/orphacodes/90031 evidence: citations/orphanet-2026-orpha90031-hexokinase-deficiency.md
- UniProt:P19367; GeneID:3098; ORPHA:90031; MIM:142600; MIM:235700; MIM:605285; MIM:617460; MIM:618547 UniProt Consortium 2026. UniProtKB P19367 (HXK1_HUMAN) Hexokinase-1: flat-file excerpt (function, catalytic activity, isoforms, domains, location, disease, cross-references). https://rest.uniprot.org/uniprotkb/P19367.txt evidence: citations/uniprot-2026-p19367-hexokinase-1.md


## Artifacts

- [PLAN.md](Non-spherocytic_Hemolytic_Anemia_Due_To_Hexokinase_Deficiency-deep-research-claude_managed_artifacts/PLAN.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 144 |
| Resolved | 144 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 100 |
| Quoted claims found in source | 71 |
| Quoted claims **not** found in source | 29 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 144 |
| On topic | 64 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:39766843` *(abstract only)*: "Hexokinase deficiency in human red blood cells was first linked to hereditary nonspherocytic hemolytic anemia by Valentine et al. in 1967"
  - closest text in source: "RESULTS: Up to this date, only around 37 cases of hexokinase deficiency associated with hereditary nonspherocytic hemolytic anemia have been documented around the world"
- `PMID:39766843` *(abstract only)*: "Hexokinase (HK) deficiency is a rare autosomal recessive inherited metabolic disorder that manifests itself as nonspherocytic hemolytic anemia."
  - closest text in source: "BACKGROUND: Hexokinase (HK) deficiency is a rare autosomal recessively inherited disease manifested by chronic nonspherocytic hemolytic anemia"
- `PMID:39766843` *(abstract only)*: "To date, only two other cases of a coincidence of Gilbert syndrome and hexokinase deficiency have been described by Koralkova P et al. in 2016"
  - closest text in source: "We reviewed 37 cases of patients with hexokinase deficiency described so far, focusing on the severity of the disease, clinical presentation, treatment applied, and genetic test results"
- `PMID:39766843` *(abstract only)*: "Severe manifestation is more likely when hexokinase activity is critically reduced, when triggers such as infections or oxidative stress exacerbate hemolysis, or splenic hyperactivity worsens anemia and hemolysis."
  - closest text in source: "RESULTS: Up to this date, only around 37 cases of hexokinase deficiency associated with hereditary nonspherocytic hemolytic anemia have been documented around the world"
- `PMID:40862242` *(abstract only)*: "Management of HK deficiency is variable with some patients spontaneously improving and some responding to splenectomy."
  - closest text in source: "A splenectomy was performed at 3 years of age"
- `PMID:39766843` *(abstract only)*: "Of the thirty-seven patients reviewed, the fifteen of them (41%), had a severe form of hemolytic anemia, often requiring continuous blood transfusions."
  - closest text in source: "In patients with severe anemia, the treatment is multiple blood transfusions followed by iron chelation therapy"
- `PMID:39766843` *(abstract only)*: "jaundice was observed in twelve patients (32%) and spleen enlargement in eleven of them (30%), and psychomotor developmental delay was seen in nine patients (24%)."
  - closest text in source: "We reviewed 37 cases of patients with hexokinase deficiency described so far, focusing on the severity of the disease, clinical presentation, treatment applied, and genetic test results"
- `PMID:39766843` *(abstract only)*: "Other less common symptoms presented by patients with hexokinase deficiency included fatigue and cholelithiasis."
  - closest text in source: "We reviewed 37 cases of patients with hexokinase deficiency described so far, focusing on the severity of the disease, clinical presentation, treatment applied, and genetic test results"
- `PMID:40862242` *(abstract only)*: "neonatal or fetal presentation"
  - Text part not found as substring: 'neonatal or fetal presentation' (note: only abstract available for PMID:40862242, full text may contain this excerpt)
- `PMID:40862242` *(abstract only)*: "had normal growth and development as defined by meeting developmental milestones."
  - Text part not found as substring: 'had normal growth and development as defined by meeting developmental milestones.' (note: only abstract available for PMID:40862242, full text may contain this excerpt)
- `PMID:39766843` *(abstract only)*: "approximately 37 cases"
  - Text part not found as substring: 'approximately 37 cases' (note: only abstract available for PMID:39766843, full text may contain this excerpt)
- `PMID:40862242` *(abstract only)*: "Two very similar duplications have been reported in GnomAD in the heterozygous state in eight individuals, six of whom were of South Asian ancestry, suggesting a possible founder effect."
  - closest text in source: "His promoter duplication may have a founder effect in South Asia."
- `PMID:39766843` *(abstract only)*: "Severe manifestation is more likely when hexokinase activity is critically reduced, when triggers such as infections or oxidative stress exacerbate hemolysis, or splenic hyperactivity worsens anemia and hemolysis."
  - closest text in source: "RESULTS: Up to this date, only around 37 cases of hexokinase deficiency associated with hereditary nonspherocytic hemolytic anemia have been documented around the world"
- `PMID:39766843` *(abstract only)*: "splenic hyperactivity worsens anemia and hemolysis"
  - closest text in source: "In patients with severe anemia, the treatment is multiple blood transfusions followed by iron chelation therapy"
- `PMID:40862242` *(abstract only)*: "causes hereditary hemolytic anemia with neonatal or fetal presentation"
  - closest text in source: "MAIN SYMPTOMS: This patient presented with hemolytic anemia in the newborn period"
- `PMID:40862242` *(abstract only)*: "Management of HK deficiency is variable with some patients spontaneously improving and some responding to splenectomy."
  - closest text in source: "A splenectomy was performed at 3 years of age"
- `PMID:39766843` *(abstract only)*: "Up to this date, approximately 37 cases of this disease have been reported worldwide"
  - closest text in source: "RESULTS: Up to this date, only around 37 cases of hexokinase deficiency associated with hereditary nonspherocytic hemolytic anemia have been documented around the world"
- `PMID:42934894` *(abstract only)*: "fewer than 50 cases have since been described worldwide"
  - Text part not found as substring: 'fewer than 50 cases have since been described worldwide' (note: only abstract available for PMID:42934894, full text may contain this excerpt)
- `PMID:39766843` *(abstract only)*: "Nine of them (24%) presented a mild pattern of chronic hemolytic anemia, and only six patients (16%) had either a pattern of compensated HA or an asymptomatic disease course."
  - closest text in source: "Most patients present with a mild to severe course of the disease (fetal hydrocephalus, neonatal hyperbilirubinemia, severe anemia)"
- `PMID:42934894` *(abstract only)*: "coexists with a current asymptomatic clinical state"
  - closest text in source: "We integrated population-scale genetics, hemolytic testing, and multi-omic data from the REDS RBC-Omics cohorts with comprehensive clinical, metabolomic, lipidomic, oxylipin, and proteomic profiling of erythrocytes and plasma from an individual carrying the HK1 p.Arg12Ter variant, predicted to cause complete loss-of-function of the erythroid-specific HK1-R isoform"
- `PMID:40862242` *(abstract only)*: "Two very similar duplications have been reported in GnomAD in the heterozygous state in eight individuals, six of whom were of South Asian ancestry, suggesting a possible founder effect."
  - closest text in source: "His promoter duplication may have a founder effect in South Asia."
- `PMID:30358897` *(abstract only)*: "reticulocytosis is not proportional to the severity of hemolysis"
  - Text part not found as substring: 'reticulocytosis is not proportional to the severity of hemolysis' (note: only abstract available for PMID:30358897, full text may contain this excerpt)
- `PMID:30358897` *(abstract only)*: "is not hampered by the presence of transfused red blood cells"
  - Text part not found as substring: 'is not hampered by the presence of transfused red blood cells' (note: only abstract available for PMID:30358897, full text may contain this excerpt)
- `PMID:30358897` *(abstract only)*: "facilitates family screening and prenatal testing"
  - Text part not found as substring: 'facilitates family screening and prenatal testing' (note: only abstract available for PMID:30358897, full text may contain this excerpt)
- `PMID:40862242` *(abstract only)*: "had normal growth and development as defined by meeting developmental milestones"
  - Text part not found as substring: 'had normal growth and development as defined by meeting developmental milestones' (note: only abstract available for PMID:40862242, full text may contain this excerpt)
- `PMID:40862242` *(abstract only)*: "a lack of diagnosis led him to the Undiagnosed Diseases Network"
  - closest text in source: "INTRODUCTION: Molecular analysis of red cell disorders has revolutionized diagnosis, however, there remain challenges"
- `PMID:40862242` *(abstract only)*: "Management of HK deficiency is variable with some patients spontaneously improving and some responding to splenectomy"
  - closest text in source: "A splenectomy was performed at 3 years of age"
- `PMID:34627331` *(abstract only)*: "inappropriate therapies such as splenectomy"
  - Text part not found as substring: 'inappropriate therapies such as splenectomy' (note: only abstract available for PMID:34627331, full text may contain this excerpt)
- `PMID:34627331` *(abstract only)*: "novel specific treatments such as mitapivat in PKD"
  - Text part not found as substring: 'novel specific treatments such as mitapivat in PKD' (note: only abstract available for PMID:34627331, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:31119733`: "ambiguity due to multiple Isoforms"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:35686139`: "history and examination, full blood count, reticulocyte count, and haemolytic markers, before selecting specialised tests"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 100 |
| Resolved | 46 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 54 |
| Terms whose name was checked | 19 |
| Terms named correctly | 17 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0009340` (28 mentions) - the report calls it "a very rare condition", "MONDO", "hemolytic anemia due to hexokinase deficiency", "Approximately 20 cases of this condition have been described to date"; MONDO calls it **non-spherocytic hemolytic anemia due to hexokinase deficiency**
- `HP:0011031` (1 mention) - the report calls it "Iron overload"; HP calls it **Abnormality of iron homeostasis**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0009340` - called "a very rare condition", "MONDO", "hemolytic anemia due to hexokinase deficiency", "Approximately 20 cases of this condition have been described to date"
- `OMIM:235700` - called "is caused by homozygous or compound heterozygous mutation in the HK1 gene (142600)", "associated deficiency of leukocyte hexokinase", "a child with anemia present from birth and deficiency of red cell hexokinase"
- `ORPHA:90031` - called "Orphanet", "ICD-10: D55.2 (Orphanet mapping: NTBT, narrower than the targeted code)", "Seventeen affected families have been reported so far"
- `UniProt:P19367` - called "hemolytic anemia as the predominant clinical feature", "Catalyzes the phosphorylation of various hexoses, such as D", "Defective HK1 causes hexokinase deficiency (HK deficiency)", "Erythrocyte, R", "Erythrocyte specific"
- `MGI:96103` - called "NCBI Gene 15275", "hexokinase 1"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `UniProt`, `MIM`, `GeneID`, `ClinVar`, `MGI`, `Gene`, `NCBIGene`, `GARD`, `UMLS`.
