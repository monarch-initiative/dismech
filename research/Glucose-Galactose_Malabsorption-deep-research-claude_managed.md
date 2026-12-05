---
provider: claude_managed
model: claude-opus-5-5
cached: false
start_time: '2026-12-03T14:47:23.162188'
end_time: '2026-12-03T15:11:28.966120'
duration_seconds: 1445.8
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Glucose-Galactose Malabsorption
  mondo_id: MONDO:0011731
  category: Mendelian
  causal_genes: SLC5A1
  omim_id: OMIM:606824
  synonyms: SGLT1 deficiency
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
  session_id: sesn_014rZbqZ7dmPmcpd535gjtcV
  agent_id: agent_014QKnt2c3fVQLMzhikgFBPw
  agent_version: 1
  environment_id: env_01TXnfP2yEnQ4mfZYM9Jft1X
  retriever_model: claude-haiku-5-5
  writer_model: claude-sonnet-5-5
  stop_reason: end_turn
  outcome_result: satisfied
  workflow_runs: 3
  tool_calls: 49
  outcome_iterations: 1
  grader_explanation: 'An independent grader found all criteria met:


    - Research report on Glucose-Galactose Malabsorption (REPORT.md, PLAN.md, citations/)
    meets the research-report rubric (met): Checked REPORT.md (138 KB), PLAN.md and
    78 evidence files, each with a findings card. Evidence: the files I sampled (Martin
    1996, Wang 2020, Wright 2002, Teo 2022 meta-analysis, MeSH/MedGen/GARD) contain
    verbatim abstract or record text with matching identifiers and source_url. Traceability:
    a script pulled 77 bracketed IDs (PMID/OMIM/ORPHA/HGNC/MONDO/UniProt/ClinVar/gnomAD).
    Every one appears in an evidence-file identifiers line. GeneID, MGI, MeSH, GARD,
    MedGen, Ensembl and ZFIN IDs also resolve. I checked 252 quoted strings against
    their evidence bodies after normalising whitespace and curly quotes. All matched
    except 7 hits on the quoted ontology label "glucose-galactose malabsorption" placed
    before a bracketed tag, which are not source quotations. Alignment: the spot checks
    hold. 97.2% recovered and 1.9% died, 43/55 consanguineous, 18.7% hypercalcaemia/nephrolithiasis
    and half with hypernatraemia match Wang 2020. 22/23 missense variants failing
    to traffic and 30 homozygous/16 compound heterozygous match Wright 2002. The diarrhoea
    RR for SGLT1/2 inhibitors matches the meta-analysis, and the GARD six-year diagnostic
    delay is in the GARD file. Disagreements are stated, not hidden: 22q13.1 vs 22q12.3;
    p.Gly43Arg called absent from gnomAD by Hosnut but present in gnomAD v4; the Douwes
    vs Gardiner breath-test conflict; carriers with impaired transport (Elsas) vs
    healthy Swedish carriers; differing case-count estimates. Inferences are labelled,
    e.g. the osmotic-diarrhoea step. Structure: the report follows the 15 template
    sections the question requires, which override the six-to-eight-section guideline.
    It names SLC5A1 in the first paragraph and has an introduction with an interpretation
    and main findings. It gives HPO/GO/CL/UBERON/NCIT suggestions, an ordered causal
    chain in Section 6, and Open Questions and References sections with ID, citation
    and evidence file on each line. Coverage: all 10 PLAN sub-questions are addressed.
    The sampled findings are in the report, including islet Sglt1-KO mice, grass carp
    sglt1, the Hu 2022 NICU hypernatraemia sequencing study, prenatal D28N testing,
    the ARIC protective haplotype and the Swedish Q457R founder allele frequencies.
    Minor flaws that do not change the score: the report leans on bullet lists in
    places (about 149 bullet lines), and internal jargon leaks in (''on the cards'',
    ''my inference'').'
  input_tokens: 888
  output_tokens: 676874
  cache_read_input_tokens: 23440201
  web_search_requests: 16
  web_fetch_requests: 0
  list_cost_usd: 6.68
  active_seconds: 4292.8
  evidence_check:
    evidence_files: 78
    cited_identifiers: 74
    cited_without_evidence: []
    quotes_checked: 202
    quotes_anchored: 202
    unanchored_quotes: []
  repair_rounds: 1
  repair_history:
  - evidence_files: 0
    cited_identifiers: 74
    cited_without_evidence:
    - PMC:PMC10182130
    - PMC:PMC10379334
    - PMC:PMC10684165
    - PMC:PMC10909829
    - PMC:PMC12078038
    - PMC:PMC12257603
    - PMC:PMC12452469
    - PMC:PMC13006571
    - PMC:PMC3344208
    - PMC:PMC6044208
    - PMC:PMC7599016
    - PMID:10036327
    - PMID:11406349
    - PMID:11902681
    - PMID:12139397
    - PMID:12734749
    - PMID:14642859
    - PMID:16010597
    - PMID:18288487
    - PMID:2008213
    - PMID:20486940
    - PMID:22124465
    - PMID:22605972
    - PMID:23911260
    - PMID:24630509
    - PMID:25216510
    - PMID:25782092
    - PMID:26071406
    - PMID:27012770
    - PMID:28152538
    - PMID:28753187
    - PMID:29654747
    - PMID:29859847
    - PMID:30286918
    - PMID:31081587
    - PMID:31415402
    - PMID:32062828
    - PMID:3220305
    - PMID:32946683
    - PMID:33433815
    - PMID:34485913
    - PMID:34737908
    - PMID:34802008
    - PMID:34880492
    - PMID:35316484
    - PMID:35962542
    - PMID:36225203
    - PMID:36307403
    - PMID:36422736
    - PMID:36673104
    - PMID:37217492
    - PMID:37510265
    - PMID:3794908
    - PMID:38013540
    - PMID:38034445
    - PMID:38440183
    - PMID:38682389
    - PMID:40386333
    - PMID:40662130
    - PMID:40981014
    - PMID:41510412
    - PMID:41877710
    - PMID:42160565
    - PMID:42670480
    - PMID:4717580
    - PMID:5009124
    - PMID:5415683
    - PMID:7259258
    - PMID:7318838
    - PMID:8563765
    - PMID:8844006
    - PMID:8985845
    - PMID:9098004
    - PMID:9815014
    quotes_checked: 202
    quotes_anchored: 0
citation_count: 76
reference_validation:
  total_references: 75
  verified: 75
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 202
  quotes_valid: 138
  quotes_unsupported: 64
  unsupported_quote_references:
  - PMID:40662130
  - PMID:37510265
  - PMID:40981014
  - PMID:34485913
  - PMID:31415402
  - PMID:38034445
  - PMID:40386333
  - PMID:22605972
  - PMID:34880492
  - PMID:36422736
  - PMID:34737908
  - PMID:25782092
  - PMID:36673104
  - PMID:33433815
  - PMID:38440183
  - PMID:35316484
  - PMID:41510412
  - PMID:22124465
  relevance_assessed: 75
  on_topic: 37
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 65
  verified: 47
  not_found: 0
  obsolete: 0
  unverifiable: 18
  confabulation_rate: 0.0
  labels_checked: 3
  labels_matching: 0
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0011731
    reported_labels:
    - very rare
    - MONDO
    - glucose-galactose malabsorption
    - GGM
    ontology_label: glucose-galactose malabsorption
  - term_id: MeSH:C562602
    reported_labels:
    - Glucose-Galactose Malabsorption
    - mutation in SLC5A1
    ontology_label: bevonium
  - term_id: MedGen:C0268186
    reported_labels:
    - semantic type Disease or Syndrome
    ontology_label: Acute abdomen
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - GARD
  - GeneID
  - UniProt
  - NC_000022.11
  - ClinVar
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  claude_managed: 1
artifacts:
- filename: PLAN.md
  path: Glucose-Galactose_Malabsorption-deep-research-claude_managed_artifacts/PLAN.md
  media_type: text/plain
  source: claude_managed
  data_storage_id: file_01H4AvYLo7HuZZa2d5em9Uce
  description: null
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Glucose-Galactose Malabsorption
- **MONDO ID:** MONDO:0011731 (if available)
- **Causal gene(s):** SLC5A1
- **OMIM:** OMIM:606824
- **Synonyms:** SGLT1 deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Glucose-Galactose Malabsorption** covering all of the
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

# Glucose-Galactose Malabsorption (MONDO:0011731; OMIM:606824): a knowledge-base research review

**Causal gene: SLC5A1** (HGNC:11036; OMIM *182380; chromosome 22q12.3), which encodes the apical sodium/glucose cotransporter SGLT1 (UniProt P13866). Glucose-galactose malabsorption (GGM; synonym SGLT1 deficiency; congenital glucose-galactose malabsorption, CGGM) is a rare autosomal recessive Mendelian disorder caused by biallelic loss-of-function variants in SLC5A1 [OMIM:606824] [HGNC:11036] [PMID:2008213]. This review is about that disease only, as defined by MONDO:0011731 and OMIM #606824. It does not cover similarly named disorders caused by other genes, such as renal glucosuria (SLC5A2), Fanconi-Bickel syndrome (SLC2A2), GLUT1 deficiency (SLC2A1), or lactase or sucrase-isomaltase deficiency. Those appear only as differential diagnoses.

## Introduction and summary of findings

**Interpretation of the question.** The request uses a 15-section template for a disease knowledge-base entry. We followed it section by section (Sections 1–15 below). Several template items do not apply to a monogenic, diet-triggered intestinal transport disorder: infectious agents, staging, immunization, zoonosis, and chromosomal or repeat-expansion testing. Sections that cover those items say so explicitly instead of leaving gaps. The ontology terms (HPO, GO, CL, UBERON, CHEBI, NCIT) are the writers' suggestions for curation; they are not taken from the cited sources. Every quotation in the report was copied from a saved evidence file in `citations/` and was checked against it automatically.

**What the review found.**

- **The disease.** GGM presents in the neonatal period. Severe watery, acidic diarrhoea starts within days of the first milk feeds and leads to dehydration and often hypernatraemia. It can be fatal unless glucose and galactose are removed from the diet [PMID:2008213] [PMID:32946683].
- **How common it is.** Prevalence is unknown. Estimates of reported cases range from more than 300 [PMID:37510265] to fewer than 1,000 worldwide [ORPHA:35710].
- **Who is affected.** Cases cluster in consanguineous families (43 of 55 Saudi and Turkish cases in a 107-case review) [PMID:32946683]. Founder variants are documented in the Old Order Amish [PMID:20486940], northern Sweden (p.Gln457Arg) [PMID:34485913] and probably Turkey (p.Arg267*) [PMID:37510265].
- **Mechanism.** Most pathogenic missense variants produce SGLT1 protein that never reaches the plasma membrane: 22 of 23 tested in a 46-patient screen [PMID:12139397]. A few reach the membrane but cannot move sugar, such as p.Arg135Trp [PMID:11406349] and p.Gln457Arg [PMID:34485913]. Nonsense, frameshift and splice variants produce truncated, non-functional transporter [PMID:12139397]. Cryo-EM structures of human SGLT1 (2 Na+ per sugar) give a structural framework for these variants [PMID:34880492] [PMID:36307403].
- **Effects of the transport defect.** Loss of SGLT1 abolishes sodium-coupled uptake of glucose and galactose at the small-intestinal brush border [PMID:3220305]. That the unabsorbed sugars then cause osmotic diarrhoea is inferred, not directly demonstrated in the retrieved sources. Fructose is still absorbed through GLUT5 [PMID:14642859], which is the basis of treatment. The kidney is affected secondarily, with mild glucosuria and, in some patients, nephrocalcinosis or nephrolithiasis.
- **Phenotype frequencies.** Diarrhoea and dehydration are essentially universal. Hypernatraemia occurs in about half of reported cases, and hypercalcaemia or nephrolithiasis in 18.7% [PMID:32946683]. The Jeddah series reported nephrocalcinosis or renal stones in 12.5% [PMID:24630509].
- **Treatment and outcome.** Lifelong exclusion of glucose and galactose, starting with a fructose-based formula, is the only treatment. In the 107-case review, 97.2% recovered on fructose formula and 1.9% died [PMID:32946683]. Treated children show normal development [PMID:24630509]. Tolerance of carbohydrate improves with age [PMID:33433815] even though the transport defect persists [PMID:5009124].
- **Diagnosis.** There are no formal diagnostic criteria. Diagnosis rests on the clinical response to fasting and to a glucose/galactose-free diet, followed by confirmation with SLC5A1 sequencing [PMID:29654747].
- **Prevention.** No newborn screening exists. Prenatal molecular testing has been reported in one family [PMID:8844006].
- **Models.** Sglt1-knockout mice reproduce glucose-galactose malabsorption and thrive on a glucose-galactose-free diet [PMID:22124465]. Pharmacological inhibition of SGLT1, for example with sotagliflozin, raises the risk of diarrhoea, which partly mimics the disease [PMID:35316484].

**Evidence base.** The knowledge on GGM comes almost entirely from individual case reports, small single-centre series, family studies, and one systematic review of published cases. It does not come from registries or electronic health records. There are no trials, validated quality-of-life studies, or survival analyses.



## 1. Disease Information

**Overview.** Glucose-galactose malabsorption (GGM) is defined by OMIM as "a rare autosomal recessive disorder caused by a defect in glucose and galactose transport across the intestinal brush border." [OMIM:606824] Orphanet describes it as "A rare, potentially lethal, autosomal recessive metabolic disease characterized by impaired glucose-galactose absorption resulting in severe watery diarrhea and dehydration with onset in the neonatal period." [ORPHA:35710] The cause is biallelic loss of function of SLC5A1, which encodes the intestinal brush-border sodium-glucose cotransporter SGLT1: "GGM is due to mutations in the gene coding for the intestinal brush border sodium-glucose cotransporter protein SGLT1 (SLC5A1), disrupting the absorption of glucose and galactose from lactose in breast milk." [ORPHA:35710] The typical presentation is "within the first week of life with severe life-threatening diarrhea, metabolic acidosis, and hyperosmolar dehydration." [ORPHA:35710] OMIM notes that "In GGM, fructose and xylose are absorbed normally." [OMIM:606824] The picture is "indistinguishable from that of intestinal disaccharidase deficiency (222900)" [OMIM:606824]. Almost all patients also have slight, intermittent glucosuria, so renal involvement is not absent [OMIM:606824]. MONDO labels the disease "very rare" [MONDO:0011731]. The numerical case counts differ between sources and are given in Section 9.

**Key identifiers.**

| Resource | Identifier | Notes (source) |
|---|---|---|
| MONDO | MONDO:0011731 | label "glucose-galactose malabsorption" [MONDO:0011731] |
| OMIM (phenotype) | #606824 | gene entry *182380 (SLC5A1) [OMIM:606824] |
| Orphanet | ORPHA:35710 | classification level Disorder [ORPHA:35710] |
| ICD-10 | E74.3 | Orphanet maps it as an inclusion term: the ORPHAcode is narrower and has no ICD-10 code of its own, so the mapping is not one-to-one [ORPHA:35710] |
| ICD-11 | 5C61.0 | exact mapping [ORPHA:35710]; MONDO links entity 2108415931 [MONDO:0011731] |
| ICD-9 | 271.3 | MONDO relatedTo (not an exact match) [MONDO:0011731] |
| MeSH | C562602 | preferred label "Glucose-Galactose Malabsorption" [MeSH:C562602] |
| GARD | 6521 | [GARD:6521] |
| MedGen | C0268186 (UID 78647) | semantic type Disease or Syndrome [MedGen:C0268186] |
| UMLS / MedDRA | C0268186 / 10066388 | Orphadata exact mappings [ORPHA:35710] |
| Gene | HGNC:11036 SLC5A1 | 22q12.3; UniProt P13866; NCBI Gene 6523; MANE Select NM_000343.4 [HGNC:11036] |

The HGNC record also carries an Orphanet identifier, 119693. This differs from the disease code 35710, and the record does not state the link type [HGNC:11036]. A review of the gene gives the locus as 22q13.1, whereas HGNC gives 22q12.3 [PMID:12139397].

**Synonyms and alternative names.** Orphanet lists CGGM, congenital glucose-galactose malabsorption, GGM and SGLT1 deficiency [ORPHA:35710]. MONDO gives exact synonyms "SGLT1 deficiency" and "glucose-galactose malabsorption", and related synonyms "glucose/galactose malabsorption", "Complex carbohydrate intolerance" and "GGM" [MONDO:0011731]. GARD lists "diarrhea 16; ggm; glucose-galactose malabsorption; monosaccharide malabsorption; sglt1 deficiency" [GARD:6521]. MedGen also carries "DIARRHEA 16" (OMIM) and "Complex Carbohydrate Intolerance" (MeSH) [MedGen:C0268186]. Neither the MeSH nor the MedGen text retrieved names the gene, apart from the MeSH scope note "mutation in SLC5A1" [MeSH:C562602].

**Provenance of the information.** The knowledge-base entry draws on two kinds of source:

- *Aggregated, disease-level resources*: OMIM, Orphanet, MONDO, MeSH, MedGen, GARD and HGNC. These summarise case reports, family studies and cohorts. OMIM, for example, rests on Turk 1991, Martin 1996 and Xin and Wang 2011 [OMIM:606824].
- *Individual-patient reports*: family studies, case series and case reports. Examples are a 33-patient Old Order Amish pedigree [PMID:20486940], a 24-patient Jeddah series [PMID:24630509] and single-patient reports such as the first Mexican case [PMID:38440183].

Systematic reviews pool such reports, for example 107 cases from the 2001-2019 literature [PMID:32946683]. Orphanet's prevalence statement carries no primary source in the excerpt saved, [ORPHA:35710].


## 2. Etiology

**Primary cause (genetic).** GGM is an autosomal recessive monogenic disorder caused by biallelic loss-of-function variants in *SLC5A1*, which encodes the intestinal brush-border Na+/glucose cotransporter SGLT1. OMIM defines it as "a rare autosomal recessive disorder caused by a defect in glucose and galactose transport across the intestinal brush border" [OMIM:606824]. Recessive inheritance was established clinically by Elsas et al. in a human family study: they "conclude that familial glucose-galactose malabsorption is inherited as an autosomal recessive trait, that heterozygotes for this disorder are detectable and demonstrate a reduced capacity for glucose transport" [PMID:5415683]. The first molecular link came from a family in which "a single missense mutation in SGLT1 which cosegregates with the GGM phenotype and results in a complete loss of Na(+)-dependent glucose transport in Xenopus oocytes" [PMID:2008213] (human family plus in vitro expression).

**Mechanism of the causal defect.** Variants act by two in vitro-demonstrated routes. In most tested missense alleles SGLT1 fails to reach the plasma membrane: "In 22 out of the 23 missense mutations tested in the oocyte expression system, the proteins were translated and were stable in the cell, but did not reach the plasma membrane" [PMID:12139397]. Nonsense, frameshift and splice variants "all produce nonfunctional truncated proteins" [PMID:12139397]. A minority of missense alleles reach the membrane but cannot transport sugar (Q457R) [PMID:34485913], or traffic normally yet are non-functional (Arg135Trp) [PMID:11406349]. Details are in section 4.

**Genetic risk factors.** Causal variants are the only established genetic risk factor. Homozygosity is common: Wright's series found "In 30 patients, the same mutations were on both alleles, and the remaining 16 had different mutations on each allele (compound heterozygotes)" [PMID:12139397]. Recurrent alleles (e.g. C355S in unrelated patients) are reported [PMID:12139397], and founder effects occur in the Old Order Amish [PMID:20486940], Northern Sweden (Q457R) [PMID:34485913] and probably a Turkish cohort (p.Arg267*) [PMID:37510265]. No susceptibility loci or modifier genes for GGM are reported in the retrieved sources (see section 4).

**Family history, consanguinity, population.** Parental consanguinity is a major risk factor. OMIM cites "Occurrence in both sexes, familial incidence" and consanguinity as support for recessive inheritance [OMIM:606824]. In a Turkish cohort "All sets of parents were first-degree cousins" (4 families, 11 affected) [PMID:37510265]; in a literature review, "Out of 55 cases from Saudi Arabia and Turkey, 43 cases (78.2%) were from consanguineous marriage" [PMID:32946683]. Cases also occur without consanguinity: a neonate "born full‐term to nonconsanguineous parents" with compound heterozygous VUSs [PMID:40386333], and a Honduran infant whose family history was "noncontributory" [PMID:38034445]. A Mexican family was initially unaware of consanguinity and came from an endogamous small town [PMID:38440183]. Sex does not appear to be a risk factor: both sexes are affected (OMIM [OMIM:606824]; 6 female, 5 male in the Turkish cohort [PMID:37510265]). Age is relevant only to expression: onset is neonatal, "within the first weeks of life" [PMID:2008213].

**Environmental trigger and gene–environment interaction.** The phenotype is expressed only on exposure to dietary glucose/galactose: GGM "results in lifelong, diet-induced diarrhea" [PMID:33433815]. In the Swedish pedigree diarrhoea stopped when carbohydrates other than fructose were removed [PMID:34485913], and in a 5-week-old the "elimination of enteral feeding, which resulted in the cessation of diarrhea" was a key diagnostic step [PMID:41510412]. Fructose is tolerated because it uses a distinct transporter, GLUT5/SLC2A5, "unaffected in CGGM" [PMID:41510412]. Exposure threshold can vary: a 41-year-old woman with biallelic Gln295Arg "switched to a high-fat diet, as only excessive glucose intake was associated with diarrhea" [PMID:40662130], and Turkish patients "began to tolerate foods containing carbohydrates as they grew older" [PMID:37510265]; the mechanism of improved tolerance is unclear [PMID:38034445].

