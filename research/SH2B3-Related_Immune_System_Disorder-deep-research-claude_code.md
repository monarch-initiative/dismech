---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5
cached: false
start_time: '2026-12-22T21:19:04.842274'
end_time: '2026-12-22T21:37:21.775705'
duration_seconds: 1096.93
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: SH2B3-Related Immune System Disorder
  mondo_id: MONDO:1060195
  category: Mendelian
  causal_genes: SH2B3
  omim_id: not recorded
  synonyms: SH2B3-related myeloproliferation and autoimmunity
provider_config:
  timeout: 1800
  max_retries: 3
  parameters:
    allowed_domains: []
    claude_executable: claude
    skip_permissions: false
    allowed_tools:
    - WebSearch
    - WebFetch
    add_dirs: []
    timeout: 1800
    min_report_chars: 200
    extra_args: []
run_metadata:
  models_used:
  - claude-fable-5-2
  - claude-haiku-5-5
  web_search_requests: 6
  num_turns: 24
  total_cost_usd: 14.044943450000007
  session_id: d86b9183-2262-43ed-9efb-731d8cc7cfb8
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - mcp__claude_ai_PubMed__search_articles
  tool_calls: 407
  retrieval_calls: 404
  assistant_text_blocks: 3
citation_count: 2
reference_validation:
  total_references: 27
  verified: 27
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 19
  quotes_valid: 19
  relevance_assessed: 27
  on_topic: 13
  off_topic: 1
  off_topic_references:
  - PMID:15337790
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 232
  verified: 216
  not_found: 0
  obsolete: 0
  unverifiable: 11
  confabulation_rate: 0.0
  labels_checked: 151
  labels_matching: 46
  labels_mismatched: 105
  mislabelled_terms:
  - term_id: HP:0001974
    reported_labels:
    - hp
    - Increased total leukocyte count
    ontology_label: Increased total leukocyte count
  - term_id: HP:0012311
    reported_labels:
    - hp
    - Increased total monocyte count
    ontology_label: Increased total monocyte count
  - term_id: HP:0002232
    reported_labels:
    - hp
    - Patchy alopecia
    ontology_label: Patchy alopecia
  - term_id: HP:0011897
    reported_labels:
    - hp
    - Increased total neutrophil count
    ontology_label: Increased total neutrophil count
  - term_id: HP:0100646
    reported_labels:
    - hp
    ontology_label: Thyroiditis
  - term_id: HP:0001518
    reported_labels:
    - hp
    ontology_label: Small for gestational age
  - term_id: HP:0001511
    reported_labels:
    - hp
    ontology_label: Fetal growth restriction
  - term_id: HP:0000252
    reported_labels:
    - hp
    - Microcephaly
    ontology_label: Microcephaly
  - term_id: HP:0030880
    reported_labels:
    - hp
    - Raynaud phenomenon
    ontology_label: Raynaud phenomenon
  - term_id: HP:0002140
    reported_labels:
    - hp
    ontology_label: Ischemic stroke
  - term_id: HP:0004420
    reported_labels:
    - hp
    ontology_label: Arterial thrombosis
  - term_id: HP:0012143
    reported_labels:
    - hp
    ontology_label: Abnormal megakaryocyte morphology
  - term_id: HP:0001978
    reported_labels:
    - hp
    ontology_label: Extramedullary hematopoiesis
  - term_id: HP:0200123
    reported_labels:
    - hp
    ontology_label: Chronic hepatitis
  - term_id: HP:0012115
    reported_labels:
    - hp
    ontology_label: Hepatitis
  - term_id: HP:0001270
    reported_labels:
    - hp
    ontology_label: Motor delay
  - term_id: HP:0031936
    reported_labels:
    - hp
    ontology_label: Delayed ability to walk
  - term_id: HP:0000717
    reported_labels:
    - hp
    ontology_label: Autism
  - term_id: HP:0000729
    reported_labels:
    - hp
    ontology_label: Autistic behavior
  - term_id: HP:0012344
    reported_labels:
    - hp
    - Morphea
    ontology_label: Morphea
  - term_id: HP:0100324
    reported_labels:
    - hp
    ontology_label: Scleroderma
  - term_id: HP:0000819
    reported_labels:
    - hp
    ontology_label: Diabetes mellitus
  - term_id: HP:0000316
    reported_labels:
    - hp
    ontology_label: Hypertelorism
  - term_id: HP:0011220
    reported_labels:
    - hp
    ontology_label: Prominent forehead
  - term_id: HP:0032372
    reported_labels:
    - hp
    - Increased peripheral blast count
    ontology_label: Increased peripheral blast count
  - term_id: HP:0002725
    reported_labels:
    - hp
    ontology_label: Systemic lupus erythematosus
  - term_id: HP:0001045
    reported_labels:
    - hp
    ontology_label: Vitiligo
  - term_id: HP:0001622
    reported_labels:
    - hp
    ontology_label: Premature birth
  - term_id: HP:0011873
    reported_labels:
    - hp
    ontology_label: Abnormal platelet count
  - term_id: HP:0011463
    reported_labels:
    - hp
    ontology_label: Childhood onset
  - term_id: HP:0003593
    reported_labels:
    - hp
    ontology_label: Infantile onset
  - term_id: HP:0003577
    reported_labels:
    - hp
    ontology_label: Congenital onset
  - term_id: HP:0003828
    reported_labels:
    - hp
    ontology_label: Variable expressivity
  - term_id: HP:0001971
    reported_labels:
    - hp
    ontology_label: Hypersplenism
  - term_id: HP:0006579
    reported_labels:
    - hp
    - Prolonged neonatal jaundice
    ontology_label: Prolonged neonatal jaundice
  - term_id: HP:0001409
    reported_labels:
    - hp
    ontology_label: Portal hypertension
  - term_id: MONDO:0011908
    reported_labels:
    - mondo
    - juvenile myelomonocytic leukemia
    ontology_label: juvenile myelomonocytic leukemia
  - term_id: MONDO:0018317
    reported_labels:
    - mondo
    - terms endpoint
    ontology_label: growth retardation-mild developmental delay-chronic hepatitis
      syndrome
  - term_id: MONDO:0005029
    reported_labels:
    - mondo
    - essential thrombocythemia
    ontology_label: essential thrombocythemia
  - term_id: MONDO:0016264
    reported_labels:
    - mondo
    ontology_label: autoimmune hepatitis
  - term_id: MONDO:0007699
    reported_labels:
    - mondo
    ontology_label: Hashimoto thyroiditis
  - term_id: MONDO:0005147
    reported_labels:
    - mondo
    ontology_label: type 1 diabetes mellitus
  - term_id: MONDO:0004967
    reported_labels:
    - mondo
    ontology_label: acute lymphoblastic leukemia
  - term_id: MONDO:0009692
    reported_labels:
    - mondo
    ontology_label: primary myelofibrosis
  - term_id: MONDO:0018997
    reported_labels:
    - mondo
    - Noonan syndrome
    ontology_label: Noonan syndrome
  - term_id: MONDO:0013308
    reported_labels:
    - mondo
    - CBL-related disorder
    ontology_label: CBL-related disorder
  - term_id: MONDO:0007915
    reported_labels:
    - mondo
    ontology_label: systemic lupus erythematosus
  - term_id: GO:0001960
    reported_labels:
    - go
    ontology_label: negative regulation of cytokine-mediated signaling pathway
  - term_id: GO:0010642
    reported_labels:
    - go
    ontology_label: negative regulation of platelet-derived growth factor receptor
      signaling pathway
  - term_id: GO:0045653
    reported_labels:
    - go
    ontology_label: negative regulation of megakaryocyte differentiation
  - term_id: GO:1902033
    reported_labels:
    - go
    ontology_label: regulation of hematopoietic stem cell proliferation
  - term_id: GO:0002352
    reported_labels:
    - go
    - B cell negative selection
    ontology_label: B cell negative selection
  - term_id: GO:0060333
    reported_labels:
    - go
    ontology_label: type II interferon-mediated signaling pathway
  - term_id: GO:0001784
    reported_labels:
    - go
    - phosphotyrosine residue binding
    ontology_label: phosphotyrosine residue binding
  - term_id: GO:0060397
    reported_labels:
    - go
    ontology_label: growth hormone receptor signaling pathway via JAK-STAT
  - term_id: GO:0038157
    reported_labels:
    - go
    ontology_label: granulocyte-macrophage colony-stimulating factor signaling pathway
  - term_id: GO:0042532
    reported_labels:
    - go
    - negative regulation of tyrosine phosphorylation of STAT protein
    ontology_label: negative regulation of tyrosine phosphorylation of STAT protein
  - term_id: GO:0030224
    reported_labels:
    - go
    ontology_label: monocyte differentiation
  - term_id: GO:0030220
    reported_labels:
    - go
    ontology_label: platelet formation
  - term_id: GO:0030218
    reported_labels:
    - go
    ontology_label: erythrocyte differentiation
  - term_id: GO:0030097
    reported_labels:
    - go
    ontology_label: hemopoiesis
  - term_id: GO:0070373
    reported_labels:
    - go
    ontology_label: negative regulation of ERK1 and ERK2 cascade
  - term_id: GO:0005173
    reported_labels:
    - go
    ontology_label: stem cell factor receptor binding
  - term_id: CL:0000050
    reported_labels:
    - cl
    ontology_label: megakaryocyte-erythroid progenitor cell
  - term_id: CL:0000826
    reported_labels:
    - cl
    ontology_label: pro-B cell
  - term_id: CL:0000837
    reported_labels:
    - cl
    ontology_label: hematopoietic multipotent progenitor cell
  - term_id: CL:0000763
    reported_labels:
    - cl
    ontology_label: myeloid cell
  - term_id: CL:0000765
    reported_labels:
    - cl
    ontology_label: erythroblast
  - term_id: CL:0000182
    reported_labels:
    - cl
    ontology_label: hepatocyte
  - term_id: CL:0000625
    reported_labels:
    - cl
    - CD8-positive, alpha-beta T cell
    ontology_label: CD8-positive, alpha-beta T cell
  - term_id: CL:0017005
    reported_labels:
    - cl
    ontology_label: lymphoblast
  - term_id: CL:0000771
    reported_labels:
    - cl
    ontology_label: eosinophil
  - term_id: CL:0000835
    reported_labels:
    - cl
    ontology_label: myeloblast
  - term_id: UBERON:0000029
    reported_labels:
    - uberon
    ontology_label: lymph node
  - term_id: UBERON:0002097
    reported_labels:
    - uberon
    - skin of body
    ontology_label: skin of body
  - term_id: UBERON:0001017
    reported_labels:
    - uberon
    - central nervous system
    ontology_label: central nervous system
  - term_id: UBERON:0000948
    reported_labels:
    - uberon
    ontology_label: heart
  - term_id: UBERON:0002370
    reported_labels:
    - uberon
    ontology_label: thymus
  - term_id: UBERON:0002108
    reported_labels:
    - uberon
    ontology_label: small intestine
  - term_id: UBERON:0001532
    reported_labels:
    - uberon
    - internal carotid artery; one thrombosis case
    ontology_label: internal carotid artery
  - term_id: UBERON:0008835
    reported_labels:
    - uberon
    ontology_label: hepatic diverticulum
  - term_id: CHEBI:2038
    reported_labels:
    - chebi
    ontology_label: 5-azacytidine
  - term_id: CHEBI:756389
    reported_labels:
    - chebi
    ontology_label: tacrolimus
  - term_id: CHEBI:133021
    reported_labels:
    - chebi
    ontology_label: venetoclax
  - term_id: CHEBI:18332
    reported_labels:
    - chebi
    ontology_label: L-thyroxine
  - term_id: CHEBI:53181
    reported_labels:
    - chebi
    ontology_label: pristane
  - term_id: CHEBI:28901
    reported_labels:
    - chebi
    ontology_label: busulfan
  - term_id: CHEBI:757263
    reported_labels:
    - chebi
    ontology_label: ropeginterferon alfa-2b
  - term_id: NCIT:C1311
    reported_labels:
    - ncit
    ontology_label: Tacrolimus
  - term_id: NCIT:C103147
    reported_labels:
    - ncit
    ontology_label: Venetoclax
  - term_id: NCIT:C15722
    reported_labels:
    - ncit
    - Patient Observation
    ontology_label: Patient Observation
  - term_id: NCIT:C25598
    reported_labels:
    - ncit
    ontology_label: Observation Activity
  - term_id: NCIT:C116555
    reported_labels:
    - ncit
    ontology_label: Clinical Observation
  - term_id: NCIT:C15632
    reported_labels:
    - ncit
    ontology_label: Chemotherapy
  - term_id: NCIT:C155678
    reported_labels:
    - ncit
    ontology_label: Cytoreduction Treatment
  - term_id: NCIT:C101295
    reported_labels:
    - ncit
    ontology_label: Whole Exome Sequencing
  - term_id: NCIT:C101294
    reported_labels:
    - ncit
    ontology_label: Whole Genome Sequencing
  - term_id: NCIT:C101293
    reported_labels:
    - ncit
    ontology_label: Next Generation Sequencing
  - term_id: NCIT:C15193
    reported_labels:
    - ncit
    ontology_label: Bone Marrow Biopsy
  - term_id: NCIT:C287
    reported_labels:
    - ncit
    ontology_label: Aspirin
  - term_id: NCIT:C225
    reported_labels:
    - ncit
    ontology_label: Recombinant Interferon Alfa
  - term_id: NCIT:C15599
    reported_labels:
    - ncit
    ontology_label: Hormone Replacement Therapy
  - term_id: NCIT:C172200
    reported_labels:
    - ncit
    ontology_label: JAK Inhibitor
  - term_id: NCIT:C88311
    reported_labels:
    - ncit
    ontology_label: Momelotinib
  - term_id: NCIT:C2271
    reported_labels:
    - ncit
    ontology_label: Insulin
  not_configured: 5
  not_configured_terms:
  - Orphanet:391366
  - GARD:0021621
  - MEDGEN:1654119
  - UMLS:C4751595
  - MGI:893598
  service_unreachable: 10
  obsolescence_unchecked: 5
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** SH2B3-Related Immune System Disorder
- **MONDO ID:** MONDO:1060195 (if available)
- **Causal gene(s):** SH2B3
- **OMIM:** not recorded
- **Synonyms:** SH2B3-related myeloproliferation and autoimmunity
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **SH2B3-Related Immune System Disorder** covering all of the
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


