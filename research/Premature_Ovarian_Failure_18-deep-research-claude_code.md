---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T06:11:25.035790'
end_time: '2026-12-05T06:17:21.831962'
duration_seconds: 356.8
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Premature Ovarian Failure 18
  mondo_id: MONDO:0030939
  category: Mendelian
  causal_genes: C14orf39
  omim_id: OMIM:619203
  synonyms: POF18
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
  - claude-haiku-5-5
  - claude-opus-5-5
  web_search_requests: 11
  num_turns: 20
  total_cost_usd: 0.9893205549999999
  session_id: b6b10abe-aefd-43ee-b0b5-234d8ddc527d
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 33
  retrieval_calls: 31
  assistant_text_blocks: 3
citation_count: 25
reference_validation:
  total_references: 21
  verified: 20
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.048
  quotes_checked: 5
  quotes_valid: 4
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:33508233
  relevance_assessed: 20
  on_topic: 13
  unresolved_references:
  - DOI:10.1126/sciadv.abb1660&resultType=core&format=json
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 37
  verified: 30
  not_found: 0
  obsolete: 0
  unverifiable: 7
  confabulation_rate: 0.0
  labels_checked: 8
  labels_matching: 1
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0030939
    reported_labels:
    - MONDO
    ontology_label: premature ovarian failure 18
  - term_id: CL:0000023
    reported_labels:
    - Suggested CL terms:** oocyte
    - Cells:** oocytes
    ontology_label: oocyte
  - term_id: UBERON:0000995
    reported_labels:
    - Secondary organs:** uterus
    ontology_label: uterus
  labels_variant: 4
  unresolvable_prefixes:
  - EXT_ID
  - OMIM
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Premature Ovarian Failure 18
- **MONDO ID:** MONDO:0030939 (if available)
- **Causal gene(s):** C14orf39
- **OMIM:** OMIM:619203
- **Synonyms:** POF18
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Premature Ovarian Failure 18** covering all of the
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

I'm pulling the remaining primary-source details (Hou et al. 2022 variants, ClinVar, gnomAD) before I write the report.

**Note on quoting:** These pages are non-preapproved sources, so I can't reproduce the abstracts verbatim. Quotes are limited to 125 characters, and everything else is paraphrased. Titles are paraphrased too. The exact text is at the URLs below.

## 1) Records from the first query

**PMID 34718620** (read in full)
- DOI: 10.1210/clinem/dgab777
- Journal: J Clin Endocrinol Metab, 2022 (vol 107, issue 3, pp 724-734)
- Title: "Variations of C14ORF39 and SYCE1 Identified in Idiopathic Premature Ovarian Insufficiency and Nonobstructive Azoospermia." (quoted, under 125 characters)
- Abstract (paraphrased): The authors ran exome sequencing on 1,030 sporadic POI patients and 400 sporadic NOA patients. They found two homozygous C14ORF39 variants in POI and two recessive SYCE1 variants in NOA, and confirmed them by Sanger sequencing. Functional work showed the C14ORF39 variants speed up protein degradation. The SYCE1 variants disrupt binding to SYCP1 or C14ORF39. Both affect synaptonemal complex assembly and meiosis.
- Variant nomenclature: the abstract writes the gene as "C14ORF39" in uppercase. It gives no c.-level HGVS notation.

**PMID 33508233** (partly read)
- DOI: 10.1016/j.ajhg.2021.01.010
- Journal: Am J Hum Genet, 2021 (vol 108, issue 2, pp 324-336)
- Title: paraphrased as a study of homozygous C14orf39/SIX6OS1 mutations causing NOA and POI in humans.
- The verbatim text I got stops partway through the abstract. The abstract names three homozygous variants: a frameshift, c.204_205del (p.His68Glnfs*2), in a consanguineous Pakistani family; and a nonsense variant, c.958G>T (p.Glu320*), plus a splice variant, c.1180-3C>G, in two Chinese men. I can't give you the full abstract from the verbatim text.

**PMID 32917591** (read in full)
- DOI: 10.1126/sciadv.abb1660
- Journal: Sci Adv, 2020 (vol 6, issue 36)
- Title: paraphrased as a study of SYCE1-SIX6OS1 multivalent interactions that are disrupted in human infertility.
- Abstract (paraphrased): mouse genetics and biochemistry show SYCE1 binds SIX6OS1 in two separate interfaces. Two SYCE1 mutations linked to human infertility each disrupt one interface. Mice carrying both changes are infertile because chromosome synapsis fails.

**PMID 27796301** (summary only, not verbatim)
- DOI: 10.1038/ncomms13298
- Journal: Nat Commun, 2016
- The model-extracted summary gives the title as C14ORF39/SIX6OS1 as a synaptonemal complex constituent essential for mouse fertility. Per that summary, the abstract reports that SIX6OS1 interacts with SYCE1 and that SIX6OS1-null mice are infertile. I did not see the abstract text itself.

## 2) Records from the second query (hitCount 226; page 1 of 60)

I read about 45 records verbatim before the page was cut off. Titles are paraphrased.

