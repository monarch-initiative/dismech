---
provider: claude_managed
model: claude-opus-5-5
cached: false
start_time: '2026-12-03T14:31:49.492042'
end_time: '2026-12-03T14:50:52.538450'
duration_seconds: 1143.05
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Leber Congenital Amaurosis with Early-Onset Deafness
  mondo_id: MONDO:0060650
  category: Mendelian
  causal_genes: TUBB4B
  omim_id: OMIM:617879
  synonyms: LCAEOD; TUBB4B-related Leber congenital amaurosis with deafness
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
  session_id: sesn_0153pfvdxeTeVrD3hHPcgi4X
  agent_id: agent_014QKnt2c3fVQLMzhikgFBPw
  agent_version: 1
  environment_id: env_01TXnfP2yEnQ4mfZYM9Jft1X
  retriever_model: claude-haiku-5-5
  writer_model: claude-sonnet-5-5
  stop_reason: end_turn
  outcome_result: satisfied
  workflow_runs: 3
  tool_calls: 41
  outcome_iterations: 1
  grader_explanation: "An independent grader found all criteria met:\n\n- Research\
    \ report on LCAEOD (TUBB4B) meeting the research-report rubric (evidence, traceable/aligned\
    \ citations, relevance, structure, coverage) (met): I read REPORT.md (111 KB),\
    \ PLAN.md and the 149 files in citations/ (57 evidence files plus findings cards).\
    \ Evidence: the bodies I sampled are retrieved source text, not agent summaries.\
    \ These were PubMed abstracts and full texts (Sanzhaeva 2024, Dodd 2024, Gregory-Evans\
    \ 2025, Sobhy 2026), raw HPO phenotype.hpoa lines, gnomAD GraphQL JSON, ClinicalTrials.gov\
    \ API output, and NCBI Gene and OMIM excerpts. Their identifiers match each file's\
    \ source_url and body. Traceability: I re-ran a script over the report body. All\
    \ 60 distinct bracketed identifiers resolve to an evidence file's identifiers.\
    \ All 152 inline quotations followed by a citation appear word for word in the\
    \ cited evidence file, with 0 failures. Alignment: I spot-checked several claims\
    \ and all were supported. These were HPO 6/6 frequencies, 13%/29%/24% mosaic fractions,\
    \ R391H/+ mice showing no retinal degeneration with a 20% cilia shortening and\
    \ unchanged protein levels, KO deafness with \u03B26 compensation, zebrafish morpholino\
    \ findings, R391C/+ male infertility, gnomAD pLI 0.9996 and missense o/e 0.29,\
    \ and the meta-analysis figures of 491 patients, SIR 3.45 and 70%/51%. Conflicts\
    \ are flagged explicitly rather than hidden. These include OMIM's internally contradictory\
    \ 'autosomal recessive' sentence, Luscan's 'unrelated to ciliary dysfunction'\
    \ versus Dodd's sensory-ciliopathy class, HPO 2/6 versus the literature tally\
    \ of 6/11 for nystagmus, the normal ERG in an older mosaic carrier, and Arg390Trp\
    \ with no hearing loss. Analogy-based evidence (Usher cochlear implantation, RPE65\
    \ gene therapy, allele-specific editing in RHO) is clearly labelled as not TUBB4B\
    \ data. Sources are primary and relevant, and each section draws on multiple sources.\
    \ Structure: the report follows the template's 15 sections. It opens with an introduction\
    \ that states the interpretation (TUBB4B, not TUBB4A or recessive LCA) and the\
    \ main findings. It includes ontology term suggestions (HPO, GO, CL, UBERON, NCIT,\
    \ marked as suggested where not sourced) and opens Section 6 with a numbered causal\
    \ chain that marks inferred steps. It also has an Open Questions section and a\
    \ References section with one line per source, giving identifier, citation and\
    \ evidence file. Coverage: all 10 PLAN sub-questions are addressed, and template\
    \ items that do not apply are explicitly set aside with reasons. Minor shortcomings\
    \ that do not rise to a failure: (1) the report is fairly bullet-heavy (about\
    \ 133 bullet or numbered lines), though this is largely driven by the template;\
    \ (2) a few card details are missing. The Canadian Arg390Trp proband's hearing\
    \ loss from age 9 and poor vision from age 23 (Gregory-Evans card) are absent.\
    \ The Gln11Arg proband's microcornea and microphthalmia from the McFadden table\
    \ are also not mentioned."
  input_tokens: 782
  output_tokens: 537489
  cache_read_input_tokens: 20489796
  web_search_requests: 10
  web_fetch_requests: 0
  list_cost_usd: 5.33
  active_seconds: 3305.0449999999996
  evidence_check:
    evidence_files: 57
    cited_identifiers: 42
    cited_without_evidence: []
    quotes_checked: 129
    quotes_anchored: 129
    unanchored_quotes: []
  repair_rounds: 1
  repair_history:
  - evidence_files: 0
    cited_identifiers: 42
    cited_without_evidence:
    - PMC:PMC11947535
    - PMC:PMC5574398
    - PMID:17964524
    - PMID:18395802
    - PMID:25087610
    - PMID:25481835
    - PMID:25685757
    - PMID:28689169
    - PMID:28959963
    - PMID:29198720
    - PMID:31021187
    - PMID:31083481
    - PMID:31704230
    - PMID:31884617
    - PMID:32500103
    - PMID:33417209
    - PMID:33508235
    - PMID:33798654
    - PMID:34021019
    - PMID:35240325
    - PMID:35741845
    - PMID:37448631
    - PMID:38031972
    - PMID:38662826
    - PMID:38719929
    - PMID:39244620
    - PMID:39277687
    - PMID:39515407
    - PMID:39876836
    - PMID:40256034
    - PMID:40606475
    - PMID:40725402
    - PMID:41057290
    - PMID:41126390
    - PMID:41459724
    - PMID:41592247
    - PMID:41847015
    - PMID:41943837
    - PMID:42020935
    - PMID:42275208
    - PMID:42472967
    - PMID:9663233
    quotes_checked: 129
    quotes_anchored: 0
citation_count: 56
reference_validation:
  total_references: 42
  verified: 42
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 117
  quotes_valid: 71
  quotes_unsupported: 46
  unsupported_quote_references:
  - PMID:29198720
  - PMID:39244620
  - PMID:37448631
  - PMID:39277687
  - PMID:32500103
  - PMID:38031972
  quotes_not_checkable: 12
  relevance_assessed: 42
  on_topic: 25
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 61
  verified: 48
  not_found: 0
  obsolete: 0
  unverifiable: 13
  confabulation_rate: 0.0
  labels_checked: 18
  labels_matching: 0
  labels_mismatched: 17
  mislabelled_terms:
  - term_id: MONDO:0060650
    reported_labels:
    - MONDO
    - Cross-reference from MONDO
    ontology_label: Leber congenital amaurosis with early-onset deafness
  - term_id: MedGen:1646810
    reported_labels:
    - CUI C4693498
    ontology_label: Acute abdomen
  - term_id: DOID:0112240
    reported_labels:
    - DOID
    ontology_label: Leber congenital amaurosis with early-onset deafness
  - term_id: HP:0000407
    reported_labels:
    - HPO:OMIM-617879
    ontology_label: Sensorineural hearing impairment
  - term_id: HP:0008499
    reported_labels:
    - HPO:OMIM-617879
    ontology_label: High hypermetropia
  - term_id: HP:0007663
    reported_labels:
    - HPO:OMIM-617879
    ontology_label: Reduced visual acuity
  - term_id: HP:0000639
    reported_labels:
    - HPO:OMIM-617879
    ontology_label: Nystagmus
  - term_id: HP:0000613
    reported_labels:
    - HPO:OMIM-617879
    ontology_label: Photophobia
  - term_id: HP:0007814
    reported_labels:
    - HPO:OMIM-617879
    ontology_label: Retinal pigment epithelial mottling
  - term_id: HP:0500087
    reported_labels:
    - HPO:OMIM-617879
    ontology_label: Peripapillary atrophy
  - term_id: HP:0000512
    reported_labels:
    - suggested
    ontology_label: Abnormal electroretinogram
  - term_id: HP:0000006
    reported_labels:
    - HPO:OMIM-617879
    ontology_label: Autosomal dominant inheritance
  - term_id: CL:0000202
    reported_labels:
    - suggested
    ontology_label: auditory hair cell
  - term_id: CL:0005012
    reported_labels:
    - suggested
    ontology_label: multiciliated epithelial cell
  - term_id: CL:0000065
    reported_labels:
    - suggested
    ontology_label: ependymal cell
  - term_id: CL:0000630
    reported_labels:
    - suggested; no specific pillar or Deiters' ID is suggested here
    ontology_label: supporting cell
  - term_id: CL:0000020
    reported_labels:
    - suggested
    ontology_label: spermatogonium
  labels_variant: 1
  unresolvable_prefixes:
  - OMIM
  - GeneID
  - UMLS
  - GARD
  - ORPHA
  - ClinVar
  - UniProt
  - NCBIGene
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  claude_managed: 1
artifacts:
- filename: PLAN.md
  path: Leber_Congenital_Amaurosis_with_Early-Onset_Deafness-deep-research-claude_managed_artifacts/PLAN.md
  media_type: text/plain
  source: claude_managed
  data_storage_id: file_01T4RHjztRfC1ksp8abNDYva
  description: null
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Leber Congenital Amaurosis with Early-Onset Deafness
- **MONDO ID:** MONDO:0060650 (if available)
- **Causal gene(s):** TUBB4B
- **OMIM:** OMIM:617879
- **Synonyms:** LCAEOD; TUBB4B-related Leber congenital amaurosis with deafness
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Leber Congenital Amaurosis with Early-Onset Deafness** covering all of the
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

# Leber Congenital Amaurosis with Early-Onset Deafness (LCAEOD; MONDO:0060650; OMIM:617879): A Cited Disease Review

## Introduction and Scope

**Disease and causal gene.** This review covers Leber congenital amaurosis with early-onset deafness (LCAEOD; MONDO:0060650; OMIM:617879). It is caused by heterozygous missense variants in **TUBB4B**, which encodes tubulin beta-4B class IVb (HGNC:20771; NCBI Gene 10383; UniProt P68371; chromosome 9q34.3) [OMIM:617879][PMID:29198720]. The variants are usually de novo, and the recurrent hotspot is codon Arg391 (p.Arg391His and p.Arg391Cys). This disease is distinct from TUBB4A-related disease (hypomyelinating leukodystrophy, DYT4), from the recessive LCA subtypes caused by other genes, and from Usher syndrome. Usher syndrome appears here only as a differential diagnosis.

**How the question was read.** The template asks about every aspect of a disease, including environmental, infectious, epigenetic, GWAS and natural-animal-disease items. For an ultra-rare monogenic disorder with only about two dozen reported patients, many of these do not apply or have no evidence. Each section says so explicitly rather than filling the gap with general text.

The literature since 2017 describes a broader TUBB4B disease spectrum:
- pericentral retinitis pigmentosa (Arg390);
- cone-rod dystrophy (Lys350Thr, Arg262Trp);
- isolated hearing loss with a renal tubulopathy (Gln11Arg);
- primary ciliary dyskinesia, with or without sensorineural disease (Pro259, Pro358, Phe242_Arg251dup).

This spectrum is covered for context. The core LCAEOD (Arg391) phenotype is kept separate from it throughout. Where the template asks for ontology terms (HPO, GO, CL, UBERON, NCIT, NCBI Taxon), IDs taken from curated sources are cited. Other IDs are marked as *suggested* curator proposals.

**Evidence base.** The report rests on 57 evidence files saved in `citations/`: primary papers, reviews and database records (OMIM, MONDO, MedGen, Orphadata, MeSH, HPO, ClinVar, gnomAD, UniProt, HGNC, NCBI Gene, the Human Protein Atlas and ClinicalTrials.gov). Each evidence file has a findings card with verbatim quotes. Every direct quotation in the report was checked by script against the cited evidence file.

**Main findings.**
- **Clinical picture.** The core Arg391 phenotype is congenital or infantile LCA-type rod-cone retinal dystrophy with high hypermetropia, together with sensorineural hearing loss diagnosed between birth and age 8 years. In the HPO curation of Luscan et al. 2017, both features were present in 6/6 patients [HPO:OMIM-617879]. Severity varies. Parental somatic mosaicism (13–29% mutant alleles in blood) occurs, and mosaic carriers can be mildly affected or unaffected [PMID:29198720][PMID:38719929].
- **Mechanism.** The evidence comes from in vitro work, cryo-EM and mouse studies, and points to a dominant-negative or gain-of-function effect rather than haploinsufficiency. Mutant TUBB4B is incorporated into microtubules but dampens microtubule growth, and Arg391 lies at the inter-dimer interface [PMID:29198720][PMID:38662826]. The steps from this lesion to photoreceptor and cochlear cell loss are inferred, not demonstrated.
- **Models.** Tubb4b knockout mice reproduce the deafness, through loss of microtubules in cochlear supporting cells [PMID:39277687]. However, neither knockout mice nor R391H/+ knock-in mice develop retinal degeneration [PMID:38662826]. This is the main limitation of the available models.
- **Treatment.** No disease-specific therapy or clinical trial exists [ClinicalTrials:search-TUBB4B]. Management is supportive and centres on hearing rehabilitation, including cochlear implantation. Evidence for implantation is extrapolated from deafblind and Usher cohorts [PMID:42472967]. Allele-specific silencing or editing, so far tested only for other dominant retinal genes, is the conceivable future route [PMID:33508235].
- **Diagnosis and counselling.** Diagnosis relies on exome or genome sequencing (preferably trio). Deaf-blind children have been misdiagnosed with Usher syndrome until TUBB4B was found [PMID:34021019]. Counselling must allow for de novo occurrence and for parental mosaicism.

## 1. Disease Information

Leber congenital amaurosis with early-onset deafness (LCAEOD) is caused by heterozygous mutation in the **TUBB4B** gene (tubulin beta 4B class IVb; NCBI Gene [GeneID:10383]; 9q34.3). OMIM states that "Leber congenital amaurosis with early-onset deafness (LCAEOD) is caused by heterozygous mutation in the TUBB4B gene (602660) on chromosome 9q34." [OMIM:617879] It is described as "an autosomal dominant syndrome manifesting as early-onset and severe photoreceptor and cochlear cell loss" [OMIM:617879]. The disorder was first delineated by exome sequencing in five individuals from four families: "We identified five individuals from four families with a previously unreported association of LCA and early-onset SHL" [PMID:29198720] (human clinical). It is distinct from TUBB4A disease (hypomyelinating leukodystrophy) and from recessive LCA subtypes.

### Key identifiers

| Resource | Identifier | Note |
|---|---|---|
| OMIM | OMIM:617879 | Disease entry (phenotype); gene entry 602660 [OMIM:617879] |
| MONDO | MONDO:0060650 | Label Leber congenital amaurosis with early-onset deafness; related synonym LCAEOD [MONDO:0060650] |
| MedGen | MedGen:1646810 (CUI C4693498) | Cytogenetic location 9q34.3 [MedGen:1646810] |
| UMLS | UMLS:C4693498 | Cross-reference from MONDO [MONDO:0060650] |
| GARD | GARD:0026002 | Cross-reference from MONDO [MONDO:0060650]; the parent LCA record maps to GARD:634 [ORPHA:65] |
| DOID | DOID:0112240 | Cross-reference in MONDO and in the OMIM clinical synopsis [OMIM:617879] |
| Orphanet | ORPHA:65 | Parent code Leber congenital amaurosis only; no LCAEOD-specific ORPHA code was found [ORPHA:65] |
| ICD-10 | H35.5 | Mapped from ORPHA:65 (parent LCA, not LCAEOD-specific) [ICD-10:H35.5] |
| ICD-11 | 9B70 | Mapped from ORPHA:65 (parent LCA, not LCAEOD-specific) [ICD-11:9B70] |
| MeSH | D057130 | General Leber Congenital Amaurosis; no LCAEOD-specific descriptor [MeSH:D057130] |
| Gene | NCBI Gene 10383 | TUBB4B, tubulin beta 4B class IVb, 9q34.3 [GeneID:10383] |

The OMIM clinical synopsis cross-references "ORPHA: 65; DO: 0112240; MONDO: 0060650;" [OMIM:617879]. The Orphadata record maps ORPHA:65 to OMIM 617879 with the relation "ORPHAcode is broader than the targeted code used to represent it" [ORPHA:65]. ORPHA:65 is also listed with MONDO:0018998 [ORPHA:65]. MONDO:0060650 is in the clingen, gard_rare, nord_rare, otar and rare subsets [MONDO:0060650]. The MeSH scope note for the parent term reads "A rare degenerative inherited eye disease that appears at birth or in the first few months of life that results in a loss of vision." [MeSH:D057130] This describes general LCA, not LCAEOD specifically.

### Synonyms

- Leber congenital amaurosis with early-onset deafness (preferred label) [MONDO:0060650]
- LCAEOD (acronym) [MedGen:1646810]; it is also listed as an alias of the TUBB4B gene record [GeneID:10383]
- LEBER CONGENITAL AMAUROSIS AND EARLY-ONSET DEAFNESS (MedGen name attributed to OMIM 602660) [MedGen:1646810]
- Parent-level synonym: Amaurosis congenita of Leber [ORPHA:65]

### Clinical overview

Reported patients have early-onset retinal degeneration with sensorineural hearing loss. In the first four families all individuals had high hypermetropia, "which is atypical in LCA-type 2" [PMID:29198720]. MedGen records that some patients have an extinguished ERG and moderate to severe hearing loss at birth [MedGen:1646810]. HPO annotates sensorineural hearing impairment (HP:0000407) and high hypermetropia (HP:0008499) at 6/6 each [HPO:OMIM-617879]. Reported variants are all missense (see Section 9). Without genetic testing, LCAEOD can be mistaken for Usher syndrome or other multisystem syndromes [PMID:40256034].