**Protective factors.** The environmental protective factor is a glucose/galactose-free (fructose-based) diet: "The standard of care for patients with GGM is lifelong restriction of dietary glucose and galactose" [PMID:33433815]. No genetic protective factor is reported for GGM itself. Prenatal genotyping in a family with a known variant is a preventive option [PMID:8844006].

**A common SGLT1 haplotype and glucose tolerance.** Heterozygous or common reduced-function variation has the opposite, beneficial population-level effect. In a human cohort (ARIC; 5,687 European-American subjects), a haplotype of three missense variants (Asn51Ser, Ala411Thr, His615Gln) had "(frequency of 6.7%)", with lower 2-h glucose and lower odds of impaired glucose tolerance ("OR: 0.71; 95% CI: 0.59 to 0.86, respectively"), consistent in 2,791 African-American and 6,784 European-Finnish subjects [PMID:30286918]. The authors conclude "Functionally damaging missense variants in SGLT1 protect from diet-induced hyperglycemia in multiple populations" [PMID:30286918]. These carriers are not reported to have GGM.

**Infectious and other causes.** No infectious, toxic or other environmental cause is reported in the retrieved sources (see section 5).


## 3. Phenotypes

GGM is a neonatal-onset disorder of infants; the phenotype is dominated by osmotic diarrhoea and its consequences, with a renal and metabolic tail of less frequent features. Evidence is human clinical throughout: case series, one literature review and case reports. No animal or in vitro data inform the frequencies. HPO terms below are suggestions from the author's knowledge, not attributed to any source. Frequencies carry their own denominators and differ by cohort. They are not pooled.

### Summary table

| Phenotype | Type | Suggested HPO | Frequency (denominator) | Onset | Citation |
|---|---|---|---|---|---|
| Diarrhoea (watery, osmotic) | symptom | HP:0002014 Diarrhea | 24/24 Jeddah; all infants in 11 Turkish cases; Orphanet very frequent (99-80%) | hours to weeks after first feeds | [PMID:24630509], [PMID:37510265], [ORPHA:35710] |
| Dehydration | clinical sign | HP:0001944 Dehydration | 24/24 Jeddah; "almost all" of 107; Orphanet very frequent | neonatal | [PMID:24630509], [PMID:32946683], [ORPHA:35710] |
| Hypernatraemia | laboratory abnormality | HP:0003228 Hypernatremia | about half of 107; 7/24 (29.2%); Orphanet frequent (79-30%) | neonatal/infancy | [PMID:32946683], [PMID:24630509], [ORPHA:35710] |
| Metabolic acidosis | laboratory abnormality | HP:0001942 Metabolic acidosis | not quantified in cohorts; typical of presentation | neonatal | [PMID:37510265], [ORPHA:35710] |
| Weight loss / failure to thrive | clinical sign | HP:0001824 Weight loss; HP:0001508 Failure to thrive | "almost all" of 107; Orphanet very frequent | neonatal/infancy | [PMID:32946683], [ORPHA:35710] |
| Abdominal distension | clinical sign | HP:0003270 Abdominal distention | about half of 107 | neonatal | [PMID:32946683] |
| Vomiting | symptom | HP:0002013 Vomiting | 11 of 107 | infancy | [PMID:32946683] |
| Fever | clinical sign | HP:0001945 Fever | 3 of 107; Orphanet very rare (<4-1%) | infancy | [PMID:32946683], [ORPHA:35710] |
| Polyuria / haematuria | symptom / sign | HP:0000103 Polyuria; HP:0000790 Hematuria | 7 of 107 (combined) | infancy | [PMID:32946683] |
| Glucosuria | laboratory abnormality | HP:0003076 Glycosuria | "almost all" (slight, intermittent) | lifelong | [OMIM:606824] |
| Nephrocalcinosis / nephrolithiasis | physical manifestation (imaging) | HP:0000805 Nephrocalcinosis; HP:0000787 Nephrolithiasis | 3/24 (12.5%); 3/8; 2/8; 1/6; Orphanet nephrolithiasis occasional (29-5%) | 7 months to 7 years | [PMID:24630509], [PMID:37510265], [PMID:8985845], [PMID:33433815], [ORPHA:35710] |
| Hypercalcaemia | laboratory abnormality | HP:0003072 Hypercalcemia | with nephrolithiasis, 20/107 (18.7%) | neonatal/infancy | [PMID:32946683] |
| Short stature / low weight | clinical sign | HP:0004322 Short stature | 3/8 (height below -2 SDS in 4/8) | childhood | [PMID:37510265] |
| Renal tubular acidosis | laboratory abnormality | HP:0001947 Renal tubular acidosis | 4/24 | infancy | [PMID:24630509], [PMID:16010597] |
| Hypertriglyceridaemia | laboratory abnormality | HP:0002155 Hypertriglyceridemia | single case | 4 months | [PMID:40981014] |
| Hyperammonaemia | laboratory abnormality | HP:0001987 Hyperammonemia | single case | 2 months | [PMID:38440183] |

### Diarrhoea, dehydration, hypernatraemia and acidosis

Onset is in the first days of life, after breast or formula feeding. A Turkish series describes "persistent diarrhea, which occurred in all infants during the first two weeks after birth, after they had been breastfed or bottle-fed" [PMID:37510265]. It frames the disease as "frequent, abundant osmotic diarrhea, severe hypernatremic dehydration, and metabolic acidosis, beginning in the neonatal period" [PMID:37510265]. Orphanet describes presentation "within the first week of life with severe life-threatening diarrhea, metabolic acidosis, and hyperosmolar dehydration" [ORPHA:35710]. In Jeddah (24 patients) "All presented with diarrhoea resulted in dehydration." [PMID:24630509]. Severity ranges from the neonatal-lethal to the chronic. In the Turkish series, three of four families had neonatal deaths from diarrhoea, "most likely" undiagnosed GGM [PMID:37510265]. Case reports show extreme values: sodium 174 mEq/L with pH 6.9 and HCO3 6 mmol/L at 4 months [PMID:40981014], 164 mEq/L with hourly watery stools from day 3 [PMID:40386333], and sodium up to 166 mEq/L with acute kidney injury after a concentrated amino-acid formula [PMID:38034445]. Hypernatraemia is the best-quantified laboratory sign but varies by cohort: "Half of the cases presented hypernatremia and abdominal distension." [PMID:32946683] against 7 of 24 (29.2%) in Jeddah, where "Hypernatremia was seen in 7 (29.2%) patients, renal tubular acidosis in 4 patients." [PMID:24630509]. Orphanet gives hypernatraemia as "Frequent (79-30%)" [ORPHA:35710].

Progression after treatment is favourable, but symptoms persist at low level. Five of 24 Jeddah patients had bloating, diarrhoea or abdominal pain during follow-up [PMID:24630509]. In a six-patient cohort aged 0.7-25.8 years, "All but the youngest patient reported regular symptoms, most commonly bloating and diarrhea." [PMID:33433815]

### Growth, weight and development

Wang's review reports weight loss in almost all cases [PMID:32946683]. Orphanet lists failure to thrive and weight loss as very frequent [ORPHA:35710]. Case admissions show severe wasting: 2.2 kg at 4 months (z -7.59) [PMID:40981014] and weight z -5.14, length z -6.8 at 10 months [PMID:38034445]. After treatment, growth is mostly normal but not uniformly. "All but three demonstrated normal weight gain." [PMID:24630509]. In the Turkish series "Three of the eight affected individuals in our study had short stature, and one patient had both low weight and short stature." [PMID:37510265]. The authors say growth retardation may reflect malnutrition from low socioeconomic status, so causation by GGM is not established. In Jeddah, "All had normal development and none had neurological complications secondary to dehydration." [PMID:24630509]. Two of six patients in the dietary cohort were obese by BMI-for-age (>95th percentile), without features of metabolic syndrome [PMID:33433815].

### Renal and calcium phenotypes

Glucosuria is a renal-side feature recorded by OMIM: "almost all patients with glucose/galactose malabsorption show a slight, intermittent glucosuria" [OMIM:606824]. It shows that renal involvement is not absent despite the intestinal origin of the disease. Nephrocalcinosis and stones are the commonest extra-intestinal feature, but frequency varies with ascertainment. Wang found "Twenty cases (18.7%) showed hypercalcaemia or nephrolithiasis." [PMID:32946683]. Jeddah found "Renal stones and nephrocalcinosis were detected in 3 (12.5%) patients at 8 months, 12 months and 7 years, respectively." [PMID:24630509]. Turkish series: "nephrocalcinosis was detected by renal ultrasound in three affected individuals" and renal failure was not documented [PMID:37510265]. Abdullah (8 children): "One child had a renal stone at the first visit, and another was discovered to have one on follow-up." [PMID:8985845]. One of the six patients in the dietary cohort had nephrolithiasis [PMID:33433815]. GARD says "Rarely, affected infants develop kidney stones due to deposits of calcium in the kidneys (nephrocalcinosis)." [GARD:6521]. Orphanet records nephrolithiasis as "Occasional (29-5%)" [ORPHA:35710].

Mechanisms are hypotheses. Two infants with bilateral nephrocalcinosis had high 1,25(OH)2D3, and the authors "hypothesize that the upregulation of epithelial calcium channels (TRPV6) and 1,25(OH)2D3 are possible factors" [PMID:28152538]. In one of those infants the mother had self-medicated with high-dose vitamin D, a confounder [PMID:28152538]. Other reports attribute nephrocalcinosis to renal tubular acidosis: it "could explain the coexistence of nephrocalcinosis" in two children [PMID:16010597]. A 50-day-old girl with a homozygous nonsense variant had proximal tubular dysfunction and nephrocalcinosis, and "most of these abnormalities improve with a glucose-galactose-free diet." [PMID:18288487]. A newborn had severe nephrocalcinosis with hypercalcaemia; her presenting "polyuria" was "later recognised to be severe watery diarrhoea" [PMID:12734749], as was the polyuria mistaken in two infants [PMID:28152538]. This suggests the polyuria count in Wang's review (7 of 107, grouped with haematuria) may include misclassified diarrhoea. That is an inference, not a finding of the source.

### Rarer reported features

Hypertriglyceridaemia: a 4-month-old (homozygous p.Cys292Tyr) had hypertriglyceridaemia, hypercholesterolaemia, hypercalcaemia and medullary nephrocalcinosis; the authors write "As per our literature review, this has not been reported as a feature of CGGM." [PMID:40981014]. Lipids improved by day 4 as sodium fell to 153 mEq/L, and the authors considered hypernatraemia-induced hypertriglyceridaemia. The child died of healthcare-associated infection [PMID:40981014]. Renal tubular acidosis and hyperammonaemia were recorded in the 8-month-old Mexican girl, whose second admission also had anaemia, hypernatraemia (up to 152.8 mmol/L), nephrocalcinosis, hypokalaemia and hypoglycaemia [PMID:38440183]. That was a single case, and no frequency can be given. Other single-case features: acute kidney injury [PMID:38034445], [PMID:41510412]; hypoalbuminaemia and duodenal histology that mimicked immune dysregulation [PMID:40386333]; and fungaemia from parenteral nutrition [PMID:41510412]. Fever is rare in the review (3 of 107, [PMID:32946683]) and Orphanet lists it as very rare (<4-1%) [ORPHA:35710].

### Quality of life

No validated quality-of-life instrument is reported in any card. Burden can only be inferred. Lifelong dietary restriction is the standard of care [PMID:33433815]. A dietitian-guided low-carbohydrate diet "was still a great challenge" [PMID:31415402]. Recurrent symptoms persist in most older patients [PMID:33433815]. Diagnostic delay is common: 51.4% of 107 cases were diagnosed more than 1 month after onset [PMID:32946683], and GARD cites on average more than six years to an accurate diagnosis [GARD:6521].


## 4. Genetic/Molecular Information

### 4.1 Causal gene

| Item | Value | Source |
|---|---|---|
| Symbol / name | *SLC5A1*, "solute carrier family 5 member 1"; prior symbol SGLT1; aliases D22S675, NAGT, SGLT-1 | [HGNC:11036] |
| HGNC / OMIM gene / NCBI Gene | HGNC:11036; MIM 182380; Gene ID 6523 | [HGNC:11036], [GeneID:6523] |
| Ensembl / UniProt | ENSG00000100170; P13866 (SC5A1_HUMAN, 664 aa, reviewed) | [HGNC:11036], [UniProt:P13866] |
| Location | 22q12.3; NC_000022.11:32043260-32113028; 16 exons per NCBI Gene (15 coding exons screened in the GGM literature) | [GeneID:6523], [PMID:10036327] |
| Transcript | MANE Select ENST00000266088.9 / NM_000343.4 | [HGNC:11036] |
| Disease | GGM, MIM 606824 (autosomal recessive); Orphanet 35710 | [UniProt:P13866] |

Note on discrepancies: a review mapped the gene to "22q13.1" [PMID:12139397], whereas HGNC gives 22q12.3; and HGNC's Orphanet field for the gene (119693) differs from the GGM disease code 35710, with the link type unstated [HGNC:11036]. Exon counts also differ between NCBI (16 exons) and the SSCP studies (15 exons) [GeneID:6523] [PMID:10036327].

**Protein function (UniProt).** SLC5A1 is an electrogenic Na(+)-coupled D-glucose/D-galactose symporter with a "Na(+) to sugar coupling ratio of 2:1." [UniProt:P13866], located at the apical cell membrane (multi-pass membrane protein), with KM 1.74 mM for D-glucose and 3.12 mM for D-galactose, inhibited by phlorizin [UniProt:P13866]. NCBI summarises it as "the primary mediator of dietary glucose and galactose uptake from the intestinal lumen." [GeneID:6523]. Suggested GO terms (own suggestion, partly matching UniProt annotations): GO:0005412 glucose:sodium symporter activity, GO:0016324 apical plasma membrane, GO:0031526 brush border membrane, GO:0015757 galactose transmembrane transport. UniProt also records a negated QuickGO annotation (NOT|involved_in) for chloride transmembrane transport (GO:1902476) [UniProt:P13866].

### 4.2 Reported pathogenic variants

Reference transcript NM_000343.4 where HGVS is given. Functional column: T = trafficking defect, X = transport defect, nd = no functional data on the card. Zygosity as reported. Evidence for function is in vitro (Xenopus oocytes, CaCo-2, HEK293T) unless stated.

| Variant (HGVS / protein) | Class | Zygosity; population | Functional effect | ClinVar / gnomAD v4 (exome) | Source |
|---|---|---|---|---|---|
| c.82G>A p.Asp28Asn (D28N) | missense | homozygous, two sisters (OMIM); consanguineous family | loss of function | ClinVar VCV000012907 Pathogenic/Likely pathogenic; gnomAD exome ac 3 | [PMID:2008213], [OMIM:182380], [PMID:8844006], [ClinVar:VCV000012907], [gnomAD:SLC5A1-v4] |
| p.Asp28Gly (c.83A>G) | missense | homozygous; 5-week-old (WES) | UniProt: D->G in GGM | nd | [PMID:41510412], [UniProt:P13866] |
| p.Gly43Arg (c.127G>A) | missense (first in TM0) | homozygous; Turkish | wild-type-like trafficking; transport not measured | gnomAD exome ac 6 (paper says absent) | [PMID:37510265], [gnomAD:SLC5A1-v4] |
| p.Arg63Ter (c.187C>T) | nonsense | not stated | predicted LoF | ClinVar VCV000973540 Pathogenic | [ClinVar:VCV000973540] |
| p.Asn51Ser (c.152A>G) | missense | homozygous with 3 others; Amish | slightly decreased activity (UniProt) | gnomAD exome AF 0.0675 | [PMID:20486940], [UniProt:P13866], [gnomAD:SLC5A1-v4] |
| p.Ala92Val (c.275C>T) | missense | homozygous; Turkish | T (ER retention in CaCo-2) | not in returned gnomAD set | [PMID:37510265] |
| p.Gly89Arg (c.265G>A), p.Gly435Asp (c.1304G>A) | missense | homozygous; Saudi, consanguineous | nd | G89R: gnomAD exome ac 2 (per card) | [PMID:28753187] |
| p.Cys255Trp (c.765C>G), p.Arg379Gln (c.1136G>A) | missense | homozygous; Saudi | nd | C255W exome ac 1; R379Q exome ac 24 | [PMID:28753187], [gnomAD:SLC5A1-v4] |
| p.Arg135Trp + intron 12 splice-donor change | missense + splice | compound het; Japanese | missense: normal trafficking, non-functional; splice: exon 12 skipping or read-through | nd | [PMID:11406349] |
| p.Arg135Gln (c.404G>A) + c.312+5G>A | missense + splice | compound het VUS; nonconsanguineous | nd | VUS per authors | [PMID:40386333] |
| p.Leu147Arg + p.Cys355Ser | missense | compound het | T (ER block; no complex glycosylation) | nd | [PMID:9098004] |
| p.Gly318Arg + p.Ala468Val | missense | compound het; Swiss/Dominican | T; ≤5% of wild-type uptake | G318R exome ac 2; A468V ac 10 | [PMID:10036327], [gnomAD:SLC5A1-v4] |
| p.Ala166Thr; p.Trp276Leu; p.Ala304Val | missense | not stated | ~90% and ~95% activity reduction; A304V impairs trafficking | nd | [UniProt:P13866] |
| deletions 191-664 and 254-664 | truncations | not stated | loss of activity (191-664) | nd | [UniProt:P13866] |
| p.Arg267* (c.799C>T) | nonsense | homozygous; Turkish (founder effect hypothesised) | predicted NMD or truncation to six of fourteen TM domains | not listed in returned gnomAD set | [PMID:37510265], [PMID:18288487], [gnomAD:SLC5A1-v4] |
| p.Cys292Tyr (c875G>A) | missense | homozygous | "pathogenic" per exome report | nd | [PMID:40981014] |
| p.Gln295Arg (c.884A>G) | missense | biallelic; 41-year-old | nd | nd | [PMID:40662130] |
| p.Gln457Arg | missense | homozygous; Northern Sweden founder | X (reaches membrane; cannot translocate sugar) | exome AF 4.04e-5 (ac 59) | [PMID:34485913], [gnomAD:SLC5A1-v4] |
| p.Arg479Thr (c.1436G>C) | missense | Chinese infant | nd | nd | [PMID:31415402] |
| p.Leu556Pro (c.1667T>C) | missense | homozygous; Mexico, consanguineous | nd | ACMG likely pathogenic (PM2); TOPMED 4/264,690, gnomAD 3/140,234 | [PMID:38440183] |
| p.Arg558His (c.1673G>A) | missense | homozygous; Amish | nd | exome AF 3.08e-5 (ac 45) | [PMID:20486940], [gnomAD:SLC5A1-v4] |
| p.Glu589* (c.1765G>T) | nonsense (exon 14) | homozygous; Honduras | removes last 76 C-terminal aa; "not present in population databases" | nd | [PMID:38034445] |
| p.Ala411Thr (c.1231G>A), p.His615Gln (c.1845C>G) | missense | homozygous with N51S, R558H; Amish | nd | exome AF 0.0678 and 0.0676 | [PMID:20486940], [gnomAD:SLC5A1-v4] |
| c.207+2dup | splice (intronic) | two unrelated infants | nd | nd | [PMID:28152538] |
| c.1566del p.Cys522fs | frameshift | not stated | predicted LoF | VCV004730057 Pathogenic | [ClinVar:VCV004730057] |
| c.372+2_372+8delinsCTTATATTAAGG | splice | not stated | nd | VCV003587889 Pathogenic/Likely pathogenic, multiple submitters | [ClinVar:VCV003587889] |
| c.2T>C p.Met1Thr | start-loss | not stated | nd | VCV003587880 Likely pathogenic, single submitter | [ClinVar:VCV003587880] |

Also reported: Arsoy et al. report a compound heterozygous variant without HGVS (abstract only) [PMID:42160565].

### 4.3 Variant spectrum and classification

Reported classes include "missense, nonsense, frame shift, splice site, and promoter mutations" [PMID:12139397]. In Wright's screen, "In 46 patients we have identified the mutations responsible for GGM" [PMID:12139397]. Martin et al. screened 30 further patients [PMID:8563765], and OMIM states they "identified 31 novel mutations of SLC5A1 in 25 families" [OMIM:182380]. HGMD Professional 2021.4 listed 69 variants, "the majority are missense and nonsense, with the remainder consisting of splicing variants and small insertions and deletions" [PMID:37510265]; another report counts "Over 40 variants" [PMID:38034445]. In a 107-case review, 73 had gene testing with 30 mutations found, "23 cases homozygous, and seven heterozygous" [PMID:32946683]; another report states 65.2%-76.7% of reported cases are homozygous [PMID:38440183]. Zygosity therefore leans homozygous, reflecting consanguinity.

**ClinVar (retrieved 2026).** SLC5A1[gene] returns 583 records; 86 pathogenic and 37 likely pathogenic [ClinVar:VCV000012907]. A GGM-tagged query returned 62 records, of which 19 Pathogenic, 21 Likely pathogenic and 3 Pathogenic/Likely pathogenic; the set also contained 7 Benign, 1 Benign/Likely benign, 6 Conflicting and 5 Uncertain significance records, so the filter was not strict. Examples of non-pathogenic classes: c.419G>A (p.Arg140Gln) Uncertain significance [ClinVar:VCV002996199] and c.1400T>C (p.Ile467Thr) with "Conflicting classifications of pathogenicity" [ClinVar:VCV001687332].

