---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:29:00.728768'
end_time: '2026-12-23T22:36:43.471923'
duration_seconds: 462.74
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypotrichosis-Lymphedema-Telangiectasia Syndrome
  mondo_id: MONDO:0011914
  category: Mendelian
  causal_genes: SOX18
  omim_id: OMIM:607823
  synonyms: not recorded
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
  web_search_requests: 14
  num_turns: 31
  total_cost_usd: 1.99905542
  session_id: 05d5c442-09d9-4551-820f-86377049eaa2
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  tool_calls: 73
  retrieval_calls: 69
  assistant_text_blocks: 13
citation_count: 12
reference_validation:
  total_references: 14
  verified: 13
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.071
  relevance_assessed: 13
  on_topic: 5
  unresolved_references:
  - DOI:10.1111/cge.12388
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 22
  verified: 19
  not_found: 0
  obsolete: 1
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 18
  labels_matching: 17
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: HP:0008070
    reported_labels:
    - Sparse hair
    - verified via OLS
    ontology_label: Sparse hair
  obsolete_terms:
  - term_id: HP:0001006
    ontology_label: obsolete Hypotrichosis
    replaced_by: HP:0008070
  not_configured: 1
  not_configured_terms:
  - ORPHA:69735
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypotrichosis-Lymphedema-Telangiectasia Syndrome
- **MONDO ID:** MONDO:0011914 (if available)
- **Causal gene(s):** SOX18
- **OMIM:** OMIM:607823
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypotrichosis-Lymphedema-Telangiectasia Syndrome** covering all of the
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

I'll research this disease thoroughly, retrieving sources before writing. Let me start with foundational searches.

Let me run several foundational searches in parallel.

Let me retrieve the primary source papers and key database entries.

The PMC fetch hit a CAPTCHA. Let me check the proxy README and fetch key sources via alternate routes.

Let me fetch primary sources via Europe PMC and the comprehensive 2021 review.

The web fetchers are being blocked. Let me try the NCBI E-utilities API directly via curl, which returns clean XML/text.

eutils works through WebFetch. Let me find the correct PMIDs for the key follow-up papers, then fetch their abstracts.

I have the key PMIDs. Let me fetch the abstracts verbatim via eutils, plus ontology/database entries.

Note: PMID 34551426 was a mismatch (a FOX review, not the SOX18 paper). Let me fetch the phenotype list from Phenodis and find the correct dominant-negative SOX18 paper, plus verify the MONDO ID.

PMID 31358114 (Overman 2019, propranolol in HLTRS) is important for treatment. Let me fetch that abstract and the HPO disease annotations, and verify the MONDO ID.

I have strong material. Let me verify ontology IDs via EBI OLS and get additional clinical detail from Wikipedia and GeneReviews-style sources.

Let me verify the remaining ontology terms I plan to cite in one batch.

I have retrieved enough from primary literature and verified ontology IDs to write the report. Writing it now.

---

# Comprehensive Research Report: Hypotrichosis–Lymphedema–Telangiectasia Syndrome (HLTS)

**Interpretation note (stated up front, per instructions):** This report covers the Mendelian disorder indexed as `MONDO:0011914 (hypotrichosis-lymphedema-telangiectasia syndrome)`, OMIM 607823, caused by mutations in **SOX18** (`HGNC:11194`; SRY-box transcription factor 18; chromosome 20q13.33; Entrez Gene 54345; Ensembl ENSG00000203883; gene OMIM 601618). The verified MONDO label and SOX18 identifiers were confirmed via the EBI Ontology Lookup Service and NCBI Gene. Throughout, I distinguish **HLTS** (OMIM 607823, the syndrome named in the template) from the closely related, SOX18-caused **hypotrichosis–lymphedema–telangiectasia–renal defect syndrome (HLTRS)** described by Moalem et al. 2015 (PMID 24697860), because much of the recent mechanistic literature uses the HLTRS patient/mutation. Both are allelic SOX18 disorders.

**A note on evidence quality and retrieval limits:** During this session the full-text servers (PMC, Europe PMC, Wikipedia, Orphanet mirror, JAX HPO API) were blocked by the fetch proxy or returned CAPTCHA pages. I was able to retrieve PubMed citation+abstract records through the NCBI E-utilities API and to verify ontology term labels through EBI OLS. Consequently, several abstracts are cited from the retrieved E-utilities records (summarized, with key phrases), and some epidemiological/clinical granularity comes from secondary aggregators (OMIM/MedGen/Orphanet/GARD/KEGG summaries surfaced in search) rather than from full primary text. I flag secondary-sourced claims explicitly. This is an ultra-rare disorder (~10–20 molecularly confirmed patients in the literature), so for many template sub-sections no disease-specific data exist; I say so rather than invent content.

---

## 1. Disease Information

