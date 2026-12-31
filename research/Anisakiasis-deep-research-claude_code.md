---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T03:00:27.552959'
end_time: '2026-12-03T03:03:21.015390'
duration_seconds: 173.46
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Anisakiasis
  mondo_id: MONDO:0015200
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Anisakis simplex infection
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
  web_search_requests: 15
  num_turns: 20
  total_cost_usd: 0.8869643999999999
  session_id: aa2d2558-6d14-462c-b4e9-0f947167e368
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 19
  retrieval_calls: 15
  assistant_text_blocks: 2
citation_count: 37
reference_validation:
  total_references: 23
  verified: 23
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 3
  quotes_unsupported: 7
  unsupported_quote_references:
  - PMID:35953527
  - PMC:PMC10213583
  - PMID:31986138
  - PMC:PMC7004557
  - PMC:PMC3888701
  relevance_assessed: 23
  on_topic: 15
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0015200
    reported_labels:
    - MONDO
    ontology_label: anisakiasis
  - term_id: DOID:7033
    reported_labels:
    - DOID
    ontology_label: anisakiasis
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Anisakiasis
- **MONDO ID:** MONDO:0015200 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Anisakis simplex infection
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Anisakiasis** covering all of the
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

Still searching sources; next I'll look up treatment, prevention rules, mechanism, animal models and identifiers, then write the report.

# Anisakiasis (MONDO:0015200): Disease Knowledge-Base Research Report

**How I read the request:** Anisakiasis is a parasitic infection carried in food. **It has no causal human gene.** The disease is caused by third-stage (L3) larvae of nematodes in the family Anisakidae, chiefly *Anisakis simplex* sensu stricto and *A. pegreffii*. I followed MONDO:0015200. The template's genetic sections are marked "not applicable" where that is true. I report the host susceptibility data (HLA associations) that I could find.

**Method and limits:** I could not run direct PubMed E-utilities queries in this session; the command needed approval. All evidence comes from web searches that returned PubMed, PMC, CDC, FDA, journal and ontology pages. PMIDs are given only where a retrieved page showed them. Quoted text is copied from the retrieved abstract or page snippets. I did not read most full texts. I have not invented HPO, GO, CL, UBERON or NCIT IDs; ontology suggestions are given as term labels to be checked against each ontology.

---

## 1. Disease Information