## Ontology terms

Where a concept you discuss belongs to one of these ontologies, give its term as a CURIE followed by the term's label in brackets, in the form `PREFIX:ID (term label)`: MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, HGNC. Put only the term's own label in the brackets, and any comment outside them. Use no other ontologies for this. Give only identifiers you have looked up, not ones recalled from memory, and leave a concept without a term rather than guess one.

## Output

Still gathering: one lookup agent ran out of turns, so I'm recovering its ontology results and the remaining database facts (ClinVar, ClinGen detail, mouse gene IDs) before writing.

No more fetches. Below is everything already retrieved, copied from the API responses as recorded. Where my notes do not preserve the label text, I say so rather than filling it in.

**Key:** "label" = label match; "exact syn" = exact synonym match; "no exact" = no label or exact synonym matched, so the top candidates are listed.

### HP (ontology=hp)

| query | ontology | obo_id | label | match type |
|---|---|---|---|---|
| Leukocytosis | hp | HP:0001974 | Increased total leukocyte count | exact syn |
| Monocytosis | hp | HP:0012311 | Increased total monocyte count | exact syn |
| Alopecia areata | hp | HP:0002232 | Patchy alopecia | exact syn (other candidates: HP:6001481, HP:0030804; labels not kept) |
| Neutrophilia | hp | HP:0011897 | Increased total neutrophil count | exact syn |
| Autoimmune hypothyroidism | hp | HP:0011437 / HP:0000872 | Maternal autoimmune disease / Hashimoto thyroiditis | no exact (top 2 of 3 kept) |
| Thyroiditis | hp | HP:0100646 | Thyroiditis | label |
| Small for gestational age | hp | HP:0001518 | (label text not kept) | label |
| Intrauterine growth retardation | hp | HP:0001511 | Fetal growth restriction | exact syn |
| Microcephaly | hp | HP:0000252 | (label text not kept) | label |
| Raynaud phenomenon | hp | HP:0030880 | (label text not kept) | label |
| Ischemic stroke | hp | HP:0002140 | (label text not kept) | label |
| Arterial thrombosis | hp | HP:0004420 | (label text not kept) | label |
| Abnormal megakaryocyte morphology | hp | HP:0012143 | (label text not kept) | label |
| Leukoerythroblastosis | hp | none | 0 results | NOT FOUND |
| Leukoerythroblastic | hp | none | 0 results | NOT FOUND |
| Extramedullary hematopoiesis | hp | HP:0001978 | (label text not kept) | label |
| Chronic hepatitis | hp | HP:0200123 | (label text not kept) | label |
| Hepatitis | hp | HP:0012115 | (label text not kept) | label |
| Motor delay | hp | HP:0001270 | (label text not kept) | label |
| Delayed ability to walk | hp | HP:0031936 | (label text not kept) | label |
| Autism | hp | HP:0000717 | (label text not kept) | label |
| Autistic behavior | hp | HP:0000729 | (label text not kept) | label |
| Multiple sclerosis | hp | HP:0002193 / HP:0000317 / HP:0011477 | Pseudobulbar affect / Facial myokymia / Upbeat nystagmus | no exact (top 3) |
| Localized scleroderma | hp | none | 0 results | NOT FOUND |
| Morphea | hp | HP:0012344 | (label text not kept) | label |
| Scleroderma | hp | HP:0100324 | (label text not kept) | label |
| Diabetes mellitus | hp | HP:0000819 | (label text not kept) | label |
| Low-set, posteriorly rotated ears | hp | none | 0 results | NOT FOUND |
| Hypertelorism | hp | HP:0000316 | (label text not kept) | label |
| Prominent forehead | hp | HP:0011220 | (label text not kept) | label |
| Increased circulating blast count | hp | HP:0032372 | Increased peripheral blast count | no exact (top 1 kept) |
| Blasts in peripheral blood | hp | HP:0032372 / HP:0002488 | Increased peripheral blast count / Acute leukemia | no exact (top 2) |
| Systemic lupus erythematosus | hp | HP:0002725 | (label text not kept) | label |
| Vitiligo | hp | HP:0001045 | (label text not kept) | label |
| Premature birth | hp | HP:0001622 | (label text not kept) | label |
| Abnormal platelet count | hp | HP:0011873 | (label text not kept) | label |
| Childhood onset | hp | HP:0011463 | (label text not kept) | label |
| Infantile onset | hp | HP:0003593 | (label text not kept) | label |
| Congenital onset | hp | HP:0003577 | (label text not kept) | label |
| Variable expressivity | hp | HP:0003828 | (label text not kept) | label |
| Hypersplenism | hp | HP:0001971 | (label text not kept) | label |
| Neonatal jaundice | hp | HP:0006579 | Prolonged neonatal jaundice | exact syn |
| Prolonged neonatal jaundice | hp | HP:0006579 | Prolonged neonatal jaundice | label |
| Portal hypertension | hp | HP:0001409 | (label text not kept) | label |

### MONDO (ontology=mondo)

| query | ontology | obo_id | label | match type |
|---|---|---|---|---|
| juvenile myelomonocytic leukemia | mondo | MONDO:0011908 | (label text not kept) | label |
| growth retardation-mild developmental delay-chronic hepatitis syndrome | mondo | MONDO:0018317 | growth retardation-mild developmental delay-chronic hepatitis syndrome | label |
| essential thrombocythemia | mondo | MONDO:0005029 | (label text not kept) | label |
| autoimmune hepatitis | mondo | MONDO:0016264 | (label text not kept) | label |
| Hashimoto thyroiditis | mondo | MONDO:0007699 | (label text not kept) | label |
| type 1 diabetes mellitus | mondo | MONDO:0005147 | (label text not kept) | label |
| acute lymphoblastic leukemia | mondo | MONDO:0004967 | (label text not kept) | label |
| primary myelofibrosis | mondo | MONDO:0009692 | (label text not kept) | label |
| Noonan syndrome | mondo | MONDO:0018997 | (label text not kept) | label |
| CBL-related disorder | mondo | MONDO:0013308 | (label text not kept) | label |
| Noonan syndrome-like disorder with juvenile myelomonocytic leukemia | mondo | MONDO:0013308 | (label text not kept) | exact syn |
| systemic lupus erythematosus | mondo | MONDO:0007915 | (label text not kept) | label |
| alopecia areata | mondo | MONDO:0005340 | (label text not kept) | label |
| myeloproliferative neoplasm | mondo | MONDO:0020076 | (label text not kept) | label |
| familial erythrocytosis | mondo | MONDO:0007572 | primary familial polycythemia due to EPO receptor mutation | exact syn |
| primary familial polycythemia | mondo | MONDO:0007572 / MONDO:0001115 | primary familial polycythemia due to EPO receptor mutation / familial polycythemia | no exact (top 2) |

### GO (ontology=go)

Note: the GO search also returned imported CL terms (CL:0000546, CL:0000038, CL:0001066 under ontology_name "go"). Those are non-native IDs and are not listed as GO matches.

