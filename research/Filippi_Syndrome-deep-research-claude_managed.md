---
provider: claude_managed
model: claude-opus-5-5
cached: false
start_time: '2026-12-03T14:28:46.288154'
end_time: '2026-12-03T14:55:02.718354'
duration_seconds: 1576.43
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Filippi Syndrome
  mondo_id: MONDO:0010092
  category: Mendelian
  causal_genes: CKAP2L
  omim_id: OMIM:272440
  synonyms: type 1 syndactyly-microcephaly-intellectual disability syndrome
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
  session_id: sesn_01BExxgqXxed6XtVLo9S9nBV
  agent_id: agent_014QKnt2c3fVQLMzhikgFBPw
  agent_version: 1
  environment_id: env_01TXnfP2yEnQ4mfZYM9Jft1X
  retriever_model: claude-haiku-5-5
  writer_model: claude-sonnet-5-5
  stop_reason: end_turn
  outcome_result: satisfied
  workflow_runs: 4
  tool_calls: 37
  outcome_iterations: 2
  grader_explanation: "An independent grader found all criteria met:\n\n- Research\
    \ report on Filippi syndrome (CKAP2L) meets the research-report rubric (evidence,\
    \ traceable/aligned citations, relevance, structure, coverage) (met): Everything\
    \ I could check passes.\n\n**Evidence**\n- REPORT.md (about 116 KB), PLAN.md and\
    \ 48 evidence files with findings cards are all present.\n- I checked about 15\
    \ evidence files. Their bodies are retrieved source text: PubMed abstracts, PMC\
    \ full text for Hussain, Lyu, Liu, Kwon and Faheem, and database API excerpts.\
    \ Their identifiers match their source_url.\n\n**Citations are traceable**\n-\
    \ A script found 51 distinct bracketed identifiers in the report. Every one appears\
    \ in an evidence file's identifiers.\n- Of 94 quotations written \"...\" [ID],\
    \ 93 match the evidence body word for word. The exception is the Filippi 1985\
    \ title quote. It matches the frontmatter title of that evidence file rather than\
    \ the body, which is acceptable.\n\n**Citations are aligned**\nI spot-checked\
    \ specific claims against the evidence files:\n- Lyu sperm counts, motility, flagella\
    \ lengths, and litter size with P=0.3532.\n- Kwon G2/M peak and testis/intestine/spleen\
    \ expression.\n- Faheem: ages birth to 47 years, GnRH agonists, atopy, and truncating\
    \ variants linked to the classical presentation.\n- Hussain: 28 individuals from\
    \ 20 families.\n- Patrick: fewer than 10 patients.\n- Orphanet: ICD-10 Q87.8,\
    \ ICD-11 LD2F.1Y, onset in infancy/neonatal period, 29 cases.\n- Martins: endocrine\
    \ values.\n\nAll match. Disagreements between sources are reported explicitly:\
    \ the two knockout mouse lines, interphase localisation, cilium length, case counts,\
    \ HPO versus the review on ocular and dystonia features, polydactyly, and precocious\
    \ versus delayed puberty.\n\n**Structure**\n- The report follows the 15-section\
    \ template the question required, with ontology term suggestions throughout.\n\
    - It opens with an introduction that states the interpretation and main findings,\
    \ and names CKAP2L in the first paragraph.\n- It has a substantive Open Questions\
    \ section, and a References section with one line per source giving identifier,\
    \ citation and evidence-file path.\n- It is mostly narrative with tables. Some\
    \ sections lean on bullets, which is acceptable given the template.\n\n**Coverage**\n\
    - All 8 PLAN sub-questions are answered. Gaps such as Seckel/primordial dwarfism,\
    \ the HGNC ID and missing full texts are set aside explicitly with reasons.\n\
    - Minor omissions:\n  - Martins 2025's statement of \"only forty cases reported\
    \ globally\" is missing from the case-count table.\n  - The Sousa 2013 evidence\
    \ file (PMID:23949889, a Portuguese sibship with Filippi in its differential)\
    \ is never cited.\n  - Kwon's knockdown G2/M arrest (cancer cell context) is not\
    \ mentioned.\n  - The HPA subcellular categories rest on a scraped label list\
    \ whose link to CKAP2L is uncertain; the report does flag this.\n\nThese are small\
    \ next to the depth and accuracy of the rest."
  input_tokens: 894
  output_tokens: 553434
  cache_read_input_tokens: 21848265
  web_search_requests: 18
  web_fetch_requests: 0
  list_cost_usd: 7.1
  active_seconds: 3659.0280000000002
  evidence_check:
    evidence_files: 48
    cited_identifiers: 36
    cited_without_evidence: []
    quotes_checked: 64
    quotes_anchored: 64
    unanchored_quotes: []
  repair_rounds: 1
  repair_history:
  - evidence_files: 48
    cited_identifiers: 36
    cited_without_evidence: []
    quotes_checked: 65
    quotes_anchored: 64
citation_count: 48
reference_validation:
  total_references: 37
  verified: 37
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 60
  quotes_valid: 31
  quotes_unsupported: 29
  unsupported_quote_references:
  - PMID:42404495
  - PMID:25439729
  - PMID:42105234
  - PMID:41370039
  quotes_not_checkable: 4
  relevance_assessed: 37
  on_topic: 22
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 85
  verified: 75
  not_found: 0
  obsolete: 0
  unverifiable: 10
  confabulation_rate: 0.0
  labels_checked: 36
  labels_matching: 11
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: MONDO:0010092
    reported_labels:
    - type 1 syndactyly-microcephaly-intellectual disability syndrome
    - microcephaly, cutaneous syndactyly of the fingers and toes, intellectual deficit,
      growth retardation
    - MONDO
    ontology_label: Filippi syndrome
  - term_id: MESH:C538152
    reported_labels:
    - Short stature, microcephaly, characteristic face, syndactyly and mental retardation
    ontology_label: bevonium
  - term_id: MEDGEN:163197
    reported_labels:
    - Disease or Syndrome
    - Syndactyly type I with microcephaly and mental retardation
    ontology_label: Acute abdomen
  - term_id: HP:0000365
    reported_labels:
    - Hearing loss (conductive; sensorineural and conductive)
    ontology_label: Hearing impairment
  labels_variant: 21
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - NORD
  - GeneID
  - MGI
  - NCBI_Gene
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  claude_managed: 1
artifacts:
- filename: PLAN.md
  path: Filippi_Syndrome-deep-research-claude_managed_artifacts/PLAN.md
  media_type: text/plain
  source: claude_managed
  data_storage_id: file_011rMfDjNCJ36ECnFedEjmw2
  description: null
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Filippi Syndrome
- **MONDO ID:** MONDO:0010092 (if available)
- **Causal gene(s):** CKAP2L
- **OMIM:** OMIM:272440
- **Synonyms:** type 1 syndactyly-microcephaly-intellectual disability syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Filippi Syndrome** covering all of the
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

# Filippi Syndrome (MONDO:0010092; OMIM:272440): Disease Characteristics Review

## Introduction

Filippi syndrome (FLPIS; synonym "type 1 syndactyly-microcephaly-intellectual disability syndrome" [MONDO:0010092]) is a very rare autosomal recessive craniodigital disorder caused by biallelic, mostly loss-of-function variants in **CKAP2L** (cytoskeleton-associated protein 2-like; gene OMIM 616174; NCBI GeneID 150468; UniProt Q8IYA6), the human homologue of the mouse mitotic-spindle gene *Radmis* [PMID:25439729] [OMIM:272440]. This review covers the disease with MONDO:0010092 / OMIM:272440 and its causal gene CKAP2L. It does not cover other similarly named craniodigital entities or Filippi-like phenocopies, except as differential diagnoses or examples of locus heterogeneity.

**Interpretation and scope.** The request follows a 15-section knowledge-base template. Each section below follows that template. Every factual statement is cited to a saved evidence file in `citations/`, most by PMID and some by database identifier (OMIM, Orphanet, MONDO, MedGen, MeSH, HPO annotations, ClinVar, gnomAD, MGI/IMPC, NCBI Gene). Direct quotations are copied verbatim from those files. Ontology terms (HPO, GO, CL, UBERON, NCIT, NCBI Taxon) are given as curator suggestions. Where a database page could not be fetched directly (OMIM, Orphanet, UniProt), the evidence file says so; these came from search-result excerpts or APIs. Template items with no data for this disease are stated as not reported rather than filled with generic content: environmental, lifestyle and infectious factors, epigenetics, pharmacogenomics, survival statistics, quality-of-life instruments, and natural disease in animals.

**What the review found.**
- **Rarity and evidence base.** Orphanet places the disease in the <1/1,000,000 prevalence class. Published counts range from fewer than 25 cases, to 29 (Orphanet 2019), to 43 patients in a 2026 PRISMA systematic review of 22 studies. That review included clinically diagnosed and Filippi-like cases, so molecularly confirmed CKAP2L patients are fewer (Sections 1 and 9).
- **Clinical core.** The core is congenital microcephaly (about 79% of the 43), pre- and postnatal growth failure, complete cutaneous syndactyly (fingers mostly 3–4, toes 2–4), intellectual disability with marked speech impairment (about 70%) and a characteristic face with a broad, prominent nasal bridge. Less frequent features include seizures (8/43), cryptorchidism (11/43), dental and hair anomalies, and recently proposed renal anomalies and talipes. One CKAP2L-positive adolescent had normal intellect (Sections 3, 7 and 8).
- **Genetics.** The gene was found in 2014: a Sardinian family carried homozygous c.571dupA, and biallelic CKAP2L variants were found in only 4 of 8 further families, indicating locus heterogeneity. Later reports added frameshift alleles from Turkey and elsewhere and one missense allele (p.Arg689His) in trans with a frameshift. gnomAD shows CKAP2L is not LoF-constrained (pLI ≈ 3.7e-9), consistent with recessive inheritance. No genotype–phenotype correlation has been established (Section 4).
- **Mechanism.** Patient lymphoblastoid cells lack CKAP2L at spindle poles and show multipolar spindles and chromosome-segregation defects. Reduced neural-progenitor proliferation leading to microcephaly is inferred from this and from mouse work but has not been shown in patients. The cause of syndactyly is unknown. Recent studies add roles in microtubule nucleation, cytokinesis, cilium length and Hedgehog signalling, and they partly disagree with each other (Section 6).
- **Mouse models.** Two Ckap2l knockout mouse lines disagree. Lyu 2025 found no overt developmental defect apart from male subfertility. Liu 2026 found runty mice with a smaller brain, thinner cortex and cerebellar hypoplasia. Neither line has syndactyly, and IMPC lists no significant phenotypes (Sections 14 and 15).
- **Clinical management.** There are no formal diagnostic criteria, management guidelines, disease-specific therapies or clinical trials. Diagnosis rests on the clinical triad plus CKAP2L sequencing, usually by exome or Sanger, after a normal karyotype or microarray. Management is supportive and multidisciplinary: syndactyly surgery, antiepileptics, pubertal hormone treatment, dental care, and developmental and speech therapy. Prevention is limited to genetic counselling for autosomal recessive recurrence (Sections 10–13).


## 1. Disease Information

### Overview
Filippi syndrome (FLPIS) is a very rare, autosomal recessive craniodigital disorder caused by biallelic loss-of-function variants in the cytoskeleton-associated protein 2-like gene, *CKAP2L* (OMIM 616174, chromosome 2q14) [OMIM:272440] [OMIM:616174]. A 2026 systematic review defines it as "a very rare autosomal recessive craniodigital disorder primarily caused by mutations in the gene CKAP2L" [PMID:42404495]. MONDO describes it as characterized by "microcephaly, cutaneous syndactyly of the fingers and toes, intellectual deficit, growth retardation" [MONDO:0010092]. The HPO annotation description adds a characteristic face (high, broad nasal bridge, thin alae nasi, micrognathia, high frontal hairline), with cryptorchidism, polydactyly and teeth and hair anomalies as occasional findings [HPOA:OMIM:272440]. The original gene-discovery paper reported loss of CKAP2L from spindle poles in patient cells and concluded that "loss-of-function mutations in CKAP2L are a major cause of Filippi syndrome" [PMID:25439729].

### Key identifiers
| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0010092 | [MONDO:0010092] |
| OMIM (phenotype) | 272440 | [OMIM:272440] |
| OMIM (gene, *CKAP2L*) | 616174 | [OMIM:616174] |
| Orphanet | ORPHA:3255 | [ORPHA:3255] |
| ICD-10 / ICD-11 | Q87.8 / LD2F.1Y | [ORPHA:3255] |
| MeSH | C538152 | [MESH:C538152] |
| MedGen (UMLS CUI) | 163197 (C0795940) | [MEDGEN:163197] |
| GARD | 0000062 (Orphanet lists GARD 62) | [MONDO:0010092] [ORPHA:3255] |
| Other MONDO cross-references | DOID:0112194; NORD:1149; SNOMED CT 720954000; ICD-11 foundation 1989471300 | [MONDO:0010092] |

MedGen's semantic type is "Disease or Syndrome" [MEDGEN:163197]. OMIM lists inheritance as autosomal recessive [OMIM:272440].

### Synonyms and alternative names
MONDO lists the exact synonym "type 1 syndactyly-microcephaly-intellectual disability syndrome" [MONDO:0010092]. MedGen carries "Syndactyly type I with microcephaly and mental retardation" [MEDGEN:163197]. The MeSH scope note gives the historical name "Short stature, microcephaly, characteristic face, syndactyly and mental retardation" [MESH:C538152]. The terms "craniodigital syndrome" and "MCA/MR complex" also appear: Franceschini et al. called it "a specific Multiple Congenital Abnormalities/Mental Retardation (MCA/MR) complex" that "must not be confused with other so called" craniodigital syndromes [PMID:12416644].

### History of description
Filippi, Fraser and Perus (1985) published the original report, whose title asked whether this combination of unusual facial appearance, microcephaly, growth and mental retardation, and syndactyly was a new syndrome [DOI:10.1002/ajmg.1320220416]. OMIM summarizes it as an apparently distinct syndrome "in 3 (2 boys, 1 girl) of 8 sibs with healthy, unrelated parents" [OMIM:272440]. The abstract notes similarities to blepharo-naso-facial and KBG syndromes but also "some important differences" [DOI:10.1002/ajmg.1320220416]. OMIM names Scott et al. (1971), who described a craniodigital syndrome in three brothers, as a precursor [OMIM:272440].

Autosomal recessive inheritance was inferred from later reports. Meinecke (1993) described an 18-year-old boy and his 15-year-old sister and concluded the pattern is "a distinct, probably autosomal recessively inherited entity" [PMID:8395190]. Heron et al. (1995) reported a girl of consanguineous parents and reached the same conclusion [PMID:7473664]. Toriello et al. (1995) separated Filippi from five other craniodigital syndromes (Scott, Chitayat, Zerres, Kelly, Woods) by phenotype analysis and reported the first US case [PMID:7717418]. Williams et al. (1999) added three unrelated patients [PMID:10533026]. Walpole et al. (1999) added three males [PMID:10532170]. Sharif et al. (2004) added two children [PMID:15365457]. By Franceschini et al. (2002), OMIM records 17 known cases [OMIM:272440]. The gene was identified in 2014 [PMID:25439729].

### Source of the information
The evidence is essentially individual case reports and small series, aggregated by databases (OMIM, Orphanet, MONDO, MedGen, HPO annotations) and one 2026 PRISMA systematic review. That review included 22 studies (12 case reports, 8 case series, 2 editorials) and 43 patients, including Filippi-like overlapping phenotypes [PMID:42404495]. No registry, cohort-level or population-based disease resource is present in the available sources. Case counts differ by source (fewer than 25, 29 and 43); see Section 9.

## 2. Etiology

### Genetic cause
Filippi syndrome is a monogenic recessive disorder: OMIM states it "is caused by homozygous or compound heterozygous mutation in the CKAP2L gene (616174) on chromosome 2q14" [OMIM:272440]. The causal gene was identified by homozygosity mapping and exome sequencing in a Sardinian family with two affected children, revealing homozygous frameshift c.571dupA (p.Ile191Asnfs*6) [PMID:25439729]. Sanger sequencing of eight further unrelated individuals found biallelic variants in four [PMID:25439729]. Six different deleterious variants were found in five unrelated individuals; five predict premature termination codons in the N-terminal part of the protein, and one (c.2T>C) removes the start codon [PMID:25439729].

Later reports extend the allele spectrum. Three families had homozygous frameshifts c.554_555del, c.981_982del (novel) and c.1463_1467del (NM_152515.3) [PMID:38738944]. A female patient had homozygous c.552_555delCAAA (p.Asn184Lysfs*8) [PMID:33913579]. Two brothers were compound heterozygous for missense c.2066G>A p.(Arg689His) in trans with frameshift c.1169_1173del; these were "the first patients with FS to be reported with a missense variant in CKAP2L" [PMID:34921061]. Before 2022 all reported probands had presumed loss-of-function variants and all but one were homozygous [PMID:34921061]. The 2026 review describes homozygous or compound heterozygous frameshift, missense and splice variants [PMID:42404495].

