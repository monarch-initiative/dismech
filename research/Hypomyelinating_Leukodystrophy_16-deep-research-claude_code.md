---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T01:49:08.212196'
end_time: '2026-12-05T01:53:29.278788'
duration_seconds: 261.07
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypomyelinating Leukodystrophy 16
  mondo_id: MONDO:0054791
  category: Mendelian
  causal_genes: TMEM106B
  omim_id: OMIM:617964
  synonyms: HLD16; TMEM106B-related hypomyelinating leukodystrophy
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
  web_search_requests: 13
  num_turns: 21
  total_cost_usd: 1.042878355
  session_id: 99f7ad52-5543-4789-863f-a41b0e7f06b3
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 33
  retrieval_calls: 31
  assistant_text_blocks: 2
citation_count: 21
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  quotes_not_checkable: 1
  relevance_assessed: 20
  on_topic: 14
  validator_version: 0.8.0
term_validation:
  total_terms: 35
  verified: 32
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0054791
    reported_labels:
    - MONDO
    ontology_label: leukodystrophy, hypomyelinating, 16
  labels_variant: 1
  unresolvable_prefixes:
  - OMIM
  - Pathogenic
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypomyelinating Leukodystrophy 16
- **MONDO ID:** MONDO:0054791 (if available)
- **Causal gene(s):** TMEM106B
- **OMIM:** OMIM:617964
- **Synonyms:** HLD16; TMEM106B-related hypomyelinating leukodystrophy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypomyelinating Leukodystrophy 16** covering all of the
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

Still researching. NCBI pages are blocked, so I'm switching to Europe PMC to get the abstracts.

# Hypomyelinating Leukodystrophy 16 (HLD16; TMEM106B): Research Report

**How this report was compiled.** This report covers the disease with MONDO:0054791 and OMIM:617964, caused by heterozygous variants in **TMEM106B**. Almost every reported case carries the same recurrent variant, c.754G>A p.(Asp252Asn). NCBI PubMed and PMC pages blocked automated access, so I found PMIDs and abstract content through Europe PMC, MedGen, publisher pages and search-engine snippets. Quoted text is kept short because the retrieval tools limited verbatim copying. Where I could not confirm something, the report says so.

---

## 1. Disease information