| query | ontology | obo_id | label | match type |
|---|---|---|---|---|
| interleukin-7-mediated signaling pathway | go | none | 0 results | NOT FOUND |
| negative regulation of cytokine-mediated signaling pathway | go | GO:0001960 | (label text not kept) | label |
| negative regulation of platelet-derived growth factor receptor signaling pathway | go | GO:0010642 | (label text not kept) | label |
| thrombopoietin receptor binding | go | none (only candidate GO:0038163 "thrombopoietin-mediated signaling pathway") | no match in response | no exact |
| negative regulation of megakaryocyte differentiation | go | GO:0045653 | (label text not kept) | label |
| regulation of hematopoietic stem cell proliferation | go | GO:1902033 | (label text not kept) | label |
| B cell negative selection | go | GO:0002352 | (label text not kept) | label |
| type II interferon-mediated signaling pathway | go | GO:0060333 | (label text not kept) | label |
| phosphotyrosine residue binding | go | GO:0001784 | (label text not kept) | label |
| growth hormone receptor signaling pathway via JAK-STAT | go | GO:0060397 | (label text not kept) | label |
| granulocyte-macrophage colony-stimulating factor signaling pathway | go | GO:0038157 | (label text not kept) | label |
| negative regulation of tyrosine phosphorylation of STAT protein | go | GO:0042532 | (label text not kept) | label |
| monocyte differentiation | go | GO:0030224 | (label text not kept) | label |
| platelet formation | go | GO:0030220 | (label text not kept) | label |
| erythrocyte differentiation | go | GO:0030218 | (label text not kept) | label |
| hemopoiesis | go | GO:0030097 | hemopoiesis | label |
| negative regulation of ERK1 and ERK2 cascade | go | GO:0070373 | (label text not kept) | label |
| stem cell factor receptor binding | go | GO:0005173 | (label text not kept) | label |

### CL (ontology=cl)

Note: some CL-prefixed docs came back with ontology_name "go" or "uberon" (imported terms). These are not native CL matches. I did not keep a per-row record of which ones.

| query | ontology | obo_id | label | match type |
|---|---|---|---|---|
| thrombocyte | cl | CL:0000762 / CL:0000233 / CL:0000050 | nucleated thrombocyte / platelet / (label not kept) | no exact (top 3) |
| nucleate thrombocyte | cl | CL:0000762 / CL:0000828 / CL:0000233 | nucleated thrombocyte / thromboblast / platelet | no exact (top 3) |
| pro-B cell | cl | CL:0000826 | (label text not kept) | label |
| hematopoietic multipotent progenitor cell | cl | CL:0000837 | (label text not kept) | label |
| myeloid cell | cl | CL:0000763 | (label text not kept) | label |
| erythroblast | cl | CL:0000765 | (label text not kept) | label |
| hepatocyte | cl | CL:0000182 | (label text not kept) | label |
| CD8-positive, alpha-beta T cell | cl | CL:0000625 | (label text not kept) | label |
| lymphoblast | cl | CL:0017005 | (label text not kept) | label |
| induced pluripotent stem cell | cl | none | 0 results | NOT FOUND |
| eosinophil | cl | CL:0000771 | (label text not kept) | label |
| megakaryocyte-erythroid progenitor cell | cl | CL:0000050 | (label text not kept) | label |
| blast cell | cl | CL:0000354 / CL:0000353 / CL:0002171 | blastemal cell / blastoderm cell / (label not kept) | no exact (top 3) |
| myeloblast | cl | CL:0000835 | (label text not kept) | label |

### UBERON (ontology=uberon)

| query | ontology | obo_id | label | match type |
|---|---|---|---|---|
| lymph node | uberon | UBERON:0000029 | (label text not kept) | label |
| skin of body | uberon | UBERON:0002097 | (label text not kept) | label |
| central nervous system | uberon | UBERON:0001017 | (label text not kept) | label |
| heart | uberon | UBERON:0000948 | (label text not kept) | label |
| thymus | uberon | UBERON:0002370 | (label text not kept) | label |
| small intestine | uberon | UBERON:0002108 | (label text not kept) | label |
| internal carotid artery | uberon | UBERON:0001532 | (label text not kept) | label |
| fetal liver | uberon | UBERON:0003903 / UBERON:0003904 / UBERON:0006587 | bursa of Fabricius / bursal plica / ligamentum venosum | no exact (top 3) |
| embryonic liver | uberon | UBERON:0008835 | hepatic diverticulum | no exact (only candidate) |

### CHEBI (ontology=chebi)

| query | ontology | obo_id | label | match type |
|---|---|---|---|---|
| azacitidine | chebi | CHEBI:2038 | 5-azacytidine | related syn only ("azacitidine" is a related synonym, not exact) |
| 5-azacytidine | chebi | CHEBI:2038 | 5-azacytidine | label (others: CHEBI:185676, CHEBI:230022) |
| tacrolimus | chebi | CHEBI:756389 | tacrolimus | label |
| venetoclax | chebi | CHEBI:133021 | (label text not kept) | label |
| levothyroxine | chebi | CHEBI:6446 / CHEBI:6447 / CHEBI:18332 | (labels not kept; CHEBI:18332 has "levothyroxine" as a related syn) | no exact (top 3) |
| L-thyroxine | chebi | CHEBI:18332 | (label text not kept) | label and exact syn |
| pristane | chebi | CHEBI:53181 | (label text not kept) | label |
| busulfan | chebi | CHEBI:28901 | (label text not kept) | label |
| fludarabine | chebi | CHEBI:63599 / CHEBI:757721 / CHEBI:94701 | fludarabine phosphate / (label not kept) / (CHEBI:94701 has "fludarabine" as a related syn) | no exact (top 3) |
| ropeginterferon alfa-2b | chebi | CHEBI:757263 | (label text not kept) | label |

### NCIT (ontology=ncit)

| query | ontology | obo_id | label | match type |
|---|---|---|---|---|
| Tacrolimus | ncit | NCIT:C1311 | Tacrolimus | label and exact syn |
| Venetoclax | ncit | NCIT:C103147 | Venetoclax | label |
| Watchful Waiting | ncit | NCIT:C15722 | Patient Observation | exact syn |
| Observation | ncit | NCIT:C25598 | Observation Activity | exact syn (NCIT:C15722 also lists "Observation" as an exact syn) |
| Active Surveillance | ncit | NCIT:C15722 | Patient Observation | exact syn |
| Clinical Observation | ncit | NCIT:C116555 | Clinical Observation | label |
| Chemotherapy | ncit | NCIT:C15632 | Chemotherapy | label |
| Cytoreductive Therapy | ncit | NCIT:C116465 / NCIT:C116466 / NCIT:C155678 | (labels not kept) / (labels not kept) / Cytoreduction Treatment | no exact (top 3) |
| Cytoreduction | ncit | NCIT:C155678 | Cytoreduction Treatment | exact syn (NCIT:C132068 "Cytoreductive Surgery" also has it) |
| Whole Exome Sequencing | ncit | NCIT:C101295 | (label text not kept) | label |
| Whole Genome Sequencing | ncit | NCIT:C101294 | (label text not kept) | label |
| Targeted Gene Panel | ncit | NCIT:C165600 / NCIT:C198412 / NCIT:C173599 | Tumor Panel Sequencing / Multi-gene Panel Sequencing / Disease Panel Gene Sequencing | no exact (top 3) |
| Gene Panel | ncit | NCIT:C213617 / NCIT:C198412 / NCIT:C173599 | (label not kept) / Multi-gene Panel Sequencing / Disease Panel Gene Sequencing | no exact (top 3) |
| Next Generation Sequencing | ncit | NCIT:C101293 | (label text not kept) | label |
| Bone Marrow Biopsy | ncit | NCIT:C15193 | (label text not kept) | label |
| Antithrombotic Therapy | ncit | none | 0 results | NOT FOUND |
| Antiplatelet Therapy | ncit | none | 0 results | NOT FOUND |
| Aspirin | ncit | NCIT:C287 | Aspirin | label |
| Interferon Alfa | ncit | NCIT:C2220 / NCIT:C225 | Interferon Alfa-N1 / Recombinant Interferon Alfa | exact syn (both list "Interferon Alfa" as an exact syn) |
| Recombinant Interferon Alfa | ncit | NCIT:C225 | Recombinant Interferon Alfa | label |
| Thyroid Hormone Replacement Therapy | ncit | NCIT:C2565 / NCIT:C211876 / NCIT:C887 | Thyroid Extract / Pre-Procedure Thyroid Hormone Therapy Withdrawal / Recombinant Thyroid-Stimulating Hormone | no exact (top 3 of 3) |
| Hormone Replacement Therapy | ncit | NCIT:C15599 | Hormone Replacement Therapy | label |
| Preimplantation Genetic Diagnosis | ncit | none | 0 results | NOT FOUND |
| Preimplantation Genetic Testing | ncit | none | 0 results | NOT FOUND |
| Prenatal Diagnosis | ncit | NCIT:C128695 / NCIT:C127962 / NCIT:C127963 | GAIA Prenatally Diagnosed Congenital Microcephaly Level of Diagnostic Certainty / GAIA Level 2 Major Internal Structural Defect / GAIA Level 3 Major Internal Structural Defect | no exact (top 3) |
| JAK Inhibitor | ncit | NCIT:C172200 | JAK Inhibitor | label |
| Janus Kinase Inhibitor | ncit | NCIT:C172200 | JAK Inhibitor | exact syn |
| Momelotinib | ncit | NCIT:C88311 | Momelotinib | label |
| Insulin | ncit | NCIT:C2271 | Insulin | label |

### Requested items not completed or only partly completed

Every lookup in the list was attempted. None was skipped. The following did not return what was asked:

- **(b) ClinVar counts:** The filter tags I used were wrong. "pathogenic[prop]", "likely pathogenic[prop]" and "clinsig_uncertain[prop]" returned zero hits. "pathogenic[clinsig]" was not recognized and fell back to All Fields. The 44 and 812 counts below are therefore not valid filtered counts. Total SH2B3[gene] = 1218 (valid). The esummary for the first 40 IDs from the All Fields query was only partly read. About 39.6k of 419.6k characters came back verbatim, then a summary of the rest. Some records in that window are not in the summary.
- **(c) gnomAD GraphQL:** HTTP 400 from gnomad.broadinstitute.org/api. Not retrieved.
- **(e) orpha.net 391366:** Returned an anti-bot verification page with no disease content.
- **(e) api.orphacode.org 391366:** HTTP 404.

Retrieved and usable for (a), (d), (e), (f):

- **(a) NCBI Gene esummary:** 16923 = Sh2b3 (mouse, Chr5); 573284 = sh2b3 (zebrafish, status 1, currentid 101884640); 101884640 = sh2b3 (zebrafish); 10019 = SH2B3 (human, 12q24.12).
- **(d) ClinGen:** Gene page HGNC:29605 loaded. Gene-validity curation CGGV:assertion_7c9ee0b8-a701-44b1-b8c4-ed72279cf771-2025-08-12T160000.000Z: SH2B3-related immune system disorder, MONDO:1060195, Definitive, semidominant, classified 08/12/2025, Childhood, Adolescent and Young Adult Cancer Predisposition GCEP.
- **(e) OLS search q=391366, ontology=mondo:** 0 results.
- **(e) OLS MONDO:0018317 (terms endpoint):** database_cross_reference includes Orphanet:391366, plus GARD:0021621, MEDGEN:1654119 and UMLS:C4751595.
- **(f) Alliance MGI:893598:** Symbol Sh2b3, name SH2B adaptor protein 3, Mus musculus, NCBI Gene 16923.
- **(f) informatics.jax.org MGI:893598:** Symbol Sh2b3, Chr5 at 61.99 cM, synonym Lnk. Human ortholog SH2B3, HGNC:29605.
- **(f) Alliance ZFIN:ZDB-GENE-041210-359:** Symbol sh2b3, Danio rerio, chr5.

