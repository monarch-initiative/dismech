---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T00:39:10.715070'
end_time: '2026-12-04T00:42:57.547159'
duration_seconds: 226.83
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Nonsyndromic Congenital Nail Disorder 1
  mondo_id: MONDO:0008060
  category: Genetic
  causal_genes: FZD6
  omim_id: OMIM:161050
  synonyms: nail disorder, nonsyndromic congenital, type 10; nonsyndromic congenital
    nail disorder type 1; nonsyndromic congenital nail disorder type 10; onychodystrophy
    totalis; FZD6 inherited isolated nail anomaly; inherited isolated nail anomaly
    caused by mutation in FZD6; nonsyndromic congenital nail disorder 10; twenty-nail
    dystrophy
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
  web_search_requests: 6
  num_turns: 11
  total_cost_usd: 0.8101229850000001
  session_id: 5ebe7d8a-d242-4aef-af6d-e8a65023c4ab
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 24
  retrieval_calls: 22
  assistant_text_blocks: 2
citation_count: 9
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 14
  on_topic: 12
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0008060
    reported_labels:
    - MONDO
    ontology_label: nonsyndromic congenital nail disorder 1
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Nonsyndromic Congenital Nail Disorder 1
- **MONDO ID:** MONDO:0008060 (if available)
- **Causal gene(s):** FZD6
- **OMIM:** OMIM:161050
- **Synonyms:** nail disorder, nonsyndromic congenital, type 10; nonsyndromic congenital nail disorder type 1; nonsyndromic congenital nail disorder type 10; onychodystrophy totalis; FZD6 inherited isolated nail anomaly; inherited isolated nail anomaly caused by mutation in FZD6; nonsyndromic congenital nail disorder 10; twenty-nail dystrophy
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Nonsyndromic Congenital Nail Disorder 1** covering all of the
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

Gathering abstracts and PMIDs for the main FZD6 papers.