### Nature of the information

Everything in this entry is aggregated from published case reports, cohort and family studies, and database or ontology records (OMIM, Orphadata, MONDO, MedGen, MeSH, HPO, gnomAD, NCBI Gene). No electronic health record or individual-level clinical data were used. The HPO annotations are curated from one published clinical study, Luscan et al. 2017 [HPO:OMIM-617879]. Identifiers for the parent LCA group (ORPHA:65, ICD-10, ICD-11, MeSH) are context and should not be read as LCAEOD-specific codes.
## 2. Etiology

### Causal factors

LCAEOD (MONDO:0060650) is a monogenic disorder caused by heterozygous missense variants in *TUBB4B* (tubulin beta 4B class IVb; HGNC:20771; 9q34.3) [HGNC:20771][MONDO:0060650]. OMIM states "Leber congenital amaurosis with early-onset deafness (LCAEOD) is caused by heterozygous mutation in the TUBB4B gene (602660) on chromosome 9q34." [OMIM:617879] The disease was defined in a human clinical study of four families (five affected individuals), in which exome sequencing found "two heterozygous mutations affecting Arg391 in β-tubulin 4B isotype-encoding (TUBB4B)." [PMID:29198720] The authors concluded that these mutations cause "a previously unreported autosomal-dominant syndrome manifesting as early-onset and severe photoreceptor and cochlear cell loss." [PMID:29198720]

**Mechanistic summary (detail in section 6).** In vitro work in cultured cells showed that the mutant protein is not lost. The mutant TUBB4B "is able to fold, form αβ-heterodimers, and co-assemble into the endogenous MT lattice" [PMID:29198720], but "the dynamics of growing MTs were consistently altered" [PMID:29198720]. A later multi-model study reported that distinct TUBB4B variants "differentially affected microtubule dynamics and cilia formation in a dominant-negative manner" [PMID:38662826]. In silico modelling predicted that codon 390/391 variants decrease the stability of TUBB4B and its complex with α-tubulin [PMID:38719929]. Taken together, the evidence points to a dominant, altered-function (dominant-negative) mechanism rather than haploinsufficiency. Tubb4b knockout mice are deaf but do not develop retinal degeneration, unlike patients [PMID:39277687].

### Genetic risk factors

- **Causal variants.** The recurrent variants are p.Arg391His (c.1172G>A) and p.Arg391Cys (c.1171C>T) [ClinVar:VCV000492938][ClinVar:VCV000492939]. Other residues have since been implicated; section 4 lists them. In the original report both Arg391 changes convert a CpG cytosine to thymine, and "It is likely that the mutation occurred by the spontaneous deamination of the methylated versions of these cytosines" [PMID:29198720]. This gives a mutational reason for recurrence at one codon.
- **Inheritance and origin.** The mutation was de novo in two of the four families in the original report: "Segregation analysis confirmed the de novo status of the mutation in families 3 and 4 and dominant transmission in families 1 and 2." [PMID:29198720] A Chinese 5-year-old had a de novo c.1171C>T (p.Arg391Cys) "absent from her parents, sister" [PMID:40256034].
- **Mosaicism.** Somatic mosaicism has been documented in blood, with mutant fractions of 29% and 13% in two carriers. The mosaic ratio did not track disease expression, because the authors question "the correlation between mosaic ratio and disease expression" [PMID:29198720]. A mosaic Arg391His patient had a milder, sectorial phenotype [PMID:38719929].
- **Conflict on inheritance mode.** OMIM labels LCAEOD autosomal dominant, yet its text also says the transmission pattern in the Luscan families "was consistent with autosomal recessive inheritance" [OMIM:617879]. The primary paper reports heterozygous variants with dominant transmission or de novo origin [PMID:29198720]. The OMIM snippet is a search excerpt, so the reasoning behind that sentence could not be checked here.
- **Modifiers and susceptibility loci.** None were found in the cards. One exome analysis found no suspicious variants in LCA, hearing-loss or Usher genes in a Chinese patient [PMID:40256034]. That argues against a second causal gene in that case but does not identify a modifier. Phenotype varies at the same codon, "suggesting heterogeneity in the clinical phenotype and severity among patients" [PMID:40256034]. The cause of this variation is not known.

### Environmental risk factors, age, sex and family history

No environmental exposure has been linked to LCAEOD in the cards. Onset is congenital or in early childhood: hearing defects were "diagnosed from birth to age 8 years regardless of the mutation" [PMID:29198720]. Milder or later-onset retinal disease is described for non-Arg391 variants, for example Arg390Trp [PMID:40606475] and Arg262Trp [PMID:41057290]. No sex bias is reported in the cards. Family history matters only through transmission: an affected parent can pass the variant on, as in a Hungarian family where the mother and her 12- and 14-year-old children were affected [PMID:35240325]. De novo cases occur without family history [PMID:29198720].

### Protective factors and gene-environment interactions

No protective factor and no gene-environment interaction was found in the cards. None are known.
## 3. Phenotypes

### Evidence base and caveats
All phenotype data are human clinical (small case reports and series) plus one database annotation set. The only structured frequencies are HPO annotations for OMIM:617879, all sourced to the discovery paper [HPO:OMIM-617879][PMID:29198720]. Their denominator is 6, whereas OMIM and the paper describe "4 families in which 5 affected individuals exhibited early-onset retinal degeneration and hearing loss" [OMIM:617879]. The cards do not explain the difference, so the "/6" counts are used as given. The numerator-only entries below are case tallies from individual reports. No cohort-level frequency, severity or quality-of-life data exist beyond these.

### Core LCAEOD (TUBB4B Arg391His / Arg391Cys)
The discovery paper reported "five individuals from four families with a previously unreported association of LCA and early-onset SHL", with two heterozygous substitutions at Arg391 (p.Arg391His, p.Arg391Cys) [PMID:29198720]. Neuro-psychomotor development was normal, and de novo status was confirmed in two families (families 3 and 4) [PMID:29198720].

**Retinal dystrophy / LCA (sign, symptom).** The youngest affected individuals (under 10 years) "presented with retinal disease consistent with the rod-cone dystrophy subtype of LCA or LCA-type 2" [PMID:29198720]. HPO lists Retinal degeneration without a frequency [HPO:OMIM-617879]. A 5-year-old Chinese girl (p.Arg391Cys, de novo) had night blindness and poor vision since birth, with nystagmus, strabismus and astigmatism [PMID:40256034]. Severity varies within the same codon: the authors of that report note "heterogeneity in the clinical phenotype and severity among patients" [PMID:40256034]. A Hungarian family with c.1171C>T (three affected members aged 12 and 14 years and their mother) showed "a quite similar but not identical phenotype of LCAEOD" [PMID:35240325]. An Israeli syndromic-IRD cohort (171 patients) contained one individual diagnosed with a "mild form of Leber congenital amaurosis with early-onset deafness (LCAEOD)" after an original Usher diagnosis [PMID:40725402].

**Reduced visual acuity (sign).** HPO frequency 6/6 [HPO:OMIM-617879]. The Chinese child had best-corrected logMAR acuity of 0.7 (right) and 0.8 (left) [PMID:40256034].

**High hypermetropia (sign).** HPO 6/6 [HPO:OMIM-617879]. "All individuals had high hypermetropia, which is atypical in LCA-type 2." [PMID:29198720] The Chinese child had +7.25 DS and +8.00 DS [PMID:40256034]. Of 11 earlier patients, all had hypermetropia [PMID:40256034].

**Nystagmus (sign).** HPO 2/6 [HPO:OMIM-617879]. A later tally says 6 of the 11 previously reported patients had nystagmus [PMID:40256034]. The two counts are not the same (different denominators and sources), and neither gives age of onset.

**Photophobia (symptom).** HPO 2/6 [HPO:OMIM-617879]. No other card reports it.

**ERG (laboratory).** The child's full-field ERG showed "no response was detected", pattern ERG had moderately reduced P50 and N95, and VEP had delayed P100 [PMID:40256034]. Contrary finding: a 61-year-old family 1 grandmother had retinal degeneration on fundus and OCT but "her photopic and scotopic electroretinograms (ERGs) were normal" [PMID:29198720]. An undetectable ERG is therefore typical of LCA [PMID:28689169] but not universal in this disease.

**Fundus / OCT (imaging).** HPO: retinal pigment epithelial mottling 2/6 and peripapillary atrophy 1/6 [HPO:OMIM-617879]. The Chinese child had depigmentation, a pale optic disc and narrowed vessels. OCT showed an abnormal fovea, absent ellipsoid zone and an epiretinal membrane [PMID:40256034]. The ellipsoid zone was absent in all prior patients except one (F1-II2) [PMID:40256034]. In a German series, Arg391 carriers had "peripheral round yellowish lesions with pigmented spots" [PMID:38719929].

**Sensorineural hearing loss (symptom/sign).** HPO frequency 6/6, with onset annotated HP:0003621 (juvenile onset) [HPO:OMIM-617879]. "Hearing defects were diagnosed from birth to age 8 years regardless of the mutation" [PMID:29198720]. Severity ranged from mild or moderate in the two German Arg391 patients [PMID:38719929] to moderate bilateral loss at 2000-8000 Hz (46 and 45 dB) in the Chinese child, noticed at age 5 and aided from age 6 [PMID:40256034]. Contrary: the family 1 grandmother's hearing loss began in her 30s [PMID:29198720].

**Mosaic carriers.** F2:I2 (57 years, 13% mutant alleles) had no auditory or retinal findings [PMID:29198720]. One Arg391His patient had a milder sectorial bone-spicule pattern attributed to confirmed mosaicism [PMID:38719929].

**Non-sensory features.** None are reported for Arg391 beyond normal neurodevelopment [PMID:29198720]. Strabismus and astigmatism were reported in one child [PMID:40256034].

### Summary table (core LCAEOD)
| Phenotype | Type | Onset | Frequency | Suggested HPO |
|---|---|---|---|---|
| Leber congenital amaurosis / retinal degeneration | sign/symptom | congenital to childhood (HPO: congenital 3/6, childhood 3/6) | degeneration: not given; LCA-type in the youngest (<10 y) | HP:0000550 (suggested); HP:0000546 [HPO:OMIM-617879] |
| Reduced visual acuity | sign | not given | 6/6 | HP:0007663 [HPO:OMIM-617879] |
| High hypermetropia | sign | not given | 6/6 | HP:0008499 [HPO:OMIM-617879] |
| Nystagmus | sign | not given | 2/6 (HPO); 6/11 (literature tally) | HP:0000639 [HPO:OMIM-617879] |
| Photophobia | symptom | not given | 2/6 | HP:0000613 [HPO:OMIM-617879] |
| RPE mottling | imaging | not given | 2/6 | HP:0007814 [HPO:OMIM-617879] |
| Peripapillary atrophy | imaging | not given | 1/6 | HP:0500087 [HPO:OMIM-617879] |
| Abnormal / extinguished ERG | laboratory | not given | no count; normal in one older carrier | HP:0000512 (suggested) |
| Sensorineural hearing impairment | symptom/sign | birth to 8 y | 6/6 | HP:0000407 [HPO:OMIM-617879] |
| Autosomal dominant inheritance | inheritance | n/a | not given | HP:0000006 [HPO:OMIM-617879] |

### Broader TUBB4B spectrum (non-Arg391)
**Arg390 (Arg390Gln, Arg390Trp).** Three German patients had "well demarcated pericentral retinitis pigmentosa", with SNHL "ranging from mild to severe" in all [PMID:38719929]. A multigenerational Canadian family (p.Arg390Trp) had late-onset autosomal dominant RP with progressive bilateral SNHL "in the second to third decades of life with no vestibular involvement", described as deaf-blindness, and phenotypes included typical RP and milder pericentral RP [PMID:40606475]. The authors of the German series suggest, from modelling, that Arg391 changes cause a more severe retinal phenotype than Arg390 (a hypothesis, not clinical proof) [PMID:38719929].

**Tyr310His.** One patient had "congenital profound hearing loss and reduced responses in ERG" [PMID:38719929].

**Lys350Thr.** An Italian family had "a progressive cone-rod dystrophy" with early-onset SNHL, showing TUBB4B variants "can cause cone-dominated retinal phenotypes" [PMID:39876836].

**Arg262Trp.** Seven individuals from three families had cone-rod dystrophy and SNHL, with "a later age of onset compared to the Leber congenital amaurosis caused by variants in the canonical hotspot" [PMID:41057290].

**Pericentral degeneration.** A 4-year-old boy (+7D, SNHL since age 1, acuity 20/50 and 20/60) had optic disc drusen, low-grade foveal hypoplasia and retina-wide photoreceptor degeneration "most severe in the pericentral retinal". A 43-year-old woman with subtle field loss and normal acuity "reported no hearing loss" [PMID:41592247]. Retinal degeneration without hearing loss therefore occurs. The variants in these two patients are not stated on the cards.

**Gln11Arg.** A de novo p.Gln11Arg proband (16 years) had "hearing loss and hyperopia without retinal abnormalities", plus renal tubular Fanconi syndrome and hypophosphatemic rickets of unknown genetic cause [PMID:37448631]. The PCD paper cites the same variant as having SNHL but not LCA [PMID:38662826].

**Pro358 / PCD spectrum.** In a 12-patient PCD cohort, "the four patients with the p.P358S substitution also presented with Leber congenital amaurosis (LCA) associated with sensorineural hearing loss (SNHL)"; two of these also had renal, congenital heart or skeletal growth defects [PMID:38662826]. The paper describes three presentations: PCD-only, SND-only and syndromic PCD+SND [PMID:38662826]. In the PCD-only group (p.P259L, p.P259S, p.F242_R251dup), 8/12 patients had PCD only, and hydrocephaly occurred in 6/12 [PMID:38662826].

**Diagnostic confusion.** Three children with early hearing loss and deaf-blindness were first suspected to have Usher syndrome. TUBB4B variants were found in two; retinal changes by age 2 years were "unusual for USH" [PMID:34021019]. LCAEOD "would often" be mistaken for Usher syndrome without genetic testing [PMID:40256034].

### Not available
Quality-of-life impact, standardised severity scales, and progression rates per phenotype were not found in the cards. Visual-field data exist only for the single 43-year-old woman (constricted kinetic fields) [PMID:41592247].
## 4. Genetic/Molecular Information

### Causal gene and identifiers (database evidence)

| Item | Value | Source |
|---|---|---|
| Symbol / name | *TUBB4B*, tubulin beta 4B class IVb (previous symbol TUBB2C) | [HGNC:20771][GeneID:10383] |
| HGNC | HGNC:20771 (Approved) | [HGNC:20771] |
| NCBI Gene | 10383 | [GeneID:10383] |
| Ensembl | ENSG00000188229 (transcript ENST00000340384.5) | [Ensembl:ENSG00000188229] |
| UniProt | P68371 (TBB4B_HUMAN, Swiss-Prot reviewed, 445 aa) | [UniProt:P68371] |
| OMIM gene / phenotype | 602660 / 617879 | [OMIM:602660][OMIM:617879] |
| RefSeq | NM_006088.6; protein NP_006079.1 | [UniProt:P68371] |
| Location | 9q34.3 | [HGNC:20771][GeneID:10383] |

NCBI Gene lists LCAEOD among the gene's aliases [GeneID:10383]. UniProt lists OMIM 617879 as the gene's phenotype entry [UniProt:P68371].

### Pathogenic variants

All variants below are heterozygous missense changes except one in-frame duplication. The table separates the neurosensory (LCAEOD/retinal-plus-hearing) variants from the primary ciliary dyskinesia (PCD) variants. *Not on cards* means the cards did not report that item. It does not mean the item is absent. Variants without a ClinVar accession on the cards have no classification stated here.

**A. Sensorineural / LCAEOD-spectrum variants**

| Protein change | cDNA (NM_006088.6) | Phenotype | Origin / inheritance | ClinVar | gnomAD / population | Evidence |
|---|---|---|---|---|---|---|
| p.Arg391His | c.1172G>A | LCA/early-onset retinal dystrophy with SNHL | De novo in two families; dominant transmission in two; one mosaic carrier [PMID:29198720][PMID:38719929] | Pathogenic/Likely pathogenic, VCV000492938, SCV000692453 [ClinVar:VCV000492938] | No gnomAD record at codon 391 [gnomAD:TUBB4B]; found in 3 of >10,000 in the authors' DejaVu database [PMID:29198720] | Human clinical [PMID:29198720] |
| p.Arg391Cys | c.1171C>T | LCAEOD; also three affected members of one Hungarian family; de novo Chinese case | De novo [PMID:40256034]; familial [PMID:35240325] | Pathogenic/Likely pathogenic, VCV000492939 [ClinVar:VCV000492939] | No gnomAD record at codon 391 [gnomAD:TUBB4B]; absent from gnomAD controls [PMID:40256034] | Human clinical [PMID:35240325][PMID:40256034] |
| p.Arg390Gln / p.Arg390Trp | Arg390Trp: c.1168C>T [PMID:40606475]; Arg390Gln not on cards | Pericentral retinitis pigmentosa with mild-to-severe SNHL [PMID:38719929]; late-onset typical RP with progressive SNHL (Arg390Trp) [PMID:40606475] | Arg390Trp found only in affected members of a multigenerational family [PMID:40606475] | Not on cards | gnomAD lists p.Arg390Trp with 2 exome alleles of 1,461,200 [gnomAD:TUBB4B] | Human clinical [PMID:38719929][PMID:40606475] |
| p.Tyr310His | not on cards | Congenital profound hearing loss, reduced ERG responses [PMID:38719929] | Not on cards | Not on cards | Not on cards | Human clinical [PMID:38719929] |
| p.Lys350Thr | c.1049A>C | Progressive cone-rod dystrophy with early-onset SNHL [PMID:39876836] | Segregates in an Italian family [PMID:39876836] | Not on cards | Absent from population databases and an internal database of over 7524 exomes [PMID:39876836] | Human clinical + structural modelling [PMID:39876836] |
| p.Arg262Trp | c.784C>T | Cone-rod dystrophy with SNHL; 7 individuals in 3 unrelated families [PMID:41057290] | Not on cards | Not on cards | Not on cards | Human clinical [PMID:41057290] |
| p.Gln11Arg | c.32A>G (exon 1) | Hearing loss and hyperopia without retinal abnormalities; also renal Fanconi syndrome and hypophosphatemic rickets of unknown genetic etiology [PMID:37448631] | De novo [PMID:37448631] | Not on cards | Not on cards | Single human case report + modelling [PMID:37448631] |

