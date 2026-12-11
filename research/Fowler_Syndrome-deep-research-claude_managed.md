---
provider: claude_managed
model: claude-opus-5-5
cached: false
start_time: '2026-12-03T14:48:53.004771'
end_time: '2026-12-03T15:07:26.058510'
duration_seconds: 1113.05
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Fowler Syndrome
  mondo_id: MONDO:0009168
  category: Mendelian
  causal_genes: FLVCR2
  omim_id: OMIM:225790
  synonyms: Encephaloclastic proliferative vasculopathy; cerebral proliferative glomeruloid
    vasculopathy; hydrocephaly/hydranencephaly due to cerebral vasculopathy; proliferative
    vasculopathy and hydranencephaly/hydrocephaly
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
  session_id: sesn_01C1nPznWNv5muirQXDL3mRJ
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
  grader_explanation: 'An independent grader found all criteria met:


    - Research report on Fowler syndrome (FLVCR2) meeting the evidence, traceability,
    alignment, relevance, structure and coverage rubric (met): I read REPORT.md (710
    lines), PLAN.md and 111 files in citations/ (about 55 evidence files, each with
    a findings card). EVIDENCE: The evidence files I sampled (Meyer 2010 full text,
    Kalailingam 2020, De Luca 2020, Kvarnung 2015, gnomAD raw GraphQL JSON, Radio
    2018 full text) hold retrieved source text, and their frontmatter identifiers
    match source_url and body. Where a source had no abstract, the file says so honestly
    (Al-Murshedi: ''(no abstract in PubMed record)''). TRACEABILITY: Every one of
    the 35 PMIDs cited in the report resolves to an evidence file. Running the agent''s
    checker against REPORT.md found 193 quotations with 1 failure. That failure is
    a false positive: the regex caught text running between two separate quotes, not
    a real quotation. I checked several quotes by hand and found them word for word:
    ''Only 6/72 (8%) survived beyond birth'', ''confirms the genetic homogeneity'',
    the 30-FADS-case statement and the 646 control chromosomes in Meyer, and ''choline
    exporter at the BBB'' in Nguyen. ALIGNMENT: The claims I checked match their sources:
    the mouse KO phenotypes, the survivor phenotypes, the series frequencies (7/7,
    14/14, 16/16; 12/14 contractures, 11/14 pterygia), the gnomAD metrics and the
    ClinVar counts. The report states disagreements openly rather than citing one
    side. Examples: heme vs choline substrate, importer (Cater 2024) vs exporter (Nguyen
    2024), allelic heterogeneity (Lalonde) vs ''genetic homogeneity'' (Radio), and
    destructive vs neuroectodermal-failure pathogenesis. It also flags the Huang 2026
    review''s ''definitively resolves'' as stronger than the primary data. RELEVANCE:
    The sources are mostly primary literature (autopsy series, gene discovery, mouse
    models, structural papers) plus authoritative databases. Sections draw on several
    sources each. STRUCTURE: The report follows the template''s 15 sections, as the
    task required. It opens by naming the causal gene, then gives an interpretation/disambiguation
    paragraph and a key-findings summary. Section 6 opens with a numbered causal chain
    that labels each step demonstrated or inferred and shows the branches, as requested.
    Ontology suggestions (HPO with frequencies, GO, CL, UBERON, CHEBI, NCIT) are included
    and flagged where unconfirmed. Open Questions and References sections are present,
    with one line per source giving its identifier, citation and evidence file. COVERAGE:
    All 10 PLAN sub-questions are answered. Findings I sampled from cards (Duffy heme
    importer, Nel Km values and pH dependence, Rocha MCA-RA differential, Huang review
    ferroptosis and contrary note, HPA ''Detected in many'', Lalonde nonconsanguineous
    compound hets, Harding 13-week detection) all appear in the report. Minor flaws
    that do not change the score: (1) A small inconsistency on the survivor variant.
    The summary and tables give c.1289C>T as p.Thr430Met, citing ClinVar, but Section
    11 says ''The cards do not give the protein effect of c.1289C>T''. (2) A duplicate
    evidence file (deluca-2020-expanding-clinical-spectrum-survival.md) returns an
    I/O error, but the report does not reference it. (3) Some subsections lean on
    bullet lists, which the template structure allows.'
  input_tokens: 620
  output_tokens: 468865
  cache_read_input_tokens: 12870125
  web_search_requests: 7
  web_fetch_requests: 0
  list_cost_usd: 5.13
  active_seconds: 2975.2
  evidence_check:
    evidence_files: 55
    cited_identifiers: 38
    cited_without_evidence: []
    quotes_checked: 96
    quotes_anchored: 96
    unanchored_quotes: []
  repair_rounds: 0
citation_count: 50
reference_validation:
  total_references: 38
  verified: 38
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 96
  quotes_valid: 89
  quotes_unsupported: 7
  unsupported_quote_references:
  - PMID:20206334
  - PMID:37100056
  relevance_assessed: 38
  on_topic: 25
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 65
  verified: 53
  not_found: 0
  obsolete: 0
  unverifiable: 12
  confabulation_rate: 0.0
  labels_checked: 23
  labels_matching: 19
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: MONDO:0009168
    reported_labels:
    - Any disorder of development or morphogenesis in which the cause of the disease
      is a variation in the FLVCR2 gene
    - MONDO
    - proliferative vasculopathy and hydranencephaly-hydrocephaly syndrome
    - Appears in the MONDO cross-reference list
    - usually prenatally lethal
    ontology_label: proliferative vasculopathy and hydranencephaly-hydrocephaly syndrome
  - term_id: HP:0002304
    reported_labels:
    - no frequency
    ontology_label: Akinesia
  - term_id: GO:0015232
    reported_labels:
    - disputed evidence
    ontology_label: heme transmembrane transporter activity
  - term_id: CHEBI:15354
    reported_labels:
    - UniProt:Q9UPI3
    - choline
    ontology_label: choline
  unresolvable_prefixes:
  - OMIM
  - Orphanet
  - NCBIGene
  - ORPHA
  - MGI
  - ClinicalTrials.gov
  - RGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  claude_managed: 1
artifacts:
- filename: PLAN.md
  path: Fowler_Syndrome-deep-research-claude_managed_artifacts/PLAN.md
  media_type: text/plain
  source: claude_managed
  data_storage_id: file_01PzqwYQdpBeWeAzqwXSpSgz
  description: null
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Fowler Syndrome
- **MONDO ID:** MONDO:0009168 (if available)
- **Causal gene(s):** FLVCR2
- **OMIM:** OMIM:225790
- **Synonyms:** Encephaloclastic proliferative vasculopathy; cerebral proliferative glomeruloid vasculopathy; hydrocephaly/hydranencephaly due to cerebral vasculopathy; proliferative vasculopathy and hydranencephaly/hydrocephaly
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Fowler Syndrome** covering all of the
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

# Fowler Syndrome (Proliferative Vasculopathy and Hydranencephaly-Hydrocephaly; FLVCR2-related) — Disease Characteristics Review

**Target:** Fowler syndrome, MONDO:0009168, OMIM:225790. **Causal gene: *FLVCR2*** (feline leukemia virus subgroup C receptor-related protein 2; HGNC:20105; NCBI Gene 55640; OMIM gene 610865; UniProt Q9UPI3; aliases MFSD7C, SLC49A2; chromosome 14q24.3). Biallelic (homozygous or compound heterozygous) *FLVCR2* variants cause the disease [PMID:20206334].

**Interpretation of the question.** The request is a knowledge-base-style review following the 15-section template supplied. Fowler syndrome here means the autosomal recessive cerebral proliferative glomeruloid vasculopathy with hydranencephaly-hydrocephaly (PVHH). It is distinct from the urological Fowler's syndrome — urethral sphincter dysfunction, MONDO:0017200 — and from *FLVCR1*-related disorders, which are not covered. Template items that do not apply to this disorder (for example infectious agents, pharmacogenomics, vaccination, cancer-style staging) are marked as not applicable rather than left out. Ontology identifiers (HPO, GO, CL, UBERON, CHEBI, NCIT) are suggestions. HPO identifiers with frequencies come from the HPO annotation of OMIM:225790. Other ontology IDs that writers gave from general knowledge, or flagged as ID to be confirmed, should be checked before they are entered into a database.

**Evidence base.** Evidence came from two retrieval rounds and is held in `citations/`: about 50 distinct sources (some papers have duplicate evidence files from parallel retrievers), each with an evidence file and a findings card. They include the gene-discovery papers (2010), the main fetal autopsy series (Harper 1983, Norman 1988, Harding 1995, Bessières-Grattagliano 2009, Williams 2010), reports of survivors (Kvarnung 2015, De Luca 2020), variant reports from 2018 to 2026, mouse models (Santander 2020, Kalailingam 2020, Nguyen 2024), transporter biochemistry and structure papers (Duffy 2010, Kenny 2023, Cater 2024, Ri 2024, Nel 2026), and records from MONDO, Orphanet, HPO, HGNC, NCBI Gene, UniProt, ClinVar, gnomAD and ClinicalTrials.gov. Most of the clinical evidence is human case and autopsy data. Most of the evidence on mechanism comes from mouse and in-vitro studies. Most papers were available only as abstracts; Meyer 2010, Radio 2018, Kenny 2023 and Nel 2026 were read in full.

## Summary of key findings