| PMID | Year | Journal | Topic (paraphrased) |
|---|---|---|---|
| 43124194 | 2026 | Sci Adv | SIX6OS1 in mouse synapsis and crossover designation |
| 42059593 | 2026 | Biol Reprod | synaptonemal complex review |
| 41879670 | 2026 | J Cell Biol | synaptonemal complex structure review |
| 40815662 | 2025 | Sci Adv | meiosis from human iPSCs |
| 43022385 | 2026 | iScience | MEIOB and synaptonemal complex |
| 39520542 | 2024 | Cell Mol Life Sci | BCAS2 and hnRNPH1 splicing in meiosis |
| 41565805 | 2026 | Nature | common variation in meiosis genes |
| 42913001 | 2026 | Sci Adv | Nematostella synaptonemal complex |
| 35803236 | 2022 | Am J Hum Genet | erratum for 33508233 |
| 42258546 | 2026 | Nucleic Acids Res | SHOC1 XPF-like domain |
| 42381596 | 2026 | Adv Sci | eEF1G in spermatocyte meiosis |
| 35305148 | 2022 | Mol Genet Genomics | C14orf39 variant in azoospermia family |
| 33508233 | 2021 | Am J Hum Genet | C14orf39 in NOA and POI (see above) |
| 39354046 | 2024 | Sci Rep | codeine GWAS (unrelated) |
| 36882745 | 2023 | BMC Biol | SRSF1 and primordial follicles |
| PPR1001229 | 2025 | medRxiv (preprint) | meiosis genes and recombination |
| 41254312 | 2025 | Nat Plants | Arabidopsis SCEP3 |
| 35342360 | 2022 | Int J Biol Sci | review of synaptonemal complex genes in human infertility |
| 41339899 | 2025 | Reprod Biol Endocrinol | NOA genetics review |
| IND608695343 | 2024 | Cell Mol Life Sci | duplicate record of 39520542 |
| 41212323 | 2025 | Chromosoma | Drosophila corolla |
| 41109371 | 2025 | Int J Biol Macromol | chicken primordial follicles |
| PPR464854 | 2022 | bioRxiv (preprint) | SYCE3 maturation |
| 40969372 | 2025 | Front Endocrinol | NADH and oocyte maturation |
| 40579437 | 2025 | Nat Plants | Arabidopsis SCEP3 |
| PPR944349 | 2024 | Research Square (preprint) | Arabidopsis SCEP3 |
| PPR111722 | 2020 | bioRxiv (preprint) | SYCE1-SIX6OS1 (preprint of 32917591) |
| 37862414 | 2023 | Sci Adv | SYCP1 head-to-head assembly |
| 37612290 | 2023 | Cell Discov | C12orf40/REDIC1 |
| 42578367 | 2026 | Nucleic Acids Res | Sam68 and Polq |
| 37116210 | 2023 | Mol Biol Evol | blue tit germline chromosome |
| 42631111 | 2026 | Hum Mutat | TDRD12 and EXD1 in male infertility |
| 40936058 | 2025 | J Assist Reprod Genet | genetics of DOR and POI (see below) |
| 37430352 | 2023 | J Ovarian Res | DNA double-strand break variants in POI |
| PPR113222 | 2020 | bioRxiv (preprint) | synaptonemal complex architecture |
| 36635604 | 2023 | Nat Struct Mol Biol | SYCP1 and SYCE3 |
| 36689258 | 2023 | J Obstet Gynaecol | vulval carcinoma biomarkers |
| 38865271 | 2024 | PNAS | RNF212B crossover designation |
| 40911633 | 2025 | PLoS Genet | syce2 and sycp1 zebrafish |
| 27796301 | 2016 | Nat Commun | C14ORF39/SIX6OS1 in mouse fertility |
| 41782385 | 2026 | Adv Sci | ZSL in polyploid meiosis |
| PPR71767 | 2019 | bioRxiv (preprint) | SYCE3 self-assembly model |
| 35742973 | 2022 | Int J Mol Sci | MSH5 loss-of-function in NOA |
| 39841849 | 2025 | Sci Adv | synaptonemal complex architecture |

The rest of the page (about 15 records) came only from the model summary of the cut-off tail, so I can't verify them. They include 36373164 (2023, Clin Genet, verified below), 34718620 (2022, JCEM), 36740861 (2023, Cell Cycle, spermatogenic arrest variants; gene not verified), and 35718780 (2022, BMC Med Genomics, SYCE1 copy-number variants). Two more are reported but not verified: 37443752 (2023, Cells, SC in human disease) and 40804371 (2025, BMC Genomics, chicken spermatogenesis).

The 60-record page has more results. The next page is at `nextPageUrl` in the response, and I did not fetch it.

## Qualifying records (2022-2026, human, C14orf39/SIX6OS1 variant, infertility)

I checked abstracts for these three, excluding 34718620 and 33508233:

**PMID 35305148** (2022, Mol Genet Genomics; DOI 10.1007/s00438-022-01876-4)
- Title: paraphrased as an in silico analysis of a novel C14orf39 variant found by exome sequencing in a Pakistani family with azoospermia. The title is quoted as "c.7G > A" in its original form.
- Abstract (paraphrased): a consanguineous family with two NOA patients. Exome sequencing found a novel homozygous C14orf39 variant, c.7G > A (p.D3N). In silico analysis predicts reduced protein stability. The authors conclude that C14orf39 homozygous mutations cause NOA.

**PMID 36373164** (2023, Clin Genet; DOI 10.1111/cge.14267)
- Title: paraphrased as genetic screening in patients with ovarian dysfunction.
- Abstract (paraphrased): exome sequencing of 124 patients with ovarian dysfunction identified variants in five genes, including C14orf39. Eight variants were found across six families. A genetic diagnosis was made in about 5.0% (6/124) of cases.

**PMID 40936058** (2025, J Assist Reprod Genet; DOI 10.1007/s10815-025-03663-7)
- Title: paraphrased as genetic variants in diminished ovarian reserve and POI, with implications for assisted reproduction.
- Abstract (paraphrased): exome sequencing of 55 infertile women. Variants in 15 genes were found in 20 of them, and C14orf39 is listed among the meiosis genes. The abstract links meiotic variants to poorer ART outcomes.

**Excluded:**
- 35803236 (2022) is an erratum of 33508233, so it is excluded with that paper.
- 35342360 (2022) is a review. Its abstract doesn't name C14orf39 or report patient-level C14orf39 variants.

## URLs read
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:34718620%20OR%20EXT_ID:33508233%20OR%20EXT_ID:27796301%20OR%20DOI:10.1126/sciadv.abb1660&resultType=core&format=json (truncated, plus a model summary for the tail)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22SIX6OS1%22%20OR%20%22C14orf39%22&format=json&pageSize=60 (truncated, plus a model summary for the tail)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:35305148&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:36373164&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:40936058&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:35342360&resultType=core&format=json

# Premature Ovarian Failure 18 (POF18; OMIM 619203): research report for a disease knowledge base entry

**Scope:** This report covers the disease defined by OMIM 619203 and caused by biallelic variants in the gene **C14orf39** (also called **SIX6OS1**; chromosome 14q23.1). The MONDO ID MONDO:0030939 comes from the request. No page I retrieved names that MONDO ID, so it should be checked in the MONDO browser.

**How the evidence was gathered:**
- PubMed pages returned a bot-check, so abstracts came from Europe PMC, PMC full text and database mirrors.
- Abstract quotes are limited to text I could retrieve word for word. Where only a paraphrase was available, the text says so.
- Some clinical values from Fan et al. 2021 came from a summary of the full text, not the verbatim page. They are marked **[summary-derived]**.
- Each claim is tagged by evidence type: human clinical, mouse, in vitro or database.

---

## 1. Disease information

