---
provider: claude_managed
model: claude-opus-5-5
cached: false
start_time: '2026-12-03T14:19:45.032312'
end_time: '2026-12-03T14:43:48.192722'
duration_seconds: 1443.16
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CLCN2-Related Leukoencephalopathy
  mondo_id: MONDO:0014292
  category: Mendelian
  causal_genes: CLCN2
  omim_id: OMIM:615651
  synonyms: LKPAT; CC2L; leukoencephalopathy with ataxia; ClC-2 chloride channel deficiency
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
  session_id: sesn_01Xxvjd5tWuXQnjZLrN9EJ5W
  agent_id: agent_014QKnt2c3fVQLMzhikgFBPw
  agent_version: 1
  environment_id: env_01TXnfP2yEnQ4mfZYM9Jft1X
  retriever_model: claude-haiku-5-5
  writer_model: claude-sonnet-5-5
  stop_reason: end_turn
  outcome_result: satisfied
  workflow_runs: 3
  tool_calls: 48
  outcome_iterations: 1
  grader_explanation: "An independent grader found all criteria met:\n\n- Research\
    \ report rubric (evidence, traceable/aligned citations, relevance, structure,\
    \ coverage) (met): Inspected REPORT.md (744 lines), PLAN.md, and 68 evidence files\
    \ plus findings cards in citations/. Evidence: sampled bodies (Depienne 2013 abstract,\
    \ GeneReviews, Goppner 2021 full text, Fu 2021, OMIM excerpt, ClinVar raw esearch\
    \ JSON, gnomAD API extract, OMIA record) are retrieved source text, and identifiers\
    \ match the source_url values. Traceability: a script pulled 67 distinct identifiers\
    \ from the report body. All but one appear in an evidence file's identifiers.\
    \ The exception is OMIA:002130-94885, which is mentioned in the text, attributed\
    \ to the OMIA:002927 file and present in that file's body, so this is minor. All\
    \ 169 bracket-cited quotations were found word for word in the cited evidence\
    \ files. A spot-check of a bracketed quote in the OMIA corn-snake file also matched.\
    \ Alignment: spot checks were accurate. They covered 17-AAG raising total and\
    \ surface levels of mutants (Fu), A500V/G503R reduced total protein, Sertoli/RPE-specific\
    \ knockouts (Goppner), photoreceptor degeneration P10\u2013P30 (Bosl), the 62.2%\
    \ consanguinity and 64.6% adult-onset figures (Yu), and the 17-year MRI case (Ohira).\
    \ The report keeps claims hedged: inferred steps are labelled, and the Almasoudi\
    \ SPG56 confound and the epilepsy retraction are flagged. It states disagreements\
    \ explicitly: male fertility (Yu vs Orimo), patient counts (6/31/49), Ben Mohamed's\
    \ lack of ADC restriction, and the heterozygous mouse discordance. Structure:\
    \ it follows the 15 sections the template mandates and opens with an introduction\
    \ that states scope and interpretation and summarises the main findings. Section\
    \ 6 opens with a numbered causal chain with branches. Ontology suggestions are\
    \ present and marked as suggestions. It has an Open Questions section and a References\
    \ section with one line per source giving identifier, citation and evidence file.\
    \ Coverage: I sampled 12 findings cards (Gait\xE1n-Pe\xF1as, Blanz, Abreu, Ma,\
    \ Orimo, Hanke-Gogokhia, Perez-Rius, Sasaki, Yang, Ohira, Zeydan, Yu). Their key\
    \ findings appear in the report, including the Asia 41% figure, the 34.4% frameshift\
    \ share, AK-42/S162, MCT1 rescue, clcn2c, calcifications, the LMNB1/PMLD differential,\
    \ seizure thresholds, MRI findings disappearing on follow-up, and the GlialCAM\
    \ junction rescue. All 12 PLAN sub-questions are addressed, and gaps (epidemiology,\
    \ QoL, omics, natural animal disease) are explicitly set aside with reasons. Minor\
    \ weaknesses: some subsections lean on bullet lists, which the template's format\
    \ permits, and there is the single unevidenced OMIA secondary ID."
  input_tokens: 930
  output_tokens: 628113
  cache_read_input_tokens: 21470485
  web_search_requests: 27
  web_fetch_requests: 0
  list_cost_usd: 6.65
  active_seconds: 4174.883000000001
  evidence_check:
    evidence_files: 69
    cited_identifiers: 121
    cited_without_evidence: []
    quotes_checked: 159
    quotes_anchored: 159
    unanchored_quotes: []
  repair_rounds: 1
  repair_history:
  - evidence_files: 0
    cited_identifiers: 121
    cited_without_evidence:
    - DOI:10.1002/acn3.405
    - DOI:10.1002/ccr3.6737
    - DOI:10.1002/humu.20876
    - DOI:10.1002/mdc3.13783
    - DOI:10.1007/s00247-022-05577-3
    - DOI:10.1007/s00424-014-1614-z
    - DOI:10.1007/s13311-020-00865-y
    - DOI:10.1007/s13760-026-03072-2
    - DOI:10.1016/S1474-4422(13)70053-X
    - DOI:10.1016/j.braindev.2018.07.011
    - DOI:10.1016/j.braindev.2020.02.008
    - DOI:10.1016/j.braindev.2025.104404
    - DOI:10.1016/j.jns.2025.123486
    - DOI:10.1016/j.neuron.2011.12.039
    - DOI:10.1016/j.parkreldis.2015.02.013
    - DOI:10.1016/j.parkreldis.2025.107918
    - DOI:10.1016/j.prdoa.2023.100189
    - DOI:10.1038/ncomms4475
    - DOI:10.1038/ng0909-1043
    - DOI:10.1038/ng1121
    - DOI:10.1038/s41380-025-03159-x
    - DOI:10.1038/s41467-023-39218-6
    - DOI:10.1038/s41588-018-0048-5
    - DOI:10.1038/s41588-018-0053-8
    - DOI:10.1074/jbc.RA120.016031
    - DOI:10.1089/gtmb.2009.0148
    - DOI:10.1093/braincomms/fcad273
    - DOI:10.1093/emboj/20.6.1289
    - DOI:10.1096/fj.202100349R
    - DOI:10.1113/JP275087
    - DOI:10.1124/molpharm.122.000542
    - DOI:10.1136/jnnp-2016-315525
    - DOI:10.1159/000478089
    - DOI:10.1167/iovs.09-4887
    - DOI:10.1186/s12883-019-1390-7
    - DOI:10.1186/s12883-024-03823-9
    - DOI:10.1186/s12883-024-03919-2
    - DOI:10.1212/WNL.0000000000000812
    - DOI:10.1212/WNL.0000000000209702
    - DOI:10.1212/WNL.0000000000214320
    - DOI:10.14802/jmd.25268
    - DOI:10.1523/JNEUROSCI.0338-07.2007
    - DOI:10.3389/fgene.2023.1278961
    - DOI:10.3389/fgene.2026.1761205
    - DOI:10.3389/fneur.2023.1253398
    - DOI:10.3390/ijms22115859
    - DOI:10.3760/cma.j.cn511374-20241014-00533
    - DOI:10.7759/cureus.61716
    - PMC:PMC10256776
    - PMC:PMC10354607
    - PMC:PMC10622957
    - PMC:PMC10763528
    - PMC:PMC11225226
    - PMC:PMC11373513
    - PMC:PMC11520155
    - PMC:PMC12615013
    - PMC:PMC12975440
    - PMC:PMC13175726
    - PMC:PMC3334819
    - PMC:PMC4331234
    - PMC:PMC5018207
    - PMC:PMC5497535
    - PMC:PMC5685823
    - PMC:PMC6617604
    - PMC:PMC6672451
    - PMC:PMC7851290
    - PMC:PMC7949093
    - PMC:PMC8197790
    - PMC:PMC8252757
    - PMC:PMC9792646
    - PMC:PMC9984871
    - PMID:11250895
    - PMID:12612585
    - PMID:17567819
    - PMID:19191339
    - PMID:19710717
    - PMID:20071672
    - PMID:20187760
    - PMID:20301707
    - PMID:22405205
    - PMID:23707145
    - PMID:24647135
    - PMID:25128180
    - PMID:25236920
    - PMID:25745790
    - PMID:26539602
    - PMID:28473625
    - PMID:28695146
    - PMID:28746943
    - PMID:28905383
    - PMID:29403011
    - PMID:29403012
    - PMID:30077506
    - PMID:31291907
    - PMID:32173090
    - PMID:32372403
    - PMID:33187987
    - PMID:34070744
    - PMID:34085737
    - PMID:35680165
    - PMID:36565320
    - PMID:36583195
    - PMID:36879630
    - PMID:37296152
    - PMID:37476307
    - PMID:37928140
    - PMID:38028614
    - PMID:38173802
    - PMID:38975464
    - PMID:39074340
    - PMID:39232641
    - PMID:39443882
    - PMID:39779341
    - PMID:40199115
    - PMID:40513384
    - PMID:40737881
    - PMID:40841755
    - PMID:41232062
    - PMID:41320903
    - PMID:41822756
    - PMID:42020641
    quotes_checked: 159
    quotes_anchored: 0
citation_count: 64
reference_validation:
  total_references: 121
  verified: 120
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.008
  quotes_checked: 145
  quotes_valid: 105
  quotes_unsupported: 40
  unsupported_quote_references:
  - PMID:38173802
  - PMID:39443882
  - PMID:36583195
  - PMID:41822756
  - PMID:33187987
  - PMID:34085737
  - PMID:34070744
  - PMID:20301707
  quotes_not_checkable: 14
  relevance_assessed: 120
  on_topic: 47
  unresolved_references:
  - DOI:10.3760/cma.j.cn511374-20241014-00533
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 72
  verified: 58
  not_found: 0
  obsolete: 1
  unverifiable: 13
  confabulation_rate: 0.0
  labels_checked: 32
  labels_matching: 23
  labels_mismatched: 6
  mislabelled_terms:
  - term_id: MONDO:0014292
    reported_labels:
    - LKPAT
    - MONDO ontology
    ontology_label: leukoencephalopathy with mild cerebellar ataxia and white matter
      edema
  - term_id: MeSH:D056784
    reported_labels:
    - NLM MeSH
    ontology_label: bevonium
  - term_id: MedGen:1638681
    reported_labels:
    - CC2L
    ontology_label: Acute abdomen
  - term_id: CL:0000127
    reported_labels:
    - astrocyte
    - Astrocyte (perivascular, end-foot)
    ontology_label: astrocyte
  - term_id: UBERON:0002025
    reported_labels:
    - internal capsule of telencephalon
    ontology_label: stratum basale of epidermis
  - term_id: UBERON:0002240
    reported_labels:
    - spinal cord, mouse white-matter vacuolation
    ontology_label: spinal cord
  labels_variant: 3
  obsolete_terms:
  - term_id: GO:0030104
    ontology_label: obsolete water homeostasis
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - NCBIGene
  - UMLS
  - UniProt
  - OMIA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  claude_managed: 1
artifacts:
- filename: PLAN.md
  path: CLCN2-Related_Leukoencephalopathy-deep-research-claude_managed_artifacts/PLAN.md
  media_type: text/plain
  source: claude_managed
  data_storage_id: file_018HJR42vqaH3s24i1WLAiDp
  description: null
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CLCN2-Related Leukoencephalopathy
- **MONDO ID:** MONDO:0014292 (if available)
- **Causal gene(s):** CLCN2
- **OMIM:** OMIM:615651
- **Synonyms:** LKPAT; CC2L; leukoencephalopathy with ataxia; ClC-2 chloride channel deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CLCN2-Related Leukoencephalopathy** covering all of the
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

# CLCN2-Related Leukoencephalopathy [MONDO:0014292; OMIM:615651]: A Disease Knowledge-Base Review

## Introduction

**Scope and interpretation.** This review covers CLCN2-related leukoencephalopathy (leukoencephalopathy with ataxia, LKPAT; CC2L; MONDO:0014292; OMIM:615651). It is an autosomal recessive white-matter disorder caused by biallelic loss-of-function variants in **CLCN2**, the gene for the voltage-gated chloride channel ClC-2 (HGNC:2020; NCBI Gene 1181; UniProt P51788; chromosome 3q27.1). The research template asked for 15 disease characteristics, and the report follows them in order.

Two other conditions are easy to confuse with this one, so they appear only as allelic disorders, mechanism partners or differential diagnoses:
- **Familial hyperaldosteronism type II.** This is caused by *gain-of-function* CLCN2 variants.
- **Megalencephalic leukoencephalopathy with subcortical cysts (MLC).** This is caused by MLC1 or GLIALCAM variants.

The synonym 'ClC-2 chloride channel deficiency' in the request was not found as a formal synonym in any retrieved resource. Throughout the report, every claim is cited to an evidence file in `citations/`. Quotations are copied verbatim from those sources. Ontology IDs (HPO, GO, CL, UBERON, CHEBI, NCIT) that do not come from a cited source are marked as suggestions.

**What the review found.**

*Clinical picture.*
- The disease is ultra-rare. Orphanet gives a prevalence class of <1/1,000,000 [ORPHA:363540].
- Published counts of reported patients differ: 6 patients (the original OMIM/Orphanet case base), 31 individuals from 30 families (GeneReviews) [PMID:26539602], and 49 patients (a 2026 literature review) [PMID:41822756].
- The core phenotype is mild cerebellar ataxia. Other features vary widely: headache, cognitive impairment, visual-field defects or chorioretinopathy, seizures, spastic paraplegia and paroxysmal dyskinesias, and male infertility in some men.
- Some people with biallelic variants are subclinical, with MRI changes but no symptoms [PMID:28473625; PMID:25128180].
- Onset ranges from 6 months to 62 years, and about two-thirds of patients have adult onset [PMID:38173802; PMID:41822756].
- The course is usually stable or very slowly progressive. One patient had 17 years of MRI follow-up with almost unchanged lesions [PMID:39443882].

*Diagnosis.*
- The MRI pattern is the main diagnostic clue. It shows T2 hyperintensity, often with restricted diffusion, in the posterior limbs of the internal capsules, the cerebral peduncles, the middle cerebellar peduncles and the cerebral white matter [PMID:23707145; PMID:38173802].
- Diffusion changes are more diffuse in children than in adults.
- Diagnosis is confirmed by finding biallelic CLCN2 variants, usually by exome sequencing or a leukodystrophy panel [PMID:26539602].

*Genetics and populations.*
- Reported variants are truncating (nonsense, frameshift, splice) and missense.
- Two variants are concentrated in particular populations: p.Trp570Ter in Brazil [PMID:38173802] and c.61dupC (p.Leu21Profs*27) in Japan [PMID:40199115].
- Consanguinity is common (62.2% in one review) [PMID:41822756].

*Mechanism.*
- ClC-2 is expressed in astrocyte end-feet and oligodendrocytes, where it forms a complex with GlialCAM and MLC1 [PMID:23707145; PMID:22405205; PMID:24647135].
- Loss of ClC-2 is thought to disturb glial ion and water homeostasis, causing intramyelinic oedema. This is shown as myelin vacuolation in knockout mice and inferred from MRI in patients [PMID:17567819; PMID:23707145].
- In mice, the retinal and testicular degeneration comes from loss of ClC-2 in RPE cells and Sertoli cells respectively [PMID:33187987].
- More recent mouse and hiPSC work suggests that astrocytic ClC-2 loss impairs the oligodendrocyte lineage through SPP1–CD44 signalling [PMID:40841755].

*Treatment.*
- No disease-modifying therapy or disease-specific clinical trial exists, and management is supportive.
- Preclinical leads are an Hsp90 inhibitor (17-AAG), which raised levels of mutant channel in cells, the astrocytic SPP1–CD44 axis, and AAV gene-therapy precedents from MLC [PMID:34070744; PMID:40841755; PMID:32372403].

*Evidence not found.* Several template items have no evidence:
- incidence, carrier frequency, survival and quality-of-life data
- environmental or infectious causes
- epigenetic and omics profiles
- naturally occurring animal disease

Each section says so explicitly.

## 1. Disease Information

### Overview

CLCN2-related leukoencephalopathy (CC2L; leukoencephalopathy with ataxia, LKPAT) is an autosomal recessive white-matter disease caused by biallelic loss-of-function variants in the gene *CLCN2* (HGNC:2020; 3q27.1), which encodes a voltage-gated chloride channel (ClC-2) [HGNC:2020] [NCBIGene:1181]. A 2025 Japanese series states it plainly: "Biallelic loss-of-function variants in CLCN2 lead to CLCN2-related leukoencephalopathy (CC2L), also called leukoencephalopathy with ataxia (LKPAT)." [PMID:40199115]. OMIM defines LKPAT as "caused by homozygous or compound heterozygous mutation in the CLCN2 gene (600570) on chromosome 3q27." [OMIM:615651]. GeneReviews characterises it as "nonspecific neurologic findings, mild visual impairment from chorioretinopathy or optic atrophy, male infertility, and characteristic findings on brain MRI." [PMID:26539602]. Orphanet's definition adds a "specific pattern of white matter abnormalities on brain imaging" with mild ataxia, headaches, learning difficulties and "cases of male infertility" [ORPHA:363540]. The disease is not the gain-of-function *CLCN2* disorder familial hyperaldosteronism type II, nor MLC1/GLIALCAM megalencephalic leukoencephalopathy; these are discussed elsewhere only as allelic disorders or differentials. ClinVar nonetheless files familial hyperaldosteronism type II as a trait on 16 of 88 pathogenic or likely pathogenic CLCN2 records, against 22 for the leukoencephalopathy trait (retriever tally of database records, not patients) [NCBIGene:1181].

### Key identifiers

| Resource | Identifier / label | Source and notes |
|---|---|---|
| OMIM (phenotype) | 615651, leukoencephalopathy with ataxia (LKPAT) | [OMIM:615651]; gene entry OMIM:600570 [OMIM:600570] |
| Orphanet | ORPHA:363540, "Leukoencephalopathy with mild cerebellar ataxia and white matter edema" | [ORPHA:363540]; Orphanet gives an exact mapping to OMIM 615651, MONDO:0014292 and UMLS C4554120 |
| MONDO | MONDO:0014292, "leukoencephalopathy with mild cerebellar ataxia and white matter edema" | [MONDO:0014292] |
| ICD-10 | E75.2 | [ORPHA:363540]; Orphanet-attributed code with an NTBT relation, so approximate, because the ICD code is broader than the Orphanet concept |
| ICD-11 | Not found | No ICD-11 code is on any card; the Orphanet record's ICD relation field names ICD-10/ICD-11 generically but gives only E75.2 |
| MeSH | No disease-specific descriptor found | The only related record is the parent descriptor Leukoencephalopathies, D056784 [MeSH:D056784], which has no CLCN2- or LKPAT-specific entry term |
| MedGen / UMLS | MedGen:1638681 / UMLS:C4554120, titled "CLCN2-related leukoencephalopathy" | [MedGen:1638681] [UMLS:C4554120] |
| SNOMED CT | 768663003, "CLCN2-related leukoencephalopathy" | Via the MedGen concept [MedGen:1638681] |
| NCIt | Concept exists, code not found | MedGen lists NCI names "CLCN2-Related Leukoencephalopathy", "Leukoencephalopathy with Ataxia" and "CC2L" [MedGen:1638681], but no NCIt code (C-number) is on the cards |
| Gene | CLCN2, HGNC:2020; NCBIGene:1181; UniProt P51788; MANE Select NM_004366.6 | [HGNC:2020] [NCBIGene:1181] [UniProt:P51788] |