**gnomAD v4.** 3,325 SLC5A1 variants; 115 predicted LoF variants with "exome allele count sum 320; genome allele count sum 45" [gnomAD:SLC5A1-v4]. Pathogenic alleles are individually rare (above), consistent with a rare recessive disease. The exception is the Amish-associated N51S/A411T/H615Q set, each at about 6.7% exome frequency [gnomAD:SLC5A1-v4]; the same three-missense haplotype has frequency 6.7% in European-Americans and is associated with lower glucose-tolerance risk, not GGM [PMID:30286918]. Of the four Amish variants, only R558H is rare [gnomAD:SLC5A1-v4]; the retrieved sources do not say which is causal (inference: R558H is the likelier culprit, but this is not stated by the sources). Founder frequency: Q457R is 0.0067 in Västerbotten genomes versus 0.0015 in Sweden and 0.000067 in Europe [PMID:34485913].

### 4.4 Functional consequences

Mechanism is loss of function (in vitro). Trafficking defects: Cys355Ser and Leu147Arg "eliminate the Na+/sugar cotransport by blocking the transfer of SGLT1 protein from the endoplasmic reticulum to the plasma membrane" [PMID:9098004]; G318R/A468V uptakes were "5% or less than that of wild-type" [PMID:10036327]. Contrary examples: Arg135Trp "undergoes normal trafficking to the plasma membrane but is non-functional" [PMID:11406349]; Q457R reaches the plasma membrane and "the positive charge on Q457R prevented the translocation of sugar from the outward-facing to inward-facing conformation" [PMID:34485913]; p.Gly43Arg "displayed processing and plasma membrane localization comparable to wild-type SGLT1" without a transport assay [PMID:37510265]. No dominant-negative evidence appears in the retrieved sources; heterozygotes have reduced jejunal glucose transport (reduced Vmax, normal Km) [PMID:5415683]; in the Swedish pedigree "The parents of GGM patients were healthy, and those able to be tested had normal oral glucose tolerance tests." [PMID:34485913]. Heterozygosity for common reduced-function haplotypes lowers glycaemic risk [PMID:30286918].

### 4.5 Origin, modifiers, epigenetics, chromosomal changes

All reported GGM variants are germline, inherited from carrier parents (e.g. parents heterozygous [PMID:38440183], [PMID:34485913]). In one adult with GGM and an insulinoma, tumour sequencing found no pathogenic mutations in MEN1, RB1, TP53, TSC1, TSC2, YY1, ATRX, DAXX or RHEB, with copy-neutral LOH [PMID:40662130]; this is a single case, not a somatic GGM mechanism. Modifier genes, epigenetic regulation and chromosomal abnormalities are not reported in the retrieved sources. Genotype–phenotype correlation is also not established: some patients improve in carbohydrate tolerance with age by an unclear mechanism [PMID:38034445].


## 5. Environmental Information

**Environmental exposures (toxins, radiation, pollution, occupational).** Not applicable / none reported. GGM is a monogenic recessive disease (OMIM defines it as "a rare autosomal recessive disorder caused by a defect in glucose and galactose transport across the intestinal brush border" [OMIM:606824]), and none of the retrieved sources describes a toxin, radiation, pollution or occupational exposure as causal or modifying.

**Dietary sugars: the only established trigger.** Dietary glucose and galactose (and their precursors such as lactose and starch) are the exposure that unmasks the genetic defect. GGM "results in lifelong, diet-induced diarrhea" [PMID:33433815], and Turk et al. describe a "selective failure to absorb dietary glucose and galactose from the intestine" with "severe diarrhoea and dehydration" that "are usually fatal unless these sugars are eliminated from the diet" [PMID:2008213]. Fructose and xylose are absorbed normally [OMIM:606824]; a fructose-based formula caused no diarrhoea because fructose uses GLUT5/SLC2A5 [PMID:41510412]. Dietary advice for patients lists foods to avoid: "all kinds of milk, butter, yogurt, cheese, and other dairy products; glucose, maltodextrin, corn syrup, lactose, and stevia; sugar (sucrose)" [PMID:31415402], while "special formula without galactose and glucose; fructose, honey; all vegetables; all fruits" are permitted [PMID:31415402]. "A GGM diet is a high-fat and high-protein/low-carbohydrate diet that is rich in fruits and vegetables but limited in dairy and added sugar." [PMID:33433815] Individual thresholds vary: one adult noted that "only excessive glucose intake was associated with diarrhea" [PMID:40662130], and tolerance may improve with age by an unclear mechanism [PMID:33433815].

**Iatrogenic and nutritional modifiers.** Inappropriate formulas worsen disease: an infant given concentrated amino-acid formula developed "severe hypernatremic dehydration with sodium levels up to 166 mEq/L, acute kidney injury, and metabolic acidosis" [PMID:38034445]. Another report notes a mother had "self-medicated with high doses of vitamin D" in an infant with hypercalcaemia and nephrocalcinosis [PMID:28152538]; causality was not established there. Low socioeconomic status was suggested as a possible contributor to growth retardation in Turkish patients [PMID:37510265].

**Infectious agents.** No infectious agent is causal. Infections reported in the retrieved sources are complications of treatment or critical illness: Candida parapsilosis fungemia after two weeks of total parenteral nutrition [PMID:41510412], and one infant who "died due to healthcare-associated infection (HCAI)" [PMID:40981014]. Authors of one report speculate that small intestinal bacterial overgrowth "may have been occurring due to excessive luminal carbohydrate in the context of GGM" [PMID:40386333], i.e. secondary to the sugar load (speculation, not established).


## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

1. **Initiating lesion.** Biallelic loss-of-function variants in *SLC5A1* [HGNC:11036] lead to absent or non-functional SGLT1 protein. In 46 patients with identified mutations, "In 30 patients, the same mutations were on both alleles, and the remaining 16 had different mutations on each allele (compound heterozygotes)." [PMID:12139397] (human genetics; review).
2. **Branch A, trafficking-defective missense variants.** The mutant protein is made and stable but is retained in the endoplasmic reticulum (ER). This results in no SGLT1 at the plasma membrane. "In 22 out of the 23 missense mutations tested in the oocyte expression system, the proteins were translated and were stable in the cell, but did not reach the plasma membrane." [PMID:12139397] (Xenopus oocytes).
3. **Branch B, transport-defective missense variants.** The protein reaches the membrane but cannot translocate sugar. Examples are Q457R [PMID:34485913] and Arg135Trp [PMID:11406349] (oocytes). This leads to the same functional null.
4. **Branch C, truncating variants.** "The nonsense, frame shift, and splice site mutations all produce nonfunctional truncated proteins." [PMID:12139397] This leads to the same functional null.
5. **Convergence.** Every branch results in loss of Na+-dependent glucose and galactose uptake across the enterocyte brush border. Human jejunal biopsy and vesicle data show this directly [PMID:2008213; PMID:3220305; PMID:5009124; PMID:3794908].
6. **Luminal sugar retention.** Unabsorbed dietary glucose and galactose remain in the gut lumen. This follows from step 5 and is inferred. No card measures luminal sugar in GGM directly, although stool reducing substances are positive in cases [PMID:38440183].
7. **Osmotic diarrhoea and colonic fermentation (inferred, not demonstrated for GGM by a mechanistic study).** The retained sugar is presumed to lead to an osmotic load and bacterial fermentation. Supporting data are indirect. In one infant the stool osmotic gap was 247 mOsm/kg, "suggesting diet‐induced diarrhea." [PMID:40386333] A general review links carbohydrate malabsorption to "subsequent bacteria fermentation and increased lactic acid concentration in stools" [PMID:22605972]. A stool pH of 5 was recorded in a GGM case [PMID:38440183].
8. **Fluid and electrolyte loss.** Diarrhoea results in dehydration and hypernatraemia. One neonate had Na 164 mEq/L and a normal-anion-gap acidosis [PMID:40386333]. The natural history is stated as "The consequent severe diarrhoea and dehydration are usually fatal unless these sugars are eliminated from the diet." [PMID:2008213]
9. **Reversal by diet.** Removing glucose and galactose leads to resolution, because the lesion is confined to SGLT1 substrates. Fructose uses GLUT5 and is tolerated (see 6.2.5). Case reports show rapid resolution on glucose-galactose-free milk [PMID:28152538].
10. **Renal glucosuria branch.** Loss of renal SGLT1 leads to a small urinary glucose leak. Most filtered glucose is still reclaimed by SGLT2, so the leak is slight (see 6.2.6).
11. **Nephrocalcinosis branch (hypothesised).** In some patients GGM is accompanied by nephrocalcinosis. Proposed upstream mechanisms are renal tubular acidosis [PMID:16010597] and raised 1,25(OH)2D3 with TRPV6 upregulation [PMID:28152538]. These are association-level hypotheses, not demonstrated causal links.

### 6.2 Detail

**6.2.1 Molecular pathway: Na+/glucose cotransport.** In normal enterocytes "Cellular influx is driven by the transmembrane Na+ electrochemical potential gradient; thereafter the sugar moves to the blood across the basolateral membrane via the facilitated glucose carrier." [PMID:2008213] SGLT1 is "a high-affinity, low-capacity glucose transporter with an apparent 2 Na+:1 sugar coupling stoichiometry" [PMID:34880492]. UniProt gives a Km of 1.74 mM for D-glucose and 3.12 mM for D-galactose [UniProt:P13866]. Basolateral exit is through GLUT2 [PMID:14642859]. "Mutations in SGLT1 cause a major defect in glucose and galactose absorption (glucose-galactose Malabsorption), but mutations in GLUT2 do not appear to disrupt glucose and galactose absorption." [PMID:14642859]

*Incretins (mouse data only).* SGLT1 also acts as a glucose sensor. UniProt describes "triggering the secretion of the incretins GCG and GIP" (by similarity) [UniProt:P13866]. In Sglt1-/- mice "Sglt1(-/-) mice exhibited reduced glucose-triggered GIP and GLP-1 levels." [PMID:22124465] No human GGM card reports incretin measurements. The same mouse study found "SGLT1 was required for upregulation of GLUT2." [PMID:22124465]

*Water and urea.* SGLT1 can "transport water and urea through a channel-like activity that is important for passive water transport in the small intestine" [PMID:34880492]. Whether loss of this activity adds to fluid loss in GGM is not tested in any card (hypothesis only).

**6.2.2 Cellular process: ER retention and trafficking.** Two missense mutants from one compound heterozygote (Cys355Ser, Leu147Arg) were expressed at wild-type-comparable levels but "no complex glycosylation was detected" and "neither mutant protein reached the plasma membrane" [PMID:9098004]. The authors conclude the mutations act "by blocking the transfer of SGLT1 protein from the endoplasmic reticulum to the plasma membrane." [PMID:9098004] G318R and A468V behaved the same way: "Presteady-state current measurements indicated an absence of SGLT1 in the plasma membrane." [PMID:10036327] UniProt annotates A304V as impairing trafficking [UniProt:P13866].

**Contrary evidence: normal trafficking.** The Arg135Trp mutant "undergoes normal trafficking to the plasma membrane but is non-functional" [PMID:11406349]. The Swedish Q457R variant is inserted in the membrane, and the authors attribute the defect to translocation: "the positive charge on Q457R prevented the translocation of sugar from the outward-facing to inward-facing conformation." [PMID:34485913] They state "This is contrary to other GGM cases where missense mutations caused defects in trafficking SGLT1 to the plasma membrane." [PMID:34485913] The trafficking model therefore covers most, not all, missense alleles. UniProt annotates N51S as only slightly decreased in activity [UniProt:P13866].

**6.2.3 Protein dysfunction and structure.** Cryo-EM structures of human SGLT1 are available, solved with a consensus-mutant construct because "wild-type (WT) SGLT1 is unstable and aggregates when extracted in detergent" [PMID:34880492]. Apo SGLT1con was resolved at 3.4 Å [PMID:34880492]. "SGLT1 couples the transport of two Na+ with one glucose." [PMID:34880492] The Na3 site involves Asp204, Ser396, Thr395 and Ser77, and "Mutating these residues individually decreases or abolishes glucose uptake" [PMID:34880492]. Another study places the Na2 site on S392 and S393 of TM8 [PMID:36307403]. A substrate-bound occluded structure shows sugar "caged inside a cavity surrounded by TM1, TM2, TM3, TM6, TM7, and TM10." [PMID:37217492] The inhibitor LX2761 "locks the transporter in an outward-open conformation" [PMID:36307403]. For GGM, "C255W and C355S mutations have been linked to GGM syndrome" [PMID:34880492], "highlighting an important role of disulfide bridges in SGLT1 folding and/or function." [PMID:34880492] That is consistent with C355S being a folding/trafficking mutant [PMID:9098004] and recurrent in unrelated patients [PMID:12139397]. A nonsense variant at 267Arg (loop 5) was reported as complete loss of activity [PMID:18288487].

**6.2.4 Metabolic and biochemical abnormalities.** The brush-border defect has been shown in several human studies. Jejunal vesicles from one patient showed no sodium-gradient stimulation of glucose uptake, which was "only 10% of the mean control value", while sodium/proton exchange was intact [PMID:3220305]. Radioautography of biopsies 2 years apart showed "a persistent reduction in the number of functioning sugar carriers at the microvillar membrane" [PMID:5009124]. Jejunal perfusion with 100 mM glucose or maltose gave no potential-difference change, whereas amino acids gave normal increases, and disaccharidase activities were normal [PMID:3794908]. Blood glucose "remained flat following oral glucose tolerance tests (2 g/kg)" in Swedish patients [PMID:34485913]. One case also had hyperchloraemic metabolic acidosis, hyperammonaemia and hypoglycaemia (69 mg/dl) needing parenteral glucose [PMID:38440183]. These are single-case observations without a demonstrated mechanism.

**6.2.5 Fructose and the GLUT5/GLUT2 route.** Fructose bypasses SGLT1: "passive fructose transport is mediated by a uniporter (GLUT5)" and all three sugars exit the enterocyte via GLUT2 and GLUT5 [PMID:14642859]. OMIM states "In GGM, fructose and xylose are absorbed normally." [OMIM:606824] In mice, GLUT5 is "the primary transporter responsible for facilitative absorption of fructose"; GLUT5-knockout mice showed "no compensatory increases in activity and expression of SGLT1 and other GLUTs." [PMID:26071406] This is mouse evidence for a transporter-separated route, not human GGM data.

**6.2.6 Renal glucosuria branch.** OMIM notes "almost all patients with glucose/galactose malabsorption show a slight, intermittent glucosuria" [OMIM:606824]. A GGM proband had "A partial defect in renal glucose reabsorption" [PMID:5415683]. In Sglt1-/- mice SGLT1 reabsorbed "∼3% of the filtered glucose under normoglycemic conditions" [PMID:22124465]. A review attributes up to 97% of renal reabsorption to SGLT2 [PMID:31081587], which would explain the mild renal phenotype (inferred).

**6.2.7 Tissue damage and nephrocalcinosis.** Two children had GGM, RTA and nephrocalcinosis, and the authors propose RTA "could explain the coexistence of nephrocalcinosis" [PMID:16010597]. Two infants had "bilateral nephrocalcinosis and high levels of 1,25(OH)2D3"; the authors "hypothesize that the upregulation of epithelial calcium channels (TRPV6) and 1,25(OH)2D3 are possible factors" [PMID:28152538]. In one of those infants the mother had self-medicated with high-dose vitamin D, a confounder [PMID:28152538]. A 50-day-old girl with a homozygous nonsense variant had proximal tubular dysfunction and nephrocalcinosis, and "most of these abnormalities improve with a glucose-galactose-free diet." [PMID:18288487] A Mexican infant had nephrocalcinosis on ultrasound and acidosis treated with bicarbonate [PMID:38440183]. Nephrocalcinosis is therefore reported in some, not all, cases. Its prevalence and mechanism are unresolved.

**6.2.8 Immune involvement.** No card shows a primary immune mechanism. A neonate with compound heterozygous VUSs (p.Arg135Gln; c.312+5G>A) had duodenal and colonic inflammation, eosinophils and elevated soluble IL-2 receptor (1820 pg/mL), initially suggesting immune dysregulation, but normal T, B and NK counts, and improved on a carbohydrate-free formula [PMID:40386333]. The authors speculate the inflammation may reflect small intestinal bacterial overgrowth from excess luminal carbohydrate [PMID:40386333].

**6.2.9 Heterozygotes.** Parents are healthy [PMID:34485913], but heterozygotes show "a reduced capacity (V(max)), but a normal affinity (K(m))" for jejunal glucose transport [PMID:5415683].

**6.2.10 Epigenetic, omics and advanced technologies.** No epigenetic data are in the retrieved sources. No transcriptomic, proteomic or metabolomic profiling of GGM tissue is available. HPA RNA data show SLC5A1 tissue-specific expression in intestine (497.5 nTPM) [Ensembl:ENSG00000100170]. Documented technologies are exome-panel sequencing [PMID:38440183], rapid trio whole-genome sequencing [PMID:40386333] and cryo-EM [PMID:34880492].

### 6.3 Upstream versus downstream, and suggested ontology terms

Upstream: *SLC5A1* variants, ER misfolding or failed sugar translocation. Midstream: loss of apical Na+/sugar uptake in enterocytes. Downstream: luminal osmotic load (inferred), diarrhoea, dehydration. Parallel branches: mild glucosuria and variable nephrocalcinosis.

| Item | Suggested term (own suggestion, not from a card) | Role |
|---|---|---|
| GO MF | GO:0005412 D-glucose:sodium symporter activity | lost function |
| GO BP | GO:0015757 galactose transmembrane transport | impaired |
| GO BP | GO:1904659 glucose transmembrane transport | impaired |
| GO BP | GO:0050892 intestinal absorption | impaired |
| GO BP | GO:0035623 renal glucose absorption | minor, mild glucosuria |
| GO BP | GO:0006888 endoplasmic reticulum to Golgi vesicle-mediated transport | blocked for trafficking mutants |
| GO BP | GO:0006833 water transport | hypothesised |
| CL | CL:0000584 enterocyte | primary affected cell |
| CL | CL:0002563 intestinal epithelial cell | broader class |
| CL | CL:0002306 epithelial cell of proximal tubule | renal branch |
| CL | CL:0000164 enteroendocrine cell | incretin sensing (mouse) |


## 7. Anatomical Structures Affected

### 7.1 Organ and system level

**Primary organ: small intestine (digestive system; UBERON:0001007 digestive system, UBERON:0002108 small intestine).** The defect is at the intestinal brush border: "Intestinal biopsies of GGM patients have revealed a specific defect in Na(+)-dependent absorption of glucose in the brush border." [PMID:2008213] UniProt lists tissue specificity as intestine (and endometrial cells) [UniProt:P13866], and the Human Protein Atlas RNA data show intestine as the only tissue listed for SLC5A1 tissue-specific expression (497.5 nTPM) [Ensembl:ENSG00000100170]. A review describes SGLT1 as "predominantly expressed in the small intestine." [PMID:27012770]

**Secondary organ: kidney (urinary system; UBERON:0002113 kidney, UBERON:0001008 urinary system).** Two renal features are reported. The first is mild glucosuria: "almost all patients with glucose/galactose malabsorption show a slight, intermittent glucosuria" [OMIM:606824], and one proband had "A partial defect in renal glucose reabsorption" [PMID:5415683]. UniProt annotates a nonredundant SGLT1 role in the proximal-tubule S3 segment, by similarity only [UniProt:P13866]. The second is nephrocalcinosis in some patients, with RTA or proximal tubular dysfunction in some of them [PMID:16010597; PMID:18288487]. Its frequency is not given in the retrieved sources.

**Colon (UBERON:0001155).** The colon is affected secondarily, not as a site of SGLT1 deficiency, and this is inferred. A review notes that "increased colonic CHO may result in diarrhea" and that colonic microbiota are exposed to glucose [PMID:27012770]. That statement concerns SGLT1 inhibition, not GGM. One neonate had colonic biopsies with inflammation [PMID:40386333]. No card reports SGLT1 expression in the colon.

**Other systems.** Systemic consequences follow from fluid loss: hypernatraemia, acidosis and acute kidney injury have been reported in case reports [PMID:40386333; PMID:28152538]. SGLT1 is also expressed in endometrial epithelial cells according to UniProt, but no GGM phenotype in this tissue is reported in the retrieved sources [UniProt:P13866].

### 7.2 Tissue and cell level

| Tissue / cell | Evidence | Suggested CL term |
|---|---|---|
| Enterocyte of small-intestinal epithelium (brush-border absorptive cell) | UniProt: absorbs glucose/galactose across the apical brush-border membrane of enterocytes [UniProt:P13866] | CL:0000584 enterocyte |
| Intestinal epithelium | biopsy radioautography showed reduced functioning carriers at the microvillar membrane [PMID:5009124] | CL:0002563 intestinal epithelial cell |
| Enteroendocrine cells | glucose sensor role, incretin release, by similarity; mouse GIP/GLP-1 reduced [UniProt:P13866; PMID:22124465] | CL:0000164 enteroendocrine cell |
| Proximal tubule epithelium | S3 role by similarity; proximal tubular dysfunction in one case [UniProt:P13866; PMID:18288487] | CL:0002306 epithelial cell of proximal tubule |

