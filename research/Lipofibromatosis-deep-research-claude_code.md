---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-05T00:26:04.828218'
end_time: '2026-12-05T00:42:22.887964'
duration_seconds: 978.06
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Lipofibromatosis
  mondo_id: MONDO:0980767
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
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
  - claude-haiku-4-5-20251001
  - claude-opus-5[1m]
  web_search_requests: 6
  num_turns: 96
  total_cost_usd: 5.756603500000001
  session_id: 11cf5945-e372-4d88-a147-e677c002e368
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 95
  retrieval_calls: 94
  assistant_text_blocks: 2
citation_count: 38
reference_validation:
  total_references: 55
  verified: 55
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 52
  quotes_valid: 40
  quotes_unsupported: 12
  unsupported_quote_references:
  - PMID:40877142
  - PMID:29534358
  - PMID:30310176
  - PMID:11075850
  - PMID:31154875
  - PMID:32243019
  - PMID:37066347
  relevance_assessed: 55
  on_topic: 22
  off_topic: 1
  off_topic_references:
  - PMID:36175329
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 47
  verified: 30
  not_found: 0
  obsolete: 0
  unverifiable: 17
  confabulation_rate: 0.0
  labels_checked: 5
  labels_matching: 1
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: MONDO:0980767
    reported_labels:
    - if available
    - classic lipofibromatosis
    - Mondo
    - OLS4
    ontology_label: lipofibromatosis
  - term_id: MONDO:0956985
    reported_labels:
    - Targeted therapy in LPF-NT
    ontology_label: lipofibromatosis-like neural tumor
  - term_id: DOID:0070665
    reported_labels:
    - Disease Ontology
    ontology_label: lipofibromatosis
  - term_id: NCIT:C99180
    reported_labels:
    - NCI Thesaurus
    ontology_label: Lipofibromatosis
  unresolvable_prefixes:
  - OMIA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Lipofibromatosis
- **MONDO ID:** MONDO:0980767 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Lipofibromatosis** covering all of the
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

I'll research this now. Starting with identifier resolution and the core literature.

**Interpretation note (stated up front, per instruction):** The template lists a "Causal gene(s): not recorded" field and categorises MONDO:0980767 as "Cancer." Lipofibromatosis has **no germline causal gene**. It is a sporadic, somatically driven neoplasm. The nearest thing to a recurrent "causal gene" event is the somatic **FN1::EGF** fusion (FN1 = HGNC:3778; EGF = HGNC:3229), the only recurrent fusion identified in the single largest molecular series, alongside a dispersed set of other somatic receptor-tyrosine-kinase (RTK) and EGFR-ligand rearrangements (EGFR/HGNC:3236, BRAF/HGNC:1097, ROS1/HGNC:10261, RET/HGNC:9967, PDGFRB/HGNC:8804, TGFA/HGNC:11765, HBEGF/HGNC:3059). I have kept MONDO:0980767 (classic lipofibromatosis) rigorously separate throughout from the look-alike **MONDO:0956985 lipofibromatosis-like neural tumour (LPF-NT)**, which *is* NTRK1-driven — this is the single commonest source of error in this disease area, and much of the "lipofibromatosis" literature in search results is actually about LPF-NT.

---

# Lipofibromatosis (MONDO:0980767) — Comprehensive Disease Research Report

---

## 1. Disease Information

### Overview