URLs read: the OLS4 search and terms endpoints listed in the tables above; eutils esummary (gene) and esearch/esummary (clinvar); search.clinicalgenome.org/kb/genes/HGNC:29605 and /kb/gene-validity/CGGV:assertion_7c9ee0b8-a701-44b1-b8c4-ed72279cf771-2025-08-12T160000.000Z; www.alliancegenome.org/api/gene/MGI:893598 and /api/gene/ZFIN:ZDB-GENE-041210-359; www.informatics.jax.org/marker/MGI:893598.

Failed fetches (sending the same URL again would fail the same way): gnomAD GraphQL (400), api.orphacode.org (404), orpha.net (anti-bot page).

# SH2B3-Related Immune System Disorder (MONDO:1060195): Disease Characteristics Report

**Scope and interpretation.** This report covers the germline disorder caused by loss-of-function variants in **SH2B3** (HGNC:29605; alias LNK), as defined by MONDO:1060195 and the 2025 ClinGen curation. Somatic SH2B3 variants in myeloid neoplasms and common-variant (GWAS) associations are covered only as context.

**Method limits.** PubMed, OMIM, Orphanet and gnomAD browser pages could not be queried directly in this run. Evidence came from Europe PMC, PMC full text, ClinGen, GenCC, ClinVar E-utilities, OLS and Alliance, fetched 2026-12-22. Quoted text is limited to short verbatim fragments returned by the retrieval tools; full abstracts are not reproduced. Items I could not retrieve are marked "not retrieved".

---

## 1. Disease Information

**Overview.** SH2B3-related immune system disorder is a rare germline condition caused by loss of function of SH2B3, an adaptor protein that restrains cytokine-receptor/JAK-STAT signalling in haematopoietic cells. Biallelic loss causes four recurring features:
- neonatal or early-infantile myeloproliferation that resembles juvenile myelomonocytic leukaemia (JMML) and usually regresses;
- persistent thrombocytosis in childhood;
- multi-organ autoimmunity (thyroid, liver, pancreatic islets, skin/hair);
- frequent intrauterine growth restriction and developmental delay.

MONDO defines the term as a predisposition caused by an SH2B3 mutation presenting with myeloproliferation and/or multi-organ autoimmunity (OLS, MONDO:1060195; paraphrased).

**Identifiers**