- **Disease.** Fowler syndrome is a rare autosomal recessive malformation syndrome and is usually lethal before birth. Its hallmark is a CNS-restricted proliferative glomeruloid vasculopathy that causes encephaloclastic destruction with calcification. This leads to hydranencephaly or severe hydrocephaly, together with fetal akinesia deformation sequence (arthrogryposis, pterygia, micrognathia). Identifiers include MONDO:0009168, OMIM 225790, Orphanet 221126 ("Fowler vasculopathy"), MeSH C565593, GARD 0017138 and UMLS C1856972. No ICD-11 code was found; ICD-10 Q04.8 is only a narrower-than Orphanet mapping (Section 1).
- **Phenotype frequencies.** The glomeruloid CNS vasculopathy was present in every fetus of three autopsy series (7/7, 14/14, 16/16). In Meyer's 7 fetuses, ventriculomegaly was seen in 6/6, joint contractures in 6/7 and hydranencephaly in only 3/7. In Williams' 14 fetuses, contractures were seen in 12, pterygia in 11 and micrognathia in 10. Diagnosis is usually made between 13 and 27 weeks of gestation, and first-trimester detection at 12–13 weeks has been reported (Sections 3, 8).
- **Genetics.** More than ten genotypes have been reported, including missense, frameshift, splice and in-frame indel variants and a large deletion. One recurrent missense, c.1289C>G p.(Thr430Arg), was found in three Pakistani families. A shared haplotype points to a founder allele in two Turkish families. ClinVar lists 307 *FLVCR2* records. gnomAD shows no loss-of-function constraint, as expected for a recessive gene. Genotype–phenotype correlation is weak. A hypomorphic p.(Arg492Trp) allele with residual transport activity still caused a fetal phenotype (Section 4).
- **Survival.** A systematic review found that only 6 of 72 reported patients (8%) survived beyond birth. The survivors (a sibling pair homozygous for c.1289C>T p.(Thr430Met), and three siblings with c.327T>A/c.887C>T) have severe disability, seizures, calcifications and ventriculomegaly. One of the three siblings was milder (Sections 3, 11).
- **Mechanism.** FLVCR2 is a major-facilitator-superfamily transporter. It was first proposed to import heme. Work from 2023 to 2026, including cryo-EM structures, identifies it as a choline (and ethanolamine) transporter at the blood–brain barrier. The direction of transport is disputed: Cater 2024 reports an importer, Nguyen 2024 an exporter. *Flvcr2*/*Mfsd7c*-deficient mice reproduce the core lesion: failed CNS angiogenic sprouting, glomeruloid vessel tufts, hypoxia, infarction and neuronal death, while the blood–brain barrier stays intact. How the substrate defect leads to failed sprouting has not been shown (Sections 6, 15).
- **Diagnosis, treatment and prevention.** Diagnosis combines prenatal ultrasound or MRI, fetal neuropathology and *FLVCR2* sequencing (single gene, exome or genome, ideally trio). There is no disease-modifying therapy and no interventional trial; the only registered study is the observational French registry NCT03293134. Prevention depends on genetic counselling for this autosomal recessive condition, prenatal diagnosis and preimplantation testing. One report showed that expanded carrier screening can miss rare *FLVCR2* variants (Sections 10, 12, 13).
- **Other species.** Orthologs are found across vertebrates and invertebrates (mouse *Flvcr2*/*Mfsd7c*, rat, zebrafish *flvcr2a*/*flvcr2b*, *Xenopus*, *Drosophila*, *C. elegans*). No naturally occurring animal disease was confirmed, because the OMIA check was inconclusive (Section 14).



## 1. Disease Information

### Overview

Fowler syndrome is also called proliferative vasculopathy and hydranencephaly-hydrocephaly syndrome (PVHH). MONDO defines it as "Any disorder of development or morphogenesis in which the cause of the disease is a variation in the FLVCR2 gene." (MONDO:0009168) It is characterized by hydranencephaly, glomeruloid vasculopathy of the CNS and retina, polyhydramnios, and fetal akinesia with arthrogryposis, and it is usually prenatally lethal (MONDO:0009168). Orphanet's typology is "Malformation syndrome" (Orphanet:221126). Its inheritance is autosomal recessive, and the causal gene is FLVCR2 at 14q24.3 (HGNC:20105; NCBIGene:55640).

The core pathology is a glomeruloid vasculopathy. In one series, brain histology showed "the characteristic glomeruloid vascular proliferation of Fowler syndrome in all cases, but with variable extent of involvement of the central nervous system" (PMID:20014121). That series (14 fetuses, 10 families) also found dystrophic calcification and necrosis in every case, and no typical proliferative vasculopathy outside the CNS (PMID:20014121). Typical extracranial anomalies in the same series were joint contractures (12 fetuses), pterygia (11), micrognathia (10), cystic hygroma (2) and cleft palate (1) (PMID:20014121).

Orphanet's definition notes rare survivors: "In rare reported cases that survived beyond infancy" there are severe intellectual and neurologic disability, seizures, microcephaly and absence of functional movements (Orphanet:221126). A sibling pair with homozygous FLVCR2 c.1289C>T who survived beyond infancy was reported (PMID:25677735). A systematic review found that "Only 6/72 (8%) survived beyond birth." (PMID:32333401)

### Identifiers

| Resource | Identifier | Notes |
|---|---|---|
| MONDO | MONDO:0009168 | "proliferative vasculopathy and hydranencephaly-hydrocephaly syndrome" (MONDO:0009168) |
| OMIM (phenotype) | 225790 | Cross-referenced by MONDO and Orphanet (Orphanet:221126) |
| OMIM (gene) | 610865 | FLVCR2 gene entry (HGNC:20105) |
| Orphanet | ORPHA:221126 "Fowler vasculopathy" | Exact mapping to OMIM 225790 and UMLS C1856972 (Orphanet:221126) |
| ICD-10 | Q04.8 (Orphanet mapping only) | Orphanet flags the ORPHAcode as narrower than the target code ("NTBT") (Orphanet:221126). A separate Orphanet disease page (data_id 18946) shows ICD-10 as "-", i.e. not assigned (Orphanet-data_id:18946). So there is no dedicated ICD-10 code. |
| ICD-11 | None found | No ICD-11 mapping appears in the Orphadata record (Orphanet:221126), and none is in MONDO's cross-references (MONDO:0009168). A code may exist elsewhere; this review could not confirm one. |
| ICD-9 | 596.59 | Appears in the MONDO cross-reference list (MONDO:0009168). The cards do not explain this code, and it should be checked before use. |
| MeSH | C565593 | (MONDO:0009168) |
| GARD | 0017138 | (MONDO:0009168) |
| MedGen | 384026 | (MONDO:0009168) |
| UMLS | C1856972 | (MONDO:0009168; Orphanet:221126) |
| DOID | 0111666 | (MONDO:0009168) |
| MedDRA | 10071718 | (MONDO:0009168) |

The Orphanet page with data_id 18946 has no verified ORPHA number, so ORPHA:221126 is used as the Orphanet code.

### Synonyms and alternative names

MONDO's exact synonyms are EPV; Fowler vasculopathy; PVHH; cerebral proliferative glomeruloid vasculopathy; encephaloclastic proliferative vasculopathy; and hydranencephaly, Fowler type (MONDO:0009168). Other names in the literature are Fowler syndrome, "proliferative vasculopathy and hydranencephaly-hydrocephaly", and "encephaloclastic proliferative vasculopathy" (OMIM#225790) (PMID:19635601). One series proposes "Fowler-like syndromes" for focal forms of the vasculopathy (PMID:19635601). The gene has the aliases MFSD7C, SLC49A2, CCT and FLJ20371, and the previous symbol C14orf58 (HGNC:20105). NCBI also lists EPV and PVHH as gene aliases (NCBIGene:55640).

### Disambiguation

Three things named "Fowler" or "FLVCR" must not be confused with this disease:
- **Fowler urethral sphincter dysfunction syndrome**, MONDO:0017200,. MONDO warns: "Please do not confuse with MONDO:0017200 Fowler urethral sphincter dysfunction syndrome" (MONDO:0009168). Orphanet lists it separately, as ORPHA:2795 with ICD-10 N36.8 (Orphanet-data_id:18946).
- **Disorders of FLVCR1.** FLVCR1 is the paralogue; FLVCR2 and FLVCR1 "share 60% amino acid sequence identity across their 12 transmembrane domains" (PMID:20206334).
- **Sporadic encephaloclastic hydranencephaly**, which "can be readily differentiated by microscopic examination" (PMID:7770122).

### History of the name

Fowler described the entity in 1972, per a later review: "a stereotyped lethal fetal phenotype associating hydranencephaly-hydrocephaly with limb deformities, called Fowler syndrome" (PMID:19635601). In the original family, "five sisters were affected by a prenatally lethal disorder diagnosed between 26 and 33 wks of gestation" (PMID:20206334). Later reports in the cards:
- Two female siblings with a hydranencephalic-hydrocephalic syndrome, with a proliferative vasculopathy throughout the CNS and the inference that the defect "probably is inherited as an autosomal recessive trait" (PMID:6852387).
- The "third family", in which involvement of both sexes suggested autosomal recessive inheritance (PMID:3270051).
- The "fourth report of Fowler-type hydranencephaly", described as the first case in Europe and the first in an Asian family, in a 17-week fetus (PMID:7770122).

Early interpretations differed. The condition was first "interpreted as destructive, perhaps due to" infection, and one group proposed instead a primary failure of neuroectodermal cells in the ventricular zone (PMID:3270051). The 1995 report favoured a primary role for the glomeruloid vasculopathy at the time of vascular invasion of the cerebral mantle in the first trimester (PMID:7770122). Genetic confirmation came in 2010. Autozygosity mapping in consanguineous families gave linkage to 14q24.3, and sequencing found FLVCR2 mutations (PMID:20206334). Two other groups reported FLVCR2 variants in the same year (PMID:20690116; PMID:20518025).

### Source of the information

The disease description rests on individual-patient data. These are case reports and autopsy or fetopathology series: 14 fetuses from 10 families (PMID:20014121), 16 fetuses from 8 families (PMID:19635601), and small genetic studies of 2 to 7 fetuses (PMID:20206334; PMID:20518025). A systematic review pooled 69 individual patients from 30 articles (72 with the authors' own cases) (PMID:32333401).

Aggregated resources add little independent data. MONDO, Orphanet, HPO and ClinVar give definitions and cross-references. The HPO annotation frequencies for OMIM:225790 come from a single paper of 7 cases (PMID:20206334). The Orphanet prevalence class (<1/1,000,000) appears only as an unreferenced database entry (Orphanet-data_id:18946).

The evidence is therefore dominated by small, mostly prenatal or autopsy-based series. The series may overlap, and the cards do not allow this to be checked.


## 2. Etiology

### Causal factors

Fowler syndrome (PVHH) is a monogenic, autosomal recessive disorder of brain angiogenesis caused by biallelic variants in *FLVCR2* at 14q24.3. The causal gene was identified by autozygosity mapping in three consanguineous Pakistani families, with "five different germline mutations in FLVCR2 in five families" (PMID:20206334); a contemporaneous study mapped a 14 Mb locus in three multiplex consanguineous families and then identified "mutations and a large deletion in the FLVCR2 gene" (PMID:20690116). Evidence type: human genetics. Homozygous and compound-heterozygous genotypes are both documented (PMID:20206334; PMID:29500860; PMID:42983679).

*Mechanistic summary.* FLVCR2 is a 12-transmembrane major facilitator superfamily protein. Its substrate is disputed. Older work proposed a heme importer, and a Fowler-syndrome report argued for heme deficiency as "the major pathogenic mechanism" (PMID:29500860, modelling only). Structural and transport studies in 2024 instead showed FLVCR2 is "a BBB choline transporter and is responsible for the majority of choline uptake into the brain" (PMID:38693257; mouse and in vitro), and that FLVCR1 and FLVCR2 facilitate choline and ethanolamine transport, with earlier heme models lacking "conclusive biochemical and detailed molecular evidence" (PMID:38778100; in vitro). A mouse-knockout study contradicts the importer direction and concludes MFSD7c is "a choline exporter at the BBB" (PMID:38302740). NCBI's RefSeq summary calls the protein a calcium transporter (NCBIGene:55640). These models are unreconciled (see Section 4). Patient missense variants reduced or abolished choline transport in vitro (PMID:38302740), and one variant, p.(Arg492Trp), retained 25-30% net activity yet was found in a fetus with PVHH (PMID:40133703). The pathway from transporter loss to glomeruloid vasculopathy is not established in the cards.

### Genetic risk factors

- **Causal variants:** see Section 4; ClinVar holds 25 pathogenic, 14 likely pathogenic and 2 pathogenic/likely pathogenic records for the gene, including some copy-number records (ClinVar:FLVCR2).
- **Susceptibility loci:** none reported; the cards describe no common-variant or polygenic risk.
- **Modifier genes:** none identified. The authors of a hypomorphic-variant case propose that "extragenetic factors" may be involved (PMID:40133703), and siblings sharing one genotype differed in severity (PMID:32333401). Neither study identifies a modifier.
- **Carrier status:** parents of affected fetuses were heterozygous and healthy (PMID:29500860). Routine carrier screening can miss the disease: a couple with a negative 400-condition expanded screen conceived an affected fetus, since screening "is limited in identifying rare genetic variants" (PMID:40660053; single case).
- **Allelic and genetic heterogeneity:** exome sequencing of two nonconsanguineous fetuses found "a high level of allelic heterogeneity" (PMID:20518025), whereas another report states it "confirms the genetic homogeneity of Fowler syndrome" (PMID:29500860). These statements may differ in scope (one gene versus many alleles), but they are not reconciled by the sources. No second disease gene is reported in the cards.

### Environmental and demographic risk factors

*Consanguinity and ancestry.* Three of five kindreds in the discovery study were consanguineous Pakistani families sharing one homozygous missense variant, and two were nonconsanguineous Northern European compound heterozygotes (PMID:20206334). Six of ten families in a clinicopathological series were consanguineous (PMID:20014121). A shared haplotype in two Turkish families suggested a founder mutation (PMID:20690116). The Ser203Tyr family was suspected, not proven, to be consanguineous (PMID:29500860).

*Sex and age.* Both karyotypic sexes were affected (46,XY and 46,XX fetuses; PMID:20206334). The cards give no sex ratio, no maternal-age effect and no population incidence. Parental ages in individual reports (28 years, PMID:29500860; both 39, PMID:40660053) are descriptive, not risk estimates.

*Family history.* Recurrence in sibships is documented: five sisters in the 1972 family (PMID:20206334), affected sibs in four of ten families (PMID:20014121), and a second affected pregnancy six months after the first (PMID:29500860).

*Cocaine exposure.* One case report describes a male infant with hydranencephaly, a previously unreported "six amino acid deletion in one copy of the FLVCR2 gene", and maternal cocaine use with poor prenatal care. He survived with developmental delay (PMID:25131804). The authors discuss "a synergistic effect between the FLVCR2 genetic mutation and environmental cocaine exposure" (PMID:25131804). Only one allele is reported, so the recessive diagnosis is unconfirmed, and one case cannot establish causation.

### Protective factors

No genetic or environmental protective factor is established. As a hypothesis only: in *Flvcr1* knockout mouse embryos (not *Flvcr2*), maternal choline supplementation "partially restored the metabolic defects" and improved viability, though high-dose choline was toxic and rescue was incomplete (PMID:37100056). Because FLVCR2 is also a choline transporter and may partly compensate for FLVCR1 in cells (PMID:37100056), a choline-related benefit in Fowler syndrome is conceivable. No *Flvcr2* or human data support it.

### Gene-environment interactions

The only proposed interaction is the speculative cocaine case above (PMID:25131804). No systematic study exists.


## 3. Phenotypes

Fowler syndrome (PVHH; MONDO:0009168; OMIM:225790) is defined by a stereotyped combination of destructive brain lesions, a CNS-restricted glomeruloid vasculopathy and fetal akinesia. HPO/OMIM annotation describes it as "characterized by hydranencephaly, distinctive glomeruloid vasculopathy in the central nervous system and retina, polyhydramnios and fetal akinesia with arthrogryposis" and "usually prenatally lethal" [MONDO:0009168]. All data below are **human clinical** (fetal ultrasound and autopsy) unless stated. Per-case frequencies are small-series counts and are not population frequencies. Onset is congenital in every case (HP:0003577, 7/7 [PMID:20206334]). Severity is lethal in the classical form, so progression, remission and quality-of-life fields are mostly not applicable (see below and Section 8).

### 3.1 Main phenotype table: classical (fetal lethal) form

Frequencies come from three series. **M** is Meyer 2010 (7 fetuses, 5 families; HPO frequencies are the HPO annotation of this series) [PMID:20206334]. **W** is Williams 2010 (14 fetuses, 10 families) [PMID:20014121]. **B** is Bessières 2009 (16 fetuses, 8 families) [PMID:19635601]. "Onset" is the gestational age at which the sign was detected.

| Phenotype (type) | HPO term | Frequency | Onset / detection | Evidence |
|---|---|---|---|---|
| Glomeruloid vascular proliferation, CNS (pathology) | Glomeruloid vasculopathy, label only (ID to be confirmed) | M 7/7; W 14/14 ("in all cases"); B 16/16 | Prenatal; first-trimester pathogenesis proposed | [PMID:20206334], [PMID:20014121], [PMID:19635601] |
| Hydranencephaly (sign/pathology) | Hydranencephaly HP:0002324 | M 3/7 (HPO) | Seen at 13–24 wk | [PMID:20206334] |
| Hydrocephalus (sign) | Hydrocephalus HP:0000238 | M 5/7 (HPO); W ultrasound hydrocephaly in 12/14 ("all except two") | 13–24 wk | [PMID:20206334], [PMID:20014121] |
| Ventriculomegaly (sign) | Ventriculomegaly HP:0002119 | M 6/6 (HPO denominator) | 13–24 wk | [PMID:20206334] |
| Brainstem hypoplasia (pathology) | Hypoplasia of the brainstem HP:0002365 | M 2/7 | Prenatal | [PMID:20206334] |
| Cerebellar hypoplasia or Dandy-Walker malformation (pathology) | Cerebellar hypoplasia HP:0001321; Dandy-Walker malformation HP:0001305 (no frequency in HPO) | Dandy-Walker in 1 of 7 in M (fetus 5, 20 wk); also a Fowler case reported as Dandy-Walker | 20 wk | [PMID:20206334], [PMID:18702566] |
| Polymicrogyria (pathology) | Polymicrogyria HP:0002126 | M 1/7 | Prenatal | [PMID:20206334] |
| Dystrophic calcification and necrosis (pathology) | Intracranial calcification, label only (ID to be confirmed) | W "always present" | Prenatal | [PMID:20014121] |
| Joint contractures / arthrogryposis (sign) | Joint contracture HP:0034392 | M 6/7; W 12/14 | Prenatal; ultrasound 13–21 wk | [PMID:20206334], [PMID:20014121] |
| Talipes (sign) | Talipes HP:0001883 | M 5/7 | Prenatal | [PMID:20206334] |
| Pterygia (sign) | Pterygium HP:0001059 | M 2/7; W 11/14 | Prenatal; at 13 wk in one fetus | [PMID:20206334], [PMID:20014121] |
| Fetal akinesia (sign) | Akinesia HP:0002304 (no frequency) | Not quantified in the cards | 13 wk in one case | [PMID:12493052] |
| Micrognathia (sign) | Micrognathia HP:0000347 | W 10/14 | Prenatal | [PMID:20014121] |
| Cystic hygroma / increased nuchal translucency (sign) | Cystic hygroma HP:0000476 | M 1/7; W 2/14 | 12–16 wk | [PMID:20206334], [PMID:20014121], [PMID:12493052] |
| Cleft palate (sign) | Cleft palate HP:0000175 | M 1/7; W 1/14 | Prenatal | [PMID:20206334], [PMID:20014121] |
| Muscle hypoplasia (pathology) | Hypoplasia of the musculature HP:0009004 | M 1/7 | Prenatal | [PMID:20206334] |
| Polyhydramnios (sign) | Polyhydramnios HP:0001561 | No frequency in HPO; two sibling pregnancies had hydramnios | Pregnancy | [MONDO:0009168], [PMID:6852387] |
| Premature birth; intrauterine growth restriction | HP:0001622; HP:0001511 | Listed by OMIM, no frequency | Pregnancy | [MONDO:0009168] |

Other HPO terms listed by OMIM without frequency are agenesis of the corpus callosum (HP:0001274) and microcephaly (HP:0000252) [MONDO:0009168]. Seizure (HP:0001250) and global developmental delay (HP:0001263) apply only to the survivors (3.3).

### 3.2 Pattern and variability within the fetal form

**Brain.** The core lesion is a spectrum, not always full hydranencephaly. In Williams' series, "At autopsy the cerebral cortex appeared as a translucent membranous structure (hydranencephaly) in most fetuses" [PMID:20014121]. One case had "the ventricles were dilated but the cortical mantle was relatively well preserved" (contrary to the hydranencephaly pattern) [PMID:20014121]. Antenatal ultrasound diagnosed hydranencephaly in only 1/14 of Williams' fetuses [PMID:20014121]. In Meyer's series hydranencephaly was recorded in 3/7 [PMID:20206334]. Bessières found diffuse CNS-wide vasculopathy in 14 cases and "two cases with focal forms, confined to restricted territories of the CNS" [PMID:19635601].

**Vasculopathy.** The vessels are glomeruloid, with "ill-defined vascular channels, prominent reticulin network and inclusion-bearing cells" [PMID:7770122]. Pericyte marker SMA staining was "drastically reduced" compared with a matched control (hypothesis: abnormal pericyte-dependent remodelling) [PMID:19635601]. Williams stated that "The typical proliferative vasculopathy was never observed outside the central nervous system" [PMID:20014121]. Radio (2018) found it in spinal cord, cerebrum and cerebellum, with large necrotic areas and calcifications [PMID:29500860].

**Other findings in single reports.** These include hypotelorism, absent Willis polygon, bilateral hydrothorax and generalized edema at 17 weeks (HPO labels to be confirmed), small dysplastic kidneys, and scoliosis with sacral agenesis [PMID:29500860]. Normal karyotype was reported in the 10 fetuses tested in Williams' series [PMID:20014121].

**Variability.** There is no clear genotype–phenotype correlation overall [PMID:32333401]. The 7 fetuses in Meyer's series carried five variants, including a homozygous missense, c.1289C>G (p.Thr430Arg), in three Pakistani families and compound heterozygous changes in two European families [PMID:20206334]. Fowler syndrome was also reported without fetal akinesia deformation sequence; two Fowler cases were detected among 30 FADS cases [PMID:20206334].

**Severity, progression, quality of life.** Severity is lethal. The proposed pathology is "progressive destruction of CNS tissue" [PMID:6852387] (Section 8). Quality of life is not applicable: affected fetuses die in utero or are terminated. Meyer's fetus 4 died in utero at 21 weeks [PMID:20206334]. Of 72 reported patients, "Only 6/72 (8%) survived beyond birth" [PMID:32333401].

### 3.3 Rarer surviving / milder form

Survival beyond infancy has been reported in a few families. Kvarnung (2015) described a brother and sister with homozygous FLVCR2 c.1289C>T on whole-exome sequencing; the phenotype was "severe intellectual and neurologic disability with seizures," and imaging showed "calcifications, profound ventriculomegaly with only a thin edging of the cerebral cortex and hypoplastic cerebellum" [PMID:25677735]. They had no functional movements and no communication (card summary) [PMID:25677735]. De Luca (2020) described three siblings sharing FLVCR2 c.327T>A (p.Asn109Lys) and c.887C>T (p.Ser296Leu), who survived into adulthood [PMID:32333401]. The third sibling had "a surprisingly milder clinical and radiological phenotype," which suggests intrafamilial variability [PMID:32333401]. The review concluded that "some variants appear to be associated with a less severe phenotype compatible with life" [PMID:32333401]. A 2020 report on variability of non-lethal Fowler syndrome exists [PMID:32901920], but the card holds only its title, so no details are available here.

Two further points qualify the genotype–phenotype picture. First, a hypomorphic compound heterozygote (c.1124+3_1124+6del with p.(Arg492Trp), which retains 25–30% transport activity in HEK293 cells) still presented as PVHH, so residual activity does not guarantee survival [PMID:40133703]. Second, a newborn with hydranencephaly carried a six-amino-acid deletion in one FLVCR2 copy together with maternal cocaine exposure. The authors raise possible synergy, and a single heterozygous allele is not established as causal [PMID:25131804].

For the surviving form, age-specific frequencies of survivor phenotypes are not available beyond these 2 sibships (5 patients, from the cards). Seizures are documented in the Kvarnung siblings [PMID:25677735]; the cards do not give per-person details for De Luca's siblings.


## 4. Genetic/Molecular Information

### Causal gene

| Item | Value | Source |
|---|---|---|
| Symbol / name | *FLVCR2*; "FLVCR choline and putative heme transporter 2" | HGNC:20105 |
| Cross-references | NCBI Gene 55640; OMIM gene 610865 (phenotype OMIM 225790); UniProt Q9UPI3; MGI:2384974 (mouse *Flvcr2*) | HGNC:20105; NCBIGene:55640; UniProt:Q9UPI3 |
| Location | 14q24.3; GRCh38 chr14:75578619-75648166; 11 exons | NCBIGene:55640 |
| Aliases | MFSD7C, SLC49A2, CCT, FLJ20371; previous symbol C14orf58; NCBI also lists EPV, PVHH, SLC49A5 | HGNC:20105; NCBIGene:55640 |
| Protein | 526 amino acids; 12 predicted transmembrane domains (MFS) | UniProt:Q9UPI3; PMID:20206334 |
| Paralog | FLVCR1; 60% amino-acid identity across the 12 transmembrane domains | PMID:20206334 |

Meyer et al. reported FLVCR2 as "the first gene to be associated with Fowler syndrome" (PMID:20206334). The disease is autosomal recessive (PMID:20206334). The cards do not give a transcript for the HGVS of every report. ClinVar and Radio et al. use NM_017791.3 and NM_017791.2 respectively (ClinVar:FLVCR2; PMID:29500860).

### Reported variants

| HGVS (cDNA / protein) | Zygosity; type | Family / origin | ClinVar | Functional data | Source |
|---|---|---|---|---|---|
| c.1289C>G p.Thr430Arg (exon 7) | Homozygous; missense | 3 consanguineous Pakistani families, 5 fetuses | Pathogenic/Likely pathogenic | Absent from 646 control chromosomes; conserved to *C. elegans*; predicted damaging (PolyPhen, SIFT); no assay | PMID:20206334 |
| c.329_334del p.Asn110_Phe112delinsIle (exon 1) + c.1192C>G p.Leu398Val (exon 6) | Compound het.; in-frame indel + missense | Nonconsanguineous N. European, fetus 6 | Both Pathogenic | Absent from ≥936 control chromosomes; no assay | PMID:20206334 |
| c.473C>A p.Ser158Ter (exon 1) + c.839C>G p.Pro280Arg (exon 3) | Compound het.; nonsense + missense | Nonconsanguineous N. European, fetus 7 | Both Pathogenic | Predicted 158-aa truncated protein if no NMD | PMID:20206334 |
| c.1289C>T p.Thr430Met | Homozygous; missense | Brother and sister surviving beyond infancy | Pathogenic | WES only | PMID:25677735 |
| c.608C>A p.Ser203Tyr | Homozygous; missense | One family, 2 fetuses (sequenced in 1); parents heterozygous | No matching record retrieved | Homology modelling: destabilises conformations (in silico) | PMID:29500860 |
| c.327T>A p.Asn109Lys + c.887C>T p.Ser296Leu | Two variants in three adult siblings; phase/zygosity not stated in abstract | Three siblings surviving into adulthood | No matching record retrieved | None | PMID:32333401 |
| c.1124+3_1124+6del (maternal) + p.(Arg492Trp) (paternal; ClinVar c.1474C>T) | Compound het.; splice + missense | One fetus | Arg492Trp: Uncertain significance | Minigene: exon 5 splicing impaired; Arg492Trp 50-60% transport loss (25-30% net) in HEK 293 cells | PMID:40133703 |
| c.320C>T p.Ser107Phe + c.345del p.Tyr116Thrfs*17 (exon 1) | Compound het.; missense + frameshift | Chinese family, fetus | Ser107Phe: Uncertain significance; c.345del: Pathogenic | Ser107Phe: intracellular accumulation, partial ER retention; c.345del: no protein detected | PMID:42983679 |
| Six-amino-acid deletion, one copy | Heterozygous; in-frame deletion | Newborn with hydranencephaly, maternal cocaine use | Not stated | Second allele not reported | PMID:25131804 |
| Paternal pathogenic + maternal VUS (variants not named in abstract) | Compound het. | Fetus after single euploid embryo transfer | Lab classification only | WGS | PMID:40660053 |
| Point variants, indels, intronic splice changes; large deletion (not named in abstracts) | Lalonde: both fetuses compound het.; Thomas: zygosity not on card | Two nonconsanguineous fetuses; 7-family cohort | Not stated | Thomas: 7x coverage HTS | PMID:20518025; PMID:20690116 |

ClinVar classifications come from ClinVar:FLVCR2. It also lists c.1124+1G>T and c.812-2A>G (Likely pathogenic), c.977C>T p.Ala326Val and c.1341+2T>C (Pathogenic), and conflicting interpretations for c.908G>A p.Arg303Gln and c.1386_1387del p.Asp462fs. Those entries carry no publication link on the card.

### Variant classes and constraint

Reported alleles include missense, nonsense, frameshift, in-frame indels, splice-site changes and a large deletion. ClinVar holds 307 FLVCR2 records: 141 uncertain significance, 76 likely benign, 30 benign, 25 pathogenic, 14 likely pathogenic, 7 conflicting, 7 benign/likely benign, 2 pathogenic/likely pathogenic and 5 unclassified. Of these, 266 are single-nucleotide variants (ClinVar:FLVCR2). Scala et al. note "very limited evidence of the pathogenicity of FLVCR2 variants is available" (PMID:40133703), so many missense classifications rest on little functional data.

gnomAD v4 shows no strong loss-of-function constraint: pLI 1.08e-10; observed 38 versus expected 48.92 LoF variants (o/e 0.777, 90% CI 0.599-1.018); missense o/e 1.001 (664 observed versus 663.3 expected) (gnomAD:FLVCR2). This pattern is compatible with a recessive disease, where carriers are unaffected (interpretation, not stated by the source). Allele frequencies of individual disease variants are not on the cards.

### Origin: germline versus somatic

Variants are germline (PMID:20206334). Parents were heterozygous carriers in the Ser203Tyr family, although that fetal genotype was read from brain DNA (PMID:29500860). No somatic or mosaic FLVCR2 disease is described in the cards.

### Functional consequence

Evidence type, by study:

- **Null alleles (human sequence, in vitro).** The Ser158Ter allele is predicted to give a 158-aa protein lacking nine transmembrane domains (PMID:20206334). The c.345del frameshift gave "undetectable protein expression" (PMID:42983679).
- **Trafficking defect (in vitro).** Ser107Phe caused "partial endoplasmic reticulum retention" (PMID:42983679).
- **Hypomorphic transport (in vitro).** Arg492Trp retained 25-30% net choline/ethanolamine transport, and the authors conclude that deficiency "may be sufficient to cause PVHH even in the absence of a complete loss of transport activity" (PMID:40133703).
- **Choline transport.** "several missense mutations identified in patients exhibiting Fowler syndrome had abolished or reduced choline transport activity" (PMID:38302740). Per-variant results are not on the card.
- **Substrate and direction (disputed).** FLVCR2 is reported as a choline uniporter at the blood-brain barrier with KM 64 uM for choline and 41.5 uM for ethanolamine, and as a heme b transporter (UniProt:Q9UPI3). Cryo-EM shows choline bound in an aromatic cage in inward- and outward-facing states (PMID:38693257). Ri et al. found concentration-driven choline/ethanolamine translocation and say earlier heme importer/exporter claims lacked conclusive evidence (PMID:38778100). Against the import model, endothelial *Mfsd7c* deletion in mice "suppressed the import of exogenous choline from blood but unexpectedly had increased choline levels in the brain" (PMID:38302740). That study concludes MFSD7c is an exporter. Radio et al. instead propose reduced heme import (PMID:29500860), and NCBI says calcium transporter (NCBIGene:55640). The importer/exporter and heme/choline conflicts remain open.
- **Cellular localisation.** UniProt lists plasma, mitochondrial and ER membrane (UniProt:Q9UPI3).
- **Cellular context.** FLVCR2 was essential in FLVCR1-knockout cells in a choline-dependent manner (PMID:37100056).
- **Tissue effect.** Fetal PGV vessels lacked alpha-smooth muscle actin, "suggests a deficit in pericytes" (PMID:20690116).

Suggested ontology terms (GO IDs are as annotated in UniProt:Q9UPI3): choline transmembrane transporter activity GO:0015220; ethanolamine transmembrane transporter activity GO:0034228; heme transmembrane transporter activity GO:0015232 (disputed evidence); choline transport GO:0015871; transport across blood-brain barrier GO:0150104; choline CHEBI:15354 (UniProt:Q9UPI3). Heme b and ethanolamine ChEBI IDs: ID to be confirmed.

### Genotype-phenotype correlation

A systematic review of 72 patients found "no clear phenotype-genotype correlation exists" (PMID:32333401), although "some variants appear to be associated with a less severe phenotype compatible with life" (PMID:32333401); only 6/72 (8%) survived beyond birth (PMID:32333401). Survivors include siblings homozygous for c.1289C>T p.Thr430Met (PMID:25677735), which alters the same codon as the lethal-case Thr430Arg (PMID:20206334), so the substituted residue may matter more than the codon (interpretation). Siblings with the same genotype differed, the third being "surprisingly milder" (PMID:32333401). A hypomorphic transport allele still produced hydranencephaly (PMID:40133703). Al-Murshedi et al. report variable non-lethal phenotypes, but only the title was available (PMID:32901920).

### Modifiers, epigenetics and chromosomal findings

No modifier gene is identified. No epigenetic data (methylation, imprinting) appear in the cards; not available. Karyotypes were normal in the 10 fetuses studied (PMID:20014121), and amniocentesis chromosome analysis and microarray were unremarkable in a further case (PMID:40660053). A "large deletion in the FLVCR2 gene" was reported, without coordinates on the card (PMID:20690116). ClinVar lists 14q24 copy-number losses (for example 14q24.3(chr14:74040231-76368547), Likely pathogenic) and many large 14q copy-number gains, which are not FLVCR2-specific (ClinVar:FLVCR2). Whether these cause Fowler syndrome is not on the cards.


## 5. Environmental Information

### Overview

Fowler syndrome is a genetic disorder, and the cards identify no established environmental, lifestyle or infectious cause. For most sub-headings the information is not available or not applicable.

### Environmental and lifestyle factors

No environmental exposure is an established risk factor. The sole exposure report is a male newborn with hydranencephaly, "a previously unreported six amino acid deletion in one copy of the FLVCR2 gene", and maternal cocaine use with poor prenatal care (PMID:25131804; human case report). The authors raise "a synergistic effect between the FLVCR2 genetic mutation and environmental cocaine exposure, creating a susceptible brain". This is a hypothesis from one case. Only one FLVCR2 allele was reported, so the recessive diagnosis is not confirmed, and the infant survived with developmental delay (PMID:25131804). No cards address diet, alcohol, tobacco, medications, maternal diabetes or occupational exposure. Choline supplementation is a speculative idea only, from *Flvcr1* knockout mice, not Fowler syndrome (PMID:37100056); see Section 2.

One fetus was conceived after single euploid embryo transfer, reported as "the first documented case of Fowler syndrome following single euploid embryo transfer" (PMID:40660053). This is an incidental observation and does not imply that assisted reproduction raises risk.

### Infectious agents

No infectious agent causes Fowler syndrome. Congenital infection is a differential diagnosis for hydranencephaly and should be excluded; Soster et al. recommend FLVCR2 testing "after other possible etiologies, such as congenital infection, have been reasonably eliminated" (PMID:25131804). The same abstract notes that "infection and multiple births have been reported to be associated with" hydranencephaly in general (PMID:25131804). Autopsy and brain study help to separate Fowler syndrome from other causes of hydrocephaly and hydranencephaly, "which may have a lower recurrence risk" (PMID:20014121). The gene name refers to a retroviral receptor, but NCBI states FLVCR2 "does not bind to feline leukemia virus subgroup C envelope protein" (NCBIGene:55640). No human viral susceptibility is described.

### Ontology suggestions

Maternal cocaine use: NCIT/CHEBI term and ID to be confirmed. Congenital infection (differential): term label only, ID to be confirmed.


## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain (biallelic FLVCR2 loss of function to phenotype)

Status key: **D** = demonstrated (system named); **I** = inferred or hypothesised.

1. Biallelic FLVCR2 variants (missense, frameshift, splice, large deletion) lead to reduced or absent functional FLVCR2 protein. **D, human genetics plus in vitro:** a frameshift gave "undetectable protein expression" and a missense variant gave partial endoplasmic reticulum retention (PMID:42983679); Fowler-patient missense variants "abolished or reduced choline transport activity" in cells (PMID:38302740); p.(Arg492Trp) left 25-30% activity, and the authors argue disease can arise "even in the absence of a complete loss of transport activity" (PMID:40133703). The mechanism is therefore loss of function, not always complete loss.
2. Loss of FLVCR2 transport activity results in failure of transport of its substrate across endothelial plasma membranes. **D in vitro, substrate disputed** (branches A and B below).
   - **Branch A, choline/ethanolamine.** Reduced FLVCR2-mediated choline handling at the blood-brain barrier (BBB) leads to altered brain choline metabolism. **D:** FLVCR2 is "a BBB choline transporter and is responsible for the majority of choline uptake into the brain" (PMID:38693257, in vivo and in vitro); Mfsd7c-/- embryo brains, but not livers, had altered choline-related metabolites (PMID:38302740, mouse). **Direction contested:** the same group's endothelial-specific deletion raised brain choline, and they concluded MFSD7c is "a choline exporter at the BBB" (PMID:38302740). **I:** that choline deficiency or mishandling causes the endothelial defect; no card tests this.
   - **Branch B, heme.** Reduced heme import or handling lowers intracellular heme, which promotes NOTCH signalling and hyperproliferation. **D in retina only:** Flvcr2 knockdown in bovine retinal endothelial cells reduced heme and raised NOTCH signalling, reversed by a heme precursor (PMID:42429482). In brain it is **I**: structural modelling led to "the hypothesis of heme deficiency as the major pathogenic mechanism of Fowler syndrome" (PMID:29500860).
3. Altered endothelial signalling results in failed tip-cell specification and reduced angiogenic sprouting. **D, mouse:** "Endothelial cells lacking Flvcr2 had altered expression of angiogenic factors, failed to adopt tip cell properties, and displayed reduced sprouting" (PMID:32369453).
4. Reduced sprouting leads to hypovascularisation of CNS territories with dilated, fused vascular tips, which form glomeruloid tufts. **D, mouse and human:** in Mfsd7c-KO embryos angiogenic growth was inhibited in cortical ventricular zones and ganglionic eminences and "Vascular tips were dilated and fused, resulting in glomeruloid vessels." (PMID:32369449). Human glomeruloid vasculopathy with inclusion-bearing endothelial cells was found in all cases examined (PMID:20014121; PMID:7770122). Whether tufts are a compensatory response to under-perfusion is **I**.
5. Hypovascularisation results in hypoxia, infarction and neuronal death. **D, mouse:** "The Mfsd7c-KO brain exhibited hypoxia and neuronal cell death." (PMID:32369449); "hypoxia and tissue infarction" (PMID:32369453). **D, human:** "Dystrophic calcification and necrosis were always present." (PMID:20014121).
6. Progressive ischaemic destruction of the cerebral mantle leads to hydranencephaly or hydrocephalus. **D, human pathology (inferred causality):** a proliferative vasculopathy "which apparently caused focal ischaemic lesions and progressive destruction of CNS tissue" (PMID:6852387); cortex was a translucent membrane in most of 14 fetuses (PMID:20014121). **D, mouse:** hypovascularisation ultimately caused "hydrocephalus and death" (PMID:32369453).
7. CNS damage leads to fetal akinesia deformation sequence (arthrogryposis, pterygia). **I.** Joint contractures (12 of 14 fetuses) and pterygia (11 of 14) are recorded (PMID:20014121) and FADS is part of the definition (PMID:20206334), but no card demonstrates the pathway, and the mouse cards report no limb phenotype. Fowler syndrome "has also been reported in the absence of FADS" (PMID:20206334). A direct FLVCR2 role in muscle or limb is not excluded by the cards.
8. Brain destruction results in prenatal death. **D, human:** "almost invariably prenatally lethal" (PMID:29500860); one sibling pair survived beyond infancy with severe disability (PMID:25677735). **D, mouse:** global Mfsd7c KO gave "late-gestation lethality, likely due to CNS phenotypes" (PMID:32369449).

**Branches.** *Brain versus retina:* endothelial Flvcr2 deletion in postnatal mouse retina reduced vascular expansion in both plexuses, with a "more severe but partially penetrant phenotype" including glomeruloids (PMID:42429482); human retinal vessel involvement is stated in the disease definition (PMID:20206334). *BBB integrity:* despite infarction "the blood-brain barrier was maintained in Flvcr2 mutant mice" (PMID:32369453), so the lesion is a vascular-morphogenesis defect, not BBB breakdown. *Pericyte branch (hypothesis):* SMA immunoreactivity was "drastically reduced" in the malformed vessels (PMID:19635601), "suggests a deficit in pericytes" (PMID:20690116); a pericyte-remodelling origin is proposed, not shown. *Timing:* Harding proposed a primary role for the vasculopathy "at the time of vascular invasion of the cerebral mantle during the first trimester" (PMID:7770122).

**Upstream versus downstream.** Upstream: variant effect on protein (step 1) and transporter dysfunction (step 2). Intermediate: endothelial tip/stalk and sprouting failure (3-4). Downstream, secondary to vascular insufficiency: hypoxia, necrosis, calcification, neuronal death, hydranencephaly, FADS and death (5-8). The least-supported link is substrate deficit to endothelial phenotype.

### 6.2 Molecular pathways and protein dysfunction
FLVCR2 (UniProt:Q9UPI3; 526 aa) is a major-facilitator-superfamily transporter; FLVCR1 and FLVCR2 share 60% identity across 12 transmembrane domains (PMID:20206334). UniProt now annotates it as a choline uniporter, also acting as a heme b transporter (UniProt:Q9UPI3). Cryo-EM shows choline bound "in an aromatic cage" in inward- and outward-facing states (PMID:38693257); conserved Trp and Tyr residues confer choline/ethanolamine selectivity via cation-π interactions (PMID:38778100). Molecular dynamics (computational) propose a rocker-switch cycle with W125 as the anchoring residue, validated for that residue only (PMID:41169563); a 2026 review describes it as proton-dependent (PMID:41672241). In oocytes FLVCR2 is sodium-independent, optimal at pH 7.4 and reduced by CCCP (PMID:42114998); in cells the choline import is electrogenic (PMID:38302740).

**Substrate disagreement.** The heme-importer evidence (heme uptake in mammalian cells and Xenopus oocytes; hemin-agarose binding; PMID:20823265) is in vitro, and Ri et al. state that earlier heme models lacked "conclusive biochemical and detailed molecular evidence" (PMID:38778100). UniProt still lists 2-3 heme-binding sites (UniProt:Q9UPI3), and the retina paper supports a heme role (PMID:42429482). The NCBI RefSeq summary calls it a "calcium transporter" without reconciliation (NCBIGene:55640). A review says structures "definitively" resolve the debate (PMID:41672241), which is stronger than the primary data. Apparent choline Km varies: ~164 µM in oocytes (PMID:42114998), 64 µM in HEK cells with choline kinase (PMID:42114998, citing another study), 64 µM in UniProt, ethanolamine 41.5 µM (UniProt:Q9UPI3). FLVCR1 and FLVCR2 also differ by polarity in MDCKII cells: FLVCR2 mediates apical uptake, FLVCR1 basolateral efflux (PMID:40320184).

### 6.3 Metabolic, biochemical and tissue findings
*Choline/phospholipid:* Mfsd7c-/- brains showed altered choline-related metabolites; stable-isotope tracing showed MFSD7c was "required for exporting choline derived from lysophosphatidylcholine" (PMID:38302740). Closest quantitative paralogue data (Flvcr1 KO, mouse E11.5): choline 3-fold, betaine 13-fold and phosphocholine 43-fold lower, with integrated stress response and abnormal mitochondria (PMID:37100056); FLVCR2 partially restored choline uptake in FLVCR1-knockout cells (PMID:37100056). No equivalent Flvcr2 quantities are on the cards. *Transcript changes:* KO embryonic brain transcriptomics showed upregulated glycolysis and angiogenesis genes (PMID:32369449), plausibly a hypoxia response (**I**). *Mitochondria:* UniProt reports a role in respiration and ATP synthesis at low heme (UniProt:Q9UPI3). *Other contexts:* FLVCR2 deficiency worsened hemolytic lung injury via ferroptosis, per a review (PMID:41672241), not linked to Fowler syndrome. *Biochemical abnormalities in patients:* none on the cards.

### 6.4 Immune, epigenetic and technology notes
Immune involvement: none known; the 1983 siblings had no infections, drugs or metabolic disorders in pregnancy (PMID:6852387), and congenital infection was an older, superseded hypothesis (PMID:7770122). Epigenetics: no evidence on the cards (choline's general epigenetic role is mentioned only generically, PMID:38693257). Molecular profiling: only the Mfsd7c-KO bulk transcriptomics and mouse metabolomics above; the Human Protein Atlas export gives only "Detected in many" with no quantitative or brain-endothelial data (Ensembl:ENSG00000119686). Single-cell, spatial, proteomic or patient-tissue omics: unavailable from the cards.

### 6.5 Ontology suggestions
| Type | Term | ID |
|---|---|---|
| GO BP | choline transport | GO:0015871 |
| GO BP | heme transport | GO:0015886 |
| GO BP | sprouting angiogenesis | GO:0002040 |
| GO BP | angiogenesis | GO:0001525 |
| GO BP | Notch signaling pathway | GO:0007219 |
| GO BP | response to hypoxia | GO:0001666 |
| GO BP | glycolytic process | GO:0006096 |
| GO BP | endothelial tip cell fate specification | ID to be confirmed |
| GO BP | transport across blood-brain barrier | ID to be confirmed |
| GO MF | choline transmembrane transporter activity | GO:0015220 |
| CL | endothelial cell | CL:0000115 |
| CL | pericyte | CL:0000669 |
| CL | neuron | CL:0000540 |
| CL | brain microvascular endothelial cell; endothelial tip cell | ID to be confirmed |
| CHEBI | choline | CHEBI:15354 |
| CHEBI | ethanolamine | CHEBI:16000 |
| CHEBI | heme (heme b) | CHEBI:30413 (heme); heme b ID to be confirmed |
| CHEBI | phosphocholine; betaine | ID to be confirmed |


## 7. Anatomical Structures Affected

Evidence type is human fetal pathology and imaging unless stated. Mouse data are marked as model organism.

### 7.1 Organ and system level

**Primary: central nervous system.** The brain is affected diffusely, including supratentorial and infratentorial structures: the cerebral cortex and mantle, ventricles, cerebellum, brainstem, basal ganglia and spinal cord. Meyer's definition lists "brain stem, basal ganglia, and spinal cord diffuse clastic ischemic lesions with calcifications; glomeruloid vasculopathy of the central nervous system and retinal vessels" [PMID:20206334]. Brainstem hypoplasia occurred in 2/7 and cerebellar anomalies were present in some fetuses [PMID:20206334]; fetus 6 had a "Severely hypoplastic brain stem, cerebellum and spinal cord." [PMID:20206334]. In a second case, glomeruloid vessels were found in the spinal cord, cerebrum and cerebellum [PMID:29500860]. Prenatal MRI shows "significant parenchymal loss in the supratentorial and infratentorial brain" [PMID:29541808].

**Eye.** The retina is involved: glomeruloid vasculopathy of "retinal vessels" [PMID:20206334]. The cards give no retinal frequency.

**Secondary: musculoskeletal and connective tissue.** These are consequences of fetal akinesia: joint contractures (6/7 [PMID:20206334]; 12/14 [PMID:20014121]), talipes (5/7), pterygia (11/14), micrognathia (10/14), cleft palate (1/14) and muscle hypoplasia (1/7) [PMID:20206334], [PMID:20014121]. Scoliosis and sacral agenesis were seen in one fetus [PMID:29500860]. In the 17-week case there were severe arthrogryposis, pterygia and muscular hypoplasia [PMID:7770122].

**Other organs.** Small dysplastic kidneys with a depleted bladder and bilateral hydrothorax were seen in one fetus [PMID:29500860]. Cystic hygroma occurred in 2/14 [PMID:20014121]. The vasculopathy is CNS-restricted: "never observed outside the central nervous system" [PMID:20014121]. The cards give no evidence of lung pathology in humans. UniProt reports FLVCR2 expression in lung, liver, kidney and placenta, but this is expression data, not pathology [UniProt:Q9UPI3].

### 7.2 Tissue and cell level

| Cell type | Term | Role (evidence) |
|---|---|---|
| Endothelial cell | CL:0000115 | Inclusion-bearing cells in the glomeruloid vessels were suggested to be endothelial cells by immunocytological and ultrastructural study (quote: "inclusion-bearing cells which our immunocytological and ultrastructural studies suggest are endothelial cells") [PMID:7770122] (human). Mouse endothelial cells lacking Flvcr2 "failed to adopt tip cell properties" and showed reduced sprouting [PMID:32369453] (model organism). |
| Pericyte | CL:0000669 | SMA staining "drastically reduced" in affected vessels [PMID:19635601]; "suggests a deficit in pericytes" [PMID:20690116] (human immunostaining; interpretation is a hypothesis). |
| Neuron | CL:0000540 | Neuronal cell death and hypoxia in Mfsd7c-KO brain [PMID:32369449] (mouse). Human neuroectodermal failure was proposed in one older paper [PMID:3270051]. |

Mfsd7c-KO mouse embryos had vascular tips that were "dilated and fused, resulting in glomeruloid vessels" [PMID:32369449]. The blood-brain barrier was maintained in Flvcr2 mutants despite infarction [PMID:32369453], which is contrary to a barrier-failure model. Human affected tissue shows the vasculopathy, dystrophic calcification and necrosis [PMID:20014121].

### 7.3 Subcellular level (GO cellular component)

UniProt Q9UPI3 (526 aa, multi-pass membrane protein) places FLVCR2 at three sites: the plasma membrane (GO:0005886), the mitochondrial membrane (GO:0031966) and the endoplasmic reticulum membrane (GO:0005789) [UniProt:Q9UPI3]. In brain endothelium it is on both luminal and abluminal plasma membranes, "with higher luminal membrane expression (By similarity)" [UniProt:Q9UPI3]. In vitro, the missense p.Ser107Phe caused "partial endoplasmic reticulum retention" of the mutant protein, and the frameshift c.345del gave undetectable protein [PMID:42983679]. Hence, loss of plasma-membrane function is plausible for these two variants (in vitro). Note that the transported substrate is disputed (choline vs heme) [UniProt:Q9UPI3], [PMID:29500860].

### 7.4 Specific sites and UBERON suggestions

| Site | UBERON | Evidence |
|---|---|---|
| Brain | UBERON:0000955 | Hydranencephaly 3/7 [PMID:20206334] |
| Cerebral cortex | UBERON:0000956 | Thin or absent mantle; cortical thinning [PMID:20206334] |
| Cerebellum | UBERON:0002037 | Hypoplastic or Dandy-Walker [PMID:20206334] |
| Brainstem | UBERON:0002298 | Hypoplastic, 2/7 [PMID:20206334] |
| Spinal cord | UBERON:0002240 | Vasculopathy and hypoplasia [PMID:12493052] |
| Retina | UBERON:0000966 | Retinal vasculopathy [PMID:20206334] |
| Cerebral ventricle | ID to be confirmed | Ventriculomegaly 6/6 [PMID:20206334] |
| Basal ganglia | ID to be confirmed | Ischemic lesions [PMID:20206334] |
| Blood-brain barrier / CNS blood vessel | ID to be confirmed | Mouse vascular defects [PMID:32369449] |
| Skeletal muscle; joints; kidney | ID to be confirmed (kidney UBERON:0002113) | [PMID:20014121], [PMID:29500860] |

In mouse embryos, angiogenic growth was inhibited "in cortical ventricular zones and ganglionic eminences" [PMID:32369449].

### 7.5 Lateralization

The disease is bilateral and diffuse in the classical form: the vasculopathy affected the entire CNS in 14 of 16 cases. Two cases had focal forms confined to restricted CNS territories, called "Fowler-like" [PMID:19635601]. Left–right asymmetry is not reported in the cards.


## 8. Temporal Development

Evidence is human fetal ultrasound and autopsy, plus mouse embryo models where stated. The cards give timing only at the level of gestational weeks of detection. No quantitative progression rate is available.

### 8.1 Onset

Onset is prenatal and congenital (7/7 [PMID:20206334]). Antenatal detection spans the first to the third trimester. Meyer's seven fetuses were diagnosed at 21, 16, 19, 21, 20, 13 and 24 weeks, the earliest being fetus 6 at 13 weeks with ventriculomegaly, joint contractures, pterygia and talipes [PMID:20206334]. Radio reported that the disorder is "usually detected by ultrasound between the 13 and 27 weeks of gestation" [PMID:29500860]. The original five sisters were diagnosed between 26 and 33 weeks [PMID:20206334].

First-trimester evidence: at 13 weeks, one fetus showed "hydrocephaly-hydranencephaly, fetal akinesia, and arthrogryposis associated with increased nuchal translucency", after cystic hygroma at 12 weeks; pathology after termination confirmed Fowler syndrome [PMID:12493052]. In another family, hydranencephaly in an earlier pregnancy was seen at 13 weeks [PMID:7770122].

Onset pattern is variable. In Radio's second pregnancy, ultrasounds at 13 and 16 weeks were unremarkable, and hydranencephaly appeared at 20 weeks [PMID:29500860]. Detection at a given week therefore reflects lesion visibility, not necessarily lesion onset; the exact onset of tissue damage is not available from the cards.

### 8.2 Progression and stages

Early authors described a destructive process: a "proliferative vasculopathy throughout the central nervous system, which apparently caused focal ischaemic lesions and progressive destruction of CNS tissue" [PMID:6852387]. The sequence implied is vasculopathy, then ischemia, then necrosis and calcification, then hydranencephaly or hydrocephalus. Williams found that "Dystrophic calcification and necrosis were always present." [PMID:20014121]. No staged series with serial imaging of the same fetus is on the cards. Variable end-stage severity (hydranencephaly in 3/7 [PMID:20206334], a well-preserved cortical mantle in one case [PMID:20014121]) suggests differences in timing or extent.

A competing view (contrary) is that this is not destruction. Norman proposed "a primary failure of neuroectodermal cells to form" in the ventricular zone [PMID:3270051]. Earlier hypotheses included congenital infection [PMID:7770122]. Harper noted no environmental factors in those pregnancies [PMID:6852387]. Harding favoured "a primary role for the glomeruloid vasculopathy at the time of vascular invasion of the cerebral mantle during the first trimester" [PMID:7770122].

Mouse models support a vascular-first sequence (model organism). In Flvcr2 mutants, endothelial cells failed to form tip cells; hypovascularization was "associated with hypoxia and tissue infarction, ultimately causing hydrocephalus and death" [PMID:32369453]. In Mfsd7c-KO embryos, angiogenic growth was inhibited in ventricular zones and ganglionic eminences, with hypoxia and neuronal death, and the mice died in late gestation [PMID:32369449]. These models were not timed against human gestational weeks in the cards.

### 8.3 Course, duration and remission

The course in the classical form is fetal demise or termination. Fetus 4 died in utero at 21 weeks [PMID:20206334]. Only 6/72 reported patients (8%) survived beyond birth [PMID:32333401]. Survivors had severe, fixed neurological disability with seizures; the brain showed calcifications, profound ventriculomegaly and hypoplastic cerebellum on imaging [PMID:25677735]. Postnatal progression in survivors is not documented on the cards. Remission: none reported. Remission is not applicable to the lethal form, and the cards describe no recovery in survivors. Therapy: no disease-modifying treatment appears in the cards.

### 8.4 Critical periods and detection windows

- **Developmental window.** The cards point to the time of CNS vascularisation: the first trimester, at "vascular invasion of the cerebral mantle" [PMID:7770122], and "CNS angiogenesis" in the pericyte hypothesis [PMID:19635601] (hypotheses, not shown directly in humans). Santander links the disease to the period of brain vascular development [PMID:32369453].
- **Prenatal detection windows.** The earliest reported sonographic detection is at 12–13 weeks; the authors suggest considering the diagnosis "whenever hydrocephaly-hydranencephaly associated with a fetal akinetic sequence are encountered at the end of the first trimester" [PMID:12493052]. A normal scan at 13 and 16 weeks does not exclude the disease [PMID:29500860]. Prenatal MRI showing marked supratentorial and infratentorial parenchymal loss "should prompt early genetic testing" [PMID:29541808]. Autopsy and brain study are essential to separate Fowler syndrome from other causes of hydranencephaly that may have lower recurrence risk [PMID:20014121].
- **Not available.** Gestational ages of first vascular abnormality, per-week lesion prevalence and any treatment window are not on the cards.


## 9. Inheritance and Population

### Epidemiology

The only prevalence figure in the cards is an Orphanet-class entry of "Prevalence: <1 / 1 000 000" with autosomal recessive inheritance and antenatal/neonatal onset (Orphanet-data_id:18946). The page's ORPHA number is unverified, and this is a prevalence class, not a measured rate. Incidence, birth prevalence and population-based studies are **not available** in the cards.

Case counts come from the literature and grow with each paper:
- "fewer than 40 cases" described by 2010, with the authors considering the disorder likely underdiagnosed (PMID:20206334).
- "around 45 cases from 27 families", with biallelic FLVCR2 variants described in 15 families, by 2018 (PMID:29500860).
- A systematic review of 30 articles covering 69 patients, 72 with the authors' own three, in which "Only 6/72 (8%) survived beyond birth." (PMID:32333401)

The individual series were:

| Series | Size | Consanguinity |
|---|---|---|
| Williams 2010, retrospective fetal series | 14 fetuses, 10 families (4 families with affected sibs) (PMID:20014121) | 6 of 10 families consanguineous (PMID:20014121) |
| Bessières 2009 | 16 fetuses, 8 families (PMID:19635601) | 4 consanguineous, 4 not (PMID:19635601) |
| Meyer 2010 | 7 fetuses, 5 kindreds (PMID:20206334) | 3 Pakistani consanguineous, 2 non-consanguineous Northern European (PMID:20206334) |

Overlap between series cannot be checked, so counts should not be summed.

### Inheritance pattern

The inheritance is autosomal recessive, supported by several lines of evidence.
- *Early pedigrees.* Affected siblings, both sexes involved and unaffected parents were recorded before the gene was known (PMID:6852387; PMID:3270051; PMID:7770122). One report stated: "The occurrence of Fowler syndrome in consanguineous families and recurrence in both sexes are suggestive of an autosomal recessive transmission." (PMID:18702566)
- *Gene identification.* Autozygosity mapping in three consanguineous families gave linkage to 14q24.3, and "five different germline mutations in FLVCR2 in five families" were found (PMID:20206334). Parents were heterozygous for the family-1 to family-3 variant (PMID:20206334).
- *Compound heterozygotes.* Two non-consanguineous Northern European fetuses carried two different variants each. One had c.329_334del (p.Asn110_Phe112delinsIle) and c.1192C>G (p.Leu398Val); the other had c.473C>A (p.Ser158X) and c.839C>G (p.Pro280Arg) (PMID:20206334). Two further unrelated non-consanguineous fetuses were compound heterozygous by exome sequencing (PMID:20518025). A Chinese family had c.320C>T (p.Ser107Phe) from the father and c.345del (p.Tyr116Thrfs*17) from the mother (PMID:42983679).
- *HPO.* HP:0000007 Autosomal recessive inheritance (OMIM:225790).

Orphanet's onset terms are "Antenatal, Neonatal" (Orphanet-data_id:18946). The matching HPO terms are Antenatal onset and Neonatal onset (IDs to be confirmed). HP:0003577 Congenital onset was annotated in 7/7 cases of one paper (OMIM:225790).

### Penetrance, expressivity, anticipation, mosaicism

*Penetrance.* No penetrance estimate exists in the cards. The only relevant observation is that histology showed the glomeruloid vasculopathy "in all cases" of the 14-fetus series (PMID:20014121). Carrier (heterozygote) phenotypes are not described in the cards.

*Expressivity.* The vasculopathy varies in extent. Of 16 fetuses, 14 had "diffuse form of PGV affecting the entire CNS" and two had focal forms (PMID:19635601). One fetus in the Williams series had dilated ventricles with a "relatively well preserved" cortical mantle, whereas most had a translucent membranous cortex (hydranencephaly) (PMID:20014121). In the Meyer series hydranencephaly was recorded in 3 of 7 fetuses (PMID:20206334). Survivors differ markedly from the lethal phenotype. The sibling pair with homozygous c.1289C>T had severe disability and seizures (PMID:25677735). Three siblings with c.327T>A (p.Asn109Lys) and c.887C>T (p.Ser296Leu) showed intrafamilial variability: "a surprisingly milder clinical and radiological phenotype" in the third sibling (PMID:32333401). That review found no clear genotype-phenotype correlation, though some variants seem compatible with life (PMID:32333401). A 2020 paper on variability of non-lethal Fowler syndrome (PMID:32901920) was available only as a title, so its findings are not used here.

*Anticipation and germline mosaicism.* The cards report none, and they do not address them. In the one family where the second fetus was sequenced, both parents were heterozygous (PMID:29500860).

### Founder effects and shared haplotypes

Founder evidence is limited. In one study "280 consecutive SNPs were identical in two Turkish families unknown to be related" (PMID:20690116), suggesting a founder haplotype and narrowing the interval to 4.1 Mb (PMID:20690116). The same study found FLVCR2 mutations and a large deletion by sequence capture (PMID:20690116). In Meyer 2010, c.1289C>G (p.Thr430Arg) was homozygous in all three Pakistani families (PMID:20206334); the cards do not report a haplotype comparison among them. The same nucleotide position carries c.1289C>T, homozygous in the surviving sibs (PMID:25677735); ClinVar records c.1289C>T as p.Thr430Met, Pathogenic (ClinVar:FLVCR2). The cards give no evidence for a pan-ethnic founder allele. There is a tension in the literature. Two exome-sequenced non-consanguineous fetuses showed "a high level of allelic heterogeneity" (PMID:20518025). In contrast, a 2018 report states: "The present report confirms the genetic homogeneity of Fowler syndrome" (PMID:29500860). The two sources therefore disagree in emphasis; the variants listed above show allelic heterogeneity.

### Consanguinity

Consanguinity is common but not universal. It was found in 6 of 10 families (PMID:20014121), 4 of 8 families (PMID:19635601) and 3 of 5 kindreds (PMID:20206334). In another report, parental consanguinity was suggested from shared rare variants, though the data were "not shown" (PMID:29500860). Non-consanguineous compound heterozygotes are well documented (PMID:20206334; PMID:20518025; PMID:42983679).

### Carrier frequency (gnomAD) and constraint

No carrier frequency can be derived from the cards. They give gnomAD gene-level constraint only (computational evidence). FLVCR2 is not loss-of-function constrained, with pLI 1.08e-10 and observed LoF 38 versus 48.92 expected (oe 0.777, 90% CI 0.599-1.018). Missense observed/expected is 1.001, with 664 observed versus 663.3 expected (gnomAD API record, gnomAD:FLVCR2). This is consistent with heterozygous LoF carriers being tolerated, as expected for recessive disease. ClinVar holds 307 FLVCR2 records, including 25 pathogenic, 14 likely pathogenic and 141 of uncertain significance (ClinVar query, ClinVar:FLVCR2). Allele frequencies of the individual pathogenic variants and population-specific carrier rates are **not available**.

### Geographic and ethnic distribution

Cases come from several populations, but no systematic geographic survey exists. Reported groups include consanguineous Pakistani families (PMID:20206334), Northern European kindreds (PMID:20206334), Turkish families (PMID:20690116), an Asian family in the first European case (PMID:7770122) and a Chinese family (PMID:42983679). Variant geography cannot be mapped further from the cards.

### Sex ratio and age distribution

There is no evidence of sex bias. Both sexes are affected (PMID:3270051; PMID:18702566). In Meyer 2010 the karyotypes were 46XY in four fetuses and 46XX in two, with one phenotypically male fetus not karyotyped, giving 5 male and 2 female fetuses of 7 (PMID:20206334). The original and an early report involved sisters only (PMID:20206334; PMID:6852387). Pooled sex ratios are **not available**.

Age is mainly gestational. In Meyer 2010 diagnosis ranged from 13 to 24 weeks, and the original sisters were diagnosed at 26 to 33 weeks (PMID:20206334). The disorder is "usually detected by ultrasound between the 13 and 27 weeks of gestation" (PMID:29500860). Postnatal age data come only from rare survivors (PMID:25677735).


## 10. Diagnostics

**Summary.** Diagnosis rests on prenatal imaging that suggests the hydranencephaly-hydrocephaly complex and fetal akinesia, then on neuropathology and FLVCR2 sequencing. No laboratory, electrophysiological or omics test is specific, and no standardized clinical criteria were found in the cards. Evidence is human clinical (case reports and small series) unless stated.

### Laboratory, electrophysiology and omics
No disease-specific biomarker or routine laboratory test is described in any card; not available. No electrophysiological finding (EEG, EMG, nerve conduction) is reported for PVHH; not available. The two survivor reports describe seizures (HP:0001250) but give no EEG data [PMID:25677735]. No metabolomic, proteomic, transcriptomic or methylation diagnostic exists. A registry record on DNA-methylation episignatures in prenatal-onset rare diseases (NCT06475651) surfaced under an FLVCR2 search, but was not checked against PVHH [ClinicalTrials.gov:search-FLVCR2].

### Imaging
Ultrasound is usually the first clue; the disorder is "usually detected by ultrasound between the 13 and 27 weeks of gestation" [PMID:29500860]. In 14 fetuses, hydrocephaly was seen in all but two, yet "hydranencephaly was diagnosed in only one case"; postural abnormalities were seen in 10 and structural brain abnormality suspected in 3 [PMID:20014121]. In the seven fetuses of Meyer et al., gestation at diagnosis was 13, 16, 19, 20, 21, 21 and 24 weeks, with one intrauterine death at 21 weeks; findings were ventriculomegaly, joint contractures, talipes, cystic hygroma (16 weeks), hydranencephaly (ultrasound in two fetuses), a posterior fossa cyst with unseen cerebellum (20 weeks) and pterygia [PMID:20206334].

First-trimester detection is documented. At 13 weeks one fetus showed "hydrocephaly-hydranencephaly, fetal akinesia, and arthrogryposis associated with increased nuchal translucency"; cystic hygroma had been seen at 12 weeks, and the authors advise considering Fowler syndrome when this combination appears at the end of the first trimester [PMID:12493052]. A 13-week scan was also diagnostic in Meyer fetus 6 [PMID:20206334]. However, early scans can be normal: in one family, scans at 13 and 16 weeks were unremarkable and hydranencephaly appeared only at 20 weeks [PMID:29500860]. In a post-embryo-transfer pregnancy, malformations were recognized at 28 weeks [PMID:40660053].

Fetal MRI: significant "parenchymal loss in the supratentorial and infratentorial brain" is a clue that "should prompt early genetic testing" [PMID:29541808]. This differs from classic hydranencephaly, where basal ganglia, brainstem and posterior fossa are spared; Fowler syndrome shows diffuse ischaemic lesions with dystrophic calcification in brainstem, basal ganglia, cerebellum and spinal cord [PMID:40653787]. Postnatal imaging in survivors showed calcifications, profound ventriculomegaly with thin cortical edging and hypoplastic cerebellum [PMID:25677735]. Authors advise considering the diagnosis in patients with gross ventriculomegaly, cortical malformations and/or cerebral calcifications [PMID:32333401].

### Pathology
Neuropathology is the reference test. Histology showed "the characteristic glomeruloid vascular proliferation" in all 14 fetuses, with variable CNS extent; dystrophic calcification and necrosis were always present; the vasculopathy was never seen outside the CNS [PMID:20014121]. Another series found the lesion in 16 fetuses from 8 families: diffuse in 14, focal in two [PMID:19635601]. Glomeruloid vasculopathy was listed in all seven Meyer fetuses [PMID:20206334]. Electron microscopy suggested the inclusion-bearing cells are endothelial [PMID:7770122]. Smooth-muscle-actin (SMA) immunostaining was "drastically reduced" in the vasculopathy against a matched control [PMID:19635601]; absent SMA in abnormal vessels "suggests a deficit in pericytes" [PMID:20690116]. SMA is an investigative stain here, not a validated diagnostic criterion. Williams et al. state that "Autopsy and study of the brain are essential" to separate this recessive disorder from causes with lower recurrence risk [PMID:20014121]. Where no tissue was kept, as for the first fetus in one family, diagnosis and counselling were delayed [PMID:29500860].

### Genetic testing
Karyotypes were normal in the 10 fetuses tested [PMID:20014121], and amniocentesis chromosome analysis and microarray were unremarkable in another case [PMID:40660053]. Approaches in the cards:

- Sanger sequencing of FLVCR2 after autozygosity mapping (five variants in five kindreds) [PMID:20206334] or on fetal tissue and parental blood [PMID:29500860].
- Exome sequencing: two nonconsanguineous fetuses, with point mutations, indels and splice changes [PMID:20518025]; survivors [PMID:25677735]; trio exome [PMID:42983679]; fetal exome [PMID:40133703].
- Whole-genome sequencing [PMID:40660053].
- Capture sequencing at only 7x average coverage still found mutations and "a large deletion" [PMID:20690116], so copy-number analysis matters.
- Panel testing: COL4A1, COL4A2, FLVCR2 and CEP55 are suggested for hydranencephaly or brain disruption [PMID:40653787].

Interpretation is a pitfall. One couple's maternal variant was a variant of uncertain significance [PMID:40660053], and "very limited evidence of the pathogenicity of FLVCR2 variants is available" [PMID:40133703]. A newborn with hydranencephaly and maternal cocaine exposure carried a six-amino-acid deletion in only "one copy" of FLVCR2; the authors raise a possible synergy and suggest testing once infection and other causes are excluded [PMID:25131804]. A single heterozygous variant is not diagnostic of the recessive disease.

Reported FLVCR2 genotypes in these cards (full variant detail belongs to the genetics section):

| Variant (HGVS as reported) | State | Source |
|---|---|---|
| c.1289C>G, p.Thr430Arg | homozygous, families 1-3 | PMID:20206334 |
| c.329_334del, p.Asn110_Phe112delinsIle + c.1192C>G, p.Leu398Val | two variants, family 4 | PMID:20206334 |
| c.473C>A, p.Ser158X + c.839C>G, p.Pro280Arg | two variants, family 5 | PMID:20206334 |
| NM_017791.2:c.608C>A, p.Ser203Tyr | homozygous | PMID:29500860 |
| c.320C>T, p.Ser107Phe + c.345del, p.Tyr116Thrfs*17 | compound heterozygous | PMID:42983679 |
| c.1124+3_1124+6del + p.Arg492Trp | compound heterozygous | PMID:40133703 |
| c.1289C>T | homozygous, survivors | PMID:25677735 |
| c.327T>A, p.Asn109Lys + c.887C>T, p.Ser296Leu | shared by three adult siblings | PMID:32333401 |

### Clinical criteria
No standardized criteria exist; none were found. Working definitions combine hydranencephaly-hydrocephaly, fetal akinesia and glomeruloid vasculopathy of CNS and retina [PMID:20206334]. Fowler syndrome also occurs without akinesia: two cases were detected among 30 FADS cases, and it "has also been reported in the absence of FADS" [PMID:20206334]. HPO frequencies (from only seven cases) include hydrocephalus 5/7, joint contracture 6/7, talipes 5/7, hydranencephaly 3/7, pterygium 2/7 [OMIM:225790].

### Differential diagnosis

| Condition | Distinguishing points | Evidence |
|---|---|---|
| Sporadic (encephaloclastic) hydranencephaly | Believed due to bilateral internal carotid occlusion with sparing of posterior structures; PVHH "readily differentiated by microscopic examination" | PMID:40653787; PMID:7770122 |
| COL4A1/COL4A2 | Vessel-wall disruption; porencephaly can resemble hydranencephaly (title only for one report; no abstract on card) | PMID:40653787; PMID:21357838 |
| Other genes | Homozygous LAMB1 variant in a single case; MARCH syndrome (CEP55) by arrested neuronal mitosis | PMID:40653787 |
| Congenital infection, teratogens, hypoperfusion | Exclude first; cocaine, co-twin death named | PMID:40653787; PMID:25131804 |
| FADS / lethal multiple pterygium | Fowler shares akinesia, contractures, pterygia; consider it in these | PMID:20014121; PMID:31218730 |
| Meningocerebral angiodysplasia with renal agenesis | Cortical capillary lattice but cerebellum and brainstem unaffected, absent kidneys; "prognostically different look-alike" | PMID:21664057 |
| Dandy-Walker malformation | Fowler can present as one (second reported case; one Meyer fetus) | PMID:18702566; PMID:20206334 |
| Extreme hydrocephalus, alobar holoprosencephaly | Main imaging differentials of hydranencephaly | PMID:40653787 |

### Screening
Expanded carrier screening covering 400 autosomal recessive and X-linked conditions was negative in a couple whose fetus had Fowler syndrome; the authors note it "is limited in identifying rare genetic variants" [PMID:40660053]. No population screening programme or newborn screening exists in the cards.

### Ontology suggestions
HPO: Hydranencephaly HP:0002324; Hydrocephalus HP:0000238; Ventriculomegaly HP:0002119; Akinesia HP:0002304; Joint contracture HP:0034392; Pterygium HP:0001059; Cystic hygroma HP:0000476; Dandy-Walker malformation HP:0001305 [OMIM:225790]. Increased nuchal translucency, glomeruloid vasculopathy, cerebral calcification: ID to be confirmed. UBERON: cerebral cortex, brainstem, retina: IDs to be confirmed. NCIT: Fetal ultrasonography, Magnetic resonance imaging, Autopsy, Whole exome sequencing: IDs to be confirmed.


## 11. Outcome/Prognosis

### Survival and mortality
Fowler syndrome is "usually prenatally lethal" [MONDO:0009168]. The only systematic estimate comes from a review of 30 articles describing 69 patients (72 including the authors' three): "Only 6/72 (8%) survived beyond birth" [PMID:32333401]. The cards do not give a stillbirth, neonatal-death or termination breakdown for the other 66, and the figure mixes spontaneous losses with terminations, so it is not a natural-history survival rate. Individual losses include an intrauterine death at 21 weeks [PMID:20206334]. Termination was chosen in the cases of PMID:12493052 (after a 13-week diagnosis), PMID:29500860 (two pregnancies) and PMID:40660053 (28 weeks), which truncates observed natural history. Orphanet lists onset as antenatal or neonatal [Orphanet-data_id:18946] (excerpt from search-result text only). For context, "Most patients with hydranencephaly die in utero" across all causes, not FLVCR2-specific [PMID:40653787].

### Survivors: morbidity and disability
As of 2018 only one brother-sister pair had been reported to survive the neonatal period [PMID:29500860]. That pair (homozygous FLVCR2 c.1289C>T, by exome sequencing) had "severe intellectual and neurologic disability with seizures", no functional movements and no means of communication; imaging showed calcifications, profound ventriculomegaly with thin cortical edging, and hypoplastic cerebellum [PMID:25677735]. The cards do not give their ages. In 2020 three siblings with survival into adulthood were reported, sharing c.327T>A (p.Asn109Lys) and c.887C>T (p.Ser296Leu); two had ventriculomegaly and cerebral calcification as in affected fetuses, whereas the third had "a surprisingly milder clinical and radiological phenotype" [PMID:32333401]. This is the only evidence that the phenotype can be compatible with adult life; adult function, adult-onset complications and medical needs are not described in the cards.

### Life expectancy, quality of life, complications, recovery
- Life expectancy: no estimate is available beyond the case reports above; adult survivors exist [PMID:32333401].
- Quality of life: no QoL, functional-scale or caregiver-burden measure has been published in the cards; not available.
- Complications: in survivors, seizures and severe neurodevelopmental disability [PMID:25677735]. Prenatal and neonatal complications annotated in HPO include polyhydramnios and premature birth, without frequencies [OMIM:225790]. Joint contractures, pterygia and micrognathia occur in the lethal series [PMID:20014121]; long-term orthopaedic outcomes in survivors are not reported.
- Recovery potential: lesions are necrosis and calcification with a "thin edging" of cortex (PMID:25677735), implying largely irreversible tissue loss; no cohort reports recovery of function. This is an inference from the descriptions, not a measured finding.

### Prognostic factors
Genotype-phenotype correlation is weak. A systematic review found "no clear phenotype-genotype correlation", although "some variants appear to be associated with a less severe phenotype compatible with life" [PMID:32333401]. Intrafamilial variability in the sibship above shows that non-genetic or modifying factors operate [PMID:32333401].

A hypomorphic-allele hypothesis is only partly supported. In a fetus with c.1124+3_1124+6del (impaired exon 5 splicing in a minigene assay) and p.(Arg492Trp), the missense variant gave "a net activity of 25-30%" in choline/ethanolamine transport assays in HEK 293 cells, yet the fetus had PVHH; the authors conclude deficiency "may be sufficient to cause PVHH even in the absence of a complete loss of transport activity", possibly with extragenetic factors [PMID:40133703]. Residual activity of this size therefore did not prevent a severe fetal phenotype. Likewise, a frameshift (c.345del, undetectable protein) plus a mislocalized missense (p.Ser107Phe) accompanied severe fetal malformation [PMID:42983679]. The cards therefore do not show allele severity cleanly separating lethal from surviving cases.

One observation needs checking: the survivor pair's variant c.1289C>T [PMID:25677735] lies at the same nucleotide as c.1289C>G (p.Thr430Arg) found homozygous in lethal Pakistani families [PMID:20206334]. ClinVar records c.1289C>T as p.Thr430Met, classified Pathogenic [ClinVar:FLVCR2]. Whether the different amino-acid substitution at codon 430 explains survival is unresolved.

Neuropathological extent may matter: two cases had focal vasculopathy confined to restricted CNS territories against 14 diffuse cases [PMID:19635601], and one fetus had a relatively preserved cortical mantle [PMID:20014121], but outcomes for these were not reported. Environmental co-factors (maternal cocaine) were proposed in one heterozygous case [PMID:25131804].

### Biomarkers
No prognostic or monitoring biomarker is known; not available.


## 12. Treatment

### Disease-modifying therapy
No disease-modifying treatment exists, and none is described in any card. Searches of ClinicalTrials.gov for FLVCR2, hydranencephaly and proliferative vasculopathy returned no interventional PVHH trial; the FLVCR2 query returned a single disease-specific study, observational NCT03293134 [ClinicalTrials.gov:search-FLVCR2]. A "Fowler syndrome" hit, NCT02428881 (botulinum toxin), concerns the unrelated urological Fowler's syndrome and is not relevant [ClinicalTrials.gov:search-Fowler-syndrome]. Pharmacogenomics: not applicable; no drug-response data exist.

### Pregnancy management
Management in the cards is diagnostic followed by parental choice. Termination followed prenatal diagnosis at 13 weeks [PMID:12493052], after two affected pregnancies in one family [PMID:29500860], and at 28 weeks after neurological malformations were seen [PMID:40660053]. Complete workup matters because the diagnosis determines recurrence counselling: "Autopsy and study of the brain are essential to differentiate autosomal recessive Fowler syndrome from other causes" [PMID:20014121]. No card gives guidance on continuing a pregnancy, delivery mode or perinatal palliative planning; not available.

### Supportive and palliative care, rehabilitation
The cards report survivors only as severely disabled (seizures, no functional movements, no communication) [PMID:25677735] and as three adult siblings, one with a milder phenotype [PMID:32333401]. They give no information on anticonvulsant choice, feeding, orthopaedic care, shunting or physiotherapy for Fowler syndrome; not available. For context only, a review of fetal akinesia notes that secondary arthrogryposis "can be treated by physiotherapy with good response", unlike many primary fetal causes "which are difficult to treat" [PMID:31218730]; this is not Fowler-specific, and no card states that physiotherapy helps Fowler contractures.

### Experimental and investigational
NCT03293134 is an observational APHP (Necker) study, "Clinical and Molecular Characterization of Cerebral Proliferative Vasculopathy", status completed, 25 participants enrolled; it aims to "Identify FLVCR2 partners and the signaling pathways involved", to test GPR124 as a candidate gene and to find further disease genes by exome sequencing in FLVCR2-negative fetuses [ClinicalTrials.gov:NCT03293134]. No treatment is tested. No gene therapy, enzyme replacement or small-molecule study for FLVCR2 appears in the cards.

### Theoretical approach: choline (hypothesis only)
FLVCR2 may transport choline: in human cell lines, "expression of FLVCR2 in FLVCR1-knockout cells partially restored radiolabeled choline uptake" [PMID:37100056], and a hypomorphic-variant study used choline transport as its assay [PMID:40133703]. In *Flvcr1* knockout mouse embryos (not Flvcr2), maternal choline supplementation "partially restored the metabolic defects" and improved viability, but high-dose choline is toxic to mice and could not fully rescue lethality [PMID:37100056]. These are mouse and in vitro data on the paralogue FLVCR1. No card shows that choline helps FLVCR2 deficiency, in an animal model or in people, so the idea is a hypothesis. Substrate identity is also disputed: one report proposed heme deficiency as the major pathogenic mechanism [PMID:29500860], and the choline findings [PMID:37100056] were obtained mainly in FLVCR1-deficient cells.

### NCIT suggestions (labels; IDs to be confirmed)
Therapeutic abortion / pregnancy termination; Palliative care; Supportive care; Physical therapy; Dietary supplement (choline); Observational study; Genetic counseling.


## 13. Prevention

### Genetic counselling and inheritance
Inheritance is autosomal recessive (HP:0000007) [OMIM:225790]. Evidence includes sibling recurrence: four of 10 families had affected siblings and six were consanguineous [PMID:20014121]; the original 1972 family had five affected sisters [PMID:20206334]; one couple had two successive affected pregnancies, and recurrence was what prompted the diagnosis [PMID:29500860]; recurrence "in both sexes" supports autosomal inheritance [PMID:18702566]. The cards state no numerical recurrence risk, so the standard 25% for each pregnancy of two carrier parents is not sourced here. Consanguinity is common but not required: Bessieres found 4 of 8 families consanguineous [PMID:19635601], and nonconsanguineous compound heterozygotes are documented [PMID:20518025][PMID:20206334]. A shared haplotype in two unrelated Turkish families suggested a founder mutation [PMID:20690116], so ancestry-specific carrier frequencies may exist; none are given.

Counselling depends on a molecular diagnosis. After the first affected pregnancy in one family, "No microscopic or radiological investigation was performed and no biological specimen was collected", and counselling was only requested after the second termination [PMID:29500860]. Clinicians are advised that other causes of hydrocephalus or hydranencephaly "may have a lower recurrence risk" [PMID:20014121], so confirming Fowler syndrome (or excluding it) changes the risk quoted. Variants of uncertain significance complicate this: one maternal allele was classed a VUS [PMID:40660053].

### Primary prevention
Carrier screening has limits. A couple with negative expanded carrier screening (400 autosomal recessive and X-linked conditions) had an affected fetus, and "this method is limited in identifying rare genetic variants" [PMID:40660053]. The cards do not say whether FLVCR2 is on commercial panels; not available. Preimplantation genetic testing for monogenic disease (PGT-M) is not documented in any card; the only embryo-based report used single euploid embryo transfer, which did not prevent disease, and does not say that FLVCR2 testing was done on the embryo [PMID:40660053]. Once both variants are known in a family, PGT-M and prenatal testing are theoretically possible; this is a general inference, not shown in the cards.

### Secondary prevention: prenatal diagnosis and early detection
Targeted testing of a known familial variant is feasible, as in a trio exome that made a "definitive diagnosis" prenatally with two novel variants [PMID:42983679] while in another case amniocentesis at termination gave normal chromosomes and microarray, and whole-genome sequencing then found the variants (a retrospective diagnosis) [PMID:40660053]. Early sonographic detection is possible: diagnosis at 13 weeks, with increased nuchal translucency, cystic hygroma at 12 weeks and akinesia [PMID:12493052], and at 13 and 16 weeks in Meyer's fetuses [PMID:20206334]. Because scans at 13 and 16 weeks were normal in one family with a later hydranencephaly [PMID:29500860], a normal early scan does not exclude recurrence; serial ultrasound and, where available, fetal MRI would be a reasonable inference, though no card tests a surveillance protocol. Prenatal MRI showing infra- and supratentorial parenchymal loss should prompt early genetic testing [PMID:29541808]. The 2002 report predated FLVCR2 and stated that no specific genetic antenatal diagnosis was available [PMID:12493052].

### Tertiary prevention
Nothing specific to reducing disability in survivors is reported; not available. Recognizing the disorder in children with gross ventriculomegaly lets families be told of recurrence risk [PMID:25677735].

### Public health, immunization and prophylaxis
Orphanet lists prevalence below 1 per 1,000,000 [Orphanet-data_id:18946] (search-result excerpt, page not fetched; this identifier is not the confirmed ORPHA code, which is Orphanet:221126). At the time of the gene-discovery paper, "fewer than 40 cases have been described" [PMID:20206334]; about 45 cases from 27 families had been reported by 2018 [PMID:29500860], and 72 patients by 2020 [PMID:32333401]. No population screening policy or cost-effectiveness data exist in the cards. Immunization: not applicable. Pharmacological prophylaxis: none known; the choline idea is untested in FLVCR2 deficiency (see Treatment).

### NCIT suggestions (labels; IDs to be confirmed)
Genetic counseling; Carrier screening / Genetic screening; Preimplantation genetic testing; Prenatal diagnosis; Prenatal ultrasonography; Prenatal magnetic resonance imaging.


## 14. Other Species / Natural Disease

### 14.1 Taxonomy and orthologs
Human gene: NCBIGene:55640, 14q24.3, HGNC:20105, UniProt:Q9UPI3 (NCBIGene:55640; HGNC:20105). Ortholog identifiers below come from NCBI Gene and the Alliance of Genome Resources, i.e. computational orthology predictions with curated summaries (NCBIGene:217721).

| Species | Symbol | Identifiers | Alliance confidence |
|---|---|---|---|
| Mus musculus (taxid 10090) | Flvcr2 (aliases CCT, Mfsd7c, SLC49A5) | NCBIGene:217721; MGI:2384974; chr 12, 11 exons | high |
| Rattus norvegicus (taxid 10116) | Flvcr2 | NCBIGene:314323; RGD:735098; chr 6q31 | high |
| Danio rerio (taxid 7955) | flvcr2a | NCBIGene:565210; ZFIN:ZDB-GENE-111020-14; chr 17 | moderate |
| Danio rerio | flvcr2b | ZFIN:ZDB-GENE-041210-312 (no NCBI ID retrieved) | moderate |
| Xenopus laevis | flvcr2.L | Xenbase:XB-GENE-1016328 | high |
| Xenopus (second record) | not stated on card | Xenbase:XB-GENE-1016322 | not stated |
| Caenorhabditis elegans | C09D4.1 | WB:WBGene00015632 | high |
| Drosophila melanogaster | HisT | FB:FBgn0033196 | moderate |

The zebrafish has two paralogs, so one NCBI ID does not capture it. Nematode and fly symbols differ from FLVCR2; functional equivalence is not tested on the cards. The mouse NCBI summary says the gene is "Used to study proliferative vasculopathy and hydranencephaly-hydrocephaly syndrome." and lists annotations including endothelial tip cell fate specification, in utero embryonic development and lung development; no phenotype is described in that record (NCBIGene:217721). The mouse choline-transport statements are asserted, whereas rat statements are all "Predicted" and zebrafish flvcr2a choline transport is asserted but heme export is "Predicted" (NCBIGene:314323; NCBIGene:565210).

### 14.2 Natural disease in animals
No naturally occurring animal disease equivalent to Fowler syndrome is established by the cards. The OMIA check was inconclusive: the search returned the generic OMIA search page rather than gene or disease hits, the query parameter was not honoured and the results endpoint gave a server error (OMIA:search-FLVCR2). This is therefore not a negative result; a manual OMIA gene-page check is still needed. Evidence type: database search, inconclusive.

### 14.3 Comparative pathology and conservation
The best comparative pathology is from engineered mice, covered in Section 15: Mfsd7c/Flvcr2 knockout reproduces glomeruloid CNS vasculopathy, hypoxia, hydrocephalus and late-gestation lethality (PMID:32369449; PMID:32369453). Functional conservation: human MFSD7c is "a functional ortholog of HNM1, the yeast choline importer", and choline transport is conserved in vertebrates but not in yeast (PMID:38302740, in vitro). Murine and human FLVCR2 inward-open structures bind choline in the same position, differing at one pocket residue (Ser99 human, Ala122 mouse) (PMID:42114998, structural). Rat small-intestine everted sacs suggest Flvcr2 aids intestinal choline uptake (PMID:40320184, ex vivo). Human FLVCR2 was first identified as a receptor for feline leukemia virus FY981 (PMID:20823265, in vitro), while the NCBI summary states human FLVCR2 does not bind the FeLV-C envelope, unlike FLVCR1 (NCBIGene:55640); this is a virus-receptor property in cell culture, with no feline disease linked to FLVCR2 variants on the cards.

### 14.4 Zoonotic potential
Not applicable: Fowler syndrome is a heritable developmental disorder, and the cards give no infectious or zoonotic component.


## 15. Model Organisms

### 15.1 Mouse models
**Global Mfsd7c (Flvcr2) knockout (mouse).** Global KO gave "late-gestation lethality, likely due to CNS phenotypes". CNS vessel growth was inhibited in cortical ventricular zones and ganglionic eminences, vascular tips were dilated and fused into glomeruloid vessels, yet vessels were "intact, without hemorrhage". Embryos and humans with biallelic FLVCR2 variants shared reduced cortical layers, ventricular enlargement and microcephaly; KO brains showed hypoxia, neuronal death and upregulated glycolysis and angiogenesis genes (PMID:32369449). Evidence type: model organism, abstract-level.

**Flvcr2 inactivation (mouse).** An independent study found Flvcr2 necessary for brain angiogenic sprouting but "dispensable for maintaining the blood-brain barrier". Mutant endothelial cells failed to adopt tip-cell properties and sprouted less, leading to "vascular malformations similar to those seen in humans with Fowler syndrome"; hypovascularisation led to hypoxia, infarction, hydrocephalus and death (PMID:32369453). The abstract does not state the allele or whether deletion was global or conditional.

**Mfsd7c-/- and CNS-endothelial deletion (mouse).** Knockout embryos had altered choline-related metabolites in brain but not liver. Endothelial-specific CNS deletion suppressed import of exogenous choline from blood but "unexpectedly had increased choline levels in the brain", and the authors conclude MFSD7c is "a choline exporter at the BBB" (PMID:38302740). This conflicts with the importer conclusion of a separate in vivo and in vitro study that FLVCR2 mediates "the majority of choline uptake into the brain" (PMID:38693257; abstract does not name the in vivo model). The disagreement is unresolved on the cards.

**Endothelial deletion in postnatal retina (mouse) plus bovine cells.** Endothelial-specific Flvcr2 deletion, or heme-synthesis inhibition, reduced vascular expansion in superficial and deep plexuses, with a "more severe but partially penetrant phenotype" including glomeruloids. In primary bovine retinal endothelial cells, knockdown lowered heme and raised NOTCH signalling and proliferation, reversed by a heme precursor (PMID:42429482). Cre driver and tamoxifen regimen are not stated in the abstract.

**Flvcr1 knockout comparison (mouse; human cell lines).** Flvcr1KO embryos die around E12.5; heterozygotes are viable. At E11.5 choline, betaine and phosphocholine were 3-, 13- and 43-fold lower, with integrated stress response and enlarged mitochondria with disturbed cristae, but "no obvious defects or lesions" explained lethality. Maternal choline supplementation partly restored metabolism and extended survival (live E15.5, dead E17.5 embryos), but toxicity of high-dose choline prevented complete rescue (PMID:37100056). In HEK293T and HeLa cells FLVCR1 loss blocked choline uptake and FLVCR2 expression partly restored it (PMID:37100056). So the Flvcr1 model shows a metabolic, histologically bland lethality, whereas Flvcr2 models show a vascular morphogenesis phenotype; whether Flvcr2 mice are choline-responsive is not tested on the cards.

### 15.2 Cell and ex vivo systems
Xenopus oocytes: heme uptake enhanced by FLVCR2 (PMID:20823265) and radiolabelled choline and ethanolamine uptake by FLVCR1/FLVCR2, with CTL1 not transporting choline in the same assay (PMID:42114998). HEK 293 cells: radiolabelled choline/ethanolamine transport used to show 25-30% residual activity for p.(Arg492Trp) (PMID:40133703). MDCKII overexpression, Caco-2 knockdown and rat everted small-intestine sacs: FLVCR2 apical choline uptake and cumulative FLVCR1/FLVCR2 control of intestinal absorption, with some variants reducing uptake (PMID:40320184). Patient missense variants were tested in cells, and yeast complementation with HNM1 showed functional orthology (PMID:38302740). Patient variants were also expressed in cells, with ER retention for p.Ser107Phe (PMID:42983679). Computational: molecular dynamics of a rocker-switch cycle (PMID:41169563).

### 15.3 Summary table
| Model | System / evidence type | Phenotype recapitulated | Source |
|---|---|---|---|
| Global Mfsd7c KO | Mouse | Glomeruloid CNS vessels, hypoxia, neuronal death, late-gestation lethality | PMID:32369449 |
| Flvcr2 inactivation | Mouse | Failed tip cells, hypovascularisation, infarction, hydrocephalus; BBB intact | PMID:32369453 |
| Mfsd7c-/- and CNS-endothelial deletion | Mouse; metabolomics, isotope tracing | Altered brain choline metabolites; raised brain choline on endothelial deletion | PMID:38302740 |
| Endothelial Flvcr2 deletion | Mouse postnatal retina; bovine RECs | Reduced plexus expansion, glomeruloids (partial penetrance); heme/NOTCH | PMID:42429482 |
| Flvcr1 KO (comparator) | Mouse E11.5; HEK293T/HeLa | Embryonic lethality ~E12.5; choline metabolite depletion | PMID:37100056 |
| Oocytes, HEK, MDCKII, Caco-2, yeast, rat sacs | In vitro / ex vivo | Transport function, variant effects | PMID:42114998; PMID:40133703; PMID:40320184; PMID:38302740 |
| Molecular dynamics | Computational | Transport cycle only | PMID:41169563 |

### 15.4 Limitations and applications
Phenotype recapitulation is good for the vascular lesion, hypoxia and lethality, but cards do not describe arthrogryposis, pterygia or hydranencephaly proper in mice (hydrocephalus and microcephaly are reported). All mouse knockouts here are nulls; the hypomorphic human alleles (PMID:40133703) and variant knock-ins are not modelled on the cards, and no zebrafish, rat or Xenopus whole-animal model is on the cards. The mouse abstracts do not give allele nomenclature, genetic background or strain repositories, so these are unavailable here. Applications: the models define the angiogenic-sprouting and BBB-sparing character of the disease, and allow tests of choline or heme pathways; one group suggests the structural work "could provide a novel framework for the targeted delivery of therapeutic agents into the brain" (PMID:38693257). Resources: MGI:2384974, NCBIGene:217721, RGD:735098, ZFIN:ZDB-GENE-111020-14 (see Section 14).



## Open Questions

These gaps were reported by the section writers or left over from the retrieval plan:

1. **Transport substrate and direction.** It is unresolved whether loss of choline/ethanolamine import, loss of choline export (Nguyen 2024 versus Cater 2024), or loss of heme transport causes the failure of endothelial sprouting. It is also unknown why the lesion is restricted to the CNS and retina.
2. **Link to fetal akinesia.** It has not been shown how CNS destruction (or anterior horn involvement) produces fetal akinesia, arthrogryposis and pterygia. The mouse models report no limb phenotype.
3. **Epidemiology.** There is no incidence or birth-prevalence estimate beyond Orphanet's class (<1/1,000,000). No carrier frequency for pathogenic *FLVCR2* alleles, sex ratio or systematic geographic distribution is available. A haplotype analysis of the recurrent p.(Thr430Arg) allele in Pakistani families is also lacking.
4. **Genotype–phenotype.** Survival with p.(Thr430Met) alongside lethality with p.(Thr430Arg) at the same codon is unexplained. The basis of intrafamilial variability, and any modifier genes, are unknown. The full text of Al-Murshedi 2020, on non-lethal variability, was not available.
5. **Natural history of survivors.** There are no data on ages, function, complications, causes of death or quality of life. No supportive-care or rehabilitation protocols have been published.
6. **Therapy.** No choline-supplementation or other rescue experiment has been reported in *Flvcr2*/*Mfsd7c*-deficient models. The only choline-rescue data come from *Flvcr1* knockout embryos.
7. **Diagnostics.** There are no standardized diagnostic criteria, biomarkers or published diagnostic yield for *FLVCR2* testing. It is not known how often *FLVCR2* is included on carrier-screening panels.
8. **Identifiers.** No ICD-11 code was found. The OMIA search for natural animal disease was inconclusive. Some ontology IDs (CL, GO, UBERON, NCIT) are suggestions to be confirmed.
9. **Model gaps.** No zebrafish or knock-in (patient-allele) model has been described. No single-cell, spatial, proteomic or epigenetic data were found for the disease.

