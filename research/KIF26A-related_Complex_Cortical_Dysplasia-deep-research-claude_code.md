---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T20:37:38.836164'
end_time: '2026-12-04T20:45:48.205459'
duration_seconds: 489.37
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: KIF26A-related Complex Cortical Dysplasia
  mondo_id: MONDO:0859332
  category: Mendelian
  causal_genes: KIF26A
  omim_id: OMIM:620156
  synonyms: CDCBM11; complex cortical dysplasia with other brain malformations 11;
    KIF26A-related disorder; congenital hydrocephalus with megacolon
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
  web_search_requests: 10
  num_turns: 1
  total_cost_usd: 0.9969684399999998
  session_id: 292280a5-cf43-45f9-8f49-17b4bb96a1a6
  stop_reason: end_turn
  tool_calls: 34
  retrieval_calls: 34
  assistant_text_blocks: 9
citation_count: 15
reference_validation:
  total_references: 29
  verified: 21
  not_found: 8
  unverifiable: 0
  confabulation_rate: 0.276
  quotes_checked: 6
  quotes_valid: 6
  relevance_assessed: 21
  on_topic: 6
  unresolved_references:
  - DOI:10.1016/j.devcel.2022.09.011
  - DOI:10.1111/cge.14621
  - DOI:10.1038/s41598-025-30412-8
  - DOI:10.7150/ijbs.127218
  - DOI:10.3760/cma.j.cn112152-20260410-00186
  - DOI:10.3390/cimb48101000
  - DOI:10.64898/2026.05.20.726728
  - DOI:10.1007/s00439-022-02513-1
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 4
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: DOID:0061142
    reported_labels:
    - Disease Ontology
    ontology_label: complex cortical dysplasia with other brain malformations 11
  unresolvable_prefixes:
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** KIF26A-related Complex Cortical Dysplasia
- **MONDO ID:** MONDO:0859332 (if available)
- **Causal gene(s):** KIF26A
- **OMIM:** OMIM:620156
- **Synonyms:** CDCBM11; complex cortical dysplasia with other brain malformations 11; KIF26A-related disorder; congenital hydrocephalus with megacolon
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **KIF26A-related Complex Cortical Dysplasia** covering all of the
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

I'm still collecting primary sources. PMC is blocking automated access, so I'm switching to Europe PMC.

I've started a background fetch of KIF26A abstracts from Europe PMC. While it runs, I'm searching for the database identifiers and other cohort reports.

I could not return full verbatim abstracts. The source is a non-preapproved host, so I can quote only up to 125 characters per quote. Abstracts below are summarized in my own words. Both fetches were also cut off, so the coverage is partial.

**Coverage**
- Query 1 (KIF26A, 360 hits, pageSize 40): I read about 8 of the 40 records verbatim. The rest of the page was either not read or came back only as a model-generated summary, which I have not treated as verified.
- Query 2 (hydrocephalus/megacolon, 32 hits, pageSize 10): I read all 10 records on page 1 verbatim.
- The next pages are reachable through the `nextPageUrl` in each response. I did not fetch them.

**KIF26A and hydrocephalus-megacolon articles (verbatim metadata)**

1. **PMID 36228617** | PMCID PMC10585591 | DOI 10.1016/j.devcel.2022.09.011
   - Title (paraphrased, too long to quote): loss of the non-motor kinesin KIF26A causes congenital brain malformations.
   - Authors: Qian X ... Walsh CA | Developmental Cell, 2022
   - Summary: biallelic loss-of-function KIF26A variants in a patient cohort. Mice and iPSC-derived organoids show defects in excitatory neuron migration, axon and dendrite growth, and apoptosis. Single-cell RNA-seq points to MAPK, MYC and E2F changes.

2. **PMID 39305096** | PMCID PMC11608842 | DOI 10.1111/cge.14621
   - Title: "Novel KIF26A variants associated with pediatric intestinal pseudo-obstruction (PIPO) and brain developmental defects."
   - Authors: Nosrati MSS ... Scala M | Clinical Genetics, 2025
   - Summary: three patients with congenital hydrocephalus, neurodevelopmental impairment and intestinal obstruction. The abstract calls this "intestinal obstruction megacolon syndrome." Four new biallelic KIF26A variants were found by trio exome sequencing. Pathology showed aganglionosis. Protein modeling suggests the missense variants destabilize the protein.

3. **PMID 41360914** | PMCID PMC12783630 | DOI 10.1038/s41598-025-30412-8
   - Title: "KIF26A regulates the development and function of the main olfactory epithelium in mice."
   - Authors: Zhou R ... Noda Y | Scientific Reports, 2025
   - Summary: Kif26a knockout mice have a thinner, disorganized olfactory epithelium with more apoptosis. Haploinsufficient mice have impaired olfactory responses. Not disease-focused.

4. **PMID 42003912** | PMCID PMC13085882 | DOI 10.7150/ijbs.127218
   - Title: "Kinesin Family Member 26A Disrupts DNA-Dependent Protein Kinase Complex Formation to Enhance Chemoradiotherapy Sensitivity in Colorectal Cancer."
   - Authors: Li M ... Lin D | International Journal of Biological Sciences, 2026
   - Summary: KIF26A is low in chemoradioresistant colorectal cancer. It binds Ku70 and blocks DNA-PK complex formation, which reduces non-homologous end joining. HDAC inhibitors raise KIF26A and resensitize resistant cells.

5. **PMID 43010743** | PMCID none listed | DOI 10.3760/cma.j.cn112152-20260410-00186
   - Title (paraphrased): a Chinese-language article titled as KIF26A inhibiting colorectal cancer cell proliferation, invasion and migration via JunB-mediated PI3K-AKT signaling.
   - Authors: Li MJ ... Tan W | Zhonghua Zhong Liu Za Zhi, 2026 (vol 48, issue 11)
   - Summary: knockdown and overexpression experiments in HCT116 and RKO cells. KIF26A links to RB/E2F1 and PI3K/AKT. JunB was identified as an interacting protein. Paywalled.

6. **PMID 42939538** | PMCID PMC13703276 | DOI 10.3390/cimb48101000
   - Title (paraphrased): key genetic markers for drug pseudoallergy via transcriptomics and GWAS-based causal inference.
   - Authors: Zhang L ... Wei F | Current Issues in Molecular Biology, 2026 (vol 48, issue 10)
   - Summary: KIF26A and EMP1 were flagged as possible causal risk markers. KIF26A is a candidate marker here, not the study focus.