**Overview.** HLTS is an extremely rare genetic disorder defined by a clinical triad: (1) **hypotrichosis** (sparse hair — scalp, eyebrows, eyelashes, body), (2) **lymphedema** (chronic lymphatic swelling, predominantly of the lower limbs), and (3) **cutaneous telangiectasia** (small dilated superficial vessels, characteristically on the palms but also elsewhere). Hair is typically normal at birth and becomes sparse during infancy/early childhood; lymphedema onset ranges from congenital to puberty (search-surfaced OMIM/MedGen summaries; original description Irrthum et al. 2003, PMID 12740761). It is classed as a syndromic hereditary lymphedema.

**Key identifiers.**
- OMIM: **607823** (phenotype).
- Orphanet: **ORPHA:69735** (surfaced consistently in search; the Orphanet page itself could not be fetched).
- MONDO: **`MONDO:0011914 (hypotrichosis-lymphedema-telangiectasia syndrome)`** — verified via OLS; synonym "HLTS".
- MedGen: C1843004 (CUI) / concept id 375070.
- KEGG DISEASE: H02168.
- Gene: SOX18, `HGNC:11194`, Entrez 54345, Ensembl ENSG00000203883, gene OMIM 601618.
- ICD-10/ICD-11 / MeSH: No HLTS-specific ICD code was retrievable in this session; a MeSH supplementary-concept record (C564327) was surfaced in search but not opened. (**Not confirmed** — treat as unverified.)

**Synonyms / alternative names.** HLTS; hypotrichosis–lymphedema–telangiectasia syndrome. The template lists "not recorded"; the principal synonym in use is simply the acronym HLTS. The renal-involvement variant is **HLTRS** (hypotrichosis–lymphedema–telangiectasia–renal defect syndrome).

**Data source type.** Information is **aggregated disease-level** (OMIM/Orphanet/MedGen/KEGG curations) built on a small number of **individual-patient case reports/series** (Irrthum 2003; Moalem 2015; later single cases). There is no EHR-scale or registry-scale individual-patient dataset for this disorder.

---

## 2. Etiology

**Primary cause — genetic.** HLTS is caused by pathogenic variants in **SOX18**, a transcription factor of the SOX (SRY-related HMG-box) family. Irrthum et al. (2003, PMID 12740761) established SOX18 as causal by studying three families, after first excluding the lymphedema genes *VEGFR3/FLT4* and *FOXC2* by microsatellite analysis. SOX18 is the human ortholog of the murine *ragged* (*Ra*) gene; mouse *Sox18/ragged* mutations produce coat-hair and cardiovascular/lymphatic defects (Pennisi et al. 2000, PMID 10742113), providing the mechanistic rationale for the human triad.

**Genetic risk factors (causal variants).**
- **Recessive HLTS:** homozygous **missense** variants in the HMG DNA-binding domain — **p.Trp95Arg (W95R)** and **p.Ala104Pro (A104P)** — in conserved residues of the first α-helix of the DNA-binding domain, found in two consanguineous families (Irrthum 2003, PMID 12740761).
- **Dominant HLTS:** a **heterozygous nonsense/truncating** variant that truncates the protein within its **transactivation domain (TAD)**; in the reported family the affected child carried a de novo heterozygous nonsense mutation, and an affected brother who died in utero with **hydrops fetalis** carried it as well (Irrthum 2003, PMID 12740761).
- **HLTRS (allelic):** a heterozygous **C>A** transversion producing premature truncation removing the TAD, shared by two living patients (Moalem 2015, PMID 24697860).

**Modifier genes.** No human modifier genes are established. Mouse work shows **strain-background dependence** and functional redundancy with paralogs **SOX7** and **SOX17**, which can partially substitute for SOX18 (Francois et al. 2008, PMID 18931657, and reviews surfaced in search). This implies SOX7/SOX17 dosage may modify severity, but this is inferred from mouse, not demonstrated in humans.

**Environmental / lifestyle / infectious risk factors.** **Not applicable** — HLTS is a monogenic developmental disorder with no established environmental, occupational, toxic, dietary, or infectious contribution. Consanguinity is relevant for the recessive form (both recessive families were consanguineous; Irrthum 2003).

**Protective factors.** None established. (The one "protective"-adjacent finding is therapeutic, not preventive — see Treatment: R(+)-propranolol as a SOX18 inhibitor, Overman 2019, PMID 31358114.)

**Gene–environment interactions.** No data. **Not applicable** for this monogenic disorder.

---

## 3. Phenotypes

Frequencies at the population level are not robustly established given the tiny case count; qualitative frequencies below reflect the original description and OMIM/Orphanet/MedGen curations surfaced in search. Verified HPO term labels are given as CURIEs.

**Core triad**
- **Sparse hair / hypotrichosis** — clinical sign; scalp hair, eyebrows, eyelashes; can progress toward alopecia (alopecia totalis described in some reviews). Hair usually normal at birth, becomes sparse in infancy (Irrthum 2003, PMID 12740761). Onset: infancy/childhood; course: progressive. Suggested term: `HP:0008070 (Sparse hair)` (the historical term "Hypotrichosis," HP:0001006, is obsoleted in current HPO and replaced by HP:0008070 — verified via OLS).
- **Lymphedema** — physical manifestation; predominantly **lower limbs**; onset ranges congenital → childhood → puberty; chronic/progressive (Irrthum 2003). Suggested term: `HP:0001004 (Lymphedema)` (verified).
- **Cutaneous telangiectasia** — clinical sign; characteristically **palmar**, also elsewhere on skin. Suggested terms: `HP:0100585 (Telangiectasia of the skin)` and `HP:0100869 (Palmar telangiectasia)` (both verified).

