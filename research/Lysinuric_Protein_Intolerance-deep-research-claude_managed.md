---
provider: claude_managed
model: claude-opus-5-5
cached: false
start_time: '2026-12-03T13:51:09.470649'
end_time: '2026-12-03T14:10:18.495564'
duration_seconds: 1149.02
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Lysinuric protein intolerance
  mondo_id: MONDO:0009109
  category: Mendelian
  causal_genes: SLC7A7
  omim_id: OMIM:222700
  synonyms: LPI; hyperdibasic aminoaciduria; hyperdibasic aminoaciduria type 2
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
  session_id: sesn_014fXwqw5QvW94eN5qs1vZKv
  agent_id: agent_014QKnt2c3fVQLMzhikgFBPw
  agent_version: 1
  environment_id: env_01TXnfP2yEnQ4mfZYM9Jft1X
  retriever_model: claude-haiku-5-5
  writer_model: claude-sonnet-5-5
  stop_reason: end_turn
  outcome_result: satisfied
  workflow_runs: 3
  tool_calls: 55
  outcome_iterations: 1
  grader_explanation: "An independent grader found all criteria met:\n\n- Research\
    \ report on Lysinuric protein intolerance (REPORT.md + PLAN.md + citations/) meets\
    \ the rubric (met): I checked the files directly. Evidence: there are 178 files\
    \ in citations/, about 95 sources each with a findings card. The bodies I sampled\
    \ are retrieved source text (PubMed abstracts with metadata, plus full texts and\
    \ database excerpts), not summaries. Identifiers match source_url, for example\
    \ PMID:43104293 \u2192 pubmed/43104293 and PMID:26122628 \u2192 K\xE4rki 2016.\
    \ Traceability: the agent's check script found 90 cited IDs with 0 missing and\
    \ 184 quotations with 0 mismatches. Every PMID-bearing evidence file is cited\
    \ in the report. Alignment: I spot-checked about 10 numeric claims against their\
    \ evidence bodies and all matched, including Tanner 2007 (74%/38%/36%, 4 on dialysis),\
    \ K\xE4rki 2016 (56%/53%, ESRD 17%, \u03B22M 90%), Valimahamed-Mitha (10/14, 60%\
    \ died, HRCT findings), Tan 2026 (n=20; 88.9%, 72.2%, ANA 90%, hypocomplementaemia\
    \ 85%, anti-dsDNA 45%), Pitk\xE4nen 2018, Wahrmann (26.6% vs 4.3%, eightfold risk),\
    \ Carpentieri (1:50,000/1:60,000) and Lauteala. The report states where sources\
    \ disagree, including Finnish fractures (register vs Necker), 1/50,000 vs 1/60,000,\
    \ the founder nomenclature (missense vs splice acceptor), founder ages of 2600\
    \ vs >1000 years, the 'only Finland' founder claim vs the Japanese data, and differing\
    \ renal frequencies. Structure: it follows the 15 template sections the question\
    \ requires, opens with an introduction that names SLC7A7 and summarises the main\
    \ findings, and includes HPO/GO/CL/CHEBI/UBERON/NCIT suggestions labelled as uncited.\
    \ The Section 6 causal chain is numbered, branched and tagged demonstrated or\
    \ inferred. It ends with Open Questions and a References list giving identifier,\
    \ citation and evidence file. Coverage: every PLAN sub-question (1\u201310) is\
    \ addressed. Key findings from the sampled cards are included: models (gene-trap,\
    \ Lbu/Bay, Ocn/Prx1 cKO with a negative result, UBC-CreERT2 with PAP in 5/14,\
    \ EPO), zebrafish microglia, TLR results, transplant graft survival and pregnancy\
    \ series. Minor flaws, none serious enough to lower the score: (1) Section 9 says\
    \ 'The cards contain no ... 1/50,000 estimate', which contradicts Section 4 and\
    \ Section 10, where 1:50,000 is cited from PMID:28649527. (2) The prose often\
    \ uses process language ('cards', 'retriever arithmetic', 'the requested Tunisian\
    \ TTCT-deletion designation') rather than review style, and some subsections lean\
    \ on bullets. (3) Ontology IDs are from memory, though they are labelled as such."
  input_tokens: 766
  output_tokens: 507556
  cache_read_input_tokens: 16323935
  web_search_requests: 3
  web_fetch_requests: 0
  list_cost_usd: 5.38
  active_seconds: 3106.5789999999997
  evidence_check:
    evidence_files: 85
    cited_identifiers: 83
    cited_without_evidence: []
    quotes_checked: 110
    quotes_anchored: 110
    unanchored_quotes: []
  repair_rounds: 1
  repair_history:
  - evidence_files: 9
    cited_identifiers: 83
    cited_without_evidence:
    - PMC:PMC10445726
    - PMC:PMC11358835
    - PMC:PMC11776305
    - PMC:PMC2999609
    - PMC:PMC5217205
    - PMC:PMC6862226
    - PMC:PMC7399531
    - PMC:PMC7590902
    - PMC:PMC9331405
    - PMID:10361230
    - PMID:10655553
    - PMID:10831173
    - PMID:10980538
    - PMID:1155480
    - PMID:12450676
    - PMID:12713148
    - PMID:12870174
    - PMID:15280038
    - PMID:15289783
    - PMID:15776427
    - PMID:16423630
    - PMID:16868861
    - PMID:17224331
    - PMID:17376816
    - PMID:17517249
    - PMID:17588131
    - PMID:17764084
    - PMID:20301535
    - PMID:21110863
    - PMID:21308987
    - PMID:21586674
    - PMID:22221392
    - PMID:22402328
    - PMID:24032281
    - PMID:24142278
    - PMID:25335805
    - PMID:25344299
    - PMID:26122628
    - PMID:26608393
    - PMID:28057010
    - PMID:28087478
    - PMID:28649527
    - PMID:30070418
    - PMID:31213652
    - PMID:31653080
    - PMID:32504080
    - PMID:32973110
    - PMID:33134088
    - PMID:34095032
    - PMID:36052112
    - PMID:36223829
    - PMID:37486182
    - PMID:37690181
    - PMID:37835050
    - PMID:37927490
    - PMID:38053936
    - PMID:38444501
    - PMID:38703326
    - PMID:38801286
    - PMID:38831374
    - PMID:38910857
    - PMID:39293417
    - PMID:39802587
    - PMID:39881295
    - PMID:39894503
    - PMID:40834544
    - PMID:41337869
    - PMID:42404602
    - PMID:42778902
    - PMID:43104293
    - PMID:5146580
    - PMID:8163273
    - PMID:9887380
    - PMID:9931537
    quotes_checked: 110
    quotes_anchored: 25
citation_count: 83
reference_validation:
  total_references: 83
  verified: 83
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 110
  quotes_valid: 107
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:39881295
  - PMID:38910857
  - PMID:37486182
  relevance_assessed: 83
  on_topic: 64
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 101
  verified: 87
  not_found: 0
  obsolete: 1
  unverifiable: 13
  confabulation_rate: 0.0
  labels_checked: 4
  labels_matching: 1
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0009109
    reported_labels:
    - MONDO
    ontology_label: lysinuric protein intolerance
  - term_id: MESH:C562687
    reported_labels:
    - LPI
    ontology_label: bevonium
  - term_id: HP:0011968
    reported_labels:
    - 'protein-specific term: ID to be confirmed'
    ontology_label: Feeding difficulties
  obsolete_terms:
  - term_id: GO:0015809
    ontology_label: GO_0015809
    replaced_by: GO:1903826
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - NCBIGene
  - MIM
  - NC_000014.9
  - OMIA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  claude_managed: 1
artifacts:
- filename: PLAN.md
  path: Lysinuric_Protein_Intolerance-deep-research-claude_managed_artifacts/PLAN.md
  media_type: text/plain
  source: claude_managed
  data_storage_id: file_01SoaCXSPdWkP7q4hZojVdK5
  description: null
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Lysinuric protein intolerance
- **MONDO ID:** MONDO:0009109 (if available)
- **Causal gene(s):** SLC7A7
- **OMIM:** OMIM:222700
- **Synonyms:** LPI; hyperdibasic aminoaciduria; hyperdibasic aminoaciduria type 2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Lysinuric protein intolerance** covering all of the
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

# Lysinuric Protein Intolerance (LPI; MONDO:0009109; OMIM:222700) — Disease Characteristics Review

## Introduction and Scope

**Target disease and interpretation.** This review covers **lysinuric protein intolerance (LPI)**, MONDO:0009109, OMIM:222700 (ORPHA:470), an autosomal recessive disorder of cationic amino acid transport caused by biallelic pathogenic variants in **SLC7A7** (HGNC:11065; NCBI Gene 9056; chromosome 14q11.2). SLC7A7 encodes y+LAT1, the light chain of the system y+L heterodimeric transporter (partnered with SLC3A2/4F2hc) [PMID:10080182; PMID:10080183]. Synonyms are LPI, hyperdibasic aminoaciduria and hyperdibasic aminoaciduria type 2. The disease is distinct from hyperdibasic aminoaciduria type 1 (OMIM 222690) and from cystinuria (SLC3A1/SLC7A9). We followed the identifiers given in the request throughout. The report follows the 15-section template of the research question. It is meant to populate a knowledge-base entry, so it suggests ontology terms (HPO, GO, CL, UBERON, CHEBI, NCIT); these were added by the writing agents from general knowledge and should be checked against the ontologies before use. Each factual claim cites a PMID or a database identifier, and every quotation is copied verbatim from the saved source text in `citations/`.

**How the evidence was assembled.** Two rounds of retrieval saved about 95 source records: PubMed abstracts and PMC/Europe PMC full texts, plus OMIM, Orphanet, MeSH, ClinVar, gnomAD, HGNC/UniProt, NCBI Gene and OMIA records. Each record has a findings card with verbatim quotes. The evidence is mostly human clinical: case series, a few cohorts and one national register study. It is complemented by mouse and zebrafish models, in vitro cell studies and one cryo-EM structure. LPI is ultra-rare, so the clinical evidence comes from aggregated literature and small cohorts rather than EHR-level patient data. Some sources are 2025–2027 publications as indexed in PubMed. A few PubMed records carry DOIs that do not match their articles, so we cite those by PMID only.

**Main findings.**
- **Cause and mechanism.** LPI results from loss of function of y+LAT1. This impairs basolateral efflux of lysine, arginine and ornithine in polarized epithelia of the intestine and renal proximal tubule. The consequences are dibasic aminoaciduria, low plasma cationic amino acids, functional urea-cycle failure with post-prandial hyperammonaemia, protein aversion and growth failure. A second, largely inferred branch involves non-polarized cells, especially macrophages, and helps explain pulmonary alveolar proteinosis (PAP), haemophagocytic lymphohistiocytosis (HLH) and lupus-like autoimmunity. Mouse data add a renal erythropoietin-deficiency mechanism for anaemia [PMID:39881295; PMID:31653080; PMID:22402328].
- **Genetics.** About 50 SLC7A7 variants had been catalogued by 2011, and ClinVar now holds hundreds of records. Founder alleles are Finnish c.895-2A>T (also written 1181-2A>T; rs146582474) and Japanese p.R410* (northern Iwate). There is no genotype–phenotype correlation: patients homozygous for the same allele vary widely [PMID:21308987; PMID:17764084; PMID:10980538; NCBIGene:9056].
- **Epidemiology.** Prevalence is about 1/60,000 in Finland and Japan (Orphanet; cohort papers also cite 1/50,000 for Finland), and incidence is about 1/57,000 in northern Iwate. Clusters occur in Italy, and series have been reported from Tunisia, Pakistan, China, India and elsewhere. No reliable worldwide figure exists [ORPHA:470; PMID:10980538; PMID:9887380].
- **Phenotype.** Onset is typically after weaning, with vomiting, failure to thrive, hepatosplenomegaly, osteopenia, hypotonia and episodic hyperammonaemic encephalopathy. The disease is now seen as multisystem. Renal disease (proteinuria in 56–74% of Finnish patients, ESKD in about 10–17%), PAP/interstitial lung disease, HLH, humoral immune defects, lupus-like disease and haemostatic abnormalities determine long-term outcome [PMID:28057010; PMID:17517249; PMID:26122628; PMID:9931537; PMID:10361230; PMID:42778902].
- **Prognosis.** A Finnish national register study found cumulative mortality of 26.6% among 56 patients versus 4.3% among 1,120 matched controls, an almost eightfold risk, with bacterial infections prominent among causes of death. In the French Necker cohort, early lung disease was the main predictor of death [PMID:43104293; PMID:28057010].
- **Treatment.** Treatment is supportive. It combines protein restriction, oral L-citrulline (around 100 mg/kg/day), nitrogen scavengers, low-dose lysine, carnitine and micronutrient supplements. Whole-lung lavage and GM-CSF are used for PAP, and corticosteroids, immunosuppression or IVIG for HLH and autoimmunity. Kidney transplantation is feasible, and allogeneic HSCT has been used in isolated HLH cases. No disease-modifying, gene or RNA therapy and no LPI-specific registered clinical trial was identified [PMID:20301535; PMID:38444501; PMID:38831374; PMID:39802587].
- **Animal disease and models.** OMIA records no naturally occurring LPI in animals. Several Slc7a7 mouse models exist: a gene-trap model, CRISPR global knockouts, a tamoxifen-inducible adult knockout and conditional knockouts. A zebrafish slc7a7 mutant also exists. Each recapitulates part of the human phenotype [PMID:17376816; PMID:32504080; PMID:31653080; PMID:32973110].

## 1. Disease Information

### Overview

Lysinuric protein intolerance (LPI; MONDO:0009109) is an autosomal recessive inborn error of cationic (dibasic) amino acid transport. It is caused by homozygous or compound heterozygous variants in the gene **SLC7A7** (HGNC:11065), which encodes y+LAT-1, on chromosome 14q11 [OMIM:222700]. OMIM describes the mechanism as "defective cationic amino acid (CAA) transport at the basolateral membrane of epithelial cells in kidney and intestine" [OMIM:222700]. The y+LAT-1 light chain acts with the heavy chain 4F2hc (CD98) [PMID:10080182]. The classic biochemical picture is renal hyperdiaminoaciduria, especially lysinuria, with impaired urea formation and hyperammonaemia after protein ingestion [PMID:1155480]. Plasma lysine, arginine and ornithine were only "one-third to one-half the normal mean" in the Finnish series [PMID:1155480].

Clinically, the disease "typically presents after an infant is weaned from breast milk or formula" with vomiting, diarrhoea, protein-food aversion, failure to thrive, hepatosplenomegaly and hypotonia [PMID:20301535]. Later complications include osteoporosis, pulmonary alveolar proteinosis, progressive glomerular and proximal tubular kidney disease, cytopenias and an HLH/macrophage-activation-like picture [PMID:20301535]. These complications led reviewers to argue that LPI is a multisystem disease rather than a "relatively benign urea cycle disease" [PMID:22402328]. Phenotypic variability is extreme, even within families, and often causes misdiagnosis or delayed diagnosis [PMID:21308987]. Details of phenotype, mechanism and treatment are covered in other sections.

### Key identifiers

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0009109 | [MONDO:0009109] (listed in ClinVar disease record) |
| OMIM | 222700 (phenotype; gene SLC7A7 = 603593) | [OMIM:222700] |
| Orphanet | ORPHA:470 | [ORPHA:470] |
| ICD-10 | E72.0 | [ORPHA:470] |
| ICD-11 | 5C60.Y | [ORPHA:470] |
| MeSH | C562687 (supplementary concept; maps to "Amino Acid Metabolism, Inborn Errors") | [MESH:C562687] |
| MedGen | C0268647 | [MedGen:C0268647] |
| Gene | SLC7A7; HGNC:11065; NCBIGene:9056; Ensembl ENSG00000155465 | [HGNC:11065], [NCBIGene:9056] |

ClinVar lists MONDO, MedGen, Orphanet and OMIM together as "Identifiers: MONDO: MONDO:0009109; MedGen: C0268647; Orphanet: 470; OMIM: 222700" [MedGen:C0268647]. The Orphanet record gives age of onset as infancy/neonatal and inheritance as autosomal recessive [ORPHA:470]. Suggested HPO term for inheritance: Autosomal recessive inheritance (HP:0000007), an unverified suggestion from general knowledge, not from a source card.

### Synonyms and alternative names

MeSH entry terms are "Dibasic Amino Aciduria II", "Hyperdibasic Aminoaciduria" and "LPI" [MESH:C562687]. The brief also lists hyperdibasic aminoaciduria type 2 as a synonym. OMIM keeps dibasic aminoaciduria I (222690) as a separate entry ("See also dibasic amino aciduria I (222690).") [OMIM:222700]. That condition is not LPI. The 1975 Finnish series stresses that the hepatocyte transport defect "distinguishes LPI from other hyperdibasicaminoacidurias" [PMID:1155480]. Cystinuria is likewise a distinct disorder, and no card describes it.

### Historical first description

OMIM credits Perheentupa and Visakorpi (1965) with the first description: "first described 3 Finnish infants with an inborn error of metabolism characterized by protein intolerance and deficient transport of basic amino acids" [OMIM:222700]. Kekomäki et al. (1967) described 10 children, "including several pairs of sibs" [OMIM:222700]. A genetic study of 10 Finnish families established autosomal recessive inheritance [PMID:5146580]. A 20-patient Finnish clinical series followed in 1975 [PMID:1155480]. The gene was assigned to 14q11 by linkage and identified as SLC7A7 in 1999 by two independent groups, one with Finnish and Spanish patients [PMID:10080182] and one with Italian and Finnish patients [PMID:10080183]. LPI was "initially described in Finland, but has worldwide distribution" [PMID:21308987].

### Basis of the information

This entry is derived from aggregated literature and database resources: OMIM, Orphanet, MeSH, ClinVar and GeneReviews [PMID:20301535]. It also draws on narrative reviews and published case series and cohorts. These include 20 Finnish patients [PMID:1155480], 35 genetically diagnosed Japanese patients [PMID:26865117], six Pakistani children [PMID:36052112] and seven Tunisian children [PMID:38801286]. It does not rest on individual-patient data held by the authors. Variant-level and population-level numbers come from reviews of 130 patients in at least 98 families [PMID:17764084] and 142 patients in 110 families [PMID:21308987].
## 2. Etiology

### Causal factor: biallelic SLC7A7 loss of function

LPI is caused by homozygous or compound heterozygous variants in SLC7A7 (OMIM 603593; 14q11) [OMIM:222700]. The gene was identified in 1999. A Finnish and Spanish study (31 Finnish patients, 1 Spanish patient) concluded "Our data establish that mutations in SLC7A7 cause LPI" [PMID:10080182]. The Spanish patient was a compound heterozygote with a missense allele and a frameshift allele that eliminates "the last one-third of the protein" [PMID:10080182]. In Xenopus oocytes the missense allele "abolishes y+LAT-1 amino-acid transport activity" when co-expressed with 4F2hc (CD98) [PMID:10080182]. This is in vitro evidence of loss of function. A parallel study found insertions or deletions in five Italian patients and a splice-acceptor change in four unrelated Finnish patients [PMID:10080183]. Linkage in six non-Finnish populations "strongly suggests genetic homogeneity in LPI", so no second locus is indicated [PMID:9887380].