7. **No PMID** | DOI 10.64898/2026.05.20.726728 | bioRxiv preprint, 2026
   - Title: "The unconventional kinesin Kif26a is required for the guidance of major axon tracts in the developing mouse brain" (exact, 122 characters)
   - Authors: Srinivasan S ... Ho HH
   - Summary: Kif26a mutant mice show forebrain axon guidance defects. Proliferation, survival and cortical layering are unaffected. The defects resemble those of the Fzd3-Celsr3-Dystroglycan pathway.

**Mentions KIF26A but off-topic:** PMID 40458763 (Han CH ... Wang DH, Frontiers in Veterinary Science, 2025, PMCID PMC12128419). It is a chicken eggshell study that names KIF26A as one of seven candidate genes.

**Not verified (model summary only):** these were reported in summaries and I did not see their verbatim records. Check them before relying on them.
- PMID 36564622, DOI 10.1007/s00439-022-02513-1: "KIF26A is mutated in the syndrome of congenital hydrocephalus with megacolon." Almannai M ... Alkuraya FS, Human Genetics, 2023 per the summary. This looks like the core syndrome paper and should be checked first.
- PMID 38866323 (J AAPOS, 2024): homozygous KIF26A variant with a congenital cranial dysinnervation disorder.
- PMID 40428390 (cattle copy number variation, mentions KIF26A).
- PMID 39440060 (ovarian cancer prognostic model, KIF26A among four genes).
- PMID 40153688 (osteosarcoma classifier, includes KIF26A).

**Off-topic records I read (titles only):** 37460657 (re-analysis of 152 consanguineous exomes), 41188416 (ESHG 2025 abstracts), 41188920 (Rac1 in gastric cancer review), 32948239 (RET C618R case with Hirschsprung disease and cleft palate, no hydrocephalus), 31353022 (PIGU GPI transamidase), 22875746 (radiation and congenital anomalies, Kerala), 25050184 (Van der Woude syndrome), 33034912 (veterinary proceedings), 33262486 (ESHG 2020 abstracts).

**Next steps:** the full abstracts are available from the DOIs above. The open-access items (PMC13703276, PMC13085882, PMC12783630, PMC11608842, PMC10585591) can be read on Europe PMC. Either I can fetch the next pages of the search, or you can run the same query with `format=json` directly.

The fetch confirmed the Qian 2022 and Nosrati 2024/25 papers. Next I'm checking the remaining citations: Almannai 2023, Zhou 2009, Uyanik 2006 and the 2024 cranial dysinnervation report.

I've confirmed Almannai 2023 (Human Genetics) and the 2024 J AAPOS cranial dysinnervation case. Now I'm pulling exact PMIDs and short abstract quotes for the core papers.

I have verified abstracts for all seven core papers. Last, I'm pulling the patient tables from the open-access full texts (Qian 2022, Nosrati 2024).

I've started a background fetch of the patient tables from the Qian 2022 and Nosrati 2024 full texts. I'll write the report once it returns.

## Qian 2022 (KIF26A, Dev Cell; PMID 36228617)

**Read:** https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10585591/fullTextXML, verbatim for the first ~79,800 of 255,016 characters (Results through the Methods start). The rest is a model summary, and the final ~75,000 characters were not read. Points marked "(summary)" come from that summary.

**Cohort:** 5 unrelated families (A–E), one proband each. Family A is consanguineous ("This consanguineous family") and from a Turkish cohort. E01's parents are "consanguineous parents from Turkey." C01's parents are "non-consanguineous." Consanguinity for B and D is not stated.

