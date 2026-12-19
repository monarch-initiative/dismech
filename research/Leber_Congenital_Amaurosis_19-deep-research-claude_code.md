---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T18:10:04.939862'
end_time: '2026-12-04T18:14:21.323061'
duration_seconds: 256.38
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Leber Congenital Amaurosis 19
  mondo_id: MONDO:0032794
  category: Mendelian
  causal_genes: not recorded
  omim_id: OMIM:618513
  synonyms: LCA19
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
  web_search_requests: 4
  num_turns: 12
  total_cost_usd: 0.630906145
  session_id: d8a997ed-78d5-4b75-9a09-a08905b81889
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 32
  retrieval_calls: 30
  assistant_text_blocks: 2
citation_count: 11
reference_validation:
  total_references: 8
  verified: 7
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.125
  relevance_assessed: 7
  on_topic: 4
  unresolved_references:
  - DOI:10.1136/jmedgenet-2018-105709
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 5
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0032794
    reported_labels:
    - MONDO
    ontology_label: Leber congenital amaurosis 19
  unresolvable_prefixes:
  - OMIM
  - EXT_ID
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Leber Congenital Amaurosis 19
- **MONDO ID:** MONDO:0032794 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:618513
- **Synonyms:** LCA19
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Leber Congenital Amaurosis 19** covering all of the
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

Status: I've confirmed the gene (USP45) and the founding paper. Now I'm looking for the variant details, model organism data and clinical details.

# Leber Congenital Amaurosis 19 (LCA19; OMIM:618513; MONDO:0032794): research report

**Scope.** The template lists the causal gene as "not recorded". Every source I retrieved links OMIM:618513 and MONDO:0032794 to **USP45**, ubiquitin-specific peptidase 45 (HGNC:20080; NCBI Gene 85015; OMIM gene 618439; chromosome 6q16.2). This report is therefore about **USP45-associated LCA19**. Sources: [MedGen C5193139](https://www.ncbi.nlm.nih.gov/medgen/C5193139); [UniProt Q70EL2](https://rest.uniprot.org/uniprotkb/Q70EL2.txt).

**Limits on what I could retrieve.**
- I could not open the full text of the founding paper, Yi et al. 2019 (PMID 30573563). It is subscription-only with no PMC copy, and the publisher site was blocked.
- The OMIM, MGI and PanelApp pages were also blocked by the fetch proxy.
- Clinical and variant details below therefore come from the Europe PMC abstract record, the MedGen record, UniProt, and OMIM, PanelApp and ClinVar Miner text as shown in search-engine snippets.
- OMIM and PubMed pages could not be opened, so abstract wording below is paraphrased. I could not check exact quotations.
- Ontology IDs that I did not look up are given as term labels only and need to be mapped before entering them in the knowledge base.

**Main caveat.** The whole disease rests on **two unrelated Chinese probands from one paper**. One of the two variants, p.K546\*, is fairly common in gnomAD (see §4). Treat the gene–disease link as **limited evidence**.

---

## 1. Disease information

**What it is.** LCA19 is an autosomal recessive form of Leber congenital amaurosis. MedGen quotes OMIM's definition: LCA19 is *"characterized by reduced vision in early childhood and severely reduced responses of both rods and cones on electroretinography"* (citing Yi et al. 2019) ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5193139)). LCA in general is described as the earliest-onset and most severe inherited retinal dystrophy (Yi et al. 2019, PMID 30573563, abstract background via [Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:30573563&resultType=core&format=json)).

| Identifier type | Value | Source |
|---|---|---|
| OMIM (phenotype) | 618513 | MedGen |
| OMIM (gene) | 618439 (USP45) | UniProt, MedGen |
| MONDO | MONDO:0032794 | MedGen (Monarch link) |
| UMLS CUI / MedGen | C5193139 / MedGen UID 1679297 | MedGen |
| Parent concept | Leber congenital amaurosis (MedGen 137922; OMIM 204000 for the general LCA entry) | MedGen |
| KEGG disease (LCA group) | H00837 | [KEGG](https://www.genome.jp/entry/H00837) (search result; not checked to list USP45) |
| Orphanet / ICD-10 / ICD-11 / MeSH (subtype-specific) | **None found.** MedGen lists no Orphanet or MeSH entry for LCA19. The paper is indexed under the MeSH heading "Leber Congenital Amaurosis" (Europe PMC record) | — |

- **Synonyms:** LCA19; "Leber congenital amaurosis 19".
- **Nature of the data:** All knowledge is aggregated at disease level (OMIM, MedGen and HPO annotations) and drawn from **2 published case families**. No EHR-derived or registry data exist.

## 2. Etiology

- **Causal factor:** biallelic (homozygous) variants in *USP45*, with autosomal recessive inheritance. In Yi et al. 2019, exome sequencing of 2 unsolved Chinese LCA families found *"two rare homozygous mutations in USP45"*, one in each family. Candidate variants were filtered against 3,011 in-house controls with other hereditary eye diseases (PMID 30573563, Europe PMC abstract).
  - OMIM text shown in search snippets says the 2 patients came from exome data on 269 Chinese LCA probands who had no mutations in known genes.
  - The paper notes that known LCA genes explained only about 56% of Chinese probands, which motivated the search for new genes.
- **Genetic risk factors:** homozygosity or compound heterozygosity for loss-of-function *USP45* alleles (inferred from the recessive model). No susceptibility loci, GWAS signals or modifier genes have been reported.
- **Environmental risk factors, protective factors, gene–environment interactions:** none reported. As a monogenic congenital retinal dystrophy, none are expected. CTD and GxE data for this disease: none found.
- **Consanguinity:** I could not confirm whether the two families were consanguineous because the full text was not available. OMIM, as quoted in a search snippet, says segregation was consistent with autosomal recessive inheritance.

## 3. Phenotypes

These are the HPO annotations for LCA19 in MedGen, which derive from OMIM and Yi et al. 2019 ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5193139)). Frequencies are not quantifiable beyond the 2 reported probands.