The tissue-level lesion is functional rather than structural. In one patient jejunal disaccharidase activities were normal [PMID:3794908]. Biopsy changes (inflammation, eosinophils, villous attenuation) have been seen in a VUS-genotyped neonate, but were not attributed to a primary immune process [PMID:40386333].

### 7.3 Subcellular level

| Compartment | Relevance | Suggested GO CC term |
|---|---|---|
| Apical plasma membrane / brush border membrane | normal site of SGLT1; UniProt cites GO:0016324 and GO:0031526 annotations [UniProt:P13866] | GO:0016324 apical plasma membrane; GO:0031526 brush border membrane |
| Endoplasmic reticulum | retention of trafficking-defective mutants: mutants "blocking the transfer of SGLT1 protein from the endoplasmic reticulum to the plasma membrane" [PMID:9098004] | GO:0005783 endoplasmic reticulum |
| Plasma membrane (mutant present but non-functional) | Q457R and Arg135Trp reach the membrane [PMID:34485913; PMID:11406349] | GO:0005886 plasma membrane |
| Basolateral membrane | exit route (GLUT2), not primarily affected [PMID:14642859] | GO:0016323 basolateral plasma membrane |

### 7.4 Localisation and lateralisation

Intestinal level: biopsy and perfusion studies sampled the jejunum [PMID:3220305; PMID:3794908; PMID:5415683]; suggested UBERON:0002115 jejunum. The retrieved sources do not give a duodenum-versus-ileum comparison of SGLT1 function in GGM, so segment-level distribution cannot be assigned beyond the small intestine as a whole (also UBERON:0002114 duodenum and UBERON:0002116 ileum for context). Renal level: proximal tubule (S3 segment by similarity only). Nephrocalcinosis site (cortical versus medullary) is not stated in the retrieved sources. Lateralisation: bilateral nephrocalcinosis was reported in two infants [PMID:28152538]; otherwise lateralisation is not applicable, as GGM is a systemic recessive disorder with no side-specific involvement.


## 8. Temporal Development

### Onset

Onset is neonatal and acute, in the first days of feeding. The original molecular report calls GGM "an autosomal recessive disease manifesting within the first weeks of life" [PMID:2008213]. Orphanet lists age of onset as "Infancy, Neonatal" [ORPHA:35710]. Individual reports give specific ages: diarrhoea "within days after birth" in the Swedish pedigree [PMID:34485913]; day of life 3 with hourly watery stools [PMID:40386333]; abdominal distension and diarrhoea from 5 days in a breastfed Mexican infant [PMID:38440183]; "within hours to a few weeks after birth at feeding" [PMID:37510265]. Onset after the first feed implies a dietary trigger. Fasting stops the diarrhoea, and this is the usual diagnostic clue [PMID:38034445] [PMID:41510412].

Diagnosis lags behind onset. In the 107-case review, 55 cases (51.4%) were diagnosed more than 1 month after symptom onset [PMID:32946683]. Median age at diagnosis was 4.5 months in Jeddah [PMID:24630509], and mean age at presentation was 10.6 months in an earlier Saudi series of eight children [PMID:8985845]. GARD states "On average, it can take more than six years to receive an accurate diagnosis." [GARD:6521]. The sources differ widely, which probably reflects era, setting and ascertainment.

### Progression, stages and course

No card describes formal clinical stages, and none is stated here. Untreated, the course is rapid deterioration with dehydration. Turk et al. wrote that "The consequent severe diarrhoea and dehydration are usually fatal unless these sugars are eliminated from the diet." [PMID:2008213]. After dietary correction, diarrhoea ends quickly (for example "immediate and sustained improvement" on a fructose-based formula [PMID:40386333]). The disease remains lifelong: the standard of care is "lifelong restriction of dietary glucose and galactose" and GGM "results in lifelong, diet-induced diarrhea" [PMID:33433815]. The course is therefore a lifelong, diet-dependent state with a neonatal crisis, not a progressive degenerative disease.

Complications appear at variable times. Renal stones and nephrocalcinosis were detected at 8 months, 12 months and 7 years in three Jeddah patients [PMID:24630509], so they can be late as well as neonatal. A 41-year-old woman diagnosed at 4 weeks developed an insulin-secreting neuroendocrine tumour in adulthood [PMID:40662130]. Its relation to GGM is a single-case hypothesis [PMID:40662130]. Long-term sequelae of SGLT1 loss in adulthood are unknown [PMID:40662130].

### Improved tolerance with age (remission pattern)

Carbohydrate tolerance improves with age, although the mechanism is unknown. A 1973 paper is titled "Familial glucose-galactose malabsorption: remission of glucose intolerance." [PMID:4717580]. Only the title was retrieved, with no abstract. OMIM summarises the same work: "Elsas and Lambe (1973) likewise found clinical remission with increased age in severe glucose/galactose malabsorption even though active jejunal glucose transport remained absent." [OMIM:606824]. This is the contrary point a curator should keep. Clinical remission does not mean the transport defect is corrected. Stirling (1972) studied a single patient and found, in biopsies taken 2 years apart, "a persistent reduction in the number of functioning sugar carriers at the microvillar membrane" [PMID:5009124]. In Turkish families, "Eleven affected individuals in our study began to tolerate foods containing carbohydrates as they grew older." and "the speed and extent of recovery vary individually" [PMID:37510265]. Dietary data support this. In six patients aged 0.7-25.8 years, fructose fell from 86.1 to 50.4% of sugar intake with age. Glucose rose from 13.8% to 48.6% of sugar intake, but its absolute amount stayed at the 4th percentile of US consumption [PMID:33433815]. The authors attribute rising intake of these sugars to "an unclear mechanism that requires further investigation" [PMID:33433815]. An adult report is consistent: from adolescence the patient followed a high-fat diet "as only excessive glucose intake was associated with diarrhea" [PMID:40662130]. A Honduran case report also notes that "Improved tolerance to glucose and galactose may be observed in some patients over time, though the mechanism is unclear" [PMID:38034445].

### Critical periods

The neonatal window is critical. Three of four Turkish families had children who died neonatally of diarrhoea, probably undiagnosed GGM [PMID:37510265]. Feeding errors in this period can precipitate crises. A Honduran infant given a concentrated amino-acid formula developed severe hypernatraemic dehydration, sodium up to 166 mEq/L, and acute kidney injury [PMID:38034445]. A neonate's hypernatraemia and diarrhoea "worsened on feeding, whether formula or mother's feed" [PMID:38013540]. Diagnostic delay of more than a month is the second critical period, since it prolongs dehydration and exposure to the renal complications described above.


## 9. Inheritance and Population

### Epidemiology

**Prevalence and incidence are unknown.** Orphanet gives the prevalence class as "Prevalence: Unknown" [ORPHA:35710], and Katz et al. state that true incidence is unknown [PMID:38034445]. Case-count estimates differ, and they use different counting bases:

| Source | Estimate |
|---|---|
| Orphanet | "fewer than 1,000 cases reported worldwide, which is most frequently reported in populations with a high incidence of consanguinity" [ORPHA:35710] |
| Hosnut 2023 | "more than 300 affected individuals of diverse ethnic origins have been reported worldwide, most of whom are born to consanguineous unions" [PMID:37510265] |
| Babcock 2023 | "only approximately 300 cases reported in the literature" [PMID:36422736] |
| Katz 2023 | "there are believed to be between 200 and 300 cases worldwide" [PMID:38034445] |
| Wright 1998 | mutations identified in patients from 33 kindreds [PMID:9815014] |

The most recent pooled review covered 107 cases from reports published 2001-2019 [PMID:32946683]. Prevalence "differs in various populations, with an apparent increase in regions with higher rates of consanguinity, such as in Amish and Arabic populations" [PMID:37510265]. A panel study of 484 patients estimated disease frequencies of "1:2500 to 1:3748000" across ten monosaccharide-disaccharide genes including SLC5A1. The abstract gives no SLC5A1-specific figure, so it cannot be used for GGM [PMID:38682389].

### Genetic inheritance

**Autosomal recessive.** OMIM states that "Occurrence in both sexes, familial incidence (Lindquist et al., 1963; Anderson et al., 1965; Elsas et al., 1970), and instances of parental consanguinity (Lebenthal et al., 1971) support autosomal recessive inheritance" [OMIM:606824]. Elsas et al. concluded that "familial glucose-galactose malabsorption is inherited as an autosomal recessive trait" [PMID:5415683]. In the Swedish pedigree, "parents of cases 9, 15, 16, and 17 were heterozygotes" [PMID:34485913]. Orphanet gives a 25% recurrence risk: "additional children have a 25% chance of inheriting the disease" [ORPHA:35710].

**Genotype classes.** Of 46 patients with identified mutations, "In 30 patients, the same mutations were on both alleles, and the remaining 16 had different mutations on each allele (compound heterozygotes)" [PMID:12139397]. Martin et al. found 31 novel mutations in 25 families, 16 of them homozygous [OMIM:606824]. López-Mejía et al. cite "65.2%–76.7%" of reported CGGM cases as homozygous [PMID:38440183]. In Wang's review, 73 of 107 cases had gene testing: "23 cases homozygous, and seven heterozygous" [PMID:32946683].

**Penetrance and expressivity.** No card gives a penetrance estimate. Expressivity changes with age. Elsas and Lambe reported "clinical remission with increased age in severe glucose/galactose malabsorption even though active jejunal glucose transport remained absent" [OMIM:606824]. In the Turkish cohort, "Eleven affected individuals in our study began to tolerate foods containing carbohydrates as they grew older" [PMID:37510265]. Renal involvement varies: 3 of 24 Jeddah patients (12.5%) had renal stones or nephrocalcinosis [PMID:24630509], as did 3 of 8 evaluated Turkish patients [PMID:37510265]. The retrieved sources give no genotype-phenotype correlation.

**Anticipation and germline mosaicism.** Anticipation is not applicable to a biallelic loss-of-function transporter defect (an inference by the authors of this review). No card reports germline mosaicism, and no data were found.

### Founder effects and consanguinity

- **Old Order Amish.** Xin and Wang studied 33 patients in one pedigree. Four homozygous missense variants (p.N51S, p.A411T, p.R558H, p.H615Q) co-segregated with disease, and the findings "suggest that founder effect of the SLC5A1 mutations associated with the disease in Amish" [PMID:20486940]. "Heterozygosity for the 4 mutations, which were present on a common haplotype, was found in 5% of Amish control alleles" [OMIM:606824]. In gnomAD v4, N51S, A411T and H615Q are common, with exome allele frequencies of about 0.067. R558H is rare, with exome af 3.08e-5 (ac 45) [gnomAD:SLC5A1-v4]. The three-variant haplotype is carried at 6.7% in 5,687 European-American ARIC participants [PMID:30286918]. The retrieved sources do not say which variant is causal, but the frequencies make R558H the likely one (an inference by the authors of this review).
- **Northern Sweden (Q457R).** "The known GGM cases were traced to 4 of the 13 siblings born between 1719 and 1724" [PMID:34485913]. All genotyped patients were homozygous for Q457R. The allele frequency is "0.0067" in Västerbotten genomes, "0.0015" in the general Swedish population and "0.000067" in the general European population [PMID:34485913]. In gnomAD v4 it is exome af 4.04e-5 (ac 59) [gnomAD:SLC5A1-v4]. Orphanet cites a 45-fold higher frequency than other GGM-linked mutations in the general European population [ORPHA:35710]. Lostao et al. conclude: "This explains the high number of GGM cases in this region of Sweden" [PMID:34485913].
- **Turkey.** Four Turkish families (11 affected) came from one city "where people of Arab and Kurdish origin lived densely"; "All sets of parents were first-degree cousins" [PMID:37510265]. "A founder effect may be hypothesized" for p.Arg267*, which two families shared and which had been reported once before in a Turkish patient [PMID:37510265]. Three of the four families had neonatal deaths from diarrhoea, probably undiagnosed cGGM [PMID:37510265].
- **Saudi Arabia.** Al-Suyufi et al. studied 16 unrelated patients "from consanguineous families" and found four homozygous variants (p.G89R, p.G435D, p.C255W, p.R379Q) [PMID:28753187]. In Jeddah, parents were consanguineous in 21 of 24 patients and 9 (37.5%) had affected siblings [PMID:24630509]. Abdullah et al. reported 8 children from 8 families [PMID:8985845].
- **Consanguinity overall.** "Out of 55 cases from Saudi Arabia and Turkey, 43 cases (78.2%) were from consanguineous marriage" [PMID:32946683]. The first Mexican case came from "a small endogamic region in Tabasco". The family was unaware of the consanguinity until a six-generation pedigree confirmed it [PMID:38440183]. The Honduran case's family history was noncontributory, and consanguinity was not stated [PMID:38034445].
- **Recurrent variants.** C355S was "found in unrelated patients" [PMID:12139397].

### Carrier frequency and heterozygote phenotype

Orphanet states that "the frequency of mutation in the general population is less than 1 in 15,000". The excerpt gives no primary source [ORPHA:35710]. In gnomAD v4, 115 predicted loss-of-function SLC5A1 variants have an exome allele-count sum of 320 and a genome sum of 45. The card gives no carrier rate [gnomAD:SLC5A1-v4]. Hosnut et al. report p.Gly43Arg and p.Ala92Val as absent from gnomAD, yet gnomAD v4 lists p.Gly43Arg with exome ac 6 [PMID:37510265; gnomAD:SLC5A1-v4].

Heterozygote phenotype: Elsas et al. found that "Both of her parents and a half sister demonstrated impaired glucose transport", with reduced Vmax and normal Km in three heterozygotes. They concluded that heterozygotes "demonstrate a reduced capacity for glucose transport" [PMID:5415683]. This is human jejunal-biopsy evidence from one family, and the proband's asymptomatic brother had normal accumulation [PMID:5415683]. Swedish parents were healthy with normal oral glucose tolerance tests [PMID:34485913]. Akcan et al. argue that heterozygous carriers of recessive monosaccharide-disaccharide disorders can show clinical manifestations: 44% (37/84) of patients with variants had at least one relevant phenotype, across all genes [PMID:38682389]. Carriers of the common three-missense haplotype have lower 2-h glucose and lower odds of impaired glucose tolerance (OR 0.71; 95% CI 0.59-0.86). This is a population cohort, not a GGM series [PMID:30286918].

### Demographics

Reports come from Amish, Arab (Saudi) and Turkish groups, Northern Sweden, Mexico and Honduras. Sex ratio: the 11 Turkish patients comprised 6 females (54.5%) and 5 males (45.5%) [PMID:37510265]. OMIM notes only "Occurrence in both sexes" [OMIM:606824]. No large series gives a sex ratio. Age: onset is neonatal or infantile [ORPHA:35710]. Symptoms begin "within hours to a few weeks after birth at feeding" [PMID:37510265]. Diagnosis is often late, with a median age at diagnosis of 4.5 months in Jeddah [PMID:24630509]. In Wang's review, 55 cases (51.4%) were diagnosed more than 1 month after symptom onset [PMID:32946683].


## 10. Diagnostics

**Evidence base.** No consensus diagnostic criteria for GGM appear in the retrieved sources. A 107-case review concluded that "The clinical characteristics of CGGM are nonspecific, and the diagnosis method is not conventionally applied." [PMID:32946683] Evidence is human clinical (mostly single cases and small series).

### Clinical and laboratory tests

**Stool tests.** Fecal reducing substances by Clinitest (normal <0.5%) "may suggest carbohydrate malabsorption" [PMID:22605972]. The same review calls a stool pH of 5–6 "indicative but, finally, unreliable" as a screen for sugar malabsorption [PMID:22605972]. In GGM cases stool pH was 4.2 in a Honduran infant [PMID:38034445] and 5 with positive reducing substances in a Mexican infant [PMID:38440183]. In the Honduran case, stool reducing substances and electrolytes "were ordered but canceled by the laboratory", so the result was not available [PMID:38034445]. A neonate with compound heterozygous SLC5A1 VUSs had reducing substances 2+ (0.75 g/dL) [PMID:40386333]. A stool osmotic gap above 50 indicates osmotic and below 50 secretory diarrhoea, and stool chloride excludes congenital chloride diarrhoea [PMID:22605972]. In that GGM neonate the gap was 247 mOsm/kg, "suggesting diet‐induced diarrhea" [PMID:40386333].

**Serum and urine.** Cases show hypernatraemia (Na 164 mEq/L [PMID:40386333]; 174 mEq/L with normal anion gap acidosis, pH 6.9 [PMID:40981014]) and metabolic acidosis. Hypernatraemia occurred in 7/24 (29.2%) Saudi patients, with renal tubular acidosis in 4 [PMID:24630509]. For urine, OMIM records that "almost all patients with glucose/galactose malabsorption show a slight, intermittent glucosuria" [OMIM:606824]. This is supportive, not diagnostic. In the 1970 family study the proband also had "A partial defect in renal glucose reabsorption" [PMID:5415683]. No validated serum or urine biomarker for GGM is in the retrieved sources (not available).

**Imaging.** Renal ultrasound shows nephrocalcinosis: "An abdominal ultrasound showed nephrocalcinosis" at presentation in the Honduran case [PMID:38034445]. Medullary nephrocalcinosis was seen in another infant [PMID:41510412]. It was found in 3 of 24 Saudi patients (12.5%) at 8 months, 12 months and 7 years [PMID:24630509], in 3 of 8 Turkish patients evaluated [PMID:37510265], and hypercalcaemia or nephrolithiasis in 20/107 (18.7%) reviewed cases [PMID:32946683].

### Functional tests

**Fasting and diet trial.** This is the most consistent first step. "Fasting and gene testing are the two most important diagnostic methods." [PMID:32946683] Cessation of diarrhoea on stopping enteral feeds separates diet-induced from electrolyte-transport diarrhoea; the review defines a no-feeding trial of "at least 24 hours" [PMID:29654747]. A case report states "the key to arriving at the diagnosis was resolution of diarrhea with fasting" [PMID:38034445]. Another calls elimination of enteral feeding "A key factor" [PMID:41510412]. A fructose-based or carbohydrate-free formula trial with improvement "supports the diagnosis of carbohydrate malabsorption" [PMID:29654747]. "Total remission of diarrheal symptoms after complete elimination of glucose and galactose from diet can be used for a tentative diagnosis of GGM" [PMID:34737908]. Failure to improve on lactose-free and amino-acid formula is a further clue [PMID:34737908]. Caution: the response is not specific. Parenteral nutrition also stops diarrhoea, and in one infant it was complicated by Candida parapsilosis fungemia [PMID:41510412].

**Breath hydrogen: contradictory evidence.** One infant had abnormal H2 after glucose and galactose but not fructose, and the authors called interval breath H2 "a non-invasive, reliable procedure for detection of monosaccharide malabsorption in infancy" [PMID:7318838]. In contrast, a primary GGM patient had "no increases in breath hydrogen excretion after oral sucrose or glucose", and the authors concluded "The hydrogen breath test is not a reliable mean of diagnosing primary sugar malabsorption in children." [PMID:7259258] Stool incubated with sugars made trace hydrogen in only one of 5 primary sugar-malabsorption patients, attributed to "Altered bacterial metabolism" [PMID:7259258]. Both rest on single GGM patients. A recent case report calls the test "less practical in infants" [PMID:38034445].

**Oral glucose tolerance.** In the Swedish pedigree "blood glucose levels remained flat following oral glucose tolerance tests (2 g/kg)", and tested parents had normal OGTTs [PMID:34485913]. No card gives a standardised protocol.

**In vivo jejunal perfusion / potential difference.** In a 2-year-old girl, 100-mM D-glucose or D-maltose "evoked no significant change in the electrical potential difference", while L-glycine and L-leucine gave normal lumen-negative increases of 4.4 and 3.6 mV [PMID:3794908]. The authors judged the method "simple and reliable" from this one patient, who had no diarrhoea at the time [PMID:3794908]. **Electrophysiology** in the clinical-neurophysiology sense is not applicable.

### Biopsy, histology and transport assays

Histology is generally normal: "No histological or ultrastructural defects are generally observed in these patients at the gut level" [PMID:25782092]. Biopsy can nonetheless mislead. A neonate with GGM had antral, duodenal and colonic inflammation and villous attenuation that initially suggested immune dysregulation, plus low sucrase (20.1 µM/min/g) and maltase (73.5 µM/min/g) [PMID:40386333]. Disaccharidase assays are "often unreliable due to poor sampling or in the setting of inflammation or villus atrophy" [PMID:29654747], and duodenal biopsy was normal in 23/25 children with disaccharidase deficiency [PMID:41877710].

GGM-specific transport assays are historical and research-grade. Jejunal brush-border vesicles from one patient showed no sodium-gradient enhancement of D-glucose uptake, with initial uptake "only 10% of the mean control value", intact Na+/H+ exchange, and the authors suggested vesicle uptake "may well be the optimal diagnostic technique" [PMID:3220305]. A 14C-glucose transport study on jejunal biopsy confirmed GGM in an infant [PMID:7318838]. Plastic-section radioautography of biopsies taken 2 years apart showed "a persistent reduction in the number of functioning sugar carriers at the microvillar membrane" in one patient [PMID:5009124]. Elsas et al. found reduced Vmax with normal Km in the proband's parents and half-sister, whereas an asymptomatic brother's jejunal glucose accumulation was normal [PMID:5415683].