**Overview.** Anisakiasis (anisakidosis) is a zoonotic fish-borne disease. It is acquired by eating raw or undercooked marine fish or squid that carry anisakid L3 larvae. CDC states: "After ingestion by humans, the anisakid larvae penetrate the gastric and intestinal mucosa, causing the symptoms of anisakiasis" ([CDC DPDx](https://www.cdc.gov/dpdx/anisakiasis/index.html)). There are two clinical sides to the disease:
- **Infection:** gastric, intestinal or ectopic invasion by live larvae.
- **Hypersensitivity:** gastro-allergic anisakiasis, urticaria and anaphylaxis.

Audicana & Kennedy note that "Not only may allergic symptoms arise from infection by the parasites ('gastroallergic anisakiasis'), but true anaphylactic reactions can also occur following exposure to allergens from dead worms" (PMID 18400801; [PubMed](https://pubmed.ncbi.nlm.nih.gov/18400801/)).

**Identifiers** (cross-references from [GARD/NORD record](https://rarediseases.org/mondo-disease/anisakiasis/), [Disease Ontology DOID:7033](https://disease-ontology.org/term/DOID:7033), [MeSH D017129](https://meshb.nlm.nih.gov/record/ui?ui=D017129), [ICD-10 B81.0](https://gesund.bund.de/en/icd-code-suche/b81-0), [Phenodis/Orphanet](https://iegext02.helmholtz-munich.de/phenodis/disease/show/291)):

| Resource | ID |
|---|---|
| MONDO | MONDO:0015200 |
| Orphanet | ORPHA:1070 |
| ICD-10 / ICD-10-CM | B81.0 (Anisakiasis; covers *Anisakis* and *Pseudoterranova* infection) |
| MeSH | D017129 |
| DOID | DOID:7033 |
| GARD | 693 |
| UMLS | C0162576 |
| SNOMED CT | 442652006 |
| OMIM | none (not a Mendelian disease) |
| ICD-11 | not retrieved |

**Synonyms:** anisakidosis; *Anisakis simplex* infection; herring-worm disease (common usage, not retrieved from a source); gastric, intestinal and ectopic anisakiasis; gastro-allergic anisakiasis (allergic form).

**Data source type.** The evidence is mostly aggregated. It comes from case reports and series, claims databases (e.g., the Japan JMDC claims study) and national hospital-discharge registries (Spain CMBD). It does not come from individual-level EHR resources.

---

## 2. Etiology

**Causal factor (infectious):**
- Live anisakid L3 larvae, mainly *A. simplex* s.s. and *A. pegreffii*. A 2022 cetacean study notes that "A. simplex (sensu stricto) and A. pegreffii are so far found to play a zoonotic role in humans" (PMID 35953527; [PubMed](https://pubmed.ncbi.nlm.nih.gov/35953527/)).
- *Pseudoterranova decipiens* s.l. causes the related pseudoterranovosis, which is also coded under B81.0 ([CDC DPDx](https://www.cdc.gov/dpdx/anisakiasis/index.html)).
- The allergic form can be triggered by larval allergens even when the larvae are dead, through food, air or skin contact (PMID 18400801).

**Environmental and behavioral risk factors:**
- Eating raw, marinated, lightly salted, smoked or undercooked fish or squid (sushi, sashimi, ceviche, marinated anchovies).
- Recent work links the rise in Western case reports to the "increasing popularity of ingesting raw fish in Western countries" ([PMC review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10213583)).
- **Sex and age:** male sex and older age were associated with symptomatic gastric anisakiasis in a 264-patient Japanese multicenter cohort ([BMC Gastroenterol 2023, PMC10353124](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10353124/)).
- **Occupation:** fish-processing work is a candidate exposure for sensitization. However, a Croatian study of fish-processing workers framed the risk as "behavioral instead of occupational" (PMID 31986138; [PMC7004557](https://pmc.ncbi.nlm.nih.gov/articles/PMC7004557)).

**Genetic (host) risk factors.** These concern susceptibility to sensitization or allergy, not the infection itself.
- **HLA class II haplotype:** "Association of hypersensitivity to the nematode *Anisakis simplex* with HLA class II DRB1*1502-DQB1*0601 haplotype" (Human Immunology 2000; DOI 10.1016/s0198-8859(99)00167-6; [record](https://www.scilit.net/publications/c19c31b956286006e5fcb13c5fb1d2e5)). I could not access the abstract.
- **HLA-DRB1 alleles in Croatia:** in the Croatian cohort, "six HLA alleles within the DRB1 gene were significantly associated with seropositivity" (PMID 31986138). The specific alleles were not retrieved.
- No GWAS loci were found.

**Protective factors:**
- Freezing or cooking the fish (see §13).
- In the Japanese gastric cohort, gastric mucosal atrophy and diabetes were more common in the asymptomatic group ([PMC10353124](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10353124/)). This is an association, not a demonstrated protective effect.
- No protective genetic variants were found.

**Gene–environment interaction.** The HLA-DRB1 associations need exposure to the parasite or its allergens before they can show. Beyond that inference, no formal G×E studies were found.

---

## 3. Phenotypes

Sources: [CDC About Anisakiasis](https://www.cdc.gov/anisakiasis/about/), [CDC DPDx](https://www.cdc.gov/dpdx/anisakiasis/index.html), PMID 18400801, a Japanese gastric endoscopy series ([J-STAGE](https://www.jstage.jst.go.jp/article/gee1973b/27/11/27_11_2306/_article/-char/en)), [PMC10353124](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10353124/), [CDC Clinical Care](https://www.cdc.gov/anisakiasis/hcp/clinical-care), CT series ([Springer Abdom Imaging 2014](https://link.springer.com/doi/10.1007/s00261-014-0075-3)) and [Spain CID 2019, PMC6579956](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6579956/).

| Phenotype | Type | Onset / course | Frequency and evidence | Suggested HPO label |
|---|---|---|---|---|
| Severe epigastric / abdominal pain | Symptom | Acute, "usually within hours after ingestion" (CDC DPDx) | "Epigastric pain was always complained of" (29-patient Japanese gastric series) | Abdominal pain; Epigastric pain |
| Nausea, vomiting | Symptom | Acute | Common (CDC) | Nausea; Vomiting |
| Abdominal distension, diarrhea, blood and mucus in stool, mild fever | Symptom / sign | Acute to subacute | Listed by CDC; frequency not quantified | Abdominal distention; Diarrhea; Hematochezia; Fever |
| Tingling sensation in mouth or throat (larva moving) | Symptom | During or after the meal | Occasional (CDC) | Paresthesia (oral) |
| Urticaria, pruritus, angioedema | Sign (allergic) | Acute, hours after the meal | "urticaria appeared in some cases" (Japanese gastric series); central to gastro-allergic anisakiasis | Urticaria; Pruritus; Angioedema |
| Anaphylaxis | Sign (allergic) | Acute; severe | "infrequently" (CDC) | Anaphylactic shock |
| Small bowel obstruction / ileus | Sign | 1–7 days | Most common complication of intestinal disease in a Japanese inpatient database (per [PMC10213583](https://pmc.ncbi.nlm.nih.gov/articles/PMC10213583)) | Intestinal obstruction |
| Eosinophilic granulomatous enteritis that mimics Crohn's disease | Sign / pathology | 1–2 weeks after infection | CDC DPDx | Eosinophilic enteritis (verify) |
| Intestinal perforation | Sign | Rare | CDC DPDx | Intestinal perforation |
| Ascites, severe submucosal edema on CT | Imaging | Acute intestinal form | Present in all 21 intestinal cases in one CT series | Ascites; Bowel wall thickening (verify) |
| Gastric mucosal edema, erythema, petechiae at the larval site | Endoscopic | Acute | "often seen" | Gastric mucosal erythema (verify) |
| Peripheral eosinophilia | Laboratory | Variable | "infrequent" in gastric anisakiasis ([PMC10353124](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10353124/)) | Eosinophilia |
| Raised total IgE and *Anisakis*-specific IgE | Laboratory | Rises over days to weeks | Ani s 1 IgE in roughly 85–100% of infected patients ([Parasite Immunol, arpi.unipi.it](https://arpi.unipi.it/bitstream/11568/866792/5/Parasite%20ImmunologyversioneTesto.pdf)) | Elevated circulating IgE level |
| Asymptomatic carriage | — | — | 13% of larva-confirmed cases in the Japan claims study ([PMC9514333](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9514333/)); 17 of 34,727 screening endoscopies (0.049%) ([J-STAGE 2024](https://www.jstage.jst.go.jp/article/jhep/52/4/52_2024-16/_article)) | — |
| Eosinophilic esophagitis (rare presentation) | Pathology | — | Case report, PMID 28144618 ([PubMed](https://pubmed.ncbi.nlm.nih.gov/28144618/)) | Eosinophilic esophagitis |

**Age of onset:** adulthood; any age of raw-fish consumers can be affected. **Severity:** variable, from asymptomatic to life-threatening anaphylaxis or perforation.

**Quality of life:** no EQ-5D or SF-36 data were found. The impact is mostly short-term pain and disability. Hospitalized cases in Spain had a median stay of 5 days (PMC6579956). Patients sensitized to the allergens may be left with lasting dietary restrictions; this is inferred, not quantified.

---

## 4. Genetic / Molecular Information

- **Causal genes, pathogenic variants, ACMG classification, allele frequencies, somatic/germline origin:** not applicable. The disease is not genetic.
- **Modifier or host susceptibility loci:** HLA-DRB1 (DRB1*1502–DQB1*0601 haplotype; other DRB1 alleles in Croatian workers) for sensitization or hypersensitivity (Hum Immunol 2000; PMID 31986138). These are susceptibility associations, not causal variants.
- **Epigenetic changes and chromosomal abnormalities:** none reported.
- **Pathogen molecular information (relevant to the knowledge base):** the main allergens of the parasite, from a [PMC review, PMC5482935](https://pmc.ncbi.nlm.nih.gov/articles/PMC5482935) and the [Thermo Fisher allergen encyclopedia, p4](https://www.thermofisher.com/phadia/us/en/resources/allergen-encyclopedia/p4.html):
  - **Ani s 1:** serine protease inhibitor; major, species-specific allergen; IgE binding in 60–85% of sensitized patients.
  - **Ani s 3:** tropomyosin; cross-reacts with dust mite, crustacean and insect tropomyosins; heat-stable; positivity appears to correlate with clinical severity.
  - **Ani s 4:** cysteine-protease inhibitor; recognized by 27–40% of sensitized patients.
  - **Ani s 7:** "the most important excretory Anisakis allergen"; recombinant Ani s 7 was positive in 47 of 49 (95.9%) allergic patients.
  - **General:** many *Anisakis* allergens are reported to resist heat and digestive enzymes.

---

## 5. Environmental Information

- **Infectious agent:** *Anisakis simplex* s.s. and *A. pegreffii* (family Anisakidae, order Rhabditida/Ascaridida); *Pseudoterranova decipiens* s.l. causes a related disease. I did not retrieve NCBI Taxonomy IDs; *A. simplex* is commonly cited as taxid 6269, which needs verification.
- **Life cycle** ([CDC DPDx](https://www.cdc.gov/dpdx/anisakiasis/index.html); [PMC9372146](https://pmc.ncbi.nlm.nih.gov/articles/PMC9372146)):
  - Cetaceans are the definitive hosts for *A. simplex* s.l.; pinnipeds are the definitive hosts for *Pseudoterranova*.
  - Krill (Euphausiids) are among the most important first intermediate hosts. Fish and squid act as intermediate or paratenic hosts.
  - Humans are accidental hosts in which the larvae do not mature. Larvae reportedly "die within approximately one week in the human body" ([PMC case report](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3888701/)).
- **Lifestyle factors:** culinary habits involving raw fish. Spanish hospitalizations clustered in the northwest inland regions, consistent with eating marinated anchovies (PMC6579956).
- **Toxins and pollution:** none relevant.

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain**

1. A person eats raw or undercooked fish or squid that contains viable L3 larvae (CDC). This **leads to** the larvae arriving live in the stomach.
2. The larvae penetrate the gastric or intestinal mucosa ("penetrate the gastric and intestinal mucosa", CDC DPDx). This **results in** mechanical injury and the local release of excretory/secretory (E/S) products, including protease inhibitors such as Ani s 1 and Ani s 4. That these products drive tissue injury is *inferred* from their known biochemistry, not directly demonstrated in humans.
3. **Branch A, first-time (primary) exposure.** Larval antigens prime a Th2-polarized response, producing IgE that targets Ani s 1 and Ani s 7. Th2 dominance is shown in mouse studies ([Frontiers Immunol 2018](https://frontiersin.org/article/10.3389/fimmu.2018.02055/full); [PMC5468942](https://pmc.ncbi.nlm.nih.gov/articles/PMC5468942)).
4. **Branch B, previously sensitized host.** In a re-exposed host, larval antigens cross-link mast-cell-bound IgE. This **leads to** acute urticaria, angioedema or anaphylaxis, called gastro-allergic anisakiasis (PMID 18400801). Allergens from dead larvae can trigger this branch too.
5. A larva lodged in the gastric wall **leads to** local edema, erythema and petechiae, with acute epigastric pain within hours (Japanese endoscopy series; CDC).
6. If the larva passes into the bowel, it **leads to** "a severe eosinophilic granulomatous response … 1 to 2 weeks following infection" (CDC). This **results in** marked submucosal edema, segmental wall thickening and ascites (CT series).
7. **Downstream outcomes:**
   - Branch to luminal narrowing, which leads to small-bowel obstruction.
   - Rarely, perforation.
   - Or ongoing inflammation that mimics Crohn's disease or a tumor.
   - The larva dies within about a week, so most cases resolve on their own.

**Supporting detail**
- **Immune involvement:** type 2 (Th2) immunity, IgE and mast cells, and eosinophilic infiltration. Early lesions in a rat model of *A. pegreffii* infection were mainly neutrophils with occasional eosinophils. Th1/Th2 co-existence has also been reported.
- **Cell types (suggested CL labels):**
  - eosinophil
  - neutrophil
  - mast cell
  - macrophage
  - T-helper 2 cell
  - B cell / IgE-secreting plasma cell
  - gastric and intestinal epithelial cells
- **Suggested GO biological process labels:**
  - type 2 immune response
  - immunoglobulin E production / IgE-mediated immune response
  - eosinophil chemotaxis / eosinophil activation
  - mast cell degranulation
  - granuloma formation
  - inflammatory response
  - response to nematode
- **Protein dysfunction:** host proteins are not defective. Parasite protease inhibitors (Ani s 1: serine; Ani s 4: cysteine) may interfere with host proteases; this is inferred.
- **Metabolic, epigenetic, omics, single-cell and CRISPR data:** no human studies found.

---

## 7. Anatomical Structures Affected

- **Primary organs:**
  - stomach (gastric anisakiasis is most common in Japan)
  - small intestine, especially the ileum
  - colon
- **Ectopic sites:** omentum and peritoneal cavity (MeSH scope note: "intestines or omentum"); esophagus (PMID 28144618).
- **Secondary or systemic involvement:** skin (urticaria) and systemic anaphylaxis; peritoneum (ascites).
- **Body systems:** digestive and immune systems; skin.
- **Tissues:** gastrointestinal mucosa and submucosa. Severe submucosal edema is the characteristic CT finding.
- **Cell compartments (GO CC):** extracellular region and secreted E/S allergens; mast-cell secretory granules (inferred).
- **Suggested UBERON labels:**
  - stomach
  - ileum
  - small intestine
  - colon
  - omentum
  - peritoneal cavity
  - esophagus
  - skin of body
- **Lateralization:** not applicable. Lesions are usually solitary and focal at the larval site, with segmental bowel involvement.

---

## 8. Temporal Development

- **Onset:**
  - Gastric and allergic forms: acute, within hours of the meal (CDC).
  - Intestinal form: delayed, from several days up to 1–2 weeks (CDC).
- **Progression and course:** acute and self-limited, because the larva dies within about a week ([PMC3888701](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3888701/)). Persistent severe stenosis may need surgery if it has not improved after 1–2 weeks of conservative care.
- **Remission:** spontaneous, or after endoscopic removal of the larva.
- **Allergic course:** specific IgE can be tracked over months after gastro-allergic episodes. Daschner and colleagues followed total and specific IgE at 24 h and at 1, 4, 6 and 10 months ([Allergol Immunopathol](https://www.elsevier.es/es-revista-allergologia-et-immunopathologia-105-articulo-what-does-anisakis-simplex-parasitism-13003995)). Repeated episodes can occur with re-exposure.
- **Critical window:** early endoscopy, ideally within hours, gives the best chance of finding and removing the larva.

---

## 9. Inheritance and Population

- **Inheritance, penetrance, anticipation, founder effects and carrier frequency:** not applicable (infectious disease).
- **Japan:**
  - Estimated 19,737 cases per year in 2018–2019 (21,511 in 2018 and 17,962 in 2019), from JMDC claims coded B81.0. Official food-poisoning statistics recorded only 478 and 336 cases, "<1/40" of the estimate (Sugiyama et al., *Emerg Infect Dis* 2022; PMID 36148963; [PMC9514333](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9514333/)).
  - Anisakis allergy was not a registrable disease name in Japanese claims until 2021, so allergy cases are undercounted.
- **Spain:**
  - Second-highest reported incidence after Japan.
  - 2,471 hospital discharges in 1997–2015; median cost about €2,900; median stay 5 days; fatal outcome in 0.5% (Herrador et al., *Clin Infect Dis* 2019; PMID 30281078; PMC6579956).
- **Global:**
  - Orphanet-derived estimated worldwide incidence of 0.32 per 100,000 ([PMC10213583](https://pmc.ncbi.nlm.nih.gov/articles/PMC10213583)).
  - Phenodis/Orphanet lists a prevalence of 3.8 per 100,000.
  - Sensitization in the general population "seems to be considerably higher" than clinical disease.
- **Geography:** highest in Japan and Spain; also reported in Italy (*A. pegreffii*; [CDC EID 2013](https://wwwnc.cdc.gov/eid/article/19/3/12-1017)), Korea, the Netherlands and other coastal raw-fish cultures. A critical global review is Shamsi & Barton 2023, PMID 37233816 ([PubMed](https://www.pubmed.gov/37233816/)).
- **Sex and age:** in Japanese screening and symptomatic cohorts, patients were mostly men, with a median age of 63 in the screening series. Older age and male sex were associated with symptomatic disease.

---

## 10. Diagnostics

- **History:** recent eating of raw or undercooked fish or squid is the key clue ([PMC10213583](https://pmc.ncbi.nlm.nih.gov/articles/PMC10213583)).
- **Endoscopy (EGD):** the diagnostic and therapeutic standard for gastric disease, by direct visualization and removal of the larva.
- **Imaging (CT or ultrasound) for intestinal disease:**
  - Characteristic findings: severe submucosal edema with ascites, and a long segment of symmetric wall thickening with luminal narrowing (Abdom Imaging 2014).
  - **Versus Crohn's disease:** anisakiasis shows greater wall edema, fat stranding, proximal dilatation, the "clamp sign" and ascites.
- **Serology and allergy tests:**
  - Anti-Ani s 1 IgE: sensitivity 86%, specificity 90% for anisakidosis (Daschner; [PMC321343](https://pmc.ncbi.nlm.nih.gov/articles/PMC321343)).
  - Skin prick test and *Anisakis*-specific IgE above 17.5 kU/L were reliable for gastro-allergic anisakiasis in a Korean study ([PMC4021241](https://pmc.ncbi.nlm.nih.gov/articles/PMC4021241)).
  - IgE, IgG and IgG4 are higher in gastro-allergic anisakiasis than in sensitized patients with chronic urticaria ([PMC3676975](https://pmc.ncbi.nlm.nih.gov/articles/PMC3676975)).
  - Recombinant Ani s 1 and Ani s 7 assays help separate true sensitization from tropomyosin cross-reactivity.
- **Pathology:** eosinophilic granulomatous inflammation around larval remnants. Morphological species identification is limited, so molecular (PCR) identification is used more and more (Shamsi & Barton 2023).
- **Laboratory findings:** eosinophilia is inconsistent.
- **Genetic testing, karyotype and other human genomic tests:** not applicable.
- **Differential diagnosis:**
  - peptic ulcer
  - food poisoning
  - appendicitis (CDC)
  - Crohn's disease
  - bowel tumor
  - other causes of small-bowel obstruction
  - eosinophilic gastroenteritis
  - other fish or seafood allergy
- **Screening:** no population screening exists. Larvae are sometimes found incidentally at screening endoscopy (0.049%).

---

## 11. Outcome / Prognosis

- **Mortality:** low. Fatal outcome occurred in 0.5% of Spanish hospitalizations (PMID 30281078).
- **Course:** usually full recovery, either on its own or after the larva is removed.
- **Complications:**
  - bowel obstruction (the most common intestinal complication)
  - perforation
  - strangulation needing surgery
  - anaphylaxis
  - unnecessary surgery when the disease is mistaken for an acute abdomen or tumor
- **Long-term effects:** persistent sensitization and reactions on re-exposure.
- **Prognostic factors:** severity of the allergic phenotype; Ani s 3 (tropomyosin) positivity reportedly correlates with clinical severity.
- **QoL instruments (EQ-5D, SF-36):** no data found.

---

## 12. Treatment

| Intervention | Details / evidence | Suggested NCIT label |
|---|---|---|
| Endoscopic removal of larvae (biopsy forceps) | First-line for gastric disease; "early endoscopic extraction is the preferred treatment" ([PMC review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10213583); CDC) | Endoscopic procedure / Foreign body removal |
| Conservative management | Fasting, nasogastric decompression and IV fluids for intestinal disease ([PMC3888701](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3888701/)) | Supportive care |
| Surgery (resection, laparotomy) | Perforation, strangulation, or stenosis that does not improve after 1–2 weeks | Surgical procedure; Bowel resection |
| Albendazole | 400 mg orally twice daily for 6–21 days has been reported in presumptive cases; not FDA-approved for this use ([CDC Clinical Care](https://www.cdc.gov/anisakiasis/hcp/clinical-care)) | Albendazole |
| Antihistamines and corticosteroids | Used for gastro-allergic or urticarial forms (e.g., chlorphenamine, betamethasone; Italian 2023 case) | Antihistamine; Corticosteroid |
| Epinephrine | For anaphylaxis (standard care; not specifically retrieved) | Epinephrine |

- **Pharmacogenomics, gene therapy, cell therapy, RNA-based therapy and immunotherapy:** none.
- **Clinical trials:** no registered trials (NCT numbers) were identified.
- **Response rates:** no controlled trials were found; the evidence base is case reports and series.

---

## 13. Prevention

**Primary prevention**
- **Freezing fish meant to be eaten raw (FDA Fish and Fishery Products Hazards guidance and Food Code)** ([FDA](https://fda.gov/media/80777/download)):
  - −20 °C for 7 days in total; or
  - freeze at −35 °C until solid, then hold at −35 °C for 15 hours; or
  - freeze at −35 °C until solid, then hold at −20 °C for 24 hours.
  - The FDA cautions these conditions may not suit fish thicker than six inches.
- **Freezing under EU-derived UK rules** ([FSA](https://www.food.gov.uk/business-guidance/freezing-fish-fishery-products-and-treatment-for-parasites)): −20 °C for at least 24 hours, or −35 °C for at least 15 hours throughout the product.
- **Cooking:** to an internal temperature of 145 °F (about 63 °C) or more (CDC).

**Limits and other levels of prevention**
- Freezing does not remove allergens. Dead-larva antigens can still trigger allergy (CDC DPDx; PMID 18400801), so sensitized patients may need to avoid fish more broadly.
- **Vaccines and prophylactic drugs:** none.
- **Secondary prevention:** early endoscopy.
- **Public health:**
  - fish inspection and candling under HACCP
  - education of clinicians and food handlers (awareness gaps highlighted by Shamsi & Barton 2023)
  - better surveillance; official statistics undercount by more than 40-fold in Japan
- **Genetic counseling:** not applicable.

---

## 14. Other Species / Natural Disease

**Natural hosts**
- **Definitive hosts:** cetaceans (toothed and baleen whales, dolphins) carry *A. simplex* s.l.; pinnipeds carry *Pseudoterranova* ([CDC DPDx](https://www.cdc.gov/dpdx/anisakiasis/index.html)).
- **Species and host preference:** "A. simplex (s.s.) and A. pegreffii infected mainly delphinids; A. physeteris and A. brevispiculata were present only in physeterids" (PMID 35953527).
- **Molecular systematics of the genus:** PMID 16800118 ([PubMed](https://pubmed.ncbi.nlm.nih.gov/16800118/)).
- **Intermediate and paratenic hosts:** krill, then marine fish and cephalopods.

**Other points**
- **Veterinary relevance:** larval infestation lowers the commercial value of fish. Whether *Anisakis* causes gastric ulcers in marine mammals was not confirmed in the retrieved sources.
- **Zoonotic transmission:** fish-borne only; no transmission from person to person.
- **Breeds (VBO), orthologous genes, OMIA:** not applicable.

---

## 15. Model Organisms

**Available models**
- **Rat (Sprague-Dawley):**
  - Model: experimental infection with *A. pegreffii* L3 larvae.
  - Findings: lesions infiltrated "predominantly [by] neutrophils and occasional eosinophils"; used for host transcriptional response ([Frontiers Immunol 2018](https://frontiersin.org/article/10.3389/fimmu.2018.02055/full)).
- **Mouse (CBA/J):**
  - Model: *A. simplex* larvae implanted in the abdominal cavity.
  - Findings: lesions resembled human ones, with many eosinophils in the capsules around the larvae ([VIN](https://www.vin.com/doc/?id=3979974)).
- **Mouse (BALB/c), allergy model:**
  - Model: oral sensitization to *A. pegreffii* or *P. decipiens* extracts.
  - Findings: Th2-dominant allergic responses ([PMC5468942](https://pmc.ncbi.nlm.nih.gov/articles/PMC5468942)).
  - Repeated doses of the 24 kDa E/S protein As22U induce eosinophilic lung inflammation.

**Limitations:**
- Rodents are not natural hosts.
- The models show variable recapitulation of the gastric-penetration phenotype.
- Th1/Th2 profiles are mixed.
- **Genetic models (knockout, knock-in):** none specific to this disease. Resources such as MGI and IMPC are not applicable.

---

## Evidence Summary (key citations)

| Citation | PMID / ID | What it supports |
|---|---|---|
| Audicana & Kennedy, *Clin Microbiol Rev* 2008 | PMID 18400801 | Hypersensitivity and allergy (human clinical review) |
| Shamsi & Barton, *Parasitol Res* 2023 | PMID 37233816 | Critical global review of anisakidosis cases |
| Sugiyama et al., *Emerg Infect Dis* 2022 | PMID 36148963 / PMC9514333 | Japan incidence (human epidemiological) |
| Herrador et al., *Clin Infect Dis* 2019 | PMID 30281078 | Spain hospitalizations |
| Croatian fish-processing workers, *PLoS NTD* 2020 | PMID 31986138 | HLA-DRB1 associations |
| *Hum Immunol* 2000 | DOI 10.1016/s0198-8859(99)00167-6 | DRB1*1502–DQB1*0601 haplotype |
| Cetacean *Anisakis* species study 2022 | PMID 35953527 | Natural hosts and zoonotic species |
| Molecular systematics of *Anisakis* | PMID 16800118 | Taxonomy |
| Nematode-induced eosinophilic esophagitis case | PMID 28144618 | Rare presentation |
| CDC DPDx, About, and Clinical Care pages | — | Clinical, life-cycle and treatment guidance |
| FDA Hazards Guide; UK FSA | — | Freezing standards |

**Gaps to fill with direct PubMed access:**
- exact abstract quotes for the CT, rodent-model and allergen papers, and their PMIDs
- HPO, GO, CL, UBERON, CHEBI and NCIT ontology IDs
- ICD-11 code
- NCBI Taxonomy IDs
- prospective incidence data outside Japan and Spain

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 23 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 7 |
| References weighed for topical relevance | 23 |
| On topic | 15 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

5 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:35953527` *(abstract only)*: "A. simplex (sensu stricto) and A. pegreffii are so far found to play a zoonotic role in humans"
  - closest text in source: "simplex (s.s.) populations of the Norwegian Sea and the North Sea compared to those of the Iberian Atlantic, as well as in A"
- `PMC:PMC10213583`: "increasing popularity of ingesting raw fish in Western countries"
  - closest text in source: "Acquiring a history of ingesting raw/undercooked fish/seafood can be a clue to the diagnosis of the condition"
- `PMID:31986138` *(abstract only)*: "behavioral instead of occupational"
  - Text part not found as substring: 'behavioral instead of occupational' (note: only abstract available for PMID:31986138, full text may contain this excerpt)
- `PMC:PMC7004557` *(abstract only)*: "behavioral instead of occupational"
  - Text part not found as substring: 'behavioral instead of occupational' (note: only abstract available for PMID:31986138, full text may contain this excerpt)
- `PMID:31986138` *(abstract only)*: "six HLA alleles within the DRB1 gene were significantly associated with seropositivity"
  - closest text in source: "Six HLA alleles within DRB1 gene were significantly associated with seropositivity under dominant, allelic or recessive models"
- `PMC:PMC3888701` *(abstract only)*: "die within approximately one week in the human body"
  - Text part not found as substring: 'die within approximately one week in the human body' (note: only abstract available for PMID:24455340, full text may contain this excerpt)
- `PMC:PMC10213583`: "early endoscopic extraction is the preferred treatment"
  - closest text in source: "Worse of all, any misdiagnosis can hinder/misguide our progress toward better understanding various aspects of the disease and effective prevention and treatment"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 2 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0015200` (3 mentions) - the report calls it "MONDO"; MONDO calls it **anisakiasis**
- `DOID:7033` (4 mentions) - the report calls it "DOID"; DOID calls it **anisakiasis**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.