### Mechanism
Human cell evidence (in vitro): dividing lymphoblastoid cells from homozygous c.571dupA individuals lacked CKAP2L at the spindle poles, with disorganized spindle microtubules from multipolar configurations and chromosome segregation defects [PMID:25439729]. Mouse embryo immunostaining (E10.5) showed CKAP2L in neural-tube progenitors [PMID:25439729]. A 2026 review proposes that CKAP2L deficiency "may disrupt the division of neural progenitor cells, resulting in reduced neuronal numbers" [PMID:42342642]. This is a proposed mechanism, not a demonstrated one in patients. Detailed mechanistic chains are covered in other sections.

### Locus heterogeneity
Not all Filippi-like patients have CKAP2L variants. In Hussain et al., index individuals of four of eight further families had no CKAP2L mutation found [PMID:25439729]. The 2026 review notes that "Several studies have also reported normal genome test results", suggesting undiscovered genes or test limitations; Filippi-like cases with a 2q24.3q31.1 multi-gene deletion or a heterozygous HOXD13 missense variant are also reported [PMID:42404495]. Because the review's 43 patients include such cases, not all are CKAP2L-confirmed.

### Risk, protective and modifying factors
- **Causal genotype:** biallelic CKAP2L loss of function is the only established risk factor. gnomAD lists no homozygous high-confidence LoF records [gnomAD:CKAP2L].
- **Susceptibility loci and modifier genes:** none reported in the available sources. The review finds "no clear or consistent relationship between specific variants and clinical severity" [PMID:42404495].
- **Family history and consanguinity:** parents of affected individuals are expected to be heterozygous carriers (inferred from recessive inheritance, not stated in the retrieved sources). Consanguinity is documented in some reports [PMID:7473664] but not others (see Section 9).
- **Sex, age:** no sex-specific risk factor is established; 28 of 43 reported patients were male [PMID:42404495].
- **Environmental, infectious, lifestyle factors:** none reported (see Section 5).
- **Protective factors and gene-environment interactions:** none reported in the available sources.

## 3. Phenotypes

Filippi syndrome (suggested MONDO:0010092) is a craniodigital disorder whose core is microcephaly, cutaneous syndactyly, growth failure, intellectual disability and a characteristic face. The frequencies below come from the 2026 systematic review of 43 patients from 22 studies [PMID:42404495]. The review's Table 1 uses HPO terms; 28 patients were male and 15 female. All percentages are calculated here on a denominator of 43 (n/43). The 43 include clinically diagnosed and "Filippi-like" cases, not only molecularly confirmed CKAP2L cases [PMID:42404495]. Counts are therefore upper-level estimates, and a count cannot separate absent from unreported features. Evidence type throughout is human clinical (case reports, series, one systematic review) unless stated. The HPO annotation set for OMIM:272440 gives terms but almost no frequencies [HPOA:OMIM:272440].

**Quality of life.** No quality-of-life, functional-independence or caregiver-burden data for any phenotype are reported in the available sources. The only related items are a failed surgical syndactyly separation with infection and partial finger loss [PMID:24222867], and the review's statement that management is mainly supportive [PMID:42404495].

### 3.1 Main phenotype table

HPO IDs marked * appear in the HPO annotation source [HPOA:OMIM:272440]; the others are suggested terms. "Onset" is as inferred from the sources.

| Phenotype (type) | Suggested HPO term | Frequency (n/43) | Onset | Notes | Citations |
|---|---|---|---|---|---|
| Microcephaly (clinical sign) | HP:0000252* | 34 (79%) | Congenital/neonatal; "postnatal" in several reports | Neonates usually present with it; severity variable | [PMID:42404495] [PMID:12416644] |
| Stunting / short stature (sign) | HP:0004322 | 35 (81%) | Pre- and postnatal | Persists into adulthood in most | [PMID:42404495] [PMID:8395190] |
| Postnatal growth retardation (sign) | HP:0008897* | 33 (77%) | Postnatal | Few reached the 3rd–10th centile or above | [PMID:42404495] |
| Intrauterine growth retardation (sign) | HP:0001511* | 21 (49%) | Prenatal | Fetal growth restriction in a 2025 case | [PMID:42404495] [DOI:10.1530/endoabs.110.EP757] |
| Decreased body weight (sign) | HP:0004325* | 24 (56%) | Birth onward | Two overweight patients had normal height and OFC | [PMID:42404495] |
| Cutaneous syndactyly, fingers (physical manifestation) | HP:0012725* | 34 (79%) | Congenital | Mostly complete, mostly digits 3–4 | [PMID:42404495] |
| Cutaneous syndactyly, toes (physical manifestation) | HP:0010714* (2–4 toe) | 32 (74%) | Congenital | Complete osseous syndactyly in 3 (7%) | [PMID:42404495] |
| Bilateral clinodactyly (sign) | HP:0040019* (finger) | 17 (40%) | Congenital | Mainly fifth finger | [PMID:42404495] |
| Brachydactyly | HP:0001156 | 8 (19%) | Congenital | Metacarpals/metatarsals most affected in one family | [PMID:42404495] [PMID:8395190] |
| Camptodactyly; aphalangia; broad great toes | HP:0100490 (camptodactyly) | 2 (4.7%) each | Congenital | Rare | [PMID:42404495] |
| Broad prominent nasal bridge (sign) | HP:0000431* | 23 (53%) | Congenital | Core facial feature | [PMID:42404495] |
| Underdeveloped nasal alae (sign) | HP:0000430* | 13 (30%) | Congenital | | [PMID:42404495] |
| Thin vermilion border | HP:0000233* | 8 (19%) | Congenital | | [PMID:42404495] |
| Micrognathia | HP:0000347 | 4 (9.3%) | Congenital | Seen in two brothers with compound heterozygous variants | [PMID:42404495] [PMID:34921061] |
| Broad forehead; prominent forehead | HP:0000337* | 6 (14%) each | Congenital | Narrow forehead in 1 | [PMID:42404495] |
| High anterior hairline | HP:0009890 | 8 (19%) | Congenital | Frontal upsweep of hair | [PMID:42404495] |
| Telecanthus | HP:0000506 | 13 (30%) | Congenital | | [PMID:42404495] |
| Small palpebral fissures | HP:0012745 | 10 (23%) | Congenital | | [PMID:42404495] |
| Epicanthal folds; mild ptosis; strabismus | HP:0000286; HP:0000508; HP:0000486 | 5; 3; 2 (12%; 7%; 5%) | Congenital | | [PMID:42404495] |
| Small primary teeth (microdontia) | HP:0000691* | 9 (21%) | Childhood | Serrated incisors in HPO | [PMID:42404495] [HPOA:OMIM:272440] |
| Global developmental delay (behavioural/neurological) | HP:0001263 | 30 (70%) | Infancy | | [PMID:42404495] |
| Intellectual disability | HP:0001249* | 30 (70%) | Childhood | Mild to severe; one normal-intellect case | [PMID:42404495] [PMID:35224850] |
| Impaired speech | HP:0000750 | 30 (70%) | Childhood | Speech often most affected | [PMID:42404495] [PMID:15365457] |
| Seizures | HP:0001250* | 8 (19%) | Variable | EEG spike/wave in those affected | [PMID:42404495] |
| Autism / autistic behaviour | HP:0000729 | 1 (2.3%) | Childhood | Described as uncommon | [PMID:42404495] |
| Hearing loss (conductive; sensorineural and conductive) | HP:0000365 | 1 each (2.3%) | Not reported | | [PMID:42404495] |
| Cryptorchidism (sign) | HP:0000028* | 11 (26% of 43; 39% of the 28 males, calculated here) | Congenital | Most prevalent genitourinary finding | [PMID:42404495] |
| Renal hypoplasia; renal aplasia | HP:0000089; HP:0000104 | 1 each (2.3%) | Congenital | Later case series adds more | [PMID:42404495] [PMID:38738944] |
| Atrial / ventricular septal defect | HP:0001631; HP:0001629* | 1 each (2.3%) | Congenital | only occasionally seen | [PMID:42404495] |

### 3.2 Craniofacial

The face is the namesake feature. The OMIM/HPO description lists a high, broad nasal bridge, thin alae nasi, micrognathia and a high frontal hairline [HPOA:OMIM:272440]. Beyond the nasal bridge (23/43), the review counts telecanthus (13), small palpebral fissures (10), thin vermilion border (8), micrognathia (4) and low-hanging columella (2) [PMID:42404495]. Franceschini et al. stressed "the peculiar and specific shape of the nasal bridge" [PMID:12416644]. They also proposed that the unusual metacarpophalangeal profile "could be, if confirmed, a good marker of this syndrome" [PMID:12416644]. The review states that clinically diagnosed cases are much more variable than molecularly confirmed ones, and that no consistent genotype–severity relationship exists [PMID:42404495].

### 3.3 Limbs

Cutaneous syndactyly of fingers and toes is the hallmark: 34 patients had finger and 32 toe involvement, and the review reports "The majority of patients exhibited complete cutaneous syndactyly of toes and fingers" [PMID:42404495]. Bony (osseous) syndactyly was recorded in 3 patients [PMID:42404495], for example bony syndactyly of the hands in an 18-year-old woman [PMID:24222867]. Radiology in some cases showed delayed bone age, osteopenia, carpal/tarsal fusions and one partial sacral agenesis [PMID:42404495]. **Conflict:** one patient with polydactyly was described as a feature "not been reported previously" [PMID:10533026]. OMIM-derived text also mentions polydactyly [HPOA:OMIM:272440], but the review's Table 1 does not list it. Treat it as rare and unconfirmed.

### 3.4 Growth

Growth failure begins before birth (IUGR in 21/43) and persists postnatally (33/43). In one girl with compound heterozygous CKAP2L variants, growth "slowed down" to -3.30 SDS at 16 years [DOI:10.1530/endoabs.110.EP757]; GH, cortisol and thyroid deficiency were excluded in that case [DOI:10.1530/endoabs.110.EP757]. Heterogeneity exists: two overweight patients had normal height and OFC [PMID:42404495].

### 3.5 Neurodevelopmental

Developmental delay, intellectual disability and speech impairment each occurred in 30/43 (70%) [PMID:42404495]. Severity ranged from borderline/mild delay in three non-consanguineous patients [PMID:10532170] to severe intellectual disability with epilepsy [PMID:18553552]. **Conflict:** the HPO set includes dystonia and cerebellar atrophy [HPOA:OMIM:272440], whereas the review reports most patients lacked dystonia and lists hypertonia in one patient [PMID:42404495]. MRI in some cases showed enlarged subarachnoid spaces and ventricles, megacisterna magna, vermis hypoplasia and a thin posterior corpus callosum [PMID:42404495]; one 2025 case had an unremarkable brain MRI [DOI:10.1530/endoabs.110.EP757].

### 3.6 Genitourinary and renal

Cryptorchidism is the commonest genitourinary finding. HPO also lists occasional ambiguous genitalia [HPOA:OMIM:272440]. A 2024 report of three families with homozygous CKAP2L frameshifts proposed renal hypoplasia/aplasia, renal cysts, renal cortical thinning and hypo-/hypermelanotic macules as features not previously associated with the syndrome [PMID:38738944]. The review recorded renal hypoplasia and aplasia in one patient each, plus single inguinal hernia cases [PMID:42404495].

### 3.7 Ectodermal and dental

Sharif et al. reported unusual teeth and hair in both children and suggested ectodermal involvement may be under-recognised [PMID:15365457]. Dental findings include small primary teeth, serrated incisors, delayed secondary dentition [PMID:42404495], primary microdontia [PMID:10532170], missing lateral incisors with delayed eruption [PMID:26813917], and congenitally missing mandibular central incisors with taurodontism [PMID:24222867]. HPO lists sparse hair, hypertrichosis and frontal hirsutism, with "Occasional" frequency for some [HPOA:OMIM:272440].

### 3.8 Ocular

Eye features are mostly minor facial-fissure and lid findings (counts above). **Conflict:** HPO lists optic atrophy, visual impairment and proptosis [HPOA:OMIM:272440], none of which appear in the review's Table 1 [PMID:42404495]. A single case had loss of vision in the left eye with an eye prosthesis, with no cause given [PMID:24222867].

### 3.9 Endocrine and pubertal; newly proposed features

The review mentions GnRH agonist injections to suppress early puberty [PMID:42404495]. By contrast, a girl with compound heterozygous CKAP2L variants (c.1092_1093del and c.1534_1537del) had thelarche/pubarche at 10 years but never menarche. She had a hypoplastic uterus and small ovaries on ultrasound, and was amenorrhoeic at 17 on ethinylestradiol [DOI:10.1530/endoabs.110.EP757]. Her authors note delayed puberty "although there are other cases described with precocious puberty" [DOI:10.1530/endoabs.110.EP757]. Other newly proposed features: unilateral congenital talipes equinovarus, "a feature not previously recorded" (homozygous c.552_555delCAAA) [PMID:33913579]; an adolescent male with CKAP2L-related disease and normal intellect (title-level evidence only) [PMID:35224850]; and in the review, nail fusion with syndactyly, interdigital webbing and one case of severe atopy with elevated IgE [PMID:42404495]. Not reported in the available sources: phenotype-specific onset ages beyond the above, and any QoL measure.

## 4. Genetic/Molecular Information

### Causal gene and protein
Filippi syndrome (OMIM:272440) is caused by "homozygous or compound heterozygous mutation in the CKAP2L gene (616174) on chromosome 2q14" [OMIM:272440]. OMIM lists inheritance as autosomal recessive [OMIM:272440]. Gene identifiers on the retrieved sources: gene symbol CKAP2L (cytoskeleton-associated protein 2-like); OMIM gene 616174 [OMIM:616174]; NCBI GeneID 150468 [GeneID:150468]; UniProt Q8IYA6 [UniProtKB:Q8IYA6]; Ensembl ENSG00000169607 [gnomAD:CKAP2L]. The HGNC ID was not captured on any source. ClinVar variants are annotated on transcript NM_152515.5 [ClinVar:CKAP2L-gene-query]; the case reports use NM_152515.3 [PMID:38738944]. UniProt describes the protein as a "Microtubule-associated protein required for mitotic spindle formation and cell-cycle progression in neural progenitor cells." [UniProtKB:Q8IYA6]. CKAP2L is the only known paralogue of CKAP2 [PMID:39073037]. The mouse ortholog is Ckap2l (GeneID 70466; aliases radmis, rdm) and the zebrafish ortholog is ckap2l (GeneID 569937) [GeneID:70466] [GeneID:569937].

### Reported pathogenic variants
Except for c.1759-2A>G, whose zygosity was not captured, the variants below are germline and biallelic. Hussain et al. identified six different deleterious variants in five unrelated probands (FP1, FP5, FP7, FP8, FP9) [PMID:25439729]. Index individuals FP2, FP3, FP4 and FP6 had no CKAP2L variant found [PMID:25439729]. ClinVar classifications are from a gene-level query of 298 records and several rest on a single submitter or lack assertion criteria [ClinVar:CKAP2L-gene-query].

