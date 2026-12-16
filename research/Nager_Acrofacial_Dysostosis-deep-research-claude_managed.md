---
provider: claude_managed
model: claude-opus-5-5
cached: false
start_time: '2026-12-03T14:19:13.788759'
end_time: '2026-12-03T14:41:33.499442'
duration_seconds: 1339.71
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Nager Acrofacial Dysostosis
  mondo_id: MONDO:0007943
  category: Congenital
  causal_genes: SF3B4
  omim_id: OMIM:154400
  synonyms: NAFD; Nager Syndrome; Nager acrofacial dysostosis syndrome; acrofacial
    dysostosis 1, Nager type; mandibulofacial dysostosis with preaxial limb anomalies;
    preaxial acrodysostosis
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
  session_id: sesn_01M6ZtWyoFfSU1SeY85ceMym
  agent_id: agent_014QKnt2c3fVQLMzhikgFBPw
  agent_version: 1
  environment_id: env_01TXnfP2yEnQ4mfZYM9Jft1X
  retriever_model: claude-haiku-5-5
  writer_model: claude-sonnet-5-5
  stop_reason: end_turn
  outcome_result: satisfied
  workflow_runs: 4
  tool_calls: 56
  outcome_iterations: 2
  grader_explanation: "An independent grader found all criteria met:\n\n- Research\
    \ report on Nager acrofacial dysostosis (SF3B4) meets the research-report rubric\
    \ (evidence, traceability, alignment, relevance, structure, coverage) (met): Checked:\
    \ /mnt/session/outputs has REPORT.md (~121 KB), PLAN.md and citations/ with 73\
    \ evidence files plus 73 findings cards. Evidence: the files hold verbatim PubMed\
    \ abstracts and raw database/API text (Orphadata JSON, ClinVar esummary, gnomAD),\
    \ some with PMC full-text excerpts. Frontmatter identifiers match source_url (for\
    \ example Bernier PMID:22541558 at pubmed/22541558/). A few bodies are short because\
    \ only the abstract exists (Drozniewska, Hayata), but they are still source text.\
    \ Traceability: a script found all 62 PMID/DOI identifiers cited in the report\
    \ in evidence-file identifiers, with none missing. All 155 quotations written\
    \ as \"...\" (ID) appear word for word in the cited evidence file. Alignment:\
    \ spot checks matched the sources. Wenger 91%/72.7%/27.3%, Apgar 2/6 and 43-day\
    \ stay; Ulhaq 76%, 64% frameshift, c.1A>G/c.1060dupC and exons 2/3 cardiac; Herrmann\
    \ 9/10 and 4/10; Heller 25 mm and 10% vs 62% relapse; Stelnicki 24.5 mm and 3.7\xB0\
    \ change; Davies 3y8m BAHA; Chummun counts. The report flags conflicting sources\
    \ explicitly: prevalence (unknown vs Finland 1\u20139/1,000,000 vs 3/1,000,000),\
    \ the SF3B4-positive fraction (57\u201376% vs about one third negative), recessive\
    \ vs dominant inheritance, genotype\u2013phenotype (Petit vs Ulhaq), Rodriguez\
    \ recessive\u2192dominant, and heterozygous Xenopus being largely normal. Relevance:\
    \ most claims rest on primary literature and authoritative databases, and no section\
    \ depends on one source. Structure: the report follows the template's 15 sections,\
    \ as the question requires. It names SF3B4 in the first paragraph, has an introduction\
    \ with the main findings and an interpretation statement, and gives section 6\
    \ as a numbered causal chain marked demonstrated/inferred, with branches. It includes\
    \ HPO/GO/CL/UBERON/NCIT suggestions, an Open Questions and Gaps section, and a\
    \ References section with one line per source giving identifier, citation and\
    \ evidence file. Coverage: I sampled findings cards (Petit, Halal, Chummun, Yamada,\
    \ Devotta, Hoshino, Kumar 2024, Herrmann, Park, Heller, Orphanet). Their key findings\
    \ appear in the report, including Kumar's non-NCC modifier effect, the Pladienolide-B\
    \ normal-jaw result and the Petit contrary finding. Every PLAN sub-question is\
    \ answered, or marked unavailable with a reason (OMIA, QoL, pharmacotherapy).\
    \ Minor flaws that did not lower the score: (1) Section 7.1 says no card describes\
    \ eyelid findings beyond fissure slant, which contradicts Section 3 (Orphanet\
    \ lower-eyelid coloboma and sparse lashes, and the review's absent lashes). (2)\
    \ Orphanet rates 'Hearing impairment' and 'Delayed speech' as Very frequent (99-80%),\
    \ while the report's own table gives 45% and 'one case'; this conflict is not\
    \ called out. (3) The sex-ratio statement ('slightly higher in females', review)\
    \ leaves out Chummun's 6M:3F series. (4) Biskup 2018 is described as 'Nager not\
    \ separated', but its abstract covers only Treacher Collins patients."
  input_tokens: 770
  output_tokens: 454339
  cache_read_input_tokens: 18086985
  web_search_requests: 7
  web_fetch_requests: 0
  list_cost_usd: 7.12
  active_seconds: 3086.0320000000006
  evidence_check:
    evidence_files: 73
    cited_identifiers: 64
    cited_without_evidence: []
    quotes_checked: 155
    quotes_anchored: 155
    unanchored_quotes: []
  repair_rounds: 2
  repair_history:
  - evidence_files: 10
    cited_identifiers: 64
    cited_without_evidence:
    - DOI:10.1177/10556656261485119
    - PMC:PMC5752814
    - PMID:11994578
    - PMID:16005346
    - PMID:16772947
    - PMID:17513295
    - PMID:18947886
    - PMID:21145116
    - PMID:22018095
    - PMID:22541558
    - PMID:2278026
    - PMID:23565775
    - PMID:23568615
    - PMID:24003905
    - PMID:24123981
    - PMID:25397380
    - PMID:25865758
    - PMID:26228803
    - PMID:26527228
    - PMID:26874011
    - PMID:27171953
    - PMID:27622494
    - PMID:27720643
    - PMID:27862552
    - PMID:28688869
    - PMID:28833556
    - PMID:29308367
    - PMID:29381611
    - PMID:29916980
    - PMID:31900962
    - PMID:32315467
    - PMID:32494006
    - PMID:33559401
    - PMID:33864777
    - PMID:3472688
    - PMID:35028595
    - PMID:35331022
    - PMID:35893124
    - PMID:37167859
    - PMID:37263342
    - PMID:38254920
    - PMID:38311285
    - PMID:38352410
    - PMID:38508476
    - PMID:39288852
    - PMID:39292749
    - PMID:39494782
    - PMID:40047147
    - PMID:40126363
    - PMID:40280475
    - PMID:40820387
    - PMID:41667381
    - PMID:42709501
    - PMID:6881198
    - PMID:7958871
    quotes_checked: 155
    quotes_anchored: 31
  - evidence_files: 73
    cited_identifiers: 64
    cited_without_evidence:
    - PMID:42709501
    quotes_checked: 155
    quotes_anchored: 155
citation_count: 73
reference_validation:
  total_references: 67
  verified: 67
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 155
  quotes_valid: 146
  quotes_unsupported: 9
  unsupported_quote_references:
  - PMID:33864777
  - PMID:38254920
  relevance_assessed: 67
  on_topic: 42
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 93
  verified: 77
  not_found: 0
  obsolete: 0
  unverifiable: 16
  confabulation_rate: 0.0
  labels_checked: 46
  labels_matching: 30
  labels_mismatched: 6
  mislabelled_terms:
  - term_id: MONDO:0007943
    reported_labels:
    - Nager acrofacial dysostosis
    - Disease (MONDO)
    - ontology record
    - acrofacial dysostosis 1, Nager type
    - 'Full alternative names: "acrofacial dysostosis 1, Nager type'
    - split hand deformity-mandibulofacial dysostosis
    ontology_label: Nager acrofacial dysostosis
  - term_id: HP:0000625
    reported_labels:
    - suggested only; no confident term for absent lashes
    ontology_label: Eyelid coloboma
  - term_id: HP:0000377
    reported_labels:
    - suggested
    ontology_label: Abnormal pinna morphology
  - term_id: HP:0000365
    reported_labels:
    - 'Hearing loss, any type (symptom/laboratory: audiometry)'
    - Hearing impairment
    ontology_label: Hearing impairment
  - term_id: HP:0009942
    reported_labels:
    - suggested
    ontology_label: Duplication of thumb phalanx
  - term_id: HP:0001841
    reported_labels:
    - suggested
    ontology_label: Preaxial foot polydactyly
  labels_variant: 10
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - GARD
  - NCBIGene
  - UniProt
  - MIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  claude_managed: 1
artifacts:
- filename: PLAN.md
  path: Nager_Acrofacial_Dysostosis-deep-research-claude_managed_artifacts/PLAN.md
  media_type: text/plain
  source: claude_managed
  data_storage_id: file_015Hz9MrWf4JjsPRiie9fwtb
  description: null
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Nager Acrofacial Dysostosis
- **MONDO ID:** MONDO:0007943 (if available)
- **Causal gene(s):** SF3B4
- **OMIM:** OMIM:154400
- **Synonyms:** NAFD; Nager Syndrome; Nager acrofacial dysostosis syndrome; acrofacial dysostosis 1, Nager type; mandibulofacial dysostosis with preaxial limb anomalies; preaxial acrodysostosis
- **Category:** Congenital

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Nager Acrofacial Dysostosis** covering all of the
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

# Nager Acrofacial Dysostosis (MONDO:0007943; OMIM:154400) — Disease Characteristics Review

**Causal gene: _SF3B4_** (splicing factor 3b subunit 4, SAP49; HGNC:10771; OMIM gene 605593; NCBI Gene 10262; UniProt Q15427; chromosome 1q21.2).

## Introduction and scope

Nager acrofacial dysostosis (NAFD; Nager syndrome; acrofacial dysostosis 1, Nager type) is a congenital preaxial acrofacial dysostosis. It combines mandibulofacial dysostosis (malar/zygomatic hypoplasia, micrognathia, downslanting palpebral fissures, cleft palate, external and middle ear malformations with mostly conductive hearing loss) with preaxial (radial-ray/thumb) upper-limb defects. The causal gene is **SF3B4**. Heterozygous variants, mostly truncating and acting through haploinsufficiency, explain about 57% (20/35 families, PMID:22541558) to 76% (84 pooled patients, PMID:35331022) of cases. SF3B4 encodes a core protein of the SF3b subcomplex of the U2 snRNP spliceosome, so Nager syndrome belongs to the craniofacial "spliceosomopathies".

**Interpretation of the request.** We researched the entity identified by MONDO:0007943 / OMIM:154400 with *SF3B4* as its causal gene, as the template specifies. Rodriguez acrofacial dysostosis is an allelic *SF3B4* disorder and is treated here as the severe end of the same spectrum. Miller postaxial acrofacial dysostosis (*DHODH*), Treacher Collins syndrome (*TCOF1/POLR1C/POLR1D*) and other spliceosomopathies (*EFTUD2*, *SNRPB*, *TXNL4A*) appear only as differential diagnoses or mechanistic comparators. The sections follow the template's 15 headings. Where the literature gives no data for a template item (environmental risk factors, pharmacotherapy, natural disease in animals, quality-of-life instruments), the report says so rather than leaving it out.

**What the review found, in brief.**
- *Identity and epidemiology.* Nager syndrome is catalogued as ORPHA:245, ICD-10 Q75.4, ICD-11 LD25.2 and MeSH C538184. It is ultra-rare, with roughly 75–100 published cases. Prevalence estimates disagree: "unknown" (MedlinePlus); 1–9/1,000,000 births in Finland (Orphanet); 3/1,000,000 live births (one review).
- *Genetics.* Inheritance is autosomal dominant, and most variants are de novo. The variant spectrum is dominated by frameshift and nonsense alleles. Start-loss, a hypomorphic synonymous splice variant and whole-gene 1q21.2 deletions also occur. *SF3B4* is highly intolerant of loss of function (gnomAD pLI ≈ 1; 3 observed vs 34 expected pLoF). Genotype–phenotype correlation is weak. About a quarter to a third of patients carry no *SF3B4* variant, which points to genetic heterogeneity: one consanguineous family suggests a recessive form, and *PTBP3* is a candidate gene with Xenopus support only.
- *Mechanism.* Evidence from model organisms and cells (Xenopus, mouse, zebrafish, human ESC-derived neural crest) shows a causal chain. Reduced SF3B4 dosage leads to widespread exon skipping and intron retention. This in turn reduces specification and survival of cranial neural crest cells and causes hypoplasia of craniofacial cartilage. Further branches include Hox/axial patterning, FGF8, mitochondrial/oxidative stress and an otic-placode branch. The p53 step is still hypothetical.
- *Clinical course and care.* The malformations are congenital and structurally stable. The neonatal airway is the main threat to life: in one US neonatal cohort of 11 infants, 91% were intubated at birth, 72.7% needed tracheostomy and in-hospital mortality was 27.3%. Hearing loss affects about 45% of reported patients. Cognition is generally normal. Treatment is entirely surgical, rehabilitative and supportive (airway surgery and distraction osteogenesis, palate repair, hearing amplification including BAHA, thumb reconstruction, speech therapy). No drug, gene or cell therapy and no Nager-specific clinical trials were identified.

**Evidence base and conventions.** The retrieved sources are mainly aggregated, disease-level material: database records (Orphanet, MONDO, HGNC, UniProt, ClinVar, gnomAD, NCBI Gene, MedlinePlus), reviews, small case series and single case reports, plus model-organism and in-vitro studies. Most evidence files hold PubMed abstracts rather than full texts. Citations use the identifier given in each evidence file (PMID preferred). Quotations are verbatim from the evidence files in `citations/`. HPO, GO, CL, UBERON, CHEBI and NCIT identifiers are *suggested* annotations from the section writers and should be checked against the current ontology releases before they go into a knowledge base.

## 1. Disease Information

### Overview
Nager acrofacial dysostosis (NAFD; Nager syndrome) is a rare congenital malformation syndrome. Orphanet defines it as "A congenital malformation syndrome characterized by mandibulofacial dystosis (malar hypoplasia, micrognathia, external ear malformations) and variable preaxial limb defects." (ORPHA:245) MONDO uses the same definition under the label "Nager acrofacial dysostosis" (MONDO:0007943). The causal gene is SF3B4. Exome sequencing and a Sanger validation cohort showed that "mutations in SF3B4, a component of the U2 pre-mRNA spliceosomal complex, cause Nager syndrome" (PMID:22541558). That cohort found SF3B4 mutations in 20 of 35 (57%) families, and the authors concluded that most cases result from haploinsufficiency (PMID:22541558). The cause of the remaining cases is unknown. Rodriguez acrofacial dysostosis is treated in this report as the severe end of the SF3B4 spectrum. One case report concluded that "at least some cases of Rodriguez syndrome are either allelic to or represent unusually severe manifestations of Nager syndrome" (PMID:24715698).

### Identifiers
| Entity | Identifier | Source / evidence type |
|---|---|---|
| Disease (MONDO) | MONDO:0007943 | ontology record (MONDO:0007943) |
| OMIM | 154400 (acrofacial dysostosis 1, Nager type; AFD1) | database (OMIM:154400) |
| Orphanet | ORPHA:245 (typology: malformation syndrome) | database (ORPHA:245) |
| ICD-10 | Q75.4 (Orphanet-assigned; ORPHA:245 is narrower than this code) | database (ORPHA:245) |
| ICD-11 | LD25.2 (index term; ORPHA:245 is narrower) | database (ORPHA:245) |
| MeSH | C538184 (exact mapping) | database (ORPHA:245) |
| Other cross-references | UMLS C0265245; DOID:5768; GARD:0000498 | database (ORPHA:245; MONDO:0007943) |
| Gene | SF3B4, splicing factor 3b subunit 4; HGNC:10771; cytogenetic location 1q21.2 | database (HGNC:10771) |
| Gene OMIM / NCBI Gene | OMIM:605593; NCBIGene:10262 | database (HGNC:10771) |
| Protein | UniProt:Q15427 (reviewed, 424 aa; two RRM domains at 13-91 and 100-179) | database (UniProt:Q15427) |

UniProt annotates AFD1 (MIM:154400) as the disease linked to SF3B4 (UniProt:Q15427). SF3B4 is a component of the 17S U2 snRNP spliceosome complex, in the SF3B subcomplex (UniProt:Q15427).

### Synonyms and alternative names
Synonyms are listed below.
- Orphanet preferred term: "Nager syndrome" (ORPHA:245).
- Abbreviations: NAFD and AFD1 (ORPHA:245; MONDO:0007943).
- Full alternative names: "acrofacial dysostosis 1, Nager type" (MONDO:0007943); "Nager acrofacial dysostosis" (ORPHA:245).
- Descriptive synonyms: "Preaxial acrodysostosis" and "Mandibulofacial dysostosis with preaxial limb anomalies" (ORPHA:245).
- A less obvious alias in MONDO: "split hand deformity-mandibulofacial dysostosis" (MONDO:0007943).
- Gene and protein alias: SAP49, the protein name used for SF3B4 (HGNC:10771; PMID:23568615).