Reviews catalogue the allelic spectrum. By 2008, 43 different SLC7A7 mutations were known in 130 patients from at least 98 independent families [PMID:17764084]. By 2011 about 50 mutations were known in 142 patients from 110 families [PMID:21308987]. The same 2008 review also lists "Five polymorphisms within the SLC7A7 coding region and two variants found in the 5'UTR" [PMID:17764084]. ClinVar holds 968 SLC7A7 records. Of these, 235 are pathogenic, 137 likely pathogenic, 474 of uncertain significance, 507 likely benign and 105 conflicting. [NCBIGene:9056] These come from separate queries and should not be summed. In gnomAD v4 SLC7A7 is not loss-of-function constrained (observed 39 vs expected 47.9 LoF; oe_lof 0.81, upper bound 1.06) [ENSG00000155465]. This is expected for a recessive gene whose heterozygous carriers are asymptomatic.

### Mechanism (summary)

The y+LAT-1 defect impairs cationic amino acid efflux at the basolateral membrane of kidney and intestinal epithelium [OMIM:222700]. The 1975 series reasoned that low plasma diamino acids, impaired hepatocyte transport and ornithine deficiency "retards the urea cycle, and leads to postprandial hyperammonemia and protein aversion" [PMID:1155480]. Ornithine added to an intravenous alanine load "prevented the hyperammonemia and normalized the urea production" [PMID:1155480]. A later review adds that transport defects in non-polarized cells (lymphocytes, macrophages) are important and "can induce renal, pulmonary, and immune disorders" [PMID:31213652]. Suggested terms (from general knowledge, not from cards): GO:0015189 L-lysine transmembrane transporter activity; GO:0016323 basolateral plasma membrane; UBERON:0002113 kidney; UBERON:0002108 small intestine; UBERON:0002107 liver; CHEBI:18019 L-lysine; CHEBI:16467 L-arginine; CHEBI:15729 L-ornithine; CHEBI:16134 ammonia.

### Genetic risk factors

**Founder variants.** All Finnish patients share one founder splice-acceptor allele, c.895-2A>T [PMID:17764084], designated "1181-2A-->T (LPI(Fin))" by an earlier study [PMID:10655553]. This is a naming discrepancy for the same allele. Torrents et al. described the Finnish founder lesion as a "missense mutation leading to a premature stop codon" [PMID:10080182], whereas Borsani et al. reported a splice-acceptor change [PMID:10080183]. In northern Japan p.R410* (R410X) is a founder variant [PMID:26865117]. A 2008 review stated that a "genuine founder effect mutation has been demonstrated only in Finland" [PMID:17764084], which conflicts with the Japanese founder reports. See the Inheritance and Population section for details and dating.

**Consanguinity.** All six Pakistani children in one series came from consanguineous marriages (100%) [PMID:36052112]. Mutation analysis was not done in that series, so this is only suggestive. The cards give no systematic consanguinity rates for other cohorts.

**Modifier or susceptibility loci.** None are identified in the cards. Sebastio's review states "No genotype-phenotype correlation could be established" [PMID:21308987], and a Japanese survey of 35 patients agrees [PMID:26865117]. Although all Finnish patients share one homozygous mutation, "their clinical manifestations vary greatly" [PMID:22221392], which suggests modifiers or environmental contributors that the cards do not identify.

**Age, sex, family history.** Onset is typically after weaning [PMID:20301535]. Affected sibs occur in families; Kekomäki et al. described children "including several pairs of sibs" [OMIM:222700]. The cards support no sex-specific risk. The six Pakistani patients were all male, but that series is small [PMID:36052112].

### Environmental triggers and protective factors

Dietary protein is the main precipitant. The Finnish patients "thrived during breast-feeding, but ingestion of cow's milk caused diarrhea and vomiting" [PMID:1155480]. Symptoms begin on weaning [PMID:21308987]. Protein ingestion causes hyperammonaemia [PMID:1155480]. Pregnancy carries risk for LPI mothers: in 18 pregnancies in 9 Finnish mothers, maternal LPI was "truly associated with increased risk of anemia, toxemia, and intrauterine growth retardation" and delivery bleeding [PMID:16423630]. Infections are linked to the disease course. In a Finnish register study, infectious and immune dysregulatory manifestations were more frequent in LPI, and bacterial infections were prominent among causes of death [PMID:43104293]. The cards do not show infection as a direct trigger of hyperammonaemic crisis.

No protective genetic factor is known. Environmental protection is therapeutic. Protein restriction, oral citrulline, nitrogen scavengers, L-lysine-HCl and carnitine are used [PMID:20301535]. Ornithine prevented experimental hyperammonaemia [PMID:1155480]. These measures prevent hyperammonaemic episodes only "to some extent", and pulmonary and renal complications are not prevented [PMID:31213652].

### Gene-environment interaction

Genotype fixes the transport defect, and protein load determines whether hyperammonaemia occurs: the same genotype is symptom-free on breast milk and symptomatic after cow's milk [PMID:1155480]. No quantitative genotype × protein-intake data are on the cards.
## 3. Phenotypes

LPI is a multisystem disorder with extreme variability, "even within individual families" [PMID:21308987]. No genotype-phenotype correlation has been established in reviews [PMID:21308987], the Japanese survey of 35 genetically confirmed patients [PMID:26865117] or an Indian case series [PMID:38703326]. Cohorts are small and mostly retrospective (human clinical evidence). HPO IDs below are **suggested terms** from general knowledge, not taken from the sources. A few findings lack an ID I am confident of; those are marked ID to be confirmed. Denominators are as reported, and the source cohorts are listed after the table.

### Main phenotype table

| Phenotype | HPO term (suggested) | Type | Frequency (source) | Onset / course |
|---|---|---|---|---|
| Protein-rich food aversion | Feeding difficulties HP:0011968 (protein-specific term: ID to be confirmed) | Behavioural | France 9/13 [PMID:28057010]; among the most common in Japan, 35 patients [PMID:26865117]; most patients [PMID:33134088] | After weaning; lifelong |
| Vomiting, diarrhoea | Vomiting HP:0002013; Diarrhea HP:0002014 | Symptom | Reported with aversion in France 9/13 [PMID:28057010]; no cohort fraction otherwise | After weaning or cow's milk [PMID:1155480] |
| Failure to thrive | Failure to thrive HP:0001508 | Sign | France 16/16 [PMID:28057010]; Pakistan 83.3% (n=6) [PMID:36052112] | Mean 2.0 y at diagnosis in France |
| Short stature / growth retardation | Short stature HP:0004322 | Sign | France mean last height -2.51 SD (n=11) [PMID:28057010]; Tunisia 7/7 growth retardation [PMID:38801286]; lupus-like pooled review 88.9% [PMID:42778902] | Persistent in 5 Tunisian patients [PMID:38801286] |
| Osteopenia / osteoporosis | Osteopenia HP:0000938; Osteoporosis HP:0000939 | Sign | France osteopenia 12/15, 3 with fractures [PMID:28057010]; Tunisia osteoporosis 3/7, 2 pathological fractures [PMID:38801286] | Childhood onward |
| Hepatosplenomegaly | Hepatosplenomegaly HP:0001433 | Sign | France 10/16 [PMID:28057010]; Pakistan 6/6 [PMID:36052112] | At presentation |
| Hyperammonaemia | Hyperammonemia HP:0001987 | Lab abnormality | France 10/16 at presentation [PMID:28057010]; Tunisia 7/7 [PMID:38801286] | Episodic, postprandial |
| Acute hyperammonaemic encephalopathy | Encephalopathy HP:0001298; Seizure HP:0001250; Coma HP:0001259 | Symptom | France 5/16 (seizures 4, coma 3) [PMID:28057010] | Episodic |
| Hypotonia / developmental disability | Hypotonia HP:0001252; Global developmental delay HP:0001263 | Sign | France 8/14 [PMID:28057010]; Pakistan developmental delay 66.6% [PMID:36052112]; Tunisia psychomotor/intellectual delay 5/7 [PMID:38801286] | Persistent hypotonia in 2 Tunisian patients [PMID:38801286] |
| Pulmonary alveolar proteinosis / interstitial lung disease | Interstitial lung disease HP:0006530 (PAP: ID to be confirmed); Respiratory failure HP:0002878 | Sign | Necker 10/14 (71%) [PMID:25335805] | Acute or progressive; often fatal |
| Proteinuria, hematuria | Proteinuria HP:0000093; Hematuria HP:0000790 | Lab abnormality | Finland (n=39) 74%, 38% [PMID:17517249]; Finland (n=41) 56%, 53% [PMID:26122628] | Progressive |
| Tubulopathy, CKD, ESRD | Renal tubular dysfunction HP:0000124; Chronic kidney disease HP:0012622; End-stage renal disease HP:0003774 | Sign | Finland ESRD 17% [PMID:26122628]; lupus-like pooled review renal involvement 72.2% [PMID:42778902] | Progressive |
| Anaemia | Anemia HP:0001903 | Lab abnormality | France 7/16 [PMID:28057010] | Fluctuating; severe in ESRD |
| Thrombocytopenia / leukopenia | Thrombocytopenia HP:0001873; Leukopenia HP:0001882 | Lab abnormality | France thrombopenia 8/16 [PMID:28057010]; Finland 17/20 platelets <150,000/mm3, 15/20 leukocytes <4,000/mm3 [PMID:1155480] | Chronic |
| HLH / macrophage activation | HLH: ID to be confirmed | Sign | France 5/16 [PMID:28057010]; Tunisia 4/7 [PMID:38801286] | Intermittent |
| Hyperferritinaemia, hypertriglyceridaemia | Hyperferritinemia HP:0003281; Hypertriglyceridemia HP:0002155 | Lab abnormality | France ferritin 11/12, triglycerides 10/12 [PMID:28057010] | Fluctuating |
| ANA, hypocomplementaemia, anti-dsDNA | Antinuclear antibody positivity HP:0003493 | Lab abnormality | Pooled n=20: 90%, 85%, 45% [PMID:42778902] | Childhood |
| Bleeding tendency | Abnormal bleeding HP:0001892 | Sign | 15/15 adults, moderate [PMID:30070418]; 4/4 fatal Finnish paediatric cases [PMID:8163273] | Adult and paediatric |
| Dibasic aminoaciduria; orotic aciduria | Aminoaciduria HP:0003355; Orotic aciduria HP:0003218 | Lab abnormality | Orotic acid raised in 7/7 Tunisian patients [PMID:38801286] | Lifelong |

Cohorts: French (Necker), 16 patients from 9 families, mean follow-up 11.4 years [PMID:28057010]; Pakistani, 6 consanguineous boys found by screening 3057 patients, mean age 24 months [PMID:36052112]; Tunisian, 7 patients over 1992-2022 [PMID:38801286]; Japanese nationwide survey, 43 reported and 35 genetically confirmed [PMID:26865117]. Also the Finnish renal cohorts [PMID:17517249; PMID:26122628] and a pooled lupus-like review (n=20, including 2 new siblings) [PMID:42778902]. Early Finnish series: 20 patients [PMID:1155480].

### Gastrointestinal and nutritional

The Finnish patients "thrived during breast-feeding" and had diarrhoea and vomiting on cow's milk [PMID:1155480]. In the French cohort, protein aversion with vomiting and diarrhoea occurred in 9/13 patients, and it led to episodic enteral nutrition in 4 and parenteral nutrition in 3 [PMID:28057010]. This is the only quality-of-life-relevant figure in the cards. Feeding difficulty was the most frequent symptom in the Pakistani series [PMID:36052112]. A review reports aversion leading to malnutrition, osteopenia and anaemia [PMID:33134088]. Diagnosis is often delayed because symptoms are nonspecific. A 4-year-old with failure to thrive, chronic diarrhoea and recurrent rectal prolapse was initially mistaken for other disorders [PMID:33134088]. This is a single case.

### Growth and skeletal

Short stature is near-universal in children. France: mean last height -2.51 SD (SD 2.31) in 11 patients [PMID:28057010]. Tunisia: all 7 had growth retardation, five kept it, and one had dwarfism [PMID:38801286]. Pooled lupus-like cases: 88.9% [PMID:42778902]. Osteopenia was reported in 12/15 French patients, 3 with fractures [PMID:28057010]. Two Tunisian girls had pathological fractures [PMID:38801286]. Autopsies of four Finnish children showed osteoporosis [PMID:8163273]. A 2004-2022 Finnish register study, however, found "no significant differences" in cumulative fracture incidence versus matched controls [PMID:43104293]. Fracture risk is therefore contested.

### Hepatic and splenic

Hepatosplenomegaly was present in 10/16 French patients at presentation [PMID:28057010] and in 6/6 Pakistani children [PMID:36052112]. Finnish patients had hepatomegaly and often splenomegaly [PMID:1155480]. A 40-year-old woman had splenomegaly [PMID:39293417]. This is a single case report.

### Neurological and hyperammonaemic

Postprandial hyperammonaemia reflects low arginine and ornithine, and can cause seizures or coma [PMID:33134088]. In France, 5/16 had acute encephalopathy. Persistent hypotonia or developmental disability occurred in 8/14, "without a significant association with elevated glutamine" [PMID:28057010]. More than half had cognitive disorders, attributed to chronic hyperammonaemia [PMID:28057010]. Four of 20 early Finnish patients were mentally retarded [PMID:1155480]. Not every patient is affected. A 40-year-old never had critical episodes [PMID:39293417], and a 47-year-old with tubular disease lacked both protein aversion and postprandial hyperammonaemia [PMID:37927490]. Both are single case reports.

### Pulmonary

At Necker, lung involvement affected 10/14 (71%). Five had acute respiratory onset, three progressive onset and two were asymptomatic. HRCT in 7 showed an interstitial pattern in all and fibrosis in 4. All 10 had PAP on histology, and 6 died of respiratory failure [PMID:25335805]. In the French cohort, 6/16 died at a mean age of 4 years of PAP, and pulmonary involvement was "significantly associated with death" [PMID:28057010]. In Finland, 3 of 4 paediatric deaths had PAP [PMID:8163273]. Respiratory distress affected 2/6 Pakistani children [PMID:36052112]. Treatment non-adherence led to fatal respiratory failure in one child, while a sibling had milder interstitial lung disease [PMID:42778902].

### Renal

Renal disease is mainly tubular, with glomerular lesions less often. Finnish cohort (n=39): proteinuria 74%, haematuria 38%, raised blood pressure 36%, creatinine raised in 38% and cystatin C in 59% [PMID:17517249]. Four needed dialysis, with severe anaemia poorly responsive to erythropoietin. In 41 Finnish patients: proteinuria 56%, haematuria 53%, creatinine raised 48%, cystatin C 62%, urine beta2-microglobulin 90%. ESRD developed in 17%, and five received a kidney transplant [PMID:26122628]. Proteinuria and haematuria rates differ between these two Finnish reports, and the cards do not explain why. Biopsies in 5 patients showed unspecific tubulointerstitial lesions and nephrocalcinosis in 3/5, and one child had amyloidosis [PMID:28087478]. One of 6 French children had chronic glomerulonephritis. Five had chronic tubulopathy [PMID:26608393]. A 47-year-old woman presented with RTA/Fanconi syndrome [PMID:37927490]. The kidney can be the presenting organ in adults [PMID:39293417]. Both are single cases.

### Haematological and immune

French cohort: thrombopenia 8/16, anaemia 7/16 (Hb <10 g/dl in 7, platelets <100 G/l in 5), hypofibrinogenaemia in 3, and HLH criteria met by 5 [PMID:28057010]. All four patients in a separate series fulfilled HLH criteria. Soluble IL-2 receptor was raised up to 18.6-fold [PMID:9931537]. Fifteen adults had a moderate bleeding tendency without spontaneous bleeds, with impaired primary haemostasis, low fibrinogen and FXIII, and hyperfibrinolysis [PMID:30070418]. All four Finnish children who died had anaemia, thrombocytopenia and severe bleeding tendency, and all had immune-complex glomerulonephritis [PMID:8163273]. Humoral immunity is defective. IgG subclasses were decreased in 10/12 patients, and Hib antibodies were undetectable in 8/11. T-cell proportions and proliferation were normal, which is contrary evidence for a T-cell defect [PMID:10361230]. In the pooled lupus-like review (n=20): ANA 90%, hypocomplementaemia 85%, anti-dsDNA 45% [PMID:42778902]. In a Finnish register, infections and immune-dysregulatory manifestations were more frequent than in controls [PMID:43104293]. LPI mimicking SLE is reported [PMID:34095032].

### Laboratory abnormalities

At diagnosis in France (14 with data), mean plasma lysine was 90 µmol/L, arginine 28, ornithine 22 and glutamine 978. Mean urinary lysine was 1324 µmol/mmol creatinine [PMID:28057010]. Early Finnish work found plasma diamino acids at one-third to one-half of the normal mean, with increased renal clearance [PMID:1155480]. Ferritin >500 µg/l occurred in 11/12 and triglycerides >3.0 mmol/L in 10/12 [PMID:28057010]. Raised LDH and ferritin were among the most common features in Japan [PMID:26865117]. Orotic aciduria was seen in all 7 Tunisian patients [PMID:38801286].

### Pregnancy

In 18 pregnancies in 9 Finnish mothers, maternal LPI was linked to anaemia, toxaemia, intrauterine growth retardation and delivery bleeding. Successful pregnancies were still achievable with careful follow-up, and the children "generally develop normally" [PMID:16423630].
## 4. Genetic/Molecular Information

### Causal gene and inheritance
LPI is caused by biallelic variants in *SLC7A7* (HGNC:11065), which encodes y+LAT1, the light subunit of system y+L. The gene sits at 14q11.2 [HGNC:11065] [NCBIGene:9056]. Linkage first placed it at 14q11-13 and then 14q11.2 "near the T-cell receptor alpha/delta chains locus" [PMID:10080183]. Torrents and colleagues independently established that "mutations in SLC7A7 cause LPI" [PMID:10080182]. Identifiers on the database cards: NCBI Gene 9056, OMIM gene 603593, OMIM phenotype 222700, UniProt Q9UM01, Ensembl ENSG00000155465, RefSeq NM_003982 (MANE Select NM_003982.4 / ENST00000674313.1) [HGNC:11065] [MIM:603593] [MIM:222700]. The UniProt entry is the reviewed 511-aa "Y+L amino acid transporter 1" (alias monocyte amino acid permease 2). HGNC lists the previous symbol LPI [HGNC:11065].

NCBI annotates the gene at NC_000014.9:22773222..22819791 (complement) [NCBIGene:9056]. The retriever's Ensembl REST lookup gave a longer end coordinate (22829820, GRCh38). That lookup was not saved as evidence, so the discrepancy is unresolved. Orthologs: mouse *Slc7a7* (Gene ID 20540, chr 14), rat (83509, 15p13) and zebrafish *slc7a7* (641560, chr 7) [NCBIGene:9056]. The gene has 10 exons, and all exon-intron boundaries have been sequenced [PMID:10631139].

Inheritance is autosomal recessive [PMID:1155480] [PMID:31213652]. The disease is inherited, so the variants are germline; no card addresses somatic variation, so somatic involvement is not applicable or not reported.