The Chinese case was classified pathogenic under ACMG with criteria "PS2, PS3, PS4, PM2, PP2, PP3, PP4" [PMID:40256034]. Another report lists c.1168C>T in a 43-year-old woman with no hearing loss [PMID:41592247]. That c.1168C>T is the Arg390Trp change [PMID:40606475]. This is a counter-example to the claim that hearing loss is universal for codon 390 variants, although [PMID:38719929] reported SNHL in all codon 390/391 patients.

**B. PCD-associated variants (kept separate)**

| Protein change | Phenotype | Evidence |
|---|---|---|
| p.Pro259Leu (5 patients; one de novo) | PCD only | Human cohort + knock-in mouse [PMID:38662826] |
| p.Pro259Ser (1 patient) | PCD only | Human cohort + knock-in mouse [PMID:38662826] |
| p.Phe242_Arg251dup (1 patient, in-frame) | PCD only | Human cohort [PMID:38662826] |
| p.Pro358Ser (4 patients) | PCD plus LCA with SNHL; two of four also had renal, congenital heart or skeletal growth defects | Human cohort [PMID:38662826] |

The PCD-only group was 8 of 12 patients, with hydrocephaly in 6 of 12 [PMID:38662826]. The cards give no c. nomenclature, ClinVar accessions or gnomAD data for these variants.

### Variant classes

Every disease variant above is a missense change, apart from the in-frame duplication p.Phe242_Arg251dup. No loss-of-function (truncating) disease variant is reported on the cards. This is consistent with gnomAD constraint (below) and with a non-null mechanism. Variants cluster at Arg390/Arg391 ("the Arg390 codon is a mutation hotspot" [PMID:40606475]). Arg391 "has been identified in all cases of LCAEOD related to TUBB4B mutations" in one series, "suggesting it may be a potential hotspot" [PMID:40256034]. Later reports show that the spectrum extends beyond it [PMID:41057290][PMID:39876836].

### Population constraint (gnomAD v4, computational/database)

TUBB4B is highly constrained. The missense z-score is 7.47 and observed/expected missense is 0.29 [gnomAD:TUBB4B]. pLI is 0.9996, with 7 loss-of-function variants observed against 34.25 expected (o/e 0.204, upper bound 0.384, i.e. the LOEUF value) [gnomAD:TUBB4B]. The v4 list contained 258 missense and 31 LoF-type variants [gnomAD:TUBB4B].

### Germline versus somatic

The disease variants are germline, either inherited or de novo [PMID:29198720]. Mosaic carriers exist. In the original report the blood mutant-read fractions were 29% and 13% in two carriers, and the individual with 13% mutant alleles had no auditory symptoms and no retinal involvement on ERG, OCT or funduscopy [PMID:29198720]. One Arg391His patient with genetically confirmed mosaicism had a milder phenotype with a sectorial pattern of bone spicules [PMID:38719929]. The two lines of evidence do not give a simple rule. Blood mosaic ratio did not predict expression in the first report [PMID:29198720].

### Functional consequences

**Evidence favours a dominant, non-null mechanism.** In vitro, Arg391 mutants fold, form αβ-heterodimers and enter the lattice, but "the dynamics of growing MTs were consistently altered" [PMID:29198720], and cells expressing them showed "diminished MT growth rates" [PMID:29198720]. Mutant and wild-type protein levels were similar in co-transfected COS7 cells [PMID:29198720]. Structural work reported R391H/C as "moderately destabilizing to the protein but predicted to more strongly impact longitudinal interactions" [PMID:38662826]. Homology modelling predicted a twofold larger fall in heterodimer affinity for Arg391 than for Arg390, offered as a hypothesis for the more severe retinal phenotype with Arg391 [PMID:38719929]. Distinct variants "disrupted distinct tubulin interfaces, thereby enabling stratification of patients into three classes of ciliopathic diseases" and acted "in a dominant-negative manner" [PMID:38662826].

**Knockout and knock-in models differ from the human disease.** Tubb4b knockout mice "are profoundly deaf", with disorganised, less dense pillar-cell microtubules, yet "Tubb4b deletion does not affect photoreceptor function or cause retinal degeneration" [PMID:39277687]. Tubb4b R391H/+ mice "did not develop any retinal degeneration" but showed a 20% reduction in airway cilia length, and "SND TUBB4B mutations in mice do not recapitulate the phenotypes of human SND patients" [PMID:38662826]. Zebrafish tubb4b knockdown caused cone and rod abnormalities and hydrocephalus with early larval lethality [PMID:40606475]. Zebrafish R391 transgene expression gave only a small decrease in hair cell number and no effect on audition [PMID:39515407]. Compensation by other isotypes is proposed: β6-tubulin rises in knockout mouse retina [PMID:39277687].

**Interpretive conflict.** Luscan et al. described "a syndromic LCA unrelated to ciliary dysfunction" [PMID:29198720]. Dodd et al. grouped LCAEOD-type disease as one of three ciliopathic classes [PMID:38662826]. The cards do not resolve this.

### Genotype-phenotype correlation

- Arg391 gives early-onset severe rod-cone/LCA-type disease with hypermetropia and SNHL [PMID:29198720].
- Arg390 gives well-demarcated pericentral RP [PMID:38719929], with a late-onset form in one family [PMID:40606475].
- Tyr310His, Lys350Thr and Arg262Trp give congenital profound hearing loss, cone-rod dystrophy with early SNHL, and cone-rod dystrophy with generally later onset than hotspot LCA, respectively [PMID:38719929][PMID:39876836][PMID:41057290].
- Gln11Arg gives hearing loss and hyperopia without retinal disease [PMID:37448631].
- PCD variants (Pro259, Phe242_Arg251dup) give PCD without retinal disease. Pro358Ser overlaps both syndromes [PMID:38662826].
- Phenotype still varies at one codon and within a family [PMID:35240325][PMID:40256034].

### Modifiers, epigenetics, chromosomal abnormalities

No modifier genes, epigenetic mechanisms (beyond CpG methylation as the basis of the recurrent transition [PMID:29198720]) or chromosomal abnormalities are reported on the cards.
## 5. Environmental Information

### Environmental, lifestyle and infectious factors

None is known or applicable. The cards contain no study linking an environmental exposure, lifestyle factor or infectious agent to LCAEOD [OMIM:617879]. No epidemiological or exposure data were found, so none is reported.

The genetic basis explains this. OMIM attributes LCAEOD to "heterozygous mutation in the TUBB4B gene" [OMIM:617879]. In the original human clinical series the variant was de novo in two of four families [PMID:29198720]. A de novo Arg391Cys variant was confirmed as absent from both parents in a Chinese patient [PMID:40256034]. The recurrent Arg391 changes are CpG cytosine-to-thymine transitions, and the authors judged they probably arose by "spontaneous deamination of the methylated versions of these cytosines" [PMID:29198720]. That is an intrinsic mutational mechanism, not an external exposure. The disease therefore results from the variant itself.

Phenotype differences between carriers of the same variant, including mosaic carriers, are described but their cause is unknown [PMID:40256034][PMID:29198720]. The cards do not attribute them to environmental factors, and no exposure-related prevention has been described.
## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain (initiating lesion to phenotype)

1. **Heterozygous TUBB4B Arg391 missense variant** (c.1172G>A p.Arg391His or c.1171C>T p.Arg391Cys; both change a CpG cytosine to thymine, and the authors write "It is likely that the mutation occurred by the spontaneous deamination of the methylated versions of these cytosines") arises, usually de novo, and leads to a single-residue change in β-tubulin 4B. Segregation analysis confirmed de novo status in families 3 and 4, with dominant transmission in families 1 and 2 (human clinical) [PMID:29198720]. Mosaic carriers also occur [PMID:37448631][PMID:38719929].
2. The substituted Arg391 sits in the H11 helix at the longitudinal inter-dimer interface. This results in loss of a contact that "contributes to a binding pocket that interacts with α-tubulin contained in the longitudinally adjacent αβ-heterodimer" (structural inspection of an atomic model, not a measurement of the patient protein) [PMID:29198720]. Cryo-EM of human airway doublet microtubules places R391/R392 in an interaction with the α-tubulin C-terminal tail that stabilises the filament [PMID:38662826].
3. The interface change leads to reduced heterodimer affinity and complex stability (computational free-energy prediction; Arg391 changes showed about twofold larger reduction than Arg390) [PMID:38719929]. **Inferred**, not measured in patient tissue.
4. Despite this, the mutant protein "is able to fold, form αβ-heterodimers, and co-assemble into the endogenous MT lattice" [PMID:29198720]. Co-assembly of mutant with wild-type tubulin results in dampened growth of microtubules: "the dynamics of growing MTs were consistently altered" (in vitro, overexpression in cultured cells and patient fibroblasts) [PMID:29198720].
5. Mutant tubulin in a mixed polymer leads to a dominant effect, not haploinsufficiency (mouse and cell data; protein level unchanged in knock-in mice) [PMID:38662826]. The mechanism is non-loss-of-function (dominant-negative or gain-of-function), not distinguished.
6. **Branch A, retina (inferred).** Altered microtubule dynamics in photoreceptors is proposed to lead to early photoreceptor loss and rod-cone-type LCA with pericentral predilection [PMID:29198720][PMID:41592247]. No step between the molecular lesion and photoreceptor death has been demonstrated; mouse models do not develop retinal degeneration [PMID:38662826][PMID:39277687].
7. **Branch B, cochlea (inferred).** Altered microtubules in cochlear supporting cells and/or sensory cells are proposed to lead to cochlear cell loss and early-onset sensorineural hearing loss (SHL) [PMID:29198720]. Null mice show supporting-cell microtubule loss and deafness, but with a middle-ear contribution [PMID:39277687].
8. **Branch C, motile cilia (PCD-spectrum variants).** PCD-only variants such as P259L/S "failed to colocalize strongly to microtubules" and perturb centriole and cilium biogenesis, which is inferred to result in primary ciliary dyskinesia (PCD) [PMID:38662826]. R391H/C variants have been reported as "SND-only" [PMID:38662826].
9. **Clinical output:** high hypermetropia, rod-cone dystrophy-type LCA in the youngest patients, and hearing defects "diagnosed from birth to age 8 years" with normal neuro-psychomotor development [PMID:29198720].

### 6.2 Molecular pathways and protein dysfunction

There is no classical signalling cascade. The pathway is the microtubule cytoskeleton and axoneme assembly. TUBB4B is a 445-residue protein (UniProt P68371, reviewed) [UniProt:P68371] with 12 α-helices and 10 β-strands; the GTPase domain spans residues 1-260 (homology model) [PMID:38719929].

**Arg391 mechanism.** Missense variants at Arg391 disrupt "a key hydrophobic interaction between the longitudinally adjacent T7 loop and H8 helix of ⍺-tubulin, thereby altering microtubule stability" (as summarised in a case report) [PMID:37448631]. Cryo-EM supports "an interaction between the α-tubulin C-terminal tail that links adjacent dimers to two conserved arginine residues (R391, R392) on β-tubulin to stabilize the microtubule filament" [PMID:38662826]. Pathogenic missense variants at the equivalent position in other β-tubulin isotypes are "mostly neurodegenerative" in association [PMID:38662826].

**Dominant-negative vs null.** The authors state that "Distinct TUBB4B variants differentially affected microtubule dynamics and cilia formation in a dominant-negative manner" and that "haploinsufficiency is not the disease mechanism" [PMID:38662826]. Tubb4b R391H/+ mice show "a significant (20%) reduction in airway cilia length" with identical TUBB4B protein levels versus controls, "indicating a dominant effect" [PMID:38662826]. Heterozygous R391C/+ mice are male-infertile and, unlike the null, retain spermatocytes, "suggesting defects at later stages and a dominant negative effect" [PMID:39244620]. In RPE-1 cells R391H/C had minimal effect on microtubule localisation, unlike P259L/S [PMID:38662826]. Patient-allele data therefore point to a poisoning effect on microtubule dynamics, not to simple loss.

**Variant position.** Arg391 changes were predicted to cause a larger loss of heterodimer affinity than Arg390 changes and were associated with the more severe retinal phenotype; Arg390 variants gave well-demarcated pericentral retinitis pigmentosa (human cohort plus computational) [PMID:38719929]. One R391H patient with 24% mosaicism in leukocytes had a milder sectorial phenotype [PMID:38719929]. Luscan et al. also found that a carrier with 13% mutant blood alleles was unaffected, and the authors questioned "the correlation between mosaic ratio and disease expression" [PMID:29198720].

**Contrary or unresolved.** (a) Luscan et al. described the LCA as "a syndromic LCA unrelated to ciliary dysfunction" [PMID:29198720], whereas Dodd et al. classify the R391 phenotype as "a solely sensory ciliopathy (SND-only)" [PMID:38662826]. (b) Tubb4b null mice do not copy the retinal phenotype, and "SND TUBB4B mutations in mice do not recapitulate the phenotypes of human SND patients" [PMID:38662826]. (c) A Gln11Arg variant outside the Arg391 hotspot is predicted to inhibit GTPase activity and was linked to increased tubulin acetylation in fibroblasts, but the authors "did not perform experiments to verify whether our patient's microtubular network is indeed malformed" [PMID:37448631]. This differs from the dampened-growth mechanism of Arg391.

### 6.3 Cellular processes and tissue damage

**Ciliogenesis and centriole/axoneme.** TUBB4B is the "predominant β-tubulin isotype in motile cilia axonemes" and enriched at centrioles and axonemes [PMID:38662826]. Tubb4b-/- centrioles "failed to amplify and exhibited partially formed microtubule triplets" [PMID:38662826]. Knockout deletion produced "striking structural defects within the axonemes of multi-cilia, without affecting primary cilia" and severely truncated respiratory cilia [PMID:38031972]. Tubb4b is asymmetric within respiratory and oviductal multi-cilia but uniform in ependymal cilia [PMID:38031972]. Tubb4a deletion did not disrupt cilia [PMID:38031972]. Cilia types differ about ten-fold in axonemal TUBB4B content, so they are "differentially sensitive to TUBB4B loss" [PMID:38662826]. These are mouse, cell and human-cryo-EM data.

**Ependyma.** TUBB4B had the highest expression among tubulin isotypes in mouse ependymal cilia, and its expression is "specifically regulated by the ciliogenesis factor FOXJ1" (luciferase reporter). TUBB4B deficiency disrupted planar polarity and CSF flow, "resulting in hydrocephalus" [PMID:41459724]. Sewell et al. found ependymal cells "not structurally affected" yet hydrocephalus occurred [PMID:38031972]. Hydrocephalus is a mouse and zebrafish-knockdown finding, not a described feature of LCAEOD.

**Cochlea.** In Tubb4b-/- mice, loss of TUBB4B "lead to disorganized and reduced densities of microtubules in pillar cells"; hair cells, kinocilia and stereocilia were unaffected; otitis media arose from defective middle-ear motile cilia [PMID:39277687]. Total cochlear β-tubulin fell to "less than half" of wild type but this was not significant (P = 0.058) [PMID:39277687]. Deiters' cell β-tubulin transcripts are "equally distributed among Tubb2a, Tubb2b and Tubb4b" in reanalysed mouse scRNA-seq, suggesting possible isotype redundancy (inferred) [PMID:39277687].

**Retina.** Tubb4b loss in mice does not affect photoreceptors; β6-tubulin rises, "suggesting a functional compensation mechanism" [PMID:39277687]. In mouse tissue RT-qPCR, retina expresses "a significantly higher level of tubb4b mRNA", while "the low relative expression of tubb4b in the cochlea questions the existence of a universal correlation between tissue-specific expression and phenotypic disease" [PMID:29198720]. Zebrafish tubb4b knockdown caused "cone and rod photoreceptor abnormalities in the retina and hydrocephalus" with early larval lethality, and the authors call zebrafish "a better model system for studying vision loss than the mouse model" [PMID:40606475]. Zebrafish hair-cell expression of R391 variants did not impair localisation or audition [PMID:39515407]. Retinal imaging in two patients showed "a predilection of disease to the pericentral retina with relative central sparing" [PMID:41592247].

### 6.4 Biochemical, metabolic, immune, epigenetic and omics findings