### Classification among facial dysostoses
Human facial dysostoses are divided into mandibulofacial dysostoses (MFDs) and acrofacial dysostoses (AFDs) (PMID:23565775). Both groups share craniofacial features: downslanting palpebral fissures, zygomatic hypoplasia, micrognathia, and microtia that is often accompanied by hearing loss (PMID:23565775). AFDs add limb anomalies. "Of the pre-axial types, Nager syndrome and of the post-axial types, Miller syndrome are the best-known disorders of their AFD subgroups." (PMID:23565775) Nager syndrome is therefore the prototypical preaxial AFD. Its limb phenotype is mainly radial and thumb hypoplasia or aplasia, whereas Miller syndrome (a comparator only) is postaxial (PMID:23568615; PMID:23913624). One case report calls Nager "the most common form of acrofacial dysostosis" (PMID:23913624). Its facial phenotype resembles Treacher Collins syndrome (a comparator), and this similarity leads to misdiagnosis (PMID:38254920).

### Source basis
The information in this section comes from aggregated, disease-level resources and not from individual patient records. These are the Orphanet, MONDO, HGNC and UniProt database records and a review (PMID:23565775). The clinical and genetic statements in the wider report come mostly from case reports, small series and reviews, such as 84 patients pooled from 24 articles (PMID:35331022). No individual-patient dataset is on the cards.
## 2. Etiology

### Primary cause: SF3B4 haploinsufficiency
Exome sequencing first showed that "mutations in SF3B4, a component of the U2 pre-mRNA spliceosomal complex, cause Nager syndrome" (PMID:22541558). The authors concluded that "most cases of Nager syndrome are caused by haploinsufficiency of SF3B4" (PMID:22541558). (human genetic cohort). SF3B4 mutations that cause Nager syndrome "prevent the production of functional SAP49 protein" (MedlinePlus:nager-syndrome), and inheritance in SF3B4-positive families is autosomal dominant (MedlinePlus:nager-syndrome).

### Fraction of patients explained
The proportion explained by SF3B4 varies with how patients were selected, and no source gives a definitive figure:

| Source | Design | SF3B4-positive |
|---|---|---|
| Bernier 2012 (PMID:22541558) | validation cohort, Sanger | 20 of 35 families (57%), 18 different mutations, nearly all frameshifts |
| Czeschik 2013 (PMID:23568615) | 12 clinically diagnosed patients | 7 of 12 patients |
| Petit 2014 (PMID:24003905) | 14 families (18 patients) | nine loss-of-function mutations found; the abstract does not give the number of positive families |
| Ulhaq 2023 (PMID:35331022) | pooled review, 84 patients from 24 articles (9 with Rodriguez syndrome) | 76% |
| Marszalek-Kruk 2023 (PMID:38254920) | review | "Approximately one third of studied Nager syndrome patients do not have pathogenic variants in the SF3B4 gene" |

Other reviews and databases give "approximately 2/3" (PMID:26679067), "approximately 60%" (PMID:40820387) and "More than half" (MedlinePlus:nager-syndrome).

### Genetic heterogeneity and candidate loci
Mutation-negative patients are real and clinically similar. Petit 2014 found that "Most mutation-negative patients were phenotypically indistinguishable from patients with mutations, suggesting genetic heterogeneity" (PMID:24003905). In Czeschik 2013, EFTUD2 was analysed in three of four SF3B4-negative families and "no pathogenic variants were identified" (PMID:23568615). Whole-gene SF3B4 deletions "have also been suggested to be the cause of Nager syndrome in SF3B4 point mutation negative patients" (PMID:26679067); these are covered in Section 4.

Recessive inheritance is weakly supported. One infant of consanguineous parents had no SF3B4 coding-exon mutation, and the authors argued this "provides evidence in support of a recessive form of Nager syndrome" (PMID:23913624). This is one case; a review says only there is "evidence of autosomal dominant and autosomal recessive inheritance" (PMID:38254920). No recessive gene is identified.

PTBP3 is a candidate gene supported only by animal data. A 9q32 region containing 35 genes "has also been linked to Nager syndrome and may account for some affected individuals" (PMID:40820387). In Xenopus (model organism), "Ptbp3-depleted embryos have severely hypoplastic craniofacial cartilages, phenocopying the defects observed in Sf3b4 morphant tadpoles" (PMID:40820387). ptbp3 expression was increased in X. tropicalis sf3b4 null embryos (PMID:40820387). The authors only "propose that dysregulation of PTBP3 expression may cause Nager syndrome in a subset of patients" (PMID:40820387). The cards report no human PTBP3 variants, so PTBP3 is unconfirmed as a disease gene.

### Mechanism summary
SF3B4 is part of the SF3B subcomplex of the 17S U2 snRNP (database; UniProt:Q15427). Reduced SF3B4 dosage leads to mis-splicing. In Rodriguez syndrome patient material, the mutations "led to reduced SF3B4 synthesis and defects in mRNA splicing, primarily exon skipping" (PMID:27622494). A review of cellular and animal models reports that loss of SF3B4 causes widespread splicing abnormalities, with cellular defects "further exacerbated by oxidative stress and activation of the p53 pathway" (PMID:41667381). gnomAD shows strong loss-of-function intolerance (pLI 0.99999713; 3 observed vs 34.26 expected pLoF variants) (gnomAD:SF3B4).

### Genetic risk factors, modifiers and origin
Most cases are sporadic; one report notes "Most Nager patients are sporadic, but few familial cases with a highly variable phenotype have been reported" (PMID:27966544). In one series, four of seven mutations were shown de novo (PMID:23568615). No modifier genes or common risk alleles are established in the cards. Phenotypic variability is documented: one SF3B4 loss-of-function carrier had no acrofacial dysostosis or limb defects and was referred for "developmental and growth delay" (PMID:33559401).

### Environmental, protective and gene-environment factors
No environmental risk factor for Nager syndrome is established in the cards, and no protective factor, genetic or environmental, is known. No gene-environment interaction has been demonstrated in patients. Only hypothesis-level data exist: cellular and animal models suggest oxidative stress and p53 activation worsen SF3B4-deficiency defects (PMID:41667381), and the SF3b inhibitor Pladienolide-B given to heterozygous Sf3b4 knockout mice "influenced the formation of cranial neural crest cells" (PMID:39494782). These are model-organism findings. See Section 5.
## 3. Phenotypes

Nager syndrome is a congenital malformation syndrome, defined as "A congenital malformation syndrome characterized by mandibulofacial dystosis (malar hypoplasia, micrognathia, external ear malformations) and variable preaxial limb defects." (ORPHA:245; database). All features below are structural and present at birth (physical manifestations/signs). Onset is therefore congenital, with the exception of hearing changes that can evolve in childhood. Per-feature severity grading, formal quality-of-life measures and per-feature Orphanet frequency classes (other than those in the table) are not on the cards. HPO IDs are suggestions only.

### Phenotype table

| Phenotype (type) | Suggested HPO term | Frequency | Source (evidence type) |
|---|---|---|---|
| Malar/zygomatic hypoplasia (sign) | Malar flattening HP:0000272 | Very frequent (99-80%) | (ORPHA:245; database) |
| Micrognathia (sign) | HP:0000347 | Core feature; no percentage on cards | (PMID:23568615; clinical, 12 patients) |
| Downslanting palpebral fissures (sign) | HP:0000494 | Listed among main features; no per-feature count | (PMID:23568615) |
| Absent lower medial eyelashes / lower eyelid anomaly (sign) | Eyelid coloboma HP:0000625 (suggested only; no confident term for absent lashes) | Unknown; eyelash absence only named in a review | (PMID:38254920; review) |
| Cleft palate (sign) | HP:0000175 | Frequent (79-30%) | (ORPHA:245) |
| Absent soft palate / velopharyngeal insufficiency (sign) | Velopharyngeal insufficiency HP:0000220 | Unknown; case-level | (PMID:25397380; case report) |
| External ear anomalies (sign) | Abnormality of the pinna HP:0000377 (suggested) | Listed as main feature; no count | (PMID:23568615) |
| External auditory canal atresia (sign) | HP:0000413 | Unknown; "frequently" with cleft palate | (PMID:6881198; synopsis) |
| Hearing loss, any type (symptom/laboratory: audiometry) | HP:0000365 | 45% (63/140) | (PMID:33864777; literature review) |
| Conductive hearing loss | HP:0000405 | 90% (9/10) >30 dB HL in one clinic series | (PMID:16005346; case series) |
| Sensorineural hearing loss | HP:0000407 | 6% in review; progressive in 2/10 | (PMID:33864777; PMID:16005346) |
| Obstructive sleep apnoea (symptom) | HP:0002870 | 77.8% (7/9), 5 severe | (PMID:27171953; case-note review) |
| Glossoptosis; trismus (sign) | HP:0000162; HP:0000211 | Unknown; described as typical | (PMID:26527228; PMID:18947886) |
| Feeding difficulty (symptom) | HP:0011968 | Unknown; present in all 7 of one 1987 series | (PMID:3472688) |
| Thumb hypoplasia/aplasia (sign) | Aplasia/hypoplasia of the thumb HP:0009601 | Unknown; "typically" present | (PMID:33559401; PMID:23568615) |
| Radial hypoplasia/aplasia (sign) | Hypoplasia of the radius HP:0002984 | Unknown | (PMID:23568615) |
| Proximal radioulnar synostosis (sign) | HP:0002974 | Unknown | (PMID:23568615) |
| Thumb duplication (sign) | Duplication of thumb phalanx HP:0009942 (suggested) | Unknown | (PMID:23568615) |
| Great-toe duplication (sign) | Preaxial foot polydactyly HP:0001841 (suggested) | One stillborn case only | (PMID:6881198) |
| Renal aplasia (sign) | Unilateral renal agenesis HP:0000122 | One stillborn case only | (PMID:6881198) |
| Tetralogy of Fallot / cardiac defect (sign) | HP:0001636 | Exon 2: 50%; exon 3: 29.4% with cardiac defects | (PMID:38254920, citing PMID:35331022) |
| Delayed speech/language (symptom) | HP:0000750 | One case | (PMID:21145116) |
| Intellectual disability | HP:0001249 | Not a feature | (PMID:38254920) |

### Craniofacial

The craniofacial abnormalities "mainly consist of downslanting palpebral fissures, malar hypoplasia, micrognathia, external ear anomalies, and cleft palate." (PMID:23568615). A review adds "absent lower medial eyelashes" and TMJ ankylosis (PMID:38254920). Another description lists "midfacial retrusion, downslanting palpebral fissures, prominent nasal bridge, and micrognathia." (PMID:33559401). Orphanet gives zygomatic hypoplasia as very frequent (99-80%) and cleft palate and wide mouth as frequent (79-30%) (ORPHA:245). Absence of the soft palate has been reported, with severe velopharyngeal insufficiency treated by pharyngeal flap in one patient (PMID:25397380). A 1983 synopsis noted mandibular dysostosis was "frequently characterized by cleft palate and atresia of the auditory meatus" and not closely correlated with upper-limb malformation (PMID:6881198). The face is a stable structural feature; its main functional impact is on airway, feeding and speech. No lower-eyelid coloboma frequency is on the cards.

### Hearing

Hearing loss is common but incompletely ascertained. A literature survey found "approximately 45% of all patients (63/140) exhibit hearing loss" (PMID:33864777; review). It was found in 54% (36/66) of patients with confirmed SF3B4 variants and 36% (27/74) of those without (PMID:33864777). Among the 63, loss was "conductive (38%), sensorineural (6%) or mixed (6%)", with the type uncharacterised in 49% (PMID:33864777). Hearing status was unknown in 41% and 44% of the two groups, so the authors consider the figures "presumably underestimated" (PMID:33864777). MedlinePlus gives about 60 percent with conductive loss (MedlinePlus:nager-syndrome), which is higher than the review's proportion; the denominators differ and are not reconciled in the cards.

In a tertiary clinic series of 10 children, "Conductive hearing loss greater than 30 dB HL was noted in 90% (9/10) of patients, with 40% (4/10) having 55-70 dB HL loss" (PMID:16005346; human clinical). Eight had pure conductive and two mixed loss. All non-atretic ears had significant otitis media needing on average two sets of tympanostomy tubes, and surgical correction was inconsistent while amplification worked (PMID:16005346). Two mixed-loss children developed the sensorineural component in later childhood, so loss can be progressive or fluctuating (PMID:16005346). A Xenopus Sf3b4 knockdown (model organism) reduced pan-placodal genes six1, dmrta1 and foxi4.1, proposed as a basis for sensorineural loss (PMID:33864777).

### Airway, feeding and speech

"Trismus and glossoptosis resulting in oropharyngeal airway narrowing cause life-threatening respiratory distress" (PMID:26527228). In a nine-patient craniofacial series, "Seven (77.8%) had obstructive sleep apnoea, with 5 patients diagnosed as severe obstructive sleep apnoea." (PMID:27171953). Seven patients in a 1987 series had early respiratory and feeding problems, micrognathia, absent velum, atretic ear canals and conductive loss (PMID:3472688). A single 7-year-old boy had expressive and receptive language delay, moderately impaired intelligibility, resonance disorders and a high-pitched voice, and the language impairment was "not part of a more general developmental delay" (PMID:21145116; one case). Neonatal data are in the Outcome section.

### Limbs

Preaxial defects are "radial and thumb hypoplasia or aplasia, duplication of thumbs and proximal radioulnar synostosis." (PMID:23568615). Limb anomalies are variable and are the feature separating Nager from other branchial arch syndromes (PMID:38254920). Early pollicization is advocated "to prevent any impairment in manual dexterity" (PMID:27171953). Orphanet annotates lower-limb involvement as occasional: its phenotype record lists "HPOTerm": "Abnormality of the lower limb" with "HPOFrequency": "Occasional (29-5%)" (ORPHA:245) (suggested HPO: HP:0002814). Specific lower-limb findings reported in the literature include great-toe duplication in a stillborn case (PMID:6881198), and absent fibulae only in the severe Rodriguez form, with phocomelia, microtia and abnormal pulmonary function (PMID:27642715).

### Cardiac, renal, dental, cognition

Tetralogy of Fallot was reported in a child with SF3B4 c.1229delC; "only two other cases have been described" (PMID:26228803). In pooled data, variants in exons 2 and 3 carried "a higher proportion of cardiac malformations" (PMID:35331022), reported as 50% and 29.4% (PMID:38254920). No overall cardiac frequency is on the cards. Renal involvement is documented only as right renal aplasia in one stillborn case (PMID:6881198). The only dental source is a case report of rehabilitation of a 10-year-old (PMID:26527228); no dental frequencies are available. "No cases of intellectual disability are described." (PMID:38254920). One SF3B4 loss-of-function carrier without acrofacial dysostosis or limb defects was referred for developmental and growth delay (PMID:33559401), showing that the phenotype extends beyond the classic one.

### Orphanet HPO frequency annotations (database, ORPHA:245)

Orphanet's curated phenotype list for Nager syndrome gives a frequency class for each of the 29 HPO-annotated features below (database evidence, aggregated from the literature; ORPHA:245). The classes are Very frequent (99-80%), Frequent (79-30%) and Occasional (29-5%). This list covers several features that the clinical cards above do not quantify, including lower-limb abnormality, phocomelia, cardiovascular malformation, ptosis, lower eyelid coloboma, sparse lower eyelashes, microtia, triphalangeal thumb and respiratory insufficiency.

| HPO ID | HPO term | Orphanet frequency class | Source |
|---|---|---|---|
| HP:0009601 | Aplasia/Hypoplasia of the thumb | Very frequent (99-80%) | ORPHA:245 |
| HP:0000750 | Delayed speech and language development | Very frequent (99-80%) | ORPHA:245 |
| HP:0000494 | Downslanted palpebral fissures | Very frequent (99-80%) | ORPHA:245 |
| HP:0000365 | Hearing impairment | Very frequent (99-80%) | ORPHA:245 |
| HP:0000327 | Hypoplasia of the maxilla | Very frequent (99-80%) | ORPHA:245 |
| HP:0010669 | Hypoplasia of the zygomatic bone | Very frequent (99-80%) | ORPHA:245 |
| HP:0000347 | Micrognathia | Very frequent (99-80%) | ORPHA:245 |
| HP:0002652 | Skeletal dysplasia | Very frequent (99-80%) | ORPHA:245 |
| HP:0005105 | Abnormal nasal morphology | Frequent (79-30%) | ORPHA:245 |
| HP:0000174 | Abnormal palate morphology | Frequent (79-30%) | ORPHA:245 |
| HP:0100840 | Aplasia/Hypoplasia of the eyebrow | Frequent (79-30%) | ORPHA:245 |
| HP:0006501 | Aplasia/Hypoplasia of the radius | Frequent (79-30%) | ORPHA:245 |
| HP:0000413 | Atresia of the external auditory canal | Frequent (79-30%) | ORPHA:245 |
| HP:0000175 | Cleft palate | Frequent (79-30%) | ORPHA:245 |
| HP:0002984 | Hypoplasia of the radius | Frequent (79-30%) | ORPHA:245 |
| HP:0001387 | Joint stiffness | Frequent (79-30%) | ORPHA:245 |
| HP:0000652 | Lower eyelid coloboma | Frequent (79-30%) | ORPHA:245 |
| HP:0008551 | Microtia | Frequent (79-30%) | ORPHA:245 |
| HP:0000508 | Ptosis | Frequent (79-30%) | ORPHA:245 |
| HP:0002093 | Respiratory insufficiency | Frequent (79-30%) | ORPHA:245 |
| HP:0007776 | Sparse lower eyelashes | Frequent (79-30%) | ORPHA:245 |
| HP:0000154 | Wide mouth | Frequent (79-30%) | ORPHA:245 |
| HP:0030680 | Abnormal cardiovascular system morphology | Occasional (29-5%) | ORPHA:245 |
| HP:0002814 | Abnormality of the lower limb | Occasional (29-5%) | ORPHA:245 |
| HP:0100335 | Non-midline cleft of the upper lip | Occasional (29-5%) | ORPHA:245 |
| HP:0009829 | Phocomelia | Occasional (29-5%) | ORPHA:245 |
| HP:0000358 | Posteriorly rotated ears | Occasional (29-5%) | ORPHA:245 |
| HP:0001199 | Triphalangeal thumb | Occasional (29-5%) | ORPHA:245 |
| HP:0000122 | Unilateral renal agenesis | Occasional (29-5%) | ORPHA:245 |
## 4. Genetic/Molecular Information