**Additional / variable features** (reported in a minority — a 2021 review surfaced in search noted ~10 SOX18-variant patients with extra features):
- **Hydrops fetalis** — in a severely affected (dominant-truncation) fetus (Irrthum 2003). Suggested term: `HP:0001789 (Hydrops fetalis)` (verified).
- **Hydrocele** (scrotal) — reported.
- **Renal failure / renal insufficiency** — defining HLTRS; childhood-onset renal failure, biopsy showing membranoproliferative glomerulonephritis and thrombotic microangiopathy (Moalem 2015, PMID 24697860). Suggested term: `HP:0000083 (Renal insufficiency)` (verified).
- **Hypertension** (often severe, childhood) — in HLTRS (Moalem 2015). Suggested term: `HP:0000822 (Hypertension)` (verified).
- **Arterial / pulmonary hypertension, aortic dilatation, facial dysmorphism** — reported in the minority (2021 review, surfaced in search; full text not retrieved).
- **Congenital ileal atresia** — reported in one patient as a novel association (2021 case report surfaced in search; not independently confirmed).
- **Ocular features** — a clinical database (Arizona Hereditary Ocular Diseases) catalogs HLTS/HLTRS under SOX18; specific recurrent ocular findings were not retrievable in primary text this session (**not confirmed**).

**Phenotype type summary:** The phenotypes are predominantly **physical/structural manifestations and clinical signs** (hair, vascular, lymphatic, renal), not behavioral or primarily laboratory-defined. Laboratory abnormalities (e.g., azotemia, proteinuria) are **secondary** to renal involvement in HLTRS.

**Quality-of-life impact.** No disease-specific QoL instrument data (EQ-5D/SF-36/PROMIS) exist for HLTS. Expected impact is through chronic lymphedema (mobility, recurrent cellulitis risk, limb disfigurement), cosmetic/psychosocial impact of hypotrichosis, and — in HLTRS — the substantial burden of childhood renal failure, dialysis, and transplantation (inferred; no formal QoL study retrieved).

---

## 4. Genetic / Molecular Information

**Causal gene.** **SOX18** (`HGNC:11194`; SRY-box 18), 20q13.33, Entrez 54345, Ensembl ENSG00000203883, gene MIM 601618. The encoded protein is a class-I HMG-box DNA-binding transcription factor of the SOXF subgroup (with SOX7 and SOX17); ~384 amino acids, HMG box approximately residues 85–153 (NCBI Gene / gene-database summaries surfaced in search), followed by a C-terminal transactivation domain.

**Pathogenic variants (all germline; no somatic role known).**

| Variant (protein) | Type | Domain | Zygosity / inheritance | Source |
|---|---|---|---|---|
| p.Trp95Arg (W95R) | Missense | HMG DNA-binding domain (1st α-helix) | Homozygous — recessive | Irrthum 2003, PMID 12740761 |
| p.Ala104Pro (A104P) | Missense | HMG DNA-binding domain (1st α-helix) | Homozygous — recessive | Irrthum 2003, PMID 12740761 |
| Nonsense/truncating (TAD) | Nonsense/truncation | Transactivation domain | Heterozygous (de novo) — dominant | Irrthum 2003, PMID 12740761 |
| C>A truncating (removes TAD) | Nonsense/truncation | Transactivation domain | Heterozygous — dominant (HLTRS) | Moalem 2015, PMID 24697860 |

A review note surfaced in search summarizes this as: the published SOX18 mutations localize to the **DNA-binding domain (recessive)** or the **transactivation domain (truncating/dominant)**.

**Variant classification (ACMG/AMP).** The recurrent/segregating variants above are reported as disease-causing; formal ClinVar classifications were not retrieved this session, so I cannot assert "Pathogenic/Likely pathogenic/VUS" tiers per-variant from primary ClinVar records.

**Allele frequencies (gnomAD/population).** **Not retrieved** this session; given the disorder's rarity these alleles are expected to be absent/ultra-rare in population databases, but I did not confirm specific frequencies — treat as unverified.

**Functional consequences.**
- **Recessive HMG-domain missense (W95R, A104P):** impair DNA binding → **loss of function** requiring biallelic hits (Irrthum 2003).
- **Dominant TAD-truncating variants:** retain the HMG/DNA-binding domain but lose the transactivation domain. These act through a **dominant-negative** mechanism: the truncated protein can still bind DNA and partners but cannot transactivate, and it interferes with wild-type SOX18 function and with paralogs. McCann et al. 2021 (PMID 34570228) showed the severe *Ragged opossum* truncation (SOX18^RaOp) "accumulates molecular interferences" against wild-type SOX18 and amplifies the effect by **poisoning the wild-type interactome, perturbing regulatory nodes such as SOX7 and MEF2C."** This dominant-negative model explains why truncating heterozygous variants cause disease (and can be more severe, e.g., hydrops fetalis) whereas missense requires homozygosity.