| Phenotype (HPO label) | Type | Onset / course | Frequency | UMLS CUI (MedGen) |
|---|---|---|---|---|
| Visual impairment | Symptom | Early childhood; severe | 2/2 (definition) | C3665347 |
| Decreased light- and dark-adapted electroretinogram amplitude (rod and cone) | Electrophysiological sign | Childhood; "severely reduced" | 2/2 (definition) | C1839025 |
| Nystagmus | Clinical sign | Infancy or childhood (typical of LCA; age not confirmed for LCA19) | Annotated; exact count unknown | C0028738 |
| Retinal degeneration | Clinical sign (fundus) | Not specified | Annotated | C0035304 |
| Optic disc pallor | Clinical sign (fundus) | Not specified | Annotated | C0554970 |
| Attenuation of retinal blood vessels | Clinical sign (fundus) | Not specified | Annotated | C3278975 |

- **Patient details:** OMIM (via search snippet) describes the proband with p.R312Q as a **9-year-old Chinese boy** (family 1). I could not find the sex or age of the second proband. Visual acuity, refraction and OCT data were not retrievable.
- **Quality of life:** no disease-specific data. Early-onset severe visual impairment causes lifelong disability affecting mobility, education and independence. This is inferred from the LCA phenotype; I found no EQ-5D or SF-36 data.
- **Extra-ocular features:** none annotated.

## 4. Genetic and molecular information

**Gene.** *USP45* (HGNC:20080) encodes an 814-amino-acid deubiquitinase. It has a UBP-type zinc finger (residues 36–153) and a USP catalytic domain (190–813), with catalytic Cys199 and His746 ([UniProt Q70EL2](https://rest.uniprot.org/uniprotkb/Q70EL2.txt)). UniProt reports high expression in optic nerve, sclera and retina, and low expression in choroid, lens and RPE.

**Reported pathogenic variants** (Yi et al. 2019; nomenclature from OMIM as shown in search snippets on NM_001080481):

| Variant | Type | Zygosity / patient | Notes |
|---|---|---|---|
| c.935G>A, p.(Arg312Gln) (R312Q) | Missense, reported by OMIM to **affect splicing** | Homozygous; 9-year-old Chinese boy (family 1) | Splicing evidence (e.g., minigene) not retrievable |
| c.1636A>T, p.(Lys546\*) (K546X), exon 14 | Nonsense; predicted to trigger NMD or a truncated protein lacking the C-terminal catalytic region, including His746 (inferred) | Homozygous; family 2 | OMIM notes **gnomAD shows 137 of 282,556 alleles, including 2 homozygotes**, and the variant was classed as a **VUS** |

- **ClinVar:** ClinVar Miner lists 15 *USP45* variants submitted as uncertain significance for inherited retinal dystrophy, including frameshift, nonsense and splice-site changes ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/19118/gene/USP45/uncertain%20significance)). I found **no ClinVar P/LP assertion** for LCA19.
- **Curation:** Genomics England PanelApp (Retinal disorders panel 307) rates USP45 **green**, with inheritance "biallelic, autosomal or pseudoautosomal". A reviewer comment notes only *2 unrelated Chinese families* with rare homozygous variants, and the LCA19 phenotype is marked with "?" ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/307/gene/USP45)). I found no ClinGen gene–disease validity curation.
- **Origin and mechanism:** germline; presumed **loss of function** (recessive, plus a nonsense allele). No gain-of-function or dominant-negative mechanism has been proposed.
- **Modifier genes, epigenetics, chromosomal abnormalities:** none reported.
- **Interpretation caution:** Two gnomAD homozygotes for p.K546\* without a reported retinal phenotype raise questions about penetrance or pathogenicity. The relevant gnomAD sub-population was not recoverable from the retrieved text.

