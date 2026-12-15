---
provider: claude_managed
model: claude-opus-5-5
cached: false
start_time: '2026-12-03T15:34:40.549753'
end_time: '2026-12-03T16:00:36.745744'
duration_seconds: 1556.2
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Glucose Phosphate Isomerase Deficiency
  mondo_id: MONDO:0013275
  category: Mendelian
  causal_genes: GPI
  omim_id: OMIM:613470
  synonyms: CNSHA4; anemia, congenital, nonspherocytic hemolytic, 4, glucose phosphate
    isomerase deficient; glucosephosphate isomerase deficiency; hemolytic anemia,
    nonspherocytic, due to glucose phosphate isomerase deficiency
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
  session_id: sesn_016bijfeGugScmZ7iQgQ9uqU
  agent_id: agent_014QKnt2c3fVQLMzhikgFBPw
  agent_version: 1
  environment_id: env_01TXnfP2yEnQ4mfZYM9Jft1X
  retriever_model: claude-haiku-5-5
  writer_model: claude-sonnet-5-5
  stop_reason: end_turn
  outcome_result: satisfied
  workflow_runs: 4
  tool_calls: 65
  outcome_iterations: 3
  grader_explanation: 'An independent grader found all criteria met:


    - Research report on Glucose Phosphate Isomerase Deficiency (REPORT.md + PLAN.md
    + citations/) per research-report rubric (met): Checked with scripts and by reading
    the files. Evidence: 72 evidence files plus matching findings cards. The bodies
    I sampled (xu-1994, xi-2024, menon-2026, li-2025, west-1990, sampagar-2022, kedar-2019)
    are verbatim abstracts or database records, and their identifiers match their
    source_urls. One file, gnomad-r4, has a YAML frontmatter parse error from an unquoted
    colon in source_url; the rubric says this does not call for revision. Traceability:
    all 61 PMID/DOI identifiers cited in the body appear in an evidence file''s identifiers.
    I extracted all 364 quoted strings and every one appears word for word in the
    evidence bodies. A per-citation attribution check flagged only one false positive
    (the single word ''nonspherocytic''). Alignment: spot-checked claims match their
    sources, with careful hedging. Examples: partial splenectomy is marked as not
    GPI-specific (PMID:42862458); HSCT is noted as n=2 (PMID:39836218); the Sampagar
    quotes and the 0.7:1 sex ratio are accurate. Disagreements are reported explicitly:
    case counts of 50 vs about 60 vs about 90, the first report dated 1967 vs 1968,
    splenectomy benefit vs inconsistent results, and neurological involvement in Orphanet/Kedar
    vs none in Fermo/Sampagar. Structure: the report follows the 15 sections the task
    asks for. It opens with an introduction that states scope and interpretation (including
    the GPI-anchor disambiguation) and the main findings. It gives a numbered causal
    chain marking each step as demonstrated or inferred, with branches. It includes
    HPO, GO, CL, UBERON, CHEBI and NCIT suggestions, an Open Questions section, and
    a References section with one line per source giving the identifier, title, URL
    and evidence file. Coverage: all 10 PLAN sub-questions are addressed. The sampled
    findings, such as GPI Iwate, GSH at half normal, consanguinity and the Xu 1994
    alleles, are present. Minor shortfalls, not enough to lower the score: reference
    lines give titles but no authors, journal or year, so they are not quite full
    citations; the NCIT suggestions are names without codes; Kedar''s modelling finding
    that Arg347 is involved in dimerization is not mentioned; and some subsections
    use bullet lists.'
  input_tokens: 840
  output_tokens: 516994
  cache_read_input_tokens: 23566745
  web_search_requests: 15
  web_fetch_requests: 0
  list_cost_usd: 8.33
  active_seconds: 3892.8279999999995
  evidence_check:
    evidence_files: 72
    cited_identifiers: 62
    cited_without_evidence: []
    quotes_checked: 209
    quotes_anchored: 209
    unanchored_quotes: []
  repair_rounds: 1
  repair_history:
  - evidence_files: 72
    cited_identifiers: 62
    cited_without_evidence: []
    quotes_checked: 210
    quotes_anchored: 209
citation_count: 72
reference_validation:
  total_references: 62
  verified: 62
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 208
  quotes_valid: 194
  quotes_unsupported: 14
  unsupported_quote_references:
  - PMID:41250704
  - DOI:10.1101/2025.11.09.687253
  quotes_not_checkable: 1
  relevance_assessed: 62
  on_topic: 48
  off_topic: 1
  off_topic_references:
  - DOI:10.1101/2025.11.09.687253
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 78
  verified: 60
  not_found: 0
  obsolete: 1
  unverifiable: 17
  confabulation_rate: 0.0
  labels_checked: 31
  labels_matching: 0
  labels_mismatched: 12
  mislabelled_terms:
  - term_id: MedGen:C0272064
    reported_labels:
    - can be triggered by bacterial or viral infections
    - hemolytic crises, which can be triggered by bacterial or viral infections
    - can range from mild to severe
    ontology_label: Acute abdomen
  - term_id: HP:0001972
    reported_labels:
    - suggested
    ontology_label: Macrocytic anemia
  - term_id: HP:0003281
    reported_labels:
    - suggested
    ontology_label: Increased circulating ferritin concentration
  - term_id: HP:0001251
    reported_labels:
    - suggested
    ontology_label: Ataxia
  - term_id: HP:0010885
    reported_labels:
    - suggested
    ontology_label: Avascular necrosis
  - term_id: CHEBI:61527
    reported_labels:
    - verify
    ontology_label: D-fructofuranose 6-phosphate(2-)
  - term_id: CHEBI:16897
    reported_labels:
    - verify
    ontology_label: D-erythrose 4-phosphate(2-)
  - term_id: CL:0000765
    reported_labels:
    - reticulocytosis is Frequent
    ontology_label: erythroblast
  - term_id: CL:0000094
    reported_labels:
    - decreased production of superoxide anion and reduced bactericidal activity in
      vitro
    ontology_label: granulocyte
  - term_id: CL:0008002
    reported_labels:
    - decreased GPI activity and glycogen excess
    ontology_label: skeletal muscle fiber
  - term_id: CL:0000540
    reported_labels:
    - neurotrophic role of extracellular GPI
    ontology_label: neuron
  - term_id: GO:0005615
    reported_labels:
    - Extracellularly, the encoded protein
    ontology_label: obsolete extracellular space
  labels_variant: 19
  obsolete_terms:
  - term_id: GO:0005615
    ontology_label: obsolete extracellular space
    replaced_by: GO:0005576
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - NCBIGene
  - UniProt
  - ClinVar
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  claude_managed: 1
artifacts:
- filename: PLAN.md
  path: Glucose_Phosphate_Isomerase_Deficiency-deep-research-claude_managed_artifacts/PLAN.md
  media_type: text/plain
  source: claude_managed
  data_storage_id: file_016v3tiGiHMsxynQ8wybTbWC
  description: null
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Glucose Phosphate Isomerase Deficiency
- **MONDO ID:** MONDO:0013275 (if available)
- **Causal gene(s):** GPI
- **OMIM:** OMIM:613470
- **Synonyms:** CNSHA4; anemia, congenital, nonspherocytic hemolytic, 4, glucose phosphate isomerase deficient; glucosephosphate isomerase deficiency; hemolytic anemia, nonspherocytic, due to glucose phosphate isomerase deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Glucose Phosphate Isomerase Deficiency** covering all of the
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

# Glucose Phosphate Isomerase Deficiency (GPI deficiency; CNSHA4; MONDO:0013275; OMIM:613470): a cited disease-characteristics review

## Introduction and scope

**Scope and interpretation.** This review covers glucose phosphate isomerase deficiency as defined by MONDO:0013275 / OMIM:613470 (chronic nonspherocytic hemolytic anemia 4, CNSHA4). Its causal gene is **GPI** (glucose-6-phosphate isomerase, OMIM:172400, NCBI Gene 2821, UniProt P06744). Biallelic germline GPI variants cause an autosomal recessive red-cell glycolytic enzymopathy [ORPHA:712; PMID:31133865]. The abbreviation "GPI" also stands for glycosylphosphatidylinositol (GPI-anchor disorders such as PIGA-related disease and paroxysmal nocturnal hemoglobinuria). Those conditions are unrelated and were excluded. The report follows the 15 sections of the research template. Where a template item has no evidence for this ultra-rare disease (for example population prevalence surveys, quality-of-life instruments, GWAS, epigenomics, single-cell data, clinical trials or naturally occurring animal disease), the section says so rather than filling the gap.

**How the evidence was gathered.** Thirteen retrieval agents searched PubMed, PMC, Orphanet/Orphadata, MONDO (EBI OLS), NCBI Gene/MedGen/GTR/ClinVar, UniProt, gnomAD and the Human Protein Atlas. They saved 66 sources as evidence files with verbatim findings cards in `citations/`. Each statement in the sections below carries an inline citation, usually a PMID; database records carry their own accession. Quotations are copied verbatim from the evidence files, and an automated check confirmed that each one appears in the evidence file of the source it cites. The data are aggregated from the literature and from disease-level databases, not from individual patient records (EHR). Most clinical evidence comes from case reports and small series: the largest series have 12 and 17 patients.

**Main findings.**

**Disease and identifiers.** GPI deficiency is described as the second most common erythro-enzymopathy of anaerobic glycolysis, after pyruvate kinase deficiency [PMID:31133865; PMID:10916680]. Identifiers include ORPHA:712, ICD-10 D55.2, ICD-11 3A10.Y and UMLS C0272064 [ORPHA:712].

**Rarity.** The number of reported cases differs by source: 50 cases/families (Orphanet; prevalence class <1/1,000,000), about 60 (Fermo 2019) and about 90 (Holme 2024) [ORPHA:712; PMID:31133865; PMID:38539245]. The true frequency is unknown, and the disease is probably under-diagnosed because few centres run the enzyme assay [PMID:31133865].

**Phenotype.** The core is a congenital, often macrocytic, chronic nonspherocytic hemolytic anemia with reticulocytosis, jaundice and splenomegaly. Severity ranges from compensated anemia that is first diagnosed in adulthood, through transfusion dependence, to hydrops fetalis and neonatal death. Infections and, in one case, amoxicillin trigger hemolytic crises [PMID:31133865; PMID:34704234; PMID:469896; PMID:29227722; PMID:870323; PMID:20516363].

**Neurological features.** Neuromuscular involvement (myopathy and intellectual disability in "GPI Homburg"; ataxia in one girl) is rare and disputed. Orphanet lists intellectual disability as occasional, but the two largest modern cohorts found little or none [PMID:4076245; PMID:3995809; PMID:31415279; PMID:31133865; PMID:34704234].

**Genetics.** More than 40–55 variants are reported, mostly missense, plus nonsense, splice and frameshift alleles. p.Arg347His recurs, especially in India (16 of 17 children in one cohort were homozygous). ClinVar holds 309 GPI records [PMID:31133865; PMID:38561594; PMID:34704234; ClinVar:GPI-gene-query-2026-12-03].

**Mechanism.** Most mutant enzymes are unstable or thermolabile, and some have kinetic defects. Mature red cells cannot replace the enzyme, so activity falls as the cell ages and glucose-6-phosphate accumulates. A shortfall in energy supply is proposed to lead to membrane damage and premature removal of red cells. Branches include ineffective (dysplastic) erythropoiesis with a low hepcidin/ferritin ratio leading to iron overload. A hypothesised branch links loss of GPI's moonlighting functions (neuroleukin, autocrine motility factor) to the rare neurological phenotype [PMID:9616041; PMID:6469574; PMID:9362562; PMID:28803808; PMID:9856489].

**Diagnosis.** Diagnosis rests on the red-cell GPI activity assay, with heat-lability testing, confirmed by GPI sequencing. Multigene NGS panels, exome and genome sequencing increasingly make the diagnosis. Hereditary spherocytosis, thalassemia and G6PD/PK deficiency are frequent misdiagnoses [PMID:6469574; PMID:32036089; PMID:38539245; PMID:31133865].

**Treatment.** Management is supportive: transfusion, folic acid, iron-overload monitoring and chelation, and splenectomy, which often reduces transfusion needs but with inconsistent results. Isolated reports describe phenobarbital for hyperbilirubinemia, intrauterine and exchange transfusion, and curative allogeneic HSCT in two children. No clinical trials, gene therapies or GPI-specific drugs were found [PMID:4443856; PMID:41250704; PMID:7449787; PMID:26509025; PMID:39836218; PMID:34704234].

**Models and other species.** No naturally occurring GPI deficiency in animals was found. Mouse Gpi1 point-mutant lines reproduce the hemolytic anemia, and Gpi1-null mice die as embryos. Invertebrate and yeast models address glycolytic and neuroprotective functions of GPI [PMID:8417789; PMID:2272513; PMID:17159148; PMID:24882066; PMID:8435847].

## 1. Disease Information

Glucose phosphate isomerase (GPI) deficiency is a rare autosomal recessive disorder caused by biallelic variants in the **GPI** gene, which encodes the glycolytic enzyme glucose-6-phosphate isomerase. Orphanet defines it as "A rare hemolytic anemia due to a defect of the glycolytic enzyme glucose 6-phosphate isomerase (GPI) characterized by chronic nonspherocytic hemolytic anemia and, rarely, neurological impairment." [ORPHA:712] MedGen describes it as "A rare, autosomal recessive, inherited disorder caused by mutation of the GPI gene. It is characterized by chronic, non-spherocytic hemolytic anemia." [MedGen:C0398561] The gene lies on chromosome 19q13.1 and has 18 exons [PMID:31133865]. GPI catalyses "the reversible interconversion of fructose-6-phosphate and glucose-6-phosphate" [PMID:10916680].

Severity ranges widely. MedGen states that "Hemolytic anemia in GPI deficiency can range from mild to severe" and that "In the most severe cases, affected individuals do not survive to birth." [MedGen:C0272064] It also notes that "A small percentage of individuals with GPI deficiency also have neurological problems, including intellectual disability and difficulty with coordinating movements (ataxia)." [MedGen:C0272064] Later sections cover the clinical detail.

### Identifiers

| System | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0013275 (label "hemolytic anemia due to glucophosphate isomerase deficiency") | [MONDO:0013275] |
| OMIM phenotype | 613470, titled "ANEMIA, CONGENITAL, NONSPHEROCYTIC HEMOLYTIC, 4; CNSHA4" | [OMIM:613470] |
| OMIM gene | 172400, titled "GLUCOSE-6-PHOSPHATE ISOMERASE; GPI" | [OMIM:172400] |
| Orphanet | ORPHA:712, preferred term "Hemolytic anemia due to glucophosphate isomerase deficiency" | [ORPHA:712] |
| ICD-10 | D55.2 (Orphanet mapping NTBT: the ORPHAcode is narrower than the ICD code) | [ORPHA:712] |
| ICD-11 | 3A10.Y (validated mapping) | [ORPHA:712] |
| UMLS | C0272064 (exact mapping in Orphanet) | [ORPHA:712] |
| MedGen | C0398561 (UID 584934) and C0272064 (UID 543776) | [MedGen:C0398561], [MedGen:C0272064] |
| MeSH | Not retrieved | – |

Orphanet maps OMIM 613470 and MONDO 0013275 as exact matches [ORPHA:712]. Orphanet's ICD-10 mapping is "NTBT", so D55.2 is a broader code than the disease.

### Synonyms and alternative names

MONDO lists these exact synonyms: "anemia, congenital, nonspherocytic hemolytic, 4, glucose phosphate isomerase deficient; CNSHA4; glucosephosphate isomerase deficiency; hemolytic anemia, nonspherocytic, due to glucose phosphate isomerase deficiency" [MONDO:0013275]. Orphanet lists "Synonyms: GPI deficiency; Glucose-6-phosphate isomerase deficiency" [ORPHA:712]. The literature also uses "hereditary nonspherocytic hemolytic anemia" (HNSHA) due to GPI deficiency [PMID:38561594]. The abbreviation GPID appears in a narrative review [PMID:34627331]. "GPI" here means glucose-6-phosphate isomerase. It does not mean glycosylphosphatidylinositol (PNH, PIGA), which is out of scope.

### Position among the erythroenzymopathies

The disorder is "considered the second most common erythro-enzymopathy of anaerobic glycolysis, after pyruvate kinase deficiency" [PMID:31133865]. A 2000 review also called it "the second most frequent erythroenzymopathy in glycolysis" [PMID:10916680]. A narrative review nonetheless lists glucosephosphate isomerase among the "ultra-rare" enzyme defects of congenital hemolytic anemia [PMID:34627331].

### History

The first report is generally credited to Baughan et al. (Blood 1968), titled "Hereditary hemolytic anemia associated with glucosephosphate isomerase (GPI) deficiency--a new enzyme defect of human erythrocytes." [PMID:5672849] A 1979 review dates the first report to 1967 and says that since then "many patients from all over the world have been described" [PMID:391302]. The retrieved sources do not resolve this one-year discrepancy. Early work described many biochemically distinct "GPI variants"; the 1979 review notes that "many well characterized enzymes have been designated as different variants" [PMID:391302]. Later work added molecular characterisation, for example seven new coding-region mutations in four unrelated patients [PMID:7989588], and more recently whole-exome and whole-genome diagnosis [PMID:38539245].

### Nature of the evidence in this review

This review is aggregated, disease-level evidence. It draws on published case reports and series, narrative reviews, and curated databases (Orphanet, MONDO, MedGen, OMIM, gnomAD). It uses no electronic health record (EHR) data. Because published cases number only in the tens, most statements rest on small human series. Each section labels the evidence type where it matters.
## 2. Etiology

### Causal factor: biallelic GPI loss of function
GPI deficiency is an autosomal recessive disorder: "A rare, autosomal recessive, inherited disorder caused by mutation of the GPI gene. It is characterized by chronic, non-spherocytic hemolytic anemia." [MedGen:C0398561] (database). The gene lies on chromosome 19q13.1 and has 18 exons [PMID:31133865]. Affected patients carry two deficient alleles, either homozygous or compound heterozygous; in the Fermo series "Seven patients were homozygote and four compounds heterozygotes for two different mutations." [PMID:31133865] (human case series, 12 patients).