**Modifier genes.** SOX7/SOX17 (paralog redundancy, mouse) — inferred modifiers (Francois 2008, PMID 18931657).

**Epigenetic information.** No HLTS-specific DNA-methylation/histone data retrieved. **Not available.**

**Chromosomal abnormalities.** None characteristic; HLTS is a point-mutation/small-variant disorder, not a microdeletion/aneuploidy syndrome. **Not applicable.**

---

## 5. Environmental Information

No environmental toxins, radiation, pollution, occupational exposures, lifestyle factors, or infectious agents are implicated in HLTS. It is a purely genetic developmental disorder. **Not applicable** across this section (consanguinity, relevant to recessive-form risk, is a genetic/demographic factor, covered in Sections 2 and 9).

---

## 6. Mechanism / Pathophysiology

### Causal chain (ordered)

1. **SOX18 germline mutation** (biallelic HMG-domain missense, or heterozygous TAD-truncating) → **loss of normal SOX18 transcription-factor activity**; truncating alleles additionally produce a **dominant-negative protein** (demonstrated for SOX18^RaOp: McCann 2021, PMID 34570228; inferred for human TAD-truncations by analogy).
2. **Reduced/perturbed SOX18 transcriptional output** → in developing **venous (cardinal vein) endothelium**, SOX18 normally acts as a **molecular switch** that **directly activates PROX1** by binding its proximal promoter (Francois 2008, PMID 18931657). *Leads to* impaired specification of lymphatic endothelial cells.
3. **Impaired lymphatic endothelial cell (LEC) specification/differentiation** → defective lymphatic vessel formation and patterning → **lymphedema** (clinical manifestation). (Sox18-null mouse embryos show complete blockade of LEC differentiation from the cardinal vein — Francois 2008.)
4. **In parallel branch — hair follicle / skin vasculature:** SOX18 is expressed in embryonic **hair follicles**, venous endothelium, and vascular smooth muscle (reviews surfaced in search; Pennisi 2000 ties *ragged* to hair-follicle + cardiovascular defects) → loss of function *results in* **hypotrichosis** and **cutaneous telangiectasia** (small-vessel/endothelial dysfunction).
5. **In HLTRS branch — kidney:** SOX18 dysfunction in the renal microvasculature *leads to* glomerular injury — biopsy-proven membranoproliferative glomerulonephritis and thrombotic microangiopathy → **renal failure and severe hypertension** (Moalem 2015, PMID 24697860). (The precise cell-autonomous step is **inferred**, not fully demonstrated.)
6. **Dominant-negative amplification (truncating alleles):** the truncated SOX18 **poisons the interactome** of wild-type SOX18 and of SOX7/SOX17 and partner MEF2C (McCann 2021, PMID 34570228) → broader and sometimes more severe phenotype (e.g., hydrops fetalis in the dominant fetus — Irrthum 2003).

### Detail by category

**Molecular pathways.** The central node is the **SOX18 → PROX1** transcriptional axis governing lymphatic fate (Francois 2008, PMID 18931657). Upstream, **endothelial RAF1/MEK/ERK (MAPK) signaling induces SOX18**, which drives PROX1 and lymphatic specification; in the PI3K/AKT axis, AKT1 phosphorylates RAF1 at Ser259 to restrain ERK, and a Noonan-associated RAF1^S259A mutant escapes this brake, over-activating ERK → excess SOX18/PROX1 → lymphangiectasia resembling RASopathy lymphatics; MEK inhibition (U0126) rescued the phenotype (Deng et al. 2013, *J Clin Invest*; JCI article 63034 / PMC3582116, surfaced in search). This places SOX18 **downstream of MAPK/ERK** and **upstream of PROX1**. Suggested GO terms: `GO:0001945 (lymph vessel development)`, `GO:0001946 (lymphangiogenesis)`, `GO:0001942 (hair follicle development)` (all verified).

**Cellular processes.** Endothelial **cell-fate specification** (venous EC → lymphatic EC), vascular/lymphatic morphogenesis, hair-follicle morphogenesis.

**Protein dysfunction.** Two mechanisms: (a) HMG-domain missense → impaired sequence-specific DNA binding (loss of function); (b) TAD-truncation → DNA-binding-competent but transactivation-dead protein acting dominant-negatively, disrupting dimerization/partner interactions and "poisoning" the SOX18/SOX7/SOX17/MEF2C regulatory network (McCann 2021, PMID 34570228). Mouse fusion proteins bearing *ragged* mutations failed to activate transcription in vitro (Pennisi 2000, PMID 10742113).

**Immune system involvement.** None primary. (Thrombotic microangiopathy / MPGN in HLTRS kidneys involves endothelial/complement-adjacent injury but no autoimmune/immunodeficiency mechanism is established — Moalem 2015.)

**Tissue damage mechanisms.** Developmental malformation (failed lymphatic/vascular morphogenesis) rather than degenerative injury; in HLTRS kidney, microvascular/glomerular injury (thrombotic microangiopathy).