## 5. Environmental information

Not applicable. No environmental, lifestyle or infectious contributors have been reported.

## 6. Mechanism and pathophysiology

**Causal chain.** Steps marked *[inferred]* have not been directly demonstrated for LCA19.

1. Biallelic *USP45* variants (missense affecting splicing, or nonsense) **lead to** loss of USP45 deubiquitinase function. *[Inferred from variant class; protein loss in patient tissue not shown.]*
2. Loss of USP45 in the **photoreceptor inner segment**, where USP45 is enriched in human and zebrafish retina (PMID 30573563; UniProt), **results in** disturbed ubiquitin-dependent protein homeostasis in photoreceptors. *[Inferred; the substrates in photoreceptors are unknown.]* Candidate pathways come from non-retinal cells:
   - **Branch a:** deubiquitination and stabilisation of Spindly (SPDL1), which affects cell migration and cytoskeletal processes. USP45 mainly cleaves K48-linked chains (Conte et al. 2018, PMID 30258100).
   - **Branch b:** deubiquitination of ERCC1 in XPF–ERCC1 DNA repair; USP45-knockout cells are hypersensitive to UV light and interstrand cross-links (Perez-Oliva et al. 2015, PMID 25538220).
   - **Branch c:** deubiquitination and stabilisation of Coronin 1B, regulating F-actin, lysosomal V-ATPase and autophagy. Loss of USP45 *activates* autophagy (Lin et al. 2025, PMID 40067150; Drosophila and mammalian cells).
   - Which branch, if any, matters in photoreceptors is untested.
3. In development, loss of usp45 **leads to** abnormal retinal lamination and photoreceptor development. In zebrafish, morpholino knockdown caused *"moderate to severe eye morphological defects"* with defective retinal structures (Toulis et al. 2016, PMID 27613029). In Yi et al., photoreceptor defects were rescued by wild-type *usp45* mRNA (PMID 30573563). This is demonstrated in zebrafish.
4. Photoreceptor dysfunction **results in** severely reduced rod and cone ERG responses. Usp45 knockout mice showed abnormal ERG responses resembling those of patients (PMID 30573563; mouse model demonstrated, details not retrievable).
5. Photoreceptor dysfunction and degeneration **lead to** early-childhood visual impairment and nystagmus. Secondary retinal degeneration produces optic disc pallor and vessel attenuation (MedGen phenotypes). The progression of degeneration is inferred.

**Checklist:**
- **Pathways:** ubiquitin–proteasome system, i.e. deubiquitination of K48-linked chains (GO label: "protein deubiquitination"). Possibly actin cytoskeleton regulation and autophagy, from non-retinal data.
- **Proteins:** USP45 cysteine protease; loss of function.
- **Cell types:** rod and cone photoreceptors (CL labels: "retinal rod cell", "retinal cone cell").
- **Subcellular location:** photoreceptor inner segment; also cytoplasm and nucleus (UniProt; GO CC label: "photoreceptor inner segment").
- **Immune, metabolic or epigenetic involvement:** none reported.
- **Omics:** retinal DUB expression atlases (PMID 26934049, adult mouse retina; PMID 31819342, RNA-seq of developing mouse and human fetal retina) include *Usp45* among the deubiquitinases profiled. I found no single-cell or functional-screen data specific to LCA19.
- **Suggested GO BP labels:** protein deubiquitination; retina development in camera-type eye; photoreceptor cell maintenance; visual perception.