**Overview.** POF18 is a rare autosomal recessive form of primary ovarian insufficiency (POI). It is caused by homozygous or compound heterozygous variants in C14orf39/SIX6OS1, which encodes a protein in the central element of the synaptonemal complex (SC) (Disease Ontology DOID:0112269, via MGI: https://www.informatics.jax.org/disease/OMIM:619203; https://disease-ontology.org/term/DOID:0112269/owl).
- Disease Ontology defines it as POI "characterized by irregular menstrual cycles and cessation of menstruation in the third decade of life."
- MedGen (C5543095) adds that "the uterus is small; ovaries may be small or rudimentary, and do not show follicular activity" (https://git.lsit.ucsb.edu/publicdata/nih-gov/src/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/medgen/C5543095/index.html).
- The same gene causes spermatogenic failure 52 (SPGF52, OMIM 619202) in men (NCBI Gene: https://www.ncbi.nlm.nih.gov/gene/317761).

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| OMIM (phenotype) | 619203 | Retrieved |
| OMIM (gene) | 617307 | Retrieved via PanelApp Australia: https://panelapp-aus.org/panels/3166/gene/C14orf39/ |
| MONDO | MONDO:0030939 | From the request; not confirmed |
| Disease Ontology | DOID:0112269 ("primary ovarian insufficiency 18") | Retrieved |
| MedGen | C5543095 | Retrieved |
| ICD-10 | E28.3, primary ovarian failure (parent code; no specific code exists) | https://gesund.bund.de/en/icd-code-suche/e28-3 |
| Orphanet | No gene-specific entry found. MedGen cross-references the general premature ovarian failure concept to ORPHA:619 and MONDO:0005387 | https://ncbi.nlm.nih.gov/medgen/C0085215 |
| ICD-11 and MeSH | Only the generic concept (MeSH "Primary Ovarian Insufficiency") exists; no specific code was retrieved | — |
| LOVD disease | #06898 | https://databases.lovd.nl/shared/diseases/06898 |

**Synonyms:** POF18; primary ovarian insufficiency 18 (POI18); ovarian failure, premature, type 18.

**Data source type:** All information comes from aggregated, literature-based resources (OMIM, DO, MedGen, PanelApp, LOVD) and a few published case reports. No EHR-derived data exist.

---

## 2. Etiology

**Causal factors (genetic).** Biallelic loss-of-function variants in C14orf39/SIX6OS1 cause the disease.
- The defining paper is Fan et al. 2021 (PMID 33508233; DOI 10.1016/j.ajhg.2021.01.010; https://pmc.ncbi.nlm.nih.gov/articles/PMC7895996). The authors report: "we identified three homozygous mutations in the SC coding gene C14orf39/SIX6OS1."
- Hou et al. 2022 (PMID 34718620; DOI 10.1210/clinem/dgab777; J Clin Endocrinol Metab 107(3):724–734) screened 1,030 women with sporadic POI. They found **two homozygous C14ORF39 variants**, and these variants "significantly accelerated the protein degradation" (abstract wording as returned by search).

**Genetic risk factors**
- **Causal genotype:** biallelic pathogenic C14orf39 variants (Section 4).
- **Consanguinity:** the first POF18 family (Pakistani PK-INF-543) is consanguineous (PMID 33508233).
- **Common variation:** a heterozygous missense variant, c.1570C>T (p.Leu524Phe; rs1254319), has been linked to higher recombination rates in Icelandic women but not men. This is reported in the introduction to Fan et al. 2021 and noted as a conserved residue in Gómez-H et al. 2016 (PMID 27796301). No link to POI risk has been shown.
- **Not found:** susceptibility loci from the GWAS Catalog or modifier genes.

**Environmental risk factors:** None are known. This is a monogenic disorder.

**Protective factors:** None identified, genetic or environmental.

**Gene–environment interactions:** None reported. I found no CTD entries specific to this disease.

---

## 3. Phenotypes

Only a few affected women have been described: one Pakistani woman (Fan 2021) and two sporadic Chinese women (Hou 2022). One further C14orf39 case appears in a 124-patient ovarian dysfunction cohort (PMID 36373164), but its phenotype details were not retrieved. Frequencies are therefore given as n/N of reported cases.

| Phenotype | Type | HPO suggestion | Onset, severity and frequency | Source |
|---|---|---|---|---|
| Premature ovarian insufficiency | Clinical sign | HP:0008209 Premature ovarian insufficiency | Third decade; severe; all reported females | PMID 33508233, 34718620; DO |
| Secondary amenorrhea (from age 24 in the index case) | Symptom | HP:0000869 Secondary amenorrhea | Young adult; 1/1 detailed case | PMID 33508233 [summary-derived] |
| Irregular menstrual cycles before amenorrhea | Symptom | HP:0000858 Irregular menstruation | Before cessation | DO definition; PMID 33508233 [summary-derived] |
| Raised FSH (49.06 mIU/mL; reference 1.4–9.9) | Lab | HP:0008232 Elevated circulating follicle stimulating hormone level | 1/1 | PMID 33508233 [summary-derived] |
| Raised LH (47.69 mIU/mL; reference 1.7–15) | Lab | HP:0011969 Elevated circulating luteinizing hormone level | 1/1 | PMID 33508233 [summary-derived] |
| Very low AMH (0.021 ng/mL; reference 0.9–9.5) | Lab | HP:0031864 Decreased anti-Mullerian hormone level (verify term) | 1/1 | PMID 33508233 [summary-derived] |
| Small or rudimentary ovaries (left about 1 mL; right not visible) | Imaging sign | HP:0008724 Hypoplastic ovary; HP:0010463 Aplasia of the ovary (right) | 1/1 | PMID 33508233 [summary-derived]; MedGen |
| No follicular activity | Imaging or pathology | HP:0000141 Amenorrhea (context); "ovarian follicle absent" | MedGen | MedGen C5543095 |
| Small uterus (5.5 × 2.1 cm) | Imaging sign | HP:0000013 Hypoplasia of the uterus | 1/1 | PMID 33508233 [summary-derived]; MedGen |
| Infertility | Clinical | HP:0000789 Infertility | All | PMID 33508233 |
| Normal karyotype (46,XX) | Lab | — | 1/1 | PMID 33508233 [summary-derived] |

**Male relatives (SPGF52, same genotype):** non-obstructive azoospermia (HP:0011961) with meiotic arrest at the spermatocyte stage. Testosterone was normal [summary-derived] (PMID 33508233).

**Quality of life:** No disease-specific data exist. General POI causes infertility, symptoms of oestrogen deficiency, and psychological burden. No EQ-5D or SF-36 data specific to POF18 were found.

---

## 4. Genetic and molecular information

**Causal gene**
- C14orf39 (SIX6OS1, "SIX6 opposite strand transcript 1"), chromosome 14q23.1.
- NCBI Gene 317761; OMIM *617307; RefSeq NM_174978.3.
- Its HGNC ID was not retrieved this session.
- The human protein is 574 amino acids (about 70 kDa). It has a conserved, helical N-terminal region (residues 1–261) containing a short coiled-coil, and a largely disordered C-terminus with four conserved S/TP CDK sites (Gómez-H et al. 2016, PMID 27796301; DOI 10.1038/ncomms13298).
- The gene "appeared firstly in the genomes of cartilaginous fish" (PMID 27796301).

**Reported pathogenic variants (all germline, biallelic)**

| Variant (NM_174978.3) | Type | Phenotype or individuals | ClinVar and population data | Source |
|---|---|---|---|---|
| c.204_205del, p.(His68Glnfs*2) | Frameshift, predicted NMD | Homozygous. Pakistani consanguineous family: 1 woman with POI (IV-5) and 2 brothers with NOA | ClinVar 992822, Pathogenic (0 stars, OMIM literature-only). gnomAD AF about 1.38×10⁻⁶ (2/1,445,038 alleles), no homozygotes (https://genebe.net/variant/hg38/14-60483718-CTA-C). On older NM_174978.2 numbering this is c.203_204del (LOVD) | PMID 33508233 |
| c.958G>T, p.(Glu320*) | Nonsense | Homozygous; Chinese man with NOA | LOVD #0000714904 | PMID 33508233 |
| c.1180-3C>G | Splice-region | Homozygous; Chinese man with NOA | LOVD #0000714905 | PMID 33508233 |
| c.7G>A, p.(Asp3Asn) | Missense | Homozygous; Pakistani family with 2 NOA cases | In silico reduced stability (VUS-level evidence) | PMID 35305148 |
| Two homozygous C14ORF39 variants (HGVS not retrieved) | — | Sporadic Chinese women with POI | Accelerated protein degradation | PMID 34718620 |

ClinVar Miner lists four pathogenic C14orf39 variants (https://clinvarminer.genetics.utah.edu/variants-by-gene/C14orf39/significance/pathogenic). For ACMG classification, truncating alleles meet PVS1 if they undergo NMD. In testis from the frameshift carrier, C14ORF39 mRNA was 56.4% of control [summary-derived].

**Functional consequence: loss of function**
- Fan 2021 abstract: "Mutations in C14orf39 resulted in truncated proteins that retained SYCE1 binding" but showed "impaired polycomplex formation" with SYCE1. This was shown in vitro by yeast two-hybrid and in COS-7 cells.
- Fan 2021 abstract: "the affected familial males with the C14orf39 frameshift mutation displayed complete asynapsis," whereas the nonsense and splice carriers "showed incomplete synapsis."
- This suggests a genotype-dependent severity spectrum. It is based on human testis cytology.

**Curation status**
- PanelApp Australia: Green (biallelic).
- Genomics England PanelApp (POI panel): initially Amber, later updated with supporting publications (https://panelapp.genomicsengland.co.uk/panels/155/gene/C14orf39).

**Not found:** modifier genes, epigenetic information, or recurrent chromosomal abnormalities (e.g., in DECIPHER) specific to POF18.

---

## 5. Environmental information

None applies. No toxin, lifestyle or infectious triggers are known. The general POI literature lists chemotherapy, radiation and autoimmunity as causes; these are part of the differential diagnosis, not modifiers of POF18.

---

## 6. Mechanism and pathophysiology

**Ordered causal chain**
1. **Biallelic C14orf39 loss-of-function variants** (frameshift, nonsense, splice, or destabilizing missense) **lead to** absent or truncated SIX6OS1 protein. Truncating alleles cause partial NMD and protein instability (PMID 33508233, human testis; PMID 34718620, in vitro accelerated degradation).
2. **Loss of SIX6OS1 results in** failure of its multivalent interaction with **SYCE1**.
   - The SIX6OS1 N-terminus normally binds and remodels the SYCE1 dimer into a 1:1 complex, and downstream sequences form a second interface. Sánchez-Sáez et al. 2020 (PMID 32917591; DOI 10.1126/sciadv.abb1660) report: "The N terminus of SIX6OS1 binds and disrupts SYCE1's core dimeric structure to form a 1:1 complex, while their downstream sequences provide a distinct second interface" (wording as returned by search).
   - Patient truncations keep SYCE1 binding but cannot form polycomplexes with it (PMID 33508233, in vitro).
3. **This failure leads to** central element proteins not loading onto chromosome axes.
   - In Six6os1⁻/⁻ meiocytes, SYCE1, SYCE3, SYCE2 and TEX12 are absent from the axes, and SYCP1 signal falls by 79% in oocytes and 94% in spermatocytes.
   - Axial elements (SYCP3) and cohesins are preserved (PMID 27796301, mouse).
4. **This results in** failed synapsis of homologous chromosomes at meiotic prophase I. In mouse oocytes, 79% of cells were completely unaligned (PMID 27796301).
5. **Failed synapsis leads to** unrepaired programmed double-strand breaks.
   - γH2AX persists, and RAD51, RPA and MSH4 stay on the axes. "DSBs are generated in Six6os1-/- meiocytes but are not properly repaired" (PMID 27796301).
6. **This results in** no crossovers. MLH1 foci are absent, and cells show 40 univalents instead of 20 bivalents (PMID 27796301, mouse).
7. **This leads to** arrest at a pachytene-like stage, which triggers meiotic checkpoint-mediated elimination of oocytes. The checkpoint step is inferred from the general meiotic-surveillance literature; apoptosis was shown directly only in spermatocytes.
8. **Fetal oocyte loss results in** a depleted primordial follicle pool. Mutant mouse ovaries are "already depleted of follicles" by 6 days postpartum, with "severe ovarian dysgenesis" (PMID 27796301). In the patient-analogous mouse, "no follicles were found … at each age examined" (PMID 33508233).
9. **The absent follicle pool leads to** low AMH and oestradiol and loss of negative feedback. This produces raised FSH and LH, then amenorrhea, a small uterus (oestrogen deficiency, inferred), and infertility in the patient.
   - **Branch:** the human index patient had menses until age 24, which implies some residual follicles in humans. This differs from the complete perinatal loss in null mice. One possibility is a residual or hypomorphic effect of the human alleles, as seen in the incomplete synapsis of other genotypes; this remains a hypothesis.
   - **Branch (male):** the same steps 1–7 cause spermatocyte apoptosis and non-obstructive azoospermia (SPGF52).

**Checklist summary**
- **Pathways:** meiotic synapsis and homologous recombination (Reactome "Meiotic synapsis"; KEGG has no specific pathway).
- **Suggested GO terms:**
  - Biological process: synaptonemal complex assembly (GO:0007130); homologous chromosome pairing at meiosis (GO:0007129); reciprocal meiotic recombination (GO:0007131); female meiosis I (GO:0007144); oogenesis (GO:0048477); spermatogenesis (GO:0007283).
  - Cellular component: central element (GO:0000801); synaptonemal complex (GO:0000795).
- **Protein dysfunction:** loss of function. The protein homodimerizes, and SYCE1 binds residues 1–286 (PMID 27796301).
- **Expression:** most abundant in testis, consistent with GTEx (PMID 27796301).
- **Immune, metabolic and epigenetic involvement:** none reported.
- **Omics, single-cell and CRISPR screens:** no disease-specific datasets found.
- **Suggested CL terms:** oocyte (CL:0000023); primary oocyte (CL:0000654); primary spermatocyte (CL:0000656).
- **Recent mouse work:** a 2026 Sci Adv paper studies SIX6OS1 in synapsis and crossover designation (PMID 43124194). I saw only the title, not the content.

---

## 7. Anatomical structures affected

- **Primary organ:** ovary (UBERON:0000992). Ovaries are small, rudimentary or absent on imaging, bilaterally but asymmetrically.
- **Secondary organs:** uterus (UBERON:0000995) is hypoplastic. The hypothalamic–pituitary axis shows compensatory gonadotropin rise.
- **Body systems:** reproductive and endocrine.
- **Tissue:** ovarian follicle (UBERON:0001305) and ovarian stroma. Mouse ovaries showed "a lack of oocytes and a dense stroma" (PMID 27796301).
- **Cells:** oocytes (CL:0000023) in fetal meiotic prophase. In males, spermatocytes (CL:0000656).
- **Subcellular:** nucleus and meiotic chromosomes, specifically the synaptonemal complex central element (GO:0000801) and the lateral elements of synapsed axes.
- **Lateralization:** bilateral.

---

## 8. Temporal development

- **Onset:** the primary lesion is prenatal, because oocyte meiotic prophase occurs in the fetal ovary (mouse data; human timing inferred). Clinical onset is in young adulthood: amenorrhea at 24 in the index case, and "cessation of menstruation in the third decade" (DO).
- **Onset pattern:** insidious. Irregular cycles precede amenorrhea.
- **Progression:** the follicle reserve declines steadily to permanent ovarian failure. No staging system exists.
- **Course:** chronic and lifelong. No spontaneous remission has been reported.
- **Critical period:** fertility preservation would only be possible before the reserve is exhausted. Its feasibility in POF18 is unknown.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (OMIM, LOVD, PanelApp).
- **Penetrance:** in the sole reported family, all homozygotes were affected (1 woman, 2 men). Data are too few to estimate penetrance.
- **Expressivity:** severity may depend on the allele (complete versus incomplete synapsis in males; PMID 33508233).
- **Anticipation and mosaicism:** none reported. Anticipation would not be expected for these variant types.
- **Consanguinity:** important in the Pakistani family (PMID 33508233, 35305148).
- **Prevalence:** unknown, ultrapathogenic-variant rarity aside; the frameshift has gnomAD AF 1.38×10⁻⁶.
  - In the Hou cohort, 2 of 1,030 women with POI had homozygous C14ORF39 variants (about 0.2%; PMID 34718620).
  - In a 124-patient ovarian dysfunction exome cohort, C14orf39 was among five genes yielding diagnoses, with an overall diagnostic rate of 6/124 (PMID 36373164).
  - C14orf39 is also listed among meiosis genes with variants in a 55-woman cohort with diminished ovarian reserve or POI (PMID 40936058).
- **Reported populations:** Pakistani and Han Chinese.
- **Sex:** the ovarian phenotype affects only females by definition. Males with the same genotype have azoospermia.
- **Carrier frequency:** not established.

---

## 10. Diagnostics

**Laboratory tests**
- FSH above the POI threshold (ESHRE criterion: >25 IU/L on two occasions; this criterion was not retrieved this session).
- Raised LH, low oestradiol, and very low or undetectable AMH.
- Karyotype 46,XX.

**Imaging:** pelvic ultrasound shows small or non-visualized ovaries without follicles and a small uterus (PMID 33508233 [summary-derived]; MedGen).

**Genetic testing**
- Exome sequencing found every reported case (PMID 33508233, 34718620, 36373164).
- Multigene POI panels include C14orf39, including the PanelApp Australia and Genomics England POI panels and the NCBI GTR listing (https://ncbi.nlm.nih.gov/gtr/genes/317761).
- Karyotype and FMR1 premutation testing are recommended first to exclude the more common causes.
- CMA can detect deletions. Splice-region variants such as c.1180-3C>G may need RNA studies.

**Differential diagnosis**
- Turner syndrome and X-chromosome abnormalities (karyotype).
- FMR1 premutation (POF1).
- Other monogenic POI genes: SYCE1 (POF12), STAG3, MCM8/9, NOBOX, FIGLA, NR5A1, among others.
- Autoimmune oophoritis (adrenal and thyroid antibodies).
- Iatrogenic causes (chemotherapy or radiation).
- Galactosemia.

**Screening:** no population or newborn screening. Cascade carrier testing of relatives is possible once the familial variants are known.

---

## 11. Outcome and prognosis

- **Survival:** no effect on lifespan has been reported for POF18 specifically.
- **Morbidity:** permanent infertility and lifelong oestrogen deficiency. For untreated POI in general, the risks are osteoporosis, cardiovascular disease and urogenital atrophy; these are general POI risks, not POF18-specific data.
- **Recovery:** ovarian function is not expected to recover, because the follicle pool is depleted.
- **Prognostic factors and biomarkers:** none established. AMH and antral follicle count reflect remaining reserve.

---

## 12. Treatment

No POF18-specific therapy, trials or pharmacogenomics exist. Management follows general POI care; no specific guideline was retrieved this session.
- **Hormone replacement therapy** (oestradiol plus progestogen; NCIT terms "Hormone Replacement Therapy" and "Estrogen Replacement Therapy") until the usual age of menopause, for bone, heart and urogenital health. Oestradiol is CHEBI:16469.
- **Puberty induction:** applies only if onset is before puberty, which has not been reported.
- **Fertility:** oocyte donation with IVF (NCIT "In Vitro Fertilization"; "Oocyte Donation"). Own-oocyte IVF is unlikely to work, given absent follicles in the mouse model and the patient.
- **Supportive care:** bone health (calcium and vitamin D; DXA monitoring), psychological support, and genetic counselling.
- **Experimental:** in-vitro activation and stem-cell therapies are being studied for POI generally. No NCT trials target C14orf39.

---

## 13. Prevention

- **Primary prevention:** not possible beyond reproductive genetic options.
- **Genetic counselling:** recurrence risk is 25% for each pregnancy of carrier parents. Options include carrier testing of relatives, especially in consanguineous families, preimplantation genetic testing, and prenatal diagnosis once the familial variants are known.
- **Secondary prevention:** an early molecular diagnosis in sisters of affected individuals could allow counselling about fertility preservation. Its effectiveness is unproven.
- **Tertiary prevention:** HRT to prevent osteoporosis and cardiovascular complications.
- **Vaccination, public health or environmental measures:** not applicable.

---

## 14. Other species and natural disease

- **Orthologs:** present from cartilaginous fish to mammals (PMID 27796301). Mouse *Six6os1* is NCBI Taxon 10090; its Gene ID was not retrieved.
- **Natural disease:** no OMIA entry or naturally occurring animal disease was found.
- **Conservation:** CE components differ widely across eukaryotes. Plant SCEP3 papers (e.g., Arabidopsis, PMID 41254312) appeared in the literature search, but no direct SIX6OS1 ortholog relationship has been shown here.
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

| Model | Allele | Phenotype | Source |
|---|---|---|---|
| *Six6os1*⁻/⁻ mouse | CRISPR/Cas9, 124-bp deletion in exons 2–3, null | Females: follicles depleted by 6 dpp, "severe ovarian dysgenesis," "severe premature ovarian failure." Males: testes about 30% of normal size, stage IV arrest, azoospermia. Both sexes: asynapsis, no CE loading, unrepaired DSBs, no MLH1 foci | PMID 27796301 |
| Patient-analogous *Six6os1* mutant mouse | CRISPR/Cas9; 4-bp deletion c.907_910del, p.Asn303Serfs*9 ("ΔC") [allele details summary-derived] | No follicles at any age examined. Serum AMH 0.22 vs 28.57 ng/mL in wild type. Male NOA. "The phenotypes of NOA and POI in affected individuals were well recapitulated by Six6os1 mutant mice" | PMID 33508233 |
| *Six6os1* N-terminal deletion mouse; *Syce1* POF-mutation mouse | Targeted | Infertile, with failed synapsis; maps the two SYCE1–SIX6OS1 interfaces | PMID 32917591 |
| In vitro systems | Yeast two-hybrid; COS-7 co-expression; recombinant protein biophysics | Show SYCE1 binding and loss of polycomplex formation | PMID 33508233, 27796301, 32917591 |

**How well the models match the human disease:** the mice reproduce infertility, follicle absence and low AMH. Null mice lose follicles perinatally, whereas the human index case menstruated until age 24, so the time course differs. Mice also do not model long-term oestrogen-deficiency complications.

**Resources:** MGI (OMIM:619203 disease page: https://www.informatics.jax.org/disease/OMIM:619203). IMPC, MMRRC and other line repositories were not checked.

---

## Key evidence

| PMID | Type | Key finding |
|---|---|---|
| 33508233 (Fan 2021, AJHG) | Human, mouse, in vitro | Defining paper for POF18: homozygous c.204_205del in a consanguineous family (POI and NOA); mouse recapitulation. Erratum: PMID 35803236 |
| 34718620 (Hou 2022, JCEM) | Human, in vitro | Two homozygous C14ORF39 variants in 1,030 women with sporadic POI; accelerated protein degradation |
| 27796301 (Gómez-H 2016, Nat Commun) | Mouse, in vitro | SIX6OS1 is an SC central element protein; null mice infertile, with premature ovarian failure |
| 32917591 (Sánchez-Sáez 2020, Sci Adv) | Structural, mouse | Two SYCE1–SIX6OS1 interfaces, both needed for synapsis |
| 35305148 (2022, Mol Genet Genomics) | Human | Homozygous p.Asp3Asn in a Pakistani NOA family |
| 36373164 (2023, Clin Genet) | Human cohort | C14orf39 among the diagnostic genes in 124 women with ovarian dysfunction |
| 40936058 (2025, J Assist Reprod Genet) | Human cohort | C14orf39 among meiosis genes with variants in DOR/POI; linked to poorer ART outcomes |

## Evidence gaps

- Fewer than 5 affected women have been reported, so frequencies, natural history and treatment response are not established.
- Not retrieved this session: HGVS nomenclature for the Hou 2022 variants; the HGNC ID; Orphanet and ICD-11 codes; confirmation of the MONDO ID.

**Sources:** [PMC7895996](https://pmc.ncbi.nlm.nih.gov/articles/PMC7895996) · [PMC5095591](https://pmc.ncbi.nlm.nih.gov/articles/PMC5095591/) · [PMC7467691](https://pmc.ncbi.nlm.nih.gov/articles/PMC7467691) · [MGI OMIM:619203](https://www.informatics.jax.org/disease/OMIM:619203) · [Disease Ontology DOID:0112269](https://disease-ontology.org/term/DOID:0112269/owl) · [LOVD disease 06898](https://databases.lovd.nl/shared/diseases/06898) · [PanelApp Australia](https://panelapp-aus.org/panels/3166/gene/C14orf39/) · [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/155/gene/C14orf39) · [NCBI Gene 317761](https://www.ncbi.nlm.nih.gov/gene/317761) · [NCBI GTR](https://ncbi.nlm.nih.gov/gtr/genes/317761) · [GeneBe variant](https://genebe.net/variant/hg38/14-60483718-CTA-C) · [ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-gene/C14orf39/significance/pathogenic) · [LOVD c.958G>T](https://databases.lovd.nl/shared/variants/0000714904) · [LOVD c.1180-3C>G](https://databases.lovd.nl/shared/variants/0000714905) · [PubMed 34718620](https://www.pubmed.gov/34718620/) · [MedGen C5543095 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/src/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/medgen/C5543095/index.html) · [MedGen C0085215](https://ncbi.nlm.nih.gov/medgen/C0085215) · [ICD-10 E28.3](https://gesund.bund.de/en/icd-code-suche/e28-3) · [Europe PMC REST API](https://www.ebi.ac.uk/europepmc/webservices/rest/search)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 20 |
| On topic | 13 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1126/sciadv.abb1660&resultType=core&format=json` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:33508233`: "no follicles were found … at each age examined"
  - closest text in source: "However, no follicles were found in the female Six6os1 mutant mice at each age examined (Figure 5D)"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 37 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 7 |
| Terms whose name was checked | 8 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0030939` (2 mentions) - the report calls it "MONDO"; MONDO calls it **premature ovarian failure 18**
- `CL:0000023` (2 mentions) - the report calls it "Suggested CL terms:** oocyte", "Cells:** oocytes"; CL calls it **oocyte**
- `UBERON:0000995` (1 mention) - the report calls it "Secondary organs:** uterus"; UBERON calls it **uterus**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0007130` (1 mention) - the report calls it "Biological process: synaptonemal complex assembly"; GO calls it **synaptonemal complex assembly**
- `GO:0000801` (2 mentions) - the report calls it "Cellular component: central element"; GO calls it **central element**
- `UBERON:0000992` (1 mention) - the report calls it "Primary organ:** ovary"; UBERON calls it **ovary**, and lists "animal ovary" among its other names
- `UBERON:0001305` (1 mention) - the report calls it "Tissue:** ovarian follicle"; UBERON calls it **ovarian follicle**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `CL:0000023` - called "Suggested CL terms:** oocyte", "Cells:** oocytes"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `EXT_ID`, `OMIM`, `ORPHA`.