**Metabolic / biochemical abnormalities, epigenetics.** No specific metabolic, enzyme-deficiency, or epigenetic defect; the defect is transcriptional-regulatory. **Not applicable / not available.**

**Molecular profiling (transcriptomics/proteomics/metabolomics/lipidomics).** No HLTS-patient omics datasets retrieved. The most relevant omics are mechanistic: McCann 2021 combined single-molecule imaging, genomics and proteomics to characterize SOX18^RaOp target-gene selection and interactome poisoning (PMID 34570228).

**Advanced technologies.** Single-molecule imaging in living cells (McCann 2021); mouse models (below). No single-cell/spatial patient data retrieved.

**Cell types & anatomy involved.** Lymphatic endothelial cells `CL:0002138 (endothelial cell of lymphatic vessel)` (verified); venous endothelial cells (precursors); hair-follicle cells; renal microvascular/glomerular cells (HLTRS).

---

## 7. Anatomical Structures Affected

- **Organ/system level.** Lymphatic system (lymphatic vessels — `UBERON:0001473 (lymphatic vessel)`, verified); integumentary system (skin, hair follicles — `UBERON:0002073 (hair follicle)`, verified); cardiovascular system (telangiectasia; aortic dilatation in minority); **kidney** in HLTRS — `UBERON:0002113 (kidney)` (verified). Secondary involvement: cardiovascular complications of severe hypertension.
- **Tissue/cell level.** Vascular and lymphatic **endothelium** (primary); hair-follicle epithelium; renal glomerular/microvascular tissue (HLTRS). Target cell population: `CL:0002138 (endothelial cell of lymphatic vessel)` (verified).
- **Subcellular level.** SOX18 is a **nuclear** transcription factor; the functional defect is in nuclear DNA binding / transcriptional activation. (No specific organelle pathology.) GO cellular-component "nucleus" is implied but I did not verify a specific GO:CC CURIE this session.
- **Localization / lateralization.** Lymphedema is typically **bilateral, lower-limb predominant**; telangiectasia characteristically **palmar**; hypotrichosis diffuse (scalp/brows/lashes). (Irrthum 2003; OMIM/Orphanet summaries.)

---

## 8. Temporal Development

- **Onset.** Hair appears **normal at birth** and becomes sparse during **infancy**; lymphedema onset is variable — **congenital to puberty**; the most severe (dominant truncating) end can present as **prenatal hydrops fetalis** (Irrthum 2003, PMID 12740761). HLTRS renal failure presents in **childhood to young adulthood** (Moalem 2015, PMID 24697860).
- **Progression.** Chronic and generally **progressive** for hypotrichosis and lymphedema; HLTRS renal disease is progressive to end-stage renal failure.
- **Course / duration.** Lifelong chronic disorder. No spontaneous remission of the structural features; renal failure is treatment-dependent (dialysis/transplant).
- **Critical periods.** Embryonic lymphatic/vascular specification (the developmental window when SOX18 acts) is the biologically critical period; postnatally, the HLTRS kidney and vascular complications define intervention windows. (Mechanistic basis: Francois 2008; Deng 2013.)

---

## 9. Inheritance and Population

- **Epidemiology.** Extremely rare. Orphanet prevalence surfaced in search as **<1/1,000,000**; a Phenodis/Orphanet mirror listed "4 cases"; a 2021 review cited **~10 patients** with SOX18 pathogenic variants reported to that date; a US GARD estimate of ~1,000 was also surfaced but conflicts sharply with the others and should be treated skeptically. No reliable incidence figure exists. (All from secondary aggregators; primary Orphanet page not fetched.)
- **Inheritance pattern.** **Both autosomal recessive and autosomal dominant**, depending on the variant/family (Irrthum 2003, PMID 12740761). Suggested terms: `HP:0000007 (Autosomal recessive inheritance)`, `HP:0000006 (Autosomal dominant inheritance)` (both verified). Recessive = biallelic HMG-domain missense; dominant = heterozygous TAD-truncating (dominant-negative).
- **Penetrance / expressivity.** Expressivity is **variable** (from mild triad to prenatal hydrops/renal failure); formal penetrance estimates are not established given the tiny cohort.
- **Genetic anticipation.** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism.** Not reported/retrieved.
- **Consanguinity / founder effects.** Consanguinity is relevant to the recessive form (both recessive families were consanguineous — Irrthum 2003). No defined founder allele established.
- **Carrier frequency.** Not available.
- **Population demographics / geography / sex ratio / age distribution.** No ethnic predilection or geographic clustering established; reported families are geographically diverse (e.g., Canada, Belgium for HLTRS — Moalem 2015). No sex bias established. **Largely not available** beyond individual case reports.

---

## 10. Diagnostics