## 7. Anatomical structures affected

- **Organ:** eye (retina), bilateral. Body system: nervous system, visual pathway. No secondary organ involvement has been reported.
- **Tissue and cell:** neural retina, specifically the photoreceptor layer (CL: retinal rod cell, retinal cone cell). The optic disc is affected secondarily (pallor).
- **Subcellular:** photoreceptor inner segment (PMID 30573563 via UniProt); cytoplasm and nucleus in cultured cells (PMID 25538220).
- **Suggested UBERON labels:** retina; photoreceptor layer of retina; optic disc; retinal blood vessel.
- **Laterality:** bilateral, as expected for a recessive retinal dystrophy. Not explicitly stated in the retrieved sources.

## 8. Temporal development

- **Onset:** reduced vision in early childhood (OMIM via MedGen). Congenital or infantile onset is typical of LCA, but exact ages for LCA19 were not retrievable.
- **Progression:** fundus signs (retinal degeneration, disc pallor, vessel attenuation) suggest a degenerative course. **No natural-history data** are available.
- **Remission:** none.
- **Critical period:** the zebrafish data implicate retinal development. Any future therapy would probably need to start early, but this is not established.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (UniProt; OMIM; PanelApp "biallelic").
- **Prevalence:** unknown. Only **2 probands** have been reported worldwide (Chinese). I did not retrieve figures for the frequency of LCA overall.
- **Penetrance and expressivity:** unknown. gnomAD homozygotes for p.K546\* raise the possibility of incomplete penetrance or a non-causal variant.
- **Founder effects, anticipation, mosaicism:** none reported. Carrier frequency for p.K546\* is roughly 137/282,556 alleles (about 0.05%) in gnomAD (OMIM via snippet).
- **Populations:** Chinese (Han ethnicity not confirmed). Sex ratio is not applicable; one confirmed male.

## 10. Diagnostics

- **Electrophysiology:** full-field ERG showing severely reduced rod and cone responses is the defining finding.
- **Clinical exam:** fundus examination (retinal degeneration, optic disc pallor, vessel attenuation); assessment for nystagmus.
- **Imaging:** OCT findings were not retrievable.
- **Genetic testing:** a multigene inherited retinal disease (IRD) or LCA panel, or exome or genome sequencing. *USP45* is on the Genomics England retinal disorders panel. The causal variants in both families were found by WES (PMID 30573563).
  - Because the R312Q allele affects splicing, RNA studies or minigene assays may help resolve missense or splice variants of uncertain significance. This is inferred.
  - CMA, karyotype, FISH, mtDNA testing and repeat-expansion testing are not indicated.
- **Biomarkers and omics diagnostics:** none.
- **Differential diagnosis:** other LCA and early-onset severe retinal dystrophy (EOSRD) genes, e.g. other LCA types under OMIM 204000. Distinguishing them requires molecular diagnosis. Also consider syndromic ciliopathies with extra-ocular features.
- **Screening:** no newborn screening. Cascade carrier testing within families is possible.

## 11. Outcome and prognosis

No survival, mortality or QoL data exist. Life expectancy is presumably normal, since there is no systemic involvement (inferred). The main morbidity is lifelong severe visual impairment. No prognostic factors are known.

## 12. Treatment

- **No disease-specific therapy** and no clinical trials for USP45 or LCA19 were found.
- **Supportive care:** low-vision aids, orientation and mobility training, educational support, and genetic counselling. These are general IRD care; no LCA19-specific guideline was found. NCIT labels: "Low Vision Aid"; "Genetic Counseling".
- **Gene therapy:** none. *USP45* coding sequence (about 2.4 kb for 814 amino acids) would fit within AAV packaging capacity. This is a theoretical, inferred point; no preclinical study has been reported.
- **Pharmacogenomics:** not applicable.

## 13. Prevention