### Variant spectrum and classification
**Literature.** A 2008 update listed "a total of 43 different mutations of the SLC7A7 gene" in 130 patients from at least 98 independent families (nine mutations new in that paper) [PMID:17764084]. The same paper reports five coding-region polymorphisms and two 5'UTR variants [PMID:17764084]. Earlier series:
- **Italian, Tunisian and Japanese patients.** Eight novel mutations: M1L (242A>C), S386R (1399C>A), W242X (967G>A), IVS3+1G>A, IVS6+1G>T, 786insT, 455delCTCT and 1425delTTCT. A previously reported 1625insATCA was found in one more patient [PMID:10631139]. The M1L change alters the initiation methionine, which the authors call "a rare mutational event previously found in a few inherited conditions" [PMID:10631139]. The card does not say which variants came from Tunisian patients, so the requested Tunisian TTCT-deletion designation cannot be confirmed from the cards.
- **Five Italian patients.** An insertion or deletion in the coding sequence [PMID:10080183].
- **Non-Finnish patients.** Twenty patients yielded 10 novel mutations: four deletions, two missense, two nonsense, a splice-site mutation and a tandem duplication [PMID:10655553].
- **Greece and Pakistan.** Novel mutations were found in 7 probands from 5 unrelated families [PMID:15776427].
- **Spanish patient.** A compound heterozygote with a missense allele and a frameshift allele. The frameshift "generates a premature stop codon, eliminating the last one-third of the protein" [PMID:10080182].

**ClinVar and gnomAD counts (database queries, not publications).** The two sources count differently and their figures cannot be reconciled from the cards.

| Source | Total | Pathogenic | Likely pathogenic | P/LP | VUS | Likely benign | Conflicting |
|---|---|---|---|---|---|---|---|
| ClinVar E-utilities (records) [NCBIGene:9056] | 968 | 235 | 137 | 41 | 474 | 507 | 105 |
| gnomAD-listed ClinVar variants [rs146582474] | 849 | 54 | 69 | 34 | 281 | 360 | not given |

The ClinVar clinical-significance categories overlap, because they sum to more than 968. By variant type, ClinVar holds 177 missense, 77 nonsense, 30 frameshift, 75 splice, 109 deletion and 50 duplication records [NCBIGene:9056]. Together with the literature, this shows a spectrum dominated by null-type alleles (nonsense, frameshift, splice, deletions) plus missense changes, with no single hotspot.

Suggested Sequence Ontology terms (from memory, not on cards): missense_variant SO:0001583; stop_gained SO:0001587; frameshift_variant SO:0001589; splice_acceptor_variant SO:0001574; splice_donor_variant SO:0001575; initiator_codon_variant SO:0001582. Suggested mode of inheritance: HP:0000007 (autosomal recessive inheritance).

### Recurrent and founder variants
**Finnish founder.** "A genuine founder effect mutation has been demonstrated only in Finland, where LPI patients share the same homozygous mutation, c.895-2A>T" [PMID:17764084]. gnomAD v4 identifies c.895-2A>T as rs146582474 (chr14:22775938 T>A, splice acceptor) [rs146582474].
- Exomes: allele count 242 of 1,456,852 (AF 1.66e-4). Genomes: 52 of 152,316.
- Finnish exomes carry 222 of the 242 alleles (AN 53,416). Non-Finnish Europeans carry 10 (AN 1,107,388).
- Retriever arithmetic, not stated in the source: 222/53,416 is about 0.0042, implying a carrier frequency of about 1 in 120 and a homozygote frequency of about 1 in 58,000 under Hardy-Weinberg. This is close to the reported Finnish prevalence of 1:50,000 [PMID:28649527], but that agreement is inferential.
- rs386833806 is a different variant, c.1387del (p.Val463CysfsTer56) [rs386833806].

*Nomenclature and mechanism disagree between sources.* Mykkänen calls the founder "1181-2A-->T" [PMID:10655553], while the 2008 update uses c.895-2A>T [PMID:17764084]. These appear to be the same allele under different numbering conventions, which is inferred and not stated on the cards. The 1999 papers disagree on its nature. Borsani reports "a splice acceptor change resulting in a frameshift and premature translation termination in four unrelated Finnish patients" [PMID:10080183]. Torrents describes "a founder missense mutation leading to a premature stop codon" in 31 Finnish patients [PMID:10080182]. The splice-acceptor description matches the later gnomAD and 2008 annotations. No card gives a founder age estimate.

**Japan.** In a survey of 43 responders (35 genetically diagnosed), "The most frequent SLC7A7 mutation in Japanese LPI patients is p.R410*, which is a founder effect mutation in northern Japan" [PMID:26865117]. Nine mutation types were detected. Six (p.R410*, p.S238F, c.1630delC, p.S489P, c.1673delG, IVS3-IVS5del9.7kb) were "have not been reported in other countries" [PMID:26865117]. Prevalence is quoted as 1:50,000 in Finland and 1:60,000 in northern Japan, and LPI is also prevalent in Italy [PMID:28649527]. Other prevalence estimates are not on the cards.

**Italy.** Clusters of patients are known in Italy and Japan [PMID:15776427]. Apart from 1625insATCA and the Italian insertion/deletion alleles above, no card names a specific Italian recurrent allele.

### Large deletions and chromosomal abnormalities
Large rearrangements are reported but none is shown to be recurrent across populations.
- A patient described by Kamada was a compound heterozygote for a "5.3-kbp Alu-mediated deletion" and IVS3+1G>A [PMID:11544277]. This is a single-patient report.
- Japan: IVS3-IVS5del9.7kb [PMID:26865117].
- Turkish siblings (case report): a homozygous deletion of exons 3 to 10 [PMID:38053936].
- Mexican siblings (case report): a "previously unreported deletion" whose extent is not on the card [PMID:28649527].

No cytogenetic abnormalities beyond these gene-level deletions are described.

### Functional consequences
The dominant mechanism is loss of function. The missense variant in the Spanish patient "abolishes y+LAT-1 amino-acid transport activity" when co-expressed with 4F2hc in *Xenopus* oocytes (in vitro) [PMID:10080182]. Other alleles are predicted to be null (frameshift, nonsense, splice, exon deletions), but the cards do not test them individually. Cryo-EM work on y+LAT1-4F2hc notes that "The relationship between LPI and specific mutations in y+LAT1 has yet to be fully understood" [PMID:40106545]. No card reports protein-trafficking defects, dominant-negative effects or genotype-specific residual activity, so these are not available from the cards.

### Genotype-phenotype correlation
There is none. Reports include "We failed to establish a genotype/phenotype correlation" [PMID:10631139], "no genotype-phenotype correlations have been defined" [PMID:17764084], and no correlation in 35 Japanese patients [PMID:26865117]. Variability occurs within and between families: "both intrafamilial and interfamilial phenotypic variability were observed in homozygotes for the same mutation" [PMID:10631139]. Finnish patients share one homozygous mutation, "their clinical manifestations vary greatly" [PMID:22221392].

### Modifier genes and epigenetics
No modifier gene is established in the cards. The reason for symptom heterogeneity "is thus far only poorly understood" [PMID:31705628]. A transcriptomic study of Finnish founder-mutation patients exists [PMID:22221392], but its card carries only the observation of clinical variability, not any expression result. Specific modifier loci or expression signatures are therefore not reported here. Epigenetic information: none in the cards (not reported).

### gnomAD constraint
gnomAD reports pLI 1.78e-11 and observed LoF 39 versus 47.9 expected (o/e 0.81, upper bound 1.06). *SLC7A7* is therefore not LoF-constrained, which is compatible with (an inference, not stated in the source) a recessive gene whose heterozygous loss is tolerated [ENSG00000155465].
## 5. Environmental Information

### Environmental factors

No environmental exposure causes LPI. The disease is monogenic and caused by biallelic SLC7A7 variants [OMIM:222700]. Environment acts only as a modifier of when and how severely the disease shows itself. The main exposure is dietary protein. The 20 Finnish patients "thrived during breast-feeding, but ingestion of cow's milk caused diarrhea and vomiting" [PMID:1155480]. In later reviews, symptoms typically begin at weaning with feeding refusal, vomiting and failure to thrive [PMID:21308987]. The biochemical basis is that protein ingestion produces hyperammonaemia because urea formation is impaired [PMID:1155480]. This is human clinical evidence. In 18 pregnancies in 9 Finnish mothers with LPI, the authors found maternal LPI "truly associated with increased risk of anemia, toxemia, and intrauterine growth retardation" with bleeding at delivery, though "Successful pregnancies and deliveries can still be achieved with careful follow-up" [PMID:16423630].

An iatrogenic exposure has been identified: because of HLH, "intravenous lipids should be avoided" during acute management [ORPHA:470].

### Lifestyle factors

Diet is the main lifestyle factor, but it is a response to the disease rather than a cause. Impaired urea cycle function "leads to postprandial hyperammonemia and protein aversion" [PMID:1155480]. Protein aversion is therefore a self-selected protective behaviour. In 35 genetically diagnosed Japanese patients, "protein aversion, ferritinemia, increased serum lactate dehydrogenase, and hyperammonemia" were the most common manifestations [PMID:26865117]. Protein avoidance has a cost. Short stature and failure to thrive are attributed to protein malnutrition [PMID:36052112]. Therapeutic diet is protein restriction with oral citrulline, nitrogen scavengers, L-lysine-HCl and carnitine [PMID:20301535]. Suggested CHEBI terms (from general knowledge, not from cards): L-citrulline CHEBI:16349; L-lysine CHEBI:18019; ammonia CHEBI:16134. No cards address physical activity, smoking, alcohol or other lifestyle exposures. These are not applicable or not available.

### Infectious agents

No infectious agent causes LPI. Infections matter as consequences and aggravating factors. In a Finnish nationwide register study (56 patients, 1,120 matched controls, 2004-2022), "infectious diseases and immune dysregulatory manifestations occurred more frequently" in LPI, and "Bacterial infections were prominent among all recorded causes of death" [PMID:43104293]. Cumulative mortality was 26.6% (14 deaths) in LPI against 4.3% (45 deaths) in controls [PMID:43104293]. The register study does not identify organisms. Immune deficiency in LPI is "incompletely characterized" [PMID:22402328]. The cards give no evidence for infection as a specific trigger of hyperammonaemic crises. Whether it is one remains unsupported here.

### Not applicable or not available

Not applicable: toxins, occupational and geographic environmental exposures, and infectious aetiology. Not available in these cards: quantitative protein-intake thresholds, seasonal or climatic effects, and studies of environmental exposure as a risk modifier.
## 6. Mechanism / Pathophysiology

### Causal chain
Each step is marked [demonstrated] (shown directly in the cited evidence) or [inferred] (a reasonable link not tested in the cards).

1. Biallelic loss-of-function variants in *SLC7A7* (null-type alleles, exon deletions, missense changes) lead to absent or inactive y+LAT1 in the y+LAT1-4F2hc heterodimer. [demonstrated for one missense variant, which abolished transport in *Xenopus* oocytes; inferred for other alleles] [PMID:10080182].
2. Loss of y+LAT1 reduces system y+L exchange, which is the basolateral efflux of cationic amino acids against neutral amino acids plus Na+. This leads to a transport defect in both polarized epithelial cells and non-polarized cells. [demonstrated in vitro and in patient cells] [PMID:31705628] [PMID:21110863].

**Branch A: epithelia (intestine, kidney) and liver**