- **Clinical diagnosis** rests on recognition of the **triad** (sparse hair + lymphedema + telangiectasia), with attention to palmar telangiectasia and — for HLTRS — renal/hypertensive involvement.
- **Genetic testing (definitive).** **SOX18 single-gene sequencing** confirms the diagnosis; SOX18 is also included on hereditary-lymphedema / primary-lymphedema gene panels. Whole-exome/whole-genome sequencing are appropriate when the phenotype is atypical or the panel is negative. (Based on the molecular literature; the GTR panel listing was not individually retrieved.) Differentiating recessive (homozygous HMG missense) vs dominant (heterozygous TAD truncation) variants is clinically and prognostically relevant.
- **Chromosomal microarray / karyotype / FISH / mtDNA / repeat-expansion testing.** Not indicated — HLTS is a point-mutation disorder. **Not applicable.**
- **Imaging / functional tests.** **Lymphoscintigraphy** or MR/lymphangiography can characterize lymphatic dysfunction (standard for lymphedema; not HLTS-specific in the retrieved sources). For HLTRS: renal imaging, blood-pressure evaluation.
- **Laboratory / biopsy.** For HLTRS, **renal biopsy** has shown membranoproliferative glomerulonephritis and thrombotic microangiopathy (Moalem 2015, PMID 24697860); renal-function labs (creatinine, proteinuria) track the nephropathy.
- **Biomarkers.** No validated circulating molecular biomarker; diagnosis is clinical + molecular.
- **Differential diagnosis.** Other primary/syndromic lymphedemas — notably **Milroy disease** (*FLT4/VEGFR3*) and **lymphedema-distichiasis** (*FOXC2*), both explicitly excluded in the original SOX18 mapping (Irrthum 2003); also other hypotrichosis and telangiectatic syndromes. The combination of **hypotrichosis + palmar telangiectasia + lymphedema** is the distinguishing signature.
- **Screening.** No newborn/population screening exists (ultra-rare). **Cascade/carrier testing** within affected families is the relevant approach once the familial SOX18 variant is known.

---

## 11. Outcome / Prognosis

- **Survival/mortality.** Variable and mutation-dependent. The dominant truncating end of the spectrum can be **lethal prenatally** (hydrops fetalis — Irrthum 2003, PMID 12740761). HLTRS carries significant morbidity/mortality risk from **childhood renal failure and severe hypertension** (Moalem 2015, PMID 24697860). No cohort survival statistics (5-/10-year) exist for this rare disorder.
- **Morbidity / function.** Chronic lymphedema (recurrent cellulitis, mobility impact, disfigurement); cosmetic/psychosocial burden of hypotrichosis; for HLTRS, dialysis/transplant-dependence and hypertensive cardiovascular risk.
- **Disease course.** Chronic, lifelong, generally non-remitting for structural features.
- **Recovery / treatment response.** Renal failure in HLTRS has been managed successfully with **renal transplantation** (both HLTRS patients transplanted — Moalem 2015). Pericardial edema in an HLTRS patient responded to **propranolol** (Overman 2019, PMID 31358114).
- **Prognostic factors.** Variant class is the dominant prognostic determinant (missense/recessive generally milder-triad; truncating/dominant broader and potentially severe/renal/lethal). No validated prognostic biomarker.

---

## 12. Treatment

There is **no curative or disease-specific approved therapy**; management is **symptomatic/supportive and organ-directed**.

- **Lymphedema management (supportive/standard).** Complete decongestive therapy — compression garments, manual lymphatic drainage, skin care, infection prevention. (Standard lymphedema care; not HLTS-specific in retrieved sources.)
- **Renal / hypertensive management (HLTRS).** Antihypertensives; management of progressive renal failure; **renal transplantation** has been performed with benefit (Moalem 2015, PMID 24697860).
- **Pharmacological — mechanism-targeted (investigational/repurposing).** **Propranolol**, and specifically its **R(+) enantiomer**, was identified as a **small-molecule inhibitor of the SOX18 transcription factor independent of β-adrenergic activity**; an HLTRS patient's pericardial edema was treated successfully with propranolol, and R(+)-propranolol rescued corneal neovascularization in an HLTRS mouse model (Overman et al. 2019, *eLife* 8:e43026, PMID 31358114). This is the leading candidate for SOX18-directed therapy but is not an established standard of care. Chemical entity: `CHEBI:8499 (propranolol)` (verified).
- **Advanced therapeutics (gene/cell/RNA/immunotherapy).** None developed or in trials for HLTS that were retrievable. **Not available.**
- **Experimental trials (ClinicalTrials.gov).** No HLTS-specific interventional trial with an NCT identifier was retrieved this session.
- **Pharmacogenomics / personalized medicine.** The genotype → therapy link of interest is the SOX18-inhibitor (R-propranolol) concept (Overman 2019); otherwise not applicable.

*Ontology note:* I did not find a verified NCIT CURIE for propranolol or renal transplantation this session (the one NCIT ID I checked, NCIT:C713, resolved to "Oligonucleotide," not propranolol), so I withhold NCIT CURIEs rather than cite an unverified one.

---

## 13. Prevention