## References

- PMID:12493052 First-trimester features of Fowler syndrome (hydrocephaly-hydranencephaly proliferative vasculopathy). https://pubmed.ncbi.nlm.nih.gov/12493052/ evidence: citations/laurichesse-delmas-2002-first-trimester-fowler.md
- PMID:18702566 Fowler syndrome presenting as a Dandy-Walker malformation: a second case report. https://pubmed.ncbi.nlm.nih.gov/18702566/ evidence: citations/al-adnani-2009-fowler-dandy-walker.md
- PMID:19635601 Refining the clinicopathological pattern of cerebral proliferative glomeruloid vasculopathy (Fowler syndrome): report of 16 fetal cases. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=19635601&rettype=abstract&retmode=text evidence: citations/bessieres-grattagliano-2009-refining-clinicopathological.md
- PMID:20014121 Fowler syndrome-a clinical, radiological, and pathological study of 14 cases. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=20014121&rettype=abstract&retmode=text evidence: citations/williams-2010-fowler-syndrome-14-cases.md
- PMID:20206334 Mutations in FLVCR2 are associated with proliferative vasculopathy and hydranencephaly-hydrocephaly syndrome (Fowler syndrome). https://pmc.ncbi.nlm.nih.gov/articles/PMC2833392/ evidence: citations/meyer-2010-flvcr2-fowler.md
- PMID:20518025 Unexpected allelic heterogeneity and spectrum of mutations in Fowler syndrome revealed by next-generation exome sequencing. https://pubmed.ncbi.nlm.nih.gov/20518025/ evidence: citations/lalonde-2010-unexpected-allelic-heterogeneity.md
- PMID:20690116 High-throughput sequencing of a 4.1 Mb linkage interval reveals FLVCR2 deletions and mutations in lethal cerebral vasculopathy. https://pubmed.ncbi.nlm.nih.gov/20690116/ evidence: citations/thomas-2010-high-throughput-flvcr2.md
- PMID:20823265 The Fowler syndrome-associated protein FLVCR2 is an importer of heme. https://pubmed.ncbi.nlm.nih.gov/20823265/ evidence: citations/duffy-2010-flvcr2-heme-importer.md
- PMID:25131804 Hydranencephaly in a newborn with a FLVCR2 mutation and prenatal exposure to cocaine. https://pubmed.ncbi.nlm.nih.gov/25131804/ evidence: citations/soster-2015-hydranencephaly-newborn-cocaine.md
- PMID:25677735 Mutations in FLVCR2 associated with Fowler syndrome and survival beyond infancy. https://pubmed.ncbi.nlm.nih.gov/25677735/ evidence: citations/kvarnung-2015-flvcr2-survival-beyond-infancy.md
- PMID:29500860 Proliferative vasculopathy and hydranencephaly-hydrocephaly syndrome or Fowler syndrome: Report of a family and insight into the disease's mechanism. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMC6014450&rettype=xml evidence: citations/radio-2018-proliferative-vasculopathy-hydranencephaly.md
- PMID:29541808 Fowler syndrome and fetal MRI findings: a genetic disorder mimicking hydranencephaly/hydrocephalus. https://pubmed.ncbi.nlm.nih.gov/29541808/ evidence: citations/klinefath-2018-fetal-mri-findings.md
- PMID:31218730 Fetal arthrogryposis multiplex congenita/fetal akinesia deformation sequence (FADS)-Aetiology, diagnosis, and management. https://pubmed.ncbi.nlm.nih.gov/31218730/ evidence: citations/niles-2019-fetal-akinesia-fads-review.md
- PMID:32333401 Expanding the clinical spectrum of Fowler syndrome: Three siblings with survival into adulthood and systematic review of the literature. https://pubmed.ncbi.nlm.nih.gov/32333401/ evidence: citations/de-luca-2020-expanding-clinical-spectrum-fowler.md
- PMID:32369449 Deficiency of MFSD7c results in microcephaly-associated vasculopathy in Fowler syndrome. https://pubmed.ncbi.nlm.nih.gov/32369449/ evidence: citations/kalailingam-2020-deficiency-mfsd7c.md
- PMID:32369453 Lack of Flvcr2 impairs brain angiogenesis without affecting the blood-brain barrier. https://pubmed.ncbi.nlm.nih.gov/32369453/ evidence: citations/santander-2020-lack-flvcr2.md
- PMID:3270051 Fetal neuropathology of proliferative vasculopathy and hydranencephaly-hydrocephaly with multiple limb pterygia. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=3270051&rettype=abstract&retmode=text evidence: citations/norman-1988-fetal-neuropathology-pvhh.md
- PMID:32901920 Variability of non-lethal Fowler syndrome phenotype associated with FLVCR2 variants. https://pubmed.ncbi.nlm.nih.gov/32901920/ evidence: citations/al-murshedi-2020-variability-nonlethal-fowler.md
- PMID:37100056 Integrative genetic analysis identifies FLVCR1 as a plasma-membrane choline transporter in mammals. https://pubmed.ncbi.nlm.nih.gov/37100056/ evidence: citations/kenny-2023-flvcr1-choline-transporter.md
- PMID:38302740 MFSD7c functions as a transporter of choline at the blood-brain barrier. https://pubmed.ncbi.nlm.nih.gov/38302740/ evidence: citations/nguyen-2024-mfsd7c-choline-transporter.md
- PMID:38693257 Structural and molecular basis of choline uptake into the brain by FLVCR2. https://pubmed.ncbi.nlm.nih.gov/38693257/ evidence: citations/cater-2024-flvcr2-brain-choline-uptake-structure.md
- PMID:38778100 Molecular mechanism of choline and ethanolamine transport in humans. https://pubmed.ncbi.nlm.nih.gov/38778100/ evidence: citations/ri-2024-choline-ethanolamine-transport-mechanism.md
- PMID:40133703 A hypomorphic FLVCR2 variant resulting in moderate transport deficiency causes hydranencephaly syndrome with brain calcifications. https://pubmed.ncbi.nlm.nih.gov/40133703/ evidence: citations/scala-2026-hypomorphic-flvcr2-variant.md
- PMID:40320184 The role of FLVCR1 and FLVCR2 in choline transport in the Caco-2 intestinal epithelial cell model and rat small intestine. https://pubmed.ncbi.nlm.nih.gov/40320184/ evidence: citations/yasujima-2025-flvcr1-flvcr2-caco2-choline.md
- PMID:40653787 Foetal disruptive brain injuries: Diagnosing the underlying pathogenetic mechanisms with cranial ultrasonography. https://pmc.ncbi.nlm.nih.gov/articles/PMC12521638/ evidence: citations/alarcon-2025-foetal-disruptive-brain-injuries.md
- PMID:40660053 Identification of Fowler syndrome (hydrocephaly-hydranencephaly proliferative vasculopathy) in a pregnancy following single euploid embryo transfer. https://pubmed.ncbi.nlm.nih.gov/40660053/ evidence: citations/lazarov-2025-single-euploid-embryo-transfer.md
- PMID:41169563 Rocker-Switch Mechanism of Choline Transmembrane Transport in FLVCR2: Dynamic Latch Residues and Cooperative Regulation of Transmembrane Helices. https://pubmed.ncbi.nlm.nih.gov/41169563/ evidence: citations/zhao-2025-rocker-switch-choline-md.md
- PMID:41672241 FLVCR2: structure, substrate transport, and emerging roles in human disease. https://pubmed.ncbi.nlm.nih.gov/41672241/ evidence: citations/huang-2026-flvcr2-structure-substrate-review.md
- PMID:42114998 Structural and biochemical comparison of the FLVCR and CTL membrane protein families in eukaryotes. https://pubmed.ncbi.nlm.nih.gov/42114998/ evidence: citations/nel-2026-flvcr-ctl-structural-comparison.md
- PMID:42429482 FLVCR2 Regulation of Intracellular Heme Modulates Vascular Tip/Stalk Specification During Retinal Angiogenesis. https://pubmed.ncbi.nlm.nih.gov/42429482/ evidence: citations/goncalves-2026-flvcr2-heme-retina.md
- PMID:42983679 Prenatal diagnosis of Fowler syndrome with two novel pathogenic variants of FLVCR2. https://pubmed.ncbi.nlm.nih.gov/42983679/ evidence: citations/qiu-2026-prenatal-two-novel-variants.md
- PMID:6852387 Proliferative vasculopathy and an hydranencephalic-hydrocephalic syndrome: a neuropathological study of two siblings. https://pubmed.ncbi.nlm.nih.gov/6852387/ evidence: citations/harper-1983-proliferative-vasculopathy-hydranencephalic.md
- PMID:7770122 The familial syndrome of proliferative vasculopathy and hydranencephaly-hydrocephaly: immunocytochemical and ultrastructural evidence for endothelial proliferation. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=7770122&rettype=abstract&retmode=text evidence: citations/harding-1995-familial-proliferative-vasculopathy.md
- ClinVar:FLVCR2 ClinVar records for gene FLVCR2 (NM_017791.3): germline classifications and variant types. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&retmax=400&retmode=json&term=FLVCR2%5Bgene%5D evidence: citations/clinvar-flvcr2-variant-records.md
- ClinicalTrials.gov:NCT03293134 ClinicalTrials.gov NCT03293134: Clinical and Molecular Characterization of Cerebral Proliferative Vasculopathy (VPCA). https://clinicaltrials.gov/api/v2/studies/NCT03293134?format=json evidence: citations/attie-bitach-2017-vpca-trial.md
- ClinicalTrials.gov:search-FLVCR2 ClinicalTrials.gov API v2 searches for FLVCR2, Fowler syndrome, hydranencephaly and proliferative vasculopathy (nct id and title per hit). https://clinicaltrials.gov/api/v2/studies?query.term=FLVCR2&pageSize=50&format=json ; ...query.term=Fowler+syndrome... ; ...query.term=hydranencephaly... ; ...query.term=proliferative+vasculopathy... evidence: citations/clinicaltrials-2026-search-flvcr2-fowler.md
- Ensembl:ENSG00000119686 Human Protein Atlas search result for FLVCR2: RNA tissue and single-cell type distribution. https://www.proteinatlas.org/api/search_download.php?search=FLVCR2&format=json&columns=g,eg,rnatsm,scb,scb_cl,rnascd&compress=no evidence: citations/hpa-2026-flvcr2-single-cell-expression.md
- HGNC:20105 HGNC:20105 FLVCR2 gene record (HGNC REST fetch). https://rest.genenames.org/fetch/hgnc_id/HGNC:20105 evidence: citations/hgnc-2023-flvcr2-record.md
- MONDO:0009168 EMBL-EBI OLS4 MONDO term record for MONDO:0009168 (proliferative vasculopathy and hydranencephaly-hydrocephaly syndrome). https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0009168 evidence: citations/ols-2026-mondo-0009168-term.md
- NCBIGene:217721 FLVCR2 orthologs: NCBI Gene summaries (mouse Flvcr2, zebrafish flvcr2a, rat Flvcr2) and Alliance of Genome Resources orthology list. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=217721,565210,314323&retmode=json ; https://www.alliancegenome.org/api/gene/HGNC:20105/orthologs evidence: citations/ncbi-2026-gene-flvcr2-orthologs.md
- NCBIGene:55640 NCBI Gene 55640 FLVCR2 document summary (esummary, Homo sapiens). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=55640&retmode=json evidence: citations/ncbi-2026-gene-55640-flvcr2.md
- OMIA:search-FLVCR2 OMIA search page for FLVCR2 (query URL; returned page text). https://www.omia.org/search/?query=FLVCR2 evidence: citations/omia-2026-flvcr2-search-negative.md
- OMIM:225790 HPO disease annotation for OMIM:225790 (Proliferative vasculopathy and hydranencephaly-hydrocephaly syndrome), JAX Ontology API. https://ontology.jax.org/api/network/annotation/OMIM:225790 evidence: citations/hpo-2025-omim-225790-annotation.md
- Orphanet-data_id:18946 Orphanet: Fowler syndrome (Orphanet search page data_id 18946, not an ORPHA code; OMIM 225790) prevalence and inheritance summary (search-result excerpt). https://www.orpha.net/consor/cgi-bin/Disease_Search.php?data_id=18946&lng=EN evidence: citations/orphanet-nd-fowler-prevalence.md
- Orphanet:221126 Orphadata cross-referencing record for ORPHAcode 221126 (Fowler vasculopathy). https://api.orphadata.com/rd-cross-referencing/orphacodes/221126 evidence: citations/orphadata-2026-221126-fowler-vasculopathy.md
- UniProt:Q9UPI3 UniProtKB Q9UPI3 (FLVC2_HUMAN) entry, flat file. https://rest.uniprot.org/uniprotkb/Q9UPI3.txt evidence: citations/uniprot-2026-q9upi3-flvcr2.md
- gnomAD:FLVCR2 gnomAD v4 gene constraint metrics for FLVCR2 (GRCh38), raw GraphQL response. https://gnomad.broadinstitute.org/api evidence: citations/gnomad-flvcr2-constraint.md