**Variants** (transcript NM_015656.1, hg19; all predicted to lower protein stability, per the paper's MUpro analysis):

| Proband | cDNA | Protein | Zygosity |
|---|---|---|---|
| A01 | c.3440dupC | p.Ala1148Cysfs*20 | Homozygous (frameshift) |
| B01 | c.2161C>T; c.4676C>T | p.Arg721Cys; p.Ala1559Val | Compound het |
| C01 | c.4676C>T; c.4870C>T | p.Arg1624Cys; p.Ala1559Val | Compound het |
| D01 | c.2845C>T; c.4676C>T | p.Pro949Ser; p.Ala1559Val | Compound het |
| E01 | c.4804C>T | p.Arg1602Trp | Homozygous |

Parents are heterozygous carriers without neurological findings.

**Internal inconsistency:** c.4676C>T is labelled p.Ala1559Val in B01 and D01 but p.Arg1624Cys in C01. C01's c.4870C>T is the one labelled p.Ala1559Val in C01. The paper says the Ala1559Val variant is "shared by 3 of our subjects," so the C01 labelling looks like an error. The same discrepancy appears in the Nosrati table.

**Clinical features per patient:**
- **A01:** Microcephaly (−3.45 SD), MRI "suggesting a component of cerebral atrophy," reduced white matter, thin corpus callosum (CC), dysmorphic features, "ileus with megacolon." Six siblings died in infancy, with sparse records; some had CNS and GI abnormalities. Sibling details include hydrocephalus and hypotonia (one at 4 months) and Dandy-Walker malformation (one at 2 months). Sibling genetic testing was not available.
- **B01:** Prenatal bilateral schizencephaly at 21 weeks, shortened CC (−3.1 SD), high-arched palate, long philtrum, "absent stomach bubble" on prenatal imaging. Pregnancy terminated. Fetopsy MRI showed abnormal grey-white differentiation.
- **C01:** Male, mild developmental delay and learning disability. Walked at 24 months. Brain MRI at 18 years showed "complete agenesis of the corpus callosum," enlarged anterior commissure, absent hippocampal commissure, mild colpocephaly.
- **D01:** Polymicrogyria and hydrocephalus. "Tonic-clonic seizures since 1 year of age, on medication," left strabismus, bilateral nystagmus. MRI not available.
- **E01:** Male, growth retardation, developmental delay, hypotonia, synophrys, brachydactyly (CdLS was considered). MRI: thin CC, mild ventriculomegaly, polymicrogyria. Evaluated at 3 years 6 months.
- **Cohort (Discussion):** Dilated ventricles and reduced white matter in all 4 patients with axonal data. Cortical malformations (microcephaly, polymicrogyria, schizencephaly) in 4 of 5. Defective CC in all 4 with adequate MRI.
- **Not reported:** heterotopia, head circumference for B–E, GI findings beyond A01 and B01's stomach bubble, death or age of surviving patients.

**Mouse model:** Not a knockout. In utero electroporation at E13.5 with three Kif26a shRNAs (shRNA1–3), knockdown validated in N2A cells.
- Radial migration: "strong radial migration defects," KD neurons stalled in SVZ/VZ at E17.5, with many multipolar cells. Migration defect persisted to P5, with neurons "scattered throughout layers II to VI."
- Dendrites: KD neurons "mostly retained an immature morphology with short basal dendrites."
- Callosal axons: at P5, "100% (10 out of 10 mice) of control IUE brains and 0% (0 out of 10 mice) of Kif26a KD brains showed mCherry-labeled axons crossing the CC." Gross CC morphology was normal because most cells were not electroporated.
- Apoptosis: TUNEL showed "no significant differences" at E15.5 or E17.5.
- Human KIF26A overexpression also caused arrested migration.

**Organoids and iPSC work:**
- KO iPSC neurons had shorter neurites from day 5 to at least day 21.
- KO neuroblast neurospheres migrated less; rescued by re-expressing KIF26A.
- Forebrain organoids: EdU-labelled neurons arrested in SVZ. Phospho-FAK higher in KO. FAK inhibitor GSK2256098 restored CP localization but not apoptosis.
- KO organoids had an expanded SVZ, thinner CP, and increased apoptosis limited to the SVZ at days 60 and 80.
- scRNA-seq: down NRP1, PARP2, BMF, TAF12; up MAPK14, JAK2, ARRB1, RIPK2, TRAF7. G2M checkpoint, MYC targets and E2F targets down.
- Neurogenesis was normal in KO organoids.

**Protein domains:** The kinesin-like motor domain "can bind to microtubules but cannot hydrolyze ATP" (intro, citing Zhou 2009). AlphaFold2 predicts three globular regions. Most variants lie in the disordered chain between the motor domain and a C-terminal helical module implicated in FAK binding. Coiled-coil regions are not described in the read text. Domain mapping to AF-Q9ULI4-F1 (D1–3) is in the summarized Methods.

**Expression:** BrainSpan shows enrichment in the first and second trimesters, undetectable after birth. In mid-gestation snRNA-seq, KIF26A is mainly in excitatory neurons, higher in migrating (ExN) than maturing (ExM) neurons. ISH confirmed expression in cortical plate, subplate and intermediate zone. Mouse E16.5 cortex shows a similar pattern.

## Nosrati 2024 (Clin Genet 2025;107(1):83-90; PMID 39305096)

**Read:** https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11608842/fullTextXML, verbatim for nearly all of the 88,843 characters. Only the last ~9,000 were summarized. Ref list entries 14–20 come from that summary.

**Subjects:**

| | #1 | #2 | #3 |
|---|---|---|---|
| Variants (NM_015656) | c.4378C>T p.(Arg1460Trp) (maternal, exon 12); c.5238C>G p.(Phe1746Leu) (paternal, exon 13) | c.4085dup p.(Ala1363Glyfs*47) | c.3996C>A p.(Cys1332*) |
| Zygosity | Compound het | Homozygous | Homozygous |
| Class (paper) | VUS | Pathogenic | Pathogenic |
| Consanguinity | Not stated | Not stated | Yes ("consanguineous parents") |
| Ancestry | Italian | Syrian | Palestinian and Jordanian |
| Sex/age | M, 8 y | F, 6 mo | F, age not stated |

- **#1:** Hypotonia, failed to pass meconium, surgery for Hirschsprung's disease, later macrogol. Developmental delay. MRI at 2 months: polymicrogyria, occipital transmantle heterotopia, narrowed aqueduct, dilated lateral ventricles, septum pellucidum fenestration, small anterior commissure, hypothalamic adhesion, incomplete hippocampal rotation. Ventricular dilatation unchanged at 4 and 6.5 years. Histology: "a segment with aganglionosis in the myenteric plexus" and in the submucosal plexus, with increased AChE. Alive at last report. No seizures reported.
- **#2:** Birth head circumference 38 cm (>99th centile). Obstructive symptoms, dilated bowel without mechanical obstruction, diagnostic laparoscopy, parenteral nutrition dependence, ileostomy with prolapse. Hypotonia, psychomotor delay, arachnodactyly, PFO, mild aortic stenosis. Prenatal and postnatal hydrocephalus with obliterated aqueduct, CC hypoplasia, septum pellucidum agenesis. Histology: hypoganglionosis, not aganglionosis (this conflicts with the abstract's wording). Ongoing follow-up; enteral feeding established after ileostomy.
- **#3:** Spastic quadriplegic CP (GMFCS V), communication level III, "epileptic episodes," hearing problems, cognitive impairment. No MRI or GI pathology available. No death reported. Cardiac defects absent in the table.

**Literature table:** The paper's Table 1 is partly garbled. Columns are not clearly labelled, and the header PMIDs (36064622 and 36228617) do not match the reference list for Almannai (36564622). Reading the row values by position (low confidence, because the alignment is inconsistent), hydrocephalus appears in all 10 prior cases and Hirschsprung/PIPO in only 1 of 10. But the same table shows Qian's A01 (with megacolon) as negative for Hirschsprung/PIPO, so treat the counts as unreliable. The text itself says "only 10 patients from 7 unrelated families have been reported" and that "many died during infancy," but gives no count of deaths. I did not find a reliable X/13 count for megacolon or deaths.

**Reference list:**
- Ref 5: Almannai M, AlAbdi L, Maddirevula S, et al. KIF26A mutations in congenital hydrocephalus with megacolon. Hum Genet. 2023;142(3):399-405. PMID 36564622 (doi 10.1007/s00439-022-02513-1). This is the other prior patient report.
- Ref 6: Qian X, et al. Dev Cell 2022;57(20):2381-2396.e13. PMID 36228617.
- Refs 1–13 are non-patient references (ESPGHAN guidelines, RET, GDNF, SOX10 and others). Refs 14–20 are not patient reports (Wang 2018 on KIF26A/FAK in nociception; Ma 2021; Kif20b; Kif21b). Ref 18 is cited for lack of intestinal data in KIF26A reports, but it concerns KIF20B.

**Fetch status:** No fetch failed. Nothing was retried.

# KIF26A-related complex cortical dysplasia (CDCBM11): research report

**Scope:** This report covers the autosomal recessive disorder caused by biallelic variants in **KIF26A** (kinesin family member 26A, chromosome 14q32.33). Its identifiers are OMIM:620156 and MONDO:0859332. It brings together two literatures that describe the same gene–disease entity. The first is the "complex cortical dysplasia with other brain malformations 11" (CDCBM11) series ([Qian et al. 2022, PMID 36228617](https://pubmed.ncbi.nlm.nih.gov/36228617/)). The second is the "congenital hydrocephalus with megacolon" series ([Almannai et al. 2023, PMID 36564622](https://pubmed.ncbi.nlm.nih.gov/36564622/)). "CDCBM13" (OMIM 614563) is a different gene and is not covered here.

**Before you use this report:**
- **Ontology IDs.** HPO, GO, CL, UBERON and NCIT IDs could not be retrieved this session (PubMed's E-utilities could not be queried and PMC blocked automated access). Ontology suggestions are therefore given as **term labels only**. Map them to IDs before loading.
- **Identifiers I did retrieve:** HGNC:20226, NCBI Gene 26153, UniProt Q9ULI4, DOID:0061142, and the PMIDs and DOIs below.
- **Identifiers I did not retrieve:** Orphanet, ICD-10/11 and MeSH codes, and the MONDO record itself. The MONDO ID is as you supplied it.
- **Evidence base.** About 14 patients have been published, so frequencies are small-number estimates.

---

## 1. Disease information

**Overview.** CDCBM11 is a congenital neurodevelopmental disorder caused by biallelic KIF26A variants that cause loss of function.
- **Brain features:** a spectrum of brain malformations. These include ventriculomegaly or congenital hydrocephalus, corpus callosum agenesis or hypoplasia, reduced white matter, polymicrogyria, schizencephaly, heterotopia and microcephaly.
- **Gut features:** in a subset, severe enteric nervous system dysfunction that resembles Hirschsprung disease (megacolon or intestinal pseudo-obstruction).

Key source statements:
- Qian 2022: "We report a patient cohort with biallelic loss-of-function variants in KIF26A, exhibiting a spectrum of congenital brain malformations" ([PMID 36228617](https://pubmed.ncbi.nlm.nih.gov/36228617/)).
- Almannai 2023: "Our report, therefore, reveals a recognizable autosomal-recessive human KIF26A deficiency phenotype…" with "severe megacolon that resembles Hirschsprung's disease but lacks aganglionosis" ([PMID 36564622](https://pubmed.ncbi.nlm.nih.gov/36564622/)).
- Disease Ontology (DOID:0061142) defines it as a complex cortical dysplasia with enlarged ventricles and reduced white matter, caused by "homozygous or compound heterozygous mutation in the KIF26A gene on chromosome 14q32" ([DO](https://disease-ontology.org/term/DOID:0061142)).

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| OMIM | 620156 | Supplied; confirmed via [MGI](https://www.informatics.jax.org/disease/OMIM:620156) |
| MONDO | 0859332 | Supplied; record not retrieved |
| Disease Ontology | DOID:0061142 | Retrieved |
| HGNC (gene) | HGNC:20226 | [GenCC](https://search.thegencc.org/genes/HGNC:20226) |
| NCBI Gene | 26153 | [GTR](https://ncbi.nlm.nih.gov/gtr/genes/26153) |
| Orphanet / ICD-10 / ICD-11 / MeSH | Not retrieved | No disease-specific code found. Nearest MeSH parents would be "Malformations of Cortical Development" or "Hydrocephalus", but these were not verified. |

**Synonyms:** CDCBM11; cortical dysplasia, complex, with other brain malformations 11; KIF26A-related disorder; KIF26A deficiency; congenital hydrocephalus with megacolon; and, used by Nosrati et al., KIF26A-related "intestinal obstruction megacolon syndrome" or PIPO with brain developmental defects ([PMID 39305096](https://pubmed.ncbi.nlm.nih.gov/39305096/)).

**Curation status:**
- ClinGen classifies the gene–disease validity as Strong (March 2024), per a secondary summary.
- GenCC submissions are mostly Strong, autosomal recessive ([GenCC](https://search.thegencc.org/genes/HGNC:20226)).
- Genomics England PanelApp rates it Green for malformations of cortical development ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/96/gene/KIF26A/)).
- PanelApp also lists KIF26A on its hydrocephalus panel and notes ventriculomegaly or hydrocephalus in 12/12 patients with imaging ([PanelApp 179](https://panelapp.genomicsengland.co.uk/panels/179/gene/KIF26A)).

**Data source type:** All the information comes from case series and individual patient reports (human clinical data), plus mouse and iPSC/organoid models. There are no registry or EHR-scale data.

## 2. Etiology

- **Cause:** Germline biallelic (homozygous or compound heterozygous) KIF26A variants that cause loss of function. Both truncating variants and missense variants predicted to destabilise the protein are reported ([PMID 36228617](https://pubmed.ncbi.nlm.nih.gov/36228617/); [PMID 39305096](https://pubmed.ncbi.nlm.nih.gov/39305096/)).
- **Genetic risk factors:**
  - Parental consanguinity: reported in Qian family A (Turkish), Qian family E (Turkish) and Nosrati subject #3 (Palestinian/Jordanian).
  - Carrier status of both parents.
  - The recurrent missense p.Ala1559Val is shared by 3 of the 5 Qian probands (see §4).
- **Modifiers:** No human modifier genes have been identified. In mice, genetic background strongly modifies the enteric phenotype ([PMID 33542431](https://pubmed.ncbi.nlm.nih.gov/33542431/), see §15). This suggests modifier loci exist, but none are mapped.
- **Environmental risk, protective factors and gene–environment interaction:** None reported. Nothing was found in the literature searched. CTD was not queried.

## 3. Phenotypes

**Denominators.** These are approximate. About 14 published patients:
- Qian 2022: 5 probands from 5 families.
- Almannai 2023: 2 families. The abstract gives no patient count. Nosrati states "10 patients from 7 unrelated families" had been reported before them, which implies about 5 Almannai patients (my inference).
- Nosrati 2024/25: 3 patients.
- Gregg 2024: 1 patient ([PMID 38866323](https://pubmed.ncbi.nlm.nih.gov/38866323/)).

| Phenotype (suggested HPO label) | Type | Onset | Frequency / evidence |
|---|---|---|---|
| Ventriculomegaly / Hydrocephalus | Imaging sign | Prenatal–congenital | 12/12 with imaging (PanelApp curation). Qian: dilated ventricles in all 4 with data. Nosrati #1 aqueduct narrowing; #2 prenatal hydrocephalus with obliterated aqueduct |
| Agenesis / hypoplasia of the corpus callosum; Thin corpus callosum | Imaging | Prenatal | Qian: defective CC in all 4 with adequate MRI (C01 complete agenesis; A01 and E01 thin; B01 short). Nosrati #2 CC hypoplasia |
| Reduced cerebral white matter volume | Imaging | Congenital | Qian: all 4 with data |
| Polymicrogyria | Imaging | Prenatal | Qian D01, E01; Nosrati #1 |
| Schizencephaly (bilateral) | Imaging | Prenatal (21 wk) | Qian B01 |
| Periventricular / transmantle heterotopia | Imaging | Congenital | Nosrati #1 |
| Microcephaly | Sign | Congenital | Qian A01 (−3.45 SD) |
| Macrocephaly | Sign | Birth | Nosrati #2 (HC 38 cm, >99th centile; secondary to hydrocephalus) |
| Aqueductal stenosis | Imaging | Congenital | Nosrati #1, #2 |
| Abnormality of the septum pellucidum; hippocampal malrotation; small anterior commissure | Imaging | Congenital | Nosrati #1, #2 |
| Global developmental delay; Intellectual disability | Behavioural / neurodevelopmental | Infancy | Most patients. Ranges from mild learning disability (Qian C01, walked at 24 months) to severe (Nosrati #3, GMFCS V) |
| Generalized hypotonia | Sign | Neonatal | Qian E01; Nosrati #1, #2 |
| Spastic quadriplegia | Sign | Childhood | Nosrati #3 |
| Seizures (generalized tonic-clonic) | Sign | ~1 year | Qian D01; Nosrati #3 ("epileptic episodes"). About 2 of 9 with data |
| Megacolon; Intestinal pseudo-obstruction; Delayed meconium passage | GI sign | Neonatal | Almannai: both families had severe megacolon. Qian A01 ("ileus with megacolon"); Nosrati #1, #2. Nosrati reports 1 Hirschsprung disease surgery and 1 ileostomy with parenteral nutrition dependence |
| Aganglionosis / hypoganglionosis of the colon | Histology | Neonatal | Variable. Almannai: "lacks aganglionosis". Nosrati #1: segmental aganglionosis with increased AChE; #2: hypoganglionosis |
| Strabismus; Nystagmus; Restricted vertical gaze (congenital cranial dysinnervation disorder) | Sign | Congenital | Qian D01 (strabismus, nystagmus). Gregg 2024: restricted up- and downgaze, "most similar to CFEOM" |
| Facial dysmorphism (high palate, long philtrum, synophrys); brachydactyly; arachnodactyly | Physical | Congenital | Isolated reports (Qian A01, B01, E01; Nosrati #2) |
| Growth retardation | Sign | Childhood | Qian E01 |
| Hearing impairment | Sign | Childhood | Nosrati #3 |
| Infantile death | Outcome | Infancy | Qian family A: 6 siblings died in infancy, untested. Nosrati: "many died during infancy" |

**Severity, progression and quality of life.**
- Severity varies widely: from prenatal-lethal (B01, pregnancy terminated) to mild learning disability in a male with corpus callosum agenesis imaged at age 18 (C01).
- The brain malformations are static developmental lesions. Nosrati #1 had stable ventricular dilatation at 4 and 6.5 years.
- The GI disease can be life-threatening: parenteral nutrition dependence, ileostomy and surgery.
- No formal quality-of-life (EQ-5D, PROMIS) data exist.

## 4. Genetic / molecular information

**Gene:** KIF26A, HGNC:20226, NCBI Gene 26153, UniProt Q9ULI4, 14q32.33. Reference transcript NM_015656. KIF26A is an atypical kinesin-11 family member: "KIF26A is a rather atypical member as it lacks ATPase activity" ([Zhou 2009, PMID 19914172](https://pubmed.ncbi.nlm.nih.gov/19914172/)). Its motor-like domain binds microtubules but does not hydrolyse ATP. A C-terminal helical module is implicated in FAK binding, and AlphaFold models predict three globular regions (Qian 2022).

**Reported variants** (NM_015656; classifications as given by the authors, not checked in ClinVar):

| Report | Variant(s) | Zygosity | Type |
|---|---|---|---|
| Qian A01 | c.3440dupC p.(Ala1148Cysfs*20) | Homozygous | Frameshift |
| Qian B01 | c.2161C>T p.(Arg721Cys) + c.4676C>T p.(Ala1559Val) | Compound heterozygous | Missense |
| Qian C01 | p.(Ala1559Val) + p.(Arg1624Cys) | Compound heterozygous | Missense. The paper's cDNA–protein pairing for C01 is internally inconsistent; c.4870C>T is the plausible match for p.Arg1624Cys |
| Qian D01 | c.2845C>T p.(Pro949Ser) + c.4676C>T p.(Ala1559Val) | Compound heterozygous | Missense |
| Qian E01 | c.4804C>T p.(Arg1602Trp) | Homozygous | Missense |
| Almannai (2 families) | Two different truncating variants (not named in the abstract) | Homozygous | Truncating |
| Nosrati #1 | c.4378C>T p.(Arg1460Trp) + c.5238C>G p.(Phe1746Leu) | Compound heterozygous | Missense (VUS per the authors). Modelling showed "increased energy scores", i.e. destabilisation |
| Nosrati #2 | c.4085dup p.(Ala1363Glyfs*47) | Homozygous | Frameshift (Pathogenic) |
| Nosrati #3 | c.3996C>A p.(Cys1332*) | Homozygous | Nonsense (Pathogenic) |
| Gregg 2024 | Homozygous loss-of-function variant (details not in abstract) | Homozygous | LoF |

- **Allele frequencies:** gnomAD was not queried this session. The p.Ala1559Val recurrence across 3 unrelated families suggests a relatively frequent hypomorphic allele, but this is unverified.
- **Origin and mechanism:** All variants are germline. Mechanism is loss of function (truncating variants; missense variants predicted to destabilise the protein, by MUpro in Qian and AlphaFold3/YASARA in Nosrati). Parents are unaffected heterozygous carriers, and there is no evidence of a dominant-negative or gain-of-function effect.
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported. No CNV or DECIPHER cases were retrieved.

## 5. Environmental information

There are no known environmental, lifestyle or infectious contributors. This is a monogenic developmental disorder.

## 6. Mechanism / pathophysiology

**Causal chain.** Steps are tagged by evidence type: [H] human, [M] mouse, [O] organoid/iPSC, [Inf] inferred.

1. Biallelic KIF26A truncating or destabilising missense variants **lead to** loss of KIF26A protein function [H, computational].
2. Loss of KIF26A **removes** a non-motor, microtubule-bound scaffold that normally sequesters and antagonises signalling kinases and adaptors [M, in vitro: Zhou 2009; Wang 2018]. The pathway then branches.
   - **Branch A: cerebral cortex**
     - 3a. In excitatory neurons of the early and mid-gestation cortex (where KIF26A is preferentially expressed), loss of KIF26A **results in** increased FAK activity. Phospho-FAK was raised in KO organoids [O]. KIF26A "is directly associated with a FERM domain of FAK and antagonizes FAK function" ([PMID 30208315](https://pubmed.ncbi.nlm.nih.gov/30208315/)) [M].
     - 4a. Dysregulated FAK and integrin signalling **leads to** defective radial migration. Neurons stall in the SVZ/IZ with multipolar morphology after Kif26a shRNA in utero electroporation, and KO organoids show reduced cortical plate localisation [M, O]. FAK inhibition (GSK2256098) rescued localisation but not apoptosis [O]. So migration is FAK-dependent, while apoptosis is a separate arm.
     - 5a. Loss of KIF26A also **results in** impaired dendrite and axon growth. Shorter neurites appeared in KO iPSC neurons. In mouse, 0/10 Kif26a knockdown brains versus 10/10 controls had electroporated axons crossing the corpus callosum [M, O]. A 2026 bioRxiv preprint reports guidance defects in major forebrain axon tracts in Kif26a mutant mice (Srinivasan et al., DOI 10.64898/2026.05.20.726728; not peer reviewed).
     - 6a. Loss of KIF26A **causes** increased apoptosis in the organoid SVZ (days 60–80) [O]. This was not seen in the mouse knockdown at E15.5–E17.5. Transcriptomic changes in "MAPK, MYC, and E2F pathways" accompany it.
     - 7a. Steps 4a–6a **result in**:
       - polymicrogyria, schizencephaly and heterotopia, from abnormal neuronal positioning;
       - corpus callosum agenesis or hypoplasia and reduced white matter, from axonal failure;
       - microcephaly and ventriculomegaly, from neuronal loss and reduced white matter [H; links inferred from models].
     - 8a. Malformation and aqueductal stenosis **lead to** hydrocephalus. The aqueduct link is observed in humans, but the mechanism is [Inf]. The malformations in turn cause developmental delay, intellectual disability, epilepsy and motor impairment [H].
   - **Branch B: enteric nervous system**
     - 3b. Loss of KIF26A **results in** disinhibition of GDNF–RET signalling: "KIF26A suppressed GDNF-Ret signaling by direct binding and inhibition of Grb2" ([PMID 19914172](https://pubmed.ncbi.nlm.nih.gov/19914172/)) [M]. Downstream, this involves the Ras–MAPK and PI3K–AKT pathways.
     - 4b. Hypersensitive GDNF–RET signalling **leads to** enteric neuron hyperplasia and failure of normal enteric network formation [M]. In humans, histology varies from normal ganglion cells (Almannai) to hypo- or aganglionosis (Nosrati), so the human cellular lesion is not settled.
     - 5b. Enteric nervous system dysfunction **results in** functional obstruction: megacolon, delayed meconium and intestinal pseudo-obstruction [H].
   - **Branch C: cranial and sensory nerves (minor)**
     - Gregg 2024 describes a congenital cranial dysinnervation disorder that is "most similar to CFEOM" [H]. The proposed mechanism is ocular motor axon growth or guidance failure [Inf].
     - In mouse sensory neurons, KIF26A loss **leads to** FAK-mediated inhibitory phosphorylation of PMCA, prolonged calcium transients and prolonged nociception ([PMID 30208315](https://pubmed.ncbi.nlm.nih.gov/30208315/)) [M]. Human pain phenotypes have not been studied.

**Checklist of mechanism categories:**
- **Pathways:**
  - integrin–SFK–FAK signalling;
  - GDNF–RET–GRB2 signalling, with Ras–MAPK and PI3K–AKT downstream;
  - MAPK, MYC and E2F transcriptional programmes;
  - KIF26A also binds Ku70 and inhibits DNA-PK in colorectal cancer cells (PMID 42003912; this context is unrelated to the disease).
- **Cellular processes:** neuronal radial migration, neurite and axon extension, axon guidance, and apoptosis. In organoids, neurogenesis was normal.
- **Protein dysfunction:** loss of a scaffolding and sequestration function. There is no ATPase function to lose.
- **Metabolic, immune and epigenetic involvement:** none reported.
- **Molecular profiling:** organoid scRNA-seq showed:
  - down-regulated: NRP1, PARP2, BMF, TAF12;
  - up-regulated: MAPK14, JAK2, ARRB1, RIPK2, TRAF7;
  - hallmark sets G2M checkpoint, MYC targets and E2F targets reduced.

  No proteomics, metabolomics or spatial data were found.

**Suggested GO process labels:** neuron migration; cerebral cortex radial glia-guided migration; axonogenesis; axon guidance; dendrite development; corpus callosum development; negative regulation of focal adhesion kinase signalling (i.e. negative regulation of protein tyrosine kinase activity); negative regulation of the glial cell-derived neurotrophic factor receptor signalling pathway; enteric nervous system development; neuron apoptotic process; microtubule binding (molecular function).

**Suggested CL labels:** excitatory (glutamatergic) neuron; migrating cortical neuron (neuroblast); callosal projection neuron; enteric neuron; enteric glial cell; sensory neuron; oculomotor or trochlear motor neuron (inferred).

## 7. Anatomical structures affected

- **Primary organs:**
  - Brain: cerebral cortex, corpus callosum, cerebral white matter, lateral ventricles, cerebral aqueduct, septum pellucidum, hippocampus, anterior commissure.
  - Colon and intestine: myenteric and submucosal plexus.
- **Secondary:** cranial nerves and extraocular muscle innervation; possibly the heart (PFO and aortic stenosis in a single patient, so association uncertain).
- **Body systems:** nervous system and digestive system.
- **Cells:** excitatory cortical neurons; enteric neurons.
- **Subcellular (suggested GO CC labels):** microtubule; cytoplasmic microtubule; cytoplasm; axon; growth cone (inferred).
- **Lateralisation:** usually bilateral (bilateral schizencephaly; bilateral ventriculomegaly). One focal right temporal polymicrogyria-like dysplasia is noted in Qian.
- **Suggested UBERON labels:** cerebral cortex; corpus callosum; lateral ventricle; cerebral aqueduct; white matter of the telencephalon; myenteric nerve plexus; submucosal nerve plexus; colon.

## 8. Temporal development

- **Onset:** prenatal or congenital. Schizencephaly was detected at 21 weeks of gestation (Qian B01), hydrocephalus prenatally (Nosrati #2) and failure to pass meconium neonatally (Nosrati #1).
- **Critical period:** KIF26A expression in human cortex is enriched in the first and second trimesters and is undetectable after birth (BrainSpan, per Qian). The window for cortical damage is therefore mid-gestation.
- **Course:** the brain malformations are non-progressive, but hydrocephalus and GI complications can cause acute deterioration. It is a lifelong condition with no remission.
- **Staging and natural history:** no formal staging or natural-history studies exist.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive. Almannai states it is an "autosomal-recessive human KIF26A deficiency phenotype".
- **Penetrance:** apparently complete for biallelic LoF. Heterozygous parents are unaffected (Qian).
- **Expressivity:** highly variable, from prenatal lethality to mild learning disability. GI involvement is present in only a subset.
- **Consanguinity:** frequent in reported families (Turkish, Saudi/Arabian Peninsula context in the Alkuraya cohort, Palestinian/Jordanian).
- **Other inheritance features:** no anticipation; no germline mosaicism reported.
- **Founder effects:** none established. p.Ala1559Val recurs in 3 families of unspecified ancestry.
- **Prevalence and incidence:** unknown. The disease is ultra-rare (about 14 published patients by 2024).
- **Carrier frequency:** not determined (gnomAD not queried).
- **Sex ratio:** both sexes affected.
- **Ancestry and geography:** reported ancestries include Turkish, Italian, Syrian and Palestinian/Jordanian, plus the Arab families in the Alkuraya cohort.

## 10. Diagnostics

- **Imaging:**
  - prenatal ultrasound or fetal MRI (ventriculomegaly, schizencephaly, absent stomach bubble in B01);
  - brain MRI showing ventriculomegaly or hydrocephalus, corpus callosum anomalies, polymicrogyria, heterotopia, aqueductal stenosis;
  - abdominal imaging and contrast enema for megacolon.
- **Pathology:** rectal or colonic biopsy to assess ganglion cells. Results range from normal ganglion cells to hypo- or aganglionosis with increased acetylcholinesterase-positive fibres (Nosrati). Normal ganglia with megacolon should raise suspicion of KIF26A over classic RET-related Hirschsprung disease.
- **EEG:** EEG for seizures. There is no specific EEG pattern.
- **Genetic testing:** exome or genome sequencing (trio preferred), or panels for malformations of cortical development, polymicrogyria/schizencephaly or hydrocephalus. KIF26A is on the PanelApp MCD, hydrocephalus and Australian polymicrogyria panels. Single-gene testing is reasonable in a recognised phenotype.
  - Chromosomal microarray, karyotype, FISH, mtDNA and repeat-expansion testing are not informative for KIF26A, but are used to exclude other causes.
  - Proving missense variants pathogenic is challenging; both missense variants in Nosrati #1 were classed VUS.
- **Biomarkers and omics diagnostics:** none.
- **Diagnostic criteria:** no standardised criteria. Diagnosis rests on biallelic KIF26A variants plus a compatible phenotype.
- **Differential diagnosis:**
  - other CDCBM genes (tubulinopathies such as TUBB2B, TUBB3, TUBA1A; KIF5C, KIF2A, DYNC1H1);
  - L1CAM X-linked hydrocephalus, which also associates with Hirschsprung disease;
  - RET, EDNRB and SOX10 Hirschsprung disease;
  - Mowat–Wilson syndrome (ZEB2);
  - KIF21A or TUBB3 CFEOM for the ocular phenotype;
  - Cornelia de Lange syndrome (considered in Qian E01).

  These distinctions are clinical inference, not taken from a cited differential.
- **Screening:** no newborn or population screening. Carrier and cascade testing is possible in families with known variants.

## 11. Outcome / prognosis

- **Mortality:** high early-life mortality in some families. Qian family A lost 6 siblings in infancy (genotype unconfirmed). Nosrati notes "many died during infancy". In mice, C57BL/6 Kif26a KO pups "developed megacolon and died within 30 days" ([PMID 33542431](https://pubmed.ncbi.nlm.nih.gov/33542431/)). Survival statistics are unavailable.
- **Morbidity:**
  - intellectual and motor disability (up to GMFCS V);
  - epilepsy;
  - parenteral nutrition dependence or ostomy;
  - shunt-related complications (inferred).
- **Long-term survival:** some survive to adolescence or adulthood (C01, MRI at 18 years).
- **Prognostic factors (inferred, not formally studied):** severity of hydrocephalus or cortical malformation, and presence of severe GI dysmotility. No prognostic biomarkers.

## 12. Treatment

No disease-modifying therapy exists, and ClinicalTrials.gov was not searched specifically (no trials were found in the literature). Management is supportive and organ-directed. Suggested NCIT intervention labels are given in parentheses.
- **Neurosurgical:** CSF diversion for hydrocephalus (ventriculoperitoneal shunt; endoscopic third ventriculostomy is plausible given aqueductal stenosis, but inferred).
- **GI and surgical:**
  - surgery for Hirschsprung-like disease ("Hirschsprung disease surgery" in Nosrati #1);
  - diagnostic laparoscopy and ileostomy (Nosrati #2);
  - parenteral nutrition, transitioning to enteral feeding;
  - osmotic laxatives such as macrogol (polyethylene glycol);
  - management per ESPGHAN PIPO guidance, which Nosrati cite.
- **Neurological:** antiseizure medication (Qian D01 "on medication"; drug not specified).
- **Rehabilitation:** physical, occupational and speech therapy; ophthalmology or strabismus care.
- **Experimental (preclinical only):** the FAK inhibitor GSK2256098 rescued neuronal migration in organoids but not apoptosis (Qian). This is in vitro and not clinically applicable.
- **Gene, RNA and cell therapy:** none.
- **Pharmacogenomics:** none.

## 13. Prevention

- **Primary:** genetic counselling for carrier couples (25% recurrence risk per pregnancy). Options include carrier testing, prenatal diagnosis and preimplantation genetic testing when familial variants are known.
- **Secondary:** prenatal imaging can detect ventriculomegaly or schizencephaly. Early neonatal recognition of obstruction is important.
- **Tertiary:** shunt surveillance, nutritional support, seizure control, and prevention of enterocolitis and obstruction complications (inferred).
- **Not applicable:** vaccines, behavioural measures, and public-health or environmental interventions.

## 14. Other species / natural disease

- No naturally occurring KIF26A disease in animals was found; OMIA was not queried.
- KIF26A has appeared as a candidate gene in non-disease livestock studies: chicken eggshell traits (PMID 40458763) and cattle CNVs (PMID 40428390, unverified).
- The mouse ortholog Kif26a is conserved and functionally studied. NCBI Gene and Taxon IDs for the orthologs were not retrieved.
- There is no zoonotic potential.

## 15. Model organisms

| Model | Key findings | Recapitulation |
|---|---|---|
| Kif26a−/− mouse, C57BL/6 ([Zhou 2009, PMID 19914172](https://pubmed.ncbi.nlm.nih.gov/19914172/)) | "Mice with a homozygous deletion of Kif26a developed a megacolon with enteric nerve hyperplasia." Enteric neurons hypersensitive to GDNF–RET; death by about 1 month | Models the GI phenotype well. Brain malformation not described in the abstract |
| Kif26a−/− mouse, BALB/c versus C57BL/6 ([Ohara 2021, PMID 33542431](https://pubmed.ncbi.nlm.nih.gov/33542431/)) | "KO mice with the BALB/c genetic background survived more than 400 days without evidence of megacolon"; "Local enteric neuron hyperplasia in the colon and functional bowel abnormalities were observed" | Shows the background strongly modifies the phenotype; proposed model of chronic constipation |
| Kif26a−/− mouse, nociception ([Wang 2018, PMID 30208315](https://pubmed.ncbi.nlm.nih.gov/30208315/)) | "Kif26a-/- mice exhibit intense and prolonged nociceptive responses"; FAK–PMCA calcium dysregulation; enhanced peripheral axon outgrowth | Not yet tested in patients |
| Kif26a shRNA in utero electroporation, E13.5 mouse cortex (Qian 2022) | Radial migration arrest, immature dendrites, no callosal crossing (0/10 versus 10/10), no apoptosis change | Models the neuronal migration and corpus callosum defects |
| Human KIF26A KO iPSC neurons and forebrain organoids (Qian 2022) | Shorter neurites, reduced migration, expanded SVZ, thin cortical plate, SVZ apoptosis, raised pFAK, MAPK/MYC/E2F changes | Best human model of the cortical phenotype; organoids lack vasculature and long-range connectivity |
| Kif26a KO mouse olfactory epithelium (Zhou 2025, PMID 41360914) | Thin, disorganised olfactory epithelium with more apoptosis; olfactory deficits in haploinsufficient mice | Smell has not been assessed in patients |
| Kif26a mutant mouse, axon guidance (Srinivasan 2026, bioRxiv preprint) | Defects in forebrain axon tract guidance, with proliferation and lamination intact; resembles the Fzd3–Celsr3–dystroglycan pathway | Preprint, not peer reviewed |

**Model limitations:**
- Neither a full brain-malformation phenotype nor hydrocephalus has been reported in germline KO mouse abstracts.
- The enteric phenotype depends on strain.
- No zebrafish, Drosophila or C. elegans disease models were found.
- MGI lists OMIM:620156 ([MGI](https://www.informatics.jax.org/disease/OMIM:620156)), but specific allele IDs were not retrieved.

---

## Key evidence items

| PMID | Source | Type | Quote |
|---|---|---|---|
| 36228617 | Qian 2022, Dev Cell | Human, mouse, organoid | "loss of KIF26A causes excitatory neuron-specific defects in radial migration" |
| 36228617 | Qian 2022, Dev Cell | Organoid | "Single-cell RNA sequencing in KIF26A knockout organoids revealed transcriptional changes in MAPK, MYC, and E2F pathways." |
| 36564622 | Almannai 2023, Hum Genet | Human | "We describe two families each segregating a different homozygous truncating variant in KIF26A" |
| 39305096 | Nosrati 2025, Clin Genet | Human | "So far, only 10 patients have been reported." |
| 38866323 | Gregg 2024, J AAPOS | Human | "the first report of a congenital cranial dysinnervation disorder caused by a kinesin other than KIF21A" |
| 19914172 | Zhou 2009, Cell | Mouse, in vitro | "KIF26A suppressed GDNF-Ret signaling by direct binding and inhibition of Grb2" |
| 33542431 | Ohara 2021, Sci Rep | Mouse | "all C57BL/6 KO mice developed megacolon and died within 30 days" |
| 30208315 | Wang 2018, Cell Rep | Mouse | "KIF26A is directly associated with a FERM domain of FAK and antagonizes FAK function" |

**Caveats on these sources:**
- The Qian 2022 full text pairs p.Ala1559Val and p.Arg1624Cys with cDNAs inconsistently for patient C01, and the Nosrati literature table repeats the error.
- Nosrati's abstract says the intestinal pathology showed aganglionosis, but the full text describes hypoganglionosis for subject #2.
- Check these against the original publications and ClinVar before loading the variants.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 29 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 8 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 21 |
| On topic | 6 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.devcel.2022.09.011` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1111/cge.14621` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1038/s41598-025-30412-8` (1 mention) - Identifier did not resolve to a record
- `DOI:10.7150/ijbs.127218` (1 mention) - Identifier did not resolve to a record
- `DOI:10.3760/cma.j.cn112152-20260410-00186` (1 mention) - Identifier did not resolve to a record
- `DOI:10.3390/cimb48101000` (1 mention) - Identifier did not resolve to a record
- `DOI:10.64898/2026.05.20.726728` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1007/s00439-022-02513-1` (2 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 4 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0061142` (5 mentions) - the report calls it "Disease Ontology"; DOID calls it **complex cortical dysplasia with other brain malformations 11**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.