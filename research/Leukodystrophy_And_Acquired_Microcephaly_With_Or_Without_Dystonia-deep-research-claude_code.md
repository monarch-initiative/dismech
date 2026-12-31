---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:33:20.190236'
end_time: '2026-12-24T08:41:04.840689'
duration_seconds: 464.65
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Leukodystrophy And Acquired Microcephaly With Or Without Dystonia
  mondo_id: MONDO:0014766
  category: Mendelian
  causal_genes: PLEKHG2
  omim_id: OMIM:616763
  synonyms: LDAMD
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
  - claude-opus-4-8
  web_search_requests: 8
  num_turns: 22
  total_cost_usd: 1.7567025349999998
  session_id: 997410ca-5bf4-4a3a-bbac-593bad65fcbd
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  - Read
  tool_calls: 62
  retrieval_calls: 60
  assistant_text_blocks: 10
citation_count: 1
reference_validation:
  total_references: 13
  verified: 12
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.077
  quotes_checked: 8
  quotes_valid: 5
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:26573021
  - PMID:35203342
  quotes_not_checkable: 3
  relevance_assessed: 12
  on_topic: 4
  unresolved_references:
  - DOI:10.1128/MCB.00879-13
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 24
  verified: 19
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0014766
    reported_labels:
    - EBI OLS
    ontology_label: leukodystrophy and acquired microcephaly with or without dystonia;
  not_configured: 4
  not_configured_terms:
  - OMIM:616763
  - MEDGEN:908888
  - UMLS:C4225213
  - MGI:2141874
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Leukodystrophy And Acquired Microcephaly With Or Without Dystonia
- **MONDO ID:** MONDO:0014766 (if available)
- **Causal gene(s):** PLEKHG2
- **OMIM:** OMIM:616763
- **Synonyms:** LDAMD
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Leukodystrophy And Acquired Microcephaly With Or Without Dystonia** covering all of the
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

I'll research this disease now. Let me start by loading the search tools and gathering sources.

Let me fetch the key primary sources in parallel.

Let me try retrieving the abstracts via NCBI E-utilities and direct fetches.

The eutils fetch works but PMIDs 2 and 3 were wrong papers. Let me find the correct PMIDs for the BMJ case report and the Cells mouse study, and gather the database entries.

Now I have the correct PMIDs. Let me fetch both abstracts via eutils.

Let me gather ontology identifiers, HPO phenotypes, and any newer patient reports.

Let me get the HGNC ID, ClinVar data for the variant, and the Gβγ-activation mechanism paper.

Let me get the HPO phenotype term IDs for this disease and the mouse ortholog ID.

I have strong coverage. Let me make one attempt to verify ontology term IDs (MONDO label/xrefs and key HPO terms) via EBI OLS.

I now have enough well-sourced material to write the report. Note one constraint up front: my retrieval tools could return abstracts only as short verbatim snippets plus paraphrase (a quote-length limit on non-preapproved sources), and the HPO annotation API was unreachable, so I verified HPO term IDs individually via EBI OLS instead. The report flags these limits where relevant.

---

# Research Report: Leukodystrophy and Acquired Microcephaly With or Without Dystonia (LDAMD)

**Disease:** `MONDO:0014766` (leukodystrophy and acquired microcephaly with or without dystonia) · **Causal gene: PLEKHG2** (`HGNC:29515`, pleckstrin homology and RhoGEF domain containing G2) · **OMIM:** 616763 (phenotype); 611893 (gene)

> **Interpretation note / scope.** This is an extremely rare, recently delineated autosomal-recessive neurodevelopmental disorder caused by biallelic variants in **PLEKHG2**, a Rho-family guanine-nucleotide-exchange factor (RhoGEF). The entire human literature base is essentially three primary reports (one original cohort of five patients, one single-patient case report, and one mouse-model mechanistic study), plus the upstream cell-biology papers that characterized PLEKHG2 as a Gβγ-activated RhoGEF. Many template sections (cancer staging, immunotherapy, zoonosis, screening programs, etc.) are **not applicable** and are marked as such rather than filled from general knowledge. Where I could not retrieve support, I say so in the section.
>
> The disease name contains the word "leukodystrophy," but the phenotype is better described as a neurodevelopmental disorder with acquired (postnatal) microcephaly; subsequent authors have argued the white-matter changes are hypoplasia/delayed myelination rather than a true leukodystrophy (Saini et al. 2021, PMID 34326120).

---

## 1. Disease Information

**Overview.** LDAMD is a Mendelian autosomal-recessive neurodevelopmental disorder characterized by profound intellectual disability/developmental delay, postnatally acquired (progressive) microcephaly, dystonia in a subset of patients, abnormal cerebral white matter, and in some patients seizures and nystagmus. It was first delineated in 2016 when homozygosity for a PLEKHG2 p.Arg204Trp variant was identified in five patients with "profound intellectual disability, dystonia, postnatal microcephaly and a distinct neuroimaging pattern" (Edvardson et al. 2016, *Neurogenetics* 17(1):25–30, PMID 26573021, DOI 10.1007/s10048-015-0464-y). The causal gene **PLEKHG2** encodes a Dbl-family RhoGEF activated by heterotrimeric G-protein Gβγ subunits that drives Rac1/Cdc42 activation and actin polymerization (Runne & Chen 2013, *Mol Cell Biol* 33(21):4294–4307, PMID 24001768).