### Causal gene
The causal gene is SF3B4 (splicing factor 3b subunit 4; alias SAP49), HGNC:10771 (HGNC:10771). It maps to 1q21.2 (HGNC:10771), with OMIM gene ID 605593 (OMIM:605593), NCBI Gene (Entrez) ID 10262 (NCBIGene:10262) and UniProt Q15427 (UniProt:Q15427). UniProt links the gene to "Acrofacial dysostosis 1, Nager type (AFD1) [MIM:154400]" (UniProt:Q15427). The protein is a component of the 17S U2 snRNP and its SF3B subcomplex, is also annotated in the minor (U12-type) spliceosome, and has two RRM domains at residues 13-91 and 100-179 (database; UniProt:Q15427). Suggested GO terms from the same record: GO:0005686 (U2 snRNP), GO:0005684 (U2-type spliceosomal complex), GO:0000398 (mRNA splicing, via spliceosome) and GO:0003723 (RNA binding) (UniProt:Q15427).

### Variant classes and examples
Disease variants are heterozygous and predominantly loss-of-function. In the discovery cohort, 20 of 35 families (57%) carried "1 of 18 different mutations, nearly all of which were frameshifts" (PMID:22541558). A pooled review of 84 patients identified 35 distinct pathogenic variants, of which frameshifts were 64%, exon 3 variants 20% and an exon 1 hotspot 12% (human literature review; PMID:35331022). It named "two common sites, c.1A > G and c.1060dupC in exons 1 and 5, respectively" (PMID:35331022).

| Class | Example (as given on cards) | Evidence |
|---|---|---|
| Start-loss | c.1A>G; a T>C transition that "destroyed the translation start signal" (PMID:23568615) | newborn case with expanded NGS plus Sanger (PMID:32537850); 12-patient series (PMID:23568615) |
| Nonsense | 3 of 7 mutations in one series (no HGVS on card) | PMID:23568615 |
| Frameshift | 3 of 7 in the same series; c.1229delC (single-base deletion, patient with tetralogy of Fallot); c.1060dupC (exon 5, single-base duplication); two frameshifts in 3 of 4 Rodriguez-spectrum fetuses (no HGVS on card) | PMID:23568615; PMID:26228803; PMID:35331022; PMID:27642715 |
| Synonymous splice | novel synonymous variant in exon 3, three affected family members; minigene showed a cryptic splice site and "showed that this allele is hypomorphic" (PMID:27966544); no HGVS on card | in vitro minigene (PMID:27966544) |
| Missense | none reported on the cards | not available |
| Whole-gene deletion | de novo 0.4 Mb 1q21.2 deletion involving SF3B4, fetus at 12 weeks; found by chromosomal microarray | PMID:26679067 |

The cards give no missense disease variants. Petit 2014 states that "All mutations reported predict null alleles" (PMID:24003905).

### ClinVar and population data
ClinVar holds 195 records for SF3B4 (esearch "count": "195", ClinVar:SF3B4[gene]). A text query for pathogenic records returned 79 records; NCBI translated it as "querytranslation": "SF3B4[gene] AND pathogenic[All Fields]" (ClinVar:SF3B4[gene]), so it is a text match rather than a strict clinical-significance filter. Tallying the germline_classification field of the 79 raw esummary records in the evidence file gives Pathogenic 56, Likely pathogenic 10, Pathogenic/Likely pathogenic 1, Uncertain significance 10 and Conflicting classifications 2 (database evidence; tally computed from the raw records, ClinVar:SF3B4[gene]). By record type (obj_type) the 79 comprise single nucleotide variant 28, Deletion 22, Duplication 13, copy number gain 11, copy number loss 3, Microsatellite 1 and Insertion 1. By molecular consequence, 36 are frameshift, 12 nonsense, 11 missense, 3 initiator codon, 2 splice donor, 2 splice acceptor and 1 synonymous. Nager syndrome is the named condition in 32, and 30 say "not provided". An example record is "title": "NM_005850.5(SF3B4):c.536A>G (p.Lys179Arg)" (ClinVar:SF3B4[gene]). A parallel text query for benign records matched 110 records (ClinVar:SF3B4[gene]); because it is also a text match, it is not a reliable count of benign classifications. These counts are a point-in-time query, not a curated variant list.

gnomAD (computational constraint metrics) shows strong intolerance to loss of function: pLI 0.9999971, observed/expected pLoF 0.0876 (upper bound 0.226), and 3 observed against 34.26 expected pLoF variants (gnomAD:SF3B4). This is consistent with haploinsufficiency as the mechanism. The cards give no allele frequency for specific pathogenic variants.

### Origin: germline, de novo and inherited
Variants are germline; somatic variation is not relevant to this disease, and the cards report none. In one 12-patient series, "Four of the seven mutations were shown to be de novo; in three individuals, DNA of both parents was not available" and no familial mutations were found (PMID:23568615). Inherited cases exist: a synonymous exon 3 variant segregated in a family with three affected members (PMID:27966544), and "Most Nager patients are sporadic, but few familial cases with a highly variable phenotype have been reported" (PMID:27966544). For Rodriguez syndrome, one fetal mutation was "apparently de novo", and the authors attributed earlier sibling recurrences to likely gonadal mosaicism (PMID:27642715). A de novo heterozygous mutation was also found in a long-surviving patient with Rodriguez features (PMID:24715698).

### Functional consequence
The mechanism is loss of function. MedlinePlus states that SF3B4 mutations that cause Nager syndrome "prevent the production of functional SAP49 protein" (MedlinePlus:nager-syndrome). In Rodriguez syndrome patient samples (human, with chondrocyte expression analysis), mutations "led to reduced SF3B4 synthesis and defects in mRNA splicing, primarily exon skipping", and expression of DLX5, DLX6, SOX9 and SOX6 was reduced in growth-plate chondrocytes (PMID:27622494). The pooled review links NMD-predicted frameshifts to severity (below) (PMID:35331022). The cards contain no direct experimental NMD measurement in patient cells. A review of cellular and animal models reports that "Loss of SF3B4 induces widespread splicing abnormalities, with preferential exon skipping affecting AT-rich and GC-poor exons" (PMID:41667381).

The synonymous exon 3 variant is the one non-truncating mechanism on the cards. It acts through aberrant splicing and a hypomorphic allele, so a variant that is silent at the protein level can still be pathogenic (PMID:27966544).

### Genotype-phenotype correlations
Evidence for correlation is weak and partly contradictory.
- **Against correlation.** Petit 2014 stated that all reported mutations predict null alleles, "therefore precluding genotype-phenotype correlations" (PMID:24003905). The pooled review reported that "no significant genotype-phenotype association was found" (PMID:35331022). A 2023 review notes that "a clear correlation between the pathogenic variant and particular phenotype of patients had been missing" (PMID:38254920).
- **Trends in the pooled review (PMID:35331022).** "patients with frameshift SF3B4 variants and predicted to lead to nonsense-mediated RNA decay (NMD) of the transcripts tended to have a more severe clinical manifestation". Variants in exons 2 and 3 were associated with "a higher proportion of cardiac malformations". A secondary review gives the figures as exon 2 (50%) and exon 3 (29.4%) (PMID:38254920). These trends come from pooled published cases.
- **Single cases.** The c.1229delC patient had tetralogy of Fallot, which was "unusual; only two other cases have been described" with Nager features (PMID:26228803). One loss-of-function carrier lacked acrofacial dysostosis and limb defects and was referred for developmental and growth delay, which suggests a broader phenotypic spectrum (PMID:33559401). Another review states that no intellectual disability has been described (PMID:38254920), which differs from the developmental delay in this case.

### Rodriguez syndrome allelism
Rodriguez syndrome is the severe end of the spectrum. It is "a severe, usually perinatal lethal AFD" (PMID:27622494). Heterozygous SF3B4 mutations were found, "confirming that the phenotype is a dominant disorder that is allelic with Nager syndrome" (PMID:27622494). Earlier work reached the same view: "at least some cases of Rodriguez syndrome are either allelic to or represent unusually severe manifestations of Nager syndrome" (PMID:24715698). In exome sequencing of four fetuses, two heterozygous frameshift mutations were found in three (PMID:27642715). Rodriguez syndrome was first assumed to be recessive from a sibling report, and the authors now conclude it is autosomal dominant (PMID:27642715). The pooled review analysed 9 Rodriguez patients together with Nager patients (PMID:35331022). The cards do not define which specific variants distinguish Rodriguez from Nager syndrome.

### Chromosomal abnormalities
Deletions at 1q21.2 that include SF3B4 cause Nager syndrome. A 0.4 Mb de novo deletion was found by chromosomal microarray in a 12-week fetus, and the authors note that "Whole gene deletions of SF3B4 have also been suggested to be the cause of Nager syndrome in SF3B4 point mutation negative patients" (PMID:26679067). A second-trimester case report states that Nager syndrome "can be caused by deletions encompassing SF3B4 gene" (PMID:32185046). Both are prenatal microarray case reports. The ClinVar query also lists deletions, copy number gains and copy number losses (ClinVar:SF3B4[gene]). No other chromosomal rearrangements are described on the cards, apart from the 9q32 region discussed in Section 2.

### Modifier genes and epigenetics
No modifier gene has been established; the cards report none. PTBP3 is a candidate for SF3B4-negative cases from Xenopus data only (PMID:40820387). No epigenetic data (methylation, imprinting or expression-regulation studies) are available on the cards.
## 5. Environmental Information

### Established factors
No environmental exposure, lifestyle factor or infectious agent is known to cause or modify Nager syndrome. None of the cards reports one. The condition is attributed to SF3B4 variants (PMID:22541558). The findings below are phenocopy or hypothesis-level only and are not evidence of causation in Nager syndrome.

### Retinoid embryopathy (phenocopy; human exposure data)
Prenatal isotretinoin exposure produces a malformation pattern that overlaps with acrofacial and mandibulofacial disorders. "A wide spectrum of birth defects including craniofacial, heart, and nervous system malformations have been described with prenatal exposure to this drug" (PMID:29308367). In a surveillance study of 61 known cases, ear malformations had a sensitivity of 70.5% and a specificity of 99.5% for isotretinoin embryopathy (PMID:2278026). The same study states that "Isotretinoin causes serious birth defects in about 25% of babies exposed in the first trimester of pregnancy" (PMID:2278026). A case-report review cites a 35% embryopathy risk when exposure continues beyond day 15 after conception (PMID:29308367). None of this links retinoids to SF3B4 or Nager syndrome. Suggested terms (to be verified): isotretinoin CHEBI:6067; retinoic acid CHEBI:15367.

### p53-mediated neural crest apoptosis (hypothesis)
A hypothesis paper proposes that "isotretinoin (13-cis retinoic acid), the prodrug of all-trans retinoic acid (ATRA), exaggerates neural crest cell (NCC) apoptosis via upregulation of the pro-apoptotic transcription factor p53" (PMID:28833556). The same paper states that "The precise molecular basis of retinoid embryopathy is yet unknown" (PMID:28833556). It also associates increased p53 signalling with Treacher Collins syndrome (PMID:28833556). In SF3B4-deficiency models, p53 pathway activation exacerbates cellular defects (review of cell, zebrafish, Xenopus and mouse models) (PMID:41667381). This does not show that retinoids contribute to Nager syndrome (review/hypothesis).

### Pladienolide-B SF3b inhibition (model organism)
Pladienolide-B, a pharmacological SF3b inhibitor, was tested in mouse and zebrafish embryos (PMID:39494782). In mice, it caused neural tube defects with "normal structure in the midface and jaw" (PMID:39494782). Continuous dosing was limited by "a high death rate in mice" (PMID:39494782). In zebrafish, "Brain, cranial nerve, retina, midface, and jaw development were affected, mimicking spliceosomopathy phenotypes" (PMID:39494782). The mouse and zebrafish results differ in midface and jaw outcome. No CHEBI term is suggested for pladienolide B because I am not confident of the ID.

### Not available
The cards have no data on parental age, maternal disease, infection, diet or occupational exposure.
## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain (initiating lesion to phenotype)

Each step is marked **[D]** demonstrated (with system) or **[I]** inferred. The chain is a synthesis. No single study proves it end to end, and a 2026 review stresses "the challenge of linking individual splicing alterations to distinct structural outcomes in NS" (PMID:41667381).

