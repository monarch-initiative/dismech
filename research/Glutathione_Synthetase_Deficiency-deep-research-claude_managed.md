---
provider: claude_managed
model: claude-opus-5-5
cached: false
start_time: '2026-12-03T16:03:40.706996'
end_time: '2026-12-03T16:26:22.063131'
duration_seconds: 1361.36
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Glutathione Synthetase Deficiency
  mondo_id: MONDO:0017909
  category: Mendelian
  causal_genes: GSS
  omim_id: not recorded
  synonyms: 5-oxoprolinuria; GSSD; inborn error of glutathione synthase activity;
    inborn glutathione synthase activity disorder; pyroglutamic aciduria; pyroglutamicaciduria;
    rare inborn error of glutathione synthase activity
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
  session_id: sesn_016EqH9pP5y2ndjXAsAGQq9e
  agent_id: agent_014QKnt2c3fVQLMzhikgFBPw
  agent_version: 1
  environment_id: env_01TXnfP2yEnQ4mfZYM9Jft1X
  retriever_model: claude-haiku-5-5
  writer_model: claude-sonnet-5-5
  stop_reason: end_turn
  outcome_result: satisfied
  workflow_runs: 3
  tool_calls: 65
  outcome_iterations: 1
  grader_explanation: 'An independent grader found all criteria met:


    - Research report on Glutathione Synthetase Deficiency (REPORT.md + PLAN.md +
    citations/) meets the research-report rubric (met): The deliverables meet the
    rubric. There are 84 evidence files with findings cards. I sampled about 15; their
    bodies are retrieved source text (PubMed abstracts, PMC full text, and raw JSON/flat-file
    database records), not agent summaries. Identifiers match source_url (e.g. ristoff-2001
    is PMID:11445798 with a matching PubMed URL; winkler-2011 is PMID:21802407). Running
    the agent''s checker independently gave 81 cited identifiers, all resolving to
    evidence files, and 177 bracketed quotations, all verbatim. Spot-checks of claims
    against the files were all accurate: Fenves 21/22 acetaminophen exposure and 82%
    women; Scafetta 131 cases, 79% female, 18% fatality (24% without vs 11% with acetylcysteine);
    Kaur ''<1 in 100,000''; Ristoff 2001 16/28 severely affected with 7 deaths; Winkler
    death before E7.5; Ristoff 2007 retinal statements; Mirhosseini consanguinity;
    Al-Jishi Fanconi nephropathy and 141-bp exon 4 deletion. Claims are not overstated.
    The report flags where a step is inferred and marks the Saudi origin as ''per
    card''. It handles many disagreements explicitly: NAC recommended vs not recommended;
    ClinVar VUS vs ''previously reported pathogenic'' for p.Arg267Gln; exon 4 vs exon
    5 skipping; enzyme activity failing to separate severity classes; erythrocyte-restricted
    form without 5-oxoprolinuria; contrary results on DNA damage and lipid peroxidation;
    OPLAH deficiency benign vs not. Structure follows the template''s 15 sections,
    as the rubric allows. The introduction gives main findings and the interpretation
    (MONDO umbrella spanning OMIM 231900/266130; acquired pyroglutamic acidosis treated
    only as a differential). The mechanism section opens with a numbered causal chain
    marked D/I with branches. Ontology suggestions are included, and the report has
    Open Questions and a scripted References list (one line per source with its evidence
    file). Coverage: almost every evidence file is cited, and the findings cards I
    sampled (Simon NBS, Njalsson 2005, Ristoff 2007, Kaur, Lim, Au, SGD, Gunduz, Locham,
    Demirsu, Erasmus, Shi) are reflected in the report. All 11 PLAN sub-questions
    are answered or explicitly marked as lacking evidence. Minor flaws that do not
    change the score: (1) Kaur''s prevalence (''<1 in 100,000'', PMID:34791353, Section
    13) conflicts with Orphanet''s ''<1/1,000,000'' (Section 9), and the report never
    flags this disagreement. (2) In References, HGNC:4624 resolves to the Alliance
    orthology file rather than the HGNC record file, although both files carry that
    identifier. (3) A few phenotype-table rows (e.g. spastic tetraparesis, ataxia)
    say ''database'' with no inline citation.'
  input_tokens: 802
  output_tokens: 531981
  cache_read_input_tokens: 18357164
  web_search_requests: 12
  web_fetch_requests: 0
  list_cost_usd: 6.81
  active_seconds: 3309.5119999999993
  evidence_check:
    evidence_files: 84
    cited_identifiers: 65
    cited_without_evidence: []
    quotes_checked: 158
    quotes_anchored: 158
    unanchored_quotes: []
  repair_rounds: 2
  repair_history:
  - evidence_files: 0
    cited_identifiers: 65
    cited_without_evidence:
    - DOI:10.18502/wjpn.v7i1.17327
    - PMC:PMC10413980
    - PMC:PMC10730895
    - PMC:PMC1852094
    - PMID:10094443
    - PMID:10369661
    - PMID:10450861
    - PMID:10861239
    - PMID:11167850
    - PMID:11445798
    - PMID:12049666
    - PMID:12734194
    - PMID:14635114
    - PMID:14990577
    - PMID:15056072
    - PMID:15717202
    - PMID:15990954
    - PMID:16036337
    - PMID:17206463
    - PMID:17238006
    - PMID:17397529
    - PMID:17699243
    - PMID:18088327
    - PMID:19111905
    - PMID:19728142
    - PMID:21668611
    - PMID:21802407
    - PMID:22507191
    - PMID:24235282
    - PMID:2502672
    - PMID:25129617
    - PMID:25166299
    - PMID:25727596
    - PMID:25851806
    - PMID:26669244
    - PMID:26984560
    - PMID:27477828
    - PMID:27581854
    - PMID:28267090
    - PMID:29395598
    - PMID:31198081
    - PMID:34791353
    - PMID:37050856
    - PMID:37260733
    - PMID:37576147
    - PMID:38114454
    - PMID:38431210
    - PMID:39129838
    - PMID:39221916
    - PMID:39407841
    - PMID:4047346
    - PMID:40697680
    - PMID:41204648
    - PMID:41500709
    - PMID:4152248
    - PMID:465367
    - PMID:481537
    - PMID:8295398
    - PMID:8301428
    - PMID:8896573
    - PMID:9017391
    - PMID:9215686
    - PMID:9291132
    - PMID:9307967
    - PMID:9679548
    quotes_checked: 158
    quotes_anchored: 0
  - evidence_files: 0
    cited_identifiers: 65
    cited_without_evidence:
    - DOI:10.18502/wjpn.v7i1.17327
    - PMC:PMC10413980
    - PMC:PMC10730895
    - PMC:PMC1852094
    - PMID:10094443
    - PMID:10369661
    - PMID:10450861
    - PMID:10861239
    - PMID:11167850
    - PMID:11445798
    - PMID:12049666
    - PMID:12734194
    - PMID:14635114
    - PMID:14990577
    - PMID:15056072
    - PMID:15717202
    - PMID:15990954
    - PMID:16036337
    - PMID:17206463
    - PMID:17238006
    - PMID:17397529
    - PMID:17699243
    - PMID:18088327
    - PMID:19111905
    - PMID:19728142
    - PMID:21668611
    - PMID:21802407
    - PMID:22507191
    - PMID:24235282
    - PMID:2502672
    - PMID:25129617
    - PMID:25166299
    - PMID:25727596
    - PMID:25851806
    - PMID:26669244
    - PMID:26984560
    - PMID:27477828
    - PMID:27581854
    - PMID:28267090
    - PMID:29395598
    - PMID:31198081
    - PMID:34791353
    - PMID:37050856
    - PMID:37260733
    - PMID:37576147
    - PMID:38114454
    - PMID:38431210
    - PMID:39129838
    - PMID:39221916
    - PMID:39407841
    - PMID:4047346
    - PMID:40697680
    - PMID:41204648
    - PMID:41500709
    - PMID:4152248
    - PMID:465367
    - PMID:481537
    - PMID:8295398
    - PMID:8301428
    - PMID:8896573
    - PMID:9017391
    - PMID:9215686
    - PMID:9291132
    - PMID:9307967
    - PMID:9679548
    quotes_checked: 158
    quotes_anchored: 0
citation_count: 83
reference_validation:
  total_references: 65
  verified: 65
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 158
  quotes_valid: 145
  quotes_unsupported: 13
  unsupported_quote_references:
  - PMID:17397529
  - PMID:37576147
  relevance_assessed: 65
  on_topic: 48
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 71
  verified: 55
  not_found: 0
  obsolete: 0
  unverifiable: 16
  confabulation_rate: 0.0
  labels_checked: 36
  labels_matching: 19
  labels_mismatched: 16
  mislabelled_terms:
  - term_id: MONDO:0017909
    reported_labels:
    - inherited glutathione synthetase deficiency
    - MONDO cross-references only
    ontology_label: inherited glutathione synthetase deficiency
  - term_id: MeSH:C536835
    reported_labels:
    - Pyroglutamic acidemia and 5-oxoprolinemia
    - Glutathione Synthetase Deficiency of Erythrocytes, Hemolytic Anemia due to
    ontology_label: bevonium
  - term_id: HP:0001878
    reported_labels:
    - HPO
    - hemolytic anemia
    ontology_label: Hemolytic anemia
  - term_id: HP:0001942
    reported_labels:
    - HPO
    - metabolic acidosis
    ontology_label: Metabolic acidosis
  - term_id: HP:0410132
    reported_labels:
    - HPO
    ontology_label: Increased level of L-pyroglutamic acid in urine
  - term_id: HP:0003343
    reported_labels:
    - HPO
    ontology_label: Reduced glutathione synthetase level
  - term_id: HP:0001250
    reported_labels:
    - HPO
    ontology_label: Seizure
  - term_id: HP:0001249
    reported_labels:
    - HPO
    ontology_label: Intellectual disability
  - term_id: HP:0001285
    reported_labels:
    - HPO
    ontology_label: Spastic tetraparesis
  - term_id: HP:0001251
    reported_labels:
    - HPO
    ontology_label: Ataxia
  - term_id: HP:0002718
    reported_labels:
    - suggestion
    ontology_label: Recurrent bacterial infections
  - term_id: HP:0001875
    reported_labels:
    - HPO
    ontology_label: Decreased total neutrophil count
  - term_id: HP:0000580
    reported_labels:
    - HPO
    ontology_label: Pigmentary retinopathy
  - term_id: HP:0011505
    reported_labels:
    - suggestion
    ontology_label: Cystoid macular edema
  - term_id: HP:0001644
    reported_labels:
    - suggestion
    ontology_label: Dilated cardiomyopathy
  - term_id: HP:0001994
    reported_labels:
    - suggestion
    ontology_label: Renal Fanconi syndrome
  labels_variant: 1
  unresolvable_prefixes:
  - ORPHA
  - Orphanet
  - CUI
  - GARD
  - SCTID
  - OMIM
  - NCBIGene
  - UniProt
  - MGI
  - Chr2
  - SGD
  service_unreachable: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  claude_managed: 1
artifacts:
- filename: PLAN.md
  path: Glutathione_Synthetase_Deficiency-deep-research-claude_managed_artifacts/PLAN.md
  media_type: text/plain
  source: claude_managed
  data_storage_id: file_01UbejXPcwzgzx6dSdPst3ms
  description: null
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Glutathione Synthetase Deficiency
- **MONDO ID:** MONDO:0017909 (if available)
- **Causal gene(s):** GSS
- **OMIM:** not recorded
- **Synonyms:** 5-oxoprolinuria; GSSD; inborn error of glutathione synthase activity; inborn glutathione synthase activity disorder; pyroglutamic aciduria; pyroglutamicaciduria; rare inborn error of glutathione synthase activity
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Glutathione Synthetase Deficiency** covering all of the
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

# Glutathione Synthetase Deficiency (GSSD; MONDO:0017909): a cited disease knowledge-base review

## Introduction and scope

**Glutathione synthetase deficiency (GSSD)** is an autosomal recessive inborn error of the gamma-glutamyl cycle caused by biallelic pathogenic variants in the **GSS gene** (glutathione synthetase; HGNC:4624; chromosome 20q11.22; NCBI Gene 2937; UniProt P48637). This review covers the disease identified by **MONDO:0017909** and the GSS gene, as the research template specifies.

**How we read the question.** MONDO:0017909 is an umbrella class that spans the whole clinical spectrum:
- the **mild, erythrocyte-restricted haemolytic form without 5-oxoprolinuria** (OMIM 231900; Orphanet ORPHA:289849; MONDO:0009284);
- the **moderate and severe generalized forms with 5-oxoprolinuria and metabolic acidosis** (OMIM 266130; ORPHA:289846; MONDO:0009947).

The template lists OMIM as "not recorded", so we report both phenotype entries and the gene entry (OMIM 601002). Acquired, drug-related pyroglutamic (5-oxoproline) acidosis shares the "pyroglutamic aciduria" synonym but is a different condition. It appears here only as a differential diagnosis and as a gene–environment topic. The report follows the 15 sections of the template.

**How the review was built.** Sixteen retrieval agents collected 80+ sources in two rounds: PubMed primary papers and reviews, plus database records from MONDO, Orphanet/ORDO, MedGen, MeSH, HGNC, NCBI Gene, UniProt, ClinVar, gnomAD, HPO, MGI, Alliance, SGD, ZFIN and FlyBase. They saved each source as an evidence file with a findings card in `citations/`. Writing agents then drafted each section from those cards. Every direct quotation was checked by script against its evidence file.

**Main findings.**
- **Rarity.** GSSD is ultra-rare. Orphanet gives a prevalence below 1/1,000,000, and roughly 70–90 patients have been reported.
- **Clinical spectrum.** The mild form is chronic haemolytic anaemia. Moderate cases add neonatal-onset metabolic acidosis with massive 5-oxoprolinuria. Severe cases add progressive neurological disease (intellectual disability, seizures, spastic tetraparesis, ataxia), recurrent bacterial infections and, in some patients, rod-cone retinal dystrophy.
- **Natural history.** In the largest long-term cohort (Ristoff et al. 2001, n=28), 16 patients were severely affected and 7 had died.
- **Variants.** The variant spectrum includes missense, splice-site, small deletion/insertion and nonsense alleles: 27 mutations in a 41-patient cohort, and about 84 pathogenic/likely pathogenic-query ClinVar records. Missense alleles often keep residual activity. Frameshift, nonsense and splice alleles track with moderate to severe disease. Enzyme activity alone does not separate the moderate from the severe class.
- **Mechanism.** Low glutathione removes feedback inhibition of glutamate–cysteine ligase. The surplus gamma-glutamylcysteine is converted to 5-oxoproline faster than 5-oxoprolinase can clear it, which causes acidosis. Glutathione depletion also exposes erythrocytes, neutrophils and probably neurons and retina to oxidative damage. The neurological and retinal steps are largely inferred.
- **Diagnosis.** Diagnosis rests on urinary 5-oxoproline (GC-MS), reduced erythrocyte glutathione or GSS activity, and GSS sequencing (with RT-PCR for exon-negative cases). Prenatal diagnosis and selective newborn MS/MS detection are possible.
- **Treatment.** Treatment is supportive: bicarbonate/citrate, vitamin C (100 mg/kg/day) and vitamin E (10 mg/kg/day), and avoidance of oxidant drugs and acetaminophen. Early antioxidant treatment is associated with better outcome, but no controlled trials, gene therapy or registered interventional trials were found.
- **Models.** The germline Gss knockout mouse dies before E7.5. Yeast, plant and germ-cell-conditional mouse models illuminate the biochemistry, but none recapitulates the human disease. No naturally occurring animal disease was found.

**Evidence types.** Most clinical evidence comes from single case reports and small series. These are labelled throughout, alongside in vitro (recombinant enzyme, fibroblast), model-organism, computational and database evidence. Citations use the source's primary identifier (PMID where available) and resolve to evidence files listed in the References. Ontology IDs (HP, GO, CL, UBERON, CHEBI, NCIT) are **curation suggestions** unless a database card supplies them.

## 1. Disease Information

### Overview

Glutathione synthetase deficiency (GSSD) is an autosomal recessive inborn error of glutathione metabolism. It is caused by biallelic variants in *GSS* (HGNC:4624; 20q11.22) [HGNC:4624]. The enzyme (EC 6.3.2.3) "catalyses the ATP-dependent conversion of γ-glutamyl-cysteine and glycine to glutathione" [PMID:41500709]. The same source states that low glutathione leaves cells "susceptible to oxidative stress and damage" [PMID:41500709]. One review calls it "the most frequently recognized disorder" among the gamma-glutamyl cycle defects [PMID:17397529]. Evidence type: review literature and curated databases.

The disease is a spectrum. Reviews classify it by clinical severity as mild, moderate or severe [PMID:17397529]:
- **Mild:** compensated haemolytic anaemia, with mutations affecting enzyme stability [PMID:15990954].
- **Moderate:** neonatal severe chronic metabolic acidosis and 5-oxoprolinuria, with mild to moderate haemolytic anaemia [PMID:17397529].
- **Severe:** additionally progressive neurological symptoms and recurrent bacterial infections [PMID:15990954].

The MONDO definition reads: "Glutathione synthetase deficiency is characterized by hemolytic anemia, associated with metabolic acidosis and 5-oxoprolinuria in moderate forms, and with progressive neurological symptoms and recurrent bacterial infections in the most severe forms." [MONDO:0017909]

### Relationship of the classes and identifiers

MONDO:0017909 ("inherited glutathione synthetase deficiency") is the umbrella class, cross-referenced to Orphanet:32 and MESH:C536835 [MONDO:0017909]. Orphanet splits the disease into two clinical subtypes:
- **ORPHA:289846**, "with 5-oxoprolinuria". It maps to MONDO:0009947 and OMIM 266130 [ORDO:289846].
- **ORPHA:289849**, "without 5-oxoprolinuria". It maps to MONDO:0009284 and OMIM 231900 [ORDO:289849].

I did not retrieve a MONDO record for MONDO:0009947. Its link to the umbrella class is inferred from the Orphanet cross-references. MONDO:0009284 is a separate class "glutathione synthetase deficiency without 5-oxoprolinuria", with the synonym CNSHA6 [MONDO:0009284].

MedGen describes OMIM 231900 as the mild form, congenital nonspherocytic haemolytic anaemia-6, and OMIM 266130 as the "more severe form causing 5-oxoprolinuria with secondary neurologic involvement" [CUI:C5979912]. A contrary note comes from older literature. A 1998 review says erythrocyte-restricted deficiency gives haemolytic anaemia "but no 5-oxoprolinuria" [PMID:9679548]. The Spanish case series blurs the line: one Spanish patient had neonatal haemolysis with oxoprolinuria and no neurological signs, and two had compensated haemolysis [PMID:11167850]. The line between the mild and moderate forms is therefore not sharp.