### Genetic testing

Sequencing is now the confirmatory route. DNA sequencing "has greatly improved the diagnostic approach" and enables prenatal diagnosis [PMID:25782092]. For most CDDs whole-coding-region sequencing is needed to find up to 90% of affected alleles [PMID:25782092]. Whole-exome sequencing is "standard of care" when a congenital diarrhoea or enteropathy is unclear, though WES may miss poorly covered genes, large indels, and regulatory, splice or intronic variants, so WGS or RNA-seq may be considered [PMID:29654747]. Reported routes include a 1,485-gene clinical exome panel (homozygous c.1667T>C, p.Leu556Pro, likely pathogenic) [PMID:38440183], clinical exome (homozygous p.Cys292Tyr) [PMID:40981014], and rapid trio WGS with mtDNA analysis, which gave compound heterozygous VUSs (p.Arg135Gln; c.312+5G>A) [PMID:40386333]. In the last case "the patient's phenotype was consistent with GGM", so phenotype and dietary response were needed to interpret VUSs [PMID:40386333]. Of 107 reviewed cases, 73 (68.2%) had gene testing, with 30 SLC5A1 mutations (23 homozygous, 7 heterozygous) [PMID:32946683]. Early sequencing of 28 NICU neonates with recurrent hypernatraemia gave a genetic diagnosis in 7 (25%), including one SLC5A1 case managed with fructose formula [PMID:34802008]. ClinVar holds 583 SLC5A1 records, with ~62 GGM-tagged records, including pathogenic c.82G>A (p.Asp28Asn) [ClinVar:VCV000012907]. Conflicting or uncertain classifications occur, e.g. p.Ile467Thr [ClinVar:VCV001687332]. No card gives a congenital-diarrhoea panel gene list. Sanger segregation in parents and sibling confirmed one case [PMID:38440183].

CMA, karyotype, FISH, repeat-expansion testing and mtDNA analysis: no card reports a role in GGM, and the reported variants are small sequence changes (missense, nonsense, splice, indels) [PMID:37510265], so they are not indicated as first-line tests (inference). **Omics-based diagnostics:** not available.

### Differential diagnosis

| Condition | Distinguishing features in the retrieved sources |
|---|---|
| Congenital lactase deficiency | Normal histology, low or absent lactase on biopsy [PMID:36422736]; brush-border enzyme defects cause diet-induced diarrhoea on carbohydrate formula [PMID:29654747] |
| Sucrase-isomaltase deficiency | Biallelic SI variants; diagnosis by duodenal/jejunal biopsy with disaccharidase assay [PMID:36422736]; biopsy may overcall it (13C sucrose breath test abnormal in 7/21, 33.3%) [PMID:41877710] |
| Congenital chloride diarrhoea (SLC26A3) | Polyhydramnios, hypochloraemic hypokalaemic alkalosis, fecal chloride >90 mmol/L [PMID:29654747] |
| Congenital sodium diarrhoea (SLC9A3/NHE3) | Antenatal onset, high fecal sodium, metabolic acidosis [PMID:36422736; PMID:29654747]; fasting should not stop the output of electrolyte-transport diarrhoea [PMID:29654747] |
| Microvillus inclusion disease | ORS ineffective because of SGLT1 mislocalisation; parenteral nutrition required [PMID:36422736] |
| Enteric anendocrinosis (NEUROG3) | Normal crypt:villus ratio, loss of enteroendocrine cells [PMID:29654747] |
| Tufting enteropathy (EPCAM) | Surface tufts, absent EPCAM immunostaining [PMID:29654747] |
| Fanconi-Bickel syndrome | Not supported by the retrieved sources beyond a mention in a transport review; no discriminating features available |

GGM diarrhoea "ceases on a glucose/galactose-free diet" [PMID:29654747].

### Screening

No newborn screening programme for GGM is described; the neonatal-hypernatraemia sequencing study proposes none [PMID:34802008]. Onset age ≥17.5 days carried 9.0-fold higher risk of a genetic cause [PMID:34802008]. Heterozygotes can have reduced jejunal glucose transport capacity [PMID:5415683], though carriers in a Swedish pedigree were healthy [PMID:34485913]. A 484-patient exome study argued carriers of recessive monosaccharide-disaccharide disorders "can" manifest, contrary to the usual assumption, with 44% (37/84) of mutation-bearing patients having a relevant phenotype, but its SLC5A1-specific figure is not in the abstract [PMID:38682389]. Prenatal diagnosis by PCR of SGLT1 exon 1 with EcoRV digestion for D28N was done in two pregnancies of a consanguineous family [PMID:8844006]. LOINC codes are not suggested.

## 11. Outcome/Prognosis

### Survival and mortality

GGM is fatal if untreated and has a good outcome if diagnosed and treated, but no source here gives a life expectancy or a population mortality rate. Turk et al. state that the diarrhoea and dehydration "are usually fatal unless these sugars are eliminated from the diet" [PMID:2008213]. Seidelmann et al. describe loss-of-function SGLT1 mutations as causing "a rare glucose/galactose malabsorption disorder and neonatal death if untreated" [PMID:30286918]. Orphanet defines GGM as "potentially lethal" [ORPHA:35710]. The best quantitative figure comes from the 107-case literature review (2001-2019): "Two cases (1.9%) died, one needed amputation, and the other 104 cases (97.2%) recovered with fructose formula." [PMID:32946683]. This figure comes from published case reports and series, so it is probably subject to reporting bias, and it counts only those who reached diagnosis. Hidden early deaths are suggested by a Turkish series in which three of four families had children who died neonatally from diarrhoea, "most likely" undiagnosed cGGM [PMID:37510265]. An individual death is reported in a 4-month-old with sodium 174 mEq/L and anuria, who died of healthcare-associated infection [PMID:40981014]. There is no survival analysis or Kaplan-Meier data in the cards. The retrieved sources cannot support a treated-versus-untreated life expectancy beyond the qualitative statements above.

Adult survival is documented only anecdotally. Adults appear in a six-patient dietary cohort (oldest 25.8 years) [PMID:33433815]. A 41-year-old woman diagnosed at 4 weeks had been on a fructose-based diet [PMID:40662130]. A review states that "punctual therapy and precise diagnosis are lifesaving, and the child will be able to grow well into adulthood" [PMID:36673104].

### Morbidity and function

Most treated children have normal growth and development. In 24 Jeddah patients followed for a median of 41.6 months, "All had normal development and none had neurological complications secondary to dehydration." and all but three had normal weight gain [PMID:24630509]. All eight children in an earlier Saudi series "responded clinically to fructose-based formula, and they are thriving at follow-up" [PMID:8985845]. The Saudi cohort of 16 patients led the authors to conclude: "If treated early with elimination of glucose and galactose from the diet, patients usually recover and develop normally." [PMID:28753187]. Individual follow-ups agree: normal milestones in a Mexican girl [PMID:38440183] and weight-for-length above the 97th percentile at 18 months in a Honduran boy [PMID:38034445].

Morbidity is not absent:
- Four of eight followed Turkish children had height below -2 SDS, and one also had weight below -2 SDS [PMID:37510265], though the authors suggest malnutrition from low socioeconomic status as a possible cause.
- Persistent bloating and diarrhoea were reported by all but the youngest of six patients [PMID:33433815], and by 5 of 24 in Jeddah [PMID:24630509].
- The six-patient cohort ate a high-protein, high-fat diet, with two patients obese by BMI-for-age but without metabolic syndrome features. The authors call for monitoring for "complications associated with high-protein intake" [PMID:33433815].
- No card addresses long-term effects of fructose as the main carbohydrate: a review found that "None of the published studies included in this review discussed or specified the side effects of fructose consumption as a primary source of carbohydrates" [PMID:36673104].

No validated quality-of-life or disability measure is reported in any card, so none can be given. Impact can only be inferred from lifelong dietary restriction, residual symptoms and the difficulty of introducing a low-carbohydrate diet, which "was still a great challenge" [PMID:31415402].

### Complications and recovery potential

Renal complications are the main non-intestinal morbidity. Hypercalcaemia or nephrolithiasis occurred in 18.7% (20 of 107) [PMID:32946683]; renal stones and nephrocalcinosis in 12.5% (3 of 24) in Jeddah [PMID:24630509]; nephrocalcinosis in 3 of 8 Turkish patients, with renal failure not documented in any [PMID:37510265]. Hypercalcaemia, nephrocalcinosis and proximal tubular dysfunction improved on a glucose-galactose-free diet in one infant: "most of these abnormalities improve with a glucose-galactose-free diet." [PMID:18288487]. Renal function tests normalised after the second hospitalisation in a Mexican infant [PMID:38440183]. Untreated, "infants may develop nephrolithiasis and nephrocalcinosis from chronic dehydration" [PMID:34737908]. The same report cites a series of five Arab children in which one developed gangrene of both legs needing bilateral amputation because of hypernatraemia and dehydration [PMID:34737908]. This is probably the amputation counted in the 107-case review, but the retrieved sources do not state it.

Other complications arise from management or comorbidity. A 5-week-old on parenteral nutrition, which resolved the diarrhoea immediately, developed Candida parapsilosis fungaemia after two weeks [PMID:41510412]. Acute kidney injury occurred in several presentations [PMID:38034445] [PMID:41510412] [PMID:28152538]. In one adult, an insulin-positive neuroendocrine tumour (1.9 cm, grade 1) caused fasting hypoglycaemia. It was resected, with no recurrence over 5 years [PMID:40662130]. The authors "hypothesize that SGLT-1 might play a role in the plasticity of pancreatic β-cells" [PMID:40662130]. This rests on one case plus mouse data (Sglt1-/- mice with 60% more cells per islet) [PMID:40662130]. Causation is unproven, and the authors say long-term sequelae of SGLT1 loss in adulthood are unknown [PMID:40662130]. Heterozygous carriers of functionally damaging SGLT1 missense variants are not affected and are in fact protected against diet-induced hyperglycaemia [PMID:30286918]. This is population evidence about carriers, not GGM patients.

Recovery potential with treatment is high: 104 of 107 recovered on fructose formula [PMID:32946683]. Clinical tolerance of carbohydrate also improves with age, although the transport defect persists (see Temporal Development).

### Prognostic factors and biomarkers

The only prognostic factor supported is early recognition and treatment: "Early recognition and management of this condition are crucial to prevent consequences of dehydration and death." [PMID:24630509]. Delay is common (51.4% diagnosed more than a month after onset) [PMID:32946683]. Aggravating factors in single cases include hypernatraemic dehydration with a concentrated amino-acid formula [PMID:38034445] and healthcare-associated infection [PMID:40981014]. No card reports a genotype-prognosis correlation or a validated prognostic biomarker, so none can be stated.


## 12. Treatment

**Evidence base.** All GGM treatment evidence is human clinical (case reports, small series, two reviews); no controlled trial is on a card. Treatment is dietary and supportive.

### 12.1 Pharmacotherapy
No disease-modifying or curative drug appears in any retrieved source. Drugs in the retrieved sources are supportive and were given for complications:
- Sodium bicarbonate (7 mEq/kg/d) for hyperchloremic metabolic acidosis, then a citrate solution, in a Mexican infant with nephrocalcinosis; "Renal function tests were normalized after the second hospitalization" [PMID:38440183].
- Parenteral glucose for hypoglycaemia (69 mg/dl) in the same infant [PMID:38440183].

### 12.2 Pharmacogenomics and SGLT1-inhibitor pharmacology
No pharmacogenomic data for GGM are in the retrieved sources. The relevance of SGLT1 inhibitors is mechanistic: they pharmacologically reduce the function that is missing in GGM.
- Meta-analysis of randomised trials: "In patients with T2DM, the risk of diarrhea (risk ratio [RR] 1.42, 95% CI 1.07-1.88) and severe hypoglycemia (RR 5.89, 95% CI 1.41-24.57) were found to be higher with SGLT1/2 inhibitor use compared with SGLT2 inhibitor use." [PMID:35316484]
- Sotagliflozin meta-analysis: "sotagliflozin was found to be a risk factor for diarrhea and volume depletion in T1D patients" [PMID:36225203], and also in T2D.
- Review: "The increased risk of diarrhea and severe hypoglycemia observed only with dual inhibitors is probably related to their action in the gut and brain, respectively." [PMID:35962542]
- Proposed mechanism: "Altered Na(+) homeostasis and increased colonic CHO may result in diarrhea and adverse gastrointestinal effects"; the threshold of inhibition causing intolerability is unclear [PMID:27012770].
- Contrary: in a trial of LX4211 in 299 T2DM patients, "Adverse events with LX4211 were mild to moderate and similar to placebo, including urinary tract infections and gastrointestinal-related events" [PMID:25216510]. A postprandial study found "no evidence of diarrhea with LX4211 treatment" [PMID:23911260]. Partial pharmacological SGLT1 inhibition therefore does not reliably reproduce GGM-like diarrhoea.
- Mizagliflozin, a phase 2 crossover in 9 people with postbariatric hypoglycaemia: "all individual doses of mizagliflozin raised the glucose nadir:" [PMID:42670480]. No GI adverse events are recorded on the card.

No card addresses drug response in SLC5A1 carriers or GGM patients.

### 12.3 Advanced therapeutics, surgery, rehabilitation, experimental
No gene, cell, RNA, targeted or immunotherapy is reported in any retrieved source, and no clinical trial (NCT) is on a card. No surgical or interventional treatment of GGM is on a card, and bowel transplantation is not mentioned. One 41-year-old woman with GGM underwent pancreaticoduodenectomy, but for an insulin-positive neuroendocrine tumour (1.9 cm, grade 1). Hypoglycaemia resolved, with no recurrence over 5 years [PMID:40662130]. The authors only hypothesise a link to SGLT1 loss [PMID:40662130]. Rehabilitation is not applicable.

### 12.4 Supportive care: dietary management
**Principle.** "The standard of care for patients with GGM is lifelong restriction of dietary glucose and galactose." [PMID:33433815] "The most direct and effective treatment for CGGM is avoidance of foods containing glucose and galactose." [PMID:31415402]

**Rationale.** Fructose uses a distinct transporter, "(GLUT5/SLC2A5); therefore, it remains unaffected in CGGM" [PMID:41510412].

**Infant formula.** "During infancy, the primary nutrition is a fructose-based formula, either as a Ross Carbohydrate-Free formula (Abbott Nutrition) with fructose supplementation, or a ready-made formula containing only fructose (Galactomin 19, Nutricia)." [PMID:33433815]
- Galactomin 19 has a "caloric density of 20 kcal/oz (fructose 6.3 g/100 mL, protein 1.9 g/100 mL, and fat 4 g/100 mL)" and "it contained no glucose and lactose, and fructose served as the sole source of carbohydrates" [PMID:31415402].
- Carbohydrate-free bases named: Ross (Abbott) and 3232A (Mead Johnson), with fructose added [PMID:31415402].
- Where no commercial formula was available, a modular oil/fructose/casein formula [PMID:38440183] or a ketogenic formula [PMID:41510412] was used temporarily.

**Foods.** Avoid: "all kinds of milk, butter, yogurt, cheese, and other dairy products; glucose, maltodextrin, corn syrup, lactose, and stevia; sugar (sucrose)" [PMID:31415402]. Permitted: "special formula without galactose and glucose; fructose, honey; all vegetables; all fruits" [PMID:31415402].

**Later diet (six patients aged 0.7-25.8 years, USA, Australia, Brazil and Sweden).** "A GGM diet is a high-fat and high-protein/low-carbohydrate diet that is rich in fruits and vegetables but limited in dairy and added sugar." [PMID:33433815]
- "Fructose consumption, as a proportion of total sugar intake, decreased with age, from 86.1 to 50.4%." Glucose's share rose from 13.8% to 48.6%, yet "the actual amount of glucose consumed remained low, equivalent to 4th percentile of US consumption level" [PMID:33433815].
- Protein was "much greater than the amount necessary to meet the nutrient needs" (Recommended Dietary Allowance), so "Monitoring for complications associated with high-protein intake will be important" [PMID:33433815].
- Tolerance can improve with age: "Eleven affected individuals in our study began to tolerate foods containing carbohydrates as they grew older." [PMID:37510265] The mechanism is unclear [PMID:33433815; PMID:38034445]. One woman switched to a high-fat diet in adolescence, "as only excessive glucose intake was associated with diarrhea" [PMID:40662130].

**Rehydration and parenteral nutrition.** The retrieved sources give no rehydration protocol. In a Saudi series (n=24, median follow-up 41.6 months), "All but three demonstrated normal weight gain" [PMID:24630509]. Concentrating an amino-acid formula for calories "resulted in severe hypernatremic dehydration with sodium levels up to 166 mEq/L, acute kidney injury, and metabolic acidosis" [PMID:38034445]. In another neonate "Higher sodium levels were difficult to manage throughout the course of illness" [PMID:38013540].
- TPN gave "an immediate resolution of diarrhea" in a 5-week-old, but "after two weeks, he developed a fever" and blood cultures grew *Candida parapsilosis* [PMID:41510412]. TPN was stopped for fungemia, and a fructose formula then produced steady weight gain [PMID:41510412].

**Nephrocalcinosis and renal complications.** No dedicated protocol is on a card. Reported measures and observations:
- Dietary correction. In a 50-day-old with proximal tubular dysfunction and nephrocalcinosis, "most of these abnormalities improve with a glucose-galactose-free diet." [PMID:18288487]
- Alkali therapy. Sodium bicarbonate and then citrate were used (see 12.1) [PMID:38440183].
- RTA as a contributor. RTA "could explain the coexistence of nephrocalcinosis in patients with glucose galactose malabsorption" [PMID:16010597].
- Possible calcium-handling contributors. Two infants had "bilateral nephrocalcinosis and high levels of 1,25(OH)2D3", and the authors hypothesise TRPV6 upregulation [PMID:28152538].
- Prevention. "If left untreated, infants may develop nephrolithiasis and nephrocalcinosis from chronic dehydration" [PMID:34737908].

### 12.5 Outcomes and adverse effects
In a systematic review of 107 cases (2001-2019): "Two cases (1.9%) died, one needed amputation, and the other 104 cases (97.2%) recovered with fructose formula." [PMID:32946683] Hypercalcaemia or nephrolithiasis occurred in 20 cases (18.7%), and 55 (51.4%) were diagnosed more than a month after onset [PMID:32946683]. Other results:
- Eight Saudi/Arab children: "All the children responded clinically to fructose-based formula, and they are thriving at follow-up." [PMID:8985845]

Adverse effects of the diet are poorly characterised. A review of fructose in CGGM found "None of the published studies included in this review discussed or specified the side effects of fructose consumption as a primary source of carbohydrates in congenital glucose-galactose malabsorption patients." [PMID:36673104] In the six-patient adult/child cohort, two were obese by BMI-for-age but "did not have documented features of metabolic syndrome" [PMID:33433815]. The main documented treatment-related harm is TPN fungemia. A delay-related harm was bilateral leg amputation after hypernatraemic dehydration in one of five Arab children [PMID:34737908].

### 12.6 Treatment strategy (algorithm assembled from the cases)
1. **Suspect and fast.** Suspect GGM when diarrhoea starts in the first days or weeks and fails to improve on lactose-free, amino-acid or hydrolysed formula [PMID:34737908; PMID:31415402; PMID:41510412]. "A key factor that played in the diagnostic approach for our patient was the elimination of enteral feeding, which resulted in the cessation of diarrhea." [PMID:41510412] In another case "the key to arriving at the diagnosis was resolution of diarrhea with fasting" [PMID:38034445]. A review states "Fasting and gene testing are the two most important diagnostic methods." [PMID:32946683]
2. **Stabilise.** Correct dehydration, hypernatraemia and acidosis; TPN carries line-infection risk.
3. **Fructose-based, glucose/galactose-free formula.** Empirical start is acceptable: "genetic testing was performed and fructose based formula was started which led to improvement in the condition." [PMID:38013540] "Total remission of diarrheal symptoms after complete elimination of glucose and galactose from diet can be used for a tentative diagnosis of GGM" [PMID:34737908].
4. **Confirm genetically** (SLC5A1 sequencing) [PMID:38440183; PMID:38013540].
5. **Stepwise diet advancement with dietitian input.** "At first, low-carbohydrate vegetables and fruits can be added with caution." This still "requires continuing guidance from child nutritionists and dietitians" [PMID:31415402].
6. **Long-term follow-up.** Lifelong restricted diet with individualised tolerance, and monitoring of protein intake [PMID:33433815].

No combination therapy is described; personalisation is by individual tolerance [PMID:37510265].

### 12.7 Suggested NCIT terms (IDs not verified)
| Treatment | NCIT label | NCIT ID |
|---|---|---|
| Fructose-based glucose/galactose-free formula; lifelong restriction | Dietary Intervention / Special Formula | NCIT ID to be assigned |
| Total parenteral nutrition | Parenteral Nutrition | NCIT ID to be assigned |
| Rehydration | Fluid Therapy | NCIT ID to be assigned |
| Sodium bicarbonate / citrate | Sodium Bicarbonate; Citrate | NCIT ID to be assigned |
| Fasting trial | Fasting | NCIT ID to be assigned |


## 13. Prevention