- **Biochemical:** reduced microtubule growth rate; reduced heterodimer affinity (predicted). Fibroblast tubulin acetylation was seen with Gln11Arg only [PMID:37448631].
- **Metabolic changes:** none known. **Immune involvement:** none known (otitis media in null mice is attributed to ciliary defects [PMID:39277687]). **Epigenetic changes:** none found; the CpG deamination origin is a mutational mechanism, not a regulatory change [PMID:29198720].
- **Transcriptomics (in vitro, mouse spermatogonia line):** after CRISPR Tubb4b deletion, "675 genes were expressed differently"; Cdkn1a (P21) was up-regulated; CyclinD1, Skp2 and growth-factor mRNAs were reduced; cells stagnated in G1/0 [PMID:35741845]. This is not retina or cochlea data.
- **Protein interactions:** CFAP251 interacts with TUBB4B and its disruption "led to the downregulation of TUBB4B" in a male-infertility cohort plus Cfap251 knockout mice [PMID:41943837].
- **Structural profiling:** cryo-EM reprocessing of human airway doublet microtubules at 2.8 Å [PMID:38662826].
- **Single-cell:** only mouse cochlear scRNA-seq reanalysis [PMID:39277687] and chick embryo atlases showing TUBB4B as cell-type-restricted [PMID:42275208][PMID:41847015]. The Human Protein Atlas lists "Low tissue specificity" and "Detected in all" cell types, with primary cilium, basal body and flagellar centriole localisation [HPA:TUBB4B]. No patient single-cell data were found.
- **Functional screens:** none found.

### 6.5 Upstream vs downstream, suggested terms

Upstream: the Arg391 change and altered tubulin-tubulin contacts. Midstream: altered microtubule dynamics and, for PCD variants, defective centriole/axoneme assembly. Downstream: photoreceptor and cochlear cell loss. The cell-type link between the molecular defect and death remains the key unproven step.

Suggested GO biological processes (suggested): microtubule cytoskeleton organization GO:0000226; cilium assembly GO:0060271; axoneme assembly GO:0035082; centriole assembly GO:0098534; sensory perception of sound GO:0007605; visual perception GO:0007601.
Suggested CL terms (suggested): photoreceptor cell CL:0000210; hair cell CL:0000202; multi-ciliated epithelial cell CL:0005012; ependymal cell CL:0000065.
## 7. Anatomical Structures Affected

### 7.1 Organ and body-system level

**Primary organs: eye and inner ear.** LCAEOD affects the retina and the auditory system. Luscan et al. describe "early-onset and severe photoreceptor and cochlear cell loss" in five patients from four families (human clinical) [PMID:29198720]. The youngest patients had rod-cone dystrophy-type LCA with high hypermetropia, and hearing defects were diagnosed "from birth to age 8 years" [PMID:29198720]. Suggested UBERON terms (suggested): eye UBERON:0000970; retina UBERON:0000966; inner ear UBERON:0001846; cochlea UBERON:0001844.

**Retinal topography.** In a two-patient case series, retinal disease showed "a predilection of disease to the pericentral retina with relative central sparing" [PMID:41592247]. The 4-year-old boy had optic disc drusen, low-grade foveal hypoplasia and retina-wide photoreceptor degeneration; the 43-year-old woman had a retina-wide degeneration with a severe pericentral component around a preserved central island [PMID:41592247]. Arg390 variants gave a well-demarcated pericentral retinitis pigmentosa phenotype [PMID:38719929]. A late-onset Arg390Trp family had progressive SNHL "with no vestibular involvement" [PMID:40606475].

**Broader spectrum (not the core LCAEOD phenotype).** Dodd et al. describe three presentations of dominant TUBB4B variants: PCD-only, SND-only and PCD+SND, so the airway (motile cilia) is involved for non-R391 variants [PMID:38662826]. Laterality defects were rare (1/12 patients with dextrocardia) [PMID:38662826]. A Gln11Arg patient reported kidney involvement as Fanconi syndrome with rickets, plus early hearing loss and hyperopia, but this is a single case outside the Arg391 spectrum [PMID:37448631]. Mouse-only findings: middle-ear otitis media from defective motile cilia [PMID:39277687], hydrocephalus from ependymal defects [PMID:41459724], and male infertility [PMID:39244620]. These have not been established as features of human LCAEOD. Suggested UBERON terms (suggested): middle ear UBERON:0001756; trachea UBERON:0003126; testis UBERON:0000473; oviduct UBERON:0000993.

**Lateralization.** Hearing loss in the Arg390Trp family was "bilateral" [PMID:40606475]. The cards give no explicit statement on retinal laterality or asymmetry for Arg391 patients; the phenotype is treated as bilateral by presentation but this is not directly documented here.

### 7.2 Tissue and cell level

| Cell type | Suggested CL term | Evidence |
|---|---|---|
| Photoreceptor (rod, cone) | photoreceptor cell CL:0000210; rod CL:0000604; cone CL:0000573 (suggested) | Loss of photoreceptors in patients [PMID:29198720]. In non-human primate retina TUBB4 is "specifically expressed in photoreceptors" [PMID:39277687]. Zebrafish knockdown shows cone and rod abnormalities [PMID:40606475]. |
| Cochlear pillar and Deiters' cells (supporting cells) | supporting cell CL:0000630 (suggested; no specific pillar or Deiters' ID is suggested here) | TUBB4B-positive microtubules "span the entire cochlear sensory epithelium, from the basilar membrane to the reticular lamina" (mouse) [PMID:39277687]. Null mice have decreased microtubule number in inner and outer pillar cells [PMID:39277687]. |
| Cochlear hair cells | hair cell CL:0000202 (suggested) | TUBB4B localises to primary cilia of hair and supporting cells (mouse) [PMID:39277687]. Hair cells did not degenerate in null mice [PMID:39277687]. |
| Multiciliated epithelial cells (airway, oviduct, middle ear) | multi-ciliated epithelial cell CL:0005012 (suggested) | Tubb4b localises specifically to cilia of multi-ciliated cells; deletion truncates cilia [PMID:38031972]. |
| Ependymal cells | ependymal cell CL:0000065 (suggested) | Highest-expressed tubulin isotype in cilia; FOXJ1-regulated [PMID:41459724]. |
| Spermatogonia | spermatogonium CL:0000020 (suggested) | Differentiating spermatogonia need β4B-tubulin (mouse) [PMID:39244620]. |

An expression paradox applies. Mouse retina expressed "a significantly higher level of tubb4b mRNA", but cochlear expression was low [PMID:29198720]. Human Protein Atlas lists TUBB4B as "Low tissue specificity" and "Detected in all" cell types, without retina or cochlea values in the returned fields [HPA:TUBB4B].

### 7.3 Subcellular level

TUBB4B is a component of microtubules. In mouse embryonic fibroblasts "low levels of TUBB4B were specifically enriched in centrioles and cilia axonemes", and in multiciliated oviduct cells it localises to centrioles [PMID:38662826]. The Human Protein Atlas records primary cilium, basal body and flagellar centriole localisation [HPA:TUBB4B]. Primary cilia of cochlear hair and supporting cells carry TUBB4B [PMID:39277687]. No card documents TUBB4B in the photoreceptor connecting cilium; this is an inference only.

Suggested GO cellular component terms (suggested): microtubule GO:0005874; axoneme GO:0005930; centriole GO:0005814; ciliary basal body GO:0036064; cilium GO:0005929; photoreceptor connecting cilium GO:0032391.
## 8. Temporal Development

### Onset and pattern
Visual loss in the core Arg391 disease is congenital or infantile. HPO annotates congenital onset (HP:0003577) at 3/6 and childhood onset (HP:0011463) at 3/6 [HPO:OMIM-617879]. The Chinese Arg391Cys child had night blindness and poor vision "after birth" per her parents [PMID:40256034]. The youngest patients (under 10 years) had LCA/rod-cone dystrophy-type disease [PMID:29198720]. In the Usher-misdiagnosed children, retinal changes were noted "by age 2 yr" [PMID:34021019]. A 4-year-old boy with TUBB4B-associated degeneration already had retina-wide photoreceptor degeneration and SNHL since age one [PMID:41592247].

Hearing loss onset ranges from birth to childhood: "Hearing defects were diagnosed from birth to age 8 years regardless of the mutation" [PMID:29198720]. HPO annotates SNHL with onset HP:0003621 (juvenile) [HPO:OMIM-617879]. In one child hearing impairment was noticed at age 5, with hearing aids from age 6 [PMID:40256034]. A Tyr310His patient had congenital profound loss [PMID:38719929].

Contrary and variant-dependent timing: the family 1 grandmother (61 years) had hearing loss from her 30s [PMID:29198720]. Arg390Trp carriers in a Canadian family had late-onset RP with SNHL in the second to third decades [PMID:40606475]. Arg262Trp cone-rod dystrophy has later onset than hotspot LCA [PMID:41057290]. Onset is therefore not uniformly congenital across the TUBB4B spectrum.

### Progression, stages and rate
Staged natural-history data are not available. Longitudinal data are limited to descriptions: the Lys350Thr family had a "progressive cone-rod dystrophy" [PMID:39876836], and the Canadian family had "progressive, bilateral sensorineural hearing loss" [PMID:40606475]. The 2017 authors describe "early-onset and severe photoreceptor and cochlear cell loss" [PMID:29198720]. Whether LCAEOD hearing loss progresses over time in Arg391 carriers is not stated on the cards, and no progression rate (dB per year, visual field or OCT change) was found. Imaging suggests pericentral predilection with relative central sparing [PMID:41592247], which may imply a spatial pattern of progression, but this was derived from two patients and no serial data.

### Course and duration
The pattern is a lifelong, non-remitting degeneration; no remission or spontaneous recovery is reported in any card. No source reports a stationary-versus-progressive classification for Arg391 specifically. The ERG variability noted above (normal photopic and scotopic ERGs in a 61-year-old with fundus/OCT degeneration [PMID:29198720]) suggests heterogeneous course, but longitudinal confirmation is lacking.

### Critical periods
No TUBB4B-specific data on critical periods exist. By analogy only (Usher syndrome, not TUBB4B): in USH1 cochlear-implant recipients, "Children implanted at an age of 3 years or less showed good open-set speech perception with lip-reading", and early identification matters so that auditory-oral skills develop "prior to the onset of the visual impairment" [PMID:18395802]. In a Usher cohort, benefit was reported irrespective of age at implantation [PMID:42020935]. For LCAEOD, early visual loss with congenital or early hearing loss makes the early auditory rehabilitation window plausibly relevant, but it is not shown in TUBB4B patients. Developmental critical periods for vision are not discussed in the cards.
## 9. Inheritance and Population

### Epidemiology

LCAEOD-specific prevalence or incidence is not available in any card. For context only, general LCA (all genes) "occurs in two to three in 100,000 newborns" [MedlinePlus:leber-congenital-amaurosis]. A North American molecular case-control study (642 unrelated LCA cases, 200 controls, eight genes) estimated that "the overall prevalence of LCA in this population is about 1/81,000" [PMID:17964524]. It was derived from a CEP290 intron 26 carrier frequency of 2/3,248, not a direct count [PMID:17964524]. A 2015 narrative review says LCA accounts for "approximately 5% of the whole retinal dystrophies and 20% of the children that study on blind schools" [PMID:25685757].

The TUBB4B share of LCA is not given. One local database of about 1,000 inherited retinal disease patients held a single TUBB4B family: "We searched our local database of ~1,000 patients with IRD, and no other TUBB4B variants were identified" [PMID:40606475]. Another group concluded that "variants in TUBB4B are an ultra-rare cause of combined retinal disease and hearing loss" [PMID:38719929].

### Number of reported patients and families

The count is small and cannot be summed reliably because the cards do not say whether reports overlap. Luscan et al. (2017) reported five patients from four families (human clinical) [PMID:29198720]. OMIM adds that "Analysis of an in-house whole-exome sequencing database identified 3 more probands with LCAEOD and mutations in TUBB4B" [OMIM:617879]. A 2025 case report states that "only three studies have reported similar cases, encompassing 11 patients from 7 unrelated families from diverse ethnic backgrounds" before its own proband [PMID:40256034]. Later or separate reports are:

- A Hungarian family with three affected members (a mother and her 12- and 14-year-old children), all with c.1171C>T [PMID:35240325].
- Six patients from five families with TUBB4B missense variants at codons 310, 390 and 391 [PMID:38719929].
- A multigenerational Canadian family with p.Arg390Trp [PMID:40606475].
- A 16-year-old with de novo p.Gln11Arg [PMID:37448631].
- A 5-year-old Chinese girl with de novo p.Arg391Cys [PMID:40256034].

### Inheritance pattern

OMIM, MedGen and the original report describe an autosomal dominant syndrome [OMIM:617879][MedGen:1646810][PMID:29198720]. HPO annotates Autosomal dominant inheritance (HP:0000006) with no frequency given [HPO:OMIM-617879]. Segregation in the first families "confirmed the de novo status of the mutation in families 3 and 4 and dominant transmission in families 1 and 2" [PMID:29198720]. OMIM states that "The mutations occurred de novo or were inherited from a mosaic parent." [OMIM:617879] In the Canadian family, p.Arg390Trp segregation was described as "establishing autosomal dominant inheritance" [PMID:40606475]. Mother-to-child transmission is reported for Arg390Gln ("Patient 1 and Patient 2 are son and mother") [PMID:38719929] and in the Hungarian family [PMID:35240325]. Tyr310His was "assumed" de novo because segregation analysis did not detect it in the parents [PMID:38719929], and Arg391Cys and Gln11Arg were de novo [PMID:40256034][PMID:37448631].

**Conflict in OMIM.** The same OMIM text calls LCAEOD autosomal dominant yet says "The transmission pattern of LCAEOD in the families reported by Luscan et al. (2017) was consistent with autosomal recessive inheritance." [OMIM:617879] General LCA is "typically inherited in an autosomal recessive pattern", with some autosomal dominant cases [MedlinePlus:leber-congenital-amaurosis].

### Penetrance, expressivity and mosaicism

No formal penetrance estimate is available. Mosaic carriers show variable expression. In the first report, a 57-year-old (F2:I2) carrying the variant on 13% of TUBB4B alleles "had no auditory symptoms upon examination" and had no retinal involvement on ERG, OCT or funduscopy [PMID:29198720]. The grandmother in family 1 (mutant fraction 29%, de novo) had hearing loss from her 30s and retinal degeneration, but "her photopic and scotopic electroretinograms (ERGs) were normal" [PMID:29198720]. The authors say this questions "the correlation between mosaic ratio and disease expression" [PMID:29198720]. Another patient had R391H mosaicism of 24% in leukocyte DNA [PMID:38719929]. The cards do not quantify how often parents are mosaic.

Expressivity varies. The same codon gave "heterogeneity in the clinical phenotype and severity among patients" [PMID:40256034]. In Luscan's cohort, hearing defects were "diagnosed from birth to age 8 years regardless of the mutation" [PMID:29198720]. The Hungarian family showed "a quite similar but not identical phenotype of LCAEOD" [PMID:35240325]. The Gln11Arg proband had hearing loss with Fanconi syndrome and rickets [PMID:37448631].

Anticipation: no evidence in the cards. For context, a prospective screen of 100 families with de novo deletion CNVs (not TUBB4B) found "four cases of low-level somatic mosaicism" [PMID:25087610] in parental blood.

### Mutational mechanism and hotspots

Both Arg391 changes convert a CpG cytosine to thymine, probably by "the spontaneous deamination of the methylated versions of these cytosines" [PMID:29198720]. A genome-wide Icelandic trio study (computational) found that de novo mutations rise with parental age, by 0.37 per year from mothers and 1.51 per year from fathers [PMID:28959963]; it does not address TUBB4B. Arg391 "has been identified in all cases of LCAEOD related to TUBB4B mutations, suggesting it may be a potential hotspot" [PMID:40256034]. Later reports broaden this: Arg390Trp, Tyr310His and Gln11Arg [PMID:40606475][PMID:38719929][PMID:37448631]. McFadden et al. noted that "all known patients have pathogenic variations in amino acid R391" [PMID:37448631] before their non-R391 proband, and the Canadian authors say Arg390 is also "a mutation hotspot" [PMID:40606475]. No founder effect was reported.

### Consanguinity, carrier frequency and population genetics

Consanguinity is not reported in any card. Carrier frequency is not applicable to a dominant de novo disease. In gnomAD v4 (database), no variant record was returned at codon 391 (c.1171/c.1172), so R391H and R391C are absent from that list [gnomAD:TUBB4B]. The Chinese proband's Arg391Cys was likewise absent from gnomAD controls [PMID:40256034]. Arg390Trp appears in gnomAD with 2 exome alleles in 1,461,200 [gnomAD:TUBB4B]. TUBB4B is constrained (pLI 0.9996; missense observed/expected 0.29) [gnomAD:TUBB4B]. c.1172G>A was found in 3 of more than 10,000 individuals in the DejaVu database (two index cases and one mother) [PMID:29198720].

### Affected populations, sex and age

Reports come from diverse origins. These include Hungarian [PMID:35240325], Canadian [PMID:40606475] and Chinese [PMID:40256034] patients, and the 2025 letter notes "diverse ethnic backgrounds" [PMID:40256034]. The cards give no systematic geographic or ethnic breakdown. Of six patients in one cohort, two were female and the mean age was 32.8 years (range 1-69) [PMID:38719929]. No sex-ratio analysis is reported; both sexes are affected [PMID:38719929]. Onset is congenital or early childhood: HPO lists congenital onset and childhood onset at 3/6 each [HPO:OMIM-617879]. The youngest patients (under 10 years) had rod-cone dystrophy-type LCA [PMID:29198720].
## 10. Diagnostics

### Summary
No formal diagnostic criteria, laboratory test or biomarker exists for LCAEOD (MONDO:0060650; OMIM:617879) other than the genotype. Diagnosis rests on recognising the retina-plus-hearing combination and confirming a heterozygous TUBB4B missense variant, most often at Arg391, by sequencing. The cards give no diagnostic-accuracy or yield figures for TUBB4B testing.

### Clinical examination, imaging and functional tests
**Laboratory, biomarkers, biopsy.** None specific; no card describes a blood, urine or tissue biomarker, and biopsy or pathology is not applicable. Serum peroxisomal metabolites matter only for the differential (Heimler/PBD; see below) [PMID:41126390].