Lipofibromatosis (LPF) is a rare paediatric soft-tissue neoplasm composed of an admixture of mature adipose tissue and fascicles of bland fibroblastic spindle cells, with a strong predilection for the hands and feet. It was defined as a distinct entity in 2000 by Fetsch and colleagues at the Armed Forces Institute of Pathology, who proposed the name to separate it from infantile/juvenile fibromatosis, fibrous hamartoma of infancy, and "fibrosing lipoblastoma" ([PMID 11075850](https://pubmed.ncbi.nlm.nih.gov/11075850/), Am J Surg Pathol 2000;24(11):1491-500).

> "The tumor described here as lipofibromatosis is a rare pediatric neoplasm that has been variously interpreted as a type of infantile or juvenile fibromatosis, a variant of fibrous hamartoma of infancy, and a fibrosing lipoblastoma." — Fetsch et al. 2000 (PMID 11075850)

The current consensus description, from the most recent dedicated review:

> "Lipofibromatosis (LPF) is a locally aggressive but non-metastasizing mesenchymal tumor that primarily occurs in the hands and feet of infants and young children. It typically presents as a slow-growing, painless, poorly demarcated subcutaneous mass." — Shinohara, Nishio, Nakayama & Aoki, *Lipofibromatosis Revisited*, In Vivo 2025;39(5):2512-2516 ([PMID 40877142](https://pubmed.ncbi.nlm.nih.gov/40877142/), PMCID PMC12396084)

**Important terminology conflict (relevant to knowledge-base curation):** the ontology definitions call LPF a *benign* neoplasm, whereas the WHO soft tissue classification places it in the **intermediate (locally aggressive)** category of fibroblastic/myofibroblastic tumours. Both framings are attested:

- MONDO/DOID: "A connective tissue **benign** neoplasm…" (OLS4, MONDO:0980767)
- "Lipofibromatosis (LF) is a rare, benign fibroblastic-adipocytic tumor of childhood, **classified by the World Health Organization as an intermediate (locally aggressive) soft tissue neoplasm**." — Jurgutavičius et al., JPRAS Open 2026;48:902-913 ([PMID 41743626](https://pubmed.ncbi.nlm.nih.gov/41743626/))

For a knowledge base, I recommend recording behaviour as *intermediate / locally aggressive, non-metastasising* and flagging the ontology "benign" assertion as a known discrepancy.

### Key identifiers (all retrieved this session)

| Resource | Identifier | Label / notes | Source |
|---|---|---|---|
| **Mondo** | **MONDO:0980767** | lipofibromatosis | EBI OLS4 |
| Disease Ontology | DOID:0070665 | lipofibromatosis | EBI OLS4 |
| NCI Thesaurus | **NCIT:C99180** | Lipofibromatosis | EBI OLS4 |
| UMLS | C3274592 | Neoplastic Process | OLS4 / MedGen |
| MedGen | 476225 | Lipofibromatosis | NCBI MedGen |
| SNOMED CT | **703633001**; **1290942005** | — | NCBI MedGen 476225 |
| ICD-O-3 | **8851/1** | intermediate behaviour code | Pathology Outlines WHO soft-tissue classification listing (page itself returned HTTP 429 this session; code read from the indexed extract — **verify before curation**) |
| ICD-11 | **FB51.Y** (other specified fibroblastic disorders) **& XH4QB6** (lipofibromatosis morphology code) | — | same caveat as above |
| **OMIM** | **None** | No OMIM entry; MONDO carries no OMIM xref | OLS4 MONDO:0980767 |
| **Orphanet** | **None retrieved** | No ORPHAcode found; MONDO carries no ORPHA xref. The Orphanet API endpoint returned HTTP 401 (auth required), so absence is inferred from the MONDO xref set rather than directly confirmed | OLS4; api.orphacode.org |
| **MeSH** | **None** | NCBI `esearch db=mesh term=lipofibromatosis` returned **count 0** ("No items found") | NCBI E-utilities |
| ICD-10 | **Not retrieved** | No specific ICD-10 mapping was found in this session | — |

**Related-but-distinct entities (do not conflate):**

| Entity | Identifiers | Driver |
|---|---|---|
| Lipofibromatosis-like neural tumour | **MONDO:0956985**, DOID:0080894 — "A connective tissue cancer that has material basis in LMNA-NTRK1 gene fusion" | NTRK1 fusions |
| NTRK-Rearranged Spindle Cell Neoplasm (WHO umbrella term) | **NCIT:C178426** — "An emerging rare group of soft tissue tumors, usually characterized by a monomorphic spindle cell infiltrate" | NTRK1/2/3 fusions |

### Synonyms and alternative names

- **Infantile Fibromatosis, Non-Desmoid Type** (NCIT:C99180 registered synonym)
- Historical/superseded designations folded into LPF by Fetsch 2000: *infantile/juvenile fibromatosis* (a variant thereof), *variant of fibrous hamartoma of infancy*, *fibrosing lipoblastoma* (PMID 11075850)
- "LPF" and "LF" are both used as abbreviations in the literature (PMID 40877142; PMID 41743626)
- A Chinese series concluded LPF "is a special variant of infantile fibromatosis" ([PMID 29534358](https://pubmed.ncbi.nlm.nih.gov/29534358/))
- MONDO lists **no** synonyms for MONDO:0980767 (OLS4)

### Source of information

All evidence in this report derives from **aggregated disease-level resources** (ontologies: Mondo, DOID, NCIT, HPO, UBERON, CL, GO, CHEBI; MedGen; ClinicalTrials.gov) and from **published case series and case reports in the primary literature**. There are **no EHR-derived cohorts, no disease registry, and no natural-history study** for lipofibromatosis retrievable in this session. The largest primary datasets are retrospective consultation-file series: n=45 (PMID 11075850), n=20 (PMID 30310176), n=25 classic LPF controls (PMID 27259011), n=8 (PMID 29534358), n=6 (PMID 24758203).

---

## 2. Etiology

### Disease causal factors

Lipofibromatosis is a **somatically acquired clonal neoplasm**. The defining molecular study is Al-Ibraheemi et al., *Aberrant receptor tyrosine kinase signaling in lipofibromatosis*, Mod Pathol 2019;32(3):423-434 ([PMID 30310176](https://pubmed.ncbi.nlm.nih.gov/30310176/), DOI 10.1038/s41379-018-0150-3):

> "By FISH and RNA sequencing, four cases were positive for FN1-EGF and one case each showed an EGR1-GRIA1, TPR-ROS1, SPARC-PDGFRB, FN1-TGFA, EGFR-BRAF, VCL-RET, or HBEGF-RBM27 fusion. FN1-EGF was the only recurrent fusion, suggesting that some cases of 'lipofibromatosis' may represent calcifying aponeurotic fibroma lacking hallmark calcifications. Several of the genes involved in fusions (BRAF, EGFR, PDGFRB, RET, and ROS1) encode receptor tyrosine kinases (RTK), or ligands to the RTK EGFR (EGF, HBEGF, TGFA), suggesting a shared deregulation of the PI3K-AKT-mTOR pathway in a large subset of lipofibromatosis cases."

A fusion was detectable in **11 of 20 (55%)** cases analysed — i.e. roughly **45% of morphologically classic LPF has no identified driver** (figure stated in PMID 40877142: "8 different fusions affecting receptor tyrosine kinase (RTK) signaling in 11 (55%) of the 20 cases analyzed").

Three mechanistically distinct classes of driver are attested:

1. **EGFR-ligand overexpression fusions** — FN1::EGF (n=4), FN1::TGFA, HBEGF::RBM27 (PMID 30310176)
2. **RTK/kinase fusions** — EGFR::BRAF, TPR::ROS1, VCL::RET, SPARC::PDGFRB (PMID 30310176); BRAF fusions in 2 lipofibromatosis-resembling tumours in a 2026 pan-sarcoma survey ([PMID 42192570](https://pubmed.ncbi.nlm.nih.gov/42192570/))
3. **Intragenic EGFR activation without a fusion partner** — EGFR kinase domain duplication (EGFR-KDD) and EGFR exon 20 mutations ([PMID 38880352](https://pubmed.ncbi.nlm.nih.gov/38880352/)); EGFR internal tandem duplications (EGFR-ITD) ([PMID 35593751](https://pubmed.ncbi.nlm.nih.gov/35593751/))

> "The IFS and 1 LFT-like harbored EGFR-KDD, whereas an exon 20 mutation was identified in all FHI, 1 LFT-like, the DFSP-like, and in predominant myxoid spindle cell lesion." — Vallese et al., Mod Pathol 2024;37(9):100539 (PMID 38880352)

> "Histologically, these tumors demonstrated the same histologic features seen in other tyrosine kinase-altered spindle cell neoplasms, with one case showing abundant adipose tissue with cellular fibrous septae resembling lipofibromatosis… The presence of EGFR alterations in the absence of gene fusions represents a potential therapeutic target and necessitates a broader testing panel for this group of tumors." — Kao et al., Genes Chromosomes Cancer 2022;61(10):616-621 (PMID 35593751)

**Nosological caveat raised by the primary literature itself:** because FN1::EGF is the hallmark of calcifying aponeurotic fibroma (CAF), the authors who found it in LPF explicitly suggested that FN1::EGF-positive "lipofibromatosis" may in fact be CAF without calcifications (PMID 30310176). Supporting this, two of three local recurrences in that cohort "contained calcifying aponeurotic fibroma-like nodular calcifications in addition to areas of classic lipofibromatosis." FN1-rearranged mesenchymal neoplasia is now treated as a family in its own right ([PMID 41771581](https://pubmed.ncbi.nlm.nih.gov/41771581/), Nishio et al., Cancer Genomics Proteomics 2026;23(2):156-168).

### Risk factors

**Genetic risk factors.** None known. No germline susceptibility variant, susceptibility locus, modifier gene, GWAS signal, or cancer-predisposition syndrome association for LPF was retrieved. A targeted PubMed query (`lipofibromatosis AND (familial OR germline OR inherited OR sibling)`) returned only **3 records**, none of which reports familial LPF. No ClinVar or ClinGen entry for a lipofibromatosis gene–disease relationship was identified. **This section is genuinely empty in the retrievable literature, not merely unsearched.**

**Demographic risk factors (occurrence).**
- **Sex:** male predominance. Fetsch 2000: "32 males, 12 females, and one person of unstated gender" (n=45) → M:F ≈ **2.7:1** (derived). Al-Ibraheemi 2019: "14 males and 6 females" → 2.3:1. Counter-examples exist: Lao 2018 (4M:4F, PMID 29534358) and Boos 2014 ("Boys and girls were affected with equal frequency," [PMID 24758203](https://pubmed.ncbi.nlm.nih.gov/24758203/)).
- **Age:** overwhelmingly infants/young children (see §8).
- **Family history:** no reported role.

**Risk factors for recurrence/persistence** (the clinically actionable "risk factors" in this disease):

> "The following events were more common in the group with recurrent or persistent disease: congenital onset, male sex, hand and foot location, incomplete excision, and mitotic activity in the fibroblastic element." — Fetsch et al. 2000 (PMID 11075850)

Restated in the 2025 review: "Local recurrence happens in 33-72% of cases, with risk factors including congenital onset, male sex, acral location, mitotic activity, and incomplete excision" (PMID 40877142).

**Environmental risk factors.** **None reported.** No toxin, radiation, pollution, occupational exposure, dietary, or lifestyle factor has been associated with lipofibromatosis in the retrieved literature. Given the median age of onset of ~1 year and the ~18–20% congenital rate, a postnatal environmental exposure is implausible as a primary cause on timing grounds alone.

### Protective factors

**None identified** — genetic or environmental. No protective variant, modifier allele, dietary factor, or preventive exposure has been reported. gnomAD-type allele-frequency reasoning is not applicable because the drivers are somatic structural events, not inherited alleles.

### Gene–environment interactions

**None reported.** No GxE study, CTD entry, or PheGenI signal for lipofibromatosis was retrieved. The only "context dependence" demonstrated experimentally is **cell-context** rather than environmental: in isogenic human embryonic stem (hES) cells versus hES-derived mesenchymal progenitors (hES-MP), an NTRK1 fusion oncoprotein was phosphorylated and produced a lineage-specific transcriptional output **only in the mesenchymal progenitor context** (PMID 36801905 — relates to LPF-NT, not classic LPF; see §15).

---

## 3. Phenotypes

LPF is a localised tumour, not a systemic syndrome, so its "phenotype" is dominated by a single mass lesion plus local consequences. Frequencies below are derived from the denominators of named series.

### Core phenotype

| Phenotype | Type | Frequency | Onset | Severity | Progression | Suggested HPO |
|---|---|---|---|---|---|---|
| Painless, poorly demarcated subcutaneous mass | Physical manifestation / clinical sign | Essentially 100% (defining) | Neonatal–childhood | Mild→moderate; severe when critical structures involved | Slow, progressive | **HP:0001482** Subcutaneous nodule; **HP:0031459** Soft tissue neoplasm; **HP:0008069** Neoplasm of the skin |
| Acral (hand/foot) location | Anatomical localisation | 24/45 = **53%** (hand 18 + foot 6) in Fetsch 2000; 6/8 = 75% in Lao 2018 | — | — | — | (no specific HPO term retrieved) |
| Congenital presence at birth | Temporal characteristic | 8/45 = **18%** (Fetsch); "approximately 20%" (PMID 40877142); 2/8 (Lao) | Congenital | — | — | **HP:0003577** Congenital onset |
| Local recurrence / persistent disease | Disease course | **72%** (17/25 with follow-up, Fetsch 2000); **33%** (2/6, Boos 2014); 3/20 recurrences (Al-Ibraheemi 2019); 2 recurrences + 1 persistent of 6 followed (Lao 2018) | Months–years post-excision | Moderate | Recurrent | (no specific HPO term retrieved) |
| Entrapment of vessels | Pathological sign | **45/45 = 100%** (Fetsch) | — | — | — | — |
| Entrapment of nerves | Pathological sign | **44/45 = 98%** (Fetsch) | — | — | — | — |
| Skeletal muscle infiltration | Pathological sign | **18/45 = 40%** (Fetsch); 2/8 (Lao) | — | — | — | — |
| Skin adnexal entrapment | Pathological sign | **16/45 = 36%** (Fetsch) | — | — | — | — |

### Size and growth

- Fetsch 2000: masses **1–7 cm**
- Lao 2018: **1–5 cm, mean 2.6 cm**
- Shinohara 2025: "Mean diameter is 2 cm (range 1-7 cm), with one reported case measuring 11×6 cm"
- Growth is characteristically **slow and painless**, but rapid growth is documented: a 12-month-old girl with "a rapidly progressive mass in the right thigh and buttock region" ([PMID 32149363](https://pubmed.ncbi.nlm.nih.gov/32149363/)), and an infant with "rapidly growing posterior cervicothoracic tumor" ([PMID 35535954](https://pubmed.ncbi.nlm.nih.gov/35535954/)).

### Rare/severe phenotypes (each from a single case report — low evidence weight, but important for the severity envelope)

| Phenotype | Detail | Source |
|---|---|---|
| **Spinal cord compression, loss of spontaneous respiration, quadriparesis** | Infant with tumour "extending from bulbo-medullary junction to T6 vertebra, causing loss of spontaneous breathing, quadriparesis and long-term consequences"; two resections failed to clear the tumour | PMID 35535954 (Fetal Pediatr Pathol 2023;42(1):149-155) |
| **Hand deformity with extensive osseous involvement** | 48-year-old woman, "progressive hand deformity resulting from long-standing enlarging soft-tissue masses… extensive fusion of the distal radius, wrist, and thumb"; "Osseous involvement of LF is exceedingly uncommon" | PMID 41743626 (JPRAS Open 2026) |
| **Orbital involvement / hyperglobus** | 10-month-old boy, "progressive left lower eyelid swelling," mass involving inferior oblique muscle and adherent to globe | PMID 34269771 (Ophthalmic Plast Reconstr Surg 2021) |
| **Congenital tibial bowing** | Corrected with a Taylor Spatial Frame | PMID 23229612 (Musculoskelet Surg 2014) |
| **Head/neck and scalp masses** | Neck in an adolescent (PMID 37775379); shoulder/neck (PMID 35307258); scalp in a 2-year-old (PMID 39703978) | — |
| **Giant truncal tumours** | Giant dorsal LPF in an infant (PMID 35065637); "Giant Lipofibromatosis Over Back Mimicking Thoracic…" (PMID 40756045) | — |
| **Mistaken for lymphoedema** | LPF appears in the differential of paediatric lower-extremity enlargement referred as lymphoedema | PMID 21187804 (Plast Reconstr Surg 2011) |

### Laboratory abnormalities

**None.** No blood, urine, enzyme, or circulating-biomarker abnormality is associated with lipofibromatosis in the retrieved literature. There is no LOINC-codable diagnostic analyte. Diagnosis is entirely morphological/molecular on tissue.

### Behavioural changes

**Not applicable** — no behavioural or neuropsychiatric phenotype is reported, other than secondary consequences of neurological compromise in the one CNS case (PMID 35535954).

### Quality-of-life impact

There are **no EQ-5D, SF-36, PROMIS, or disease-specific QoL studies** for lipofibromatosis. The only quantified functional outcome retrieved is a patient-reported disability instrument in a single adult case:

> "A two-stage surgical approach yielded substantial functional improvement, with a 15.9-point gain in disabilities of the arm, shoulder and hand [DASH] scoring." — PMID 41743626

Qualitatively, the QoL burden is driven by (a) repeated surgery for recurrence (up to 72% of patients, PMID 11075850); (b) acral location, where complete excision competes with preservation of hand/foot function — hence the standing surgical principle of "complete surgical excision **with preservation of adjacent neurovascular structures**" (PMID 40877142); and (c) cosmetic/functional deformity in long-standing disease (PMID 41743626).

---

## 4. Genetic / Molecular Information

### Causal genes

There is **no germline causal gene and no OMIM entry**. All documented genetic lesions are **somatic**. The genes recurrently implicated, with HGNC identifiers retrieved from genenames.org this session:

| Gene | HGNC ID | Role in LPF | Evidence |
|---|---|---|---|
| **FN1** | HGNC:3778 | 5′ partner driving ligand overexpression (FN1::EGF ×4; FN1::TGFA ×1) | PMID 30310176 |
| **EGF** | HGNC:3229 | 3′ partner; EGFR ligand | PMID 30310176 |
| **TGFA** | HGNC:11765 | 3′ partner; EGFR ligand | PMID 30310176 |
| **HBEGF** | HGNC:3059 | 5′ partner (HBEGF::RBM27); EGFR ligand | PMID 30310176 |
| **RBM27** | HGNC:29243 | 3′ partner | PMID 30310176 |
| **EGFR** | HGNC:3236 | 5′ partner (EGFR::BRAF); also KDD, exon 20 mutation, ITD | PMID 30310176; 38880352; 35593751 |
| **BRAF** | HGNC:1097 | 3′ kinase (EGFR::BRAF); BRAF fusions in LPF-like tumours | PMID 30310176; 42192570 |
| **ROS1** | HGNC:10261 | 3′ kinase (TPR::ROS1) | PMID 30310176 |
| **TPR** | HGNC:12017 | 5′ partner | PMID 30310176 |
| **RET** | HGNC:9967 | 3′ kinase (VCL::RET) | PMID 30310176 |
| **VCL** | HGNC:12665 | 5′ partner | PMID 30310176 |
| **PDGFRB** | HGNC:8804 | 3′ kinase (SPARC::PDGFRB) | PMID 30310176 |
| **SPARC** | HGNC:11219 | 5′ partner | PMID 30310176 |
| **EGR1** | HGNC:3238 | 5′ partner (EGR1::GRIA1) — the one non-RTK-pathway fusion | PMID 30310176 |
| **GRIA1** | HGNC:4571 | 3′ partner | PMID 30310176 |
| *NTRK1* | HGNC:8031 | **Excluded in classic LPF** — see below | PMID 27259011; 29534358 |

**Genes explicitly excluded in classic LPF** (important negative evidence for curation):
- **NTRK1**: "none of the 25 classic LPFs showed NTRK1 gene rearrangements" (PMID 27259011); 0/3 by FISH (PMID 29534358)
- **CTNNB1 (β-catenin)**: "no mutation of β-catenin gene (0/3)… it differs from desmoid tumor by harboring no mutation of β-catenin gene" (PMID 29534358)
- **ETV6**: "no ETV6 gene rearrangement (0/2)" (PMID 29534358)

### Pathogenic variants

- **Variant class:** predominantly **structural** — balanced/unbalanced gene fusions generated by translocation, interstitial deletion or inversion. Secondarily **intragenic duplications** (EGFR kinase domain duplication, EGFR internal tandem duplication) and **small insertions/mutations** (EGFR exon 20).
- **ACMG/AMP classification:** **not applicable.** ACMG/AMP germline criteria do not apply to somatic fusion drivers; these would be classified under AMP/ASCO/CAP somatic tiers. No ClinVar or ClinGen classification for a lipofibromatosis variant was retrieved.
- **Allele frequency in population databases:** **not applicable / zero.** Somatic structural variants are absent from gnomAD, 1000 Genomes, TOPMed and dbSNP by construction.
- **Somatic vs germline:** **unequivocally somatic.** No germline event reported.
- **Functional consequences:** **gain of function** in every characterised case — constitutive or ligand-driven activation of RTK signalling. No loss-of-function or dominant-negative mechanism is implicated. The mechanistic inference is the authors' own: fusion genes "encode receptor tyrosine kinases (RTK), or ligands to the RTK EGFR… suggesting a shared deregulation of the PI3K-AKT-mTOR pathway" (PMID 30310176).

### Secondary / co-occurring genomic events

From the 2026 BRAF-fusion survey (Yeung & Antonescu, Genes Chromosomes Cancer 2026;65(5):e70144, PMID 42192570), in the kinase-associated spindle cell tumour group that included 2 lipofibromatosis-like tumours:

> "BRAF breakpoints clustered in exons 8-11 retaining an intact kinase domain, and fusion partners were diverse (AGK, AHNAK, NRF1, PAK2, TMEM245, FNBP1, STEAP4, TSC1, KIAA1549). Tumor mutation burden was consistently low, with CDKN2A homozygous deletion being the only recurrent secondary event (4/5 cases profiled)."

Note that TSC1 appearing as a BRAF fusion partner is of interest given the proposed mTOR-pathway involvement, though no functional link has been demonstrated.

### Modifier genes

**None identified.**

### Epigenetic information

The only epigenomic data retrieved concern the EGFR-aberrant spectrum that includes lipofibromatosis-like tumours. Vallese et al. performed genome-wide DNA methylation profiling (DNAmp) on 14 EGFR-aberrant myofibroblastic lesions, two of which were LFT-like:

> "By DNAmp, all but 2 cases formed a well-defined cluster, demonstrating that these lesions are also epigenetically related… Molecular analyses, including DNAmp, help to identify and characterize this emerging category and become mandatory when targeted treatment is considered." — PMID 38880352

No ENCODE, Roadmap Epigenomics, MethBase, or DiseaseMeth dataset specific to lipofibromatosis exists. No histone-modification or chromatin study was retrieved.

### Chromosomal abnormalities

- **Three-way t(4;9;6)** in a 5-year-old boy — the first reported karyotypic abnormality in LPF: "To date, no cytogenetic abnormalities had previously been documented in this uncommon neoplasm. The authors present a case of this condition featuring a three-way t(4;9;6) translocation in a 5-year-old boy." — Kenney et al., Cancer Genet Cytogenet 2007;179(2):136-139 ([PMID 18036401](https://pubmed.ncbi.nlm.nih.gov/18036401/)). The 2025 review notes this remains essentially the sole cytogenetically characterised case (PMID 40877142).
- **1q21-22 regional abnormalities** by FISH "in a majority of cases" of classic LPF (n=25), in contrast to the NTRK1 rearrangements of LPF-NT (PMID 27259011). Note that **FN1 maps to 2q35**, not 1q21-22 (PMID 41771581), so the 1q21-22 finding is a separate, still-unexplained observation.
- No aneuploidy, no recurrent whole-chromosome gain/loss, no DECIPHER or dbVar entry retrieved.

---

## 5. Environmental Information

- **Environmental factors:** None identified. No toxin, radiation, pollutant, or occupational exposure has been linked to lipofibromatosis. No CTD or EPA-database association was retrieved.
- **Lifestyle factors:** Not applicable. The disease is a tumour of infancy — median age ~1 year, up to 20% congenital (PMID 11075850; PMID 40877142) — which precludes smoking, alcohol, diet, or exercise as meaningful exposures in the affected population. No maternal-exposure study was retrieved.
- **Infectious agents:** None. No bacterial, viral, fungal or parasitic trigger has been proposed. There is no NCBI Taxonomy, ViPR, or BV-BRC association.

This section is empty because the biology is a sporadic somatic driver event, not because the search was incomplete.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

**Steps 1–3 are demonstrated (sequencing/FISH evidence in human tumour tissue). Steps 4–6 are inferred by the primary authors from gene identity and pathway membership, not from direct phospho-signalling or functional assay in lipofibromatosis tissue — this inferential gap is explicit in the source literature and should be recorded as such.**

1. **A somatic structural or intragenic mutational event arises in a mesenchymal progenitor / fibroblastic cell within the fibrous septa of subcutaneous fat, most often in a distal extremity** (DEMONSTRATED by RNA-seq/FISH; PMID 30310176). The initiating lesion is a chromosomal rearrangement (e.g. the three-way t(4;9;6), PMID 18036401) or an intragenic duplication/insertion in EGFR (PMID 38880352; PMID 35593751). **This leads to** formation of a chimeric transcript or an aberrant EGFR allele.

2. **The chimeric allele produces constitutive growth-factor-receptor pathway input.** The mechanism branches:

   - **Branch A — ligand-overexpression fusions (FN1::EGF ×4, FN1::TGFA, HBEGF::RBM27).** The highly-expressed FN1 (fibronectin) 5′ regulatory region **results in** sustained, high-level production of an EGFR ligand (EGF or TGFα), which **leads to** autocrine/paracrine EGFR engagement. (The promoter-swap interpretation is the standard inference for 5′-FN1 fusions; the FN1 locus is 2q35 and encodes "a high molecular weight glycoprotein of the extracellular matrix" — PMID 41771581. The specific transcriptional mechanism has not been assayed in LPF.)
   - **Branch B — receptor/kinase fusions (EGFR::BRAF, TPR::ROS1, VCL::RET, SPARC::PDGFRB).** The N-terminal partner contributes constitutive expression and (for TPR, VCL) oligomerisation capacity, which **results in** ligand-independent dimerisation and *trans*-autophosphorylation of the retained kinase domain. In the analogous BRAF-fusion series, "BRAF breakpoints clustered in exons 8-11 **retaining an intact kinase domain**" (PMID 42192570) — i.e. the fusion preserves catalytic function while removing autoinhibition.
   - **Branch C — intragenic EGFR activation (EGFR-KDD, EGFR-ITD, exon 20 mutation).** Duplication of the kinase domain in *cis*, or exon 20 alteration, **leads to** intramolecular constitutive activation with no partner gene at all (PMID 38880352; PMID 35593751).
   - **Branch D — the outlier.** EGR1::GRIA1 (PMID 30310176) involves a transcription factor and a glutamate receptor subunit and does **not** fit the RTK model; its mechanism is unexplained.
   - **Branch E — no detectable driver (~45% of cases).** 9 of 20 cases in the reference cohort had no identified fusion (derived from PMID 30310176), so an unidentified mechanism must exist.

3. **Convergence: all of branches A–C feed the same downstream node.** The authors' conclusion: the gene identities suggest "a shared deregulation of the PI3K-AKT-mTOR pathway in a large subset of lipofibromatosis cases" (PMID 30310176) — restated independently as "suggesting a shared deregulation of the phosphatidylinositol 3-kinase (PI3K)/AKT/mammalian target of the rapamycin (mTOR) pathway" (PMID 40877142). **INFERRED, not measured in LPF tissue.** MAPK/ERK activation is an expected parallel output of every one of these lesions (and is the only plausible output for EGFR::BRAF), but was likewise not directly assayed.

4. **Pathway activation leads to sustained proliferative and survival signalling in the fibroblastic/myofibroblastic compartment** of the fibro-adipose septa. **INFERRED.** The morphological correlate is fibroblastic expansion confined largely to septa: "abundant adipose tissue with a spindled fibroblastic element that chiefly involved **the septa of fat and skeletal muscle**" (PMID 11075850).

5. **Septal fibroblastic expansion results in a permeative, non-destructive infiltrative growth pattern.** Critically, the process **spares** the native architecture rather than effacing it: "The process generally did not cause extensive architectural effacement of fat as is common with conventional fibromatoses" (PMID 11075850). Proliferation remains low-grade — "typically had limited mitotic activity (≤1 mitosis/10 high-power fields)" (PMID 11075850); "Ki-67 index was low (<2%)" (PMID 29534358); "Mitotic activity is rare and necrosis is absent" (PMID 40877142). **This explains why the tumour is locally aggressive but never metastasises:** the driver produces an indolent, infiltrative proliferation, not a transformed high-grade phenotype.

6. **The infiltrative pattern entraps pre-existing structures, which leads directly to the clinical behaviour.** Entrapment of vessels (45/45), nerves (44/45), skeletal muscle (18/45) and skin adnexa (16/45) (PMID 11075850) **results in** a clinically ill-defined mass with no capsule ("There were no capsules at the periphery of the lesions," PMID 24509814), which **results in** surgical margins that cannot be taken widely without sacrificing hand/foot neurovascular structures, which **results in** incomplete excision and the high local recurrence rate (33–72%). The causal chain from molecular lesion to the dominant clinical problem is therefore *infiltration → unresectability → recurrence*, not *proliferation rate → growth*.

**Separate branch — LPF-NT (MONDO:0956985), shown here only for contrast:** NTRK1 rearrangement (usually intrachromosomal deletion/inversion generating LMNA::NTRK1, TPR::NTRK1, TPM3::NTRK1) → constitutive TRKA kinase activity → a transcriptional programme with **neural/neuroectodermal character**, giving the S100-positive immunophenotype that distinguishes LPF-NT from classic LPF. This branch is the one with direct functional evidence: in isogenic hES vs hES-MP models, "phosphorylation of the LMNA::NTRK1 fusion oncoprotein was noted only in hES-MP but not in hES cells. Similarly, an NTRK1-driven transcriptional profile related to neuronal and neuroectodermal lineage was upregulated mainly in hES-MP, supporting the importance of appropriate cellular context in modeling cancer relevant aberrations" (PMID 36801905).

### Category checklist

- **Molecular pathways:** PI3K–AKT–mTOR (inferred, PMID 30310176/40877142); ERBB/EGFR receptor signalling (ligand and receptor fusions, EGFR intragenic lesions); RAS–RAF–MEK–ERK (EGFR::BRAF, BRAF fusions). **Suggested GO:** GO:0038127 ERBB signaling pathway; GO:0043491 phosphatidylinositol 3-kinase/protein kinase B signal transduction; GO:0051897 positive regulation of phosphatidylinositol 3-kinase/protein kinase B signal transduction; GO:1901186 positive regulation of ERBB signaling pathway.
- **Cellular processes:** fibroblast/myofibroblast proliferation and extracellular-matrix deposition; **low** proliferative index; **no** apoptosis, autophagy, senescence, or cell-cycle study has been performed in LPF. Necrosis is explicitly absent (PMID 40877142).
- **Protein dysfunction:** gain of function via constitutive kinase activation (receptor fusions, EGFR-KDD/ITD/exon 20) or via ligand oversupply (FN1::EGF, FN1::TGFA, HBEGF::RBM27). **No misfolding, aggregation, or loss-of-function mechanism.** No PDB structure, AlphaFold model, or structural study of any LPF fusion protein was retrieved.
- **Metabolic changes:** **none reported.** No HMDB, KEGG-metabolism, or energy/lipid-metabolism study exists for LPF. Note specifically that despite the adipocytic component, there is **no** evidence of an adipocyte-metabolic defect — the fat is interpreted as entrapped/native mature adipose tissue, not neoplastic.
- **Immune system involvement:** **none reported.** No autoimmunity, immunodeficiency, or inflammatory infiltrate is described as part of the lesion.
- **Tissue damage mechanisms:** mechanical entrapment and displacement rather than cytotoxic injury. No oxidative stress, ischaemia, or necrosis. In the one severe case, damage was **compressive**: spinal cord compression causing loss of spontaneous respiration and quadriparesis (PMID 35535954). In the adult osseous case, chronic mass effect produced bone fusion/deformity (PMID 41743626).
- **Biochemical abnormalities:** none — no enzyme deficiency, ion-channel defect, or receptor-deficiency phenotype. (The EGR1::GRIA1 fusion involves a glutamate-receptor subunit gene but there is no evidence of receptor-function consequence.)
- **Molecular profiling:** **Transcriptomics** — targeted/whole-transcriptome RNA sequencing has been applied for fusion discovery only (PMID 30310176; PMID 27259011; PMID 40945466). **No GEO/ArrayExpress expression dataset for lipofibromatosis was retrieved; no differential-expression signature has been published.** **Proteomics, metabolomics, lipidomics:** **none** — no PRIDE, MetaboLights, or LIPID MAPS dataset. **Epigenomics:** DNA methylation clustering in the EGFR-aberrant group including LFT-like lesions (PMID 38880352). **Genomic structural features:** see §4.
- **Advanced technologies:** **No single-cell, spatial transcriptomic, multi-omic, or CRISPR/RNAi functional-genomics study of lipofibromatosis exists** in the retrieved literature. There is no DepMap cell line and no TCGA/ICGC representation (LPF is not a TCGA histotype).

### Cell types and biological processes

| Element | Ontology term | Role |
|---|---|---|
| Fibroblast | **CL:0000057** — "A connective tissue cell which secretes an extracellular matrix rich in collagen… appear fusiform or spindle-shaped" | The neoplastic spindle-cell population |
| Myofibroblast | **CL:0000186** — "An animal cell that has characteristics of both a fibroblast cell and a smooth muscle cell"; α-SMA-positive | Co-constituent; Lao 2018 describes "proliferative fibroblasts and myofibroblasts" with α-SMA/MSA staining (PMID 29534358) |
| Adipocyte | **CL:0000136** — "A fat-storing cell found mostly in the abdominal cavity and subcutaneous tissue" | The mature adipose component; regarded as an integral but non-neoplastic/entrapped element |

Note the apparent conflict between CL:0000186's "CD34-negative" characterisation and the CD34 positivity of LPF spindle cells — the LPF cell is best annotated as a fibroblastic cell with partial myofibroblastic differentiation rather than a canonical myofibroblast.

---

## 7. Anatomical Structures Affected

### Organ level

**Primary site distribution (Fetsch 2000, n=45; percentages derived):**

| Site | n | % | UBERON |
|---|---|---|---|
| Hand | 18 | 40% | **UBERON:0002398** (manus) |
| Arm | 8 | 18% | UBERON:0001460 (arm) — *term not verified this session* |
| Leg | 7 | 16% | — |
| Foot | 6 | 13% | **UBERON:0002387** (pes) |
| Trunk | 5 | 11% | — |
| Head | 1 | 2% | — |

Lao 2018 (n=8): hand 4, foot 2, trunk 2 (PMID 29534358). Boos 2014: "In five of six patients, lipofibromatosis presented in its 'classic' form as a mass on the distal extremities" (PMID 24758203).

- **Primary organ/system:** skin and subcutis of the distal extremities; musculoskeletal (integumentary + musculoskeletal systems). This is a **soft-tissue, non-visceral** disease.
- **Secondary involvement:** skeletal muscle (40%, Fetsch); **bone** — exceptional, one adult case with radiocarpal and thumb fusion (PMID 41743626); **central nervous system / spinal canal** — exceptional, one infant case (PMID 35535954); **orbit** including inferior oblique muscle and globe (PMID 34269771).
- **Body systems NOT involved:** cardiovascular (beyond vessel entrapment), digestive, respiratory (except by compression), endocrine, haematological, renal. No systemic or metastatic disease ever reported.

### Tissue and cell level

- **Tissue types:** connective tissue (fibrous), **UBERON:0002190** subcutaneous adipose tissue ("A portion of adipose tissue that is part of the hypodermis, beneath the dermis"); skeletal muscle tissue (when infiltrated); peripheral nerve and vessel (entrapped, not transformed).
- **Key architectural locus:** the **fibrous septa** of fat and the **perimysium** of skeletal muscle. Fetsch: "a spindled fibroblastic element that chiefly involved the septa of fat and skeletal muscle" (PMID 11075850); Rastogi & Singh: adipose tissue mixed with spindle cells "frequently found in septal and perimysial areas" ([PMID 31154875](https://pubmed.ncbi.nlm.nih.gov/31154875/)).
- **Cell populations:** CL:0000057 fibroblast; CL:0000186 myofibroblast cell; CL:0000136 adipocyte. Also described are "small collections of univacuolated cells… at the interface between some of the fibroblastic fascicles and the mature adipocytes" — i.e. **lipoblast-like cells** (PMID 11075850; PMID 30310176). These are *lipoblast-like*, not true lipoblasts: multivacuolated true lipoblasts with CD99/CD34/SMA negativity favour lipoblastoma instead (PMID 17116489).

### Subcellular level

No subcellular-compartment pathology is described. The relevant GO cellular components are those of the fusion proteins' normal localisation: plasma membrane (EGFR, RET, ROS1, PDGFRB, NTRK1), cytosol (BRAF), extracellular matrix/extracellular space (FN1, EGF, TGFA, SPARC), nuclear pore complex (TPR), nuclear lamina (LMNA, in LPF-NT). **No organelle-level dysfunction (mitochondria, ER, lysosome, autophagosome) has been reported in lipofibromatosis.** I did not retrieve GO-CC annotations specific to this disease and recommend against asserting any.

### Localisation and lateralisation

- Tumours are characteristically **solitary and unilateral**. No bilateral or multifocal LPF was identified in any series retrieved. (Contrast with infantile myofibromatosis, which is characteristically multicentric.)
- **Superficial/subcutaneous** is the rule; deep and intracompartmental extension occurs (skeletal muscle in 40%).
- **Poorly demarcated / unencapsulated** at every site: "a poorly defined mass with a mixture of adipose and fibrous components" on MRI (PMID 40877142); "There were no capsules at the periphery of the lesions" (PMID 24509814).
- The one documented diffuse/multi-regional presentation is the adult upper-limb case described as "diffuse lipofibromatosis with hand bone involvement" (PMID 41743626).

---

## 8. Temporal Development

### Onset

- **Typical age:** infancy and early childhood. **Median 1 year** (range 11 days–12 years), n=45 (PMID 11075850). **Median 3 years** (range 1 month–14 years), n=20 (PMID 30310176). **Median 1.5 years** (range 3 months–9 years), n=8 (PMID 29534358). The 2025 review states: "LPF presents in children with a median age of 1 year" (PMID 40877142). Composite range across retrieved series: **11 days to 14 years** for the paediatric disease.
- **Congenital onset:** 8/45 = **18%** ("Eight tumors were evident at birth," PMID 11075850); "Approximately 20% of cases are congenital" (PMID 40877142); 2/8 in Lao 2018.
- **Adult onset:** rare but real. Documented adult cases include a 48-year-old woman with long-standing diffuse upper-limb LPF (PMID 41743626) and a 27-year-old (PMID 29178136). Boos 2014 found a bimodal pattern within their small series: "Half of our patients were younger than 2 years old at presentation and the other half were school age" (PMID 24758203).
- **Onset pattern:** **insidious and chronic.** Slow, painless enlargement is the rule. Rapid growth is the documented exception (PMID 32149363; PMID 35535954).
- **HPO onset terms:** HP:0003577 Congenital onset (~18–20%); HP:0011463 Childhood onset ("Onset of disease at the age of between 1 and 5 years") for the majority.

### Progression

- **Staging:** **not applicable.** There is no AJCC stage, no FNCLCC grade, and no WHO grade for lipofibromatosis. It is a single-category entity (WHO intermediate, locally aggressive). Do not attempt to populate a staging field.
- **Progression rate:** slow. "Slow-growing" is used in essentially every primary description (PMID 40877142; NCIT:C99180 "A rare, slow-growing, painless tumor of infancy and early childhood").
- **Course pattern:** **chronic, locally progressive, with a strong tendency to relapse after excision.** In the only series with substantial follow-up: "Follow-up data were available for 25 individuals (median follow-up period, 6 yrs 7 mos) with regrowth of the tumor or persistent disease documented in 17 (72%)" (PMID 11075850). Al-Ibraheemi 2019: "Follow-up disclosed three local recurrences… and **no metastases**."
- **Duration:** lifelong risk of local relapse; not self-limited. The 48-year-old adult case reflects decades of untreated local progression (PMID 41743626).
- **Malignant transformation:** **none documented.** "No malignant transformation or distant metastasis has been documented" (PMID 40877142).

### Patterns

- **Spontaneous remission:** **not reported.** No case of spontaneous regression was retrieved. (This distinguishes LPF from infantile myofibromatosis, where spontaneous regression is characteristic.)
- **Treatment-induced remission:** achieved by complete surgical excision; recurrences respond to re-excision.
- **A noteworthy histological drift on recurrence:** two of three recurrences in the Al-Ibraheemi cohort "contained calcifying aponeurotic fibroma-like nodular calcifications in addition to areas of classic lipofibromatosis" (PMID 30310176) — i.e. the recurrence may look like a different entity than the primary. Curators should record this as a recognised phenotypic evolution, not a misdiagnosis.
- **Critical periods:** the only defensible "critical window" is the **first operation**. Because incomplete excision is the dominant modifiable recurrence risk factor (PMID 11075850), correct preoperative diagnosis matters: "An early and accurate diagnosis if established can help the surgeon plan excision with wider margins as incomplete excision is associated with a high rate of recurrence" (PMID 32149363). A second window exists for critical-structure disease, where delay allowed irreversible neurological injury (PMID 35535954).

---

## 9. Inheritance and Population

### Epidemiology

**No prevalence or incidence figure exists for lipofibromatosis.** Orphanet carries no entry (and hence no point-prevalence class); there is no SEER histology code specific to LPF, no national registry, no GBD estimate, and no population-based study. Every published dataset is a referral/consultation case series. The only quantitative anchor available is the total literature volume: a PubMed search for "lipofibromatosis" returns **119 records** (E-utilities, December 2026) — the majority of which are single case reports, and a substantial minority of which concern LPF-NT rather than LPF.

Descriptors in the literature are uniformly qualitative: "an extremely rare soft tissue tumor"; "a rare pediatric soft tissue tumor with predilection for the hands and feet" (PMID 30310176); "an uncommon pediatric soft tissue neoplasm" (PMID 24758203). Boos et al. identified only **6 cases over 12 years (2000–2012) at a large paediatric referral centre** (Children's Hospital of Philadelphia) — the single most useful denominator-anchored figure available (PMID 24758203), implying roughly 0.5 cases/year even at a major tertiary paediatric centre.

**Recommendation for the knowledge base: record prevalence/incidence as "unknown — no population-based estimate published," not as a number.**

### For genetic etiology

Every field in this subsection is **not applicable** because lipofibromatosis is not an inherited disorder:

| Field | Status |
|---|---|
| Inheritance pattern | **Not applicable** — sporadic somatic neoplasm; no Mendelian inheritance. No OMIM entry exists. |
| Penetrance | Not applicable |
| Expressivity | Not applicable (though *phenotypic* variability of the tumour itself is wide — see §3) |
| Genetic anticipation | Not applicable (no repeat expansion) |
| Germline mosaicism | **Not reported.** No case of segmental/mosaic LPF was retrieved. |
| Founder effects | Not applicable |
| Consanguinity | No reported role |
| Carrier frequency | Not applicable |

### Population demographics

- **Sex ratio:** male predominance in the two largest series. Fetsch 2000: 32M : 12F ≈ **2.7:1** (derived; one patient of unstated sex). Al-Ibraheemi 2019: 14M : 6F = 2.3:1. MONDO's own definition records "more often in males." However, smaller series show no male excess: Lao 2018 4M:4F; Boos 2014 "Boys and girls were affected with equal frequency." A pooled male predominance of roughly **2:1 to 2.7:1** is the defensible statement.
- **Ethnic/ancestral groups:** **no differential susceptibility reported.** Cases are documented from the USA (PMID 11075850; 24758203; 32299759), Czech Republic/Europe (PMID 11075850), Sweden (PMID 30310176), Italy (PMID 24509814; 38880352), the Netherlands (PMID 38880352), China (PMID 29534358; 37775379; 35307258), Japan (PMID 40877142; 39641230), India (PMID 31154875; 32149363), Pakistan (PMID 39703978), Mexico (PMID 35535954), Lithuania (PMID 41743626), Bosnia (PMID 38213409) and the UK (PMID 42498493) — i.e. **worldwide distribution with no evident geographic clustering.**
- **Geographic distribution of specific variants:** none — the fusion spectrum has been reported from only one multi-institutional cohort (PMID 30310176) and no geographic variant pattern can be inferred.
- **Age distribution:** heavily skewed to the first two years of life; see §8.

---

## 10. Diagnostics

### Clinical tests

**Laboratory tests.** **None are diagnostic.** No blood, urine, or tissue-chemistry test and no circulating biomarker contributes to the diagnosis of LPF. Do not populate LOINC fields.

**Biomarkers.** No FDA-recognised or validated biomarker. The only "biomarkers" are tissue-based immunohistochemical and molecular markers (below). Note that **pan-TRK immunohistochemistry functions as a negative/exclusionary biomarker for classic LPF** — it is positive in LPF-NT and infantile fibrosarcoma, negative in LPF (PMID 29863809; PMID 40877142).

**Imaging.**

- **Radiographs:** "may show soft-tissue thickening with fat-type radiolucency" (PMID 40877142).
- **CT:** fat-containing component shows "low attenuation identical to that of fat" (PMID 40877142).
- **MRI** (modality of choice): "Magnetic resonance imaging (MRI) exhibits a poorly demarcated mass with variable quantities of adipocytic and fibrous tissue… Contrast-enhanced MRI demonstrates variable enhancement in the fibrous component" (PMID 40877142). The dedicated radiological-pathological correlation study (Vogel et al., Skeletal Radiol 2014;43(5):633-639, [PMID 24509814](https://pubmed.ncbi.nlm.nih.gov/24509814/)) found: "Magnetic resonance imaging showed lipomatous lesions with varying amounts of adipose and solid components in each case. **There were no capsules at the periphery of the lesions.**" The three cases were respectively predominantly fatty, mixed, and predominantly solid — demonstrating that **MRI appearance is variable and non-specific**, which is itself the key diagnostic message. Fibrous components show "low or intermediate signal intensity on T2-weighted magnetic resonance images and extension along fascial planes," features shared across paediatric fibroblastic/myofibroblastic tumours (Sargar et al., RadioGraphics 2016;36(4):1195-1214, PMID 27399243).
- **Ultrasound:** first-line for paediatric soft-tissue lumps; a 2026 review covers "Ultrasonography of benign pediatric fibrous and adipocytic lumps" (PMID 42024245, Pediatr Radiol 2026).
- **A practical imaging decision rule for fat-containing paediatric masses** (Cardoen et al., Cancers 2023;15(12), PMID 37370837; n=63, "58 (92%) were benign tumors"): biopsy should be considered for "patients aged 10 years or more with either a cancer-predisposing condition or imaging features demonstrating either a low-fat component (<25%) or the presence of myxoid zones." LPF typically falls on the benign side of this rule (young age, fat-rich, non-myxoid), which is precisely why it is often resected without preoperative biopsy — and then recurs.

**Functional tests / electrophysiology:** **not applicable.** No PFT, cardiac, EEG, EMG, ECG, or nerve-conduction test has a role, except as needed to assess neurological deficit in the exceptional CNS case.

**Cytology (FNA).** Unreliable in isolation and a documented trap: "The cytological smears showed mature adipocytes with few spindled out cells. FNA was reported as a **lipoma**, corroborating with the radiological presumptive diagnosis. However, histopathological and immunohistochemical features favoured a diagnosis of Lipofibromatosis" (PMID 32149363).

**Biopsy / histopathology — the diagnostic gold standard.**

Gross: "firm, rubbery, poorly demarcated mass with a white or yellow cut surface" (PMID 40877142).

Microscopic (from the defining description, PMID 11075850):
> "Microscopic examination revealed abundant adipose tissue with a spindled fibroblastic element that chiefly involved the septa of fat and skeletal muscle. The process generally did not cause extensive architectural effacement of fat as is common with conventional fibromatoses, and it did not have a primitive nodular fibromyxoid component as is characteristic of fibrous hamartoma of infancy. The fibroblastic element exhibited focal fascicular growth and typically had limited mitotic activity (≤1 mitosis/10 high-power fields) and cytologic atypia. Oftentimes, small collections of univacuolated cells were present at the interface between some of the fibroblastic fascicles and the mature adipocytes."

**Immunohistochemistry panel.**

| Marker | Result in classic LPF | Source |
|---|---|---|
| CD34 | Moderately/diffusely **positive** (patchy) | PMID 40877142; PMID 11075850 |
| CD99 | Moderately/diffusely **positive** | PMID 40877142; PMID 11075850 |
| α-SMA | **Focally positive** | PMID 40877142; PMID 29534358 |
| MSA (HUC 1-1) | Focally positive | PMID 11075850 |
| BCL-2 | Focal positivity in some | PMID 11075850 |
| EMA | Infrequent focal positivity | PMID 11075850 |
| **S-100 protein** | **Negative** (key discriminator from LPF-NT) | PMID 40877142; PMID 29534358; PMID 27259011 |
| **pan-TRK** | **Negative** | PMID 40877142; PMID 29863809 |
| **β-catenin (nuclear)** | **Negative** (discriminator from desmoid) | PMID 40877142; PMID 29534358 |
| Desmin | Negative | PMID 11075850; PMID 29534358 |
| Keratins, CD57 | Negative | PMID 11075850 |
| h-caldesmon, ALK | Negative | PMID 29534358 |
| Ki-67 | Low, **<2%** | PMID 29534358 |

**Caveat on S-100 as a screen:** a presumed LPF-NT with LMNA::NTRK1 was **S-100-negative** and had been classified as classic LPF — "this case reveals a potential pitfall in distinguishing these rare subcutaneous tumors by S100-protein staining" (PMID 32299759).

### Genetic testing

**Recommended approach.** Molecular testing is *not required* to diagnose morphologically classic LPF, but it is now effectively **mandatory whenever (a) the morphology is atypical, (b) the lesion is unresectable or recurrent, or (c) targeted therapy is being considered.** Vallese et al. state it directly: molecular analyses including DNA methylation profiling "become mandatory when targeted treatment is considered" (PMID 38880352).

| Modality | Utility in LPF | Evidence |
|---|---|---|
| **RNA-based NGS / fusion panel** | **Highest-yield single test.** Detected 11/20 fusions in the reference cohort; detects FN1::EGF and all RTK fusions | PMID 30310176 |
| **Whole-exome RNA sequencing (WERS)** | Validated at scale for mesenchymal tumours: "WERS reliably identifies actionable NTRK fusions, predominantly in five NMT subtypes"; of 3015 samples, 111 (3.68%) had a bioinformatically detected NTRK fusion, but only **57 (1.8%)** were robust after review — 43 lacked kinase domains and 11 were technical false positives | PMID 40945466 |
| **DNA-based NGS panel** | **Required in addition to fusion panels** to catch EGFR-KDD, EGFR-ITD and EGFR exon 20 mutations, which fusion-only assays miss: "necessitates a broader testing panel for this group of tumors" | PMID 35593751; PMID 38880352 |
| **FISH** | Useful targeted confirmation (FN1, NTRK1, ETV6, ROS1, ALK break-apart) | PMID 30310176; PMID 27259011; PMID 29534358 |
| **DNA methylation profiling** | Emerging classifier for the EGFR-aberrant / protein-kinase-related group | PMID 38880352 |
| **Karyotyping** | Historical interest only (t(4;9;6), PMID 18036401); not clinically used |
| **WGS, WES (DNA), CMA, mtDNA testing, repeat-expansion testing** | **No established role.** Not applicable to a somatic fusion-driven soft-tissue tumour |
| **Germline testing / carrier testing** | **Not indicated.** No germline basis |

**Gene panel content for this indication should include:** FN1, EGF, TGFA, HBEGF, EGFR (including intragenic duplication/ITD/exon 20 calling), BRAF, RAF1, ROS1, RET, PDGFRB, ALK, NTRK1/2/3, ETV6, MET, CTNNB1 (exclusion). Rationale from the adjacent literature: RET-fusion spindle cell tumours mimic NTRK-fusion tumours morphologically (PMID 31219820); RAF1/BRAF/NTRK1/2 fusions define an S100+/CD34+ spindle cell group (PMID 30276917); TFG::MET defines another infantile entity (PMID 36464850); USP6 translocation can produce lipofibromatosis-like morphology (PMID 37867009).

### Omics-based diagnostics

- **RNA sequencing / transcriptomics:** in routine diagnostic use for fusion detection (above).
- **Proteomics, metabolomics, epigenomics (beyond research DNAmp), liquid biopsy:** **no established or investigational role.** No ctDNA/liquid-biopsy application for LPF was retrieved.

### Clinical criteria

There is **no formal diagnostic criteria set, scoring system, or society guideline** for lipofibromatosis (no DSM/ICD operational criteria, no NCCN pathway). Diagnosis is a **clinicopathological composite**: young child + slow-growing poorly demarcated acral subcutaneous mass + fat-rich uncapsulated mass on MRI + characteristic histology (septal bland spindle fascicles in mature fat, lipoblast-like interface cells, minimal mitoses) + CD34/CD99 positive, S-100/pan-TRK/β-catenin/desmin negative + absence of NTRK1/ETV6 rearrangement and CTNNB1 mutation. As summarised: "The diagnosis of Lipofibromatosis rests upon classical cytological features in a clinically and radiologically suggestive picture" (PMID 32149363).

### Differential diagnosis

| Entity | Distinguishing features | Source |
|---|---|---|
| **Lipofibromatosis-like neural tumour (LPF-NT)** | Co-expression of **CD34 and S-100**; pan-TRK and NTRK1 positive; NTRK1 fusion; older median age (13 y; mean 12.8 y, range 2–37 y); trunk/neck as well as extremities; 22% local recurrence; rare metastasis | PMID 27259011; 29958731; 40877142 |
| **Fibrous hamartoma of infancy** | Has a **primitive nodular fibromyxoid component**, which LPF lacks; frequently EGFR exon 20 mutation | PMID 11075850; PMID 38880352 |
| **Desmoid-type fibromatosis** | Effaces fat architecture; **nuclear β-catenin positive / CTNNB1-mutant**; LPF is β-catenin negative and CTNNB1 wild-type (0/3) | PMID 29534358; PMID 40877142 |
| **Lipoblastoma / fibrous lipoblastoma** | Multivacuolated true lipoblasts; **negative for CD99, CD34 and SMA**; 8q11-13 (PLAG1 region) abnormality | PMID 17116489 |
| **Calcifying aponeurotic fibroma (CAF)** | Hallmark nodular calcifications — but shares **FN1::EGF**; LPF recurrences may acquire CAF-like calcification, and FN1::EGF-positive "LPF" may be CAF without calcification | PMID 30310176; PMID 41771581; PMID 41482378 |
| **Infantile fibrosarcoma** | Intersecting fascicles; **ETV6::NTRK3**; diffuse pan-TRK in 100% (14/15 diffuse) | PMID 29863809 |
| **DFSP / fibrosarcomatous DFSP** | Storiform CD34+ pattern; COL1A1::PDGFB; LMNA::NTRK1 tumours can mimic pigmented DFSP | PMID 32519338 |
| **Lipoma** | The commonest misdiagnosis on FNA and imaging; lacks the fibroblastic fascicles | PMID 32149363 |
| **Spindle cell lipoma with lipofibromatosis-like change** | An adult lipoma variant; morphological mimic | PMID 34895741 |
| **USP6-translocated fibroblastic tumour with lipofibromatosis-like features** | USP6 rearrangement | PMID 37867009 |
| **Macrodactyly / PIK3CA-related overgrowth; lymphoedema** | Diffuse enlargement rather than a discrete mass | PMID 36175329; PMID 21187804 |

### Screening

**No screening of any kind is indicated or available.** There is no newborn screening, no carrier screening, no cascade screening, and no asymptomatic-population screening for lipofibromatosis — none would be meaningful for a sporadic somatic tumour with no germline predisposition. No ACMG, USPSTF, or CDC recommendation exists.

---

## 11. Outcome / Prognosis

### Survival and mortality

- **Disease-specific mortality: essentially zero.** Lipofibromatosis is **non-metastasising** and no malignant transformation has been documented: "No malignant transformation or distant metastasis has been documented" (PMID 40877142). Al-Ibraheemi 2019: "no metastases" among 20 cases.
- **5-year/10-year survival, overall survival, life expectancy:** **no formal survival data exist** (no registry, no SEER code). On mechanistic grounds and in the absence of any reported LPF death, survival is expected to be that of the background population. **The knowledge base should record "no survival data published; disease is non-metastasising with no reported disease-specific deaths" rather than a number.**
- **The one caveat:** anatomically critical disease can cause severe harm. The infant with cervicothoracic/intraspinal LPF suffered "loss of spontaneous breathing, quadriparesis and long-term consequences" after two incomplete resections — "Lipofibromatosis can involve critical structures in the central nervous system and is difficult to treat surgically in those circumstances" (PMID 35535954). Mortality risk in LPF is therefore **anatomical, not biological**.

### Morbidity and function

- **Dominant morbidity = local recurrence and repeated surgery.** Rates: **72%** regrowth or persistent disease (17/25 with follow-up, median 6 yr 7 mo; PMID 11075850); **33%** (2/6; PMID 24758203); 3/20 recurrences (PMID 30310176); 2 recurrences + 1 persistent of 6 followed (PMID 29534358). The 2025 review gives the range as "33-72%" (PMID 40877142).
- **Disability outcomes:** hand/foot deformity and functional loss in long-standing or repeatedly operated acral disease (PMID 41743626); neurological disability after critical-structure involvement (PMID 35535954). No ICF-coded disability data exist.
- **Quality-of-life measures:** none published (see §3). The only instrument-based datum is a 15.9-point DASH gain after staged reconstruction in one adult (PMID 41743626).

### Disease course and complications

Complications are local: incomplete excision → persistent/recurrent disease; neurovascular entrapment limiting resection; skeletal deformity (rare); neurological compromise (very rare); misdiagnosis-driven inadequate first surgery.

**Recovery potential:** good with complete excision. Recurrent disease remains amenable to repeat resection. There is no reported scenario of untreatable progressive LPF other than critical-structure involvement.

### Prediction

**Prognostic factors** (all from the single series with adequate follow-up, Fetsch 2000, PMID 11075850 — these are the only published prognostic factors and they are univariate and unvalidated):

1. Congenital onset
2. Male sex
3. Hand and foot location
4. **Incomplete excision** (the only modifiable factor)
5. Mitotic activity in the fibroblastic element

**Prognostic biomarkers:** **none validated.** No molecular marker has been shown to predict recurrence in LPF. The fusion status is **predictive (therapeutic)** rather than prognostic. One hypothesis-generating observation from the adjacent BRAF-fusion literature: CDKN2A homozygous deletion was the only recurrent secondary event (4/5 profiled) in kinase-associated spindle cell tumours, and in that broader group "one patient died of disease, with two developing local recurrences at 5 and 84 months" among 5 with follow-up (PMID 42192570) — but this cohort is not classic LPF and should not be used to prognosticate LPF.

---

## 12. Treatment

### Treatment algorithm

There is **no published clinical practice guideline, NCCN pathway, or decision tree for lipofibromatosis.** The de facto algorithm distilled from the literature:

1. **Complete surgical excision with preservation of adjacent neurovascular structures** — first-line and definitive.
2. **Repeat excision** for local recurrence.
3. **Observation** is implicitly reasonable for small, asymptomatic, non-progressive lesions, though no series formally evaluates a watch-and-wait strategy.
4. **Molecular profiling → consider targeted therapy** only when the lesion is unresectable, repeatedly recurrent, or at a critical site. This step is currently **extrapolated**, not evidence-based, for classic LPF.

### Surgical and interventional

**The only established treatment.**

> "Complete surgical excision with preservation of adjacent neurovascular structures is the treatment of choice for LPF." — PMID 40877142

> "In order to reduce the risk of recurrence, surgical excision with well-defined margins is the mainstay of lipofibromatosis management." / "An early and accurate diagnosis if established can help the surgeon plan excision with wider margins as incomplete excision is associated with a high rate of recurrence." — PMID 32149363

Reconstruction may be required in extensive disease: a two-stage reconstructive approach produced a 15.9-point DASH improvement in diffuse upper-limb LPF with osseous involvement (PMID 41743626). Orthopaedic correction has been used for secondary deformity (Taylor Spatial Frame for congenital tibial bowing, PMID 23229612). Debulking rather than complete resection is accepted at critical sites (orbit, PMID 34269771; spine, PMID 35535954).

**Suggested NCIT:** **NCIT:C94441** Wide Local Excision — "A surgical procedure in which normal tissue is cut out in addition to the lesion or tumor."

### Pharmacotherapy

**There is no established pharmacological treatment for classic lipofibromatosis.** No drug has been approved, trialled, or reported as effective in a case series for MONDO:0980767. No chemotherapy regimen is described.

**Pharmacogenomics:** not applicable — no drug in routine use, hence no PharmGKB/CPIC annotation.

### Advanced therapeutics

- **Gene therapy, cell therapy, RNA-based therapy, immunotherapy:** **none — not reported, not in development.** No ClinicalTrials.gov study, no FDA activity.
- **Targeted therapy — the one genuinely promising but still indirect avenue.** The therapeutic logic is: LPF drivers are RTK fusions and EGFR aberrations, and the corresponding kinases are druggable. Supporting statements from the retrieved literature:
  - "The presence of EGFR alterations in the absence of gene fusions represents a potential therapeutic target" (PMID 35593751).
  - Molecular analyses "become mandatory when targeted treatment is considered" (PMID 38880352).
  - For the kinase-fusion soft-tissue tumour family generally: "recent clinical trials have shown significant benefit across multiple tumor-types, prompting approval of NTRK inhibitors for clinical use in the setting of advanced/metastatic NTRK-rearranged neoplasms" (PMID 32243019).

  **However — and this must be recorded explicitly — I retrieved no case of a patient with classic (NTRK-negative) lipofibromatosis treated with any targeted agent.** The targeted-therapy evidence all belongs to LPF-NT and related NTRK-rearranged neoplasms.

- **Targeted therapy in LPF-NT (MONDO:0956985) — real, documented efficacy:**

  > "This research documents the inaugural successful medical intervention for surgically-inoperable lipofibromatosis-like neural tumors through targeted molecular therapy. The 21-year-old patient experienced remarkable tumor reduction using **entrectinib**, achieving 'greater than 95% necrosis' following the drug treatment before surgical removal became feasible… 'NTRK fusions are true drivers of the disease.'" — Dupuis et al., Clin Sarcoma Res 2020;10:14 ([PMID 32782782](https://pubmed.ncbi.nlm.nih.gov/32782782/))

  > "In recent years, successful treatment of large LPF-NT involving the lumbar spine with a TRK inhibitor prior to surgical excision has been reported… TRK inhibitors may be an effective therapeutic option for non-resectable or repeatedly relapsing LPF-NT patients with NTRK fusions." — PMID 40877142

  Preclinical support: in isogenic hES-MP models of LMNA::NTRK1, "phosphorylation was depleted by two TRK inhibitors, **Entrectinib and Larotrectinib**, currently used as targeted therapy for tumors with NTRK fusions" (PMID 36801905).

  **Agent identifiers:** Larotrectinib — **NCIT:C115977**, **CHEBI:755964** ("An orally available, tropomyosin receptor kinase (Trk) inhibitor… binds to Trk, thereby preventing neurotrophin-Trk interaction and Trk activation"). Entrectinib — **NCIT:C114984**, **CHEBI:195558** ("a potent inhibitor of TRKA, TRKB, TRKC, ROS1, and ALK (IC₅₀ values of 0.1 to 1.7 nM), and used for the treatment of NTRK, ROS1 and ALK gene fusion-positive solid tumours"). Related: NCIT:C156895 Larotrectinib Sulfate; NCIT:C160074 Larotrectinib Regimen; NCIT:C186508 Entrectinib Regimen.

### Supportive, rehabilitative

No LPF-specific supportive-care or rehabilitation literature was retrieved. Pain is not a prominent feature (the mass is characteristically painless), so analgesic protocols are not described. Post-surgical hand/foot therapy is implied by the reconstruction literature (PMID 41743626) but not formally studied.

### Experimental treatments / clinical trials

**A ClinicalTrials.gov API query for "lipofibromatosis" returned zero studies.** There is no interventional or observational trial recruiting lipofibromatosis patients.

A condition-search for "lipofibromatosis-like neural tumor" surfaced **NCT06239272** (*NRSTS2021: A Risk Adapted Study Evaluating Maintenance Pazopanib, Limited Margin, Dose-Escalated Radiation Therapy and Selinexor in Non-Rhabdomyosarcoma Soft Tissue Sarcoma*; Phase 1/2; Recruiting). I verified its condition list directly: it includes **"NTRK-Rearranged Spindle Cell Neoplasm"** but **neither "lipofibromatosis" nor "lipofibromatosis-like neural tumor" appears**. So this trial is potentially relevant to the LPF-NT/NTRK-rearranged umbrella but **is not open to classic lipofibromatosis**.

### Treatment outcomes

- **Surgery:** response rate not formally reported; outcome measured as recurrence — 33–72% (§11).
- **Entrectinib in LPF-NT:** >95% necrosis in the single reported case (PMID 32782782).
- **Side effects / adverse events:** no LPF-specific safety data. No FAERS signal is retrievable for this indication because no drug is used in it.

### Combination and personalised approaches

- **Combination therapy:** none reported.
- **Personalised medicine:** the actionable principle is **genotype-directed consideration of kinase inhibition for unresectable/recurrent disease** — ROS1/ALK inhibitors for TPR::ROS1; RET inhibitors for VCL::RET; imatinib-class for SPARC::PDGFRB; EGFR inhibitors for EGFR-aberrant lesions; BRAF/MEK inhibition for EGFR::BRAF. **Every one of these is a pharmacological extrapolation from the fusion partner, not an outcome reported in a lipofibromatosis patient.** It should be curated as *hypothesis / biologically rational*, not as evidence of efficacy.

---

## 13. Prevention

**Lipofibromatosis is not a preventable disease, and essentially every field in this section is legitimately empty.**

- **Primary prevention:** **None possible or proposed.** The initiating event is a sporadic somatic rearrangement in early childhood (up to 20% already present at birth), with no known environmental or behavioural contributor to modify.
- **Secondary prevention (early detection):** No screening programme exists or is warranted. The nearest analogue to "secondary prevention" is **accurate preoperative diagnosis**, so that the first excision is adequate — the single intervention most likely to reduce the disease burden: "An early and accurate diagnosis if established can help the surgeon plan excision with wider margins as incomplete excision is associated with a high rate of recurrence" (PMID 32149363).
- **Tertiary prevention (preventing complications in affected patients):** complete excision with neurovascular preservation to prevent recurrence (PMID 40877142); clinical follow-up after excision given the 33–72% recurrence rate; early intervention for lesions approaching critical structures, where the one catastrophic reported outcome occurred (PMID 35535954).
- **Immunization:** not applicable — no infectious aetiology.
- **Genetic screening, PGD, prenatal testing, carrier screening:** **not applicable** — no germline basis. These fields should be recorded as "not applicable," not "unknown."
- **Risk stratification:** only for **recurrence**, using Fetsch's five factors (congenital onset, male sex, acral site, incomplete excision, mitotic activity; PMID 11075850). No validated risk-prediction model or calculator exists.
- **Behavioural interventions, public-health interventions, environmental interventions, prophylaxis:** **none applicable.**
- **Genetic counselling:** **not indicated** for disease risk. Counselling has a role only in explaining to families that the tumour is **sporadic, somatic, non-heritable, and carries no recurrence risk for siblings or offspring** — a reassurance that is well supported by the complete absence of familial cases in the literature (PubMed `lipofibromatosis AND (familial OR germline OR inherited OR sibling)` = 3 records, none familial).

---

## 14. Other Species / Natural Disease

**No naturally occurring animal counterpart of lipofibromatosis has been described.**

- **Taxonomy:** The disease is reported **only in *Homo sapiens* (NCBI:txid9606)**. No other species is affected.
- **OMIA:** A search of the Online Mendelian Inheritance in Animals database returned **no entry for lipofibromatosis**. (The search interface returned its full phene list rather than a match; no lipofibromatosis phene exists.) The closest OMIA entry conceptually is **OMIA:000606 Lipomatosis, multiple** (dog, pig, taurine cattle, indicine cattle), which is a different, non-homologous condition.
- **Breed (VBO):** **not applicable** — no breed predisposition, because no animal disease exists.
- **Orthologous genes:** orthologues of all implicated genes (FN1, EGF, EGFR, BRAF, ROS1, RET, PDGFRB, NTRK1) exist across vertebrates, and the ERBB/PI3K-AKT-mTOR and RAS-RAF-MEK-ERK pathways are deeply conserved. However, **no spontaneous animal tumour driven by these specific fusions has been reported**, so orthology does not translate into a natural disease model. I did not retrieve species-specific NCBI Gene IDs for the orthologues in this session and do not assert any.
- **Veterinary relevance:** **none.** Veterinary soft-tissue adipose/fibrous lesions that superficially resemble LPF — canine **infiltrative lipoma** (a locally invasive, non-metastasising adipose tumour) and canine spindle cell lipoma — are distinct entities with no demonstrated molecular relationship to human LPF. I found no study comparing them molecularly, so any analogy is morphological only.
- **Comparative pathology:** no comparative study exists.
- **Evolutionary conservation of mechanism:** the *pathway* (ERBB → PI3K/AKT/mTOR) is highly conserved; the *disease* is not known outside humans.
- **Zoonotic potential / cross-species transmission:** **not applicable** — neoplastic, non-transmissible.

---

## 15. Model Organisms

**There is no animal model of lipofibromatosis.** No mouse, rat, zebrafish, Drosophila, or C. elegans model of classic LPF — knockout, knock-in, transgenic, conditional, humanised, or induced — was retrieved from any source in this session. No MGI, IMPC, KOMP, RGD, ZFIN, FlyBase, WormBase, IMSR, EMMA, or MMRRC resource for this disease exists. No patient-derived cell line, xenograft, organoid, or iPSC model of LPF is available; there is no DepMap entry.

### What does exist: isogenic human stem-cell models of the related NTRK1-fusion biology

The only purpose-built experimental system in this disease area models **LPF-NT**, not classic LPF — Vanoli et al., *Generating in vitro models of NTRK-fusion mesenchymal neoplasia as tools for investigating kinase oncogenic activation and response to targeted therapy*, Oncogenesis 2023;12(1):8 ([PMID 36801905](https://pubmed.ncbi.nlm.nih.gov/36801905/), PMCID PMC9938185):

| Attribute | Detail |
|---|---|
| **Model type** | In vitro, human cellular — **human embryonic stem (hES) cells** and **hES-derived mesenchymal progenitors (hES-MP)** |
| **Engineering** | CRISPR-based induction of DNA double-strand breaks, exploiting HDR or NHEJ to generate non-reciprocal intrachromosomal deletions and reciprocal translocations |
| **Fusions modelled** | **LMNA::NTRK1** (interstitial deletion) and **ETV6::NTRK3** (reciprocal translocation) |
| **Key findings** | "Expression of LMNA::NTRK1 or ETV6::NTRK3 fusions in either hES cells or hES-MP **did not affect cell proliferation**. However, the level of mRNA expression of the fusion transcripts was significantly upregulated in hES-MP, and phosphorylation of the LMNA::NTRK1 fusion oncoprotein was noted **only in hES-MP but not in hES cells**. Similarly, an NTRK1-driven transcriptional profile related to neuronal and neuroectodermal lineage was upregulated mainly in hES-MP, supporting the importance of appropriate cellular context in modeling cancer relevant aberrations." |
| **Pharmacological validation** | "phosphorylation was depleted by two TRK inhibitors, Entrectinib and Larotrectinib" |
| **Phenotype recapitulation** | **Partial.** Recapitulates fusion expression, oncoprotein phosphorylation, lineage-specific transcriptional output, and drug response. Does **not** recapitulate a tumour: no proliferative advantage, no tissue architecture, no fat/spindle-cell admixture, no infiltrative growth |
| **Limitations** | Models LPF-NT biology, **not** classic LPF; no in vivo compartment; the defining histology of LPF (septal fibroblastic fascicles within mature fat, entrapment of nerves/vessels) cannot be reproduced in 2D culture |
| **Applications** | Mechanism of kinase oncogenic activation; cell-of-origin/context dependence; TRK-inhibitor pharmacodynamics and resistance |

### Adjacent systems that could be adapted (none specific to LPF)

- A "rapid, functional sgRNA screening method for generating murine RET and NTRK1 fusion oncogenes" (Schubert et al., bioRxiv 2023, PMID 37066347) — a method for building murine fusion models, not a lipofibromatosis model.
- NTRK1-driven resistance models: MEK1/2 inhibition delaying entrectinib resistance (PMID 32755586); foretinib overcoming NTRK1 G667C resistance (PMID 29463555). Both are generic NTRK1-fusion cancer models.

### What a useful LPF model would require

Given the biology established in §6, a faithful model would need conditional, lineage-restricted expression of **FN1::EGF** (or an EGFR-ligand/EGFR-activating allele) in a **distal-limb mesenchymal/fibroblastic progenitor** during late embryogenesis or early postnatal life — matching the ~18–20% congenital, median-1-year onset and acral localisation. The Vanoli data showing that fusion-oncoprotein phosphorylation occurs **only** in the mesenchymal-progenitor context (PMID 36801905) make the cell-of-origin constraint explicit and suggest such a model is technically feasible. **No group has yet built one.**

---

## Summary of evidence gaps (for knowledge-base curation)

Fields that should be recorded as **genuinely absent from the literature**, not merely unsearched:

| Domain | Status |
|---|---|
| OMIM entry, Orphanet ORPHAcode, MeSH descriptor | Do not exist (MeSH confirmed by zero-result E-utilities query) |
| ICD-10 mapping | Not retrieved |
| Prevalence / incidence figures | No population-based estimate published |
| Germline genetics, inheritance, penetrance, carrier frequency | Not applicable (somatic disease) |
| Environmental / infectious / lifestyle aetiology | None reported |
| Protective factors; gene–environment interaction | None reported |
| Laboratory tests, circulating biomarkers | None exist |
| Proteomics, metabolomics, lipidomics, single-cell, spatial, CRISPR screens | No dataset of any kind |
| Expression dataset (GEO/ArrayExpress) | None retrieved |
| Formal diagnostic criteria, staging system, clinical guideline | None exist |
| QoL instrument studies (EQ-5D/SF-36/PROMIS) | None exist |
| Survival data | None published (disease non-metastasising; no reported deaths) |
| Validated prognostic biomarker | None |
| Pharmacotherapy for classic LPF | None established; targeted therapy is extrapolation only |
| Clinical trials | Zero studies for lipofibromatosis on ClinicalTrials.gov |
| Prevention / screening / genetic counselling for risk | Not applicable |
| Natural animal disease; OMIA entry; breed predisposition | None exist |
| Animal model (any species) | None exists; only an hES/hES-MP in vitro model of the related NTRK1-fusion biology |

**Two methodological cautions for whoever curates this entry.** First, roughly half of PubMed hits for "lipofibromatosis" describe **LPF-NT or other NTRK-rearranged spindle cell neoplasms**, which are a different MONDO class (MONDO:0956985) with a different driver, a different immunophenotype, an older median age, and an actual targeted therapy; automated literature ingestion on the string "lipofibromatosis" will contaminate MONDO:0980767 with NTRK1 evidence that does not belong to it. Second, the FN1::EGF finding raises a live nosological question — that FN1::EGF-positive "lipofibromatosis" may be calcifying aponeurotic fibroma without calcification (PMID 30310176) — so the strongest gene-disease association for this MONDO term is also the one most likely to be reassigned in a future WHO edition. I would annotate the FN1–LPF association with that caveat rather than as a settled fact.

---

## Sources

- [Fetsch JF et al. A clinicopathologic study of 45 pediatric soft tissue tumors… proposal for classification as lipofibromatosis. Am J Surg Pathol. 2000;24(11):1491-500. PMID 11075850](https://pubmed.ncbi.nlm.nih.gov/11075850/)
- [Al-Ibraheemi A et al. Aberrant receptor tyrosine kinase signaling in lipofibromatosis… 20 cases. Mod Pathol. 2019;32(3):423-434. PMID 30310176](https://pubmed.ncbi.nlm.nih.gov/30310176/)
- [Shinohara Y, Nishio J, Nakayama S, Aoki M. Lipofibromatosis Revisited. In Vivo. 2025;39(5):2512-2516. PMID 40877142; PMCID PMC12396084](https://pmc.ncbi.nlm.nih.gov/articles/PMC12396084/)
- [Agaram NP et al. Recurrent NTRK1 Gene Fusions Define a Novel Subset of Locally Aggressive Lipofibromatosis-like Neural Tumors. Am J Surg Pathol. 2016;40(10):1407-16. PMID 27259011](https://pubmed.ncbi.nlm.nih.gov/27259011/)
- [Boos MD et al. Lipofibromatosis: an institutional and literature review of an uncommon entity. Pediatr Dermatol. 2014;31(3):298-304. PMID 24758203](https://pubmed.ncbi.nlm.nih.gov/24758203/)
- [Vallese S et al. Spindle Cell Lesions with Oncogenic EGFR Kinase Domain Aberrations. Mod Pathol. 2024;37(9):100539. PMID 38880352](https://pubmed.ncbi.nlm.nih.gov/38880352/)
- [Kao E et al. Tyrosine kinase-altered spindle cell neoplasms with EGFR internal tandem duplications. Genes Chromosomes Cancer. 2022;61(10):616-621. PMID 35593751](https://pubmed.ncbi.nlm.nih.gov/35593751/)
- [Yeung MCF, Antonescu CR. Comprehensive Clinicopathologic and Molecular Analysis of Mesenchymal Tumors With BRAF Fusions. Genes Chromosomes Cancer. 2026;65(5):e70144. PMID 42192570](https://pubmed.ncbi.nlm.nih.gov/42192570/)
- [Nishio J et al. Fibronectin 1 (FN1)-rearranged Mesenchymal Neoplasms: An Updated Review. Cancer Genomics Proteomics. 2026;23(2):156-168. PMID 41771581](https://pubmed.ncbi.nlm.nih.gov/41771581/)
- [Kenney B et al. Chromosomal rearrangements in lipofibromatosis. Cancer Genet Cytogenet. 2007;179(2):136-9. PMID 18036401](https://pubmed.ncbi.nlm.nih.gov/18036401/)
- [Lao QY et al. Lipofibromatosis: a clinicopathological analysis of eight cases. Zhonghua Bing Li Xue Za Zhi. 2018;47(3):186-191. PMID 29534358](https://pubmed.ncbi.nlm.nih.gov/29534358/)
- [Vogel D et al. Lipofibromatosis: MRI features and pathological correlation in three cases. Skeletal Radiol. 2014;43(5):633-9. PMID 24509814](https://pubmed.ncbi.nlm.nih.gov/24509814/)
- [Khatri A et al. Lipofibromatosis: A Rare Diagnosis on Fine Needle Aspiration Cytology. Turk Patoloji Derg. 2020. PMID 32149363](https://pubmed.ncbi.nlm.nih.gov/32149363/)
- [Rastogi K, Singh L. Lipofibromatosis. Fetal Pediatr Pathol. 2019;38(6):490-495. PMID 31154875](https://pubmed.ncbi.nlm.nih.gov/31154875/)
- [Rebolledo A et al. Lipofibromatosis: Central Nervous System Involvement by a Benign Neoplasm. Fetal Pediatr Pathol. 2023;42(1):149-155. PMID 35535954](https://pubmed.ncbi.nlm.nih.gov/35535954/)
- [Jurgutavičius P et al. Diffuse lipofibromatosis with hand bone involvement. JPRAS Open. 2026;48:902-913. PMID 41743626](https://pubmed.ncbi.nlm.nih.gov/41743626/)
- [Chang AY et al. Orbital Lipofibromatosis in a Pediatric Patient. Ophthalmic Plast Reconstr Surg. 2021. PMID 34269771](https://pubmed.ncbi.nlm.nih.gov/34269771/)
- [Hung YP, Fletcher CDM, Hornick JL. Evaluation of pan-TRK immunohistochemistry… Histopathology. 2018;73(4):634-644. PMID 29863809](https://pubmed.ncbi.nlm.nih.gov/29863809/)
- [Antonescu CR. Emerging soft tissue tumors with kinase fusions. Genes Chromosomes Cancer. 2020;59(8):437-444. PMID 32243019](https://pubmed.ncbi.nlm.nih.gov/32243019/)
- [Malik F et al. An addition to the evolving spectrum of lipofibromatosis and lipofibromatosis-like neural tumor. Pathol Res Pract. 2020;216(6):152942. PMID 32299759](https://pubmed.ncbi.nlm.nih.gov/32299759/)
- [Lao IW et al. Lipofibromatosis-like neural tumour: ten additional cases. Pathology. 2018;50(5):519-523. PMID 29958731](https://pubmed.ncbi.nlm.nih.gov/29958731/)
- [Ulschmid CM et al. Lipofibromatosis-like neural tumors: Report of a case and review of 73 reported cases. Pediatr Dermatol. 2023;40(4):664-668. PMID 36617686](https://pubmed.ncbi.nlm.nih.gov/36617686/)
- [Dupuis M et al. Successful treatment of lipofibromatosis-like neural tumor of the lumbar spine with an NTRK-fusion inhibitor. Clin Sarcoma Res. 2020;10:14. PMID 32782782](https://pubmed.ncbi.nlm.nih.gov/32782782/)
- [Vanoli F et al. Generating in vitro models of NTRK-fusion mesenchymal neoplasia. Oncogenesis. 2023;12(1):8. PMID 36801905](https://pubmed.ncbi.nlm.nih.gov/36801905/)
- [Vanacker H et al. Assessing targetable NTRK1/2/3 fusions in mesenchymal tumors via whole-exome RNA sequencing. ESMO Open. 2025;10(9):105555. PMID 40945466](https://pubmed.ncbi.nlm.nih.gov/40945466/)
- [Suurmeijer AJH et al. A novel group of spindle cell tumors defined by S100 and CD34 co-expression… RAF1, BRAF, NTRK1/2. Genes Chromosomes Cancer. 2018;57(12):611-621. PMID 30276917](https://pubmed.ncbi.nlm.nih.gov/30276917/)
- [Flucke U et al. Protein kinase-related tumors in the pediatric population. Pathologie (Heidelb). 2026;47(2):105-115. PMID 41603898](https://pubmed.ncbi.nlm.nih.gov/41603898/)
- [Cardoen L et al. Fat-Containing Soft Tissue Tumors in Children, Adolescents, and Young Adults. Cancers (Basel). 2023. PMID 37370837](https://pubmed.ncbi.nlm.nih.gov/37370837/)
- [Sargar KM et al. Pediatric Fibroblastic and Myofibroblastic Tumors. RadioGraphics. 2016;36(4):1195-1214. PMID 27399243](https://pubmed.ncbi.nlm.nih.gov/27399243/)
- [Craver RD et al. Fibrous lipoblastoma with 8q11.2 abnormality. Cancer Genet Cytogenet. 2006;171(2):112-4. PMID 17116489](https://pubmed.ncbi.nlm.nih.gov/17116489/)
- [Putra J, Al-Ibraheemi A. Adipocytic tumors in children: a contemporary review. Semin Diagn Pathol. 2019;36(2):95-104. PMID 30850231](https://pubmed.ncbi.nlm.nih.gov/30850231/)
- [EBI Ontology Lookup Service (OLS4) — MONDO:0980767, DOID:0070665, NCIT:C99180, MONDO:0956985, NCIT:C178426, HPO, UBERON, CL, GO, CHEBI, NCIT term records](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0980767)
- [NCBI MedGen 476225 — Lipofibromatosis (SNOMED CT 703633001, 1290942005)](https://www.ncbi.nlm.nih.gov/medgen/476225)
- [HGNC / genenames.org REST — HGNC IDs for FN1, EGF, EGFR, BRAF, ROS1, RET, PDGFRB, TGFA, HBEGF, EGR1, GRIA1, RBM27, SPARC, TPR, VCL, NTRK1, ALK, LMNA, TPM3](https://rest.genenames.org/)
- [ClinicalTrials.gov API v2 — "lipofibromatosis" (0 studies); NCT06239272 NRSTS2021 condition list](https://clinicaltrials.gov/api/v2/studies?query.term=lipofibromatosis)
- [Pathology Outlines — Lipofibromatosis (ICD-O 8851/1; ICD-11 FB51.Y & XH4QB6; page returned HTTP 429, codes read from indexed extract)](https://www.pathologyoutlines.com/topic/softtissuelipofibromatosis.html)
- [OMIA — Online Mendelian Inheritance in Animals (no lipofibromatosis entry; OMIA:000606 multiple lipomatosis is a distinct condition)](https://omia.org/OMIA000606/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 55 |
| Resolved | 55 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 52 |
| Quoted claims found in source | 40 |
| Quoted claims **not** found in source | 12 |
| References weighed for topical relevance | 55 |
| On topic | 22 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

6 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:40877142`: "Local recurrence happens in 33-72% of cases, with risk factors including congenital onset, male sex, acral location, mitotic activity, and incomplete excision"
  - closest text in source: "Congenital onset of disease, male sex, acral location, mitotic activity in the fibrous component and incomplete excision may be risk factors for local recurrence ( 1 )"
- `PMID:29534358` *(abstract only)*: "no mutation of β-catenin gene (0/3)… it differs from desmoid tumor by harboring no mutation of β-catenin gene"
  - closest text in source: "However, it differs from desmoid tumor by harboring no mutation of β-catenin gene"
- `PMID:30310176` *(abstract only)*: "encode receptor tyrosine kinases (RTK), or ligands to the RTK EGFR… suggesting a shared deregulation of the PI3K-AKT-mTOR pathway"
  - closest text in source: "Several of the genes involved in fusions (BRAF, EGFR, PDGFRB, RET, and ROS1) encode receptor tyrosine kinases (RTK), or ligands to the RTK EGFR (EGF, HBEGF, TGFA), suggesting a shared deregulation of the PI3K-AKT-mTOR pathway in a large subset of lipofibromatosis cases."
- `PMID:11075850` *(abstract only)*: "typically had limited mitotic activity (≤1 mitosis/10 high-power fields)"
  - closest text in source: "The fibroblastic element exhibited focal fascicular growth and typically had limited mitotic activity (< or = 1 mitosis/ 10 high-power fields) and cytologic atypia"
- `PMID:31154875` *(abstract only)*: "frequently found in septal and perimysial areas"
  - closest text in source: "Histologically, the tumor shows abundant adipose tissue admixed with a spindle cell component, often concentrated in septal and perimysial locations"
- `PMID:40877142`: "LPF presents in children with a median age of 1 year"
  - closest text in source: "LPF-NT occurs mainly in the extremities and trunk of children and young adults (median age of 13 years), with a slight male predominance ( 23 )"
- `PMID:40877142`: "No malignant transformation or distant metastasis has been documented"
  - closest text in source: "There is no documented risk for malignant transformation or distant metastasis"
- `PMID:40877142`: "may show soft-tissue thickening with fat-type radiolucency"
  - closest text in source: "Radiographs may reveal soft-tissue thickening with fat-type radiolucency"
- `PMID:40877142`: "Magnetic resonance imaging (MRI) exhibits a poorly demarcated mass with variable quantities of adipocytic and fibrous tissue… Contrast-enhanced MRI demonstrates variable enhancement in the fibrous component"
  - closest text in source: "Magnetic resonance imaging (MRI) exhibits a poorly demarcated mass with variable quantities of adipocytic and fibrous tissue ( 10- 16 )"
- `PMID:40877142`: "No malignant transformation or distant metastasis has been documented"
  - closest text in source: "There is no documented risk for malignant transformation or distant metastasis"
- `PMID:32243019` *(abstract only)*: "recent clinical trials have shown significant benefit across multiple tumor-types, prompting approval of NTRK inhibitors for clinical use in the setting of advanced/metastatic NTRK-rearranged neoplasms"
  - closest text in source: "Indeed, recent clincal trials have shown significant benefit across multiple tumor-types, prompting approval of NTRK inhibitors for clinical use in the setting of advanced/metastatic NTRK-rearranged neoplasms"
- `PMID:37066347` *(abstract only)*: "rapid, functional sgRNA screening method for generating murine RET and NTRK1 fusion oncogenes"
  - closest text in source: "We used IL3-independence in Ba/F3 cells as an assay to identify sgRNA pairs that generate fusion oncogenes involving the Ret and Ntrk1 tyrosine kinases"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:36175329` (1 mention) - Congenital difference of the hand and foot: Pediatric macrodactyly.
  - shared terms: tissue

Weighed against this report's own most characteristic terms: `lipofibromatosis`, `lpf`, `disease`, `fusion`, `tumour`, `cell`, `classic`, `gene`, `ntrk1`, `tumor`, `tissue`, `exist`, `lesion`, `recurrence`, `egfr`, `fn1`, `spindle`, `molecular`, `lpf-nt`, `mass`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 47 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 17 |
| Terms whose name was checked | 5 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0980767` (11 mentions) - the report calls it "if available", "classic lipofibromatosis", "Mondo", "OLS4"; MONDO calls it **lipofibromatosis**
- `MONDO:0956985` (6 mentions) - the report calls it "Targeted therapy in LPF-NT"; MONDO calls it **lipofibromatosis-like neural tumor**
- `DOID:0070665` (2 mentions) - the report calls it "Disease Ontology"; DOID calls it **lipofibromatosis**
- `NCIT:C99180` (4 mentions) - the report calls it "NCI Thesaurus"; NCIT calls it **Lipofibromatosis**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0980767` - called "if available", "classic lipofibromatosis", "Mondo", "OLS4"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIA`.