**Primary prevention.** GGM is an autosomal recessive disorder of SGLT1 [PMID:8844006], so no exposure can be avoided and the condition cannot be prevented in a conceived child. The options are reproductive. Orphanet states that in a family with an affected child, "additional children have a 25% chance of inheriting the disease" [ORPHA:35710]. After an infant with p.Cys292Tyr died of healthcare-associated infection, prenatal counselling was given for future pregnancies [PMID:40981014]. Preimplantation genetic diagnosis is not described in any retrieved source (not supported).

**Prenatal diagnosis.** Martin et al. (1996) screened two subsequent pregnancies of a large consanguineous family. They PCR-amplified SGLT1 exon 1 and screened for D28N by EcoRV digestion [PMID:8844006]. "Both children at 2-years of age remain healthy and have had no diarrhoeal symptoms." [PMID:8844006] The authors' claim that molecular techniques "potentially decrease the postnatal morbidity" is prospective, not a demonstrated outcome [PMID:8844006].

**Risk stratification.** Consanguinity is the main marker. In a review of 107 cases, 43 of 55 Saudi and Turkish cases (78.2%) came from consanguineous marriage [PMID:32946683]. In four Turkish families all parents were first-degree cousins [PMID:37510265]. In Mexico a family was unaware of consanguinity until a pedigree was drawn [PMID:38440183]. A founder variant exists in northern Sweden: Q457R allele frequency 0.0067 in Västerbotten against 0.000067 in Europeans [PMID:34485913]. Amish heterozygosity for four variants on a common haplotype was 5% of control alleles [OMIM:606824]. Heterozygotes show reduced jejunal glucose transport [PMID:5415683]; a 484-patient exome study argued that carriers can manifest phenotypes [PMID:38682389]. This conflicts with healthy carrier parents in the Swedish pedigree [PMID:34485913], and no card supports carrier screening for GGM as a programme.

**Newborn screening.** No population programme for GGM appears in the retrieved sources. In 28 sequenced NICU neonates with recurrent hypernatraemia, genetic diagnosis was achieved in 7 (25%), and the authors conclude "Early genetic testing can aid the diagnosis of unexplained recurrent neonatal hypernatremia and improve therapy and outcome." [PMID:34802008] This is targeted testing of symptomatic infants, not screening.

**Secondary prevention (early detection).** Delay is common: 55 of 107 cases (51.4%) were diagnosed more than 1 month after symptom onset [PMID:32946683], and GARD states "On average, it can take more than six years to receive an accurate diagnosis." [GARD:6521] In Turkish families "three of the four families in our study had children who were deceased in the neonatal period due to diarrhea and most likely represented undiagnosed individuals with cGGM" [PMID:37510265]. The aim is to suspect GGM when diarrhoea resolves with fasting [PMID:40386333] and to start fructose-based formula early. Misdirected feeding is harmful: in Honduras a concentrated amino-acid formula was followed by "severe hypernatremic dehydration with sodium levels up to 166 mEq/L, acute kidney injury, and metabolic acidosis" [PMID:38034445].

**Tertiary prevention and dietary avoidance.** "Early recognition and management of this condition are crucial to prevent consequences of dehydration and death." [PMID:24630509] Another series reported gangrene needing bilateral amputation in one of five Arab children after hypernatraemia and dehydration [PMID:34737908]. Fructose-based formula recovered 104 of 107 reviewed cases (97.2%), with 2 deaths [PMID:32946683]. The diet is limited to fructose, absorbed by GLUT5, "lifelong" in one review [PMID:29654747]. In contrast, all 11 affected Turkish individuals tolerated carbohydrate foods as they grew older [PMID:37510265]. Nephrocalcinosis is the main renal complication to watch for (3 of 24 [PMID:24630509]). No card tests a specific preventive therapy or gives a renal ultrasound surveillance schedule. Parenteral nutrition has its own risk: Candida parapsilosis fungemia after two weeks [PMID:41510412].

**Immunization, environmental and public-health interventions, prophylaxis:** not applicable; no card describes them.

## 14. Other Species / Natural Disease

**Taxonomy and orthologues.** Taxon IDs below are suggested from standard taxonomy, not from the retrieved sources. Gene identifiers are from cards where cited.

| Species | NCBI Taxon | Gene / evidence on cards |
|---|---|---|
| Human | 9606 | SGLT1 gene "resides on the distal q arm of chromosome 22" [PMID:2008213] |
| Mouse | 10090 | Slc5a1, alias Sglt1, chromosome 5; [GeneID:20537], [MGI:107678] (card quote: "Official Symbol: Slc5a1 and Name: solute carrier family 5 (sodium/glucose cotransporter), member 1") |
| Zebrafish | 7955 | slc5a1, [GeneID:393654], [ZFIN:ZDB-GENE-040426-1524] (card quote: "Official Symbol: slc5a1 and Name: solute carrier family 5 member 1 [Danio rerio (zebrafish)]") |
| Xenopus laevis | 8355 | SGLT-1L [PMID:11902681] |
| Grass carp (*Ctenopharyngodon idella*) | not given on card | sglt1 [PMID:32062828] |
| Rat | 10116 | No card covers rat Slc5a1; no NCBI Gene ID can be given |

**Breeds.** None. No card mentions breed-specific variants.

**Natural disease and veterinary relevance.** No card reports a naturally occurring SGLT1 deficiency or GGM-like disease in any non-human species. OMIA was not among the cards, so an OMIA search result cannot be reported here. Veterinary relevance is not supported by the cards. The only non-mammalian physiology in the retrieved sources is a grass carp study of sugar transporters (cloning and tissue expression), not a disease report.

**Comparative pathology.** No card describes spontaneous disease in a non-human species. Engineered mouse deficiency reproduces the human syndrome, as covered in Section 15. Sglt1(-/-) mice "developed a glucose-galactose malabsorption syndrome but thrive normally when fed a glucose-galactose-free diet" [PMID:22124465], matching the human dietary response. In the kidney, mouse SGLT1 reabsorbed "∼3% of the filtered glucose under normoglycemic conditions" [PMID:22124465]. In humans, SGLT2 mutations cause familial renal glucosuria instead, and SGLT2 "mediates up to 97% of glucose reabsorption" [PMID:31081587].

**Evolutionary conservation.**
- Fish. Grass carp sglt1 cDNA is 2890 bp, with "an ORF of 658 AAs." The deduced protein "showed high homology between grass carp and other cyprinid fish species" [PMID:32062828]. It is "abundantly expressed in the anterior and mid intestine" [PMID:32062828], consistent with the small-intestinal expression of mammalian SGLT1 [PMID:27012770].
- Xenopus. The Xenopus protein SGLT-1L is not a simple SGLT1 orthologue. It "shares highest amino acid identity with mammalian ST-1 proteins", and embryonic expression was "restricted to the developing pronephric kidney" [PMID:11902681]. So it supports conservation within the SLC5 family, not an intestinal SGLT1 function.
- Xenopus oocytes are used to express human SGLT1, which is an experimental use rather than a natural-disease model (see Section 15) [PMID:2008213].
- Zebrafish: the retrieved sources give the gene record only, with no functional or phenotypic data.

**Transmission and zoonotic potential.** Not applicable: GGM is an inherited autosomal recessive disorder [PMID:2008213].


## 15. Model Organisms

**Model types in the cards.** (1) A mammalian knockout mouse (Sglt1-/-). (2) Heterologous expression of mutant human SGLT1 in Xenopus oocytes and mammalian cells. (3) Pharmacological SGLT1 inhibition in humans, which is a phenocopy of partial loss. No zebrafish, rat or other animal GGM model is on a card.

### Genetic model: Sglt1-/- mouse
Gene records: mouse Slc5a1 [GeneID:20537; MGI:107678]. No allele nomenclature or strain repository entry is in the retrieved sources.

**Phenotype recapitulation.** "It was observed that Sglt1(-/-) mice developed a glucose-galactose malabsorption syndrome but thrive normally when fed a glucose-galactose-free diet." [PMID:22124465] This mirrors the human treatment response (see Section 12). In wild-type mice, "passage of D-glucose across the intestinal BBM was predominantly mediated by SGLT1, independent the glucose load" [PMID:22124465].
- **Renal.** "Whereas glucose is nearly completely reabsorbed by the kidneys in wild-type mice, Sglt1−/− mice lose ∼3% of the filtered glucose in the urine, leading to a urinary d-glucose concentration of ∼20 mmol/L" [PMID:22124465].
- **Incretins.** "Sglt1(-/-) mice exhibited reduced glucose-triggered GIP and GLP-1 levels." [PMID:22124465]
- **Transporter cross-talk.** "SGLT1 was required for upregulation of GLUT2." [PMID:22124465]
- **Islets.** Knockout mice on a glucose-deficient, fat-enriched diet (GDFE), used "to circumvent the glucose-galactose malabsorption syndrome", showed "increased islet sizes and cell numbers" and altered β/α-cell populations. "Glucose stimulation revealed no insulin response in SGLT1-/--GDFE mice while WT-GDFE mice displayed only a minor increase of blood insulin." [PMID:29859847] Pancreatic SGLT1 mRNA "were not affected by the applied diet" [PMID:29859847].

**Models that disagree or are confounded.** The islet study notes "Irregular glucagon responses were observed for both, SGLT1-/--GDFE and WT-GDFE mice", so part of the phenotype is a diet effect [PMID:29859847]. GLP-1 differs between the two mouse studies. Gorboulev et al. found reduced glucose-triggered GLP-1 [PMID:22124465]. The islet study found that "both animal groups showed a sustained release of GLP-1 compared to WT-SC controls", also in diet-matched wild types [PMID:29859847]. Whether the GLP-1 difference reflects genotype, diet or protocol cannot be resolved from the retrieved sources.

**SGLT1/2 double knockout.** The only card evidence is a review statement: "Of note, SGLT1/2 double knockout mice completely lack renal glucose reabsorption." [PMID:31081587] "SGLT2 knockout or treatment with SGLT2 selective inhibitors only causes a fractional glucose excretion in the magnitude of ∼60%, an effect mediated by up-regulation of renal SGLT1." [PMID:31081587] The primary DKO study is not on a card.

**Fructose pathway (therapy-relevant).** GLUT5-KO mice "exhibited no facilitative fructose transport and no compensatory increases in activity and expression of SGLT1 and other GLUTs" [PMID:26071406]. This is consistent with a separate fructose route, which is the basis of the human formula.

### Cellular in vitro models
- Human GGM family: a missense variant "results in a complete loss of Na(+)-dependent glucose transport in Xenopus oocytes injected with this complementary RNA" [PMID:2008213].
- Compound heterozygous G318R/A468V: uptake "5% or less than that of wild-type", with "an absence of SGLT1 in the plasma membrane", indicating a trafficking defect [PMID:10036327].
- Mutation screening in 30 patients used "a heterologous expression system" to "link the mutations to the phenotype" [PMID:8563765].
- In CaCo-2 and HEK293T cells, p.Ala92Val did not reach the plasma membrane, but "The p.Gly43Arg variant, however, displayed processing and plasma membrane localization comparable to wild-type SGLT1" [PMID:37510265]. Transport was not measured for p.Gly43Arg [PMID:37510265].

### Pharmacological (induced) models
SGLT1 inhibitors mimic partial loss of function. Canagliflozin has an SGLT1 IC50 of 663 nM [PMID:27012770]. Intestinal inhibition "lowers and delays the glucose excursion following CHO ingestion and augments glucagon-like peptide-1 (GLP-1) and peptide YY (PYY) secretion" [PMID:27012770]. Dual SGLT1/2 inhibitors raise diarrhoea risk (RR 1.42) [PMID:35316484], although a LX4211 trial reported "no evidence of diarrhea" [PMID:23911260] (see Section 12.2). These are human drug studies, not experimental disease models.

### Limitations and applications
- Mouse GGM is diet-dependent, and GDFE chow changes islet and incretin readouts independently of genotype [PMID:29859847].
- The mouse kidney loses about 3% of filtered glucose [PMID:22124465]. The human renal phenotype (nephrocalcinosis, tubular dysfunction) is not shown in the mouse cards.
- Xenopus oocyte data show transport loss but not intestinal physiology.
- Applications in the retrieved sources: dissecting intestinal glucose absorption and GLUT2 regulation, incretin and islet biology, variant functional classification (trafficking vs transport), and SGLT1-inhibitor safety pharmacology.
- A human insulinoma case in an adult with GGM led the authors to hypothesise that SGLT-1 loss affects β-cell plasticity, citing the mouse finding of "a 60% higher number of cells per islet" [PMID:40662130]. This is a single-case hypothesis.

**Resources.** NCBI Gene and MGI records for mouse Slc5a1 [GeneID:20537; MGI:107678], and the ZFIN/NCBI record for zebrafish [GeneID:393654]. No other resources (such as IMPC or JAX strain entries) are in the retrieved sources.


## Open Questions

These gaps were reported by the section writers or remained open from the plan. Each marks an evidence gap in the retrieved literature, not a settled negative.

1. **Epidemiology.** There is no population-based prevalence or incidence estimate. Orphanet lists prevalence as "Unknown" [ORPHA:35710], and case-count estimates range from about 300 to fewer than 1,000. No SLC5A1-specific carrier frequency is published apart from per-variant gnomAD allele counts and an unsourced Orphanet figure of less than 1 in 15,000. Sex ratio and age distribution are available only from small series.
2. **Penetrance and the heterozygote phenotype.** No study quantifies penetrance. Evidence on carriers conflicts: one family showed reduced jejunal glucose transport in heterozygotes (Elsas 1970), whereas carriers in the Swedish Q457R pedigree were healthy. The common N51S/A411T/H615Q haplotype is associated with better glucose tolerance in the general population (ARIC), not with disease.
3. **Variant data.** Most published variants lack ClinVar classifications, gnomAD frequencies or full HGVS nomenclature. Several discrepancies are unresolved:
   - chromosomal locus: 22q13.1 in Wright 2002 versus 22q12.3 in HGNC;
   - p.Gly43Arg: reported absent from gnomAD by Hosnut 2023, but present in gnomAD v4;
   - the landmark Turk 1991 variant: reported as D28N in one source and D28G in another.
4. **Mechanism of diarrhoea and of age-related tolerance.** None of the retrieved GGM-specific sources directly demonstrates osmotic diarrhoea or colonic fermentation; in this report that step is inferred. It is unknown why carbohydrate tolerance improves with age while the jejunal transport defect persists.
5. **Renal involvement.** Nephrocalcinosis and nephrolithiasis are frequent, but their mechanism is unproven. Competing hypotheses are renal tubular acidosis and raised 1,25(OH)2D3 with TRPV6 involvement. No surveillance or management protocol has been evaluated. Human renal SGLT1 function is inferred mainly from mouse data, in which about 3% of filtered glucose is reabsorbed by SGLT1.
6. **Long-term outcomes and quality of life.** There are no adult cohorts, survival analyses, life-expectancy data, or validated quality-of-life or disability measurements. The long-term effects of lifelong high-fructose, high-fat and high-protein diets are unknown. Adult reports are anecdotal; they include one patient with an insulinoma, where a link to SGLT1 in pancreatic islets is only hypothesised.
7. **Diagnostics.** There are no consensus diagnostic criteria. Breath hydrogen testing has contradictory single-patient evidence. No newborn screening programme, preimplantation genetic diagnosis or cascade-testing report specific to SLC5A1 was found.
8. **Therapy.** No disease-modifying, gene, RNA or cell therapy has been reported, and no ClinicalTrials.gov study specific to GGM was found. No rehydration protocol has been formally evaluated. Pharmacogenomic interactions between SLC5A1 variants and SGLT1 inhibitors (for example sotagliflozin) have not been studied.
9. **Omics, epigenetics and models.** No epigenetic, transcriptomic, proteomic, metabolomic or single-cell data on GGM were found. No naturally occurring animal disease was found in OMIA. No rat, zebrafish or humanised GGM model, and no primary SGLT1/2 double-knockout study, was retrieved.
10. **Immune mimicry.** One neonate carrying SLC5A1 variants of uncertain significance presented with features resembling immune dysregulation (Eroglu 2025). Whether intestinal inflammation is a recurrent feature of GGM is unknown.


## References