| Resource | Identifier |
|---|---|
| MONDO | MONDO:1060195 (SH2B3-related immune system disorder); sole parent MONDO:0020573 (inherited disease susceptibility) |
| Gene | HGNC:29605 (SH2B3); NCBI Gene 10019; OMIM gene 605093; UniProt Q9UQQ2; Ensembl ENSG00000111252; 12q24.12 |
| ClinGen | Definitive, semidominant, 2025-08-12, Childhood, Adolescent and Young Adult Cancer Predisposition GCEP ([report](https://search.clinicalgenome.org/kb/gene-validity/CGGV:assertion_7c9ee0b8-a701-44b1-b8c4-ed72279cf771-2025-08-12T160000.000Z)) |
| OMIM phenotype number | Not retrieved (OMIM blocked); MONDO term carries no OMIM xref |
| Orphanet | No xref on MONDO:1060195. A related older entity, MONDO:0018317 (growth retardation-mild developmental delay-chronic hepatitis syndrome; Orphanet:391366), is linked to SH2B3 in GenCC with "Supportive" AR evidence |
| ICD-10/ICD-11, MeSH | Not retrieved; no specific code identified |

**Synonyms.** SH2B3-related myeloproliferation and autoimmunity (MONDO related synonym); "biallelic SH2B3 germline syndrome" (Butler 2026, PMID 43195633); neonatal JMML-like disorder due to bi-allelic SH2B3/LNK alteration (Arfeuille 2024, PMID 37981895); LNK deficiency (descriptive).

**Other GenCC assertions for SH2B3** ([GenCC](https://thegencc.org/genes/HGNC:29605)): syndromic disease, Strong, AR (PanelApp Australia, 2025); acute lymphoblastic leukemia, Moderate, AR (Ambry, 2024).

**Evidence base.** All information is aggregated from published case series and curated resources, not individual EHR data. ClinGen counted "Sixteen variants ... reported in 16 probands in five publications" (PMIDs 23908464, 37206266, 37981895, 38152053, 40481232). A 2026 review cites "over 15 patients described in the literature with germline biallelic LoF variants" (PMID 43195633). Cohorts overlap, so frequencies below are given per cohort rather than pooled.

---

## 2. Etiology

**Causal factor.** Germline loss-of-function variants in SH2B3. ClinGen: "Both autosomal recessive and autosomal dominant modes of inheritance were described, presenting a semidominant pattern."

**Genetic risk factors**
- **Biallelic LoF (homozygous or compound heterozygous):** the severe, highly penetrant form.
- **Monoallelic germline LoF plus somatic loss of heterozygosity (LOH) in haematopoietic cells:** two of ten patients in Leardini 2025 (PMID 40481232); the authors state "the two patients most likely acquired LOH for the SH2B3 variant pre- or early postnatally".
- **Heterozygous carriers:** usually unaffected but not always (see §9).
- **Consanguinity:** present in the founding kindred (third cousins, Ashkenazi Jewish; PMID 23908464), in three of four French biallelic families (PMID 37981895), and in several families in PMID 40481232.

**Related but distinct heterozygous or common-variant associations (context only)**
- Rare heterozygous hypomorphic variants in systemic lupus erythematosus: SH2B3 "harbors rare coding variants in over 5% of SLE patients" (Zhang 2024, PMID 38417019).
- Heterozygous germline variants reported in idiopathic erythrocytosis (PMID 38024597) and MPN (PMID 41325922).
- The common codon-262 variant confers autoimmune risks of "approximately 1.05‐ to 1.3‐fold" and a small platelet-count increase (PMID 43195633). Fine mapping pointed to rs3184504*T as the "most credible causative variant" for type 1 diabetes risk (PMID 40048557).

**Protective factors.** None identified, genetic or environmental.

**Environmental factors and gene-environment interaction.** None demonstrated in humans. The strongest modifier appears to be developmental stage: "the impact of SH2B3 LoF appears to be age-dependent" (PMID 40481232). In mice, hypomorphic Sh2b3 produced autoantibodies only after a sensitising stimulus (pristane; PMID 38417019), which suggests, but does not prove, that immune triggers matter.

---

## 3. Phenotypes

Frequencies are per cohort. "Leardini" = PMID 40481232 (n=10); "Arfeuille" = PMID 37981895 (8 biallelic patients); "Blombery" = PMID 37206266 (n=2); "Perez-Garcia" = PMID 23908464 (n=2 siblings).

### Haematological

| Phenotype | HPO term | Onset | Frequency and detail |
|---|---|---|---|
| Neonatal myeloproliferative disease | HP:0005547 (Myeloproliferative disorder); HP:0012209 (Juvenile myelomonocytic leukemia) for the JMML-like picture | First weeks of life; HP:0003623 (Neonatal onset) | Leardini 8/10; all biallelic cases neonatal in Arfeuille. "Patients displayed a MPD in the first weeks of life, which was mostly self-limiting." |
| Splenomegaly / hepatosplenomegaly | HP:0001744 (Splenomegaly); HP:0001433 (Hepatosplenomegaly) | Neonatal to 3 months | Leardini 8/8 with MPD; "All patients presented with splenomegaly" (Arfeuille); both Perez-Garcia siblings; both Blombery patients (splenomegaly) |
| Leukocytosis | HP:0001974 (Increased total leukocyte count) | Neonatal | Leardini median WBC 93 × 10⁹/L (range 25–170) |
| Monocytosis | HP:0012311 (Increased total monocyte count) | Neonatal | Leardini median 9.2 × 10⁹/L (range 3.2–18.1) |
| Neutrophilia | HP:0011897 (Increased total neutrophil count) | Infancy | Blombery patient 1 |
| Circulating blasts / leukoerythroblastic film | HP:0032372 (Increased peripheral blast count) | Neonatal | Leardini: six patients per text; marrow blasts 10–15% at 4 weeks in the Perez-Garcia proband |
| Early thrombocytopenia | HP:0001873 (Thrombocytopenia) | Neonatal | Leardini 6/8 MPD patients (median 40.5 × 10⁹/L); Arfeuille: all but one SH2B3 patient |
| Later thrombocytosis | HP:0001894 (Thrombocytosis) | Infancy to childhood, persistent | Leardini: 3 of 6 evaluable after MPD, plus 2 presenting with isolated thrombocytosis; Blombery 2/2 (about 1000 × 10⁹/L at 18 years in patient 1) |
| Megakaryocytic hyperplasia and atypia | HP:0005513 (Increased megakaryocyte count); HP:0012143 (Abnormal megakaryocyte morphology); HP:0031020 (Bone marrow hypercellularity) | Childhood/adolescence | Blombery 2/2 |
| Myelofibrosis | HP:0011974 (Myelofibrosis) | About 10 years | Leardini 1/10 (grade 3, led to HSCT) |
| B-precursor ALL | HP:0004812 (B Acute Lymphoblastic Leukemia) | 18 months | Perez-Garcia 1/2; none in Blombery or Leardini |
| Anaemia | HP:0001903 (Anemia) | Neonatal | Perez-Garcia proband; not systematically reported |

### Autoimmune and inflammatory

| Phenotype | HPO term | Onset | Frequency and detail |
|---|---|---|---|
| Autoimmune thyroid disease | HP:0000872 (Hashimoto thyroiditis); HP:0000821 (Hypothyroidism) | 4–12 years | Blombery 2/2; Perez-Garcia proband (age 4); Leardini 1/10 (age 10); one Arfeuille patient |
| Autoimmune / chronic hepatitis, cirrhosis | HP:5210421 (Autoimmune hepatitis); HP:0200123 (Chronic hepatitis); HP:0001394 (Cirrhosis) | Infancy to 17 years | Both Perez-Garcia siblings ("chronic hepatitis of probable autoimmune origin"; cirrhotic nodules on biopsy); Blombery patient 2 (biopsy "consistent with autoimmune hepatitis"); one Arfeuille patient had "a severe liver disorder requiring transplantation" |
| Autoimmune diabetes | HP:0100651 (Type I diabetes mellitus); HP:0000819 (Diabetes mellitus) | 10–17 years | Blombery patient 2; Leardini P2.1 |
| Alopecia areata | HP:0002232 (Patchy alopecia) | 2 years | Blombery patient 1 |
| Raynaud syndrome | HP:0030880 (Raynaud phenomenon) | 12 years | Blombery patient 2 |
| Multiple sclerosis | no HPO term verified | 9 years | Leardini P2.1 |
| Localized scleroderma | HP:0012344 (Morphea) | 11 years | Leardini P6.1 |
| Any autoimmunity | HP:0002960 (Autoimmunity) | Median 10 years in Leardini | Leardini 2/10 (short median follow-up of 5 years); 4/4 in the two earlier reports |

### Growth, development and other

| Phenotype | HPO term | Frequency and detail |
|---|---|---|
| IUGR / small for gestational age | HP:0001511 (Fetal growth restriction); HP:0001518 (Small for gestational age) | Leardini 8/10 (median birth weight 2000 g); both Perez-Garcia siblings. "IUGR appears to be the most consistent constitutional phenotype" |
| Postnatal growth retardation | HP:0001510 (Growth delay); HP:0004322 (Short stature) | Leardini 6/10 by table; both Perez-Garcia siblings (proband height <3rd centile) |
| Developmental delay | HP:0000750 (Delayed speech and language development); HP:0031936 (Delayed ability to walk); HP:0001263 (Global developmental delay) | Leardini 7/10; both Perez-Garcia siblings (mild); absent in Blombery patient 1 |
| Cognitive impairment / autism | HP:0001249 (Intellectual disability); HP:0000717 (Autism) | Leardini: severe in 1/10 (with autism), mild in 1/10 |
| Microcephaly (postnatal) | HP:0000252 (Microcephaly) | Leardini 2/10 |
| Dysmorphic features | HP:0000316 (Hypertelorism); HP:0011220 (Prominent forehead) | Leardini 5/10 overall |
| Arterial thrombosis / stroke | HP:0004420 (Arterial thrombosis); HP:0002140 (Ischemic stroke) | Blombery patient 2 (carotid thrombus, MCA infarct at 17 years) |
| Neonatal jaundice | HP:0006579 (Prolonged neonatal jaundice) | Perez-Garcia proband (jaundice after birth; duration not specified, so the term is approximate) |

**Severity and progression.** The MPD is severe at presentation but self-limiting. Thrombocytosis is chronic. Autoimmunity accumulates through childhood and adolescence. Extra-haematological signs were described as "inconstant" (PMID 37981895).

**Quality of life.** No formal QoL measures (EQ-5D, SF-36, PROMIS) have been published. Burden can be inferred from lifelong hormone replacement, insulin dependence, immunosuppression, liver disease, developmental needs, and transplantation in a minority.

---

## 4. Genetic/Molecular Information

**Causal gene.** SH2B3 (HGNC:29605), reference transcript NM_005475.3. Domains: dimerisation, pleckstrin homology (PH) and SH2 domains, plus a C-terminal tyrosine that recruits CBL (PMID 40481232).

**Reported germline variants** (from PMID 43195633 Table 1 unless noted)

| Variant | Type | Zygosity / source |
|---|---|---|
| c.441_468del, p.Arg148ProfsTer40 | Frameshift | Homozygous (PMID 37206266) |
| c.1204G>A, p.Val402Met | Missense, SH2 domain | Homozygous (PMID 37206266) |
| c.685_691dup, p.Asp231GlyfsTer39 | Frameshift, PH domain | Homozygous; printed as "c.671insGGCCCCG p. Asp231Gly fs*38" in PMID 23908464 |
| c.1709dup, p.Asn570LysfsTer82 | Frameshift / stop-loss effect | Homozygous (PMIDs 37981895, 40481232) |
| c.1160G>C, p.Gly387Ala | Missense, SH2 | Homozygous |
| c.502G>T / c.1244G>A, p.Glu168Ter / p.Arg415His | Nonsense / missense | Compound heterozygous |
| c.1038dup, p.Leu347AlafsTer38 | Frameshift | Homozygous |
| c.1174C>T, p.Arg392Trp; c.1175G>A, p.Arg392Gln | Missense, SH2 | Homozygous |
| c.1313T>G, p.Leu438Arg | Missense, SH2 (called VUS in PMID 40481232) | Homozygous |
| c.832A>T, p.Lys278Ter | Nonsense | Homozygous |
| p.Met1Val; p.Glu400Lys / p.Glu395Lys | Start-loss; missense | Homozygous; compound heterozygous (thrombocytosis-only presentations, PMID 40481232) |
| p.Lys278Argfs*2; p.Gly387* | Truncating | Germline heterozygous plus somatic LOH (PMID 40481232) |

Notation discrepancies exist in the sources: the Asp231 frameshift is written three ways across papers, and codon 570 appears as both Asn570 and Asp570 within the same papers.

**Functional consequence.** Loss of function. Evidence includes:
- "complete loss of SH2B3 protein expression" in patient lymphoblastoid cells (PMID 23908464);
- reduced stability of the p.Asn570Lys*82 protein and reduced SH2B3 mRNA in patient fibroblasts (PMID 37981895);
- normal protein level but increased signalling for V402M (PMID 37206266);
- SH2-domain missense variants predicted to disrupt JAK2 phosphotyrosine binding (structure PDB 7R8W; PMIDs 34671038, 40481232).

**Population frequency.** "no homozygous truncating variant was referenced in gnomAD" (PMID 37981895). Heterozygous LoF variants are comparatively common: allele frequency is "of limited utility" because of "relatively common LoF variants in reference databases such as gnomAD" (PMID 43195633). The gnomAD API returned pLI ≈ 0, observed/expected LoF 0.83 (upper bound 1.07; 43 observed vs 51.9 expected); the ClinGen gene page displays LOEUF 1.35. Both indicate tolerance of heterozygous LoF. One carrier was found among 2000 Ashkenazi Jewish adults for the founding variant (PMID 23908464).

**ClinVar.** 1218 SH2B3 records in total; 16 pathogenic or likely pathogenic, several being large 12q copy-number variants. Examples: c.685_691dup (p.Asp231fs), Pathogenic, single submitter; c.1123_1138del (p.Ala375fs), Likely pathogenic, essential thrombocythemia.

**Germline versus somatic.** Germline origin should be confirmed in non-haematopoietic tissue; this is "strongly recommended" for biallelic cases (PMID 43195633). Somatic SH2B3 variants occur in MPN, JMML and ALL and are a different entity (PMIDs 20404132, 38152053, 23908464).

**Modifier genes.** None established. Co-occurring RAS-pathway lesions (PTPN11, NF1) were found only in mono-allelic or somatic JMML cases, which behaved more aggressively (PMID 37981895). A CBL plus SH2B3 co-segregating family had an ALPS-like phenotype (PMID 36123612).

**Epigenetics.** Biallelic cases form a distinct cluster with the "strongest hypomethylation pattern" and fetal-like features (PMID 37981895).

**Chromosomal abnormalities.** Karyotype normal in all Leardini patients. Acquired 12q uniparental disomy underlies LOH in mono-allelic cases (PMID 37981895).

---

## 5. Environmental Information

No toxic, lifestyle or infectious cause is known or suspected. Not applicable for a Mendelian disorder beyond the speculative immune-trigger point in §2.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Germline biallelic SH2B3 loss-of-function variants** (or one germline variant plus somatic LOH) **result in** absent, unstable, or binding-defective SH2B3 adaptor protein (demonstrated: PMIDs 23908464, 37981895).
2. Loss of SH2B3 **leads to** failure to restrain JAK2 (and JAK3) downstream of cytokine receptors such as MPL, EPOR, KIT, IL-7R and GM-CSF/IL-3 receptors. This is demonstrated in mouse and cell models (PMIDs 15337790, 15705783, 18618018, 26974155), and in patient cells as "increased pJAK2 and pSTAT5 by immunoblotting after stimulation with IL‐3, GH, GM‐CSF and EPO" (PMID 37206266).
3. Sustained JAK-STAT signalling (STAT5, STAT3) **causes** cytokine hypersensitivity and expansion of haematopoietic stem and progenitor cells (demonstrated in Lnk-deficient mice: PMIDs 12070287, 17284614).
4. The chain then branches:
   - **4a. Myeloid branch (neonatal).** Progenitor expansion in a fetal-type haematopoietic context **results in** a JMML-like MPD with leukocytosis, monocytosis, splenomegaly and thrombocytopenia. The fetal signature (LIN28B, HBG2, IGF2BP1 overexpression; hypomethylation) is demonstrated (PMID 37981895). Its causal role in the timing and spontaneous regression is inferred.
   - **4b. Megakaryocytic branch (childhood onward).** Unrestrained TPO-MPL signalling **leads to** megakaryocytic hyperplasia and persistent thrombocytosis (mouse: PMID 15337790; human marrow: PMID 37206266), which **can lead to** myelofibrosis or arterial thrombosis (single cases each; causality inferred).
   - **4c. Lymphoid/autoimmune branch.** Reduced SH2B3 function **causes** expansion of immature and transitional B cells and impairs "the negative selection of immature/transitional self-reactive B cells" (mouse knock-ins, PMID 38417019). Sh2b3-deficient CD8+ T cells and dendritic cells are also hyper-responsive (PMIDs 40048557, 25024389, 41027725). These changes are **inferred to lead to** organ-specific autoimmunity (thyroid, liver, islets, hair follicle). This step is not demonstrated in patients, and Blombery noted "prominent autoimmune manifestations have not been noted in model organisms to date".
   - **4d. Leukaemia branch.** SH2B3 loss **promotes** lymphoid proliferation and cooperates with second hits to cause B-precursor ALL (mouse NOTCH1 and Tp53 models: PMIDs 23908464, 26974155; one patient).
   - **4e. Growth/neurodevelopment branch.** IUGR and developmental delay arise by an **unknown mechanism**. Leardini raise a possible intrinsic hypoproliferative effect and note that consanguinity "may be a confounding factor".

### Detail

- **Pathways.** JAK-STAT is primary. The C-terminal tyrosine recruits CBL, linking SH2B3 to RAS-MAPK regulation; Leardini propose that loss also promotes RAS-MAPK activation (hypothesis). In lupus-variant assays, hypomorphic alleles failed "to suppress IFNGR signaling via JAK2-STAT1" (PMID 38417019).
- **Suggested GO terms.** GO:0046426 (negative regulation of receptor signaling pathway via JAK-STAT); GO:0038163 (thrombopoietin-mediated signaling pathway); GO:0038162 (erythropoietin-mediated signaling pathway); GO:1900235 (negative regulation of Kit signaling pathway); GO:1902034 (negative regulation of hematopoietic stem cell proliferation); GO:0030219 (megakaryocyte differentiation); GO:0001782 (B cell homeostasis); GO:0002514 (B cell tolerance induction); GO:0002352 (B cell negative selection); GO:0042532 (negative regulation of tyrosine phosphorylation of STAT protein); GO:0019221 (cytokine-mediated signaling pathway); GO:0035591 (signaling adaptor activity); GO:0001784 (phosphotyrosine residue binding).
- **Suggested CL terms.** CL:0000037 (hematopoietic stem cell); CL:0000553 (megakaryocyte progenitor cell); CL:0000556 (megakaryocyte); CL:0000233 (platelet); CL:0000576 (monocyte); CL:0000235 (macrophage); CL:0000775 (neutrophil); CL:0000816 (immature B cell); CL:0000818 (transitional stage B cell); CL:0000817 (precursor B cell); CL:0000625 (CD8-positive, alpha-beta T cell); CL:0000451 (dendritic cell); CL:0000057 (fibroblast).
- **Molecular profiling.** Methylome and RNA-seq as above (data in SRA under SUB13849483). No proteomic, metabolomic, lipidomic, single-cell or spatial studies specific to this disorder were retrieved.
- **Functional genomics.** Patient-derived iPSC haematopoietic progenitors "demonstrated sensitivity of SH2B3-mutated hematopoietic progenitor cells to JAK inhibition" (PMID 38152053).

---

## 7. Anatomical Structures Affected

- **Primary.** UBERON:0002371 (bone marrow); UBERON:0000178 (blood); UBERON:0002106 (spleen); UBERON:0002390 (hematopoietic system); UBERON:0002405 (immune system).
- **Secondary (autoimmune targets and complications).** UBERON:0002046 (thyroid gland); UBERON:0002107 (liver); UBERON:0000006 (islet of Langerhans); UBERON:0002073 (hair follicle); UBERON:0002097 (skin of body); UBERON:0001017 (central nervous system); UBERON:0001532 (internal carotid artery; one thrombosis case).
- **Subcellular.** SH2B3 acts at activated receptor complexes: GO:0005886 (plasma membrane); GO:0005829 (cytosol).
- **Lateralisation.** Not applicable (systemic).
- **Cardiac involvement** reported by Arfeuille was "not confirmed" by Leardini.

---

## 8. Temporal Development

| Stage | Typical age | Features |
|---|---|---|
| Prenatal | Fetal | IUGR / small for gestational age |
| Neonatal/infantile MPD | Birth to 0.7 years (median 0.2 years, Leardini) | JMML-like MPD; acute onset |
| Regression | Months to about 14 months | Blood counts normalise; splenomegaly may persist |
| Chronic thrombocytosis | From 0.2–8 years | Persistent; megakaryocytic atypia; rare myelofibrosis |
| Autoimmune accrual | 2–17 years | Thyroid, liver, diabetes, skin/hair, CNS |

- **Course.** Biphasic haematology, then chronic lifelong. Remission of the MPD is usually spontaneous: "All patients showed partial or complete spontaneous clinical resolution" (PMID 37981895).
- **Adult presentation.** A 59-year-old with homozygous germline p.S494* presented with MPN (PMID 42161666). One compound heterozygote was followed to age 34 with thrombocytosis only (PMID 40481232).
- **Critical period.** The neonatal window, where recognising the diagnosis avoids unnecessary transplantation.

---

## 9. Inheritance and Population

- **Prevalence/incidence.** Unknown; fewer than about 30 published patients. Homozygous germline SH2B3 accounted for 14% of a French JMML group in PMID 40971523 (the abstract does not state whether the denominator is the 161-case cohort or the 35 watch-and-wait patients), and about half of driver-negative French JMML cases (PMID 37981895).
- **Inheritance.** HP:0032113 (Semidominant inheritance) per ClinGen. The severe phenotype segregates as HP:0000007 (Autosomal recessive inheritance).
- **Penetrance.** Apparently complete for biallelic LoF, with variable expressivity; two Leardini patients had isolated thrombocytosis without MPD. Heterozygotes are mostly asymptomatic: parents had "no history of cytoses or autoimmune disease" (PMID 37206266). Exceptions exist: among five heterozygous parents, one had JAK2-negative thrombocytosis since age 15 plus Crohn's disease, arthritis and vitiligo, and one heterozygous sibling had moderate thrombocytosis (PMID 40481232). A heterozygous severe-LoF carrier "should not be assumed to be an unaffected carrier" (PMID 43195633).
- **Anticipation, germline mosaicism.** Not reported.
- **Founder effects.** None proven. Codon Arg392 and the c.685_691dup and c.1709dup variants recur in unrelated families.
- **Geography/ancestry.** Reported in families of Ashkenazi Jewish, Iranian, Hungarian, Italian, Egyptian, Canadian Indigenous, British, Portuguese, Malaysian, Guatemalan, French-cohort and Chinese origin. No ethnic predilection beyond consanguinity.
- **Sex ratio.** Leardini 6 female : 4 male; no evident sex bias.
- **Carrier frequency.** Not formally estimated.

---

## 10. Diagnostics

- **Laboratory.** Full blood count and film (leukoerythroblastic picture, monocytosis, neonatal thrombocytopenia, later thrombocytosis). Autoimmune screening: thyroid function and antibodies, liver enzymes, glucose/HbA1c. Autoantibodies may be negative, as in the Perez-Garcia proband (ANA, F-actin, LKM negative).
- **Bone marrow.** Low blast percentage in the MPD phase; later megakaryocytic hyperplasia and atypia. Morphology "was not characteristic of JMML" (PMID 40481232). Karyotype is normal.
- **Imaging.** Abdominal ultrasound for organomegaly. No disease-specific findings.
- **Genetic testing.** Myeloid or inborn-errors-of-immunity NGS panels that include SH2B3, exome or trio genome sequencing (all three routes made diagnoses in the published cases). Variants were found "in neonates suspected of JMML who lack a RAS pathway mutation". Confirm germline status in fibroblasts or hair follicles, test parents, and assess LOH by variant allele fraction. CMA, FISH, mitochondrial and repeat-expansion testing are not indicated.
- **Omics.** DNA methylation classification separates biallelic cases from other JMML (research use).
- **Diagnostic criteria.** None formalised. Butler 2026 recommends that confirmed cases "be diagnosed with biallelic SH2B3 germline syndrome".
- **Differential diagnosis.**
  - MONDO:0011908 (juvenile myelomonocytic leukemia) with RAS-pathway drivers;
  - MONDO:0013308 (CBL-related disorder) and MONDO:0018997 (Noonan syndrome) with transient myeloproliferation;
  - MONDO:0005029 (essential thrombocythemia) and hereditary thrombocytosis (MPL, JAK2, THPO);
  - other monogenic immune dysregulation with autoimmune hepatitis or thyroiditis.
- **Screening.** No newborn or population screening. Butler 2026 states "cascade testing of relatives for these variants is not recommended" for heterozygous risk variants, and that asymptomatic heterozygotes "do not require specific screening". Sibling testing of a biallelic proband is reasonable (my inference).

---

## 11. Outcome/Prognosis

- **Survival.** No deaths were reported in the retrieved series. Leardini: 9/10 alive at median 5.0 years (one lost to follow-up). In the French watch-and-wait cohort, 5-year overall survival was 93.1% across all genotypes, and "W&W was effective in all patients with homozygous germ line SH2B3" (PMID 40971523). Formal survival rates and life expectancy are unknown.
- **Morbidity.** Lifelong endocrine replacement, liver disease (one transplant in the French series), stroke (one case), myelofibrosis requiring HSCT (one case), ALL (one case), and developmental impairment.
- **Malignancy.** "neither of our patients had clinicopathological evidence of a haematological malignancy" (PMID 37206266). Arfeuille warn that "progression to thrombocythemia and immunity-related pathologies may be of concern later in life".
- **Prognostic factors.** None validated. Biallelic germline genotype without RAS-pathway co-mutation predicts spontaneous MPD resolution. A genotype-phenotype correlation has been suggested but is preliminary (PMID 43195633).

---

## 12. Treatment

No trials or guidelines exist; all evidence is from case series. ClinicalTrials.gov lists no study of germline SH2B3 disease (three hits mention SH2B3 only incidentally: NCT04477564, NCT03564470, NCT07454226).

| Intervention | Evidence | Ontology terms |
|---|---|---|
| Watch and wait for neonatal MPD | "a watch-and-wait strategy appears to be a reasonable initial approach" (PMID 40481232); effective in all homozygous cases (PMID 40971523) | NCIT:C15722 (Patient Observation) |
| Low-intensity cytoreduction | "cytoreductive therapy with 6-mercaptopurine or low-dose cytarabine may provide symptomatic relief" for extreme leukocytosis or organomegaly; used in 4/8 MPD patients | NCIT:C195 (Mercaptopurine); NCIT:C408 (Cytarabine); CHEBI:50667 (mercaptopurine); CHEBI:28680 (cytarabine) |
| Azacitidine, venetoclax, splenectomy | Used in individual patients treated as JMML (PMID 40481232) | NCIT:C288 (Azacitidine); CHEBI:2038 (5-azacytidine); NCIT:C103147 (Venetoclax); NCIT:C15328 (Splenectomy) |
| Allogeneic HSCT | Given to 3–4 Leardini patients (text is internally inconsistent) and 1 of the biallelic Arfeuille patients, mostly for presumed JMML; stated indication is "progressive myelofibrosis" | NCIT:C46089 (Allogeneic Hematopoietic Stem Cell Transplantation) |
| JAK inhibition (ruxolitinib) | See below | NCIT:C77888 (Ruxolitinib); CHEBI:66919 (ruxolitinib); NCIT:C172200 (JAK Inhibitor) |
| Immunosuppression for autoimmune hepatitis | Prednisolone plus tacrolimus with improving liver tests (PMID 37206266) | NCIT:C15261 (Immunosuppressive Therapy); CHEBI:8378 (prednisolone); NCIT:C1311 (Tacrolimus) |
| Hormone replacement | Levothyroxine for hypothyroidism (implied); insulin for diabetes (PMID 37206266) | NCIT:C62080 (Levothyroxine); NCIT:C581 (Therapeutic Insulin) |
| Liver transplantation | One French patient | NCIT:C15271 (Liver Transplantation) |

**Ruxolitinib evidence is thin and mixed:**
- Zebrafish: ruxolitinib "intercepted the myeloproliferative phenotype" (PMID 37206266).
- iPSC progenitors were JAK-inhibitor sensitive (PMID 38152053).
- Two SH2B3-mutated JMML patients were treated (PMID 38152053); the outcome is not stated in the retrieved abstract.
- An adult homozygote had symptom and spleen response on 20 mg twice daily (PMID 42161666).
- In Leardini, "ruxolitinib did not show efficacy in the treated patient".

Blombery conclude that "our data support ruxolitinib as a potential therapeutic option".

**Other categories.** Thrombocytosis was untreated in Leardini; no antiplatelet data exist. No gene therapy, RNA therapy or pharmacogenomic data. Supportive care consists of developmental therapies, growth monitoring and endocrine care.

**Suggested approach (synthesis of PMIDs 40481232, 43195633):** confirm the germline biallelic genotype, observe the MPD, use low-dose cytoreduction only for symptoms, reserve HSCT for myelofibrosis or leukaemia, monitor lifelong for thrombocytosis and autoimmunity, and involve clinical genetics.

---

## 13. Prevention

- **Primary.** None beyond reproductive options. Genetic counselling (NCIT:C15240 (Genetic Counseling)) with 25% recurrence risk for biallelic disease in offspring of two carriers; prenatal or preimplantation testing is technically feasible once familial variants are known (general principle, not SH2B3-specific evidence).
- **Secondary.** Testing SH2B3 in neonates with RAS-pathway-negative JMML-like disease to avoid overtreatment: "Awareness of this genetic condition is key to a correct diagnosis and avoidance of unnecessary intensive therapy for the MPD."
- **Tertiary.** "Comprehensive clinical evaluation encompassing hematological and multiorgan assessment" (PMID 43195633). No surveillance schedule is published. Periodic blood counts, thyroid and liver tests, and glucose are a reasonable inference.
- **Immunisation, behavioural, public-health measures.** Not applicable.

---

## 14. Other Species / Natural Disease

- **Orthologues.** Mouse Sh2b3 (NCBI Gene 16923; MGI:893598), NCBITaxon:10090 (Mus musculus). Zebrafish sh2b3 (NCBI Gene 101884640; ZFIN:ZDB-GENE-041210-359), NCBITaxon:7955 (Danio rerio). Human: NCBITaxon:9606 (Homo sapiens).
- **Natural disease.** No naturally occurring SH2B3 disease in companion or farm animals was retrieved; OMIA was not searched successfully. No breed associations.
- **Conservation.** The negative-regulatory function on cytokine signalling is conserved from zebrafish to human (PMID 37206266).
- **Transmission.** Not applicable; non-infectious.

---

## 15. Model Organisms

| Model | Findings | Recapitulation |
|---|---|---|
| Lnk−/− mouse (PMIDs 11114373, 12070287) | Pre-B and immature B-cell accumulation; splenomegaly; expanded progenitors; cytokine hypersensitivity | Good for splenomegaly and lymphoid/myeloid expansion |
| Lnk−/− megakaryocyte/erythroid studies (PMIDs 15337790, 15705783) | More megakaryocytes with higher ploidy; Epo-hypersensitive erythroid progenitors | Good for thrombocytosis |
| Lnk−/− HSC studies (PMIDs 17284614, 18618018) | TPO-hypersensitive HSCs with enhanced self-renewal; direct JAK2 binding | Mechanistic |
| Aged Lnk−/−; Lnk−/− with JAK2 V617F (PMID 20458146) | CML-like disorder with age; accelerated MPN | Models the later-life myeloproliferative tendency |
| Lnk−/−;Tp53−/− and Sh2b3−/− NOTCH1 models (PMIDs 26974155, 23908464) | Aggressive precursor B-ALL; accelerated leukaemia | Models ALL predisposition |
| Sh2b3 E372K and R530Q knock-ins and null (PMID 38417019) | Increased transitional B cells; failed deletion of self-reactive B cells; higher anti-DNA IgG only after pristane | Partial for autoimmunity; "no substantial differences" in spontaneous autoantibodies |
| NOD.Sh2b3−/− and Lnk−/− with low-dose streptozotocin (PMIDs 40048557, 41027725) | Accelerated autoimmune diabetes; CD8+ T-cell and dendritic-cell mechanisms | Models the diabetes component |
| Lnk−/− gut and dendritic cell studies (PMIDs 24536025, 25024389) | Expanded inflammatory CD8+ T cells, shortened villi; GM-CSF-hypersensitive dendritic cells | Immune dysregulation |
| Zebrafish sh2b3 F0 crispants (PMID 37206266) | "F0 crispants had a significantly increased number of macrophages and thrombocytes"; rescued by ruxolitinib | Good for myeloproliferation; caveat below |
| Patient iPSCs (PMID 38152053) | JMML-like progenitors; JAK-inhibitor sensitive | Drug testing |

**Limitations.**
- The zebrafish "myeloproliferative phenotype was not observed in stable deletion mutants".
- Mouse models do not show spontaneous multi-organ autoimmunity.
- No model reproduces the self-resolving neonatal MPD, IUGR or neurodevelopmental features.
- MGI phenotype annotations and two early HSC papers (Ema 2005; Buza-Vidas 2006) were not retrieved in full.

**Resources.** MGI (MGI:893598), Alliance of Genome Resources, ZFIN.

---

## Key references

| PMID | Citation | Evidence type |
|---|---|---|
| 23908464 | Perez-Garcia A, et al. Blood 2013;122(14):2425-2432. doi:10.1182/blood-2013-05-500850 | Human clinical; in vitro; mouse |
| 37206266 | Blombery P, et al. EJHaem 2023;4(2):463-469. doi:10.1002/jha2.698 | Human clinical; in vitro; zebrafish |
| 37981895 | Arfeuille C, et al. Haematologica 2024;109(8):2542-2554. doi:10.3324/haematol.2023.283917 | Human clinical; methylome/transcriptome |
| 38152053 | Wintering A, et al. Haematologica 2024;109(8):2533-2541. doi:10.3324/haematol.2023.283776 | Human clinical; iPSC |
| 40481232 | Leardini D, et al. Eur J Hum Genet 2025;33(9):1127-1135. doi:10.1038/s41431-025-01877-y | Human clinical |
| 40971523 | Neven Q, et al. Blood 2026;147(4):390-401. doi:10.1182/blood.2025029916 | Human cohort |
| 43195633 | Butler LA, Kershaw NJ, Blombery P. Hum Mutat 2026;2026:8968960. doi:10.1155/humu/8968960 | Review |
| 42161666 | Zhang W, et al. Zhonghua Xue Ye Xue Za Zhi 2026;47(4):394-397 | Human case |
| 38417019 | Zhang Y, et al. J Exp Med 2024;221(4):e20221080. doi:10.1084/jem.20221080 | Human genetics; mouse |
| 40048557 | Watson TK, et al. Diabetes 2025;74(6):943-955. doi:10.2337/db24-0655 | Human genetics; mouse |
| 41027725 | Tenno M, Takaki S. Life Sci Alliance 2025;8(12):e202503332 | Mouse |
| 38024597 | Vermeersch G, et al. EJHaem 2023;4(4):1143-1147. doi:10.1002/jha2.800 | Human case |
| 11114373 | Takaki S, et al. Immunity 2000;13(5):599-609 | Mouse |
| 12070287 | Velazquez L, et al. J Exp Med 2002;195(12):1599-1611 | Mouse |
| 15337790 | Tong W, Lodish HF. J Exp Med 2004;200(5):569-580 | Mouse; in vitro |
| 15705783 | Tong W, et al. Blood 2005;105(12):4604-4612 | Mouse; in vitro |
| 17284614 | Seita J, et al. PNAS 2007;104(7):2349-2354 | Mouse |
| 18618018 | Bersenev A, et al. J Clin Invest 2008;118(8):2832-2844 | Mouse |
| 20458146 | Bersenev A, et al. J Clin Invest 2010;120(6):2058-2069 | Mouse |
| 20404132 | Oh ST, et al. Blood 2010;116(6):988-992 | Human somatic; in vitro |
| 26974155 | Cheng Y, et al. J Clin Invest 2016;126(4):1267-1281 | Mouse |
| 34671038 | Morris R, et al. Nat Commun 2021;12(1):6110 | Structural |
| 25024389; 24536025 | Mori T, et al. J Immunol 2014;193(4):1728-1736; Katayama H, et al. Eur J Immunol 2014;44(6):1622-1632 | Mouse |

**Not retrieved:** the Niemeyer and Erlacher editorial (PMID 38618667) and the Attardi and Wlodarski comment (PMID 40987815), OMIM and Orphanet page content, ICD and MeSH codes, and the tables of Arfeuille 2024 (per-patient variants and clinical data were available only from the text and from Butler's summary table).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 27 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 19 |
| Quoted claims found in source | 19 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 27 |
| On topic | 13 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:15337790` (1 mention) - Lnk inhibits Tpo-mpl signaling and Tpo-mediated megakaryocytopoiesis.
  - shared terms: cell

Weighed against this report's own most characteristic terms: `sh2b3`, `patient`, `leardini`, `disease`, `label`, `autoimmune`, `biallelic`, `liver`, `cell`, `germline`, `mpd`, `variant`, `disorder`, `neonatal`, `exact`, `ontology`, `thrombocytosis`, `arfeuille`, `gene`, `diabete`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 232 |
| Resolved | 216 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 11 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 151 |
| Terms named correctly | 46 |
| Terms named as a **different** term | 105 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0001974` (2 mentions) - the report calls it "hp", "Increased total leukocyte count"; HP calls it **Increased total leukocyte count**
- `HP:0012311` (2 mentions) - the report calls it "hp", "Increased total monocyte count"; HP calls it **Increased total monocyte count**
- `HP:0002232` (2 mentions) - the report calls it "hp", "Patchy alopecia"; HP calls it **Patchy alopecia**
- `HP:0011897` (2 mentions) - the report calls it "hp", "Increased total neutrophil count"; HP calls it **Increased total neutrophil count**
- `HP:0100646` (1 mention) - the report calls it "hp"; HP calls it **Thyroiditis**
- `HP:0001518` (2 mentions) - the report calls it "hp"; HP calls it **Small for gestational age**
- `HP:0001511` (2 mentions) - the report calls it "hp"; HP calls it **Fetal growth restriction**
- `HP:0000252` (2 mentions) - the report calls it "hp", "Microcephaly"; HP calls it **Microcephaly**
- `HP:0030880` (2 mentions) - the report calls it "hp", "Raynaud phenomenon"; HP calls it **Raynaud phenomenon**
- `HP:0002140` (2 mentions) - the report calls it "hp"; HP calls it **Ischemic stroke**
- `HP:0004420` (2 mentions) - the report calls it "hp"; HP calls it **Arterial thrombosis**
- `HP:0012143` (2 mentions) - the report calls it "hp"; HP calls it **Abnormal megakaryocyte morphology**
- `HP:0001978` (1 mention) - the report calls it "hp"; HP calls it **Extramedullary hematopoiesis**
- `HP:0200123` (2 mentions) - the report calls it "hp"; HP calls it **Chronic hepatitis**
- `HP:0012115` (1 mention) - the report calls it "hp"; HP calls it **Hepatitis**
- `HP:0001270` (1 mention) - the report calls it "hp"; HP calls it **Motor delay**
- `HP:0031936` (2 mentions) - the report calls it "hp"; HP calls it **Delayed ability to walk**
- `HP:0000717` (2 mentions) - the report calls it "hp"; HP calls it **Autism**
- `HP:0000729` (1 mention) - the report calls it "hp"; HP calls it **Autistic behavior**
- `HP:0012344` (2 mentions) - the report calls it "hp", "Morphea"; HP calls it **Morphea**
- `HP:0100324` (1 mention) - the report calls it "hp"; HP calls it **Scleroderma**
- `HP:0000819` (2 mentions) - the report calls it "hp"; HP calls it **Diabetes mellitus**
- `HP:0000316` (2 mentions) - the report calls it "hp"; HP calls it **Hypertelorism**
- `HP:0011220` (2 mentions) - the report calls it "hp"; HP calls it **Prominent forehead**
- `HP:0032372` (3 mentions) - the report calls it "hp", "Increased peripheral blast count"; HP calls it **Increased peripheral blast count**
- `HP:0002725` (1 mention) - the report calls it "hp"; HP calls it **Systemic lupus erythematosus**
- `HP:0001045` (1 mention) - the report calls it "hp"; HP calls it **Vitiligo**
- `HP:0001622` (1 mention) - the report calls it "hp"; HP calls it **Premature birth**
- `HP:0011873` (1 mention) - the report calls it "hp"; HP calls it **Abnormal platelet count**
- `HP:0011463` (1 mention) - the report calls it "hp"; HP calls it **Childhood onset**
- `HP:0003593` (1 mention) - the report calls it "hp"; HP calls it **Infantile onset**
- `HP:0003577` (1 mention) - the report calls it "hp"; HP calls it **Congenital onset**
- `HP:0003828` (1 mention) - the report calls it "hp"; HP calls it **Variable expressivity**
- `HP:0001971` (1 mention) - the report calls it "hp"; HP calls it **Hypersplenism**
- `HP:0006579` (3 mentions) - the report calls it "hp", "Prolonged neonatal jaundice"; HP calls it **Prolonged neonatal jaundice**
- `HP:0001409` (1 mention) - the report calls it "hp"; HP calls it **Portal hypertension**
- `MONDO:0011908` (2 mentions) - the report calls it "mondo", "juvenile myelomonocytic leukemia"; MONDO calls it **juvenile myelomonocytic leukemia**
- `MONDO:0018317` (3 mentions) - the report calls it "mondo", "terms endpoint"; MONDO calls it **growth retardation-mild developmental delay-chronic hepatitis syndrome**
- `MONDO:0005029` (2 mentions) - the report calls it "mondo", "essential thrombocythemia"; MONDO calls it **essential thrombocythemia**
- `MONDO:0016264` (1 mention) - the report calls it "mondo"; MONDO calls it **autoimmune hepatitis**
- `MONDO:0007699` (1 mention) - the report calls it "mondo"; MONDO calls it **Hashimoto thyroiditis**
- `MONDO:0005147` (1 mention) - the report calls it "mondo"; MONDO calls it **type 1 diabetes mellitus**
- `MONDO:0004967` (1 mention) - the report calls it "mondo"; MONDO calls it **acute lymphoblastic leukemia**
- `MONDO:0009692` (1 mention) - the report calls it "mondo"; MONDO calls it **primary myelofibrosis**
- `MONDO:0018997` (2 mentions) - the report calls it "mondo", "Noonan syndrome"; MONDO calls it **Noonan syndrome**
- `MONDO:0013308` (3 mentions) - the report calls it "mondo", "CBL-related disorder"; MONDO calls it **CBL-related disorder**
- `MONDO:0007915` (1 mention) - the report calls it "mondo"; MONDO calls it **systemic lupus erythematosus**
- `GO:0001960` (1 mention) - the report calls it "go"; GO calls it **negative regulation of cytokine-mediated signaling pathway**
- `GO:0010642` (1 mention) - the report calls it "go"; GO calls it **negative regulation of platelet-derived growth factor receptor signaling pathway**
- `GO:0045653` (1 mention) - the report calls it "go"; GO calls it **negative regulation of megakaryocyte differentiation**
- `GO:1902033` (1 mention) - the report calls it "go"; GO calls it **regulation of hematopoietic stem cell proliferation**
- `GO:0002352` (2 mentions) - the report calls it "go", "B cell negative selection"; GO calls it **B cell negative selection**
- `GO:0060333` (1 mention) - the report calls it "go"; GO calls it **type II interferon-mediated signaling pathway**
- `GO:0001784` (2 mentions) - the report calls it "go", "phosphotyrosine residue binding"; GO calls it **phosphotyrosine residue binding**
- `GO:0060397` (1 mention) - the report calls it "go"; GO calls it **growth hormone receptor signaling pathway via JAK-STAT**
- `GO:0038157` (1 mention) - the report calls it "go"; GO calls it **granulocyte-macrophage colony-stimulating factor signaling pathway**
- `GO:0042532` (2 mentions) - the report calls it "go", "negative regulation of tyrosine phosphorylation of STAT protein"; GO calls it **negative regulation of tyrosine phosphorylation of STAT protein**
- `GO:0030224` (1 mention) - the report calls it "go"; GO calls it **monocyte differentiation**
- `GO:0030220` (1 mention) - the report calls it "go"; GO calls it **platelet formation**
- `GO:0030218` (1 mention) - the report calls it "go"; GO calls it **erythrocyte differentiation**
- `GO:0030097` (1 mention) - the report calls it "go"; GO calls it **hemopoiesis**
- `GO:0070373` (1 mention) - the report calls it "go"; GO calls it **negative regulation of ERK1 and ERK2 cascade**
- `GO:0005173` (1 mention) - the report calls it "go"; GO calls it **stem cell factor receptor binding**
- `CL:0000050` (2 mentions) - the report calls it "cl"; CL calls it **megakaryocyte-erythroid progenitor cell**
- `CL:0000826` (1 mention) - the report calls it "cl"; CL calls it **pro-B cell**
- `CL:0000837` (1 mention) - the report calls it "cl"; CL calls it **hematopoietic multipotent progenitor cell**
- `CL:0000763` (1 mention) - the report calls it "cl"; CL calls it **myeloid cell**
- `CL:0000765` (1 mention) - the report calls it "cl"; CL calls it **erythroblast**
- `CL:0000182` (1 mention) - the report calls it "cl"; CL calls it **hepatocyte**
- `CL:0000625` (2 mentions) - the report calls it "cl", "CD8-positive, alpha-beta T cell"; CL calls it **CD8-positive, alpha-beta T cell**
- `CL:0017005` (1 mention) - the report calls it "cl"; CL calls it **lymphoblast**
- `CL:0000771` (1 mention) - the report calls it "cl"; CL calls it **eosinophil**
- `CL:0000835` (1 mention) - the report calls it "cl"; CL calls it **myeloblast**
- `UBERON:0000029` (1 mention) - the report calls it "uberon"; UBERON calls it **lymph node**
- `UBERON:0002097` (2 mentions) - the report calls it "uberon", "skin of body"; UBERON calls it **skin of body**
- `UBERON:0001017` (2 mentions) - the report calls it "uberon", "central nervous system"; UBERON calls it **central nervous system**
- `UBERON:0000948` (1 mention) - the report calls it "uberon"; UBERON calls it **heart**
- `UBERON:0002370` (1 mention) - the report calls it "uberon"; UBERON calls it **thymus**
- `UBERON:0002108` (1 mention) - the report calls it "uberon"; UBERON calls it **small intestine**
- `UBERON:0001532` (2 mentions) - the report calls it "uberon", "internal carotid artery; one thrombosis case"; UBERON calls it **internal carotid artery**
- `UBERON:0008835` (1 mention) - the report calls it "uberon"; UBERON calls it **hepatic diverticulum**
- `CHEBI:2038` (3 mentions) - the report calls it "chebi"; CHEBI calls it **5-azacytidine**
- `CHEBI:756389` (1 mention) - the report calls it "chebi"; CHEBI calls it **tacrolimus**
- `CHEBI:133021` (1 mention) - the report calls it "chebi"; CHEBI calls it **venetoclax**
- `CHEBI:18332` (3 mentions) - the report calls it "chebi"; CHEBI calls it **L-thyroxine**
- `CHEBI:53181` (1 mention) - the report calls it "chebi"; CHEBI calls it **pristane**
- `CHEBI:28901` (1 mention) - the report calls it "chebi"; CHEBI calls it **busulfan**
- `CHEBI:757263` (1 mention) - the report calls it "chebi"; CHEBI calls it **ropeginterferon alfa-2b**
- `NCIT:C1311` (2 mentions) - the report calls it "ncit"; NCIT calls it **Tacrolimus**
- `NCIT:C103147` (2 mentions) - the report calls it "ncit"; NCIT calls it **Venetoclax**
- `NCIT:C15722` (4 mentions) - the report calls it "ncit", "Patient Observation"; NCIT calls it **Patient Observation**
- `NCIT:C25598` (1 mention) - the report calls it "ncit"; NCIT calls it **Observation Activity**
- `NCIT:C116555` (1 mention) - the report calls it "ncit"; NCIT calls it **Clinical Observation**
- `NCIT:C15632` (1 mention) - the report calls it "ncit"; NCIT calls it **Chemotherapy**
- `NCIT:C155678` (2 mentions) - the report calls it "ncit"; NCIT calls it **Cytoreduction Treatment**
- `NCIT:C101295` (1 mention) - the report calls it "ncit"; NCIT calls it **Whole Exome Sequencing**
- `NCIT:C101294` (1 mention) - the report calls it "ncit"; NCIT calls it **Whole Genome Sequencing**
- `NCIT:C101293` (1 mention) - the report calls it "ncit"; NCIT calls it **Next Generation Sequencing**
- `NCIT:C15193` (1 mention) - the report calls it "ncit"; NCIT calls it **Bone Marrow Biopsy**
- `NCIT:C287` (1 mention) - the report calls it "ncit"; NCIT calls it **Aspirin**
- `NCIT:C225` (2 mentions) - the report calls it "ncit"; NCIT calls it **Recombinant Interferon Alfa**
- `NCIT:C15599` (1 mention) - the report calls it "ncit"; NCIT calls it **Hormone Replacement Therapy**
- `NCIT:C172200` (3 mentions) - the report calls it "ncit"; NCIT calls it **JAK Inhibitor**
- `NCIT:C88311` (1 mention) - the report calls it "ncit"; NCIT calls it **Momelotinib**
- `NCIT:C2271` (1 mention) - the report calls it "ncit"; NCIT calls it **Insulin**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001974` - called "hp", "Increased total leukocyte count"
- `HP:0012311` - called "hp", "Increased total monocyte count"
- `HP:0002232` - called "hp", "Patchy alopecia"
- `HP:0011897` - called "hp", "Increased total neutrophil count"
- `HP:0000252` - called "hp", "Microcephaly"
- `HP:0030880` - called "hp", "Raynaud phenomenon"
- `HP:0012344` - called "hp", "Morphea"
- `HP:0032372` - called "hp", "Increased peripheral blast count"
- `HP:0006579` - called "hp", "Prolonged neonatal jaundice"
- `MONDO:0011908` - called "mondo", "juvenile myelomonocytic leukemia"
- `MONDO:0018317` - called "mondo", "terms endpoint"
- `MONDO:0005029` - called "mondo", "essential thrombocythemia"
- `MONDO:0018997` - called "mondo", "Noonan syndrome"
- `MONDO:0013308` - called "mondo", "CBL-related disorder"
- `GO:0002352` - called "go", "B cell negative selection"
- `GO:0001784` - called "go", "phosphotyrosine residue binding"
- `GO:0042532` - called "go", "negative regulation of tyrosine phosphorylation of STAT protein"
- `CL:0000625` - called "cl", "CD8-positive, alpha-beta T cell"
- `UBERON:0002097` - called "uberon", "skin of body"
- `UBERON:0001017` - called "uberon", "central nervous system"
- `UBERON:0001532` - called "uberon", "internal carotid artery; one thrombosis case"
- `NCIT:C15722` - called "ncit", "Patient Observation"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `Orphanet:391366` (2 mentions)
- `GARD:0021621` (1 mention)
- `MEDGEN:1654119` (1 mention)
- `UMLS:C4751595` (1 mention)
- `MGI:893598` (6 mentions)

### Terms the ontology service could not be reached for

10 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0005340` (1 mention)
- `MONDO:0020076` (1 mention)
- `MONDO:0007572` (2 mentions)
- `MONDO:0020573` (1 mention)
- `HP:0005547` (1 mention)
- `HP:0012209` (1 mention)
- `HP:0100651` (1 mention)
- `GO:0019221` (1 mention)
- `NCIT:C581` (1 mention)
- `NCIT:C15271` (1 mention)

### Terms whose obsolescence could not be checked

5 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0011908` (2 mentions)
- `MONDO:0007915` (1 mention)
- `MONDO:1060195` (6 mentions)
- `HP:0001394` (1 mention)
- `GO:0002514` (1 mention)