### Synonyms and alternative names

MONDO lists related synonyms "leukoencephalopathy with ataxia" and "LKPAT" [MONDO:0014292]. Other names on the cards are CLCN2-related leukoencephalopathy and CC2L [PMID:26539602] [PMID:31291907], and leukoencephalopathy with mild cerebellar ataxia and white matter edema (the Orphanet and MONDO preferred label) [ORPHA:363540]. NCBI Gene carries LKPAT among aliases of the gene symbol, alongside other aliases of the gene (for example EJM6, EJM8, EGI11, FHII, HALD2) [NCBIGene:1181]. 'ClC-2 chloride channel deficiency' appears on none of the cards and is not a sourced synonym.

### Nature of the underlying information

The clinical content in this review comes from two kinds of source. Disease-level, aggregated resources are GeneReviews, OMIM, Orphanet, MONDO, MedGen and HPO annotation. Individual patient reports are case reports and series: for example 6 of 7 patients with biallelic variants in the original description [PMID:23707145], and 12 patients in a Brazilian, UK and German series [PMID:38173802]. The aggregated resources are themselves literature summaries. The HPO annotation of the OMIM/Orphanet disease rests on one 6-individual source [OMIM:615651], whereas GeneReviews summarises "31 individuals from 30 families" [PMID:26539602]. The NCBI Gene summary text does not mention leukoencephalopathy; it links *CLCN2* defects only to epilepsies [NCBIGene:1181].
## 2. Etiology

### Disease causal factors
CLCN2-related leukoencephalopathy (LKPAT/CC2L) is caused by biallelic loss-of-function variants in *CLCN2* (human clinical and in vitro evidence). The disease "is inherited in an autosomal recessive manner" [PMID:26539602], and one study states that "Biallelic loss-of-function variants in CLCN2 lead to CLCN2-related leukoencephalopathy (CC2L), also called leukoencephalopathy with ataxia (LKPAT)." [PMID:40199115]. The original series found homozygous or compound-heterozygous mutations in six patients and reported evidence that "the CLCN2 mutations result in loss of function of ClC-2" [PMID:23707145].

Mechanistic summary (detail is in Section 6): in heterologous expression, most patient mutants reduce channel function and impair plasma-membrane expression (in vitro; PMID:28905383). The disease is placed among disorders of brain ion and water homoeostasis "characterised by intramyelinic oedema" [PMID:23707145].

### Genetic risk factors
- **Causal variants.** Variants in both alleles are required. Reported alleles include nonsense, frameshift, splice and missense changes (tabulated in Section 4). In a literature review of 49 patients, 32 pathogenic variants were counted, and the authors state that "The consanguineous rate was 62.2% (28/45)." [PMID:41822756]. Another series states "Consanguinity was reported in most patients." [PMID:38173802]. Consanguinity is not required, though. A compound-heterozygous patient had one allele from each parent, and "Her parents were nonconsanguineous." [PMID:39443882].
- **Carriers.** Heterozygotes are asymptomatic and not at risk of developing the disorder [PMID:26539602]. When both parents are carriers, each sib has a 25% chance of being affected [PMID:26539602].
- **Susceptibility loci.** None is established for the leukoencephalopathy. Heterozygous *CLCN2* variants were once proposed as susceptibility factors for idiopathic generalized epilepsy. That original report [PMID:12612585] was retracted after re-examination found "several asymptomatic mutation carriers" [PMID:19710717]. A later study called the epilepsy involvement controversial and concluded these variants "alone are not sufficient to induce epilepsy" [PMID:19191339]. These findings should not be read as risk factors for LKPAT.
- **Modifier genes.** No modifier gene is established. One consanguineous Iraqi family had siblings homozygous for both *CLCN2* c.607G > T p.(Gly203Cys) (a variant of unknown significance) and *CYP2U1* c.947A > T p.(Asp316Val), "a known cause for SPG56" [PMID:36879630]. The phenotype (spastic paraplegia, ataxia, chorioretinopathy) could not be attributed to either gene alone, so this is a co-occurrence, not a demonstrated modifier effect.
- **Genotype–phenotype variability.** Six patients homozygous for p.Trp570Ter differed in age of onset and phenotype [PMID:38173802]. This suggests that unidentified genetic or other factors modify expression, but none has been identified.

### Environmental and demographic risk factors
- **Age.** In the 49-patient review, "The proportion of adult-onset LKPAT was 64.6% (31/48)." [PMID:41822756]. The original series had three adult-onset and four childhood-onset patients [PMID:23707145].
- **Sex.** The same review counted 21 male (42.9%) and 28 female (57.1%) patients [PMID:41822756]. This is a small literature sample and does not show a sex predisposition.
- **Family history.** Affected sibs and parental consanguinity are typical (above).
- **Trauma or fever.** None is established as a trigger. One patient showed "a clear temporal association" of worsening with trauma, but "It is not clear whether the trauma had any causal association" [PMID:38173802]. That paper notes that worsening after trauma is described in X-linked adrenoleucodystrophy; this is an analogy and not a CLCN2 finding [PMID:38173802]. A patient described in the literature had transient fever, headache and neck stiffness from aseptic meningitis (anecdotal; PMID:39443882). By analogy, vanishing white matter disease is "clinically often exacerbated by stressors such as fever and minor head trauma" [PMID:41232062], and minor head trauma can precipitate deterioration in MLC [PMID:20301707]. Neither is evidence for CLCN2 disease. The GeneReviews chapter retrieved for CLCN2 contains no statement on fever, trauma or other triggers [PMID:26539602].
- **Toxic exposure.** The index patient in one series had "no previous history of toxic exposure or other environmental factors" [PMID:38173802].

### Protective factors
No genetic or environmental protective factor is known from the cards. Heterozygous carriers are asymptomatic [PMID:26539602], but this is the absence of disease, not an identified protective factor.

### Gene–environment interactions
None established; no card reports one.

### Allelic disorders (not causes of LKPAT)
Gain-of-function heterozygous *CLCN2* variants (for example p.Gly24Asp and p.Arg172Gln) cause primary aldosteronism and are mechanistically distinct [PMID:29403012; PMID:29403011]. In 18 MLC patients without *MLC1* mutations, no pathogenic *CLCN2* change was found [PMID:20187760].
## 3. Phenotypes

No cohort in the cards provides systematic, prospectively collected frequencies. Denominators are small, and the series partly overlap with earlier reports. The figures below are therefore indicative. HPO IDs are suggestions, not curated mappings.

### 3.1 Summary table (human data unless stated)

| Phenotype (type) | Onset / severity / progression | Frequency and source | Suggested HPO |
|---|---|---|---|
| Cerebellar ataxia: gait, limb, action tremor (sign) | Mild; usually after normal early motor development; slow course | 6/6 limb ataxia, 2/6 gait ataxia [OMIM:615651]; 9/12 (75%) [PMID:38173802] | HP:0001251 Ataxia; HP:0002070 Limb ataxia; HP:0002066 Gait ataxia |
| Headache (symptom) | Intermittent, can be severe | 3/6 [OMIM:615651]; 2/12 [PMID:38173802] | HP:0002315 Headache |
| Cognitive impairment (sign) | Typically mild, rarely severe | 5/12 (42%) [PMID:38173802]; "some" [PMID:26539602] | HP:0100543 Cognitive impairment |
| Visual field defect, chorioretinopathy, optic neuropathy (sign) | Mild; blindness rare | 4/6 field defect, 2/6 optic neuropathy, 1/6 each retinoschisis, chorioretinal atrophy, choroidal neovascularisation [OMIM:615651]; 1/12 [PMID:38173802] | HP:0001123 Visual field defect; HP:0001138 Optic neuropathy; HP:0000533 Chorioretinal atrophy; HP:0000505 Visual impairment |
| Seizures (symptom) | Infantile to later onset | 0/6 [OMIM:615651]; 3/12 (25%) [PMID:38173802] | HP:0001250 Seizure |
| Spasticity / spastic paraplegia (sign) | Mild; severe in a few | Pyramidal signs 2/12 [PMID:38173802] | HP:0001257 Spasticity; HP:0001258 Spastic paraplegia |
| Tremor (sign) | Action or intention | 2/6 action tremor [OMIM:615651]; resting tremor 1/12 [PMID:38173802] | HP:0002345 Action tremor; HP:0002080 Intention tremor |
| Paroxysmal dyskinesia (sign) | Episodic | 1/12 [PMID:38173802]; single cases | Term ID not confirmed |
| Psychiatric / behavioural | Depression, schizophrenia-like symptoms; psychosis and ASD signs 1/12 each | Reported in "some" [PMID:26539602] | HP:0000709 Psychosis; HP:0000717 Autism |
| Developmental delay (sign) | Childhood | Listed among childhood initial symptoms [PMID:39779341] | HP:0001263 Global developmental delay |
| Male infertility / azoospermia (sign) | Adult | Discordant; see 3.4 | HP:0003251 Male infertility; HP:0000027 Azoospermia |
| Leukoencephalopathy on MRI (imaging) | Present at all ages | 12/12 [PMID:38173802] | HP:0002352 Leukoencephalopathy |

### 3.2 Neurological phenotype

Depienne et al. defined the disorder in seven leukoencephalopathy patients, six with CLCN2 mutations. Features were "variable and included cerebellar ataxia, spasticity, chorioretinopathy with visual field defects, optic neuropathy, cognitive defects, and headaches" [PMID:23707145]. GeneReviews summarises 31 individuals from 30 families. It describes "mild ataxia (action tremor and gait instability following initially normal motor development; occasionally, mild spasticity)" [PMID:26539602], cognitive impairment in some "(typically mild, rarely severe)", psychiatric symptoms in some "(depression and schizophrenia-like symptoms)", intermittent, severe, diffuse headaches, and auditory symptoms (hearing loss, tinnitus, vertigo) [PMID:26539602]. GeneReviews says affected individuals "remain ambulatory" [PMID:26539602]. This is an expert summary and not a pooled count.

The largest series (12 patients, 11 families) found a different balance. Onset ranged "between 6 months and 62 years (mean 25.95 years; SD 20.26)". Ataxia was seen in 9/12 and "varied from mild to severe". Cognitive decline in 5/12 "ranged from cognitive developmental delay and regression to late-onset dementia", yet most patients were cognitively normal [PMID:38173802]. The same series reported:
- Seizures in 3/12, "mostly tonic–clonic" [PMID:38173802].
- Prominent pyramidal signs in 2/12.
- One patient each with myoclonus, transient ptosis, resting tremor, ASD signs, psychosis, paroxysmal dyskinaesias and back pain.
- No patient with self-reported hearing abnormality; audiometry was not routinely performed.

The authors conclude that "although the imaging appearance is uniform, the phenotypic expression of this disorder is highly heterogeneous" [PMID:38173802]. Six patients homozygous for p.Trp570Ter differed in onset and phenotype [PMID:38173802].

Phenotypes that depart from the classical picture:
- **Seizures.** Depienne's cohort had none: "None of the patients had seizures." [OMIM:615651] GeneReviews treats epilepsy and paroxysmal kinesigenic dyskinesia as of unknown relationship to the phenotype [PMID:26539602]. Later reports add seizures: a Japanese girl with generalised tonic-clonic convulsions from 3 months who had "neither intellectual disabilities nor motor disturbance" [PMID:30077506], and a 7-month-old Chinese boy with seizures and borderline development [PMID:39779341]. In a literature review of 16 childhood-onset patients, 3 had onset before age one, 2 of them with seizures [PMID:39779341]. Roy et al. report that two siblings of an adult with isolated paroxysmal non-kinesigenic dyskinesia "reportedly had well-controlled epilepsy" [PMID:41320903].
- **Movement disorders.** A secondary paroxysmal kinesigenic dyskinesia associated with a CLCN2 mutation was reported; only the title is available on the card [PMID:25745790]. A 37-year-old man presented with isolated paroxysmal non-kinesigenic dyskinesia, "a rare and possibly first report" of PNKD as the sole manifestation [PMID:41320903]. No card describes dystonia as a sign. Two Indian LKPAT patients were reported with a slowly progressive course, but the available card gives no clinical detail on dystonia or other signs [PMID:40513384].
- **Pure spastic paraplegia and tremor-spasticity.** One Brazilian patient presented as "pure" hereditary spastic paraplegia without ataxia or cognitive impairment [PMID:38173802]. An 18-year-old woman had action tremor and lower-limb spasticity for 2 years, with normal "Cognition, hearing, and vision" [PMID:39074340]. An Iraqi family had spastic paraplegia, cognitive impairment, bladder and bowel dysfunction and gait ataxia, but the siblings were also homozygous for CYP2U1 (SPG56) and the CLCN2 variant was classified as a VUS [PMID:36879630]. Their spastic paraplegia is therefore confounded.
- **Subclinical or paucisymptomatic disease.** One homozygous p.His590Pro change was linked to a "subclinical form" [PMID:28473625]. A boy with a transient bright tree appearance during aseptic meningitis had "no intellectual disability or neurological abnormalities" at 13 [PMID:32173090]. A woman followed for 17 years had vertigo and headache without ataxia or weakness [PMID:39443882].
- **Vestibular, auditory and other findings.** A 38-year-old woman had hand tremor, scanning speech, nystagmus, upper-limb ataxia, memory decline, tinnitus and dizziness [PMID:31291907]. A Tunisian woman presented with chronic headaches at 27, later developed ataxia and mild spastic paraplegia, and had a DWI signal "without restriction on the apparent diffusion coefficient (ADC) map" [PMID:36583195]. That finding is contrary to the diffusion restriction in other reports. The same report gives her age as 54 in the abstract and 56 in the case text [PMID:36583195]. In an 18-year-old woman referred after an MRI done for headache and backache, nerve conduction was normal but visual, brainstem auditory and somatosensory evoked-potential latencies were prolonged [PMID:37476307]. Headache can be the main complaint, as in a man with episodic migraine-like headache [PMID:37476307] and a report titled for "prominent facial pain" [PMID:42020641].

### 3.3 Visual phenotype

Ocular involvement is variable. A 20-year-old Chinese woman presented with blurred vision and had "bilateral post-capsular cataracts, macular retinal atrophy, and peripheral retinal pigmentation". SS-OCT showed "vacuole-like vitreoretinopathy". The authors propose ocular signs as early indicators "especially in the absence of evident neurological symptoms" [PMID:38028614]. Against this, only 1/12 in the Brazil-led series reported visual impairment, and that patient had uveitis. Two asymptomatic patients had normal VEP or retinal imaging [PMID:38173802]. One Turkish patient had a unilateral P100 latency increase with otherwise normal ophthalmology [PMID:28746943].

### 3.4 Male fertility

Evidence is discordant. Azoospermia is documented in single reports [PMID:25128180; PMID:41822756] and in an Iraqi family where "Both male CLCN2 carriers were infertile"; one brother's testicular biopsy showed "incomplete maturation arrest in spermatogenesis" [PMID:36879630]. The Brazil-led series did not test fertility, but adult males "had no offspring" [PMID:38173802]. A review of earlier patients states that "most male individuals were confirmed to be infertile or failed to reproduce" [PMID:41822756]. Against this, a Japanese man "had two children, supporting preserved fertility" [PMID:40199115], and a 32-year-old man had no infertility [PMID:37476307]. No fertility frequency can be calculated from the cards.

### 3.5 MRI and laboratory features

All 12 patients in the Brazil-led series had T2 hyperintensity of the posterior limbs of the internal capsules, cerebral peduncles, middle cerebellar peduncles and cerebral white matter [PMID:38173802]. Diffusion restriction was seen in 11/11 with DWI available, and it was "more prominent in children". One patient had putaminal and thalamic involvement [PMID:38173802]. In Depienne's cohort, diffusion restriction was confined to specified tracts in adults but diffuse in paediatric patients [PMID:23707145]. A single case reported reduced choline on MR spectroscopy of normal-appearing white matter [PMID:38975464]. Laboratory tests were normal in three Turkish women [PMID:28746943]; no biochemical marker is described.

### 3.6 Mouse data (not human)

Clcn2-null mice are blind and develop progressive spongiform vacuolation of white matter [OMIM:615651], and show male infertility [PMID:33187987]. The nmf240 ENU mutant shows severe photoreceptor loss by 14 days, "leukoencephalopathy in multiple brain areas and male sterility" [PMID:20071672]. The human retinal and testicular features thus have murine counterparts. Mouse blindness is early and severe, whereas human visual impairment is mostly mild.

### 3.7 Quality of life

No quality-of-life instrument is reported in these cards. The only rating scale is an ICARS score of 15 in one 18-year-old woman [PMID:37476307]. Severity ranges from incidental MRI findings to wheelchair dependence (see Section 11).
## 4. Genetic/Molecular Information

### Causal gene
The causal gene is *CLCN2* (HGNC:2020; approved symbol; NCBI Gene 1181; OMIM:600570; UniProt:P51788), located at 3q27.1, with Ensembl gene ENSG00000114859 and MANE Select transcript ENST00000265593.9 / NM_004366.6 [HGNC:2020] [NCBIGene:1181] [UniProt:P51788] [OMIM:600570]. HGNC lists aliases ClC-2, CLC2 and EJM6, and the gene group "CLC chloride channel and transporter family" (database record; HGNC:2020). NCBI lists LKPAT among other aliases, with an exon count of 25 on the RefSeq chromosome 3 annotation, and says "Four transcript variants encoding different isoforms have been found for this gene." [NCBIGene:1181]. UniProt annotates five named isoforms [UniProt:P51788]. The NCBI Gene summary mentions epilepsy ("Defects in this gene may be a cause of certain epilepsies.") but not leukoencephalopathy [NCBIGene:1181], although LKPAT appears among its aliases.

*Molecular function (GO; from UniProt, IDA evidence).* UniProt describes a "Voltage-gated and osmosensitive chloride channel." and a homodimeric channel (database record; UniProt:P51788). It lists voltage-gated chloride channel activity (suggested GO:0005247), myelin sheath (GO:0043209) and astrocyte end-foot (GO:0097450) as cellular components [UniProt:P51788]. In glia the channel associates with the auxiliary subunit HEPACAM/GlialCAM, and it is found in white-matter perivascular astrocytes and ependymal cells [UniProt:P51788].

### Pathogenic variants reported
All are germline, constitutional variants; no somatic role is reported in the cards. The table lists variants found in the cards. Frequencies are from the sources named, and databases differ in version.