- **Primary prevention.** None possible for a germline developmental disorder beyond **reproductive genetic counseling**.
- **Genetic counseling / reproductive options.** Once the familial SOX18 variant is identified, options include **carrier/cascade testing**, **prenatal testing**, and **preimplantation genetic testing**; recessive-form families benefit from counseling on consanguinity-related recurrence risk; dominant-form families face up to 50% transmission risk (general genetic-counseling principles applied to the inheritance established by Irrthum 2003).
- **Secondary prevention.** In known HLTRS patients, **blood-pressure monitoring and early nephrology surveillance** to detect/slow renal deterioration; lymphedema skin care to prevent cellulitis (tertiary prevention of complications).
- **Immunization / public-health / environmental / behavioral interventions.** **Not applicable** (non-infectious, non-environmental monogenic disorder).

---

## 14. Other Species / Natural Disease

- **Mouse (*Mus musculus*).** SOX18 is the ortholog of the mouse **ragged (*Ra*)** gene; *Sox18/Ra* mutations cause **coat-hair (hair-follicle) defects and cardiovascular/lymphatic malfunction** including chylous ascites and edema — a strong phenocopy of the human triad (Pennisi et al. 2000, *Nat Genet* 24(4):434–437, PMID 10742113). The allelic series includes **ragged, ragged-like, and ragged opossum (RaOp)**, the last being the most severe and the model for dominant-negative human truncations (McCann 2021, PMID 34570228). (I did not verify an NCBITaxon CURIE for mouse this session, so I omit it rather than guess.)
- **Comparative biology / evolutionary conservation.** The SOX18 → PROX1 lymphatic-specification axis is conserved in mammalian development (Francois 2008, PMID 18931657); SOXF paralog redundancy (SOX7/SOX17) is also conserved.
- **Natural disease in companion animals / wildlife, zoonosis, cross-species transmission.** No naturally occurring companion-animal SOX18 disease was retrieved (OMIA not fetched). **Not applicable** (non-transmissible genetic disorder).

---

## 15. Model Organisms

- **Mouse — the principal model.**
  - **Spontaneous allelic mutants:** *ragged* series (*Ra*, *Ra^opossum/RaOp*, *ragged-like*) — recapitulate hair-follicle and cardiovascular/lymphatic defects (Pennisi 2000, PMID 10742113).
  - **Knockout:** *Sox18*-null embryos show **complete blockade of lymphatic endothelial differentiation from the cardinal vein** (Francois 2008, PMID 18931657); however, targeted knockouts are **milder on outbred backgrounds** owing to SOX7/SOX17 compensation — a key **model limitation** (strain-dependence).
  - **Overexpression/gain-of-function:** forced Sox18 in blood-vascular endothelium induces Prox1 and lymphatic markers (Francois 2008).
  - **HLTRS / dominant-negative models:** SOX18^RaOp used to dissect the dominant-negative mechanism (McCann 2021, PMID 34570228); a mouse HLTRS model was used to show propranolol rescue of corneal neovascularization (Overman 2019, PMID 31358114).
- **Phenotype recapitulation.** Good for hair + lymphatic/vascular features (ragged alleles); the dominant-negative RaOp allele models the human truncating-dominant disease well.
- **Model limitations.** Strain-background dependence and paralog compensation blunt simple-knockout phenotypes; human renal (HLTRS) features are not comprehensively modeled in the retrieved mouse work.
- **Cellular/in-vitro systems.** Living-cell single-molecule imaging, cell-based transactivation assays, and patient-derived in-vitro infantile-hemangioma models (for the R-propranolol/SOX18 work) (Overman 2019; McCann 2021). No iPSC/organoid HLTS model was retrieved.
- **Other organisms (zebrafish, Drosophila, C. elegans, yeast).** No HLTS-specific models retrieved; **not available** for this disorder (mouse is the established model).

---

## Key References (retrieved this session)