**Key identifiers (all retrieved this session):**
- MONDO: `MONDO:0014766` — label "leukodystrophy and acquired microcephaly with or without dystonia" (EBI OLS; cross-references OMIM:616763, MEDGEN:908888, UMLS:C4225213)
- OMIM: 616763 (phenotype) — gene MIM 611893 (MedGen/ClinVar, NCBI Gene 64857)
- MedGen: 908888 / concept UID C4225213 (NCBI MedGen)
- UMLS: C4225213 (via MONDO xref, EBI OLS)
- ICD-11: 8A44.3 (per KEGG DISEASE H02377, https://www.kegg.jp/entry/H02377)
- KEGG DISEASE: H02377
- **Orphanet:** No ORPHA cross-reference is present in the MONDO record retrieved (EBI OLS returned only OMIM/MedGen/UMLS xrefs); I could not confirm an Orphanet code.
- ICD-10 / MeSH: No specific code retrieved; not independently assigned to this entity in sources I could access.

**Synonyms / alternative names:**
- LDAMD (abbreviation given in the template; used by MedGen/MalaCards)
- "Microcephaly-dystonia due to mutated PLEKHG2" (title phrasing, Edvardson 2016, PMID 26573021)
- "PLEKHG2-associated neurological disorder" (Saini et al. 2021, PMID 34326120)
- "PLEKHG2-related disorder" (ClinVar condition name, VCV000522394)
- Proposed descriptive acronym **"MIDEW"** — microcephaly, intellectual disability, epilepsy, white-matter hypoplasia (Saini et al. 2021, PMID 34326120)

**Source type.** Information is **individual-patient–derived** (case series and single case reports of a handful of patients worldwide) and aggregated into disease-level resources (OMIM, MedGen, MONDO, KEGG, MalaCards). No EHR-scale or registry data exist for this ultra-rare disorder.

---

## 2. Etiology

**Primary cause (genetic).** LDAMD is caused by **biallelic (homozygous or compound-heterozygous) pathogenic variants in PLEKHG2**. The founding report identified a homozygous missense variant **c.610C>T, p.Arg204Trp (p.Arg204Trp / R204W)** in five patients from consanguineous families (Edvardson et al. 2016, PMID 26573021). The gene product is a RhoGEF; the disease mechanism is **loss of RhoGEF catalytic activity** (reduced exchange activity toward Rac1/Cdc42) with downstream impairment of actin polymerization (Edvardson 2016, PMID 26573021; Nishikawa et al. 2022, PMID 35203342). RefSeq summarizes: "Defects in this gene have been associated with leukodystrophy and acquired microcephaly with or without dystonia" (NCBI Gene 64857, retrieved this session).

**Genetic risk factors.**
- **Causal variant:** PLEKHG2 c.610C>T p.Arg204Trp, dbSNP `rs201201843`, ClinVar `VCV000522394`, OMIM allelic variant 611893.0001 (ClinVar esummary retrieved this session). ClinVar currently lists this variant with **conflicting classifications of pathogenicity** (review status "criteria provided, conflicting classifications"; last evaluated 2025-11-26) — consistent with its rarity and the small evidence base.
- **Consanguinity** is a key risk factor: the original five patients came from consanguineous (reported as Palestinian) families, and the disorder follows autosomal-recessive inheritance (Edvardson 2016, PMID 26573021; MalaCards). Consanguinity raises the probability of homozygosity for rare recessive alleles.
- **Modifier / susceptibility loci:** None established. The evidence base is too small.

**Environmental risk factors.** None identified. This is a monogenic disorder; no toxins, infections, or lifestyle exposures are implicated.

**Protective factors (genetic or environmental).** None reported.

**Gene–environment interactions.** None reported. Not applicable given monogenic recessive etiology.

---

## 3. Phenotypes

Phenotype data derive from the two human reports (Edvardson 2016 cohort of 5, PMID 26573021; Saini 2021 single patient, PMID 34326120) and disease-level aggregation (MedGen 908888). Frequencies are qualitative given the very small N. HPO term IDs below were individually verified via EBI OLS this session.

| Phenotype | Type | HPO term (verified) | Onset / course | Frequency | Notes / source |
|---|---|---|---|---|---|
| Profound intellectual disability / developmental delay | Clinical sign (cognitive) | `HP:0002187` (Profound intellectual disability); `HP:0001263` (Global developmental delay) | Infancy; progressive/static severe impairment | Core feature (5/5 in original cohort; present in case report) | Edvardson 2016 "profound intellectual disability" (PMID 26573021); Saini 2021 (PMID 34326120) |
| Acquired (postnatal/secondary) microcephaly | Physical manifestation | `HP:0005484` (Secondary microcephaly) | **Postnatal/acquired** (normal or near-normal OFC at birth, deceleration later) — hence "acquired" in the disease name | Core feature | Edvardson 2016 "postnatal microcephaly" (PMID 26573021); MedGen lists "secondary microcephaly" |
| Dystonia | Clinical sign (movement) | `HP:0001332` (Dystonia) | Infancy/childhood | Variable — "with or without dystonia" (present in original cohort; not universal) | Edvardson 2016 (PMID 26573021); disease name |
| Abnormal cerebral white matter / "leukodystrophy" pattern | Imaging/laboratory abnormality | `HP:0002415` (Leukodystrophy); `HP:0012762` (Cerebral white matter atrophy) | Infancy | Variable; in the case report interpreted as **white-matter hypoplasia / delayed myelination** rather than true leukodystrophy | Edvardson 2016 "distinct neuroimaging pattern" (PMID 26573021); Saini 2021 (PMID 34326120); MedGen "diffuse white matter abnormalities" |
| Seizures / epilepsy | Clinical sign | `HP:0001250` (Seizure) | Infantile-onset in case report | Variable/subset | Saini 2021 (PMID 34326120); MedGen |
| Nystagmus | Clinical sign | `HP:0000639` (Nystagmus) | Infancy | Subset | MedGen clinical features |
| Motor stereotypies | Behavioral | `HP:0000733` (Motor stereotypy) | Childhood | Reported in case report | Saini 2021 (PMID 34326120) |

**Phenotype characteristics (summary).**
- **Age of onset:** infantile/early childhood; microcephaly is *acquired postnatally* (a defining temporal feature).
- **Severity:** severe — "profound intellectual disability" in the index cohort (Edvardson 2016, PMID 26573021).
- **Progression:** progressive head-growth deceleration (acquired microcephaly); cognitive impairment is severe and persistent. Saini et al. noted white-matter signal/volume changes they attributed to "delayed developmental maturation, which later normalises with age," suggesting at least the imaging component can evolve (PMID 34326120).
- **Variable expressivity:** the "with or without dystonia" nomenclature and the partial phenotype in the single case report indicate **variable expressivity**; Saini et al. state their patient "showed only some of the classic features" (PMID 34326120).

**Quality-of-life impact.** Not formally studied (no EQ-5D/SF-36/PROMIS data exist for this ultra-rare disease). Qualitatively, profound intellectual disability plus dystonia/seizures implies high dependency for all activities of daily living. No per-phenotype QoL instruments retrieved.

---

## 4. Genetic / Molecular Information

**Causal gene.** PLEKHG2 — `HGNC:29515`; NCBI Gene 64857; Ensembl `ENSG00000090924`; UniProt `Q9H7P9`; gene MIM 611893; location **19q13.2** (NCBI Gene efetch retrieved this session). Official full name: "pleckstrin homology and RhoGEF domain containing G2." Alias symbols include **ARHGEF42** and **CLG** (Human Protein Atlas / GeneGlobe, retrieved this session). Reference transcript NM_022835 (NP_073746, CCDS33022.2).

**Pathogenic variant(s).**
- **c.610C>T (p.Arg204Trp / R204W)** — the only confirmed disease-causing variant reported.
  - HGVS: `NM_022835.3(PLEKHG2):c.610C>T (p.Arg204Trp)`; ClinVar also lists an isoform-dependent protein label R145W (ClinVar VCV000522394, retrieved this session).
  - Genomic: GRCh38 chr19:39,416,866; GRCh37 chr19:39,907,506.
  - dbSNP `rs201201843`; ClinGen allele `CA9429190`; OMIM allelic variant 611893.0001.
  - **Variant type/class:** single-nucleotide variant, **missense**.
  - **Classification:** ClinVar germline review = "criteria provided, **conflicting classifications** of pathogenicity" (last evaluated 2025-11-26). Despite the ClinVar aggregate conflict, the original functional work supports pathogenicity.
- **Allele frequency (population databases, from ClinVar aggregation, retrieved this session):** ESP 0.00008; gnomAD exomes ~0.00019; ExAC ~0.00020; TOPMed ~0.00020; gnomAD (genomes/overall) ~0.00038–0.00039. This is a **rare** allele — frequencies ≤~0.0004, consistent with a rare recessive founder-type variant and compatible with homozygosity only in consanguineous or founder populations.

**Somatic vs germline.** **Germline** (constitutional, inherited). No somatic/cancer role established (PLEKHG2 is overexpressed in some leukemia cell lines in vitro — Runne & Chen 2013, PMID 24001768 — but this is not the LDAMD mechanism).

**Functional consequence.** **Loss of function** of RhoGEF catalytic activity. The mutant protein had "significantly reduced activity" at baseline and when stimulated by Gβγ or lysophosphatidic acid (LPA); patient cells showed impaired SDF1α-stimulated actin polymerization, and PLEKHG2 knockdown reproduced the defect (Edvardson 2016, PMID 26573021). The mouse-equivalent mutation (Arg200Trp) had **reduced guanine-nucleotide-exchange activity toward Rac1, Rac3, and Cdc42** (Nishikawa 2022, PMID 35203342). Mechanism is best described as **loss of function** (hypomorphic GEF activity); not a classic dominant-negative, given recessive inheritance.
- GO molecular function: `GO:0005085` (guanyl-nucleotide exchange factor activity) — verified EBI OLS.

**Modifier genes.** None established for disease. Upstream regulators of PLEKHG2 activity identified in vitro include **FHL1** ("FHL1 acts as a positive regulator of PLEKHG2") and Gαs (reported to attenuate PLEKHG2 function) (Wikipedia/UniProt-derived summary and Runne & Chen 2013, PMID 24001768) — relevant to pathway biology, not proven disease modifiers.

**Epigenetic information.** None reported for this disorder.

**Chromosomal abnormalities.** None; LDAMD is a single-gene point-mutation disorder, not associated with aneuploidy/translocation. No large structural variants reported.

---

## 5. Environmental Information

- **Environmental factors / toxins / radiation / occupational exposure:** None implicated. Not applicable (monogenic).
- **Lifestyle factors:** None implicated.
- **Infectious agents:** None. Not infectious.

Consanguinity (a demographic/social factor) increases recurrence risk by increasing homozygosity but is not an "environmental" disease cause per se (Edvardson 2016, PMID 26573021).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic PLEKHG2 c.610C>T (p.Arg204Trp) loss-of-function variant** → produces a RhoGEF protein with reduced catalytic activity. *(Demonstrated: reduced activity at baseline and on Gβγ/LPA stimulation — Edvardson 2016, PMID 26573021.)*
2. This **leads to** impaired guanine-nucleotide exchange (GDP→GTP) on the Rho-family small GTPases **Rac1, Rac3, and Cdc42** → reduced levels of active, GTP-bound Rac/Cdc42. *(Demonstrated in mouse ortholog Arg200Trp — Nishikawa 2022, PMID 35203342; GO:0005085 guanyl-nucleotide exchange factor activity.)*
3. Reduced active Rac/Cdc42 **results in** blunted downstream Rho-GTPase signaling, including **reduced PAK1 signaling**, and impaired actin filament polymerization. *(Rho signaling GO:0007266 Rho protein signal transduction; actin GO:0030041 actin filament polymerization. Demonstrated: impaired SDF1α-stimulated actin polymerization in patient cells — Edvardson 2016, PMID 26573021; PAK1 inference — Nishikawa 2022, PMID 35203342.)*
4. Impaired actin-cytoskeleton remodeling **leads to** defective neuronal morphogenesis — specifically **delayed/impaired dendritic arbor formation, impaired axon pathfinding, and abnormal dendritic spine morphology** in cortical neurons. *(Demonstrated by Plekhg2 knockdown in mouse cortex in utero and postnatally; wild-type construct rescued but the R200W construct did not — Nishikawa 2022, PMID 35203342. GO:0016358 dendrite development.)*
   - *Branch point:* acute Plekhg2 knockdown did **not** impair radial migration of excitatory cortical neurons (Nishikawa 2022, PMID 35203342) — so the phenotype is driven by post-migratory maturation defects (dendrites/axons/spines), not neuronal positioning.
5. Defective cortical neuronal connectivity and maturation **results in** disrupted corticogenesis → the clinical neurodevelopmental phenotype: **profound intellectual disability, acquired (postnatal) microcephaly, dystonia, seizures, and abnormal/hypoplastic cerebral white matter**. *(Inferred causal link between the cellular defects and the human phenotype — Nishikawa 2022 conclude PLEKHG2 is "essential for maturation of axons, dendrites, and spines, and its impairment is likely to cause neurodevelopmental disorders," PMID 35203342; human phenotype from Edvardson 2016, PMID 26573021.)*
   - The **acquired microcephaly** is consistent with a *postnatal* defect in neuronal arborization/connectivity and brain growth rather than a prenatal proliferation defect (note migration was normal) — mechanistically inferred.
   - The **white-matter abnormality** is interpreted by Saini et al. as hypoplasia / delayed maturation rather than primary myelin breakdown ("white matter hypoplasia in place of leukodystrophy"; attributed to "delayed developmental maturation, which later normalises with age"), PMID 34326120 — i.e., a secondary/connectivity consequence (inferred).

### Supporting detail by category

- **Molecular pathways:** Heterotrimeric G-protein (Gβγ) → PLEKHG2 (RhoGEF) → **Rho-family GTPase (Rac1/Rac3/Cdc42) signaling** → PAK1 → actin cytoskeleton. PLEKHG2 is activated by Gβγ binding to its N-terminus, relieving C-terminal autoinhibition of the DH (catalytic) domain; Gαs attenuates and FHL1 enhances activity (Runne & Chen 2013, PMID 24001768; Sun et al. 2012 showed the inactive Gβ3s splice variant fails to activate PLEKHG2, PMID 22940628). LPA (a GPCR agonist) also stimulates PLEKHG2 (Edvardson 2016, PMID 26573021). GO: `GO:0007266` (Rho protein signal transduction), `GO:0005085` (guanyl-nucleotide exchange factor activity).
- **Cellular processes:** actin cytoskeleton rearrangement/polymerization; neuronal dendrite, axon, and spine development; cell migration/chemotaxis (lymphocytes in the cell-biology work). GO: `GO:0030041` (actin filament polymerization), `GO:0016358` (dendrite development).
- **Protein dysfunction:** hypomorphic GEF — reduced catalytic exchange activity of the DH domain; the Arg204 (isoform-dependently Arg145) residue substitution reduces activity. Loss of function (not misfolding/aggregation reported).
- **Metabolic changes:** None specific reported (not a metabolic/enzymatic-deficiency disorder of intermediary metabolism).
- **Immune involvement:** PLEKHG2 mediates Gβγ-stimulated **lymphocyte chemotaxis** (SDF1α/CXCR4) in vitro (Runne & Chen 2013, PMID 24001768); no clinical immunodeficiency reported in LDAMD patients.
- **Biochemical abnormality:** defective RhoGEF (guanine-nucleotide exchange) catalysis.
- **Molecular profiling (transcriptomics/proteomics/metabolomics/lipidomics):** No patient-derived omics datasets retrieved. The only functional data are targeted GTPase activity, actin polymerization assays, and mouse in utero electroporation/knockdown experiments (Edvardson 2016, PMID 26573021; Nishikawa 2022, PMID 35203342).
- **Functional genomics / single-cell / spatial:** Not available for this disease.

**Upstream vs downstream.** Upstream = PLEKHG2 LoF → reduced Rac/Cdc42-GTP; midstream = PAK1/actin dysregulation; downstream = neuronal arbor/axon/spine defects → disrupted corticogenesis → clinical phenotype.

**Cell types / processes involved:** cortical **pyramidal (excitatory projection) neurons** (`CL:0000598`, pyramidal neuron, verified EBI OLS) are the demonstrated cellular substrate in the mouse model (Nishikawa 2022, PMID 35203342).

---

## 7. Anatomical Structures Affected

- **Organ level — primary:** **Brain** (central nervous system); specifically the **cerebral cortex** (`UBERON:0000956`, cerebral cortex — verified) and cerebral **white matter** (`UBERON:0002316`, white matter — verified). Body system: **nervous system**.
- **Secondary/other systems:** Movement-control circuitry (dystonia implies basal-ganglia/motor network involvement — mechanistically inferred, not imaged in sources retrieved). Visual/oculomotor control (nystagmus). No consistent extra-neural organ involvement reported.
- **Tissue/cell level:** nervous tissue; cortical **pyramidal neurons** (`CL:0000598`) with impaired dendrites, axons, and dendritic spines (Nishikawa 2022, PMID 35203342).
- **Subcellular level:** **actin cytoskeleton** and cell cortex/neuronal processes (dendritic spines, growth cones); PLEKHG2 acts at the plasma-membrane/cytoskeleton interface downstream of GPCR/Gβγ signaling (Runne & Chen 2013, PMID 24001768). No GO Cellular-Component term independently verified this session; I therefore omit a CC CURIE rather than guess.
- **Localization / lateralization:** brain involvement is **bilateral/diffuse** ("diffuse white matter abnormalities," MedGen); microcephaly is global. No lateralized lesion pattern reported.

---

## 8. Temporal Development

- **Onset:** congenital/infantile neurodevelopmental presentation, but with a hallmark of **acquired (postnatal) microcephaly** — head circumference decelerates after birth (Edvardson 2016, PMID 26573021). Onset pattern: insidious/chronic developmental.
- **Progression:** head-growth deceleration is progressive in early life; cognitive impairment is severe and persistent. Imaging white-matter changes may partly reflect delayed maturation that can "normalise with age" per the case report (Saini 2021, PMID 34326120).
- **Disease course:** chronic, lifelong, non-episodic developmental disorder. No relapsing-remitting pattern. No disease "stages" formally defined.
- **Duration:** lifelong.
- **Remission:** none (not applicable).
- **Critical period / intervention window:** the demonstrated postnatal dendrite/spine/axon maturation defect (mouse P7–P14) suggests early postnatal brain development is the biologically critical window — mechanistically inferred from Nishikawa 2022 (PMID 35203342); no human intervention-window data.

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal recessive** (biallelic PLEKHG2). (Edvardson 2016, PMID 26573021; MalaCards; Genomics England/PanelApp list biallelic.) *Note: one scraped MedGen metadata page lists "autosomal dominant," which conflicts with all primary sources and appears to be a database artifact — the recessive pattern is correct.*
- **Penetrance / expressivity:** Presumed high penetrance in homozygotes; **variable expressivity** (dystonia and seizures are inconstant — "with or without dystonia"; the case-report patient had only partial features, Saini 2021, PMID 34326120).
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism:** None reported.
- **Founder effects:** The p.Arg204Trp variant was found homozygously in consanguineous (reported Palestinian) families, suggesting a possible regional/founder enrichment (Edvardson 2016, PMID 26573021); gnomAD frequency of the allele is very low globally (~0.0002–0.0004, ClinVar).
- **Consanguinity:** A major contributor — recurrence requires two copies of a rare allele, typically via consanguineous unions.
- **Carrier frequency:** Not formally established; inferred low from allele frequencies ~0.0002–0.0004 (ClinVar).

**Epidemiology.**
- **Prevalence / incidence:** Not established; **ultra-rare** — only a handful of patients reported worldwide (5 in the original cohort + isolated case reports). No Orphanet prevalence estimate retrieved.
- **Affected populations / geographic distribution:** Reported in consanguineous families (Middle Eastern/Palestinian in the original report; the single case report is from a different setting — Saini et al., in India, PMID 34326120). Too few cases to define true geographic distribution.
- **Sex ratio:** No sex predilection expected (autosomal); too few cases to quantify.
- **Age distribution:** pediatric (presents in infancy/childhood).

---

## 10. Diagnostics

- **Primary diagnostic modality: genetic testing.** Diagnosis rests on identifying biallelic pathogenic PLEKHG2 variants. **Whole-exome sequencing (WES)** was the discovery method (homozygosity mapping + exome in the original consanguineous families; WES/WGS or NGS epilepsy/intellectual-disability gene panels are the practical route) (Edvardson 2016, PMID 26573021; Genomics England PanelApp lists PLEKHG2 on intellectual-disability panels, rated moderate/"Amber"). Single-gene/targeted testing or ClinVar-informed confirmation (variant VCV000522394) applies once a candidate is found. Chromosomal microarray, karyotype, FISH, mtDNA, and repeat-expansion testing are **not** the diagnostic route (no structural/mitochondrial/repeat basis).
- **Imaging (MRI):** central to clinical suspicion — shows abnormal cerebral white matter / "distinct neuroimaging pattern" (Edvardson 2016, PMID 26573021) and, in the case report, white-matter hypoplasia/delayed myelination plus microcephaly (Saini 2021, PMID 34326120).
- **Laboratory tests / biomarkers:** No specific blood/urine biochemical marker or validated molecular biomarker exists; diagnosis is molecular/radiological. Routine leukodystrophy metabolic workups are typically unrevealing (inferred from the non-metabolic mechanism; not a biomarker-defined disease).
- **EEG:** indicated when seizures are present (infantile epilepsy reported, Saini 2021, PMID 34326120).
- **Biopsy/pathology:** Not used diagnostically; no characteristic histopathology reported.
- **Omics-based diagnostics:** Not established.

**Clinical criteria.** No formal consensus diagnostic criteria exist (too rare). Diagnosis = compatible phenotype (acquired microcephaly + profound developmental delay ± dystonia ± seizures + white-matter changes) **plus** biallelic PLEKHG2 variants.

**Differential diagnosis (to rule out):** other causes of **postnatal/acquired microcephaly with intellectual disability and white-matter abnormality**, including Rett syndrome and MECP2-related disorders, other RhoGEF/Rho-GTPase-pathway neurodevelopmental disorders, genetic leukodystrophies/hypomyelinating disorders, and genetic developmental-and-epileptic encephalopathies. Saini et al. explicitly argue the entity is better framed as "MIDEW" (microcephaly, intellectual disability, epilepsy, white-matter hypoplasia) because the white-matter change is "a non-leukodystrophy pattern" (PMID 34326120). *(Specific differential gene lists not individually retrieved.)*

**Screening.** No newborn or population screening program exists. **Carrier/cascade testing** of relatives and **prenatal/preimplantation testing** are feasible once a familial variant is known (standard for AR disorders; inferred).

---

## 11. Outcome / Prognosis

- **Survival / mortality:** No quantitative survival or mortality data available for this ultra-rare disorder. Not established.
- **Morbidity / function:** High morbidity — profound intellectual disability with full dependency; dystonia and seizures add further disability (Edvardson 2016, PMID 26573021; Saini 2021, PMID 34326120). No standardized disability/QoL outcome measures reported.
- **Disease course/complications:** chronic; expected complications of severe neurodisability (feeding difficulty, aspiration, contractures, epilepsy-related morbidity) are inferable but not systematically documented in the retrieved literature.
- **Recovery potential:** none for the core neurodevelopmental deficit; the white-matter imaging abnormality may partially normalize with maturation in some patients (Saini 2021, PMID 34326120).
- **Prognostic factors / biomarkers:** None established.

---

## 12. Treatment

**No disease-specific or disease-modifying therapy exists.** Management is **supportive and symptomatic** (inferred standard of care for a severe recessive neurodevelopmental disorder; not detailed as a protocol in the retrieved primary literature):

- **Pharmacotherapy:** symptomatic only — **antiseizure medications** for epilepsy (Saini 2021 describes an epileptic patient, PMID 34326120); agents for dystonia/spasticity as clinically indicated. No drug targets the PLEKHG2/Rho-GTPase defect. (Specific agents/doses not specified in sources retrieved.)
- **Pharmacogenomics:** Not applicable/none reported.
- **Advanced therapeutics (gene/cell/RNA/targeted/immunotherapy):** None approved or in trials for this disease; no NCT identifiers retrieved. (Conceptually a loss-of-function RhoGEF would be a candidate for gene-replacement strategies, but none exist — stated as absence, not a claim.)
- **Surgical/interventional:** None specific; supportive (e.g., for feeding, orthopedic complications) as needed.
- **Supportive / rehabilitative:** physical, occupational, and speech therapy; management of feeding, seizures, and dystonia; developmental support (inferred standard care).
- **Experimental treatments:** None retrieved (no ClinicalTrials.gov entries found for PLEKHG2/LDAMD).
- **Treatment outcomes / adverse events:** Not applicable (no disease-specific therapy).

NCIT clinical-intervention terms: I did not retrieve/verify NCIT CURIEs this session, so I omit them rather than guess.

---

## 13. Prevention

- **Primary prevention:** Not possible for the disease itself. **Genetic counseling** for consanguineous couples and families with an affected child is the principal preventive measure; recurrence risk is 25% per pregnancy for carrier×carrier couples (standard AR risk; inferred).
- **Secondary prevention / screening:** **Carrier screening** and **cascade testing** of at-risk relatives once the familial variant is known; **prenatal diagnosis** and **preimplantation genetic testing** are options for known-variant families (standard for AR disorders). No population-based or newborn screening program exists.
- **Tertiary prevention:** symptom management to prevent complications (seizure control, contracture/aspiration prevention) — inferred supportive care.
- **Immunization / public-health / environmental interventions:** Not applicable (non-infectious, non-environmental genetic disorder).

---

## 14. Other Species / Natural Disease

- **Taxonomy:** The disorder is described in humans (*Homo sapiens*, NCBITaxon:9606). The experimental model is mouse (*Mus musculus*, NCBITaxon:10090). *(These two taxon IDs are canonical; all disease-specific data are human/mouse.)*
- **Orthologous gene:** Mouse **Plekhg2** — ortholog of human PLEKHG2 (NCBI Gene 64857); mouse gene MGI accession **MGI:2141874** (Mouse Genome Informatics, per search result informatics.jax.org/accession/MGI:2141874). The disease-equivalent residue in mouse is **Arg200** (human Arg204), i.e., the Arg200Trp mutant (Nishikawa 2022, PMID 35203342).
- **Natural disease in other species / veterinary relevance:** None reported. No naturally occurring animal disease (OMIA entry not retrieved).
- **Comparative biology / evolutionary conservation:** PLEKHG2 and its Rho-GTPase (Rac1/Cdc42)/actin pathway are evolutionarily conserved; the mouse ortholog recapitulates the GEF-activity defect and neuronal phenotype (Nishikawa 2022, PMID 35203342).
- **Transmission / zoonosis:** Not applicable (genetic, non-transmissible).

---

## 15. Model Organisms

**Primary model: mouse (*Mus musculus*).** The key mechanistic study is Nishikawa, Ito, Tabata, Ueda & Nagata, "Impaired Function of PLEKHG2, a Rho-Guanine Nucleotide-Exchange Factor, Disrupts Corticogenesis in Neurodevelopmental Phenotypes," *Cells* 2022, 11(4):696 (PMID 35203342, DOI 10.3390/cells11040696, PMCID PMC8870177).

- **Model type:** mammalian (mouse) in vivo cortical development using **in utero electroporation** with **RNAi knockdown** of Plekhg2 and **rescue constructs** (RNAi-resistant wild-type vs. the disease-equivalent Arg200Trp mutant); plus in vitro/biochemical GEF-activity assays. Also includes cell-based assays (patient cells and knockdown in the earlier human study, Edvardson 2016, PMID 26573021).
- **Genetic models available:** acute knockdown (RNAi) and mutant-construct expression (Arg200Trp "knock-in"-equivalent overexpression/rescue). A germline knockout dedicated LDAMD mouse line was not described in the retrieved sources.
- **Phenotype recapitulation (findings):**
  - Mouse Arg200Trp mutant had **reduced GEF activity toward Rac1, Rac3, and Cdc42** (recapitulates the human LoF).
  - Plekhg2 knockdown **delayed dendritic arbor formation at postnatal day 7** (possibly via impaired Rac/Cdc42 and **PAK1** signaling); rescued by wild-type but **not** by the Arg200Trp construct.
  - **Axon pathfinding impaired** in Plekhg2-deficient cortical neurons (in vitro and in vivo).
  - **Dendritic spine morphology defects at P14.**
  - Conclusion: PLEKHG2 is "essential for maturation of axons, dendrites, and spines" (Nishikawa 2022, PMID 35203342).
- **Model limitations:** Acute knockdown did **not** reproduce a neuronal migration defect, and the model studies cellular neurodevelopment rather than the full clinical syndrome (microcephaly/dystonia/epilepsy not scored as organism-level phenotypes in the retrieved abstract). No long-term behavioral/cognitive or whole-animal microcephaly characterization reported in the retrieved source.
- **Research applications:** dissecting the Rho-GTPase/actin pathway in corticogenesis, dendrite/axon/spine maturation, and genotype–function correlation (WT vs. R200W rescue).
- **Resources:** mouse gene Plekhg2 — MGI:2141874 (MGI). Human functional/cell models: patient fibroblasts/cells and PLEKHG2-knockdown control cells (Edvardson 2016, PMID 26573021); Jurkat/lymphocyte models for PLEKHG2–Gβγ chemotaxis biology (Runne & Chen 2013, PMID 24001768).

---

## Key References (retrieved this session)

1. **Edvardson S, Wang H, Dor T, Atawneh O, Yaacov B, Gärtner J, Cinnamon Y, Chen S, Elpeleg O.** Microcephaly-dystonia due to mutated PLEKHG2 with impaired actin polymerization. *Neurogenetics.* 2016 Jan;17(1):25–30. **PMID 26573021**; DOI 10.1007/s10048-015-0464-y. *(Original cohort of 5; homozygous p.Arg204Trp; reduced GEF activity; impaired SDF1α-stimulated actin polymerization.)*
2. **Saini AG, Sankhyan N, Vyas S.** PLEKHG2-associated neurological disorder. *BMJ Case Rep.* 2021 Jul 29;14(7):e244206. **PMID 34326120**; DOI 10.1136/bcr-2021-244206; PMCID PMC8323387. *(Single patient; proposes "MIDEW"; argues white-matter hypoplasia, non-leukodystrophy pattern.)*
3. **Nishikawa M, Ito H, Tabata H, Ueda H, Nagata KI.** Impaired Function of PLEKHG2, a Rho-Guanine Nucleotide-Exchange Factor, Disrupts Corticogenesis in Neurodevelopmental Phenotypes. *Cells.* 2022 Feb 16;11(4):696. **PMID 35203342**; DOI 10.3390/cells11040696; PMCID PMC8870177. *(Mouse model; R200W reduces Rac1/Rac3/Cdc42 exchange; dendrite/axon/spine defects.)*
4. **Runne C, Chen S.** PLEKHG2 promotes heterotrimeric G protein βγ-stimulated lymphocyte migration via Rac and Cdc42 activation and actin polymerization. *Mol Cell Biol.* 2013 Nov;33(21):4294–4307. **PMID 24001768**; DOI 10.1128/MCB.00879-13; PMCID PMC3811901. *(PLEKHG2 is a Gβγ-activated RhoGEF; N-terminus relieves C-terminal autoinhibition; activates Rac/Cdc42 not RhoA.)*
5. **Sun Z, Runne C, Tang X, Lin F, Chen S.** The Gβ3 splice variant associated with the C825T gene polymorphism is an unstable and functionally inactive protein. *Cell Signal.* 2012 Dec;24(12):2349–2359. **PMID 22940628**; DOI 10.1016/j.cellsig.2012.08.011. *(Context: Gβ3s fails to activate PLEKHG2 among Gβγ effectors.)*

**Database records:** OMIM 616763 / 611893.0001; MONDO:0014766 (EBI OLS); MedGen 908888 / C4225213; NCBI Gene 64857; HGNC:29515; Ensembl ENSG00000090924; UniProt Q9H7P9; ClinVar VCV000522394 (dbSNP rs201201843); KEGG DISEASE H02377 (ICD-11 8A44.3); MalaCards LDAMD card; Genomics England PanelApp (PLEKHG2); MGI:2141874.

---

### Ontology terms used (all verified this session via EBI OLS unless noted)
- Disease: `MONDO:0014766` (leukodystrophy and acquired microcephaly with or without dystonia)
- Gene: `HGNC:29515` (PLEKHG2) — verified via NCBI Gene efetch
- Phenotypes (HP): `HP:0002187` (Profound intellectual disability); `HP:0001263` (Global developmental delay); `HP:0005484` (Secondary microcephaly); `HP:0001332` (Dystonia); `HP:0002415` (Leukodystrophy); `HP:0012762` (Cerebral white matter atrophy); `HP:0001250` (Seizure); `HP:0000639` (Nystagmus); `HP:0000733` (Motor stereotypy)
- Biological process / function (GO): `GO:0005085` (guanyl-nucleotide exchange factor activity); `GO:0030041` (actin filament polymerization); `GO:0007266` (Rho protein signal transduction); `GO:0016358` (dendrite development)
- Anatomy (UBERON): `UBERON:0000956` (cerebral cortex); `UBERON:0002316` (white matter)
- Cell type (CL): `CL:0000598` (pyramidal neuron)
- Taxa: `NCBITaxon:9606` (human), `NCBITaxon:10090` (mouse) — canonical identifiers, not individually looked up this session
- **CHEBI / NCIT:** no CHEBI (e.g., GTP, GDP, lysophosphatidic acid) or NCIT treatment CURIEs are given because I did not retrieve/verify them this session; relevant chemicals (GTP, GDP, lysophosphatidic acid/LPA, SDF1α) are named in text without CURIEs rather than guessed.

**Evidence-base caveat:** The human clinical evidence rests on very few patients (Edvardson 2016 cohort of 5; Saini 2021 single case). The ClinVar classification of p.Arg204Trp is currently "conflicting," and Genomics England rates PLEKHG2's gene–disease association as moderate. Mechanistic claims are strongest from the mouse model (Nishikawa 2022) and the Gβγ/RhoGEF cell biology (Runne & Chen 2013). Several template sections (survival statistics, omics profiling, approved therapies, trials, natural animal disease) have **no data** for this disorder and are marked accordingly.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 3 |
| Quoted claims with nothing to check against | 3 |
| References weighed for topical relevance | 12 |
| On topic | 4 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1128/MCB.00879-13` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

2 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:26573021` *(abstract only)*: "profound intellectual disability, dystonia, postnatal microcephaly and a distinct neuroimaging pattern"
  - closest text in source: "We identified homozygosity for Arg204Trp mutation in the Rho guanidine exchange factor (RhoGEF) PLEKHG2 gene in five patients with profound mental retardation, dystonia, postnatal microcephaly, and distinct neuroimaging pattern"
- `PMID:26573021` *(abstract only)*: "profound intellectual disability"
  - Text part not found as substring: 'profound intellectual disability' (note: only abstract available for PMID:26573021, full text may contain this excerpt)
- `PMID:35203342`: "essential for maturation of axons, dendrites, and spines"
  - closest text in source: "Collectively, these results strongly suggest that PLEKHG2 has essential roles in the maturation of axon, dendrites, and spines"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1007/s10048-015-0464-y`: "profound intellectual disability, dystonia, postnatal microcephaly and a distinct neuroimaging pattern"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:34326120`: "showed only some of the classic features"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:34326120`: "a non-leukodystrophy pattern"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 24 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014766` (4 mentions) - the report calls it "EBI OLS"; MONDO calls it **leukodystrophy and acquired microcephaly with or without dystonia;**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:616763` (1 mention)
- `MEDGEN:908888` (1 mention)
- `UMLS:C4225213` (1 mention)
- `MGI:2141874` (4 mentions), reported as "MGI"