- OMIM:606824 OMIM n.d. (current OMIM entry). OMIM entries #606824 (GLUCOSE/GALACTOSE MALABSORPTION; GGM) and *182380 (SLC5A1) - search-result excerpts https://omim.org/entry/606824 evidence: citations/omim-606824-ggm.md
- HGNC:11036 HGNC (HUGO Gene Nomenclature Committee) 2023 (date_modified 2023-01-20). HGNC:11036 SLC5A1 (solute carrier family 5 member 1) - HGNC record (search-service JSON) https://rest.genenames.org/fetch/symbol/SLC5A1 evidence: citations/hgnc-11036-slc5a1.md
- PMID:2008213 Turk et al. 1991. Glucose/galactose malabsorption caused by a defect in the Na+/glucose cotransporter. https://pubmed.ncbi.nlm.nih.gov/2008213/ evidence: citations/turk-1991-glucose-galactose-malabsorption-defect.md
- PMID:32946683 Wang et al. 2020. Literature review on congenital glucose-galactose malabsorption from 2001 to 2019. https://pubmed.ncbi.nlm.nih.gov/32946683/ evidence: citations/wang-2020-literature-review-congenital.md
- PMID:37510265 Hosnut et al. 2023. SLC5A1 Variants in Turkish Patients with Congenital Glucose-Galactose Malabsorption. https://pmc.ncbi.nlm.nih.gov/articles/PMC10379334/ evidence: citations/hosnut-2023-slc5a1-turkish-variants.md
- ORPHA:35710  2026. Glucose-galactose malabsorption (Orphanet ORPHA:35710) https://www.orpha.net/en/disease/detail/35710 evidence: citations/orphanet-2026-glucose-galactose-malabsorption-orpha35710.md
- PMID:20486940 Xin B, Wang H 2011. Multiple sequence variations in SLC5A1 gene are associated with glucose-galactose malabsorption in a large cohort of Old Order Amish https://pubmed.ncbi.nlm.nih.gov/20486940/ evidence: citations/xin-2011-amish-slc5a1-variants.md
- PMID:34485913 Lostao et al. 2021. The Molecular Basis of Glucose Galactose Malabsorption in a Large Swedish Pedigree. https://pubmed.ncbi.nlm.nih.gov/34485913/ evidence: citations/lostao-2021-swedish-pedigree-q457r.md
- PMID:12139397 Wright et al. 2002. Molecular basis for glucose-galactose malabsorption. https://pubmed.ncbi.nlm.nih.gov/12139397/ evidence: citations/wright-2002-molecular-basis-ggm.md
- PMID:11406349 Kasahara et al. 2001. A missense mutation in the Na(+)/glucose cotransporter gene SGLT1 in a patient with congenital glucose-galactose malabsorption: normal trafficking but inactivation of the mutant protein. https://pubmed.ncbi.nlm.nih.gov/11406349/ evidence: citations/kasahara-2001-normal-trafficking-sglt1.md
- PMID:34880492 Han et al. 2022. Structure and mechanism of the SGLT family of glucose transporters. https://pubmed.ncbi.nlm.nih.gov/34880492/ evidence: citations/han-2022-structure-mechanism-sglt-family.md
- PMID:36307403 Niu et al. 2022. Structural mechanism of SGLT1 inhibitors. https://pubmed.ncbi.nlm.nih.gov/36307403/ evidence: citations/niu-2022-structural-mechanism-sglt1-inhibitors.md
- PMID:3220305 Booth et al. 1988. Glucose-galactose malabsorption: demonstration of specific jejunal brush border membrane defect. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=3220305&retmode=xml evidence: citations/booth-1988-jejunal-brush-border-ggm.md
- PMID:14642859 Wright et al. 2003. Intestinal absorption in health and disease--sugars. https://pubmed.ncbi.nlm.nih.gov/14642859/ evidence: citations/wright-2003-intestinal-absorption-sugars.md
- PMID:24630509 Saadah et al. 2014. Congenital glucose-galactose malabsorption: a descriptive study of clinical characteristics and outcome from Western Saudi Arabia. https://pubmed.ncbi.nlm.nih.gov/24630509/ evidence: citations/saadah-2014-congenital-glucose-galactose.md
- PMID:33433815 Chan et al. 2021. Long-Term Dietary Changes in Subjects with Glucose Galactose Malabsorption Secondary to Biallelic Mutations of SLC5A1. https://pubmed.ncbi.nlm.nih.gov/33433815/ evidence: citations/chan-2021-long-term-dietary-changes.md
- PMID:5009124 Stirling et al. 1972. Quantitative radioautography of sugar transport in intestinal biopsies from normal humans and a patient with glucose-galactose malabsorption. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=5009124&retmode=xml evidence: citations/stirling-1972-radioautography-sugar-transport-ggm.md
- PMID:29654747 Thiagarajah et al. 2018. Advances in Evaluation of Chronic Diarrhea in Infants https://pmc.ncbi.nlm.nih.gov/articles/PMC6044208/ evidence: citations/thiagarajah-2018-evaluation-chronic-diarrhea.md
- PMID:8844006 Martín et al. 1996. Prenatal identification of a heterozygous status in two fetuses at risk for glucose-galactose malabsorption. https://pubmed.ncbi.nlm.nih.gov/8844006/ evidence: citations/martin-1996-prenatal-screening-ggm.md
- PMID:22124465 Gorboulev et al. 2012. Na(+)-D-glucose cotransporter SGLT1 is pivotal for intestinal glucose absorption and glucose-dependent incretin secretion. https://pubmed.ncbi.nlm.nih.gov/22124465/ evidence: citations/gorboulev-2012-sglt1-pivotal.md
- PMID:35316484 Teo et al. 2022. Effects of Sodium/Glucose Cotransporter 2 (SGLT2) Inhibitors and Combined SGLT1/2 Inhibitors on Cardiovascular, Metabolic, Renal, and Safety Outcomes in Patients with Diabetes: A Network Meta-Analysis of 111 Randomized Controlled Trials. https://pubmed.ncbi.nlm.nih.gov/35316484/ evidence: citations/sglt12-vs-sglt2-meta.md
- MONDO:0011731 MONDO n.d. (current MONDO release). MONDO:0011731 glucose-galactose malabsorption - label, description, synonyms and cross-references (EBI OLS) https://www.ebi.ac.uk/ols4/api/search?q=glucose-galactose%20malabsorption&ontology=mondo&rows=1 evidence: citations/mondo-0011731-ggm.md
- MeSH:C562602 NLM MeSH; NCBI MedGen; NIH GARD MeSH record lastUpdated 2013-10-24; MedGen and GARD undated. Glucose-galactose malabsorption vocabulary records: MeSH C562602, MedGen C0268186 (UID 78647), GARD 6521 https://id.nlm.nih.gov/mesh/C562602.json ; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=medgen&id=78647&retmode=json ; https://rarediseases.info.nih.gov/diseases/6521/congenital-glucose-galactose-malabsorption evidence: citations/mesh-medgen-gard-ggm-vocabulary.md
- GARD:6521 Orphanet n.d. (current Orphanet release). Orphanet: Glucose-galactose malabsorption (ORPHA:35710) with Orphadata cross-references https://www.orpha.net/en/disease/detail/35710 evidence: citations/orphanet-35710-ggm.md
- MedGen:C0268186 NLM MeSH; NCBI MedGen; NIH GARD MeSH record lastUpdated 2013-10-24; MedGen and GARD undated. Glucose-galactose malabsorption vocabulary records: MeSH C562602, MedGen C0268186 (UID 78647), GARD 6521 https://id.nlm.nih.gov/mesh/C562602.json ; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=medgen&id=78647&retmode=json ; https://rarediseases.info.nih.gov/diseases/6521/congenital-glucose-galactose-malabsorption evidence: citations/mesh-medgen-gard-ggm-vocabulary.md
- PMID:38440183 López-Mejía et al. 2024. Importance of genetic sequencing studies in managing chronic neonatal diarrhea: a case report of a novel variant in the glucose-galactose transporter SLC5A1. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMC10909829&retmode=xml evidence: citations/lopez-mejia-2024-novel-slc5a1-mexico.md
- PMID:5415683 Elsas et al. 1970. Renal and intestinal hexose transport in familial glucose-galactose malabsorption. https://pubmed.ncbi.nlm.nih.gov/5415683/ evidence: citations/elsas-1970-renal-intestinal-hexose.md
- PMID:40386333 Eroglu et al. 2025. Carbohydrate malabsorption mimicking immune dysregulation: A histological challenge. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMC12078038&retmode=xml evidence: citations/eroglu-2025-carbohydrate-malabsorption-immune.md
- PMID:38034445 Katz et al. 2023. Novel Mutation in the SLC5A1 Gene Causing Glucose-Galactose Malabsorption: First Confirmed Case From Central America. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMC10684165&retmode=xml evidence: citations/katz-2023-novel-slc5a1-central-america.md
- PMID:41510412 Muralidharan Hema et al. 2025. A Rare Case of Congenital Glucose Galactose Malabsorption Due to SLC5A1 Mutation. https://pubmed.ncbi.nlm.nih.gov/41510412/ evidence: citations/muralidharan-2025-rare-case-congenital.md
- PMID:40662130 Prinzi et al. 2025. A new link between insulinoma and congenital glucose-galactose malabsorption. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMC12257603&retmode=xml evidence: citations/prinzi-2025-insulinoma-congenital-ggm.md
- PMID:30286918 Seidelmann et al. 2018. Genetic Variants in SGLT1, Glucose Tolerance, and Cardiometabolic Risk. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6403489&retmode=xml evidence: citations/seidelmann-2018-genetic-variants-sglt1.md
- PMID:8985845 Abdullah et al. 1996. Congenital glucose-galactose malabsorption in Arab children. https://pubmed.ncbi.nlm.nih.gov/8985845/ evidence: citations/abdullah-1996-congenital-glucose-galactose.md
- PMID:16010597 El-Naggar et al. 2005. Nephrocalcinosis in glucose-galactose malabsorption, association with renal tubular acidosis. https://pubmed.ncbi.nlm.nih.gov/16010597/ evidence: citations/el-naggar-2005-nephrocalcinosis-glucose-galactose.md
- PMID:40981014 Goel et al. 2025. Congenital Glucose-Galactose Malabsorption Presenting as Hypertriglyceridemia and Medullary Nephrocalcinosis. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMC12452469&retmode=xml evidence: citations/goel-2025-ggm-hypertriglyceridemia-nephrocalcinosis.md
- PMID:28152538 Fiscaletti Melissa et al. 2017. Two Cases of Mistaken Polyuria and Nephrocalcinosis in Infants with Glucose-Galactose Malabsorption: A Possible Role of 1,25(OH)2D3 . https://pubmed.ncbi.nlm.nih.gov/28152538/ evidence: citations/fiscaletti-2017-two-cases-mistaken.md
- PMID:18288487 Soylu et al. 2008. Nephrocalcinosis in glucose-galactose malabsorption: nephrocalcinosis and proximal tubular dysfunction in a young infant with a novel mutation of SGLT1. https://pubmed.ncbi.nlm.nih.gov/18288487/ evidence: citations/soylu-2008-nephrocalcinosis-glucose-galactose.md
- PMID:12734749 Pahari et al. 2003. Neonatal nephrocalcinosis in association with glucose-galactose malabsorption. https://pubmed.ncbi.nlm.nih.gov/12734749/ evidence: citations/pahari-2003-neonatal-nephrocalcinosis.md
- PMID:31415402 Ma Ming et al. 2019. Nutrition management of congenital glucose-galactose malabsorption: Case report of a Chinese infant. https://pubmed.ncbi.nlm.nih.gov/31415402/ evidence: citations/ma-2019-nutrition-management-congenital.md
- GeneID:6523 NCBI Gene (E-utilities esummary) 2026 (annotation release RS_2026_11). NCBI Gene 6523 SLC5A1, solute carrier family 5 member 1 (Gene database esummary, RefSeq summary) https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=6523&retmode=json evidence: citations/ncbi-gene-6523-slc5a1.md
- UniProt:P13866 UniProt Consortium; QuickGO (EMBL-EBI) 2026 (UniProt entry version 229, 04-NOV-2026). UniProtKB/Swiss-Prot P13866 (SC5A1_HUMAN), Sodium/glucose cotransporter 1 (SLC5A1): flat-file excerpt with QuickGO annotation list https://rest.uniprot.org/uniprotkb/P13866.txt ; https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P13866&limit=100 evidence: citations/uniprot-p13866-sglt1.md
- PMID:10036327 Lam et al. 1999. Missense mutations in SGLT1 cause glucose-galactose malabsorption by trafficking defects. https://pubmed.ncbi.nlm.nih.gov/10036327/ evidence: citations/lam-1999-missense-sglt1-trafficking.md
- OMIM:182380 OMIM n.d. (current OMIM entry). OMIM entries #606824 (GLUCOSE/GALACTOSE MALABSORPTION; GGM) and *182380 (SLC5A1) - search-result excerpts https://omim.org/entry/606824 evidence: citations/omim-606824-ggm.md
- ClinVar:VCV000012907 NCBI ClinVar 2026. ClinVar: SLC5A1 variants classified for congenital glucose-galactose malabsorption (esearch counts and esummary records) https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=SLC5A1[gene] AND (pathogenic[clinsig] OR likely_pathogenic[clinsig]) AND "glucose-galactose malabsorption"[dis] evidence: citations/clinvar-slc5a1-ggm-variants.md
- gnomAD:SLC5A1-v4  2024. gnomAD v4 SLC5A1 variant summary (gnomad_r4) https://gnomad.broadinstitute.org/api evidence: citations/gnomad-2024-slc5a1-variant-summary.md
- ClinVar:VCV000973540 NCBI ClinVar 2026. ClinVar: SLC5A1 variants classified for congenital glucose-galactose malabsorption (esearch counts and esummary records) https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=SLC5A1[gene] AND (pathogenic[clinsig] OR likely_pathogenic[clinsig]) AND "glucose-galactose malabsorption"[dis] evidence: citations/clinvar-slc5a1-ggm-variants.md
- PMID:28753187 Al-Suyufi et al. 2018. SLC5A1 Mutations in Saudi Arabian Patients With Congenital Glucose-Galactose Malabsorption. https://pubmed.ncbi.nlm.nih.gov/28753187/ evidence: citations/al-suyufi-2018-slc5a1-saudi.md
- PMID:9098004 Martín et al. 1997. Compound missense mutations in the sodium/D-glucose cotransporter result in trafficking defects. https://pubmed.ncbi.nlm.nih.gov/9098004/ evidence: citations/martin-1997-compound-missense-sglt1.md
- ClinVar:VCV004730057 NCBI ClinVar 2026. ClinVar: SLC5A1 variants classified for congenital glucose-galactose malabsorption (esearch counts and esummary records) https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=SLC5A1[gene] AND (pathogenic[clinsig] OR likely_pathogenic[clinsig]) AND "glucose-galactose malabsorption"[dis] evidence: citations/clinvar-slc5a1-ggm-variants.md
- ClinVar:VCV003587889 NCBI ClinVar 2026. ClinVar: SLC5A1 variants classified for congenital glucose-galactose malabsorption (esearch counts and esummary records) https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=SLC5A1[gene] AND (pathogenic[clinsig] OR likely_pathogenic[clinsig]) AND "glucose-galactose malabsorption"[dis] evidence: citations/clinvar-slc5a1-ggm-variants.md
- ClinVar:VCV003587880 NCBI ClinVar 2026. ClinVar: SLC5A1 variants classified for congenital glucose-galactose malabsorption (esearch counts and esummary records) https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=SLC5A1[gene] AND (pathogenic[clinsig] OR likely_pathogenic[clinsig]) AND "glucose-galactose malabsorption"[dis] evidence: citations/clinvar-slc5a1-ggm-variants.md
- PMID:42160565 Arsoy et al. 2026. Congenital glucose-galactose malabsorption due to SLC5A1 mutation: A case of hypernatraemic dehydration. https://www.jpma.org.pk/index.php/public_html/article/view/22994 evidence: citations/arsoy-2026-slc5a1-hypernatraemic-dehydration.md
- PMID:8563765 Martin et al. 1996. Defects in Na+/glucose cotransporter (SGLT1) trafficking and function cause glucose-galactose malabsorption. https://pubmed.ncbi.nlm.nih.gov/8563765/ evidence: citations/martin-1996-defects-sglt1-trafficking.md
- ClinVar:VCV002996199 NCBI ClinVar 2026. ClinVar: SLC5A1 variants classified for congenital glucose-galactose malabsorption (esearch counts and esummary records) https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=SLC5A1[gene] AND (pathogenic[clinsig] OR likely_pathogenic[clinsig]) AND "glucose-galactose malabsorption"[dis] evidence: citations/clinvar-slc5a1-ggm-variants.md
- ClinVar:VCV001687332 NCBI ClinVar 2026. ClinVar: SLC5A1 variants classified for congenital glucose-galactose malabsorption (esearch counts and esummary records) https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=SLC5A1[gene] AND (pathogenic[clinsig] OR likely_pathogenic[clinsig]) AND "glucose-galactose malabsorption"[dis] evidence: citations/clinvar-slc5a1-ggm-variants.md
- PMID:3794908 Igarashi et al. 1986. Diagnosis of congenital glucose-galactose malabsorption by measuring sugar- and amino acid-evoked potential differences in jejunum in vivo. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=3794908&retmode=xml evidence: citations/igarashi-1986-jejunal-potential-difference-ggm.md
- PMID:22605972 Terrin et al. 2012. Congenital diarrheal disorders: an updated diagnostic approach https://pmc.ncbi.nlm.nih.gov/articles/PMC3344208/ evidence: citations/terrin-2012-congenital-diarrheal-disorders.md
- PMID:37217492 Cui et al. 2023. Structures of human SGLT in the occluded state reveal conformational changes during sugar transport. https://pubmed.ncbi.nlm.nih.gov/37217492/ evidence: citations/cui-2023-structures-human-sglt-occluded.md
- PMID:26071406 Patel et al. 2015. Transport, metabolism, and endosomal trafficking-dependent regulation of intestinal fructose absorption. https://pubmed.ncbi.nlm.nih.gov/26071406/ evidence: citations/patel-2015-fructose-absorption-glut5.md
- PMID:31081587 Dominguez Rieg Jessica A et al. 2019. What does sodium-glucose co-transporter 1 inhibition add: Prospects for dual inhibition. https://pubmed.ncbi.nlm.nih.gov/31081587/ evidence: citations/dominguez-rieg-2019-what-does-sglt1.md
- Ensembl:ENSG00000100170 Human Protein Atlas (Uhlen et al.) not stated. Human Protein Atlas: SLC5A1 RNA tissue specificity (search_download API, columns g,eg,rnatsm,rnatis,ptgs,rnatd) https://www.proteinatlas.org/api/search_download.php?search=SLC5A1&format=json&columns=g,eg,rnatsm,rnatis,ptgs,rnatd&compress=no evidence: citations/hpa-slc5a1-tissue-expression.md
- PMID:27012770 Lehmann et al. 2016. Intestinal SGLT1 in metabolic health and disease. https://pubmed.ncbi.nlm.nih.gov/27012770/ evidence: citations/intestinal-sglt1-review-2016.md
- PMID:4717580 Elsas et al. 1973. Familial glucose-galactose malabsorption: remission of glucose intolerance. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=4717580&retmode=xml evidence: citations/elsas-1973-familial-ggm-remission.md
- PMID:38013540 Kaleem Ammara et al. 2023. Congenital Diarrhoea In A Neonate With Hypernatraemia And Dehydration. https://pubmed.ncbi.nlm.nih.gov/38013540/ evidence: citations/kaleem-2023-congenital-diarrhoea-neonate.md
- PMID:36422736 Babcock et al. 2023. The genetics of monogenic intestinal epithelial disorders https://pmc.ncbi.nlm.nih.gov/articles/PMC10182130/ evidence: citations/babcock-2023-genetics-monogenic-intestinal.md
- PMID:9815014 Wright et al. 1998. I. Glucose galactose malabsorption. https://pubmed.ncbi.nlm.nih.gov/9815014/ evidence: citations/wright-1998-glucose-galactose-malabsorption.md
- PMID:38682389 Akcan et al. 2024. Exploring genetic variants in congenital monosaccharide-disaccharide metabolism: Carrier ratios and phenotypic insights. https://pubmed.ncbi.nlm.nih.gov/38682389/ evidence: citations/akcan-2024-monosaccharide-carrier-frequencies.md
- PMID:34737908 Alamoudi Loujen O et al. 2021. Congenital Glucose-Galactose Malabsorption: A Case With a Novel SLC5A1 Mutation in a Saudi Infant. https://pubmed.ncbi.nlm.nih.gov/34737908/ evidence: citations/alamoudi-2021-novel-slc5a1-mutation.md
- PMID:7318838 Douwes et al. 1981. Interval breath hydrogen test in glucose-galactose malabsorption. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=7318838&retmode=xml evidence: citations/douwes-1981-interval-breath-hydrogen-ggm.md
- PMID:7259258 Gardiner et al. 1981. Failure of the hydrogen breath test to detect pulmonary sugar malabsorption. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=7259258&retmode=xml evidence: citations/gardiner-1981-failure-hydrogen-breath-test.md
- PMID:25782092 Canani et al. 2015. Congenital diarrhoeal disorders: advances in this evolving web of inherited enteropathies https://pmc.ncbi.nlm.nih.gov/articles/PMC7599016/ evidence: citations/canani-2015-congenital-diarrhoeal-disorders.md
- PMID:41877710 Hoskins et al. 2026. Diagnosing Congenital Sucrase-Isomaltase Deficiency in Children: An Algorithm Using Combined Breath Testing https://pmc.ncbi.nlm.nih.gov/articles/PMC13006571/ evidence: citations/hoskins-2026-sucrase-isomaltase-algorithm.md
- PMID:34802008 Hu et al. 2022. Importance of Early Genetic Sequencing in Neonates Admitted to NICU with Recurrent Hypernatremia: Results of a Prospective Cohort Study. https://pubmed.ncbi.nlm.nih.gov/34802008/ evidence: citations/hu-2022-early-genetic-sequencing-hypernatremia.md
- PMID:36673104 Alruwaili et al. 2023. Fructose Metabolism and Its Effect on Glucose-Galactose Malabsorption Patients: A Literature Review. https://pubmed.ncbi.nlm.nih.gov/36673104/ evidence: citations/alruwaili-2023-fructose-metabolism.md
- PMID:36225203 Zhou et al. 2022. The safety of sotagliflozin in the therapy of diabetes mellitus type 1 and type 2: A meta-analysis of randomized trials. https://pubmed.ncbi.nlm.nih.gov/36225203/ evidence: citations/sotagliflozin-safety-meta.md
- PMID:35962542 Koufakis et al. 2022. Dual sodium-glucose cotransporter (SGLT) 1/2 versus pure SGLT2 inhibitors: two distinct drug categories or one class with multiple faces? https://pubmed.ncbi.nlm.nih.gov/35962542/ evidence: citations/dual-sglt12-vs-sglt2-review.md
- PMID:25216510 Rosenstock et al. 2015. Greater dose-ranging effects on A1C levels than on glucosuria with LX4211, a dual inhibitor of SGLT1 and SGLT2, in patients with type 2 diabetes on metformin monotherapy. https://pubmed.ncbi.nlm.nih.gov/25216510/ evidence: citations/lx4211-dose-ranging-2015.md
- PMID:23911260 Zambrowicz et al. 2013. Effects of LX4211, a dual sodium-dependent glucose cotransporters 1 and 2 inhibitor, on postprandial glucose, insulin, glucagon-like peptide 1, and peptide tyrosine tyrosine in a dose-timing study in healthy subjects. https://pubmed.ncbi.nlm.nih.gov/23911260/ evidence: citations/lx4211-postprandial-2013.md
- PMID:42670480 Lawler et al. 2026. A single dose trial of mizagliflozin for the treatment of postbariatric hypoglycemia. https://pubmed.ncbi.nlm.nih.gov/42670480/ evidence: citations/mizagliflozin-postbariatric.md
- GeneID:20537 NCBI NA. Gene: Slc5a1 solute carrier family 5 (sodium/glucose cotransporter), member 1 [Mus musculus], ID 20537 https://www.ncbi.nlm.nih.gov/gene/20537 evidence: citations/ncbi-gene-mouse-slc5a1-20537.md
- MGI:107678 NCBI NA. Gene: Slc5a1 solute carrier family 5 (sodium/glucose cotransporter), member 1 [Mus musculus], ID 20537 https://www.ncbi.nlm.nih.gov/gene/20537 evidence: citations/ncbi-gene-mouse-slc5a1-20537.md
- GeneID:393654 NCBI NA. Gene: slc5a1 solute carrier family 5 member 1 [Danio rerio], ID 393654 https://www.ncbi.nlm.nih.gov/gene/393654 evidence: citations/ncbi-gene-zebrafish-slc5a1-393654.md
- ZFIN:ZDB-GENE-040426-1524 NCBI NA. Gene: slc5a1 solute carrier family 5 member 1 [Danio rerio], ID 393654 https://www.ncbi.nlm.nih.gov/gene/393654 evidence: citations/ncbi-gene-zebrafish-slc5a1-393654.md
- PMID:11902681 Eid et al. 2002. Embryonic expression of Xenopus SGLT-1L, a novel member of the solute carrier family 5 (SLC5), is confined to tubules of the pronephric kidney. https://pubmed.ncbi.nlm.nih.gov/11902681/ evidence: citations/xenopus-sglt1l-expression.md
- PMID:32062828 Liang et al. 2020. Sugar transporter genes in grass carp (Ctenopharyngodon idellus): molecular cloning, characterization, and expression in response to different stocking densities. https://pubmed.ncbi.nlm.nih.gov/32062828/ evidence: citations/grass-carp-sugar-transporters.md
- PMID:29859847 Mühlemann et al. 2018. Altered pancreatic islet morphology and function in SGLT1 knockout mice on a glucose-deficient, fat-enriched diet. https://pubmed.ncbi.nlm.nih.gov/29859847/ evidence: citations/islet-sglt1-ko-2018.md


## Artifacts