**OMIM 601002 discrepancy.** HGNC lists 601002 as the gene MIM for *GSS* [HGNC:4624]. MedGen attaches the same number as a phenotype-type name, "ANEMIA, CONGENITAL, NONSPHEROCYTIC HEMOLYTIC, 6", to the mild concept [CUI:C5979912]. Orphanet 32 does not cross-reference 601002 [ORPHA:32]. This is unresolved in the cards and must be checked on omim.org. A related disorder, gamma-glutamylcysteine synthetase deficiency (OMIM 230450, CNSHA7), is a separate disease and not GSSD [CUI:C5979912].

### Key identifiers

| System | Identifier | Source and caveat |
|---|---|---|
| MONDO | MONDO:0017909 (umbrella); MONDO:0009947 (with 5-oxoprolinuria); MONDO:0009284 (without) | [MONDO:0017909]; 0009947 only via Orphanet xref [ORDO:289846] |
| Orphanet | 32 (umbrella); 289846; 289849 | [ORPHA:32], [ORDO:289846], [ORDO:289849] |
| OMIM | 266130 (with 5-oxoprolinuria); 231900 (without); gene 601002 | [ORPHA:32]; 601002 see discrepancy above |
| ICD-10 | D55.1 | Orphanet cross-reference, not verified at WHO source [ORPHA:32] |
| ICD-11 | 3A10.0Y | Orphanet cross-reference, not verified at WHO source [ORPHA:32] |
| MeSH | C536835 (supplementary concept) | [MeSH:C536835] |
| UMLS | C5979912 (MONDO/MedGen); C0398746 (Orphanet); C5848078 and C1856399 (subtypes) | [MONDO:0017909], [ORPHA:32], [ORDO:289846], [ORDO:289849] |
| MedGen | 1876682 | [MONDO:0017909] |
| GARD, DOID, NCIT, SNOMED CT | GARD:0010047, DOID:0080699, NCIT:C128193, SCTID:234589002 | MONDO cross-references only [MONDO:0017909] |
| MedDRA | 10079364 | Orphanet cross-reference [ORPHA:32] |

Orphanet codes the disease as ICD-10 D55.1, not E72.8 as is sometimes assumed [ORPHA:32].

### Synonyms

- Pyroglutamicaciduria, 5-oxoprolinuria and pyroglutamic aciduria [ORPHA:32].
- Pyroglutamic acidemia and 5-oxoprolinemia [MeSH:C536835].
- Deficiency of glutathione synthetase (or synthase) [MeSH:C536835].
- "Glutathione Synthetase Deficiency of Erythrocytes, Hemolytic Anemia due to" [MeSH:C536835].
- CNSHA6 [MONDO:0009284].
- Gene aliases GSHS and GSH-S [HGNC:4624].

### Nature of the information

This section aggregates disease-level information from the literature, case series and curated databases (Orphanet, MONDO, MedGen, MeSH). It does not use individual-patient electronic health records.
## 2. Etiology