| HGVS (cDNA) | Protein effect / type | Zygosity | Family / origin | ClinVar (germline) | Population frequency | Source |
|---|---|---|---|---|---|---|
| c.571dupA | p.Ile191Asnfs*6; frameshift | Homozygous | Sardinian family, two affected brothers (FP1) | Pathogenic, no assertion criteria (VCV 162384) | Absent from dbSNP135, 1000 Genomes, EVS ESP6500 and an in-house set of >1,600 exomes [PMID:25439729]; gnomAD v4 has no exome record but genome AC=2/AN=152,356 (AF 1.3e-5) [gnomAD:CKAP2L] | [PMID:25439729] [ClinVar:CKAP2L-gene-query] [gnomAD:CKAP2L] |
| c.554_555delAA | p.Lys185fs; frameshift | Homozygous | Turkish (FP7) in Hussain; also one of three families in Bas 2024 (origin not stated) | Pathogenic, single submitter (VCV 162389) | 3/12,507 EVS chromosomes, never homozygous; proposed founder allele [PMID:25439729]; gnomAD v4 exome AC=10/AN=1,450,056, hom=0 (AF 6.9e-6, computed), genome AC=5/AN=152,210 [gnomAD:CKAP2L] | [PMID:25439729] [PMID:38738944] [ClinVar:CKAP2L-gene-query] [gnomAD:CKAP2L] |
| c.2T>C | p.Met1Thr; start-codon loss | Homozygous | UK (FP5) | Pathogenic, no assertion criteria (VCV 162385) | gnomAD v4 exome AC=4/AN=1,461,844, hom=0 (AF 2.7e-6, computed); genome AC=1/AN=152,276 [gnomAD:CKAP2L] | [PMID:25439729] [ClinVar:CKAP2L-gene-query] [gnomAD:CKAP2L] |
| c.157_485del | p.Thr53Tyrfs*6 (329 bp deletion of the 5' end of exon 4); frameshift | Homozygous | UK (FP8) | Not captured | Not returned by the gnomAD v4 CKAP2L variant query [gnomAD:CKAP2L] | [PMID:25439729] [gnomAD:CKAP2L] |
| c.78_79insTT | p.Gly27fs; insertion | Compound heterozygous with c.751delA | UK (FP9) | Pathogenic/Likely pathogenic, multiple submitters, no conflicts (VCV 162386) | gnomAD v4 exome AC=55/AN=1,461,776, hom=0 (AF 3.8e-5, computed); genome AC=1/AN=152,150 [gnomAD:CKAP2L] | [PMID:25439729] [ClinVar:CKAP2L-gene-query] [gnomAD:CKAP2L] |
| c.751delA | p.Ser251fs; deletion | Compound heterozygous with c.78_79insTT | UK (FP9) | Pathogenic, no assertion criteria (VCV 162387) | Not returned by the gnomAD v4 CKAP2L variant query [gnomAD:CKAP2L] | [PMID:25439729] [ClinVar:CKAP2L-gene-query] [gnomAD:CKAP2L] |
| c.552_555delCAAA | p.Asn184Lysfs*8; frameshift | Homozygous | Single female patient (Karakaya) | Likely pathogenic, single submitter (VCV 804387) | gnomAD v4 exome AC=11/AN=1,450,056, hom=0 (AF 7.6e-6, computed); no genome record [gnomAD:CKAP2L] | [PMID:33913579] [ClinVar:CKAP2L-gene-query] [gnomAD:CKAP2L] |
| c.981_982del | p.Arg327SerfsTer16 (as annotated in gnomAD); frameshift; novel in Bas 2024 | Homozygous | One of three families | Not captured | gnomAD v4 exome AC=8/AN=1,461,716, hom=0 (AF 5.5e-6, computed); no genome record [gnomAD:CKAP2L] | [PMID:38738944] [gnomAD:CKAP2L] |
| c.1463_1467del | p.Thr488fs (Thr488LysfsTer16); frameshift | Homozygous | One of three families in Bas 2024; also a case with normal microarray and exome-detected variant in the Faheem review | Pathogenic/Likely pathogenic, multiple submitters (VCV 1183968) | gnomAD v4 exome AC=44/AN=1,460,560, hom=0 (AF 3.0e-5, computed); genome AC=5/AN=152,218 [gnomAD:CKAP2L] | [PMID:38738944] [PMID:42404495] [ClinVar:CKAP2L-gene-query] [gnomAD:CKAP2L] |
| c.2066G>A | p.Arg689His; missense | Compound heterozygous with c.1169_1173del | Two affected brothers (Patrick 2022) | Pathogenic, single submitter (VCV 1040806) | gnomAD v4 exome AC=162/AN=1,461,866, hom=0 (AF about 1.1e-4, computed); genome AC=11/AN=152,166 (AF 7.2e-5) [gnomAD:CKAP2L] | [PMID:34921061] [ClinVar:CKAP2L-gene-query] [gnomAD:CKAP2L] |
| c.1169_1173del | p.Ile390LysfsTer4 (ClinVar p.Ile390fs); frameshift | Compound heterozygous with c.2066G>A | Same brothers | Pathogenic, no assertion criteria (VCV 1292042) | gnomAD v4 exome AC=2/AN=1,461,868, hom=0 (AF 1.4e-6, computed); no genome record [gnomAD:CKAP2L] | [PMID:34921061] [ClinVar:CKAP2L-gene-query] [gnomAD:CKAP2L] |
| c.1092_1093del | p.Gln364Hisfs16; frameshift | Compound heterozygous with c.1534_1537del | Girl, no parental consanguinity (Martins 2025) | Not captured; authors classed likely pathogenic | Not captured | [DOI:10.1530/endoabs.110.EP757] |
| c.1534_1537del | p.Lys512Hisfs13; frameshift | Compound heterozygous with c.1092_1093del | Same girl | Not captured; authors classed likely pathogenic | Not captured | [DOI:10.1530/endoabs.110.EP757] |
| c.1759-2A>G | Splice-acceptor substitution, exon 7 (NM_152515.5) | Not captured | Single proband listed to a 2022 report (Yang, ref. 22) in the systematic review's table of reported cases | Not captured | gnomAD v4 exome AC=2/AN=1,450,806, hom=0 (AF 1.4e-6, computed); no genome record [gnomAD:CKAP2L] | [PMID:42404495] [gnomAD:CKAP2L] |

The splice-acceptor variant c.1759-2A>G is not one of Hussain's six variants. It appears in the systematic review's table as a variant in the proband of a 2022 single-patient report (Yang, ref. 22), classed as a splice-acceptor substitution in exon 7 [PMID:42404495]. The 2022 primary report was not among the sources, so its zygosity and phenotype are not captured here. The same allele is present in gnomAD v4 (exome AC=2, no homozygotes) [gnomAD:CKAP2L]. In the ClinVar gene query only a different substitution at that position, c.1759-2A>T, was seen, with no germline classification [ClinVar:CKAP2L-gene-query]. No source links c.1759-2A>G to Hussain's families or to a ClinVar classification.

The Capecchi 2018 letter reports a homozygous CKAP2L variant that confirmed the diagnosis, but only the title was available, so its HGVS is not captured [PMID:29473684].  A Chinese-language review also names CKAP2L as the pathogenic gene [PMID:42342642].

### Variant classes and classification
Most variants are truncating. Hussain stated: "The majority were PTC-causing frameshift mutations consistent with loss of function." [PMID:25439729] Five of its six variants were predicted to give premature termination codons in the N-terminal part of the protein, likely with nonsense-mediated decay. The sixth, c.2T>C, removes the start codon [PMID:25439729]. Hussain noted that this variant may redirect initiation to a downstream site and was not functionally tested because FP5 cells were unavailable [PMID:25439729]. Before 2022, all reported probands carried presumed loss-of-function variants (frameshift, canonical splice site, start-methionine) and all but one were homozygous [PMID:34921061]. Patrick 2022 then reported the first missense variant in Filippi syndrome: "these are the first patients with FS to be reported with a missense variant in CKAP2L" [PMID:34921061]. That missense allele (p.Arg689His) is classed Pathogenic in ClinVar on a single submission, yet its gnomAD v4 exome allele count of 162 (AF about 1.1e-4, computed from AC/AN) is a caution [gnomAD:CKAP2L] [ClinVar:CKAP2L-gene-query].

ClinVar holds 298 CKAP2L records: 23 Pathogenic, 7 Likely pathogenic, 5 Pathogenic/Likely pathogenic, 150 Uncertain significance, 4 conflicting, 61 Likely benign, 34 Benign and 9 with no classification [ClinVar:CKAP2L-gene-query]. Two missense variants, c.1186A>G (p.Ile396Val) and c.1604G>A (p.Gly535Asp), have conflicting classifications. A nonsense variant, c.1366A>T (p.Lys456Ter), is classed Pathogenic on a single submission but has not been reported in Filippi syndrome patients [ClinVar:CKAP2L-gene-query].

### Population frequency and constraint
In gnomAD v4 (GRCh38), CKAP2L has pLI of 3.7e-9 and an observed/expected LoF ratio of 0.64 (0.50 to 0.83), with 42 observed against 65.7 expected LoF variants [gnomAD:CKAP2L]. By pLI the gene is not LoF-intolerant. A query returned 2,983 variant records, 159 of them high-confidence LoF (80 frameshift, 48 stop-gained, 18 splice-acceptor, 13 splice-donor). Their summed exome allele count was 483 and genome count 44, with no homozygotes counted [gnomAD:CKAP2L]. A derived estimate, not a gnomAD statement, puts the exome high-confidence LoF carrier frequency at about 6.6e-4 (roughly 1 in 1,500) [gnomAD:CKAP2L].

Variant-level gnomAD v4 lookups exist for most reported Filippi alleles (see the table; AF values are computed as AC/AN). All are rare and none was seen as a homozygote. Exome allele counts were c.2T>C 4, c.1169_1173del 2, c.552_555del 11, c.981_982del 8, c.554_555del 10, c.78_79insTT 55, c.1463_1467del 44, c.1759-2A>G 2 and c.2066G>A 162; c.571dup has only a genome record (AC=2) [gnomAD:CKAP2L]. c.157_485del and c.751del were not returned by the variant query, and no lookup was captured for c.1092_1093del or c.1534_1537del [gnomAD:CKAP2L]. Seeing carriers of recessive alleles in a population database is expected and does not argue against pathogenicity. Hussain made the same point for c.554_555delAA in EVS [PMID:25439729]. The highest allele counts (c.2066G>A, c.78_79insTT, c.1463_1467del) may warrant caution about penetrance or classification, but the sources do not test this.

### Functional consequences
Evidence for loss of function in patient material comes from one study. Lymphoblastoid cell lines (LCLs) from individuals homozygous for c.571dupA lacked CKAP2L at spindle poles: "dividing LCLs established from the individuals homozygous for the c.571dupA mutation did not show CKAP2L at the spindle poles" [PMID:25439729]. Hussain concluded that "loss-of-function mutations in CKAP2L are a major cause of Filippi syndrome" [PMID:25439729]. No functional data on patient cells carrying the other alleles, including the missense allele, were captured. Lyu 2025 raised dominant-negative truncated proteins only as a possibility [PMID:41370039]. Downstream mechanism is covered in Section 6.

### Genotype-phenotype correlation
None is established. The systematic review (43 patients, including Filippi-like cases) found "there is no clear or consistent relationship between specific variants and clinical severity" [PMID:42404495]. Hussain nonetheless noted one feature that seemed to track with genotype: intrauterine growth restriction together with significant microcephaly evident at birth seemed characteristic of individuals with biallelic CKAP2L mutations, and all affected individuals with CKAP2L mutations, but only one (FP6-1) of the four affected individuals without CKAP2L mutations, showed prenatal growth retardation [PMID:25439729]. This is a small-sample observation. It also found clinically diagnosed cases far more variable than molecularly confirmed ones, which "consistently present with microcephaly, syndactyly, and developmental delay" [PMID:42404495]. Individual reports show variability among CKAP2L-confirmed cases. Bas 2024 described renal hypoplasia/aplasia, cysts and cortical thinning in three patients with homozygous frameshifts [PMID:38738944]. Martins 2025 described delayed puberty and amenorrhea, noting other cases with precocious puberty [DOI:10.1530/endoabs.110.EP757].

### Locus and phenotypic heterogeneity
Not every Filippi-like patient has a CKAP2L variant, and several non-CKAP2L findings are on record.
- **CKAP2L-negative families.** In Hussain, four of eight further families had no CKAP2L variant found [PMID:25439729]. All affected individuals in that study had microcephaly, short stature, characteristic facial features, syndactyly and intellectual disability, but prenatal growth retardation distinguished the CKAP2L-positive group: all CKAP2L-positive individuals had it, against only one of four without CKAP2L mutations [PMID:25439729]. Hussain read this as genetic and clinical heterogeneity within the Filippi phenotype. The systematic review notes that "Several studies have also reported normal genome test results" [PMID:42404495], suggesting undiscovered genes or test limits [PMID:42404495].
- **2q24.3-q31.1 microdeletion.** A patient with a heterozygous 10.4 Mb deletion had a Filippi-like phenotype [PMID:25439729]. Lazier 2014 called it possibly "the first causative cytogenetic result in this syndrome" [PMID:24924433], and argued it "suggests that the inheritance may not always be autosomal recessive." [PMID:24924433] They recommended array CGH in evaluating Filippi patients [PMID:24924433]. This is a single case report, and the responsible genes within the deletion are not identified.
- **Mosaic CREBBP.** De Vries 2016 studied a patient with Rubinstein-Taybi/Filippi overlap. Blood DNA was non-diagnostic, but buccal DNA "revealed a mosaic variant in CREBBP" [PMID:26956253]. Exome sequencing had also shown a homozygous C9orf173 variant, novel at the time of analysis [PMID:26956253]. The authors suggested "CREBBP analysis in saliva samples for FLPIS syndrome cases in which no causal CKAP2L variant is detected." [PMID:26956253]
- **Other overlaps.** The systematic review also lists a 14q11.2 gain and a heterozygous HOXD13 missense variant in Filippi-like cases [PMID:42404495]. One French case, with Filippi in the differential diagnosis alongside Rubinstein-Taybi, Tsukahara, Feingold and Tonoki syndromes, was proposed as a possible novel entity [PMID:21416592].

### Modifier genes, epigenetics and chromosomal findings
No modifier genes and no epigenetic data (methylation, expression regulation) were found on the retrieved sources. For chromosomes, karyotypes were reported normal in several cases, for example 46,XY, and in earlier reports that used karyotype alone [PMID:42404495]. Hussain recorded that karyotype, telomere analysis, FISH (22q11.2, 16p13.3) and array CGH had given no explanation in earlier cases [PMID:25439729]. One case had normal chromosomal microarray, and exome sequencing then found a homozygous CKAP2L frameshift [PMID:42404495]. The only chromosomal abnormalities associated with a Filippi-like phenotype are the 2q24.3-q31.1 deletion and 14q11.2 gain above. ClinVar also holds large 2q copy-number records classed Pathogenic, which are not CKAP2L-specific [ClinVar:CKAP2L-gene-query].

## 5. Environmental Information

### Environmental, lifestyle and infectious factors
No environmental, toxic, radiation, pollution, occupational, lifestyle or infectious cause or modifier of Filippi syndrome is reported in the available sources. This is expected for a monogenic congenital disorder whose causal basis is stated as "homozygous or compound heterozygous mutation in the CKAP2L gene" [OMIM:272440]. The 2026 systematic review (43 patients, 22 studies) describes the condition as "a very rare autosomal recessive craniodigital disorder primarily caused by mutations in the gene CKAP2L" [PMID:42404495]. That review extracted parental consanguinity, carrier status and inferred inheritance, but the findings recorded from it include no exposure data [PMID:42404495].

### Evidence status
- **Toxins, teratogens, radiation, pollution, occupational exposures:** not reported in the available sources. Absence of reports is not evidence of absence; none of the case reports or series cited here systematically assessed exposures.
- **Lifestyle factors:** not reported.
- **Infectious agents:** not reported.
- **Gene-environment interaction:** not reported.
- **Phenocopies:** not environmental in origin as far as the sources show. Filippi-like phenotypes are attributed to other genetic causes, such as a 2q24.3q31.1 multi-gene deletion or a HOXD13 missense variant, not to exposures [PMID:42404495].

No database record (OMIM, Orphanet, MONDO, MedGen, HPO annotations) among the available sources lists an environmental risk factor [OMIM:272440] [ORPHA:3255] [MONDO:0010092] [MEDGEN:163197] [HPOA:OMIM:272440]. Evidence type for this section: database and literature review checks only.

## 6. Mechanism / Pathophysiology

### Causal chain
1. Biallelic germline CKAP2L variants, mostly frameshift or start-loss alleles predicted to cause premature termination, with one reported missense allele, **lead to** loss of CKAP2L function (human genetics; demonstrated for c.571dupA only) [PMID:25439729] [PMID:34921061].
2. Loss of function **results in** absence of CKAP2L from spindle poles of dividing cells (demonstrated in patient lymphoblastoid cell lines, LCLs, from individuals homozygous for c.571dupA). An immunoblot detected a protein of approximately 84 kDa, the predicted size of CKAP2L, in wild-type LCL lysates but none in lysates from LCLs of either affected individual [PMID:25439729].
3. Absent spindle-pole CKAP2L **leads to** multipolar, disorganised spindles, supernumerary centrosomes and chromosome segregation defects (demonstrated in patient LCLs; supported by shRNA in mouse neural stem/progenitor cells [PMID:24260314]). In patient LCLs about 26% of cells had disorganised mitotic spindles against 5.33% of wild-type cells; about 25.33% were connected by lagging chromosomes (chromatin bridges) against 4.66%; and about 30.66% of mitotic cells had three or four centrosomes, giving multipolar configurations, against 6.66% of wild-type cells [PMID:25439729]. Counts came from three experiments of more than 50 cells each, in LCLs from two affected brothers compared with wild-type LCLs [PMID:25439729]. Depletion in HeLa and RPE1 cells instead **causes** shortened spindles and cytokinesis failure with multinucleation (in vitro) [PMID:41370039].
4. Mitotic failure in neural progenitors **is proposed to lead to** reduced progenitor proliferation and fewer neurons (**inferred**; no patient brain tissue or progenitor data exist) [PMID:42342642] [PMID:41370039].
5. Reduced neuronal production **results in** microcephaly, with intellectual disability and growth failure presumed to follow (**inferred**). Mouse knockout data support this step (Liu 2026) but contradict it in another knockout (Lyu 2025) [PMID:42105234] [PMID:41370039]. The link to seizures and growth failure is not demonstrated.

Branches from step 2:
- **Cilia/Hedgehog branch.** CKAP2L at primary cilia and its loss **leads to** altered cilium length (Lyu) or reduced Hedgehog signalling (Liu) in cultured cells. How this **causes** any human feature is **inferred only** [PMID:41370039] [PMID:42105234].
- **Digit branch.** The mechanism of syndactyly is **unknown**. Mouse limb buds show weak overall CKAP2L signal but substantial CKAP2L at spindle poles of dividing mesenchymal cells, and at E12.5 it persisted in dividing progenitors including formative chondrocytes of digit cartilage; strong staining was also seen in the fine processes of myogenic progenitor cells that give rise to limb muscle [PMID:25439729]. Hussain judged that CKAP2L is expressed at the right places to be involved, even though the mechanism remains unclear. **Speculation, not tested:** Hussain suggested that CKAP2L deficiency might impair apoptosis in the interdigital spaces through its effects on mitosis and potential activation of mitotic checkpoints, and that CKAP2L might regulate apoptosis in removal of interdigital webbing [PMID:25439729]. No apoptosis data are on the retrieved sources. The knockout mice lack syndactyly [PMID:42105234].
- **Gonad branch.** CKAP2L loss **results in** male subfertility in mice, with defective sperm. The link to cryptorchidism or the delayed puberty with hypoplastic uterus in humans is **not demonstrated** [PMID:41370039] [DOI:10.1530/endoabs.110.EP757].

### Protein dysfunction and localisation
CKAP2L is a microtubule-associated protein. UniProt states it is "required for mitotic spindle formation and cell-cycle progression in neural progenitor cells" [UniProtKB:Q8IYA6]. In wild-type cells there was "very strong CKAP2L staining on microtubules of the spindle pole throughout metaphase to telophase" [PMID:25439729]. Hussain also found CKAP2L on spindle microtubules and the walls of paired centrioles in mouse adult subventricular zone cells by electron microscopy [PMID:25439729]. The Human Protein Atlas lists centrosome, midbody, microtubule, mitotic spindle and basal body categories, but per-category values were not parseable [HPA:ENSG00000169607]. This is antibody-based database evidence.

Radmis, the mouse protein, was found by subtractive screening as a microtubule-associated protein enriched in neural stem/progenitor cells [PMID:24260314]. It is a "putative substrate" [PMID:24260314] of the anaphase-promoting complex (APC/C), degraded through a KEN box [PMID:24260314]. Protein and transcript levels are cell-cycle dependent. Kwon reported a peak in G2/M, relatively high in testis, intestine and spleen [PMID:39073037]. Lyu reported a peak in mitosis and a fall after mitotic exit, mirroring Cyclin B1 in HeLa cells [PMID:41370039]. Both are consistent with cell-cycle-regulated degradation, though direct APC/C data for human CKAP2L are not on the retrieved sources.

### Molecular pathways and cellular processes
**Microtubule dynamics (upstream of spindle defects).** Overexpression has opposite-looking effects to loss. In mouse cells it caused microtubule hyper-stabilisation, severe spindle defects and mitotic arrest [PMID:24260314]. In human cell lines it caused microtubule bundling and prolonged mitosis [PMID:39073037]. Depletion severely impaired centrosomal microtubule nucleation in regrowth assays, yet no stable interaction was found with γ-tubulin or NEDD1, so CKAP2L is probably not a direct stable part of the nucleation machinery [PMID:41370039]. In utero overexpression in mouse brain reduced NSPC proliferation, increased cell-cycle exit, reduced Tbr2+ basal progenitors and shrank the embryonic subventricular zone (gain-of-function, not a disease model) [PMID:24260314]. shRNA loss of function produced multipolar spindles, a chromosome segregation catastrophe and long chromosome bridges between daughter nuclei [PMID:24260314].

**Mitotic spindle, chromosome segregation and cytokinesis.** The patient LCL and shRNA findings above favour a spindle-organisation defect. In the LCLs, the excess of cells with three or four centrosomes (about 30.66% against 6.66%) and of lagging chromosomes (about 25.33% against 4.66%) fits multipolar division with failed segregation. Hussain compared this with supernumerary centrosomes in cells carrying PCNT and CEP152 mutations, implicated in Seckel syndrome [PMID:25439729]. Lyu's HeLa/RPE1 siRNA data add shortened spindles and cytokinesis failure [PMID:41370039]. Liu reports the opposite for CRISPR-knockout NIH3T3 cells: "Unlike previous reports, we found that CKAP2L loss-of-function does not disrupt chromosome segregation" [PMID:42105234]. Liu's own data on this point are given as data not shown [PMID:42105234].

**Cilium length and Hedgehog signalling.** Lyu reported that CKAP2L loss "markedly increases ciliary length in both human and mouse cells" [PMID:41370039], including siRNA in NIH-3T3 cells, and proposed that Filippi syndrome is a "centrosomopathy" [PMID:41370039]. Liu used in vivo proximity-labelling proteomics in radial glia (BLBP-Cilium-TurboID mice) to identify CKAP2L as a ciliary protein. Liu concluded that "CKAP2L regulates neurogenesis by modulating Hedgehog signaling" [PMID:42105234], and that Ckap2l loss in NIH3T3 cells reduces Gli1/Ptch1 transcripts and SMO ciliary localisation [PMID:42105234]. Liu found no change in cilium length or ciliation rate in those knockout cells [PMID:42105234]. This conflicts with Lyu's elongation, and the two groups used different loss methods (siRNA versus CRISPR knockout). CKAP2L was reported in nearly all dorsal-cortex cilia but only a subset of ventral cilia, which Liu suggests explains the moderate knockout phenotype [PMID:42105234]. The paralogue CKAP2 shares 16% amino-acid identity, localises to cilia and may compensate [PMID:42105234].

### Disagreements between sources
**Interphase localisation.** Kwon 2024 (human cell lines) found CKAP2L at the mitotic spindle in mitosis but "During interphase, however, CKAP2L localized mainly to the nucleus." [PMID:39073037] That differs from Hussain, who did not detect CKAP2L in prophase or interphase, and from Yumoto, who found it absent from interphase cytoplasmic microtubules [PMID:25439729] [PMID:39073037]. It also differs from Lyu 2025, who place CKAP2L at the centrosome and ciliary basal body, and from Liu 2026, who find it at primary cilia of interphase cells [PMID:41370039] [PMID:42105234]. The retrieved sources do not reconcile these results. Differences in cell type, antibody and construct are possible explanations but are not tested in the sources.

**Knockout mouse phenotype.** Lyu 2025 (exon 4 deletion, C57BL/6J) found knockout mice "born at Mendelian ratios without gross morphological or behavioral abnormalities" [PMID:41370039] and no overt abnormalities except reduced male fertility [PMID:41370039]. In that study, litter size was not significantly different (4.4 ± 2.8 versus 6.2 ± 0.8 pups, n=3 per genotype, P = 0.3532). Gonadosomatic index was reduced, cauda epididymal sperm count fell from 6.3 to 2.1 x10^6/ml (P < 0.05), motile sperm fell from 52.3% to 26.7% (P < 0.01) and flagella were longer (122.1 versus 112.7 µm) [PMID:41370039]. Lyu did not examine brain size, cortical layers, limbs or digits, so brain and limb phenotypes are untested there. Liu 2026 (CRISPR/Cas9, C57BL/6) reported that knockout mice are born at the expected ratio but "appear runty, exhibit reduced body size, and most are unable to breed" [PMID:42105234]. Liu found adult brain size reduced across multiple dimensions, with pronounced underdevelopment of cortex and most cerebellar lobules [PMID:42105234]. At E13.5 the SOX2+ and TBR2+ layers were thinner, CTIP2+ neurons were reduced at E16.5 and persisted at P3 and P7, and CUX1+ layers were thinner at P7 [PMID:42105234]. Cerebellar proliferation (pH3+ cells in the external granular layer) and area were reduced at P7 [PMID:42105234]. Syndactyly was absent: the knockout "fails to fully recapitulate other symptoms, such as syndactyly" [PMID:42105234]. The studies disagree on microcephaly, body size and fertility. Lyu explains the human-mouse discrepancy by genetic redundancy, species-specific progenitor reliance and dominant-negative truncated human proteins, and suggests that mitotic and ciliary defects may fall below a threshold for gross abnormality in mice [PMID:41370039]. The two alleles differ, and Liu's allele structure was not captured. Lyu's mild result may therefore reflect the exon 4 deletion or background, which the sources do not resolve.

### Checklist of other mechanism categories
- **Metabolic changes:** none reported in the available sources.
- **Immune involvement:** none established. One case of severe atopy with elevated IgE is noted in the systematic review [PMID:42404495].
- **Tissue damage mechanisms:** progenitor-pool depletion is the only proposed mechanism, and it is demonstrated only in the Liu 2026 mouse knockout [PMID:42105234].
- **Biochemical abnormalities:** no disease-specific biomarker. One patient had FSH 7.55 IU/l, LH 3.26 IU/l and estradiol 54.6 pmol/L, with growth hormone, cortisol and thyroid deficiency excluded [DOI:10.1530/endoabs.110.EP757].
- **Epigenetic changes:** none reported.
- **Transcriptomics/proteomics:** no patient transcriptomic or proteomic profiling is reported. Ckap2l mRNA was highest in mouse testis by qRT-PCR [PMID:41370039]. The in vivo ciliary proximity-labelling proteomics in mouse radial glia are described above [PMID:42105234].
- **Single-cell, spatial technologies, CRISPR screens:** none reported. CRISPR was used only to generate knockout alleles [PMID:41370039] [PMID:42105234].
- **Cell types:** human data used LCLs and mouse tissues. Mouse neural-progenitor localisation was seen throughout the E10.5 neural tube, and weakly in limb buds with signal at spindle poles of dividing mesenchymal cells [PMID:25439729].

### Suggested ontology terms (suggested, not taken from the retrieved sources)
- **GO biological process:** mitotic spindle assembly (GO:0090307); chromosome segregation (GO:0007059); cytokinesis (GO:0000910); microtubule nucleation (GO:0007020); regulation of cilium assembly (GO:1902017); smoothened signaling pathway (GO:0007224); anaphase-promoting complex-dependent catabolic process (GO:0031145); neural precursor cell proliferation (GO:0061351); spermatogenesis (GO:0007283).
- **CL:** neural stem cell (CL:0000047); radial glial cell (CL:0000681).
- **UBERON:** neural tube (UBERON:0001049); cerebral cortex (UBERON:0000956); testis (UBERON:0000473); limb bud (UBERON:0002101).

## 7. Anatomical Structures Affected

### 7.1 Organ level

**Primary organs.** The brain and skull are affected through microcephaly (34/43 patients) [PMID:42404495]; MRI abnormalities in some cases include enlarged subarachnoid spaces and lateral ventricles, megacisterna magna, cerebellar vermis hypoplasia and thin posterior corpus callosum [PMID:42404495]. Hands and feet carry cutaneous syndactyly (34 fingers, 32 toes of 43), clinodactyly (17) and rare osseous fusion [PMID:42404495]. The face shows the broad nasal bridge, underdeveloped alae nasi, micrognathia and telecanthus [PMID:42404495].

**Secondary organs.** Testis (cryptorchidism, 11/43) [PMID:42404495]; kidney (renal hypoplasia/aplasia, 1 each in the review; renal cysts and cortical thinning in a 2024 series) [PMID:42404495] [PMID:38738944]; teeth (small primary teeth, serrated incisors, hypodontia, taurodontism) [PMID:42404495] [PMID:24222867]; hair (high anterior hairline, sparse hair, hypertrichosis) [PMID:42404495] [HPOA:OMIM:272440]; eye (small palpebral fissures, telecanthus, ptosis, strabismus; HPO also lists optic atrophy and proptosis, not confirmed by the review) [PMID:42404495] [HPOA:OMIM:272440]; uterus and ovaries (hypoplastic uterus, small ovaries in one case) [DOI:10.1530/endoabs.110.EP757]; heart (ASD and VSD in 1 patient each) [PMID:42404495].

**Systems.** Nervous (neurodevelopmental, seizures), skeletal/limb, craniofacial, genitourinary, ectodermal (teeth, hair, skin pigment), endocrine/reproductive (pubertal), and cardiovascular (occasional).

### 7.2 Tissue and cell level

Mouse and cell evidence ties the gene to dividing neural cells. In mouse embryos at E10.5, CKAP2L immunoreactivity was significant in neural progenitor cells throughout the neural tube and in the myotome, whereas overall limb-bud staining was weak [PMID:25439729]. Staining was nevertheless present at spindle poles of dividing limb mesenchymal cells [PMID:25439729]. (These are mouse immunohistochemistry data, not human tissue.) UniProt describes the protein as required for mitotic spindle formation and cell-cycle progression in neural progenitor cells [UniProtKB:Q8IYA6]. Patient lymphoblastoid cell lines (in vitro) lacked CKAP2L at spindle poles [PMID:25439729].

Suggested Cell Ontology terms: neural stem cell/neuronal stem cell (CL:0000047); radial glial cell (CL:0000681) (the radial-fibre localization is cited to earlier mouse work in the Hussain paper [PMID:25439729]); mesenchymal cell (CL:0008019). Which human cell populations are lost in the phenotype is not established in the available sources (inference only).

### 7.3 Subcellular level

CKAP2L was seen on spindle-pole microtubules from metaphase to telophase and not in prophase or interphase; electron microscopy in mouse placed it on spindle microtubules and on walls of paired centrioles in mitotic subventricular-zone cells [PMID:25439729]. The Human Protein Atlas lists subcellular categories including centrosome, midbody, microtubules, mitotic spindle, mitotic chromosome and basal body, and cell-cycle dependence (the page text could not be parsed into per-category reliability values) [HPA:ENSG00000169607].

| Compartment | Suggested GO CC term | Basis |
|---|---|---|
| Mitotic spindle | GO:0072686 | Immunofluorescence in LCLs [PMID:25439729]; HPA [HPA:ENSG00000169607] |
| Spindle pole | GO:0000922 | Absent in patient cells [PMID:25439729] |
| Microtubule | GO:0005874 | [PMID:25439729]; HPA |
| Centrosome / centriole | GO:0005813 / GO:0005814 | Centriole walls by EM in mouse [PMID:25439729]; HPA centrosome |
| Midbody | GO:0030496 | HPA only |
| Basal body | GO:0036064 | HPA only |
| Mitotic chromosome (condensed chromosome) | GO:0000793 | HPA only |

Cilium and nucleus localization are not covered by the sources used for this section (see Section 6 for ciliary data from Lyu 2025 and Liu 2026).

### 7.4 Localization and laterality

Suggested UBERON terms: brain UBERON:0000955; skull UBERON:0003129; neural tube UBERON:0001049; hand UBERON:0002398; foot UBERON:0002387; finger UBERON:0002389; toe UBERON:0001466; face UBERON:0001456; nose UBERON:0000004; mandible UBERON:0001684; kidney UBERON:0002113; testis UBERON:0000473; tooth UBERON:0001091; eye UBERON:0000970; uterus UBERON:0000995; ovary UBERON:0000992; limb bud UBERON:0002101.

Syndactyly commonly involves digits 3–4 (fingers) and 2–4 (toes) [PMID:42404495] [HPOA:OMIM:272440]. The review tabulates bilateral clinodactyly (17) but does not give a bilateral/unilateral split for syndactyly. Individual reports describe bilateral toe syndactyly and fifth-finger clinodactyly [DOI:10.1530/endoabs.110.EP757] and syndactyly of digits 3–5 on both hands [PMID:24222867]. Talipes equinovarus was unilateral in the one case reported [PMID:33913579]. A general claim that syndactyly is mostly bilateral is therefore only partly supported by the retrieved sources.

## 8. Temporal Development

### Onset

Filippi syndrome is a congenital disorder with prenatal onset of growth restriction. IUGR was recorded in 21/43 patients (49%), and neonates "usually present with microcephaly" [PMID:42404495] and are underweight and growth-restricted at birth [PMID:42404495]. Syndactyly and facial dysmorphism are structural and so present from birth by nature (inference). A 2025 case was full-term with fetal growth restriction [DOI:10.1530/endoabs.110.EP757]. The original 1985 report described three affected sibs, but its clinical detail is not in the sources available [DOI:10.1002/ajmg.1320220416] [OMIM:272440].

Age at diagnosis is highly variable: from birth to 47 years [PMID:42404495]. Individual examples: a girl presenting at 3 years but diagnosed by exome sequencing at 11 [DOI:10.1530/endoabs.110.EP757]; 18- and 15-year-old siblings in a 1993 family report [PMID:8395190]. Late diagnosis reflects absent diagnostic criteria and, before 2014, absent molecular testing [PMID:42404495] [PMID:25439729].

### Progression and course

The structural features (digit fusion, facial form, microcephaly) are not described as progressive; the retrieved sources contain no longitudinal natural-history study, so a static course is an inference. Growth failure is persistent: most patients had postnatal growth retardation continuing into adulthood, with a few reaching the third to tenth centile or above [PMID:42404495]. In the longitudinally described girl, growth slowed to -3.30 SDS by 16 years, microcephaly with IQ 65 was documented at 6 years, puberty began at 10 years with thelarche and pubarche, and menarche had still not occurred at 17 [DOI:10.1530/endoabs.110.EP757]. Seizures occur in some (8/43) with no onset age pooled [PMID:42404495]; the same girl had none [DOI:10.1530/endoabs.110.EP757]. Pubertal timing differs between reports: early puberty treated with GnRH agonists in some [PMID:42404495], delayed in the girl above, who notes other cases had precocious puberty [DOI:10.1530/endoabs.110.EP757]. Surgical release of syndactyly is part of supportive management [PMID:42404495]; one attempt was complicated by infection and loss of half a finger [PMID:24222867].

### Duration, remission and life expectancy

The condition is lifelong; patients up to 47 years at diagnosis are recorded [PMID:42404495]. No remission or spontaneous improvement is described. Survival and life expectancy data are not reported in the available sources.

### Critical periods (inferences)

The expression data below are from mouse studies; the extension to a human critical window is inference. In mouse, Radmis (the mouse CKAP2L protein) localizes to bipolar mitotic spindles and radial fibres of dividing neural stem/progenitor cells in embryonic and perinatal brain [PMID:24260314]. As central nervous system development proceeds, its expression is lost from most brain regions and persists only in several neurogenic regions, and in adult brain it remains in the mitotic spindles of both slowly dividing stem cells and rapid amplifying progenitors [PMID:24260314]. Hussain summarised the same pattern as "The presence of CKAP2L in actively dividing neural progenitor cells of prenatal, perinatal, postnatal, and adult brain" [PMID:25439729]. In the postnatal brain, CKAP2L localizes to the proliferative region of the lateral ventricles and the subventricular zone, and electron microscopy placed it on spindle microtubules in adult subventricular zone cells [PMID:25439729]. Hussain proposed that this persistence might explain why Filippi syndrome causes both prenatal and postnatal microcephaly [PMID:25439729]. Inference: because expression is broadest in embryonic neural progenitors and shrinks to neurogenic niches with age, the window in which loss of CKAP2L most affects brain size is probably prenatal, with a possible smaller postnatal contribution through residual neurogenesis; no human temporal data test this. The following are further inferences, not statements from the retrieved sources. CKAP2L localizes to dividing neural progenitors in the mouse E10.5 neural tube [PMID:25439729] and UniProt notes its role in neural progenitor cell-cycle progression [UniProtKB:Q8IYA6]. Together with prenatal microcephaly and IUGR (Hussain recorded prenatal growth retardation in all CKAP2L-positive individuals, against only one of four without CKAP2L mutations [PMID:25439729]), this suggests the critical window for the brain phenotype is prenatal neurogenesis. Limb patterning in the embryo is similarly likely to be the window for syndactyly, although limb-bud CKAP2L staining was weak [PMID:25439729]. Early-intervention windows (developmental and speech therapy, growth and endocrine monitoring, timing of syndactyly surgery) are not evaluated in any source; the review describes only supportive management [PMID:42404495].

## 9. Inheritance and Population

### Inheritance pattern
Filippi syndrome is autosomal recessive: OMIM's clinical synopsis lists "Autosomal recessive" [OMIM:272440], and Orphanet gives the same inheritance [ORPHA:3255]. The pattern was first inferred from sibships and consanguinity, not demonstrated by genotyping: Filippi (1985) described three affected of eight sibs with healthy, unrelated parents [OMIM:272440]; Meinecke (1993) described an affected brother and sister [PMID:8395190]; Heron (1995) described a girl of consanguineous parents [PMID:7473664]. Gene discovery confirmed biallelic CKAP2L variants, mostly homozygous, in families [PMID:25439729]. Before 2022, all but one reported proband was homozygous [PMID:34921061]. The 2022 report of two brothers compound heterozygous for c.2066G>A (p.Arg689His) and c.1169_1173del was only the second family with two variants in trans [PMID:34921061].

### Penetrance, expressivity, anticipation, mosaicism
- **Penetrance:** not reported in the available sources as a quantified value. In gnomAD, high-confidence LoF records have no counted homozygotes [gnomAD:CKAP2L], so no unaffected biallelic individual is documented.
- **Expressivity:** variable. The 2026 review states that "clinically diagnosed cases show much greater variability in phenotype" than molecularly confirmed cases, which "consistently present with microcephaly, syndactyly, and developmental delay" [PMID:42404495]. It finds "no clear or consistent relationship between specific variants and clinical severity" [PMID:42404495]. Examples of variability: borderline to milder developmental delay in three males [PMID:10532170]; polydactyly in one patient, which "has not been reported previously in the Filippi syndrome" [PMID:10533026]; renal hypoplasia/aplasia and renal cysts in molecularly confirmed patients [PMID:38738944].
- **Mild parental signs (contrary/uncertain):** OMIM notes mild soft-tissue 2-3 toe syndactyly in the mother and maternal grandmother in the Scott et al. (1971) craniodigital family, and a mother with very mild toe syndactyly in the Lorenz et al. (1990) report [OMIM:272440]. These are in related or pre-molecular reports; whether they reflect heterozygote expression in Filippi syndrome is not established.
- **Anticipation, germline mosaicism:** not reported in the available sources.

### Consanguinity and founder effects
Consanguinity is documented in a minority of individual reports and is not summarized across the literature. Heron's patient was born to first-cousin Tunisian parents [OMIM:272440]. Walpole's two brothers and singleton had "young, healthy, non-consanguineous parents" [PMID:10532170]. The 2026 review extracted consanguinity, but its results give no count or ethnic breakdown [PMID:42404495]. Hussain et al. do not state consanguinity in the abstract, though four of their families (FP1, FP5, FP7, FP8) were homozygous, which is compatible with it [PMID:25439729].

The frameshift c.554_555delAA is the only one of six variants in the NHLBI exome database; Hussain et al. found it in 3 of 12,507 chromosomes, never homozygous, and proposed it as a founder allele [PMID:25439729]. The same variant (c.554_555del) was later among the homozygous frameshifts in three families [PMID:38738944]. These data are limited and a founder effect is a proposal, not an established fact.

### Epidemiology
**Prevalence.** Orphanet's class is "<1 / 1 000 000" [ORPHA:3255]. This is an upper bound, not a point estimate; the 2019 Orphanet prevalence report row gives 29 published cases and no prevalence value [ORPHA:3255]. Incidence is not reported in the available sources. Age of onset is listed as infancy/neonatal [ORPHA:3255]. Diagnosis age ranged from birth to 47 years in the 2026 review [PMID:42404495].

**Case counts conflict**, reflecting different dates and definitions:

| Source | Count | Citation |
|---|---|---|
| Franceschini 2002 | 17 known cases (11 males, 5 females in earlier reports plus theirs) | [OMIM:272440] |
| Orphanet/MONDO/HPO text | "less than 25 cases" | [ORPHA:3255] [MONDO:0010092] |
| Hussain 2014 | 28 affected individuals from 20 families worldwide | [PMID:25439729] |
| Orphanet 2019 report | 29 published cases | [ORPHA:3255] |
| Patrick 2022 | fewer than 10 patients with pathogenic CKAP2L variants | [PMID:34921061] |
| Faheem 2026 | 43 patients, 22 studies, including Filippi-like cases | [PMID:42404495] |

The Orphanet/MONDO statement of fewer than 25 cases appears to predate the 2014 count of 28 individuals. The 43 patients include clinically diagnosed and Filippi-like cases, and some have non-CKAP2L findings [PMID:42404495]; the molecularly confirmed number is smaller, and Bas et al. state that "only a few families with molecularly confirmed diagnoses have been reported" [PMID:38738944].

### Carrier frequency (gnomAD; derived)
gnomAD v4 lists 159 high-confidence LoF CKAP2L variant records, the summed exome allele count is 483 and no homozygotes are counted [gnomAD:CKAP2L]. LoF observed/expected is 0.64 (42 observed vs 65.7 expected; upper bound 0.83), and pLI is 3.7e-9, so CKAP2L is not LoF-intolerant by pLI [gnomAD:CKAP2L]. The retriever's derived estimate of the high-confidence LoF carrier frequency is about 6.6e-4 (about 1 in 1,500); this is not stated by gnomAD, uses exomes only, and is approximate [gnomAD:CKAP2L]. Filippi alleles in gnomAD include c.554_555del (exome AC=10, no homozygotes), c.1463_1467del (exome AC=44) and c.2066G>A p.Arg689His (exome AC=162) [gnomAD:CKAP2L]. The relatively common p.Arg689His is classed Pathogenic by one ClinVar submitter [ClinVar:CKAP2L-gene-query]; its pathogenicity as a single allele is uncertain, since the affected brothers carried it in trans with a frameshift [PMID:34921061].

### Demographics and geography
**Geography:** Hussain et al.'s families came from Sardinia (index family), Italy, Poland, Turkey and the UK [PMID:25439729]. Other reports include a Tunisian-parent family [OMIM:272440], the first US case [PMID:7717418] and a second case report from India [PMID:26813917]. The systematic review gives no ethnic breakdown [PMID:42404495]. No variant-specific geographic distribution is established beyond these case origins; Sardinian c.571dupA is documented in one family and gnomAD genomes (AC=2) [gnomAD:CKAP2L].

**Sex:** among 43 patients, 28 were male (65.11%) and 15 female (34.88%) [PMID:42404495]. This may reflect reporting; no sex-specific mechanism is reported. **Age:** reported from birth to 47 years [PMID:42404495].

## 10. Diagnostics

### Overview and evidence base
No Filippi-specific diagnostic guideline exists. A 2026 PRISMA systematic review (22 studies, 43 patients; human clinical evidence from case reports and series) states that "there are no established diagnostic criteria or evidence‐based clinical management guidelines" [PMID:42404495]. Everything below therefore rests on case reports and small series, and gaps are stated as not reported in the available sources.

### Clinical criteria
There are no standardized criteria. The review used a working definition for inclusion: "the clinical presentation met the classical triad of microcephaly, digital syndactyly, and typical facies along with at least one other major feature" [PMID:42404495]. This is a review inclusion rule, not a validated diagnostic criterion. The most frequent findings were craniofacial dysmorphism, digital syndactyly, microcephaly, short stature or growth retardation, and neurodevelopmental impairment [PMID:42404495]. Counts in the 43 patients were: stunting 35, microcephaly 34, postnatal growth retardation 33, broad prominent nasal bridge 23, global developmental delay/intellectual disability/impaired speech 30 each, and seizures 8 [PMID:42404495].

Two points limit the use of a fixed triad. First, "clinically diagnosed cases show much greater variability in phenotype" than molecularly confirmed ones, which "consistently present with microcephaly, syndactyly, and developmental delay" [PMID:42404495]. Second, a CKAP2L-related patient with normal intellect has been reported (title-only source) [PMID:35224850], so intellectual disability is not obligatory. Diagnosis has been made from birth to age 47 years [PMID:42404495].

### Laboratory tests and biomarkers
No disease-specific laboratory biomarker is reported (none specific). In one CKAP2L-confirmed girl, growth hormone, cortisol and thyroid deficiency were excluded, and FSH 7.55 IU/l, LH 3.26 IU/l and estradiol 54.6 pmol/L were recorded during work-up for amenorrhoea (endocrine causes of short stature were thus excluded in this case) [DOI:10.1530/endoabs.110.EP757].

### Imaging and other investigations
- **Brain MRI:** findings are inconsistent. Some cases showed enlarged subarachnoid spaces and lateral ventricles, megacisterna magna, cerebellar vermis hypoplasia and a thin posterior corpus callosum [PMID:42404495]; in the CKAP2L girl above, "Brain magnetic resonance was unremarkable." [DOI:10.1530/endoabs.110.EP757].
- **Skeletal radiology:** reported findings include delayed bone age, osteopenia, partial sacral agenesis, and carpal/tarsal fusions in single cases [PMID:42404495]. Meinecke described brachydactyly with the metacarpals and metatarsals most severely affected [PMID:8395190]. Sandhu documented bony syndactyly of the hands without bone hypoplasia [PMID:24222867]. Bone age was delayed by 1 year at 14 years in the CKAP2L girl [DOI:10.1530/endoabs.110.EP757].
- **Renal and pelvic ultrasound:** Bas et al. (three homozygous-frameshift families) reported renal hypoplasia/aplasia, renal cysts and renal cortical thinning as novel features [PMID:38738944]. The review also lists renal hypoplasia or agenesis in single cases [PMID:42404495]. Pelvic ultrasound showed a hypoplastic uterus and small ovaries in the amenorrhoeic girl [DOI:10.1530/endoabs.110.EP757].
- **Echocardiography:** cardiac findings are occasional (ASD 1, VSD 1, murmur in one) [PMID:42404495]; the review advocates a "multi‐systemic workup at diagnosis", but no specific cardiac protocol is described.
- **EEG:** in patients with seizures, EEG showed "bilateral spike/wave complexes, poor electrical structure, and delayed background activity" [PMID:42404495]. No specific EEG signature is established.
- **Dental imaging/clinical oral exam:** a case report described congenitally missing mandibular central incisors and taurodontism (enlarged pulp chambers) [PMID:24222867]; another, missing lateral incisors and delayed eruption [PMID:26813917].
- **Biopsy/pathology and functional tests:** none specific in the retrieved sources. A research (not clinical) assay showed CKAP2L absent from spindle poles of dividing patient lymphoblastoid cells, with multipolar spindles and chromosome segregation defects (in vitro) [PMID:25439729]; it is not an established diagnostic test.

### Genetic testing
**Gene-level diagnosis.** Filippi syndrome is autosomal recessive, caused by homozygous or compound heterozygous CKAP2L (OMIM 616174, 2q14) variants [OMIM:272440]. Hussain et al. found a homozygous frameshift c.571dupA (p.Ile191Asnfs*6) by homozygosity mapping plus exome sequencing in a Sardinian family; Sanger sequencing of CKAP2L in eight further unrelated individuals found biallelic mutations in four [PMID:25439729]. Other confirmed diagnoses came from exome sequencing (e.g., compound heterozygous c.1092_1093del and c.1534_1537del, [DOI:10.1530/endoabs.110.EP757]; c.2066G>A p.(Arg689His) in trans with c.1169_1173del, [PMID:34921061]), Sanger sequencing (Capecchi 2018, title-only source [PMID:29473684]) and genetic testing (novel homozygous c.552_555delCAAA, [PMID:33913579]). Most reported variants are frameshifts, so exome sequencing or CKAP2L Sanger sequencing is the route used in the reports; the retrieved sources state no formal recommendation. Missense variants are rare: Patrick et al. described "the first patients with FS to be reported with a missense variant in CKAP2L" [PMID:34921061].

**Chromosomal microarray, karyotype, FISH.** These are usually normal in CKAP2L disease. In one case, "Chromosomal microarray analysis returned normal results, but whole exome sequencing identified a homozygous variant in CKAP2L" (c.1463_1467del) [PMID:42404495]. Earlier cases had no genetic explanation from karyotype, telomere analysis, FISH (22q11.2, 16p13.3) or array CGH [PMID:25439729]; Battaglia's child had normal cytogenetics, CGH microarray and GJA1 sequencing [PMID:18553552]. Array CGH still matters for the differential: a Filippi-like patient had a 2q24.3-q31.1 microdeletion, and the authors suggest "the importance of array comparative genomic hybridization in evaluation of patients with Filippi syndrome" [PMID:24924433]; they also note this "suggests that the inheritance may not always be autosomal recessive" [PMID:24924433].

**Negative CKAP2L testing.** In Hussain's cohort four of eight further families had no CKAP2L mutation [PMID:25439729], and the review notes that "Several studies have also reported normal genome test results" [PMID:42404495], possibly undiscovered genes or test limits. In a patient with Rubinstein-Taybi/Filippi overlap, blood DNA gave no diagnosis; buccal DNA revealed a mosaic CREBBP variant, and the authors suggest CREBBP analysis in saliva when no causal CKAP2L variant is found [PMID:26956253]. Mosaicism testing is thus relevant in CKAP2L-negative cases (human case report).

**Not applicable / not established.** mtDNA testing and repeat-expansion testing: not applicable (autosomal recessive nuclear gene; no source supports a role). Omics-based diagnostics (methylation, transcriptomic, proteomic): Not reported in the available sources. Gene panels: a microcephaly or craniodigital panel including CKAP2L is plausible but no source describes one.

### Differential diagnosis
Toriello noted that for six craniodigital syndromes (Scott, Chitayat, Filippi, Zerres, Kelly, Woods) "superficially, distinction among the 6 may be difficult", resolved by detailed phenotype analysis [PMID:7717418].

| Condition | Gene / inheritance | Overlap and distinguishing features (source) |
|---|---|---|
| Feingold 1 | MYCN, autosomal dominant | Microcephaly, short palpebral fissures, short stature, brachymesophalangy, hypoplastic thumbs, toe syndactyly, GI atresia; mild learning disability [PMID:33442900]. Dominant inheritance and GI atresia/hypoplastic thumbs distinguish it. |
| Feingold 2 | MIR17HG | Loss of miR-17-92; mouse work shows distinct mechanisms from type 1 [PMID:29636449]. |
| ODDD | GJA1, autosomal dominant | Ocular, nasal, dental and limb dysmorphism, spastic paraplegia; syndactyly type III [PMID:12457340]. GJA1 sequence normal in a Filippi case [PMID:18553552]. |
| MCPH | MCPH1-7 genes (MCPH1, WDR62, CDK5RAP2, CEP152, ASPM, CENPJ, STIL) | Reduced head circumference at birth with variable intellectual disability; patients are largely phenotypically indistinguishable, per the review [PMID:21668957]. Syndactyly and short stature are not part of the MCPH description in this source. |
| Cornelia de Lange | seven cohesin-pathway genes | Intellectual disability, facial features, upper-limb anomalies, atypical growth; consensus criteria exist [PMID:29995837]. |
| Rubinstein-Taybi / mosaic CREBBP | CREBBP | Overlap reported; mosaic variant found only in buccal DNA [PMID:26956253]. |
| Tsukahara, Tonoki | not in sources | Listed with Rubinstein-Taybi, Filippi and Feingold in a differential [PMID:21416592]. |
| Craniodigital (Scott, Chitayat, Zerres, Kelly, Woods) | not in sources | Overlapping craniofacial anomalies and soft-tissue syndactyly [PMID:7717418]. |
| 2q24.3-q31.1 microdeletion | contiguous deletion (10.4 Mb in the case cited by Hussain) | Filippi-like phenotype; detectable by array CGH [PMID:24924433] [PMID:25439729]. |
| Seckel / primordial dwarfism | — | Not reported in the available sources. |

### Screening
Newborn screening: none described; not reported in the available sources. Neonates usually present with microcephaly and are underweight and growth-restricted at birth [PMID:42404495], which may prompt clinical suspicion. Carrier and cascade screening: no Filippi-specific source in the retrieved sources; see Section 13.

## 11. Outcome/Prognosis

### Survival and mortality
Survival rate, life expectancy and disease-specific mortality: Not reported in the available sources. The 2026 systematic review (22 studies, 43 patients) notes that "treatment details, postintervention outcomes, adverse events, and follow‐up were frequently missing or unclear" and that missing follow-up data limit knowledge of the disease course [PMID:42404495]. No death attributed to Filippi syndrome appears in the retrieved sources. Oldest patients: ages at diagnosis ranged "as early at birth to late at an age of 47 years" [PMID:42404495], which shows only that adults are diagnosed, not survival. Individual adolescent and young-adult cases include an 18-year-old boy and 15-year-old sister [PMID:8395190], an 18-year-old woman [PMID:24222867] and a 17-year-old CKAP2L-confirmed girl [DOI:10.1530/endoabs.110.EP757].

### Growth outcome
Short stature persists. In the review, neonates are usually microcephalic, underweight and growth-restricted, only a few cases improved to the third to tenth centile or above, and most had postnatal growth retardation "progressing to adulthood" [PMID:42404495]. Two overweight patients had normal height and head circumference [PMID:42404495]. Examples: an 18-year-old woman was 4 ft 6 in and 30 kg [PMID:24222867]; a CKAP2L-confirmed girl's growth slowed to -3.30 SDS at 16 years, with bone age delayed 1 year at 14 years [DOI:10.1530/endoabs.110.EP757].

### Neurodevelopmental outcome
Developmental delay, intellectual disability and impaired speech were each reported in 30 of 43 patients; autism in 1 [PMID:42404495]. Severity varies: moderate to severe mental retardation in a sibling pair [PMID:8395190]; severe mental retardation with speech impairment and epilepsy in a child [PMID:18553552]; "marked speech involvement" with moderate retardation in a 9-year-old [PMID:7473664]; IQ 65 (WISC-III, "very low") at 6 years in a CKAP2L girl [DOI:10.1530/endoabs.110.EP757]. Against the general pattern, one CKAP2L-related adolescent had "normal intellect" (title-only source) [PMID:35224850]. Sandhu's case report is internally inconsistent: the source record notes the abstract grades intellectual disability as moderate to severe, while the full text says mild to moderate [PMID:24222867]. Hearing loss is uncommon [PMID:42404495]. The review suggests regular EEG monitoring because of the neurological burden [PMID:42404495].

### Complications and morbidity
- **Seizures:** 8/43; EEG showed spike/wave complexes, background slowing [PMID:42404495]. Absent in the CKAP2L girl above [DOI:10.1530/endoabs.110.EP757].
- **Renal:** renal hypoplasia/aplasia, cysts and cortical thinning in three CKAP2L-homozygous patients [PMID:38738944]; renal hypoplasia/agenesis in single cases of the review [PMID:42404495]. Long-term renal outcome is not reported.
- **Genitourinary:** cryptorchidism in 11/43 [PMID:42404495].
- **Dental:** small primary teeth, delayed secondary dentition and poor oral health [PMID:42404495]; congenitally missing incisors and taurodontism [PMID:24222867].
- **Puberty/endocrine:** early puberty requiring GnRH agonist is reported [PMID:42404495], whereas one CKAP2L girl had delayed puberty: thelarche and pubarche at 10 years, no menarche by 17, hypoplastic uterus and small ovaries [DOI:10.1530/endoabs.110.EP757]. The authors state other cases are described with precocious puberty [DOI:10.1530/endoabs.110.EP757].
- **Surgical complication:** in one adult, an attempted finger separation was complicated by infection and loss of half of the left ring finger [PMID:24222867].
- **Other:** cardiac findings are occasional (ASD 1, VSD 1) [PMID:42404495].

### Quality of life, recovery, prognostic factors
Quality-of-life measures and patient-reported outcomes: none reported. Recovery potential: no disease-modifying therapy exists, and none of the retrieved sources describes recovery of the core features. Prognostic biomarkers: none. Genotype does not predict severity: "there is no clear or consistent relationship between specific variants and clinical severity" [PMID:42404495]. Molecularly confirmed cases are more uniform than clinically diagnosed ones, and truncating variants are associated with the classical presentation [PMID:42404495]. Because most data are single case reports, prognosis estimates are low-certainty.

## 12. Treatment

### Treatment strategy
No established treatment protocol or evidence-based management guideline exists. The 2026 systematic review states that management "primarily focuses on addressing associated conditions" and calls for a multidisciplinary approach spanning genetics, orthopedics, neurology, endocrinology and rehabilitation [PMID:42404495]. Treatment is symptomatic and supportive. Evidence is limited to case reports; treatment details and post-intervention outcomes were frequently missing [PMID:42404495].

### Pharmacotherapy
- **Antiepileptic medication** for seizures (8/43 patients had seizures); the review cites its use in two included reports but the retrieved sources do not name specific drugs or response [PMID:42404495]. Suggested NCIT concept: Antiepileptic/Anticonvulsant Agent (ID not verified).
- **GnRH agonist injections** "to suppress early puberty", reported in one included study [PMID:42404495]. Suggested NCIT concept: Gonadotropin-Releasing Hormone Agonist. The dose and outcome are not reported in the available sources.
- **Estrogen replacement:** in a CKAP2L compound-heterozygous girl with delayed puberty and amenorrhoea at 17 years, "ethinylestradiol was initiated" [DOI:10.1530/endoabs.110.EP757]; response is not reported. Suggested NCIT concept: Ethinyl Estradiol (chemical entity, with CHEBI ethinylestradiol as the corresponding chemical term).
- **Growth hormone:** the same girl's growth hormone deficiency was excluded [DOI:10.1530/endoabs.110.EP757]; GH treatment is not reported in the retrieved sources for Filippi syndrome.
- **Pharmacogenomics:** none reported.

### Surgical and procedural
- **Syndactyly release:** "syndactyly surgery to release fingers" is listed among reported management [PMID:42404495]. Outcomes are mostly unreported. One adult had an attempted separation of the fingers complicated by infection, losing half of the left ring finger [PMID:24222867]. Suggested NCIT concept: Syndactyly Release / Surgical Procedure.
- **Dental replacement:** replacing missing teeth is reported [PMID:42404495]; the review also mentions dental prostheses. Suggested NCIT concept: Dental Prosthesis Placement (label only).
- **Orchiopexy and talipes correction:** cryptorchidism (11/43) [PMID:42404495] and congenital talipes equinovarus (one CKAP2L case) [PMID:33913579] are documented, but treatment of these is not reported in the available sources.

### Supportive and rehabilitative care
The review lists "supportive therapies such as occupational, physical, and speech therapy to improve motor skills and communication" [PMID:42404495]. Suggested NCIT concepts: Occupational Therapy, Physical Therapy, Speech Therapy. Developmental and educational support is implied by the high frequency of developmental delay (30/43) and speech impairment (30/43) [PMID:42404495], but no outcome data are available. Regular EEG monitoring is suggested in patients with neurological involvement [PMID:42404495].

### Advanced and experimental therapies
Gene therapy, cell therapy, RNA-based therapy, targeted therapy and immunotherapy: none reported; this is a loss-of-function disorder and no such approach appears in the retrieved sources. ClinicalTrials.gov: a query on CKAP2L returned zero studies, and the term "Filippi" returned 50 studies none of which concerned Filippi syndrome or CKAP2L [ClinicalTrials.gov:CKAP2L-query]. No clinical trial is known from the available sources.

### Treatment outcomes
Outcome data are anecdotal. Of the retrieved sources, only the amenorrhoea case reports an intervention (ethinylestradiol) and the Sandhu case reports a surgical complication; none provides a controlled or quantitative treatment response [DOI:10.1530/endoabs.110.EP757] [PMID:24222867]. Evidence type: human case reports and a systematic review of them; no randomized or comparative evidence.

## 13. Prevention

### Evidence status
No Filippi-specific prevention study, guideline or public-health programme was found in the available sources. Statements below are limited to what the retrieved sources support; other points are marked as not sourced.

### Primary prevention and risk stratification
Filippi syndrome is autosomal recessive, caused by homozygous or compound heterozygous CKAP2L variants [OMIM:272440]. Risk factors visible in the retrieved sources are parental consanguinity in some families (for example, a girl born to first-cousin Tunisian parents [OMIM:272440]; a girl born to consanguineous parents [PMID:7473664]) and an affected sibling: three of eight sibs were affected in Filippi's original family with healthy, unrelated parents [OMIM:272440]; a Sardinian family had two affected children [PMID:25439729]; two brothers [PMID:34921061]; and a brother and sister [PMID:8395190]. Consanguinity is not universal: another CKAP2L patient had "no parental consanguinity" [DOI:10.1530/endoabs.110.EP757], and the systematic review extracted consanguinity data but reports no count [PMID:42404495]. A numeric recurrence risk is not stated in the retrieved sources; the autosomal recessive pattern is the supported basis for counselling.

An important caveat for recurrence counselling is locus heterogeneity: a Filippi-like patient with a 2q24.3-q31.1 microdeletion led the authors to suggest "the inheritance may not always be autosomal recessive" [PMID:24924433], and a Filippi/Rubinstein-Taybi overlap patient had a mosaic CREBBP variant [PMID:26956253]. In CKAP2L-negative families, risk therefore depends on the alternative diagnosis.

### Genetic counselling, carrier and prenatal testing
Carrier testing of relatives once the familial variants are known, prenatal diagnosis and preimplantation testing in Filippi syndrome: no Filippi-specific source in the retrieved sources (not reported in the available sources). By analogy only, a review of autosomal recessive primary microcephaly states that "carrier detection/prenatal diagnosis in MCPH families can help reducing the incidence" [PMID:21668957]; this is a different disease. The parents in Filippi's original family were described as healthy [OMIM:272440]; OMIM also records mild toe syndactyly in mothers of children with craniodigital syndromes described by Scott (1971) and Lorenz (1990), but whether those mothers were CKAP2L carriers is not established [OMIM:272440].

### Screening, secondary and tertiary prevention
Newborn screening: none. Early detection relies on recognising neonatal microcephaly and growth restriction [PMID:42404495]. Secondary prevention (surveillance): the review stresses "a multi‐systemic workup at diagnosis" given cardiac, renal and genital anomalies and recommends regular EEG monitoring [PMID:42404495]. Bas et al. report renal hypoplasia/aplasia, cysts and cortical thinning and call the kidney connection "valuable for future research" [PMID:38738944]; this is not a formal renal ultrasound surveillance recommendation, though renal imaging at diagnosis is a reasonable inference. Tertiary prevention consists of the supportive measures described in Section 12 (seizure control, therapy, dental care, puberty management).

### Not applicable
Immunization, behavioural interventions, environmental or public-health measures, and prophylactic drug therapy: none reported or applicable.

## 14. Other Species / Natural Disease

### Taxonomy and orthologous genes

CKAP2L has annotated orthologs in several species. The NCBI Taxon IDs below are standard identifiers (suggested; not stated on the source sources). NCBI Gene IDs and ortholog statements come from NCBI Gene records [GeneID:150468] [GeneID:70466] [GeneID:680515] [GeneID:569937].

| Species | NCBI Taxon (suggested) | Gene symbol | NCBI Gene ID | Notes from the retrieved sources |
|---|---|---|---|---|
| Human | 9606 | CKAP2L | 150468 | Chromosome 2. NCBI summary: the protein "is thought to be a mitotic spindle protein important to neural stem or progenitor cells." [GeneID:150468] |
| Mouse | 10090 | Ckap2l (aliases radmis, rdm) | 70466 | Chromosome 2. Orthologous to human CKAP2L [GeneID:70466]. MGI marker [MGI:1917716]. The Alliance record cross-references NCBI_Gene:70466 [Alliance:Ckap2l]. |
| Rat | 10116 | Ckap2l | 680515 | NCBI record exists. No rat gene summary or phenotype is available on the retrieved sources [GeneID:680515]. |
| Zebrafish | 7955 | ckap2l | 569937 | Chromosome 5. "Orthologous to human CKAP2L (cytoskeleton associated protein 2L)." [GeneID:569937] |

NCBI also lists Ckap2l records for *Rattus rattus* (116901958), *Mus pahari* (110318613) and *Mus caroli* (110287303) [GeneID:680515]. Their taxon IDs are not on the retrieved sources.

### Naturally occurring disease, breeds and veterinary relevance

- **Natural disease in other species:** No naturally occurring CKAP2L-related disease in any non-human species is reported in the available sources. The task brief notes that OMIA returned nothing, and no OMIA record is on the retrieved sources.
- **Breed:** None; not applicable.
- **Veterinary relevance:** Not reported in the available sources.
- **Transmission and zoonotic potential:** Not applicable. Filippi syndrome is described as a "rare, presumably autosomal-recessive disorder" [PMID:25439729]. It is a heritable condition, not an infectious one.

### Comparative pathology and conservation

Mouse studies show that Ckap2l loss only partly reproduces the human disease. Knockout mice show reduced body size and smaller brains but no syndactyly [PMID:42105234]. A separate knockout reported no overt developmental abnormalities beyond reduced male fertility [PMID:41370039]. The two knockouts are compared in Section 15.

The retrieved sources give limited evidence on how well the gene is conserved. Human CKAP2L and the mouse Radmis protein are the same gene: "Mutations in CKAP2L, the human homolog of the mouse Radmis gene, cause Filippi syndrome." [PMID:25439729] Both species show spindle-pole localisation in dividing cells [PMID:25439729] [PMID:24260314]. The MGI/Alliance automated description lists mouse Ckap2l as active in the mitotic spindle and acting in neuroblast division in the subventricular zone [Alliance:Ckap2l].

Within the CKAP2 family, CKAP2L is "the only known paralogue" of CKAP2 [PMID:39073037]. The two share only 16% amino acid identity plus a C-terminal CKAP2 super-family domain in mouse [PMID:42105234]. Percent identity between orthologs across species is not reported in the available sources. No zebrafish or rat functional data are on the retrieved sources, and no phylogenetic analysis is either.

## 15. Model Organisms

### Overview of model systems

Evidence for Filippi syndrome and CKAP2L comes from three kinds of system: mouse knockout lines, mouse in utero knockdown and overexpression, and cell-based work in patient-derived and standard cell lines. No zebrafish, rat or other non-mouse animal model is reported in the available sources. The sources also disagree on what the knockout phenotype is.

### Mouse models

**Knockout, Lyu 2025.** The allele was made by CRISPR-Cas9 with dual sgRNAs "to delete exon 4 of the mouse *Ckap2l* gene" on a C57BL/6J background, at the Shanghai Model Organisms Center [PMID:41370039]. Mice were "born at Mendelian ratios without gross morphological or behavioral abnormalities" [PMID:41370039]. The reported abnormality was male subfertility:
- Cauda epididymal sperm counts were (2.1 ± 1.1)×10^6/ml in knockouts against (6.3 ± 2.3)×10^6/ml in wild type (n=3 each; P<0.05).
- Motile sperm were 26.7 ± 6.8% against 52.3 ± 3.4% (P<0.01).
- Flagella were longer, 122.1 ± 8.5 µm against 112.7 ± 2.4 µm (P<0.01), which the authors call teratospermia.
- The litter-size difference (4.4 ± 2.8 against 6.2 ± 0.8 pups) was not significant, P = 0.3532 [PMID:41370039].

Brain, limb and digit phenotypes were not examined. The paper shows only gross morphology of one 8-week-old mouse [PMID:41370039].

**Knockout, Liu 2026.** These mice were also made by CRISPR/Cas9 on C57BL/6, but the allele structure is given only in a supplementary figure [PMID:42105234]. Western blot "confirmed the complete removal of CKAP2L from the homozygous brain" [PMID:42105234]. Findings:
- Mice were born at the expected ratio but "appear runty, exhibit reduced body size, and most are unable to breed" [PMID:42105234].
- Adult brain size was reduced in several dimensions, with the cortex and most cerebellar lobules most affected. For brain size, 10 mutant adults were measured [PMID:42105234].
- At E13.5, SOX2+ and TBR2+ progenitor layers and overall cortical thickness were reduced. At E16.5, CTIP2+ neurons were reduced; this persisted at P3 and P7, and CUX1+ layers were thinner at P7 [PMID:42105234].
- The anterior subventricular zone and dentate gyrus progenitor pools were reduced at birth. Cerebellar hypoplasia was found at P7 [PMID:42105234].
- Syndactyly was not recapitulated: the model "fails to fully recapitulate other symptoms, such as syndactyly" [PMID:42105234].

**IMPC allele.** The IMPC lists "endonuclease-mediated mutation" alleles from three centres (BCM, Shanghai Model Organisms Center, GemPharmatech) and phenotyping data availability [IMPC:Ckap2l]. The page lists no significant phenotypes ("Significant Phenotypes (0)"). Growth, reproductive, skeleton and behaviour/neurological categories were not significant. Body weight and viability data exist, with no outcome stated, and there is no imaging data [IMPC:Ckap2l]. An earlier IMPC Solr query for the marker returned zero documents, which reflects the access route and not the phenotype [MGI:1917716]. The Alliance allele endpoint returned 928 records, but the 20 retrieved were all dbSNP variants and no targeted allele was visible [Alliance:Ckap2l].

**Radmis knockdown and overexpression, Yumoto 2013.** Radmis (Ckap2l) was found in a screen for proteins enriched in neural stem/progenitor cells. shRNA knockdown induced "the multipolar mitotic spindle structure" and chromosome segregation catastrophe. In utero electroporation of an overexpression construct reduced progenitor proliferation, increased cell-cycle exit and shrank the embryonic subventricular zone, with fewer Tbr2+ cells [PMID:24260314]. Overexpression in vitro caused hyper-stabilised microtubules and mitotic arrest [PMID:24260314].

### Cell models

- **Patient lymphoblastoid cell lines (LCLs):** Cells from two individuals homozygous for c.571dupA lacked CKAP2L at spindle poles and showed multipolar spindles and chromosome segregation defects [PMID:25439729]. Wild-type HaCaT cells were also used for localisation [PMID:25439729].
- **HeLa and RPE1:** CKAP2L depletion shortened spindles, caused cytokinesis failure with multinucleation, and impaired centrosomal microtubule regrowth [PMID:41370039]. Depletion also lengthened cilia [PMID:41370039].
- **Mouse NIH3T3:** siRNA knockdown lengthened primary cilia [PMID:41370039]. By contrast, CRISPR knockout cells showed "no abnormalities in cilium length or ciliation rate" with normal chromosome segregation (data not shown), but reduced Hedgehog signalling [PMID:42105234].
- **Human cancer lines:** CKAP2L overexpression caused microtubule bundling and prolonged mitosis [PMID:39073037].

### Phenotype recapitulation

| Human feature [PMID:25439729] | Lyu KO (exon 4) | Liu KO | IMPC | Radmis shRNA/in utero (Yumoto) | Cells |
|---|---|---|---|---|---|
| Microcephaly | Not examined | Yes; reduced brain size, thin cortex | No significant phenotype | Progenitor depletion on overexpression; knockdown cell-cycle defects | n/a |
| Growth failure | No gross abnormality | Runty, reduced body size | Growth not significant | n/a | n/a |
| Syndactyly | Not examined | Not recapitulated | Skeleton not significant | n/a | n/a |
| Spindle/mitotic defects | Not examined in vivo | Not seen in KO cells | n/a | Yes | Yes in LCLs, HeLa, RPE1 |
| Ciliary defects | n/a | Hedgehog reduction, normal cilia length in KO cells | n/a | n/a | Longer cilia (siRNA) |
| Infertility | Male subfertility | Most unable to breed | Not significant | n/a | n/a |

### Limitations and discordance

The knockouts disagree: Lyu reports normal development with subfertility, whereas Liu reports small body, small brain and breeding failure. Both are CRISPR alleles on C57BL/6 backgrounds. Lyu's allele is an exon 4 deletion, Liu's allele design is not in the main text, and the endpoints differ. Lyu looked mainly at fertility and gross morphology; Liu measured brain histology. The size of the test groups also differs (n=3 for Lyu's fertility and sperm data; 6–7 brains per genotype for Liu's cortex thickness). The retrieved sources do not show whether background substrain or allele design explains the gap, and neither paper tests the other's endpoints.

Lyu's authors suggest three explanations for the mouse–human gap: redundancy from a related protein, species-specific reliance in brain or limb-bud progenitors, and dominant-negative truncated human proteins that a null allele misses [PMID:41370039]. Liu's authors suggest the paralog CKAP2 may compensate [PMID:42105234]. They also note CKAP2L is in nearly all dorsal-cortex cilia but only some ventral ones, which "may explain the moderate phenotype" [PMID:42105234]. At the cell level, the studies conflict on cytokinesis failure and cilium length [PMID:41370039] [PMID:42105234]. They also conflict on interphase localisation, where Kwon reports mainly nuclear CKAP2L [PMID:39073037] and Hussain reports none [PMID:25439729].

### Research applications and resources

The mouse lines serve for studying cortical neurogenesis and radial-glia Hedgehog signalling, and the cell lines for spindle and cilia biology. Patient LCLs show the spindle-pole loss caused by c.571dupA [PMID:25439729]. Databases: MGI [MGI:1917716], IMPC [IMPC:Ckap2l], Alliance [Alliance:Ckap2l] and NCBI Gene [GeneID:70466]. No human-variant knock-in mouse is reported in the available sources.


## Open Questions

- **True frequency and natural history.** No population-based prevalence, incidence, survival, mortality or quality-of-life data exist. The oldest reported patients were diagnosed in adulthood (up to 47 years), but no longitudinal adult follow-up has been published. Phenotype frequencies come from a systematic review whose denominator mixes CKAP2L-confirmed and clinically diagnosed or Filippi-like cases. A re-tabulation restricted to molecularly confirmed patients is needed.
- **Locus heterogeneity.** Hussain et al. found biallelic CKAP2L variants in only about half of the probands screened. Other Filippi-like cases have a 2q24.3-q31.1 deletion, mosaic CREBBP, a 14q11.2 gain or a HOXD13 variant. The other gene(s) behind CKAP2L-negative Filippi syndrome remain unidentified.
- **Genotype–phenotype correlation.** It is not established. The missense allele p.Arg689His has a non-trivial gnomAD exome frequency (about 1.1e-4) and needs functional validation. Most reported truncating alleles occur in gnomAD v4 only as rare heterozygous carriers (exome AC 2–55, no homozygotes). Not every allele has a gnomAD record in the retrieved data: c.157_485del and c.751del were not returned by the variant query, and c.1092_1093del and c.1534_1537del were not looked up. The splice-acceptor allele c.1759-2A>G is in gnomAD and in the systematic review's variant table. Its zygosity and phenotype in the 2022 proband could not be checked because that report's full text was unavailable. The HGNC identifier for CKAP2L was not captured in the retrieved evidence.
- **Mechanism of microcephaly and syndactyly.** The step from spindle defects to reduced neural-progenitor output in humans is inferred, not demonstrated. No patient-derived neural progenitors or organoids have been studied. The digit phenotype has no mechanistic explanation, and no knockout mouse shows syndactyly.
- **Discordant models and cell data.** The two knockout mouse lines differ in allele design and in the endpoints examined, and their phenotypes conflict. They disagree on brain size, growth and fertility. Cell studies disagree on interphase localisation (nuclear vs microtubule/cilium), cytokinesis failure and cilium length. A side-by-side comparison of the alleles, ideally with a patient-variant knock-in, is needed.
- **Newly proposed features.** Renal anomalies, talipes, normal intellect, and delayed versus precocious puberty are each reported in single patients. Their true association, and whether renal or endocrine surveillance should be recommended, is unresolved. The full texts of two letters (Capecchi 2018, Yang 2022) and several older case reports (e.g. Sabir 2019, Cabala 2013, Orrico 1997, Fryer 1996, Schorderet 2002) could not be retrieved, so their details are missing here.
- **Management evidence.** No guideline, treatment-outcome data, named antiepileptic regimens or Filippi-specific counselling, prenatal or preimplantation testing literature were found. ClinicalTrials.gov lists no studies for CKAP2L.
- **Uncovered template items.** No data were found on environmental or gene–environment factors, protective factors, modifier genes, epigenetics, molecular profiling of patient tissue (transcriptomics, metabolomics), single-cell or spatial data, or naturally occurring animal disease (OMIA). Seckel syndrome and microcephalic primordial dwarfism were not covered by a retrieved comparative source in the differential diagnosis.

## References

- Alliance:Ckap2l Alliance of Genome Resources gene record: mouse Ckap2l (MGI:1917716) expression note and allele query. evidence: citations/alliance-2026-ckap2l-mouse-gene-summary.md — https://www.alliancegenome.org/api/gene/MGI:1917716
- ClinVar:CKAP2L-gene-query ClinVar search for CKAP2L[gene]: all 298 records with germline classification (esummary). evidence: citations/clinvar-2026-ckap2l-gene-records.md — https://www.ncbi.nlm.nih.gov/clinvar/?term=CKAP2L%5Bgene%5D
- ClinicalTrials.gov:CKAP2L-query ClinicalTrials.gov API v2 query: query.term=CKAP2L (retrieved result). evidence: citations/clinicaltrials-gov-ckap2l-query.md — https://clinicaltrials.gov/api/v2/studies?query.term=CKAP2L&pageSize=50
- DOI:10.1002/ajmg.1320220416 Filippi et al. 1985. Unusual facial appearance, microcephaly, growth and mental retardation, and syndactyly. A new syndrome?. evidence: citations/filippi-1985-unusual-facial-appearance.md — https://api.crossref.org/works/10.1002/ajmg.1320220416
- DOI:10.1530/endoabs.110.EP757 Martins et al. 2025. Filippi syndrome - a rare syndrome as a cause of short stature and primary amenorrhea. evidence: citations/martins-2025-filippi-short-stature-amenorrhea.md — https://www.endocrine-abstracts.org/ea/0110/ea0110ep757
- GeneID:150468 / GeneID:70466 / GeneID:569937 / GeneID:680515 NCBI Gene records: CKAP2L (human) and Ckap2l/ckap2l orthologs (mouse, zebrafish, rat, other Mus). evidence: citations/ncbi-gene-2026-ckap2l-orthologs.md — https://www.ncbi.nlm.nih.gov/gene/150468
- HPA:ENSG00000169607 CKAP2L protein expression summary - The Human Protein Atlas. evidence: citations/hpa-ckap2l-protein-expression.md — https://www.proteinatlas.org/ENSG00000169607-CKAP2L
- HPOA:OMIM:272440 HPO disease-phenotype annotations for Filippi syndrome (OMIM:272440), via JAX Ontology API. evidence: citations/hpo-annotations-omim-272440.md — https://ontology.jax.org/api/network/annotation/OMIM:272440
- IMPC:Ckap2l IMPC gene page: Ckap2l (MGI:1917716) phenotyping status, alleles and significant phenotypes. evidence: citations/impc-2026-ckap2l-phenotype-record.md — https://www.mousephenotype.org/data/genes/MGI:1917716
- MEDGEN:163197 Filippi syndrome (Concept Id C0795940) - MedGen. evidence: citations/medgen-2026-163197-filippi-syndrome.md — https://www.ncbi.nlm.nih.gov/medgen/163197
- MESH:C538152 MeSH descriptor record C538152 (Filippi Syndrome). evidence: citations/mesh-2026-c538152-filippi-syndrome.md — https://id.nlm.nih.gov/mesh/C538152.json
- MGI:1917716 MGI Mouse Gene Detail: Ckap2l (MGI:1917716) and IMPC genotype-phenotype query. evidence: citations/mgi-2026-ckap2l-marker.md — https://www.informatics.jax.org/marker/MGI:1917716
- MONDO:0010092 MONDO:0010092 Filippi syndrome (OLS4 term record). evidence: citations/mondo-2026-0010092-filippi-syndrome.md — https://www.ebi.ac.uk/ols4/api/terms?iri=http://purl.obolibrary.org/obo/MONDO_0010092
- OMIM:272440 / OMIM:616174 Entry - #272440 - FILIPPI SYNDROME; FLPIS - OMIM. evidence: citations/omim-2026-272440-filippi-syndrome.md — https://omim.org/entry/272440
- ORPHA:3255 Prevalence of rare diseases: Bibliographic data (Orphanet Report Series, January 2019, Number 1); Filippi syndrome ORPHA:3255. evidence: citations/orphanet-2019-prevalence-rare-diseases.md — https://www.fshdsociety.org/wp-content/uploads/2019/08/Prevalence_of_rare_diseases_by_alphabetical_list.pdf (PDF); expert page https://www.orpha.net/consor/cgi-bin/OC_Exp.php?lng=en&Expert=3255
- PMID:10532170 Walpole et al. 1999. Expanding the phenotype of Filippi syndrome: a report of three cases. evidence: citations/walpole-1999-filippi-expanding-phenotype-three-cases.md — https://pubmed.ncbi.nlm.nih.gov/10532170/
- PMID:10533026 Williams et al. 1999. Filippi syndrome: report of three additional cases. evidence: citations/williams-1999-filippi-three-additional-cases.md — https://pubmed.ncbi.nlm.nih.gov/10533026/
- PMID:12416644 Franceschini et al. 2002. Filippi syndrome: a specific MCA/MR complex within the spectrum of so called 'craniodigital syndromes'. Report of an additional patient with a peculiar mpp and review of the literature. evidence: citations/franceschini-2002-filippi-mca-mr-complex.md — https://pubmed.ncbi.nlm.nih.gov/12416644/
- PMID:12457340 Paznekas et al. 2003. Connexin 43 (GJA1) mutations cause the pleiotropic phenotype of oculodentodigital dysplasia. evidence: citations/paznekas-2003-gja1-oculodentodigital.md — https://pubmed.ncbi.nlm.nih.gov/12457340/
- PMID:15365457 Sharif et al. 2004. Filippi syndrome: two cases with ectodermal features, expanding the phenotype. evidence: citations/sharif-2004-filippi-two-cases-ectodermal.md — https://pubmed.ncbi.nlm.nih.gov/15365457/
- PMID:18553552 Battaglia et al. 2008. Filippi syndrome: further clinical characterization. evidence: citations/battaglia-2008-filippi-further-clinical.md — https://pubmed.ncbi.nlm.nih.gov/18553552/
- PMID:21416592 Ravel et al. 2011. How many entities exist for the spectrum of disorders associated with brachydactyly, syndactyly, short stature, microcephaly, and intellectual disability?. evidence: citations/ravel-2011-how-many-entities-brachydactyly.md — https://pubmed.ncbi.nlm.nih.gov/21416592/
- PMID:21668957 Mahmood et al. 2011. Autosomal Recessive Primary Microcephaly (MCPH): clinical manifestations, genetic heterogeneity and mutation continuum. evidence: citations/mahmood-2011-autosomal-recessive-mcph.md — https://pubmed.ncbi.nlm.nih.gov/21668957/
- PMID:24222867 Sandhu et al. 2013. Multiple dental and skeletal abnormalities in an individual with filippi syndrome. evidence: citations/sandhu-2013-multiple-dental-skeletal-filippi.md — https://pmc.ncbi.nlm.nih.gov/articles/PMC3816041/
- PMID:24260314 Yumoto et al. 2013. Radmis, a novel mitotic spindle protein that functions in cell division of neural progenitors. evidence: citations/yumoto-2013-radmis-mitotic-spindle.md — https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24260314&rettype=abstract&retmode=text
- PMID:24924433 Lazier et al. 2014. A 2q24.3q31.1 microdeletion found in a patient with Filippi-like syndrome phenotype: a case report. evidence: citations/lazier-2014-2q24-microdeletion-filippi-like.md — https://pubmed.ncbi.nlm.nih.gov/24924433/
- PMID:25439729 Hussain et al. 2014. Mutations in CKAP2L, the human homolog of the mouse Radmis gene, cause Filippi syndrome. evidence: citations/hussain-2014-ckap2l.md — https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=25439729&rettype=abstract&retmode=text
- PMID:26813917 Goyal et al. 2015. Filippi Syndrome: Report of a Rare Case. evidence: citations/goyal-2015-filippi-syndrome-report-rare-case.md — https://pubmed.ncbi.nlm.nih.gov/26813917/
- PMID:26956253 De Vries et al. 2016. Mosaic CREBBP mutation causes overlapping clinical features of Rubinstein-Taybi and Filippi syndromes. evidence: citations/de-vries-2016-mosaic-crebbp-rubinstein-taybi-filippi.md — https://pubmed.ncbi.nlm.nih.gov/26956253/
- PMID:29473684 Capecchi et al. 2018. CKAP2L mutation confirms the diagnosis of Filippi syndrome. evidence: citations/capecchi-2018-ckap2l-confirms-diagnosis.md — https://pubmed.ncbi.nlm.nih.gov/29473684/
- PMID:29636449 Mirzamohammadi et al. 2018. Distinct molecular pathways mediate Mycn and Myc-regulated miR-17-92 microRNA action in Feingold syndrome mouse models. evidence: citations/mirzamohammadi-2018-mycn-mir-17-92-feingold.md — https://pubmed.ncbi.nlm.nih.gov/29636449/
- PMID:29995837 Kline et al. 2018. Diagnosis and management of Cornelia de Lange syndrome: first international consensus statement. evidence: citations/kline-2018-cornelia-de-lange-consensus.md — https://pubmed.ncbi.nlm.nih.gov/29995837/
- PMID:33442900 Tedesco et al. 2021. Clinical and molecular characterizations of 11 new patients with type 1 Feingold syndrome: Proposal for selecting diagnostic criteria and further genetic testing in patients with severe phenotype. evidence: citations/tedesco-2021-feingold-type-1-11-patients.md — https://pubmed.ncbi.nlm.nih.gov/33442900/
- PMID:33913579 Karakaya et al. 2021. Identification of a novel pathogenic variant in CKAP2L and literature review in a child with Filippi syndrome and congenital talipes equinovarus. evidence: citations/karakaya-2021-novel-pathogenic-ckap2l.md — https://pubmed.ncbi.nlm.nih.gov/33913579/
- PMID:34921061 Patrick et al. 2022. Novel variants identified in CKAP2L in two siblings with Filippi syndrome. evidence: citations/patrick-2022-novel-variants-ckap2l-siblings.md — https://pubmed.ncbi.nlm.nih.gov/34921061/
- PMID:35224850 Yang et al. 2022. Expansion of the neurodevelopmental phenotypic spectrum of CKAP2L-related Filippi syndrome to include an adolescent male with normal intellect. evidence: citations/yang-2022-expansion-neurodevelopmental-spectrum.md — https://pubmed.ncbi.nlm.nih.gov/35224850/
- PMID:38738944 Bas et al. 2024. Filippi syndrome: Three new families suggest that urinary system abnormalities may belong to clinical spectrum of the disease. evidence: citations/bas-2024-urinary-system-abnormalities.md — https://pubmed.ncbi.nlm.nih.gov/38738944/
- PMID:39073037 Kwon et al. 2024. Human CKAP2L shows a cell cycle-dependent expression pattern and exhibits microtubule-stabilizing properties. evidence: citations/kwon-2024-ckap2l-cell-cycle.md — https://pmc.ncbi.nlm.nih.gov/articles/PMC11492392/
- PMID:41370039 Lyu et al. 2025. Filippi syndrome-associated CKAP2L modulates microtubule dynamics essential for mitosis and ciliary length regulation. evidence: citations/lyu-2025-ckap2l-microtubule.md — https://pmc.ncbi.nlm.nih.gov/articles/PMC13417012/
- PMID:42105234 Liu et al. 2026. Proximity labeling proteomics maps radial glial ciliary proteins across the developing telencephalon. evidence: citations/liu-2026-proximity-labeling-radial-glia-cilia.md — https://pmc.ncbi.nlm.nih.gov/articles/PMC13268694/
- PMID:42342642 Jiang et al. 2026. [Research progress of genetic study on Filippi syndrome]. evidence: citations/jiang-2026-research-progress-genetic-filippi.md — https://pubmed.ncbi.nlm.nih.gov/42342642/
- PMID:42404495 Faheem et al. 2026. Clinical and Genetic Spectrum of Filippi Syndrome: A Systematic Review of Published Case Reports and Case Series. evidence: citations/faheem-2026-clinical-genetic-spectrum.md — https://pubmed.ncbi.nlm.nih.gov/42404495/
- PMID:7473664 Heron et al. 1995. Filippi syndrome: a new case with skeletal abnormalities. evidence: citations/heron-1995-filippi-new-case-skeletal.md — https://pubmed.ncbi.nlm.nih.gov/7473664/
- PMID:7717418 Toriello et al. 1995. Craniodigital syndromes: report of a child with Filippi syndrome and discussion of differential diagnosis. evidence: citations/toriello-1995-craniodigital-syndromes-differential.md — https://pubmed.ncbi.nlm.nih.gov/7717418/
- PMID:8395190 Meinecke et al. 1993. Short stature, microcephaly, characteristic face, syndactyly and mental retardation: the Filippi syndrome. Report on a second family. evidence: citations/meinecke-1993-short-stature-filippi-second-family.md — https://pubmed.ncbi.nlm.nih.gov/8395190/
- UniProtKB:Q8IYA6 CKAP2L - Cytoskeleton-associated protein 2-like - Homo sapiens (Human). evidence: citations/uniprot-q8iya6-ckap2l.md — https://ebi16.uniprot.org/uniprot/Q8IYA6
- gnomAD:CKAP2L gnomAD v4 gene constraint and loss-of-function variant summary for CKAP2L (ENSG00000169607). evidence: citations/gnomad-nd-ckap2l-constraint.md — https://gnomad.broadinstitute.org/api (GraphQL POST; gene CKAP2L, GRCh38)


## Artifacts

- [PLAN.md](Filippi_Syndrome-deep-research-claude_managed_artifacts/PLAN.md)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 37 |
| Resolved | 37 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 60 |
| Quoted claims found in source | 31 |
| Quoted claims **not** found in source | 29 |
| Quoted claims with nothing to check against | 4 |
| References weighed for topical relevance | 37 |
| On topic | 22 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:42404495` *(abstract only)*: "no clear or consistent relationship between specific variants and clinical severity"
  - closest text in source: "Clinical and Genetic Spectrum of Filippi Syndrome: A Systematic Review of Published Case Reports and Case Series"
- `PMID:42404495` *(abstract only)*: "The majority of patients exhibited complete cutaneous syndactyly of toes and fingers"
  - closest text in source: "BACKGROUND AND AIMS: Filippi syndrome is a very rare autosomal recessive craniodigital disorder primarily caused by mutations in the gene CKAP2L, characterized by syndactyly, microcephaly, growth retardation, distinctive craniofacial features, and intellectual disability"
- `PMID:25439729` *(abstract only)*: "The majority were PTC-causing frameshift mutations consistent with loss of function."
  - closest text in source: "Our findings show that loss-of-function mutations in CKAP2L are a major cause of Filippi syndrome"
- `PMID:42404495` *(abstract only)*: "there is no clear or consistent relationship between specific variants and clinical severity"
  - closest text in source: "This systematic review aimed to synthesize the published literature on the clinical presentation, genetic findings, and reported management of Filippi syndrome and Filippi-like overlapping phenotypes"
- `PMID:42404495` *(abstract only)*: "consistently present with microcephaly, syndactyly, and developmental delay"
  - closest text in source: "CONCLUSION: Filippi syndrome has a broad and heterogenous clinical presentation centered on microcephaly, syndactyly, craniofacial dysmorphism, growth impairment, and developmental delay"
- `PMID:42404495` *(abstract only)*: "Several studies have also reported normal genome test results"
  - closest text in source: "RESULTS: Twenty-two studies comprising 43 reported patients were included"
- `PMID:25439729` *(abstract only)*: "very strong CKAP2L staining on microtubules of the spindle pole throughout metaphase to telophase"
  - closest text in source: "In contrast to wild-type lymphoblastoid cell lines (LCLs), dividing LCLs established from the individuals homozygous for the c.571dupA mutation did not show CKAP2L at the spindle poles"
- `PMID:42105234` *(abstract only)*: "Unlike previous reports, we found that CKAP2L loss-of-function does not disrupt chromosome segregation"
  - closest text in source: "Further, we uncovered ciliary roles for neurodevelopmental disorder-associated proteins, including MARCKS, a key regulator of radial glial polarity, and CKAP2L, a protein linked to Filippi syndrome"
- `PMID:41370039` *(abstract only)*: "born at Mendelian ratios without gross morphological or behavioral abnormalities"
  - closest text in source: "Interestingly, Ckap2l knockout mice show no overt developmental abnormalities, with the exception of reduced male fertility, evidenced by decreased sperm count, impaired motility, and abnormally elongated flagella"
- `PMID:42105234` *(abstract only)*: "appear runty, exhibit reduced body size, and most are unable to breed"
  - Text part not found as substring: 'appear runty, exhibit reduced body size, and most are unable to breed' (note: only abstract available for PMID:42105234, full text may contain this excerpt)
- `PMID:42105234` *(abstract only)*: "fails to fully recapitulate other symptoms, such as syndactyly"
  - Text part not found as substring: 'fails to fully recapitulate other symptoms, such as syndactyly' (note: only abstract available for PMID:42105234, full text may contain this excerpt)
- `PMID:42404495` *(abstract only)*: "usually present with microcephaly"
  - Text part not found as substring: 'usually present with microcephaly' (note: only abstract available for PMID:42404495, full text may contain this excerpt)
- `PMID:25439729` *(abstract only)*: "The presence of CKAP2L in actively dividing neural progenitor cells of prenatal, perinatal, postnatal, and adult brain"
  - closest text in source: "In contrast to wild-type lymphoblastoid cell lines (LCLs), dividing LCLs established from the individuals homozygous for the c.571dupA mutation did not show CKAP2L at the spindle poles"
- `PMID:42404495` *(abstract only)*: "consistently present with microcephaly, syndactyly, and developmental delay"
  - closest text in source: "CONCLUSION: Filippi syndrome has a broad and heterogenous clinical presentation centered on microcephaly, syndactyly, craniofacial dysmorphism, growth impairment, and developmental delay"
- `PMID:42404495` *(abstract only)*: "no clear or consistent relationship between specific variants and clinical severity"
  - closest text in source: "Clinical and Genetic Spectrum of Filippi Syndrome: A Systematic Review of Published Case Reports and Case Series"
- `PMID:42404495` *(abstract only)*: "there are no established diagnostic criteria or evidence‐based clinical management guidelines"
  - closest text in source: "This systematic review aimed to synthesize the published literature on the clinical presentation, genetic findings, and reported management of Filippi syndrome and Filippi-like overlapping phenotypes"
- `PMID:42404495` *(abstract only)*: "the clinical presentation met the classical triad of microcephaly, digital syndactyly, and typical facies along with at least one other major feature"
  - closest text in source: "CONCLUSION: Filippi syndrome has a broad and heterogenous clinical presentation centered on microcephaly, syndactyly, craniofacial dysmorphism, growth impairment, and developmental delay"
- `PMID:42404495` *(abstract only)*: "consistently present with microcephaly, syndactyly, and developmental delay"
  - closest text in source: "CONCLUSION: Filippi syndrome has a broad and heterogenous clinical presentation centered on microcephaly, syndactyly, craniofacial dysmorphism, growth impairment, and developmental delay"
- `PMID:42404495` *(abstract only)*: "bilateral spike/wave complexes, poor electrical structure, and delayed background activity"
  - closest text in source: "BACKGROUND AND AIMS: Filippi syndrome is a very rare autosomal recessive craniodigital disorder primarily caused by mutations in the gene CKAP2L, characterized by syndactyly, microcephaly, growth retardation, distinctive craniofacial features, and intellectual disability"
- `PMID:42404495` *(abstract only)*: "Several studies have also reported normal genome test results"
  - closest text in source: "RESULTS: Twenty-two studies comprising 43 reported patients were included"
- `PMID:42404495` *(abstract only)*: "as early at birth to late at an age of 47 years"
  - Text part not found as substring: 'as early at birth to late at an age of 47 years' (note: only abstract available for PMID:42404495, full text may contain this excerpt)
- `PMID:42404495` *(abstract only)*: "progressing to adulthood"
  - Text part not found as substring: 'progressing to adulthood' (note: only abstract available for PMID:42404495, full text may contain this excerpt)
- `PMID:42404495` *(abstract only)*: "there is no clear or consistent relationship between specific variants and clinical severity"
  - closest text in source: "This systematic review aimed to synthesize the published literature on the clinical presentation, genetic findings, and reported management of Filippi syndrome and Filippi-like overlapping phenotypes"
- `PMID:42404495` *(abstract only)*: "supportive therapies such as occupational, physical, and speech therapy to improve motor skills and communication"
  - closest text in source: "Reported management was mainly supportive and symptom-directed, including surgical correction of syndactyly and rehabilitative therapies"
- `PMID:41370039` *(abstract only)*: "born at Mendelian ratios without gross morphological or behavioral abnormalities"
  - closest text in source: "Interestingly, Ckap2l knockout mice show no overt developmental abnormalities, with the exception of reduced male fertility, evidenced by decreased sperm count, impaired motility, and abnormally elongated flagella"
- `PMID:42105234` *(abstract only)*: "confirmed the complete removal of CKAP2L from the homozygous brain"
  - closest text in source: "Functional studies show that MARCKS contributes to ciliogenesis and CKAP2L regulates neurogenesis by modulating Hedgehog signaling"
- `PMID:42105234` *(abstract only)*: "appear runty, exhibit reduced body size, and most are unable to breed"
  - Text part not found as substring: 'appear runty, exhibit reduced body size, and most are unable to breed' (note: only abstract available for PMID:42105234, full text may contain this excerpt)
- `PMID:42105234` *(abstract only)*: "fails to fully recapitulate other symptoms, such as syndactyly"
  - Text part not found as substring: 'fails to fully recapitulate other symptoms, such as syndactyly' (note: only abstract available for PMID:42105234, full text may contain this excerpt)
- `PMID:42105234` *(abstract only)*: "may explain the moderate phenotype"
  - Text part not found as substring: 'may explain the moderate phenotype' (note: only abstract available for PMID:42105234, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1530/endoabs.110.EP757`: "although there are other cases described with precocious puberty"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1530/endoabs.110.EP757`: "Brain magnetic resonance was unremarkable."
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1530/endoabs.110.EP757`: "ethinylestradiol was initiated"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1530/endoabs.110.EP757`: "no parental consanguinity"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 85 |
| Resolved | 75 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 10 |
| Terms whose name was checked | 36 |
| Terms named correctly | 11 |
| Terms named as a **different** term | 4 |
| Terms whose name is worth a second look | 21 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0010092` (16 mentions) - the report calls it "type 1 syndactyly-microcephaly-intellectual disability syndrome", "microcephaly, cutaneous syndactyly of the fingers and toes, intellectual deficit, growth retardation", "MONDO"; MONDO calls it **Filippi syndrome**
- `MESH:C538152` (3 mentions) - the report calls it "Short stature, microcephaly, characteristic face, syndactyly and mental retardation"; MESH calls it **bevonium**
- `MEDGEN:163197` (5 mentions) - the report calls it "Disease or Syndrome", "Syndactyly type I with microcephaly and mental retardation"; MEDGEN calls it **Acute abdomen**
- `HP:0000365` (1 mention) - the report calls it "Hearing loss (conductive; sensorineural and conductive)"; HP calls it **Hearing impairment**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000252` (1 mention) - the report calls it "Microcephaly (clinical sign)"; HP calls it **Microcephaly**
- `HP:0004322` (1 mention) - the report calls it "Stunting / short stature (sign)"; HP calls it **Short stature**
- `HP:0008897` (1 mention) - the report calls it "Postnatal growth retardation (sign)"; HP calls it **Postnatal growth retardation**
- `HP:0001511` (1 mention) - the report calls it "Intrauterine growth retardation (sign)"; HP calls it **Intrauterine growth retardation**, and lists "Intrauterine growth retardation, IUGR" among its other names
- `HP:0004325` (1 mention) - the report calls it "Decreased body weight (sign)"; HP calls it **Decreased body weight**
- `HP:0012725` (1 mention) - the report calls it "Cutaneous syndactyly, fingers (physical manifestation)"; HP calls it **Cutaneous syndactyly**, and lists "Cutaneous syndactyly of digits" among its other names
- `HP:0100490` (1 mention) - the report calls it "camptodactyly"; HP calls it **Camptodactyly of finger**, and lists "Camptodactyly of hands" among its other names
- `HP:0000431` (1 mention) - the report calls it "Broad prominent nasal bridge (sign)"; HP calls it **Wide nasal bridge**, and lists "Broadened nasal bridge" among its other names
- `HP:0000430` (1 mention) - the report calls it "Underdeveloped nasal alae (sign)"; HP calls it **Underdeveloped nasal alae**
- `HP:0000337` (1 mention) - the report calls it "Broad forehead; prominent forehead"; HP calls it **Broad forehead**
- `HP:0012745` (1 mention) - the report calls it "Small palpebral fissures"; HP calls it **Short palpebral fissure**, and lists "Short palpebral fissures" among its other names
- `HP:0000691` (1 mention) - the report calls it "Small primary teeth (microdontia)"; HP calls it **Microdontia**
- `HP:0001263` (1 mention) - the report calls it "Global developmental delay (behavioural/neurological)"; HP calls it **Global developmental delay**
- `HP:0000750` (1 mention) - the report calls it "Impaired speech"; HP calls it **Delayed speech and language development**, and lists "Impaired speech development" among its other names
- `HP:0000729` (1 mention) - the report calls it "Autism / autistic behaviour"; HP calls it **Autistic behavior**, and lists "Autistic behaviour" among its other names
- `HP:0000028` (1 mention) - the report calls it "Cryptorchidism (sign)"; HP calls it **Cryptorchidism**
- `GO:0090307` (1 mention) - the report calls it "GO biological process:** mitotic spindle assembly"; GO calls it **mitotic spindle assembly**
- `CL:0000047` (2 mentions) - the report calls it "CL:** neural stem cell"; CL calls it **neural stem cell**
- `UBERON:0001049` (2 mentions) - the report calls it "UBERON:** neural tube"; UBERON calls it **neural tube**
- `GO:0036064` (1 mention) - the report calls it "Basal body"; GO calls it **ciliary basal body**, and lists "basal body" among its other names
- `GO:0000793` (1 mention) - the report calls it "Mitotic chromosome (condensed chromosome)"; GO calls it **condensed chromosome**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0010092` - called "type 1 syndactyly-microcephaly-intellectual disability syndrome", "microcephaly, cutaneous syndactyly of the fingers and toes, intellectual deficit, growth retardation", "MONDO"
- `OMIM:272440` - called "is caused by homozygous or compound heterozygous mutation in the CKAP2L gene (616174) on chromosome 2q14", "homozygous or compound heterozygous mutation in the CKAP2L gene (616174) on chromosome 2q14", "homozygous or compound heterozygous mutation in the CKAP2L gene", "Autosomal recessive"
- `MEDGEN:163197` - called "Disease or Syndrome", "Syndactyly type I with microcephaly and mental retardation"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `NORD`, `GeneID`, `MGI`, `NCBI_Gene`.