- [PLAN.md](Glucose-Galactose_Malabsorption-deep-research-claude_managed_artifacts/PLAN.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 75 |
| Resolved | 75 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 202 |
| Quoted claims found in source | 138 |
| Quoted claims **not** found in source | 64 |
| References weighed for topical relevance | 75 |
| On topic | 37 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

60 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:40662130` *(abstract only)*: "switched to a high-fat diet, as only excessive glucose intake was associated with diarrhea"
  - closest text in source: "LEARNING POINTS: This is the first documented case of insulinoma in a patient with CGGM, suggesting a potential new link between glucose absorption disorders and pancreatic neuroendocrine tumors.The loss-of-function mutation in SGLT-1 due to an SLC5A1 gene mutation may impact pancreatic β-cell plasticity, potentially contributing to insulinoma development through altered glucose homeostasis.The patient's long-term high-fat, low-carbohydrate diet may have played a role in β-cell stimulation via increased levels of GLP-1 and GIP, both of which promote β-cell proliferation and survival."
- `PMID:37510265` *(abstract only)*: "began to tolerate foods containing carbohydrates as they grew older"
  - Text part not found as substring: 'began to tolerate foods containing carbohydrates as they grew older' (note: only abstract available for PMID:37510265, full text may contain this excerpt)
- `PMID:37510265` *(abstract only)*: "persistent diarrhea, which occurred in all infants during the first two weeks after birth, after they had been breastfed or bottle-fed"
  - closest text in source: "p.Gly43Arg represents the first disease-associated variant in TM0; however, the role of TM0 in the SGLT1 function has not been established"
- `PMID:37510265` *(abstract only)*: "frequent, abundant osmotic diarrhea, severe hypernatremic dehydration, and metabolic acidosis, beginning in the neonatal period"
  - Text part not found as substring: 'frequent, abundant osmotic diarrhea, severe hypernatremic dehydration, and metabolic acidosis, beginning in the neonatal period' (note: only abstract available for PMID:37510265, full text may contain this excerpt)
- `PMID:37510265` *(abstract only)*: "Three of the eight affected individuals in our study had short stature, and one patient had both low weight and short stature."
  - closest text in source: "Early recognition and timely management by eliminating glucose and galactose from the diet are fundamental for affected individuals to survive and develop normally"
- `PMID:40981014` *(abstract only)*: "As per our literature review, this has not been reported as a feature of CGGM."
  - closest text in source: "Hypercalcemia and medullary nephrocalcinosis have also been reported only in a handful of CGGM cases worldwide"
- `PMID:37510265` *(abstract only)*: "the majority are missense and nonsense, with the remainder consisting of splicing variants and small insertions and deletions"
  - closest text in source: "We identified novel SLC5A1 missense variants, p.Gly43Arg and p.Ala92Val, which were linked to disease in two families"
- `PMID:34485913` *(abstract only)*: "The parents of GGM patients were healthy, and those able to be tested had normal oral glucose tolerance tests."
  - closest text in source: "Glucose-galactose malabsorption (GGM) is due to mutations in the gene coding for the intestinal sodium glucose cotransporter SGLT1 (SLC5A1)"
- `PMID:31415402` *(abstract only)*: "all kinds of milk, butter, yogurt, cheese, and other dairy products; glucose, maltodextrin, corn syrup, lactose, and stevia; sugar (sucrose)"
  - closest text in source: "For CGGM, free-glucose and galactose milk powder was the most effective treatment"
- `PMID:40662130` *(abstract only)*: "only excessive glucose intake was associated with diarrhea"
  - closest text in source: "Patients with CGGM present with neonatal-onset osmotic diarrhea due to impaired intestinal uptake of glucose"
- `PMID:38034445` *(abstract only)*: "severe hypernatremic dehydration with sodium levels up to 166 mEq/L, acute kidney injury, and metabolic acidosis"
  - closest text in source: "Mutations in the SLC5A1 gene, which encodes for the sodium-dependent glucose transporter, result in large-volume diarrhea due to aberrant glucose and galactose transport across the intestinal brush border"
- `PMID:40386333` *(abstract only)*: "may have been occurring due to excessive luminal carbohydrate in the context of GGM"
  - closest text in source: "This case report adds to the existing literature by demonstrating that severe carbohydrate malabsorption can cause inflammatory histological features possibly secondary to small intestinal bacterial overgrowth."
- `PMID:40386333` *(abstract only)*: "suggesting diet‐induced diarrhea."
  - Text part not found as substring: 'suggesting diet‐induced diarrhea.' (note: only abstract available for PMID:40386333, full text may contain this excerpt)
- `PMID:22605972` *(abstract only)*: "subsequent bacteria fermentation and increased lactic acid concentration in stools"
  - Text part not found as substring: 'subsequent bacteria fermentation and increased lactic acid concentration in stools' (note: only abstract available for PMID:22605972, full text may contain this excerpt)
- `PMID:34880492` *(abstract only)*: "a high-affinity, low-capacity glucose transporter with an apparent 2 Na+:1 sugar coupling stoichiometry"
  - closest text in source: "The discovery in 1960s that a sodium gradient powers the active uptake of glucose in the intestine1 heralded the concept of a secondary active transporter that can catalyse the movement of a substrate against an electrochemical gradient by harnessing energy from another coupled substrate"
- `PMID:34880492` *(abstract only)*: "transport water and urea through a channel-like activity that is important for passive water transport in the small intestine"
  - closest text in source: "SGLTs are responsible for active glucose and galactose absorption in the intestine and for glucose reabsorption in the kidney4, and are targeted by multiple drugs to treat diabetes5"
- `PMID:34880492` *(abstract only)*: "wild-type (WT) SGLT1 is unstable and aggregates when extracted in detergent"
  - closest text in source: "Here we report cryo-electron microscopy structures of the prototypic human SGLT1 and a related monocarboxylate transporter SMCT1 from the same family"
- `PMID:34880492` *(abstract only)*: "SGLT1 couples the transport of two Na+ with one glucose."
  - closest text in source: "Subsequently, coupled Na+/glucose transport was found to be mediated by sodium-glucose cotransporters2,3 (SGLTs)"
- `PMID:34880492` *(abstract only)*: "Mutating these residues individually decreases or abolishes glucose uptake"
  - closest text in source: "The discovery in 1960s that a sodium gradient powers the active uptake of glucose in the intestine1 heralded the concept of a secondary active transporter that can catalyse the movement of a substrate against an electrochemical gradient by harnessing energy from another coupled substrate"
- `PMID:34880492` *(abstract only)*: "C255W and C355S mutations have been linked to GGM syndrome"
  - Text part not found as substring: 'C255W and C355S mutations have been linked to GGM syndrome' (note: only abstract available for PMID:34880492, full text may contain this excerpt)
- `PMID:34880492` *(abstract only)*: "highlighting an important role of disulfide bridges in SGLT1 folding and/or function."
  - closest text in source: "The structures, together with molecular dynamics simulations and functional studies, define the architecture of SGLTs, uncover the mechanism of substrate binding and selectivity, and shed light on water permeability of SGLT1"
- `PMID:37510265` *(abstract only)*: "within hours to a few weeks after birth at feeding"
  - Text part not found as substring: 'within hours to a few weeks after birth at feeding' (note: only abstract available for PMID:37510265, full text may contain this excerpt)
- `PMID:37510265` *(abstract only)*: "the speed and extent of recovery vary individually"
  - Text part not found as substring: 'the speed and extent of recovery vary individually' (note: only abstract available for PMID:37510265, full text may contain this excerpt)
- `PMID:40662130` *(abstract only)*: "as only excessive glucose intake was associated with diarrhea"
  - closest text in source: "Patients with CGGM present with neonatal-onset osmotic diarrhea due to impaired intestinal uptake of glucose"
- `PMID:38034445` *(abstract only)*: "Improved tolerance to glucose and galactose may be observed in some patients over time, though the mechanism is unclear"
  - closest text in source: "Mutations in the SLC5A1 gene, which encodes for the sodium-dependent glucose transporter, result in large-volume diarrhea due to aberrant glucose and galactose transport across the intestinal brush border"
- `PMID:37510265` *(abstract only)*: "more than 300 affected individuals of diverse ethnic origins have been reported worldwide, most of whom are born to consanguineous unions"
  - closest text in source: "We present clinical and molecular data from eleven affected individuals with congenital glucose-galactose malabsorption from four unrelated, consanguineous Turkish families"
- `PMID:36422736` *(abstract only)*: "only approximately 300 cases reported in the literature"
  - Text part not found as substring: 'only approximately 300 cases reported in the literature' (note: only abstract available for PMID:36422736, full text may contain this excerpt)
- `PMID:38034445` *(abstract only)*: "there are believed to be between 200 and 300 cases worldwide"
  - Text part not found as substring: 'there are believed to be between 200 and 300 cases worldwide' (note: only abstract available for PMID:38034445, full text may contain this excerpt)
- `PMID:37510265` *(abstract only)*: "differs in various populations, with an apparent increase in regions with higher rates of consanguinity, such as in Amish and Arabic populations"
  - Text part not found as substring: 'differs in various populations, with an apparent increase in regions with higher rates of consanguinity, such as in Amish and Arabic populations' (note: only abstract available for PMID:37510265, full text may contain this excerpt)
- `PMID:34485913` *(abstract only)*: "parents of cases 9, 15, 16, and 17 were heterozygotes"
  - closest text in source: "This explains the high number of GGM cases in this region of Sweden"
- `PMID:37510265` *(abstract only)*: "Eleven affected individuals in our study began to tolerate foods containing carbohydrates as they grew older"
  - closest text in source: "We present clinical and molecular data from eleven affected individuals with congenital glucose-galactose malabsorption from four unrelated, consanguineous Turkish families"
- `PMID:34485913` *(abstract only)*: "The known GGM cases were traced to 4 of the 13 siblings born between 1719 and 1724"
  - closest text in source: "Thirteen GGM patients are now added to the pedigree traced back to the late 17th century"
- `PMID:37510265` *(abstract only)*: "All sets of parents were first-degree cousins"
  - closest text in source: "p.Gly43Arg represents the first disease-associated variant in TM0; however, the role of TM0 in the SGLT1 function has not been established"
- `PMID:37510265` *(abstract only)*: "within hours to a few weeks after birth at feeding"
  - Text part not found as substring: 'within hours to a few weeks after birth at feeding' (note: only abstract available for PMID:37510265, full text may contain this excerpt)
- `PMID:22605972` *(abstract only)*: "may suggest carbohydrate malabsorption"
  - Text part not found as substring: 'may suggest carbohydrate malabsorption' (note: only abstract available for PMID:22605972, full text may contain this excerpt)
- `PMID:40386333` *(abstract only)*: "suggesting diet‐induced diarrhea"
  - Text part not found as substring: 'suggesting diet‐induced diarrhea' (note: only abstract available for PMID:40386333, full text may contain this excerpt)
- `PMID:38034445` *(abstract only)*: "the key to arriving at the diagnosis was resolution of diarrhea with fasting"
  - closest text in source: "The diagnosis can be made clinically based on the presence of diarrhea soon after birth, evidence of carbohydrate malabsorption in the stool, and resolution of diarrhea with dietary elimination of glucose and galactose"
- `PMID:34737908` *(abstract only)*: "Total remission of diarrheal symptoms after complete elimination of glucose and galactose from diet can be used for a tentative diagnosis of GGM"
  - closest text in source: "While only a few hundred cases have been reported in pediatrics, congenital glucose-galactose malabsorption (GGM) is an extremely rare autosomal-recessive metabolic disorder that is characterized by intractable diarrhea and severe dehydration, which can be life-threatening if not treated appropriately"
- `PMID:38034445` *(abstract only)*: "less practical in infants"
  - Text part not found as substring: 'less practical in infants' (note: only abstract available for PMID:38034445, full text may contain this excerpt)
- `PMID:25782092` *(abstract only)*: "No histological or ultrastructural defects are generally observed in these patients at the gut level"
  - Text part not found as substring: 'No histological or ultrastructural defects are generally observed in these patients at the gut level' (note: only abstract available for PMID:25782092, full text may contain this excerpt)
- `PMID:36673104` *(abstract only)*: "punctual therapy and precise diagnosis are lifesaving, and the child will be able to grow well into adulthood"
  - Text part not found as substring: 'punctual therapy and precise diagnosis are lifesaving, and the child will be able to grow well into adulthood' (note: only abstract available for PMID:36673104, full text may contain this excerpt)
- `PMID:33433815`: "complications associated with high-protein intake"
  - closest text in source: "Monitoring for complica- tions associated with high-protein intake will be important for the long-term care of patients with GGM"
- `PMID:34737908` *(abstract only)*: "infants may develop nephrolithiasis and nephrocalcinosis from chronic dehydration"
  - closest text in source: "While only a few hundred cases have been reported in pediatrics, congenital glucose-galactose malabsorption (GGM) is an extremely rare autosomal-recessive metabolic disorder that is characterized by intractable diarrhea and severe dehydration, which can be life-threatening if not treated appropriately"
- `PMID:38440183` *(abstract only)*: "Renal function tests were normalized after the second hospitalization"
  - closest text in source: "In the second hospitalization, the patient presented anemia, severe dehydration, hyperammonemia, and renal tubular acidosis"
- `PMID:35316484` *(abstract only)*: "In patients with T2DM, the risk of diarrhea (risk ratio [RR] 1.42, 95% CI 1.07-1.88) and severe hypoglycemia (RR 5.89, 95% CI 1.41-24.57) were found to be higher with SGLT1/2 inhibitor use compared with SGLT2 inhibitor use."
  - closest text in source: "In patients with T2DM, the risk of diarrhea (risk ratio [RR] 1.42, 95% CI 1.07-1.88) and severe hypoglycemia (RR 5.89, 95% CI 1.41-24.57) were found to be higher with SGLT1/2 inhibitor use compared with SGLT2 inhibitor use."
- `PMID:31415402` *(abstract only)*: "The most direct and effective treatment for CGGM is avoidance of foods containing glucose and galactose."
  - closest text in source: "For CGGM, free-glucose and galactose milk powder was the most effective treatment"
- `PMID:41510412` *(abstract only)*: "(GLUT5/SLC2A5); therefore, it remains unaffected in CGGM"
  - Text part not found as substring: '(GLUT5/SLC2A5); therefore, it remains unaffected in CGGM' (note: only abstract available for PMID:41510412, full text may contain this excerpt)
- `PMID:33433815`: "During infancy, the primary nutrition is a fructose-based formula, either as a Ross Carbohydrate-Free formula (Abbott Nutrition) with fructose supplementation, or a ready-made formula containing only fructose (Galactomin 19, Nutricia)."
  - closest text in source: "During infancy, the primary nutrition is a fructose-based formula, either as a Ross Carbohydrate-Free formula (Abbott Nutrition) with fructose supplementation, or a ready-made formula contain- ing only fructose (Galactomin 19, Nutricia)"
- `PMID:31415402` *(abstract only)*: "it contained no glucose and lactose, and fructose served as the sole source of carbohydrates"
  - closest text in source: "INTERVENTIONS: The patient was managed by free-glucose and galactose formula, and then special low-carbohydrate dietary therapy"
- `PMID:31415402` *(abstract only)*: "all kinds of milk, butter, yogurt, cheese, and other dairy products; glucose, maltodextrin, corn syrup, lactose, and stevia; sugar (sucrose)"
  - closest text in source: "For CGGM, free-glucose and galactose milk powder was the most effective treatment"
- `PMID:31415402` *(abstract only)*: "special formula without galactose and glucose; fructose, honey; all vegetables; all fruits"
  - closest text in source: "OUTCOMES: The patient improved immediately after starting a free-glucose and galactose formula, and kept healthy with special low-carbohydrate diet"
- `PMID:33433815`: "Monitoring for complications associated with high-protein intake will be important"
  - closest text in source: "Monitoring for complica- tions associated with high-protein intake will be important for the long-term care of patients with GGM"
- `PMID:37510265` *(abstract only)*: "Eleven affected individuals in our study began to tolerate foods containing carbohydrates as they grew older."
  - closest text in source: "We present clinical and molecular data from eleven affected individuals with congenital glucose-galactose malabsorption from four unrelated, consanguineous Turkish families"
- `PMID:40662130` *(abstract only)*: "as only excessive glucose intake was associated with diarrhea"
  - closest text in source: "Patients with CGGM present with neonatal-onset osmotic diarrhea due to impaired intestinal uptake of glucose"
- `PMID:38034445` *(abstract only)*: "resulted in severe hypernatremic dehydration with sodium levels up to 166 mEq/L, acute kidney injury, and metabolic acidosis"
  - closest text in source: "Mutations in the SLC5A1 gene, which encodes for the sodium-dependent glucose transporter, result in large-volume diarrhea due to aberrant glucose and galactose transport across the intestinal brush border"
- `PMID:34737908` *(abstract only)*: "If left untreated, infants may develop nephrolithiasis and nephrocalcinosis from chronic dehydration"
  - closest text in source: "While only a few hundred cases have been reported in pediatrics, congenital glucose-galactose malabsorption (GGM) is an extremely rare autosomal-recessive metabolic disorder that is characterized by intractable diarrhea and severe dehydration, which can be life-threatening if not treated appropriately"
- `PMID:33433815`: "did not have documented features of metabolic syndrome"
  - closest text in source: "Two patients were categorized as obese based on body mass index for age > 95th percentile, but they did not have documented fea- tures of metabolic syndrome, such as hypertension, insulin resistance, or dyslipidemia"
- `PMID:41510412` *(abstract only)*: "A key factor that played in the diagnostic approach for our patient was the elimination of enteral feeding, which resulted in the cessation of diarrhea."
  - closest text in source: "Following dietary modification, the patient showed significant clinical improvement, with resolution of diarrhea, steady weight gain, and appropriate growth on follow-up"
- `PMID:38034445` *(abstract only)*: "the key to arriving at the diagnosis was resolution of diarrhea with fasting"
  - closest text in source: "The diagnosis can be made clinically based on the presence of diarrhea soon after birth, evidence of carbohydrate malabsorption in the stool, and resolution of diarrhea with dietary elimination of glucose and galactose"
- `PMID:34737908` *(abstract only)*: "Total remission of diarrheal symptoms after complete elimination of glucose and galactose from diet can be used for a tentative diagnosis of GGM"
  - closest text in source: "While only a few hundred cases have been reported in pediatrics, congenital glucose-galactose malabsorption (GGM) is an extremely rare autosomal-recessive metabolic disorder that is characterized by intractable diarrhea and severe dehydration, which can be life-threatening if not treated appropriately"
- `PMID:37510265` *(abstract only)*: "three of the four families in our study had children who were deceased in the neonatal period due to diarrhea and most likely represented undiagnosed individuals with cGGM"
  - closest text in source: "We present clinical and molecular data from eleven affected individuals with congenital glucose-galactose malabsorption from four unrelated, consanguineous Turkish families"
- `PMID:38034445` *(abstract only)*: "severe hypernatremic dehydration with sodium levels up to 166 mEq/L, acute kidney injury, and metabolic acidosis"
  - closest text in source: "Mutations in the SLC5A1 gene, which encodes for the sodium-dependent glucose transporter, result in large-volume diarrhea due to aberrant glucose and galactose transport across the intestinal brush border"
- `PMID:22124465` *(abstract only)*: "Whereas glucose is nearly completely reabsorbed by the kidneys in wild-type mice, Sglt1−/− mice lose ∼3% of the filtered glucose in the urine, leading to a urinary d-glucose concentration of ∼20 mmol/L"
  - closest text in source: "In wild-type mice, passage of D-glucose across the intestinal BBM was predominantly mediated by SGLT1, independent the glucose load"
- `PMID:40662130` *(abstract only)*: "a 60% higher number of cells per islet"
  - closest text in source: "We hypothesize that SGLT-1 might play a role in the plasticity of pancreatic β-cells and suggest mechanisms through which CGGM patients could potentially have a higher risk of developing insulinoma in adulthood"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 65 |
| Resolved | 47 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 18 |
| Terms whose name was checked | 3 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0011731` (10 mentions) - the report calls it "very rare", "MONDO", "glucose-galactose malabsorption", "GGM"; MONDO calls it **glucose-galactose malabsorption**
- `MeSH:C562602` (3 mentions) - the report calls it "Glucose-Galactose Malabsorption", "mutation in SLC5A1"; MeSH calls it **bevonium**
- `MedGen:C0268186` (3 mentions) - the report calls it "semantic type Disease or Syndrome"; MedGen calls it **Acute abdomen**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0011731` - called "very rare", "MONDO", "glucose-galactose malabsorption", "GGM"
- `OMIM:606824` - called "indistinguishable from that of intestinal disaccharidase deficiency (222900)", "almost all patients with glucose/galactose malabsorption show a slight, intermittent glucosuria", "Heterozygosity for the 4 mutations, which were present on a common haplotype, was found in 5% of Amish control alleles", "Occurrence in both sexes"
- `ORPHA:35710` - called "within the first week of life with severe life-threatening diarrhea, metabolic acidosis, and hyperosmolar dehydration", "Orphanet", "classification level Disorder", "Orphadata exact mappings", "Frequent (79-30%)", "Occasional (29-5%)", "Infancy, Neonatal", "Prevalence: Unknown", "additional children have a 25% chance of inheriting the disease", "potentially lethal", "Unknown"
- `MeSH:C562602` - called "Glucose-Galactose Malabsorption", "mutation in SLC5A1"
- `GARD:6521` - called "diarrhea 16; ggm; glucose-galactose malabsorption; monosaccharide malabsorption; sglt1 deficiency", "Rarely, affected infants develop kidney stones due to deposits of calcium in the kidneys (nephrocalcinosis)", "On average, it can take more than six years to receive an accurate diagnosis"
- `UniProt:P13866` - called "Na(+) to sugar coupling ratio of 2:1", "UniProt: absorbs glucose/galactose across the apical brush-border membrane of enterocytes"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `GARD`, `GeneID`, `UniProt`, `NC_000022.11`, `ClinVar`, `MGI`.