**Interpretation note:** This report covers the disorder defined by **MONDO:0008060 / OMIM 161050**, caused by biallelic variants in **FZD6** (frizzled class receptor 6, 8q22.3). The public resources disagree about the name. NCBI MedGen titles the record "Twenty nail dystrophy (NDNC1; NDNC10, FORMERLY)". It maps that record to OMIM 161050, ORPHA79153, MONDO:0008060, SNOMED CT 238719003 and FZD6 (GeneID 8323) ([MedGen 96056](https://www.ncbi.nlm.nih.gov/medgen/96056)). MedlinePlus calls the disorder "nonsyndromic congenital nail disorder 10" and links it to OMIM 161050 ([MedlinePlus](https://medlineplus.gov/genetics/condition/nonsyndromic-congenital-nail-disorder-10)). Primary papers from 2016 and 2019 cite OMIM #614157 for NDNC10 (PMID 27786367; PMID 30642273). I infer, but have not confirmed in OMIM itself, that the FZD6 disorder is now catalogued under 161050. The MedGen definition still calls twenty-nail dystrophy "an autosomal dominant nail dystrophy", which appears to be older NDNC1 text. Every FZD6 family reported so far shows **autosomal recessive** inheritance. I followed the FZD6 identifiers throughout.

**Method limits:** PubMed abstract pages were blocked by a cookie wall. Quotes therefore come from PMC full texts or publisher pages. Ontology identifiers (HP, GO, CL, UBERON, NCIT) were not retrieved in this session, so I give term labels only, and they need ID lookup before curation.

---

# Nonsyndromic Congenital Nail Disorder 1 (FZD6-related isolated recessive nail dysplasia)

## 1. Disease information

**Overview.** This is a rare, isolated (non-syndromic), congenital or early-infantile nail dystrophy that usually affects all twenty nails. Biallelic loss-of-function variants in **FZD6** cause it. FZD6 is a Wnt receptor of the Frizzled family. MedlinePlus describes it this way: *"Affected individuals have extremely thick nails (onychauxis) that separate from the underlying nail bed (onycholysis) and can appear claw-like"* ([MedlinePlus](https://medlineplus.gov/genetics/condition/nonsyndromic-congenital-nail-disorder-10)).

**Identifiers retrieved:**

| Resource | ID |
|---|---|
| MONDO | MONDO:0008060 |
| OMIM | 161050 (papers also cite #614157 for NDNC10) |
| Orphanet | ORPHA:79153 |
| SNOMED CT | 238719003 (twenty nail dystrophy) |
| UMLS/MedGen | C0406443 / 96056 |
| Gene | FZD6, NCBI Gene 8323, 8q22.3 |
| ICD-10/ICD-11, MeSH | Not retrieved. No disease-specific code was found. Nail disorders usually fall under the generic congenital nail anomaly categories. |

**Synonyms:** NDNC1; NDNC10; nonsyndromic congenital nail disorder 10; twenty-nail dystrophy; claw-shaped nails; onychauxis, hyponychia and onycholysis; isolated recessive nail dysplasia (IRND); onychodystrophy totalis ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/96056); [MedlinePlus](https://medlineplus.gov/genetics/condition/nonsyndromic-congenital-nail-disorder-10)).

**Data source type:** All of this knowledge comes from aggregated family case reports (about 11 families). No EHR or registry data exist.

## 2. Etiology

- **Causal factor:** The cause is purely genetic. Homozygous or compound heterozygous FZD6 variants are found in consanguineous and non-consanguineous families.
  - Fröjmark et al. 2011 (Am J Hum Genet; PMID 21665003): *"DNA sequence analysis revealed homozygous nonsense and missense mutations in FZD6, the gene encoding Frizzled 6."* The study involved two consanguineous Pakistani pedigrees.
  - Naz et al. 2012 (Br J Dermatol; PMID 22211385): *"identified a homozygous nonsense mutation c.1750G>T (p.E584X) in the frizzled 6 (FZD6) gene in all affected individuals."*
- **Genetic risk factors:** Biallelic FZD6 pathogenic variants (Section 4). Parental consanguinity is the main family-level risk factor; most reported families are consanguineous.
- **Environmental risk factors, protective factors, gene–environment interactions:** None reported. None of the retrieved literature describes environmental contributors, protective variants or modifier genes.

## 3. Phenotypes

The phenotype is restricted to the nails. Feature labels below follow MedGen's HPO-derived list and the case reports. HP identifiers need to be looked up.

| Phenotype (suggested HPO label) | Type | Onset | Frequency | Evidence |
|---|---|---|---|---|
| Nail dysplasia | Clinical sign | Birth to infancy | All affected (≈100%) | MedGen; all reports |
| Thick nail / hypertrophy of nail (onychauxis) | Sign | Infancy | Very frequent | MedlinePlus; PMID 21665003 |
| Onycholysis | Sign | Infancy or childhood | Very frequent | Kasparis 2016: *"variable degree of nail dystrophy, manifesting primarily as subungual hyperkeratosis and onycholysis"* (PMID 27786367) |
| Subungual hyperkeratosis | Sign | Infancy | Frequent | PMID 27786367 |
| Onychogryposis / claw-shaped nails | Sign | Infancy, about age 1 | Frequent | MedGen; Mousavi-Asl 2019 (PMID 31497560) |
| Hyponychia | Sign | Congenital | Frequent | OMIM synopsis via MedlinePlus synonym |
| Trachyonychia (rough or cracked nails) | Sign | Childhood | Occasional | MedGen |
| Involvement of all 20 nails | Distribution | — | Typical | *"all 20 nails were similarly affected"* (PMID 27786367) |

- **Severity and progression:** Expressivity is variable within families. The condition is lifelong and was not reported to progress beyond childhood. Nail overgrowth develops over the first months to years.
- **Age at onset (Kasparis 2016; PMID 27786367):**
  - One family: *"noticed in all affected siblings at 6–8 weeks of age."*
  - Another patient: *"developed overgrowth and abnormal conformation of all nails when she was 3 months old."*
  - A third: *"born with thickening of and dark edges to his nails."*
- **Quality of life:** No formal QoL studies (EQ-5D, SF-36) exist. Likely effects are cosmetic distress and possible difficulty with fine manual tasks or footwear; this is an inference, not measured.
- **Incidental note:** One Turkish adult proband had uveitis treated as ocular tuberculosis (PMID 30642273). The authors did not establish that it was part of the disorder.

## 4. Genetic and molecular information

**Gene:** *FZD6*, frizzled class receptor 6. It is a seven-transmembrane Wnt receptor (NCBI Gene 8323; HGNC ID not retrieved).

**Reported variants** (compiled from PMIDs 21665003, 22211385, 22861124, 27786367, 30642273 and 31497560):

| Variant | Type | Zygosity | Origin and families | Source |
|---|---|---|---|---|
| c.1750G>T, p.(Glu584*) | Nonsense | Homozygous | Pakistan: Fröjmark F1 (4 affected); Naz (2 families) | PMID 21665003; 22211385 |
| c.1531C>T, p.(Arg511Cys) | Missense | Homozygous | Pakistan: Fröjmark F2 (7 affected); Iran (Ardabil) | PMID 21665003; 31497560 |
| c.1265/1266G>A, p.(Gly422Asp) | Missense, transmembrane domain | Homozygous | Pakistan | Raza et al. 2013, Br J Dermatol 168:422 (PMID 22861124). Sources disagree on c.1265 vs c.1266. |
| p.(Arg509*) | Nonsense | Homozygous | One family | Cited in PMID 27786367; primary PMID not retrieved |
| p.(Arg96Cys)/p.(Glu438Lys) | Missense | Compound heterozygous | One family | Cited in PMID 27786367; primary PMID not retrieved |
| c.1676_1683delGAACCAGC, p.(Gly559Aspfs*16) | Frameshift | Homozygous | Turkey: 3 families, including one in Germany | PMID 27786367; Saygı 2019 (PMID 30642273), which proposes a founder variant |

- **Counts:** Saygı 2019 states *"seven different mutations have been reported in eleven families."* Searches found no later variant reports from 2020 to 2024.
- **Classification and allele frequencies:** ClinVar and gnomAD data were not retrieved. Fröjmark 2011 reported that its variants were absent from 94 Pakistani and 110 Swedish control chromosomes.
- **Germline vs somatic:** All variants are germline. Heterozygous parents are unaffected; for example, the Iranian parents and sister were heterozygous carriers (PMID 31497560).
- **Functional consequence:** Loss of function (Section 6).
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported.

## 5. Environmental information

There are no known environmental, lifestyle or infectious factors. Infectious agents are not applicable. Secondary fungal infection of dystrophic nails is a clinical consideration, but it was not reported in these papers.

## 6. Mechanism and pathophysiology

**Causal chain:**

1. Biallelic FZD6 nonsense, frameshift or missense variants **lead to** loss of functional FZD6 at the cell surface. Nonsense and frameshift alleles cause loss of the protein, which is likely partly via nonsense-mediated decay; that part is inferred. The missense p.Arg511Cys **results in** mislocalization: *"a quantitative shift in subcellular distribution from the plasma membrane to the lysosomes"* (PMID 21665003; in vitro).
2. Reduced membrane FZD6 **leads to** defective transduction of Wnt ligand signals. Fibroblasts homozygous for p.Glu584* responded abnormally to both WNT-3A (canonical) and WNT-5A (non-canonical) (PMID 21665003; patient cells, in vitro). The pathway therefore branches:
   - **2a. Canonical Wnt/β-catenin branch:** impaired.
   - **2b. Non-canonical (planar cell polarity, WNT-5A) branch:** impaired.
   - Naz et al. propose that FZD6 acts as a molecular switch between Wnt pathways (PMID 22211385; hypothesis).
3. Loss of Wnt–FZD6 signalling in the **ventral nail matrix** happens where FZD6 is *"strongly"* expressed (PMID 22211385; human tissue). It **leads to** a disturbed transcriptional program of epidermal and onychocyte differentiation. In Fzd6⁻/⁻ mouse digit tips, *"Sixty-three genes encoding keratins, keratin associated proteins, and transglutaminases"* were down-regulated. *Dkk4*, together with Wnt, Bmp and Hh family genes, was also reduced (Cui et al. 2013, J Invest Dermatol; PMID 23439395; mouse).
4. Abnormal onychocyte differentiation and cornification **results in** a structurally abnormal nail plate. This step is inferred from the mouse expression data: *"Fzd6-mediated Wnt signaling likely regulates the overall differentiation process of nail/claw formation"* (PMID 23439395).
5. The abnormal plate and nail-bed attachment **lead to** onychauxis, subungual hyperkeratosis, onycholysis and claw-like curvature in all twenty nails (human clinical).

**Checklist coverage:**

- **Pathways:** Wnt/β-catenin and Wnt/PCP.
- **Cellular process:** Keratinocyte and onychocyte differentiation and keratinization.
- **Protein dysfunction:** Loss of function, plus trafficking defect (lysosomal mislocalization) for a missense allele.
- **Not reported:** Immune involvement, metabolic changes, epigenetic changes, single-cell or spatial data.
- **Suggested GO BP labels:** Wnt signaling pathway; canonical Wnt signaling pathway; Wnt signaling pathway, planar cell polarity pathway; keratinocyte differentiation; keratinization; epidermis development.
- **Suggested GO CC labels:** Plasma membrane; lysosome (for the mislocalized mutant).
- **Suggested CL labels:** Keratinocyte; nail matrix epithelial cells (onychocyte-lineage keratinocytes); fibroblast (used in functional assays).

## 7. Anatomical structures affected

- **Organs:** Fingernails and toenails, typically all 20 and bilaterally symmetric. The integumentary system is the only system involved. No secondary organ involvement is established.
- **Tissue and cells:**
  - Nail matrix (ventral matrix), nail bed and nail plate.
  - Stratified keratinizing epithelium.
  - Cell populations: keratinocytes and onychocytes.
- **Subcellular:** Plasma membrane receptor; lysosomes for mutant protein.
- **Suggested UBERON labels:** Nail; fingernail; toenail; nail matrix; nail bed; nail plate.

## 8. Temporal development

- **Onset:** Congenital or early infancy, typically 6 weeks to 3 months. Some cases are noticed at about 1 year (PMID 31497560) or presented at 3 years (PMID 27786367).
- **Course:** Chronic, lifelong and stable after the early overgrowth phase. Adults aged 26 and 33 still had the phenotype (PMID 31497560; 30642273).
- **Stages, remission:** No staging exists, and no remission has been reported.
- **Critical period:** Nail-unit morphogenesis in the embryo. Mouse Fzd6 effects are seen from E14.5 to E18.5 (PMID 23439395).

## 9. Inheritance and population

- **Inheritance:** Autosomal recessive. Heterozygous carriers are unaffected. Penetrance appears complete in homozygotes, and expressivity is mildly variable.
- **Anticipation, mosaicism:** Not reported.
- **Prevalence:** Unknown and very rare. MedlinePlus: *"At least 14 affected individuals have been described."* That count is from 2017; by 2019 there were about 11 families (PMID 30642273).
- **Populations:**
  - Pakistan: p.Glu584*, p.Arg511Cys, p.Gly422Asp.
  - Turkey: p.Gly559Aspfs*16, a proposed founder allele in 3 families (PMID 30642273).
  - Iran (Azeri/Turkish ancestry, Ardabil): p.Arg511Cys.
  - Consanguinity is common.
- **Sex ratio:** Both sexes are affected, with no human sex bias reported. In mice, the claw phenotype was male-biased: *"about 50% of male, but not female, Fzd6−/− mice displayed abnormal claw morphology or absent claws"* (PMID 21665003).
- **Carrier frequency:** Not available.

## 10. Diagnostics

- **Clinical:** Diagnosis rests on congenital or infantile thickened, claw-like, onycholytic nails on all digits, with no hair, teeth, skin or palmoplantar involvement.
- **Laboratory, imaging, histology:** No specific biomarkers exist. Mycology may help exclude onychomycosis; this is general practice, not from the cited papers.
- **Genetic testing:**
  - Single-gene FZD6 sequencing, or a nail/ectodermal gene panel.
  - Exome sequencing has been successful (Turkish family, PMID 30642273).
  - CMA, karyotype, FISH, mtDNA and repeat testing are not relevant.
- **Differential diagnosis:**
  - **Pachyonychia congenita** (KRT6A/6B/6C/16/17): autosomal dominant, with plantar keratoderma and painful blistering. Kasparis notes that genetic diagnosis avoids *"unnecessary treatments that have been used for PC"* (PMID 27786367).
  - **Other NDNC types and isolated recessive nail dysplasias:** e.g., R-spondin 4/RSPO4 anonychia; NDNC2 nail dysplasia from other recessive genes (not researched here).
  - **Acquired twenty-nail dystrophy:** lichen planus, psoriasis, alopecia areata.
  - **Onychomycosis.**
- **Screening:** Carrier or cascade testing is possible in families with known variants. No population screening exists.

## 11. Outcome and prognosis

- **Survival:** The condition is not life-limiting, and life expectancy is normal by inference; there is no isolated systemic involvement.
- **Morbidity:** Cosmetic and functional nail problems. No complications or QoL data were reported.
- **Recovery:** None spontaneous.
- **Prognostic factors and biomarkers:** None identified.

## 12. Treatment

- No disease-specific pharmacotherapy, gene therapy or clinical trials were found.
- Management is supportive nail care (trimming, debridement) and cosmetic measures. This is general practice, not documented in the cited reports.
- The main clinical value of genetic diagnosis is avoiding ineffective PC-directed treatments (PMID 27786367).
- **Suggested NCIT labels:** Genetic counseling; supportive care.

## 13. Prevention

- **Primary prevention:** Not applicable.
- **Families with known variants:**
  - Genetic counseling (25% recurrence risk for carrier couples).
  - Carrier testing.
  - Prenatal or preimplantation testing is technically feasible but rarely sought for a non-life-limiting condition. This is general genetics practice, not disease-specific guidance.
- **Not applicable:** Vaccines, behavioural or environmental interventions, and prophylaxis.

## 14. Other species and natural disease

- No naturally occurring FZD6 nail or claw disease was found; OMIA was not searched.
- The mouse ortholog *Fzd6* (Mus musculus) has a conserved role in claw and hair-follicle orientation.
- The Wnt–Frizzled pathway is highly conserved across metazoans.

## 15. Model organisms

- **Fzd6 knockout mouse** (Guo, Hawkins & Nathans 2004, PNAS, PMID 15169958, *"Frizzled6 controls hair patterning in mice"*):
  - The original report described hair whorls and misoriented hair follicles from planar cell polarity defects. It also described malformed claws, mainly on the hind limbs.
  - Fröjmark 2011 re-examined the line and found claw malformation or absence in about 50% of males (PMID 21665003).
- **Transcriptomic study** (Cui et al. 2013, PMID 23439395):
  - Profiling found 650, 747 and 387 genes significantly changed at E14.5, E16.5 and E18.5.
  - Keratin, KRTAP and transglutaminase genes were reduced.
  - *Dkk4* transgenic mice showed a "subtly but appreciably modified claw phenotype".
- **Recapitulation and limits:** Claw dysplasia models the human nail defect. Limits are incomplete and sex-biased penetrance in mice, and hair patterning defects that are not reported in humans.
- **Cellular model:** Patient-derived fibroblasts and transfected cells were used for WNT-3A/WNT-5A response and localization assays (PMID 21665003).
- **Resources:** MGI (Fzd6 alleles; not retrieved in detail).

---

## Key references

| Citation | Identifiers | Link |
|---|---|---|
| Fröjmark AS et al. *Am J Hum Genet* 2011;88:852–860 | PMID 21665003; doi:10.1016/j.ajhg.2011.05.013 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3113248/ |
| Naz G et al. *Br J Dermatol* 2012;166:1088–1094 | PMID 22211385 | https://academic.oup.com/bjd/article/166/5/1088/6613802 |
| Raza SI et al. *Br J Dermatol* 2013;168:422–425 | PMID 22861124; no abstract quote retrieved | https://pubmed.ncbi.nlm.nih.gov/22861124/ |
| Cui CY et al. *J Invest Dermatol* 2013;133:1990–1997 | PMID 23439395 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3695035/ |
| Kasparis C et al. *Clin Exp Dermatol* 2016;41:884–889 | PMID 27786367 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5132090/ |
| Saygı C et al. *BMC Med Genet* 2019;20:15 | PMID 30642273 | https://bmcmedgenet.biomedcentral.com/articles/10.1186/s12881-019-0746-6 |
| Mousavi-Asl M et al. *Iran J Public Health* 2019;48:1369–1374 | PMID 31497560 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6708523/ |
| Guo N, Hawkins C, Nathans J. *PNAS* 2004;101:9277–81 | PMID 15169958 | — |
| MedGen 96056 | — | https://www.ncbi.nlm.nih.gov/medgen/96056 |
| MedlinePlus Genetics: NDNC10 | — | https://medlineplus.gov/genetics/condition/nonsyndromic-congenital-nail-disorder-10 |

**Gaps:** I did not retrieve:
- ClinVar, gnomAD, HGNC, ICD or MeSH records.
- HPO, GO, CL, UBERON or NCIT identifiers.
- The primary papers for p.Arg509* and p.Arg96Cys/p.Glu438Lys.
- OMIM's own current text for 161050 vs 614157.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 14 |
| On topic | 12 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0008060` (3 mentions) - the report calls it "MONDO"; MONDO calls it **nonsyndromic congenital nail disorder 1**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.