**Mechanistic summary.** GPI is "a dimeric enzyme that catalyses the reversible interconversion of fructose-6-phosphate and glucose-6-phosphate." [PMID:10916680]. A review found that "Virtually all the mutant gene products reported are characterized by marked instability and normal substrate affinities, but altered catalytic activity and electrophoretic migration rates." [PMID:10916680] (review). A Japanese series likewise found that "most GPI variants had common biochemical characteristics such as heat instability and normal kinetics" [PMID:8822954]. In one Arab patient, red-cell enzyme lability was shown in vivo by cell-age fractionation, and the authors believed it was the main cause of hemolysis: "This in vivo lability of the enzyme is believed to be the main cause of the hemolytic diathesis." [PMID:6469574] (human, single case). Not every allele acts only by instability. A frameshift allele (p.Gln413Arg fs*24) was described as "the first frameshift null mutation to be described in GPI deficiency" [PMID:27519939]. An intronic variant, c.633+3A>G, produced aberrant transcripts in a minigene assay [PMID:37430284] (in vitro). Bone marrow in three Czech/Slovak patients showed "Erythroid hyperplasia with dysplastic features" [PMID:28803808], which suggests an effect on erythropoiesis as well as on mature red cells (human; authors' interpretation).

### Genetic risk factors
**Causal and recurrent alleles.** More than 40 mutations have been reported at the nucleotide level, and about 60 cases had been described by 2019 [PMID:31133865]. Another source says "About 90 cases are reported worldwide" [PMID:38539245]; Orphanet gives 50 cases/families [ORPHA:712]. The counts differ and are not reconciled. The c.1040G>A (p.Arg347His) allele recurs in the Indian cohorts. In one Indian cohort, "Sixteen of 17 patients had the pathogenic" c.1040G>A (p.Arg347His) variant, homozygous in exon 12, and one was homozygous for c.1414C>T (p.Arg472Cys) in exon 16 [PMID:34704234].. It was also found in a further Indian cohort [PMID:31030358] and in 1 of 2 GPI cases in a 43-patient panel study [PMID:32036089]. The same variant appeared in Turkish brothers and had been "already reported in literature in other unrelated patients of different ethnical origins" [PMID:31133865]. That points to a recurrent variant rather than a single founder. p.Arg472Cys was also found in Czech/Slovak siblings, who lost "approximately 89% of their GPI activity" [PMID:28803808].

**Compound heterozygosity and parental carriers.** In a Dutch family, the disease was "caused by a double heterozygous state for two different GPI deficient alleles". A single deficient allele in parents and grandparents "was not accompanied by any sign of hemolysis, as for instance a shortened red-cell survival" [PMID:870323]. In another family, "each was heterozygous for a different GPI variant allele associated with enzyme deficiency" [PMID:469896].

**Consanguinity.** "Consanguinity was confirmed in one Turkish patient and suspected in another two families originating from small Italian villages." [PMID:31133865].

**Modifier: G6PD co-deficiency.** A 4-year-old girl with homozygous Phe307Leu had red-cell GPI activity of 15.5 IU/g Hb (50% of normal). Her activity was higher than in a second patient with the same variant and a more severe phenotype. The authors proposed that "the hemolysis in the first patient may be modified by an accompanying deficiency of glucose-6-phosphate dehydrogenase (G6PD)" [PMID:12737943] (single case; hypothesis). The G6PD variant itself, Viangchan, "is characterised by severe enzyme deficiency, but not chronic hemolysis" [PMID:12737943].

### Environmental risk factors
No environmental cause of GPI deficiency is documented in the retrieved literature. Environmental exposures act only as triggers of hemolysis (see the gene–environment paragraph below and Section 5).

### Protective factors
None are established in the retrieved literature. Parental carriers showed no hemolysis [PMID:870323].

### Gene–environment interactions
On the deficient genetic background, intercurrent illness and drugs can precipitate hemolytic crises. "People with any level of severity of the disorder can have episodes of more severe hemolysis, called hemolytic crises, which can be triggered by bacterial or viral infections." [MedGen:C0272064] (database). Case reports support this. "trivial infections could often trigger an increase in hemolysis requiring treatment by blood transfusions" [PMID:870323]. A Japanese girl presented "at 3 years of age was admitted due to acute hemolytic crisis occurring with upper respiratory tract infection" [PMID:8822954]. A 3-year-old boy developed non-immune hemolysis after amoxicillin [PMID:20516363].
## 3. Phenotypes

All evidence below is human clinical (case reports, small series, one Orphanet database record) unless stated. No natural-history cohort with systematic per-phenotype frequencies exists in the retrieved literature. The only numeric frequencies are Orphanet's HPO frequency classes and one paediatric series (Sampagar 2022, n=17). HPO IDs not taken from the Orphanet record are curator suggestions and carry no citation.

### Summary table

| Phenotype (type) | HPO | Frequency among affected | Typical onset | Source |
|---|---|---|---|---|
| Nonspherocytic hemolytic anemia, chronic (sign/lab) | HP:0001930 | Frequent (79-30%) | Birth or early infancy | Orphanet [ORPHA:712]; [PMID:31133865] |
| Macrocytic anemia / macrocytosis (lab) | HP:0001972 (suggested) | Not classed by Orphanet; present in both Portuguese patients (n=2) | Birth/infancy | [PMID:31133865]; [PMID:27519939] |
| Reticulocytosis (lab) | HP:0001923 | Frequent (79-30%) | Birth/infancy | [ORPHA:712] |
| Jaundice (sign) | HP:0000952 | Frequent (79-30%) | Neonatal | [ORPHA:712] |
| Severe neonatal jaundice (sign) | suggested: neonatal hyperbilirubinemia term | 82.3% (Sampagar, n=17) | Neonatal | [PMID:34704234] |
| Unconjugated hyperbilirubinemia (lab) | HP:0008282 | Frequent (79-30%) | Infancy onward | [ORPHA:712] |
| Splenomegaly (sign) | HP:0001744 | Frequent (79-30%) | Infancy/childhood | [ORPHA:712] |
| Hepatomegaly (sign) | HP:0002240 | Frequent (79-30%); mild per Fermo | Infancy/childhood | [ORPHA:712]; [PMID:31133865] |
| Increased LDH (lab) | HP:0025435 | Frequent (79-30%) | Any | [ORPHA:712] |
| Decreased GPI level (lab) | HP:0003568 | Frequent (79-30%) | Congenital | [ORPHA:712] |
| Pigment gallstones (sign) | HP:0011981 | Occasional (29-5%) | Not stated | [ORPHA:712] |
| Cholecystitis (symptom/sign) | HP:0001082 | Occasional (29-5%) | Not stated | [ORPHA:712] |
| Poikilocytosis (lab) | HP:0004447 | Occasional (29-5%) | Not stated | [ORPHA:712] |
| Hydrops fetalis (sign) | HP:0001789 | Occasional (29-5%) | Prenatal | [ORPHA:712] |
| Intellectual disability (behavioral/neurological) | HP:0001249 | Occasional (29-5%) | Childhood | [ORPHA:712] |
| Hyperferritinemia / iron overload (lab) | HP:0003281 (suggested) | Reported in case reports; no frequency | Variable | [PMID:27519939]; [PMID:28803808] |
| Myopathy / muscle weakness (symptom) | HP:0003198 / HP:0001324 (suggested) | Single case (GPI Homburg) | Not stated | [PMID:4076245]; [PMID:3995809] |
| Cerebellar ataxia (sign) | HP:0001251 (suggested) | Single case | Age 5 y | [PMID:31415279] |
| Granulocyte dysfunction (lab/functional) | none suggested | Single case | Not stated | [PMID:4076245] |
| Avascular necrosis of femoral head (sign) | HP:0010885 (suggested) | Single case | Age ~3 y gait change; diagnosed age 6 y | [PMID:36110108] |
| Adrenal mass (extramedullary haematopoiesis mimic) | none suggested | Single case | Adulthood | [PMID:41939590] |

### Haematological core

Orphanet defines the disease as "A rare hemolytic anemia due to a defect of the glycolytic enzyme glucose 6-phosphate isomerase (GPI) characterized by chronic nonspherocytic hemolytic anemia and, rarely, neurological impairment." [ORPHA:712] It classes nonspherocytic hemolytic anemia, reticulocytosis, jaundice, splenomegaly, hepatomegaly, unconjugated hyperbilirubinemia, raised LDH and decreased GPI level as Frequent (79-30%), for example "- HP:0000952 Jaundice; frequency: Frequent (79-30%)" [ORPHA:712]. Fermo 2019 (12 patients, 11 families, median follow-up 18 years) describes the disease as "characterized by the onset of chronic macrocytic anemia at birth or early infancy, reticulocytosis, jaundice and splemomegaly associated with mild hepatomegaly" [PMID:31133865].

Severity ranges widely. MedGen states "Hemolytic anemia in GPI deficiency can range from mild to severe." and "In the most severe cases, affected individuals do not survive to birth." [MedGen:C0272064]. Two Portuguese patients had "a mild hemolytic anemia (Hb levels ranging from 10 to 12.7g/mL) associated with macrocytosis, reticulocytosis, hyperbilirubinemia, hyperferritinemia and slight splenomegaly" [PMID:27519939]. The unit is printed as g/mL, probably a typographical error for g/dL, so flag it for curation. A case-report background states "While some affected individuals maintain a state of compensated anemia, others progress to severe, transfusion-dependent disease." [PMID:41250704]. In a Kentucky/Indiana family series, "All affected children were severely anemic in early life" (8 children, 5 living and 3 deceased) [PMID:4443856]. Red cell morphology is not specific. One Indian infant had "35-40% of RBCs were acanthocytes and echinocytes" [PMID:28223188], and Orphanet lists poikilocytosis as Occasional [ORPHA:712]. Bone marrow showed "Erythroid hyperplasia with dysplastic features" in all three Czech/Slovak patients examined [PMID:28803808].

### Neonatal jaundice and prenatal presentation

In the Indian paediatric series (n=17), "82.3% of patients had severe neonatal jaundice, and 13.3% had subtle neurological manifestations." [PMID:34704234]. The 13.3% is not a whole fraction of 17 and is reproduced as printed. The same cohort shows how severe and macrocytic the anemia is in children: "Median Hb and MCV levels were 6.3 g/dl and 130.2 fl." [PMID:34704234]. Its "median age at diagnosis was 5.0 years" [PMID:34704234]. A Japanese girl (GPI Fukuoka) had prolonged neonatal jaundice [PMID:8822954]. A Bahraini girl had a history of neonatal jaundice and recurrent anaemia [PMID:40688839].

Hydrops fetalis is the extreme end. "The most severe one can present as hydrops fetalis." [PMID:31415279]. Orphanet gives it as Occasional (29-5%) [ORPHA:712]. A first child with "severe haemolysis and hydrops fetalis" died at 3 hours, while the second, a compound heterozygote, "was successfully treated by immediate exchange transfusion and subsequent blood transfusions" [PMID:469896]. In a 1987 report, death within hours of birth occurred "in only 4 of 260 cases" of neonatal erythrocyte enzymopathy reviewed, one of them GPI-deficient [PMID:3796702]. Fetal anaemia can be "severe and life threatening during fetal life" and intrauterine transfusion "can be effective" [PMID:26509025]. A hydrops survivor was re-contacted at age 36 with "moderate anemia" needing no transfusions "except with some intercurrent illnesses" [PMID:29227722]. This shows that even hydrops need not carry a lethal lifelong course.

### Hepatobiliary, splenic and iron phenotypes

Splenomegaly and hepatomegaly are Frequent, and pigment gallstones and cholecystitis Occasional [ORPHA:712]. The Danish case report lists "chronic hemolytic anemia, jaundice, splenomegaly, gallstones, cholecystitis" among symptoms [PMID:38539245]. Iron loading is described in several cases. The Czech/Slovak patients showed a "Low hepcidin/ferritin ratio and elevated soluble transferrin receptor" suggesting "disturbed balance between erythropoiesis and iron metabolism contributing to iron overload" [PMID:28803808]. The Saudi report recommends "vigilant monitoring for potential iron overload" and noted elevated LDH and ferritin [PMID:41250704]. The Bahraini child received iron chelation [PMID:40688839]. No frequency of iron overload is available.

A middle-aged woman followed for 11 years had a left adrenal mass that grew "from 1.2 cm to 6 cm", finally judged a non-functioning incidentaloma, with the authors "recognising extramedullary hematopoiesis as a potential radiological mimic of malignancy in patients with chronic hemolytic disorders" [PMID:41939590]. This is one case and the retrieved source does not state that extramedullary haematopoiesis was proven.

### Infection- and drug-triggered crises

MedGen: "People with any level of severity of the disorder can have episodes of more severe hemolysis, called hemolytic crises, which can be triggered by bacterial or viral infections." [MedGen:C0272064]. Examples: GPI Fukuoka at 3 years had "acute hemolytic crisis occurring with upper respiratory tract infection" [PMID:8822954]. A patient's post-splenectomy transfusions were "restricted to hemolytic crises following intercurrent febrile illnesses" [PMID:7927011]. In a 3-year-old boy, "within 24 hours of the first amoxicillin dose, the hemoglobin level markedly decreased (5.8 g/dL)", with negative Coombs tests, which the authors attribute to non-immune oxidative damage [PMID:20516363]. This is a one-case hypothesis.

### Neuromuscular, granulocyte and other features

Neurological disease is the main point of disagreement. Orphanet lists intellectual disability as Occasional (29-5%) [ORPHA:712], and MedGen says "A small percentage of individuals with GPI deficiency also have neurological problems, including intellectual disability and difficulty with coordinating movements (ataxia)." [MedGen:C0272064]. By contrast, in the largest series "None of the patients showed neurological symptoms attributable to GPI deficiency", with intellectual disability only in one patient with phenylketonuria [PMID:31133865]. The Indian cohort noted "prominent lack of neurological manifestations" [PMID:34704234]. A separate Indian screen of 35 HNSHA patients (some with neurological dysfunction) found 15 with 35% to 70% loss of GPI activity "leading to neurological problems with HNSHA" [PMID:31030358]. That cohort was enriched for neurology, so it gives no population frequency.

Case-level neurology: a girl compound heterozygous for p.(Pro164Thr) and p.(Arg273Cys) had "mild fine motor, gross motor delay, and developed cerebella ataxia since 5 years old" [PMID:31415279]. GPI Homburg, whose genotype is H20P/L339P [PMID:9856489], had "the neuromuscular system (myopathy, mental retardation)" involved and granulocytes with "decreased production of superoxide anion and reduced bactericidal activity in vitro" [PMID:4076245]. Muscle biopsy showed "decreased GPI activity, ultrastructural abnormalities, including giant mitochondria, and a diffuse increase of glycogen" [PMID:3995809]. Kugler proposes that misfolding variants destroy both catalytic and neurotrophic (neuroleukin) activity [PMID:9856489]; this is a hypothesis. Sub-clinical granulocyte dysfunction is documented only in this one patient, and Hutton found "no patient has died of infection" [PMID:4443856].

Bilateral femoral head avascular necrosis occurred in a 6-year-old with homozygous p.F185I after 3 years of abnormal gait. The authors state "to date, there is no literature reporting on femoral head avascular necrosis as a complication of GPI." [PMID:36110108]. The causal link is unproven.

### Quality-of-life impact

No validated quality-of-life instrument or systematic patient-reported data appear in the retrieved literature. Indirect statements: "Growth and development have been surprisingly normal" in the Kentucky/Indiana families [PMID:4443856]; "most affected individuals exhibit normal growth and life expectancy" [PMID:41250704]; half of Fermo's patients were not diagnosed until adulthood and six were first misdiagnosed (hereditary spherocytosis, thalassaemia, G6PD deficiency) [PMID:31133865]. After allogeneic stem cell transplant in two 6-year-olds, the authors claim "improvement of quality of life" without instruments [PMID:39836218].

### Not supported by the retrieved sources

No retrieved source gives frequencies for gallstones, iron overload, avascular necrosis or granulocyte dysfunction beyond the Orphanet classes and single cases above. Age-of-onset fields from Orphanet were not retrieved.
## 4. Genetic/Molecular Information

### Gene and protein

The causal gene is GPI (OMIM 172400; NCBI Gene 2821 [NCBIGene:2821]; Ensembl ENSG00000105220 [ENSG:ENSG00000105220]; UniProt P06744 [UniProt:P06744]). The retrieved sources do not state the HGNC identifier. The locus is on chromosome 19q13.1: "The gene locus encoding GPI is located on chromosome 19q13.1 and contains 18 exons." [PMID:31133865]. Genomic cloning gave the same structure: "By this approach, 18 exons and 17 introns have been identified." [PMID:8575767] Exons "range in size from 44 to 431 nucleotides" and the flanking intron sequences allow mutation screening from genomic DNA [PMID:8575767]. UniProt lists a mature chain of residues 2..558 ("FT   CHAIN           2..558") [UniProt:P06744]; a nonsense variant is described as yielding "a truncated protein of 95 amino acids in comparison with the 558 of the normal one" [PMID:8822952]. The active enzyme is dimeric: "GPI is a dimeric enzyme that catalyses the reversible interconversion of fructose-6-phosphate and glucose-6-phosphate." [PMID:10916680].

### Variant spectrum

The count of reported variants depends on the date and on how it is counted. Kugler's review stated "At the nucleotide level, 29 mutations have been reported." [PMID:10916680]. Fermo 2019 reported "more than 40 mutations" at the nucleotide level in its introduction [PMID:31133865], but "about 40 causative mutations" in the abstract; its own series of 12 patients contained 13 different mutations, six of them new [PMID:31133865]. Xi 2024 tabulated 53 literature missense/nonsense variants plus two novel ones (55); most lie in exons 3, 4, 12 and 18, with a few in exons 8, 9 and 14 [PMID:38561594]. The total therefore cannot be given as one fixed number. Variant classes reported:

- **Missense**: the predominant class (nearly all entries below). In gnomAD r4 the gene has 4610 variants, including 911 missense and 39 stop-gained [ENSG:ENSG00000105220] (population database; these are not all pathogenic).
- **Nonsense**: legacy 286T, giving a 95-residue truncated protein [PMID:8822952].
- **Splice**: "The four nucleotides deletion located at the junction of exon/intron 16(5'-TTGGTCGgtgagt-3') is the first GPI mutation affecting a splice site." [PMID:8822952]; and the intronic c.633+3A>G, which in a minigene assay (in vitro) produced aberrant transcripts r.546_633del and r.633+1_633+2insGT [PMID:37430284].
- **Frameshift**: "Mutation p.Gln413Arg fs*24 is the first frameshift null mutation to be described in GPI deficiency." [PMID:27519939]

Patients are homozygous or compound heterozygous. In Fermo's series "Seven patients were homozygote and four compounds heterozygotes for two different mutations", and in patient 7 only one mutation was found despite full-gene sequencing [PMID:31133865]. In Xu 1994, three of four patients were compound heterozygotes and one was homozygous for 247C>T; two silent polymorphisms (489A>G, 1356G>C) were also seen [PMID:7989588]. A 473T>G difference from the published sequence was present in all eight alleles of one Italian series and in 30 normal subjects, so it is probably a polymorphism [PMID:8822952].

### Variant table

Legacy names are as printed in older papers and are not converted to current HGVS.

| Variant (HGVS c. / p.) | Other names | Zygosity / notes | Evidence |
|---|---|---|---|
| c.1040G>A p.Arg347His | rs137853583; OMIM 172400.0002 | Pathogenic/Likely pathogenic, multiple submitters, no conflicts [ClinVar:VCV000013640]. Homozygous in 16 of 17 children in an Indian cohort [PMID:34704234]; "already reported in literature in other unrelated patients of different ethnical origins" [PMID:31133865]. gnomAD exome AC 28, 0 homozygotes [ENSG:ENSG00000105220] | human cohort; database |
| c.1039C>T p.Arg347Cys | rs758132799 | Pathogenic/Likely pathogenic [ClinVar:VCV001679425] | database |
| c.1414C>T p.Arg472Cys | rs1364382189 | Pathogenic [ClinVar:VCV001176072]. Homozygous siblings lost "approximately 89%" of activity; compound heterozygous with p.Ser160Pro (c.478T>C) gave 15% residual activity [PMID:28803808]. Compound heterozygous with p.His191Arg in a multi-omics case [PMID:42725849]. gnomAD exome AC 4 | human; database |
| c.1415G>A p.Arg472His | rs148811525 | Pathogenic, single submitter [ClinVar:VCV002436673]; gnomAD exome AC 7 | database |
| c.671C>T p.Thr224Met | GPI Iwate; rs61754634; OMIM 172400.0005 | Conflicting classifications [ClinVar:VCV000013643]; gnomAD exome AC 12. Normal substrate affinity, slight loss of activity and thermostability in vitro [PMID:9616041] | database; in vitro |
| c.1615G>A p.Asp539Asn | rs137853585; OMIM 172400.0004/.0011; legacy 1615GAC>AAC | Pathogenic, single submitter, trait "not provided" [ClinVar:VCV000013642]; compound heterozygous with p.Asn91Tyr (c.271A>T) in a Dutch neonate [PMID:30585945]; GPI Kinki carried 375Thr>Arg/539Asp>Asn [PMID:8822954] | human; in vitro |
| c.59A>C p.His20Pro + c.1016T>C p.Leu339Pro | GPI Homburg | Compound heterozygous, neurologically affected [PMID:9856489]; both "severe form with neurological" in UniProt [UniProt:P06744] | human |
| c.1166A>G p.His389Arg + c.1549C>G p.Leu517Val | GPI Calden | Siblings without neurological disease; residues "located at the subunit interface" [PMID:9856489] | human |
| c.260G>C p.Gly87Ala | | Homozygous in one Portuguese patient; compound heterozygous with c.1238delA in another [PMID:27519939] | human |
| c.295G>T p.Gly87Cys | | Compound heterozygous with c.633+3A>G [PMID:37430284]; gnomAD exome AC 83, the highest of the selected variants, despite predicted pathogenicity [ENSG:ENSG00000105220] | human; in silico; database |
| c.174C>A p.Asn58Lys + c.1538G>T p.Trp513Leu | | Compound heterozygous Chinese family [PMID:38561594] | human; in silico |
| c.490C>A p.Pro164Thr + c.817C>T p.Arg273Cys | | Compound heterozygous girl with severe neonatal anaemia and later ataxia [PMID:31415279] | human |
| c.1018C>T p.Pro340Ser | GPI Tadikonda | Homozygous; hydrops fetalis survivor; reported as the first homozygous mutation in the hydrophobic core [PMID:29227722] | human |
| c.1648A>G p.Lys550Glu | GPI-Catalonia | Homozygous, ~7% residual RBC activity [PMID:17041899] | human |
| 921C>G p.Phe307Leu | | Homozygous, 50% of normal activity [PMID:12737943] | human |

Xu 1994 also reported legacy-numbered 247C>T, 671C>T, 818G>A, 833C>T, 1039C>T, 1459C>T and 1483G>A; "Six mutations were found to involve highly conserved amino acids" [PMID:7989588]. Baronciani 1996 reported missense changes 301A, 584T and 1028G (the last previously seen in GPI Narita) [PMID:8822952]. UniProt annotates p.Arg472Cys as "Strongly reduced" activity/stability [UniProt:P06744].

### ClinVar and gnomAD

As of 2026-12-03 ClinVar held 309 records for GPI[gene], of which 279 are single-nucleotide variants, 11 copy-number gains and 9 deletions [ClinVar:GPI-gene-query-2026-12-03]. Gene-wide, 35 records carry the pathogenic property and 20 likely pathogenic; 125 are uncertain significance, 62 likely benign and 42 have no germline classification. The uncertain-significance property query returned 0, so the VUS tally came from the summary records [ClinVar:GPI-gene-query-2026-12-03]. Among 123 records with the hemolytic-anemia trait, 26 are pathogenic-category, 10 conflicting and 64 uncertain significance [ClinVar:GPI-gene-query-2026-12-03]. These are database tallies, not patient counts.

### Somatic versus germline

The disease is caused by germline biallelic variants and is autosomal recessive [PMID:31133865]. The retrieved sources contain no somatic GPI variant data relevant to GPI deficiency. In an Arab family, obligate heterozygotes had RBC enzyme activity "comparable to that in the patient" but their enzyme was "only slightly more labile than that in normal RBC and consequently no signs of hemolysis were noticed" [PMID:6469574].

### Functional consequences

All evidence points to loss of function. "Virtually all the mutant gene products reported are characterized by marked instability and normal substrate affinities, but altered catalytic activity and electrophoretic migration rates." [PMID:10916680]. Japanese variants "had common biochemical characteristics such as heat instability and normal kinetics" [PMID:8822954]; contrary, some mutants show kinetic defects (Q343R, D539N) [PMID:9616041], and the GPI Homburg enzyme is stable ("nearly normal stability") but of low specific activity [PMID:4076245]. Residual RBC activity varies widely across alleles (about 7% to 50% of normal in the table). Proline insertions (H20P, L339P) are proposed to disturb folding [PMID:9856489].

### Genotype-phenotype

The best-supported correlation concerns neurological disease. The GPI Homburg genotype H20P/L339P was proposed to disrupt both catalytic and neurotrophic activity: "We propose that mutations that lead to incorrect folding destroy both catalytic (GPI) and neurotrophic (NLK) activities" [PMID:9856489]; this rests on one family, and a review notes "One patient with neurological symptoms has been studied so far biochemically and at the molecular genetic level." [PMID:9362562]. Other series do not support a general link: in Fermo's 12 patients "None of the patients showed neurological symptoms attributable to GPI deficiency" [PMID:31133865]; in 17 Indian children (mostly R347H homozygotes) there was a "prominent lack of neurological manifestations", with 13.3% subtle manifestations [PMID:34704234]. Contrary again, an Indian screen of 35 HNSHA patients found 15 with 35% to 70% loss of activity linked to neurological problems and an R347H homozygote [PMID:31030358], and a girl with P164T/R273C developed cerebellar ataxia from age 5 [PMID:31415279]. Severity is reported to track the molecular defect [PMID:9362562], but two patients with the same F307L variant differed in phenotype [PMID:12737943].

### Modifier genes

Co-inherited G6PD deficiency is proposed as a modifier. In a homozygous F307L girl the authors "propose that the hemolysis in the first patient may be modified by an accompanying deficiency of glucose-6-phosphate dehydrogenase (G6PD)" (G6PD Viangchan heterozygote, skewed X-inactivation) [PMID:12737943]. This is a single-patient proposal; no other modifier genes are described.

### Epigenetic information

Only one source addresses this. In a single patient with p.His191Arg/p.Arg472Cys in trans, the "c.1414C>T transition abolishes a local CpG dinucleotide" and methylation was seen in a few haplotype-2 reads. The authors treat this as a hypothesis: the expression trend was "directionally consistent but statistically non-significant", and protein abundance and activity were not measured [PMID:42725849].

### Chromosomal abnormalities

None are reported in the retrieved literature for GPI deficiency; the only copy-number data are the unannotated ClinVar counts above.
## 5. Environmental Information

### Environmental factors
GPI deficiency is a monogenic recessive disease, and no environmental factor is causal in the retrieved literature (see Section 2). Environmental exposures matter only as precipitants of hemolysis in a person who already has the enzyme defect. The retrieved sources describe the baseline state as "well-compensated chronic hemolytic anemia that can become clinically relevant consequent to the administration of drugs." [PMID:20516363].

**Drug trigger: amoxicillin (human, single case report).** A 3-year-old boy with GPI deficiency received amoxicillin (50 mg/kg/day) for an upper respiratory infection with fever. Hemoglobin fell from 8.6 to 5.8 g/dL: "within 24 hours of the first amoxicillin dose, the hemoglobin level markedly decreased (5.8 g/dL)" [PMID:20516363]. The hemolysis was not immune: "Results of the direct and indirect Coomb's tests were negative and the acute hemolytic phase ended spontaneously 8 days after amoxicillin withdrawal" [PMID:20516363]. The Naranjo score "was consistent with a probable relationship between the hemolytic anemia and amoxicillin therapy." [PMID:20516363]. The report is atypical because "All previous cases of amoxicillin-induced hemolytic anemia have been attributed to an immune mechanism." [PMID:20516363]. The authors' mechanism is a hypothesis from one case: "GPI deficiency can lead to impairment of the system that removes free radicals generated by amoxicillin" [PMID:20516363]. Because the child also had a febrile respiratory infection, the infection and the drug cannot be fully separated. This is my inference; the retrieved source does not discuss it. No other drug is named in the retrieved literature, so there is no list of drugs to avoid for GPI deficiency.

### Infectious agents
Infections are repeatedly named as triggers of hemolytic crises, but no specific pathogen is identified on any retrieved source. MedGen states that crises "can be triggered by bacterial or viral infections" [MedGen:C0272064] (database). Case evidence follows.
- A Dutch patient: "trivial infections could often trigger an increase in hemolysis requiring treatment by blood transfusions" [PMID:870323].
- A Japanese girl (GPI Fukuoka) had a crisis with an upper respiratory tract infection [PMID:8822954].
- After splenectomy, a 23-year-old patient's transfusions were "restricted to hemolytic crises following intercurrent febrile illnesses" [PMID:7927011].

### Lifestyle factors
Not documented. None of the retrieved sources report diet, exercise, alcohol, smoking or occupational exposure as influencing GPI deficiency.

### Not applicable or unavailable
- No geographic, climatic or toxin exposure is linked to causation.
- Case series come from Italy, Turkey, Pakistan, Romania, India, Japan, Saudi Arabia, Bahrain and elsewhere [PMID:31133865] [PMID:34704234]. That reflects case ascertainment and ancestry, not environment.
- There are no cohort or controlled data on environmental triggers; all evidence is case-level.
## 6. Mechanism / Pathophysiology

### Causal chain

1. **Initiating lesion.** Biallelic germline GPI variants (mostly missense; occasional nonsense, splice and frameshift alleles) [PMID:10916680; PMID:27519939] lead to mutant GPI polypeptides. *Demonstrated* by sequencing in patient cohorts.
2. Mutant polypeptides are typically unstable and heat-labile, with reduced specific activity or, for some alleles, altered Km, which results in low residual enzyme activity (about 7% to 50% of normal in single reports) [PMID:10916680; PMID:9616041; PMID:17041899; PMID:12737943]. *Demonstrated* in patient red cells and recombinant protein (in vitro).
3. In erythrocytes, the labile enzyme is lost as the cell ages in the circulation, which leads to red-cell GPI deficiency that is worst in old cells [PMID:6469574]. *Demonstrated* in one patient by cell-age fractionation.
4. Impaired G6P to F6P conversion leads to raised red-cell glucose 6-phosphate that tracks severity [PMID:9362562]. *Demonstrated* as a correlation.
5. Perturbed glycolysis is proposed to lead to ATP shortage, which leads to membrane destabilisation and earlier lysis [PMID:9362562]. *Partly demonstrated*: reduced ATP and glycolytic rate were observed in homozygous Gpi1-mutant mouse erythrocytes [PMID:8417789]; in human red cells the ATP step is proposed rather than measured.
6. Premature red-cell destruction results in chronic nonspherocytic haemolytic anaemia with reticulocytosis, jaundice and splenomegaly [PMID:31133865]. *Demonstrated clinically*.
7. **Erythroid/iron branch.** Haemolysis with dysplastic erythroid hyperplasia and inappropriately low hepcidin leads to iron overload [PMID:28803808]. *Inferred* by the authors from a three-patient study.
8. **Non-erythroid/moonlighting branch.** Mutations causing misfolding are proposed to destroy the neurotrophic (neuroleukin) activity of the same protein, which leads to neuromuscular features [PMID:9856489]. *Hypothesis from one family*; several series found no neurological disease [PMID:31133865; PMID:34704234].
9. **Other tissues.** Very low GPI activity in muscle and granulocytes results in glycogen accumulation and mitochondrial changes in muscle and a granulocyte bactericidal defect in GPI Homburg [PMID:3995809; PMID:4076245]. *Demonstrated in one patient.*
10. **Secondary branch (gallstones).** No retrieved source examines the mechanism of gallstone formation in GPI deficiency; chronic hemolysis is the presumed cause, but this link is not documented here.

### Molecular pathway

GPI is a cytoplasmic glycolytic enzyme: "In the cytoplasm, the gene product functions as a glycolytic enzyme (glucose-6-phosphate isomerase) that interconverts glucose-6-phosphate and fructose-6-phosphate." [NCBIGene:2821]. It also participates in gluconeogenesis, as the reaction is reversible [PMID:10916680; PMID:11371164]. The retrieved sources contain no data on how GPI loss changes pentose-phosphate flux in red cells. The only pentose-phosphate links are indirect: erythrose-4-phosphate and 6-phosphogluconate inhibit extracellular GPI/AMF activity by more than 80% at micromolar doses in tumour cell cultures (in vitro) [PMID:24440856], and a G6PD variant is proposed to modify hemolysis in one GPI-deficient girl [PMID:12737943]. One Japanese patient had reduced glutathione "about half of the normal mean value" [PMID:8822954], which hints at redox strain but was not studied mechanistically.

### Protein dysfunction

The 1.6 Å human crystal structure "is highly similar to other PGIs, especially the architecture of the active site"; a sulphate marked the phosphate-binding site, two loops close on the active site when inhibitor binds, and the authors suggest "Glu357 as the base catalyst for the isomerase reaction rather than His388 as proposed previously" [PMID:11371164] (structural/computational; the abstract gives no mutation mapping). Disease residues cluster in two ways. Some lie at the subunit interface (H389R, L517V in GPI Calden) [PMID:9856489]; some lie near the catalytic site (Q343, D539), where recombinant Q343R "showed high Km for both G6P and F6P" and D539N "showed significantly decreased affinity only for F6P" [PMID:9616041]. Others affect stability: T5I "exhibited marked thermal instability", whereas T224M was only mildly affected [PMID:9616041]. Proline substitutions (H20P, L339P) are expected to disturb folding [PMID:9856489]; G87A alters the region near the active site in modelling [PMID:27519939]. Thermolability is not universal: the GPI Homburg enzyme "is thermostable in contrast to other described variants" [PMID:3995809], though another case showed "increased affinity for the substrate glucose-6-phosphate" with more than 90% activity lost in 15 min at 45 C [PMID:6469574]. Authors conclude that "not only reduced enzymatic stability but also impaired kinetics may disturb RBC metabolism" [PMID:9616041].

### Metabolic changes

Red cells from patients with GPI or pyruvate kinase deficiency showed "Increased concentrations of glucose-6-phosphate (G-6-P)" that "correlate well with the severity of the clinical picture" [PMID:9362562]. The same authors propose that this "results in a lack of the energy donor adenosine triphosphate (ATP)" [PMID:9362562]. No ATP measurements in red cells from GPI-deficient patients were found. However, in the homozygous GPI-deficient mouse (model organism), erythrocytes showed "an increased concentration of glucose-6-phosphate" and "The concentration of adenosine triphosphate and the glycolytic rate also appeared to be reduced." [PMID:8417789]. The ATP step is therefore supported in an animal model but not demonstrated in human red cells. Point mutations near the active site or regulatory domain are said to reduce turnover and usually increase severity [PMID:9362562].

### Cellular processes and why red cells are vulnerable

Rijksen showed lability "to exist in vivo by separating the patient's RBC into four fractions of different cell age", and stated that this in vivo lability "is believed to be the main cause of the hemolytic diathesis" [PMID:6469574]. Heterozygotes had similar residual activity but only slightly more labile enzyme, with no haemolysis, so activity alone does not separate carriers from patients [PMID:6469574]. Schroter noted that low specific activity "cannot be compensated by an increase of de-novo synthesis of GPI protein even in cells exhibiting active protein synthesis such as granulocytes and muscle cells" [PMID:4076245]; the implication that mature red cells, with no replacement of labile enzyme, are more exposed is an inference not stated in the retrieved literature. Rheological studies "were performed to determine the influence of a shortage of energy on the deformability of the erythrocytes" [PMID:9362562], but the abstract does not give the results. A hydrops fetalis survivor with homozygous P340S had dense red cells on flow cytometry, with "similar findings" in pyruvate kinase and phosphoglycerate kinase deficiency [PMID:29227722].

### Moonlighting functions

GPI "has been identified as a moonlighting protein"; extracellularly it is neuroleukin, "a neurotrophic factor that promotes survival of skeletal motor neurons and sensory neurons, and as a lymphokine that induces immunoglobulin secretion", and also autocrine motility factor, a tumour cytokine [NCBIGene:2821]. Neuroleukin was cloned from mouse salivary gland as "a neurotrophic factor and also, surprisingly, a lymphokine product of lectin-stimulated T cells" (in vitro; mouse protein) [PMID:3764429]. Human reduced (monomeric) GPI showed "similar activity to neuroleukin" in a neuroblastoma bioassay, whereas the "nonreduced commercial form of GPI, probably the dimer, was found to be inactive" [PMID:2547084]. This implies the neurotrophic role depends on the monomer, which is not the active catalytic form [PMID:10916680]. Whether patient variants lose neurotrophic activity has been tested in only one neurologically affected patient [PMID:9362562]. AMF activity was studied in breast-cancer spheroids rather than in GPI deficiency [PMID:24440856].

### Immune involvement

GPI Homburg granulocytes had "decreased production of superoxide anion and reduced bactericidal activity in vitro" [PMID:4076245]. Neuroleukin's lymphokine function is documented [PMID:3764429; NCBIGene:2821], but the retrieved sources give no evidence that it is impaired in GPI deficiency.

### Tissue damage

Beyond red cells, muscle from the GPI Homburg patient "showed decreased GPI activity, ultrastructural abnormalities, including giant mitochondria, and a diffuse increase of glycogen" [PMID:3995809]. Bone marrow showed "Erythroid hyperplasia with dysplastic features" in all three Czech/Slovak patients, and "Low hepcidin/ferritin ratio and elevated soluble transferrin receptor" suggested a "disturbed balance between erythropoiesis and iron metabolism contributing to iron overload" [PMID:28803808]. Hyperferritinaemia, hyperbilirubinaemia and slight splenomegaly were also seen in two Portuguese patients [PMID:27519939]. HPA reports "Cytoplasmic expression at variable levels in most tissues" [HPA:ENSG00000105220]; tissue-level values were not retrieved.

### Epigenetics and omics

One patient had short- and long-read genome sequencing, CpG methylation and Iso-Seq transcriptomics: compound heterozygous p.His191Arg and p.Arg472Cys in trans, with the c.1414C>T change abolishing a CpG site; the expression difference between haplotypes was "directionally consistent but statistically non-significant" and protein and activity were not measured [PMID:42725849]. The retrieved sources contain no GEO, single-cell or animal-model data.

### Upstream and downstream; cell types

Upstream: GPI variants, unstable protein, low activity. Downstream: G6P accumulation, putative ATP shortage, red-cell membrane damage, haemolysis, iron dysregulation. Cell types implicated: erythrocytes and erythroid precursors [PMID:28803808], granulocytes and muscle fibres [PMID:4076245], and, hypothetically, neurons via neuroleukin [PMID:9856489].

### Suggested ontology terms (curator suggestions; not from retrieved sources)

- GO BP: GO:0006096 glycolytic process; GO:0006094 gluconeogenesis; GO:0006098 pentose-phosphate shunt (indirect link only); GO MF: GO:0004347 glucose-6-phosphate isomerase activity.
- CL: CL:0000232 erythrocyte; CL:0000775 neutrophil; CL:0000100 motor neuron; CL:0000084 T cell.
- CHEBI: glucose 6-phosphate CHEBI:4170; fructose 6-phosphate CHEBI:61527 (verify); ATP CHEBI:15422; erythrose 4-phosphate CHEBI:16897 (verify).
## 7. Anatomical Structures Affected

Evidence is human clinical (case reports and small series) plus gene and protein database records. UBERON, CL and GO IDs below are curator suggestions and are not taken from any retrieved source.

### Organ level

**Blood and erythrocytes (primary).** The defining lesion is chronic hemolysis of red cells: "chronic nonspherocytic hemolytic anemia" [ORPHA:712]. Hemolysis is non-immune; in one drug-triggered crisis "Results of the direct and indirect Coomb's tests were negative" [PMID:20516363]. Red cells can be dense on flow cytometry, "similar findings were seen in patients with pyruvate kinase and phosphoglycerate kinase deficiency" [PMID:29227722]. Suggested: blood UBERON:0000178; bone marrow UBERON:0002371.

**Bone marrow.** "Erythroid hyperplasia with dysplastic features was observed in the bone marrow of all three patients." [PMID:28803808]. This indicates an erythroid-lineage effect and not only a red cell membrane or circulating-cell effect.

**Spleen (primary site of red cell clearance).** Splenomegaly is Frequent (79-30%) [ORPHA:712]. Splenectomy "generally abolishes the requirement for blood transfusion" [PMID:4443856], which implicates the spleen in red cell removal. Suggested: spleen UBERON:0002106.

**Liver and gallbladder (secondary).** Hepatomegaly is Frequent and pigment gallstones and cholecystitis Occasional [ORPHA:712]. A Japanese man with GPI Iwate had chronic active hepatitis alongside compensated hemolysis [PMID:8822954]; no causal relation to GPI deficiency is stated. Iron loading is reported in patients with "disturbed balance between erythropoiesis and iron metabolism" [PMID:28803808]. Suggested: liver UBERON:0002107; gallbladder UBERON:0002110.

**Bone and femoral head.** A 6-year-old had bilateral femoral head avascular necrosis; "to date, there is no literature reporting on femoral head avascular necrosis as a complication of GPI." [PMID:36110108]. Suggested: femur UBERON:0000981. This is a single case with uncertain causation.

**Skeletal muscle.** In GPI Homburg, "The muscle fibers showed decreased GPI activity, ultrastructural abnormalities, including giant mitochondria, and a diffuse increase of glycogen." [PMID:3995809]. Enzyme activity was very low "in erythrocytes, granulocytes and muscle tissue" [PMID:4076245]. Suggested: skeletal muscle tissue UBERON:0001134.

**Brain, CNS and peripheral nervous system.** Involvement is uncommon and disputed. Orphanet lists intellectual disability as Occasional (29-5%) [ORPHA:712]; a case developed "cerebella ataxia since 5 years old" [PMID:31415279]; yet the Fermo series found "None of the patients showed neurological symptoms attributable to GPI deficiency" [PMID:31133865]. The proposed mechanism is loss of the extracellular neurotrophic (neuroleukin) function, which "promotes survival of skeletal motor neurons and sensory neurons" [NCBIGene:2821]. This is a hypothesis for the neurological cases [PMID:9856489]. Suggested: brain UBERON:0000955.

**Adrenal gland (imaging mimic).** A growing left adrenal mass, finally a non-functioning incidentaloma, led the authors to note "recognising extramedullary hematopoiesis as a potential radiological mimic of malignancy in patients with chronic hemolytic disorders" [PMID:41939590]. Suggested: adrenal gland UBERON:0002369. This is one case.

**Fetus.** Hydrops fetalis and severe fetal anaemia are the prenatal manifestation [PMID:31415279; PMID:26509025]. Orphanet's frequency is Occasional (29-5%) [ORPHA:712].

### Body systems

Hematopoietic and lymphatic (primary); hepatobiliary and musculoskeletal (secondary); nervous system (rare, variable); prenatal and perinatal.

### Tissue and cell level (suggested CL terms)

- Erythrocyte CL:0000232: the main affected cell, with GPI activity reduced, for example to "11.8% of normal" in a Japanese child [PMID:8822954].
- Reticulocyte CL:0000558 and erythroblast CL:0000765: reticulocytosis is Frequent [ORPHA:712]; erythroid hyperplasia in marrow [PMID:28803808].
- Neutrophil CL:0000775 and lymphocyte CL:0000542: in the Kentucky/Indiana families, "The abnormal isomerase molecule is heat labile and is contained in neutrophils and lymphocytes as well as in erythrocytes." [PMID:4443856]. The defective enzyme is therefore present in leukocytes as well as red cells. In most patients, though, no leukocyte dysfunction is reported.
- Granulocyte CL:0000094: "decreased production of superoxide anion and reduced bactericidal activity in vitro" (GPI Homburg only) [PMID:4076245].
- Skeletal muscle fiber CL:0008002: decreased GPI activity and glycogen excess [PMID:3995809].
- Neuron CL:0000540: neurotrophic role of extracellular GPI [NCBIGene:2821]. No neuronal pathology is documented in the retrieved literature.

The Human Protein Atlas gives only "Cytoplasmic expression at variable levels in most tissues." [HPA:ENSG00000105220]. Tissue-level values were not retrieved.

### Subcellular level (suggested GO CC terms)

Cytosol GO:0005829: "In the cytoplasm, the gene product functions as a glycolytic enzyme" [NCBIGene:2821]. Extracellular space GO:0005615: "Extracellularly, the encoded protein (also referred to as neuroleukin) functions as a neurotrophic factor" [NCBIGene:2821]. Mitochondrion GO:0005739 is suggested only because muscle fibers showed giant mitochondria [PMID:3995809]; the retrieved source does not claim the enzyme is mitochondrial.

### Lateralization

Disease is systemic. The only lateralised-type finding is bilateral femoral head necrosis, in one child [PMID:36110108]; the adrenal mass was left-sided in one case [PMID:41939590]. Lateralization is otherwise not applicable.
## 8. Temporal Development

Evidence is human clinical: case reports and small series, with one series having a median follow-up of 18 years [PMID:31133865]. No prospective natural-history study exists in the retrieved literature, and no formal staging system is described.

### Onset and onset pattern

Onset is congenital. The classical picture is "chronic macrocytic anemia at birth or early infancy" with jaundice and splenomegaly [PMID:31133865]. The extreme prenatal end is hydrops fetalis: "The most severe one can present as hydrops fetalis." [PMID:31415279]; MedGen states that "In the most severe cases, affected individuals do not survive to birth." [MedGen:C0272064]. Neonatal jaundice was "severe" in 82.3% of 17 Indian children [PMID:34704234]. Diagnosis is often late, though: in Fermo's series (median age at admission 13 years, range 1-51), "half of the cases in fact were diagnosed in adulthood (18 to 51 years)", and six patients were first misdiagnosed [PMID:31133865]. A 27-year-old Danish woman had lifelong anaemia of unknown origin for decades before whole-genome sequencing diagnosed GPI deficiency [PMID:38539245]. The authors of one series linked late diagnosis to limited enzyme assay availability [PMID:31133865]. Neurological and orthopaedic features arise later: ataxia "since 5 years old" [PMID:31415279], and femoral head necrosis after 3 years of abnormal gait, diagnosed at 6 [PMID:36110108].

### Course and progression

The course is chronic and lifelong with episodic worsening. MedGen: people at "any level of severity" can have "hemolytic crises, which can be triggered by bacterial or viral infections" [MedGen:C0272064]. Examples are a crisis with upper respiratory infection at 3 years [PMID:8822954] and post-splenectomy transfusions "restricted to hemolytic crises following intercurrent febrile illnesses" [PMID:7927011]. Severity varies between patients: some "maintain a state of compensated anemia, others progress to severe, transfusion-dependent disease" [PMID:41250704]. A 54-year-old man (GPI Iwate) still had compensated hemolysis, with RBC GPI activity of 18.8% [PMID:8822954].

**Does anaemia improve with age?** The largest single series (12 patients, median follow-up 18 years) states that "Patients displayed moderate to severe anemia, that improves with aging." [PMID:31133865]. Older family data agree. In two Kentucky/Indiana families, "All affected children were severely anemic in early life" but "No patient has required regular transfusion of blood after puberty" [PMID:4443856]; splenectomy is a confounder there. A hydrops fetalis survivor aged 36 had "moderate anemia" and needed transfusions only "with some intercurrent illnesses" [PMID:29227722]. These reports support easing after early life, but the improvement has not been quantified (for example as haemoglobin trajectories), and no retrieved source reports iron overload progression over time. The Saudi report advises "vigilant monitoring for potential iron overload" [PMID:41250704].

The retrieved sources do not link specific genotypes to a time course.

An adrenal mass in one adult grew "from 1.2 cm to 6 cm" over 11 years and was finally judged a non-functioning incidentaloma, possibly in the extramedullary haematopoiesis mimic category [PMID:41939590]. This is one case and not a general disease stage.

### Remission and response to treatment

Splenectomy: "Splenectomy generally abolishes the requirement for blood transfusion." [PMID:4443856]. One patient needed frequent transfusion from age 1, splenectomy at 6, and then "the requirement for blood transfusions diminished drastically" [PMID:7927011]. A 2025 case report calls the outcome of splenectomy "inconsistent" [PMID:41250704], so the response is not uniform. After allogeneic peripheral blood stem cell transplantation in two 6-year-old boys, "there was no anemia post-transplantation" (n=2, follow-up length not on the retrieved source) [PMID:39836218]. Avascular necrosis improved after 12 months of non-weight-bearing rehabilitation: "the area of avascular necrosis of the femoral head had decreased" [PMID:36110108].

### Critical periods

1. **Fetal and neonatal.** Hydrops, death at 3 hours in the first child of one family [PMID:469896], and fetal anaemia treated by intrauterine transfusion [PMID:26509025]. Prenatal diagnosis by amniocentesis at 28 weeks has been done [PMID:469896].
2. **Early childhood.** Severe anaemia and transfusion need; three deaths in the Kentucky/Indiana families occurred in young patients "who did not receive adequate transfusions of blood or whose parents refused to permit splenectomy" [PMID:4443856].
3. **Intercurrent infection or drugs at any age.** For example an amoxicillin-associated drop in Hb to 5.8 g/dL in a 3-year-old, with spontaneous resolution 8 days after withdrawal [PMID:20516363].

Life expectancy is described as normal in most patients [PMID:41250704]; the retrieved sources give no survival data.
## 9. Inheritance and Population

### Epidemiology

No population-based incidence or prevalence study is in the retrieved literature. Orphanet gives a "Point prevalence" class of "<1 / 1 000 000" worldwide ("Class only") and a count of "50" cases/families reported worldwide [ORPHA:712]. Other sources give higher counts. A 2019 series says "about 60 cases of GPI deficiency have been described, and more than 40 mutations have been reported at the nucleotide level" [PMID:31133865]. A 2024 case report states "About 90 cases are reported worldwide" [PMID:38539245]. The counts differ (50, about 60, about 90); the retrieved sources do not explain why. The 2019 authors state that "the exact frequency of this disorder is not known and a diagnosis is often difficult to reach; this may be due to the lack of availability of the enzymatic assay, performed only in a few specialized centers" [PMID:31133865]. Under-diagnosis is therefore likely: six of that series' patients were first misdiagnosed (four as hereditary spherocytosis, one as thalassaemia, one as G6PD deficiency) [PMID:31133865].

GPI deficiency is "considered the second most common erythro-enzymopathy of anaerobic glycolysis, after pyruvate kinase deficiency" [PMID:31133865]. This ranks it among rare enzymopathies (see also [PMID:10916680]).

### Inheritance

The mode is autosomal recessive [MedGen:C0398561], [PMID:31133865]. A 1979 review stated that "The disease is inherited as an autosomal recessive, half of the patients are homozygotic, the others are double heterozygotes." [PMID:391302] Later series are broadly consistent. In the 12-patient Fermo series, "Seven patients were homozygote and four compounds heterozygotes for two different mutations" [PMID:31133865]. In one patient, only one variant was found despite full-gene sequencing [PMID:31133865]. Xu et al. found "Three patients were compound heterozygotes, and one patient was a homozygote of 247 C-->T/247 C-->T" [PMID:7989588]. Compound heterozygosity is documented in a Dutch patient with "a double heterozygous state for two different GPI deficient alleles" [PMID:870323]. It is also documented in Portuguese, Spanish and Japanese patients [PMID:27519939], [PMID:17041899], [PMID:8822954] and in a Chinese family [PMID:38561594].

### Penetrance, expressivity, anticipation and mosaicism

No quantitative penetrance estimate is available in the retrieved literature. Expressivity is highly variable: anaemia "can range from mild to severe" [MedGen:C0272064], and some patients are compensated whereas "others progress to severe, transfusion-dependent disease" [PMID:41250704]. Anticipation is not applicable for an autosomal recessive enzyme deficiency, and no retrieved source reports it. Germline mosaicism is not reported on any retrieved source.

### Carriers and heterozygote phenotype

In a family study, "Both parents were found to have 50% of normal red cell GPI activity", and each carried a different variant allele; their first affected child died of hydrops fetalis and a second affected child was treated successfully with exchange transfusion [PMID:469896]. In Kentucky/Indiana families "the enzyme variant can be detected in hematologically normal heterozygotes" [PMID:4443856]. In a Dutch family the deficient allele in parents and grandparents "was not accompanied by any sign of hemolysis, as for instance a shortened red-cell survival" [PMID:870323]. Carriers are therefore generally asymptomatic. One contrary observation is that in an Arab family "the residual activity of the enzyme in the RBC of obligate heterozygotes was comparable to that in the patient", although the carrier enzyme was "only slightly more labile than that in normal RBC" and no hemolysis occurred [PMID:6469574]. Activity level alone therefore does not always separate carriers from patients. No population carrier frequency is available in the retrieved literature.

### Recurrent variants, founder effects and consanguinity

The c.1040G>A (p.Arg347His) variant is the best-documented recurrent variant. In a single-centre cohort of 17 GPI-deficient children, "Sixteen of 17 patients had the pathogenic c.1040G > A (p.Arg347His) homozygous mutation in exon12 of the GPI gene, and one had the pathogenic c.1414C > T(p.Arg472Cys) homozygous mutation in exon 16" [PMID:34704234]. This analysis covered exon 12 only. In 35 Indian patients with hereditary nonspherocytic hemolytic anemia, a homozygous c.1040G>A (p.Arg347His) change was also found [PMID:31030358]. Neither Indian study states a founder effect, so the clustering suggests one but does not prove it. Fermo et al. found the same variant in two Turkish brothers and describe it as "already reported in literature in other unrelated patients of different ethnical origins" [PMID:31133865]. This argues for recurrence in several populations rather than one founder family. Reviews count 29 reported mutations in 2000 [PMID:10916680] and more than 40 by 2019 [PMID:31133865].

Consanguinity was "confirmed in one Turkish patient and suspected in another two families originating from small Italian villages" [PMID:31133865]. Consanguinity is not stated for the other cases in the retrieved literature.

### gnomAD population data (database)

gnomAD r4 lists 4610 GPI variants, including 911 missense and 39 stop-gained [ENSG:ENSG00000105220]. The summary reports exome allele counts of 28 for p.Arg347His (no homozygotes), 7 for p.Arg472His, 4 for p.Arg472Cys, 12 for p.Thr224Met and 83 for p.Gly87Cys [ENSG:ENSG00000105220]. p.Gly87Cys has the highest count among the selected variants, which conflicts with its predicted pathogenicity. These counts do not give a carrier frequency.

### Geographic and ethnic distribution

Cases are described worldwide [PMID:391302]. The retrieved sources include patients from Italy, Turkey, Pakistan and Romania [PMID:31133865]; India [PMID:34704234]; Japan [PMID:8822954]; Spain [PMID:17041899]; Portugal [PMID:27519939]; the Netherlands [PMID:870323]; Denmark [PMID:38539245]; China [PMID:38561594]; Saudi Arabia [PMID:41250704]; Bahrain [PMID:40688839]; and Arab families [PMID:6469574]. A 1993 case was reported as "the first report of GPI deficiency in a patient of Jewish descent" [PMID:8218542]. No ethnic predilection can be inferred, because reporting is uneven.

### Sex ratio and age distribution

Two small cohorts give sex ratios, and no larger analysis exists. In the 17-child Indian cohort, "The male-to-female ratio was 0.7:1" [PMID:34704234]. The Fermo series had "eight males, four females" [PMID:31133865]. Together these do not suggest a sex bias, as expected for an autosomal recessive disorder, but the numbers are too small to be conclusive. In the Indian cohort the "median age at diagnosis was 5.0 years" [PMID:34704234]. The same series had a median age at admission of 13 years (range 1 to 51), and "half of the cases in fact were diagnosed in adulthood (18 to 51 years)" despite early-onset anaemia [PMID:31133865]. Onset is at birth or early infancy in typical cases. In the Indian cohort, "82.3% of patients had severe neonatal jaundice" [PMID:34704234].

### Variability in neurological involvement

Orphanet lists intellectual disability as occasional (29-5%) [ORPHA:712]. In contrast, "None of the patients showed neurological symptoms attributable to GPI deficiency" in the Fermo series [PMID:31133865], and the 17-child Indian cohort showed "prominent lack of neurological manifestations" [PMID:34704234]. A screen of 35 Indian patients found that 15 "showed 35% to 70% loss of GPI activity, leading to neurological problems with HNSHA" [PMID:31030358]; that cohort included patients with neurological dysfunction.
## 10. Diagnostics

### Laboratory tests
**Hematology and hemolysis markers.** The picture is of chronic nonspherocytic hemolysis: "chronic macrocytic anemia at birth or early infancy, reticulocytosis, jaundice and splemomegaly associated with mild hepatomegaly" [PMID:31133865]. Two Portuguese patients had mild anemia with "macrocytosis, reticulocytosis, hyperbilirubinemia, hyperferritinemia and slight splenomegaly" [PMID:27519939]. The Hb values on that retrieved source are printed as g/mL, probably a typographical error for g/dL (curator flag). A Saudi boy had elevated LDH and ferritin, and the anemia was not due to iron deficiency [PMID:41250704]. Orphanet lists these HPO frequencies as "Frequent (79-30%)": jaundice, splenomegaly, reticulocytosis, nonspherocytic hemolytic anemia, hepatomegaly, decreased GPI level, unconjugated hyperbilirubinemia and increased LDH. For jaundice the line is "HP:0000952 Jaundice; frequency: Frequent (79-30%)" [ORPHA:712]. A hemolytic crisis can be severe. Hemoglobin fell from 8.6 to 5.8 g/dL in a child with a non-immune picture, and direct and indirect Coombs tests were negative [PMID:20516363].

**Red-cell morphology.** Smears are non-specific. One Indian infant had "35-40% of RBCs were acanthocytes and echinocytes" [PMID:28223188]. Orphanet lists poikilocytosis as occasional (29-5%) [ORPHA:712]. Spherocytes are not the defining feature (the disease is "nonspherocytic").

**RBC GPI enzyme assay.** The assay is the confirmatory biochemical test. Spectrophotometric measurement was used in an Indian cohort of 35 patients: "Out of 35 patients, 15 showed 35% to 70% loss of GPI activity" [PMID:31030358]. Availability is limited: "the exact frequency of this disorder is not known and a diagnosis is often difficult to reach; this may be due to the lack of availability of the enzymatic assay, performed only in a few specialized centers" [PMID:31133865]. Residual activity varies widely across reports (human cases):
- about 7% (homozygous p.Lys550Glu) and about 20% (compound heterozygote) [PMID:17041899];
- 11.8% and 18.8% of normal in two Japanese patients [PMID:8822954];
- 15% in a compound heterozygote, and about 89% loss in homozygous p.Arg472Cys siblings [PMID:28803808];
- "approximately 30% of normal" in an Arab boy [PMID:6469574];
- 50% of normal (15.5 IU/g Hb) in a girl with homozygous Phe307Leu [PMID:12737943].

Activity does not rank severity. That girl's activity was "higher than that found in a second patient expressing the same GPI variant, with a more severe clinical phenotype" [PMID:12737943].

**Heat stability.** The mutant enzyme is typically thermolabile. In one patient, "upon incubation at 45 C, greater than 90% of activity was lost within 15 min." [PMID:6469574]. Most variants share "heat instability and normal kinetics" [PMID:8822954].

**Heterozygote testing.** Parents of a patient with hydrops each had "50% of normal red cell GPI activity" [PMID:469896]. "the enzyme variant can be detected in hematologically normal heterozygotes" [PMID:4443856]. Contrary finding: in an Arab family, "the residual activity of the enzyme in the RBC of obligate heterozygotes was comparable to that in the patient". Heterozygote enzyme was only slightly more labile than normal, and there was no hemolysis [PMID:6469574]. Activity alone may therefore not separate carriers from patients, so thermolability or DNA testing helps.

### Biomarkers, imaging, biopsy
Beyond the enzyme assay and routine hemolysis indices, no validated disease-specific biomarker is in the retrieved literature. For iron status, a low hepcidin/ferritin ratio and raised soluble transferrin receptor were found in three patients, with iron overload [PMID:28803808]. No retrieved source describes imaging for diagnosis. Gallstones, cholecystitis and splenomegaly are listed as complications [PMID:38539245], so imaging is relevant only for these. Bone marrow showed "Erythroid hyperplasia with dysplastic features" in all three Czech/Slovak patients [PMID:28803808]. The retrieved sources contain no muscle biopsy data.

### Genetic testing
**Single-gene Sanger.** Exon 12 testing was used in Indian cohorts by SSCP, RFLP and Sanger sequencing [PMID:34704234]. In the p.Arg347His cohort, Sanger sequencing showed homozygous c.1040G>A, "which abolishes AciI restriction site" [PMID:31030358]. Exon-restricted testing would miss other variants such as exon 16 p.Arg472Cys [PMID:34704234]. Full-gene sequencing can still fail. In one of 12 Fermo patients, only one mutation was found despite full-gene sequencing [PMID:31133865].

**NGS panels (human clinical).**
- TruSight One: a homozygous p.Arg347His in a 6-month-old infant, "the first report of red cell GPI deficiency diagnosed using NGS-based resequencing", after G6PD deficiency, thalassemia, hemoglobinopathy, AIHA, HS and PK deficiency had been excluded [PMID:28223188].
- TruSight One (13 patients) or a customized 55-gene panel (the rest): GPI deficiency in 2 of 43 unexplained hemolytic anemia patients (p.Arg347His and novel p.Phe304Leu, GPI Chandigarh). "Overall, 63% cases received a definite diagnosis." PK deficiency was most frequent (8) [PMID:32036089].
- A custom 40-gene Ion PGM panel found "pathogenic mutations in all cases" in 10 test patients. Four had enzyme-gene mutations (GPI, TPI1, GSS) and four had membrane-gene mutations [PMID:27427187].

**WES and WGS.** WES diagnosed a homozygous likely pathogenic GPI variant in a 5-year-old Bahraini girl [PMID:40688839] and a Saudi boy [PMID:41250704]. WGS diagnosed a 27-year-old Danish woman after decades of anemia of unknown origin, with p.(Thr224Met) and novel p.(Tyr341Cys), "verified enzymatically" [PMID:38539245]. These are single-case reports, so no cohort diagnostic yield is available for WES or WGS. Targeted capture sequencing resolved a family with c.633+3A>G and c.295G>T, with splicing tested in a minigene assay [PMID:37430284].

**Test availability.** GTR lists 46 records for GPI[gene]. Nine have GPI-specific names, and 37 are multi-gene panels, exomes or other non-specific entries [GTR:GPI-gene-tests]. Orphanet maps the disease to OMIM:613470 [ORPHA:712].

**Not relevant or established:** CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not described. No omics-based diagnostic is established.

### Clinical criteria and differential diagnosis
No formal diagnostic criteria are in the retrieved literature. The Jamwal 2020 cohort began from clinical and "stepwise conventional laboratory tests" before sequencing [PMID:32036089]. Diagnosis is often late. "half of the cases in fact were diagnosed in adulthood (18 to 51 years)", and six of 12 were first misdiagnosed: hereditary spherocytosis (4), thalassaemia (1) and G6PD deficiency (1) [PMID:31133865]. The differential covers PK deficiency, the most common glycolytic enzymopathy, with GPI deficiency second [PMID:10916680]. It also covers G6PD deficiency, hereditary spherocytosis and other membrane disorders (SPTB, ANK1, SLC4A1 and EPB41 mutations in a panel cohort [PMID:27427187]), other enzymopathies (TPI1, GSS [PMID:27427187]), thalassemia, hemoglobinopathies and AIHA [PMID:28223188]. Distinguishing features in the retrieved literature are limited. Coombs-negative hemolysis argues against immune hemolysis [PMID:20516363]. The defining finding is a reduced red-cell GPI assay, or biallelic GPI variants, once these other causes are excluded.

### Screening and prenatal diagnosis
No newborn screening for GPI deficiency is described in the retrieved literature. Prenatal diagnosis by amniocentesis was done at 28 weeks: "Examination of amniotic cells obtained by amniocentesis on the mother at 28 weeks" [PMID:469896]. When parents decline invasive testing, "ultrasound monitoring of fetuses at risk is feasible" [PMID:26509025].
## 11. Outcome/Prognosis

### Survival and mortality
No survival statistics, life-expectancy estimates or registry follow-up exist for GPI deficiency in the retrieved literature; the literature is case reports and small series (human clinical). Orphanet records only 50 cases/families worldwide [ORPHA:712], and a 2024 case report cites about 90 reported cases [PMID:38539245]. Life expectancy is therefore unknown. One 2025 case report's background states "Clinical severity varies significantly, yet most affected individuals exhibit normal growth and life expectancy." [PMID:41250704] This is a narrative background statement.

Deaths are documented at the severe end. MedGen states "In the most severe cases, affected individuals do not survive to birth." [MedGen:C0272064] A first child with "severe haemolysis and hydrops fetalis" died at 3 hours [PMID:469896]. Ravindranath and colleagues, introducing their hydrops case, cited an earlier review by Matthay and Mentzer of erythrocyte enzymopathies in newborns: "Death occurred within a few hours of birth in only 4 of 260 cases recently reviewed by Matthay and Mentzer.1 One patient was deficient in glucose phosphate isomerase" [PMID:3796702]. Hydrops fetalis is called "The most severe one can present as hydrops fetalis." [PMID:31415279] In a Kentucky/Indiana family series, "Three deaths occurred in young patients who did not receive adequate transfusions of blood or whose parents refused to permit splenectomy." [PMID:4443856] The same series says "no patient has died of infection". [PMID:4443856]

### Adult survivors
Survival into adulthood is documented. The 1987 hydrops fetalis patient was re-contacted after thirty years as a 36-year-old who "has moderate anemia but requires no transfusions except with some intercurrent illnesses." [PMID:29227722] In the Italian-led series of 12 patients (median follow-up 18 years), "half of the cases in fact were diagnosed in adulthood (18 to 51 years)" [PMID:31133865]. A 27-year-old woman had lifelong anaemia before whole-genome diagnosis [PMID:38539245]. A 23-year-old Israeli patient needed transfusion from age 1 year, and after splenectomy at 6 years "the requirement for blood transfusions diminished drastically" [PMID:7927011].

### Morbidity, disability and quality of life
Hutton reported "Growth and development have been surprisingly normal" and "No patient has required regular transfusion of blood after puberty." [PMID:4443856] Disability is mostly transfusion dependence in childhood. A 6-year-old boy had "severe hemolytic anemia" with haemoglobin below normal despite frequent transfusions [PMID:39836218]. Neurological disability is uncommon. Fermo reported that "None of the patients showed neurological symptoms attributable to GPI deficiency." [PMID:31133865] A 17-child Indian cohort reported "prominent lack of neurological manifestations", with "13.3% had subtle neurological manifestations" [PMID:34704234]. Orphanet nevertheless lists intellectual disability as occasional (29-5%) [ORPHA:712]. One compound heterozygous girl developed "cerebella ataxia since 5 years old" [PMID:31415279]. No validated quality-of-life instrument or patient-reported outcome study has been published in the retrieved literature. The only statement is the HSCT authors' claim of "improvement of quality of life" in two patients [PMID:39836218].

### Complications

**Haemolytic crises.** Infection-triggered crises are described: "hemolytic crises, which can be triggered by bacterial or viral infections" [MedGen:C0272064]. Post-splenectomy transfusion was "restricted to hemolytic crises following intercurrent febrile illnesses" [PMID:7927011]. Drug-associated acute haemolysis is a single case: Hb fell to 5.8 g/dL within 24 h of amoxicillin [PMID:20516363].

**Iron overload.** Iron overload is a concern: "vigilant monitoring for potential iron overload" is advised, and a patient had elevated LDH and ferritin [PMID:41250704]. Three Czech/Slovak patients had a "Low hepcidin/ferritin ratio and elevated soluble transferrin receptor", suggesting iron loading from disturbed erythropoiesis in addition to transfusion [PMID:28803808]. A case report is titled "Transfusional hemochromatosis complicated by hepatocellular carcinoma in a patient with glucose-6-phosphate isomerase deficiency." [PMID:42822583] Only the title was available, so outcome details are unknown.

**Gallbladder disease.** Orphanet lists cholecystitis and pigment gallstones as occasional (29-5%) [ORPHA:712]. A phenobarbital report suggests "Early phenobarbital treatment may prevent the development of cholelithiasis in patients with chronic hemolysis." [PMID:7449787] This is an author suggestion, not GPI-specific data.

**Avascular necrosis.** A 6-year-old with homozygous p.F185I had bilateral femoral head avascular necrosis; the authors state "to date, there is no literature reporting on femoral head avascular necrosis as a complication of GPI." [PMID:36110108] After traction, spica splint and 12 months of non-weight-bearing rehabilitation, "the area of avascular necrosis of the femoral head had decreased." [PMID:36110108]

**Extramedullary haematopoiesis / adrenal mass.** In a woman followed 11 years, a left adrenal lesion grew "from 1.2 cm to 6 cm" and was "a biochemically non-functioning adrenal incidentaloma", with extramedullary haematopoiesis noted as a radiological mimic of malignancy [PMID:41939590].

### Recovery potential
Splenectomy "generally abolishes the requirement for blood transfusion." [PMID:4443856] Allogeneic peripheral blood stem cell transplantation in two 6-year-olds left "no anemia post-transplantation" [PMID:39836218]. Alotaibi states splenectomy outcomes "remain inconsistent." [PMID:41250704] Treatment is detailed in Section 12.

### Prognostic factors and biomarkers
No validated prognostic model exists. Severity ranges from mild to severe [MedGen:C0272064]. Residual activity: one patient with 15% residual activity (compound heterozygous p.Ser160Pro/p.Arg472Cys) and two siblings homozygous for p.Arg472Cys who "lost approximately 89% of their GPI activity" are described [PMID:28803808]. No cohort-level correlation between activity and outcome is in the retrieved literature. Genotype: p.Arg347His homozygosity occurred in 16 of 17 Indian children, who had severe neonatal jaundice in 82.3% [PMID:34704234]. Neurological involvement was proposed to reflect misfolding mutations (GPI Homburg: H20P/L339P) that "destroy both catalytic (GPI) and neurotrophic (NLK) activities" [PMID:9856489]. This is a hypothesis from one family. Candidate biomarkers from case descriptions, not validated: haemoglobin, LDH, ferritin [PMID:41250704], hepcidin/ferritin and soluble transferrin receptor [PMID:28803808].
## 12. Treatment

No guideline, randomised trial or controlled study of any GPI deficiency treatment was found in the retrieved literature, and no clinical trials were found. Management evidence is case reports and small series (human clinical). One review-style statement is "Management involves supportive care, primarily through intermittent transfusions, folic acid supplementation" [PMID:41250704].

### Supportive care and transfusion
Transfusion is the mainstay. A Kentucky/Indiana series of eight children found "All affected children were severely anemic in early life" [PMID:4443856]. Transfusion needs vary. A German girl with recurrent crises had a transfusion "Only once did the patient require blood transfusion during a crisis." [PMID:6839028], and a Dutch patient's "trivial infections could often trigger an increase in hemolysis requiring treatment by blood transfusions" [PMID:870323]. Others are transfusion-dependent [PMID:41250704; PMID:39836218]. Neonatal and fetal care: a compound heterozygote with a hydropic sibling "was successfully treated by immediate exchange transfusion and subsequent blood transfusions" [PMID:469896]. "Intrauterine transfusion can be effective for the treatment of severe fetal anemia due to GPI deficiency." [PMID:26509025] The same report says "When parents decline invasive testing, ultrasound monitoring of fetuses at risk is feasible." [PMID:26509025] Prenatal diagnosis by amniocentesis at 28 weeks has been done [PMID:469896]. Phototherapy for neonatal jaundice is not described in the retrieved literature, although 82.3% of an Indian cohort had severe neonatal jaundice [PMID:34704234].

### Pharmacotherapy

**Folic acid.** Given routinely as supportive care [PMID:41250704; PMID:40688839]. No efficacy data exist.

**Vitamin D.** One 5-year-old girl received "blood transfusions, folic acid, vitamin D supplementation, and iron chelation therapy" [PMID:40688839]. There is no evidence beyond this report.

**Iron chelation.** Used in that girl [PMID:40688839]. Alotaibi advises "vigilant monitoring for potential iron overload" [PMID:41250704]. The agent, dose and outcomes are not in the retrieved literature. A case of transfusional hemochromatosis with hepatocellular carcinoma exists but only the title was available [PMID:42822583].

**Phenobarbital.** "Long-term phenobarbital treatment (2 mg/kg body weight/day) permanently reduced hyperbilirubinemia" in one GPI-deficient patient. It is "recommended in patients with congenital hemolytic anemia in whom hyperbilirubinemia is not improved by splenectomy or in whom splenectomy is not indicated." [PMID:7449787] This is a single-patient recommendation, not a controlled study.

**Pharmacogenomics.** None known; no retrieved source reports a pharmacogenomic association or dosing guidance.

**Drug-triggered haemolysis.** A 3-year-old with GPI deficiency developed non-immune haemolysis after amoxicillin: Hb fell from 8.6 to 5.8 g/dL, and "Results of the direct and indirect Coomb's tests were negative and the acute hemolytic phase ended spontaneously 8 days after amoxicillin withdrawal" [PMID:20516363]. The authors propose impaired free-radical removal (hypothesis from one case). They note "All previous cases of amoxicillin-induced hemolytic anemia have been attributed to an immune mechanism." [PMID:20516363] No systematic list of drugs to avoid is available.

### Surgery
**Total splenectomy.** Hutton: "Splenectomy generally abolishes the requirement for blood transfusion." [PMID:4443856] The Israeli patient had a drastic fall in transfusion need after splenectomy at age 6, with residual crises after febrile illnesses [PMID:7927011]. The largest modern GPI-specific cohort, 17 Indian children, agrees: "Splenectomized patients required fewer transfusions." [PMID:34704234] Those authors also emphasise the benefit of splenectomy. Two case reports describe GPI haemolysis as "often ameliorated by splenectomy" [PMID:7927011] or "ameliorated by splenectomy" [PMID:8218542]. Fermo and colleagues, reporting the largest series, take an intermediate position: "Splenectomy does not always result in the amelioration of anemia but may be considered in transfusion-dependent patients to reduce transfusion intervals" [PMID:31133865]. A more sceptical note comes from a 2025 case report: "Although splenectomy has been attempted in certain individuals, the therapeutic outcomes remain inconsistent." [PMID:41250704] Phenobarbital is suggested when hyperbilirubinemia persists after splenectomy [PMID:7449787]. Three Hutton deaths involved parents who refused splenectomy or inadequate transfusion [PMID:4443856]. The retrieved sources report no post-splenectomy sepsis in GPI patients, and Hutton reported "no patient has died of infection" [PMID:4443856].

**Partial splenectomy.** A 2026 retrospective cohort of 14 transfusion-dependent congenital haemolytic anaemia children (median age 23 months) reported "8/14 (57%) patients became transfusion-free, with a median Hb of 10.3 g/dL at last follow-up." Five (36%) later needed total splenectomy, after which all were transfusion-free, and "No episode of mortality, sepsis, or thrombosis occurred." [PMID:42862458] The abstract does not state how many had GPI deficiency, so this is not GPI-specific evidence.

**Cholecystectomy.** Gallstones and cholecystitis are listed as occasional [ORPHA:712], but no retrieved source describes cholecystectomy in GPI deficiency.

### Haematopoietic stem cell transplantation
Two unrelated 6-year-old boys with novel GPI missense variants had Hb below normal despite frequent transfusions, and after allogeneic peripheral blood stem cell transplantation "there was no anemia post-transplantation." [PMID:39836218] The authors conclude "Allo-HSCT offers an acceptable therapeutic efficacy and improvement of quality of life in HNSHA patients with GPI mutations." [PMID:39836218] The evidence is n=2; donor type, conditioning, long-term follow-up and complications are not on the retrieved source.

### Rehabilitation and orthopaedic care
For bilateral femoral head avascular necrosis, treatment was traction, a spica splint and 12 months of non-weight-bearing rehabilitation. The authors recommend "Careful investigation of GPI children with abnormal gait is recommended to avoid misdiagnosis" [PMID:36110108].

### Not reported
Gene therapy, RNA-based or targeted therapy, and immunotherapy have not been reported in GPI deficiency in the retrieved literature. Pyruvate kinase activators have not been studied in GPI deficiency in any retrieved source, so no claim is made. Treatment adverse events are documented only as the lack of mortality, sepsis or thrombosis in the mixed partial-splenectomy cohort [PMID:42862458].

### Treatment strategy (synthesised from the above; not a guideline)
The synthesised sequence of management steps is as follows. (1) Prenatal or neonatal: ultrasound surveillance of at-risk fetuses, intrauterine transfusion for severe fetal anaemia, and exchange transfusion at birth if needed [PMID:26509025; PMID:469896]. (2) Childhood: supportive transfusion with folic acid for chronic haemolysis, with extra transfusion during infections [PMID:870323; PMID:41250704]. (3) If transfusion-dependent, consider splenectomy (total, or partial in young children, with the caveat above) [PMID:4443856; PMID:42862458]. (4) Monitor iron and consider chelation [PMID:41250704; PMID:40688839]. (5) Phenobarbital for persistent hyperbilirubinemia [PMID:7449787]. (6) Allo-HSCT is an option reported in two refractory cases [PMID:39836218].

### Suggested NCIT terms (curator suggestions; verify)
Splenectomy; Partial Splenectomy; Blood Transfusion; Exchange Transfusion; Intrauterine Transfusion; Phototherapy; Folic Acid; Vitamin D (supplementation); Iron Chelation Therapy; Cholecystectomy; Traction; Rehabilitation. Codes I am reasonably confident of: Hematopoietic Stem Cell Transplantation (NCIT:C15431) and Phenobarbital (NCIT:C739). Codes for the other terms are omitted because I am not confident of them.
## 13. Prevention

### Primary prevention
No primary prevention exists beyond genetic counseling and prenatal diagnosis for at-risk couples. The disease is monogenic and recessive [MedGen:C0398561]. No retrieved source describes a population strategy.

### Genetic counseling and carrier testing
Inheritance is autosomal recessive [PMID:31133865]. As general inheritance logic (not from a retrieved source), each pregnancy of two carrier parents has a 25% risk of an affected child. Parents are often hematologically normal carriers. In one family, both parents had "50% of normal red cell GPI activity" and each carried a different variant allele [PMID:469896]. In a Dutch family, carriers had no shortened red-cell survival [PMID:870323]. Enzyme-based carrier detection is imperfect, because obligate heterozygotes in one family had residual activity "comparable to that in the patient" [PMID:6469574]. Molecular testing is therefore preferable once the familial variants are known. A panel-sequencing study reported that "Timely determination of etiology was helpful in diagnosis, genetic counseling, and offering a prenatal diagnosis." [PMID:32036089].

### Secondary prevention (early detection)
Early diagnosis matters because it is often delayed: "half of the cases in fact were diagnosed in adulthood (18 to 51 years)" [PMID:31133865]. Prenatal diagnosis has been done by amniocentesis at 28 weeks in a family where the first child had died with hydrops fetalis [PMID:469896]. Where parents decline invasive testing, "ultrasound monitoring of fetuses at risk is feasible", and "Intrauterine transfusion can be effective for the treatment of severe fetal anemia due to GPI deficiency." [PMID:26509025] (single case report). A second affected child was treated by "immediate exchange transfusion and subsequent blood transfusions" [PMID:469896].

### Screening
No newborn screening program is described in the retrieved literature, and none is established for this disease.

### Tertiary prevention (complications)

**Triggers.** Infections precipitate crises [PMID:870323] [MedGen:C0272064]. Prompt infection management is therefore sensible, but the retrieved sources give no formal protocol. Amoxicillin precipitated non-immune hemolysis in one child [PMID:20516363]. Caution with drugs is a reasonable inference, but no drug-avoidance list is supported.

**Transfusion adequacy.** In an early two-family series, "Three deaths occurred in young patients who did not receive adequate transfusions of blood or whose parents refused to permit splenectomy." [PMID:4443856].

**Splenectomy** reduced transfusion need in several reports. "Splenectomy generally abolishes the requirement for blood transfusion." [PMID:4443856]. A 2025 case report notes that "the therapeutic outcomes remain inconsistent" [PMID:41250704].

**Iron overload.** "vigilant monitoring for potential iron overload" is recommended [PMID:41250704]. A Bahraini girl received iron chelation [PMID:40688839]. Low hepcidin/ferritin in some patients suggests iron overload can arise through disturbed erythropoiesis [PMID:28803808].

**Gallstones.** Gallstones and cholecystitis are listed complications [PMID:38539245]. The retrieved sources describe no screening or prophylactic surgery.

### Prophylaxis
Folic acid supplementation is part of supportive care: "Management involves supportive care, primarily through intermittent transfusions, folic acid supplementation" [PMID:41250704]. A Bahraini patient also received folic acid and vitamin D [PMID:40688839]. No controlled data show that folate prevents complications.

### Immunization and public health
No retrieved source provides immunization advice specific to GPI deficiency. Public-health measures are not applicable for this ultra-rare disease; Orphanet gives a point prevalence class of <1 / 1 000 000 [ORPHA:712].
## 14. Other Species / Natural Disease

### Species with GPI orthologs

All ortholog Gene IDs and taxon IDs below were confirmed against NCBI Gene and NCBI Taxonomy records (database evidence) [NCBIGene:14751; NCBIGene:246094; NCBIGene:246095; NCBIGene:35886; NCBIGene:173227; NCBIGene:852495; NCBITaxon:9606; NCBITaxon:10090; NCBITaxon:7955; NCBITaxon:7227; NCBITaxon:6239; NCBITaxon:4932; NCBITaxon:559292].

| Species (NCBI Taxon) | Ortholog gene (NCBI Gene ID) | Experimental support in retrieved sources |
|---|---|---|
| Human, Homo sapiens (NCBITaxon:9606) | GPI (2821) [NCBIGene:2821] | Gene and protein records [UniProt:P06744] |
| Mouse, Mus musculus (NCBITaxon:10090) | Gpi1 (14751) [NCBIGene:14751] | Point-mutant and null alleles [PMID:8417789; PMID:2272513] |
| Zebrafish, Danio rerio (NCBITaxon:7955) | gpia (246094), gpib (246095) [NCBIGene:246094; NCBIGene:246095] | Gene records only; no zebrafish disease model found |
| Fruit fly, Drosophila melanogaster (NCBITaxon:7227) | Pgi (35886) [NCBIGene:35886] | Pgi knockouts [PMID:17159148] |
| Nematode, Caenorhabditis elegans (NCBITaxon:6239) | gpi-1 (173227) [NCBIGene:173227] | RNAi screen and CRISPR knockout preprint [PMID:24882066; DOI:10.1101/2025.11.09.687253] |
| Budding yeast, Saccharomyces cerevisiae (NCBITaxon:4932; reference strain S288C NCBITaxon:559292) | PGI1 (852495) [NCBIGene:852495] | pgi1 deletion strains [PMID:36456947; PMID:8435847] |

The zebrafish, fly, worm and yeast gene records each state that the gene is "Orthologous to human GPI (glucose-6-phosphate isomerase)." [NCBIGene:246094]. They also note that the "Human ortholog(s) of this gene implicated in arthritis; congenital hemolytic anemia (multiple); intellectual disability; and neuromuscular disease." [NCBIGene:35886]. The mouse Gpi1 record describes the same moonlighting functions as the human gene: "Extracellularly, the encoded protein (also referred to as neuroleukin) functions as a neurotrophic factor" [NCBIGene:14751]. The human UniProt record describes a 558-residue protein: "FT   CHAIN           2..558" [UniProt:P06744].

### Natural disease in non-human species

The retrieved evidence contains no naturally occurring GPI deficiency in dogs, other domestic animals or wild species, and no breed-associated disease. No OMIA entry was found. The only non-human mammalian hereditary GPI deficiency in the retrieved literature is the mouse, and these were laboratory mutant lines rather than a disease recognised in animal populations (the abstract does not state how the mutations arose): "The first two mutations causing hereditary glucose-6-phosphate isomerase (GPI) deficiency associated with chronic nonspherocytic hemolytic anemia in nonhuman mammals are described in the mouse." [PMID:8417789] (model organism; see section 15). Whether natural cases exist in other species could not be established from the retrieved sources.

### Comparative pathology

Mouse homozygous mutants reproduce a hemolytic syndrome (lower hematocrit and hemoglobin, higher reticulocytes and plasma bilirubin, hepatosplenomegaly) and, notably, heterozygotes were hematologically normal [PMID:8417789], whereas the human disease is defined by biallelic variants. Complete loss of function is more severe in mouse than the partial deficiency seen in anemia: a Gpi-1 null allele was "presumed to be embryonic lethal" when homozygous [PMID:2272513]. In Drosophila, Pgi activity could fall to 17% or less without any flight decline [PMID:17159148], indicating species- and tissue-specific tolerance of reduced activity. The retrieved sources do not allow a comparison of neurological disease across species; moonlighting (neuroleukin/autocrine motility factor) functions are described in the gene record [NCBIGene:2821].

### Evolutionary conservation

Functional complementation across kingdoms supports deep conservation of the catalytic role: E. coli and Drosophila phosphoglucose isomerases, which "show respectively little and no sequence homology to the corresponding yeast enzymes, fully restored wild-type properties when their genes were expressed in yeast deletion mutants" [PMID:8435847] (in vitro / yeast genetics). Neuroprotective effects of GPI against alpha-synuclein toxicity, found in C. elegans, were "further validated the conserved nature of GPI neuroprotection" in Drosophila and mouse primary neurons [PMID:24882066].

### Zoonotic potential

Not applicable: GPI deficiency is an inherited metabolic disorder, and no evidence in the retrieved literature suggests transmission between species.
## 15. Model Organisms

No model in the retrieved literature is a knock-in of a specific human GPI variant; the models below are laboratory-derived mouse point-mutant and null alleles (the Merkle abstract does not state how the point mutations arose), RNAi/CRISPR knockouts and cell-based systems. Evidence types are tagged.

### Mouse

**Gpi-1 point-mutant lines — model organism.** Homozygous mutants recapitulate chronic nonspherocytic hemolytic anemia: "a diminished erythrocyte number, lower hematocrit, lower hemoglobin, higher number of reticulocytes and plasma bilirubin concentration" [PMID:8417789]. They also showed "hepatosplenomegaly and typical adaptations to hypoxia" [PMID:8417789] and reduced body weight and increased lethality "both correlated with the degree of enzyme deficiency in tissues" [PMID:8417789]. Mutant erythrocytes had "an increased concentration of glucose-6-phosphate and normal or decreased concentrations of glycolytic metabolites following the enzymatic block" [PMID:8417789]. Contrary/limitation: the syndrome "was exclusively manifested in homozygous mutants" and heterozygote erythrocyte glycolytic intermediates, adenine nucleotides and metabolic rate were not significantly altered [PMID:8417789]. The authors "support that these murine mutants are excellent animal models for the human disease" [PMID:8417789]. The retrieved source does not report neurological phenotypes.

**Gpi-1 null (Gpi-1sa-m1H) — model organism.** "No offspring homozygous for the null allele were produced by intercrossing two heterozygotes, so the homozygous condition was presumed to be embryonic lethal." [PMID:2272513]. Homozygous null embryos were present at about the expected frequency at 6.5 and 7.5 dpc (37/165; 22.4%), but by 8.5 days "most homozygous null embryos were developmentally retarded" [PMID:2272513]; oocyte-coded GPI-1 persists only until 5.5 or 6.5 days [PMID:2272513]. Limitation: lethality precludes study of adult tissues; this contrasts with the viable but anemic point mutants. Application: role of GPI in early embryogenesis.

**Oxr1 knockout / Gpi1 interaction — model organism.** In the ataxic Oxr1 knockout cerebellum there is "a dysregulation of metabolites of glucose metabolism at the pre-symptomatic stage" and "the level of Gpi1 oligomerisation is disrupted when Oxr1 is deleted in vivo" [PMID:29905912]. This is a model of Oxr1 loss, not of GPI deficiency; its use is to study Gpi1's neuroprotective/cytokine roles ("additional and less well-understood roles of Gpi1 as a cytokine and neuroprotective factor") [PMID:29905912].

### Drosophila

P-element excision produced "full and partial knockouts of seven metabolic genes" including Pgi, with tethered flight as readout [PMID:17159148]. Pgi, phosphoglucomutase and triosephosphate isomerase "fail to show any decline in flight performance even when activity levels are reduced to 17% or less" [PMID:17159148], with "strong genetic dominance down to low levels of activity" for near-equilibrium enzymes [PMID:17159148]. Limitation: flight is a single phenotype and no erythroid analogue exists; the retrieved source does not report phenotype of complete Pgi nulls. Application: metabolic control analysis. Drosophila was also used to validate GPI neuroprotection against alpha-synuclein [PMID:24882066].

### C. elegans

An RNAi screen identified GPI-1 as "a daf-2-regulated modifier that acts independent of the downstream cytoprotective transcription factor DAF-16/FOXO to modulate neuroprotection" in alpha-synuclein dopaminergic neurodegeneration [PMID:24882066]. A CRISPR gpi-1 knockout (ola516; bioRxiv preprint, not peer reviewed) "exhibited severe embryonic lethality" [DOI:10.1101/2025.11.09.687253], was slow growing, "failed to elevate FBP following acute hypoxia" in AIY neurons, and across all neurons was "unable to sustain increases in glycolysis after hypoxia" [DOI:10.1101/2025.11.09.687253]. Preprint findings need confirmation.

### Yeast

Heterologous E. coli and Drosophila isomerases "fully restored wild-type properties" in yeast PGI deletion mutants [PMID:8435847] (functional complementation). In pgi1Δ strains there was "the expected accumulation of intermediates upstream of the Pgi1p reaction on D-glucose and downstream intermediates on D-xylose", and sensing of glucose and galactose was "more affected" than fructose or xylose [PMID:36456947]. No disease phenotype.

### Cell-based and in vitro systems

- Recombinant human GPI (GST fusion in E. coli) of four disease mutations T5I, T224M, Q343R, D539N: "each mutation caused reduced thermal stability"; Q343R "showed high Km for both G6P and F6P"; D539N "showed significantly decreased affinity only for F6P" [PMID:9616041].
- Neuroblastoma bioassay: reduced (monomeric) GPI induced "enhanced neurite extension at a reduced proliferation rate"; "The nonreduced commercial form of GPI, probably the dimer, was found to be inactive in this bioassay." [PMID:2547084]. Neuroleukin culture assays: [PMID:3764429].
- Tumour spheroids (MCF-7 multicellular spheroids) for GPI/AMF: inhibitors erythrose-4-phosphate or 6-phosphogluconate decreased extracellular activity ">80%" [PMID:24440856]; cultured-cell findings, in vivo relevance not tested.

### Resources

MGI, FlyBase, WormBase, SGD and ZFIN are the expected curated resources; no retrieved source documents their GPI entries, so none are cited here. No zebrafish GPI model is described in the retrieved literature.

### Summary table

| Model | Type | Recapitulates | Limitation | Source |
|---|---|---|---|---|
| Mouse Gpi-1 point mutants | Point mutants, in vivo | Hemolytic anemia, hepatosplenomegaly | Only homozygotes affected | [PMID:8417789] |
| Mouse Gpi-1 null | Null allele | None (embryonic lethal) | Lethal by ~8.5 dpc | [PMID:2272513] |
| Mouse Oxr1 KO | Gene KO | Cerebellar glucose dysregulation, Gpi1 oligomer loss | Not a GPI mutant | [PMID:29905912] |
| Drosophila Pgi | P-element excision | Flight unaffected to 17% activity | Not disease-like | [PMID:17159148] |
| C. elegans gpi-1 | RNAi; CRISPR KO | Neuroprotection; embryonic lethality | KO is preprint | [PMID:24882066]; [DOI:10.1101/2025.11.09.687253] |
| Yeast pgi1Δ | Deletion | Metabolite accumulation | No disease phenotype | [PMID:36456947]; [PMID:8435847] |
| Recombinant enzymes; cell assays | In vitro | Stability/kinetics; neurite, spheroid effects | Not whole organism | [PMID:9616041]; [PMID:2547084]; [PMID:24440856] |

## Open Questions

These gaps were reported by the section writers and retrievers, or come from sub-questions in the plan that the evidence did not cover.

**Epidemiology.** No population-based prevalence or incidence study exists. Case counts conflict (50 / about 60 / about 90), and so does the date of the first report (1967 vs 1968). There are no carrier frequencies from population screening, no sex-ratio or age-distribution analysis beyond two small cohorts (male:female 0.7:1 in 17 Indian children; 8 males and 4 females in an Italian-led series), and no formal founder-effect study of p.Arg347His in South Asia.

**Neurological phenotype.** Is neuromuscular disease part of GPI deficiency or a feature of rare alleles? Orphanet/MedGen and Kedar 2019 report neurological involvement. Fermo 2019 and Sampagar 2022 found essentially none. No study tests directly whether loss of neuroleukin/AMF moonlighting activity causes the neurological signs, and muscle pathology rests on one patient (GPI Homburg).

**Mechanism.** There are no direct measurements in GPI-deficient red cells of ATP, 2,3-DPG, pentose-phosphate flux or glutathione, and no rheology data. No transcriptomic, proteomic, metabolomic, single-cell or epigenomic data exist beyond one single-patient multi-omics case report with a CpG-methylation hypothesis.

**Genotype–phenotype.** No cohort links residual enzyme activity or genotype to severity. Heterozygote enzyme activity can overlap with patient values, which limits carrier detection by enzyme assay. The full OMIM allelic-variant list could not be retrieved (omim.org blocked access), and HGVS/legacy nomenclature mapping was not verified systematically.

**Natural history and prognosis.** There are no survival, life-expectancy or quality-of-life (EQ-5D, SF-36, PROMIS) data. There is no registry-based natural history and no systematic data on how often gallstones, iron overload or hydrops occur. The transfusional hemochromatosis with HCC case (PMID:42822583) was available by title only.

**Treatment.** There are no controlled or cohort data on splenectomy, partial splenectomy (GPI subgroup not reported), cholecystectomy, chelation agents or HSCT (n=2, with no long-term follow-up). Pyruvate-kinase activators, gene therapy and other experimental approaches have not been studied in GPI deficiency, and no GPI-deficiency trials were found on ClinicalTrials.gov.

**Diagnostics and prevention.** There are no consensus diagnostic criteria and no published reference ranges for the GPI activity assay in the retrieved sources. No newborn screening exists, and there is no GPI-specific guidance on prenatal testing or genetic counseling.

**Other species.** No naturally occurring GPI deficiency was found in dogs or other animals, and no OMIA entry. No zebrafish model and no knock-in of a human GPI variant were identified. Ortholog Gene IDs and NCBI Taxon IDs in Section 14 are confirmed from NCBI records.

## References

- ClinVar:GPI-gene-query-2026-12-03 ClinVar GPI variant counts by clinical significance (E-utilities query). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=GPI[gene] evidence: citations/clinvar-2026-gpi-query-counts.md
- ClinVar:VCV000013640; ClinVar:VCV000013642; ClinVar:VCV000013643; ClinVar:VCV001176072; ClinVar:VCV001679425; ClinVar:VCV002436673 ClinVar records for recurrent GPI variants (p.Arg347His, p.Thr224Met, p.Arg472Cys, p.Arg472His, p.Asp539Asn, p.Arg347Cys). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=13640,13643,1176072,2436673,13642,1679425 evidence: citations/clinvar-2026-gpi-recurrent-variants.md
- DOI:10.1101/2025.11.09.687253 Spatial Partitioning of Core Glycolysis Enables Tissue-Specific Metabolic Flux (bioRxiv preprint, 2025). https://www.biorxiv.org/content/10.1101/2025.11.09.687253v1.full.pdf evidence: citations/celegans-2025-spatial-partitioning-core-glycolysis.md
- ENSG:ENSG00000105220 gnomAD v4 GPI gene variant summary (GRCh38, gnomad_r4). https://gnomad.broadinstitute.org/api (GraphQL gene(gene_symbol: GPI), dataset gnomad_r4) evidence: citations/gnomad-r4-2026-gpi-variant-summary.md
- GTR:GPI-gene-tests Genetic Testing Registry (GTR) records for GPI and glucose phosphate isomerase deficiency. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gtr&term=GPI[gene] evidence: citations/gtr-2026-gpi-test-counts.md
- HPA:ENSG00000105220 GPI protein expression summary - The Human Protein Atlas. https://www.proteinatlas.org/ENSG00000105220-GPI/tissue evidence: citations/hpa-gpi-tissue-expression.md
- MONDO:0013275 MONDO:0013275 hemolytic anemia due to glucophosphate isomerase deficiency (EBI OLS record). https://www.ebi.ac.uk/ols4/api/search?q=glucose+phosphate+isomerase+deficiency&ontology=mondo&rows=1 evidence: citations/mondo-undated-0013275-gpi-deficiency.md
- MedGen:C0272064; MedGen:C0398561 MedGen concepts for glucose phosphate isomerase deficiency (C0398561) and HNSHA due to GPI deficiency (C0272064). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=medgen&id=584934,543776 evidence: citations/medgen-2026-gpi-deficiency-concepts.md
- NCBIGene:14751; NCBIGene:173227; NCBIGene:246094; NCBIGene:246095; NCBIGene:35886; NCBIGene:852495; NCBITaxon:10090; NCBITaxon:4932; NCBITaxon:559292; NCBITaxon:6239; NCBITaxon:7227; NCBITaxon:7955; NCBITaxon:9606 NCBI Gene and Taxonomy records for GPI orthologs. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=14751,246094,246095,35886,173227,852495&retmode=json ; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=taxonomy&id=9606,10090,7955,7227,6239,4932,559292&retmode=json evidence: citations/ncbi-2026-gpi-orthologs-taxonomy.md
- NCBIGene:2821 GPI glucose-6-phosphate isomerase [Homo sapiens (human)] - Gene - NCBI (Gene ID 2821) - summary. https://www.ncbi.nlm.nih.gov/gene/2821 evidence: citations/ncbi-gene-2821-gpi-summary.md
- OMIM:172400; OMIM:613470 OMIM 172400 (GPI gene) and 613470 (CNSHA4) record titles via NCBI OMIM esummary. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=omim&id=172400,613470 evidence: citations/omim-2026-172400-613470-esummary.md
- ORPHA:712 Hemolytic anemia due to glucophosphate isomerase deficiency (Orphanet ORPHA:712) - Orphadata record. https://api.orphadata.com/rd-cross-referencing/orphacodes/712 (also rd-epidemiology/orphacodes/712, rd-phenotypes/orphacodes/712) evidence: citations/orphanet-2026-orpha712-gpi-deficiency.md
- PMID:10916680 Glucose-6-phosphate isomerase deficiency. https://pubmed.ncbi.nlm.nih.gov/10916680/ evidence: citations/kugler-2000-glucose-6-phosphate-isomerase.md
- PMID:11371164 The crystal structure of human phosphoglucose isomerase at 1.6 A resolution: implications for catalytic mechanism, cytokine activity and haemolytic anaemia. https://pubmed.ncbi.nlm.nih.gov/11371164/ evidence: citations/read-2001-crystal-structure-human-pgi.md
- PMID:12737943 Combined glucose-6-phosphate dehydrogenase and glucosephosphate isomerase deficiency can alter clinical outcome. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=12737943&rettype=abstract evidence: citations/clarke-2003-combined-g6pd-gpi.md
- PMID:17041899 Red cell glucose phosphate isomerase (GPI): a molecular study of three novel mutations associated with hereditary nonspherocytic hemolytic anemia. https://pubmed.ncbi.nlm.nih.gov/17041899/ evidence: citations/repiso-2006-gpi-three-novel-mutations.md
- PMID:17159148 Flux control and excess capacity in the enzymes of glycolysis and their relationship to flight metabolism in Drosophila melanogaster. https://pubmed.ncbi.nlm.nih.gov/17159148/ evidence: citations/eanes-2006-flux-control-drosophila-glycolysis.md
- PMID:20516363 Amoxicillin-induced hemolytic anemia in a child with glucose 6-phosphate isomerase deficiency. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=20516363&rettype=abstract evidence: citations/rossi-2010-amoxicillin-induced-hemolytic.md
- PMID:2272513 Death of mouse embryos that lack a functional gene for glucose phosphate isomerase. https://pubmed.ncbi.nlm.nih.gov/2272513/ evidence: citations/west-1990-death-mouse-embryos-gpi.md
- PMID:24440856 GPI/AMF inhibition blocks the development of the metastatic phenotype of mature multi-cellular tumor spheroids. https://pubmed.ncbi.nlm.nih.gov/24440856/ evidence: citations/gallardo-perez-2014-gpi-amf-inhibition.md
- PMID:24882066 The glycolytic enzyme, GPI, is a functionally conserved modifier of dopaminergic neurodegeneration in Parkinson's models. https://pubmed.ncbi.nlm.nih.gov/24882066/ evidence: citations/knight-2014-gpi-conserved-modifier-parkinson.md
- PMID:2547084 Neurotrophic activity of monomeric glucophosphoisomerase was blocked by human immunodeficiency virus (HIV-1) and peptides from HIV-1 envelope glycoprotein. https://pubmed.ncbi.nlm.nih.gov/2547084/ evidence: citations/mizrachi-1989-neurotrophic-monomeric-glucophosphoisomerase.md
- PMID:26509025 Successful treatment of fetal hemolytic disease due to glucose phosphate isomerase deficiency (GPI) using repeated intrauterine transfusions: a case report. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=26509025&rettype=abstract evidence: citations/adama-van-scheltema-2015-fetal-hemolytic.md
- PMID:27427187 Detection of new pathogenic mutations in patients with congenital haemolytic anaemia using next-generation sequencing. https://pubmed.ncbi.nlm.nih.gov/27427187/ evidence: citations/del-orbe-barreto-2016-detection-new-pathogenic.md
- PMID:27519939 Hereditary nonspherocytic hemolytic anemia caused by red cell glucose-6-phosphate isomerase (GPI) deficiency in two Portuguese patients: Clinical features and molecular study. https://pubmed.ncbi.nlm.nih.gov/27519939/ evidence: citations/manco-2016-hnsha-portuguese-patients.md
- PMID:28223188 Next-generation sequencing unravels homozygous mutation in glucose-6-phosphate isomerase, GPIc.1040G>A (p.Arg347His) causing hemolysis in an Indian infant. https://pubmed.ncbi.nlm.nih.gov/28223188/ evidence: citations/jamwal-2017-nextgeneration-sequencing-unravels.md
- PMID:28803808 Two novel mutations (p.(Ser160Pro) and p.(Arg472Cys)) causing glucose-6-phosphate isomerase deficiency are associated with erythroid dysplasia and inappropriately suppressed hepcidin. https://pubmed.ncbi.nlm.nih.gov/28803808/ evidence: citations/mojzikova-2018-two-novel-mutations-gpi.md
- PMID:29227722 Glucose phosphate isomerase (GPI) Tadikonda: Characterization of a novel Pro340Ser mutation. https://pubmed.ncbi.nlm.nih.gov/29227722/ evidence: citations/zaidi-2017-gpi-tadikonda-pro340ser.md
- PMID:29905912 Oxidation Resistance 1 Modulates Glycolytic Pathways in the Cerebellum via an Interaction with Glucose-6-Phosphate Isomerase. https://pubmed.ncbi.nlm.nih.gov/29905912/ evidence: citations/finelli-2019-oxr1-gpi1-cerebellum.md
- PMID:30585945 A Novel Mutation of Glucose Phosphate Isomerase (GPI) Causing Severe Neonatal Anemia Due to GPI Deficiency. https://pubmed.ncbi.nlm.nih.gov/30585945/ evidence: citations/burger-2019-novel-mutation-gpi.md
- PMID:31030358 Glucose Phosphate Isomerase Deficiency: High Prevalence of p.Arg347His Mutation in Indian Population Associated with Severe Hereditary Non-Spherocytic Hemolytic Anemia Coupled with Neurological Dysfunction. https://pubmed.ncbi.nlm.nih.gov/31030358/ evidence: citations/kedar-2019-glucose-phosphate-isomerase.md
- PMID:31133865 Clinical and Molecular Spectrum of Glucose-6-Phosphate Isomerase Deficiency. Report of 12 New Cases. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6514191&retmode=xml evidence: citations/fermo-2019-clinical-molecular-spectrum.md
- PMID:31415279 Congenital Hemolytic Anemia Because of Glucose Phosphate Isomerase Deficiency: Identification of 2 Novel Missense Mutations in the GPI Gene. https://pubmed.ncbi.nlm.nih.gov/31415279/ evidence: citations/see-2020-congenital-hemolytic-anemia-gpi-novel.md
- PMID:32036089 Next-Generation Sequencing-Based Diagnosis of Unexplained Inherited Hemolytic Anemias Reveals Wide Genetic and Phenotypic Heterogeneity. https://pubmed.ncbi.nlm.nih.gov/32036089/ evidence: citations/jamwal-2020-nextgeneration-sequencingbased-diagnosis.md
- PMID:34627331 Confounding factors in the diagnosis and clinical course of rare congenital hemolytic anemias. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=34627331&rettype=abstract evidence: citations/fattizzo-2021-confounding-factors-rare.md
- PMID:34704234 Clinical, laboratory, and mutational profile of children with glucose phosphate isomerase deficiency: a single centre report. https://pubmed.ncbi.nlm.nih.gov/34704234/ evidence: citations/sampagar-2022-clinical-laboratory-mutational.md
- PMID:36110108 Case report: Glucose 6-phosphate-isomerase deficiency combine with avascular necrosis of bilateral femoral head. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=36110108&rettype=abstract evidence: citations/song-2022-gpi-avascular-necrosis.md
- PMID:36456947 Using phosphoglucose isomerase-deficient (pgi1Delta) Saccharomyces cerevisiae to map the impact of sugar phosphate levels on D-glucose and D-xylose sensing. https://pubmed.ncbi.nlm.nih.gov/36456947/ evidence: citations/borgstrom-2022-pgi1-deletion-yeast-sugar-sensing.md
- PMID:37430284 The novel compound heterozygous variants identified in a Chinese family with glucose phosphate isomerase deficiency and pathogenicity analysis. https://pubmed.ncbi.nlm.nih.gov/37430284/ evidence: citations/wang-2023-novel-compound-heterozygous-gpi.md
- PMID:3764429 Molecular cloning and expression of neuroleukin, a neurotrophic factor for spinal and sensory neurons. https://pubmed.ncbi.nlm.nih.gov/3764429/ evidence: citations/gurney-1986-neuroleukin-molecular-cloning.md
- PMID:3796702 Glucose phosphate isomerase deficiency as a cause of hydrops fetalis. https://www.nejm.org/doi/abs/10.1056/NEJM198701293160506 evidence: citations/ravindranath-1987-glucose-phosphate-isomerase-hydrops.md
- PMID:38539245 Glucose phosphate isomerase deficiency demasked by whole-genome sequencing: a case report. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=xml&id=38539245 evidence: citations/holme-2024-wgs-first-danish-patient.md
- PMID:38561594 Genetic Analysis of Two Novel GPI Variants Disrupting H Bonds and Localization Characteristics of 55 Gene Variants Associated with Glucose-6-phosphate Isomerase Deficiency. https://pubmed.ncbi.nlm.nih.gov/38561594/ evidence: citations/xi-2024-genetic-analysis-two.md
- PMID:391302 Inherited glucosephosphate isomerase deficiency. A review of known variants and some aspects of the pathomechanism of the deficiency. https://pubmed.ncbi.nlm.nih.gov/391302/ evidence: citations/arnold-1979-inherited-glucosephosphate-isomerase.md
- PMID:39836218 Hereditary non-spherocytic hemolytic anemia with GPI mutations successfully treated with allogeneic hematopoietic stem cell transplantation: a first report of two cases. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=xml&id=39836218 evidence: citations/li-2025-hsct-gpi-mutations-hnsha.md
- PMID:3995809 Ultrastructural and histochemical abnormalities of skeletal muscle in a patient with a new variant (type Homburg) of glucosephosphate isomerase (GPI) deficiency. https://pubmed.ncbi.nlm.nih.gov/3995809/ evidence: citations/bardosi-1985-skeletal-muscle-gpi-homburg.md
- PMID:40688839 Uncovering Glucose-6-Phosphate Isomerase (GPI) Deficiency in a Five-Year-Old With Hemolytic Anemia in Bahrain. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=xml&id=40688839 evidence: citations/busehail-2025-five-year-old-bahrain-gpi.md
- PMID:4076245 Generalised glucosephosphate isomerase (GPI) deficiency causing haemolytic anaemia, neuromuscular symptoms and impairment of granulocytic function: a new syndrome due to a new stable GPI variant with diminished specific activity (GPI Homburg). https://pubmed.ncbi.nlm.nih.gov/4076245/ evidence: citations/schroter-1985-generalised-gpi-deficiency.md
- PMID:41250704 First Reported Case of Glucose-6-Phosphate Isomerase Deficiency in a Saudi Child With Hemolytic Anemia. https://pmc.ncbi.nlm.nih.gov/articles/PMC12620011/ evidence: citations/alotaibi-2025-first-reported-case-saudi.md
- PMID:41939590 A Complex Case of Glucose-Phosphate Isomerase Deficiency With an Indeterminate Adrenal Incidentaloma. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=xml&id=41939590 evidence: citations/satheeshnair-2026-adrenal-incidentaloma-gpi-case.md
- PMID:42725849 Integrative Long-Read Multi-Omics of a Patient With GPI Deficiency: A Molecular Case Study of a Candidate Dual-Effect GPI Variant. https://pubmed.ncbi.nlm.nih.gov/42725849/ evidence: citations/stolarek-2026-integrative-long-read.md
- PMID:42822583 Transfusional hemochromatosis complicated by hepatocellular carcinoma in a patient with glucose-6-phosphate isomerase deficiency. https://pubmed.ncbi.nlm.nih.gov/42822583/ evidence: citations/desquenne-2026-transfusional-hemochromatosis-hcc.md
- PMID:42862458 Partial Splenectomy as a Definitive or Interim Solution for Young Children with Transfusion-dependent Hemolytic Anemia: Long-term Results from a 15-Year Cohort. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=xml&id=42862458 evidence: citations/menon-2026-partial-splenectomy-young-children-hemolytic.md
- PMID:4443856 Glucose phosphate isomerase deficiency with hereditary nonspherocytic hemolytic anemia. https://pubmed.ncbi.nlm.nih.gov/4443856/ evidence: citations/hutton-1974-glucose-phosphate-isomerase-deficiency.md
- PMID:469896 Congenital haemolytic anaemia resulting from glucose phosphate isomerase deficiency: genetics, clinical picture, and prenatal diagnosis. https://pubmed.ncbi.nlm.nih.gov/469896/ evidence: citations/whitelaw-1979-congenital-haemolytic-anaemia-gpi.md
- PMID:5672849 Hereditary hemolytic anemia associated with glucosephosphate isomerase (GPI) deficiency--a new enzyme defect of human erythrocytes. https://pubmed.ncbi.nlm.nih.gov/5672849/ evidence: citations/baughan-1968-hereditary-hemolytic.md
- PMID:6469574 Glucose-6-phosphate isomerase deficiency-Nahariya: extreme in vitro and in vivo lability of the mutant enzyme. https://pubmed.ncbi.nlm.nih.gov/6469574/ evidence: citations/rijksen-1984-glucose6phosphate-isomerase-deficiencynahariya.md
- PMID:6839028 Glucosephosphate-isomerase type Kaiserslautern. A new variant causing congenital nonspherocytic hemolytic anemia. https://pubmed.ncbi.nlm.nih.gov/6839028/ evidence: citations/arnold-1983-glucosephosphate-isomerase-type-kaiserslautern.md
- PMID:7449787 Successful long-term phenobarbital therapy of hyperbilirubinemia in congenital hemolytic anemia due to glucose phosphate isomerase deficiency. https://pubmed.ncbi.nlm.nih.gov/7449787/ evidence: citations/schroter-1980-phenobarbital-hyperbilirubinemia-gpi.md
- PMID:7927011 [Glucose phosphate isomerase deficiency with congenital nonspherocytic hemolytic anemia]. https://pubmed.ncbi.nlm.nih.gov/7927011/ evidence: citations/shalev-1994-gpi-deficiency-congenital-nonspherocytic.md
- PMID:7989588 The characterization of gene mutations for human glucose phosphate isomerase deficiency associated with chronic hemolytic anemia. https://pubmed.ncbi.nlm.nih.gov/7989588/ evidence: citations/xu-1994-characterization-gene-mutations.md
- PMID:8218542 GPI Mount Scopus--a variant of glucosephosphate isomerase deficiency. https://pubmed.ncbi.nlm.nih.gov/8218542/ evidence: citations/shalev-1993-gpi-mount-scopus.md
- PMID:8417789 Glucose-6-phosphate isomerase deficiency associated with nonspherocytic hemolytic anemia in the mouse: an animal model for the human disease. https://pubmed.ncbi.nlm.nih.gov/8417789/ evidence: citations/merkle-1993-gpi-deficiency-mouse-model.md
- PMID:8435847 Saccharomyces cerevisiae phosphoglucose isomerase and fructose bisphosphate aldolase can be replaced functionally by the corresponding enzymes of Escherichia coli and Drosophila melanogaster. https://pubmed.ncbi.nlm.nih.gov/8435847/ evidence: citations/boles-1993-yeast-pgi-replaced-drosophila.md
- PMID:8575767 Human glucose phosphate isomerase: exon mapping and gene structure. https://pubmed.ncbi.nlm.nih.gov/8575767/ evidence: citations/xu-1995-human-glucose-phosphate-exon.md
- PMID:870323 Glucosephosphate isomerase deficiency, a new variant in a Dutch family. Case report. https://pubmed.ncbi.nlm.nih.gov/870323/ evidence: citations/rotteveel-1977-glucosephosphate-isomerase-deficiency-dutch.md
- PMID:8822952 Study of the molecular defects in glucose phosphate isomerase-deficient patients affected by chronic hemolytic anemia. https://pubmed.ncbi.nlm.nih.gov/8822952/ evidence: citations/baronciani-1996-molecular-defects-glucose.md
- PMID:8822954 Molecular analysis of glucose phosphate isomerase deficiency associated with hereditary hemolytic anemia. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=8822954&rettype=abstract evidence: citations/kanno-1996-molecular-analysis-glucose.md
- PMID:9362562 Erythrocyte pyruvate kinase- and glucose phosphate isomerase deficiency: perturbation of glycolysis by structural defects and functional alterations of defective enzymes and its relation to the clinical severity of chronic hemolytic anemia. https://pubmed.ncbi.nlm.nih.gov/9362562/ evidence: citations/lakomek-1997-erythrocyte-pyruvate-kinase-gpi.md
- PMID:9616041 Expression and enzymatic characterization of human glucose phosphate isomerase (GPI) variants accounting for GPI deficiency. https://pubmed.ncbi.nlm.nih.gov/9616041/ evidence: citations/kanno-1998-expression-enzymatic-characterization-gpi-variants.md
- PMID:9856489 Molecular basis of neurological dysfunction coupled with haemolytic anaemia in human glucose-6-phosphate isomerase (GPI) deficiency. https://pubmed.ncbi.nlm.nih.gov/9856489/ evidence: citations/kugler-1998-molecular-basis-neurological.md
- UniProt:P06744 UniProtKB P06744 (G6PI_HUMAN) Glucose-6-phosphate isomerase entry. https://rest.uniprot.org/uniprotkb/P06744.txt evidence: citations/uniprot-2026-p06744-g6pi-human.md


## Artifacts

- [PLAN.md](Glucose_Phosphate_Isomerase_Deficiency-deep-research-claude_managed_artifacts/PLAN.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 62 |
| Resolved | 62 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 208 |
| Quoted claims found in source | 194 |
| Quoted claims **not** found in source | 14 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 62 |
| On topic | 48 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:41250704` *(abstract only)*: "While some affected individuals maintain a state of compensated anemia, others progress to severe, transfusion-dependent disease."
  - closest text in source: "Glucose-6-Phosphate Isomerase (GPI) deficiency constitutes a rare autosomal recessive enzymopathy that causes hereditary nonspherocytic hemolytic anemia (HNSHA)"
- `PMID:41250704` *(abstract only)*: "most affected individuals exhibit normal growth and life expectancy"
  - Text part not found as substring: 'most affected individuals exhibit normal growth and life expectancy' (note: only abstract available for PMID:41250704, full text may contain this excerpt)
- `PMID:41250704` *(abstract only)*: "maintain a state of compensated anemia, others progress to severe, transfusion-dependent disease"
  - closest text in source: "Glucose-6-Phosphate Isomerase (GPI) deficiency constitutes a rare autosomal recessive enzymopathy that causes hereditary nonspherocytic hemolytic anemia (HNSHA)"
- `PMID:41250704` *(abstract only)*: "vigilant monitoring for potential iron overload"
  - Text part not found as substring: 'vigilant monitoring for potential iron overload' (note: only abstract available for PMID:41250704, full text may contain this excerpt)
- `PMID:41250704` *(abstract only)*: "others progress to severe, transfusion-dependent disease"
  - Text part not found as substring: 'others progress to severe, transfusion-dependent disease' (note: only abstract available for PMID:41250704, full text may contain this excerpt)
- `PMID:41250704` *(abstract only)*: "Clinical severity varies significantly, yet most affected individuals exhibit normal growth and life expectancy."
  - Text part not found as substring: 'Clinical severity varies significantly, yet most affected individuals exhibit normal growth and life expectancy.' (note: only abstract available for PMID:41250704, full text may contain this excerpt)
- `PMID:41250704` *(abstract only)*: "remain inconsistent."
  - Text part not found as substring: 'remain inconsistent.' (note: only abstract available for PMID:41250704, full text may contain this excerpt)
- `PMID:41250704` *(abstract only)*: "Management involves supportive care, primarily through intermittent transfusions, folic acid supplementation"
  - Text part not found as substring: 'Management involves supportive care, primarily through intermittent transfusions, folic acid supplementation' (note: only abstract available for PMID:41250704, full text may contain this excerpt)
- `PMID:41250704` *(abstract only)*: "vigilant monitoring for potential iron overload"
  - Text part not found as substring: 'vigilant monitoring for potential iron overload' (note: only abstract available for PMID:41250704, full text may contain this excerpt)
- `PMID:41250704` *(abstract only)*: "Although splenectomy has been attempted in certain individuals, the therapeutic outcomes remain inconsistent."
  - Text part not found as substring: 'Although splenectomy has been attempted in certain individuals, the therapeutic outcomes remain inconsistent.' (note: only abstract available for PMID:41250704, full text may contain this excerpt)
- `PMID:41250704` *(abstract only)*: "the therapeutic outcomes remain inconsistent"
  - Text part not found as substring: 'the therapeutic outcomes remain inconsistent' (note: only abstract available for PMID:41250704, full text may contain this excerpt)
- `PMID:41250704` *(abstract only)*: "Management involves supportive care, primarily through intermittent transfusions, folic acid supplementation"
  - Text part not found as substring: 'Management involves supportive care, primarily through intermittent transfusions, folic acid supplementation' (note: only abstract available for PMID:41250704, full text may contain this excerpt)
- `DOI:10.1101/2025.11.09.687253` *(abstract only)*: "exhibited severe embryonic lethality"
  - Text part not found as substring: 'exhibited severe embryonic lethality' (note: only abstract available for DOI:10.1101/2025.11.09.687253, full text may contain this excerpt)
- `DOI:10.1101/2025.11.09.687253` *(abstract only)*: "unable to sustain increases in glycolysis after hypoxia"
  - closest text in source: "Here, we use Caenorhabditis elegans to investigate tissue-specific requirements for glucose-6-phosphate isomerase (GPI-1), a conserved reversible enzyme that links glycolysis and the pentose phosphate pathway (PPP)"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `DOI:10.1101/2025.11.09.687253` (6 mentions) - Spatial Partitioning of Glucose Metabolism Supports Tissue-Specific Metabolic Programs In Vivo
  - shared terms: enzyme, isomerase

Weighed against this report's own most characteristic terms: `gpi`, `patient`, `deficiency`, `anemia`, `activity`, `variant`, `disease`, `hemolytic`, `enzyme`, `transfusion`, `serie`, `cell`, `human`, `gene`, `found`, `severe`, `orpha`, `mutation`, `isomerase`, `hemolysis`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:3796702`: "Death occurred within a few hours of birth in only 4 of 260 cases recently reviewed by Matthay and Mentzer.1 One patient was deficient in glucose phosphate isomerase"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 78 |
| Resolved | 60 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 17 |
| Terms whose name was checked | 31 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 12 |
| Terms whose name is worth a second look | 19 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MedGen:C0272064` (16 mentions) - the report calls it "can be triggered by bacterial or viral infections", "hemolytic crises, which can be triggered by bacterial or viral infections", "can range from mild to severe"; MedGen calls it **Acute abdomen**
- `HP:0001972` (1 mention) - the report calls it "suggested"; HP calls it **Macrocytic anemia**
- `HP:0003281` (1 mention) - the report calls it "suggested"; HP calls it **Increased circulating ferritin concentration**
- `HP:0001251` (1 mention) - the report calls it "suggested"; HP calls it **Ataxia**
- `HP:0010885` (1 mention) - the report calls it "suggested"; HP calls it **Avascular necrosis**
- `CHEBI:61527` (1 mention) - the report calls it "verify"; CHEBI calls it **D-fructofuranose 6-phosphate(2-)**
- `CHEBI:16897` (1 mention) - the report calls it "verify"; CHEBI calls it **D-erythrose 4-phosphate(2-)**
- `CL:0000765` (1 mention) - the report calls it "reticulocytosis is Frequent"; CL calls it **erythroblast**
- `CL:0000094` (1 mention) - the report calls it "decreased production of superoxide anion and reduced bactericidal activity in vitro"; CL calls it **granulocyte**
- `CL:0008002` (1 mention) - the report calls it "decreased GPI activity and glycogen excess"; CL calls it **skeletal muscle fiber**
- `CL:0000540` (1 mention) - the report calls it "neurotrophic role of extracellular GPI"; CL calls it **neuron**
- `GO:0005615` (1 mention) - the report calls it "Extracellularly, the encoded protein"; GO calls it **obsolete extracellular space**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0005615` (obsolete extracellular space) (1 mention) - replaced by `GO:0005576`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0013275` (7 mentions) - the report calls it "label "hemolytic anemia due to glucophosphate isomerase deficiency"; MONDO calls it **hemolytic anemia due to glucophosphate isomerase deficiency**
- `HP:0001930` (1 mention) - the report calls it "Nonspherocytic hemolytic anemia, chronic (sign/lab)"; HP calls it **Nonspherocytic hemolytic anemia**
- `HP:0001923` (1 mention) - the report calls it "Reticulocytosis (lab)"; HP calls it **Reticulocytosis**
- `HP:0000952` (3 mentions) - the report calls it "Jaundice (sign)"; HP calls it **Jaundice**
- `HP:0008282` (1 mention) - the report calls it "Unconjugated hyperbilirubinemia (lab)"; HP calls it **Unconjugated hyperbilirubinemia**
- `HP:0001744` (1 mention) - the report calls it "Splenomegaly (sign)"; HP calls it **Splenomegaly**
- `HP:0002240` (1 mention) - the report calls it "Hepatomegaly (sign)"; HP calls it **Hepatomegaly**
- `HP:0025435` (1 mention) - the report calls it "Increased LDH (lab)"; HP calls it **Increased circulating lactate dehydrogenase concentration**, and lists "Increased lactate dehydrogenase level" among its other names
- `HP:0003568` (1 mention) - the report calls it "Decreased GPI level (lab)"; HP calls it **Decreased glucosephosphate isomerase level**
- `HP:0011981` (1 mention) - the report calls it "Pigment gallstones (sign)"; HP calls it **Pigment gallstones**
- `HP:0001082` (1 mention) - the report calls it "Cholecystitis (symptom/sign)"; HP calls it **Cholecystitis**
- `HP:0004447` (1 mention) - the report calls it "Poikilocytosis (lab)"; HP calls it **Poikilocytosis**
- `HP:0001789` (1 mention) - the report calls it "Hydrops fetalis (sign)"; HP calls it **Hydrops fetalis**
- `HP:0001249` (1 mention) - the report calls it "Intellectual disability (behavioral/neurological)"; HP calls it **Intellectual disability**
- `NCBITaxon:9606` (3 mentions) - the report calls it "Human, Homo sapiens"; NCBITaxon calls it **Homo sapiens**
- `NCBITaxon:10090` (3 mentions) - the report calls it "Mouse, Mus musculus"; NCBITaxon calls it **Mus musculus**
- `NCBITaxon:7955` (3 mentions) - the report calls it "Zebrafish, Danio rerio"; NCBITaxon calls it **Danio rerio**, and lists "Brachydanio rerio" among its other names
- `NCBITaxon:7227` (3 mentions) - the report calls it "Fruit fly, Drosophila melanogaster"; NCBITaxon calls it **Drosophila melanogaster**
- `NCBITaxon:6239` (3 mentions) - the report calls it "Nematode, Caenorhabditis elegans"; NCBITaxon calls it **Caenorhabditis elegans**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `ORPHA:712` - called "Synonyms: GPI deficiency; Glucose-6-phosphate isomerase deficiency", "chronic nonspherocytic hemolytic anemia"
- `MedGen:C0272064` - called "can be triggered by bacterial or viral infections", "hemolytic crises, which can be triggered by bacterial or viral infections", "can range from mild to severe"
- `NCBIGene:2821` - called "promotes survival of skeletal motor neurons and sensory neurons", "Extracellularly, the encoded protein (also referred to as neuroleukin) functions as a neurotrophic factor"
- `UniProt:P06744` - called "Gene and protein records", "FT CHAIN 2..558"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `NCBIGene`, `UniProt`, `ClinVar`.