**Overview.** HLD16 is a rare early-onset hypomyelinating leukodystrophy caused by a heterozygous, usually de novo, missense variant in TMEM106B. TMEM106B encodes a type II integral membrane glycoprotein of late endosomes and lysosomes.
- MedGen (UID 1631337) describes it as "an autosomal dominant neurologic disorder characterized by onset of hypotonia, nystagmus, and mildly delayed motor development in infancy." It adds that brain imaging "typically shows hypomyelination, leukodystrophy, and thin corpus callosum" ([MedGen 1631337](https://ncbi.nlm.nih.gov/medgen/1631337)).
- The founding report found that among four patients, the presentation in three was "remarkably benign compared to other hypomyelinating disorders, with congenital nystagmus and mild motor delay" (Simons et al., *Brain* 2017, PMID 29186371, doi:10.1093/brain/awx314; [PMC5841038](https://pmc.ncbi.nlm.nih.gov/articles/PMC5841038)).

**Identifiers**

| System | ID | Source / status |
|---|---|---|
| OMIM | 617964 (Leukodystrophy, hypomyelinating, 16) | [MGI disease page](https://www.informatics.jax.org/disease/OMIM:617964); [LOVD disease #06755](https://databases.lovd.nl/shared/diseases/06755) |
| MONDO | MONDO:0054791 | As given in the request; not independently retrieved |
| MedGen | 1631337 | [MedGen](https://ncbi.nlm.nih.gov/medgen/1631337) |
| KEGG DISEASE | H00679 (Hypomyelinating leukodystrophy group) | [KEGG H00679](https://www.kegg.jp/entry/H00679) |
| Orphanet | Not found. No HLD16-specific ORPHA code turned up; it is probably grouped under a broader hypomyelinating leukodystrophy entry | Not verified |
| ICD-10 / ICD-11 | No specific code. The generic leukodystrophy code (ICD-10 E75.2, other sphingolipidosis/leukodystrophy) is commonly used | Not verified for HLD16 |
| MeSH | No specific heading. Broader terms are Leukoencephalopathies and Hereditary CNS Demyelinating Diseases | Not verified |
| GeneReviews | None. NCBI Gene lists GeneReviews as "Not available" | [NCBI Gene 54664](https://www.ncbi.nlm.nih.gov/gene/54664) |

**Synonyms:** HLD16; TMEM106B-related hypomyelinating leukodystrophy; TMEM106B-HLD (Solazzi 2022, PMID 36046422); "Pelizaeus-Merzbacher-like" presentation (Yan 2018; Ikemoto 2020).

**Data provenance:** All knowledge comes from individual published case reports and small series of about 8–10 patients in total, plus resources that aggregate them (OMIM, MedGen). There are no registry or EHR-based cohorts.

---

## 2. Etiology

**Causal factor (genetic).** The cause is a heterozygous gain-of-abnormal-function or dominant-negative missense variant in TMEM106B (7p21.3): NM_001134232 c.754G>A, p.(Asp252Asn).
- Simons 2017 (PMID 29186371) found four unrelated patients "all with the same recurrent dominant mutation, c.754G>A p.(Asp252Asn)". The variant was de novo in three. The mildly affected father of the fourth patient was mosaic.
- Yan et al. (*Brain* 2018;141:e36, doi:10.1093/brain/awy029) reported the same variant in a Chinese girl and showed it lies in a **CpG mutational hotspot**: "a CpG to TpG transition" in an AT-rich region, 68.8% AT ([OUP](https://academic.oup.com/brain/article/141/5/e36/4850761)). This explains why the same variant keeps arising de novo.

**Risk factors**
- **Genetic:** The only established risk is carrying the p.Asp252Asn variant de novo, or having a parent with germline or somatic mosaicism.
- **Population variation in TMEM106B:** Common TMEM106B haplotypes modify risk for frontotemporal lobar degeneration with TDP-43 pathology. That is a separate disease association; these haplotypes are not HLD16 risk factors.
- **Environmental:** None are known. This is a monogenic disorder.

**Protective factors:** None are known, either genetic or environmental.

**Gene–environment interactions:** None described. A model-organism finding is indirectly relevant: Tmem106b-null mice are more susceptible to cuprizone-induced demyelination and fail to remyelinate (Zhou et al., *Brain* 2020, PMID 32504082). That shows an interaction between a toxic demyelinating exposure and loss of TMEM106B, not the HLD16 variant.

---

## 3. Phenotypes

Frequencies use the roughly 8 published patients I could retrieve: Simons n=4, Yan n=1, Ikemoto n=1, Solazzi n=1, Alotaibi n=1. Counts are approximate where full texts could not be read.

| Phenotype | HPO term | Onset | Frequency / notes | Source |
|---|---|---|---|---|
| Hypomyelination on MRI (diffuse) | HP:0006808 Cerebral hypomyelination | Infancy | ~100%, the defining feature | PMIDs 29186371, 36046422; Yan 2018; Alotaibi 2023 |
| Congenital / early-onset nystagmus | HP:0000639 Nystagmus; HP:0000640 Gaze-evoked nystagmus (possible) | Neonatal (first month) | Very frequent, about 7/8. Yan: "mixed horizontal, vertical and rotational nystagmus… in her first month of life" | Yan 2018; Ikemoto 2020; Solazzi 2022; Alotaibi 2023 |
| Hypotonia (neonatal / infantile) | HP:0001252 Hypotonia; HP:0001319 Neonatal hypotonia | Neonatal | Frequent | MedGen; Ikemoto 2020; Alotaibi 2023 |
| Motor delay (gross and fine) | HP:0001270 Motor delay | Infancy | Nearly universal, usually mild to moderate. Yan's patient walked unaided at 25 months; gross and fine motor scores were below the 2nd percentile | Yan 2018 |
| Delayed speech | HP:0000750 Delayed speech and language development | Childhood | Reported in some cases | Alotaibi 2023 (PMID 36950148) |
| Cognition relatively preserved | (normal cognition; HP:0001249 Intellectual disability only if present) | n/a | Yan's patient had mental and social scores at the 65th–99th percentile. A milder intellectual course is typical | Yan 2018 |
| Thin corpus callosum | HP:0002079 Hypoplasia of the corpus callosum | Infancy | Reported by MedGen/OMIM; frequency unknown | MedGen |
| Ataxia / cerebellar signs | HP:0001251 Ataxia | Childhood | Reported in OMIM-type summaries; the original full text could not be verified | Not verified |
| Hyperkinetic movement disorder | HP:0002487 Hyperkinetic movements | Neonatal | 1 case (Italian girl) | Solazzi 2022 (PMID 36046422) |
| Focal epileptic seizures (early, high frequency) | HP:0007359 Focal-onset seizure | About 2 months | 1 case. Seizures were distinguished from movements by video-EEG | Solazzi 2022 |
| Increased cell death / lysosomal abnormality in fibroblasts | HP:0003236-like lab finding (no specific HPO term); use HP:0032186? No suitable term confirmed | n/a | Research finding, not clinical | Ito 2018 (PMID 30643851) |

**Severity and progression**
- **Mosaic father:** The mosaic father in Simons 2017 was mildly affected, which shows dosage- or mosaicism-dependent expressivity.
- **Typical course:** Most patients are mildly to moderately affected and nonprogressive, with slow developmental gains. Yan 2018: "she has continued to improve without regression under continuous behavioural training."
- **Japanese follow-up:** A Japanese MHLW research report followed two patients. One had no visible myelin at age 1 but myelination of the deep white matter by age 6, and could walk and run. Motor and intellectual development improved slowly ([MHLW report, Japanese](https://mhlw-grants.niph.go.jp/system/files/report_pdf/2.A%288%29%E3%80%80%E5%88%A5%E6%B7%BB%EF%BC%94p%2040-41_%E4%BD%90%E3%80%85%E6%9C%A8%E5%BE%81%E8%A1%8C.pdf)). That report lists one variant as c.754G>C p.Asp252His in one place, which needs checking against the original document.
- **Severe outlier:** The Solazzi case was more severe, with epilepsy and a hyperkinetic movement disorder.

**Quality-of-life impact:** No formal QoL data (EQ-5D, PedsQL) exist. The impact comes mainly from motor disability (delayed walking, possible ataxia), visual effects of nystagmus, speech delay and, rarely, epilepsy.

---

## 4. Genetic / molecular information

**Gene:** TMEM106B, transmembrane protein 106B. NCBI Gene 54664 ([NCBI](https://www.ncbi.nlm.nih.gov/gene/54664)), chromosome 7p21.3. The HGNC ID is commonly cited as HGNC:22407, but I did not retrieve it in this session, so verify it. The protein is a 274-aa type II lysosomal membrane glycoprotein.

**Pathogenic variant**

| Item | Value |
|---|---|
| HGVS | NM_001134232.2:c.754G>A, p.(Asp252Asn); same change on NM_018374.4; exon 8 of 8 |
| Genomic | GRCh37 chr7:12271530 G>A ([LOVD](https://databases.lovd.nl/shared/variants/0000530597)); GRCh38 chr7:12231904 G>A ([GeneBe](https://genebe.net/variant/hg38/7-12231904-G-A)) |
| dbSNP | rs1554310600 per GeneBe; not verified in dbSNP |
| UniProt variant | VAR_081068 ([Expasy](https://web.expasy.org/variant_pages/VAR_081068.html)) |
| ClinVar | Pathogenic / likely pathogenic. Aggregators report "Pathogenic:12… multiple submitters, no conflicts". VariationIDs 523236 and 3772686 are cited, but I could not access the ClinVar record directly |
| Class | Missense, in the luminal C-terminal domain |
| Origin | Germline. De novo in most cases; parental somatic or gonadal mosaicism in one family |
| Population frequency | Described as absent from controls / gnomAD in the case reports; I did not query gnomAD directly |
| Mutational mechanism | CpG→TpG hotspot (Yan 2018) |

**Functional consequence:** The variant is not haploinsufficient.
- Ito et al. (PMID 30643851) noted that Tmem106b-null mice lack an obvious phenotype and that gnomAD contains many loss-of-function TMEM106B alleles, which "supports a non-haploinsufficiency mechanism."
- They called for studies "to elucidate the specific dominant negative or gain-of-function effect."
- A 2025 bioRxiv preprint (Berdowski et al., doi:10.1101/2025.10.10.681547) reports that in zebrafish the knock-in variant "acts dominant-negatively on myelination and on peri-nuclear lysosomal clustering in oligodendrocytes." This is model-organism evidence and has not been peer reviewed.
- The Zhou & Rademakers commentary (PMID 29194508) originally said the recurrent mutation suggested a loss-of-function mechanism, though "a gain of toxic function… cannot yet be excluded."

**Other TMEM106B variants in HLD:** Six patients (Ikemoto 2020) and later the Saudi patient all carry p.Asp252Asn. A Japanese report mentions p.Asp252His, which is unverified. Perrier et al. 2023 (*Front Neurol*, PMID 37077564) and Yan et al. 2021 (*J Hum Genet*, PMID 33597727) reportedly include TMEM106B cases in hypomyelination cohorts. I did not verify those details.

**Modifier genes, epigenetics, chromosomal abnormalities:** None reported. No CNVs or chromosomal rearrangements are described as causing HLD16.

---

## 5. Environmental information

There are no known environmental, lifestyle or infectious causes or triggers. The disease is purely genetic.

---

## 6. Mechanism / pathophysiology

### Causal chain

1. A de novo C>T transition at a CpG site in TMEM106B exon 8 **results in** a heterozygous p.Asp252Asn substitution in the luminal domain (Simons 2017; Yan 2018). *Human genetic evidence.*
2. The p.Asp252Asn protein is made at normal levels: patient fibroblasts show unchanged mRNA and protein (Ito 2018, PMID 30643851). However, it **leads to** loss of normal lysosomal regulatory function. In cells, D252N "abolished lysosome enlargement and lysosome acidification induced by wild-type TMEM106B overexpression" and instead stimulates perinuclear lysosome clustering (Feng et al., *Brain* 2020, PMID 32572497). *In vitro.*
   - **Branch A, dominant-negative effect:** The mutant interferes with the wild-type protein, which explains why one mutant allele causes disease while heterozygous null alleles in gnomAD do not. Supported by zebrafish knock-in data (Berdowski 2025 preprint). *Model organism; partly inferred.*
   - **Branch B, mislocalisation:** In FBD-102b oligodendroglial precursor cells the mutant fails to localise to lysosomes (Sawaguchi et al., *Curr Issues Mol Biol* 2024, PMID 39194695). *In vitro.*
3. Lysosomal dysfunction **results in** impaired acidification and impaired protease processing. Patient fibroblasts show more LAMP1-positive lysosomes, fewer LysoTracker-positive foci, loss of mature cathepsin B with reduced activity, and accumulation of intermediate and mature cathepsin L (Ito 2018). *Human cells.* The authors propose that TFEB-driven lysosome biogenesis explains the higher lysosome number.
4. In oligodendrocytes, lysosomal defects **lead to** altered TFEB and mTOR signalling and impaired trafficking of myelin proteins and lipids.
   - Sawaguchi 2024 found reduced mTOR signalling and blunted morphological differentiation, rescued by the mTOR activator hesperetin.
   - The zebrafish preprint links TMEM106B to TFEB, which acts as a brake on myelination.
   - TMEM106B binds GALC (galactosylceramidase). Tmem106b deficiency increases GALC activity and lowers galactosylceramide and sulfatide (Takahashi et al., *Commun Biol* 2024, PMID 39237682).
   - Whether the D252N variant specifically disturbs GALC and lipid handling is **inferred, not demonstrated**.
5. Defective oligodendrocyte maturation and myelin-protein supply **results in** reduced myelin formation. Tmem106b-deficient mice show significant reductions in PLP and MOG (Feng 2020) and fewer OLIG2+ oligodendrocyte-lineage cells in the corpus callosum (Zhou 2020, PMID 32504082). Mutant-expressing oligodendroglial cells show lower myelin gene mRNA, less branching and more cell death (Alotaibi 2023, PMID 36950148). *Model and in vitro evidence.*
6. CNS hypomyelination **leads to** slowed conduction in early-myelinating tracts. This produces congenital nystagmus (immature visual/oculomotor pathways), hypotonia and motor delay, plus a thin corpus callosum. *Clinical correlation, inferred.*
7. Myelination continues slowly but does progress, as late myelination is seen on follow-up MRI. This **results in** the relatively benign, nonprogressive or improving course. *Human observational evidence.*

### Mechanism details

- **Pathways:** lysosomal acidification (V-ATPase-related), mTORC1–TFEB lysosomal signalling, sphingolipid/galactosylceramide metabolism (GALC), endolysosomal trafficking. Related KEGG and Reactome lysosome pathways (e.g., KEGG hsa04142 Lysosome) are suggested, not retrieved.
- **Protein dysfunction:** a missense change in the luminal domain gives a stably expressed but nonfunctional or interfering protein. TMEM106B also forms amyloid fibrils of its C-terminal fragment during ageing (Acewicz 2026, PMID 41943532), but this has not been linked to HLD16.
- **Metabolic and lipid changes:** galactosylceramide and sulfatide are reduced in knockout mouse brain (Takahashi 2024). No human lipidomic data exist.
- **Immune involvement:** not described in HLD16.
- **Omics:** no human transcriptomic, proteomic, single-cell or spatial datasets specific to HLD16 were found.

**Suggested GO terms**
- GO:0042552 myelination
- GO:0048709 oligodendrocyte differentiation
- GO:0007041 lysosomal transport
- GO:0007042 lysosomal lumen acidification
- GO:0032418 lysosome localization
- GO:0006683 galactosylceramide catabolic process
- GO:0031929 TOR signaling

**Suggested CL terms**
- CL:0000128 oligodendrocyte
- CL:0002453 oligodendrocyte precursor cell
- CL:0000057 fibroblast (patient-cell model)

---

## 7. Anatomical structures affected

- **Organ and system:** the central nervous system, mainly the cerebral white matter (UBERON:0002437). Also the corpus callosum (UBERON:0002336) and the visual and oculomotor pathways (nystagmus). No peripheral nerve or systemic organ involvement is reported.
- **Tissue and cell:** CNS myelin (UBERON:0000345 myelin sheath, if used) and oligodendrocytes (CL:0000128). Fibroblasts show the lysosomal phenotype in vitro.
- **Subcellular:** lysosomal membrane (GO:0005765), late endosome (GO:0005770), lysosome (GO:0005764), perinuclear region (GO:0048471; lysosome clustering).
- **Laterality:** bilateral, diffuse and symmetric hypomyelination.

---

## 8. Temporal development

- **Onset:** congenital or neonatal. Nystagmus appears in the first month and hypotonia in the neonatal period. Onset is insidious.
- **Course:** chronic and lifelong but usually stable or slowly improving. Children gain milestones late, for example walking at 25 months in Yan 2018. MRI can show slowly progressing myelination (MHLW report).
- **Stages:** no formal staging exists.
- **Remission:** no true remission, though there is slow developmental improvement.
- **Critical period:** infancy and early childhood, during active myelination. Early intensive rehabilitation is the practical window for intervention (inferred).

---

## 9. Inheritance and population

- **Inheritance:** autosomal dominant. Almost all cases are de novo.
- **Mosaicism:** parental somatic or germline mosaicism is documented (Simons 2017). A recurrence risk above the population baseline therefore applies even when parents test negative.
- **Penetrance and expressivity:** apparently complete in heterozygotes. Expressivity varies, from mild (mosaic father) to severe (Solazzi case with epilepsy).
- **Anticipation and founder effect:** neither. Recurrence comes from a CpG hotspot rather than a founder (Yan 2018).
- **Consanguinity:** not relevant.
- **Prevalence and incidence:** unknown. Fewer than about 10 published patients by 2024.
- **Populations:** European (Simons, n=4), Chinese (Yan), Japanese (Ikemoto; MHLW), Italian (Solazzi), Saudi (Alotaibi). The disease is panethnic.
- **Sex ratio:** both sexes are affected (Chinese girl, Italian girl, Japanese boy). There are too few cases to estimate a ratio.

---

## 10. Diagnostics

- **MRI** is the key test: diffuse hypomyelination (mild T2 hyperintensity of white matter with near-normal T1 signal, the typical hypomyelination pattern) and a thin corpus callosum. Follow-up scans may show slow myelin gain.
- **Laboratory tests:** routine metabolic and lysosomal enzyme screens are normal (Yan 2018), which helps exclude metabolic leukodystrophies. No clinical biomarker exists. Fibroblast findings (high LAMP1, low cathepsin B activity, low LysoTracker signal) are research-only.
- **EEG:** usually normal. Video-EEG is needed when paroxysmal events occur (Solazzi 2022).
- **Genetic testing**
  - Trio exome or genome sequencing is the preferred route. It detects the de novo variant and should be paired with parental testing that can pick up mosaicism.
  - Hypomyelination and leukodystrophy gene panels must include TMEM106B. Older panels of 115 genes missed it in Yan 2018.
  - Because the variant is recurrent, targeted single-variant testing works. Ikemoto et al. 2020 (*Brain Dev* 42:603–606, doi:10.1016/j.braindev.2020.06.002) describe "a rapid diagnostic assay" and advise it "should be investigated when a patient shows PMD-like features without PLP1 mutation."
  - Chromosomal microarray, karyotype, FISH, mtDNA and repeat-expansion testing are not informative for HLD16. They are useful only to exclude other causes, such as PLP1 duplication by MLPA.
- **Differential diagnosis**
  - Pelizaeus-Merzbacher disease (PLP1; X-linked, males)
  - Pelizaeus-Merzbacher-like disease (GJC2)
  - TUBB4A-related H-ABC/HLD6 (basal ganglia/cerebellar atrophy)
  - POLR3-related HLD7/8 (dental and endocrine signs)
  - Other HLDs (e.g., TMEM163, FAM126A/HLD5)
  - 18q deletion syndrome
  - Salla disease
  - Delayed myelination caused by a non-genetic insult

  HLD16 is distinguished by its benign course with congenital nystagmus, by the fact that it affects females, and by normal PLP1.
- **Screening:** no newborn or carrier screening, because the disease is de novo dominant.

---

## 11. Outcome and prognosis

- **Survival:** no data on reduced lifespan. Patients up to childhood and adulthood are described, including the mosaic adult father. Life expectancy is presumed near-normal for mild cases; this is not established.
- **Morbidity:** motor disability (delayed walking), nystagmus and speech delay. Cognition is often relatively spared, and epilepsy is rare but can be severe.
- **Recovery:** gradual improvement and continued myelination are possible (Yan 2018; MHLW report).
- **Prognostic factors:** mosaicism predicts a milder phenotype. Early seizures may indicate a more severe course. No biomarkers exist.

---

## 12. Treatment

There is no disease-modifying therapy. Management is supportive:
- Physical therapy (NCIT C15727)
- Occupational therapy (NCIT C15715)
- Speech therapy (NCIT C15782)
- Ophthalmological and visual support for nystagmus
- Antiseizure medication when epilepsy is present (anticonvulsant agent, NCIT C264). The Solazzi case required this; the specific drugs were not retrieved.
- Behavioural and developmental training, which is credited with continued improvement in Yan 2018.

**Experimental and preclinical leads (not tested in patients)**
- The mTOR activator hesperetin rescued mutant oligodendroglial-cell phenotypes in vitro (Sawaguchi 2024, PMID 39194695).
- TFEB depletion rescued myelination in tmem106b-mutant zebrafish (preprint). It is unclear whether this was shown in the D252N line or only in the knockout.
- GALC inhibition has been proposed for TMEM106B-associated disease (Takahashi 2024).

No ClinicalTrials.gov trials specific to HLD16 were identified. There is no pharmacogenomic information and no gene, cell or RNA therapy.

---

## 13. Prevention

- **Primary prevention:** not possible for de novo events.
- **Genetic counselling:**
  - Recurrence risk for parents is low but above baseline because of possible gonadal mosaicism, which is documented in Simons 2017.
  - An affected individual has a 50% risk of passing the variant to each child.
  - Prenatal diagnosis and preimplantation genetic testing are possible once the variant is known.
- **Tertiary prevention:** early rehabilitation, seizure surveillance and orthopaedic monitoring.
- **Not applicable:** vaccines, prophylaxis, public-health measures.

---

## 14. Other species / natural disease

- No naturally occurring TMEM106B leukodystrophy is described in animals; I did not query OMIA directly.
- Orthologs exist in mouse (Tmem106b), zebrafish (tmem106ba/tmem106bb) and other vertebrates. The Asp252 residue is "highly conserved" (Berdowski preprint).
- There is no zoonotic relevance.

---

## 15. Model organisms

| Model | Phenotype recapitulation | Source |
|---|---|---|
| Tmem106b knockout mouse | Myelination defects with reduced PLP and MOG; lysosome pH and positioning defects in oligodendrocytes | Feng 2020 (PMID 32572497) |
| Tmem106b⁻/⁻ mouse (incl. CRISPR line) | Fewer OLIG2+ cells in the corpus callosum persisting with age; more cuprizone demyelination; impaired remyelination | Zhou 2020 (PMID 32504082) |
| Tmem106b-deficient mouse (12 months) | Lower galactosylceramide and sulfatide; higher GALC activity | Takahashi 2024 (PMID 39237682) |
| Zebrafish tmem106ba p.Asp252Asn knock-in | Dominant-negative hypomyelination and perinuclear lysosome clustering; tfeb loss restores myelination (at least in knockout fish) | Berdowski 2025 bioRxiv, doi:10.1101/2025.10.10.681547 |
| Patient fibroblasts | High LAMP1, impaired acidification, reduced cathepsin B | Ito 2018 (PMID 30643851) |
| FBD-102b oligodendroglial cells expressing D252N | Lysosomal mislocalisation, reduced mTOR signalling, blunted differentiation; rescued by hesperetin | Sawaguchi 2024 (PMID 39194695) |
| Oligodendroglial cell line (Alotaibi) | Lower myelin gene mRNA, less branching, more cell death | Alotaibi 2023 (PMID 36950148) |

**Limitations:**
- Mouse knockouts model loss of function, not the heterozygous dominant-negative human state.
- Some mouse studies describe knockouts as grossly normal (Ito 2018).
- No D252N knock-in mouse was found.
- Zebrafish data are a non-peer-reviewed preprint.
- The Alotaibi abstract mentions "zinc homeostasis" and contains a "TMEM163" typo, which suggests text carried over from TMEM163-HLD literature. Treat its mechanistic claims cautiously.

**Resources:** MGI ([OMIM:617964 disease page](https://www.informatics.jax.org/disease/OMIM:617964)), ZFIN, IMPC (Tmem106b line availability not verified).

---

## Key references

| PMID | Citation | Evidence type |
|---|---|---|
| 29186371 | Simons C et al. A recurrent de novo mutation in TMEM106B causes hypomyelinating leukodystrophy. *Brain* 2017 | Human |
| 29194508 | Zhou X, Rademakers R. TMEM106B and myelination: rare leukodystrophy families reveal unexpected connections. *Brain* 2017 | Commentary |
| — (doi:10.1093/brain/awy029) | Yan H et al. *Brain* 2018;141:e36. Chinese case; CpG hotspot | Human |
| 30643851 | Ito Y et al. Lysosomal dysfunction in TMEM106B hypomyelinating leukodystrophy. *Neurol Genet* 2018 | Human cells |
| — (doi:10.1016/j.braindev.2020.06.002) | Ikemoto S et al. *Brain Dev* 2020;42:603–606 | Human |
| 32572497 | Feng T et al. A role of the FTLD risk factor TMEM106B in myelination. *Brain* 2020 | Mouse / in vitro |
| 32504082 | Zhou X et al. Loss of TMEM106B leads to myelination deficits. *Brain* 2020 | Mouse |
| 36046422 | Solazzi R et al. Severe epilepsy and movement disorder may be early symptoms of TMEM106B-related HLD. *Neurol Genet* 2022 | Human |
| 36950148 | Alotaibi L, Alqasmi. *Glob Med Genet* 2023;10:38–41 | Human / in vitro |
| 39194695 | Sawaguchi S et al. HLD16-associated p.Asp252Asn blunts cell morphological differentiation. *Curr Issues Mol Biol* 2024 | In vitro |
| 39237682 | Takahashi H et al. Lysosomal TMEM106B interacts with galactosylceramidase. *Commun Biol* 2024 | Mouse / biochemistry |
| preprint | Berdowski W et al. TFEB-depletion rescues TMEM106B-related myelin defects in zebrafish. bioRxiv 2025 | Zebrafish |

**Sources:**
- [MedGen 1631337](https://ncbi.nlm.nih.gov/medgen/1631337)
- [MGI OMIM:617964](https://www.informatics.jax.org/disease/OMIM:617964)
- [LOVD HLD16](https://databases.lovd.nl/shared/diseases/06755)
- [LOVD variant](https://databases.lovd.nl/shared/variants/0000530597)
- [GeneBe](https://genebe.net/variant/hg38/7-12231904-G-A)
- [Expasy VAR_081068](https://web.expasy.org/variant_pages/VAR_081068.html)
- [NCBI Gene 54664](https://www.ncbi.nlm.nih.gov/gene/54664)
- [KEGG H00679](https://www.kegg.jp/entry/H00679)
- [Simons 2017 PMC5841038](https://pmc.ncbi.nlm.nih.gov/articles/PMC5841038)
- [Yan 2018, Brain e36](https://academic.oup.com/brain/article/141/5/e36/4850761)
- [Ito 2018 PMC6317987](https://pmc.ncbi.nlm.nih.gov/articles/PMC6317987)
- [Ikemoto 2020](https://www.bohrium.com/paper-details/a-recurrent-tmem106b-mutation-in-hypomyelinating-leukodystrophy-a-rapid-diagnostic-assay/812597599935660033-8875)
- [Solazzi 2022](https://katalog.lib.cas.cz/KNAV/EdsRecord/cmedm,36046422)
- [Alotaibi 2023](https://thieme-connect.de/products/ejournals/abstract/10.1055/s-0043-1764370)
- [Sawaguchi 2024 PMC11352280](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11352280/)
- [Feng 2020](https://vivo.weill.cornell.edu/display/pubid32572497)
- [Zhou 2020](https://pubmed.ncbi.nlm.nih.gov/32504082/)
- [Takahashi 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11377756)
- [Berdowski 2025 preprint](https://www.biorxiv.org/content/10.1101/2025.10.10.681547.full.pdf)
- [MHLW report](https://mhlw-grants.niph.go.jp/system/files/report_pdf/2.A%288%29%E3%80%80%E5%88%A5%E6%B7%BB%EF%BC%94p%2040-41_%E4%BD%90%E3%80%85%E6%9C%A8%E5%BE%81%E8%A1%8C.pdf)
- [Europe PMC REST search](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TMEM106B%20AND%20(hypomyelinating%20OR%20hypomyelination%20OR%20leukodystrophy)&resultType=core&format=json&pageSize=40)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 20 |
| On topic | 14 |
| Off topic | 0 |

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1093/brain/awx314`: "remarkably benign compared to other hypomyelinating disorders, with congenital nystagmus and mild motor delay"
  - Reference resolved but exposes no abstract or full text to search

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 35 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 2 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0054791` (2 mentions) - the report calls it "MONDO"; MONDO calls it **leukodystrophy, hypomyelinating, 16**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0005765` (1 mention) - the report calls it "Subcellular:** lysosomal membrane"; GO calls it **lysosomal membrane**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `Pathogenic`.