### Disease causal factors
GSSD is caused by biallelic pathogenic variants in *GSS*; MedlinePlus lists an "autosomal recessive pattern" [URL:https://medlineplus.gov/genetics/condition/glutathione-synthetase-deficiency/] (database). Mechanism in brief: enzyme studies in two sisters (placenta, fibroblasts, erythrocytes) "indicate that the metabolic lesion in this disease is at the glutathione synthetase (EC 6.3.2.3) step of the gamma-glutamyl cycle" [PMID:4152248] (human, in vitro enzyme study). In generalized deficiency "5-oxoproline is overproduced due to lack of feedback inhibition of gamma-GC synthetase" [PMID:9679548] (review). Wellner et al. add that "5-oxoproline is produced in amounts that exceed the normal capacity of 5-oxoprolinase to convert it to glutamate" [PMID:4152248]. Low glutathione leaves cells with "an increased susceptibility to oxidative stress" [PMID:26984560] (single-patient report). Detail belongs to the Mechanism section.

### Genetic risk factors
In the largest genotype-phenotype cohort (41 patients, 33 families), "Twenty-seven different mutations were found: 14 missense, 9 splice, 2 deletions, 1 insertion and 1 nonsense mutation" [PMID:15717202]; 23 patients were homozygous and 18 compound heterozygous (same card). A later literature summary reports that "The Human Gene Mutation Database (HGMD) contains 43 different GSS variants" (January 2023), missense being the most common class (55.8%) [PMID:37576147]. ClinVar (84 pathogenic/likely pathogenic records retrieved) classifies p.Arg267Trp (c.799C>T), p.Arg283Cys (c.847C>T), p.Asp219Gly (c.656A>G) and p.Arg125Cys (c.373C>T) as Pathogenic/Likely pathogenic with multiple submitters and no conflicts [URL:https://www.ncbi.nlm.nih.gov/clinvar/?term=GSS%5Bgene%5D] (database). Other reported alleles include p.Arg125His (c.374G>A, homozygous in a neonate) [PMID:28267090], p.Leu301Pro (c.902T>C) [PMID:27581854], c.491G>A [PMID:25851806] and the in-frame deletion c.1343_1348delTACTTC [PMID:37576147]. Not every causal allele is exonic: in 7 of 30 index cases "no disease causing mutations could be identified in the coding exons or exon-intron boundaries" and RT-PCR then "revealed previously not reported splice mutations in all patients" [PMID:14635114]. A 2.4 kb intragenic deletion, in trans with p.(Arg267Gln), was found in two affected fetuses [PMID:39221916]. Note a discrepancy: that paper calls p.(Arg267Gln) "previously reported pathogenic" whereas ClinVar lists c.800G>A as Uncertain significance (single submitter) [URL:https://www.ncbi.nlm.nih.gov/clinvar/?term=GSS%5Bgene%5D].

Consanguinity is documented in individual families (one report describes consanguineous parents and an elder sibling who died at 2 months with similar acidosis [DOI:10.18502/wjpn.v7i1.17327]) but is not required: other probands had non-consanguineous parents [PMID:37576147]. No consanguinity rate was found in the sources. Carrier parents are clinically unaffected: heterozygotes have "an enzyme activity of about 55% of the normal mean and normal levels of glutathione" [PMID:17397529]; parents of a Spanish proband had activity "around half the normal level" [PMID:11167850]. Population carrier frequency: no data in the cards. GWAS or other common-variant risk loci: no evidence found.

### Environmental risk factors
Environment does not cause GSSD but can precipitate or unmask illness. Acetaminophen exposure in the 48 hours before admission led to diagnosis of a mild, isolated haemolytic form in an infant [PMID:27581854]. Patients "should avoid drugs known to precipitate hemolytic crises in patients with glucose-6-phosphate dehydrogenase deficiency" [PMID:17397529]. Infections: severe-form patients "develop recurrent bacterial infections, probably due to defective granulocyte function" [PMID:17397529]; about 25% of reported patients die neonatally from infection or electrolyte disturbance [PMID:37576147]. Fava beans: no evidence in the sources reviewed. See Section 5.

### Protective factors
Genetic: most alleles are "leaky" so "many patients have residual enzyme activity" [PMID:17397529]; mildly affected patients carry mutations affecting enzyme stability, whereas moderate/severe patients carry mutations compromising catalytic properties [PMID:15990954]. Mutation type "can, to some extent, predict a mild versus a more severe phenotype" [PMID:15717202], but fibroblast enzyme activity, GSH and gamma-glutamylcysteine did not separate moderate from severe phenotypes (same card). No protective modifier variants have been identified in these sources. Environmental: early diagnosis, correction of acidosis and early vitamin C/E supplementation were "most predictive of survival and long-term outcome" in 28 patients [PMID:17397529]; these modify outcome rather than disease occurrence.

### Gene-environment interactions and phenocopy
The acetaminophen-unmasked infant above is the only interaction documented; his 5-oxoprolinuria had resolved 15 days later [PMID:27581854]. Review text attributes the mild/moderate/severe forms to "different mutations or epigenetic modifications" [PMID:17397529]; no epigenetic data are given. Acquired pyroglutamic acidosis is a phenocopy occurring "in individuals without these defects" [PMID:39407841]; it is typically adult-onset on paracetamol (Section 5). Whether GSS carriers or mild GSSD patients are over-represented among acquired cases is not addressed in these sources.
## 3. Phenotypes

### Phenotype table

HPO IDs below come from the HPO annotation card where marked (HPO); other IDs are annotation suggestions only. The HPO frequencies come from OMIM:231900 (the mild, haemolytic-anaemia-only entry) and rest on very small denominators. HPO gives no frequencies for OMIM:266130 [OMIM:266130]. The cohort frequencies are from series of 28 patients [PMID:11445798] and 41 patients [PMID:15717202]. Only the Ristoff 2001 counts are reported per phenotype; the Njalsson 2005 abstract gives no per-phenotype counts.

| Phenotype | Type | Suggested HPO term | Onset | Severity / progression | Frequency | Evidence |
|---|---|---|---|---|---|---|
| Hemolytic anemia | sign / lab | Hemolytic anemia HP:0001878 (HPO) | Neonatal in many cases | Mild (compensated) to transfusion-requiring | 4/4 (HPO, OMIM:231900) [OMIM:266130]; core feature of all three forms [PMID:15990954] | human clinical; database |
| Metabolic acidosis | lab / sign | Metabolic acidosis HP:0001942 (HPO) | Neonatal in moderate/severe forms | Severe, chronic; bicarbonate-correctable | 2/4 (HPO, OMIM:231900) [OMIM:266130] | human clinical; database |
| 5-Oxoprolinuria | lab | Increased urinary L-pyroglutamic acid HP:0410132 (HPO) | Neonatal | In all three groups, more pronounced in moderate/severe [PMID:15990954] | 4/4 (HPO) [OMIM:266130] | human clinical; database |
| Reduced GS activity | lab | Reduced glutathione synthetase level HP:0003343 (HPO) | Congenital | Residual activity often present ("leaky" mutations) [PMID:17397529] | 6/6 (HPO) [OMIM:266130] | human clinical; database |
| Low glutathione (erythrocytes/fibroblasts) | lab | none selected | Congenital | Not different between neurologic and non-neurologic patients [PMID:11445798] | Part of diagnostic criteria [PMID:17397529] | human clinical |
| Jaundice / hyperbilirubinemia | sign | Jaundice HP:0000952; Hyperbilirubinemia HP:0002904 (suggestions) | Neonatal (day 6 in one case) [PMID:37576147] | Not graded | Case-level only | human clinical (case reports) |
| Seizures / neurologic involvement | sign | Seizure HP:0001250 (HPO) | Infancy to childhood | Progressive in severe form | 16/28 severely affected with neurologic symptoms [PMID:11445798] | human clinical |
| Intellectual disability / psychomotor retardation | sign | Intellectual disability HP:0001249 (HPO) | Infancy onward | Progressive in severe form | 2/4 (HPO, OMIM:231900) [OMIM:266130]; 2/4 in Gunduz series [PMID:26669244] | human clinical |
| Spastic tetraparesis | sign | HP:0001285 (HPO) | Not stated | Severe form | no frequency given | database |
| Ataxia | sign | HP:0001251 (HPO) | Not stated | Severe form | no frequency given | database |
| Recurrent bacterial infection | sign | Recurrent bacterial infections HP:0002718 (suggestion) | Not stated | Severe form | 5/28 [PMID:11445798] | human clinical |
| Neutropenia | lab | Decreased total neutrophil count HP:0001875 (HPO) | Episodic | Recurrent | single child [PMID:465367] | human clinical; in vitro |
| Rod-cone retinal dystrophy / pigmentary retinopathy | sign | Pigmentary retinopathy HP:0000580 (HPO) | Adulthood in sisters; ERG changes by age 6 in one boy | Progressive | case-level only | human clinical |
| Cystoid macular edema | sign | Cystoid macular edema HP:0011505 (suggestion) | Adulthood | Progressive; carbonic anhydrase inhibitors temporarily effective | twins, sisters | human clinical |
| Multiple congenital anomalies | sign | e.g. Cleft palate HP:0000175, Intrauterine growth retardation HP:0001511 (suggestions) | Prenatal | Severe | two fetuses; single cases | human clinical |
| Dilated cardiomyopathy | sign | Dilated cardiomyopathy HP:0001644 (suggestion) | Neonatal | Possible new complication | single case | human clinical |
| Fanconi nephropathy | sign | Renal Fanconi syndrome HP:0001994 (suggestion) | Not stated | n/a | 2/5 (brothers) [PMID:10450861] | human clinical |

### Severity classes

Clinical severity is classed as mild, moderate or severe. Mild patients have a compensated haemolytic anaemia. Moderate patients have, in addition, metabolic acidosis. Severe patients "also develop neurological defects and show increased susceptibility to bacterial infections." [PMID:15990954] Orphanet describes it as "A rare disorder characterised by hemolytic anemia, associated with metabolic acidosis and 5-oxoprolinuria in moderate forms, and with progressive neurological symptoms and recurrent bacterial infections in the most severe forms." [ORPHA:32] Moderate and severe phenotypes "could not be distinguished based on enzyme activity, GSH or gamma-glutamylcysteine levels in cultured fibroblasts." [PMID:15717202] Those authors also suggest that "the clinical classification given to the patients may be influenced by variation in follow-up." [PMID:15717202] The review text attributes the clinical forms to "different mutations or epigenetic modifications in the glutathione synthetase gene" [PMID:17397529]. Which clinical form a given patient falls into therefore rests on genotype, but is not fully predictable.

### Haematological phenotype

Haemolytic anaemia is the one consistent feature. Four Spanish probands showed a wide range: "One case exhibited a neonatal haemolytic anaemia associated with oxoprolinuria, but without neurological manifestations." [PMID:11167850] Two had well-compensated haemolysis without anaemia or splenomegaly. One had moderate-to-severe chronic anaemia with splenomegaly, which splenectomy corrected [PMID:11167850]. In the severe neonatal case of Ekuni, "The patient required blood transfusion twice during the acute phase for hemolytic anemia." [PMID:37050856] All five Saudi patients "presented with hemolytic anemia and metabolic acidosis" [PMID:10450861]. Hemolysis can be isolated and recurrent. In one infant, acetaminophen exposure revealed a mild form with isolated haemolytic anaemia, and the 5-oxoprolinuria had resolved by 15 days later [PMID:27581854]. This is a contrary point: normal urine at one time point does not exclude the diagnosis. Soylu-Ustkoyuncu's authors state that isolated hemolysis and 5-oxoprolinuria are distinct conditions within the spectrum [PMID:28267090].

### Acid-base and metabolic phenotype

"Patients with the moderate variant usually present in the neonatal period with severe and chronic metabolic acidosis, 5-oxoprolinuria, and mild/moderate hemolytic anemia." [PMID:17397529] Urinary 5-oxoproline can reach up to 1 g/kg/day [PMID:17397529]. Reported values include 3815 mmol/mol creatinine in a 1-day-old girl with homozygous p.R125H [PMID:28267090] and 1,100 (normal 0-10) in a day-6 Chinese infant [PMID:37576147]. In both Larsson sisters, chronic acidosis "was corrected by substitution with bicarbonate." [PMID:4047346] Three of four patients in the Gunduz series benefited from sodium hydrogen carbonate [PMID:26669244].

### Neurological phenotype

In the 28-patient follow-up, "Sixteen patients were severely affected with neurologic symptoms such as seizures and psychomotor retardation; 7 had died at the time of the study." [PMID:11445798] The review lists psychomotor and mental retardation, seizures, spasticity, ataxia and intention tremor as progressive features of the severe form [PMID:17397529]. Outcomes are variable. In the Gunduz series of four, "One patient died at 4 months old, one patient's growth and development are normal, two patients have developed intellectual disability and seizures in the long term follow up period." [PMID:26669244] A Japanese infant had febrile convulsions from 11 months and mild neurodevelopmental delay at 25 months [PMID:37050856]. Other cases kept normal neurological status or intellect on treatment: a newborn on follow-up [PMID:40697680] and a 19-year-old woman [PMID:26984560]. In one child, development was reported as normal at 7.5 years, yet "recurrent seizures, occurring four times" had led to anti-epileptic drugs [DOI:10.18502/wjpn.v7i1.17327]. In the Larsson sisters, "mental retardation developed progressively without additional clinical neurological symptoms." [PMID:4047346] Neurologic status was not related to GS activity or glutathione levels [PMID:11445798].

### Infection and neutrophil phenotype

Five of 28 patients had recurrent bacterial infections [PMID:11445798], probably from defective granulocyte function [PMID:17397529]. In one child, neutrophils "contained 10--20% of normal glutathione content." [PMID:465367] They accumulated excess hydrogen peroxide and killed bacteria poorly after ingestion (in vitro) [PMID:465367]. In an infant treated with vitamin E, the leukocytes had released 60 per cent more hydrogen peroxide than normal. Their functional defects went away on alpha-tocopherol [PMID:481537]. Both are single-patient observations.

### Retinal phenotype

Retinal disease is documented mainly in adults and in a few children. "Severe GS deficiency is associated with progressive retinal dystrophy of the rod-cone type, affecting the central retina with advanced macular edema in adulthood." [PMID:19111905] The sisters had "Binocular cystic macular edema" in the fovea and perifoveal areas, with low or absent rod ERG b-waves [PMID:19111905]. Their visual acuity was unchanged and myopia decreased [PMID:19111905]. A second report of two sisters found progressive retinal dystrophy with hyperpigmentations and maculopathy, and attenuated or nearly abolished ERGs [PMID:17206463]. A 6-year-old boy had increased parafoveal autofluorescence and altered photoreceptor and RPE layers on OCT [PMID:25727596]. Monozygotic twins with cystoid macular oedema improved temporarily on acetazolamide with or without dorzolamide [PMID:29395598]. The Larsson sisters had abnormal ERGs, and glutathione, mercaptopropionylglycine and vitamin E did not change them [PMID:4047346].

### Congenital anomalies

Two fetuses carried GSS c.800G>A p.(Arg267Gln) with a 2.4 kb deletion and showed "phocomelia, cleft palate, intra-uterine growth retardation, genito-urinary malformations, and congenital heart defect." [PMID:39221916] Only one earlier GSS case with limb malformations had been reported [PMID:39221916]. An infant homozygous for p.Arg267Gln had "unilateral right femur agenesis", plus bilateral subependymal pseudocysts and increased basal ganglia echogenicity [PMID:31198081]. Another neonate had intrauterine periventricular cystic lesions and dilated cardiomyopathy [PMID:41204648]. These are case-level findings with no frequency. The sources differ in emphasis: one states "Femur agenesis had not previously been associated with GSS." [PMID:31198081] The fetal report cites one earlier limb-malformation case [PMID:39221916]. None of these anomalies appears in the HPO annotation for OMIM:266130.

### Mortality and renal involvement

Seven of 28 patients had died at the time of study [PMID:11445798]. A literature statement says "approximately 25% of these patients die during the neonatal period owing to infection or electrolyte disturbance" [PMID:37576147]. One infant died at 15 months of acidosis and sepsis [PMID:25166299]. Beyond Fanconi nephropathy in two Saudi brothers [PMID:10450861], no renal findings are on the cards.

### Quality-of-life impact

No formal quality-of-life instruments or patient-reported outcomes appear in the sources reviewed. Functional impact can only be inferred: intellectual disability and seizures in some survivors; declining visual acuity prompted the retinal work in the sisters [PMID:17206463]; and lifelong treatment is recommended [PMID:26984560]. Other survivors have normal development, so impact varies widely.
## 4. Genetic/Molecular Information

### Causal gene
GSS (glutathione synthetase) is the only gene associated with GSSD in the sources reviewed. The HGNC record gives approved symbol GSS at 20q11.22, OMIM gene 601002, Entrez Gene 2937, UniProt P48637, EC 6.3.2.3, and MANE Select transcript NM_000178.4 [HGNC:4624]. NCBI Gene places it on NC_000020.11 at 34928432..34956027 (complement strand) and reports "exoncount": 15 [NCBIGene:2937]. The Ensembl gene is ENSG00000100983 [ENSEMBL:ENSG00000100983]. A review notes that the genome contains only one glutathione synthetase gene [PMID:17397529]. Evidence type: database records.

### Protein and structure
UniProt P48637 describes a 474-residue, 52,385 Da protein (cytosolic, GO:0005829, IBA) that catalyzes gamma-L-glutamyl-L-cysteine + glycine + ATP = glutathione + ADP + phosphate + H(+), binds one Mg(2+) per subunit, and is a homodimer [UniProt:P48637]. It also lists an isoform 2 lacking residues 93-203 and a second, similarity-based activity producing ophthalmate [UniProt:P48637]. X-ray structures are PDB 2HGS (2.10 A) and 8FBZ (1.59 A) [UniProt:P48637]. The crystal structure of human GS at 2.1 A with ADP, two Mg ions, sulfate and glutathione showed an ATP-grasp fold with "no detectable sequence identity with other family members including its bacterial counterpart, Escherichia coli GS" and a rare gene-permutation circular shift of secondary-structure elements [PMID:10369661]. Site-directed mutagenesis plus molecular-mechanics/semiempirical calculations (in vitro + computational) identified conserved binding-site residues Glu-144, Asn-146, Lys-305 and Lys-364, with "the negatively charged Glu-144 residue plays a major role in catalysis" [PMID:14990577]. UniProt's feature table places ATP/Mg(2+) binding at 144, 146, 305 and 364-373 and substrate binding at 125, 148-151, 214-220, 267-270 and 450/461-462, so patient substitutions at Arg125, Asp219 (next to annotated substrate-binding residue 220), Arg267 and Tyr270 fall in or beside annotated binding segments (database annotation; the mapping is my inference, not a published statement) [UniProt:P48637].

### Pathogenic variants
ClinVar (NM_000178.4) lists 84 records returned by GSS[gene] AND (pathogenic OR likely pathogenic). The retriever's tally of their germline classifications was Pathogenic 32, Likely pathogenic 23, Pathogenic/Likely pathogenic 17, Uncertain significance 9, Conflicting 3 [URL:https://www.ncbi.nlm.nih.gov/clinvar/?term=GSS%5Bgene%5D]. So 72 records are P/LP, but 15 of the 84 are chromosome-20q copy-number records spanning GSS and many other genes, not GSS-specific. My own count of the remaining 69 transcript-level records gives about 18 nonsense, 16 frameshift, 3 in-frame or haplotype deletions, 11 splice/intronic, 9 P/LP missense, 9 VUS and 3 conflicting. gnomAD v4 lists 2,836 GSS variant records, including 51 frameshift, 32 stop-gained and 120 predicted-LoF-class records [ENSEMBL:ENSG00000100983]; this shows LoF alleles exist in the population, consistent with a recessive disorder, but gnomAD frequencies in that summary are flagged unverified.

| Variant (HGVS c. / p.) | Type | ClinVar | gnomAD v4 (exome AC/AN) | Functional / clinical data |
|---|---|---|---|---|
| c.799C>T / p.Arg267Trp | missense | P/LP, multiple submitters, no conflicts | 25/1,461,128 | kinetics studied in vitro [PMID:10861239]; UniProt "R -> W (in GSSD; dbSNP:rs121909308)" [UniProt:P48637] |
| c.847C>T / p.Arg283Cys | missense | P/LP, multiple submitters | 19/1,461,208 (genome 1/152,220) | 10-fold decreased activity (UniProt); two brothers with Fanconi nephropathy [PMID:10450861] |
| c.656A>G / p.Asp219Gly | missense | P/LP, multiple submitters | 20/1,461,796 (genome 2) | UniProt: CNSHA6 (mild, no neurologic signs); homozygous 656 A>G in two Spanish patients [PMID:11167850] |
| c.373C>T / p.Arg125Cys | missense | P/LP, multiple submitters | 30/1,461,820 (genome 37/152,086) | kinetics studied in vitro [PMID:10861239] |
| c.374G>A / p.Arg125His | missense | Pathogenic, single submitter | not on card | homozygous neonate, urine 5-oxoproline 3815 mmol/mol creatinine [PMID:28267090] |
| c.809A>G / p.Tyr270Cys | missense | Likely pathogenic, single submitter | 8/1,460,928 | UniProt: 100-fold decreased activity |
| c.563T>C / p.Leu188Pro | missense | Conflicting classifications | not returned | UniProt: 100-fold decreased activity |
| c.941C>T / p.Pro314Leu | missense | Conflicting classifications | 509/1,461,862; 2 homozygotes (genome 409/152,314) | in vitro "classified as a neutral mutation" [PMID:15056072] |
| c.491G>A / p.Arg164Gln | missense label, splicing effect | Pathogenic, multiple submitters | not on card | see Splicing below |
| c.800G>A / p.Arg267Gln | missense | Uncertain significance, single submitter | not on card | homozygous infant with femur agenesis [PMID:31198081]; compound heterozygous fetuses [PMID:39221916] |
| c.1343_1348delTACTTC / p.L448_L449del | in-frame deletion | novel (not on ClinVar card) | not on card | compound heterozygote with c.491G>A, severe neonatal GSSD [PMID:37576147] |
| g.34944530_34946833del (2.4 kb, exon 3) | intragenic deletion | not on ClinVar card | not on card | out-of-frame; with p.Arg267Gln in two fetuses [PMID:39221916] |
| c.988C>T / p.Arg330Cys | missense | no P/LP record in query (ClinVar lists p.Arg332Cys c.994C>T as VUS) | 1,396/1,461,848 (AF 9.5e-4) | UniProt: CNSHA6, "uncertain significance"; kinetics studied [PMID:10861239] |

Frameshift, nonsense and splice records in ClinVar include c.14G>A p.Trp5Ter (Pathogenic), c.764_767del p.Phe255fs (Likely pathogenic), c.1030-1G>A and c.835-2A>G (both Likely pathogenic) [URL:https://www.ncbi.nlm.nih.gov/clinvar/?term=GSS%5Bgene%5D]. The gnomAD p.Arg330Cys (c.988C>T) and ClinVar p.Arg332Cys (c.994C>T) are different positions and should not be merged. UniProt's 100-fold activity decreases for L188P and the Tyr270 variants differ from the 2-27% Vmax range in the later bacterial-expression study [PMID:15056072]; the cards do not explain the difference. Discrepancy: ClinVar rates p.Arg267Gln as uncertain significance, whereas Jury et al. call it "previously reported pathogenic" [PMID:39221916].

### Variant classes and spectrum
In the 41-patient, 33-family cohort there were 27 different mutations: "14 missense, 9 splice, 2 deletions, 1 insertion and 1 nonsense mutation", with 23 homozygous and 18 compound heterozygous patients [PMID:15717202]. HGMD (January 2023, as cited in a case report) held 43 variants: missense 55.8%, splice 21.0%, small indels 11.5%, large indels 7.0%, nonsense 4.7% [PMID:37576147]. Eight variants occurred in 10 Chinese patients (frameshift 37.5%, missense 25.0%), and c.491G>A made up 60.0% (12/20) of Chinese alleles [PMID:37576147]. The first molecular study found seven mutations on six alleles (one splice, two deletions, four missense), functionally defective in bacterial expression and yeast complementation [PMID:8896573]. Dahl et al. found 13 missense mutations in 18 alleles [PMID:9215686].

### Genotype-phenotype correlation
"All mutations causing frameshifts, premature stop codons or aberrant splicing were associated with moderate or severe clinical phenotypes" [PMID:15717202]. The review framework is that mild patients carry mutations affecting enzyme stability, whereas moderate and severe patients carry mutations compromising catalytic properties [PMID:15990954]. In vitro, patient missense mutants differ in mechanism: of R125C, R267W, R330C and G464V, one mainly raised Km (lower glycine affinity), two altered Km and Vmax, and one reduced stability [PMID:10861239]; six of seven further mutants (L188P, D219A, D219G, Y270C, Y270H, R283C) cut Vmax to 2-27% of wild type [PMID:15056072]. Contrary evidence: moderate and severe phenotypes "could not be distinguished based on enzyme activity, GSH or gamma-glutamylcysteine levels in cultured fibroblasts", and the authors infer additional genetic or environmental modifiers and follow-up variation [PMID:15717202]. Dahl et al. suggest "complete loss of function of both GS alleles is probably lethal", a residual-activity inference [PMID:9215686]; a review likewise says most mutations are leaky [PMID:17397529]. The cohort findings are human clinical; the kinetics are in vitro. The cards do not support a clean variant-by-variant severity assignment.

### Splicing and RT-PCR
In 7 of 30 index cases no mutation was found in coding exons or exon-intron boundaries, yet "RT-PCR mediated sequence analysis revealed previously not reported splice mutations in all patients"; enzyme was undetectable by polyclonal antibody [PMID:14635114]. A Saudi patient had a 141-bp cDNA deletion of the entire exon 4 with genomic "G491 --> A" [PMID:10450861]. Wu et al. note c.491G>A was first considered missense (p.R164Q) but affects splicing, and state that Shi et al. showed exon 5 skipping; this exon number differs from the exon 4 reported by Al-Jishi, and the cards do not resolve it [PMID:37576147]. In the fetal brain RNA-seq, the exon 3 out-of-frame deletion allele appeared degraded (missense allele 88% of reads), suggesting nonsense-mediated decay [PMID:39221916].

### Germline origin, modifiers, epigenetics, chromosomal change
All reported cases are germline, autosomal recessive; somatic origin is not applicable. Modifier genes: only a non-specific inference of "additional genetic or environmental factors" [PMID:15717202]; no specific modifier gene was identified in the sources. Epigenetics: a review says clinical forms may reflect "different mutations or epigenetic modifications" but cites no epigenetic data [PMID:17397529]. Chromosomal abnormalities: ClinVar contains 20q11 copy-number records ("See cases"/"not provided"), but no source tied them to GSSD; no evidence of a causal chromosomal abnormality was found.
## 5. Environmental Information

GSSD is a genetic disease; the environmental factors below act only as triggers or modifiers. Most data concern the acquired (non-genetic) form of 5-oxoproline acidosis, which phenocopies GSSD biochemically.

### Drugs
**Paracetamol/acetaminophen.** In a systematic review of 131 published acquired cases, "At least 92% of patients were on paracetamol therapy for >10 days at an appropriate dose, 32% on a β-lactamase-resistant penicillin, and 2.3% on vigabatrin" [PMID:39407841] (literature review; suggested CHEBI for paracetamol: CHEBI:46195). A review of 100 cases states "The vast majority of pyroglutamic acidosis cases occur in patients on regular, therapeutic doses of paracetamol" [PMID:38431210]. Of 22 adults, 21 had major acetaminophen exposure and 18 (82%) were women [PMID:17699243]. Acetaminophen levels "are very rarely in the toxic range" [PMID:24235282].

**Flucloxacillin and other beta-lactamase-resistant penicillins.** "In about a third of cases, flucloxacillin is co-prescribed" [PMID:38431210]; a single case report describes a 71-year-old woman with endocarditis on flucloxacillin plus paracetamol [PMID:37260733].

**Vigabatrin.** Present in only 2.3% of acquired cases [PMID:39407841]; transient 5-oxoprolinuria was also associated with vigabatrin in a urine screening series [PMID:10094443].

**Proposed mechanism (acquired form).** Paracetamol "conspires to divert the glutathione cycle, leading to the overproduction of pyroglutamate" [PMID:38431210]; a futile 5-oxoproline cycle "is activated by the depletion of both glutathione and cysteine" [PMID:24235282], although "the specific metabolic derangements that cause the 5-oxoproline accumulation remain unclear" (same source). Methionine or N-acetylcysteine may accelerate resolution [PMID:24235282]; N-acetylcysteine evidence is "anecdotal" [PMID:38431210]. Fatality was 18% overall, 24% without versus 11% with acetylcysteine [PMID:39407841].

**Relevance to GSSD.** Direct evidence is a single infant in whom acetaminophen exposure "allowed the diagnosis of a mild form of glutathione synthetase deficiency, characterized by isolated HA" [PMID:27581854]. No cards report flucloxacillin or vigabatrin precipitating crises in confirmed GSSD patients; that is not established. Separately, GSSD patients are advised to avoid G6PD-type haemolytic drugs [PMID:17397529]. Note that the acquired-case reviews do not report GSS genotyping, so a hidden contribution of mild GSS variants cannot be assessed.

### Lifestyle and nutrition
Acquired cases occur on a background of poor nutrition: 74% had pre-existing conditions "such as undernutrition, alcohol-use disorder, or kidney disease" [PMID:39407841]; "Most of the patients were malnourished as a result of multiple medical comorbidities" [PMID:17699243]; patients are "typically with under-nourishment of some form" [PMID:38431210]. Methionine is protective in a rodent model [PMID:24235282]. For GSSD itself, no evidence on diet or lifestyle as risk factors was found in the sources reviewed.

### Infectious agents
Infections are not causal. In acquired cases 69% had an ongoing infection [PMID:39407841]. In GSSD, severe-form patients have recurrent bacterial infections [PMID:17397529], and one infant died of "severe metabolic acidosis and sepsis" at 15 months [PMID:25166299]. No specific pathogen is linked.

### Other exposures
Transient 5-oxoprolinuria also accompanies Stevens-Johnson syndrome, homocystinuria, extreme prematurity, and neonatal urea cycle defects, tyrosinaemia type I, or decompensated propionic/methylmalonic acidaemia [PMID:10094443]. Data on toxins, radiation, occupation or geography: not available.
## 6. Mechanism / Pathophysiology

### Causal chain from variant to phenotype
Each step is marked D (demonstrated, with the evidence type) or I (inferred; plausible but not directly shown in the cards).

1. Biallelic germline GSS variants (mostly leaky missense; also splice, nonsense, frameshift) lead to reduced glutathione synthetase protein and activity. D, human fibroblasts and in vitro: patients without exonic mutations had severely decreased activity and enzyme "undetectable using a polyclonal antibody" [PMID:14635114]; missense mutants had Vmax 2-27% of wild type or lower stability [PMID:15056072].
2. Reduced GS activity results in low cellular glutathione (GSH). D, human cells: patient neutrophils held "10--20% of normal glutathione content" [PMID:465367]; red-cell glutathione was 49.5%, 12.6%, 11.5% and 15% of normal in four Spanish patients [PMID:11167850]; fibroblast residual GS activity correlated with GSH [PMID:15717202].
3. Low GSH leads to loss of feedback inhibition of gamma-glutamylcysteine synthetase and over-production of gamma-glutamylcysteine. D in patient cells and placenta [PMID:4152248]; the feedback mechanism is the stated interpretation of reviews [PMID:17397529].
4. Excess gamma-glutamylcysteine is converted by gamma-glutamyl cyclotransferase into 5-oxoproline. D (formation from the dipeptide shown) [PMID:4152248]; the enzyme step is named in a review [PMID:17397529].
5. 5-oxoproline production exceeding 5-oxoprolinase capacity results in accumulation in body fluids and massive urinary excretion. D [PMID:4152248].
   - Branch A: 5-oxoproline accumulation leads to chronic metabolic acidosis. D as association in patients; causal link stated by reviews and authors (I for strict causation) [PMID:17397529].
   - Branch B: low GSH in erythrocytes leads to oxidative injury of red cells and haemolytic anaemia. I (authors' mechanistic statement; no direct red-cell oxidation data on the cards) [PMID:37576147].
   - Branch C: low neutrophil GSH results in hydrogen peroxide accumulation and microtubule damage, which leads to impaired bacterial killing and infection susceptibility. D, in vitro neutrophil function in single patients [PMID:465367] [PMID:481537]; infection link itself is I.
   - Branch D: low GSH and 5-oxoproline, possibly with raised cysteine, lead to oxidative CNS injury and neurological dysfunction and retinal dystrophy. Largely I; supported by in vitro rat-brain data [PMID:17238006].
   - Branch E: limb, palate and cardiac anomalies in two fetuses (and femur agenesis in one infant) are not yet linked to any step; the fetal-case authors only propose a "potential phenotypic extension" of GSSD. Unresolved [PMID:39221916] [PMID:31198081].

### Molecular pathway
GS catalyzes the second step of GSH synthesis (gamma-L-glutamyl-L-cysteine + glycine + ATP to glutathione + ADP + phosphate) [UniProt:P48637]. The metabolic lesion lies "at the glutathione synthetase (EC 6.3.2.3) step of the gamma-glutamyl cycle" [PMID:4152248]. Wellner's enzyme studies (placenta, fibroblasts, erythrocytes of two sisters) tied excess urinary 5-oxoproline to "increased synthesis of gamma-glutamyl-cysteine" [PMID:4152248]. Reviews describe GSH as feedback inhibitor of gamma-glutamylcysteine synthetase and place gamma-glutamyl cyclotransferase between the dipeptide and 5-oxoproline [PMID:17397529]. The 5-oxoprolinase step is rate-limiting: 5-oxoproline "is produced in amounts that exceed the normal capacity of 5-oxoprolinase to convert it to glutamate" [PMID:4152248]. Patient fibroblasts accumulate gamma-glutamylcysteine and cysteine, and the dipeptide may partly substitute for GSH [PMID:17397529]. Yeast data fit this: a gsh2 (GS) deletion strain "lacked GSH and accumulated the dipeptide gamma-Glu-Cys intermediate" and was unaffected in resistance to H2O2, tert-butyl hydroperoxide and superoxide, although the dipeptide "could not fully substitute for the essential function of GSH" and the strain needed exogenous GSH for wild-type growth [PMID:9307967]. Impaired synthesis of cysteinyl leukotrienes (including LTC4) in patients is reported in a review [PMID:17397529].

### Protein dysfunction
Loss of function arises through three biochemical routes shown in vitro: lower glycine affinity (higher Km), lower Vmax, or reduced enzyme stability [PMID:10861239]. Negative co-operativity for the gamma-glutamyl substrate analog was abolished in five mutants and became positive in one [PMID:15056072]. P314L was kinetically neutral [PMID:15056072]. A mild/moderate/severe classification has been tied to stability versus catalytic mutations [PMID:15990954], but fibroblast activity, GSH and gamma-glutamylcysteine did not separate moderate from severe cases [PMID:15717202]. Heterozygous carriers have about 55% of normal enzyme activity with normal glutathione levels, so one functional allele appears sufficient (inference) [PMID:17397529].

### Metabolic and biochemical abnormalities
Reported abnormalities are low GSH, raised urinary 5-oxoproline (1,100 against a normal range 0-10 in a Chinese neonate [PMID:37576147]; 3815 mmol/mol creatinine in a neonate with homozygous p.R125H [PMID:28267090]), metabolic acidosis, and elevated amniotic-fluid 5-oxoproline in affected fetuses [PMID:39221916]. 5-oxoprolinuria occurs in all three severity groups but is more pronounced in moderate and severe forms [PMID:15990954]. Contrary: GS deficiency restricted to erythrocytes "results in hemolytic anemia but no 5-oxoprolinuria" [PMID:9679548]; erythrocytes lack gamma-glutamyl transpeptidase and 5-oxoprolinase [PMID:9679548]. It is a reasonable inference, not stated on the cards, that this explains why the erythrocyte-restricted form lacks 5-oxoproline accumulation. A related acquired condition, 5-oxoproline acidosis with chronic acetaminophen use, is attributed to a futile cycle "activated by the depletion of both glutathione and cysteine", though "the specific metabolic derangements that cause the 5-oxoproline accumulation remain unclear" [PMID:24235282].

### Immune involvement: neutrophils
In one child with GS deficiency and recurrent neutropenia, neutrophils had normal chemotaxis, particle ingestion and glucose oxidation but, after ingestion, accumulated "excess hydrogen peroxide compared with normal cells" and had impaired iodination and bacterial killing; electron microscopy showed damaged microtubules and membranes, and circulating cells looked less mature, suggesting increased turnover [PMID:465367]. In an infant, untreated leukocytes released 60 per cent more H2O2 than normal, iodinated 20-25% of normal particle numbers and failed to kill bacteria despite normal phagocytosis; 400 IU/day alpha-tocopherol for three months normalised these abnormalities with microtubule assembly [PMID:481537]. These are two single-patient human clinical studies with in vitro assays. Reviews attribute recurrent bacterial infections in some severe patients to "defective granulocyte function" [PMID:17397529].

### Tissue damage, oxidative stress and ferroptosis
Rat cerebral cortex and cerebellum (14-day-old, in vitro, 0.5-3.0 mM 5-oxoproline) showed protein oxidation, raised carbonyl and DCF signals, lower sulfhydryl and lower total antioxidant potential [PMID:17238006]. Contrary: lipid peroxidation measures (chemiluminescence, TBARS) and catalase, SOD and GPx activities were unchanged [PMID:17238006]. Also contrary to a simple oxidative-DNA-damage model, fibroblasts from 11 patients and 5 controls showed "no significant difference in background levels of DNA damage" by comet/FPG assay and equal gamma-irradiation sensitivity, so "factors other than GSH protect DNA from oxidative damage" [PMID:16036337]. In mouse (model organism, not human), postnatal germ-cell Gss deletion (Stra8-Cre) gave age-dependent subfertility: at 2 months compensatory GPX4 kept ROS in check, whereas at 8 months GPX4 fell and ALOX15 rose, producing ROS, lipid peroxidation and testicular ferroptosis that spared spermatogonia but disrupted meiosis and caused acrosome heterotopia; injected GSH or Fer-1 rescued it [PMID:38114454]. No card documents ferroptosis or testicular dysfunction in human GSSD.

### Epigenetic changes and molecular profiling
No epigenetic data were found; a review only speculates that forms may reflect "epigenetic modifications" [PMID:17397529]. The only transcript-level profiling is brain RNA-seq from two affected fetuses, which showed the exon 3 out-of-frame deletion and 88% monoallelic expression of the p.Arg267Gln allele, suggesting nonsense-mediated decay; no pathway-level transcriptome result is on the card [PMID:39221916]. No proteomic or metabolomic profiling was found.

### Upstream versus downstream, cell types
Upstream: GSS variants and residual GS activity. Midstream: GSH depletion and gamma-glutamylcysteine/5-oxoproline accumulation. Downstream: acidosis, red-cell lysis, neutrophil dysfunction, CNS and retinal damage. Cell types with direct evidence are fibroblasts (activity, GSH, DNA damage), erythrocytes (GSH), neutrophils (function) and, in mouse, germ cells. Neuronal and retinal cell involvement is not directly shown in human tissue on the cards.

### Suggested ontology terms (annotation suggestions only)
| Concept | Term |
|---|---|
| Glutathione biosynthetic process | GO:0006750 |
| Glutathione synthase activity | GO:0004363 |
| Glutathione metabolic process | GO:0006749 |
| Response to oxidative stress | GO:0006979 |
| Ferroptosis | GO:0097707 |
| Cytosol (UniProt IBA) | GO:0005829 |
| Erythrocyte | CL:0000232 |
| Neutrophil | CL:0000775 |
| Fibroblast | CL:0000057 |
| Glutathione; 5-oxo-L-proline | CHEBI:16856; CHEBI:18183 |
## 7. Anatomical Structures Affected

GSS deficiency is a systemic enzyme defect with a few dominant organ-level consequences. Ontology IDs below are annotation suggestions. IDs that appear on database cards (GO:0005829, HP terms) are marked as such.

### Organ level

**Primary: blood and erythrocytes.** Erythrocytes show both the biochemical defect and the main clinical consequence. Diagnosis rests on "Low activity of glutathione synthetase in cultured skin fibroblasts and/or red blood cells" and low glutathione in red cells and/or fibroblasts [PMID:17397529]. Four Spanish probands had red-cell glutathione at 49.5%, 12.6%, 11.5% and 15% of normal [PMID:11167850]. One had splenomegaly, which splenectomy corrected [PMID:11167850]. Suggested terms: UBERON:0000178 (blood), CL:0000232 (erythrocyte), UBERON:0002106 (spleen). Evidence is human clinical.

**Primary: systemic acid-base and urinary excretion.** The acidosis is systemic. It arises from accumulation of 5-oxoproline in body fluids, which is excreted in urine [PMID:17397529]. The kidney handles the metabolite. Two Saudi brothers with C847>T (Arg283Cys) also had "Fanconi nephropathy" [PMID:10450861], so a direct renal tubular effect is reported in 2 of 5 patients in that series. UniProt notes that isoform 2 is "Detected in colon, kidney, lung, liver," with peripheral blood also listed, and not in heart, skeletal muscle or spleen [UniProt:P48637]. That is an expression note and does not show organ pathology. Suggested terms: UBERON:0002113 (kidney), UBERON:0001088 (urine).

**Primary: brain.** CNS damage is part of the disease definition in UniProt [UniProt:P48637]. Progressive neurological signs occur in the severe form [PMID:17397529]. Imaging in neonates showed "bilateral subependymal pseudocysts and increased echogenicity of the basal ganglia" [PMID:31198081] and "intrauterine periventricular cystic lesions" [PMID:41204648]. Suggested terms: UBERON:0000955 (brain).

**Primary: retina.** Retinal dystrophy is described in adults and in one 6-year-old. In sisters, "Cystic changes were located in the inner nuclear layer and outer plexiform layer" [PMID:19111905]. A 6-year-old boy showed "alteration of photoreceptor and retinal pigment epithelium layers in the parafoveal region" [PMID:25727596]. Another report describes disturbance of "outer and inner layers of the retina" [PMID:17206463]. Suggested terms: UBERON:0000966 (retina), CL:0000210 (photoreceptor cell), CL:0002586 (retinal pigment epithelial cell).

**Secondary and single-case sites.** These are single reports without frequencies. They include the limbs (phocomelia in two fetuses [PMID:39221916]; unilateral right femur agenesis [PMID:31198081]), palate (cleft palate [PMID:39221916]), genito-urinary tract and heart (congenital heart defect in the fetuses [PMID:39221916]; dilated cardiomyopathy in a neonate [PMID:41204648]). Suggested terms: UBERON:0000981 (femur), UBERON:0000948 (heart).

### Body systems

Hematologic (primary), metabolic/acid-base (primary), nervous (CNS), visual, immune (neutrophil function), and, in isolated cases, renal, skeletal, cardiovascular and craniofacial. Orphanet's definition gives the same grouping: haemolytic anaemia, acidosis and 5-oxoprolinuria, and, in the most severe forms, neurological symptoms and infections [ORPHA:32].

### Tissue and cell level

- **Erythrocyte (CL:0000232):** low GS activity, low glutathione, haemolysis [PMID:17397529].
- **Neutrophil (CL:0000775):** "neutrophils contained 10--20% of normal glutathione content" in one child [PMID:465367]. Electron microscopy showed damage to microtubules and membranous structures during phagocytosis [PMID:465367].
- **Fibroblast (CL:0000057):** the cultured skin fibroblast is a diagnostic cell type. Patients accumulate gamma-glutamylcysteine and cysteine in fibroblasts [PMID:17397529]. This is in vitro evidence from patient cells.
- **Retinal photoreceptors and RPE, inner nuclear and outer plexiform layers:** see above. Neuronal cell classes were not specifically examined in the sources reviewed (CL:0000540, neuron, is a general suggestion only).
- **Placenta, fibroblasts, erythrocytes:** the original enzymology of two sisters used these three tissues [PMID:4152248].

### Subcellular level

UniProt gives "GO:0005829; C:cytosol; IBA:GO_Central." [UniProt:P48637] That is a phylogenetically inferred annotation. The entry has no separate subcellular-location comment [UniProt:P48637]. The enzyme is a homodimer [UniProt:P48637]. No experimental, patient-derived localisation data are on the cards. Suggested GO CC term: cytosol GO:0005829.

### Lateralization

The disease is systemic and has no intrinsic laterality. The retinal findings are bilateral: "Binocular cystic macular edema was present in the fovea and perifoveal areas." [PMID:19111905] Subependymal pseudocysts were bilateral [PMID:31198081]. The one lateralized finding is unilateral right femur agenesis in a single infant [PMID:31198081]. It has no recurrence data, so it is not a disease-level pattern.
## 8. Temporal Development

### Onset

Orphanet lists age of onset as "has_age_of_onset: Neonatal" [ORPHA:32]. The moderate form usually presents in the neonatal period with severe chronic metabolic acidosis, 5-oxoprolinuria and haemolytic anaemia [PMID:17397529]. Reported onset ages from case reports (human clinical) include:

- At birth: severe haemolysis and acidosis needing two transfusions [PMID:37050856].
- Day 1: anaemia and respiratory distress, 5-oxoproline 3815 mmol/mol creatinine [PMID:28267090].
- Day 3: cyanosis and grunting [DOI:10.18502/wjpn.v7i1.17327].
- Day 6: tachypnea, jaundice, intractable acidosis and haemolysis [PMID:37576147].
- 4 months: high-anion-gap acidosis and haemolytic anaemia, with death at 15 months [PMID:25166299].

Onset is not always neonatal in the mild form. Some Spanish patients had well-compensated haemolysis without anaemia at steady state [PMID:11167850]. The cards give no age at diagnosis for them.

### Prenatal findings

Prenatal manifestations exist but are poorly characterised. Two fetuses from separate pregnancies, compound heterozygous for c.800G>A p.(Arg267Gln) and an intragenic deletion, had multiple anomalies and elevated amniotic-fluid 5-oxoproline [PMID:39221916]. A neonate had "symptoms in the intrauterine period" with periventricular cystic lesions [PMID:41204648]. An SGA infant had subependymal pseudocysts [PMID:31198081]. In a family whose first child died at 6 weeks, later pregnancies had amniocentesis at 16-17 weeks and the children were unaffected [PMID:8295398]. No formal prenatal frequency is available.

### Progression

No formal staging system exists. The only classification is by severity (mild, moderate, severe), not by disease stage [PMID:15990954]. Within the severe form, neurological symptoms are described as "progressive" [PMID:17397529]. Examples:

- Febrile convulsions began at 11 months and stopped after 2 years. Mild neurodevelopmental delay was present at 25 months [PMID:37050856].
- In two sisters, mental retardation "developed progressively" [PMID:4047346].
- Retinal disease appears later: rod-cone dystrophy with macular oedema in adulthood [PMID:19111905]. Subnormal ERGs and OCT changes were already present at 6 years in one boy [PMID:25727596].
- Retinal findings in some patients can be temporarily improved but not abolished: acetazolamide reduced macular oedema "for a certain period of time" and "result can be temporary sustained after treatment discontinuation." [PMID:29395598]

The authors of the sisters' study "speculate" that antioxidants might prevent retinal dystrophy, but this was not shown [PMID:17206463].

### Course pattern

The course is chronic and lifelong, with episodic crises. Lifelong antioxidant treatment is recommended [PMID:26984560]. Documented triggers on the cards are limited. Acetaminophen exposure in the 48 hours before admission unmasked haemolysis in one infant [PMID:27581854]. Patients "should avoid drugs known to precipitate hemolytic crises in patients with glucose-6-phosphate dehydrogenase deficiency." [PMID:17397529] Infection as a trigger of acidotic or haemolytic crises is not explicitly stated in the cards reviewed. Infection is, however, a cause of death (sepsis in [PMID:25166299]) and a feature of the severe form. Neutropenia in one child was episodic, and circulating neutrophils looked less mature even in infection-free periods [PMID:465367].

### Duration and survival

Follow-up durations in the cards are 25 months [PMID:37050856], 7.5 years [DOI:10.18502/wjpn.v7i1.17327] and 19 years [PMID:26984560]. In the 28-patient cohort, 7 had died [PMID:11445798]. One literature statement is that roughly 25% of patients die in the neonatal period [PMID:37576147].

### Remission and correction

True remission is not described; the genetic defect is lifelong. Metabolic correction is. Bicarbonate corrected acidosis in the Larsson sisters [PMID:4047346]. In a Japanese infant, acidosis and haemolysis were "well controlled" by 25 months [PMID:37050856]. 5-Oxoprolinuria was absent 15 days after the acetaminophen trigger in one infant [PMID:27581854]. By contrast, 5-oxoproline was still 400.4 at follow-up in one Chinese proband [PMID:37576147].

### Critical periods

The neonatal period is the main window. "None of the severely affected patients had been treated with both vitamins C and E from the neonatal period." [PMID:11445798] The authors conclude that early supplementation "may improve the long-term clinical outcome." [PMID:11445798] The review states that early diagnosis, correction of acidosis and early supplementation best predict survival and outcome [PMID:17397529]. Individual reports support this: improved outcome in a Chinese proband after timely treatment [PMID:37576147]. They are uncontrolled, and Mirhosseini's child had recurrent seizures despite expected development [DOI:10.18502/wjpn.v7i1.17327]. A 19-year-old treated from shortly after birth had normal intellect [PMID:26984560]. No controlled comparison of treatment timing exists in the sources.
## 9. Inheritance and Population

### Inheritance pattern

Inheritance is autosomal recessive. Orphanet lists "has_inheritance: Autosomal recessive" [ORPHA:32] and MedlinePlus gives an "autosomal recessive pattern" [URL:https://medlineplus.gov/genetics/condition/glutathione-synthetase-deficiency/]. Family evidence supports this. In a Spanish series the parents of one proband had enzyme activity "around half the normal level" [PMID:11167850]. Heterozygous carriers have "about 55% of the normal mean and normal levels of glutathione" [PMID:17397529]. Heterozygotes are therefore clinically unaffected carriers (human cohort evidence). In a Chinese family a brother carried only the maternal c.491G>A variant, while the affected sister was compound heterozygous for c.491G>A and a paternal deletion [PMID:37576147].

Of 41 patients from 33 families, 23 were homozygous and 18 compound heterozygous [PMID:15717202].

### Epidemiology and prevalence

GSSD is ultra-rare. Orphanet gives a worldwide point prevalence below 1 per million, with 70 reported cases or families: "Worldwide AND has_point_prevalence_range : <1 / 1 000 000" [ORPHA:32]. A 2023 case report states the variants "occur in 1 in 1 million individuals", an unreferenced figure [PMID:37050856]. Counts of reported patients rise with time:
- "This disorder has been described in more than 70 people worldwide." [URL:https://medlineplus.gov/genetics/condition/glutathione-synthetase-deficiency/] This is an undated page.
- "More than seventy patients have been reported in more than 50 families worldwide." [PMID:17397529]
- "To date, no more than 90 GSSD cases have been reported worldwide" [PMID:37576147]. The same paper says about 25% of patients die in the neonatal period (infection or electrolyte disturbance) [PMID:37576147]. This figure is literature-derived and not an incidence study.

No population-based birth incidence, newborn-screening yield or carrier-screening study appears in the sources reviewed.

### Penetrance and expressivity

No formal penetrance estimate is on the cards. Dahl et al. suggest that "complete loss of function of both GS alleles is probably lethal", and most mutations are "leaky" with residual activity [PMID:9215686] [PMID:17397529]. Expressivity is highly variable:
- Among 28 patients, 16 were severely affected with neurological symptoms and 7 had died [PMID:11445798].
- Another series says "The clinical picture varies from patient to patient" [PMID:26669244].
- In the Spanish series, four unrelated patients ranged from neonatal haemolysis with oxoprolinuria to well-compensated haemolysis without anaemia [PMID:11167850].
- Moderate and severe phenotypes "could not be distinguished based on enzyme activity" in fibroblasts. Classification "may be influenced by variation in follow-up" [PMID:15717202].
- The mutation type "can, to some extent, predict a mild versus a more severe phenotype" [PMID:15717202]. Variants causing frameshifts, premature stops or aberrant splicing were all associated with moderate or severe phenotypes [PMID:15717202].
- One review says forms may "reflect different mutations or epigenetic modifications in the glutathione synthetase gene" [PMID:17397529]. This is a hypothesis, not a demonstrated mechanism.

The cards do not document siblings with the identical genotype and different severity. Early treatment is also a confounder: no severely affected patient had received both vitamins C and E from the neonatal period [PMID:11445798].

### Anticipation and mosaicism

Anticipation is not applicable for an autosomal recessive enzyme deficiency, and no evidence of it was found. No germline mosaicism was reported in the sources reviewed.

### Founder effects, consanguinity and geographic distribution

No founder effect is documented in the cards. The reported populations are:

| Population | Evidence | Source |
|---|---|---|
| Saudi Arabia (per card; the retrieved abstract does not name the country) | 5 patients, including 2 brothers with Fanconi nephropathy carrying c.847C>T (p.Arg283Cys); a 141-bp exon 4 deletion with a G491>A splice-site change in another | [PMID:10450861] |
| Spain | 4 unrelated patients; homozygous 656A>G in patients 2 and 3 | [PMID:11167850] |
| China | Five unrelated families; c.491G>A in patients 3-5. Eight different variants in 10 patients from 9 families are known in China. Novel c.1343_1348delTACTTC in a non-consanguineous family | [PMID:25851806] [PMID:37576147] |
| Tunisia | One 4-month-old male infant | [PMID:25166299] |
| Japan | One male infant | [PMID:37050856] |
| Consanguineous family (country not stated on the card) | Parents consanguineous; elder sibling died at 2 months | [DOI:10.18502/wjpn.v7i1.17327] |

The Chinese series reports c.491G>A in three of five unrelated families [PMID:25851806], and it recurs in the compound-heterozygous patient of the 2023 case [PMID:37576147]. No haplotype analysis supports a founder effect. A Turkish-origin cohort and an Iranian cohort are not identifiable from the cards, because nationality is not stated in the retrieved text of those reports [PMID:28267090] [PMID:26669244]. The disease is described as worldwide, with reports from the Middle East, Europe, East Asia and North Africa. Consanguinity was documented in one family only, and the other families were not described as consanguineous or non-consanguineous.

### Carrier frequency and gnomAD

No carrier-frequency study exists in the sources. Heterozygote enzyme activity is about 55% of normal [PMID:17397529]. gnomAD v4 holds 2836 *GSS* variant records, including 51 frameshift and 32 stop-gained, and 120 loss-of-function records across frameshift, stop, splice, start-loss and stop-loss classes [ENSEMBL:ENSG00000100983]. For selected reported missense variants (exome allele counts) [URL:https://gnomad.broadinstitute.org/api]:

| Variant | Allele count / number |
|---|---|
| p.Arg267Trp (c.799C>T) | 25 / 1461128 |
| p.Arg283Cys (c.847C>T) | 19 / 1461208 (genome 1 / 152220) |
| p.Asp219Gly (c.656A>G) | 20 / 1461796 |
| p.Tyr270Cys (c.809A>G) | 8 / 1460928 |
| p.Arg125Cys (c.373C>T) | 30 / 1461820 (genome 37 / 152086) |
| p.Arg330Cys (c.988C>T) | 1396 / 1461848 (AF 0.00095) |
| p.Pro314Leu (c.941C>T) | 509 / 1461862 with 2 homozygotes (genome 409 / 152314) |

p.Leu188Pro (c.563T>C) was not returned by the query. gnomAD allele frequencies were not independently verified. The most frequent missense record overall is p.Leu443Ser [ENSEMBL:ENSG00000100983].

### Sex ratio and age distribution

No sex-ratio analysis is available. The cards list only isolated reports: 3 boys and 2 girls in the Chinese series [PMID:25851806]. No sex bias can be inferred from five cases. Age at onset is usually neonatal. Orphanet gives "has_age_of_onset: Neonatal" [ORPHA:32]. One Tunisian infant presented at 4 months [PMID:25166299]. Comprehensive age-distribution data of living patients are not available.
## 10. Diagnostics

### Clinical criteria
No formal diagnostic criteria were found in the sources. Classification is by severity: "According to the clinical symptoms, glutathione synthetase deficiency can be classified as mild, moderate or severe" [PMID:17397529]. Mild: compensated haemolytic anaemia; moderate: plus metabolic acidosis; severe: plus neurological defects and susceptibility to bacterial infection [PMID:15990954]. Diagnosis in practice combines clinical presentation with biochemical and molecular confirmation: "Diagnosis is made by clinical presentation and detection of elevated concentrations of 5-oxoproline in urine and low glutathione synthetase activity in erythrocytes or cultured skin fibroblasts" [PMID:25166299] (case report).

### Laboratory tests
| Test | Finding / value in sources | Evidence |
|---|---|---|
| Urine organic acids (GC-MS) | Diagnosis "based on clinical features and increased urinary 5-oxoproline levels determined via gas chromatography mass spectrometry (GCMS) testing" [PMID:34791353]. Reported values: 3815 mmol/mol creatinine in a neonate with homozygous p.R125H [PMID:28267090]; 1,100 (normal 0-10) in a compound heterozygous infant [PMID:37576147] | human case reports |
| Selective screening threshold | 20 patients with 5-oxoproline of at least 150 mmol/mol creatinine identified over 5 years; 3 constant-excretion patients had GSD [PMID:10094443] | human series |
| Blood gas / anion gap | Presentation with "severe metabolic acidosis with high anion gap and hemolytic anemia" [PMID:25166299]; "chronic metabolic acidosis" corrected with bicarbonate in two sisters [PMID:4047346]. No numerical pH, bicarbonate or anion-gap values are on the cards | human case reports |
| Erythrocyte GSH | "markedly reduced glutathione concentration in erythrocytes" [PMID:19728142]; 49.5%, 12.6%, 11.5% and 15% of normal in four Spanish probands [PMID:11167850] | human |
| GSS activity | Erythrocytes or cultured fibroblasts [PMID:25166299]; severely decreased in fibroblast lysates with enzyme protein undetectable by polyclonal antibody in 7 patients lacking exonic mutations [PMID:14635114]. Carriers about 55% of normal [PMID:17397529] | human, in vitro |
| Other enzymes | Erythrocytes "lack both gamma-glutamyl transpeptidase and 5-oxoprolinase", so those must be assayed in leukocytes or fibroblasts [PMID:9679548] | review |
| Haemolysis markers | In a neonate: total bilirubin 101.1 µmol/L, reticulocytes 10.42%, Coombs negative, haemoglobin 77 g/L [PMID:37576147] (from the case text); hyperbilirubinaemia noted in [PMID:34791353]. LDH, haptoglobin, smear: not on cards | human case |

Caveat: GSS deficiency "restricted to erythrocytes results in hemolytic anemia but no 5-oxoprolinuria" [PMID:9679548], and a mild patient's 5-oxoprolinuria had resolved at 15 days [PMID:27581854], so a normal urine does not exclude mild disease. Suggested HPO terms (suggestions): HP:0001878 (hemolytic anemia), HP:0001942 (metabolic acidosis).

### Biomarkers
5-Oxoproline (urine, dried blood spot, amniotic fluid) and erythrocyte glutathione are the biomarkers on the cards. Urinary 5-oxoproline stayed high (400.4) at 2-year follow-up despite treatment in one child [PMID:37576147]; no validated treatment-response marker is established in the sources.

### Imaging and electrophysiology
Retinal: ERGs in two adult sisters "showed low or no recordable rod-isolated b-waves, mixed rod-cone a- and b-waves, and cone responses" with cystic macular oedema on OCT [PMID:19111905]; a 6-year-old boy had "time-delay and subnormal responses", increased parafoveal autofluorescence and photoreceptor/RPE layer alteration on OCT [PMID:25727596]. Cranial ultrasound showed bilateral subependymal cystic cavities in a neonate [PMID:37576147]. EEG: no evidence on the cards.

### Genetic testing approach
- Single-gene *GSS* sequencing confirmed diagnosis after biochemical suspicion [PMID:19728142] [PMID:28267090].
- Because 5-oxoprolinuria also arises from OPLAH deficiency, sequencing of both genes is used: "Genetic analysis is important for the deferential diagnosis" [PMID:25851806].
- RT-PCR/mRNA sequencing found splice mutations in all 7 of 30 index cases negative on exon sequencing [PMID:14635114].
- Exome sequencing identified a novel deletion in a compound heterozygote [PMID:37576147]. Genome sequencing in two fetuses identified c.800G>A and a 2.4 kb intragenic deletion; brain RNA-seq "revealed the out-of-frame deletion of the exon 3 and an almost monoallelic expression of the missense variant (88%)" [PMID:39221916].
- Dedicated NGS panel performance data: not in the sources. CMA, karyotype, FISH, mtDNA and repeat-expansion testing: no evidence found and not applicable to this single-gene recessive disorder (ClinVar does list large 20q11 copy-number records [URL:https://www.ncbi.nlm.nih.gov/clinvar/?term=GSS%5Bgene%5D]).

### Differential diagnosis
| Condition | Distinguishing features (from sources) |
|---|---|
| 5-Oxoprolinase (OPLAH) deficiency | Also 5-oxoprolinuria; "bi-allelic mutations in OPLAH" [PMID:27477828]; usually less severe and reported as benign [PMID:25129617], though one case with epilepsy, atrophy and hypomyelination led authors to conclude it "is not a benign biochemical condition" [PMID:39129838]. Antioxidants helped GSS but not OPLAH patients [PMID:25851806]. Urine 5-oxoproline 177.9 mmol/mol creatinine (reference 25.8-92.2) in an OPLAH case [PMID:39129838] |
| Acquired drug-related pyroglutamic acidosis | Adults, 79% female, on paracetamol, often with malnutrition/infection [PMID:39407841]; no inborn defect; likely underdiagnosed as "measurements of serum and/or urinary 5-oxoproline levels are not readily available" [PMID:17699243] |
| Transient 5-oxoprolinuria | Stevens-Johnson, homocystinuria, prematurity, vigabatrin, paracetamol [PMID:10094443]; 5-oxoprolinuria also constant in GM2 gangliosidosis in one patient (same source) |
| Other organic acidaemias | 9 of 14 transient cases had neonatal urea cycle defect, tyrosinaemia type I, or propionic/methylmalonic decompensation [PMID:10094443] |
| G6PD deficiency / other haemolytic anaemias | Overlapping haemolysis and shared drug-avoidance advice [PMID:17397529]; GSSD "is rarely considered in the differential diagnosis of hemolytic anemia in newborns" [PMID:28267090]. Discriminating assays (5-oxoproline, GSH, GSS activity) as above; G6PD assay details not on cards |

### Screening and prenatal diagnosis
Newborn: "selective MS/MS screening revealed a >10-fold elevation of 5-oxoproline in dried blood" while "expanded newborn screening revealed normal results for all disorders included in the German screening programme" [PMID:19728142]; presumptive diagnosis on day 5. "Presently, GSS deficiency is not included in newborn screening programmes in Europe" (2009), and inclusion "should be considered" (same source). Current status in other NBS programmes: not available. Prenatal: options are "Mutation analysis of chorionic villi (the method of choice if the mutation in the family is known)", amniotic fluid 5-oxoproline, or GSS activity in cultured amniocytes/villi [PMID:17397529]. In one family, amniocentesis at weeks 16-17 using stable-isotope 5-oxoproline and GSS activity identified unaffected pregnancies, confirmed by postnatal urine [PMID:8295398]; amniotic 5-oxoproline was elevated in the affected fetuses [PMID:39221916].
## 11. Outcome/Prognosis

### Survival and mortality
In the largest long-term follow-up (human cohort, n=28), "Sixteen patients were severely affected with neurologic symptoms such as seizures and psychomotor retardation; 7 had died at the time of the study." [PMID:11445798] That is 7 of 28 deaths (25%) in a cohort that was not population-based. Ages and causes of death for those seven are not given in the sources reviewed, and no formal survival curve or case-fatality rate exists in the sources reviewed.
Individual case reports add early deaths, each a single observation (human clinical):
- A Tunisian boy presenting at 4 months with high-anion-gap acidosis and haemolytic anaemia: "He died of severe metabolic acidosis and sepsis at the age of 15 months." [PMID:25166299]
- A four-patient Turkish series: "One patient died at 4 months old, one patient's growth and development are normal, two patients have developed intellectual disability and seizures in the long term follow up period." [PMID:26669244]
- A family in which "The first child born in this family died of the disorder at 6 weeks of age." [PMID:8295398]
- A consanguineous family in which an elder sibling died at 2 months with similar symptoms [DOI:10.18502/wjpn.v7i1.17327]; the sibling was not confirmed as GSSD.

The causes of death named in the cards are therefore severe metabolic acidosis and sepsis (consistent with the recurrent bacterial infections of the severe form [PMID:17397529]).

### Life expectancy
Survival into adulthood is documented, but no life-expectancy estimate is available. A female patient diagnosed shortly after birth was followed for 19 years and "has had normal intellectual development and few complications of her disorder with a treatment regimen that includes polycitra (citric acid, potassium citrate and sodium citrate), vitamin C, vitamin E and selenium." [PMID:26984560] Retinal dystrophy has been described in adults, which also implies survival to adulthood [PMID:17397529]. Prognosis is "difficult to predict, as few patients are known, but seems to vary significantly between different patients." [PMID:17397529]

### Morbidity and disability
- **Neurological (human clinical):** In Ristoff 2001, 16 of 28 had seizures and psychomotor retardation [PMID:11445798]. In a sister pair, "In both girls mental retardation developed progressively without additional clinical neurological symptoms." [PMID:4047346] A Japanese infant had febrile convulsions from 11 months; at 25 months "metabolic acidosis and hemolytic anemia were well controlled, but he had mild neurodevelopmental delay." [PMID:37050856] A child followed to 7 years 6 months had expected development but took anti-epileptic drugs for four seizures [DOI:10.18502/wjpn.v7i1.17327]. Suggested HPO terms: Seizure (HP:0001250), Intellectual disability (HP:0001249).
- **Retinal:** Two sisters with severe disease were investigated for declining visual acuity; progressive retinal dystrophy with hyperpigmentation and maculopathy and attenuated or nearly abolished ERGs [PMID:17206463]. Monozygotic twins had retinal dystrophy with cystoid macular oedema [PMID:29395598]. Suggested HPO terms: Retinal dystrophy (HP:0000556), Cystoid macular oedema (HP:0011505).
- **Infection:** Five patients had recurrent bacterial infections [PMID:11445798].
- **Cardiac:** A neonate with intrauterine presentation and periventricular cystic lesions developed dilated cardiomyopathy; the authors write that it "may represent a new complication of disease" [PMID:41204648]. This is a single case and unreplicated (HP:0001644, suggestion).
- **Haematological:** Chronic haemolytic anaemia; one infant needed "blood transfusion twice during the acute phase" [PMID:37050856].

### Quality-of-life measures
No validated quality-of-life, functional-independence or disability-scale data were found in the sources reviewed. Only psychometric and ophthalmological descriptions in case reports exist [PMID:4047346].

### Complications and recovery potential
Neurological outcomes can be normal with early treatment: a newborn with sepsis-like features, haemolysis and acidosis was "managed with soda bicarbonate and antioxidants and is under follow-up with normal neurological status till writing of this report." [PMID:40697680] Cystoid macular oedema responded only transiently to acetazolamide with or without dorzolamide: "result can be temporary sustained after treatment discontinuation." [PMID:29395598] Authors' interpretation, not demonstrated: antioxidants seemed to prevent progression of CNS damage, and the authors speculated that they might also prevent retinal dystrophy [PMID:17206463].

### Prognostic factors
- **Early diagnosis and treatment:** "A long-term follow up study of 28 patients with glutathione synthetase deficiency has showed that the factors most predictive of survival and long-term outcome are early diagnosis, correction of acidosis and early supplementation with vitamin C and vitamin E" [PMID:17397529]. In the cohort, "None of the severely affected patients had been treated with both vitamins C and E from the neonatal period." [PMID:11445798] This is observational and confounded by diagnostic era and phenotype. Another source agrees: "The most important determinants for outcome and survival in patients with GSS deficiency are early diagnosis and early initiation of treatment." [PMID:19728142]
- **Genotype:** "The type of mutation involved can, to some extent, predict a mild versus a more severe phenotype." [PMID:15717202] Frameshift, premature-stop and aberrant-splicing mutations were all associated with moderate or severe phenotypes [PMID:15717202]. Mild patients carry mutations affecting enzyme stability, whereas moderate and severe patients have mutations that compromise catalytic properties [PMID:15990954]. Most mutations are leaky, so many patients keep residual activity [PMID:17397529].
- **Residual activity (contrary evidence):** "The moderate and severe clinical phenotypes could not be distinguished based on enzyme activity, GSH or gamma-glutamylcysteine levels in cultured fibroblasts." [PMID:15717202] Ristoff 2001 likewise found "No significant difference was found in GS activity between patients with or without neurologic symptoms" [PMID:11445798]. Classification may also depend on follow-up variation [PMID:15717202].
- **Electrolyte imbalance and prematurity:** the cards give no data on either as prognostic factors. Severity of acidosis and its correction are discussed above.
- **Triggers:** acetaminophen exposure unmasked a mild isolated-haemolysis form, and 5-oxoprolinuria had resolved at 15 days [PMID:27581854], so trigger avoidance is considered prognostically relevant.

### Prognostic biomarkers
No validated prognostic biomarker exists in the sources reviewed. Enzyme activity and cell glutathione did not separate severity classes [PMID:15717202] [PMID:11445798]. Mutation class is the only predictor identified.
## 12. Treatment

No curative therapy exists: "Today, no cure can be offered these patients; they are given vitamins C and E to boost their antioxidant levels, and bicarbonate to correct metabolic acidosis." [PMID:15990954] Evidence is limited to case reports, small series and one retrospective cohort; no randomised trials were found in the sources reviewed. NCIT IDs are not asserted below and are marked "to be mapped"; CHEBI IDs are suggestions.

### Pharmacotherapy
| Intervention (suggested term) | Mechanism | Dose | Evidence | Outcome |
|---|---|---|---|---|
| Sodium bicarbonate / citrate (Polycitra) (NCIT: Sodium Bicarbonate, to be mapped; CHEBI:32139) | Corrects chronic metabolic acidosis | not given | Case series n=4 [PMID:26669244]; sisters n=2 [PMID:4047346]; case report [PMID:26984560] | 3 of 4 benefited [PMID:26669244]; acidosis corrected in both sisters [PMID:4047346] |
| Vitamin C (NCIT: Ascorbic Acid, to be mapped; CHEBI:29073) | Antioxidant; raises glutathione | 100 mg/kg/day [PMID:17397529]; 0.7 mmol/kg/day in one trial [PMID:8301428] | Cohort n=28 [PMID:11445798]; single case [PMID:8301428] | Associated with better outcome; raised GSH, then haematocrit |
| Vitamin E (NCIT: Alpha-Tocopherol, to be mapped; CHEBI:22470) | Protects membranes and granulocytes | 10 mg/kg/day [PMID:17397529]; 400 IU/day in infant [PMID:481537] | Single infant [PMID:481537]; sisters n=2 [PMID:4047346] | Granulocyte function normalised in infant; no effect in sisters |
| N-acetylcysteine (NCIT: Acetylcysteine, to be mapped; CHEBI:28939) | Cysteine donor | 5 mg/kg x3/day [PMID:2502672]; 6 mmol/kg/day [PMID:8301428] | n=2 [PMID:2502672]; single case [PMID:8301428] | Conflicting (see below) |
| Oral glutathione; Thiola (mercaptopropionylglycine) | GSH or thiol supplementation | not given | Sisters n=2 [PMID:4047346] | No benefit |
| Selenium | Antioxidant cofactor | not given | One patient [PMID:26984560] | Part of a regimen with good outcome |
| Acetazolamide +/- dorzolamide | Reduces macular oedema | not given | Twins n=2 [PMID:29395598] | Transient CME reduction |

### Sodium bicarbonate and citrate
Acidosis is corrected with bicarbonate [PMID:17397529]. In four patients, "Three patients benefited from sodium hydrogen carbonate treatment." [PMID:26669244] In the sisters, "The girls had chronic metabolic acidosis, which was corrected by substitution with bicarbonate." [PMID:4047346] The 19-year-follow-up patient took Polycitra (citric acid, potassium citrate, sodium citrate) [PMID:26984560]. Correction of acidosis is itself named as a predictor of outcome [PMID:17397529].

### Vitamin C and vitamin E
"The recommended dose of vitamin C is 100 mg/kg/day and of vitamin E 10 mg/kg/day." [PMID:17397529] In the 28-patient cohort, "Our results indicate that early supplementation with vitamins C and E may improve the long-term clinical outcome." [PMID:11445798] In the single case on ascorbate, glutathione rose 4-fold in lymphocytes and 8-fold in plasma, but after treatment stopped "lymphocyte and plasma glutathione levels decreased rapidly to pretreatment levels" [PMID:8301428]; after 1 year of ascorbate, "the hematocrit increased from 25.4% to 32.6%, and the reticulocyte count decreased from 11% to 4%." [PMID:8301428] In an infant, leukocytes released 60 per cent more hydrogen peroxide than normal and could not kill bacteria effectively; they were "placed on 400 IU of alpha-tocopherol daily for three months" [PMID:481537] and function normalised. Contrary evidence: in two sisters vitamin E had no effect on 5-oxoproline excretion, acid-base balance, electroretinograms or clinical condition, though it was continued [PMID:4047346]. Ristoff 2007 reported that vitamins E and C seemed to prevent progression of CNS damage [PMID:17206463].

### N-acetylcysteine (conflicting evidence)
In two patients, oral NAC "had no effect on acid-base balance, erythrocyte glutathione levels or 5-oxoproline concentrations in plasma and urine." [PMID:2502672] It raised leukocyte glutathione by 20-30%, caused no side effects, and the authors thought it may be of value [PMID:2502672]. High-dose NAC in a 45-month-old raised plasma glutathione 6-fold and lymphocyte glutathione 3.5-fold without obvious side effects, with rapid return to baseline after stopping [PMID:8301428]. Against this, a review states "treatment with N-acetylcysteine should not be recommended for patients with glutathione synthetase deficiency as this may increase the intracellular cysteine levels even more." [PMID:17397529] For acquired (drug-related) pyroglutamic acidosis, fatality was lower with acetylcysteine (11% vs 24%) in a systematic review of 131 cases [PMID:39407841], but another review judged the evidence anecdotal: "the clinical evidence base is anecdotal." [PMID:38431210] These acquired cases are not GSSD and should not be transferred to it.

### Oral glutathione and Thiola
In the sister pair, "None of these compounds had an effect on the urinary excretion of 5-oxoproline, acid-base balance, pathological electroretinograms or the clinical condition." [PMID:4047346] Thiola initially raised erythrocyte glutathione, "but after several months of treatment the concentration of glutathione declined to pretreatment levels." [PMID:4047346]

### Selenium
Only one patient is documented on selenium, within a combined regimen with Polycitra, vitamins C and E; her outcome was good [PMID:26984560]. No independent effect of selenium can be shown.

### Acute crisis management and transfusion
Neonatal crises are managed with bicarbonate, vitamins C and E: "Early diagnosis and initiation of supportvive treatment with sodium bicarbonate, vitamin C, and vitamin E are esential for survival in severe GSSD." [PMID:41204648] A Japanese neonate "required blood transfusion twice during the acute phase for hemolytic anemia." [PMID:37050856] No protocol-level data (transfusion thresholds, fluid or dialysis regimens) were found.

### Drugs to avoid and triggers
"Patients with glutathione synthetase deficiency should avoid drugs known to precipitate hemolytic crises in patients with glucose-6-phosphate dehydrogenase deficiency." [PMID:17397529] Acetaminophen exposure preceded presentation in an infant whose "acetaminophen exposure allowed the diagnosis of a mild form of glutathione synthetase deficiency, characterized by isolated HA." [PMID:27581854] In that report treatment included "elimination of trigger factors" [PMID:27581854]. In acquired pyroglutamic acidosis, "The vast majority of pyroglutamic acidosis cases occur in patients on regular, therapeutic doses of paracetamol." [PMID:38431210] Flucloxacillin is co-prescribed in about a third [PMID:38431210]; vigabatrin was used in 2.3% [PMID:39407841].

### Pharmacogenomics
No pharmacogenomic data specific to GSSD were found in the sources reviewed.

### Gene, cell, RNA and targeted therapy
None reported in the sources reviewed.

### Surgery
Not applicable to the core disease. No surgical therapy appears in the cards.

### Supportive care and rehabilitation
Antioxidant therapy is lifelong: "Lifelong treatment with antioxidants has been recommended in an attempt to prevent morbidity and mortality associated with the disorder." [PMID:26984560] Cardiac monitoring is suggested after a case of dilated cardiomyopathy [PMID:41204648]. Retinal dystrophy with neurological signs warrants investigation for a glutathione metabolism defect [PMID:17206463]; CME was treated with acetazolamide with or without topical dorzolamide, giving temporary reduction in both twins [PMID:29395598]. Genetic analysis separates GSS deficiency from 5-oxoprolinase deficiency, and "Antioxidant treatments were proved effective for the three patients with GSS deficiency but not for the two patients with 5-oxoprolinase deficiency." [PMID:25851806] No data on physiotherapy, educational or rehabilitation programmes were found.

### Experimental treatments and clinical trials
None found in the sources reviewed. The NAC study (n=2) was a short therapeutic trial [PMID:2502672].

### Treatment response and side effects
Response is variable. "The clinical picture varies from patient to patient, so it is difficult to predict the prognosis and the effectiveness of treatment protocols." [PMID:26669244] Short high-dose ascorbate or NAC courses showed no obvious deleterious effects [PMID:8301428]; no side effects were noted with oral NAC [PMID:2502672]. Long-term safety data are not given in the cards.

### Treatment strategy and personalised approaches
A strategy assembled from the sources: (1) early diagnosis (newborn MS/MS screening for 5-oxoproline is possible but not routine [PMID:19728142]); (2) correct acidosis with bicarbonate or citrate; (3) start vitamin C and E from the neonatal period; (4) avoid G6PD-type oxidant drugs and acetaminophen; (5) lifelong follow-up for neurological, retinal and (possibly) cardiac complications. NAC is contested. No validated severity-guided algorithm exists. The mild, moderate and severe classification [PMID:17397529] and the mutation-type predictor [PMID:15717202] are the only bases for tailoring intensity; the mild form shows isolated haemolytic anaemia [PMID:17397529], where trigger avoidance may be the main measure.
## 13. Prevention

### Primary prevention
GSSD is autosomal recessive [URL:https://medlineplus.gov/genetics/condition/glutathione-synthetase-deficiency/], so primary prevention rests on genetic counselling and carrier testing in affected families. Heterozygotes have "an enzyme activity of about 55% of the normal mean and normal levels of glutathione" [PMID:17397529]; erythrocyte glutathione synthetase determinations may identify heterozygotes [PMID:4152248] (enzyme assay, 1974), whereas mutation analysis is more specific once family variants are known (siblings can be shown to be carriers, e.g. a brother carrying only c.491G>A [PMID:37576147]). No vaccine or other population-level primary preventive measure exists in the sources; no population carrier-screening programme or carrier frequency was found. Immunisation: not applicable beyond routine schedules; the cards say nothing on vaccines.

### Secondary prevention: newborn screening and early detection
Outcome depends on timing: "The most important determinants for outcome and survival in patients with GSS deficiency are early diagnosis and early initiation of treatment" [PMID:19728142]. That report detected 5-oxoproline by selective MS/MS in dried blood while the standard expanded panel was normal, and recommended that "routine inclusion of this disorder in newborn screening panels should be considered" (same source). GSSD was not in European programmes at the time; no later data on screening status were found. Clinical awareness is also a form of early detection: authors recommend considering GSSD in neonates with metabolic acidosis and haemolytic anaemia [DOI:10.18502/wjpn.v7i1.17327], and in recurrent isolated neonatal haemolytic anaemia [PMID:27581854].

### Prenatal and preimplantation genetic screening
Prenatal diagnosis options (chorionic villus mutation analysis, amniotic 5-oxoproline, GSS activity in cultured cells) are listed in [PMID:17397529]. In a family whose first child died at 6 weeks, amniocentesis in later pregnancies correctly identified unaffected fetuses: the third child "apparently had two normal alleles for the enzyme" [PMID:8295398] (human, one family, enzyme/metabolite-based). Fetuses with severe malformations showed elevated amniotic 5-oxoproline and compound heterozygous GSS variants [PMID:39221916]. Preimplantation genetic testing: no evidence found in the sources reviewed.

### Tertiary prevention
Treatment aims to prevent complications. Bicarbonate corrects acidosis; vitamin C (100 mg/kg/day) and vitamin E (10 mg/kg/day) are recommended [PMID:17397529]. A 19-year-old patient with neonatal diagnosis had "normal intellectual development and few complications" on polycitra, vitamin C, vitamin E and selenium [PMID:26984560] (single case). Antioxidants "seems to prevent the progression of" CNS damage in two sisters, but preventing retinal dystrophy is only speculated [PMID:17206463]. Contrary evidence: in an earlier trial, oral glutathione, mercaptopropionylglycine and vitamin E alone had no effect on 5-oxoproline excretion, acid-base balance, ERGs or clinical condition [PMID:4047346]. N-acetylcysteine "should not be recommended" because intracellular cysteine may rise [PMID:17397529]. Trigger avoidance: patients should avoid drugs precipitating haemolysis in G6PD deficiency [PMID:17397529]; paracetamol is a documented unmasking trigger [PMID:27581854], and "elimination of trigger factors" is recommended [PMID:27581854]. Prompt treatment of infection is logical given recurrent bacterial infections [PMID:17397529], but no trial evidence is on the cards.

### Risk stratification, counselling and public health
Genotype gives limited stratification: "All mutations causing frameshifts, premature stop codons or aberrant splicing were associated with moderate or severe clinical phenotypes" [PMID:15717202], yet "The prognosis is difficult to predict" [PMID:17397529]. Counselling for an affected-child family should note that severity varies within the disease spectrum and that about 25% of reported patients die neonatally [PMID:37576147]. A numerical Mendelian recurrence risk is not stated in the sources; an affected older sibling who died at 2 months preceded an affected child in a consanguineous family [DOI:10.18502/wjpn.v7i1.17327]. Public-health data (prevalence-based policy, cost-effectiveness): none found; prevalence is "less than 1 in 100,000 individuals worldwide" [PMID:34791353]. Pharmacological prophylaxis other than antioxidants: no evidence.
## 14. Other Species / Natural Disease

### Taxonomy and orthologs
The Alliance of Genome Resources lists nine stringent orthologs of human GSS across zebrafish, C. elegans, rat, Xenopus, Drosophila, mouse and S. cerevisiae [HGNC:4624]. The card does not name the Xenopus gene. Orthology confidence is recorded as high for these best-score pairs [HGNC:4624]. Suggested NCBI Taxon IDs (from the brief, not from the cards): Mus musculus 10090, Rattus norvegicus 10116, Danio rerio 7955, Drosophila melanogaster 7227, C. elegans 6239, S. cerevisiae 4932, S. pombe 4896, Arabidopsis thaliana 3702.

| Species | Gene | Identifier | Source |
|---|---|---|---|
| Human | GSS | HGNC:4624; NCBI Gene 2937; UniProt P48637 | [HGNC:4624] |
| Mouse | Gss | MGI:95852; NCBI Gene 14854; chr2 (Chr2:155405101-155434730 bp, - strand) | [MGI:95852] |
| Rat | Gss | RGD:2752 | [HGNC:4624] |
| Zebrafish | gss | ZFIN:ZDB-GENE-041010-208 | [URL:https://zfin.org/ZDB-GENE-041010-208] |
| Drosophila | Gss1, Gss2 | FBgn0030882, FBgn0052495 | [URL:https://flybase.org/reports/FBgn0030882] |
| C. elegans | gss-1 | WBGene00010941 | [HGNC:4624] |
| S. cerevisiae | GSH2 (YOL049W) | SGD:S000005409; UniProt Q08220 | [SGD:S000005409] |
| S. pombe | gsh2+ | no database identifier on the cards | [PMID:9017391] |
| A. thaliana | GSH2 | no database identifier on the cards | [PMID:18088327] |

The yeast, fission yeast and plant genes come from primary papers and database cards. The Alliance card does not list S. pombe or Arabidopsis. Zebrafish gss is only "Predicted to enable anion binding activity; glutathione synthase activity; and magnesium ion binding activity." (computational annotation) [URL:https://zfin.org/ZDB-GENE-041010-208]. FlyBase says Gss1 "encodes an enzyme that catalyses the production of the cellular antioxidant glutathione by the condensation of gamma-glutamylcysteine and glycine." [URL:https://flybase.org/reports/FBgn0030882].

### Breeds
Not applicable. No breeds or strains with natural GSS deficiency were found in the sources reviewed.

### Naturally occurring disease
The cards contain no OMIA entry and no report of spontaneous GSS deficiency in any non-human animal, so none is asserted. The only animal disease annotations found are experimental. Mouse Gss has a single Alliance-curated phenotype, "embryonic lethality, complete penetrance", which traces to a knockout study [MGI:95852]. ZFIN notes only that the human ortholog is implicated in GSS deficiency [URL:https://zfin.org/ZDB-GENE-041010-208].

### Comparative biology and evolutionary conservation
Human GS belongs to the ATP-grasp superfamily, "although it displays no detectable sequence identity with other family members including its bacterial counterpart, Escherichia coli GS." [PMID:10369661] A rare gene permutation "has resulted in a circular shift of the conserved secondary structure elements in hGS with respect to the other known ATP-grasp proteins." [PMID:10369661] (human crystal structure at 2.1 Å).

A computational analysis found that "Glutathione synthetase sequences fall into two distinct groups: bacterial and eukaryotic." [PMID:12049666] Both groups "have a common structural fold, but the sequences are so divergent that it is uncertain whether these proteins are homologous or arose by convergent evolution." [PMID:12049666] The authors conclude that "the two genes in the pathway were acquired independently." [PMID:12049666] The card gives no detail on specific transfer events.

Eukaryotic proteins differ in length. Arabidopsis GS has "200 extra amino acids at the N-terminus" relative to the S. pombe protein [PMID:9291132]. The S. cerevisiae Gsh2 protein shares 37-39% identity with other eukaryotic GSH synthetases [PMID:9307967]. S. pombe GSH2 is a 56-kDa homodimer that can be cleaved into a heterotetramer. A structural model of it was built from the human enzyme coordinates [PMID:12734194].

Plants differ in compartmentation. Arabidopsis GSH2 is "located in both plastids and cytosol" [PMID:18088327], so the plant pathway is not directly equivalent to the human cytosolic one.

### Transmission and zoonosis
Not applicable. GSS deficiency is an inherited metabolic disorder, and the cards describe no infectious or zoonotic component.
## 15. Model Organisms

### Overview
The cards support one germline mouse knockout, one conditional mouse model, several microbial and plant gsh2 mutants, human-derived in vitro systems and an induced chemical exposure model. No zebrafish, fly or worm disease model is supported. The Gss knockout phenotype differs from the human disorder. Human disease is viable, though it ranges "from mild hemolytic anemia and metabolic acidosis to severe neurologic disorders or even death in infancy" [PMID:21802407]. Complete loss of Gss in the mouse is lethal in the embryo.

### Mouse
**Constitutive knockout (Gss-/-).** "Homozygous mice died before embryonic day (E) 7.5, but heterozygous mice survived with no distinct phenotype." [PMID:21802407] Heterozygotes had 50% less GS protein and enzyme activity, while "GSH levels remained intact" [PMID:21802407]. gamma-GC was undetectable in every tissue examined: "γ-GC could not be detected in any investigated tissue." [PMID:21802407] The authors conclude that "GSH synthesis via GS is an indispensable pathway for survival." [PMID:21802407] MGI records this as the only Gss phenotype annotation, "embryonic lethality, complete penetrance", supported by PMID:21802407 [MGI:95852].

**Germ-cell conditional knockout (Stra8-Cre; S8/Gss-/-).** Postnatal germ-cell deletion gave an age-dependent phenotype. "The 2-month-old S8/Gss-/- male mice exhibited normal fertility, due to a compensatory increase in GPX4, which prevented the accumulation of ROS." [PMID:38114454] In 8-month-old mice, GPX4 declined and ALOX15 rose, resulting in ROS accumulation, lipid peroxidation and testicular ferroptosis [PMID:38114454]. Ferroptosis spared spermatogonia but "caused meiosis disruption and acrosome heterotopia." [PMID:38114454] Intraperitoneal GSH or Fer-1 rescued the injuries [PMID:38114454]. Fertility has not been established as a feature of the human disease on these cards.

### Yeast and plants
In S. cerevisiae, a gsh2 deletion "was dependent on exogenous GSH for wild-type growth rates" and "lacked GSH and accumulated the dipeptide gamma-Glu-Cys intermediate" [PMID:9307967]. It was unaffected in mitochondrial function and in oxidant resistance. gamma-Glu-Cys protected cells at least as well as GSH, but "could not fully substitute for the essential function of GSH in the cell" [PMID:9307967]. SGD lists 60 phenotype annotations for GSH2, all null-type alleles, including "viable", decreased chemical resistance (17 entries) and increased chemical accumulation, with none labelled inviable [SGD:S000005409].

In S. pombe, "Disruption of the second enzyme in glutathione biosynthesis, glutathione synthetase gsh2+, also led to glutathione auxotrophy, but only a partial defect in pigment formation." [PMID:9017391] Arabidopsis cDNA complemented the S. pombe gsh2 mutation, but N-terminal deletions did not restore cadmium resistance [PMID:9291132].

Arabidopsis gsh2 mutants are more severe than yeast mutants. "In Arabidopsis, gsh2 insertion mutants have a seedling lethal phenotype in contrast to the embryo lethal phenotype of gsh1 null mutants." [PMID:18088327] gamma-EC reaches 5000-fold wild-type levels [PMID:18088327]. Cytosol-targeted GSH2 gave phenotypically wild-type plants [PMID:18088327]. Four recessive alleles lost the polygonal ER network, and "γ-EC accumulation rather than GSH deficiency was responsible for the perturbation of ER morphology." [PMID:22507191] The weakest allele could be propagated [PMID:22507191]. gsh2 embryos from partially GSH-deficient mothers aborted early, so survival depends on maternal GSH [PMID:21668611].

### Patient-derived and recombinant in vitro systems
Cultured fibroblasts from 11 patients and five controls showed "no significant difference in background levels of DNA damage" by comet assay with FPG and were equally sensitive to gamma-irradiation, so "factors other than GSH protect DNA from oxidative damage." [PMID:16036337] This finding contradicts the expectation of oxidative DNA damage. Seven missense mutants (L188P, D219A, D219G, Y270C, Y270H, R283C, P314L) were expressed in E. coli. P314L was neutral, and the other six reduced Vmax "to 2-27% of wild-type activity" [PMID:15056072]. The human crystal structure (2.1 Å) was used to map deficiency mutations [PMID:10369661].

### Induced chemical model
Rat brain (cortex and cerebellum, 14-day-old, 0.5-3.0 mM, in vitro) exposed to 5-oxoproline showed reduced antioxidant potential, higher carbonyl content and DCF fluorescence, and lower sulfhydryl content [PMID:17238006]. Contrary findings: "chemiluminescence and thiobarbituric acid-reactive substances were not affected by 5-oxoproline." [PMID:17238006] Catalase, SOD and glutathione peroxidase activities were unchanged [PMID:17238006].

### Model summary
| Model | Genetic type | Phenotype | Recapitulates human disease? | Limitations | Citation |
|---|---|---|---|---|---|
| Mouse Gss-/- | Germline null | Death before E7.5; hets normal | No; lethal vs viable human disease | No postnatal data | [PMID:21802407] |
| Mouse Stra8-Cre Gss | Germ-cell conditional | Age-dependent testicular ferroptosis | Partial (oxidative stress); fertility not a described human feature | Male germline only | [PMID:38114454] |
| S. cerevisiae gsh2 | Null | GSH auxotrophy, gamma-Glu-Cys accumulation | Biochemical only | Dipeptide compensates | [PMID:9307967] |
| S. pombe gsh2 | Disruption | GSH auxotrophy | Biochemical only | Unicellular | [PMID:9017391] |
| Arabidopsis gsh2 | Insertion alleles | Seedling lethal; ER defects | Biochemical only | Plastid/cytosol dual GSH2 | [PMID:18088327] |
| Patient fibroblasts | Human cells | No excess DNA damage | Limited | Cultured cells | [PMID:16036337] |
| Recombinant GS | Missense proteins | Vmax 2-27% | Enzymatic | No cellular context | [PMID:15056072] |
| Rat 5-oxoproline | Chemical, in vitro | Protein oxidation | Pathway of 5-oxoproline toxicity | Not genetic | [PMID:17238006] |

### Database-only organisms
Zebrafish gss is expressed in "head; head kidney; lens; pronephric duct; and solid lens vesicle." [URL:https://zfin.org/ZDB-GENE-041010-208] Drosophila Gss1 is annotated as glutathione synthase [URL:https://flybase.org/reports/FBgn0030882] No mutant phenotype or disease model for zebrafish, Drosophila or C. elegans was found in the sources reviewed.

### Research applications and resources
Conditional Cre approaches and yeast or plant systems are the practical tools beyond the lethal knockout; plant work separates gamma-EC toxicity from GSH deficiency. Resources: MGI (MGI:95852), Alliance, SGD (S000005409), ZFIN and FlyBase.

## Open Questions

The writers reported these gaps, together with sub-questions that the retrieval could not fully answer:

- **Identifiers.** OMIM entries 266130, 231900 and 601002 could not be fetched directly because omim.org blocks automated access. MedGen attaches 601002 to a phenotype concept, which needs checking at source. ICD-10 D55.1 and ICD-11 3A10.0Y come from Orphanet cross-references and were not verified in WHO tools.
- **Epidemiology.** Prevalence estimates disagree: Orphanet gives <1/1,000,000 [ORPHA:32], whereas a 2022 case report states <1 in 100,000 [PMID:34791353]; the Orphanet class, based on about 70 reported cases, is the better-sourced figure. No incidence data, population carrier-frequency studies, sex ratio, age distribution, consanguinity rates or documented founder variants were found. The gnomAD allele counts quoted for selected missense variants were not curated against ClinVar classifications. Some of them, such as p.Arg330Cys and p.Pro314Leu, are common enough that their pathogenicity, or their status as hypomorphic or neutral alleles, needs re-evaluation.
- **Genotype–phenotype.** Per-variant kinetic values and full per-patient genotype tables from the 41-patient cohort (Njålsson 2005) were available only as abstracts. Two conflicts are unresolved: whether c.491G>A (p.Arg164Gln) skips exon 4 or exon 5, and how p.Arg267Gln is classified (ClinVar VUS against a "previously reported pathogenic" call [PMID:39221916]). No modifier genes or epigenetic data have been described.
- **Phenotype frequencies.** There are no per-phenotype frequencies for the moderate and severe forms beyond the Ristoff 2001 abstract counts, and no HPO frequencies for OMIM:266130. No systematic review or pooled analysis of published patients was found. Formal quality-of-life measurements (EQ-5D, SF-36, PROMIS) are absent.
- **Mechanism.** Direct human evidence for neuronal, retinal and erythrocyte oxidative injury is limited. CNS damage is inferred from rat in vitro 5-oxoproline studies, and ferroptosis has been shown only in mouse germ cells. No transcriptomic, proteomic or metabolomic profiling of patients was found, except fetal brain RNA-seq used for variant interpretation.
- **Treatment.** No controlled or registered clinical trials, NCT identifiers, gene/cell/RNA therapies or pharmacogenomic data were found. The role of N-acetylcysteine is contested. Dosing standards for bicarbonate/citrate and selenium are not established in the sources.
- **Screening and prevention.** Current newborn-screening inclusion beyond the 2009 European status is unknown. No reports of preimplantation genetic diagnosis were found.
- **Models.** No phenotype data exist for zebrafish, Drosophila or C. elegans GSS orthologs, and no iPSC or organoid models were found. No viable whole-body mammalian model reproduces the human 5-oxoprolinuria phenotype. No OMIA entry or naturally occurring animal disease was found.

## References

- HGNC:4624 HGNC (HUGO Gene Nomenclature Committee) 2026. HGNC gene record for GSS (glutathione synthetase). URL: https://rest.genenames.org/fetch/symbol/GSS. evidence: citations/hgnc-gss-gene-record.md
- PMID:41500709 Suresh Kumar Bindu et al. 2026. Glutathione synthetase deficiency: 10 years later. URL: https://pubmed.ncbi.nlm.nih.gov/41500709/. evidence: citations/bindu-2026-glutathione-synthetase-10-years.md
- PMID:17397529 Ristoff et al. 2007. Inborn errors in the metabolism of glutathione. URL: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1852094/fullTextXML. evidence: citations/ristoff-2007-inborn-errors-metabolism.md
- PMID:15990954 Njålsson et al. 2005. Glutathione synthetase deficiency. URL: https://pubmed.ncbi.nlm.nih.gov/15990954/. evidence: citations/njalsson-2005-glutathione-synthetase-deficiency.md
- MONDO:0017909 MONDO Disease Ontology (EBI OLS4 record) nd. MONDO ontology record: inherited glutathione synthetase deficiency (MONDO:0017909). URL: https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0017909. evidence: citations/mondo-nd-0017909-glutathione-synthetase.md
- ORDO:289846 Orphanet (ORDO via EBI OLS4) n.d. (ORDO release 4.9). Orphanet ORDO term Orphanet_289846: Glutathione synthetase deficiency with 5-oxoprolinuria. URL: https://www.ebi.ac.uk/ols4/api/ontologies/ordo/terms?iri=http%3A%2F%2Fwww.orpha.net%2FORDO%2FOrphanet_289846. evidence: citations/orphanet-ordo-289846-gssd-with-5-oxoprolinuria.md
- ORDO:289849 Orphanet (ORDO via EBI OLS4) n.d. (ORDO release 4.9). Orphanet ORDO term Orphanet_289849: Glutathione synthetase deficiency without 5-oxoprolinuria. URL: https://www.ebi.ac.uk/ols4/api/ontologies/ordo/terms?iri=http%3A%2F%2Fwww.orpha.net%2FORDO%2FOrphanet_289849. evidence: citations/orphanet-ordo-289849-gssd-without-5-oxoprolinuria.md
- MONDO:0009284 MONDO Disease Ontology (EBI OLS4 record) nd. MONDO ontology record: glutathione synthetase deficiency without 5-oxoprolinuria (MONDO:0009284). URL: https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0009284. evidence: citations/mondo-nd-0009284-glutathione-synthetase-erythrocyte.md
- CUI:C5979912 NCBI MedGen n.d. NCBI MedGen concepts for glutathione synthetase deficiency and related gamma-glutamyl cycle disorders (esummary). URL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=medgen&id=1876682,1846535,543783,541346,347272,343541,97988&retmode=json. evidence: citations/medgen-gssd-concepts-esummary.md
- PMID:9679548 Ristoff E, Larsson A 1998. Patients with genetic defects in the gamma-glutamyl cycle. URL: https://pubmed.ncbi.nlm.nih.gov/9679548/. evidence: citations/ristoff-1998-patients-genetic-defects.md
- PMID:11167850 Corrons JL, Alvarez R, Pujades A, et al. 2001. Hereditary non-spherocytic haemolytic anaemia due to red blood cell glutathione synthetase deficiency in four unrelated patients from Spain: clinical and molecular studies. URL: https://pubmed.ncbi.nlm.nih.gov/11167850/. evidence: citations/corrons-2001-hereditary-non-spherocytic.md
- ORPHA:32 Orphanet (ORDO via EBI OLS4) n.d. (ORDO release 4.9). Orphanet ORDO term Orphanet_32: Glutathione synthetase deficiency. URL: https://www.ebi.ac.uk/ols4/api/ontologies/ordo/terms?iri=http%3A%2F%2Fwww.orpha.net%2FORDO%2FOrphanet_32. evidence: citations/orphanet-ordo-32-gssd-record.md
- MeSH:C536835 NLM MeSH n.d. Glutathione Synthetase Deficiency of Erythrocytes, Hemolytic Anemia due to (MeSH supplementary concept C536835). URL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=mesh&id=67536835&retmode=json. evidence: citations/mesh-c536835-glutathione-synthetase-deficiency.md
- URL:https://medlineplus.gov/genetics/condition/glutathione-synthetase-deficiency/ MedlinePlus Genetics (NLM) undated. Glutathione synthetase deficiency. URL: https://medlineplus.gov/genetics/condition/glutathione-synthetase-deficiency/. evidence: citations/medlineplus-undated-glutathione-synthetase-deficiency.md
- PMID:4152248 Wellner et al. 1974. Glutathione synthetase deficiency, an inborn error of metabolism involving the gamma-glutamyl cycle in patients with 5-oxoprolinuria (pyroglutamic aciduria). URL: https://pubmed.ncbi.nlm.nih.gov/4152248/. evidence: citations/wellner-1974-glutathione-synthetase-deficiency.md
- PMID:26984560 Atwal et al. 2016. Nineteen-year follow-up of a patient with severe glutathione synthetase deficiency. URL: https://pubmed.ncbi.nlm.nih.gov/26984560/. evidence: citations/atwal-2016-nineteen-year-follow-up.md
- PMID:15717202 Njalsson et al. 2005. Genotype, enzyme activity, glutathione level, and clinical phenotype in patients with glutathione synthetase deficiency. URL: https://pubmed.ncbi.nlm.nih.gov/15717202/. evidence: citations/njalsson-2005-genotype-enzyme-phenotype.md
- PMID:37576147 Wu et al. 2023. Case report: A Chinese patient with glutathione synthetase deficiency and a novel glutathione synthase mutation. URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC10413980/. evidence: citations/wu-2023-chinese-patient-gssd-novel.md
- URL:https://www.ncbi.nlm.nih.gov/clinvar/?term=GSS%5Bgene%5D NCBI ClinVar (retrieved via E-utilities) 2026. ClinVar esummary raw JSON for the 84 GSS pathogenic/likely pathogenic records. URL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=(84 UIDs from esearch GSS[gene] AND (pathogenic OR likely pathogenic))&retmode=json. evidence: citations/clinvar-gss-esummary-raw.md
- PMID:28267090 Soylu Ustkoyuncu et al. 2018. A Rare Cause of Neonatal Hemolytic Anemia: Glutathione Synthetase Deficiency. URL: https://pubmed.ncbi.nlm.nih.gov/28267090/. evidence: citations/soylu-ustkoyuncu-2018-rare-cause-neonatal.md
- PMID:27581854 Signolet et al. 2016. Recurrent Isolated Neonatal Hemolytic Anemia: Think About Glutathione Synthetase Deficiency. URL: https://pubmed.ncbi.nlm.nih.gov/27581854/. evidence: citations/signolet-2016-recurrent-isolated-neonatal.md
- PMID:25851806 Li et al. 2015. Five Chinese patients with 5-oxoprolinuria due to glutathione synthetase and 5-oxoprolinase deficiencies. URL: https://pubmed.ncbi.nlm.nih.gov/25851806/. evidence: citations/li-2015-five-chinese-patients.md
- PMID:14635114 Njålsson et al. 2003. Diagnostics in patients with glutathione synthetase deficiency but without mutations in the exons of the GSS gene. URL: https://pubmed.ncbi.nlm.nih.gov/14635114/. evidence: citations/njalsson-2003-diagnostics-patients-without.md
- PMID:39221916 Jury et al. 2024. Multiple congenital anomalies in two fetuses with glutathione-synthetase deficit (GSS). URL: https://pubmed.ncbi.nlm.nih.gov/39221916/. evidence: citations/jury-2024-multiple-congenital-anomalies.md
- DOI:10.18502/wjpn.v7i1.17327 Mirhosseini et al. 2025. A Case Report on a Patient with Glutathione Synthetase Deficiency and Her Outcomes. URL: https://publish.kne-publishing.com/index.php/WJPN/article/view/17327. evidence: citations/mirhosseini-2025-case-report-gssd-outcomes.md
- PMID:39407841 Scafetta et al. 2024. Drug-Related Pyroglutamic Acidosis: Systematic Literature Review. URL: https://pubmed.ncbi.nlm.nih.gov/39407841/. evidence: citations/scafetta-2024-drug-related-pyroglutamic.md
- OMIM:266130 Human Phenotype Ontology (JAX) undated. HPO disease phenotype annotations for glutathione synthetase deficiency (OMIM:266130) and hemolytic anemia due to glutathione synthetase deficiency (OMIM:231900). URL: https://ontology.jax.org/api/network/annotation/OMIM:266130 ; https://ontology.jax.org/api/network/annotation/OMIM:231900. evidence: citations/hpo-undated-omim-266130-phenotype-annotations.md
- PMID:11445798 Ristoff et al. 2001. Long-term clinical outcome in patients with glutathione synthetase deficiency. URL: https://pubmed.ncbi.nlm.nih.gov/11445798/. evidence: citations/ristoff-2001-long-term-clinical.md
- PMID:26669244 Gunduz et al. 2016. Clinical findings and effect of sodium hydrogen carbonate in patients with glutathione synthetase deficiency. URL: https://pubmed.ncbi.nlm.nih.gov/26669244/. evidence: citations/gunduz-2016-sodium-hydrogen-carbonate.md
- PMID:465367 Spielberg SP et al. 1979. Oxidative damage to neutrophils in glutathione synthetase deficiency. URL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=465367&rettype=abstract&retmode=text. evidence: citations/spielberg-1979-oxidative-damage-neutrophils.md
- PMID:10450861 Al-Jishi E et al. 1999. Clinical, biochemical, and molecular characterization of patients with glutathione synthetase deficiency. URL: https://pubmed.ncbi.nlm.nih.gov/10450861/. evidence: citations/al-jishi-1999-clinical-biochemical-molecular.md
- PMID:37050856 Ekuni et al. 2023. Severe Hemolytic Anemia and Metabolic Acidosis at Birth with Glutathione Synthetase Deficiency and Progressive Neurological Symptoms on Follow-Up. URL: https://pubmed.ncbi.nlm.nih.gov/37050856/. evidence: citations/ekuni-2023-severe-hemolytic-anemia.md
- PMID:4047346 Larsson et al. 1985. Ophthalmological, psychometric and therapeutic investigation in two sisters with hereditary glutathione synthetase deficiency (5-oxoprolinuria). URL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=4047346&retmode=xml. evidence: citations/larsson-1985-sisters-glutathione-therapy.md
- PMID:40697680 Locham et al. 2025. A rare case of Glutathione Synthetase Deficiency in a newborn with normal neurological development on follow-up. URL: https://pubmed.ncbi.nlm.nih.gov/40697680/. evidence: citations/locham-2025-rare-case-gssd.md
- PMID:481537 Boxer LA et al. 1979. Protection of granulocytes by vitamin E in glutathione synthetase deficiency. URL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=481537&rettype=abstract&retmode=text. evidence: citations/boxer-1979-protection-granulocytes-vitamin-e.md
- PMID:19111905 Burstedt et al. 2009. Rod-cone dystrophy with maculopathy in genetic glutathione synthetase deficiency: a morphologic and electrophysiologic study. URL: https://pubmed.ncbi.nlm.nih.gov/19111905/. evidence: citations/burstedt-2009-rod-cone-dystrophy.md
- PMID:17206463 Ristoff E et al. 2007. Progressive retinal dystrophy in two sisters with glutathione synthetase (GS) deficiency. URL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17206463&rettype=abstract&retmode=text. evidence: citations/ristoff-2007-progressive-retinal-dystrophy.md
- PMID:25727596 Şekeroğlu et al. 2015. Fundus autofluorescence and optical coherence tomography findings in glutathione synthetase deficiency. URL: https://pubmed.ncbi.nlm.nih.gov/25727596/. evidence: citations/sekeroglu-2015-fundus-autofluorescence-oct.md
- PMID:29395598 Fakhoury O et al. 2018. Treatment of cystoid macular edema in homozygous twins with glutathione synthetase deficiency and retinal dystrophy. URL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=29395598&rettype=abstract&retmode=text. evidence: citations/fakhoury-2018-cystoid-macular-edema-twins.md
- PMID:31198081 Guney Varal et al. 2020. Glutathione synthetase deficiency: a novel mutation with femur agenesis. URL: https://pubmed.ncbi.nlm.nih.gov/31198081/. evidence: citations/guney-varal-2020-femur-agenesis.md
- PMID:41204648 Demirsu et al. 2026. Glutathione synthetase deficiency: severe hemolysis and metabolic acidosis with symptoms in the intrauterine period. URL: https://pubmed.ncbi.nlm.nih.gov/41204648/. evidence: citations/demirsu-2026-severe-hemolysis-intrauterine.md
- PMID:25166299 Ben Ameur et al. 2015. Hemolytic anemia and metabolic acidosis: think about glutathione synthetase deficiency. URL: https://pubmed.ncbi.nlm.nih.gov/25166299/. evidence: citations/ben-ameur-2015-hemolytic-anemia-metabolic.md
- NCBIGene:2937 NCBI Gene (Entrez) 2026. NCBI Gene record 2937 (GSS, glutathione synthetase): summary, genomic location, exon count. URL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=2937&retmode=json. evidence: citations/ncbi-gene-2937-gss-record.md
- ENSEMBL:ENSG00000100983 gnomAD consortium 2023. gnomAD v4 variant records for GSS (ENSG00000100983), retrieved via GraphQL API. URL: https://gnomad.broadinstitute.org/api. evidence: citations/gnomad-2023-gss-variant-summary.md
- UniProt:P48637 UniProt Consortium 2026. UniProtKB P48637 (GSHB_HUMAN) glutathione synthetase, full flat-file entry. URL: https://rest.uniprot.org/uniprotkb/P48637.txt. evidence: citations/uniprot-p48637-glutathione-synthetase.md
- PMID:10369661 Polekhina et al. 1999. Molecular basis of glutathione synthetase deficiency and a rare gene permutation event. URL: https://pubmed.ncbi.nlm.nih.gov/10369661/. evidence: citations/polekhina-1999-molecular-basis-glutathione.md
- PMID:14990577 Dinescu et al. 2004. Function of conserved residues of human glutathione synthetase: implications for the ATP-grasp enzymes. URL: https://pubmed.ncbi.nlm.nih.gov/14990577/. evidence: citations/dinescu-2004-function-conserved-residues.md
- PMID:10861239 Njålsson et al. 2000. Kinetic properties of missense mutations in patients with glutathione synthetase deficiency. URL: https://pubmed.ncbi.nlm.nih.gov/10861239/. evidence: citations/njalsson-2000-kinetic-properties-missense.md
- PMID:15056072 Njålsson et al. 2004. Human hereditary glutathione synthetase deficiency: kinetic properties of mutant enzymes. URL: https://pubmed.ncbi.nlm.nih.gov/15056072/. evidence: citations/njalsson-2004-human-hereditary-glutathione.md
- PMID:8896573 Shi et al. 1996. Mutations in the glutathione synthetase gene cause 5-oxoprolinuria. URL: https://pubmed.ncbi.nlm.nih.gov/8896573/. evidence: citations/shi-1996-mutations-glutathione-synthetase.md
- PMID:9215686 Dahl et al. 1997. Missense mutations in the human glutathione synthetase gene result in severe metabolic acidosis, 5-oxoprolinuria, hemolytic anemia and neurological dysfunction. URL: https://pubmed.ncbi.nlm.nih.gov/9215686/. evidence: citations/dahl-1997-missense-mutations-glutathione.md
- PMID:38431210 Stewart et al. 2024. Pyroglutamate acidosis 2023. A review of 100 cases. URL: https://pubmed.ncbi.nlm.nih.gov/38431210/. evidence: citations/stewart-2024-pyroglutamate-acidosis-2023.md
- PMID:17699243 Fenves et al. 2006. Increased anion gap metabolic acidosis as a result of 5-oxoproline (pyroglutamic acid): a role for acetaminophen. URL: https://pubmed.ncbi.nlm.nih.gov/17699243/. evidence: citations/fenves-2006-increased-anion-gap.md
- PMID:24235282 Emmett et al. 2014. Acetaminophen toxicity and 5-oxoproline (pyroglutamic acid): a tale of two cycles, one an ATP-depleting futile cycle and the other a useful cycle. URL: https://pubmed.ncbi.nlm.nih.gov/24235282/. evidence: citations/emmett-2014-acetaminophen-toxicity-5-oxoproline.md
- PMID:37260733 Duncan et al. 2023. Pyroglutamic acidosis caused by the combination of two common medicines prescribed in everyday practice. URL: https://pubmed.ncbi.nlm.nih.gov/37260733/. evidence: citations/duncan-2023-pyroglutamic-acidosis-flucloxacillin.md
- PMID:10094443 Mayatepek et al. 1999. 5-Oxoprolinuria in patients with and without defects in the gamma-glutamyl cycle. URL: https://pubmed.ncbi.nlm.nih.gov/10094443/. evidence: citations/mayatepek-1999-5-oxoprolinuria-patients.md
- PMID:17238006 Pederzolli et al. 2007. 5-Oxoproline reduces non-enzymatic antioxidant defenses in vitro in rat brain. URL: https://pubmed.ncbi.nlm.nih.gov/17238006/. evidence: citations/pederzolli-2007-5-oxoproline-reduces-antioxidant.md
- PMID:9307967 Grant CM et al. 1997. Glutathione synthetase is dispensable for growth under both normal and oxidative stress conditions in the yeast Saccharomyces cerevisiae due to an accumulation of the dipeptide gamma-glutamylcysteine. URL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=9307967&rettype=abstract&retmode=text. evidence: citations/grant-1997-glutathione-synthetase-dispensable.md
- PMID:16036337 Nygren et al. 2005. Oxidative DNA damage in cultured fibroblasts from patients with hereditary glutathione synthetase deficiency. URL: https://pubmed.ncbi.nlm.nih.gov/16036337/. evidence: citations/nygren-2005-oxidative-dna-fibroblasts.md
- PMID:38114454 Zhu et al. 2023. Gss deficiency causes age-related fertility impairment via ROS-triggered ferroptosis in the testes of mice. URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC10730895/. evidence: citations/zhu-2023-gss-deficiency-ferroptosis.md
- PMID:8295398 Erasmus et al. 1993. Prenatal analysis in two suspected cases of glutathione synthetase deficiency. URL: https://pubmed.ncbi.nlm.nih.gov/8295398/. evidence: citations/erasmus-1993-prenatal-analysis.md
- URL:https://gnomad.broadinstitute.org/api gnomAD consortium 2026. gnomAD v4 allele counts and frequencies for selected recurrent GSS missense variants. URL: https://gnomad.broadinstitute.org/api. evidence: citations/gnomad-gss-selected-variant-frequencies.md
- PMID:34791353 Kaur et al. 2022. Gas Chromatography Mass Spectrometry Aided Diagnosis of Glutathione Synthetase Deficiency. URL: https://pubmed.ncbi.nlm.nih.gov/34791353/. evidence: citations/kaur-2022-gas-chromatography-mass.md
- PMID:19728142 Simon et al. 2009. Diagnosis of glutathione synthetase deficiency in newborn screening. URL: https://pubmed.ncbi.nlm.nih.gov/19728142/. evidence: citations/simon-2009-diagnosis-glutathione-synthetase.md
- PMID:27477828 Sass et al. 2016. Unravelling 5-oxoprolinuria (pyroglutamic aciduria) due to bi-allelic OPLAH mutations: 20 new mutations in 14 families. URL: https://pubmed.ncbi.nlm.nih.gov/27477828/. evidence: citations/sass-2016-unravelling-5-oxoprolinuria.md
- PMID:25129617 Calpena et al. 2015. New insights into the genetics of 5-oxoprolinase deficiency and further evidence that it is a benign biochemical condition. URL: https://pubmed.ncbi.nlm.nih.gov/25129617/. evidence: citations/calpena-2015-new-insights-genetics.md
- PMID:39129838 Kasapkara et al. 2024. Is 5-Oxoprolinase Deficiency More than Just a Benign Condition?. URL: https://pubmed.ncbi.nlm.nih.gov/39129838/. evidence: citations/kasapkara-2024-5-oxoprolinase-deficiency.md
- PMID:8301428 Jain et al. 1994. Effect of ascorbate or N-acetylcysteine treatment in a patient with hereditary glutathione synthetase deficiency. URL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=8301428&retmode=xml. evidence: citations/jain-1994-ascorbate-n-acetylcysteine.md
- PMID:2502672 Mårtensson et al. 1989. A therapeutic trial with N-acetylcysteine in subjects with hereditary glutathione synthetase deficiency (5-oxoprolinuria). URL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=2502672&retmode=xml. evidence: citations/martensson-1989-n-acetylcysteine-trial.md
- MGI:95852 Mouse Genome Informatics (MGI); Alliance of Genome Resources 2026. MGI Gene Detail Gss (MGI:95852) with Alliance-curated mouse phenotype annotation (embryonic lethality). URL: https://www.informatics.jax.org/marker/MGI:95852. evidence: citations/mgi-2026-gss-marker-95852.md
- URL:https://zfin.org/ZDB-GENE-041010-208 ZFIN 2026. ZFIN Gene: gss. URL: https://zfin.org/ZDB-GENE-041010-208. evidence: citations/zfin-gss-gene-report.md
- URL:https://flybase.org/reports/FBgn0030882 FlyBase n.d. FlyBase Gene Report: Dmel\\Gss1. URL: https://flybase.org/reports/FBgn0030882. evidence: citations/flybase-gss1-gene-report.md
- SGD:S000005409 Saccharomyces Genome Database (SGD) 2026. SGD locus GSH2 (YOL049W) mutant phenotype details (glutathione synthetase, S. cerevisiae). URL: https://www.yeastgenome.org/backend/locus/S000005409/phenotype_details. evidence: citations/sgd-2026-gsh2-yol049w-phenotypes.md
- PMID:9017391 Chaudhuri et al. 1997. apd1+, a gene required for red pigment formation in ade6 mutants of Schizosaccharomyces pombe, encodes an enzyme required for glutathione biosynthesis: a role for glutathione and a glutathione-conjugate pump. URL: https://pubmed.ncbi.nlm.nih.gov/9017391/. evidence: citations/chaudhuri-1997-apd1-spombe.md
- PMID:18088327 Pasternak et al. 2008. Restricting glutathione biosynthesis to the cytosol is sufficient for normal plant development. URL: https://pubmed.ncbi.nlm.nih.gov/18088327/. evidence: citations/pasternak-2008-restricting-glutathione-cytosol.md
- PMID:12049666 Copley et al. 2002. Lateral gene transfer and parallel evolution in the history of glutathione biosynthesis genes. URL: https://pubmed.ncbi.nlm.nih.gov/12049666/. evidence: citations/copley-2002-lateral-gene-transfer-glutathione.md
- PMID:9291132 Wang et al. 1997. Glutathione synthetase: similarities of the proteins from Schizosaccharomyces pombe and Arabidopsis thaliana. URL: https://pubmed.ncbi.nlm.nih.gov/9291132/. evidence: citations/wang-1997-glutathione-synthetase-similarities.md
- PMID:12734194 Phlippen et al. 2003. The glutathione synthetase of Schizosaccharomyces pombe is synthesized as a homodimer but retains full activity when present as a heterotetramer. URL: https://pubmed.ncbi.nlm.nih.gov/12734194/. evidence: citations/phlippen-2003-spombe-glutathione-synthetase.md
- PMID:21802407 Winkler et al. 2011. Glutathione is essential for early embryogenesis--analysis of a glutathione synthetase knockout mouse. URL: https://pubmed.ncbi.nlm.nih.gov/21802407/. evidence: citations/winkler-2011-glutathione-synthetase-knockout.md
- PMID:22507191 Au et al. 2012. A perturbation in glutathione biosynthesis disrupts endoplasmic reticulum morphology and secretory membrane traffic in Arabidopsis thaliana. URL: https://pubmed.ncbi.nlm.nih.gov/22507191/. evidence: citations/au-2012-glutathione-biosynthesis-er.md
- PMID:21668611 Lim et al. 2011. Development of glutathione-deficient embryos in Arabidopsis is influenced by the maternal level of glutathione. URL: https://pubmed.ncbi.nlm.nih.gov/21668611/. evidence: citations/lim-2011-glutathione-deficient-embryos.md


## Artifacts

- [PLAN.md](Glutathione_Synthetase_Deficiency-deep-research-claude_managed_artifacts/PLAN.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 65 |
| Resolved | 65 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 158 |
| Quoted claims found in source | 145 |
| Quoted claims **not** found in source | 13 |
| References weighed for topical relevance | 65 |
| On topic | 48 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

2 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:17397529`: "should avoid drugs known to precipitate hemolytic crises in patients with glucose-6-phosphate dehydrogenase deficiency"
  - closest text in source: "Management including treatment Patients with gamma-glutamylcysteine synthetase defi- ciency should avoid drugs known to precipitate hemolytic crises in patients with glucose-6-phosphate dehydroge- nase deficiency, e.g"
- `PMID:17397529`: "different mutations or epigenetic modifications"
  - closest text in source: "Since the human genome contains only one glutathione synthetase gene, the various clinical forms of glutathione synthetase deficiency reflect different mutations or epigenetic modi- fications in the glutathione synthetase gene"
- `PMID:17397529`: "different mutations or epigenetic modifications in the glutathione synthetase gene"
  - closest text in source: "Since the human genome contains only one glutathione synthetase gene, the various clinical forms of glutathione synthetase deficiency reflect different mutations or epigenetic modi- fications in the glutathione synthetase gene"
- `PMID:17397529`: "Patients with the moderate variant usually present in the neonatal period with severe and chronic metabolic acidosis, 5-oxoprolinuria, and mild/moderate hemolytic anemia."
  - closest text in source: "Moderate glutathione synthetase deficiency Patients with the moderate variant usually present in the neonatal period with severe and chronic metabolic acido- sis, 5-oxoprolinuria, and mild/moderate hemolytic ane- mia"
- `PMID:37576147` *(abstract only)*: "approximately 25% of these patients die during the neonatal period owing to infection or electrolyte disturbance"
  - closest text in source: "Further, this patient showed improved outcomes owing to early diagnosis and the timely administration of vitamins C and E"
- `PMID:17397529`: "epigenetic modifications"
  - Text part not found as substring: 'epigenetic modifications'
- `PMID:17397529`: "should avoid drugs known to precipitate hemolytic crises in patients with glucose-6-phosphate dehydrogenase deficiency."
  - closest text in source: "Management including treatment Patients with gamma-glutamylcysteine synthetase defi- ciency should avoid drugs known to precipitate hemolytic crises in patients with glucose-6-phosphate dehydroge- nase deficiency, e.g"
- `PMID:37576147` *(abstract only)*: "To date, no more than 90 GSSD cases have been reported worldwide"
  - closest text in source: "No more than 90 cases of GSSD have been reported worldwide; thus, the spectrum of GSS mutations and the genotype-phenotype association remain unclear"
- `PMID:17397529`: "reflect different mutations or epigenetic modifications in the glutathione synthetase gene"
  - closest text in source: "Since the human genome contains only one glutathione synthetase gene, the various clinical forms of glutathione synthetase deficiency reflect different mutations or epigenetic modi- fications in the glutathione synthetase gene"
- `PMID:17397529`: "According to the clinical symptoms, glutathione synthetase deficiency can be classified as mild, moderate or severe"
  - closest text in source: "Clinical description According to the clinical symptoms, glutathione syn- thetase deficiency can be classified as mild, moderate or severe [19]: Mild glutathione synthetase deficiency These patients show mild hemolytic anemia as their only clinical symptom"
- `PMID:17397529`: "A long-term follow up study of 28 patients with glutathione synthetase deficiency has showed that the factors most predictive of survival and long-term outcome are early diagnosis, correction of acidosis and early supplementation with vitamin C and vitamin E"
  - closest text in source: "Prognosis A long-term follow up study of 28 patients with glutath- ione synthetase deficiency has showed that the factors most predictive of survival and long-term outcome are early diagnosis, correction of acidosis and early supple- mentation with vitamin C and vitamin E [19]"
- `PMID:17397529`: "treatment with N-acetylcysteine should not be recommended for patients with glutathione synthetase deficiency as this may increase the intracellular cysteine levels even more."
  - closest text in source: "Since cysteine is known to be neurotoxic in excessive amounts [32], treatment with N-acetyl- cysteine should not be recommended for patients with glutathione synthetase deficiency as this may increase the intracellular cysteine levels even more"
- `PMID:17397529`: "Patients with glutathione synthetase deficiency should avoid drugs known to precipitate hemolytic crises in patients with glucose-6-phosphate dehydrogenase deficiency."
  - closest text in source: "Patients with glutathione synthetase deficiency should avoid drugs known to precipitate hemolytic crises in patients with glucose-6-phosphate dehydrogenase defi- ciency"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 71 |
| Resolved | 55 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 16 |
| Terms whose name was checked | 36 |
| Terms named correctly | 19 |
| Terms named as a **different** term | 16 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0017909` (13 mentions) - the report calls it "inherited glutathione synthetase deficiency", "MONDO cross-references only"; MONDO calls it **inherited glutathione synthetase deficiency**
- `MeSH:C536835` (5 mentions) - the report calls it "Pyroglutamic acidemia and 5-oxoprolinemia", "Glutathione Synthetase Deficiency of Erythrocytes, Hemolytic Anemia due to"; MeSH calls it **bevonium**
- `HP:0001878` (2 mentions) - the report calls it "HPO", "hemolytic anemia"; HP calls it **Hemolytic anemia**
- `HP:0001942` (2 mentions) - the report calls it "HPO", "metabolic acidosis"; HP calls it **Metabolic acidosis**
- `HP:0410132` (1 mention) - the report calls it "HPO"; HP calls it **Increased level of L-pyroglutamic acid in urine**
- `HP:0003343` (1 mention) - the report calls it "HPO"; HP calls it **Reduced glutathione synthetase level**
- `HP:0001250` (2 mentions) - the report calls it "HPO"; HP calls it **Seizure**
- `HP:0001249` (2 mentions) - the report calls it "HPO"; HP calls it **Intellectual disability**
- `HP:0001285` (1 mention) - the report calls it "HPO"; HP calls it **Spastic tetraparesis**
- `HP:0001251` (1 mention) - the report calls it "HPO"; HP calls it **Ataxia**
- `HP:0002718` (1 mention) - the report calls it "suggestion"; HP calls it **Recurrent bacterial infections**
- `HP:0001875` (1 mention) - the report calls it "HPO"; HP calls it **Decreased total neutrophil count**
- `HP:0000580` (1 mention) - the report calls it "HPO"; HP calls it **Pigmentary retinopathy**
- `HP:0011505` (2 mentions) - the report calls it "suggestion"; HP calls it **Cystoid macular edema**
- `HP:0001644` (2 mentions) - the report calls it "suggestion"; HP calls it **Dilated cardiomyopathy**
- `HP:0001994` (1 mention) - the report calls it "suggestion"; HP calls it **Renal Fanconi syndrome**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0005829` (5 mentions) - the report calls it "Cytosol (UniProt IBA)"; GO calls it **cytosol**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0017909` - called "inherited glutathione synthetase deficiency", "MONDO cross-references only"
- `HGNC:4624` - called "GSS", "Gene aliases GSHS and GSH-S"
- `ORPHA:32` - called "Orphanet cross-reference, not verified at WHO source", "Orphanet cross-reference", "Pyroglutamicaciduria, 5-oxoprolinuria and pyroglutamic aciduria", "has_age_of_onset: Neonatal", "has_inheritance: Autosomal recessive", "Worldwide AND has_point_prevalence_range : <1 / 1 000 000"
- `MeSH:C536835` - called "Pyroglutamic acidemia and 5-oxoprolinemia", "Glutathione Synthetase Deficiency of Erythrocytes, Hemolytic Anemia due to"
- `HP:0001878` - called "HPO", "hemolytic anemia"
- `HP:0001942` - called "HPO", "metabolic acidosis"
- `CL:0000232` - called "Erythrocyte", "erythrocyte"

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `RGD:2752` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `Orphanet`, `CUI`, `GARD`, `SCTID`, `OMIM`, `NCBIGene`, `UniProt`, `MGI`, `Chr2`, `SGD`.