**Retinal imaging (human clinical).** In the Chinese case (de novo p.Arg391Cys, age 5), fundus examination showed depigmentation, pale optic disc and narrowed vessels, and SD-OCT showed "abnormal fovea, disappeared ellipsoid zone, and reserved retinal epiretinal membrane at the macula" [PMID:40256034]. The same report notes that, among previously reported patients examined by SD-OCT, the ellipsoid zone was absent in all but one (F1-II2) [PMID:40256034]. HPO annotations from the discovery paper include retinal pigment epithelial mottling (HP:0007814; 2/6) and peripapillary atrophy (HP:0500087; 1/6) [HPO:OMIM-617879]. Fundus autofluorescence is requested by the brief but no card reports FAF findings in TUBB4B patients. No card addresses brain imaging for TUBB4B; it is not indicated on this evidence.

**Visual function.** Reduced visual acuity (HP:0007663) and high hypermetropia (HP:0008499) are each annotated at 6/6 [HPO:OMIM-617879]; the discovery paper noted "All individuals had high hypermetropia, which is atypical in LCA-type 2." [PMID:29198720]. Best-corrected logMAR acuity in the Chinese patient was 0.7 (right) and 0.8 (left) with +7.25 and +8.00 DS refractions [PMID:40256034]. Visual-field data for TUBB4B patients are not on the cards.

**Electrophysiology.** In the Chinese case "no response was detected in the full-field electroretinogram"; pattern ERG showed moderately reduced P50 and N95, and VEP showed delayed P100 latencies [PMID:40256034]. ERG is not uniformly extinguished: a 61-year-old carrier in family 1 had retinal degeneration on fundus and OCT but "her photopic and scotopic electroretinograms (ERGs) were normal" [PMID:29198720]. Generic LCA/EOSRD is characterised by an ERG that is "undetectable or severely abnormal" [PMID:28689169], but EOSRD shows "better residual visual function and small ERG signals" [PMID:28689169].

**Hearing tests.** Sensorineural hearing impairment (HP:0000407) is annotated at 6/6 [HPO:OMIM-617879]. Hearing defects were "diagnosed from birth to age 8 years regardless of the mutation" [PMID:29198720], and the Chinese child's hearing impairment was noticed at age 5, with pure-tone thresholds of 46 dB (right) and 45 dB (left), moderate bilateral SNHL affecting 2000–8000 Hz [PMID:40256034]. Because onset ranges up to age 8, a normal early hearing screen does not exclude the disorder (inference from these data). ABR/OAE results in TUBB4B patients are not reported on the cards; audiograms were used in the discovery series [PMID:29198720].

### Genetic testing
**Recommended approach (inference from the cards).** Exome or genome sequencing, with parental samples where available, fits the evidence. Discovery was by exome sequencing in four families, and segregation "confirmed the de novo status of the mutation in families 3 and 4 and dominant transmission in families 1 and 2" [PMID:29198720]. The Chinese case also used exome plus mtDNA sequencing with parental and sibling segregation [PMID:40256034]. Trio exome sequencing was applied to 12 sporadic LCA/SHL cases without TUBB4B mutation [PMID:31884617]. No card compares panels with exome for TUBB4B, so panel coverage of TUBB4B cannot be stated here.

**Reanalysis and misdiagnosis.** Three children with deaf-blindness suspected to have Usher syndrome were retested: "Updated genetic testing showed pathogenic variants in ALMS1 in the first individual and TUBB4B in the second and third." [PMID:34021019]. Their hearing loss resembled USH2 but "vision impairment with retinal changes was noted by age 2 yr, which is unusual for USH" [PMID:34021019]. In an Israeli syndromic-IRD cohort of 171 patients, one person with a heterozygous TUBB4B variant had a "mild form" of LCAEOD and an original USH diagnosis [PMID:40725402]. The Chinese authors note that without genetic testing LCAEOD is often mistaken for Usher or other multisystem syndromes, and that exome filtering found no suspicious variants in LCA, SHL or Usher genes [PMID:40256034].

**Variants to look for.** ClinVar lists NM_006088.6(TUBB4B):c.1172G>A (p.Arg391His) [ClinVar:VCV000492938] and c.1171C>T (p.Arg391Cys) [ClinVar:VCV000492939], both Pathogenic/Likely pathogenic with "criteria provided, multiple submitters, no conflicts" [ClinVar:VCV000492938] (database). Arg391 "has been identified in all cases of LCAEOD related to TUBB4B mutations, suggesting it may be a potential hotspot" [PMID:40256034]; the authors add that a larger cohort is needed.

**Mosaicism.** Mutant allele fractions in blood were 29% and 13% in two carriers; the 57-year-old with 13% mutant alleles was unaffected on ERG, OCT and funduscopy, and the authors question "the correlation between mosaic ratio and disease expression" [PMID:29198720]. Blood-based mosaic fraction may therefore not predict phenotype; variant read-fraction should be reported, not filtered out (inference). The ESHRE guidance on de novo variants also recommends excluding post-zygotic origin in the affected child [PMID:32500103].

**Other tests.** Karyotype, FISH, CMA, repeat-expansion testing and mtDNA analysis are not relevant on the evidence: both known Arg391 changes are single-nucleotide substitutions at CpG sites [PMID:29198720], which these methods are not designed to detect. mtDNA sequencing was performed in the Chinese case without a reported finding [PMID:40256034]. Omics diagnostics (methylation, metabolomics, proteomics): none found. Formal clinical criteria: none found.

### Differential diagnosis
| Condition | Distinguishing features from cards |
|---|---|
| Usher syndrome 1–3 | Leading genetic cause of combined hearing and vision loss; USH1 "congenital severe-to-profound deafness, vestibular areflexia and onset of RP within the first decade"; USH2 congenital moderate-to-severe loss, normal vestibular function, RP in second decade; USH3 progressive loss [PMID:25481835]. TUBB4B patients had retinal changes by age 2 [PMID:34021019]; Usher RP begins with night blindness and peripheral field loss [PMID:25481835]. |
| Alström syndrome (ALMS1) | May initially be labelled LCA; ERG absent or attenuated, rods better than cones; infantile cardiomyopathy in 18 of 22; weight above 90th percentile in 16 of 18; diabetes often recognised only in second or third decade [PMID:9663233]. |
| Heimler syndrome / mild PBD (PEX1, PEX6) | Biallelic; SNHL, amelogenesis imperfecta, retinal dystrophy [PMID:33417209]; retinal dystrophy in 89% and macular edema in 40% of 46 reported cases [PMID:41126390]. Among 12 LCA/SHL cases without TUBB4B variants, "Four out of five carried biallelic mutations in PEX1 (1/4) or PEX6 (3/4)" [PMID:31884617]. Dental enamel examination and peroxisomal metabolites help (inference). |
| Other LCA genes | GUCY2D, CEP290, CRB1, RDH12, RPE65 most common [PMID:28689169]. GUCY2D: normal fundus in 14 and blond fundus in 3 of 21, photophobia 57% [PMID:31704230]; CRB1: nummular pigmentation, retinal thickening; CEP290/IQCB1/IFT140: possible nephronophthisis [PMID:28689169]. None of these cards links them to deafness; TUBB4B patients are hypermetropic with absent ellipsoid zone. |
| CACNA1F (CSNB2A) | A hemizygous CACNA1F variant in an 18-year-old male referred for LCA/SHL redirected the diagnosis to CSNB2A [PMID:31884617]. |
| STRC-related hearing loss | In the same series hearing loss in that patient was ascribed to biallelic STRC [PMID:31884617]; the cards do not describe contiguous-deletion mechanism. |
| Non-genetic/other infantile blindness | Achromatopsia, S-cone monochromatism, CSNB and albinism; electrophysiology usually allows accurate diagnosis [PMID:28689169]. RPGR and CEP78 also cause pigmentary retinopathy with hearing loss [PMID:40256034]. |

### Screening
No newborn or population screening for TUBB4B disease was found. Because most cases are de novo, cascade testing is mainly relevant where inheritance is dominant: families 1 and 2 showed dominant transmission [PMID:29198720]. For reproductive testing after a de novo variant, ESHRE recommends thorough counselling on recurrence possibility [PMID:32500103]; germline mosaicism in a parent cannot be excluded [PMID:32500103].
## 11. Outcome/Prognosis

### Survival and mortality
No survival, life-expectancy or mortality data exist for LCAEOD in the cards. Reported patients include a 61-year-old with the Arg391 variant [PMID:29198720] and a 57-year-old mosaic carrier [PMID:29198720]; neither is a survival statistic. The Arg391 disease is not described as life-limiting. Outside the core disease, the PCD-associated spectrum (p.P259L, p.P259S, p.F242_R251dup, p.P358S) carries multisystem involvement: hydrocephaly in 6/12 and laterality defects in 1/12 patients [PMID:38662826], and two p.P358S patients with LCA and SNHL also had renal, heart or skeletal defects [PMID:38662826]. Mortality in those patients is not stated. In zebrafish (model organism), tubb4b knockdown led to "early larval lethality" [PMID:40606475]; this does not translate to human survival.

### Morbidity and disability
The main morbidity is combined visual and hearing impairment. A Canadian Arg390Trp family had RP with progressive SNHL segregating with "deaf-blindness" [PMID:40606475]. The Arg391 syndrome is "early-onset and severe photoreceptor and cochlear cell loss" [PMID:29198720], and "no means exist to prevent photoreceptor loss in individuals with TUBB4B" [PMID:29198720]. Neurodevelopment was normal in the discovery families [PMID:29198720]. No disease-specific quality-of-life measures were found.

### Complications
Reported complications are variant-dependent. For the Chinese Arg391Cys child: strabismus, astigmatism, epiretinal membrane and absent ellipsoid zone [PMID:40256034]. For optic nerve findings in a 4-year-old: optic disc drusen with surface elevation that raised concern for papilledema [PMID:41592247]. A Gln11Arg proband had renal Fanconi syndrome and hypophosphatemic rickets, of unknown relation to TUBB4B [PMID:37448631].

### Recovery potential and analogies (not TUBB4B data)
No cochlear implantation outcome in a TUBB4B patient is on the cards; one child used hearing aids from age 6 [PMID:40256034]. The following are analogies only:
- Deafblind CI meta-analysis (36 studies, 491 patients, Usher and non-Usher; human clinical): "Verbal communication ability was achieved in 70% (95% CI: 0.60-0.79)", telephone competence was limited to 51%, and there was no significant difference between Usher and non-Usher groups [PMID:42472967].
- Usher cohort (33 patients, 655 audiograms): implantation gave thresholds of 37.9 dB HL at 1 year and "27.5 (7.1) dB HL after 15 to 20 yrs"; hearing aids improved thresholds by 20.1 dB but aided hearing deteriorated with natural progression [PMID:42020935].
- USH1 case series (9 implant recipients): all improved in sound detection and closed-set recognition; children implanted by age 3 did best [PMID:18395802].
Whether TUBB4B-related cochlear cell loss responds like Usher cochlear pathology is unknown. Retinal recovery has no treatment evidence [PMID:29198720].

### Prognostic factors
**Genotype.** Arg391 substitutions give LCA-type early retinal disease [PMID:29198720]. Arg390 gives pericentral RP, sometimes later onset [PMID:38719929][PMID:40606475]. Arg262Trp gives later-onset cone-rod dystrophy [PMID:41057290]. Modelling predicted a twofold larger heterodimer-affinity reduction for Arg391, which the authors link to a more severe retinal phenotype than Arg390 (computational hypothesis) [PMID:38719929]. Within Arg391, severity varies [PMID:40256034].

**Mosaicism.** A 13%-mosaic carrier was unaffected at 57 years [PMID:29198720], and a confirmed mosaic Arg391His patient had a milder sectorial phenotype [PMID:38719929]. The 2017 authors nonetheless question "the correlation between mosaic ratio and disease expression" in blood [PMID:29198720]. OMIM notes transmission in the Luscan families "was consistent with autosomal recessive inheritance", conflicting with the autosomal dominant label; this affects recurrence-risk counselling [OMIM:617879].

**Mouse contrary evidence.** Tubb4b R391H/+ mice "did not develop any retinal degeneration", so mouse data do not predict human retinal prognosis [PMID:38662826].

### Prognostic biomarkers
None validated. Descriptive candidates only: ellipsoid-zone loss on OCT [PMID:40256034] and ERG status, which is normal in some older carriers [PMID:29198720]. Blood mutant-allele fraction is not a reliable predictor [PMID:29198720].
## 12. Treatment

### Summary
No disease-specific treatment exists. The discovery authors state: "Currently, no means exist to prevent photoreceptor loss in individuals with TUBB4B" [PMID:29198720]. ClinicalTrials.gov returned zero studies for TUBB4B [ClinicalTrials:search-TUBB4B]. Management is therefore supportive; evidence below on cochlear implantation and gene therapy is by analogy from other conditions and is labelled so.

### Pharmacotherapy and pharmacogenomics
None disease-specific found; no pharmacogenomic information on the cards. Immunotherapy, cell therapy and targeted small-molecule therapy: none found.

### Gene and RNA therapy (not available; precedent only)
**Voretigene neparvovec is not applicable.** The phase 3 trial enrolled biallelic RPE65 disease: "Thirty-one individuals were enrolled and randomized 2:1 to intervention (n = 21) or control (n = 10)." [PMID:33798654] (human clinical, RPE65 only). It reports maintained benefit: "Overall, improvements were maintained up to 3 to 4 years, with ongoing observation." [PMID:33798654], but visual acuity change at year 4 was only -0.003 logMAR for original-intervention patients [PMID:33798654], and one patient had a retinal detachment affecting acuity [PMID:33798654]. It addresses a recessive loss-of-function gene and cannot be extrapolated to TUBB4B. The trial reported that "No product-related serious adverse events (AEs) occurred, nor did any deleterious immune responses." [PMID:33798654]

**Rationale for allele-specific approaches (hypothesis).** TUBB4B variants are heterozygous missense changes; the discovery paper found similar mutant and wild-type protein levels in co-transfected COS7 cells and diminished microtubule growth in mutant-expressing cells [PMID:29198720] (in vitro), which would argue against simple gene augmentation alone. The cards do not establish the mechanism (dominant-negative versus gain-of-function) and I do not assert one. If the mutant allele is the problem, the general principle is that "Treatment strategies for dominantly inherited disorders typically involve silencing or ablating the pathogenic allele." [PMID:31021187]

**Preclinical precedents in other dominant IRD genes (not TUBB4B):**
- Allele-specific CRISPR/Cas9 against RHO p.Pro347Ser: "selectively target the p.Pro347Ser variant while preserving the wild-type RHO allele in vitro and in a mouse model of adRP" [PMID:33508235]; AAV delivery gave "partial recovery of photoreceptor function in a transgenic mouse model" [PMID:33508235] (model organism).
- Allele-specific CRISPR knockout of Rho-P23H in transgenic mice: about 45% of the mutant allele edited, wild-type Rho RNA about 2.8 times mutant, and degeneration "significantly delayed in treated regions of the Rho-P23H retinas at 5 weeks of age" [PMID:31021187]. The method works when the dominant allele "creates unique protospacer adjacent motifs" [PMID:31021187]; whether the Arg391 codons offer such sites is not addressed in any card.
- Antisense oligonucleotides against NR2E3 p.Gly56Arg (in vitro, RPE-1 cells): "All AONs showed a general knock-down of mutant and WT NR2E3 on RNA and protein level" [PMID:31083481] and "Further modifications are needed however to increase allele-specificity." [PMID:31083481]. This is a cautionary contrast: single-nucleotide discrimination by AON was not achieved there.

No TUBB4B-directed gene, ASO or editing programme was found on the cards. ClinicalTrials.gov notes that ASO studies exist for TUBB4A leukodystrophy, a different gene and disease that must not be conflated [ClinicalTrials:search-TUBB4B].

### Surgical and interventional: cochlear implantation (analogy)
No card reports cochlear implantation in a TUBB4B patient; the Chinese patient used hearing aids from age 6 [PMID:40256034] (human clinical). Evidence comes from deafblind and Usher populations:

- Meta-analysis, 36 studies, 491 deafblind patients: pooled mean speech intelligibility rating 3.45 (95% CI 2.69-4.21), "with no significant difference between Usher and non-Usher groups" [PMID:42472967]; verbal communication achieved in 70% (95% CI 0.60-0.79) while telephone competence was "limited to 51%" [PMID:42472967]. The authors call for "continued multidisciplinary rehabilitation" [PMID:42472967].
- Usher cohort (33 patients, 66 ears, mean follow-up 7 yr 10 mo): conventional hearing aids improved thresholds by 20.1 (10.9) dB HL "but aided hearing still deteriorated concurrently with the natural progression of SNHL"; implantation gave thresholds of 37.9 dB HL at 1 year and 27.5 dB HL after 15 to 20 years; "Every single patient who received an implant benefited from it" [PMID:42020935].
- USH1 case series (9 children): "Children implanted at an age of 3 years or less showed good open-set speech perception with lip-reading." [PMID:18395802]. Contrary: those without open-set perception still used the implant as an adjunct to lip-reading or total communication [PMID:18395802].

These outcomes derive from Usher/deafblind groups, not LCAEOD. TUBB4B hearing loss was moderate in the one Chinese child and "regardless of the mutation" dated from birth to age 8 [PMID:29198720], so implant candidacy for TUBB4B patients would depend on audiometric severity, which the cards do not define.

### Supportive and rehabilitative care
Cards support: hearing aids (partial benefit in Usher, above) [PMID:42020935]; multidisciplinary rehabilitation [PMID:42472967]; and early genetic diagnosis so that auditory-oral communication skills can be developed "prior to the onset of the visual impairment" [PMID:18395802] (Usher analogy). Low-vision aids, tactile or sign communication and deaf-blind services are standard care but are not described on any card, so no evidence is cited for them. Neuro-psychomotor development was normal in the discovery series [PMID:29198720], which is relevant to educational planning.