- **Primary prevention:** not applicable, except through reproductive options.
- **Genetic counselling:** 25% recurrence risk for carrier parents. Carrier testing, prenatal diagnosis or preimplantation genetic testing are possible once familial variants are known.
- **Caution:** because p.K546\* is a VUS with gnomAD homozygotes, reproductive decisions should take its uncertain classification into account.
- **Vaccination, public health or environmental measures:** not applicable.

## 14. Other species and natural disease

- I found no naturally occurring *USP45* retinal disease in animals; OMIA was not searched successfully.
- **Orthologs:**
  - Zebrafish *usp45* (ZFIN ZDB-GENE-100211-2, from [ZFIN](https://zfin.org/ZDB-GENE-100211-2) search result).
  - Mouse *Usp45* (MGI genotype entry MGI:7329919, page not readable).
  - Drosophila dUsp45 (PMID 40067150).
- Retinal function appears conserved in fish and mouse.

## 15. Model organisms

| Model | Type | Phenotype | Source |
|---|---|---|---|
| Zebrafish (*Danio rerio*) *usp45* morphants | Morpholino knockdown | Moderate to severe eye malformations and defective retinal structure formation; photoreceptor developmental defects rescued by wild-type mRNA | PMID 27613029; PMID 30573563 |
| Mouse *Usp45* knockout | Targeted knockout | Abnormal ERG resembling LCA patients. Histology and progression details not retrievable | PMID 30573563; MGI:7329919 |
| Drosophila dUsp45 depletion | RNAi or loss of function | Autophagy activation and lysosomal acidification; extended lifespan and reduced polyQ toxicity. Not a retinal model | PMID 40067150 |
| Human/mammalian cell lines (USP45-KO) | CRISPR knockout | UV and cross-link hypersensitivity; impaired cell migration | PMID 25538220; PMID 30258100 |

- **Limitations:** morpholino off-target effects are possible. The mouse ERG phenotype is not characterised in the sources I could read. No patient-derived iPSC or retinal organoid models were found.
- **Resources:** ZFIN, MGI.

---

## Key references

1. **Yi Z, Ouyang J, Sun W, Xiao X, Li S, Jia X, Wang P, Zhang Q. "Biallelic mutations in USP45, encoding a deubiquitinating enzyme, are associated with Leber congenital amaurosis." *J Med Genet* 2019;56(5):325–331. PMID 30573563; doi:10.1136/jmedgenet-2018-105709.** Human clinical data plus zebrafish and mouse models.
2. Toulis V, Garanto A, Marfany G. *Methods Mol Biol* 2016;1449:85–101. PMID 27613029. Zebrafish usp45 morphants.
3. Esquerdo M et al. *PLoS One* 2016;11:e0150364. PMID 26934049. Atlas of deubiquitinase (DUB) expression in the mouse retina.
4. Esquerdo-Barragán M et al. *Mol Vis* 2019;25:800–813. PMID 31819342. DUB expression in the developing retina.
5. Perez-Oliva AB et al. *EMBO J* 2015;34:326–343. PMID 25538220. USP45 and ERCC1–XPF.
6. Conte C et al. *Sci Rep* 2018;8:14375. PMID 30258100. USP45 and Spindly.
7. Lin YJ et al. *J Cell Biol* 2025;224:e202407014. PMID 40067150. USP45, Coronin 1B and autophagy.

**Databases:**
- [MedGen C5193139](https://www.ncbi.nlm.nih.gov/medgen/C5193139)
- [UniProt Q70EL2](https://rest.uniprot.org/uniprotkb/Q70EL2.txt)
- [OMIM 618513](https://omim.org/entry/618513) and [OMIM 618439](https://omim.org/entry/618439) (via search snippets only)
- [PanelApp USP45](https://panelapp.genomicsengland.co.uk/panels/307/gene/USP45)
- [ClinVar Miner USP45](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/19118/gene/USP45/uncertain%20significance)
- [MGI OMIM:618513](https://www.informatics.jax.org/disease/OMIM:618513)
- [ZFIN usp45](https://zfin.org/ZDB-GENE-100211-2)
- [GeneCards USP45](https://www.genecards.org/card/USP45)
- [Europe PMC record for PMID 30573563](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:30573563&resultType=core&format=json)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 7 |
| On topic | 4 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1136/jmedgenet-2018-105709` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 5 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0032794` (3 mentions) - the report calls it "MONDO"; MONDO calls it **Leber congenital amaurosis 19**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `EXT_ID`, `MGI`.