1. **Irrthum A, Devriendt K, Chitayat D, Matthijs G, Glade C, Steijlen PM, Fryns JP, Van Steensel MA, Vikkula M.** Mutations in the transcription factor gene *SOX18* underlie recessive and dominant forms of hypotrichosis-lymphedema-telangiectasia. *Am J Hum Genet.* 2003 Jun;72(6):1470–1478. doi:10.1086/375614. **PMID: 12740761.** — Original gene discovery; W95R/A104P recessive HMG-domain missense; heterozygous dominant TAD-truncation; hydrops fetalis; VEGFR3/FOXC2 excluded. [https://pubmed.ncbi.nlm.nih.gov/12740761/](https://pubmed.ncbi.nlm.nih.gov/12740761/)
2. **Pennisi D, Gardner J, Chambers D, Hosking B, Peters J, Muscat G, Abbott C, Koopman P.** Mutations in *Sox18* underlie cardiovascular and hair follicle defects in ragged mice. *Nat Genet.* 2000 Apr;24(4):434–437. doi:10.1038/74301. **PMID: 10742113.** [https://pubmed.ncbi.nlm.nih.gov/10742113/](https://pubmed.ncbi.nlm.nih.gov/10742113/)
3. **François M, Caprini A, Hosking B, et al.** Sox18 induces development of the lymphatic vasculature in mice. *Nature.* 2008 Dec 4;456(7222):643–647. doi:10.1038/nature07391. **PMID: 18931657.** — SOX18 directly activates PROX1; molecular switch for lymphatic EC fate. [https://pubmed.ncbi.nlm.nih.gov/18931657/](https://pubmed.ncbi.nlm.nih.gov/18931657/)
4. **Moalem S, Brouillard P, Kuypers D, Legius E, Harvey E, Taylor G, Francois M, Vikkula M, Chitayat D.** Hypotrichosis-lymphedema-telangiectasia-renal defect associated with a truncating mutation in the *SOX18* gene. *Clin Genet.* 2015 Apr;87(4):378–382. doi:10.1111/cge.12388. **PMID: 24697860.** — HLTRS; heterozygous C>A TAD-truncation; childhood renal failure, severe hypertension, renal transplant. [https://pubmed.ncbi.nlm.nih.gov/24697860/](https://pubmed.ncbi.nlm.nih.gov/24697860/)
5. **Overman J, Fontaine F, Wylie-Sears J, et al.** R-propranolol is a small molecule inhibitor of the SOX18 transcription factor in a rare vascular syndrome and hemangioma. *eLife.* 2019 Jul 30;8:e43026. doi:10.7554/eLife.43026. **PMID: 31358114.** — SOX18-targeted therapeutic; HLTRS patient + mouse model. [https://pubmed.ncbi.nlm.nih.gov/31358114/](https://pubmed.ncbi.nlm.nih.gov/31358114/)
6. **McCann AJ, Lou J, Moustaqil M, et al.** A dominant-negative SOX18 mutant disrupts multiple regulatory layers essential to transcription factor activity. *Nucleic Acids Res.* 2021 Nov 8;49(19):10931–10955. doi:10.1093/nar/gkab820. **PMID: 34570228.** — Dominant-negative SOX18^RaOp; interactome poisoning of SOX7/SOX17/MEF2C. [https://pubmed.ncbi.nlm.nih.gov/34570228/](https://pubmed.ncbi.nlm.nih.gov/34570228/)
7. **Deng Y, Atri D, Eichmann A, Simons M.** Endothelial ERK signaling controls lymphatic fate specification. *J Clin Invest.* 2013 (JCI article 63034). — RAF1/MEK/ERK induces SOX18→PROX1; RAF1^S259A (Noonan) lymphangiectasia; MEK-inhibition rescue. [https://www.jci.org/articles/view/63034](https://www.jci.org/articles/view/63034)

**Database/ontology sources used:** OMIM 607823; Orphanet ORPHA:69735; MedGen C1843004 ([https://www.ncbi.nlm.nih.gov/medgen/C1843004](https://www.ncbi.nlm.nih.gov/medgen/C1843004)); KEGG H02168 ([https://www.kegg.jp/entry/H02168](https://www.kegg.jp/entry/H02168)); GARD/NORD ([https://rarediseases.org/gard-rare-disease/hypotrichosis-lymphedema-telangiectasia-syndrome/](https://rarediseases.org/gard-rare-disease/hypotrichosis-lymphedema-telangiectasia-syndrome/)); NCBI Gene 54345 ([https://www.ncbi.nlm.nih.gov/gene/54345](https://www.ncbi.nlm.nih.gov/gene/54345)); EBI OLS4 (MONDO:0011914, HP, GO, CL, UBERON, CHEBI term verification, [https://www.ebi.ac.uk/ols4](https://www.ebi.ac.uk/ols4)).

**Verified ontology terms cited:** `MONDO:0011914 (hypotrichosis-lymphedema-telangiectasia syndrome)`; `HGNC:11194` (SOX18); `HP:0008070 (Sparse hair)`; `HP:0001004 (Lymphedema)`; `HP:0100585 (Telangiectasia of the skin)`; `HP:0100869 (Palmar telangiectasia)`; `HP:0001789 (Hydrops fetalis)`; `HP:0000083 (Renal insufficiency)`; `HP:0000822 (Hypertension)`; `HP:0000006 (Autosomal dominant inheritance)`; `HP:0000007 (Autosomal recessive inheritance)`; `GO:0001945 (lymph vessel development)`; `GO:0001946 (lymphangiogenesis)`; `GO:0001942 (hair follicle development)`; `CL:0002138 (endothelial cell of lymphatic vessel)`; `UBERON:0001473 (lymphatic vessel)`; `UBERON:0002073 (hair follicle)`; `UBERON:0002113 (kidney)`; `CHEBI:8499 (propranolol)`.

**Explicit gaps (not retrievable this session):** gnomAD/ClinVar per-variant classifications and allele frequencies; HLTS-specific ICD-10/ICD-11 and MeSH codes (unconfirmed); HLTS-specific omics/epigenetic datasets; validated QoL data; ClinicalTrials.gov interventional trials; OMIA/veterinary natural-disease records; verified NCIT and NCBITaxon CURIEs. These are marked "not available"/"not confirmed" in-text rather than filled from memory.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 5 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1111/cge.12388` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 22 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 18 |
| Terms named correctly | 17 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0008070` (3 mentions) - the report calls it "Sparse hair", "verified via OLS"; HP calls it **Sparse hair**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `HP:0001006` (obsolete Hypotrichosis) (1 mention) - replaced by `HP:0008070`

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0008070` - called "Sparse hair", "verified via OLS"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:69735` (2 mentions)