3A. Failure of basolateral arginine efflux results in defective intestinal absorption and renal reabsorption of cationic amino acids. [demonstrated in vitro; authors' interpretation] [PMID:31705628].
4A. This leads to renal hyperdiaminoaciduria and plasma lysine, arginine and ornithine at one-third to one-half of normal. [demonstrated in 20 Finnish patients] [PMID:1155480].
5A. Low plasma diamino acids, hepatocyte transport failure and ornithine deficiency retard the urea cycle, which results in postprandial hyperammonemia and protein aversion. [demonstrated by physiological testing: ornithine prevented hyperammonemia] [PMID:1155480].
6A. Protein aversion and limited cationic amino acid supply lead to failure to thrive and growth retardation. [partly inferred; arginine supplementation produced catch-up growth in some patients] [PMID:1155480] [PMID:21308987].
7A. Hyperammonemia can lead to hyperammonemic coma and neurological involvement. [clinical association; mechanism inferred] [PMID:21308987].

**Branch B: non-polarized immune cells**

3B. In monocytes, macrophages and alveolar macrophages, *SLC7A7*/y+LAT1 is the prevailing system y+L isoform. Loss therefore markedly lowers y+L activity there, while fibroblasts compensate through y+LAT2 (SLC7A6). [demonstrated in vitro, one patient] [PMID:21110863] [PMID:31705628].
4B. Reduced y+LAT1 activity changes macrophage arginine and lysine handling (cell content rose after *SLC7A7* silencing in THP-1 cells) and results in reduced nitric oxide secretion and dysregulated TLR/cytokine signalling. [demonstrated in vitro; causal link from transport to signalling inferred] [PMID:21586674] [PMID:26210182].
5B. Dysregulated macrophage and innate immune responses are proposed to lead to pulmonary alveolar proteinosis (PAP), haemophagocytic lymphohistiocytosis (HLH), autoimmune disorders and an incompletely characterized immune deficiency. [inferred; mouse and patient data are correlative] [PMID:22402328] [PMID:31213652].

**Branch C: kidney, blood and vessels**

3C. Proximal tubular dysfunction and nephrocalcinosis result from the epithelial defect, and immune-complex glomerulonephritis is associated with immune dysregulation. [inferred; observed in biopsies and autopsies] [PMID:28087478] [PMID:8163273].
4C. In mice, loss of Slc7a7 leads to reduced kidney erythropoietin production, which results in impaired erythropoiesis and iron overload. [demonstrated in mouse; human relevance inferred] [PMID:39881295].
5C. Arginine deficiency lowers NO production, which leads to endothelial dysfunction. [demonstrated in one patient] [PMID:11544277].
Bone disease (osteoporosis) is recorded clinically, but no card establishes its mechanism.

### Transport biochemistry and structure
y+LAT1 works with 4F2hc (CD98): the oocyte missense variant was tested "when co-expressed with the heavy chain of the cell-surface antigen 4F2" [PMID:10080182]. In human renal proximal tubular cells and Caco-2 intestinal cells, "at the basolateral side, it mediates arginine efflux in exchange with leucine plus sodium" [PMID:31705628]. *SLC7A7* mRNA is "particularly abundant in MDM, intestinal Caco-2 cells and human renal proximal tubular epithelial cells" and y+LAT1 and y+LAT2 share comparable arginine affinity [PMID:31705628]. In monocyte-derived macrophages y+LAT1 accounts for most y+L arginine transport, whereas in fibroblasts y+LAT2 does [PMID:31705628]. The authors state that these findings "explain the defective absorption/reabsorption of arginine in LPI" [PMID:31705628].

Cryo-EM structures of human y+LAT1-4F2hc were solved in an apo inward-open state and a substrate-bound outward-open state. Asp243 coordinates sodium and determines substrate selectivity, and MD simulations suggest different transport mechanisms for cationic versus neutral amino acids [PMID:40106545]. This evidence is structural and computational, not clinical, and the authors note the link between specific LPI mutations and structure is unresolved [PMID:40106545].

### Cell-type specific findings and regulation
- **Alveolar macrophages.** Human alveolar macrophages express SLC7A1, SLC7A2, SLC7A7 and SLC7A6. They have higher SLC7A7 and lower SLC7A2 mRNA than endothelial cells, and leucine-inhibitable y+L carries most arginine influx while system y+ is not functional. The authors suggest this "may limit arginine availability for NO synthesis" and that y+LAT1 is important for these cells in LPI-associated alveolar proteinosis [PMID:17363779] (cells from normal subjects and non-specific interstitial pneumonia patients, not LPI patients).
- **Monocytes.** In a 21-year-old LPI patient, "system y+L activity is markedly lowered in monocytes and alveolar macrophages", while fibroblast-like cells did not show the defect [PMID:21110863]. GM-CSF induces SLC7A7. LPI monocytes doubled SLC7A7 mRNA with rGM-CSF yet y+L activity "remained unaffected" [PMID:21110863]. This is one patient versus 9 controls.
- **Regulation.** IFN-gamma "markedly enhances the expression of SLC7A7" but not SLC7A6 in monocytes [PMID:15280038]. PMA-induced THP-1 differentiation raises SLC7A7 and y+L activity, while system y+ falls via reduced CAT1; the authors propose SLC7A7 as a marker of macrophage differentiation [PMID:21586674].
- **Zebrafish.** Slc7a7-deficient macrophages enter retina and brain but die during the developmental wave of neuronal apoptosis. Slc7a7 expression is induced within 1-2 h of efferocytosis, and "Slc7a7 is vital not only for microglia but also for any steadily efferocytic tissue macrophages" [PMID:32973110]. This is an abstract-level model-organism result.

### Immune involvement
LPI macrophages from patients secrete significantly less nitric oxide than controls. TLR9 pathway components (TLR9, IRF7, IRF3, IFNB1) and IFN-alpha secretion are downregulated, whereas TNF-alpha, IL-12 and IL-1RA secretion after TLR2/1 stimulation and IL-12 and IL-1RA after TLR4 stimulation are increased [PMID:26210182]. Plasma CXCL8, CXCL9 and CXCL10 are elevated [PMID:26210182]. The signalling is therefore mixed (down for TLR9, up for TLR2/1 and TLR4), not uniformly hypo- or hyper-responsive. Clinically, complications include PAP, renal disease, HLH "with subsequent activation of macrophages", autoimmune disorders and an incompletely characterized immune deficiency [PMID:22402328]. Pathophysiology was first understood as a polarized-cell defect, with non-polarized-cell defects now recognized as important and said to underlie renal, pulmonary and immune disorders [PMID:31213652].

### Tissue damage and biochemical abnormalities
- **Biochemistry.** Low plasma arginine and lysine [PMID:31705628]; plasma lysine, arginine and ornithine at one-third to one-half of normal with increased renal clearances [PMID:1155480]. Treatment with a low-protein diet and L-citrulline is standard [PMID:22402328], but a 2025 mouse paper flags possible "overactive immune responses and hyperreactivity" [PMID:39881295].
- **Patient tissue (Finnish autopsy series, 4 of 38 patients).** All four had anaemia, thrombocytopenia and severe bleeding tendency; three had PAP; all four had histologic immune complex-mediated glomerulonephritis; megakaryocytes were decreased in two; amyloid was found in lymph nodes and spleen [PMID:8163273].
- **Kidney biopsies (5 patients).** 4/5 proximal tubular dysfunction and 3/5 nephrotic-range proteinuria; tubulointerstitial lesions and nephrocalcinosis in 3/5; one lupus-like full-house MPGN that evolved to monotypic IgG1 kappa MPGN; one non-AA non-AL glomerular amyloidosis [PMID:28087478]. Renal disease was reported in as much as 75% of patients by 2007 [PMID:28087478].
- **Mouse (inducible Slc7a7 knockout, low-protein diet).** Survival was about 50% at 1 month, and citrulline raised it to 100%. Plasma arginine and lysine fell with ornithine unaltered. Urinary arginine and ornithine excretion exceeded lysine, unlike human LPI, which the authors take to mean y+LAT1 matters more for lysine reabsorption in humans [PMID:31653080]. Foamy alveolar macrophages appeared in only 5 of 14 knockouts, and brain water content and astrocytosis rose and were normalized by citrulline [PMID:31653080]. The authors note low viability without citrulline precludes judging whether metabolic derangement drives PAP [PMID:31653080].
- **Mouse erythropoiesis.** Whole-body knockout mice show lower MCV, decreased circulating erythropoietin and reduced renal EPO production; the defect was not reproduced by erythroid- or myeloid-restricted deletion, and 500 U/kg EPO daily for three days restored erythroid precursors [PMID:39881295].

### Upstream versus downstream, cell types
The upstream event is loss of y+LAT1 exchange activity. The directly demonstrated downstream effects are impaired cationic amino acid transport, low plasma amino acids, hyperammonemia physiology and altered macrophage responses. Organ-level complications (PAP, glomerulonephritis, bone disease) remain correlative. Cell types implicated: intestinal and proximal tubular epithelium, hepatocytes (Simell), monocytes/macrophages, alveolar macrophages, endothelium (one patient), renal EPO-producing cells (mouse) and microglia (zebrafish).

### Not available from the cards
Epigenetic findings, proteomics, metabolomics and single-cell profiling in LPI patients are not reported in the cards. The microarray study of Finnish patients is represented only by its statement that clinical manifestations "vary greatly" [PMID:22221392] despite a shared homozygous mutation. Mouse single-cell data exist only as a public scRNA-seq observation that Slc7a7 is expressed in renal erythropoietin-producing cells [PMID:39881295].

### Suggested ontology terms (from memory, not on cards)
- GO biological process: GO:0015809 arginine transport; GO:1903826 L-arginine transmembrane transport; GO:0015819 lysine transport; GO:0015822 ornithine transport; GO:0000050 urea cycle; GO:0006809 nitric oxide biosynthetic process; GO:0045087 innate immune response; GO:0034162 toll-like receptor 9 signaling pathway; GO:0043277 apoptotic cell clearance; GO:0030218 erythrocyte differentiation.
- GO molecular function: GO:0015171 amino acid transmembrane transporter activity.
- CL: CL:0000235 macrophage; CL:0000583 alveolar macrophage; CL:0000576 monocyte; CL:0002306 epithelial cell of proximal tubule; CL:0002563 intestinal epithelial cell; CL:0000182 hepatocyte; CL:0000115 endothelial cell; CL:0000129 microglial cell.
- CHEBI: L-lysine CHEBI:18019; L-arginine CHEBI:16467; L-ornithine CHEBI:15729; L-citrulline CHEBI:16349; ammonia CHEBI:16134; nitric oxide CHEBI:16480; L-leucine CHEBI:15603.
## 7. Anatomical Structures Affected

LPI is a systemic, autosomal recessive disorder. The authors of one review argue it "should be regarded as a severe multisystem disease with uncertain outcome" [PMID:22402328]. The structures below are grouped by the strength of the evidence in the cards.

### Organ level
**Primary sites of the transport defect: small intestine and kidney.** Symptoms "begin after weaning with refusal of feeding, vomiting, and consequent failure to thrive" [PMID:21308987]. In 20 Finnish patients, cow's milk caused diarrhea and vomiting, and renal clearances of lysine, arginine and ornithine were clearly increased [PMID:1155480]. In vitro, *SLC7A7* mRNA is "particularly abundant in MDM, intestinal Caco-2 cells and human renal proximal tubular epithelial cells" [PMID:31705628]. Renal involvement includes proximal tubular dysfunction and nephrocalcinosis, with glomerular lesions also reported [PMID:28087478]. In a 5-patient biopsy series, 4/5 had proximal tubular dysfunction and 3/5 nephrotic-range proteinuria [PMID:28087478]. Renal disease was reported in as much as 75% of patients by 2007 [PMID:28087478].

**Liver and spleen.** Patients had hepatomegaly and often splenomegaly [PMID:1155480]. Hepatosplenomegaly remains a recurrent feature [PMID:21308987]. The 1975 series also reports a transport defect in hepatocytes [PMID:1155480]. Amyloid was found in the spleen and lymph nodes in the autopsy series [PMID:8163273].

**Lung.** Pulmonary alveolar proteinosis (PAP) occurred in 3 of 4 deceased Finnish children, and one had cholesterol granulomas [PMID:8163273]. In an inducible knockout mouse, foamy alveolar macrophages appeared in only 5 of 14 animals [PMID:31653080]. A Mexican sibling diagnosed at age three died of severe chronic respiratory insufficiency (case report, low-level evidence) [PMID:28649527].

**Bone and muscle.** Short stature, weak atrophic muscles and osteoporosis were seen in the 1975 cohort [PMID:1155480]. Osteoporosis was seen on bone specimens at autopsy [PMID:8163273]. Two Turkish siblings diagnosed in their 4th decade had short stature and osteoporotic fractures (case report) [PMID:38053936]. The cards give no tissue-level mechanism for bone disease.

**Bone marrow, blood and lymphoid tissue.** The four Finnish autopsies showed anaemia, thrombocytopenia and a severe bleeding tendency, and megakaryocytes were decreased in two of three hypercellular marrows [PMID:8163273]. In the 1975 cohort, 15 patients had leukocyte counts below 4,000/mm3 and 17 platelets below 150,000/mm3 [PMID:1155480]. In mice, whole-body Slc7a7 knockout impaired erythropoiesis, linked to impaired kidney erythropoietin production, and the defect was not reproduced by erythroid- or myeloid-restricted deletion [PMID:39881295].

**Brain.** Neurological involvement, including hyperammonemic coma, is recurrent [PMID:21308987]. Four of 20 patients in the 1975 series were mentally retarded [PMID:1155480]. In the mouse model, brain water content and astrocytosis increased and citrulline normalized brain edema [PMID:31653080].

**Vasculature.** In one LPI patient, endothelium-dependent vasodilation was markedly reduced and normalized by L-arginine infusion, whereas endothelium-independent vasodilation was unchanged [PMID:11544277]. This is single-patient evidence.

**Adipose tissue (mouse only).** The inducible knockout mouse lost body and white adipose tissue weight [PMID:31653080].

### Tissue and cell level, with suggested CL terms
| Tissue / cell | Evidence | Suggested CL (from memory) |
|---|---|---|
| Intestinal epithelium | In vitro Caco-2 cells, high SLC7A7; basolateral arginine efflux [PMID:31705628] | CL:0002563 intestinal epithelial cell |
| Renal proximal tubular epithelium | In vitro HRPTEpC, high SLC7A7 [PMID:31705628]; proximal tubular dysfunction in patients [PMID:28087478] | CL:0002306 epithelial cell of proximal tubule |
| Hepatocyte | Transport defect inferred in 1975 cohort [PMID:1155480] | CL:0000182 hepatocyte |
| Monocyte / monocyte-derived macrophage | Lowered y+L activity in LPI monocytes (1 patient vs 9 controls) [PMID:21110863]; y+LAT1 prevalent in MDM [PMID:31705628] | CL:0000576 monocyte; CL:0000235 macrophage |
| Alveolar macrophage | Lowered y+L in an LPI patient's alveolar macrophages [PMID:21110863]; high SLC7A7 in normal human alveolar macrophages [PMID:17363779] | CL:0000583 alveolar macrophage |
| Microglia / tissue macrophages | Zebrafish: Slc7a7-deficient macrophages die during the neuronal apoptosis wave [PMID:32973110] | CL:0000129 microglial cell |
| Endothelium | Reduced endothelium-dependent vasodilation in one patient [PMID:11544277] | CL:0000115 endothelial cell |
| Renal erythropoietin-producing cells | Slc7a7 expressed per public mouse scRNA-seq [PMID:39881295] | no confident CL term |

Patient-derived macrophages show reduced nitric oxide secretion and altered TLR responses [PMID:26210182]; fibroblasts escape the defect through SLC7A6/y+LAT2 compensation [PMID:21110863].

### Subcellular localization
The relevant transport step is at the basolateral side of polarized cells: "at the basolateral side, it mediates arginine efflux in exchange with leucine plus sodium" [PMID:31705628]. y+LAT1 acts with the 4F2 heavy chain at the cell surface [PMID:10080182]. Suggested GO cellular component terms (from memory): GO:0016323 basolateral plasma membrane; GO:0005886 plasma membrane. No card examines the intracellular localization of mutant protein.

### Suggested UBERON terms (from memory, not on cards)
Kidney UBERON:0002113; proximal tubule UBERON:0001285; small intestine UBERON:0002108; liver UBERON:0002107; spleen UBERON:0002106; lung UBERON:0002048; bone marrow UBERON:0002371; brain UBERON:0000955; bone element UBERON:0001474; lymph node UBERON:0000029; blood UBERON:0000178; skeletal muscle tissue UBERON:0001134.

### Lateralization
No card describes laterality. The disease is systemic and autosomal recessive, so bilateral or non-lateralized involvement is expected, but this is an inference rather than a reported finding.
## 8. Temporal Development

### Onset and onset pattern

Typical onset follows weaning. Finnish infants thrived on breast milk, and cow's milk caused diarrhoea and vomiting [PMID:1155480]. Reviews say LPI "typically presents after an infant is weaned from breast milk or formula" [PMID:20301535] and "can present at any age but most often" after weaning [PMID:33134088]. Presentation is often delayed. In the French cohort the mean age at diagnosis was 4.1 years (SD 5.3), and failure to thrive was present in 16/16 at a mean of 2.0 years [PMID:28057010]. Pakistani children were identified at a mean age of 24 months [PMID:36052112]. Diagnosis can also be early. A Mexican child was diagnosed soon after birth and stayed stable on dietary therapy [PMID:28649527]. This sibling pair is a low-level case report. At the other extreme, a 40-year-old woman presented with CKD and never had critical episodes [PMID:39293417], and a 47-year-old with RTA/Fanconi syndrome lacked protein aversion and postprandial hyperammonaemia [PMID:37927490]. Both are single case reports. Clinical variability is large even within families [PMID:21308987], and the cards give no data on prenatal onset.

### Progression and stages

No formal staging system appears in the cards. The sources do describe a sequence, which is a descriptive synthesis, not a validated staging scheme.

1. **Early nutritional phase.** After weaning there is food refusal, vomiting and diarrhoea, failure to thrive and hepatosplenomegaly [PMID:20301535; PMID:21308987]. Protein aversion may lead to malnutrition, osteopenia and anaemia [PMID:33134088].
2. **Multi-organ complications.** Later features include osteoporosis, lung disease (progressive interstitial changes, PAP), kidney disease (progressive glomerular and proximal tubular disease), cytopenias and an HLH/MAS-like picture [PMID:20301535; PMID:26608393]. A review called LPI "a severe multisystem disease with uncertain outcome" [PMID:22402328], where it had previously been considered relatively benign.
3. **Adult disease.** Renal disease is progressive. In Finland, proteinuria, haematuria and raised creatinine and cystatin C accrue, and 17% developed ESRD, with five transplanted [PMID:26122628]. Urine beta2-microglobulin is a sensitive early marker, raised in 90% [PMID:26122628]. Coagulation abnormalities persist in adults [PMID:30070418]. Dialysis and transplantation remain possible [PMID:17517249].

### Rate and course

The course combines episodic acute events with chronic organ disease. Episodic hyperammonaemia is postprandial and may cause seizures or coma [PMID:33134088]. In France, 5/16 had acute hyperammonaemic encephalopathy, while persistent hypotonia or developmental disability affected 8/14 [PMID:28057010]. HLH is intermittent [PMID:9931537]. Ferritin and triglycerides fluctuate [PMID:28057010]. Lung disease runs at variable speed. Among 10 Necker patients, 5 had acute and 3 progressive onset, and 2 were free of symptoms. Six died of respiratory failure [PMID:25335805]. French PAP deaths occurred at a mean age of 4 years [PMID:28057010]. Age at diagnosis was only a borderline predictor of survival (logrank p = 0.16) [PMID:28057010]. Mortality persists into adulthood. In a Finnish register covering 2004-2022, cumulative mortality was 26.6% in 56 patients versus 4.3% in matched controls, with annual mortality of 1.51% and an almost eightfold risk of death. Bacterial infections were prominent among causes of death [PMID:43104293]. The disease is lifelong because it is genetic, although the cards give no single natural-history study to anchor lifespan.

### Remission and treatment-modified course

The cards describe no spontaneous remission. Treatment-related stabilisation is described mainly in case-level reports. A Mexican child diagnosed at birth had a stable course on diet, whereas her sibling diagnosed at 3 years with severe chronic respiratory insufficiency died [PMID:28649527]. In a Chinese sibling pair carrying the same variant, treatment non-adherence preceded fatal respiratory failure in one, and the other stabilised on treatment [PMID:42778902]. Evidence on supplementation is mixed. French authors found no obvious benefit from oral citrulline, lysine or arginine [PMID:28057010]. Weight-based citrulline dose was not associated with renal function in Finland [PMID:26122628]. Corticosteroids given to 7 French patients, 3 for respiratory failure with HLH, did not improve respiratory outcome [PMID:28057010]. Early catch-up growth was described with arginine plus more protein in 1975 [PMID:1155480]. HSCT is reported as used only rarely in the pooled lupus-like review [PMID:42778902]. The cards contain no HSCT remission case, so none can be described here.

### Critical periods

- **Weaning** is the usual trigger for first symptoms [PMID:20301535].
- **Infections** are linked to decompensation. A 40-year-old patient was drowsy during infections [PMID:39293417]. Finnish register data show infections and bacterial deaths in excess [PMID:43104293]. Humoral defects with low vaccine responses [PMID:10361230] fit this.
- **Early childhood lung disease.** Most PAP deaths occurred in early childhood [PMID:28057010; PMID:25335805]. HRCT is recommended to detect lung involvement [PMID:25335805].
- **Pregnancy.** Maternal anaemia, toxaemia, growth retardation and delivery bleeding were more frequent, and centralising deliveries is proposed [PMID:16423630].
- **Progressive renal decline** needs lifelong monitoring [PMID:26608393].
## 9. Inheritance and Population

### Inheritance pattern

LPI is autosomal recessive. This was established in a genetic study of 10 Finnish families [PMID:5146580] and restated in later series: "an autosomal recessive defect of diamino acid transport" [PMID:1155480]. OMIM states that it is caused by "homozygous or compound heterozygous mutation" in SLC7A7 [OMIM:222700]. Suggested HPO term (from general knowledge, not from a card): Autosomal recessive inheritance (HP:0000007).

**Sibling recurrence risk.** For each sib of an affected individual, GeneReviews gives "a 25% chance of being affected, a 50% chance of being an asymptomatic carrier, and a 25% chance of being unaffected and not a carrier" [PMID:20301535]. Heterozygous carriers are described as asymptomatic [PMID:20301535].

**Penetrance and expressivity.** The cards give no numerical penetrance estimate. Expressivity is highly variable: "extreme variability in the clinical presentation even within individual families" [PMID:21308987]. Among Finnish patients sharing one homozygous mutation, "their clinical manifestations vary greatly" [PMID:22221392]. Reviews and surveys find no genotype-phenotype correlation [PMID:17764084] [PMID:26865117]. Variable expressivity also causes misdiagnosis, and the authors of one study suggest that "the rarity of LPI outside Finland might be ascribed to misdiagnosis" [PMID:15776427].

**Anticipation and germline mosaicism.** No cards address either. No anticipation is reported in the cards, and no germline-mosaicism data were found.

### Epidemiology

| Population | Estimate | Evidence | Source |
|---|---|---|---|
| Finland and Japan (Orphanet) | prevalence "approximately 1/60,000" | database summary; the same record lists prevalence as "Unknown" | [ORPHA:470] |
| Northern Iwate, Japan | estimated incidence 1/57,000 | 10 heterozygotes among 1,190 newborns | [PMID:10980538] |
| Finland (register) | 56 patients identified 2004-2022 | national registers; population denominator not on the card | [PMID:43104293] |
| Worldwide (reviews) | 130 patients in at least 98 families (2008); 142 patients in 110 families (2011) | literature compilations of SLC7A7-confirmed cases | [PMID:17764084] [PMID:21308987] |

Orphanet's 1/60,000 is attributed to both Japan and Finland [ORPHA:470]. The Iwate figure of 1/57,000 is a regional estimate from newborn heterozygote screening [PMID:10980538]. No separate Italian prevalence figure was found. A case report gives Finnish prevalence as 1:50,000 rather than 1:60,000 [PMID:28649527], so published estimates for Finland differ slightly (see Section 10). LPI is "unusually common in Finland, but patients have been described on all continents" [PMID:9887380]. It occurs "worldwide, especially in Finland and Japan" [PMID:26865117], and "mainly in Finland and Italy" in another account [PMID:10080183]. Another review notes "a few clusters of patients are known in Italy and Japan" [PMID:15776427]. The Finland-Japan-Italy emphasis conflicts with the sparse case counts elsewhere, which the authors attribute to under-diagnosis [PMID:15776427].

### Founder effects and variant geography

| Population | Variant | Evidence | Source |
|---|---|---|---|
| Finland | c.895-2A>T (also written 1181-2A>T, LPI(Fin)); rs146582474 | all Finnish patients share it | [PMID:17764084] [PMID:10655553] [gnomAD:14-22775938-T-A] |
| Northern Japan (Iwate) | p.R410* (R410X) | 6 of 8 genotyped patients homozygous, 2 compound heterozygotes | [PMID:10980538] |
| Italy | clusters; insertion/deletion in 5 patients | linkage disequilibrium in one Italian family cluster | [PMID:9887380] [PMID:10080183] |
| Tunisia | no variant data on card | 7 patients in one hospital series | [PMID:38801286] |

**Finland.** Strong allelic association in Finnish families "implies that LPI in Finland is caused by a founder mutation" [PMID:9887380]. The allele is named differently across sources. One study calls it "1181-2A-->T (LPI(Fin))" and says it is "not found in LPI patients elsewhere" [PMID:10655553]. A 2008 review uses c.895-2A>T [PMID:17764084]. gnomAD records c.895-2A>T as rs146582474 (chr14:22775938 T>A, splice acceptor) [gnomAD:14-22775938-T-A]. The initial identification papers disagree on the lesion type: a "founder missense mutation leading to a premature stop codon" [PMID:10080182] versus "a splice acceptor change" [PMID:10080183]. The splice-acceptor description matches the later nomenclature.

**Japan.** The most frequent Japanese variant is p.R410*, "a founder effect mutation in northern Japan" [PMID:26865117]. In a survey of 43 patients from 19 hospitals, 35 were genetically diagnosed. Nine mutation types were found, six of them (p.R410*, p.S238F, c.1630delC, p.S489P, c.1673delG, IVS3-IVS5del9.7 kb) not reported elsewhere [PMID:26865117]. R410X lay exclusively on one intron-8 polymorphism allele (B) in 31 chromosomes, which suggests a founder effect [PMID:10980538]. Age estimates differ. Koizumi et al. place the mutation "before at least 130 generations ago (about 2600 years)" [PMID:10980538]. Inoue et al. say it "occurred over 1000 years ago" [PMID:12713148] and that its fixation suggests LPI "had been a nearly neutral phenotype" [PMID:12713148]. The two are not strictly contradictory if the over-1000-years estimate is read as a lower bound; we flag this as an unresolved discrepancy. The 2008 review statement that a founder effect was "demonstrated only in Finland" [PMID:17764084] conflicts with these Japanese founder data.

**Italy and elsewhere.** Non-Finnish families showed "no linkage disequilibrium except in an Italian family cluster" [PMID:9887380]. Beyond the Finnish allele, 20 non-Finnish patients yielded 10 novel mutations [PMID:10655553]. Novel alleles came from Greek and Pakistani patients [PMID:15776427]. The Pakistani series (6 children, no mutation analysis) was all male and all from consanguineous marriages [PMID:36052112]. That series is small, so sex ratio and consanguinity inferences are weak. The Tunisian series (7 patients, 1992-2022) is a hospital series without population frequencies [PMID:38801286].

### Carrier frequency (derived estimate)

No source card states a carrier frequency. The following are derived, not published. In gnomAD v4 exomes, c.895-2A>T has 222 alleles in 53,416 Finnish alleles, against 10 in 1,107,388 non-Finnish European alleles; the overall exome count is 242 in 1,456,852 [gnomAD:14-22775938-T-A]. The retrieval step computed a Finnish allele frequency of 0.0042 (222/53,416). Under Hardy-Weinberg this implies a carrier frequency of about 1 in 120 and a homozygote frequency of about 1 in 58,000 [gnomAD:14-22775938-T-A]. That agrees with Orphanet's 1/60,000. In northern Iwate, 10 heterozygotes among 1,190 newborns is roughly 1 in 119, an arithmetic derivation that equals the 1/57,000 estimate [PMID:10980538]. These estimates cover one variant in one population. They are not a worldwide carrier frequency.

### Sex ratio, age distribution, affected populations

The cards give no sex ratio. The Pakistani series was all male (6 of 6) [PMID:36052112]. Age at onset is typically after weaning [PMID:20301535]. Orphanet lists neonatal and infancy onset [ORPHA:470]. In the Pakistani series the mean age was 24 months [PMID:36052112]. Adults are described: chronic kidney failure is common in adulthood [ORPHA:470], and Finnish mothers with LPI have had pregnancies [PMID:16423630]. Populations with documented cases include Finnish, Japanese, Italian, Spanish [PMID:10080182], Greek, Pakistani [PMID:15776427] and Tunisian [PMID:38801286]. No population is excluded.
## 10. Diagnostics

### Laboratory tests

**Amino acids.** GeneReviews states that diagnosis rests on "clinical and laboratory features suggestive of LPI including elevated 24-hour urinary excretion of cationic amino acids, especially lysine", and that identifying biallelic SLC7A7 pathogenic variants "confirms the diagnosis" [PMID:20301535]. In the Necker cohort (human, retrospective, n=16), LPI was suspected on high urinary and low-to-normal plasma lysine, arginine and ornithine with normal cystine on chromatography [PMID:28057010]. Measured values at diagnosis (n=14 with data) were plasma lysine 90 µmol/L (range 33-206), arginine 28, ornithine 22 and glutamine 978 µmol/L; urinary lysine averaged 1324 µmol/mmol creatinine (range 32-3663), arginine 150 and ornithine 70 [PMID:28057010]. Plasma lysine therefore overlaps the normal range in some patients, and urine is the more discriminating specimen. Fractional-excretion calculations are not covered by the cards, so no threshold is given.

**Ammonia, orotic acid and nitrogen markers.** Hyperammonemia was a presenting sign in 10/16 Necker patients, with acute encephalopathy in 4 and developmental disability in 3 [PMID:28057010]. GeneReviews lists fasting and postprandial ammonia and urinary orotic acid among surveillance tests, with periodic LDH and ferritin [PMID:20301535]. A pregnant woman with LPI showed transient hyperammonaemia and raised orotic acid in early gestation (single case report, low-level evidence) [PMID:42404602]. In 184 French adults with ammonia ≥100 µmol/L, 13 had a genetically confirmed inherited metabolic disease. Targeted NGS was positive in 5/6 patients with suggestive biochemical profiles, one of them LPI, but "genetic investigations had a low yield" in acute episodes with an acquired cause and no clear metabolic profile [PMID:40834544].

**Haematology, iron and lipids.** At presentation 8/16 Necker patients had thrombopenia, 7/16 anaemia and 10/16 hepatosplenomegaly [PMID:28057010]. Ferritin was >500 µg/L in 11/12 and triglycerides >3.0 mmol/L in 10/12 patients, both fluctuating [PMID:28057010]; hypofibrinogenaemia (<1.5 g/L) occurred in 3 [PMID:28057010]. In four LPI patients with HLH, ferritin and LDH were elevated and soluble IL-2 receptor rose up to 18.6-fold [PMID:9931537]. Hyperferritinaemia, raised LDH and hypertriglyceridaemia also featured in a 40-year-old woman whose LPI presented as chronic kidney disease [PMID:39293417]. In 15 adults, primary haemostasis was impaired despite normal von Willebrand factor activity, with lowered fibrinogen and FXIII and very high D-dimer [PMID:30070418]. Cards support these as supportive findings only; none is validated as an LPI diagnostic criterion.

**Renal markers.** In 41 Finnish patients, urine beta2-microglobulin was elevated in 90%, cystatin C in 62% and creatinine in 48%; the authors call urine beta2-microglobulin "a sensitive early marker of renal involvement" to be monitored regularly [PMID:26122628]. The Necker authors advise measuring rather than estimating GFR when kidney dysfunction is suspected [PMID:28057010].

**Biomarkers.** Soluble CD25 was high in four reported LPI patients with cytokine secretion [PMID:28057010]. No LPI-specific validated biomarker panel or omics diagnostic (metabolomic, proteomic, transcriptomic) is established in the cards.

### Imaging

HRCT is the recommended tool to detect lung involvement [PMID:25335805]. Among 14 children, 10 (71%) had lung involvement; HRCT in 7 showed an interstitial pattern in all and fibrosis in 4 [PMID:25335805]. The Necker discussion describes interstitial or alveolo-interstitial patterns with septal thickening, cysts and ground-glass opacities, and notes Santamaria's report that 8/9 patients were asymptomatic despite infiltrates on HRCT [PMID:28057010], so imaging can detect disease before symptoms. Suggested HPO terms: pulmonary alveolar proteinosis (HP:0002795), interstitial pneumonitis (HP:0006515), pulmonary fibrosis (HP:0002206). No standardised functional-test protocol (spirometry, DLCO) is described in the cards; pulmonary function deterioration is mentioned only in a single case [PMID:39894503]. **Electrophysiology:** no data in the cards.

### Biopsy and pathology

*Lung.* All 10 children with lung involvement had PAP "confirmed by histopathological analysis" [PMID:25335805]; in the Necker cohort PAP was confirmed by BAL, biopsy or autopsy (10/16) [PMID:28057010]. In a Japanese man in his 30s, transbronchial cryobiopsy showed ILD similar to fibrotic NSIP; he died about a month after an acute exacerbation despite nintedanib and steroid pulses (single case, low-level evidence) [PMID:39894503].

*Kidney.* Five biopsied patients had heterogeneous pathology: unspecific tubulointerstitial lesions and nephrocalcinosis in 3/5, peritubular capillaritis in one child, lupus-like full-house MPGN evolving to monotypic IgG1κ MPGN sensitive to immunomodulators, and one non-AA non-AL glomerular amyloidosis [PMID:28087478]. Clinically 4/5 had proximal tubular dysfunction and 3/5 nephrotic-range proteinuria [PMID:28087478]. Necker's three biopsies likewise showed different patterns (amyloidosis, interstitial fibrosis, mesangial sclerosis) despite a common genotype [PMID:28057010]. Suggested HPO: nephrocalcinosis (HP:0000121), glomerulonephritis (HP:0000099), amyloidosis (HP:0011034).

*Marrow and autopsy.* Haemophagocytosis was documented by marrow aspirate in only 6 Necker patients, though 5 met HLH criteria [PMID:28057010]. In an autopsy series of four deceased Finnish children, all had histological immune-complex glomerulonephritis, three had PAP and one cholesterol granulomas, and amyloid was found in lymph nodes and spleen [PMID:8163273].

### Genetic testing

Molecular confirmation by SLC7A7 sequencing follows suggestive biochemistry [PMID:20301535]; Necker sequenced the nine coding exons and intron-exon boundaries by Sanger [PMID:28057010]. Large rearrangements occur: a homozygous deletion of exons 3 to 10 was found by exome sequencing, microarray and qPCR in two Turkish siblings diagnosed in their 4th decade [PMID:38053936], and a previously unreported deletion in two Mexican siblings [PMID:28649527]. Deletion/duplication analysis should therefore accompany sequencing when only one or no variant is found (inference from these reports). Exome or NGS panels identified LPI in an adult with hyperammonemia [PMID:40834544] and, post-mortem, in an early-onset SLE-like case [PMID:34095032]. A literature compilation counted 43 SLC7A7 mutations in 130 patients from at least 98 families, with "no genotype-phenotype correlations" [PMID:17764084], so genotype cannot predict course. The Finnish founder allele is written c.895-2A>T [PMID:17764084] but 1181-2A>T in an older paper [PMID:10655553]; the Japanese founder is R410X, usable as a screening marker in northern Japan [PMID:10980538]. Whole-genome sequencing, karyotype, FISH, mtDNA analysis and repeat-expansion testing are not addressed by the cards and have no established role.

### Clinical criteria and differential diagnosis

No formal diagnostic criteria exist in the cards beyond the GeneReviews statement above [PMID:20301535]. Presentation is extremely variable even within families, "frequently leading to misdiagnosis or delayed diagnosis" [PMID:21308987]. Hepatosplenomegaly at diagnosis should alert clinicians; coeliac disease, other malabsorption and food allergy are common first labels [PMID:28057010]. Differentials supported by the cards: urea cycle disorders, HHH syndrome and citrullinemia type II among causes of hyperammonemia [PMID:12450676]; lysosomal storage, malabsorption, autoimmune disorders, hemochromatosis and osteoporosis [PMID:38053936]; HLH, since LPI "should therefore be considered in any patient presenting with hemophagocytic lymphohistiocytosis" [PMID:9931537]; early-onset SLE, particularly without response to immunosuppression [PMID:34095032] (ANA positive in 90% and hypocomplementemia in 85% of 20 reported lupus-like cases) [PMID:42778902]; and mixed proteinuria, tubular dysfunction or CKD of unknown origin [PMID:39293417]. Cystinuria is not discussed directly; the Necker workflow required normal cystine on amino-acid chromatography [PMID:28057010], which implies it is distinguished biochemically (inference).

### Screening and family testing

Newborn screening for LPI is not established in the cards; a pilot urease-GC-MS newborn programme (1 abnormal per 1,400) did not name LPI [PMID:12450676]. In northern Iwate, ten heterozygotes among 1190 newborns gave an estimated incidence of 1/57,000 [PMID:10980538] (prevalence is quoted as 1/60,000 in Finland [PMID:28057010] but 1:50,000 in Finland and 1:60,000 in northern Japan elsewhere [PMID:28649527]). At-risk sibs should be evaluated by molecular or biochemical testing, each sib having a 25% chance of being affected [PMID:20301535].
## 11. Outcome/Prognosis

### Survival and mortality

LPI remains life-limiting. In a Finnish nationwide matched register study (human, 2004-2022; 56 patients vs 1120 controls matched 1:20), 14 patients and 45 controls died, "corresponding to cumulative mortalities of 26.6% and 4.3%, respectively" [PMID:43104293]. Annual mortality was 1.51% with an almost eightfold risk of death versus controls, and bacterial infections were prominent among recorded causes of death [PMID:43104293]. Infections and immune dysregulation were more frequent in patients than controls [PMID:43104293]. Pulmonary alveolar proteinosis (PAP) dominates earlier-onset mortality in other series. In the Necker (Paris) cohort, 6 of 16 patients died at a mean age of 4 years from PAP, and pulmonary involvement was significantly associated with death [PMID:28057010]. In a Necker lung series, 6/10 children with lung involvement (60%) died, all with respiratory failure [PMID:25335805]. The Finnish autopsy report covered four paediatric deaths among 38 patients diagnosed since 1965; three had PAP [PMID:8163273]. Single cases illustrate the same pathways: a Mexican girl diagnosed at three died of chronic respiratory insufficiency while her sibling, diagnosed soon after birth, was stable on diet [PMID:28649527]; a Chinese proband died of respiratory failure after treatment non-adherence [PMID:42778902]; and a Japanese man in his 30s died after acute exacerbation of fibrotic NSIP-like ILD [PMID:39894503]. These are low-level single-case evidence.

The cards give no formal life-expectancy figure. Mortality data come from different settings: the Necker and Finnish autopsy series centre on paediatric deaths from PAP, whereas the 2004-2022 Finnish register highlights bacterial infection among causes of death [PMID:43104293]. A review notes that progression of pulmonary and renal complications "cannot be prevented", which influences prognosis, and that therapy prevents hyperammonemic episodes only "to some extent" [PMID:31213652].

### Morbidity and disability

*Kidney.* Renal disease was reported in as much as 75% of patients by 2007 and may lead to end-stage renal disease [PMID:28087478]. In 41 Finnish patients 56% had proteinuria and 53% hematuria; 17% developed ESRD and five received a transplant [PMID:26122628]. In a separate report of 39 Finnish patients, proteinuria occurred in 74% and hematuria in 38%, creatinine rose in 38% and cystatin C in 59%; four needed dialysis and developed severe anaemia poorly responsive to erythropoietin and iron [PMID:17517249]. A later Finnish transplant series states CKD leads to ESKD in "at least 10%" [PMID:39802587]. These estimates differ with cohort, age and definition. In the Necker cohort tubulopathy was seen in 11/11 screened patients, six developed chronic kidney failure at a mean age of 18.6 years, and half had GFR <90 ml/min at age 20; renal disease primarily affects older patients [PMID:28057010].

*Bone.* Osteopenia was reported in 12/15 Necker patients, 3 of whom fractured [PMID:28057010]. In contrast, the Finnish register found "no significant differences were observed in the cumulative incidence of fractures, cardiovascular disease, malignancies, or atopic disease" versus controls [PMID:43104293]; the cohorts, ascertainment and endpoints differ, so fracture risk remains unresolved.

*Growth, neurocognitive and other.* Mean last height was -2.51 SD in 11 Necker patients [PMID:28057010]. Persistent hypotonia or developmental disability occurred in 8/14, and more than half had cognitive disorders, attributed by the authors to chronic hyperammonemia [PMID:28057010]. Two severe cardiac events, including a myocardial infarction at age 34, occurred in the Necker cohort [PMID:28057010]. Adult patients had mild-to-moderate renal insufficiency and a moderate bleeding tendency without spontaneous bleeds [PMID:30070418]. Overall disability is not quantified in the cards.

### Quality of life

No LPI-specific quality-of-life study is present in the cards. Indirect evidence only: in a UCD natural-history study (190 children, 203 adults), patients "demonstrated worse physical and psychosocial HRQoL than their healthy peers and peers with PKU and diabetes" [PMID:37690181]; LPI was not reported as a separate group. A systematic review of 11 studies in intoxication-type inborn errors found HrQoL results "inconsistent" with psychological adjustment mostly no different or worse [PMID:25344299]. Neither can be assumed to apply to LPI.

### Complications and recovery potential

Complications covered across the cards include PAP, ILD, glomerular and tubular kidney disease, HLH-like episodes, cytopenias and bleeding. Recovery is limited. Corticosteroids were given to seven Necker patients, three during respiratory failure with HLH, "with no improvement in respiratory" outcome [PMID:28057010]. The same group found no obvious benefit from oral citrulline, lysine or arginine supplementation for prognosis [PMID:28057010]. Some lupus-like nephritis responded to immunomodulators [PMID:28087478]. A sibling with milder ILD stabilised on treatment [PMID:42778902]. Early diagnosis with dietary therapy was associated with stability in one family [PMID:28649527], but that is anecdotal.

### Prognostic factors

Pulmonary involvement is the main adverse factor [PMID:28057010]; the Necker authors also state that early onset of pulmonary disease is associated with severe prognosis. Age at diagnosis was "a borderline predictor of overall survival" (logrank p = 0.16) [PMID:28057010], and age-adjusted plasma lysine and earlier diagnosis were borderline predictors of poorer outcome. The authors were "surprised to find some evidence for a higher plasma concentration of lysine in patients with a poor prognosis" [PMID:28057010]; the mechanism is unclear and the finding is from 16 patients. Urine beta2-microglobulin is a sensitive early renal marker, though its prognostic value is not tested in the cards [PMID:26122628]. No genotype-phenotype correlation exists [PMID:21308987], and siblings with the same genotype can diverge, as with the Chinese siblings above [PMID:42778902]. Delayed diagnosis increases morbidity and mortality [PMID:38703326].

### Pregnancy

In 18 pregnancies in 9 Finnish mothers (retrospective), maternal LPI was "truly associated with increased risk of anemia, toxemia, and intrauterine growth retardation during pregnancy and bleeding complications during delivery" [PMID:16423630]. Nevertheless "Successful pregnancies and deliveries can still be achieved with careful follow-up of blood pressure and laboratory values", children generally developed normally, and the authors propose centralising deliveries [PMID:16423630]. Case reports (low-level evidence) vary: an uneventful pregnancy with caesarean at 37 weeks [PMID:24032281]; three early miscarriages before a natural birth with food aversion, growth restriction and suspected preeclampsia [PMID:37835050]; a Turkish mother with multifocal placental infarcts, normal infant development after 6 months of exclusive breastfeeding, and mild proteinuria from month four postpartum [PMID:24142278]; and a 25-year-old with HLH and SLE who had transient hyperammonaemia, second-trimester thrombocytopenia treated with corticosteroids and IVIG, and caesarean at 35 weeks with favourable outcomes [PMID:42404602].

### Kidney transplantation

In all Finnish LPI recipients (8 patients, 10 allografts, 2005-2023), acute rejection followed four transplantations; 1-, 5- and 10-year graft survival was 80%, 68.6% and 51.4%, with patient survival 88%, 86% and 50% [PMID:39802587]. The authors conclude transplantation is feasible but rejection seems frequent and PAP may occur [PMID:39802587]. Earlier Finnish reports concluded dialysis and transplantation were not prohibited by LPI [PMID:17517249; PMID:26122628].
## 12. Treatment

### Overall strategy and evidence base

No curative or disease-specific drug exists for LPI. One recent case series states that "Currently, there is no specific medication for LPI, and treatment primarily involves dietary therapy and managing symptomatic complications." [PMID:38910857] The French Necker cohort review describes management as empirical: "General therapeutic management remains empirical with 3 major axes: prevention of hyperammonemia, nutritional supplementation and prevention of specific complications." [PMID:28057010] Almost all treatment evidence is observational. It comes from Finnish and French cohorts, short human physiology trials of lysine, and single case reports, which are low-level evidence. No randomised trials are cited here. No registered LPI-specific trials were identified in this review's search.

### Diet and urea-cycle support

**Protein restriction.** Standard long-term care is a low-protein diet. A consensus target of about 1 g/kg/day is reported [PMID:28057010]. A Chinese review recommends 0.8–1.5 g/kg/day in children [PMID:38444501]. Many patients restrict protein themselves: "As a protective mechanism, most patients develop strong aversion to protein-rich foods early in life." [PMID:17588131] In the French cohort, protein aversion occurred in 9/13 patients, and 4 needed episodic enteral and 3 parenteral nutrition [PMID:28057010]. Historical Finnish data (20 patients) reported that arginine supplementation with more protein "has lead to a remarkable catch-up growth in some patients." [PMID:1155480]

**Oral L-citrulline.** Citrulline is absorbed normally and is converted to arginine and ornithine, which are the deficient urea-cycle intermediates [PMID:17588131]. Mechanistically, "Citrulline supplementation partially restores the function of the urea cycle that is impaired by deficiency of arginine and ornithine, but does not correct the chronic lysine deficiency." [PMID:17224331] Doses reported:
- French cohort: mean 106.2 mg/kg/day (SD 46.2) in all 16 patients [PMID:28057010].
- Usual ceiling: the authors state "L-Citrulline supplementation is thus usually limited to 100 mg/kg/d" [PMID:28057010].
- Chinese review recommendation: 100 mg/kg [PMID:38444501].

The ceiling reflects a historical worry that extra arginine could raise nitric oxide (NO) and inflammatory damage in macrophages. The French authors note that arginine and NO were later shown to be lacking in macrophages, so the dose "may need to be reassessed" [PMID:28057010]. A single patient (compound heterozygote for a 5.3-kbp Alu-mediated deletion and IVS3+1G>A) supports an arginine/NO deficit. His endothelium-dependent vasodilation and NOx were markedly reduced, and "They became normal after an L-arginine infusion." [PMID:11544277] In the Finnish cohort (n=41), weight-based citrulline doses and plasma citrulline were not associated with renal function [PMID:26122628].

Citrulline is only partly effective. Patients on it "still consume a very restricted diet" [PMID:17588131]. Reviewers add that therapy "can prevent hyperammonemic episodes to some extent" [PMID:31213652], and that pulmonary and renal complications progress regardless [PMID:31213652]. The French cohort "did not find any obvious benefit from oral supplementation with citrulline, lysine or arginine" on outcome [PMID:28057010].

**Nitrogen scavengers.** Sodium benzoate and sodium phenylbutyrate are used by some patients [PMID:17588131]. In France, 7/16 patients received scavengers (phenylbutyrate n=6, benzoate n=3) for hyperammonaemia >80 µmol/L, with no prognostic difference [PMID:28057010]. Doses are adjusted to glutamine levels [PMID:28057010].

**Acute hyperammonaemia.** GeneReviews describes "intravenous administration of arginine chloride and nitrogen-scavenger drugs (sodium benzoate, sodium phenylacetate)" [PMID:20301535]. Orphanet adds dextrose infusion and/or extra-renal depuration, and says "Due to HLH, intravenous lipids should be avoided." [ORPHA:470]

### L-lysine

Plasma lysine is chronically low (one-third to one-half of the normal mean in the early Finnish series [PMID:1155480]), and lysine has been given by two routes.
- **IV load (human physiology):** 3.3 mmol/kg over 90 min in 6 adults with LPI and 4 controls had "minimal clinical or biochemical untoward effects". One patient had moderate hyperammonaemia (peak 112 µmol/L) and two had mild nausea. Orotic acid excretion rose in 2 subjects [PMID:10831173]. The study was prompted by the concern that "high lysine concentrations inhibit several enzymes of the urea cycle" [PMID:10831173].
- **Short-term oral (6 patients):** doses of 0.55 and 1.1 mmol/kg "caused profuse diarrhea in first 3 patients", although no significant urea-cycle effect was seen. Low doses of 0.05 mmol/kg three times daily normalised plasma lysine and were well tolerated short-term [PMID:12870174].
- **12-month oral (27 Finnish patients):** low doses with meals improved fasting plasma lysine "without causing hyperammonemia or other recognizable side effects" [PMID:17224331]. Diarrhoea from unabsorbed lysine had limited earlier attempts [PMID:17224331].
- **Recommendations and outcome data:** a Chinese review suggests lysine 20–50 mg/kg/day if tolerated [PMID:38444501]. In France only 3 patients transiently received lysine, with no outcome benefit seen [PMID:28057010]. The French authors also found borderline-higher lysine (still within the normal-to-low range) associated with poor prognosis, mechanism unknown [PMID:28057010]. Plasma lysine correction is therefore a biochemical, not a proven clinical, endpoint.

### Carnitine and micronutrients

Carnitine is part of standard care [PMID:20301535]. Doses are 20–50 mg/kg/day [PMID:28057010] and 35 mg/kg in a case report [PMID:38444501]. Four French patients received it, with no prognostic difference [PMID:28057010]. In 28 Finnish patients' food records (1.5–61 years), "Their diet is highly deficient in calcium, vitamin D, iron and zinc." Individualised supplementation with regular dietary monitoring is "an essential part of the treatment of LPI" [PMID:17588131]. Selenium deficiency (myocardiopathy, myopathy) is also noted, so targeted nutritional monitoring is advised [PMID:28057010]. Growth hormone helped patients with coexisting GH insufficiency, but its use in LPI has not been evaluated [PMID:28057010].

### Bone, renal and cardiovascular measures

Osteoporosis is a major feature. In one case report, oral bisphosphonate (alendronate) was used, and its abstract states "Treatment with oral bisphosphonates improves bone mineral density even in severe osteoporosis." [PMID:16868861] This rests on one patient. The French cohort found osteopenia in 12/15 patients, 3 with fractures [PMID:28057010]. A Finnish register study found no significant excess of fractures versus controls [PMID:43104293]. The sources therefore disagree on fracture burden. The cards contain no statin trial. The French authors state that "ACE-blockers and hypolipidemic agents may play an essential role", and three adults received ACE inhibitors for proteinuria [PMID:28057010]. A case report on carnitine and prednisone showed cholesterol and D-dimer falling after they were added [PMID:38444501].

### Pulmonary alveolar proteinosis (PAP) and interstitial lung disease

- **Whole-lung lavage (WLL):** this is the established PAP procedure [PMID:20301535]. All French patients with PAP underwent whole lavage, and six died of PAP at a mean age of 4 years [PMID:28057010]. In a sibling pair, one child with severe alveolar proteinosis improved with a protein-restricted diet and WLL [PMID:38910857].
- **GM-CSF:** one infant (8 months) had two WLLs (first on veno-venous ECMO, then with a selective bronchial blocker) and was then weaned from daytime respiratory support "on initially subcutaneous, then on inhaled GM-CSF therapy" [PMID:38831374]. The authors say GM-CSF "might be of benefit", and note it "has not been scientifically justified" before [PMID:38831374]. In vitro, GM-CSF induced SLC7A7 expression in monocytes of one patient (2-fold mRNA rise), but y+L transport activity "remained unaffected" [PMID:21110863]. GM-CSF-associated fever and leukocytosis are not documented in the supplied cards.
- **Heart-lung transplant:** PAP recurred after heart-lung transplantation in a child [PMID:15289783] (single case).
- **ILD:** in a Japanese man in his 30s, fibrotic NSIP-like ILD on cryobiopsy progressed despite nintedanib and twice-repeated corticosteroid pulses, and he died [PMID:39894503] (single case).

### Immune dysregulation: HLH/MAS and lupus-like disease

In 20 reported lupus-like cases, "Treatment primarily involved glucocorticoids and immunosuppressants, whereas plasma exchange and hematopoietic stem cell transplantation were used only rarely." [PMID:42778902] Treatment non-adherence preceded fatal respiratory failure in one proband [PMID:42778902]. Reported agents include:
- **Corticosteroids:** given to 7 French patients (3 for respiratory failure with HLH, with no respiratory improvement; 2 for isolated HLH; 2 for kidney disease) [PMID:28057010].
- **Combination immunotherapy:** methylprednisolone, immunoglobulin and cyclophosphamide, with ferritin, LDH and triglycerides falling, although lung lesions worsened [PMID:38910857].
- **Lupus-like glomerulonephritis:** one adolescent partly recovered with corticosteroids, mycophenolate mofetil and an ACE blocker [PMID:28057010].
- **IVIG:** authors proposed it because humoral responses are defective [PMID:10361230].

### Transplantation

- **Kidney:** in the Finnish cohort, 17% developed ESRD and five received a transplant [PMID:26122628]. A retrospective Finnish cohort (8 patients, 10 allografts) reported acute rejection after four transplantations (two T-cell-mediated, two antibody-mediated). Graft survival was 80%, 68.6% and 51.4% at 1, 5 and 10 years, and patient survival 88%, 86% and 50%. Transplantation was feasible, but the "acute rejection rate seems high" and PAP may occur [PMID:39802587]. One case report described improved protein tolerance and ornithine, lysine and arginine levels after transplant [PMID:36223829].
- **Allogeneic HSCT/PBSCT:** the first allo-HSCT for LPI (2019) was called promising [PMID:38910857]. A second allo-PBSCT for HLH, with 21-year follow-up, has been reported [PMID:41337869]. This rests on two cases, so it is not established practice.

### Advanced therapeutics, pharmacogenomics, personalisation

No gene, cell or RNA therapy is in clinical use, and no pharmacogenomic guidance is known; the cards give none. No genotype–phenotype correlation has been found [PMID:21308987], and family variability is extreme, so treatment is individualised to ammonia, glutamine, nutritional and organ status.

### Suggested ontology terms

Suggested terms, to be verified: CHEBI L-citrulline (CHEBI:16349), L-lysine (CHEBI:18019), L-arginine (CHEBI:16467), L-carnitine (CHEBI:16347). NCIT preferred names, without IDs: Citrulline; Lysine; Carnitine; Sodium Benzoate; Sodium Phenylbutyrate; Alendronate; Prednisone; Cyclophosphamide; Intravenous Immunoglobulin; Sargramostim; Therapeutic Bronchoalveolar Lavage; Kidney Transplantation; Allogeneic Hematopoietic Stem Cell Transplantation; Low Protein Diet.
## 13. Prevention

### Primary prevention and genetic counselling

LPI cannot be prevented in an at-risk pregnancy except by reproductive choices. It is autosomal recessive: "each sib of an affected individual has a 25% chance of being affected, a 50% chance of being an asymptomatic carrier, and a 25% chance of being unaffected and not a carrier." [PMID:20301535] Biallelic SLC7A7 variants confirm the diagnosis [PMID:20301535]. Once the familial variants are known, carrier testing of relatives and prenatal or preimplantation testing are options. The cards do not discuss them, so they are general practice for autosomal recessive disorders and are given without citation.

Founder populations are the main targets for awareness. Finnish prevalence is reported as 1/60,000 [PMID:28057010], and Orphanet gives about 1/60,000 for Japan and Finland [ORPHA:470]. The same Orphanet record also lists prevalence as "Unknown" [ORPHA:470], so the figures conflict. In northern Iwate, Japan, 10 heterozygotes among 1190 newborns gave an estimated incidence of 1/57,000, and R410X was "useful as a molecular marker for screening LPI patients in the northern part of Japan" [PMID:10980538]. That was a research survey, not a population screening programme.

### Secondary prevention: early diagnosis

Diagnosis is often late: "extreme variability in the clinical presentation even within individual families, frequently leading to misdiagnosis or delayed diagnosis" [PMID:21308987]. Symptoms usually begin after weaning [PMID:21308987]. In the French cohort, mean age at diagnosis was 4.1 years (SD 5.3) [PMID:28057010]. One case report describes a delayed diagnosis in a 4-year-old with failure to thrive, chronic diarrhoea and rectal prolapse [PMID:33134088]. Earlier recognition matters because pulmonary involvement "was significantly associated with death", and age at diagnosis was only a borderline predictor of survival (log-rank p = 0.16) [PMID:28057010]. No newborn screening programme for LPI is documented in the cards. I cannot say whether one exists anywhere.

### Immunisation and infection prevention

No disease-specific vaccine exists. LPI patients have humoral defects. In 12 patients, one to three IgG subclasses were decreased in 10, and diphtheria, tetanus and Hib antibodies were below detection in 4, 3 and 8 of 11. After revaccination, "two patients still failed to develop measurable antibodies against diphtheria, two against Hib and six against one or more of the three serotypes of 23-valent pneumococcus vaccine." [PMID:10361230] T-cell proportions and proliferation were normal [PMID:10361230]. The authors suggest that some patients "may benefit from intravenous immunoglobulin therapy" [PMID:10361230]. In the Finnish nationwide register (56 patients vs 1120 controls), "Bacterial infections were prominent among all recorded causes of death" in LPI. Cumulative mortality was 26.6% against 4.3% [PMID:43104293]. No specific infection-prophylaxis regimen is described in the cards.

### Prophylaxis of hyperammonaemia and nutritional complications

Citrulline, a restricted protein intake and (for some patients) nitrogen scavengers aim to prevent postprandial hyperammonaemia [PMID:17588131]. This is incomplete, since therapy prevents episodes only "to some extent" [PMID:31213652]. Because the restricted diet is deficient in calcium, vitamin D, iron and zinc, "regular monitoring of dietary intake" is advised [PMID:17588131]. Orphanet advises avoiding intravenous lipids because of HLH [ORPHA:470].

### Tertiary prevention: surveillance

- **Kidney:** urine beta2-microglobulin "is a sensitive early marker of renal involvement, and it should be monitored regularly in LPI patients" [PMID:26122628]. In 41 Finnish patients it was elevated in 90%, proteinuria in 56% and ESRD in 17% [PMID:26122628].
- **Lung and cardiovascular:** the French authors stress careful renal and cardiovascular monitoring. They note that autoimmune complications "appear accessible to classical therapeutics" [PMID:28057010]. Lung surveillance schedules are not given.
- **Adherence:** in a case series, treatment non-adherence led to fatal respiratory failure [PMID:42778902].
- **Bone and haematology:** osteopenia occurred in 12/15 French patients [PMID:28057010], and 15/20 early Finnish patients had leukocyte counts below 4,000/mm3 [PMID:1155480]. Specific monitoring intervals are not given in the cards.

### Pregnancy

In 18 pregnancies in 9 Finnish mothers, maternal LPI carried "increased risk of anemia, toxemia, and intrauterine growth retardation during pregnancy and bleeding complications during delivery". Children generally developed normally. Careful follow-up of blood pressure and laboratory values allows successful pregnancies, and the authors propose centralising deliveries in units able to manage bleeding and rare inborn errors of metabolism [PMID:16423630].

### Public health

Beyond awareness in Finland and northern Japan, no population-level preventive measures are documented in the cards.
## 14. Other Species / Natural Disease

### Taxonomy and orthologs

The NCBI Gene records give the following SLC7A7 orthologs relevant to LPI research. Human SLC7A7 is Gene ID 9056 at 14q11.2 [NCBIGene:9056]. The model-organism orthologs are:

| Species | NCBI Taxon | NCBI Gene | Location (from NCBI record) |
|---|---|---|---|
| Mouse (*Mus musculus*) Slc7a7 | 10090 | 20540 | chromosome 14, NC_000080.7 (54606899..54657525, complement) [NCBIGene:20540] |
| Rat (*Rattus norvegicus*) Slc7a7 | 10116 | 83509 | chromosome 15p13, NC_086033.1 [NCBIGene:83509] |
| Zebrafish (*Danio rerio*) slc7a7 | 7955 | 641560 | chromosome 7, NC_141027.1 [NCBIGene:641560] |

(Evidence type: database records. The human gene coordinates differ slightly by source: the NCBI annotation ends at 22819791, whereas an Ensembl lookup gave an end of 22829820 for ENSG00000155465 [NCBIGene:9056].)

### Breeds and naturally occurring disease

Breed ontology (VBO) terms are not applicable: no breed-associated LPI has been recorded. An OMIA search for "lysinuric" returned "No phene records found" [OMIA:000256-9615], and a search for SLC7A7 likewise returned no phene records [OMIA:000256-9615]. The cards therefore support no naturally occurring, spontaneous LPI or SLC7A7-deficiency in any domestic or wild animal species; the animal models are all engineered or induced (see Section 15).

OMIA does list cystinuria in animals, but it is a distinct disorder caused by other genes: type I in dog is linked to SLC3A1 ("Cystinuria, type I - A Canis lupus familiaris dog SLC3A1") [OMIA:000256-9615] and type B in domestic cat to SLC7A9 ("Cystinuria, type B Felis catus domestic cat SLC7A9") [OMIA:002023-9685]. OMIA also has a generic cystinuria entry for the maned wolf with no gene listed [OMIA:001878-68728]; none of the cystinuria entries names SLC7A7. These should not be used as animal models of LPI.

### Veterinary relevance and comparative pathology

No veterinary disease entry for LPI exists in the cards. The comparative value of other species lies in engineered models:

- Mouse: Slc7a7 knockout mice show reduced plasma and increased urinary cationic amino acids as in human LPI [PMID:32504080]. Mouse and human differ in detail, however. In the inducible knockout, urinary hyperexcretion of arginine and ornithine exceeded that of lysine, and the authors suggest "y+LAT1/CD98hc has a more prominent role in the tubular reabsorption of lysine in humans than in mice" [PMID:31653080]. Foamy alveolar macrophages (a pulmonary alveolar proteinosis correlate) appeared in only 5 of 14 knockout animals [PMID:31653080].
- Zebrafish: slc7a7-deficient larvae lack microglia because macrophages enter retina and brain but die during the developmental wave of neuronal apoptosis [PMID:32973110]. Slc7a7 is the main cationic amino acid transporter in larval macrophages, so this is a macrophage-biology readout rather than a model of the whole human syndrome [PMID:32973110].
- Rat: the cards give only the gene record; no rat disease model is described.

### Evolutionary conservation

Conservation is evidenced here only by the presence of orthologous Slc7a7 genes in mouse, rat and zebrafish [NCBIGene:20540] [NCBIGene:83509] [NCBIGene:641560] and by functional parallels: loss of Slc7a7 in mouse causes cationic amino acid imbalance and growth failure [PMID:32504080], and in zebrafish it impairs efferocytic macrophages [PMID:32973110]. The cards contain no sequence-identity or synteny data. The only structural data are for the human y+LAT1-4F2hc complex [PMID:40106545].

### Zoonotic potential and cross-species susceptibility

Not applicable: LPI is an inherited metabolic disorder, not an infectious disease. The cards contain no information on transmission or cross-species susceptibility.
## 15. Model Organisms

### Overview

The cards describe five groups of LPI models: a gene-trap mouse, CRISPR global knockout mice, a tamoxifen-inducible adult mouse (plus tissue-restricted conditional lines), a zebrafish mutant, and human or cell-line systems. Species records are in NCBI Gene: mouse Slc7a7 [NCBIGene:20540] and zebrafish slc7a7 [NCBIGene:641560]. MGI, ZFIN and IMPC are the relevant model-organism databases, but the cards contain no records from them, so no database-specific claims are made.

### Mouse models

**Gene-trap Slc7a7-/- (retroviral gene trap in ES cells).** The mutation "was generated by high-throughput retroviral gene-trapping in embryonic stem cells", and the mice "displayed intrauterine growth restriction (IUGR), commonly leading to neonatal lethality" [PMID:17376816]. Fetal liver showed marked downregulation of Igf1 [PMID:17376816]. Surviving adults "presented metabolic derangement consistent with that observed in human LPI" after heavy protein ingestion, and microarrays showed 488 changed transcripts in intestine and 521 in liver [PMID:17376816]. Limitation: this model yielded "only two surviving homozygous knockout mice for postnatal studies owing to early lethality" [PMID:37486182].

**CRISPR global knockout (exons 3-4 deleted; Lbu and Bay lines).** Two lines were made by deleting exons 3 and 4 [PMID:32504080]. Perinatal lethality occurred in Slc7a7Lbu/Lbu (C57BL/6) and Slc7a7Bay/Bay (C57BL/6NJ) mice [PMID:32504080]. Survival improved on a 129 Sv/Ev x C57BL/6 F2 background, but with postnatal growth failure [PMID:32504080]. Lbu/Lbu mice had reduced plasma and increased urinary cationic amino acids; renal cortex showed loss of brush border and lipid vacuolation, suggesting proximal tubular dysfunction; skeletal development was delayed with suggested decreased mineralization; kidneys, lungs and liver also showed delayed development [PMID:32504080]. The authors state the F2 mixed-background model "recapitulates multiple human LPI phenotypes" [PMID:32504080]. Limitation: survival depends on genetic background.

A follow-up in the same Lbu/Lbu line (juvenile cohorts, expanded dataset of 140 mice) reported 70% lower body weight, 87% lower plasma IGF-1 and delayed skeletal development compared with wild-type littermates [PMID:37486182]. Embryos had mild IUGR (25% lower body weight at E17.5) with plasma IGF-1 similar to wild type, so IGF-1 deficiency is postnatal in this line [PMID:37486182]. This contrasts with the earlier gene-trap model, in which fetal liver Igf1 was markedly down [PMID:17376816]. Preweaning lethality confined tissue harvests to about 18 days of age [PMID:37486182].

**Osteoblast-lineage conditional knockouts (Ocn-Cre, Prx1-Cre).** A floxed allele (C57BL/6N-Slc7a7tm1c(EUCOMM)Wtsi, loxP flanking exons 3 and 4) was crossed with Ocn-Cre and Prx1-Cre. These mice "demonstrated similar growth to that of sex-matched Slc7a7f/f littermates", and the authors concluded that "Slc7a7 deficiency in the osteoblastic lineage was not a major contributor to these phenotypes" [PMID:37486182]. Application: this argues that the skeletal and growth phenotype is systemic rather than osteoblast-intrinsic.

**Tamoxifen-inducible adult knockout (UBC-Cre-ERT2).** This was described as the "first viable animal model of LPI" [PMID:31653080]. On a low-protein diet, survival was reduced (about 50% at 1 month after induction); there were dramatic decreases in body and white adipose tissue weights but no change in liver, skeletal muscle or kidney weights [PMID:31653080]. Citrulline (1 mg/mL in drinking water) raised survival to 100% at 1 month [PMID:31653080]. Plasma arginine and lysine were low with ornithine unaltered, and bronchoalveolar lavage macrophage Slc7a7 mRNA fell to about 20% [PMID:31653080]. Foamy alveolar macrophages were seen in only 5 of 14 knockout animals, paralleling the incomplete penetrance of human PAP [PMID:31653080]. Brain water content and astrocytosis were increased, and citrulline normalized brain edema [PMID:31653080]. A later paper describes the model as recapitulating reduced plasma cationic amino acids, impaired renal reabsorption, hyperammonemia, orotic aciduria and PAP [PMID:37486182]. Limitations: urinary arginine and ornithine excretion exceeded lysine, unlike human LPI [PMID:31653080]; and "the low viability of the model without citrulline treatment precludes assessing whether the metabolic derangement contributes to PAP development" [PMID:31653080].

**Erythropoiesis and EPO studies.** Whole-body Slc7a7 knockout mice had impaired erythropoiesis with markedly reduced mean corpuscular volume; LDH and bilirubin were comparable to controls, arguing against hemolysis [PMID:39881295]. "However, this defect was not replicated in mice with Slc7a7 deficiency restricted to erythroblasts or myeloid cells", and control bone marrow transplants did not rescue it [PMID:39881295]. Circulating erythropoietin was significantly decreased, Slc7a7 is expressed in renal EPO-producing cells (public scRNA-seq), and EPO 500 U/kg daily for three days restored erythroid precursors; after citrulline treatment serum EPO was similar between genotypes [PMID:39881295]. Defective erythropoiesis was linked to impaired renal EPO production and iron overload [PMID:39881295]. The card notes that human microcytic normochromic anemia was cited, not tested [PMID:39881295].

### Zebrafish slc7a7 mutant

A mutant zebrafish "devoid of microglia" carries a slc7a7 mutation [PMID:32973110]. Macrophages enter retina and brain but die during the developmental wave of neuronal apoptosis; slc7a7 expression is induced in tissue macrophages within 1-2 h of efferocytosis [PMID:32973110]. The authors conclude Slc7a7 "is vital not only for microglia but also for any steadily efferocytic tissue macrophages" [PMID:32973110]. It models macrophage cationic amino acid handling, not the renal, intestinal or hyperammonemic features. The card is abstract-only.

### Cellular and in vitro models

- **Xenopus oocytes.** The Spanish-patient missense mutation abolished y+LAT-1 transport when co-expressed with 4F2hc in oocytes, supporting loss of function [PMID:10080182]. Oocyte functional analysis was also used for further variants [PMID:10655553] [PMID:15776427].
- **Patient monocytes, alveolar macrophages, fibroblasts (one 21-year-old patient with PAP vs 9 healthy donors; single-patient, low-level evidence).** System y+L activity was markedly lowered in monocytes and alveolar macrophages, but fibroblasts showed no defect, "due to compensation by the SLC7A6/y+LAT2 isoform" [PMID:21110863]. LPI monocytes responded to rGM-CSF with a 2-fold SLC7A7 mRNA increase without change in y+L activity [PMID:21110863].
- **THP-1 macrophages with SLC7A7 silencing.** PMA-induced differentiation increases SLC7A7 mRNA and y+LAT1; silencing "causes a significant reduction of system y(+)L activity and a subsequent, marked increase of arginine and lysine cell content" [PMID:21586674].
- **Caco-2, renal proximal tubular cells and macrophages.** SLC7A7 is particularly abundant in monocyte-derived macrophages, Caco-2 and HRPTEpC; y+LAT1 predominates in macrophages and y+LAT2 in fibroblasts [PMID:31705628].
- **Primary alveolar macrophages.** Human alveolar macrophages express SLC7A7 and SLC7A6, and arginine influx is mainly via system y+L [PMID:17363779].
- **LPI patient macrophages.** LPI macrophages secreted less nitric oxide; TLR9-pathway responses were down while TLR2/1 and TLR4 cytokine secretion was increased (mixed direction) [PMID:26210182].
- **Computational/structural.** Cryo-EM structures of human y+LAT1-4F2hc in inward-open and outward-open states, with MD simulations, were reported; the authors state the relationship between LPI and specific mutations "has yet to be fully understood" [PMID:40106545].

### Summary table

| Model | Organism / type | Key phenotypes | Recapitulates | Limitations | PMID |
|---|---|---|---|---|---|
| Gene-trap Slc7a7-/- | Mouse, constitutive | IUGR, neonatal lethality, low fetal liver Igf1 | Metabolic derangement after protein load | Only two survivors for postnatal study | 17376816; 37486182 |
| CRISPR Lbu/Bay (exons 3-4) | Mouse, constitutive | Growth failure, renal brush-border loss, delayed skeletal/lung/liver development, altered amino acids | Plasma/urine amino acids, kidney, skeleton | Perinatal lethality on inbred backgrounds | 32504080; 37486182 |
| Ocn-Cre / Prx1-Cre cKO | Mouse, conditional | Growth similar to littermates | Tests osteoblast role (not major) | Negative result | 37486182 |
| UBC-Cre-ERT2 | Mouse, inducible adult | Weight loss, ~50% survival, PAP in 5/14, brain edema | Biochemistry, PAP | Arg/orn > lys urinary excretion; low viability without citrulline | 31653080 |
| EPO/erythroid studies | Mouse, whole-body/lineage KO | Low MCV, low EPO, iron overload | Anemia mechanism | Human anemia not tested | 39881295 |
| slc7a7 mutant | Zebrafish larva | No microglia; efferocytic macrophage death | Macrophage dysfunction | Not systemic LPI | 32973110 |
| Patient cells, THP-1, Caco-2, HRPTEpC | Human in vitro | Lowered y+L activity; raised intracellular Arg/Lys | Cell-type-specific transport defect | Single patient; mixed immune signals | 21110863; 21586674; 31705628; 26210182 |
| Xenopus oocytes | Heterologous expression | Loss of transport for tested missense | Variant function | Not disease context | 10080182 |

## Open Questions

The writers reported the following gaps, together with the plan's sub-questions the evidence covered only thinly.

1. **Epidemiology.** There is no population-based prevalence or incidence outside Finland and northern Japan, and no published carrier frequency. The Finnish carrier estimate of about 1/120 used here is derived from gnomAD allele counts and is not a published figure. Sources conflict on the Finnish figure (1/50,000 vs 1/60,000), and Orphanet also lists prevalence as "Unknown" [ORPHA:470]. Sex ratio, consanguinity rates and Italian prevalence are not documented.
2. **Variant nomenclature and functional data.** The Finnish founder allele is described as c.895-2A>T (splice acceptor), 1181-2A>T, and in Torrents 1999 as a missense/premature-stop change. These labels should be reconciled against a reference transcript (NM_003982.4). Systematic functional classification of variants is lacking, including trafficking and dominant-negative effects. ClinVar and gnomAD-linked ClinVar counts differ.
3. **Modifiers.** No modifier gene or epigenetic factor explains the wide intrafamilial variability [PMID:17764084], for example why only some patients develop PAP, HLH or nephropathy.
4. **Mechanism of the non-epithelial complications.** Arginine trapping and NO dysregulation in macrophages, the TLR/cytokine abnormalities and the link to PAP, HLH and autoimmunity are supported mainly by in vitro data, single patients and mouse models. Direct evidence in patients is limited. No proteomic, metabolomic, single-cell or epigenomic patient profiling was found.
5. **Bone and growth.** Osteopenia is common in the French cohort, but the Finnish register found no excess of fractures. The skeletal mechanism is unresolved: osteoblast-specific knockouts showed no bone phenotype.
6. **Treatment evidence.** No randomized trials, consensus guidelines or LPI-specific registered trials were identified. Citrulline, lysine and scavenger doses rest on small studies and expert practice. GM-CSF, HSCT, bisphosphonate and nintedanib use rests on single case reports. The optimal citrulline dose, given the arginine/NO concern, remains debated.
7. **Outcomes and quality of life.** No LPI-specific quality-of-life, neurocognitive or disability study was found; the HRQoL evidence cited comes from urea cycle and intoxication-type disorders in general. Long-term multinational survival data and validated prognostic biomarkers are lacking. Urine β2-microglobulin is proposed only as an early renal marker.
8. **Screening.** LPI is not part of established newborn screening, and its feasibility (for example in founder regions) is unstudied beyond the Iwate heterozygote survey. Prenatal and preimplantation diagnosis are described here only as general practice for autosomal recessive disease.
9. **Database records.** OMIM and Orphanet pages could not be fetched in full (only excerpts were captured). ICD-10 E72.0 and ICD-11 5C60.Y were taken from Orphanet and not checked against WHO ICD.

## References

- HGNC:11065 HGNC; UniProt Consortium n.d.. HGNC:11065 SLC7A7 record (REST) and UniProtKB/Swiss-Prot Q9UM01 (YLAT1_HUMAN) entry, selected lines. <https://rest.genenames.org/fetch/symbol/SLC7A7 ; https://rest.uniprot.org/uniprotkb/Q9UM01.txt> evidence: citations/hgnc-undated-slc7a7-11065-uniprot-q9um01.md
- MESH:C562687 NLM MeSH undated (current record). Lysinuric Protein Intolerance (MeSH supplementary concept). <https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=mesh&id=67562687 (MeSH UID 67562687, record C562687)> evidence: citations/mesh-undated-lysinuric-protein-intolerance.md
- MIM:222700 OMIM (Online Mendelian Inheritance in Man) undated (current entry). Entry - #222700 - LYSINURIC PROTEIN INTOLERANCE; LPI - OMIM. <https://www.omim.org/entry/222700> evidence: citations/omim-undated-lysinuric-protein-intolerance.md
- MIM:603593 HGNC; UniProt Consortium n.d.. HGNC:11065 SLC7A7 record (REST) and UniProtKB/Swiss-Prot Q9UM01 (YLAT1_HUMAN) entry, selected lines. <https://rest.genenames.org/fetch/symbol/SLC7A7 ; https://rest.uniprot.org/uniprotkb/Q9UM01.txt> evidence: citations/hgnc-undated-slc7a7-11065-uniprot-q9um01.md
- MONDO:0009109 NCBI ClinVar undated. NC_000014.9:g.(?_22773590)_(22776338_?)del AND Lysinuric protein intolerance - ClinVar. <https://www.ncbi.nlm.nih.gov/clinvar/RCV000634961/> evidence: citations/clinvar-undated-lpi-rcv000634961.md
- MedGen:C0268647 NCBI ClinVar undated. NC_000014.9:g.(?_22773590)_(22776338_?)del AND Lysinuric protein intolerance - ClinVar. <https://www.ncbi.nlm.nih.gov/clinvar/RCV000634961/> evidence: citations/clinvar-undated-lpi-rcv000634961.md
- NCBIGene:20540 NCBI Gene n.d.. NCBI Gene: SLC7A7 (human, Gene ID 9056) and orthologs Slc7a7 (mouse 20540), Slc7a7 (rat 83509), slc7a7 (zebrafish 641560). <https://www.ncbi.nlm.nih.gov/gene/9056> evidence: citations/ncbi-undated-slc7a7-gene-and-orthologs.md
- NCBIGene:641560 NCBI Gene n.d.. NCBI Gene: SLC7A7 (human, Gene ID 9056) and orthologs Slc7a7 (mouse 20540), Slc7a7 (rat 83509), slc7a7 (zebrafish 641560). <https://www.ncbi.nlm.nih.gov/gene/9056> evidence: citations/ncbi-undated-slc7a7-gene-and-orthologs.md
- NCBIGene:83509 NCBI Gene n.d.. NCBI Gene: SLC7A7 (human, Gene ID 9056) and orthologs Slc7a7 (mouse 20540), Slc7a7 (rat 83509), slc7a7 (zebrafish 641560). <https://www.ncbi.nlm.nih.gov/gene/9056> evidence: citations/ncbi-undated-slc7a7-gene-and-orthologs.md
- NCBIGene:9056 NCBI ClinVar n.d.. ClinVar record counts for SLC7A7 by clinical significance and variant type (E-utilities esearch). <https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=SLC7A7[gene]> evidence: citations/clinvar-undated-slc7a7-variant-counts.md
- OMIA:000256-9615 OMIA (University of Sydney) n.d.. OMIA search results for lysinuric protein intolerance, SLC7A7, and cystinuria (animal disorders). <https://omia.org/results/?search_type=exhaustive&query=lysinuric ; https://omia.org/results/?search_type=exhaustive&query=SLC7A7 ; https://omia.org/results/?search_type=exhaustive&query=cystinuria> evidence: citations/omia-undated-search-lpi-animal-orthologs.md
- OMIA:001878-68728 OMIA (University of Sydney) n.d.. OMIA search results for lysinuric protein intolerance, SLC7A7, and cystinuria (animal disorders). <https://omia.org/results/?search_type=exhaustive&query=lysinuric ; https://omia.org/results/?search_type=exhaustive&query=SLC7A7 ; https://omia.org/results/?search_type=exhaustive&query=cystinuria> evidence: citations/omia-undated-search-lpi-animal-orthologs.md
- OMIA:002023-9685 OMIA (University of Sydney) n.d.. OMIA search results for lysinuric protein intolerance, SLC7A7, and cystinuria (animal disorders). <https://omia.org/results/?search_type=exhaustive&query=lysinuric ; https://omia.org/results/?search_type=exhaustive&query=SLC7A7 ; https://omia.org/results/?search_type=exhaustive&query=cystinuria> evidence: citations/omia-undated-search-lpi-animal-orthologs.md
- OMIM:222700 OMIM (Online Mendelian Inheritance in Man) undated (current entry). Entry - #222700 - LYSINURIC PROTEIN INTOLERANCE; LPI - OMIM. <https://www.omim.org/entry/222700> evidence: citations/omim-undated-lysinuric-protein-intolerance.md
- ORPHA:470 Orphanet undated (current entry). Orphanet: Lysinuric protein intolerance. <https://www.orpha.net/en/disease/detail/470> evidence: citations/orphanet-undated-lysinuric-protein-intolerance.md
- PMID:10080182 Torrents D et al. 1999. Identification of SLC7A7, encoding y+LAT-1, as the lysinuric protein intolerance gene. <https://pubmed.ncbi.nlm.nih.gov/10080182/> evidence: citations/torrents-1999-slc7a7-ylat1.md
- PMID:10080183 Borsani G et al. 1999. SLC7A7, encoding a putative permease-related protein, is mutated in patients with lysinuric protein intolerance. <https://pubmed.ncbi.nlm.nih.gov/10080183/> evidence: citations/borsani-1999-slc7a7-lpi-gene.md
- PMID:10361230 Lukkarinen et al. 1999. "B and T cell immunity in patients with lysinuric protein intolerance.". <https://pubmed.ncbi.nlm.nih.gov/10361230/> evidence: citations/lukkarinen-1999-b-t-cell-immunity-lpi.md
- PMID:10631139 Sperandeo MP et al. 2000. Structure of the SLC7A7 gene and mutational analysis of patients affected by lysinuric protein intolerance. <https://pubmed.ncbi.nlm.nih.gov/10631139/> evidence: citations/sperandeo-2000-slc7a7-structure-mutations.md
- PMID:10655553 Mykkänen et al. 2000. Functional analysis of novel mutations in y(+)LAT-1 amino acid transporter gene causing lysinuric protein intolerance (LPI). <https://pubmed.ncbi.nlm.nih.gov/10655553/> evidence: citations/mykkanen-2000-functional-analysis.md
- PMID:10831173 Lukkarinen et al. 2000. Effect of lysine infusion on urea cycle in lysinuric protein intolerance. <https://pubmed.ncbi.nlm.nih.gov/10831173/> evidence: citations/lukkarinen-2000-lysine-infusion-urea.md
- PMID:10980538 Koizumi A et al. (Mass Screening Group) 2000. A cluster of lysinuric protein intolerance (LPI) patients in a northern part of Iwate, Japan due to a founder effect. <https://pubmed.ncbi.nlm.nih.gov/10980538/> evidence: citations/koizumi-2000-lpi-iwate-founder-r410x.md
- PMID:11544277 Kamada et al. 2001. Vascular endothelial dysfunction resulting from L-arginine deficiency in a patient with lysinuric protein intolerance. <https://pubmed.ncbi.nlm.nih.gov/11544277/> evidence: citations/kamada-2001-vascular-endothelial-dysfunction-arginine.md
- PMID:1155480 Simell et al. 1975. Lysinuric protein intolerance. <https://pubmed.ncbi.nlm.nih.gov/1155480/> evidence: citations/simell-1975-lysinuric-protein-intolerance.md
- PMID:12450676 Kuhara et al. 2002. Diagnosis and monitoring of inborn errors of metabolism using urease-pretreatment of urine, isotope dilution, and gas chromatography-mass spectrometry. <https://pubmed.ncbi.nlm.nih.gov/12450676/> evidence: citations/kuhara-2002-urease-pretreatment-iem-diagnosis.md
- PMID:12713148 Inoue Y et al. (Mass Screening Group) 2003. A historical aspect of lysinuric protein intolerance in a northern part of Iwate, Japan. <https://pubmed.ncbi.nlm.nih.gov/12713148/> evidence: citations/inoue-2003-historical-aspect-lpi-iwate.md
- PMID:12870174 Lukkarinen et al. 2003. "Oral supplementation corrects plasma lysine concentrations in lysinuric protein intolerance.". <https://pubmed.ncbi.nlm.nih.gov/12870174/> evidence: citations/lukkarinen-2003-oral-lysine-plasma-lpi.md
- PMID:15280038 Rotoli et al. 2004. "INFgamma stimulates arginine transport through system y+L in human monocytes.". <https://pubmed.ncbi.nlm.nih.gov/15280038/> evidence: citations/rotoli-2004-ifngamma-arginine-monocytes.md
- PMID:15289783 Santamaria et al. 2004. Recurrent fatal pulmonary alveolar proteinosis after heart-lung transplantation in a child with lysinuric protein intolerance. <https://pubmed.ncbi.nlm.nih.gov/15289783/> evidence: citations/santamaria-2004-lpi-recurrent-pap-heart-lung-tx.md
- PMID:15776427 Sperandeo et al. 2005. Lysinuric protein intolerance: identification and functional analysis of mutations of the SLC7A7 gene. <https://pubmed.ncbi.nlm.nih.gov/15776427/> evidence: citations/sperandeo-2005-identification-functional.md
- PMID:16423630 Tanner et al. 2006. Hazards associated with pregnancies and deliveries in lysinuric protein intolerance. <https://pubmed.ncbi.nlm.nih.gov/16423630/> evidence: citations/tanner-2006-hazards-pregnancies-deliveries-lpi.md
- PMID:16868861 Gómez et al. 2006. Treatment of severe osteoporosis with alendronate in a patient with lysinuric protein intolerance. <https://pubmed.ncbi.nlm.nih.gov/16868861/> evidence: citations/gomez-2006-alendronate-osteoporosis.md
- PMID:17224331 Tanner et al. 2007. "Long-term oral lysine supplementation in lysinuric protein intolerance.". <https://pubmed.ncbi.nlm.nih.gov/17224331/> evidence: citations/tanner-2007-long-term-oral-lysine.md
- PMID:17363779 Rotoli et al. 2007. Alveolar macrophages from normal subjects lack the NOS-related system y+ for arginine transport. <https://pubmed.ncbi.nlm.nih.gov/17363779/> evidence: citations/rotoli-2007-alveolar-macrophages-system-y.md
- PMID:17376816 Sperandeo et al. 2007. Slc7a7 disruption causes fetal growth retardation by downregulating Igf1 in the mouse model of lysinuric protein intolerance. <https://pubmed.ncbi.nlm.nih.gov/17376816/> evidence: citations/sperandeo-2007-fetal-growth.md
- PMID:17517249 Tanner et al. 2007. Nephropathy advancing to end-stage renal disease: a novel complication of lysinuric protein intolerance. <https://pubmed.ncbi.nlm.nih.gov/17517249/> evidence: citations/tanner-2007-nephropathy-advancing-esrd-lpi.md
- PMID:17588131 Tanner LM et al. 2007. Nutrient intake in lysinuric protein intolerance. <https://pubmed.ncbi.nlm.nih.gov/17588131/> evidence: citations/tanner-2007-nutrient-intake-in-lysinuric.md
- PMID:17764084 Sperandeo et al. 2008. Lysinuric protein intolerance: update and extended mutation analysis of the SLC7A7 gene. <https://pubmed.ncbi.nlm.nih.gov/17764084/> evidence: citations/sperandeo-2008-lpi-slc7a7-mutation-update.md
- PMID:20301535 Adam MP et al. (GeneReviews) 1993 (updated; record dated 2018). Lysinuric Protein Intolerance. <https://pubmed.ncbi.nlm.nih.gov/20301535/ ; https://www.ncbi.nlm.nih.gov/books/NBK1361/> evidence: citations/adam-1993-gereviews-lysinuric-protein-intolerance.md
- PMID:21110863 Barilli et al. 2010. In Lysinuric Protein Intolerance system y+L activity is defective in monocytes and in GM-CSF-differentiated macrophages. <https://pmc.ncbi.nlm.nih.gov/articles/PMC2999609/> evidence: citations/barilli-2010-monocytes-system.md
- PMID:21308987 Sebastio et al. 2011. "Lysinuric protein intolerance: reviewing concepts on a multisystem disease.". <https://pubmed.ncbi.nlm.nih.gov/21308987/> evidence: citations/sebastio-2011-reviewing-concepts-multisystem.md
- PMID:21586674 Barilli et al. 2011. "Arginine transport in human monocytic leukemia THP-1 cells during macrophage differentiation.". <https://pubmed.ncbi.nlm.nih.gov/21586674/> evidence: citations/barilli-2011-arginine-transport-thp1-macrophage.md
- PMID:22221392 Tringham et al. 2012. Exploring the transcriptomic variation caused by the Finnish founder mutation of lysinuric protein intolerance (LPI). <https://pubmed.ncbi.nlm.nih.gov/22221392/> evidence: citations/tringham-2012-transcriptomic-variation.md
- PMID:22402328 Ogier de Baulny et al. 2012. "Lysinuric protein intolerance (LPI): a multi organ disease by far more complex than a classic urea cycle disorder.". <https://pubmed.ncbi.nlm.nih.gov/22402328/> evidence: citations/ogier-de-baulny-2012-multi-organ-disease.md
- PMID:24032281 Mikołajek-Bedner et al. 2013. Pregnancy delivery and puerperium in a patient with lysinuric protein intolerance--a case report. <https://pubmed.ncbi.nlm.nih.gov/24032281/> evidence: citations/mikolajek-bedner-2013-pregnancy-delivery-puerperium-lpi.md
- PMID:24142278 Unal et al. 2014. Pregnancy and lactation outcomes in a Turkish patient with lysinuric protein intolerance. <https://pubmed.ncbi.nlm.nih.gov/24142278/> evidence: citations/unal-2014-pregnancy-lactation-turkish-lpi.md
- PMID:25335805 Valimahamed-Mitha et al. 2015. Lung involvement in children with lysinuric protein intolerance. <https://pubmed.ncbi.nlm.nih.gov/25335805/> evidence: citations/valimahamed-mitha-2015-lung-involvement-children.md
- PMID:25344299 Zeltner et al. 2014. Quality of life, psychological adjustment, and adaptive functioning of patients with intoxication-type inborn errors of metabolism - a systematic review. <https://pubmed.ncbi.nlm.nih.gov/25344299/> evidence: citations/zeltner-2014-qol-intoxication-iem-systematic-review.md
- PMID:26122628 Kärki et al. 2016. Urine Beta2-Microglobulin Is an Early Marker of Renal Involvement in LPI. <https://pubmed.ncbi.nlm.nih.gov/26122628/> evidence: citations/karki-2016-urine-beta2-microglobulin-renal.md
- PMID:26210182 Kurko et al. 2015. Dysfunction in macrophage toll-like receptor signaling caused by an inborn error of cationic amino acid transport. <https://pubmed.ncbi.nlm.nih.gov/26210182/> evidence: citations/kurko-2015-macrophage-tlr-signaling.md
- PMID:26608393 Nicolas et al. 2016. Renal Involvement in a French Paediatric Cohort of Patients with Lysinuric Protein Intolerance. <https://pubmed.ncbi.nlm.nih.gov/26608393/> evidence: citations/nicolas-2016-lpi-renal-french-cohort.md
- PMID:26865117 Noguchi et al. 2016. "Clinical and genetic features of lysinuric protein intolerance in Japan.". <https://pubmed.ncbi.nlm.nih.gov/26865117/> evidence: citations/noguchi-2016-clinical-genetic-features-japan.md
- PMID:28057010 Mauhin et al. 2017. "Update on Lysinuric Protein Intolerance, a Multi-faceted Disease Retrospective cohort analysis from birth to adulthood". <https://pmc.ncbi.nlm.nih.gov/articles/PMC5217205/> evidence: citations/mauhin-2017-update-lpi-multifaceted-french.md
- PMID:28087478 Estève et al. 2017. Renal involvement in lysinuric protein intolerance: contribution of pathology to assessment of heterogeneity of renal lesions. <https://pubmed.ncbi.nlm.nih.gov/28087478/> evidence: citations/esteve-2017-lpi-renal-pathology.md
- PMID:28649527 Carpentieri et al. 2015. Lysinuric protein intolerance in a family of Mexican ancestry with a novel SLC7A7 gene deletion. Case report and review of the literature. <https://pubmed.ncbi.nlm.nih.gov/28649527/> evidence: citations/carpentieri-2015-lpi-mexican-deletion.md
- PMID:30070418 Pitkänen et al. 2018. Abnormal coagulation and enhanced fibrinolysis due to lysinuric protein intolerance associates with bleeds and renal impairment. <https://pubmed.ncbi.nlm.nih.gov/30070418/> evidence: citations/pitkanen-2018-lpi-coagulation-fibrinolysis.md
- PMID:31213652 Noguchi et al. 2019. Overview of symptoms and treatment for lysinuric protein intolerance. <https://pubmed.ncbi.nlm.nih.gov/31213652/> evidence: citations/noguchi-2019-overview-symptoms-treatment.md
- PMID:31653080 Bodoy et al. 2019. Inducible Slc7a7 Knockout Mouse Model Recapitulates Lysinuric Protein Intolerance Disease. <https://pmc.ncbi.nlm.nih.gov/articles/PMC6862226/> evidence: citations/bodoy-2019-inducible-slc7a7.md
- PMID:31705628 Rotoli et al. 2020. y+LAT1 and y+LAT2 contribution to arginine uptake in different human cell models: Implications in the pathophysiology of Lysinuric Protein Intolerance. <https://pubmed.ncbi.nlm.nih.gov/31705628/> evidence: citations/rotoli-2020-ylat1-ylat2-arginine-uptake.md
- PMID:32504080 Stroup et al. 2020. A global Slc7a7 knockout mouse model demonstrates characteristic phenotypes of human lysinuric protein intolerance. <https://pmc.ncbi.nlm.nih.gov/articles/PMC7399531/> evidence: citations/stroup-2020-global-slc7a7.md
- PMID:32973110 Demy et al. 2020. The cationic amino acid exporter Slc7a7 is induced and vital in zebrafish tissue macrophages with sustained efferocytic activity. <https://pubmed.ncbi.nlm.nih.gov/32973110/> evidence: citations/demy-2020-zebrafish-slc7a7.md
- PMID:33134088 Alqarajeh et al. 2019. "Lysinuric protein intolerance: Pearls to detect this otherwise easily missed diagnosis". <https://pmc.ncbi.nlm.nih.gov/articles/PMC7590902/> evidence: citations/alqarajeh-2020-pearls-detect-lpi.md
- PMID:34095032 Contreras et al. 2021. Immune Dysregulation Mimicking Systemic Lupus Erythematosus in a Patient With Lysinuric Protein Intolerance: Case Report and Review of the Literature. <https://pubmed.ncbi.nlm.nih.gov/34095032/> evidence: citations/contreras-2021-lpi-sle-mimicking-review.md
- PMID:36052112 Hashmi et al. 2022. "Children with lysinuric protein intolerance: Experience from a lower middle income country". <https://pmc.ncbi.nlm.nih.gov/articles/PMC9331405/> evidence: citations/hashmi-2022-children-lpi-lower-middle.md
- PMID:36223829 IJzermans et al. 2023. Improving a Rare Metabolic Disorder Through Kidney Transplantation: A Case Report of a Patient With Lysinuric Protein Intolerance. <https://pubmed.ncbi.nlm.nih.gov/36223829/> evidence: citations/ijzermans-2023-kidney-transplantation-lpi.md
- PMID:37486182 Stroup et al. 2023. Delayed skeletal development and IGF-1 deficiency in a mouse model of lysinuric protein intolerance. <https://pmc.ncbi.nlm.nih.gov/articles/PMC10445726/> evidence: citations/stroup-2023-delayed-skeletal.md
- PMID:37690181 Murali et al. 2023. Health-related quality of life in a systematically assessed cohort of children and adults with urea cycle disorders. <https://pubmed.ncbi.nlm.nih.gov/37690181/> evidence: citations/murali-2023-hrqol-urea-cycle-disorders-children-adults.md
- PMID:37835050 Pané et al. 2023. Lysinuric Protein Intolerance and Its Nutritional and Multisystemic Challenges in Pregnancy: A Case Report and Literature Review. <https://pubmed.ncbi.nlm.nih.gov/37835050/> evidence: citations/pane-2023-lpi-pregnancy-case-review.md
- PMID:37927490 Hanafusa et al. 2023. Lysinuric protein intolerance exhibiting renal tubular acidosis/Fanconi syndrome in a Japanese woman. <https://pubmed.ncbi.nlm.nih.gov/37927490/> evidence: citations/hanafusa-2023-lpi-rta-fanconi-japanese.md
- PMID:38053936 Kalay et al. 2023. Lysinuric protein intolerance caused by a homozygous SLC7A7 deletion and presented with hyperferritinemia and osteoporosis in two siblings. <https://pubmed.ncbi.nlm.nih.gov/38053936/> evidence: citations/kalay-2023-lpi-slc7a7-deletion-hyperferritinemia.md
- PMID:38444501 Wang et al. 2024. A novel variant in a Chinese boy with lysinuric protein intolerance: A case report and literature review. <https://pubmed.ncbi.nlm.nih.gov/38444501/> evidence: citations/wang-2024-novel-variant-chinese-boy.md
- PMID:38703326 Chakraborty et al. 2025. The Great Masquerade: Varying Manifestations of Lysinuric Protein Intolerance. <https://pubmed.ncbi.nlm.nih.gov/38703326/> evidence: citations/chakraborty-2025-great-masquerade-lpi-varying-manifestations.md
- PMID:38801286 Jbebli et al. 2023. Mutation delTTCT 1471 de l’intolérance aux protéines dibasiques: Caractéristiques cliniques d’une série pédiatrique tunisienne. <https://pmc.ncbi.nlm.nih.gov/articles/PMC11358835/> evidence: citations/jbebli-2024-tunisian-paediatric-series.md
- PMID:38831374 Vojcek et al. 2024. Whole lung lavage and GM-CSF use for pulmonary alveolar proteinosis in an infant with lysinuric protein intolerance: a case report. <https://pubmed.ncbi.nlm.nih.gov/38831374/> evidence: citations/vojcek-2024-lpi-whole-lung-lavage-gmcsf.md
- PMID:38910857 Pang et al. 2024. Lysinuric protein intolerance with novel mutations in solute carrier family 7A member 7 in a Chinese family. <https://pubmed.ncbi.nlm.nih.gov/38910857/> evidence: citations/pang-2024-novel-slc7a7-chinese-family.md
- PMID:39293417 Rigoldi et al. 2025. Lysinuric Protein Intolerance: Not Only a Disorder for Pediatric Nephrologists - Case Report. <https://pubmed.ncbi.nlm.nih.gov/39293417/> evidence: citations/rigoldi-2025-lpi-not-only-pediatric-nephrologists.md
- PMID:39802587 Rautanen et al. 2025. Outcomes of kidney transplantation in patients with lysinuric protein intolerance. <https://pubmed.ncbi.nlm.nih.gov/39802587/> evidence: citations/rautanen-2025-lpi-kidney-transplantation.md
- PMID:39881295 Giroud-Gerbetant et al. 2025. "Defective Slc7a7 transport reduces erythropoietin compromising erythropoiesis.". <https://pmc.ncbi.nlm.nih.gov/articles/PMC11776305/> evidence: citations/giroud-2025-defective-slc7a7-erythropoietin.md
- PMID:39894503 Ono et al. 2025. Interstitial Lung Disease in Lysinuric Protein Intolerance Diagnosed by a Transbronchial Lung Cryobiopsy. <https://pubmed.ncbi.nlm.nih.gov/39894503/> evidence: citations/ono-2025-ild-cryobiopsy-lpi.md
- PMID:40106545 Dai et al. 2025. Structural basis for the substrate recognition and transport mechanism of the human y+LAT1-4F2hc transporter complex. <https://pubmed.ncbi.nlm.nih.gov/40106545/> evidence: citations/dai-2025-structural-basis-ylat1-4f2hc.md
- PMID:40834544 Maquet et al. 2025. Clinical, biochemical, and molecular findings in adults with hyperammonemia: A French bi-centric retrospective study. <https://pubmed.ncbi.nlm.nih.gov/40834544/> evidence: citations/maquet-2025-hyperammonemia-adults-french.md
- PMID:41337869 Zubarovskaya et al. 2026. Lysinuric protein intolerance: Allogeneic peripheral blood stem cell transplantation for an inborn error of metabolism and immunity. <https://pubmed.ncbi.nlm.nih.gov/41337869/> evidence: citations/zubarovskaya-2026-lpi-allo-pbsct-hlh.md
- PMID:42404602 McCarron et al. 2026. Pregnancy in Lysinuric Protein Intolerance Complicated by Immune Dysregulation and Severe Thrombocytopenia. <https://pubmed.ncbi.nlm.nih.gov/42404602/> evidence: citations/mccarron-2026-pregnancy-lpi-immune.md
- PMID:42778902 Tan et al. 2026. From metabolic disorder to autoimmunity: lupus-like immune dysregulation in children with SLC7A7-associated lysinuric protein intolerance. <https://pubmed.ncbi.nlm.nih.gov/42778902/> evidence: citations/tan-2026-lpi-lupus-like-dysregulation-children.md
- PMID:43104293 Wahrmann et al. 2027. Increased Mortality in Lysinuric Protein Intolerance: A Nationwide Matched Cohort Register Study. <https://pubmed.ncbi.nlm.nih.gov/43104293/> evidence: citations/wahrmann-2027-increased-mortality-register.md
- PMID:5146580 Norio et al. 1971. Lysinuric protein intolerance, an autosomal recessive disease. A genetic study of 10 Finnish families. <https://pubmed.ncbi.nlm.nih.gov/5146580/> evidence: citations/norio-1971-lpi-autosomal-recessive-finnish.md
- PMID:8163273 Parto et al. 1994. "Pulmonary alveolar proteinosis and glomerulonephritis in lysinuric protein intolerance: case reports and autopsy findings of four pediatric patients.". <https://pubmed.ncbi.nlm.nih.gov/8163273/> evidence: citations/parto-1994-pap-glomerulonephritis-lpi.md
- PMID:9887380 Lauteala T et al. 1998. Genetic homogeneity of lysinuric protein intolerance. <https://pubmed.ncbi.nlm.nih.gov/9887380/> evidence: citations/lauteala-1998-genetic-homogeneity-lpi.md
- PMID:9931537 Duval et al. 1999. "Intermittent hemophagocytic lymphohistiocytosis is a regular feature of lysinuric protein intolerance.". <https://pubmed.ncbi.nlm.nih.gov/9931537/> evidence: citations/duval-1999-intermittent-hlh-lpi.md
- gnomAD:14-22775938-T-A gnomAD (Broad Institute) n.d.. gnomAD v4 SLC7A7 gene constraint, ClinVar-linked variants, and population allele counts for c.895-2A>T (rs146582474). <https://gnomad.broadinstitute.org/api (GraphQL query, dataset gnomad_r4)> evidence: citations/gnomad-undated-slc7a7-constraint-c895-2at.md


## Artifacts

- [PLAN.md](Lysinuric_Protein_Intolerance-deep-research-claude_managed_artifacts/PLAN.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 83 |
| Resolved | 83 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 110 |
| Quoted claims found in source | 107 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 83 |
| On topic | 64 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:39881295` *(abstract only)*: "overactive immune responses and hyperreactivity"
  - Text part not found as substring: 'overactive immune responses and hyperreactivity' (note: only abstract available for PMID:39881295, full text may contain this excerpt)
- `PMID:38910857` *(abstract only)*: "Currently, there is no specific medication for LPI, and treatment primarily involves dietary therapy and managing symptomatic complications."
  - closest text in source: "Initiating appropriate protein-restricted diet therapy as soon as possible could help prevent the progression of LPI."
- `PMID:37486182` *(abstract only)*: "only two surviving homozygous knockout mice for postnatal studies owing to early lethality"
  - closest text in source: "Because poor survival prevents evaluation of mature knockout mice, we generated a conditional Slc7a7 deletion in mature osteoblasts or mesenchymal cells of the osteo-chondroprogenitor lineage, but no differences in bone architecture were observed"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 101 |
| Resolved | 87 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 13 |
| Terms whose name was checked | 4 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0009109` (7 mentions) - the report calls it "MONDO"; MONDO calls it **lysinuric protein intolerance**
- `MESH:C562687` (3 mentions) - the report calls it "LPI"; MESH calls it **bevonium**
- `HP:0011968` (1 mention) - the report calls it "protein-specific term: ID to be confirmed"; HP calls it **Feeding difficulties**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0015809` (GO_0015809) (1 mention) - replaced by `GO:1903826`

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `ORPHA:470` - called "Orphanet", "Due to HLH, intravenous lipids should be avoided", "Unknown"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `NCBIGene`, `MIM`, `NC_000014.9`, `OMIA`.