### Trials, outcomes, algorithms, personalised medicine
ClinicalTrials.gov searches: TUBB4B, zero studies; an LCA search returned 38 studies, none naming TUBB4B or deafness; LCA plus hearing loss returned 3, none a TUBB4B or LCA-deafness trial [ClinicalTrials:search-TUBB4B]. No treatment outcome data, treatment algorithm, side-effect data or personalised-medicine programme exist for TUBB4B on the cards. Prevention: PGT-M can be considered; for a de novo variant, ESHRE guidance requires mutation detection in the test strategy and notes that "The decision on whether PGT-M is permitted for cases of a de novo pathogenic variant(s) in a child may vary depending on local regulations." [PMID:32500103]

### Suggested NCIT intervention terms (suggested, IDs to be verified by curators)
Cochlear Implantation; Hearing Aid; Gene Therapy (NCIT:C15238, suggested); Antisense Oligonucleotide Therapy; Genome Editing. Only the first-named gene therapy ID is offered from memory with reasonable confidence; others are named without IDs.
## 13. Prevention

### Primary prevention

No primary prevention exists. Immunization, environmental or public health interventions and behavioural measures are not applicable, and no environmental risk factor was found in the cards. The variants usually arise de novo [OMIM:617879], so no modifiable cause is known.

### Secondary prevention: early detection and screening

Newborn screening for LCAEOD is not available in the cards. Early detection relies on clinical suspicion followed by genetic testing. Hearing defects were "diagnosed from birth to age 8 years regardless of the mutation" [PMID:29198720], and MedGen notes some patients have an extinguished ERG and moderate to severe hearing loss at birth [MedGen:1646810]. A 5-year-old proband was seen for night blindness and poor vision since birth, with nystagmus and strabismus. Her hearing impairment was noticed only at age 5 [PMID:40256034]. Genetic testing matters because "Without genetic testing, doctors would often mistake LCAEOD, characterized by pigmentary retinopathy and hearing loss for Usher syndrome or other multisystem syndromes." [PMID:40256034] That proband's exome filtering "did not show any suspicious variants in the reported genes for independently LCA, SHL and Usher syndrome" [PMID:40256034]. The cards give no formal guideline; testing infants with nystagmus or poor vision plus hearing loss for TUBB4B is an inference from these reports.

### Tertiary prevention

The original authors state: "Currently, no means exist to prevent photoreceptor loss in individuals with TUBB4B" [PMID:29198720]. No prophylactic therapy was found.

### Genetic counselling and recurrence risk

Counselling must allow for de novo origin and parental mosaicism. In the original families the variants "occurred de novo or were inherited from a mosaic parent" [OMIM:617879]. For an affected parent carrying a heterozygous variant, standard autosomal dominant transmission applies. The 50% figure is the general Mendelian expectation and is not stated on the cards. Dominant transmission was observed in families 1 and 2 of the original report [PMID:29198720], and in a mother-son pair [PMID:38719929].

For a de novo case, recurrence risk is low but not zero because of possible parental mosaicism. Cards give no TUBB4B-specific empirical recurrence figure. Indirect evidence comes from a CNV study (human genomic, not point variants): "New human mutations are thought to originate in germ cells, thus making a recurrence of the same mutation in a sibling exceedingly rare" [PMID:25087610], yet it found four of 100 families with low-level parental blood mosaicism [PMID:25087610]. Its model "predicts that mutations in parental blood increase recurrence risk substantially more than parental mutations confined to the germline" [PMID:25087610]. In TUBB4B families, mosaic carriers had 29%, 13% and 24% mutant alleles [PMID:29198720][PMID:38719929]. Mosaic ratio does not predict whether the carrier is affected [PMID:29198720]. The TUBB4B cards do not address germline fraction. Parental age affects de novo mutation counts, but that study does not quantify recurrence for a particular child [PMID:28959963].

### Prenatal testing and PGT-M

No TUBB4B-specific prenatal or PGT-M case is described in the cards. Guidance comes from the ESHRE PGT Consortium recommendations (guideline): "it is important to thoroughly counsel the couple with regards to the possibility of recurrence" [PMID:32500103]. For de novo variants "it is mandatory to include mutation detection in the test strategy" [PMID:32500103]. The guideline recommends excluding a post-zygotic origin in the affected child [PMID:32500103]. It also warns that because germline mosaicism "cannot be excluded" [PMID:32500103], an unaffected child, prenatal or embryo sample should not serve as phasing reference. Indirect testing is "not applicable in case of de novo pathogenic variant(s) for couples without previous pregnancies" [PMID:32500103]. The guideline adds that "The decision on whether PGT-M is permitted for cases of a de novo pathogenic variant(s) in a child may vary depending on local regulations." [PMID:32500103]

### Risk stratification

No risk-stratification scheme for LCAEOD exists in the cards. Mutant-allele fraction in blood does not track phenotype [PMID:29198720].
## 14. Other Species / Natural Disease

### Taxonomy and natural disease

No naturally occurring animal disease equivalent to LCAEOD was identified in the cards, and no OMIA entry was found. Zoonotic potential is not applicable to this inherited, non-infectious disorder. Humans are *Homo sapiens* (suggested NCBI Taxon 9606).

### Orthologs

The human gene is NCBI Gene 10383 on 9q34.3, with aliases including LCAEOD, TUBB2 and TUBB2C [NCBIGene:227613]. The human protein is the reviewed UniProt entry P68371 (445 aa) [UniProt:P68371]. The mouse ortholog Tubb4b is NCBI Gene ID 227613 on chromosome 2 ("tubulin, beta 4B class IVB"), cross-referenced to MGI:1915472 [NCBIGene:227613] (database). *Mus musculus*: suggested NCBI Taxon 10090. Zebrafish tubb4b has been characterised, including "the gene regulatory elements necessary and sufficient for expression of TubB4b as in endogenous tissues" [PMID:39515407]. *Danio rerio*: suggested NCBI Taxon 7955. The cards give no zebrafish gene identifier, so none is stated. Chick embryo single-cell atlases also place TUBB4B among "cell-type-restricted" tubulin transcripts [PMID:42275208] (suggested Taxon for *Gallus gallus*: 9031).

### Comparative biology and conservation

The cards contain no formal sequence-alignment or phylogenetic analysis, so the degree of TUBB4B conservation across species cannot be quantified here. Indirect evidence of functional conservation comes from the following findings.

- Mouse Tubb4b loss causes deafness, otitis media, multiciliary defects, hydrocephalus and male infertility [PMID:39277687][PMID:38031972][PMID:39244620].
- Zebrafish tubb4b knockdown causes photoreceptor abnormalities, hydrocephalus and early larval lethality [PMID:40606475].
- Arg391 and Arg392 are described as "two conserved arginine residues" on β-tubulin, and pathogenic variants at the equivalent position occur in other β-tubulin isotypes [PMID:38662826].
- Species differ in how they compensate. The mouse retina tolerates Tubb4b loss (β6-tubulin rises) [PMID:39277687], whereas non-human primate retina shows photoreceptor-specific TUBB4 expression [PMID:39277687]. Zebrafish R391 expression did not affect audition, possibly through "a different equilibrium between various tubulin isotypes in zebrafish" [PMID:39515407]. These differences may explain why mice do not recapitulate the human retinal phenotype [PMID:38662826].
## 15. Model Organisms

### 15.1 Overview

All animal and cell models below are drawn from the cards; none is a patient-derived retinal or cochlear model. The evidence is model organism (mouse, zebrafish), in vitro (cell lines, fibroblasts) and database (resource identifiers). A central limitation is that no mouse model reproduces the human retinal phenotype.

### 15.2 Summary table

| Model | Genotype | Phenotype | Recapitulates LCAEOD? | Source |
|---|---|---|---|---|
| Mouse, KOMP Tubb4b-/- (exons 2-3 deleted) | homozygous null | "profound deafness, with no response to click stimuli even at 90" dB SPL [PMID:39277687]; otitis media from defective middle-ear motile cilia; reduced and disorganised pillar-cell microtubules; no hair cell degeneration; retinal morphology and photoreceptor function normal; β6-tubulin increased | Hearing yes (partly, with a middle-ear component); retina no | [PMID:39277687] |
| Mouse, EUCOMM Tubb4b-/- (middle two of four exons deleted, likely null) | homozygous null | smaller pups; 13% and 11% homozygous at P4-P6 and P7-P10; severely truncated respiratory multi-cilia; hydrocephalus; primary cilia unaffected | Not tested for retina or hearing in the card; models motile-cilia disease | [PMID:38031972] |
| Mouse, Dodd Tubb4b-/- protein null | homozygous null | Mendelian ratios at birth, perinatal lethality with runting; communicating hydrocephalus; no left-right defects; centrioles fail to amplify | Not applicable to R391 disease; models PCD | [PMID:38662826] |
| Mouse, Tubb4b R391H/+ knock-in | heterozygous patient allele | 20% shorter airway cilia; "did not develop any retinal degeneration" (ERG in 10 mutant and 10 wild-type mice, 2 months to 1 year); males infertile | Retina no; hearing not reported in cards | [PMID:38662826] |
| Mouse, Tubb4b R391C/+ knock-in | heterozygous patient allele | male infertility; spermatocytes present (unlike null); colony not expandable beyond F1 | Not for eye or ear; shows dominant-negative effect in testis | [PMID:39244620] |
| Zebrafish, R391 transgenic (hair cells) | human R391 variants expressed in hair cells | normal TubB4B localisation and structure; small decrease in hair cell number in the anterior crista; no effect on audition | No (hearing), authors suggest compensation | [PMID:39515407] |
| Zebrafish, tubb4b morpholino knockdown | knockdown | cone and rod photoreceptor abnormalities, hydrocephalus, early larval lethality | Retina yes (partly) | [PMID:40606475] |

### 15.3 Mouse models in more detail

**Knockout mice.** Sanzhaeva et al. concluded that "Tubb4b−/− mice faithfully phenocopies hearing phenotypes but fails to recapitulate the vision loss that is seen in patients with TUBB4B mutations" [PMID:39277687]. In the retina, "β4B-tubulin is not essential", and immunoblot showed an 84% reduction of β4-tubulin in knockout retina [PMID:39277687]. Hair cells, kinocilia and stereocilia were intact, so the deafness is attributed to supporting-cell microtubule loss and middle-ear defects [PMID:39277687]. Sewell et al. found multi-cilia axonemal defects without effect on primary cilia, and a clear isotype difference, since "Tubb4a deletion did not disrupt cilia" [PMID:38031972]. Dodd et al. observed that total β-tubulin did not change in null trachea because TUBB5 and TUBB4A protein rose [PMID:38662826].

**Knock-in mice.** The R391H/+ line shows a dominant airway-cilia phenotype but no retinal degeneration, and "SND TUBB4B mutations in mice do not recapitulate the phenotypes of human SND patients" [PMID:38662826]. The R391C/+ line showed male infertility, with a dominant-negative effect on spermatogenesis [PMID:39244620]. Breeding was hard: the authors "encountered significant challenges in breeding R391H and R391C colonies beyond the founder mouse (F0 generation) and F1 generation, respectively" [PMID:39277687]. The cards report no hearing test in R391H/+ or R391C/+ mice.

### 15.4 Zebrafish

Smaili et al. made reporter and transgenic lines. Expression of R391 variants in hair cells "has no effect on zebrafish audition" [PMID:39515407]. Gregory-Evans et al. reported that tubb4b knockdown revealed retinal photoreceptor abnormalities, and argued that zebrafish is "a better model system for studying vision loss than the mouse model" [PMID:40606475]. The two zebrafish approaches differ (hair-cell-restricted R391 expression versus global knockdown), and neither alone recapitulates the full syndrome. The knockdown is a morpholino approach and not a patient allele.

### 15.5 Cell models

- **RPE-1 cells** with FLAG-TUBB4B variants: R391H/C minimally affected microtubule localisation, whereas PCD-only P259L/S did not colocalise strongly to microtubules [PMID:38662826].
- **COS7 cells and patient fibroblasts:** mutant and wild-type FLAG-tagged TUBB4B protein levels were similar, and cells expressing the variants showed "diminished MT growth rates" [PMID:29198720].
- **Patient fibroblasts (Gln11Arg):** tubulin acetylation [PMID:37448631].
- **Human airway epithelial cultures** and cryo-EM of doublet microtubules [PMID:38662826].
- **Mouse spermatogonia line (CRISPR Tubb4b-KO):** slower proliferation, G1/0 stagnation, 675 differentially expressed genes [PMID:35741845].
- **Mouse ependymal cell culture** with CRISPR-tagged endogenous tubulins and FOXJ1 reporter assays [PMID:41459724].

### 15.6 Research applications and resources

The models support study of cilium and centriole biogenesis, isotype-specific microtubule function and male fertility. They are poorly suited to testing retinal therapies because the mouse retina is unaffected. Mutant-allele studies need alternative systems, such as zebrafish or non-human primate retina, in which TUBB4 is "specifically expressed in photoreceptors" [PMID:39277687]. Resources named in the cards: the KOMP knockout line [PMID:39277687], EUCOMM embryonic stem cells [PMID:38031972], and the mouse gene records NCBI Gene 227613 and MGI:1915472 [NCBIGene:227613]. The cards do not give catalogue or repository numbers for these lines. Neither a retinal-degeneration-competent mouse nor an iPSC/organoid model appears in the cards.

## Open Questions

These gaps come from the section writers' reports and from the retrieval rounds.