## Artifacts

- [PLAN.md](Fowler_Syndrome-deep-research-claude_managed_artifacts/PLAN.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 38 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 96 |
| Quoted claims found in source | 89 |
| Quoted claims **not** found in source | 7 |
| References weighed for topical relevance | 38 |
| On topic | 25 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:20206334` *(abstract only)*: "share 60% amino acid sequence identity across their 12 transmembrane domains"
  - closest text in source: "FLVCR2 encodes a transmembrane transporter of the major facilitator superfamily (MFS) hypothesized to be involved in regulation of growth, calcium exchange, and homeostasis"
- `PMID:20206334` *(abstract only)*: "five sisters were affected by a prenatally lethal disorder diagnosed between 26 and 33 wks of gestation"
  - closest text in source: "Proliferative vasculopathy and hydranencephaly-hydrocephaly syndrome (PVHH), also known as Fowler syndrome, is an autosomal-recessively inherited prenatal lethal disorder characterized by hydranencephaly; brain stem, basal ganglia, and spinal cord diffuse clastic ischemic lesions with calcifications; glomeruloid vasculopathy of the central nervous system and retinal vessels; and a fetal akinesia deformation sequence (FADS) with muscular neurogenic atrophy"
- `PMID:20206334` *(abstract only)*: "has also been reported in the absence of FADS"
  - closest text in source: "Proliferative vasculopathy and hydranencephaly-hydrocephaly syndrome (PVHH), also known as Fowler syndrome, is an autosomal-recessively inherited prenatal lethal disorder characterized by hydranencephaly; brain stem, basal ganglia, and spinal cord diffuse clastic ischemic lesions with calcifications; glomeruloid vasculopathy of the central nervous system and retinal vessels; and a fetal akinesia deformation sequence (FADS) with muscular neurogenic atrophy"
- `PMID:20206334` *(abstract only)*: "Severely hypoplastic brain stem, cerebellum and spinal cord."
  - closest text in source: "Proliferative vasculopathy and hydranencephaly-hydrocephaly syndrome (PVHH), also known as Fowler syndrome, is an autosomal-recessively inherited prenatal lethal disorder characterized by hydranencephaly; brain stem, basal ganglia, and spinal cord diffuse clastic ischemic lesions with calcifications; glomeruloid vasculopathy of the central nervous system and retinal vessels; and a fetal akinesia deformation sequence (FADS) with muscular neurogenic atrophy"
- `PMID:20206334` *(abstract only)*: "has also been reported in the absence of FADS"
  - closest text in source: "Proliferative vasculopathy and hydranencephaly-hydrocephaly syndrome (PVHH), also known as Fowler syndrome, is an autosomal-recessively inherited prenatal lethal disorder characterized by hydranencephaly; brain stem, basal ganglia, and spinal cord diffuse clastic ischemic lesions with calcifications; glomeruloid vasculopathy of the central nervous system and retinal vessels; and a fetal akinesia deformation sequence (FADS) with muscular neurogenic atrophy"
- `PMID:37100056` *(abstract only)*: "expression of FLVCR2 in FLVCR1-knockout cells partially restored radiolabeled choline uptake"
  - closest text in source: "Finally, Flvcr1 knockout mice are embryonic lethal, which is partially rescued by choline supplementation"
- `PMID:20206334` *(abstract only)*: "fewer than 40 cases have been described"
  - Text part not found as substring: 'fewer than 40 cases have been described' (note: only abstract available for PMID:20206334, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 65 |
| Resolved | 53 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 12 |
| Terms whose name was checked | 23 |
| Terms named correctly | 19 |
| Terms named as a **different** term | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0009168` (26 mentions) - the report calls it "Any disorder of development or morphogenesis in which the cause of the disease is a variation in the FLVCR2 gene", "MONDO", "proliferative vasculopathy and hydranencephaly-hydrocephaly syndrome", "Appears in the MONDO cross-reference list", "usually prenatally lethal"; MONDO calls it **proliferative vasculopathy and hydranencephaly-hydrocephaly syndrome**
- `HP:0002304` (2 mentions) - the report calls it "no frequency"; HP calls it **Akinesia**
- `GO:0015232` (1 mention) - the report calls it "disputed evidence"; GO calls it **heme transmembrane transporter activity**
- `CHEBI:15354` (2 mentions) - the report calls it "UniProt:Q9UPI3", "choline"; CHEBI calls it **choline**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0009168` - called "Any disorder of development or morphogenesis in which the cause of the disease is a variation in the FLVCR2 gene", "MONDO", "proliferative vasculopathy and hydranencephaly-hydrocephaly syndrome", "Appears in the MONDO cross-reference list", "usually prenatally lethal"
- `HGNC:20105` - called "FLVCR2 gene entry", "FLVCR2*; "FLVCR choline and putative heme transporter 2"
- `Orphanet:221126` - called "Malformation syndrome", "Cross-referenced by MONDO and Orphanet", "Exact mapping to OMIM 225790 and UMLS C1856972"
- `NCBIGene:55640` - called "14q24.3; GRCh38 chr14:75578619-75648166; 11 exons", "does not bind to feline leukemia virus subgroup C envelope protein"
- `CHEBI:15354` - called "UniProt:Q9UPI3", "choline"
- `CL:0000115` - called "endothelial cell", "Endothelial cell"
- `CL:0000669` - called "pericyte", "Pericyte"
- `CL:0000540` - called "neuron", "Neuron"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `Orphanet`, `NCBIGene`, `ORPHA`, `MGI`, `ClinicalTrials.gov`, `RGD`.