1. A heterozygous loss-of-function SF3B4 variant (mostly frameshift or nonsense) leads to reduced SF3B4 (SF3b49) dosage. **[D, human genetics + patient cells]** In a 35-family cohort, "20 of 35 (57%) families affected by Nager syndrome had 1 of 18 different mutations, nearly all of which were frameshifts" (PMID:22541558). The authors conclude that most cases arise from haploinsufficiency (PMID:22541558). In Rodriguez syndrome, "The mutations led to reduced SF3B4 synthesis and defects in mRNA splicing, primarily exon skipping." (PMID:27622494). A start-loss variant, in which a transition "destroyed the translation start signal", is also reported (PMID:23568615).
2. Reduced SF3b49 in the SF3b/U2 snRNP leads to impaired branch-site recognition and splice-site selection. **[I]** This rests on structural and biochemical data on the normal protein (section 6.3), not on patient-variant protein studies. The cards contain no structure of a mutant protein.
3. Impaired U2 function results in widespread mis-splicing, mainly exon skipping and intron retention. **[D]** Evidence: human patient cells (PMID:27622494), heterozygous mouse embryos (PMID:37167859), mouse neural-crest-deleted heads (PMID:39292749) and homozygous *Xenopus tropicalis* mutants (PMID:40126363). Homozygous loss gives massive dysregulation. By contrast, "loss of one copy of sf3b4 is largely inconsequential in Xenopus tropicalis" (PMID:38352410). Heterozygous *Xenopus* loss therefore does not model the human dose effect.
4. **Splicing and chromatin/Hox branch.** Mis-splicing of chromatin-remodelling transcripts leads to altered somite Hox expression, which results in vertebral defects. **[D for the splicing change, Hox change and vertebral phenotype in heterozygous mouse; I for causality]** The authors "propose that abnormal splicing of chromatin remodelers is primarily responsible for vertebral defects" (PMID:37167859).
5. **Neural crest branch.** Mis-splicing and gene dysregulation lead to fewer or poorly migrating and surviving cranial neural crest cells (cNCCs), which results in hypoplastic pharyngeal-arch derivatives. **[D, Xenopus, mouse, human ESC-derived cells]** Morphant tadpoles had "decreased sox10 and tfap2a expression in the pharyngeal arches, indicative of a reduced number of neural crest cells" (PMID:26874011). In the mouse, neural-crest-specific homozygous deletion gave "craniofacial and cardiac malformations with variable expressivity and penetrance" (PMID:39292749).
6. **p53/apoptosis branch.** Splicing stress leads to NCC death. **[D for apoptosis in human ESC-derived NCCs and in fish; I for p53 as the mediator in the cards]** SF3B4 knockdown is "associated with an increase in neural crest cell apoptosis and premature neuronal differentiation" (PMID:40047147). A review model, labelled speculative, proposes skipping of *MDM2*/*MDM4* regulatory exons with p53 activation (PMID:32315467).
7. **Oxidative stress/mitochondrial branch.** Reduced sf3b4 leads to OXPHOS (complex I) defects and ROS overproduction, which results in oxidative-stress apoptosis. **[D, zebrafish transcriptome re-analysis; I for a causal role in the face]** (PMID:38508476; PMID:39288852).
8. **FGF8 branch.** Reduced sf3b4 leads to suppressed fgf8 and perturbed FGF/NCC signalling, which results in craniofacial and segmentation defects. **[D, fish, with FGF8 rescue]** (PMID:39288852).
9. **Chondrocyte/BMP branch.** Reduced SF3B4 leads to reduced expression of *DLX5*, *DLX6*, *SOX9* and *SOX6* in growth-plate chondrocytes, which may result in skeletal (limb) hypoplasia. **[D for expression change in human Rodriguez-syndrome chondrocytes; I for the limb link]** (PMID:27622494). A BMP-signalling link is shown only by SF3b4 overexpression in cell lines (section 6.2).
10. **Otic branch.** Reduced Sf3b4 leads to reduced pan-placodal gene expression, which may result in sensorineural hearing loss. **[D in Xenopus; I for patients]** (PMID:33864777).
11. Steps 5 to 10 together lead to the clinical syndrome: malar hypoplasia, micrognathia, ear anomalies, cleft palate and preaxial limb defects (PMID:23568615). **[I]** Rodriguez syndrome, the severe end, is "a severe, usually perinatal lethal AFD, characterized by severe retrognathia, oligodactyly and lower limb abnormalities" (PMID:27622494).

### 6.2 Molecular pathways and cellular processes

**Splicing.** SF3B4 is a "Component of the 17S U2 SnRNP complex of the spliceosome" (UniProt:Q15427) and also functions in the minor (U12-type) spliceosome (UniProt:Q15427). In neural-crest-deleted mouse heads, increased exon skipping was "associated with use of a more proximal branch point, as well as an enrichment in thymidine bases in the 50 bp around the branch points" (PMID:39292749). A 2026 review reports "preferential exon skipping affecting AT-rich and GC-poor exons" (PMID:41667381). This is review-level evidence, and the cards do not give the underlying dataset.

**Neural crest vulnerability.** Reduced NCC marker expression was seen in the neural plate border of Xenopus (*sox10*, *snail2*, *twist*), and the phenotype was rescued by wild-type human *SF3B4* mRNA "but not by mRNAs carrying mutations that cause Nager syndrome" (PMID:26874011). Homozygous *X. tropicalis* deletion produced exon skipping first, then transcriptional changes enriched for NC migration and survival terms (PMID:40126363). The authors write that these "may underly the pathogenesis of Nager and Rodriguez syndromes" (PMID:40126363). Why NCCs are especially sensitive is unexplained. The speculation is that NCCs "have increased sensitivity to inefficient splicing" (PMID:32315467).

**BMP signalling (in vitro, contrary-direction caveat).** SF3b4 binds BMPR-IA. Its overexpression "inhibited BMP-2-mediated osteogenic and chondrocytic differentiation of C2C12 and ATDC5 cells" and lowered cell-surface BMPR-IA (PMID:17513295). Endogenous SF3b4 fell during ATDC5 differentiation (PMID:17513295). These data come from overexpression, not loss of function, and predate the Nager gene discovery. They therefore do not show that a BMP defect operates in patients. The study also placed SF3b4 at the cell membrane as well as in the nucleus (PMID:17513295). Mouse authors note that in vitro work "proposed multiple noncanonical functions unrelated to splicing" (PMID:31900962).

**Retinoic acid, retina and lens (zebrafish).** sf3b4-/- fish show RP-like RPE defects and rod degeneration, altered retinol metabolism and retinoic-acid signalling, and rescue by retinoic acid (PMID:37263342). Lens fibre cells retained nuclei, and 20 cataract-linked DEGs were found, "95 % of them related to the downregulation of structural lens proteins" (PMID:38311285). These are eye phenotypes, not core Nager features.

**Immune involvement.** No immune mechanism is established. The only inflammatory signal is "upregulation of inflammatory mediators, in conjunction with TGF-β signaling" in the zebrafish lens, in a transcriptome re-analysis (PMID:38311285). A comparative zebrafish analysis of *polr1c* and *sf3b4* mutants found *il11a* upregulated in both, and calls for functional validation (DOI:10.1177/10556656261485119).

### 6.3 Protein dysfunction

SF3b is "a heptameric protein complex of the U2 small nuclear ribonucleoprotein" (PMID:27720643). Human SF3b has 7 proteins (PMID:35028595). SAP49/SF3B4 is the most efficiently UV-cross-linked protein in spliceosomal complexes A, B and C, and it contacts pre-mRNA "immediately upstream of the branchpoint sequence" (PMID:7958871). It carries two N-terminal RRMs, annotated at residues 13-91 and 100-179 of the 424-aa protein (PMID:7958871; UniProt:Q15427). The rest of the protein is 39% proline and 17% glycine (PMID:7958871). SAP49 binds SAP145 (SF3b145 in current nomenclature, PMID:27862552) through its RRM-containing N-terminus, and the authors propose that the pair tethers U2 snRNP to the branch site (PMID:7958871). NMR shows residues 607-616 of SF3b145 form a helix that binds SF3b49 RRM1, an interaction "unique to SF3b49 RRM1" among RRM-peptide structures (PMID:27862552). The recent U2 snRNP cryo-EM and SF3b crystal structures do not name SF3B4 in their abstracts, so its placement there relies on UniProt (PMID:32494006; PMID:27720643). A computational study reports variability in the orientation of SF3b4 between yeast and human (PMID:35028595). The cards contain no mapping of Nager variants onto these structures.

### 6.4 Metabolic, biochemical, epigenetic and tissue-level findings

- **Mitochondria/OXPHOS:** sf3b4-depleted zebrafish "primarily display defects in mitochondrial complex I", with ROS overproduction and decreased antioxidant defence (PMID:38508476). This is computational re-analysis of a transcriptome, and the authors only "suggest that mitochondrial dysfunction may contribute" to craniofacial anomalies (PMID:38508476). Candidate CHEBI term (suggestion): reactive oxygen species, CHEBI:26523.
- **Chaperone and ECM changes:** *hsp90aa1.2* upregulation, and matrisome genes *serpinh1b*, *il11a* and *lepa* upregulated in both *polr1c* and *sf3b4* zebrafish mutants (DOI:10.1177/10556656261485119).
- **Epigenetic:** no DNA-methylation or histone data. The epigenetic link is mis-splicing of chromatin-remodelling genes in mouse (PMID:37167859).
- **Tissue damage:** apoptosis of NCCs (PMID:40047147); lower forebrain proliferation causing mild microcephaly and flattened calvaria in heterozygous mice (PMID:31900962); possible exaggerated bone remodelling (PMID:39288852).
- **Transcriptomics (RNA-seq):** few DEGs but many differential splicing events in heterozygous mouse embryos (PMID:37167859); NCC regulatory-network changes before morphological defects in mouse heads (PMID:39292749); temporal RNA-seq in *X. tropicalis* (PMID:40126363). A pharmacological SF3b inhibitor (pladienolide-B) in mouse gave neural tube defects but "normal structure in the midface and jaw", so it did not reproduce the jaw phenotype (PMID:39494782).
- **Not available from the cards:** proteomics, metabolomics, lipidomics, single-cell or spatial data, and any patient-derived iPSC model. The 2026 review lists human iPSC models as a future direction (PMID:41667381).

### 6.5 Upstream versus downstream

Upstream: reduced SF3B4 dosage, U2 snRNP/branch-site dysfunction and exon skipping. Intermediate: NCC network dysregulation and Hox/chromatin changes. Downstream and possibly secondary: apoptosis, oxidative stress, mitochondrial and FGF8 changes. Whether p53 activation, oxidative stress or FGF8 suppression is primary or secondary is not resolved. Spliceosomopathy pathology is "cell- or tissue-specific" (PMID:40126363).

### 6.6 Suggested ontology terms (suggestions only)

- GO biological process: mRNA splicing, via spliceosome (GO:0000398, annotated in UniProt:Q15427); neural crest cell migration (GO:0001755); apoptotic process (GO:0006915); oxidative phosphorylation (GO:0006119); response to oxidative stress (GO:0006979); anterior/posterior pattern specification (GO:0009952); BMP signaling pathway (GO:0030509); chondrocyte differentiation (GO:0002062).
- GO cellular component (annotated): spliceosomal complex (GO:0005681), U2-type spliceosomal complex (GO:0005684), U2 snRNP (GO:0005686), nucleus (GO:0005634) (UniProt:Q15427).
- CL: neural crest cell (CL:0000333), chondrocyte (CL:0000138), mesenchymal cell (CL:0008019), embryonic stem cell (CL:0002322).
- Cell types by evidence: cranial NCCs (Xenopus, mouse, hESC), growth-plate chondrocytes (human Rodriguez), otic/pan-placodal cells (Xenopus), lens fibre cells and RPE (zebrafish).
## 7. Anatomical Structures Affected

### 7.1 Organ level

**Primary structures.** Orphanet defines Nager syndrome by "mandibulofacial dystosis (malar hypoplasia, micrognathia, external ear malformations) and variable preaxial limb defects" (ORPHA:245). In a 12-patient clinical series, the craniofacial abnormalities "mainly consist of downslanting palpebral fissures, malar hypoplasia, micrognathia, external ear anomalies, and cleft palate" (PMID:23568615). The preaxial limb defects "are characterized by radial and thumb hypoplasia or aplasia, duplication of thumbs and proximal radioulnar synostosis" (PMID:23568615). Orphanet's HPO annotation lists hypoplasia of the zygomatic bone as very frequent (99-80%) and cleft palate as frequent (79-30%) (ORPHA:245).

**Ear and hearing.** A literature review found hearing loss in "approximately 45% of all patients (63/140)" (PMID:33864777). By SF3B4 status it was 54% (36/66) with confirmed SF3B4 variants and 36% (27/74) without (PMID:33864777). Hearing status was unknown in 41% and 44% of the two groups, so the figures are "presumably underestimated" (PMID:33864777). Patients "often have abnormalities of the external ear, auditory canal and middle ear ossicles, which contribute to conductive hearing loss" (PMID:33864777). In a 10-patient paediatric series, conductive loss over 30 dB HL occurred in 90% (9/10), and 40% (4/10) had 55-70 dB HL loss. Two patients developed a sensorineural component in later childhood (PMID:16005346). The Xenopus finding of reduced pan-placodal genes (six1, dmrta1, foxi4.1) suggests an otic contribution to sensorineural loss (PMID:33864777). This is a model-organism inference, not a patient histology finding.

**Secondary structures.** Patients with SF3B4-related syndromes "exhibit malformations in the head, face, limbs, vertebrae as well as the heart" (PMID:39292749). A spliceosomopathy review lists "limb, and heart defects" among the features across the group (PMID:32315467). The cards do not say which of these occur in Nager syndrome specifically or at what frequency, so human heart involvement is supported only at the SF3B4/spliceosomopathy level. In mouse models, heterozygous Sf3b4 deletion gives vertebral abnormalities with homeotic posteriorization (PMID:37167859; PMID:31900962) and flattened calvaria with mild microcephaly (PMID:31900962). Neural-crest-specific homozygous deletion gives craniofacial and cardiac malformations (PMID:39292749). Zebrafish sf3b4 mutants show retinal and lens defects (PMID:37263342; PMID:38311285). These model findings are not established as typical Nager features.

**Not supported by the cards.** No card covers airway anatomy (for example tracheal or pharyngeal narrowing) or feeding structures. No card describes eyelid findings beyond the slant of the palpebral fissures. None of these is asserted here.

### 7.2 Body systems

Primary: craniofacial/skeletal, auditory and limb. Secondary or model-derived: cardiovascular, axial skeleton and (zebrafish only) ocular. A 2026 review summarises model phenotypes as "craniofacial, cardiac, skeletal, and sensory (auditory and ocular) systems" (PMID:41667381).

### 7.3 Tissue and cell level

The affected tissues are largely neural-crest-derived. Xenopus Sf3b4-depleted tadpoles show "hypoplasia of neural crest-derived craniofacial cartilages" (PMID:26874011). In X. tropicalis, homozygous deletion harms "cranial neural crest (NC)-derived cartilage progenitors" (PMID:40126363). Growth-plate chondrocytes from patients with Rodriguez syndrome show reduced DLX5, DLX6, SOX9 and SOX6 expression (PMID:27622494). Mouse Sf3b4 transcripts are "ubiquitously present during embryogenesis with high expression levels in several tissues such as forming craniofacial bones and brain" (PMID:31900962). Expression alone therefore does not explain the tissue specificity of disease. Cell types implicated are cranial neural crest cells (suggested CL:0000333), chondrocytes (suggested CL:0000138) and neural-crest-derived mesenchyme (suggested CL:0008019). Otic and pan-placodal progenitors (Xenopus) are also implicated, and no confident CL term is proposed for them.

### 7.4 Subcellular level

SF3B4 is annotated to the nucleus (GO:0005634), the spliceosomal complex (GO:0005681), the U2-type spliceosomal complex (GO:0005684) and U2 snRNP (GO:0005686) (UniProt:Q15427). A cell-line study also found SF3b4 "in the cell membrane fraction with BMPR-IA as well as in the nucleus" (PMID:17513295). That is a single in vitro report of non-nuclear localisation.

### 7.5 Lateralization

The cards give no data on laterality (bilateral versus unilateral, or left-right asymmetry) of Nager features, so it is not available here. Herrmann et al. refer to "non-atretic ears", which implies that ear involvement can differ between ears in some patients (PMID:16005346). That is an implication, not a stated asymmetry finding.

### 7.6 Table of structures with suggested UBERON terms

All UBERON IDs are suggestions. "-" means no confident ID was available.

| Structure | Finding and evidence type | Suggested UBERON |
|---|---|---|
| Mandible | Micrognathia; human clinical (PMID:23568615) | UBERON:0001684 |
| Zygomatic bone / malar region | Hypoplasia, very frequent 99-80%; database (ORPHA:245) | - |
| External ear | Anomalies; human clinical (PMID:23568615) | UBERON:0001690 |
| Middle ear / ossicles | Ossicle abnormalities with conductive loss; literature review (PMID:33864777) | UBERON:0001756 |
| Inner ear / otic placode | Xenopus placodal gene loss; model organism (PMID:33864777) | UBERON:0001846 (inner ear), UBERON:0003069 (otic placode) |
| Palate | Cleft palate, frequent 79-30%; database (ORPHA:245) | UBERON:0001716 |
| Palpebral fissure / eyelid | Downslanting fissures; human clinical (PMID:23568615) | - |
| Radius | Hypoplasia or aplasia, radioulnar synostosis; human clinical (PMID:23568615) | UBERON:0001423 |
| Thumb | Hypoplasia, aplasia, duplication; human clinical (PMID:23568615) | - |
| Heart | SF3B4-related syndromes and mouse NCC deletion (PMID:39292749) | UBERON:0000948 |
| Vertebral column | Mouse heterozygous model (PMID:37167859) | UBERON:0001130 |
| Pharyngeal arches | Reduced NCCs in Xenopus (PMID:26874011) | UBERON:0002539 |
| Neural crest | Reduced NCC production; human ESC and Xenopus (PMID:40047147; PMID:26874011) | UBERON:0002342 |
## 8. Temporal Development

### Onset and pattern
Nager syndrome is congenital: its defining malformations are structural (ORPHA:245). Prenatal detection is possible but uncommon. A review states about 100 cases have been described and "only 10 of them have been indicated prenatally." (PMID:38254920). A 12-week fetus with a de novo 0.4 Mb 1q21.2 deletion involving SF3B4 was diagnosed by microarray, and the authors state that "high-resolution chromosomal microarray in early pregnancy can confirm Nager syndrome caused by SF3B4-deletion prenatally" (PMID:26679067; human clinical case). Before that report, only four 2nd or 3rd trimester cases with confirmed SF3B4 point mutations had been described (PMID:26679067). A second-trimester case likewise concluded that clinical diagnosis "is possible prenatally" when SF3B4-encompassing deletions are the cause (PMID:32185046). In another case, upper limb shortening on 3D/4D ultrasound prompted suspicion of micrognathia, and fetal MRI with 3D-CT gave the diagnosis (PMID:31235977).

### Progression and secondary change
The malformations themselves are not known to progress; the cards contain no natural-history cohort. Secondary or evolving changes exist. Two children with mixed hearing loss "developed the sensorineural component in later childhood, indicating that progressive or fluctuating sensorineural hearing loss is also possible" (PMID:16005346). Two Nager patients developed TMJ ankylosis after mandibular distraction osteogenesis, and the authors note that "Prevention of post-distraction ankylosis of the joints is important because the treatment is difficult and not always effective." (PMID:28688869). Distraction complications include relapse (PMID:28688869). In a small follow-up of Treacher Collins/Nager patients (Nager not separated), genotype and musculoskeletal milieu "tend to remodel the mandible into its preoperative shape over time" (PMID:11994578), which supports growth-related relapse.

### Stages, duration, remission
No disease stages are defined in the cards. The condition is lifelong (structural; a long-surviving patient with Rodriguez features is described, PMID:24715698). Remission is not applicable. Surgical correction treats individual deformities but the underlying condition persists.

### Critical periods
The embryonic neural crest window is inferred from the model organism evidence: Sf3b4 is required for otic development in addition to the neural crest, in Xenopus (PMID:33864777). Cards give no human embryonic timing. The neonatal airway period is critical: severe micrognathia caused airway obstruction making intubation difficult and requiring tracheostomy in a prenatally diagnosed case (PMID:31235977), and "Trismus and glossoptosis from mandibular abnormalities predisposes infants to life-threatening respiratory distress." (PMID:18947886). In a neonatal database, 91% of 11 infants with Nager syndrome were intubated at birth (PMID:40280475). Surgical timing is not defined in the cards, except that early pollicization is advocated for thumb anomalies (PMID:27171953) and early audiologic evaluation and amplification are recommended (PMID:3472688).
## 9. Inheritance and Population

### Epidemiology
Sources disagree on whether the prevalence is known. MedlinePlus states: "Nager syndrome is a rare condition. Its prevalence is unknown. More than 75 cases have been reported in the medical literature." (MedlinePlus:nager-syndrome) A 2015 case report likewise says that "The prevalence is unknown; about 100 cases of Nager syndrome have been published up to now." (PMID:26527228) Orphanet gives a worldwide figure of 100 cases/families, with the point-prevalence class unknown, and gives a birth prevalence in Finland of 1-9 per 1,000,000 (ORPHA:245). A 2023 review states: "Nager syndrome occurs in the general population at a frequency of 3 per 1,000,000 live births." It cites no primary source, and it also says the literature describes "only about a hundred cases" (PMID:38254920). A pooled analysis counted 84 patients from 24 articles, 9 of them with Rodriguez syndrome (PMID:35331022). No cards give a population-based registry incidence beyond the Finnish Orphanet class.

### Inheritance pattern
In SF3B4-positive disease the pattern is autosomal dominant: "When caused by mutations in the SF3B4 gene, Nager syndrome follows an autosomal dominant inheritance pattern, which means one copy of the altered gene in each cell is sufficient to cause the disorder." (MedlinePlus:nager-syndrome) Another group describes SF3B4 as "the major gene responsible for autosomal dominant Nager syndrome" (PMID:24003905). Most variants are loss-of-function. In a Sanger cohort, 18 different mutations were found in 20 of 35 families, "nearly all of which were frameshifts" (PMID:22541558). The mechanism is haploinsufficiency. Constraint data (computational) support this: gnomAD SF3B4 has pLI 0.99999713 and 3 observed pLoF variants against 34.26 expected (gnomAD:SF3B4).

Most cases are sporadic, i.e. de novo. In a series of 12 patients, 7 had heterozygous SF3B4 mutations. "Four of the seven mutations were shown to be de novo; in three individuals, DNA of both parents was not available." No familial mutations were found in that series (PMID:23568615). Another review states that "Most Nager patients are sporadic, but few familial cases with a highly variable phenotype have been reported." (PMID:27966544) A de novo 0.4 Mb 1q21.2 deletion involving SF3B4 has been reported in a 12-week fetus (PMID:26679067). Whole-gene deletions have been suggested in point-mutation-negative patients (PMID:26679067).

### Genetic heterogeneity and reports of recessive inheritance
SF3B4 does not explain every case. Proportions of SF3B4-positive cases vary by cohort:
- 20 of 35 families, 57% (PMID:22541558).
- 7 of 12 patients (PMID:23568615).
- About two thirds of patients (PMID:26679067).
- 76% of 84 pooled patients (PMID:35331022).
- "More than half" (MedlinePlus:nager-syndrome).
- Roughly one third of studied patients with no variant (PMID:38254920).

"Most mutation-negative patients were phenotypically indistinguishable from patients with mutations" (PMID:24003905), which suggests genetic heterogeneity. EFTUD2 was analysed in 3 of 4 SF3B4-negative families and no pathogenic variants were found (PMID:23568615). This is a contrary finding.

One case report supports recessive inheritance. It describes an infant of consanguineous parents with a sibling death, in whom coding-exon sequencing of SF3B4 "did not identify any mutations". The authors concluded: "We conclude that, the presence of consanguinity and absence of mutation in SF3B4, provides evidence in support of a recessive form of Nager syndrome." (PMID:23913624) This is a single family, and the evidence rests on a negative result. A 2023 review says "There is evidence of autosomal dominant and autosomal recessive inheritance for Nager syndrome, suggesting genetic heterogeneity." (PMID:38254920) No recessive causal gene is identified on the cards.

Rodriguez syndrome shows the same shift. It was first reported in three siblings and "assumed to be an autosomal recessive condition" (PMID:27642715). Later work found SF3B4 frameshift mutations in 3 of 4 fetuses, one apparently de novo with parental DNA available. The authors concluded that it is autosomal dominant and that the sibling recurrences "were likely due to gonadal mosaicism" (PMID:27642715). A de novo heterozygous SF3B4 mutation was also found in a long-surviving patient with Rodriguez features. The authors called the overlap "somewhat surprising given the presumed autosomal recessive inheritance of Rodriguez syndrome" (PMID:24715698).

### Penetrance, expressivity, mosaicism
Formal penetrance estimates are not reported on the cards. Variable expressivity is documented in familial cases (PMID:27966544). In one family, three members were affected and carried a novel synonymous SF3B4 exon 3 variant. A hybrid minigene assay showed aberrant splicing with a cryptic splice site, and the authors concluded that "this allele is hypomorphic" (PMID:27966544). This is in vitro evidence. No pathogenic variants were found in 24 other mandibulofacial-anomaly genes in that family (PMID:27966544). Gonadal mosaicism is proposed for Rodriguez sibling recurrences (PMID:27642715). It is not directly demonstrated, and no parental mosaicism testing is reported on the cards for classic Nager syndrome.

Genotype-phenotype data are limited. Reported mutations predict null alleles, "therefore precluding genotype-phenotype correlations" (PMID:24003905). The pooled analysis found no significant association overall. Frameshift variants predicted to cause nonsense-mediated decay trended toward a more severe presentation, and variants in exons 2 and 3 had more cardiac malformations (PMID:35331022).

### Population variables
- Anticipation: not reported.
- Founder effects: not reported.
- Carrier frequency: not reported. The gnomAD constraint metrics imply that heterozygous pLoF alleles are rare in the general population (gnomAD:SF3B4).
- Consanguinity: reported in only one family, the one proposed as recessive (PMID:23913624).
- Sex ratio: a review states the condition is slightly higher in females, with no counts and no primary source (PMID:38254920).
- Geographic distribution and ancestry: not systematically reported. The only geographic datum on the cards is Orphanet's Finnish birth prevalence class (ORPHA:245).
- Age distribution: not reported systematically. Cases include prenatal diagnosis at 12 weeks (PMID:26679067), a 10-year-old child (PMID:26527228), a long-surviving Rodriguez patient (PMID:24715698), and a review of eight patients of different ages (PMID:38254920).
## 10. Diagnostics

### Clinical tests and imaging
No laboratory test or biomarker specific to Nager acrofacial dysostosis (NAFD) is described in the cards; omics-based diagnostics (methylation, transcriptomic or proteomic signatures) are not established in the retrieved literature. Diagnosis rests on phenotype plus genetics: a review states "The diagnosis is made on the basis of physical and radiological examination and detection of mutations in the SF3B4 gene." (PMID:38254920; review). The cardinal features are "micrognathia, midface retrusion and limb malformations, predominately of the radial ray of upper extremities" (PMID:26679067; human clinical).

Imaging evidence in the cards is prenatal and from single cases. In one fetus, micrognathia "was suspected based on the observation of upper limb shortening during detailed B mode and 3D/4D ultrasonographic observation", and "combined fetal MRI and 3D-CT led to a prenatal diagnosis of Nager syndrome" (PMID:31235977; single case report). Postnatal radiographs are implied by the review's "radiological examination" (PMID:38254920) but the cards give no radiographic protocol. Audiology is covered by a 10-patient series: conductive hearing loss >30 dB HL in 9/10, with 4/10 at 55–70 dB HL, and progressive or fluctuating sensorineural loss possible in two patients with mixed loss (PMID:16005346; human clinical). The cards do not mention ABR specifically. Polysomnography is not described; a 9-patient series reports obstructive sleep apnoea in 7 (77.8%), 5 severe, without stating the method (PMID:27171953; human clinical).

### Genetic testing
SF3B4 variants explain only part of clinically diagnosed cases: heterozygous mutations in 7 of 12 patients (PMID:23568615; human clinical), "approximately 2/3" in a literature summary (PMID:26679067), and "Approximately one third" lack pathogenic SF3B4 variants (PMID:38254920). In the 7 positive patients, mutations were 3 nonsense, 3 frameshift and one start-loss, and 4 of 7 were shown de novo (PMID:23568615). The sources disagree on the proportion (about half to two thirds), probably reflecting cohort selection.

- **Sequencing plus copy-number analysis.** Whole-gene deletions are suggested as a cause in point-mutation-negative patients (PMID:26679067). A 12-week fetus had a de novo 0.4 Mb 1q21.2 deletion involving SF3B4 found by microarray, and "high-resolution chromosomal microarray in early pregnancy can confirm Nager syndrome caused by SF3B4-deletion prenatally" (PMID:26679067). A second-trimester case likewise supports prenatal microarray (PMID:32185046). So SF3B4 sequencing should be paired with deletion analysis/CMA; this is my synthesis, as no card states a formal guideline.
- **Exome and broad NGS.** In a newborn first diagnosed with Treacher Collins syndrome (TCS), "Expanded next-generation sequencing eventually detected a (c.1A>G) heterozygous mutation in the SF3B4 gene", confirmed by Sanger (PMID:32537850; single case). Exome sequencing of four fetuses with Rodriguez syndrome found "two heterozygous frameshift mutations in the SF3B4 gene in three of the four fetuses" (PMID:27642715). Exome in the Czeschik cohort was used for 2 patients (PMID:23568615). One family study screened 24 other mandibulofacial-anomaly genes and found none pathogenic (PMID:27966544), but the cards do not list the genes in the panel. No card addresses WGS.
- **Splicing assays.** For a synonymous exon 3 variant in a three-affected family, a hybrid minigene "showed that this allele is hypomorphic"; minigenes are useful "particularly when RNA is not available" (PMID:27966544; in vitro). Synonymous and splice-region variants therefore warrant functional assay.
- **Karyotype/FISH.** Not discussed in the cards as a diagnostic tool, except that one patient had an "X:9 translocation" (PMID:27171953). Their value is therefore not established here.
- **mtDNA and repeat-expansion testing:** not applicable (nuclear-gene disease, loss-of-function mechanism; no card suggests otherwise).

### Clinical criteria
No formal diagnostic criteria are present in the cards. Nager is defined as predominantly preaxial limb malformation plus mandibulofacial dysostosis, "severe micrognathia and malar hypoplasia" (PMID:23913624). Features used clinically: downslanting palpebral fissures, malar hypoplasia, micrognathia, external ear anomalies, cleft palate, and radial/thumb hypoplasia or aplasia, thumb duplication and proximal radioulnar synostosis (PMID:23568615). The review's claim "Only in Nager syndrome limb anomalies are observed" among branchial arch syndromes (PMID:38254920) is contradicted by Miller syndrome, in which limb anomalies are present in all cases (PMID:40387849), so limb involvement must be assessed by pattern (preaxial vs postaxial).

### Differential diagnosis

| Condition (gene) | Distinguishing features per cards | Evidence |
|---|---|---|
| Treacher Collins (TCOF1, POLR1D, POLR1C) | Similar face, so "Similar phenotypes make it easy to misdiagnose" (PMID:32537850); TCS genes are not SF3B4 | case report |
| Miller (DHODH) | Best-known postaxial acrofacial dysostosis (PMID:23565775); in 44 cases, orofacial clefts 77.3%, micrognathia 75.0%, limb anomalies in all; only 18.2% genetically confirmed (PMID:40387849) | systematic review |
| Rodriguez acrofacial dysostosis (SF3B4) | Severe end: "upper limb phocomelia with absent fingers, absent fibulae"; autosomal dominant, not recessive (PMID:27642715); "at least some cases of Rodriguez syndrome are either allelic to or represent unusually severe manifestations of Nager syndrome" (PMID:24715698) | human exome; case |
| SF3B4-negative / possible recessive Nager | Consanguineous infant, no SF3B4 coding mutation, proposed recessive form (PMID:23913624); "evidence of autosomal dominant and autosomal recessive inheritance" (PMID:38254920); EFTUD2 negative in 3 of 4 SF3B4-negative families (PMID:23568615) | case; review |
| MFDGA (EFTUD2) | Mandibulofacial dysostosis, microcephaly, external ear malformations and intellectual disability (PMID:25865758); no intellectual disability is described in Nager (PMID:38254920) | review |
| Cerebrocostomandibular (SNRPB) | Robin sequence and rib defects (PMID:25865758) | review |
| Burn-McKeown (TXNL4A) / RCPS (EIF4A3) | Listed with other craniofacial spliceosomopathies; no discriminating detail on the cards (PMID:25865758) | review |

Other acrofacial dysostoses of unknown molecular basis, some lethal, exist (PMID:23565775).

### Screening
No newborn or population screening is described. Prenatal detection is by ultrasound in pregnancies with structural abnormalities; "Prenatal chromosomal microarray can aid genotype-phenotype correlation in pregnancies with structural abnormalities seen on ultrasound." (PMID:32185046). Only about 10 of roughly 100 reported cases were indicated prenatally (PMID:38254920), and the 2016 case report notes only four earlier prenatal cases with postnatally confirmed SF3B4 point mutations (PMID:26679067).
## 11. Outcome/Prognosis

### Survival and mortality
There are no 5-year or 10-year survival data and no life-expectancy estimates on the cards; they are not known from this evidence. The best mortality figure is neonatal. In the Children's Hospitals Neonatal Database (2010-2023; 11 Nager, 103 Treacher Collins, 4210 micrognathia controls), "Infants with NS had the highest rate of intubation at birth (91%) and tracheostomy placement (72.7%), and a higher mortality rate than TCS (27.3% vs 1.9%)" (PMID:40280475; human clinical cohort). That is 3 of 11 hospital deaths, by arithmetic from the stated percentage. Nager infants had the lowest Apgar scores (2 and 6) and a mean hospital stay of 43 days, versus 47.5 days in Treacher Collins and 37 days in controls (PMID:40280475). The cohort is small and NICU-selected, so it overstates population mortality.

The severe Rodriguez form is treated as the severe end of the spectrum; its features include "severe mandibular underdevelopment, upper limb phocomelia with absent fingers, absent fibulae, cleft palate, microtia, and abnormal pulmonary function" (PMID:27642715). Exome sequencing of four fetuses found SF3B4 frameshift mutations in three (PMID:27642715), and the authors conclude Rodriguez syndrome is autosomal dominant with earlier recurrences likely due to gonadal mosaicism (PMID:27642715). A long-surviving patient with a de novo SF3B4 mutation showed that some Rodriguez cases "are either allelic to or represent unusually severe manifestations of Nager syndrome" (PMID:24715698). The cards give no Rodriguez mortality rate.

### Morbidity and disability
Airway is the dominant early problem. "Trismus and glossoptosis resulting in oropharyngeal airway narrowing cause life-threatening respiratory distress" (PMID:26527228). In a nine-patient series, 77.8% (7/9) had obstructive sleep apnoea, five severe (PMID:27171953). Feeding problems recur: in the neonatal cohort, gastrostomy data were given for Treacher Collins (67%) rather than Nager (PMID:40280475), so a Nager gastrostomy rate is not available. Feeding and respiratory problems were universal in a 1987 series of 7 (PMID:3472688).

Hearing: conductive loss >30 dB HL in 9/10 children, 4/10 with 55-70 dB HL; recurrent otitis media; inconsistent surgical results; effective amplification; possible later sensorineural change (PMID:16005346). Across the literature, 45% (63/140) have hearing loss, probably underestimated (PMID:33864777).

Speech: one child showed language delay, impaired intelligibility and resonance disorders (PMID:21145116), and rehabilitation includes "prespeech feeding activities (especially if gastrostomy tubes are present), oral language stimulation, individualized speech/language therapy, and early audiologic evaluation and amplification" (PMID:3472688). Cognition is generally unaffected: "No cases of intellectual disability are described." (PMID:38254920). Limb function: surgeons advocate early pollicization for thumb anomalies "to prevent any impairment in manual dexterity" (PMID:27171953); 4 of 9 had pollicization of the index, 2 excision of extra radial digits and 1 thumb duplication correction (PMID:27171953).

### Quality of life and complications
No EQ-5D, SF-36 or other validated quality-of-life studies are on the cards, so QoL is not known. Complications of treatment include TMJ ankylosis after mandibular distraction (PMID:28688869) and relapse (PMID:28688869). Craniofacial surgery in the nine-patient series comprised mandibular advancement in 5, TMJ reconstruction in 2 and genioplasty in 1 (PMID:27171953).

### Recovery potential
Malformations do not remit. Function can be improved: amplification, tympanostomy, pharyngeal flap for velopharyngeal insufficiency in absent soft palate (PMID:25397380), and pollicization. Mandibular distraction results regress partly: Treacher Collins/Nager mandibles kept a more obtuse gonial angle, yet the antegonial angle increased 3.7 degrees and the notch deepened 1.2 mm over time, and authors state that the "underlying genotype and the musculoskeletal milieu must be taken into account" (PMID:11994578; Nager not analysed separately).

### Prognostic factors and biomarkers
Airway severity is the obvious clinical candidate, but no card tests it as a predictor. For genotype, pooled data on 84 patients (24 articles; 9 Rodriguez) found "no significant genotype-phenotype association" overall, but "patients with frameshift SF3B4 variants and predicted to lead to nonsense-mediated RNA decay (NMD) of the transcripts tended to have a more severe clinical manifestation." (PMID:35331022; literature meta-analysis). Variants in exons 2 and 3 had more cardiac malformations (PMID:35331022). In contrast, an earlier cohort noted that all reported mutations predict null alleles, "therefore precluding genotype-phenotype correlations" (PMID:24003905), and a review noted the lack of a clear correlation (PMID:38254920). Mutation-negative patients were indistinguishable from mutation-positive ones (PMID:24003905). One SF3B4 loss-of-function carrier lacked limb defects and acrofacial dysostosis, so genotype does not guarantee the classic phenotype (PMID:33559401). No validated prognostic biomarkers exist in the cards.
## 12. Treatment

### Scope and evidence base
No disease-specific pharmacotherapy is described in the cards; pharmacogenomics is not applicable. Advanced therapeutics (gene, cell, RNA, targeted or immunotherapy) are not described, and no Nager-specific clinical trials were identified in the supplied cards (no ClinicalTrials.gov result was provided). Management is surgical and supportive. The evidence is small case series and single case reports, many pooling Treacher Collins syndrome (TCS) with Nager; where Nager is not separated, this is stated.

### Airway
Airway compromise is the dominant early problem: "Trismus and glossoptosis from mandibular abnormalities predisposes infants to life-threatening respiratory distress." (PMID:18947886). In a neonatal database cohort (11 Nager, 103 TCS), Nager infants had "the highest rate of intubation at birth (91%) and tracheostomy placement (72.7%), and a higher mortality rate than TCS (27.3% vs 1.9%)", with a 43-day mean stay (PMID:40280475; human cohort, n=11 so imprecise). A prenatally diagnosed neonate required tracheostomy because micrognathia made intubation difficult (PMID:31235977).

Mandibular and maxillary distraction: in 25 TCS patients (Nager not separated), mandibular distraction was done in 24 and maxillary in 14; "Six of 7 patients, 85.7%, avoided a tracheostomy and 39% (7 of 18) were decannulated", and the authors call TCS "a very challenging disease in which to resolve airway obstruction" (PMID:29381611). Cephalometric change did not differ between those who cleared obstruction and those who did not (contrary finding, PMID:29381611). In 6 TCS/Nager patients, mean linear distraction was 24.5 mm; the mandible tended to "remodel the mandible into its preoperative shape over time", so genotype must be considered in planning (PMID:11994578).

Genioplasty distraction with hyoid advancement (TCS n=5, Nager n=3): mean advancement 25 mm, horizontal relapse 10% versus 62% for acute advancement in syndromic patients, resolution of OSA in all five, and tracheostomy removal in two of three (PMID:16772947). Modified Le Fort distraction ("Lefort 2.5") corrected midface hypoplasia in one 11-year-old Nager child without bone graft or bicoronal incision, with "no complications" (PMID:29916980; single case).

Complications: two Nager patients developed temporomandibular joint (TMJ) ankylosis after mandibular distraction; the authors state "Prevention of post-distraction ankylosis of the joints is important because the treatment is difficult and not always effective", and one earlier study proposed condyle unloading (PMID:28688869). Other distraction complications listed are relapse, teeth injury and infection (PMID:28688869).

### Cleft, velopharyngeal, limb and joint surgery
Absence of the soft palate is reported in Nager; one patient with severe velopharyngeal insufficiency was treated with an elongated, superiorly based pharyngeal flap (PMID:25397380; single case, outcome not in card). In a 9-patient series, craniofacial surgery comprised mandibular advancement in 5, TMJ reconstruction in 2 and genioplasty in 1; upper limb surgery comprised pollicization of the index in 4, excision of extra radial digits in 2 and thumb duplication correction in 1 (PMID:27171953). The authors "would advocate early pollicization in patients with thumb anomalies to prevent any impairment in manual dexterity" (PMID:27171953; expert opinion from case notes).

### Feeding, hearing and speech
Early feeding problems are common (PMID:3472688); in TCS, gastrostomy was 67% versus 35% in micrognathia controls (PMID:40280475; Nager rate not given in the card). In 10 children, all non-atretic ears had significant otitis media needing on average two sets of tympanostomy tubes, and "Although amplification was effective, results of surgical interventions to correct conductive hearing loss were inconsistent." (PMID:16005346). Bilateral bone-anchored hearing aids were "safe and successful" in a 3-year-8-month-old boy (PMID:22018095; first reported case). Sensorineural loss may be progressive and has a proposed otic-development basis from Xenopus work (PMID:33864777; model organism), so audiologic surveillance continues.

Speech rehabilitation is recommended: "prespeech feeding activities (especially if gastrostomy tubes are present), oral language stimulation, individualized speech/language therapy, and early audiologic evaluation and amplification" (PMID:3472688). A 7-year-old case showed language delay, resonance disorders and moderately impaired intelligibility not explained by general delay, so therapy should target language, phonetic placement, hypernasality and nasal emission (PMID:21145116). A review recommends complementary rehabilitation and physiotherapy alongside surgery (PMID:38254920; review). Dental rehabilitation of a 10-year-old is reported (PMID:26527228).

### Multidisciplinary care and sequence
Craniofacial, ENT, audiology, plastic/hand surgery, speech and dental involvement appear across the cards (PMID:16005346, PMID:27171953); a review emphasises management of TCS, Nager and Miller together (PMID:24123981). The same review describes lifelong, staged treatment: "First, breathing and feeding must be facilitated; then, oral and facial clefts should be addressed, followed by correcting eyelid deformities and cheekbone reconstruction." (PMID:38254920). No validated algorithm exists. A sequence synthesised from the cards: secure airway (intubation/tracheostomy), feeding support, early hearing assessment and amplification, mandibular distraction, then thumb/palate procedures, midface or genioplasty distraction for residual OSA, and monitoring for relapse and TMJ ankylosis. This sequencing is my inference, not a published protocol.

### Interventions table

| Intervention | Indication | Evidence | NCIT suggestion (label only; IDs not asserted) |
|---|---|---|---|
| Tracheostomy | Neonatal airway obstruction | 72.7% of 11 NS (PMID:40280475) | Tracheostomy |
| Mandibular distraction osteogenesis | Micrognathia, OSA, decannulation | TCS/Nager series (PMID:29381611, PMID:11994578) | Distraction osteogenesis (term uncertain) |
| Genioplasty distraction + hyoid advancement | Residual OSA, tracheostomy removal | n=3 Nager (PMID:16772947) | none confident |
| Modified Le Fort distraction | Midface hypoplasia | 1 case (PMID:29916980) | none confident |
| TMJ reconstruction | Ankylosis/joint anomaly | 2 of 9 (PMID:27171953, PMID:28688869) | none confident |
| Pharyngeal flap | Velopharyngeal insufficiency | 1 case (PMID:25397380) | Pharyngeal flap (term uncertain) |
| Pollicization / digit excision | Thumb hypoplasia, duplication | 4, 2 of 9 (PMID:27171953) | Pollicization (term uncertain) |
| Gastrostomy | Feeding failure | TCS 67% (PMID:40280475); PMID:3472688 | Gastrostomy |
| Hearing aids / BAHA | Conductive hearing loss | PMID:22018095, PMID:16005346 | Hearing Aid |
| Speech-language therapy | Language, resonance | PMID:3472688, PMID:21145116 | Speech Therapy |
## 13. Prevention

### Primary prevention
None is available. Most cases are sporadic, and de novo mutations were shown in 4 of 7 SF3B4-positive patients (PMID:23568615; human clinical); "Most Nager patients are sporadic, but few familial cases with a highly variable phenotype have been reported." (PMID:27966544). A review states that "The ultimate management for any craniofacial anomaly however, would be prevention" and discusses in utero identification, but gives no Nager-specific preventive intervention in the card (PMID:24123981).

### Secondary prevention: prenatal diagnosis and early airway planning
Prenatal diagnosis is feasible. Ultrasound with fetal MRI and 3D-CT supported a prenatal diagnosis (PMID:31235977); chromosomal microarray detected an SF3B4-containing deletion prenatally, including at 12 weeks (PMID:26679067, PMID:32185046); and exome sequencing identified SF3B4 frameshifts in Rodriguez-type fetuses (PMID:27642715). Prenatal detection remains uncommon: about 10 of roughly 100 reported cases (PMID:38254920), and "there is limited information on prenatal genetic testing" (PMID:32185046). Prenatal recognition allows airway planning; a case of a Nager mother delivering an affected fetus describes "approaches to maintaining both tenuous airways" (PMID:18947886), and a neonate with severe micrognathia could not readily be intubated (PMID:31235977). Early airway assessment at birth is therefore supported, although no card gives a formal protocol.

### Tertiary prevention
Complication prevention is covered in the Treatment section: airway surgery to avoid or reverse tracheostomy (PMID:29381611, PMID:16772947), feeding support (PMID:3472688), early audiologic evaluation and amplification (PMID:3472688, PMID:16005346), speech-language therapy (PMID:21145116) and attention to TMJ ankylosis after distraction, where "Prevention of post-distraction ankylosis of the joints is important" (PMID:28688869). Early pollicization is advocated to prevent impaired dexterity (PMID:27171953).

### Screening and testing
No newborn or population screening is described. Targeted prenatal testing for families with a known variant is the logical application, but the cards do not describe it directly. Preimplantation genetic testing is not discussed in the retrieved literature.

### Genetic counseling
When caused by SF3B4 mutations, inheritance is autosomal dominant: "one copy of the altered gene in each cell is sufficient to cause the disorder" (MedlinePlus:nager-syndrome). The cards do not state a numeric recurrence risk (such as 50%) for an affected parent. Transmission from affected mother to affected fetus is documented (PMID:18947886), and familial cases with variable expression exist (PMID:27966544), so expressivity cannot be predicted from family history. Sibling recurrence with unaffected parents is attributed to gonadal mosaicism in Rodriguez syndrome: "the recurrences identified in the initial report were likely due to gonadal mosaicism" (PMID:27642715). Recurrence after a de novo variant is therefore low but nonzero. Recessive inheritance is proposed for some SF3B4-negative families (PMID:23913624, PMID:38254920), implying a different counseling risk; this is unresolved.

### Immunization and public health
Immunization and public-health or environmental interventions are not applicable to this genetic disease, and the cards identify no modifiable environmental risk factor.
## 14. Other Species / Natural Disease

### Species and orthologs
Database records (NCBI Gene) give SF3B4 orthologs in several species. Human SF3B4 is Gene ID 10262, taxon 9606 (NCBIGene:10262). Mouse Sf3b4 is Gene ID 107701, taxon 10090 (NCBIGene:107701); the older mouse record 20221 is discontinued and superseded by 107701 (NCBIGene:20221). Zebrafish sf3b4 is Gene ID 192318, taxon 7955; its record states that "Human ortholog(s) of this gene implicated in Nager acrofacial dysostosis; cervical cancer; hepatocellular carcinoma; and lung cancer." (NCBIGene:192318). Xenopus tropicalis sf3b4 is Gene ID 394721, taxon 8364 (NCBIGene:394721). Xenopus laevis sf3b4.S is Gene ID 379792, taxon 8355; only the S homeolog was returned by the symbol search, so the L homeolog was not retrieved (NCBIGene:379792). Rat Sf3b4 is Gene ID 295270, taxon 10116 (NCBIGene:295270). The Drosophila melanogaster ortholog is *Spx* ("Spliceosomal protein on the X"), Gene ID 31558, taxon 7227; its official symbol is not SF3B4 (NCBIGene:31558). The *S. cerevisiae* ortholog is *HSH49* ("U2 snRNP complex subunit HSH49"), Gene ID 854497, taxon 559292, described as "Orthologous to human SF3B4 (splicing factor 3b subunit 4)." (NCBIGene:854497). Ortholog records from the model-organism databases (MGI, RGD, ZFIN, Xenbase, FlyBase, SGD, WormBase) were not saved as evidence for this review and are not cited here. Species in which SF3B4 loss has actually been modelled for Nager syndrome are mouse, zebrafish, *Xenopus laevis* and *X. tropicalis* (see Section 15).

### Natural disease in animals and veterinary relevance
No naturally occurring animal disease linked to SF3B4 was identified. No OMIA (Online Mendelian Inheritance in Animals) record and no veterinary report of acrofacial dysostosis or SF3B4-related disease is among the sources saved for this review. This is an unresolved gap rather than a confirmed absence, because no OMIA search result was retrieved and saved as evidence, and other veterinary sources were not searched. Veterinary relevance is not established from the cards. Transmission or zoonosis is not applicable: Nager syndrome is a heritable germline disorder, not an infectious one.

### Comparative biology and conservation
Human SF3b comprises 7 proteins and yeast SF3b 6; "Human and yeast SF3b comprise of 7 and 6 proteins respectively" (PMID:35028595). The extra human subunit SF3b6 is "absent not only in yeast but in multiple lineages of eukaryotes" (PMID:35028595). This is computational work. The same study reports "variability in the relative orientation of SF3b4" relative to yeast counterparts (PMID:35028595). At the interaction level, the first RRM of Hsh49, the yeast orthologue of SF3b49, "reportedly interacts with another" subunit, Cus1, the orthologue of SF3b145 (PMID:27862552). An NMR structure of human SF3b49 RRM1 with an SF3b145 fragment (residues 598-631) showed a helix-helix interaction that is "unique to SF3b49 RRM1", and "all amino acid residues involved in the interaction are well conserved among eukaryotes" (PMID:27862552). This is structural in vitro evidence, so the RRM–SF3b145 contact is conserved from yeast to human while SF3b composition differs.
## 15. Model Organisms

SF3B4 deficiency has been modelled in frog, mouse, zebrafish, human stem cells and with a small-molecule SF3b inhibitor. A recent review concludes that "Cross-species comparisons reveal conserved NCC vulnerabilities alongside model-specific phenotypes, highlighting the challenge of linking individual splicing alterations to distinct structural outcomes in NS." (PMID:41667381). Resource records for these models (MGI, ZFIN, Xenbase) were not retrieved, so no allele or stock identifiers are given here.

### Summary table

| Model | Organism / taxon | Manipulation | Key phenotypes | Recapitulation of Nager | PMID |
|---|---|---|---|---|---|
| Xenopus morphant | *X. laevis* (8355) | sf3b4 morpholino | Reduced sox10, snail2, twist; hypoplastic craniofacial cartilage | Craniofacial cartilage; rescued by wild-type but not Nager-mutant human SF3B4 mRNA | PMID:26874011 |
| Xenopus mutant | *X. tropicalis* (8364) | CRISPR/Cas9 sf3b4 deletion | Homozygotes: splicing defects, cranial NC migration/survival loss; heterozygotes largely normal | Homozygous only; haploinsufficiency not recapitulated | PMID:38352410, PMID:40126363 |
| Mouse knockout | *Mus musculus* (10090) | Constitutive Sf3b4 deletion | Homozygous embryonic lethal; heterozygotes small, vertebral posteriorization, flattened calvaria | Axial and calvarial features; limb and face not reported | PMID:31900962, PMID:37167859 |
| Mouse NC deletion | *M. musculus* | Homozygous Sf3b4 deletion in neural crest | Craniofacial and cardiac malformations | Craniofacial, cardiac | PMID:39292749 |
| Zebrafish mutants | *Danio rerio* (7955) | sf3b4(-/-) | Craniofacial and segmentation defects, retina, lens, mitochondrial changes | Craniofacial; sensory organs | PMID:39288852, PMID:37263342, PMID:38508476, PMID:38311285 |
| hESC neural crest | *Homo sapiens* (9606) | siRNA SF3B4 knockdown | Fewer NC cells, apoptosis, premature neuronal differentiation | NC deficit | PMID:40047147 |
| Pladienolide-B | Mouse, zebrafish | SF3b inhibitor | Mouse neural tube defect; zebrafish brain, retina, midface, jaw | Partial | PMID:39494782 |

### Xenopus laevis morpholino
Morpholino knockdown in *X. laevis* was "generated by knocking down Sf3b4 function in Xenopus laevis embryos, using morpholino antisense oligonucleotides", the first animal model of Nager syndrome (PMID:26874011). Morphants showed "reduced expression of the neural crest genes sox10, snail2 and twist at the neural plate border, associated with a broadening of the neural plate" (PMID:26874011). "This phenotype can be rescued by injection of wild-type human SF3B4 mRNA but not by mRNAs carrying mutations that cause Nager syndrome." (PMID:26874011). Tadpoles had "hypoplasia of neural crest-derived craniofacial cartilages" (PMID:26874011). Sf3b4-depleted embryos also had reduced pan-placodal genes six1, dmrta1 and foxi4.1, and the authors propose that Sf3b4 is needed for otic development, which may explain sensorineural hearing loss (PMID:33864777). Limitations: knockdown is transient and dose-dependent, and the authors noted that cellular pathogenesis was unknown at the time (PMID:26874011). These embryos suit rescue assays of human variants and screening of candidate genes.

### Xenopus tropicalis CRISPR mutant
A germline "Xenopus tropicalis sf3b4 mutant line" was made by CRISPR/Cas9 (PMID:38352410). The key contrary finding is that "loss of one copy of sf3b4 is largely inconsequential in Xenopus tropicalis", whereas "homozygous deletion of sf3b4 causes major splicing defects and massive gene dysregulation" (PMID:38352410). Temporal RNA-seq found "an increase in exon-skipping events, followed by important transcriptional changes" enriched for NC migration and survival terms (PMID:40126363). Because Nager syndrome is heterozygous in patients, this model reproduces the craniofacial mechanism only in the homozygous state. The 2024 record is a bioRxiv preprint; the peer-reviewed version is Disease Models & Mechanisms (PMID:40126363). Ptbp3 expression "is significantly increased in Xenopus tropicalis sf3b4 Null embryos" (PMID:40820387).

### Mouse
Constitutive CRISPR-Cas9 knockout: "The homozygous mutant mouse of Sf3b4 was embryonic lethal." Heterozygotes were smaller, with "homeotic posteriorization of the vertebral morphology and flattened calvaria", attributed to "mild microcephaly due to a lower cell proliferation rate in the forebrain" (PMID:31900962). A second heterozygous deletion line had abnormal vertebrae with altered somite Hox expression and "few differentially expressed genes and a large number of transcripts with differential splicing events (DSE), predominantly increased exon skipping and intron retention" (PMID:37167859). The authors propose that mis-splicing of chromatin remodelers drives the vertebral defects; this is a proposal and was not directly tested (PMID:37167859). Neural-crest-specific homozygous deletion gave embryos with "craniofacial and cardiac malformations with variable expressivity and penetrance", and "The severity and survival of Sf3b4 NCC mutants was modified by the level of Sf3b4 in neighboring non-NCC." (PMID:39292749). Pre-morphological RNA-seq showed NCC network changes and more exon skipping tied to proximal branch point use (PMID:39292749). Limitations: heterozygous mice show axial and calvarial phenotypes, and the cards do not report limb or jaw defects in them; the neural-crest model is homozygous, unlike patients.

### Zebrafish
sf3b4-deficient fish "displayed craniofacial and segmentation defects associated with suppression of fgf8 levels", and "injection of exogenous FGF8 significantly rescued the demonstrated defects" (PMID:39288852); the species was not named in the card's abstract. sf3b4(-/-) zebrafish had "severe retinal pigment epithelium defects and rod degeneration", altered retinoic acid signalling, and rescue of key cellular phenotypes by retinoic acid (PMID:37263342). Re-analysis of a published transcriptome found oxidative phosphorylation defects, ROS overproduction and "primarily display defects in mitochondrial complex I" (PMID:38508476), and 20 cataract-related DEGs, 95% of them downregulated structural lens proteins (PMID:38311285). These are re-analyses of existing data, so the mechanisms are hypotheses. A comparison with polr1c mutants found 17 shared DEGs, including serpinh1b, il11a and lepa, and authors call for "further functional validation" (DOI:10.1177/10556656261485119). Eye findings are model-specific: they are not matched by the human data on these cards.

### Human ESC neural crest
siRNA knockdown of SF3B4 in hESCs "interferes with the production of hESC-derived neural crest cells" and increases "neural crest cell apoptosis and premature neuronal differentiation" (PMID:40047147). This is in vitro work with knockdown, not patient-variant lines; iPSC-derived models are named as a future direction (PMID:41667381).

### Pharmacological model
Pladienolide-B, an SF3b inhibitor, gave mouse embryos neural tube defects and exencephaly but "normal structure in the midface and jaw", so it does not model the mandibulofacial phenotype there; in zebrafish "Brain, cranial nerve, retina, midface, and jaw development were affected, mimicking spliceosomopathy phenotypes." (PMID:39494782). Continuous dosing in mice had "a high death rate" (PMID:39494782).

### Comparator models
Xenopus knockdown of eftud2, snrpb and txnl4a pointed to "defects in cranial neural crest cell formation" and "a commonality in the etiology of these craniofacial spliceosomopathies" (PMID:35893124). Ptbp3 knockdown in Xenopus gave "severely hypoplastic craniofacial cartilages, phenocopying the defects observed in Sf3b4 morphant tadpoles", whereas "Prpf4 is dispensable for neural crest gene expression at the neurula stage" (PMID:40820387). The authors propose PTBP3 dysregulation may cause Nager syndrome in some patients without an SF3B4 mutation; this rests on Xenopus data alone (PMID:40820387).

## Open Questions and Gaps

These gaps come from the section writers' reports and from what retrieval could not cover:

1. **Epidemiology is poorly defined.** Prevalence figures conflict: "unknown" vs 1–9/1,000,000 births in Finland vs 3/1,000,000 live births, the last with no primary source. No incidence registry, sex-ratio count, age distribution, founder variant or geographic study exists.
2. **The missing heritability is unexplained.** About 24–43% of clinically typical patients have no *SF3B4* variant. *PTBP3* (9q32) has Xenopus support only. The putative autosomal recessive form rests on a single consanguineous family with no gene identified. Modifier genes, penetrance estimates and directly demonstrated parental gonadal mosaicism in classic Nager syndrome are lacking.
3. **Frequencies for many phenotypes are lacking.** No source available here tabulates per-feature frequencies for downslanting palpebral fissures, lower-eyelid coloboma, ear malformations, radial/thumb anomalies, lower-limb anomalies, feeding difficulty or renal/dental findings. Primary clinical tables (e.g., Petit 2014, Bernier 2012, McDonald & Gorski 1993, Halal 1983) were available only as abstracts. Hearing-loss figures from different sources (45% overall; ~60% conductive per MedlinePlus; 90% in one clinic series) are not reconciled.
4. **Natural history and outcomes are thin.** No 5- or 10-year survival data, life-expectancy estimates, validated quality-of-life measures (EQ-5D, SF-36, PROMIS) or prognostic biomarkers exist. Outcome data for distraction osteogenesis, decannulation and hearing rehabilitation mostly pool Nager with Treacher Collins patients or come from single cases.
5. **The mechanism has unresolved steps.** p53 activation has not been shown directly in an SF3B4 model. The limb (preaxial) mechanism is inferred. The BMPR-IA interaction rests only on overexpression in vitro. No patient-derived iPSC, variant knock-in, single-cell, spatial, proteomic or metabolomic studies exist. Heterozygous *sf3b4* Xenopus tropicalis are largely normal, which leaves open why haploinsufficiency is pathogenic in humans.
6. **Treatment has no evidence base beyond case series.** There are no consensus guidelines or treatment algorithms specific to Nager syndrome, and no interventional trials. Pharmacological, gene, RNA or cell therapies have not been explored.
7. **Other species are uncovered.** No naturally occurring acrofacial dysostosis or *SF3B4* disease in animals was identified. No OMIA search result was saved as evidence, so this is a gap rather than a confirmed absence. MGI, ZFIN and Xenbase model records were not retrieved.
8. **Some identifiers are unverified.** The OMIM entry text could not be retrieved, and OMIM numbers are taken from the Orphanet, MONDO and HGNC cross-references. ICD-10 Q87.0 appears in some secondary sources but is not in the Orphanet mapping (Q75.4). The CHEBI IDs for isotretinoin and retinoic acid and all HPO, GO, CL, UBERON and NCIT suggestions need verification.

## References

- ClinVar:SF3B4[gene] ClinVar (NCBI) 2026. ClinVar: SF3B4 variant records (E-utilities esearch/esummary raw responses). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar evidence: citations/clinvar-2026-sf3b4-variant-summary.md
- PMID:42709501, DOI:10.1177/10556656261485119 Ulhaq et al. 2026. Comparative Transcriptomics Reveals Shared Downstream Pathways in Craniofacial Pathology.. https://pubmed.ncbi.nlm.nih.gov/42709501/ evidence: citations/ulhaq-2026-comparative-transcriptomics-polr1c-sf3b4.md
- HGNC:10771, NCBIGene:10262, OMIM:605593, UniProt:Q15427 HGNC 2026. SF3B4 splicing factor 3b subunit 4 - HGNC gene record (HGNC REST fetch). https://rest.genenames.org/fetch/symbol/SF3B4 evidence: citations/hgnc-2026-sf3b4-gene-record.md
- MONDO:0007943, OMIM:154400 MONDO (EBI OLS4) 2026. MONDO:0007943 Nager acrofacial dysostosis (EBI OLS4 term record). https://www.ebi.ac.uk/ols4/api/terms?iri=http://purl.obolibrary.org/obo/MONDO_0007943 evidence: citations/mondo-2026-0007943-nager-acrofacial.md
- MedlinePlus:nager-syndrome MedlinePlus Genetics 2017. Nager syndrome: MedlinePlus Genetics. https://medlineplus.gov/genetics/condition/nager-syndrome/ evidence: citations/medlineplus-2017-nager-syndrome.md
- NCBIGene:107701, NCBIGene:192318, NCBIGene:20221, NCBIGene:295270, NCBIGene:31558, NCBIGene:379792, NCBIGene:394721, NCBIGene:854497 NCBI Gene 2026. SF3B4 orthologs — NCBI Gene records. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&retmode=json&id=10262,20221,107701,192318,394721,379792,295270,31558,854497 evidence: citations/ortho-2026-sf3b4-orthologs.md
- ORPHA:245 Orphanet (Orphadata) 2026. Orphanet ORPHA:245 Nager syndrome (Orphadata API records: cross-referencing, epidemiology, phenotypes). https://api.orphadata.com/rd-cross-referencing/orphacodes/245 evidence: citations/orphanet-2026-orpha245-nager-syndrome.md
- PMID:11994578 Stelnicki et al. 2002. Long-term outcome study of bilateral mandibular distraction: a comparison of Treacher Collins and Nager syndromes to other types of micrognathia.. https://pubmed.ncbi.nlm.nih.gov/11994578/ evidence: citations/stelnicki-2002-long-term-bilateral-distraction.md
- PMID:16005346 herrmann et al. 2005. Otologic and audiologic features of Nager acrofacial dysostosis.. https://pubmed.ncbi.nlm.nih.gov/16005346/ evidence: citations/herrmann-2005-otologic-audiologic-features.md
- PMID:16772947 heller et al. 2006. Genioplasty distraction osteogenesis and hyoid advancement for correction of upper airway obstruction in patients with Treacher Collins and Nager syndromes.. https://pubmed.ncbi.nlm.nih.gov/16772947/ evidence: citations/heller-2006-genioplasty-distraction-hyoid.md
- PMID:17513295 Watanabe et al. 2007. Splicing factor 3b subunit 4 binds BMPR-IA and inhibits osteochondral cell differentiation.. https://pubmed.ncbi.nlm.nih.gov/17513295/ evidence: citations/watanabe-2007-sf3b4-binds-bmpr-ia.md
- PMID:18947886 Ho et al. 2008. Airway management in Nager Syndrome.. https://pubmed.ncbi.nlm.nih.gov/18947886/ evidence: citations/ho-2008-airway-management-nager.md
- PMID:21145116 van-lierde et al. 2011. Overall intelligibility, articulation, resonance, voice and language in a child with Nager syndrome.. https://pubmed.ncbi.nlm.nih.gov/21145116/ evidence: citations/van-lierde-2011-speech-intelligibility-language.md
- PMID:22018095 Davies et al. 2012. The first reported treatment of Nager syndrome associated hearing loss with bone-anchored hearing aids: case report.. https://pubmed.ncbi.nlm.nih.gov/22018095/ evidence: citations/davies-2012-bone-anchored-hearing-aids.md
- PMID:22541558 Bernier et al. 2012. Haploinsufficiency of SF3B4, a component of the pre-mRNA spliceosomal complex, causes Nager syndrome.. https://pubmed.ncbi.nlm.nih.gov/22541558/ evidence: citations/bernier-2012-haploinsufficiency-sf3b4-nager.md
- PMID:2278026 Lynberg et al. 1990. Sensitivity, specificity, and positive predictive value of multiple malformations in isotretinoin embryopathy surveillance.. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=2278026&rettype=xml evidence: citations/lynberg-1990-isotretinoin-embryopathy-surveillance.md
- PMID:23565775 Wieczorek D. 2013. Human facial dysostoses.. https://pubmed.ncbi.nlm.nih.gov/23565775/ evidence: citations/wieczorek-2013-human-facial-dysostoses.md
- PMID:23568615 Czeschik JC et al. 2013. Clinical and mutation data in 12 patients with the clinical diagnosis of Nager syndrome.. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=23568615&retmode=xml evidence: citations/czeschik-2013-nager-clinical-mutation-12.md
- PMID:23913624 Nur et al. 2013. Possible autosomal recessive inheritance in an infant with acrofacial dysostosis similar to Nager syndrome.. https://pubmed.ncbi.nlm.nih.gov/23913624/ evidence: citations/nur-2013-possible-autosomal-recessive-acrofacial.md
- PMID:24003905 Petit F et al. 2014. Nager syndrome: confirmation of SF3B4 haploinsufficiency as the major cause.. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24003905&retmode=xml evidence: citations/petit-2014-nager-sf3b4-haploinsufficiency.md
- PMID:24123981 trainor et al. 2013. Facial dysostoses: Etiology, pathogenesis and management.. https://pubmed.ncbi.nlm.nih.gov/24123981/ evidence: citations/trainor-2013-facial-dysostoses-review.md
- PMID:24715698 McPherson et al. 2014. Rodriguez syndrome with SF3B4 mutation: a severe form of Nager syndrome?. https://pubmed.ncbi.nlm.nih.gov/24715698/ evidence: citations/mcpherson-2014-rodriguez-sf3b4-severe-nager.md
- PMID:25397380 arosarena et al. 2014. Management of soft palate agenesis in Nager syndrome with an elongated, superiorly based pharyngeal flap.. https://pubmed.ncbi.nlm.nih.gov/25397380/ evidence: citations/arosarena-2014-soft-palate-pharyngeal-flap.md
- PMID:25865758 Lehalle D et al. 2015. A review of craniofacial disorders caused by spliceosomal defects.. https://pubmed.ncbi.nlm.nih.gov/25865758/ evidence: citations/lehalle-2015-review-spliceosomal-craniofacial.md
- PMID:26228803 Bellanger C et al. 2015. [Nager syndrome associated with tetralogy of Fallot: A frequent association?]. https://pubmed.ncbi.nlm.nih.gov/26228803/ evidence: citations/bellanger-2015-nager-tetralogy-fallot.md
- PMID:26527228 Bozatlıoğlu et al. 2015. Dental Management of a Patient with Nager Acrofacial Dysostosis.. https://pubmed.ncbi.nlm.nih.gov/26527228/ evidence: citations/bozatlioglu-2015-dental-nager.md
- PMID:26679067 Lund et al. 2016. Prenatal diagnosis of Nager syndrome in a 12-week-old fetus with a whole gene deletion of SF3B4 by chromosomal microarray.. https://pubmed.ncbi.nlm.nih.gov/26679067/ evidence: citations/lund-2016-prenatal-nager-sf3b4-whole-gene-deletion.md
- PMID:26874011 Devotta, Arun et al. 2016. Sf3b4-depleted Xenopus embryos: A model to study the pathogenesis of craniofacial  defects in Nager syndrome.. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=26874011&rettype=medline&retmode=text evidence: citations/devotta-2016-sf3b4-depleted-xenopus.md
- PMID:27171953 chummun et al. 2016. The Craniofacial and Upper Limb Management of Nager Syndrome.. https://pubmed.ncbi.nlm.nih.gov/27171953/ evidence: citations/chummun-2016-craniofacial-upper-limb-management.md
- PMID:27622494 Marques F et al. 2016. Altered mRNA Splicing, Chondrocyte Gene Expression and Abnormal Skeletal Development due to SF3B4 Mutations in Rodriguez Acrofacial Dysostosis.. https://pubmed.ncbi.nlm.nih.gov/27622494/ evidence: citations/marques-2016-sf3b4-rodriguez-splicing.md
- PMID:27642715 Irving et al. 2016. Rodriguez acrofacial dysostosis is caused by apparently de novo heterozygous mutations in the SF3B4 gene.. https://pubmed.ncbi.nlm.nih.gov/27642715/ evidence: citations/irving-2016-rodriguez-acrofacial-sf3b4-de-novo.md
- PMID:27720643 Cretu C et al. et al. 2016. Molecular Architecture of SF3b and Structural Consequences of Its Cancer-Related Mutations.. https://pubmed.ncbi.nlm.nih.gov/27720643/ evidence: citations/cretu-2016-molecular-architecture-sf3b.md
- PMID:27862552 Kuwasako K et al. et al. 2017. Solution structure of the first RNA recognition motif domain of human spliceosomal protein SF3b49 and its mode of interaction with a SF3b145 fragment.. https://pubmed.ncbi.nlm.nih.gov/27862552/ evidence: citations/kuwasako-2017-rrm-sf3b49-sf3b145.md
- PMID:27966544 Cassina et al. 2017. A synonymous splicing mutation in the SF3B4 gene segregates in a family with highly variable Nager syndrome.. https://pubmed.ncbi.nlm.nih.gov/27966544/ evidence: citations/cassina-2017-synonymous-splicing-sf3b4-family.md
- PMID:28688869 Wu et al. 2017. Ankylosis of temporomandibular joints after mandibular distraction osteogenesis in patients with Nager syndrome: Report of two cases and literature review.. https://pubmed.ncbi.nlm.nih.gov/28688869/ evidence: citations/wu-2017-tmj-ankylosis-nager.md
- PMID:28833556 Melnik 2018. Overexpression of p53 explains isotretinoin's teratogenicity. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=28833556&rettype=xml evidence: citations/melnik-2018-p53-isotretinoin-teratogenicity.md
- PMID:29308367 Mondal et al. 2017. Retinoic Acid Embryopathy. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMC5752814&rettype=xml evidence: citations/mondal-2017-retinoic-acid-embryopathy.md
- PMID:29381611 biskup et al. 2018. Decannulation and Airway Outcomes With Maxillomandibular Distraction in Treacher Collins and Nager Syndrome.. https://pubmed.ncbi.nlm.nih.gov/29381611/ evidence: citations/biskup-2018-decannulation-maxillomandibular-distraction.md
- PMID:29916980 simpson et al. 2018. Modified Lefort Distraction Osteogenesis for the Treatment of Nager Syndrome-Associated Midface Hypoplasia: Technique and Review.. https://pubmed.ncbi.nlm.nih.gov/29916980/ evidence: citations/simpson-2018-modified-lefort-distraction-midface.md
- PMID:31235977 Hayata et al. 2019. A Case of Nager Syndrome Diagnosed Before Birth.. https://pubmed.ncbi.nlm.nih.gov/31235977/ evidence: citations/hayata-2019-nager-syndrome-diagnosed-before-birth.md
- PMID:31900962 Yamada, Takahiko et al. 2020. Heterozygous mutation of the splicing factor Sf3b4 affects development of the  axial skeleton and forebrain in mouse.. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=31900962&rettype=medline&retmode=text evidence: citations/yamada-2020-heterozygous-mutation-sf3b4.md
- PMID:32185046 Drozniewska et al. 2020. Second-trimester prenatal diagnosis of Nager syndrome with a deletion including SF3B4 detected by chromosomal microarray.. https://pubmed.ncbi.nlm.nih.gov/32185046/ evidence: citations/drozniewska-2020-second-trimester-prenatal-nager.md
- PMID:32315467 Beauchamp MC et al. 2020. Spliceosomopathies and neurocristopathies: Two sides of the same coin?. https://pubmed.ncbi.nlm.nih.gov/32315467/ evidence: citations/beauchamp-2020-spliceosomopathies-neurocristopathies.md
- PMID:32494006 Zhang Z et al. et al. 2020. Molecular architecture of the human 17S U2 snRNP.. https://pubmed.ncbi.nlm.nih.gov/32494006/ evidence: citations/zhang-2020-molecular-architecture-17s-u2.md
- PMID:32537850 Zhao et al. 2020. Broad-spectrum next-generation sequencing-based diagnosis of a case of Nager syndrome.. https://pubmed.ncbi.nlm.nih.gov/32537850/ evidence: citations/zhao-2020-broad-spectrum-ngs-nager.md
- PMID:33559401 Cadieux-Dion M et al. 2021. Nager syndrome in patient lacking acrofacial dysostosis: Expanding the phenotypic spectrum of SF3B4-related disease.. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=33559401&retmode=xml evidence: citations/cadieux-dion-2021-nager-without-acrofacial.md
- PMID:33864777 maharana et al. 2021. Molecular mechanisms of hearing loss in Nager syndrome.. https://pubmed.ncbi.nlm.nih.gov/33864777/ evidence: citations/maharana-2021-molecular-hearing-loss.md
- PMID:3472688 meyerson et al. 1987. Nager syndrome: an update of speech and hearing characteristics.. https://pubmed.ncbi.nlm.nih.gov/3472688/ evidence: citations/meyerson-1987-speech-hearing-characteristics.md
- PMID:35028595 Yazhini et al. 2021. Rewards of divergence in sequences, 3-D structures and dynamics of yeast and human spliceosome SF3b complexes.. https://pubmed.ncbi.nlm.nih.gov/35028595/ evidence: citations/yazhini-2021-sf3b-yeast-human-structure.md
- PMID:35331022 Ulhaq et al. 2023. SF3B4 Frameshift Variants Represented a More Severe Clinical Manifestation in Nager Syndrome.. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=35331022&retmode=xml evidence: citations/ulhaq-2023-sf3b4-frameshift-severe-nager.md
- PMID:35893124 Park BY et al. 2022. The Core Splicing Factors EFTUD2, SNRPB and TXNL4A Are Essential for Neural Crest and Craniofacial Development.. https://pubmed.ncbi.nlm.nih.gov/35893124/ evidence: citations/park-2022-eftud2-snrpb-txnl4a-xenopus.md
- PMID:37167859 Kumar, Shruti et al. 2023. Sf3b4 regulates chromatin remodeler splicing and Hox expression.. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=37167859&rettype=medline&retmode=text evidence: citations/kumar-2023-sf3b4-chromatin-remodeler-hox.md
- PMID:37263342 Ulhaq, Zulvikar Syambani et al. 2023. Dysregulation of Spliceosomes Complex Induces Retinitis Pigmentosa-Like  Characteristics in sf3b4-Depleted Zebrafish.. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=37263342&rettype=medline&retmode=text evidence: citations/zebrafish-2023-sf3b4-retinitis-pigmentosa-like.md
- PMID:38254920 Marszałek-Kruk BA et al. 2023. Children with Rare Nager Syndrome-Literature Review, Clinical and Physiotherapeutic Management.. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=38254920&retmode=xml evidence: citations/marszalek-kruk-2023-children-nager-review.md
- PMID:38311285 Ulhaq et al. 2024. Transcriptome alterations in sf3b4-depleted zebrafish: Insights into cataract formation in retinitis pigmentosa model.. https://pubmed.ncbi.nlm.nih.gov/38311285/ evidence: citations/ulhaq-2024-sf3b4-cataract-transcriptome.md
- PMID:38352410 Griffin, Casey et al. 2024. Sf3b4 mutation in Xenopus tropicalis causes RNA splicing defects followed by  massive gene dysregulation that disrupt cranial neural crest development.. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=38352410&rettype=medline&retmode=text evidence: citations/griffin-2024-sf3b4-xenopus-tropicalis-mutant.md
- PMID:38508476 Ulhaq et al. 2024. Transcriptomic analysis reveals mitochondrial dysfunction in the pathogenesis of Nager syndrome in sf3b4-depleted zebrafish.. https://pubmed.ncbi.nlm.nih.gov/38508476/ evidence: citations/ulhaq-2024-mitochondrial-dysfunction-sf3b4-zebrafish.md
- PMID:39288852 Ulhaq, Zulvikar Syambani et al. 2024. Fgf8 contributes to the pathogenesis of Nager syndrome.. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=39288852&rettype=medline&retmode=text evidence: citations/fgf8-2024-nager-syndrome.md
- PMID:39292749 Kumar S et al. 2024. Etiology of craniofacial and cardiac malformations in a mouse model of SF3B4-related syndromes.. https://pubmed.ncbi.nlm.nih.gov/39292749/ evidence: citations/kumar-2024-sf3b4-mouse-neural-crest.md
- PMID:39494782 Hoshino et al. 2024. Pharmacological Inhibition of the Spliceosome SF3b Complex by Pladienolide-B Elicits Craniofacial Developmental Defects in Mouse and Zebrafish. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=39494782&rettype=xml evidence: citations/hoshino-2024-pladienolide-b-mouse-zebrafish.md
- PMID:40047147 Griffin, Casey et al. 2025. Human stem cell model of neural crest cell differentiation reveals a requirement  of SF3B4 in survival, maintenance, and differentiation.. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=40047147&rettype=medline&retmode=text evidence: citations/human-stem-cell-2025-sf3b4-neural-crest.md
- PMID:40126363 Griffin, Casey et al. 2025. Deletion of sf3b4 causes splicing defects and gene dysregulation that disrupt  craniofacial development and survival.. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=40126363&rettype=medline&retmode=text evidence: citations/griffin-2025-deletion-sf3b4-craniofacial.md
- PMID:40280475 wenger et al. 2025. Management and Outcomes of Neonates with Treacher Collins and Nager Syndromes.. https://pubmed.ncbi.nlm.nih.gov/40280475/ evidence: citations/wenger-2025-neonates-treacher-collins-nager.md
- PMID:40387849 van Roey et al. 2025. Unveiling the Phenotypic Spectrum of Miller Syndrome: A Systematic Review.. https://pubmed.ncbi.nlm.nih.gov/40387849/ evidence: citations/van-roey-2025-miller-syndrome-phenotypic-spectrum.md
- PMID:40820387 Gonzalez JA et al. 2025. PTBP3 Associated With 9q32 Locus Is a Candidate Gene for Nager Syndrome.. https://pubmed.ncbi.nlm.nih.gov/40820387/ evidence: citations/gonzalez-2025-ptbp3-9q32-candidate.md
- PMID:41667381 Qin, Jingru et al. 2026. Nager Syndrome Revisited: Integrating In Vivo and In Vitro Models to Decipher  SF3B4-Dependent Tissue Coordination.. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=41667381&rettype=medline&retmode=text evidence: citations/qin-2026-nager-syndrome-revisited.md
- PMID:6881198 Halal F et al. 1983. Acrofacial dysostosis (Nager syndrome): synopsis and report of a new case.. https://pubmed.ncbi.nlm.nih.gov/6881198/ evidence: citations/halal-1983-acrofacial-dysostosis-synopsis.md
- PMID:7958871 Champion-Arnaud P, Reed R et al. 1994. The prespliceosome components SAP 49 and SAP 145 interact in a complex implicated in tethering U2 snRNP to the branch site.. https://pubmed.ncbi.nlm.nih.gov/7958871/ evidence: citations/champion-arnaud-1994-sap49-sap145.md
- gnomAD:SF3B4 gnomAD 2026. gnomAD gene constraint for SF3B4 (GRCh38). https://gnomad.broadinstitute.org/api evidence: citations/gnomad-2026-sf3b4-constraint.md


## Artifacts

- [PLAN.md](Nager_Acrofacial_Dysostosis-deep-research-claude_managed_artifacts/PLAN.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 67 |
| Resolved | 67 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 155 |
| Quoted claims found in source | 146 |
| Quoted claims **not** found in source | 9 |
| References weighed for topical relevance | 67 |
| On topic | 42 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:33864777` *(abstract only)*: "approximately 45% of all patients (63/140) exhibit hearing loss"
  - closest text in source: "Animal model of Nager syndrome indicates that upon Sf3b4 knockdown cranial neural crest progenitors are depleted, which may account for the conductive hearing loss in these patients"
- `PMID:33864777` *(abstract only)*: "presumably underestimated"
  - Text part not found as substring: 'presumably underestimated' (note: only abstract available for PMID:33864777, full text may contain this excerpt)
- `PMID:38254920` *(abstract only)*: "No cases of intellectual disability are described."
  - closest text in source: "In our study, we describe eight patients of different ages with various cases of Nager syndrome"
- `PMID:38254920` *(abstract only)*: "a clear correlation between the pathogenic variant and particular phenotype of patients had been missing"
  - closest text in source: "The majority of the described causes of Nager syndrome include pathogenic variants in the SF3B4 gene, which encodes a component of the spliceosome; therefore, the syndrome belongs to the spliceosomopathy group of diseases"
- `PMID:33864777` *(abstract only)*: "approximately 45% of all patients (63/140)"
  - closest text in source: "Animal model of Nager syndrome indicates that upon Sf3b4 knockdown cranial neural crest progenitors are depleted, which may account for the conductive hearing loss in these patients"
- `PMID:33864777` *(abstract only)*: "presumably underestimated"
  - Text part not found as substring: 'presumably underestimated' (note: only abstract available for PMID:33864777, full text may contain this excerpt)
- `PMID:33864777` *(abstract only)*: "often have abnormalities of the external ear, auditory canal and middle ear ossicles, which contribute to conductive hearing loss"
  - closest text in source: "Conductive hearing loss is due to defective middle ear ossicles, which are neural crest derived, while sensorineural hearing loss typically results from defective inner ear or vestibulocochlear nerve, which are both derived from the otic placode"
- `PMID:38254920` *(abstract only)*: "only 10 of them have been indicated prenatally."
  - Text part not found as substring: 'only 10 of them have been indicated prenatally.' (note: only abstract available for PMID:38254920, full text may contain this excerpt)
- `PMID:38254920` *(abstract only)*: "No cases of intellectual disability are described."
  - closest text in source: "In our study, we describe eight patients of different ages with various cases of Nager syndrome"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 93 |
| Resolved | 77 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 16 |
| Terms whose name was checked | 46 |
| Terms named correctly | 30 |
| Terms named as a **different** term | 6 |
| Terms whose name is worth a second look | 10 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0007943` (13 mentions) - the report calls it "Nager acrofacial dysostosis", "Disease (MONDO)", "ontology record", "acrofacial dysostosis 1, Nager type", "Full alternative names: "acrofacial dysostosis 1, Nager type", "split hand deformity-mandibulofacial dysostosis"; MONDO calls it **Nager acrofacial dysostosis**
- `HP:0000625` (1 mention) - the report calls it "suggested only; no confident term for absent lashes"; HP calls it **Eyelid coloboma**
- `HP:0000377` (1 mention) - the report calls it "suggested"; HP calls it **Abnormal pinna morphology**
- `HP:0000365` (2 mentions) - the report calls it "Hearing loss, any type (symptom/laboratory: audiometry)", "Hearing impairment"; HP calls it **Hearing impairment**
- `HP:0009942` (1 mention) - the report calls it "suggested"; HP calls it **Duplication of thumb phalanx**
- `HP:0001841` (1 mention) - the report calls it "suggested"; HP calls it **Preaxial foot polydactyly**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000347` (2 mentions) - the report calls it "Micrognathia (sign)", "Micrognathia"; HP calls it **Micrognathia**
- `HP:0000494` (2 mentions) - the report calls it "Downslanting palpebral fissures (sign)", "Downslanted palpebral fissures"; HP calls it **Downslanted palpebral fissures**, and lists "Downslanting palpebral fissures" among its other names
- `HP:0000175` (2 mentions) - the report calls it "Cleft palate (sign)", "Cleft palate"; HP calls it **Cleft palate**
- `HP:0000413` (2 mentions) - the report calls it "External auditory canal atresia (sign)", "Atresia of the external auditory canal"; HP calls it **Atresia of the external auditory canal**, and lists "External auditory canal atresia" among its other names
- `HP:0002870` (1 mention) - the report calls it "Obstructive sleep apnoea (symptom)"; HP calls it **Obstructive sleep apnea**, and lists "Obstructive sleep apnoea" among its other names
- `HP:0011968` (1 mention) - the report calls it "Feeding difficulty (symptom)"; HP calls it **Feeding difficulties**
- `HP:0002974` (1 mention) - the report calls it "Proximal radioulnar synostosis (sign)"; HP calls it **Radioulnar synostosis**
- `HP:0001636` (1 mention) - the report calls it "Tetralogy of Fallot / cardiac defect (sign)"; HP calls it **Tetralogy of Fallot**
- `HP:0000750` (2 mentions) - the report calls it "Delayed speech/language (symptom)", "Delayed speech and language development"; HP calls it **Delayed speech and language development**
- `CL:0000333` (2 mentions) - the report calls it "CL: neural crest cell"; CL calls it **migratory neural crest cell**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0007943` - called "Nager acrofacial dysostosis", "Disease (MONDO)", "ontology record", "acrofacial dysostosis 1, Nager type", "Full alternative names: "acrofacial dysostosis 1, Nager type", "split hand deformity-mandibulofacial dysostosis"
- `ORPHA:245` - called "typology: malformation syndrome", "database", "Nager syndrome", "Orphanet preferred term: "Nager syndrome", "Nager acrofacial dysostosis", "Mandibulofacial dysostosis with preaxial limb anomalies", "Occasional (29-5%)", "Very frequent (99-80%)", "Frequent (79-30%)", "mandibulofacial dystosis (malar hypoplasia, micrognathia, external ear malformations) and variable preaxial limb defects"
- `UniProt:Q15427` - called "database", "Component of the 17S U2 SnRNP complex of the spliceosome"
- `HP:0000347` - called "Micrognathia (sign)", "Micrognathia"
- `HP:0000494` - called "Downslanting palpebral fissures (sign)", "Downslanted palpebral fissures"
- `HP:0000175` - called "Cleft palate (sign)", "Cleft palate"
- `HP:0000413` - called "External auditory canal atresia (sign)", "Atresia of the external auditory canal"
- `HP:0000365` - called "Hearing loss, any type (symptom/laboratory: audiometry)", "Hearing impairment"
- `HP:0000750` - called "Delayed speech/language (symptom)", "Delayed speech and language development"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `GARD`, `NCBIGene`, `UniProt`, `MIM`.