1. **Prevalence and case count.** There is no LCAEOD-specific prevalence or incidence. Reported patients (about 5 in Luscan 2017, about 11 in Long 2025's literature table, plus later families) cannot be summed reliably, because the reports may overlap. There are also no data on sex ratio, ancestry or geographic distribution.
2. **Inheritance wording.** The OMIM text (read only from a search-result excerpt) labels the disorder autosomal dominant. It also describes transmission in the original families as consistent with recessive inheritance. The primary data (de novo variants, mosaic parents, mother-to-child transmission) support dominant inheritance.
3. **Penetrance and recurrence risk.** Mosaic carriers can be unaffected or only mildly affected, and the fraction of mosaic cells did not track disease severity. No empirical recurrence risk exists for siblings of an apparently de novo case.
4. **Mechanism.** No study has shown the path from an Arg391-altered microtubule to the death of photoreceptor or cochlear cells. It is also unresolved whether LCAEOD is a ciliopathy: Dodd et al. 2024 class it within the TUBB4B ciliopathy spectrum, while Luscan et al. 2017 described it as unrelated to ciliary dysfunction. No TUBB4B data exist for the photoreceptor connecting cilium.
5. **Models.** No animal model reproduces the human retinal degeneration. The R391H/+ and R391C/+ knock-in mice were not reported to have hearing tests. No iPSC-derived retinal or inner-ear organoid model has been described.
6. **Genotype–phenotype.** It is unclear why Arg391 variants cause LCA while Arg390 variants cause later-onset pericentral RP. One explanation is an in silico prediction that Arg391 substitutions reduce heterodimer affinity more, but this has not been tested experimentally. It is also unclear why some patients with Arg390 or Gln11Arg lack either the retinal or the hearing feature.
7. **Natural history and outcomes.** There are no longitudinal data, no disease-specific quality-of-life data and no cochlear implant outcomes in TUBB4B patients.
8. **Therapy.** There is no TUBB4B therapeutic programme. It has not been studied whether allele-specific CRISPR or antisense approaches could target the Arg391 alleles.
9. **Other species.** No naturally occurring animal disease or OMIA entry was found. The OMIA site could not be fully searched, so this is not confirmed.

## References

- PMID:17964524 Leber congenital amaurosis - a model for efficient genetic testing of heterogeneous disorders: LXIV Edward Jackson Memorial Lecture. (2007 Dec). https://pubmed.ncbi.nlm.nih.gov/17964524/ evidence: citations/stone-2007-leber-congenital-amaurosis-model.md
- PMID:18395802 Cochlear implantation in individuals with Usher type 1 syndrome. (2008 Jun). https://pubmed.ncbi.nlm.nih.gov/18395802/ evidence: citations/liu-2008-cochlear-implantation.md
- PMID:25087610 Parental somatic mosaicism is underrecognized and influences recurrence risk of genomic disorders. (2014-08-07). https://pubmed.ncbi.nlm.nih.gov/25087610/ evidence: citations/campbell-2014-parental-somatic-mosaicism.md
- PMID:25481835 Usher syndrome: Hearing loss, retinal degeneration and associated abnormalities. (2015 Mar). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4312720&retmode=xml evidence: citations/mathur-2015-usher-syndrome-hearing.md
- PMID:25685757 Review and update on the molecular basis of Leber congenital amaurosis. (2015-02-16). https://pubmed.ncbi.nlm.nih.gov/25685757/ evidence: citations/chacon-camacho-2015-review-molecular-basis.md
- PMID:28689169 Leber congenital amaurosis/early-onset severe retinal dystrophy: clinical features, molecular genetics and therapeutic interventions. (2017 Sep). https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5574398/fullTextXML evidence: citations/kumaran-2017-lca-eosrd-clinical.md
- PMID:28959963 Parental influence on human germline de novo mutations in 1,548 trios from Iceland. (2017-09-28). https://pubmed.ncbi.nlm.nih.gov/28959963/ evidence: citations/jonsson-2017-parental-influence-germline.md
- PMID:29198720 Mutations in TUBB4B Cause a Distinctive Sensorineural Disease. (2017 Dec 07). https://pubmed.ncbi.nlm.nih.gov/29198720/ evidence: citations/luscan-2017-tubb4b-sensorineural-disease.md
- PMID:31021187 Allele-Specific CRISPR-Cas9 Genome Editing of the Single-Base P23H Mutation for Rhodopsin-Associated Dominant Retinitis Pigmentosa. (2018 Feb). https://pubmed.ncbi.nlm.nih.gov/31021187/ evidence: citations/li-2018-allele-specific.md
- PMID:31083481 Antisense Oligonucleotide-Based Downregulation of the G56R Pathogenic Variant Causing NR2E3-Associated Autosomal Dominant Retinitis Pigmentosa. (2019 May). https://pubmed.ncbi.nlm.nih.gov/31083481/ evidence: citations/naessens-2019-antisense-oligonucleotide.md
- PMID:31704230 GUCY2D-Associated Leber Congenital Amaurosis: A Retrospective Natural History Study in Preparation for Trials of Novel Therapies. (2020 Feb). https://pubmed.ncbi.nlm.nih.gov/31704230/ evidence: citations/bouzia-2020-gucy2d-lca-natural-history.md
- PMID:31884617 Genetic Deciphering of Early-Onset and Severe Retinal Dystrophy Associated with Sensorineural Hearing Loss. (2019). https://pubmed.ncbi.nlm.nih.gov/31884617/ evidence: citations/mechaussier-2019-genetic-deciphering.md
- PMID:32500103 ESHRE PGT Consortium good practice recommendations for the detection of monogenic disorders† (2020-05-29). https://pubmed.ncbi.nlm.nih.gov/32500103/ evidence: citations/carvalho-2020-eshre-pgt-monogenic-detection.md
- PMID:33417209 Heimler Syndrome. (2020). https://pubmed.ncbi.nlm.nih.gov/33417209/ evidence: citations/mechaussier-2020-heimler-syndrome.md
- PMID:33508235 Allele-specific editing ameliorates dominant retinitis pigmentosa in a transgenic mouse model. (2021 Feb). https://pubmed.ncbi.nlm.nih.gov/33508235/ evidence: citations/patrizi-2021-allele-specific.md
- PMID:33798654 Durability of Voretigene Neparvovec for Biallelic RPE65-Mediated Inherited Retinal Disease: Phase 3 Results at 3 and 4 Years. (2021 Oct). https://pubmed.ncbi.nlm.nih.gov/33798654/ evidence: citations/maguire-2021-durability-voretigene.md
- PMID:34021019 Hiding in plain sight: genetic deaf-blindness is not always Usher syndrome. (2021 Aug). https://pubmed.ncbi.nlm.nih.gov/34021019/ evidence: citations/medina-2021-hiding-plain.md
- PMID:35240325 TUBB4B gene mutation in Leber phenotype of congenital amaurosis syndrome associated with early-onset deafness. (2022 Apr). https://pubmed.ncbi.nlm.nih.gov/35240325/ evidence: citations/maasz-2022-tubb4b-gene.md
- PMID:35741845 Tubulin TUBB4B Is Involved in Spermatogonia Proliferation and Cell Cycle Processes. (2022 Jun 17). https://pubmed.ncbi.nlm.nih.gov/35741845/ evidence: citations/feng-2022-tubb4b-spermatogonia-proliferation.md
- PMID:37448631 Clinical, genetic, and structural characterization of a novel TUBB4B tubulinopathy. (2023 Sep). https://pubmed.ncbi.nlm.nih.gov/37448631/ evidence: citations/mcfadden-2023-clinical-genetic.md
- PMID:38031972 Tubb4b is required for multi-ciliogenesis in the mouse. (2024 Jan). https://pubmed.ncbi.nlm.nih.gov/38031972/ evidence: citations/sewell-2024-tubb4b-multiciliogenesis-mouse.md
- PMID:38662826 Ciliopathy patient variants reveal organelle-specific functions for TUBB4B in axonemal microtubules. (2024 Apr 26). https://pubmed.ncbi.nlm.nih.gov/38662826/ evidence: citations/dodd-2024-tubb4b-ciliopathy-axonemal.md
- PMID:38719929 Comprehensive analysis of two hotspot codons in the TUBB4B gene and associated phenotypes. (2024 May 08). https://pubmed.ncbi.nlm.nih.gov/38719929/ evidence: citations/bodenbender-2024-comprehensive-analysis.md
- PMID:39244620 TUBB4B is essential for the expansion of differentiating spermatogonia. (2024 Sep 07). https://pubmed.ncbi.nlm.nih.gov/39244620/ evidence: citations/sanzhaeva-2024-tubb4b-spermatogonia.md
- PMID:39277687 TUBB4B is essential for the cytoskeletal architecture of cochlear supporting cells and motile cilia development. (2024 Sep 14). https://pubmed.ncbi.nlm.nih.gov/39277687/ evidence: citations/sanzhaeva-2024-tubb4b-cochlear-supporting-cells.md
- PMID:39515407 R391 human dominant mutation does not affect TubB4b localization and sensory hair cells structure in zebrafish inner ear and lateral line. (2025 Jan). https://pubmed.ncbi.nlm.nih.gov/39515407/ evidence: citations/smaili-2025-tubb4b-zebrafish-hair-cells.md
- PMID:39876836 A Novel Variant in TUBB4B Causes Progressive Cone-Rod Dystrophy and Early Onset Sensorineural Hearing Loss. (2025 Feb). https://pubmed.ncbi.nlm.nih.gov/39876836/ evidence: citations/scarpato-2025-novel-variant.md
- PMID:40256034 The first Chinese case with LCAEOD syndrome caused by mutation of TUBB4B gene. (2025 Apr 18 (Int J Ophthalmol 2025;18(4):753-756)). https://pmc.ncbi.nlm.nih.gov/articles/PMC11947535/ evidence: citations/long-2025-first-chinese-lcaeod.md
- PMID:40606475 Mutation of beta-tubulin 4B gene (TUBB4B) causes autosomal dominant retinitis pigmentosa with sensorineural hearing loss in a multigenerational family. (2025). https://pubmed.ncbi.nlm.nih.gov/40606475/ evidence: citations/gregoryevans-2025-mutation-beta.md
- PMID:40725402 Phenotypic and Genotypic Characterization of 171 Patients with Syndromic Inherited Retinal Diseases Highlights the Importance of Genetic Testing for Accurate Clinical Diagnosis. (2025 Jun 26). https://pubmed.ncbi.nlm.nih.gov/40725402/ evidence: citations/kulyamzin-2025-phenotypic-genotypic.md
- PMID:41057290 A novel missense TUBB4B variant outside of the canonical hotspot is associated with cone-rod dystrophy and sensorineural hearing loss. (2025 Dec). https://pubmed.ncbi.nlm.nih.gov/41057290/ evidence: citations/cao-2025-novel-missense.md
- PMID:41126390 Late diagnosis of Heimler syndrome and review of the genetic and phenotypic spectrum. (2026 Feb). https://pubmed.ncbi.nlm.nih.gov/41126390/ evidence: citations/theunis-2026-late-diagnosis-heimler.md
- PMID:41459724 Screening the composition of tubulin isotypes reveals the most abundant TUBB4B for ciliary polarity in ependymal cells. (2026 Jul). https://pubmed.ncbi.nlm.nih.gov/41459724/ evidence: citations/liu-2026-tubulin-isotypes-ependymal-cilia.md
- PMID:41592247 A Spectrum of Severity of a Unifying Retinal Phenotype in TUBB4B-Associated Inherited Retinal Degeneration. (2026 Jan 22). https://pubmed.ncbi.nlm.nih.gov/41592247/ evidence: citations/zhang-2026-tubb4b-retinal-phenotype.md
- PMID:41847015 A spatial and temporal atlas of tubulin isotype expression during neural crest EMT. (2026 Mar 06). https://pubmed.ncbi.nlm.nih.gov/41847015/ evidence: citations/echeverria-2026-tubulin-isotype-atlas-neural-crest.md
- PMID:41943837 CFAP251 Deficiency Induces Male Infertility and PCD-like Ciliary Defects by Disrupting TUBB4B and SLC25A4 Recruitment in Humans and Mice. (2026). https://pubmed.ncbi.nlm.nih.gov/41943837/ evidence: citations/liu-2026-cfap251-tubb4b-infertility.md
- PMID:42020935 Multicenter Natural History Study and Long-Term Cochlear Implant Outcomes in Usher Syndrome Subtypes. (2026). https://pubmed.ncbi.nlm.nih.gov/42020935/ evidence: citations/krumpoeck-2026-multicenter-natural.md
- PMID:42275208 A spatial and temporal atlas of tubulin isotype gene expression during vertebrate embryonic development. (2026 Aug). https://pubmed.ncbi.nlm.nih.gov/42275208/ evidence: citations/echeverria-2026-tubulin-isotype-atlas-embryo.md
- PMID:42472967 Cochlear implantation in deafblind patients: a systematic review and meta-analysis. (2026 Sep). https://pubmed.ncbi.nlm.nih.gov/42472967/ evidence: citations/sobhy-2026-cochlear-implantation.md
- PMID:9663233 Alström syndrome. Report of 22 cases and literature review. (1998 Jul). https://pubmed.ncbi.nlm.nih.gov/9663233/ evidence: citations/russell-eggitt-1998-alstrom-syndrome.md
- ClinVar:VCV000492938 ClinVar VCV000492938 NM_006088.6(TUBB4B):c.1172G>A (p.Arg391His) and VCV000492939 NM_006088.6(TUBB4B):c.1171C>T (p.Arg391Cys) - ClinVar esummary records (last evaluated 2022/02/15 (p.Arg391His) and 2025/01/17 (p.Arg391Cys)). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=492938,492939&retmode=json evidence: citations/clinvar-tubb4b-r391.md
- ClinVar:VCV000492939 ClinVar VCV000492938 NM_006088.6(TUBB4B):c.1172G>A (p.Arg391His) and VCV000492939 NM_006088.6(TUBB4B):c.1171C>T (p.Arg391Cys) - ClinVar esummary records (last evaluated 2022/02/15 (p.Arg391His) and 2025/01/17 (p.Arg391Cys)). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=492938,492939&retmode=json evidence: citations/clinvar-tubb4b-r391.md
- ClinicalTrials:search-TUBB4B ClinicalTrials.gov search results for TUBB4B, Leber congenital amaurosis, and LCA with hearing loss (retrieved 2026-12-03) (retrieved 2026-12-03). https://clinicaltrials.gov/api/v2/studies?query.term=TUBB4B&countTotal=true&pageSize=100 ; https://clinicaltrials.gov/api/v2/studies?query.cond=Leber+congenital+amaurosis&countTotal=true&pageSize=100 ; https://clinicaltrials.gov/api/v2/studies?query.term=Leber+congenital+amaurosis+hearing+loss&countTotal=true&pageSize=100 ; https://clinicaltrials.gov/api/v2/studies?query.term=TUBB4B+OR+TUBB4A+OR+Leber+congenital+amaurosis+deafness&countTotal=true&pageSize=100 evidence: citations/clinicaltrials-2026-search-tubb4b.md
- Ensembl:ENSG00000188229 gnomAD v4 gene constraint for TUBB4B (ENSG00000188229, GRCh38) - gnomAD API JSON, plus variant-list summary (gnomAD v4 (GraphQL API response; release date not stated)). https://gnomad.broadinstitute.org/api evidence: citations/gnomad-tubb4b.md
- GeneID:10383 NCBI Gene 10383 TUBB4B (esummary, Homo sapiens) (not stated in record). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=10383&retmode=json evidence: citations/ncbi-gene-10383-tubb4b.md
- HGNC:20771 HGNC:20771 TUBB4B (tubulin beta 4B class IVb) - HGNC gene record (REST fetch) (approved 2005-11-03 (date_approved_reserved field)). https://rest.genenames.org/fetch/symbol/TUBB4B evidence: citations/hgnc-20771-tubb4b.md
- HPA:TUBB4B The Human Protein Atlas - TUBB4B (search_download.php, columns g,scl,rnascas,rnats,rnatsm,rnatcsm,rnascd,rnatcd; retrieved) (undated database record (retrieved 2026-12-03)). https://www.proteinatlas.org/api/search_download.php?search=TUBB4B&format=json&columns=g,rnatcd,rnascd,rnatsm,rnatcsm&compress=no evidence: citations/hpa-tubb4b.md
- HPO:OMIM-617879 HPO disease annotations for OMIM:617879 Leber congenital amaurosis with early-onset deafness (HPO release 2026-09-02). https://ontology.jax.org/api/network/annotation/OMIM:617879; phenotype.hpoa (https://github.com/obophenotype/human-phenotype-ontology/releases/latest/download/phenotype.hpoa) evidence: citations/hpo-omim-617879.md
- ICD-10:H35.5 Orphadata cross-referencing record for ORPHA:65 Leber congenital amaurosis (external mappings) (2026-06-23 (Date field of record)). https://api.orphadata.com/rd-cross-referencing/orphacodes/65 evidence: citations/orphadata-orpha-65-leber-congenital-amaurosis.md
- ICD-11:9B70 Orphadata cross-referencing record for ORPHA:65 Leber congenital amaurosis (external mappings) (2026-06-23 (Date field of record)). https://api.orphadata.com/rd-cross-referencing/orphacodes/65 evidence: citations/orphadata-orpha-65-leber-congenital-amaurosis.md
- MONDO:0060650 Leber congenital amaurosis with early-onset deafness (MONDO_0060650) - Monarch/OLS record (current release (not stated)). https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0060650 evidence: citations/mondo-0060650-lcaeod.md
- MeSH:D057130 Leber Congenital Amaurosis - MeSH Descriptor Data (2027 (MeSH descriptor data page as retrieved)). https://meshb.nlm.nih.gov/record/ui?ui=D057130 evidence: citations/mesh-d057130-leber-congenital-amaurosis.md
- MedGen:1646810 Leber congenital amaurosis with early-onset deafness - MedGen CUI C4693498 (UID 1646810) (current (not stated)). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=medgen&id=1646810&retmode=json evidence: citations/medgen-1646810-lcaeod.md
- MedlinePlus:leber-congenital-amaurosis Leber congenital amaurosis: MedlinePlus Genetics (not stated in retrieved text). https://medlineplus.gov/genetics/condition/leber-congenital-amaurosis/ evidence: citations/medlineplus-lca-genetics.md
- NCBIGene:227613 Tubb4b tubulin, beta 4B class IVB [Mus musculus] - NCBI Gene ID 227613 (mouse ortholog of TUBB4B) (accessed 2026-12-03 (record content as returned by NCBI E-utilities esummary/efetch)). https://www.ncbi.nlm.nih.gov/gene/227613 evidence: citations/ncbi-gene-227613-tubb4b-mouse.md
- OMIM:602660 HGNC:20771 TUBB4B (tubulin beta 4B class IVb) - HGNC gene record (REST fetch) (approved 2005-11-03 (date_approved_reserved field)). https://rest.genenames.org/fetch/symbol/TUBB4B evidence: citations/hgnc-20771-tubb4b.md
- OMIM:617879 Entry - #617879 - LEBER CONGENITAL AMAUROSIS WITH EARLY-ONSET DEAFNESS; LCAEOD - OMIM (not stated in retrieved text). https://www.omim.org/entry/617879 evidence: citations/omim-617879.md
- ORPHA:65 Orphadata cross-referencing record for ORPHA:65 Leber congenital amaurosis (external mappings) (2026-06-23 (Date field of record)). https://api.orphadata.com/rd-cross-referencing/orphacodes/65 evidence: citations/orphadata-orpha-65-leber-congenital-amaurosis.md
- UniProt:P68371 UniProtKB/Swiss-Prot P68371 TBB4B_HUMAN Tubulin beta-4B chain (TUBB4B) - UniProt flat-file entry (header lines, sequence omitted) (entry version 198; last annotation update 2026-11-04). https://rest.uniprot.org/uniprotkb/P68371.txt evidence: citations/uniprot-p68371-tubb4b.md
- gnomAD:TUBB4B gnomAD v4 gene constraint for TUBB4B (ENSG00000188229, GRCh38) - gnomAD API JSON, plus variant-list summary (gnomAD v4 (GraphQL API response; release date not stated)). https://gnomad.broadinstitute.org/api evidence: citations/gnomad-tubb4b.md


## Artifacts

- [PLAN.md](Leber_Congenital_Amaurosis_with_Early-Onset_Deafness-deep-research-claude_managed_artifacts/PLAN.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 42 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 117 |
| Quoted claims found in source | 71 |
| Quoted claims **not** found in source | 46 |
| Quoted claims with nothing to check against | 12 |
| References weighed for topical relevance | 42 |
| On topic | 25 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:29198720` *(abstract only)*: "We identified five individuals from four families with a previously unreported association of LCA and early-onset SHL"
  - closest text in source: "Using exome sequencing in a multiplex family and three simplex case subjects with an atypical association of LCA with early-onset hearing loss, we identified two heterozygous mutations affecting Arg391 in β-tubulin 4B isotype-encoding (TUBB4B)"
- `PMID:29198720` *(abstract only)*: "which is atypical in LCA-type 2"
  - closest text in source: "Using exome sequencing in a multiplex family and three simplex case subjects with an atypical association of LCA with early-onset hearing loss, we identified two heterozygous mutations affecting Arg391 in β-tubulin 4B isotype-encoding (TUBB4B)"
- `PMID:29198720` *(abstract only)*: "a previously unreported autosomal-dominant syndrome manifesting as early-onset and severe photoreceptor and cochlear cell loss."
  - closest text in source: "Using exome sequencing in a multiplex family and three simplex case subjects with an atypical association of LCA with early-onset hearing loss, we identified two heterozygous mutations affecting Arg391 in β-tubulin 4B isotype-encoding (TUBB4B)"
- `PMID:29198720` *(abstract only)*: "It is likely that the mutation occurred by the spontaneous deamination of the methylated versions of these cytosines"
  - Text part not found as substring: 'It is likely that the mutation occurred by the spontaneous deamination of the methylated versions of these cytosines' (note: only abstract available for PMID:29198720, full text may contain this excerpt)
- `PMID:29198720` *(abstract only)*: "Segregation analysis confirmed the de novo status of the mutation in families 3 and 4 and dominant transmission in families 1 and 2."
  - closest text in source: "Functional analysis in cultured cells overexpressing FLAG-tagged wild-type or mutant TUBB4B as well as in primary skin-derived fibroblasts showed that the mutant TUBB4B is able to fold, form αβ-heterodimers, and co-assemble into the endogenous MT lattice"
- `PMID:29198720` *(abstract only)*: "the correlation between mosaic ratio and disease expression"
  - closest text in source: "Our findings provide a link between sensorineural disease and anomalies in MT behavior and describe a syndromic LCA unrelated to ciliary dysfunction"
- `PMID:29198720` *(abstract only)*: "diagnosed from birth to age 8 years regardless of the mutation"
  - Text part not found as substring: 'diagnosed from birth to age 8 years regardless of the mutation' (note: only abstract available for PMID:29198720, full text may contain this excerpt)
- `PMID:29198720` *(abstract only)*: "presented with retinal disease consistent with the rod-cone dystrophy subtype of LCA or LCA-type 2"
  - closest text in source: "Our findings provide a link between sensorineural disease and anomalies in MT behavior and describe a syndromic LCA unrelated to ciliary dysfunction"
- `PMID:29198720` *(abstract only)*: "All individuals had high hypermetropia, which is atypical in LCA-type 2."
  - closest text in source: "Using exome sequencing in a multiplex family and three simplex case subjects with an atypical association of LCA with early-onset hearing loss, we identified two heterozygous mutations affecting Arg391 in β-tubulin 4B isotype-encoding (TUBB4B)"
- `PMID:29198720` *(abstract only)*: "her photopic and scotopic electroretinograms (ERGs) were normal"
  - closest text in source: "However, the dynamics of growing MTs were consistently altered, showing that the mutations have a significant dampening impact on normal MT growth"
- `PMID:29198720` *(abstract only)*: "Hearing defects were diagnosed from birth to age 8 years regardless of the mutation"
  - closest text in source: "Using exome sequencing in a multiplex family and three simplex case subjects with an atypical association of LCA with early-onset hearing loss, we identified two heterozygous mutations affecting Arg391 in β-tubulin 4B isotype-encoding (TUBB4B)"
- `PMID:29198720` *(abstract only)*: "diminished MT growth rates"
  - Text part not found as substring: 'diminished MT growth rates' (note: only abstract available for PMID:29198720, full text may contain this excerpt)
- `PMID:29198720` *(abstract only)*: "spontaneous deamination of the methylated versions of these cytosines"
  - Text part not found as substring: 'spontaneous deamination of the methylated versions of these cytosines' (note: only abstract available for PMID:29198720, full text may contain this excerpt)
- `PMID:39244620` *(abstract only)*: "suggesting defects at later stages and a dominant negative effect"
  - closest text in source: "Our findings demonstrate that a lack of β4B-tubulin leads to defects in the initial stages of spermatogenesis"
- `PMID:29198720` *(abstract only)*: "the correlation between mosaic ratio and disease expression"
  - closest text in source: "Our findings provide a link between sensorineural disease and anomalies in MT behavior and describe a syndromic LCA unrelated to ciliary dysfunction"
- `PMID:37448631` *(abstract only)*: "did not perform experiments to verify whether our patient's microtubular network is indeed malformed"
  - closest text in source: "In addition to hearing loss and hyperopia without retinal abnormalities, our proband presented with two phenotypes of unknown genetic etiology, i.e., renal tubular Fanconi Syndrome (FS) and hypophosphatemic rickets (HR)"
- `PMID:29198720` *(abstract only)*: "the low relative expression of tubb4b in the cochlea questions the existence of a universal correlation between tissue-specific expression and phenotypic disease"
  - closest text in source: "Functional analysis in cultured cells overexpressing FLAG-tagged wild-type or mutant TUBB4B as well as in primary skin-derived fibroblasts showed that the mutant TUBB4B is able to fold, form αβ-heterodimers, and co-assemble into the endogenous MT lattice"
- `PMID:29198720` *(abstract only)*: "from birth to age 8 years"
  - Text part not found as substring: 'from birth to age 8 years' (note: only abstract available for PMID:29198720, full text may contain this excerpt)
- `PMID:39277687` *(abstract only)*: "specifically expressed in photoreceptors"
  - Text part not found as substring: 'specifically expressed in photoreceptors' (note: only abstract available for PMID:39277687, full text may contain this excerpt)
- `PMID:29198720` *(abstract only)*: "Hearing defects were diagnosed from birth to age 8 years regardless of the mutation"
  - closest text in source: "Using exome sequencing in a multiplex family and three simplex case subjects with an atypical association of LCA with early-onset hearing loss, we identified two heterozygous mutations affecting Arg391 in β-tubulin 4B isotype-encoding (TUBB4B)"
- `PMID:29198720` *(abstract only)*: "early-onset and severe photoreceptor and cochlear cell loss"
  - closest text in source: "Using exome sequencing in a multiplex family and three simplex case subjects with an atypical association of LCA with early-onset hearing loss, we identified two heterozygous mutations affecting Arg391 in β-tubulin 4B isotype-encoding (TUBB4B)"
- `PMID:29198720` *(abstract only)*: "confirmed the de novo status of the mutation in families 3 and 4 and dominant transmission in families 1 and 2"
  - Text part not found as substring: 'confirmed the de novo status of the mutation in families 3 and 4 and dominant transmission in families 1 and 2' (note: only abstract available for PMID:29198720, full text may contain this excerpt)
- `PMID:29198720` *(abstract only)*: "her photopic and scotopic electroretinograms (ERGs) were normal"
  - closest text in source: "However, the dynamics of growing MTs were consistently altered, showing that the mutations have a significant dampening impact on normal MT growth"
- `PMID:29198720` *(abstract only)*: "the correlation between mosaic ratio and disease expression"
  - closest text in source: "Our findings provide a link between sensorineural disease and anomalies in MT behavior and describe a syndromic LCA unrelated to ciliary dysfunction"
- `PMID:29198720` *(abstract only)*: "diagnosed from birth to age 8 years regardless of the mutation"
  - Text part not found as substring: 'diagnosed from birth to age 8 years regardless of the mutation' (note: only abstract available for PMID:29198720, full text may contain this excerpt)
- `PMID:29198720` *(abstract only)*: "the spontaneous deamination of the methylated versions of these cytosines"
  - Text part not found as substring: 'the spontaneous deamination of the methylated versions of these cytosines' (note: only abstract available for PMID:29198720, full text may contain this excerpt)
- `PMID:29198720` *(abstract only)*: "All individuals had high hypermetropia, which is atypical in LCA-type 2."
  - closest text in source: "Using exome sequencing in a multiplex family and three simplex case subjects with an atypical association of LCA with early-onset hearing loss, we identified two heterozygous mutations affecting Arg391 in β-tubulin 4B isotype-encoding (TUBB4B)"
- `PMID:29198720` *(abstract only)*: "her photopic and scotopic electroretinograms (ERGs) were normal"
  - closest text in source: "However, the dynamics of growing MTs were consistently altered, showing that the mutations have a significant dampening impact on normal MT growth"
- `PMID:29198720` *(abstract only)*: "diagnosed from birth to age 8 years regardless of the mutation"
  - Text part not found as substring: 'diagnosed from birth to age 8 years regardless of the mutation' (note: only abstract available for PMID:29198720, full text may contain this excerpt)
- `PMID:29198720` *(abstract only)*: "confirmed the de novo status of the mutation in families 3 and 4 and dominant transmission in families 1 and 2"
  - Text part not found as substring: 'confirmed the de novo status of the mutation in families 3 and 4 and dominant transmission in families 1 and 2' (note: only abstract available for PMID:29198720, full text may contain this excerpt)
- `PMID:29198720` *(abstract only)*: "the correlation between mosaic ratio and disease expression"
  - closest text in source: "Our findings provide a link between sensorineural disease and anomalies in MT behavior and describe a syndromic LCA unrelated to ciliary dysfunction"
- `PMID:29198720` *(abstract only)*: "early-onset and severe photoreceptor and cochlear cell loss"
  - closest text in source: "Using exome sequencing in a multiplex family and three simplex case subjects with an atypical association of LCA with early-onset hearing loss, we identified two heterozygous mutations affecting Arg391 in β-tubulin 4B isotype-encoding (TUBB4B)"
- `PMID:29198720` *(abstract only)*: "no means exist to prevent photoreceptor loss in individuals with TUBB4B"
  - closest text in source: "Using exome sequencing in a multiplex family and three simplex case subjects with an atypical association of LCA with early-onset hearing loss, we identified two heterozygous mutations affecting Arg391 in β-tubulin 4B isotype-encoding (TUBB4B)"
- `PMID:29198720` *(abstract only)*: "Currently, no means exist to prevent photoreceptor loss in individuals with TUBB4B"
  - closest text in source: "Using exome sequencing in a multiplex family and three simplex case subjects with an atypical association of LCA with early-onset hearing loss, we identified two heterozygous mutations affecting Arg391 in β-tubulin 4B isotype-encoding (TUBB4B)"
- `PMID:32500103` *(abstract only)*: "The decision on whether PGT-M is permitted for cases of a de novo pathogenic variant(s) in a child may vary depending on local regulations."
  - closest text in source: "Furthermore, some specific recommendations are formulated for special cases, including de novo pathogenic variants, consanguineous couples, HLA typing, exclusion testing and disorders caused by pathogenic variants in the mitochondrial DNA"
- `PMID:29198720` *(abstract only)*: "diagnosed from birth to age 8 years regardless of the mutation"
  - Text part not found as substring: 'diagnosed from birth to age 8 years regardless of the mutation' (note: only abstract available for PMID:29198720, full text may contain this excerpt)
- `PMID:29198720` *(abstract only)*: "Currently, no means exist to prevent photoreceptor loss in individuals with TUBB4B"
  - closest text in source: "Using exome sequencing in a multiplex family and three simplex case subjects with an atypical association of LCA with early-onset hearing loss, we identified two heterozygous mutations affecting Arg391 in β-tubulin 4B isotype-encoding (TUBB4B)"
- `PMID:32500103` *(abstract only)*: "it is important to thoroughly counsel the couple with regards to the possibility of recurrence"
  - Text part not found as substring: 'it is important to thoroughly counsel the couple with regards to the possibility of recurrence' (note: only abstract available for PMID:32500103, full text may contain this excerpt)
- `PMID:32500103` *(abstract only)*: "it is mandatory to include mutation detection in the test strategy"
  - Text part not found as substring: 'it is mandatory to include mutation detection in the test strategy' (note: only abstract available for PMID:32500103, full text may contain this excerpt)
- `PMID:32500103` *(abstract only)*: "not applicable in case of de novo pathogenic variant(s) for couples without previous pregnancies"
  - closest text in source: "Furthermore, some specific recommendations are formulated for special cases, including de novo pathogenic variants, consanguineous couples, HLA typing, exclusion testing and disorders caused by pathogenic variants in the mitochondrial DNA"
- `PMID:32500103` *(abstract only)*: "The decision on whether PGT-M is permitted for cases of a de novo pathogenic variant(s) in a child may vary depending on local regulations."
  - closest text in source: "Furthermore, some specific recommendations are formulated for special cases, including de novo pathogenic variants, consanguineous couples, HLA typing, exclusion testing and disorders caused by pathogenic variants in the mitochondrial DNA"
- `PMID:39277687` *(abstract only)*: "Tubb4b−/− mice faithfully phenocopies hearing phenotypes but fails to recapitulate the vision loss that is seen in patients with TUBB4B mutations"
  - closest text in source: "Our findings illustrate the essential roles of TUBB4B in hearing but not in vision in mice, highlighting the distinct functions of tubulin isotypes in different sensory systems."
- `PMID:38031972` *(abstract only)*: "Tubb4a deletion did not disrupt cilia"
  - closest text in source: "Deletion of Tubb4b resulted in striking structural defects within the axonemes of multi-cilia, without affecting primary cilia"
- `PMID:39277687` *(abstract only)*: "encountered significant challenges in breeding R391H and R391C colonies beyond the founder mouse (F0 generation) and F1 generation, respectively"
  - closest text in source: "Using a Tubb4b knockout mouse model, our findings demonstrate that TUBB4B is essential for hearing"
- `PMID:29198720` *(abstract only)*: "diminished MT growth rates"
  - Text part not found as substring: 'diminished MT growth rates' (note: only abstract available for PMID:29198720, full text may contain this excerpt)
- `PMID:39277687` *(abstract only)*: "specifically expressed in photoreceptors"
  - Text part not found as substring: 'specifically expressed in photoreceptors' (note: only abstract available for PMID:39277687, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:40256034`: "absent from her parents, sister"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:40256034`: "suggesting heterogeneity in the clinical phenotype and severity among patients"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:40256034`: "heterogeneity in the clinical phenotype and severity among patients"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:40256034`: "PS2, PS3, PS4, PM2, PP2, PP3, PP4"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:40256034`: "suggesting it may be a potential hotspot"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:40256034`: "heterogeneity in the clinical phenotype and severity among patients"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:40256034`: "has been identified in all cases of LCAEOD related to TUBB4B mutations, suggesting it may be a potential hotspot"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:40256034`: "diverse ethnic backgrounds"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:40256034`: "abnormal fovea, disappeared ellipsoid zone, and reserved retinal epiretinal membrane at the macula"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:40256034`: "has been identified in all cases of LCAEOD related to TUBB4B mutations, suggesting it may be a potential hotspot"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:40256034`: "Without genetic testing, doctors would often mistake LCAEOD, characterized by pigmentary retinopathy and hearing loss for Usher syndrome or other multisystem syndromes."
  - Reference resolved but exposes no abstract or full text to search
- `PMID:40256034`: "did not show any suspicious variants in the reported genes for independently LCA, SHL and Usher syndrome"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 61 |
| Resolved | 48 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 13 |
| Terms whose name was checked | 18 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 17 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0060650` (15 mentions) - the report calls it "MONDO", "Cross-reference from MONDO"; MONDO calls it **Leber congenital amaurosis with early-onset deafness**
- `MedGen:1646810` (8 mentions) - the report calls it "CUI C4693498"; MedGen calls it **Acute abdomen**
- `DOID:0112240` (1 mention) - the report calls it "DOID"; DOID calls it **Leber congenital amaurosis with early-onset deafness**
- `HP:0000407` (3 mentions) - the report calls it "HPO:OMIM-617879"; HP calls it **Sensorineural hearing impairment**
- `HP:0008499` (3 mentions) - the report calls it "HPO:OMIM-617879"; HP calls it **High hypermetropia**
- `HP:0007663` (2 mentions) - the report calls it "HPO:OMIM-617879"; HP calls it **Reduced visual acuity**
- `HP:0000639` (1 mention) - the report calls it "HPO:OMIM-617879"; HP calls it **Nystagmus**
- `HP:0000613` (1 mention) - the report calls it "HPO:OMIM-617879"; HP calls it **Photophobia**
- `HP:0007814` (2 mentions) - the report calls it "HPO:OMIM-617879"; HP calls it **Retinal pigment epithelial mottling**
- `HP:0500087` (2 mentions) - the report calls it "HPO:OMIM-617879"; HP calls it **Peripapillary atrophy**
- `HP:0000512` (1 mention) - the report calls it "suggested"; HP calls it **Abnormal electroretinogram**
- `HP:0000006` (2 mentions) - the report calls it "HPO:OMIM-617879"; HP calls it **Autosomal dominant inheritance**
- `CL:0000202` (2 mentions) - the report calls it "suggested"; CL calls it **auditory hair cell**
- `CL:0005012` (2 mentions) - the report calls it "suggested"; CL calls it **multiciliated epithelial cell**
- `CL:0000065` (2 mentions) - the report calls it "suggested"; CL calls it **ependymal cell**
- `CL:0000630` (1 mention) - the report calls it "suggested; no specific pillar or Deiters' ID is suggested here"; CL calls it **supporting cell**
- `CL:0000020` (1 mention) - the report calls it "suggested"; CL calls it **spermatogonium**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003621` (2 mentions) - the report calls it "juvenile onset", "juvenile"; HP calls it **Juvenile onset**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0060650` - called "MONDO", "Cross-reference from MONDO"
- `OMIM:617879` - called "an autosomal dominant syndrome manifesting as early-onset and severe photoreceptor and cochlear cell loss", "OMIM", "Cross-reference in MONDO and in the OMIM clinical synopsis", "ORPHA: 65; DO: 0112240; MONDO: 0060650", "was consistent with autosomal recessive inheritance", "4 families in which 5 affected individuals exhibited early-onset retinal degeneration and hearing loss", "heterozygous mutation in the TUBB4B gene", "Analysis of an in-house whole-exome sequencing database identified 3 more probands with LCAEOD and mutations in TUBB4B", "occurred de novo or were inherited from a mosaic parent"
- `ORPHA:65` - called "Orphanet", "parent LCA, not LCAEOD-specific", "ORPHAcode is broader than the targeted code used to represent it", "Parent-level synonym: Amaurosis congenita of Leber"
- `ClinVar:VCV000492938` - called "Pathogenic/Likely pathogenic, VCV000492938, SCV000692453", "criteria provided, multiple submitters, no conflicts"
- `HP:0003621` - called "juvenile onset", "juvenile"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `GeneID`, `UMLS`, `GARD`, `ORPHA`, `ClinVar`, `UniProt`, `NCBIGene`, `MGI`.