| cDNA (NM_004366.6 where given) | Protein | Type | Zygosity / population | Classification, frequency | Source |
|---|---|---|---|---|---|
| c.1709G>A | p.Trp570Ter | nonsense | homozygous or compound het; 8 of 9 Brazilian patients | gnomAD v4 exome AC 28 / AN 1461112; ClinVar P/LP (via gnomAD) | [PMID:38173802; gnomAD:CLCN2] |
| c.61dupC | p.Leu21Profs*27 | frameshift | compound het with c.983+2T>A or c.1828C>T; Japan | Japanese AF 0.002152; gnomAD v4 exome AC 29 / AN 1461360 | [PMID:40199115; PMID:39443882; gnomAD:CLCN2] |
| c.1828C>T | p.Arg610Ter | nonsense | compound het with c.61dupC | gnomAD v4 exome AC 10, genome AC 2 | [PMID:39443882; gnomAD:CLCN2] |
| c.983+2T>A | splice donor | splice | compound het with c.61dupC; Japan | novel, called pathogenic | [PMID:40199115] |
| c.2257C>T | p.Arg753Ter | nonsense (exon 20) | homozygous; 38-year-old woman | "not reported in any genetic database" at the time; gnomAD v4 exome AC 11 / AN 1461020 | [PMID:31291907; gnomAD:CLCN2] |
| c.1542_1543delAG | p.Ser516HisfsTer38 | frameshift | homozygous; consanguineous | ACMG pathogenic (PVS1, PM2, PP3) | [PMID:37476307] |
| c.1137C>A | p.Phe379Leu | missense | homozygous; consanguineous | ACMG VUS despite classical MRI | [PMID:37476307] |
| c.607G>T | p.Gly203Cys | missense | homozygous; consanguineous Iraqi family; co-occurring CYP2U1 variant | VUS; authors call it pathogenic | [PMID:36879630] |
| c.1517C>T | p.Ala506Val | missense | biallelic; Chinese patient with azoospermia | MAF 0.000009 (ExAC), 0.000004 (gnomAD); in silico only | [PMID:41822756] |
| c.1529C>T | p.Ala510Val | missense | in trans with p.Trp570Ter (1 patient), homozygous (1) | frequency 0.0000443 in paper; gnomAD v4 exome AC 102 / AN 1460868, no homozygotes | [PMID:38173802; gnomAD:CLCN2] |
| c.1190T>C | p.Leu397Pro | missense | homozygous | frequency 0.00000398; likely pathogenic | [PMID:38173802] |
| c.1015G>C | p.Val339Leu | missense | homozygous; German woman | novel, likely pathogenic | [PMID:38173802] |
| not carded | p.Leu813Argfs*20 | frameshift | compound het with p.Trp570Ter | "absent among 141 000 individuals in gnomAD" (paper's wording) | [PMID:38173802] |
| c.1412G>A | p.Arg471His | missense | homozygous; British patient; previously reported | pathogenic per paper | [PMID:38173802] |

The cDNA change of the functionally studied p.Ala500Val is not on the cards. p.Ala510Val lies in a codon close to p.Ala500Val, which "has been shown to produce CLC-2 channels that were restricted to the endoplasmic reticulum and scarcely" reaching the plasma membrane [PMID:38173802]; p.Ala506Val also lies nearby. The gnomAD v4 counts for p.Ala510Val differ from the paper's quoted frequency; the cards do not say why.

### ClinVar summary
A ClinVar search for CLCN2 returned 809 records; these are ClinVar records, not unique variants (database; NCBIGene:1181). A retriever tally found 88 pathogenic or likely pathogenic records (56 Pathogenic, 26 Likely pathogenic, 6 Pathogenic/Likely pathogenic), against 407 Uncertain significance, 207 Likely benign and 35 Conflicting classifications across all 809. Only 22 of the 88 P/LP records carry the LKPAT trait ("Leukoencephalopathy with mild cerebellar ataxia and white matter edema"). Others are attached to familial hyperaldosteronism type II (16 records), idiopathic generalized epilepsy susceptibility (13 records), "CLCN2-related disorder" (11) and "not provided" (34). A curator should therefore not treat every ClinVar P/LP CLCN2 record as LKPAT-relevant. The tallies were computed by the retriever from saved summaries, and not all records were saved, so they are approximate [NCBIGene:1181].

### Variant classes
Among 32 pathogenic variants in a 49-patient literature review, 34.4% were frameshift, 18.8% nonsense, 43.8% missense and 3.1% in-frame deletion [PMID:41822756]. Loss-of-function (nonsense and frameshift) alleles predominate in the carded case series, and missense alleles are the ones most often classified as VUS or likely pathogenic only.

### Functional consequences
- **Loss of function (in vitro).** "Characterisation of most mutations found in CLCN2 in patients with CC2L leukodystrophy show that they cause a reduction in function of the chloride channel ClC-2." [PMID:28905383]. For Ala500Val, "defective gating and increased cellular and PM turnover" underlie the reduced functional expression [PMID:28905383].
- **GlialCAM rescue (in vitro).** Co-expression of GlialCAM, which forms a complex with ClC-2 and MLC1, "rescued the functional expression of the mutant by modifying its gating properties" and restored plasma-membrane levels by impeding turnover [PMID:28905383]. Rescue required junctional localisation. Wild-type, but not mutant, ClC-2 was stabilised by MLC1 overexpression, and the counteraction is only partial [PMID:28905383].
- **Truncations.** Nonsense and frameshift alleles are predicted to truncate the protein [PMID:37476307]. Homology modelling suggested the p.Arg753Ter variant disrupts the CBS domain [PMID:31291907]. In silico work suggested p.Ala506Val alters hydrogen bonding at chloride-binding sites and the ClC-2–GlialCAM interaction (PMID:41822756; computational only).
- **Contrast: gain of function.** Heterozygous p.Gly24Asp abolished voltage- and time-dependent gating and "strongly increased Cl- conductance at resting potentials" [PMID:29403012]. Heterozygous variants, including four independent p.Arg172Gln occurrences in 81 early-onset primary aldosteronism probands, show "gain of function" [PMID:29403011]. These cause dominant familial hyperaldosteronism type II (UniProt describes HALD2 as autosomal dominant [UniProt:P51788]), not leukoencephalopathy.
- **Retracted epilepsy claims.** Three heterozygous variants (M200fsX231, del74-117, G715E) were reported in idiopathic generalized epilepsy [PMID:12612585]. The retraction found "major differences from the published data in two of the three published pedigrees" [PMID:19710717]. Faster-deactivation missense variants reported later (p.Arg235Gln, p.Arg577Gln) were incompletely segregating and were suggested to be susceptibility factors only [PMID:19191339]. ClinVar still holds epilepsy-labelled records (above).

### Genotype–phenotype correlations
No reliable correlation is established. Authors state that "The prevalence and genotype-phenotype correlations of LKPAT remain unclear" [PMID:41822756], and six p.Trp570Ter homozygotes showed "significant differences not only in the age of onset but also in phenotypic expression" [PMID:38173802]. Some patterns are suggestive. Japanese patients carrying c.61dupC developed symptoms after age 30 [PMID:40199115], whereas homozygous c.61dup patients in other literature had seizures at 3 months [PMID:39443882]. Male infertility is disputed: a review says "most male individuals were confirmed to be infertile or failed to reproduce" [PMID:41822756], but one Japanese male patient had two children [PMID:40199115], and a homozygous p.Phe379Leu man had no infertility [PMID:37476307]. Variants of unknown significance with classical MRI (p.Phe379Leu, p.Gly203Cys) show that classification, not phenotype, is often the limiting step.

### Modifier genes, epigenetics and chromosomal abnormalities
- Modifier genes: none established; the CYP2U1 co-occurrence is described in Section 2 [PMID:36879630].
- Epigenetic information: none found in the cards.
- Chromosomal abnormalities: none reported in the cards.

### Allelic disorders and mechanism partners
Familial hyperaldosteronism type II [OMIM:605635] and epilepsy phenotypes (EIG11, JAE2, EJM8; OMIM:607628) are listed in UniProt [UniProt:P51788]; LKPAT is OMIM:615651 [UniProt:P51788]. *CLCN2* was not supported as an MLC gene: no pathogenic change was found in 18 MLC patients without *MLC1* mutations [PMID:20187760]. The MLC1/GlialCAM link is functional (above), not genetic.
## 5. Environmental Information

### Summary
No environmental, lifestyle or infectious cause of CLCN2-related leukoencephalopathy is established. The disease is genetic (biallelic loss of function; human clinical and in vitro evidence), and the cards contain no case-control, cohort or exposure study of environmental factors.

### Environmental factors
The index patient in one case series had "no previous history of toxic exposure or other environmental factors" [PMID:38173802]. The GeneReviews chapter on CLCN2-related leukoencephalopathy, as retrieved, contains no statement on fever, head trauma or other environmental triggers [PMID:26539602], and the original series abstract reports none [PMID:23707145].

The one trauma observation is a single anecdote: a patient showed "a clear temporal association" of disease worsening with trauma, yet "It is not clear whether the trauma had any causal association with disease worsening in this patient" [PMID:38173802]. The authors note that worsening of white matter diseases after trauma has been reported in X-linked adrenoleucodystrophy, where it has been attributed to pro-inflammatory cytokines and blood–brain barrier breakdown; this is a proposed mechanism for another disease, not shown for CLCN2 [PMID:38173802].

### Infectious agents and fever
No infectious agent is linked to the disease. One patient described in the literature had transient fever, headache and neck stiffness from aseptic meningitis "without other neurological abnormalities" [PMID:39443882]. This is an anecdote of a coincident or incidental event and does not show that infection triggers or causes disease.

### Analogies from related disorders (not CLCN2 evidence)
In vanishing white matter disease (EIF2B-related), expert consensus states that "Fever activates the ISR, and febrile infections are the most common triggers for acute decline in patients with VWM." and that minor head trauma is the second most common trigger [PMID:41232062]. In MLC, "Seizures and status epilepticus are frequently precipitated by minor head trauma." and contact sports should be avoided [PMID:20301707]. Both are analogies. A curator should not transfer trigger-avoidance advice to LKPAT without CLCN2-specific data, which the cards do not provide. A case-report discussion describes the CLCN2 syndrome as tending to "be mild, remain stable or progress extremely slowly" [PMID:37476307], unlike the episodic decline described for VWM.

### Lifestyle factors
None reported in the cards. No data on diet, exercise, alcohol, smoking or occupational exposure were found.

### Demographic context
Consanguinity is common (28/45 reported patients; PMID:41822756), but it reflects the autosomal recessive inheritance and not an environmental exposure.
## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. Biallelic loss-of-function variants in *CLCN2* [HGNC:2020] are the initiating lesion. Human data: "We found evidence that the CLCN2 mutations result in loss of function of ClC-2." [PMID:23707145] (human clinical plus functional work).
2. Variant alleles lead to a reduced or mistrafficked ClC-2 protein. In heterologous expression, patient mutants "reduce the function of the chloride channel ClC-2 and impair its plasma membrane (PM) expression" [PMID:28905383] (in vitro). For A500V, defective gating and increased turnover contribute [PMID:28905383]. Mutants A500V and G503R also show lower total protein [PMID:34070744] (in vitro).
3. Reduced ClC-2 chloride conductance in glia results in impaired ion and water homeostasis. The human paper places the disease in "disorders affecting brain ion and water homoeostasis and characterised by intramyelinic oedema" [PMID:23707145]. The link from the conductance defect to fluid accumulation is inferred from the human histology and mouse data, not directly measured in patients.
4. Impaired glial ion and water handling leads to fluid accumulation between myelin lamellae. In mice, "Fluid-filled spaces appeared between myelin sheaths of the central but not the peripheral nervous system." [PMID:17567819] (mouse knockout). In patients, restricted diffusion on MRI "suggesting myelin vacuolation" is the correlate [PMID:23707145] (human imaging; vacuolation is inferred, because no human tissue pathology is on the cards).
5. Intramyelinic oedema and vacuolation result in white-matter dysfunction. In knockout mice this slows conduction in the central auditory pathway while "Neuronal morphology, in contrast, seemed normal." [PMID:17567819] (mouse).
6. White-matter dysfunction leads to the clinical picture: cerebellar ataxia, spasticity, cognitive defects and headaches [PMID:23707145] (human). The mapping from tract involvement to individual signs is inferred.

Branch A (CNS glia): steps 3–6 above. Cell-type-specific mouse work shows that disrupting ClC-2 in oligodendrocytes and also in astrocytes is worse than oligodendrocytes alone: "additional disruption in astrocytes significantly worsened the vacuolization seen with oligodendrocyte-specific Clcn2 disruption" [PMID:33187987] (mouse conditional knockouts). A second, non-cell-autonomous arm is inferred for remyelination: ClC-2-deficient astrocytes secrete SPP1, which acts through CD44 on oligodendrocyte progenitor cells and leads to impaired oligodendrocyte lineage development and delayed remyelination [PMID:40841755] (mouse and hiPSC).

Branch B (retina): loss of ClC-2 in retinal pigment epithelium (RPE) leads to photoreceptor degeneration. RPE-specific knockout "closely resembled that of Clcn2−/− mice" [PMID:33187987], and degeneration "is owed to the lack of ClC-2 in" supporting cells rather than in the dying cells themselves [PMID:33187987] (mouse). Photoreceptors degenerate between P10 and P30 in the constitutive knockout [PMID:11250895]. In humans, chorioretinopathy with visual field defects is reported [PMID:23707145]; the RPE-to-photoreceptor sequence in humans is inferred from the mouse.

Branch C (testis): loss of ClC-2 in Sertoli cells leads to germ-cell loss and testicular degeneration. The Sertoli-specific knockout reproduces the small testes and epididymis of the full knockout [PMID:33187987]; in the knockout, "germ cells failed to complete meiosis" [PMID:11250895] (mouse). In humans, "Infertility associated with azoospermia has also been found in a male patient with subclinical CLCN2-related leukodystrophy" [PMID:33187987]; this is a single reported case on the card, so human penetrance of this branch is unknown.

### Molecular pathways

**Ion and water homeostasis.** ClC-2 is a "Voltage-gated and osmosensitive chloride channel." [UniProt:P51788] (database). It is expressed in all components of the panglial syncytium, "enriched in astrocytic endfeet at the perivascular basal lamina, in the glia limitans, and in ependymal cells" [PMID:23707145] (human post-mortem immunohistochemistry). The proposed pathway (panglial chloride and water handling) is partly inferred; the cards give no direct measurement of chloride or water flux in patient tissue.

**GlialCAM/MLC1 complex.** GlialCAM is a ClC-2 binding partner that "targets ClC-2 to cell junctions, increases ClC-2 mediated currents, and changes its functional properties" [PMID:22405205] (mouse tissue and in vitro). In vivo, GlialCAM targets MLC1 and ClC-2 to specialised glial domains and modifies ClC-2 currents in oligodendrocytes [PMID:24647135] (mouse); ClC-2 is "unnecessary for MLC1 and GlialCAM localization in brain" [PMID:24647135], so the dependency runs one way. Co-expressed GlialCAM rescued A500V function and plasma-membrane stability, and this needed junctional localisation; MLC1 stabilised wild-type but not mutant ClC-2 [PMID:28905383] (in vitro). That rescue is only partial [PMID:28905383]. Related disease: *MLC1/GLIALCAM* megalencephalic leukoencephalopathy is a mechanism partner and differential, not the same disorder. Its vacuoles are intramyelinic in Glialcam-null mice [PMID:28695146]. Gain-of-gating Clcn2op/op did not change the Glialcam-/- vacuolation, "refuting the hypothesis that GLIALCAM-related leukodystrophy is du" [PMID:33187987]. This quote is cut off in the source text; the card does not give the rest, so the authors' full conclusion is not available here. Hoegg-Beiler et al. nevertheless suggest ClC-2 participates in MLC pathogenesis [PMID:24647135], so the two sources differ in emphasis.

**SPP1/CD44 astrocyte–oligodendrocyte signalling.** "Transcriptomic analyses identified SPP1 as a key inhibitory factor on remyelination, secreted from ClC-2-deficient astrocytes." [PMID:40841755]. SPP1 overexpression exacerbated, and downregulation alleviated, demyelination; hiPSC-derived astrocytes carrying a CC2L-patient *CLCN2* mutation also showed increased SPP1 [PMID:40841755] (mouse and in vitro human; abstract-level evidence only).

### Protein dysfunction

Cryo-EM structures of apo ClC-2 and the ClC-2–AK-42 complex were solved at 3.5 Å resolution: "we present cryo-EM structures of apo ClC-2 and its complex with AK-42" [PMID:37296152] (in vitro structural). Residues S162, E205 and Y553 take part in chloride binding, and the gating glutamate E205 occupies the central site, "indicating that our structure represents a closed state" [PMID:37296152]. UniProt describes a homodimer in which each subunit has its own conduction pathway [UniProt:P51788]. The structural paper does not map patient variants onto the structure on its card. Two leukodystrophy-linked mutations lie in helix O (A500V, G503R) [PMID:34070744]. Proteostasis: the Hsp90β-Hsc70 chaperone system promotes ClC-2 biogenesis and FKBP8 aids membrane trafficking [PMID:34070744]; the Hsp90 inhibitor 17-AAG raised total and surface levels of loss-of-function mutants in cell lines [PMID:34070744] (in vitro only; no patient data). ClC-2 is also phosphorylated and activated by dephosphorylation (inferred from rat) [UniProt:P51788].

### Cellular processes and tissue damage

The tissue lesion is myelin vacuolation. In knockout mice it is widespread in brain and spinal cord white matter and "progressed with age" [PMID:17567819]. Mice lacking ClC-2 were first described as lacking overt abnormalities except retinal and testicular degeneration [PMID:11250895], while later work reports slowly developing white-matter vacuoles in the same line [PMID:33187987]; the cards do not say why the descriptions differ. The nmf240 allele, a stop-gain at nucleotide 1063 (described in the source as "missense"), gives photoreceptor loss, leukoencephalopathy and male sterility [PMID:20071672]. In RPE, loss of ClC-2 mislocalises apical MCT1; RPE-specific re-expression of ClC-2 restores MCT1 and reduces degeneration [PMID:34085737] (mouse). Photoreceptors form normally, so ClC-2 is "not required for early photoreceptor development" [PMID:34085737]. Heterozygous nmf240 mice show a reduced RPE-generated ERG light peak [PMID:20071672], whereas heterozygous knockouts had "no detectable functional or morphological consequences" [PMID:17567819]; the two mouse lines disagree.

### Metabolic, immune, epigenetic and omics information

- Metabolic: MR spectroscopy of normal-appearing white matter showed decreased choline in one patient, reported as the "first evidence of decreased choline levels in CC2L" [PMID:38975464] (single case report; suggestion CHEBI:15354 choline).
- Biochemical: the defect is reduced chloride channel activity (suggestion CHEBI:17996 chloride).
- Immune: no immune or inflammatory involvement is reported on the cards.
- Epigenetic: none found.
- Transcriptomics: reported only in the SPP1 work (mouse and hiPSC astrocytes) [PMID:40841755]. No proteomic, metabolomic or single-cell data are on the cards.

### Upstream versus downstream; cell types

Upstream: *CLCN2* loss of function, with reduced plasma-membrane channel and impaired gating. Intermediate: loss of ClC-2 in astrocytes, oligodendrocytes, RPE and Sertoli cells. Downstream: intramyelinic oedema, SPP1 release, photoreceptor and germ-cell death. Supporting cells ("nursing" Sertoli and RPE cells) drive the retina and testis phenotypes [PMID:33187987]; "ClC-2 disruption entails the death of two cell types which depend on supporting cells that form the blood-testes and blood-retina barriers." [PMID:11250895].

### Ontology suggestions (not from cards)

GO biological process: GO:1902476 (chloride transmembrane transport); GO:0006821 (chloride transport); GO:0030104 (water homeostasis); GO:0042552 (myelination); GO:0007417 (central nervous system development). CL: CL:0000127 (astrocyte); CL:0000128 (oligodendrocyte); CL:0000644 (Bergmann glial cell); CL:0002586 (retinal pigment epithelial cell); CL:0000210 (photoreceptor cell); CL:0000216 (Sertoli cell); CL:0002453 (oligodendrocyte precursor cell).
## 7. Anatomical Structures Affected

### Organ level

**Primary: brain white matter.** In a patient report, MRI showed "T2 prolongation with reduced diffusion in the bilateral posterior limbs of the internal capsule, cerebral peduncles, and superior and middle cerebellar peduncles." [PMID:38975464] (human case). UniProt's LKPAT entry lists signal abnormalities and decreased apparent diffusion in internal capsules, middle cerebral peduncles, pons pyramidal tracts and middle cerebellar peduncles [UniProt:P51788] (database). In the first patient series, restricted diffusion "was confined to the specified white matter structures in adult patients, and more diffusely involved the brain white matter in paediatric patients" [PMID:23707145] (human cohort). Cerebellar white matter involvement is not stated explicitly on the cards beyond the cerebellar peduncles. The pattern is bilateral and symmetric in the case report above (bilateral posterior limbs, peduncles); symmetry across the whole cohort is not separately stated on the cards.

In mice, vacuolation affects the white matter of the brain and spinal cord, not peripheral nerve myelin [PMID:17567819] (mouse). Neuronal morphology appeared normal, and in Glialcam-null mice (an MLC-related model) no vacuoles or neuronal loss occurred in grey matter [PMID:28695146], so the lesion is white-matter-predominant. Whether the spinal cord is affected in patients is not covered by the cards.

**Secondary: retina.** Patients show chorioretinopathy with visual field defects and optic neuropathy [PMID:23707145] (human). In mice, photoreceptors degenerate (outer nuclear layer thinning P7–P14, complete by one month) [PMID:34085737] and RPE transepithelial current is severely reduced [PMID:11250895].

**Secondary: testis.** In knockout mice the seminiferous tubules lack lumina and germ cells do not complete meiosis [PMID:11250895]. In humans, azoospermia is documented in one male with subclinical disease [PMID:33187987]; human prevalence is not established on the cards.

**Body systems.** Nervous system (central white matter, cerebellar and pyramidal pathways), visual system (retina and optic nerve), male reproductive system. UniProt also lists adrenal (zona glomerulosa) expression, relevant to the allelic gain-of-function aldosteronism and not to this recessive disease [UniProt:P51788]; the channel is "Ubiquitously expressed." [UniProt:P51788], so tissue expression is broader than the tissues injured.

### Tissue and cell level

| Cell type | Suggested CL term | Role (evidence) |
|---|---|---|
| Astrocyte (perivascular, end-foot) | CL:0000127 | ClC-2 enriched in end-feet; deletion worsens vacuolation [PMID:23707145; PMID:33187987] |
| Oligodendrocyte | CL:0000128 | Cells chiefly affected by vacuolation [PMID:24647135] |
| Bergmann glia | CL:0000644 | GlialCAM and ClC-2 colocalise [PMID:22405205] |
| Ependymal cell | CL:0000065 | ClC-2 detected [PMID:23707145] |
| Retinal pigment epithelial cell | CL:0002586 | Cell of origin of retinal degeneration [PMID:33187987] |
| Photoreceptor cell | CL:0000210 | Degenerating secondary target [PMID:11250895] |
| Sertoli cell | CL:0000216 | Cell of origin of testicular degeneration [PMID:33187987] |
| Oligodendrocyte precursor cell | CL:0002453 | Target of SPP1/CD44 signalling [PMID:40841755] |

Germ cells and photoreceptors die because ClC-2 is absent from their 'nursing' Sertoli and RPE cells, not because of a cell-intrinsic defect [PMID:33187987] (mouse).

### Subcellular level (GO Cellular Component suggestions)

UniProt lists a multi-pass cell membrane protein with a basolateral cell membrane annotation [UniProt:P51788]; suggestion GO:0005886 (plasma membrane) and GO:0016323 (basolateral plasma membrane). GlialCAM targets ClC-2 to cell junctions, and rescue of A500V required junctional localisation [PMID:22405205; PMID:28905383]; suggestion GO:0005911 (cell-cell junction). ClC-2 "Colocalizes with HEPACAM and GFAP at" astrocyte end-foot in contact with brain capillaries [UniProt:P51788], with experimental GO annotations for astrocyte end-foot (GO:0097450) and myelin sheath (GO:0043209) [UniProt:P51788]. UniProt also records localisation at axon initial segments, dendritic shaft and spikes (axon initial segment suggestion GO:0043194) [UniProt:P51788]; this is neuronal localisation, whose disease relevance is unproven, as neuronal morphology is normal in knockouts [PMID:17567819]. In RPE, loss of ClC-2 disturbs apical MCT1 localisation [PMID:34085737]; the card does not state ClC-2 polarity directly, so basolateral versus apical localisation in RPE is not resolved here.

### Localization (UBERON suggestions)

UBERON:0002317 (white matter of cerebellum); UBERON:0002316 (white matter); UBERON:0000955 (brain); UBERON:0002025 (internal capsule of telencephalon); UBERON:0002298 (brainstem; peduncles part); UBERON:0001781 (layer of retina) and UBERON:0001782 (pigmented layer of retina); UBERON:0000473 (testis); UBERON:0002240 (spinal cord, mouse white-matter vacuolation). Lateralisation: bilateral and symmetric in the case report [PMID:38975464]; no lateralised disease is described on the cards.
## 8. Temporal Development

### 8.1 Onset

Onset spans infancy to late adulthood. In the 12-patient Brazil/UK/Germany series, age of onset ranged "between 6 months and 62 years (mean 25.95 years; SD 20.26)", and 58% were adults [PMID:38173802]. A literature review of 49 earlier patients gives a mean onset of 27 ± 20 years and an adult-onset proportion of 64.6% (31/48) [PMID:41822756]. The HPO annotation derived from Depienne's six patients lists middle age onset 2/6, juvenile onset 2/6, childhood onset 1/6 and late young adult onset 1/6 [OMIM:615651]. In a review of 16 childhood-onset patients, 3 began before age one, 2 of them with seizures [PMID:39779341]. A Japanese infant had generalised tonic-clonic convulsions at 3 months [PMID:30077506]. At the other extreme, the four Japanese patients of Orimo et al. "developed symptoms after the age of 30" [PMID:40199115].

Onset is usually insidious and symptom-led. Reported adult presentations include:
- Chronic headaches at 27, with gait disturbance starting only after 7 further years in which the patient "remained stable" [PMID:36583195].
- Headache and tingling from age 31 and vertigo from age 32 in a woman later followed for 17 years [PMID:39443882].
- Action tremor and lower-limb spasticity for 2 years before presentation at 18 [PMID:39074340].

MRI changes may precede clinical onset: "The MRI changes precedes the neurological symptoms as there are reports of subclinical CC2L" [PMID:37476307]. Subclinical cases include a man whose leukodystrophy was found alongside infertility [PMID:25128180] and a p.His590Pro homozygote [PMID:28473625]. The disease can therefore be present, as an imaging abnormality, before any symptom. Follow-up of such individuals is not reported in the cards.

### 8.2 Progression, stages and course

No staging system is defined in any card. Sources describe a mild course that is stable or very slowly progressive. Zeydan et al. found their three adult women had "stable or very slowly progressive disease courses" [PMID:28746943]. Holla et al. state that "the clinical syndrome tend to be mild, remain stable or progress extremely slowly with prolonged survival" [PMID:37476307]. GeneReviews likewise reports that affected individuals "remain ambulatory" [PMID:26539602]. No card reports remission of the underlying disorder, so it is presumably lifelong. These statements come from case reports and an expert review, not systematic longitudinal cohorts.

The 17-year case is the best documentary evidence. A 34-year-old Japanese woman (compound heterozygous c.61dup / p.Arg610*) had serial MRIs showing "no changes over time, except for a slight progression of cerebellar atrophy" [PMID:39443882]. She had an asymptomatic period of about 5 years, and the authors call her course "relatively mild and stable" [PMID:39443882]. She never developed ataxia or muscle weakness despite persistent lesions [PMID:39443882]. Symptoms recurred (vertigo, headache, nausea) at 51 and were managed with supportive care [PMID:39443882].

Episodic exacerbation or fluctuation has been noted in a few reports. The Brazil-led series described "late-onset patients with fluctuating ataxia and rapid deterioration in spastic paraplegia after injury", and one patient with pure spastic paraplegia became wheelchair-bound at 50 after stab wounds. The authors state it is not clear whether the trauma caused the worsening [PMID:38173802]. Paroxysmal non-kinesigenic dyskinetic episodes in one adult remitted spontaneously [PMID:41320903].

Reports do not agree on rate. The 17-year case "differs markedly from previously reported Japanese cases" [PMID:39443882], and the Brazil-led series found ataxia ranging "from mild to severe" [PMID:38173802]. A proposed genotype effect (compound heterozygosity including c.61dup giving later, milder disease) rests on one patient [PMID:39443882].

### 8.3 Reversible and fluctuating MRI findings

Diffusion restriction is reported to be reversible in some contexts. In a boy whose MRI during aseptic meningitis at age 6 showed wide subcortical "bright tree appearance" on DWI, "The BTA was transient, seen only during the acute phase of the aseptic meningitis" [PMID:32173090]. He carried homozygous c.61dupC [PMID:32173090]. The Ohira authors note that "some of these characteristic findings in head MRI have been reported to disappear in follow-up MRI" [PMID:39443882]. By contrast, their own patient's lesions persisted for 17 years [PMID:39443882].

### 8.4 Childhood versus adult MRI extent

Childhood-onset disease shows more diffuse white matter involvement. In Depienne's cohort, restricted diffusion "was confined to the specified white matter structures in adult patients, and more diffusely involved the brain white matter in paediatric patients" [PMID:23707145]. Zeydan et al. [PMID:28746943] and the Brazil-led series, which found diffusion restriction "more prominent in children than in adult patients" [PMID:38173802], agree. A paediatric patient in Depienne's group with a similar pattern had a GJB1 mutation instead [PMID:23707145], so the pattern is not specific.

### 8.5 Critical periods

No human critical period is defined in the cards. In the mouse nmf240 model, photoreceptor loss is severe by 14 days of age, preceded by RPE microvillus elongation [PMID:20071672]. Clcn2-knockout mice show early postnatal testicular and retinal degeneration [PMID:33187987]. The cards do not say whether human retinal and testicular changes arise in a comparable window.
## 9. Inheritance and Population

### Epidemiology

Incidence is not available on any card. Prevalence is known only as a class: Orphanet gives a point prevalence of "<1 / 1 000 000" worldwide [ORPHA:363540]. Orphanet's case-based entry is 6.0 cases/families, sourced to the original six-patient description [ORPHA:363540] [PMID:23707145]. That figure is out of date. Recent authors say "The prevalence and genotype-phenotype correlations of LKPAT remain unclear" and that "very few cases have been reported since its first description in 2013", which they attribute to variable presentation and underdiagnosis [PMID:41822756]. They add that a mild course "may result in delayed diagnosis" [PMID:41822756].

The number of reported patients depends on the source and date:

| Source | Count | Notes |
|---|---|---|
| Orphanet / OMIM (Depienne 2013) | 6 unrelated patients | Adult-onset 3, childhood-onset 3 [OMIM:615651] [ORPHA:363540] |
| GeneReviews | 31 individuals from 30 families | "reported or identified" [PMID:26539602] |
| Paediatric case report | 31 published cases | [PMID:36565320] |
| Brazil/UK/Germany series | 12 patients, 11 unrelated families | Called the largest series at the time [PMID:38173802] |
| Chinese case report with review | 49 previously described patients | Elsewhere the same paper says "only 49 individuals with LKPAT, including our patient, have been described in detail" [PMID:41822756] |

These counts differ because the sources were written at different times and used different criteria. The Yu paper is also internally inconsistent: it describes 49 patients as previously described and as including its own patient [PMID:41822756]. No source on the cards reconciles the figures, so no single patient total can be given from these cards.

### Inheritance and penetrance

Inheritance is autosomal recessive: "CLCN2-related leukoencephalopathy is inherited in an autosomal recessive manner." [PMID:26539602]. OMIM likewise calls it an autosomal recessive disorder caused by homozygous or compound heterozygous mutation [OMIM:615651], and the discovery paper reported both homozygous and compound-heterozygous patients [PMID:23707145]. Heterozygous carriers are described as asymptomatic [PMID:26539602]. In Clcn2 knockout mice (model organism), heterozygous loss "had no detectable functional or morphological consequences" [PMID:17567819].

Penetrance has not been quantified on any card. Several reports describe very mild or subclinical disease in homozygotes: a homozygous p.His590Pro change associated with "a subclinical form of leukoencephalopathy with ataxia (LKPAT)" [PMID:28473625]; a man with subclinical leukodystrophy and infertility [PMID:25128180]; and an Iraqi family in which a brother homozygous for the variant was "initially considered unaffected" yet had incomplete maturation arrest on testicular biopsy [PMID:36879630]. A Japanese compound-heterozygous patient had an asymptomatic period of about 5 years [PMID:39443882]. Expressivity is highly variable. In the Brazilian series, six patients carried the same homozygous p.Trp570Ter variant, yet there were "significant differences not only in the age of onset but also in phenotypic expression" [PMID:38173802]. The authors conclude that although "the imaging appearance is uniform", phenotypic expression is "highly heterogeneous", and that the small number of cases shows no genotype-phenotype correlation [PMID:38173802].

Anticipation: no evidence on any card; none is known. Germline mosaicism: not addressed on any card. The sibling recurrence figures are in section 13.

### Founder effects, variants and consanguinity

A Brazilian founder effect is proposed for c.1709G>A, p.Trp570Ter: "Most of the Brazilian patients (eight out of nine patients) had the previously reported c.1709G>A, p.Trp570Ter nonsense pathogenic variant in homozygosity or compound heterozygosity." [PMID:38173802]. The authors call it "a recurrent nonsense variant associated with a possible founder effect in Brazil" [PMID:38173802], so this is possible, not proven. The same variant was previously reported in two unrelated North African patients and recurred in a Tunisian woman [PMID:36583195].

In Japan, c.61dupC (p.Leu21Profs*27) was found in all four patients of a new series and all four earlier Japanese cases, with "no reports of this variant have been documented from outside Japan." [PMID:40199115]. Its allele frequency in the Japanese population is 0.002152, "raising the possibility of a relatively high prevalence of CC2L in Japan" [PMID:40199115]. This is a possibility, not an estimate. A formal carrier frequency is not given on any card. The gnomAD v4 database lists exome allele counts of 28 (AN 1461112) for p.Trp570Ter and 29 (AN 1461360) for c.61dupC, but the card gives no population breakdown [gnomAD:CLCN2].

Consanguinity is common: "The consanguineous rate was 62.2% (28/45)." [PMID:41822756]; "Consanguinity was reported in most patients." [PMID:38173802]. Not all cases are consanguineous: a compound-heterozygous Japanese patient had nonconsanguineous parents [PMID:39443882].

### Affected populations, sex and age

Cases come from Europe, Asia, North Africa, the Middle East and South America: Brazilian, UK and German patients [PMID:38173802]; a Tunisian woman [PMID:36583195]; an Iraqi family [PMID:36879630]; Indian patients [PMID:40513384]; Chinese patients [PMID:41822756]; Japanese patients [PMID:40199115]. The Brazilian series noted that "most cases of this disease have been observed in European and Asian populations" [PMID:38173802]. A literature review estimated the highest frequency in Asia, "(16/39, 41%, particularly in Japan and China)" [PMID:41822756]; this reflects reporting, not true prevalence.

Sex ratio is near parity: 21 males (42.9%) and 28 females (57.1%) among 49 reviewed patients [PMID:41822756]; 7 males and 5 females in the Brazil/UK/Germany series [PMID:38173802]. Sources disagree on male fertility: the review states "most male individuals were confirmed to be infertile or failed to reproduce" [PMID:41822756], whereas "One male patient had two children, supporting preserved fertility" [PMID:40199115].

Age: onset spans childhood to late adulthood. Adult onset was 64.6% (31/48) with mean onset 27 ± 20 years [PMID:41822756]; 58% of the Brazil/UK/Germany patients were adults [PMID:38173802]; the Japanese patients developed symptoms after age 30 [PMID:40199115].
## 10. Diagnostics

### Summary of the diagnostic approach

No formal clinical diagnostic criteria for CLCN2-related leukoencephalopathy (LKPAT/CC2L) appear on the cards. Diagnosis rests on a recognisable MRI pattern in a patient with often nonspecific neurological findings, confirmed by molecular testing. GeneReviews states: "The diagnosis of CLCN2-related leukoencephalopathy is established in a proband by identification of biallelic pathogenic variants in CLCN2 on molecular genetic testing." [PMID:26539602] A radiology report agrees that the MRI pattern should lead to genetic testing: "Neuroimaging plays a fundamental role in the identification of CLCN2-related leukoencephalopathy, which has a typical magnetic resonance imaging pattern that, when recognized, should promote proper genetic study for diagnostic confirmation." [PMID:36565320]

### Laboratory tests and biomarkers

No disease-specific laboratory test or fluid biomarker is carded. In a Turkish case series of three adult women with genetically verified CC2L, "All laboratory tests were normal." (human clinical, n=3) [PMID:28746943]. No omics-based diagnostic is described on any card, so none is established.

### Neuroimaging

**Core pattern.** In a 12-patient case series with biallelic CLCN2 variants, "All patients demonstrated typical MRI changes" [PMID:38173802]. These were T2 hyperintensity in the posterior limbs of the internal capsules, midbrain cerebral peduncles, middle cerebellar peduncles and cerebral white matter [PMID:38173802]. The authors stress that "although the imaging appearance is uniform, the phenotypic expression of this disorder is highly heterogeneous." [PMID:38173802] Other series match this:

- Three Turkish women had bilateral T2 hyperintensity and diffusion restriction in the posterior limbs of the internal capsules, the midbrain cerebral peduncles and the middle cerebellar peduncles [PMID:28746943].
- A Japanese series described "typical MRI findings of symmetrical high signal intensities on the DWIs/T2WIs of the middle cerebellar peduncles (MCPs)" [PMID:40199115].
- An 18-year-old woman with a homozygous frameshift had confluent T1 hypointensity and T2 hyperintensity. Involvement was symmetric in the posterior limb of the internal capsule (PLIC) and in the cerebral and middle cerebellar peduncles. The pons, cerebellar white matter, corpus callosum, corticospinal tracts and periventricular/subcortical white matter were also involved, with diffusion restriction in the PLICs and corpus callosum [PMID:39074340].

**Diffusion restriction and intramyelinic oedema.** In the discovery cohort, "MRI showed restricted diffusion suggesting myelin vacuolation" (human cohort, exome-sequenced) [PMID:23707145]. Intramyelinic oedema is thus inferred from DWI; no CLCN2 patient biopsy appears on the cards.

**Contrary finding on DWI.** A 56-year-old Tunisian woman homozygous for c.1709G>A (p.Trp570Ter) had "Diffusion‐weighted imaging (DWI) showed hyperintensity in the pathological areas without restriction on the apparent diffusion coefficient (ADC) map." [PMID:36583195] Diffusion restriction is therefore typical but not invariable.

**Childhood versus adult pattern.** Discovery-cohort MRI showed restricted diffusion that was "confined to the specified white matter structures in adult patients, and more diffusely involved the brain white matter in paediatric patients." [PMID:23707145]

**Bright tree appearance.** A boy had wide areas of subcortical white matter diffusion restriction, the 'bright tree appearance', on DWI during aseptic meningitis at age 6. It "was transient, seen only during the acute phase of the aseptic meningitis." [PMID:32173090] At age 13 he had no intellectual disability or neurological abnormalities, and exome sequencing found homozygous c.61dupC (p.(Leu21Profs*27)) [PMID:32173090].

**MR spectroscopy.** In a single Japanese patient, MRS of normal-appearing white matter "revealed decreased choline content." [PMID:38975464] The authors call this "the first evidence of decreased choline levels in CC2L, highlighting the superior sensitivity of MRS over MRI." [PMID:38975464] This rests on one case; the sensitivity claim is the authors' own.

**Other imaging features and presymptomatic changes.** One of four Japanese patients had calcifications on the cerebral and cerebellar surfaces [PMID:40199115]. Holla and colleagues argue that "The MRI changes precedes the neurological symptoms as there are reports of subclinical CC2L" [PMID:37476307]; their Case 1 was referred after an MRI done for headache and backache [PMID:37476307].

### Electrophysiology and functional tests

- **Evoked potentials.** In Holla Case 1, nerve conduction was normal, but "the latency of visual, brainstem auditory and somatosensory evoked potentials were prolonged." [PMID:37476307] One Turkish patient had a unilateral P100 latency increase on visual evoked potentials with an otherwise normal ophthalmologic examination [PMID:28746943].
- **Ophthalmology and audiology.** GeneReviews recommends ophthalmologic examination and audiologic assessment every 2–3 years as surveillance [PMID:26539602]. The HPO-derived disease annotation, based on six individuals, lists visual field defect (4/6) and optic neuropathy (2/6) [OMIM:615651].
- **EEG.** No EEG findings are carded. One series reports prominent seizures [PMID:38173802], whereas GeneReviews calls it unresolved whether epilepsy is "part of the phenotypic spectrum or unrelated findings." [PMID:26539602]
- **Biopsy and histology.** No tissue pathology from CLCN2 patients appears on any card. The cards report post-mortem human brain immunohistochemistry only for ClC-2 localisation: "We detected ClC-2 in all components of the panglial syncytium, enriched in astrocytic endfeet at the perivascular basal lamina, in the glia limitans, and in ependymal cells." [PMID:23707145]

### Genetic testing

**Strategy.** Confirmation is by finding biallelic pathogenic CLCN2 variants [PMID:26539602]. The cards support exome sequencing (WES) as the route used in most reports. The discovery study used exome sequencing, Sanger sequencing and mRNA analysis [PMID:23707145]. The 12-patient series used "either whole-exome sequencing or focused/panel-based sequencing" [PMID:38173802]. A targeted approach also worked: in a Japanese series, CLCN2 was searched in undiagnosed leukoencephalopathy with MCP signs, and four patients with CC2L were identified. The authors "emphasize the importance of considering this disease in the differential diagnoses of leukoencephalopathy with MCP signs." [PMID:40199115] No card evaluates the diagnostic yield of leukodystrophy panels, and none gives whole-genome sequencing data.

**Interpretation problems.**

- Variant calls can be hard. In Holla Case 2, a homozygous missense variant, p.Phe379Leu, "could only be classified as a variant of uncertain significance according to the ACMG guidelines" despite a classical MRI [PMID:37476307]. Case 1's frameshift (c.1542_1543delAG) was classified pathogenic (PVS1, PM2, PP3) [PMID:37476307].
- ClinVar holds 809 records for CLCN2. A retriever's tally found 88 records classified pathogenic or likely pathogenic, 22 of them with the leukoencephalopathy trait and 16 with familial hyperaldosteronism type II. Among all records, 407 were of uncertain significance, 207 likely benign and 35 conflicting (database; the tally was computed from saved records, not all of which were kept) [NCBIGene:1181].
- The familial hyperaldosteronism records reflect a different disease; loss of function is the mechanism for CC2L [PMID:23707145]. In heterologous expression, patient variants reduce channel function and plasma membrane expression [PMID:28905383]; no functional assay is validated for clinical use on the cards.

**Recurrent variants.** The c.61dup (p.(Leu21Profs*27)) allele is described as "relatively common in the Japanese population" [PMID:38975464], with an allele frequency of 0.002152 that raises "the possibility of a relatively high prevalence of CC2L in Japan." [PMID:40199115] c.1709G>A (p.Trp570Ter) was seen in two unrelated North African patients before the Tunisian case [PMID:36583195]. A 2026 literature review of 32 pathogenic variants found 43.8% missense, 34.4% frameshift, 18.8% nonsense and 3.1% in-frame deletion [PMID:41822756].

**Other genetic tests (CMA, karyotype, FISH, mtDNA, repeat expansion).** No card addresses these tests. They are not part of the confirmatory pathway on the cards, which rely on sequence-level identification of biallelic variants [PMID:26539602]. The cards do not say when they would be indicated for a differential.

**Family testing.** GeneReviews states that "carrier testing for at-risk family members and prenatal and preimplantation genetic testing for CLCN2-related leukoencephalopathy are possible" once the variants are known [PMID:26539602]. Consanguinity is frequent: 62.2% (28/45) in a literature review [PMID:41822756].

### Differential diagnosis

The cards support the following differentials.

| Differential | Distinguishing information from cards |
|---|---|
| X-linked CMT (CMT1X, GJB1) | A seventh patient in the discovery cohort had an X-linked family history and a GJB1 mutation, not CLCN2 [PMID:23707145]. A 40-year-old Japanese man with hemizygous GJB1 p.Pro174Ser had nystagmus, prominent spastic paraplegia, mild cerebellar ataxia and subclinical peripheral neuropathy, and his phenotype resembled GJC2 and CLCN2 phenotypes, attributed to the shared role in ion and water balance [PMID:39232641]. One CLCN2 patient with nerve conduction testing had normal conduction [PMID:37476307]. |
| LMNB1 duplication leukodystrophy | Listed with CMT1X/GJB1 and PMLD as the main MRI-based differentials; the LMNB1 form is autosomal dominant and adult onset [PMID:28746943]. |
| Pelizaeus-Merzbacher-like disease (PMLD) | Listed as an MRI-based differential [PMID:28746943]. |
| MLC (MLC1/GLIALCAM) | A different vacuolating leukodystrophy that shares the ion–water homeostasis axis [PMID:32372403, PMID:40737881]. GlialCAM forms a complex with ClC-2 and MLC1 [PMID:28905383]. CLCN2 sequencing in 18 MLC patients without MLC1 mutations gave "no evidence suggesting that the CLCN2 gene is involved in MLC" [PMID:20187760], so the two are separate genetic entities. |
| Gain-of-function CLCN2 disease (familial hyperaldosteronism type II) | Appears in ClinVar under the same gene but is a distinct condition [NCBIGene:1181]. |

### Screening

The cards describe no population-based or newborn screening. Orimo and colleagues raise the possibility of "a relatively high prevalence of CC2L in Japan" from the allele frequency [PMID:40199115], but no screening programme is proposed. A 2026 review attributes underdiagnosis to "high variability in clinical presentation" [PMID:41822756].

### Ontology suggestions (suggested terms)

HP:0001251 (Ataxia); HP:0002315 (Headache); HP:0001257 (Spasticity); NCIT diagnostic terms: Magnetic Resonance Imaging; Magnetic Resonance Spectroscopy; Whole Exome Sequencing; Visual Evoked Potential; Brainstem Auditory Evoked Potential (labels suggested, IDs not asserted).
## 11. Outcome/Prognosis

### 11.1 Survival and mortality

No survival analysis, life-expectancy estimate or mortality figure appears in the cards. The only statements are qualitative. Holla et al. write that the syndrome tends to be mild, "remain stable or progress extremely slowly with prolonged survival" [PMID:37476307]. Ohira et al. state that "Most CC2L patients demonstrate mild clinical phenotypes with prolonged survival" [PMID:39443882]. Neither is survival data. No card gives an age at death.

### 11.2 Disability and ambulation

GeneReviews states that "Affected individuals remain ambulatory, do not require support for walking, and rarely become blind" [PMID:26539602]. The Brazil-led series likewise noted that all individuals reported before it had remained ambulatory [PMID:38173802]. That series then identified exceptions. One patient with pure spastic paraplegia became wheelchair-bound at 50 after stab wounds to the chest and abdomen, and the authors found no earlier report of CLCN2 spastic paraplegia causing loss of ambulation [PMID:38173802]. They say it is not clear whether the trauma caused the deterioration, "despite a clear temporal association" [PMID:38173802]. In an Iraqi family, a woman was wheelchair-bound with spastic paralysis at 24 [PMID:36879630]. Both affected siblings were also homozygous for CYP2U1 (SPG56), and the CLCN2 variant was a VUS, so this outcome cannot be attributed to CLCN2 alone [PMID:36879630].

A Tunisian woman developed ataxia, dysarthria and mild spastic paraplegia after 7 years of stable headache [PMID:36583195]. At the mild extreme, a woman followed for 17 years and a child with a transient bright tree appearance had no or minimal neurological deficit [PMID:39443882; PMID:32173090]. Cognitive outcome is variable. In the 12-patient series, 5 (42%) had cognitive decline ranging from developmental delay to late-onset dementia, but most were cognitively normal [PMID:38173802]. Visual impairment is usually mild, and blindness is rare [PMID:26539602].

### 11.3 Quality of life

No quality-of-life instrument, disability score, or patient-reported outcome measure is reported in the cards. The only rating-scale value is an ICARS score of 15 in one 18-year-old woman with mild incoordination [PMID:37476307]. Care is supportive, aiming to "improve motor function" [PMID:26539602]. Ohira et al. report that symptoms were "successfully controlled" or "manageable" with supportive care [PMID:39443882]. Fertility evidence is inconsistent (Section 3.4): azoospermia in some men [PMID:36879630], two children in a Japanese man [PMID:40199115].

### 11.4 Complications

Complications are mostly case-level. Seizures were present in 3/12 patients and were mostly tonic-clonic [PMID:38173802]. They were controlled with antiepileptic drugs in a Japanese infant [PMID:30077506]. Ohira et al. note that this child's convulsions "did not recur" [PMID:39443882]. An adult with isolated paroxysmal non-kinesigenic dyskinesia showed "remarkable response to carbamazepine" [PMID:41320903]. Ocular complications include cataract, macular atrophy and peripheral pigmentation [PMID:38028614]. Cerebellar atrophy progressed slightly over 17 years in one patient [PMID:39443882].

### 11.5 Recovery potential

No disease-modifying therapy is named in GeneReviews, whose management is supportive: physical therapy and rehabilitation, special education, treatment of headache and guidance for visual impairment [PMID:26539602]. Clinical recovery of established deficits is not documented. Two forms of improvement are documented. First, symptom remission with supportive care (vertigo and headache in the 17-year case) [PMID:39443882]. Second, MRI normalisation of some characteristic findings in other patients, which Ohira et al. report from the literature [PMID:39443882]. The transient bright tree appearance resolved after aseptic meningitis [PMID:32173090]. The Brazil-led authors speculate that understanding ion and water homeostasis pathways "might lead to strategies aimed at controlling or reversing myelinic oedema" [PMID:38173802]; no treatment trial is in the cards.

### 11.6 Prognostic factors and biomarkers

No validated prognostic factor or biomarker is available. Genotype-phenotype correlation is explicitly lacking: six homozygous p.Trp570Ter patients differed in onset and phenotype, and "The lack of genotype–phenotype correlation in the small number of case reports to date is reinforced by this report" [PMID:38173802]. Ohira et al. suggest that symptom severity and onset might track "the extent of ClC-2 loss-of-function" and that compound heterozygosity including c.61dup may predict later and milder disease; this is a hypothesis from one patient [PMID:39443882]. MRI is diagnostic and not prognostic. Extensive MRI changes coexist with mild disease: "Even though the MRI findings are often extensive, the clinical syndrome tend to be mild" [PMID:37476307]. Lesions persisted for 17 years without clinical deterioration in one patient [PMID:39443882]. A single case of reduced choline on MR spectroscopy was proposed as more sensitive than MRI, but its prognostic value is untested [PMID:38975464].

### 11.7 Evidence limitations

Patient counts differ by source and date: 31 individuals from 30 families in GeneReviews [PMID:26539602], 49 in a later review [PMID:41822756], and six patients behind the Orphanet and OMIM annotations [OMIM:615651]. Long-term outcome rests on isolated case reports, with no natural-history cohort.
## 12. Treatment

### Overall position

No disease-modifying therapy for CLCN2-related leukoencephalopathy is described on any card. GeneReviews frames management as "Treatment of manifestations: Supportive care" [PMID:26539602]. A Japanese review of inherited white-matter disorders, which lists CLCN2 disease with MLC as disorders of myelin water homeostasis, states: "Although the number of analyzed cases is very small, establishing a radical treatment is still necessary." [PMID:40737881] The strongest therapeutic evidence is preclinical (in vitro and mouse). No human treatment trial of any kind is on the cards.

### Pharmacotherapy and symptomatic treatment

The only drug-related management line in the GeneReviews text is "treatment of headache" within "Supportive care including physical therapy and rehabilitation to improve motor function, special education as needed, treatment of headache, guidance for visual impairment." [PMID:26539602] The cards name no specific headache agent, no antiseizure drug and no treatment for tremor, spasticity or psychiatric symptoms. Headache is common enough to be named in GeneReviews [PMID:26539602], but the cards give no treatment-response data. Seizures are reported as prominent in a 12-patient series [PMID:38173802], while GeneReviews says it is unknown whether epilepsy is part of the phenotype [PMID:26539602]; seizure management cannot be informed from these cards.

**Pharmacogenomics:** none is described on any card.

### Supportive care, rehabilitation and surveillance

GeneReviews recommends physical therapy and rehabilitation, special education as needed, and guidance for visual impairment [PMID:26539602]. Surveillance is "Annual: neurologic examination. Every 2-3 years: ophthalmologic examination and audiologic assessment." [PMID:26539602] The non-neuro card from the same source adds that male infertility is addressed by a male infertility specialist [PMID:26539602]. Reports differ on male fertility. A 2026 literature review says "most male individuals were confirmed to be infertile or failed to reproduce" [PMID:41822756], whereas a patient in Holla and colleagues had no infertility, in contrast to earlier azoospermia reports [PMID:37476307]. The reproductive options are carrier testing of at-risk relatives and prenatal and preimplantation genetic testing once the variants are known [PMID:26539602].

### Treatment outcomes and prognosis relevant to care

Reports of long-term outcome after supportive care are sparse. GeneReviews states that "Affected individuals remain ambulatory, do not require support for walking, and rarely become blind." [PMID:26539602] A case series described courses as "stable or very slowly progressive" [PMID:28746943]. No intervention-specific outcome is reported, so the cards do not show whether any supportive measure alters the course.

### Preclinical and mechanistic therapeutic targets

**Hsp90 inhibition (17-AAG), in vitro.** In HEK293T cells expressing human ClC-2, mouse testis tissue and MA-10 mouse Leydig cells, "treatment with the Hsp90-targeting small molecule 17-allylamino-17-demethoxygeldanamycin (17-AAG) substantially boosted ClC-2 protein expression." [PMID:34070744] It "effectively increased both total and cell surface protein levels of leukodystrophy-causing loss-of-function ClC-2 mutant channels." [PMID:34070744] The mutants included A500V and G503R, which had lower total protein than wild type [PMID:34070744]. 17-AAG "has been extensively tested in a wide variety of different clinical trials as a tumor suppression drug" [PMID:34070744], but all effects were in cell lines and tissue, with no patient or in vivo efficacy or safety data. This is a hypothesis for missense variants with a trafficking defect, not for truncating variants such as c.61dupC.

**GlialCAM/MLC1 stabilisation, in vitro.** Co-expressing GlialCAM rescued the function of mutant A500V-ClC-2 by modifying gating, and "GlialCAM also restored the PM levels of the channel by impeding its turnover at the PM." [PMID:28905383] The rescue was partial [PMID:28905383]. No therapeutic agent is attached to this finding.

**Astrocytic ClC-2 and SPP1–CD44, mouse and human iPSC.** Dysfunctional ClC-2 in astrocytes, from mouse models and from human iPSC-derived astrocytes, impairs oligodendrocyte lineage development in vitro and delays remyelination in vivo [PMID:40841755]. "Transcriptomic analyses identified SPP1 as a key inhibitory factor on remyelination, secreted from ClC-2-deficient astrocytes." [PMID:40841755] SPP1 acts "by interacting with CD44 on oligodendrocyte progenitor cells", and overexpression exacerbated while downregulation alleviated demyelination [PMID:40841755]. iPSC-derived astrocytes from a CC2L patient also showed increased SPP1 [PMID:40841755]. SPP1/CD44 is a candidate target, supported only by an abstract that describes no therapeutic intervention in patients.

**ClC-2 modulators.** Lubiprostone is an FDA-approved drug with ClC-2 activation as its "presumed mechanism of action" [PMID:35680165]. In T84 intestinal epithelial cells, the selective ClC-2 inhibitor AK-42 reduced cAMP-induced secretory current by only 15% (CFTR inhibition gave 2–3 fold more) and lubiprostone-induced current by 20% [PMID:35680165]. The authors conclude that "lubiprostone is not a selective Clc-2 activator, but general activator of cAMP-gated ion channels in human intestinal epithelial cells." [PMID:35680165] These data are from an intestinal cell line, and no card tests lubiprostone or any ClC-2 activator in CC2L. Because the disease arises from loss of function [PMID:23707145], an activator could in principle help missense variants that retain some function. This is my inference, and the lubiprostone data argue against assuming a selective ClC-2 effect. AK-42 is an inhibitor and would not be a candidate therapy.

### Gene, cell and RNA therapy

No gene therapy, cell therapy or RNA-based therapy for CLCN2 disease appears on any card. The only gene-therapy precedent is for a related disease, MLC, in the Mlc1 knockout mouse. An AAV carrying human MLC1 under the GFAP promoter was injected into the cerebellar subarachnoid space at 2 months (preventive) or at 5 or 15 months (therapeutic) [PMID:32372403]. It "restored the adhesion molecule GlialCAM and the chloride channel ClC-2 localization in Bergmann glia", and "myelin vacuolation was extremely reduced in treated mice at all ages" [PMID:32372403]. The authors state that "There is no therapy for MLC patients, only supportive treatment." [PMID:32372403] The target disease is MLC, not CLCN2 loss of function. Surgery is not applicable on the cards.

### Clinical trials

The cards include no ClinicalTrials.gov record. I cannot state whether any disease-specific trial exists.

### Suggested strategy

The cards support this order of care: genetic confirmation; supportive care with scheduled neurological, ophthalmologic and audiologic surveillance; family testing [PMID:26539602]; and investigational approaches (17-AAG, GlialCAM, SPP1/CD44, astrocyte-directed gene delivery) kept within research. A personalised approach by variant class is conceivable: 17-AAG-type proteostasis correction for missense variants with reduced expression [PMID:34070744], and none described for truncating variants.

### Suggested NCIT terms (labels only; IDs not asserted)

- Supportive care: Supportive Care
- Physical therapy and rehabilitation: Physical Therapy; Rehabilitation
- Special education: Special Education
- Headache treatment: Analgesic Therapy (generic; no specific agent carded)
- Surveillance: Neurological Examination; Ophthalmic Examination; Audiometry
- Genetic counselling: Genetic Counseling; Prenatal Diagnosis; Preimplantation Genetic Testing
- 17-AAG: Tanespimycin (research use)
- Lubiprostone: Lubiprostone (not carded as therapy for CC2L)
- Gene therapy (AAV-MLC1, preclinical, related disease): Gene Therapy
## 13. Prevention

The cards contain no prevention trial, screening programme or disease-specific prophylaxis. What follows is genetic prevention, from GeneReviews and case reports.

### Primary prevention

Primary prevention is possible only through genetic risk assessment and reproductive choice. GeneReviews states that the optimal time to determine genetic risk and discuss prenatal and preimplantation testing is before pregnancy [PMID:26539602]. Immunization is not applicable: no card links the disease to infection or vaccination. Public-health and environmental interventions are also not applicable. The GeneReviews text retrieved has no statement on fever, head trauma or other environmental triggers for CLCN2-related leukoencephalopathy [PMID:26539602], and no environmental factor was reported in the one index patient who was asked [PMID:38173802].

### Secondary prevention: screening, early detection and risk stratification

Newborn screening: no card describes newborn screening for this disease, so it is not available as far as the evidence shows. Targeted testing of relatives is available instead. "Once the CLCN2 pathogenic variants have been identified in an affected family member, carrier testing for at-risk family members and prenatal and preimplantation genetic testing for CLCN2-related leukoencephalopathy are possible" [PMID:26539602]. GeneReviews recommends molecular testing of the parents of a proband, to confirm both are heterozygous and allow reliable recurrence risk assessment [PMID:26539602].

Risk stratification centres on siblings of the proband. GeneReviews advises clarifying "the genetic status of older and younger sibs of a proband in order to identify as early as possible those who would benefit from early diagnosis and routine surveillance" [PMID:26539602]. This matters because the disease can be subclinical or mild: homozygotes have been found with little or no neurological disease (a homozygous p.His590Pro case, a brother initially considered unaffected) [PMID:28473625] [PMID:36879630]. One report states that "The MRI changes precedes the neurological symptoms as there are reports of subclinical CC2L" [PMID:37476307]. A 2026 case report adds that men with infertility and characteristic white-matter MRI changes "should be tested for CLCN2-related leukoencephalopathy" [PMID:41822756].

### Tertiary prevention

Tertiary prevention is surveillance and supportive care, not disease modification. GeneReviews lists annual neurologic examination and ophthalmologic examination and audiologic assessment every 2-3 years, with supportive care including physical therapy, special education, headache treatment and guidance for visual impairment [PMID:26539602]. No disease-specific drug therapy is named in the management text [PMID:26539602]. Affected individuals "remain ambulatory, do not require support for walking, and rarely become blind" [PMID:26539602].

### Genetic counselling

- Recurrence risk: if both parents are heterozygous, "each sib of an affected individual has at conception a 25% chance of being affected, a 50% chance of being an asymptomatic carrier" (the remaining 25% is unaffected non-carrier); heterozygotes are asymptomatic [PMID:26539602].
- Counselling on offspring risks and reproductive options is appropriate for affected, carrier or at-risk young adults [PMID:26539602].
- The chapter notes that professionals and families may differ in perspective on prenatal testing [PMID:26539602]. One case report states "Prenatal genetic testing is essential to prevent the birth of affected children." [PMID:41822756]. This is a stronger opinion than GeneReviews.
- Consanguinity was reported in 62.2% (28/45) of patients [PMID:41822756], so counselling in consanguineous families is a frequent need.

No card documents an actual prenatal or preimplantation diagnosis for CLCN2-related leukoencephalopathy. The only prenatal-diagnosis case on the cards is for MLC1-related MLC, where a couple "gave birth to an unaffected baby" [PMID:37928140].

### Behavioural interventions and prophylaxis

No behavioural or prophylactic measure is evidenced for CLCN2-related leukoencephalopathy. Avoiding head trauma is evidenced only by analogy with other disorders, not by CLCN2 data:

- In MLC (a different disease), GeneReviews says "Contact sports and other activities associated with a high risk of head trauma should be avoided." [PMID:20301707]. Seizures there are "frequently precipitated by minor head trauma" [PMID:20301707].
- In vanishing white matter disease (EIF2B-related), expert consensus says minor head trauma "should be avoided as much as reasonably possible" and recommends avoiding and treating fever [PMID:41232062].
- For CLCN2, one patient showed worsening after trauma, but "It is not clear whether the trauma had any causal association with disease worsening in this patient, despite a clear temporal association." [PMID:38173802]. No such advice is made for CLCN2 disease.

### Suggested NCIT terms (suggestions only)

Genetic counseling; prenatal diagnosis; preimplantation genetic diagnosis; genetic screening (carrier testing); supportive care. NCIt concept IDs are not on the cards and are not given here.
## 14. Other Species / Natural Disease

### Taxonomy and orthologs
Species with CLCN2 ortholog or disease data are human (NCBITaxon:9606), mouse (NCBITaxon:10090), rat (NCBITaxon:10116), zebrafish (NCBITaxon:7955) and the corn snake *Pantherophis guttatus* (NCBITaxon:94885). Of these, the cards give 94885 directly [OMIA:002927-94885]; the other IDs are standard NCBI Taxonomy IDs, not drawn from the cards. Rat appears only through the UniProt entry, whose phosphorylation annotation ("Phosphorylated. Activated by dephosphorylation.") is inferred from rat P35525 [UniProt:P51788]. No other species have cards.

| Species | Gene | Record | Note |
|---|---|---|---|
| Human | CLCN2, 3q27.1 | NCBI Gene 1181 [NCBIGene:1181]; [HGNC:2020] | HGNC lists UniProt P51788 and Ensembl ENSG00000114859 [HGNC:2020] |
| Mouse | Clcn2, chromosome 16, 12.5 cM | NCBI Gene 12724, MGI:105061 [MGI:105061]; [NCBIGene:12724] | aliases include ClC-2, Clc2 and nmf240 [NCBIGene:12724] |
| Zebrafish | clcn2a, clcn2b, clcn2c | NCBI Gene IDs not on any card | three orthologs [PMID:25236920] |
| Corn snake | CLCN2 | OMIA:002927-94885 [OMIA:002927-94885] | colour-pattern trait |

The zebrafish genes arose by duplication: "clcn2a and clcn2b resulted from the teleost-specific whole genome duplication, while clcn2c arose from a gene duplication from clcn2b." [PMID:25236920] The paralogs show subfunctionalization, "with clcn2a being enriched in excitable tissues and clcn2c in ionocytes." [PMID:25236920] (comparative genomics and expression, abstract only).

### Breed and naturally occurring disease
Breed ontology (VBO) is not applicable: no domestic-breed disease is on the cards. No naturally occurring leukoencephalopathy from CLCN2 loss has been reported in any animal in the cards. The only natural CLCN2 variant on the cards is in the corn snake. OMIA entry OMIA:002927-94885 is "Coat/skin colour, CLCN2-related in Pantherophis guttatus (corn snake)" [OMIA:002927-94885]. The variant is a retroposon-splicing event in which "splicing of the retroposon results in a 397-bp insertion between exons 5 and 6" and "truncates the protein to only 205 aa" [OMIA:002927-94885]. The phenotype is "Skin colour pattern, stripe" [OMIA:002927-94885]. A second OMIA corn-snake entry, cross-referenced in this record, names CLCN2 as the gene for the amelanistic trait [OMIA:002927-94885]. This is database curation of a published corn-snake study (Montandon et al. 2025).

### Comparative pathology
The snake record gives no neurological or myelin phenotype. The card quotes the source as saying "most of the symptoms observed in humans [with mutations in CLCN2]" do not apply to snakes [OMIA:002927-94885]. A truncating CLCN2 allele therefore produces a pigment-pattern trait in the snake, not leukoencephalopathy. The cards do not say why. By contrast, mouse Clcn2 loss gives white-matter vacuolation, male infertility and retinal degeneration (see Section 15) [PMID:17567819; PMID:11250895]. MGI summarises null homozygotes as showing "abnormal brain morphology, male infertility, and abnormal eye morphology" [MGI:105061].

### Veterinary relevance and conservation
Veterinary relevance rests on the corn-snake trait and the mouse models. Natural-disease data are otherwise not available. Conservation is supported by function: GlialCAM targets zebrafish clc-2 proteins to cell junctions "as it does with mammalian ClC-2" [PMID:25236920]. In Xenopus oocytes zebrafish clc-2a and clc-2b gave inward-rectified chloride currents while clc-2c "remained inactive", and GlialCAM did not modify clc-2b rectification [PMID:25236920]. A formal sequence-identity analysis is not on the cards.

### Zoonotic potential
Not applicable: CLCN2-related leukoencephalopathy is an inherited loss-of-function disorder, not an infection.
## 15. Model Organisms

### Summary table

| Model | Genetic type | Key findings | Evidence |
|---|---|---|---|
| Constitutive Clcn2 knockout (Bösl 2001) | null | severe retinal and testicular degeneration, male infertility [PMID:11250895] | mouse |
| Same knockout (Blanz 2007) | null; het and hom | CNS myelin vacuolation, mild deficits [PMID:17567819] | mouse |
| Clcn2 nmf240 (Edwards 2010) | ENU point mutation | photoreceptor loss, leukoencephalopathy, male sterility [PMID:20071672] | mouse |
| Cell-type conditional knockouts; Clcn2op/op; Glialcam crosses (Göppner 2021) | conditional; knock-in | Sertoli/RPE dependence; astrocyte and oligodendrocyte contributions [PMID:33187987] | mouse |
| RPE lentiviral rescue (Hanke-Gogokhia 2021) | knockout plus rescue | partial rescue of retina [PMID:34085737] | mouse |
| Glialcam-null; Mlc1 knockout | MLC models, not CLCN2 | intramyelinic vacuoles [PMID:28695146; PMID:24647135] | mouse |
| Zebrafish clcn2a/b/c | orthologs | expression, currents [PMID:25236920] | in vitro and expression |
| hiPSC astrocytes | patient mutation | SPP1 up, oligodendrocyte lineage suppressed [PMID:40841755] | in vitro |
| HEK293T, oocytes | heterologous expression | channel biophysics, proteostasis [PMID:34070744; PMID:25236920] | in vitro |

### Knockout mice
The first Clcn2 knockout was reported as lacking "overt abnormalities except for a severe degeneration of the retina and the testes, which led to selective male infertility" [PMID:11250895]. Seminiferous tubules lacked lumina and germ cells failed to complete meiosis. Photoreceptors "degenerated between days P10 and P30", and RPE current was severely reduced at P36 [PMID:11250895]. The authors proposed that ClC-2 loss kills cells that depend on supporting cells forming the blood-testis and blood-retina barriers [PMID:11250895].

Blanz 2007 added the brain phenotype. Their abstract reports that "the white matter of the brain and spinal cord of ClC-2 knock-out mice developed widespread vacuolation that progressed with age", with "Fluid-filled spaces appeared between myelin sheaths of the central but not the peripheral nervous system." [PMID:17567819] Neuronal morphology seemed normal. Deficits besides blindness were mild, including slowed central auditory conduction, and no knockout had a lowered seizure threshold [PMID:17567819]. The same paper judged that several epilepsy-associated human ClC-2 variants "most likely represent innocuous polymorphisms" [PMID:17567819].

The two descriptions of the same knockout differ. The 2001 abstract reports no overt abnormality beyond retina and testis [PMID:11250895], while later work describes slowly developing leukodystrophy [PMID:33187987]. Heterozygotes also differ between reports. Blanz found "no detectable functional or morphological consequences" [PMID:17567819]. Edwards found that nmf240 heterozygotes with normal retinal histology had a reduced ERG light peak generated by the RPE [PMID:20071672].

### ENU nmf240 allele
nmf240 is an ENU-induced recessive allele. A C-T change at nucleotide 1063 "converts a glutamine to a stop codon", although the paper calls it missense [PMID:20071672]. Homozygotes lose photoreceptors by 14 days, preceded by RPE apical microvilli elongation, and have "leukoencephalopathy in multiple brain areas and male sterility" [PMID:20071672]. The phenotype "closely resembles that reported for Clcn2 knockout mice" [PMID:20071672].

### Conditional knockouts and Glialcam crosses
Göppner 2021 used constitutive, Sertoli, germ-cell, RPE, oligodendrocyte and astrocyte knockouts [PMID:33187987]. Sertoli-specific loss reproduced the testis phenotype and RPE-specific loss reproduced retinal degeneration. The authors conclude that degeneration "is owed to the lack of ClC-2 in “nursing” Sertoli and RPE cells" [PMID:33187987]. In brain, "additional disruption in astrocytes significantly worsened the vacuolization seen with oligodendrocyte-specific Clcn2 disruption." [PMID:33187987] Clcn2op/op mice, with an N-terminal deletion that opens the channel, had normal-appearing brain. Vacuolization was "indistinguishable in Clcn2op/op;Glialcam−/− brain", which the authors say refutes the hypothesis that GLIALCAM-related leukodystrophy is due to reduced ClC-2 activity [PMID:33187987]. The paper also notes azoospermia in a male patient with subclinical CLCN2-related leukodystrophy [PMID:33187987]. No fertility cohort data are on the cards, so male fertility in patients remains unsettled.

### Retinal rescue
In knockouts, outer nuclear layer thinning runs P7 to P14 and degeneration is complete at 1 month. ERG shows loss of "practically all electric activity" [PMID:34085737]. CLC-2 is not needed for early photoreceptor development. Without CLC-2, apical MCT1 localization in RPE is perturbed. Lentiviral RPE re-expression (hBest1 promoter) "reduces the severity of photoreceptor degeneration and rescues apical localization of MCT1" [PMID:34085737]. This is partial rescue, not full prevention.

### Glialcam and Mlc1 models
These model MLC, not CLCN2 disease, and serve as mechanism partners. Glialcam-null mice have "large vacuoles throughout the white matter", intramyelinic, with no gray-matter vacuoles or neuronal loss [PMID:28695146]. Hoegg-Beiler 2014 found that ClC-2 is unnecessary for MLC1 and GlialCAM localization, while GlialCAM and MLC1 are needed to target and modify ClC-2 in oligodendrocytes [PMID:24647135]. GlialCAM was identified as a ClC-2 binding partner that targets it to junctions and increases its currents [PMID:22405205]. AAV MLC1 gene therapy in the Mlc1 knockout restored GlialCAM and ClC-2 localization in Bergmann glia and strongly reduced vacuolation [PMID:32372403]. That is a mouse result in a different disease.

### Zebrafish, hiPSC and heterologous systems
Zebrafish clcn2a/b/c were characterised only by expression and oocyte electrophysiology, so no zebrafish knockout phenotype is available [PMID:25236920]. Yang 2026 reports that dysfunctional astrocytic ClC-2, in mouse and hiPSC models, "impairs oligodendrocyte lineage cell development in vitro and delays remyelination in vivo" [PMID:40841755]. The effect was mediated by astrocyte-secreted SPP1 acting on CD44 on progenitors. The same SPP1 increase and suppression were seen in hiPSC astrocytes with a CLCN2 mutation from a CC2L patient [PMID:40841755]. HEK293T cells expressing human ClC-2 showed that the Hsp90 inhibitor 17-AAG increased total and surface levels of leukodystrophy-linked loss-of-function mutant channels [PMID:34070744]. This is in vitro only.

### Phenotype match and limitations
Matches with human disease: white-matter myelin vacuolation and loss of ClC-2 causing leukodystrophy in mice and humans [PMID:33187987]. Mismatches: blindness and male infertility dominate the mouse phenotype, and the cards give no counterpart for most patients. Mouse neurological deficits are mild [PMID:17567819]. No mouse ataxia is documented on the cards. Most cards are abstract-only, and the cards give no systematic data on mouse strain background or on knock-in of patient variants.

### Applications and resources
The models support cell-type dissection, rescue studies (RPE) and mechanism work through GlialCAM and SPP1. MGI reports 60 phenotypes from 6 alleles [MGI:105061]. IMSR holdings are not on the cards.

## Open Questions

These are the evidence gaps reported by the section writers, plus parts of the research plan that the sources could not answer.

- **Epidemiology.** There is no population-based prevalence or incidence estimate, only the Orphanet class <1/1,000,000. Published patient counts (6, 31/30 families, 49) do not agree. Carrier frequency has not been estimated from gnomAD, and gnomAD allele counts lack population breakdowns for most variants.
- **Identifiers.** No ICD-11 code or disease-specific MeSH descriptor was found. The ICD-10 E75.2 mapping is an approximate (narrower-to-broader) Orphanet mapping.
- **Phenotype frequencies.** Frequencies come from small, overlapping series: the 6-patient HPO annotation of Depienne et al. 2013, the 12-patient Nóbrega et al. 2024 series, and the 49-patient Yu et al. 2026 review. No pooled, de-duplicated frequency table exists. Dystonia, paroxysmal dyskinesias, psychiatric and hearing features are known only from title-level or single-case reports.
- **Male fertility.** Sources conflict. Azoospermia is reported in single men, and one review states that most men are infertile. Against this, a Japanese patient fathered two children and a 32-year-old man was reported as fertile. The full GeneReviews frequency table could not be retrieved.
- **Natural history and prognosis.** There is no longitudinal cohort, staging system, survival or mortality data, quality-of-life instrument (only one ICARS score), or validated prognostic factor. Proposed genotype and MRS correlations rest on single cases.
- **Genotype–phenotype.** No correlation has been established. Homozygotes for p.Trp570Ter range from subclinical to wheelchair-bound. Several missense variants (e.g. p.Phe379Leu, p.Gly203Cys) remain VUS. HGVS cDNA nomenclature is incomplete for some variants, including p.Ala500Val.
- **Modifiers and environment.** No modifier genes, protective factors or gene–environment interactions are known. The trauma and fever/meningitis items are anecdotes, and evidence for these triggers comes only from the related diseases MLC and vanishing white matter disease.
- **Mechanism.** Chloride and water flux have not been measured directly in patient tissue, and no human neuropathology was found. No proteomic, metabolomic, single-cell, epigenetic or immune data exist. Patient variants have not been mapped onto the cryo-EM structure. It is unresolved how far the ClC-2 loss in GLIALCAM-related MLC contributes to that disease. Data on heterozygous mice are discordant.
- **Diagnostics.** No formal diagnostic criteria, panel or exome diagnostic-yield data, EEG series or histopathology are available.
- **Treatment.** No ClinicalTrials.gov trial specific to CLCN2 leukoencephalopathy was identified. Gene, cell and RNA therapies for CLCN2 do not exist even preclinically. Symptomatic drug responses (antiseizure drugs, carbamazepine for dyskinesia) come from single cases.
- **Other species and models.** No naturally occurring leukoencephalopathy has been reported in animals. There are no zebrafish knockout or patient-variant knock-in mouse models, and mouse ataxia and MRI phenotypes have not been characterised.

## References

- PMID:11250895, DOI:10.1093/emboj/20.6.1289 — Bosl et al. 2001. Male germ cells and photoreceptors, both dependent on close cell-cell interactions, degenerate upon ClC-2 Cl(-) channel disruption. evidence: citations/bosl-2001-male-germ-cells.md. https://pubmed.ncbi.nlm.nih.gov/11250895/
- PMID:12612585, DOI:10.1038/ng1121 — Haug et al. 2003. Mutations in CLCN2 encoding a voltage-gated chloride channel are associated with idiopathic generalized epilepsies. evidence: citations/haug-2003-clcn2-idiopathic-generalized-epilepsies.md. https://pubmed.ncbi.nlm.nih.gov/12612585/
- PMID:17567819, PMCID:PMC6672451, DOI:10.1523/JNEUROSCI.0338-07.2007 — Blanz et al. 2007. Leukoencephalopathy upon disruption of the chloride channel ClC-2. evidence: citations/blanz-2007-leukoencephalopathy-upon-disruption.md. https://pubmed.ncbi.nlm.nih.gov/17567819/
- PMID:19191339, DOI:10.1002/humu.20876 — Saint-Martin et al. 2009. Two novel CLCN2 mutations accelerating chloride channel deactivation are associated with idiopathic generalized epilepsy. evidence: citations/saint-martin-2009-clcn2-deactivation-idiopathic.md. https://pubmed.ncbi.nlm.nih.gov/19191339/
- PMID:19710717, DOI:10.1038/ng0909-1043 — Haug et al. 2009. Retraction: Mutations in CLCN2 encoding a voltage-gated chloride channel are associated with idiopathic generalized epilepsies. evidence: citations/haug-2009-retraction-clcn2-idiopathic.md. https://www.nature.com/articles/ng0909-1043
- PMID:20071672, DOI:10.1167/iovs.09-4887 — Edwards et al. 2010. Photoreceptor degeneration, azoospermia, leukoencephalopathy, and abnormal RPE cell function in mice expressing an early stop mutation in CLCN2. evidence: citations/edwards-2010-photoreceptor-degeneration-azoospermia.md. https://pubmed.ncbi.nlm.nih.gov/20071672/
- PMID:20187760, DOI:10.1089/gtmb.2009.0148 — Scheper et al. 2010. Analysis of CLCN2 as candidate gene for megalencephalic leukoencephalopathy with subcortical cysts. evidence: citations/scheper-2010-clcn2-candidate-mlc.md. https://pubmed.ncbi.nlm.nih.gov/20187760/
- PMID:20301707 — Min et al. 1993 (GeneReviews; text retrieved from current version). Megalencephalic Leukoencephalopathy with Subcortical Cysts. evidence: citations/min-1993-mlc-genereviews.md. https://www.ncbi.nlm.nih.gov/sites/books/NBK1535/
- PMID:22405205, PMCID:PMC3334819, DOI:10.1016/j.neuron.2011.12.039 — Jeworutzki et al. 2012. GlialCAM, a protein defective in a leukodystrophy, serves as a ClC-2 Cl(-) channel auxiliary subunit. evidence: citations/jeworutzki-2012-glialcam-clc2-auxiliary.md. https://pubmed.ncbi.nlm.nih.gov/22405205/
- PMID:23707145, DOI:10.1016/S1474-4422(13)70053-X — Depienne C et al. 2013. Brain white matter oedema due to ClC-2 chloride channel deficiency: an observational analytical study. evidence: citations/depienne-2013-brain-white-matter.md; citations/depienne-2013-clcn2-epi-abstract.md. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=23707145&rettype=medline&retmode=text
- PMID:24647135, DOI:10.1038/ncomms4475 — Hoegg-Beiler et al. 2014. Disrupting MLC1 and GlialCAM and ClC-2 interactions in leukodystrophy entails glial chloride channel dysfunction. evidence: citations/hoegg-beiler-2014-mlc1-glialcam-clc2.md. https://pubmed.ncbi.nlm.nih.gov/24647135/
- PMID:25128180, DOI:10.1212/WNL.0000000000000812 — Di Bella et al. 2014. Subclinical leukodystrophy and infertility in a man with a novel homozygous CLCN2 mutation. evidence: citations/dibella-2014-subclinical-leukodystrophy-azoospermia.md. https://pubmed.ncbi.nlm.nih.gov/25128180/
- PMID:25236920, DOI:10.1007/s00424-014-1614-z — Perez-Rius et al. 2015. Identification and characterization of the zebrafish ClC-2 chloride channel orthologs. evidence: citations/perez-rius-2015-identification-and-characterization.md. https://pubmed.ncbi.nlm.nih.gov/25236920/
- PMID:25745790, DOI:10.1016/j.parkreldis.2015.02.013 — Hanagasi et al. 2015. Secondary paroxysmal kinesigenic dyskinesia associated with CLCN2 gene mutation. evidence: citations/hanagasi-2015-secondary-paroxysmal-kinesigenic.md. https://pubmed.ncbi.nlm.nih.gov/25745790/
- PMID:26539602 — Adam et al. 1993 (GeneReviews; updated). CLCN2-Related Leukoencephalopathy. evidence: citations/adam-1993-clcn2-related-leukoencephalopathy.md; citations/min-2015-clcn2-related-leukoencephalopathy-genereviews.md. https://pubmed.ncbi.nlm.nih.gov/26539602/
- PMID:28473625, DOI:10.1136/jnnp-2016-315525 — Giorgio E et al. 2017. A novel homozygous change of CLCN2 (p.His590Pro) is associated with a subclinical form of leukoencephalopathy with ataxia (LKPAT). evidence: citations/giorgio-2017-novel-homozygous-his590pro.md. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=28473625&rettype=medline&retmode=text
- PMID:28695146, PMCID:PMC5497535, DOI:10.1002/acn3.405 — Bugiani et al. 2017. Megalencephalic leukoencephalopathy with cysts: the Glialcam-null mouse model. evidence: citations/bugiani-2017-megalencephalic-leukoencephalopathy-with.md. https://pmc.ncbi.nlm.nih.gov/articles/PMC5497535/
- DOI:10.1159/000478089, PMID:28746943 — Zeydan et al. 2017. Identification of 3 Novel Patients with CLCN2-Related Leukoencephalopathy due to CLCN2 Mutations. evidence: citations/zeydan-2017-three-novel-clcn2.md. https://karger.com/ene/article/78/3-4/125/125850/Identification-of-3-Novel-Patients-with-CLCN2
- PMID:28905383, PMCID:PMC5685823, DOI:10.1113/JP275087 — Gaitán-Peñas et al. 2017. Leukoencephalopathy-causing CLCN2 mutations are associated with impaired Cl- channel function and trafficking. evidence: citations/gaitan-penas-2017-leukoencephalopathy-causing.md. https://pubmed.ncbi.nlm.nih.gov/28905383/
- PMID:29403011, PMCID:PMC5018207, DOI:10.1038/s41588-018-0048-5 — Scholl et al. 2018. CLCN2 chloride channel mutations in familial hyperaldosteronism type II. evidence: citations/scholl-2018-clcn2-familial-hyperaldosteronism.md. https://pubmed.ncbi.nlm.nih.gov/29403011/
- PMID:29403012, DOI:10.1038/s41588-018-0053-8 — Fernandes-Rosa et al. 2018. A gain-of-function mutation in the CLCN2 chloride channel gene causes primary aldosteronism. evidence: citations/fernandes-rosa-2018-gain-of-function-clcn2.md. https://pubmed.ncbi.nlm.nih.gov/29403012/
- PMID:30077506, DOI:10.1016/j.braindev.2018.07.011 — Hoshi et al. 2019. A novel homozygous mutation of CLCN2 in a patient with characteristic brain MRI images - A first case of CLCN2-related leukoencephalopathy in Japan. evidence: citations/hoshi-2019-first-japanese-clcn2-patient.md. https://pubmed.ncbi.nlm.nih.gov/30077506/
- PMID:31291907, PMCID:PMC6617604, DOI:10.1186/s12883-019-1390-7 — Guo et al. 2019. CLCN2-related leukoencephalopathy: a case report and review of the literature. evidence: citations/guo-2019-clcn2-novel-nonsense-fulltext.md; citations/guo-2019-clcn2-related-leukoencephalopathy-case.md. https://pmc.ncbi.nlm.nih.gov/articles/PMC6617604/
- PMID:32173090, DOI:10.1016/j.braindev.2020.02.008 — Ozaki et al. 2020. A case of CLCN2-related leukoencephalopathy with bright tree appearance during aseptic meningitis. evidence: citations/ozaki-2020-bright-tree-aseptic-meningitis.md. https://pubmed.ncbi.nlm.nih.gov/32173090/
- PMID:32372403, DOI:10.1007/s13311-020-00865-y, PMCID:PMC7851290 — Sánchez et al. 2020. Cerebellar Astrocyte Transduction as Gene Therapy for Megalencephalic Leukoencephalopathy. evidence: citations/sanchez-2020-cerebellar-astrocyte-transduction.md. https://pubmed.ncbi.nlm.nih.gov/32372403/
- PMID:33187987, PMCID:PMC7949093, DOI:10.1074/jbc.RA120.016031 — Goppner et al. 2021. Cellular basis of ClC-2 Cl- channel-related brain and testis pathologies. evidence: citations/goppner-2021-cellular-basis-of.md. https://pmc.ncbi.nlm.nih.gov/articles/PMC7949093/
- PMID:34070744, DOI:10.3390/ijms22115859, PMCID:PMC8197790 — Fu et al. 2021. Regulation of ClC-2 Chloride Channel Proteostasis by Molecular Chaperones: Correction of Leukodystrophy-Associated Defect. evidence: citations/fu-2021-regulation-clc-proteostasis.md. https://pubmed.ncbi.nlm.nih.gov/34070744/
- PMID:34085737, PMCID:PMC8252757, DOI:10.1096/fj.202100349R — Hanke-Gogokhia et al. 2021. Apical CLC-2 in retinal pigment epithelium is crucial for survival of the outer retina. evidence: citations/hanke-gogokhia-2021-apical-clc-in.md. https://pmc.ncbi.nlm.nih.gov/articles/PMC8252757/
- PMID:35680165, PMCID:PMC4331234, DOI:10.1124/molpharm.122.000542 — Oak et al. 2022. Lubiprostone is non-selective activator of cAMP-gated ion channels and Clc-2 has a minor role in its prosecretory effect in intestinal epithelial cells. evidence: citations/oak-2022-lubiprostone-clc2-minor-role.md. https://pubmed.ncbi.nlm.nih.gov/35680165/
- PMID:36565320, DOI:10.1007/s00247-022-05577-3 — Abreu VS et al. 2023. Brain imaging findings in CLCN2-related leukoencephalopathy. evidence: citations/abreu-2023-brain-imaging-findings.md. https://pubmed.ncbi.nlm.nih.gov/36565320/
- PMID:36583195, PMCID:PMC9792646, DOI:10.1002/ccr3.6737 — Ben Mohamed et al. 2022. A Tunisian patient with CLCN2-related leukoencephalopathy. evidence: citations/ben-mohamed-2022-tunisian-clcn2.md. https://pmc.ncbi.nlm.nih.gov/articles/PMC9792646/
- PMID:36879630, PMCID:PMC9984871, DOI:10.1016/j.prdoa.2023.100189 — Almasoudi et al. 2023. Co-occurrence of CLCN2-related leukoencephalopathy and SPG56. evidence: citations/almasoudi-2023-clcn2-spg56.md. https://pmc.ncbi.nlm.nih.gov/articles/PMC9984871/
- PMID:37296152, PMCID:PMC10256776, DOI:10.1038/s41467-023-39218-6 — Ma et al. 2023. Cryo-EM structures of ClC-2 chloride channel reveal the blocking mechanism of its specific inhibitor AK-42. evidence: citations/ma-2023-cryo-em-clc2-ak42.md. https://pubmed.ncbi.nlm.nih.gov/37296152/
- PMID:37476307, PMCID:PMC10354607, DOI:10.1002/mdc3.13783 — Holla et al. 2023. CLCN2-Related Leukoencephalopathy in Two Unrelated Patients Due to Novel Variants. evidence: citations/holla-2023-clcn2-two-unrelated-novel.md. https://pmc.ncbi.nlm.nih.gov/articles/PMC10354607
- PMID:37928140, PMCID:PMC10622957, DOI:10.3389/fneur.2023.1253398 — Chen et al. 2023. Case report: Analysis of a gene variant and prenatal diagnosis in a family with megalencephalic leukoencephalopathy with subcortical cysts. evidence: citations/chen-2023-mlc-prenatal-diagnosis.md. https://pmc.ncbi.nlm.nih.gov/articles/PMC10622957/
- PMID:38028614, DOI:10.3389/fgene.2023.1278961 — Cheng et al. 2023. Case report: A frameshift mutation in CLCN2-related leukoencephalopathy and retinopathy. evidence: citations/cheng-2023-frameshift-clcn2-retinopathy.md. https://pubmed.ncbi.nlm.nih.gov/38028614/
- PMID:38173802, PMCID:PMC10763528, DOI:10.1093/braincomms/fcad273 — Nóbrega et al. 2024. Expanding the phenotypic spectrum of CLCN2-related leucoencephalopathy and ataxia. evidence: citations/nobrega-2024-clcn2-variant-fulltext.md; citations/nobrega-2024-clcn2-epi-excerpt.md; citations/nobrega-2024-expanding-phenotypic-spectrum-clcn2.md. https://pmc.ncbi.nlm.nih.gov/articles/PMC10763528/
- PMID:38975464, DOI:10.7759/cureus.61716, PMCID:PMC11225226 — Ochiai K et al. 2024. Chloride Voltage-Gated Channel 2 (CLCN2)-Related Leukoencephalopathy Exhibiting Reduced Choline Levels on Magnetic Resonance Spectroscopy. evidence: citations/ochiai-2024-clcn2-reduced-choline-mrs.md. https://pubmed.ncbi.nlm.nih.gov/38975464/
- PMID:39074340, DOI:10.1212/WNL.0000000000209702 — Garg et al. 2024. Distinctive Imaging Features in a Tremulous Patient With CLCN2-Related Leukoencephalopathy. evidence: citations/garg-2024-tremulous-clcn2-imaging.md. https://www.neurology.org/doi/10.1212/WNL.0000000000209702
- PMID:39232641, PMCID:PMC11373513, DOI:10.1186/s12883-024-03823-9 — Nakamura et al. 2024. Hereditary spastic paraplegia and extensive leukoencephalopathy: a case report of a unique phenotype associated with a GJB1/Cx32 p.Pro174Ser variant. evidence: citations/nakamura-2024-gjb1-spastic-leukoencephalopathy.md. https://pmc.ncbi.nlm.nih.gov/articles/PMC11373513/
- PMID:39443882, PMCID:PMC11520155, DOI:10.1186/s12883-024-03919-2 — Ohira M et al. 2024. CLCN2-related leukoencephalopathy with novel compound heterozygous variants followed with magnetic resonance imaging over 17 years: a case report. evidence: citations/ohira-2024-clcn2-17-years-mri.md. https://pubmed.ncbi.nlm.nih.gov/39443882/
- PMID:39779341, DOI:10.3760/cma.j.cn511374-20241014-00533 — Zhou et al. 2025. [Genetic analysis of a child with Leukoencephalopathy with ataxia caused by a homozygous variant of CLCN2 gene and a literature review]. evidence: citations/zhou-2025-childhood-onset-lkpat-china.md. https://pubmed.ncbi.nlm.nih.gov/39779341/
- PMID:40199115, DOI:10.1016/j.jns.2025.123486 — Orimo K et al. 2025. Clinical, neuroimaging and genetic findings in the Japanese case series of CLCN2-related leukoencephalopathy. evidence: citations/orimo-2025-japanese-case-series-clcn2.md. https://pubmed.ncbi.nlm.nih.gov/40199115/
- PMID:40513384, DOI:10.1016/j.parkreldis.2025.107918 — Bavdhankar et al. 2025. CLCN2-related leukoencephalopathy with ataxia (LKPAT) and dystonia in two unrelated Indian patients. evidence: citations/bavdhankar-2025-lkpat-dystonia-indian.md. https://pubmed.ncbi.nlm.nih.gov/40513384/
- PMID:40737881, DOI:10.1016/j.braindev.2025.104404 — Sasaki 2025. Inherited white matter disorders in Japan: focusing on demyelinating leukodystrophy. evidence: citations/sasaki-2025-inherited-white-matter-japan.md. https://pubmed.ncbi.nlm.nih.gov/40737881/
- PMID:40841755, DOI:10.1038/s41380-025-03159-x — Yang et al. 2026. Targeting astrocytic CLC2(CLCN2) restores myelin regeneration through inhibition of SPP1/CD44 signaling pathway in leukoencephalopathy. evidence: citations/yang-2026-targeting-astrocytic-clc.md. https://pubmed.ncbi.nlm.nih.gov/40841755/
- PMID:41232062, PMCID:PMC12615013, DOI:10.1212/WNL.0000000000214320 — van Voorst et al. 2025. Consensus-Based Expert Recommendations for Diagnosis and Clinical Management of Vanishing White Matter. evidence: citations/van-voorst-2025-vanishing-white-matter-consensus.md. https://pmc.ncbi.nlm.nih.gov/articles/PMC12615013/
- PMID:41320903, PMCID:PMC13175726, DOI:10.14802/jmd.25268 — Roy et al. 2026. CLCN2-Related Leukoencephalopathy Presenting as Isolated Paroxysmal Non-Kinesigenic Dyskinesia: Clinical, Imaging, and Genetic Correlations. evidence: citations/roy-2026-clcn2-paroxysmal-non-kinesigenic-dyskinesia.md. https://pmc.ncbi.nlm.nih.gov/articles/PMC13175726/
- PMID:41822756, DOI:10.3389/fgene.2026.1761205, PMCID:PMC12975440 — Yu et al. 2026. Identification of a novel CLCN2 homozygous variant in a man with leukoencephalopathy and infertility: a case report and literature review. evidence: citations/yu-2026-novel-clcn2-homozygous-variant.md. https://pubmed.ncbi.nlm.nih.gov/41822756/
- PMID:42020641, DOI:10.1007/s13760-026-03072-2 — Ntais et al. 2026. CLCN2-related leukoencephalopathy with a mild presentation and prominent facial pain: diagnostic value of MRI pattern recognition. evidence: citations/ntais-2026-clcn2-mild-facial-pain.md. https://link.springer.com/article/10.1007/s13760-026-03072-2
- NCBIGene:1181, HGNC:2020 — ClinVar (NCBI) 2026 (database record, retrieved). ClinVar summary for CLCN2: esearch count and pathogenic/likely pathogenic records (retrieved via NCBI E-utilities). evidence: citations/clinvar-2026-clcn2-variant-summary.md. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=CLCN2[gene]&retmode=json&retmax=1000
- gnomAD:CLCN2 — gnomAD/ClinVar 2026. gnomAD v4 (gnomad_r4) and ClinVar variant records for CLCN2 (GRCh38), selected LKPAT-relevant variants. evidence: citations/gnomad-2026-clcn2-variants.md. https://gnomad.broadinstitute.org/api
- HGNC:2020, NCBIGene:1181, UniProt:P51788, OMIM:600570, ORPHA:226047 — HGNC 2026 (database record, retrieved). HGNC gene record for CLCN2 (HGNC:2020), chloride voltage-gated channel 2. evidence: citations/hgnc-2026-clcn2-gene-record.md. https://rest.genenames.org/fetch/hgnc_id/HGNC:2020
- MedGen:1638681, UMLS:C4554120, OMIM:615651, MONDO:0014292, ORPHA:363540 — NCBI MedGen. CLCN2-related leukoencephalopathy (MedGen UID 1638681; concept C4554120). evidence: citations/medgen-1638681-clcn2-related.md. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=medgen&id=1638681&retmode=json
- MeSH:D056784 — NLM MeSH. Leukoencephalopathies (MeSH descriptor D056784). evidence: citations/mesh-d056784-leukoencephalopathies.md. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=mesh&id=68056784&retmode=json
- MGI:105061, NCBIGene:12724, HGNC:2020 — MGI (Mouse Genome Informatics) 2026 (database record, retrieved). MGI:105061 mouse Clcn2 (chloride channel, voltage-sensitive 2) with NCBI Gene 12724 record. evidence: citations/mgi-2026-clcn2-mouse-clcn2-mgi105061.md. https://www.informatics.jax.org/marker/MGI:105061
- MONDO:0014292 — MONDO ontology (OLS record). leukoencephalopathy with mild cerebellar ataxia and white matter edema (MONDO:0014292). evidence: citations/mondo-0014292-lkpat-ontology.md. https://www.ebi.ac.uk/ols4/api/search?q=leukoencephalopathy%20with%20ataxia&ontology=mondo&rows=5
- NCBIGene:1181, HGNC:2020, OMIM:600570 — NCBI Gene 2026 (database record, retrieved). NCBI Gene record 1181: CLCN2, chloride voltage-gated channel 2 (Homo sapiens). evidence: citations/ncbi-2026-clcn2-human-gene-1181.md. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=1181&retmode=json
- OMIA:002927-94885 — OMIA (Online Mendelian Inheritance in Animals) 2026 (database record, retrieved). OMIA:002927-94885 Coat/skin colour, CLCN2-related in Pantherophis guttatus (corn snake). evidence: citations/omia-2025-clcn2-corn-snake-stripe.md. https://omia.org/OMIA002927/94885/
- OMIM:615651, OMIM:600570 — OMIM (Depienne et al. 2013 cited). Entry - #615651 - LEUKOENCEPHALOPATHY WITH ATAXIA; LKPAT - OMIM. evidence: citations/omim-615651-lkpat-entry.md. https://omim.org/entry/615651
- OMIM:615651, ORPHA:363540, NCBIGene:1181 — Human Phenotype Ontology annotation (source PMID:23707145) 2026. Leukoencephalopathy with ataxia (OMIM 615651) - HPO disease annotation (OMIM/Orphanet-derived phenotype frequencies; OMIM clinicalSynopsis page itself not retrieved). evidence: citations/omim-615651-synopsis.md. https://ontology.jax.org/api/network/annotation/OMIM:615651
- ORPHA:363540, OMIM:615651 — Orphadata (Orphanet) 2026. Leukoencephalopathy with mild cerebellar ataxia and white matter edema (Orphanet ORPHA:363540) - Orphadata cross-referencing and epidemiology records. evidence: citations/orphanet-363540-full.md. https://api.orphadata.com/rd-cross-referencing/orphacodes/363540 ; https://api.orphadata.com/rd-epidemiology/orphacodes/363540
- ORPHA:363540 — Orphanet. Orphanet: Leukoencephalopathy with mild cerebellar ataxia and white matter edema. evidence: citations/orphanet-363540-lkpat.md. https://www.orpha.net/en/disease/detail/363540
- UniProt:P51788, HGNC:2020, OMIM:615651, OMIM:607628, OMIM:605635, ORPHA:363540 — UniProt Consortium 2026 (database record, retrieved). UniProt P51788 (CLCN2_HUMAN): Chloride channel protein 2 (flat file, reviewed entry). evidence: citations/uniprot-2026-p51788-clc2-function.md. https://rest.uniprot.org/uniprotkb/P51788.txt


## Artifacts

- [PLAN.md](CLCN2-Related_Leukoencephalopathy-deep-research-claude_managed_artifacts/PLAN.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 121 |
| Resolved | 120 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 145 |
| Quoted claims found in source | 105 |
| Quoted claims **not** found in source | 40 |
| Quoted claims with nothing to check against | 14 |
| References weighed for topical relevance | 120 |
| On topic | 47 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.3760/cma.j.cn511374-20241014-00533` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

36 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:38173802` *(abstract only)*: "Consanguinity was reported in most patients."
  - closest text in source: "Informed consent was obtained for all patients"
- `PMID:39443882` *(abstract only)*: "Her parents were nonconsanguineous."
  - Text part not found as substring: 'Her parents were nonconsanguineous.' (note: only abstract available for PMID:39443882, full text may contain this excerpt)
- `PMID:38173802` *(abstract only)*: "It is not clear whether the trauma had any causal association"
  - Text part not found as substring: 'It is not clear whether the trauma had any causal association' (note: only abstract available for PMID:38173802, full text may contain this excerpt)
- `PMID:38173802` *(abstract only)*: "no previous history of toxic exposure or other environmental factors"
  - Text part not found as substring: 'no previous history of toxic exposure or other environmental factors' (note: only abstract available for PMID:38173802, full text may contain this excerpt)
- `PMID:36583195` *(abstract only)*: "without restriction on the apparent diffusion coefficient (ADC) map"
  - Text part not found as substring: 'without restriction on the apparent diffusion coefficient (ADC) map' (note: only abstract available for PMID:36583195, full text may contain this excerpt)
- `PMID:41822756`: "most male individuals were confirmed to be infertile or failed to reproduce"
  - closest text in source: "Notably, most male individuals were confirmed to be infertile or FIGURE 3 Clinical and genetic characteristics of the reported patients with LKPAT"
- `PMID:38173802` *(abstract only)*: "significant differences not only in the age of onset but also in phenotypic expression"
  - closest text in source: "This report is now the largest case series of patients with CLCN2-related leucoencephalopathy and reinforces the finding that, although the imaging appearance is uniform, the phenotypic expression of this disorder is highly heterogeneous"
- `PMID:41822756`: "most male individuals were confirmed to be infertile or failed to reproduce"
  - closest text in source: "Notably, most male individuals were confirmed to be infertile or FIGURE 3 Clinical and genetic characteristics of the reported patients with LKPAT"
- `PMID:38173802` *(abstract only)*: "no previous history of toxic exposure or other environmental factors"
  - Text part not found as substring: 'no previous history of toxic exposure or other environmental factors' (note: only abstract available for PMID:38173802, full text may contain this excerpt)
- `PMID:38173802` *(abstract only)*: "It is not clear whether the trauma had any causal association with disease worsening in this patient"
  - closest text in source: "(22)Department of Neuromuscular Disease, UCL Queen Square Institute of Neurology, London WC1N 3BG, UK"
- `PMID:39443882` *(abstract only)*: "without other neurological abnormalities"
  - Text part not found as substring: 'without other neurological abnormalities' (note: only abstract available for PMID:39443882, full text may contain this excerpt)
- `PMID:33187987` *(abstract only)*: "additional disruption in astrocytes significantly worsened the vacuolization seen with oligodendrocyte-specific Clcn2 disruption"
  - closest text in source: "We now used cell type-specific deletion of ClC-2 in mice to show that retinal and testicular degeneration depend on a loss of ClC-2 in retinal pigment epithelial cells and Sertoli cells, respectively, whereas leukodystrophy was fully developed only when ClC-2 was disrupted in both astrocytes and oligodendrocytes"
- `PMID:33187987` *(abstract only)*: "closely resembled that of Clcn2−/− mice"
  - closest text in source: "The leukodystrophy of Glialcam-/- mice could not be rescued by crosses with Clcn2op/op mice in which a mutation mimics the "opening" of ClC-2 by GlialCAM"
- `PMID:33187987` *(abstract only)*: "Infertility associated with azoospermia has also been found in a male patient with subclinical CLCN2-related leukodystrophy"
  - closest text in source: "These data indicate that GlialCAM-induced changes in biophysical properties of ClC-2 are irrelevant for GLIALCAM-related leukodystrophy"
- `PMID:33187987` *(abstract only)*: "refuting the hypothesis that GLIALCAM-related leukodystrophy is du"
  - closest text in source: "These data indicate that GlialCAM-induced changes in biophysical properties of ClC-2 are irrelevant for GLIALCAM-related leukodystrophy"
- `PMID:34085737` *(abstract only)*: "not required for early photoreceptor development"
  - closest text in source: "Surprisingly, in contrast with previous physiological observations that postulate that CLC-2 has a basolateral localization in RPE, our immunofluorescence experiments demonstrated CLC-2 has an apical distribution, facing the subretinal space and the photoreceptor outer segments"
- `PMID:39443882` *(abstract only)*: "no changes over time, except for a slight progression of cerebellar atrophy"
  - closest text in source: "On the first visit, the patient was alert and neurologically intact, except for slight hyperreflexia of the limbs without laterality"
- `PMID:39443882` *(abstract only)*: "relatively mild and stable"
  - Text part not found as substring: 'relatively mild and stable' (note: only abstract available for PMID:39443882, full text may contain this excerpt)
- `PMID:39443882` *(abstract only)*: "differs markedly from previously reported Japanese cases"
  - closest text in source: "The patient reported intermittent headaches and tingling in both arms since the age of 31 years"
- `PMID:39443882` *(abstract only)*: "some of these characteristic findings in head MRI have been reported to disappear in follow-up MRI"
  - closest text in source: "This report provides new insights into CC2L and highlights its persistent, distinct, and stable characteristics observed in head MRI over one decade and the difficulty in forming a diagnosis without MRI when patients have minimal and common symptoms, such as in the present case."
- `PMID:38173802` *(abstract only)*: "more prominent in children than in adult patients"
  - closest text in source: "This report is now the largest case series of patients with CLCN2-related leucoencephalopathy and reinforces the finding that, although the imaging appearance is uniform, the phenotypic expression of this disorder is highly heterogeneous"
- `PMID:38173802` *(abstract only)*: "significant differences not only in the age of onset but also in phenotypic expression"
  - closest text in source: "This report is now the largest case series of patients with CLCN2-related leucoencephalopathy and reinforces the finding that, although the imaging appearance is uniform, the phenotypic expression of this disorder is highly heterogeneous"
- `PMID:38173802` *(abstract only)*: "Most of the Brazilian patients (eight out of nine patients) had the previously reported c.1709G>A, p.Trp570Ter nonsense pathogenic variant in homozygosity or compound heterozygosity."
  - closest text in source: "This report is now the largest case series of patients with CLCN2-related leucoencephalopathy and reinforces the finding that, although the imaging appearance is uniform, the phenotypic expression of this disorder is highly heterogeneous"
- `PMID:38173802` *(abstract only)*: "a recurrent nonsense variant associated with a possible founder effect in Brazil"
  - closest text in source: "(18)Centre for Clinical Diagnostics, Haematology and Haemotherapy Centre of Ceara (HEMOCE), Fortaleza, Ceara 60416-130, Brazil"
- `PMID:38173802` *(abstract only)*: "Consanguinity was reported in most patients."
  - closest text in source: "Informed consent was obtained for all patients"
- `PMID:38173802` *(abstract only)*: "most cases of this disease have been observed in European and Asian populations"
  - closest text in source: "(22)Department of Neuromuscular Disease, UCL Queen Square Institute of Neurology, London WC1N 3BG, UK"
- `PMID:41822756`: "most male individuals were confirmed to be infertile or failed to reproduce"
  - closest text in source: "Notably, most male individuals were confirmed to be infertile or FIGURE 3 Clinical and genetic characteristics of the reported patients with LKPAT"
- `PMID:36583195` *(abstract only)*: "Diffusion‐weighted imaging (DWI) showed hyperintensity in the pathological areas without restriction on the apparent diffusion coefficient (ADC) map."
  - Text part not found as substring: 'Diffusion‐weighted imaging (DWI) showed hyperintensity in the pathological areas without restriction on the apparent diffusion coefficient (ADC) map.' (note: only abstract available for PMID:36583195, full text may contain this excerpt)
- `PMID:39443882` *(abstract only)*: "Most CC2L patients demonstrate mild clinical phenotypes with prolonged survival"
  - closest text in source: "Although CC2L is associated with distinct radiological features, it presents with a wide range of clinical features"
- `PMID:38173802` *(abstract only)*: "despite a clear temporal association"
  - Text part not found as substring: 'despite a clear temporal association' (note: only abstract available for PMID:38173802, full text may contain this excerpt)
- `PMID:38173802` *(abstract only)*: "might lead to strategies aimed at controlling or reversing myelinic oedema"
  - Text part not found as substring: 'might lead to strategies aimed at controlling or reversing myelinic oedema' (note: only abstract available for PMID:38173802, full text may contain this excerpt)
- `PMID:38173802` *(abstract only)*: "The lack of genotype–phenotype correlation in the small number of case reports to date is reinforced by this report"
  - closest text in source: "This report is now the largest case series of patients with CLCN2-related leucoencephalopathy and reinforces the finding that, although the imaging appearance is uniform, the phenotypic expression of this disorder is highly heterogeneous"
- `PMID:41822756`: "most male individuals were confirmed to be infertile or failed to reproduce"
  - closest text in source: "Notably, most male individuals were confirmed to be infertile or FIGURE 3 Clinical and genetic characteristics of the reported patients with LKPAT"
- `PMID:34070744` *(abstract only)*: "has been extensively tested in a wide variety of different clinical trials as a tumor suppression drug"
  - Text part not found as substring: 'has been extensively tested in a wide variety of different clinical trials as a tumor suppression drug' (note: only abstract available for PMID:34070744, full text may contain this excerpt)
- `PMID:20301707` *(abstract only)*: "frequently precipitated by minor head trauma"
  - closest text in source: "Agents/circumstances to avoid: Contact sports and other activities associated with a high risk of head trauma should be avoided"
- `PMID:38173802` *(abstract only)*: "It is not clear whether the trauma had any causal association with disease worsening in this patient, despite a clear temporal association."
  - closest text in source: "(22)Department of Neuromuscular Disease, UCL Queen Square Institute of Neurology, London WC1N 3BG, UK"
- `PMID:33187987` *(abstract only)*: "Sertoli and RPE cells"
  - Text part not found as substring: 'Sertoli and RPE cells' (note: only abstract available for PMID:33187987, full text may contain this excerpt)
- `PMID:33187987` *(abstract only)*: "additional disruption in astrocytes significantly worsened the vacuolization seen with oligodendrocyte-specific Clcn2 disruption."
  - closest text in source: "We now used cell type-specific deletion of ClC-2 in mice to show that retinal and testicular degeneration depend on a loss of ClC-2 in retinal pigment epithelial cells and Sertoli cells, respectively, whereas leukodystrophy was fully developed only when ClC-2 was disrupted in both astrocytes and oligodendrocytes"
- `PMID:34085737` *(abstract only)*: "practically all electric activity"
  - Text part not found as substring: 'practically all electric activity' (note: only abstract available for PMID:34085737, full text may contain this excerpt)
- `PMID:34085737` *(abstract only)*: "reduces the severity of photoreceptor degeneration and rescues apical localization of MCT1"
  - closest text in source: "Surprisingly, in contrast with previous physiological observations that postulate that CLC-2 has a basolateral localization in RPE, our immunofluorescence experiments demonstrated CLC-2 has an apical distribution, facing the subretinal space and the photoreceptor outer segments"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:41320903`: "reportedly had well-controlled epilepsy"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:39074340`: "Cognition, hearing, and vision"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:42020641`: "prominent facial pain"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:37476307`: "be mild, remain stable or progress extremely slowly"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:37476307`: "The MRI changes precedes the neurological symptoms as there are reports of subclinical CC2L"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:28746943`: "stable or very slowly progressive disease courses"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:37476307`: "the clinical syndrome tend to be mild, remain stable or progress extremely slowly with prolonged survival"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:37476307`: "The MRI changes precedes the neurological symptoms as there are reports of subclinical CC2L"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:37476307`: "the latency of visual, brainstem auditory and somatosensory evoked potentials were prolonged."
  - Reference resolved but exposes no abstract or full text to search
- `PMID:37476307`: "remain stable or progress extremely slowly with prolonged survival"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:41320903`: "remarkable response to carbamazepine"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:37476307`: "Even though the MRI findings are often extensive, the clinical syndrome tend to be mild"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:28746943`: "stable or very slowly progressive"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:37476307`: "The MRI changes precedes the neurological symptoms as there are reports of subclinical CC2L"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 72 |
| Resolved | 58 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 13 |
| Terms whose name was checked | 32 |
| Terms named correctly | 23 |
| Terms named as a **different** term | 6 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014292` (9 mentions) - the report calls it "LKPAT", "MONDO ontology"; MONDO calls it **leukoencephalopathy with mild cerebellar ataxia and white matter edema**
- `MeSH:D056784` (2 mentions) - the report calls it "NLM MeSH"; MeSH calls it **bevonium**
- `MedGen:1638681` (5 mentions) - the report calls it "CC2L"; MedGen calls it **Acute abdomen**
- `CL:0000127` (2 mentions) - the report calls it "astrocyte", "Astrocyte (perivascular, end-foot)"; CL calls it **astrocyte**
- `UBERON:0002025` (1 mention) - the report calls it "internal capsule of telencephalon"; UBERON calls it **stratum basale of epidermis**
- `UBERON:0002240` (1 mention) - the report calls it "spinal cord, mouse white-matter vacuolation"; UBERON calls it **spinal cord**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0030104` (obsolete water homeostasis) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0030104` (1 mention) - the report calls it "water homeostasis"; GO calls it **obsolete water homeostasis**
- `CL:0000644` (2 mentions) - the report calls it "Bergmann glial cell", "Bergmann glia"; CL calls it **Bergmann glial cell**
- `UBERON:0002298` (1 mention) - the report calls it "brainstem; peduncles part"; UBERON calls it **brainstem**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0014292` - called "LKPAT", "MONDO ontology"
- `OMIM:615651` - called "caused by homozygous or compound heterozygous mutation in the CLCN2 gene (600570) on chromosome 3q27", "None of the patients had seizures", "Orphadata"
- `HGNC:2020` - called "CLCN2", "Biallelic loss-of-function variants in *CLCN2", "HGNC lists UniProt P51788 and Ensembl ENSG00000114859", "ClinVar", "MGI"
- `ORPHA:363540` - called "cases of male infertility", "NCBI MedGen", "Orphanet", "UniProt Consortium 2026"
- `NCBIGene:1181` - called "Four transcript variants encoding different isoforms have been found for this gene", "Appears in ClinVar under the same gene but is a distinct condition", "Human Phenotype Ontology annotation"
- `OMIM:600570` - called "NCBI Gene 2026", "OMIM"
- `UniProt:P51788` - called "Voltage-gated and osmosensitive chloride channel", "Ubiquitously expressed"
- `CL:0000127` - called "astrocyte", "Astrocyte (perivascular, end-foot)"
- `CL:0000128` - called "oligodendrocyte", "Oligodendrocyte"
- `CL:0000644` - called "Bergmann glial cell", "Bergmann glia"
- `CL:0002586` - called "retinal pigment epithelial cell", "Retinal pigment epithelial cell"
- `CL:0000210` - called "photoreceptor cell", "Photoreceptor cell"
- `CL:0002453` - called "oligodendrocyte precursor cell", "Oligodendrocyte precursor cell"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `NCBIGene`, `UMLS`, `UniProt`, `OMIA`, `MGI`.
