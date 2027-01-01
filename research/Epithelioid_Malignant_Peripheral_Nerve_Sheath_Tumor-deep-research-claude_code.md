---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-29T20:16:54.280717'
end_time: '2026-12-29T20:35:35.146355'
duration_seconds: 1120.87
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Epithelioid Malignant Peripheral Nerve Sheath Tumor
  mondo_id: MONDO:0004540
  category: Cancer
  causal_genes: SMARCB1
  omim_id: not recorded
  synonyms: Epithelioid MPNST; EMPNST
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
  web_search_requests: 26
  num_turns: 100
  total_cost_usd: 7.5346665
  session_id: d524849a-83d3-470c-a359-922d13f2359f
  stop_reason: end_turn
  tool_calls: 99
  retrieval_calls: 99
  assistant_text_blocks: 1
citation_count: 63
reference_validation:
  total_references: 56
  verified: 56
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 82
  quotes_valid: 26
  quotes_unsupported: 56
  unsupported_quote_references:
  - PMID:41820009
  - DOI:10.4132/jptm.2026.01.09
  - PMC:PMC13144765
  - PMID:35361920
  - PMC:PMC9259735
  - PMID:40794298
  - PMC:PMC12343709
  - PMC:PMC13510317
  - PMID:28824165
  - DOI:10.1038/s41467-017-00346-5
  - PMC:PMC5563506
  - DOI:10.3390/biomedicines10030650
  - PMC:PMC8945563
  - PMID:38000811
  - PMC:PMC10679999
  - PMID:29517885
  - DOI:10.1093/ajcp/aqaa223
  - PMC:PMC12990907
  - PMID:39409887
  - PMC:PMC11475700
  - PMC:PMC10248439
  - PMID:42732649
  - PMC:PMC13587806
  - PMID:37798904
  - DOI:10.1002/1878-0261.13534
  - PMC:PMC10994238
  quotes_not_checkable: 3
  relevance_assessed: 56
  on_topic: 31
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 62
  verified: 56
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 42
  labels_matching: 42
  not_configured: 5
  not_configured_terms:
  - DOID:8353
  - GARD:0024055
  - ORPHA:3148
  - Ku70:Ku80
  - OMIA:001963
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Epithelioid Malignant Peripheral Nerve Sheath Tumor
- **MONDO ID:** MONDO:0004540 (if available)
- **Causal gene(s):** SMARCB1
- **OMIM:** not recorded
- **Synonyms:** Epithelioid MPNST; EMPNST
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Epithelioid Malignant Peripheral Nerve Sheath Tumor** covering all of the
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

**Interpretation note.** This report covers the tumour entity indexed as `MONDO:0004540 (epithelioid malignant peripheral nerve sheath tumor)` — epithelioid MPNST (EMPNST) — a morphologically and molecularly distinct variant of malignant peripheral nerve sheath tumour whose defining molecular lesion is inactivation of **SMARCB1** (`HGNC:11103`, INI1/BAF47/SNF5, 22q11.23). An important framing point that recurs throughout: in EMPNST, SMARCB1 inactivation is **predominantly somatic** (biallelic loss within the tumour), and the gene acts as the disease's *driver* rather than as an inherited cause in most patients; germline SMARCB1 variants (SMARCB1-related schwannomatosis, rhabdoid tumour predisposition) account for a minority of cases but are the reason germline testing matters. Where EMPNST-specific data do not exist, I say so explicitly rather than substituting conventional-MPNST data silently.

---

# Epithelioid Malignant Peripheral Nerve Sheath Tumor (EMPNST) — Comprehensive Disease Report

---

## 1. Disease Information

### Overview

Epithelioid malignant peripheral nerve sheath tumour is a rare malignant nerve sheath neoplasm composed predominantly or exclusively of epithelioid (polygonal, plump, eosinophilic) cells arranged in multinodular sheets and cords, which — unlike conventional spindle-cell MPNST — retains strong diffuse S-100/SOX10 expression and is usually not associated with neurofibromatosis type 1. Its molecular signature is loss of SMARCB1/INI1.

The entity was formally characterised in the modern sense by Jo and Fletcher in a 63-case series, which established that EMPNST "differs from conventional forms by showing diffuse S-100 protein positivity, infrequent association with NF1" and that "INI1 expression was lost in 67% of tumors examined (35/52)" ([Jo & Fletcher, *Am J Surg Pathol* 2015; PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/)).

It has since been promoted to a standalone WHO entity. The largest cohort to date states that EMPNST "is recognized as a distinct entity in the 2026 World Health Organization classification, defined by characteristic morphology and frequent SMARCB1 (INI1) loss, which differentiates it from conventional MPNST" ([Richman et al., *Mod Pathol* 2026;39(5):100993; PMID 41881192; DOI 10.1016/j.modpat.2026.100993](https://pubmed.ncbi.nlm.nih.gov/41881192/)).

### Key identifiers

Retrieved directly from the MONDO record via the EBI Ontology Lookup Service ([OLS4 API, MONDO_0004540](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0004540)):

| Resource | Identifier |
|---|---|
| Mondo | `MONDO:0004540 (epithelioid malignant peripheral nerve sheath tumor)` |
| NCI Thesaurus | `NCIT:C6561 (Epithelioid Malignant Peripheral Nerve Sheath Tumor)` |
| Disease Ontology | DOID:8353 |
| GARD | GARD:0024055 |
| MedGen | 272104 |
| SNOMED CT | 404038007 |
| UMLS | C1321427 |
| ICD-O-3 morphology | 9542/3 — *see caveat below* |

Related NCIT terms retrieved in the same query: `NCIT:C172625 (Epithelioid Malignant Peripheral Nerve Sheath Tumor of the Skin)`, `NCIT:C162724 (Recurrent Epithelioid Malignant Peripheral Nerve Sheath Tumor)`, `NCIT:C162725 (Refractory Epithelioid Malignant Peripheral Nerve Sheath Tumor)`.

**Caveat on ICD-O and ICD-11.** The MONDO record carries **no OMIM, Orphanet, MeSH or ICD cross-reference** for EMPNST specifically. A web search indicated that ICD-O morphology code **9542/3** corresponds to epithelioid MPNST (per NAACCR/SEER ICD-O-3 tables), but I was unable to parse the primary PDF tables ([ICCR](https://www.iccr-cancer.org/datasets/docs/iccr-softtr-histott/), [IICC/IARC](https://iicc.iarc.fr/results/annex-tables/tablea-04-newcodes.pdf) — both returned unparseable binary) and therefore flag 9542/3 as **reported but not directly verified in this session**. For the *parent* entity, Orphanet gives: ORPHA:3148 "Malignant peripheral nerve sheath tumor", ICD-10 **C47.9** (narrower-than), ICD-11 **2A02.10** (exact), MeSH **D018319**, UMLS **C0751690**, MedDRA 10029236, GARD 10872, `MONDO:0017827 (malignant peripheral nerve sheath tumor)` ([Orphadata API, ORPHA:3148](https://api.orphadata.com/rd-cross-referencing/orphacodes/3148?lang=en)).

### Synonyms (exact, from MONDO)

Epithelioid MPNST; EMPNST; malignant epithelioid neoplasm of peripheral nerve sheath; malignant epithelioid peripheral nerve sheath neoplasm; malignant epithelioid peripheral nerve sheath tumor/tumour; malignant epithelioid tumor/tumour of (the) peripheral nerve sheath.

### Nature of the evidence base

Essentially **all** of the clinical and molecular knowledge for EMPNST derives from **aggregated, institutionally curated pathology case series and case reports**, not from EHR-derived or registry-derived patient-level cohorts. The two pivotal datasets are consultation-file series from Brigham and Women's Hospital/MGH ([PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/); [PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/)). EMPNST is **not separately coded in SEER** (ICD-O variant codes were only recently split out), so population-based incidence figures for this variant specifically are not available — see §9.

---

## 2. Etiology

### 2.1 Disease causal factors

**Primary cause — somatic biallelic SMARCB1 inactivation.** In the 78-case Richman et al. series, "SMARCB1 loss was observed in 81% of EMPNSTs," and targeted sequencing in a 34-tumour subset "identified SMARCB1 inactivation in 77% of cases, which was associated with SMARCB1 loss (P < .001)." The authors conclude: "SMARCB1 inactivation is the most frequent genomic event, followed by gains at 2q35 potentially targeting XRCC5" ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/)). The WHO-aligned cutaneous-tumour update similarly describes EMPNST as "a molecularly distinct subtype, characterized by *SMARCB1* inactivation in approximately 75% of cases," adding that "Mutations in *NF1*, *CDKN2A*/*CDKN2B*, or PRC2 are uncommon in this subtype" ([Choi, *J Pathol Transl Med* 2026; PMID 41820009; DOI 10.4132/jptm.2026.01.09](https://pmc.ncbi.nlm.nih.gov/articles/PMC13144765/)).

**Precursor lesion — epithelioid schwannoma.** A subset of EMPNSTs arise by malignant transformation of a pre-existing schwannoma. Jo & Fletcher found 9/63 EMPNSTs arose in schwannomas (6 conventional, 3 epithelioid type) ([PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/)). The reciprocal observation from a 65-case epithelioid schwannoma series: INI1 loss in 24/57 (42%), with three cases showing "transformation to epithelioid malignant peripheral nerve sheath tumor" ([Jo & Fletcher, *Am J Surg Pathol* 2017;41:1013; PMID 28368924; DOI 10.1097/PAS.0000000000000849](https://www.ovid.com/jnls/ajsp/abstract/10.1097/pas.0000000000000849~smarcb1ini1-loss-in-epithelioid-schwannoma-a)). This places benign epithelioid schwannoma and EMPNST on a SMARCB1-deficient morphologic continuum.

**Not an infectious or metabolic disease.** No infectious agent, dietary factor, or metabolic defect has been implicated.

### 2.2 Risk factors

**Genetic risk factors**

- *Germline SMARCB1 pathogenic variants* — the principal established hereditary risk factor. EMPNST has been documented arising in a schwannoma in a patient with "neuroblastoma-like" schwannomatosis carrying "a novel germline mutation in the SMARCB1/INI1 gene in the patient and in 3 of her children, 2 of whom were diagnosed with atypical teratoid/rhabdoid tumors of the brain"; "both the epithelioid malignant peripheral nerve sheath tumor and the schwannomas showed a complete loss of the Smarcb1 protein" ([Carter et al., *Am J Surg Pathol* 2012;36:154; PMID 22082606](https://pubmed.ncbi.nlm.nih.gov/22082606/)). A paediatric spinal EMPNST occurred in a 3-year-old with a germline ~3.018 Mb 22q11.21–q11.23 copy-number loss inherited from the father plus a somatic second hit `c.606del (p.Asp202Glufs*7)` ([Qi et al., *Front Neurol* 2023;14:1178651; PMID 37305741; PMCID PMC10248439](https://pmc.ncbi.nlm.nih.gov/articles/PMC10248439/)).
- *SMARCB1-related schwannomatosis* (`MONDO:0024517 (SMARCB1-related schwannomatosis)`) confers an MPNST risk: "Four individuals with SMARCB1-SWN have been reported in the literature to develop an MPNST, even in the absence of radiation" (surveillance literature summary). A Mayo/UHN case series of MPNST in schwannomatosis found half were NF2-related and the remainder SMARCB1-related, with "No tumors were associated with LZTR1 mutations"; one case was "an incidental finding of epithelioid MPNST in a minimally symptomatic small palmar lesion" ([Porche et al., *J Neurosurg* 2026; PMID 41237389; DOI 10.3171/2025.6.JNS25872](https://pubmed.ncbi.nlm.nih.gov/41237389/)).
- *NF1* — explicitly **not** a meaningful risk factor for this variant: only 1 of 63 patients had NF1 ([PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/)). This is the sharpest etiologic separation from conventional MPNST.
- *No GWAS susceptibility loci* have been reported for EMPNST; I found none in searching. Modifier genes: none identified.

**Environmental risk factors**

- *Therapeutic irradiation* is an established risk factor for MPNST as a class — roughly 10% of MPNSTs have a radiation history, with median latency ~15 years, and in NF1 the risk ratio for prior radiation has been reported at 19.64 (95% CI 10.79–35.73) (search-level synthesis of the radiotherapy/MPNST literature; see [Seres et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11475700/)). **However**, radiation-induced MPNSTs characteristically *lose* H3K27me3 (91% in one series) whereas epithelioid MPNSTs retain it ([Prieto-Granada et al., *Am J Surg Pathol* 2016;40:479; PMID 26645727](https://pubmed.ncbi.nlm.nih.gov/26645727/)), so **radiation-induced EMPNST specifically is not an established association**. In schwannomatosis, radiotherapy is nonetheless avoided: "Radiotherapy is likely to increase the risk of malignant transformation in people with schwannomatosis" ([Evans et al., ERN GENTURIS guideline, *Eur J Hum Genet* 2022;30:812; PMID 35361920](https://pmc.ncbi.nlm.nih.gov/articles/PMC9259735/)).
- *Age and sex* — near-equal sex distribution (41 F : 37 M in the largest series), median age 45 years (range 6–84) ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/)); 33 M : 30 F, median 44 (range 6–80) in Jo & Fletcher ([PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/)). Neither sex nor any specific age confers meaningful excess risk.
- *Occupational/toxic/lifestyle exposures* — **no data.** I found no study of smoking, diet, alcohol, chemical, or occupational exposure in EMPNST or in SMARCB1-deficient sarcoma generally.

### 2.3 Protective factors

**No genetic or environmental protective factors have been identified** for EMPNST. SMARCB1 is extremely loss-of-function–intolerant in the general population (gnomAD: pLI ≈ 1.0, observed/expected LoF 0.102 [95% CI 0.053–0.214], 5 observed vs 49.01 expected LoF variants, missense Z = 5.35 — [gnomAD GraphQL API](https://gnomad.broadinstitute.org/)), which argues that common protective LoF alleles do not exist. No chemopreventive or dietary intervention has been studied.

### 2.4 Gene–environment interactions

**No EMPNST-specific gene–environment interaction has been demonstrated.** The one clinically actionable interaction is inferential and negative: germline SMARCB1 carriers are advised to avoid therapeutic irradiation because of presumed interaction between the predisposing genotype and radiation-induced DNA damage ([ERN GENTURIS, PMID 35361920](https://pmc.ncbi.nlm.nih.gov/articles/PMC9259735/)). A plausible but undemonstrated second interaction is between 2q35/XRCC5 (Ku80, non-homologous end-joining) gain and genotoxic exposure — XRCC5 "forms the Ku70:Ku80 heterodimer, initiating the classical non-homologous end joining (NHEJ) pathway" ([UniProt P13010](https://www.uniprot.org/uniprotkb/P13010/entry); [OMIM *194364](https://omim.org/entry/194364)) — but no study has tested this.

---

## 3. Phenotypes

EMPNST is a **localised solid tumour**, so "phenotype" means tumour-related clinical signs rather than a multisystem syndromic profile. **There is no HPO disease-annotation set for MONDO:0004540** that I could retrieve; the HPO terms below are suggestions based on terms I looked up in OLS and on the clinical literature.

| Phenotype | Type | HPO suggestion | Onset / course | Frequency | Evidence |
|---|---|---|---|---|---|
| Malignant peripheral nerve sheath tumour (the lesion itself) | Clinical sign / neoplasm | `HP:0100697 (Malignant peripheral nerve sheath tumor)` | Any age; median 44–45 y; progressive | 100% (definitional) | [PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/); [PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/) |
| Soft-tissue mass, often superficial/subcutaneous | Physical manifestation | `HP:0001482 (Subcutaneous nodule)`; `HP:0030448 (Soft tissue sarcoma)`; `HP:0100242 (Sarcoma)` | Subacute, months; progressive enlargement | Majority — 5 dermal + 38 subcutaneous of 63 (68%); 32% superficial in the 2026 cohort | [PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/); [PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/) |
| Pain / neuropathic pain at the tumour site | Symptom | *No HPO term retrieved* | Subacute–chronic | Pain was the commonest presenting symptom (71%) in the schwannomatosis-MPNST series; EMPNST case reports describe "a painful, gradually expanding mass" | [PMID 41237389](https://pubmed.ncbi.nlm.nih.gov/41237389/); [Acharya et al., *BMJ Case Rep* 2023; PMID 38000811](https://pmc.ncbi.nlm.nih.gov/articles/PMC10679999/) |
| Paraesthesia / radiating dysaesthesia | Symptom | *No HPO term retrieved* | Subacute | Variable; documented in nerve-trunk EMPNST (burning radiating pain in a 17-year-old with a medial elbow EMPNST; tingling in the forearm in the ulnar-nerve case) | [Applied Radiology EMPNST case](https://www.appliedradiology.com/articles/epithelioid-malignant-peripheral-nerve-sheath-tumor); [PMID 38000811](https://pmc.ncbi.nlm.nih.gov/articles/PMC10679999/) |
| Focal weakness, muscle atrophy, claw deformity | Clinical sign | *No HPO term retrieved* | Subacute–progressive | Site-dependent; e.g., decreased right-lower-limb strength and atrophy in the paediatric spinal case; claw hand in the ulnar case | [PMCID PMC10248439](https://pmc.ncbi.nlm.nih.gov/articles/PMC10248439/); [PMID 38000811](https://pmc.ncbi.nlm.nih.gov/articles/PMC10679999/) |
| Gait disturbance / limping | Behavioural-functional sign | *No HPO term retrieved* | Subacute | Case-level | [PMCID PMC10248439](https://pmc.ncbi.nlm.nih.gov/articles/PMC10248439/) |
| Tumour necrosis (histologic) | Laboratory/pathology abnormality | *No HPO term retrieved* | — | 20% of EMPNSTs | [PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/) |
| Pulmonary / distant metastasis | Clinical sign | *No HPO term retrieved* | Late; median follow-up 43 months | 15/34 (44%) of followed patients developed metastases in the 2026 cohort; 5/31 (16%) in the 2015 cohort | [PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/); [PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/) |
| Local recurrence | Clinical sign | *No HPO term retrieved* | Median months–years | 9/34 (26%) in 2026 cohort; 9/31 (29%) in 2015 cohort | as above |

**Severity and progression.** Cytologic atypia is graded in the largest series as "mild (25%), moderate (57%), or severe (18%)," with mitoses "0 to 42/10 (median 7/10) high-power fields" ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/)). Jo & Fletcher found marked atypia in 87% and mitoses 1–46/10 HPF (median 5) ([PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/)). The clinical course is **progressive**, not episodic or relapsing-remitting.

**Quality-of-life impact.** No EQ-5D, SF-36 or PROMIS data exist for EMPNST specifically — I found none. The closest evidence is from schwannomatosis, where chronic pain dominates the morbidity picture and the ERN GENTURIS guideline recommends that "drugs such as tricyclic antidepressants and gabapentinoids should be used first line," discouraging chronic opioids ([PMID 35361920](https://pmc.ncbi.nlm.nih.gov/articles/PMC9259735/)). Function-limiting outcomes documented in EMPNST include limb weakness requiring rehabilitation and, in up to 5–10% of MPNST generally, amputation ([Seres et al., *Cancers* 2024;16:3266; PMID 39409887](https://pmc.ncbi.nlm.nih.gov/articles/PMC11475700/)).

---

## 4. Genetic / Molecular Information

### 4.1 Causal gene

**SMARCB1** — retrieved from the HGNC REST API ([rest.genenames.org/fetch/symbol/SMARCB1](https://rest.genenames.org/fetch/symbol/SMARCB1)):

| Field | Value |
|---|---|
| HGNC ID | `HGNC:11103` |
| Approved name | SWI/SNF related BAF chromatin remodeling complex subunit B1 |
| Location | 22q11.23 |
| Aliases | BAF47, INI1, Ini1, INI-1, SNF5, Snr1, hSNFS, Sfh1p, RDT, PPP1R144 |
| Previous symbol | SNF5L1 |
| OMIM | 601607 |
| Ensembl | ENSG00000099956 |
| UniProt | Q12824 |
| RefSeq | NM_003073 |
| NCBI Gene | 6598 |

Confirmed independently via the NCBI Datasets gene API (Gene ID 6598, 22q11.23, protein-coding) and the OMIM entry title "*601607 — SWI/SNF-RELATED BAF CHROMATIN REMODELING COMPLEX SUBUNIT B1; SMARCB1" ([omim.org/entry/601607](https://omim.org/entry/601607)). The gene spans ~50 kb and contains 9 exons.

**Allelic disorders of SMARCB1** (retrieved OMIM entry titles / MONDO records):
- Schwannomatosis-1 (SWN1) — [OMIM #162091](https://omim.org/entry/162091?search=smarcb1&highlight=smarcb1); `MONDO:0024517 (SMARCB1-related schwannomatosis)`
- Coffin–Siris syndrome-3 (CSS3) — [OMIM #614608](https://omim.org/entry/614608)
- Rhabdoid tumour predisposition syndrome 1 — `MONDO:0012252 (rhabdoid tumor predisposition syndrome 1)`, defined as "Any familial rhabdoid tumor in which the cause of the disease is a mutation in the SMARCB1 gene" ([OLS4/MONDO](https://www.ebi.ac.uk/ols4/)). *Its OMIM number was not retrieved in this session and is therefore not stated.*
- Umbrella grouping: `MONDO:1060263 (SMARCB1-related tumor predisposition)`

### 4.2 Pathogenic variants in EMPNST

**Somatic vs germline.** The dominant mechanism in EMPNST is **somatic biallelic inactivation**: 77% of sequenced EMPNSTs carried SMARCB1 inactivation, concordant with 81% protein loss by IHC ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/)). Germline SMARCB1 variants are documented in individual EMPNST patients ([PMID 22082606](https://pubmed.ncbi.nlm.nih.gov/22082606/); [PMCID PMC10248439](https://pmc.ncbi.nlm.nih.gov/articles/PMC10248439/)) but are a minority.

**Variant classes observed:**
- *Copy-number loss / deletion* of 22q encompassing SMARCB1 — in SMARCB1-related schwannomatosis, loss of the second allele typically occurs as "a deletion of the 22q region encompassing the LZTR1/SMARCB1/NF2 genes" ([Kehrer-Sawatzki & Cooper, *Fam Cancer* 2025;24:64; PMID 40794298; PMCID PMC12343709](https://pmc.ncbi.nlm.nih.gov/articles/PMC12343709/)). A germline ~3.018 Mb 22q11.21–q11.23 deletion was the first hit in the paediatric EMPNST case ([PMCID PMC10248439](https://pmc.ncbi.nlm.nih.gov/articles/PMC10248439/)).
- *Frameshift* — e.g. somatic `SMARCB1 c.606del (p.Asp202Glufs*7)` in exon 5 as the second hit ([PMCID PMC10248439](https://pmc.ncbi.nlm.nih.gov/articles/PMC10248439/)).
- *Hypomorphic / non-truncating* germline variants — characteristic of the schwannomatosis phenotype: "hypomorphic SMARCB1 PVs during later developmental stages affecting more differentiated Schwann cell precursors give rise to schwannomas," clustering in **exon 1 and exons 8/9**, in contrast to complete loss-of-function variants that cause rhabdoid tumours ([PMID 40794298](https://pmc.ncbi.nlm.nih.gov/articles/PMC12343709/)).
- *C-terminal variants* produce Coffin–Siris syndrome rather than tumour predisposition: they "cluster within the C-terminal SMARCB1 domain, interfering with the nucleosomal interactions of SMARCB1 but not with its tumour suppressor activity" ([PMID 40794298](https://pmc.ncbi.nlm.nih.gov/articles/PMC12343709/)).

**Variant classification and population frequency.** ClinVar holds **1,601 records** for SMARCB1 ([NCBI E-utilities esearch, db=clinvar, term=SMARCB1[gene]](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=SMARCB1%5Bgene%5D&retmode=json)). I did not retrieve the significance breakdown (the ClinVar web interface was behind a CAPTCHA), so I do not state per-class counts. Population-level LoF variation is essentially absent (gnomAD, above), consistent with ACMG PM2-supporting evidence for essentially all truncating SMARCB1 variants.

**Functional consequence: loss of function.** SMARCB1 is a classical two-hit tumour suppressor. "Recurrent SMARCB1 alterations in EMPNST … support loss of SMARCB1 tumor suppressor function as a key oncogenic event." No gain-of-function or dominant-negative mechanism is described for EMPNST.

### 4.3 Co-occurring somatic alterations

- **2q35 gain targeting XRCC5** — "recurrent alterations targeting 2q35/XRCC5 in 59% of cases," described by the authors as the second most frequent genomic event ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/)). XRCC5 maps to 2q35 and encodes Ku80 ([OMIM *194364](https://omim.org/entry/194364); [UniProt P13010](https://www.uniprot.org/uniprotkb/P13010/entry)). **The functional consequence in EMPNST has not been demonstrated** — the association is correlative.
- **NF2** — required as an additional somatic hit for *schwannoma* formation in germline SMARCB1 carriers (four-hit/three-step model, §6). Its role in sporadic EMPNST is not established.
- **Absent alterations that define conventional MPNST**: *NF1*, *CDKN2A/CDKN2B*, and PRC2 components (*SUZ12*, *EED*) "are uncommon in this subtype" ([PMID 41820009](https://pmc.ncbi.nlm.nih.gov/articles/PMC13144765/)).

### 4.4 Modifier genes

None identified for EMPNST. In the SMARCB1 field, a described modifier-like mechanism is **isoform redundancy**: SMARCB1 produces multiple splice variants and "Knockdown of either isoform alone has no effect on cell survival," allowing residual function in hypomorphic-variant carriers ([PMID 40794298](https://pmc.ncbi.nlm.nih.gov/articles/PMC12343709/)).

### 4.5 Epigenetic information

- **H3K27me3 is retained** in EMPNST — the single most useful epigenetic discriminator from conventional MPNST. Prieto-Granada et al.: "all 5 epithelioid MPNSTs retained H3K27me3 labeling," against 95% loss in sporadic and 91% in radiotherapy-related conventional MPNST ([PMID 26645727](https://pubmed.ncbi.nlm.nih.gov/26645727/)). Lyskjær et al. found both epithelioid MPNSTs retained H3K27me3 (vs 76% loss in classical MPNST, n=46) ([*J Pathol* 2020;252:151; PMID 32666581; DOI 10.1002/path.5507](https://pmc.ncbi.nlm.nih.gov/articles/PMC8432159/)).
- **DNA methylation class.** In the Lyskjær dataset, epithelioid cases fell into "MeGroup 6," clustering separately from the two high-grade MPNST methylation groups (MeGroups 4 and 5) ([PMID 32666581](https://pmc.ncbi.nlm.nih.gov/articles/PMC8432159/)). The large Heidelberg sarcoma methylation classifier (4,377 training profiles, 93 methylation classes) defines a novel class "SARC (MPNST-like)" whose "Cases … present similar to MPNST, however, retain trimethylation at histone 3 lysine 27 (H3K27me3)," but the paper **does not establish a dedicated epithelioid-MPNST methylation class**, and does not discuss SMARCB1 in the MPNST context ([Koelsche et al., *Nat Commun* 2021;12:498; PMID 33479225; DOI 10.1038/s41467-020-20603-4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7819999/)).
- **Chromatin-level consequence of SMARCB1 loss** — see §6.

### 4.6 Chromosomal abnormalities

- 22q11.23 deletion/LOH encompassing LZTR1–SMARCB1–NF2 ([PMID 40794298](https://pmc.ncbi.nlm.nih.gov/articles/PMC12343709/)).
- Germline interstitial 22q11.21–q11.23 deletion (~3 Mb) reported in a paediatric EMPNST ([PMCID PMC10248439](https://pmc.ncbi.nlm.nih.gov/articles/PMC10248439/)).
- Gain at 2q35 ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/)).
- No recurrent balanced translocation or fusion gene has been described in EMPNST.

---

## 5. Environmental Information

- **Environmental factors.** Prior therapeutic irradiation is a risk factor for MPNST as a class, but, as noted in §2.2, radiation-associated MPNSTs lose H3K27me3 whereas EMPNST retains it, so an etiologic link between radiation and the *epithelioid* variant is not established. No chemical, toxin, pollution or occupational exposure has been implicated. CTD/TOXNET-type exposure associations specific to EMPNST: **none found**.
- **Lifestyle factors.** **No data.** No study of smoking, diet, alcohol, BMI or physical activity in EMPNST was identified.
- **Infectious agents.** **Not applicable.** No pathogen has been implicated in EMPNST or any SMARCB1-deficient sarcoma.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

**Branch A — sporadic EMPNST (the common path, ~77–81% of cases)**

1. A Schwann-cell-lineage cell (`CL:0002573 (Schwann cell)` / `CL:0002375 (Schwann cell precursor)`) acquires **biallelic somatic inactivation of SMARCB1** at 22q11.23 — one allele typically lost through 22q deletion/LOH, the other through a truncating or frameshift variant. **This leads to** complete absence of the SMARCB1/INI1/BAF47 protein. *Demonstrated:* SMARCB1 inactivation in 77% by sequencing, protein loss in 81% by IHC ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/)).
2. Loss of the BAF47 core subunit **destabilises the BAF (SWI/SNF) chromatin-remodelling complex** `GO:0016514 (SWI/SNF complex)` / `GO:0070603 (SWI/SNF superfamily-type complex)` on chromatin, impairing `GO:0006338 (chromatin remodeling)` and `GO:0140658 (ATP-dependent chromatin remodeler activity)`. "SMARCB1 inactivation destabilizes the SWI/SNF complex on chromatin" ([Atlas of Genetics and Cytogenetics in Oncology, SMARCB1/BRG1 deep insight](https://atlasgeneticsoncology.org/deep-insight/209366/smarcb1-and-brg1-roles-within-the-swi-snf-complex-and-their-involvement-in-rhabdoid-tumors-oncogenesis/)).
3. The weakened complex **results in failure of BAF to evict PRC1/PRC2 from Polycomb-target loci** — "Normal BAF activity evicts PRC2 from tumor suppressor loci, but this function is impaired when SMARCB1 is lost," and "this weakened interaction with chromatin is likely why SMARCB1-loss renders SWI/SNF unable to evict PRC1/2 from chromatin."
4. **This leads to** unopposed PRC2 activity and **upregulation of EZH2**, the PRC2 catalytic subunit — "SMARCB1 loss leads to upregulation of EZH2" and "SMARCB1 loss leads to the unopposed, constitutive, oncogenic activation of EZH2" ([Epithelioid sarcoma review, PMCID PMC13510317](https://pmc.ncbi.nlm.nih.gov/articles/PMC13510317/); [ASCO Post, tazemetostat in INI1-loss ES](https://ascopost.com/news/october-2020/tazemetostat-in-patients-with-advanced-epithelioid-sarcoma-and-loss-of-ini1smarcb1/)).
   - **Key branch/contrast:** unlike conventional MPNST, where PRC2 is *inactivated* by SUZ12/EED loss and H3K27me3 is lost, EMPNST **retains** global H3K27me3 — the PRC2 axis is intact or hyperactive rather than destroyed ([PMID 26645727](https://pubmed.ncbi.nlm.nih.gov/26645727/); [PMID 32666581](https://pmc.ncbi.nlm.nih.gov/articles/PMC8432159/)). This is the mechanistic fork separating EMPNST from conventional MPNST, and it is also why EZH2 is a rational (if, clinically, so far disappointing) target here.
5. In parallel, **residual BAF redistributes to super-enhancers**, where "SWI/SNF occupancy promotes oncogenesis and blocks differentiation," while typical enhancers that drive lineage differentiation lose BAF occupancy. **This results in** a differentiation block with persistence of Schwann-cell identity markers (S-100, SOX10) despite malignant behaviour — the immunophenotypic paradox that defines EMPNST diagnostically. *Inferred for EMPNST* — this mechanism is demonstrated in rhabdoid tumour models, not directly in EMPNST tissue.
6. Silencing of PRC2-target tumour suppressors (canonically the *CDKN2A* locus in rhabdoid biology) **leads to** loss of cell-cycle restraint and unchecked proliferation. *Note a caveat specific to EMPNST:* "Mutations in *NF1*, *CDKN2A*/*CDKN2B*, or PRC2 are uncommon in this subtype" ([PMID 41820009](https://pmc.ncbi.nlm.nih.gov/articles/PMC13144765/)), so in EMPNST the *CDKN2A* axis is likely suppressed epigenetically rather than deleted — **this step is inferred, not demonstrated in EMPNST**.
7. A second recurrent genomic event — **gain at 2q35 targeting XRCC5/Ku80** in 59% — co-occurs; because Ku80 initiates classical NHEJ, the plausible consequence is altered double-strand-break repair. **This is an association only; no functional study links 2q35 gain to a phenotype in EMPNST** ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/); [UniProt P13010](https://www.uniprot.org/uniprotkb/P13010/entry)).
8. The transformed cells adopt **epithelioid morphology** — plump polygonal cells with abundant eosinophilic cytoplasm, prominent nucleoli (prominent nucleoli correlate with SMARCB1 loss: 64%, *P* < .001) — and grow as **multinodular sheets** within nerve, subcutis or dermis ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/); [PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/)).
9. Expansile growth **leads to** mass effect and nerve compression/infiltration → **pain, paraesthesia, motor weakness and atrophy** in the affected nerve distribution ([PMID 38000811](https://pmc.ncbi.nlm.nih.gov/articles/PMC10679999/); [PMCID PMC10248439](https://pmc.ncbi.nlm.nih.gov/articles/PMC10248439/)).
10. Progression — driven by **tumour size and mitotic rate**, with necrosis in 20% — **results in** local recurrence, haematogenous metastasis (lung predominant) and death. Multivariable analysis: size HR 5.2 (95% CI 1.5–17.7), mitotic rate HR 1.1 (95% CI 1.01–1.2) ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/)).

**Branch B — germline SMARCB1 (schwannomatosis / RTPS context)**

1. A **germline SMARCB1 pathogenic variant** (hit 1) is present in all cells.
2. In a Schwann-cell precursor, **loss of the wild-type SMARCB1 allele** (hit 2) occurs, usually by 22q deletion.
3. **Critically, this is not sufficient:** "The loss of the wild-type SMARCB1 allele is insufficient for schwannoma growth which appears to be dependent upon concomitant somatic NF2 PVs … according to the four-hit/three-step model" — i.e. biallelic *NF2* inactivation (hits 3 and 4 on the same 22q) **is required** → schwannoma ([PMID 40794298](https://pmc.ncbi.nlm.nih.gov/articles/PMC12343709/)).
4. A pre-existing (epithelioid) schwannoma then **undergoes malignant transformation** with acquisition of high cellularity, marked atypia, high mitotic rate and necrosis → EMPNST ([PMID 28368924](https://www.ovid.com/jnls/ajsp/abstract/10.1097/pas.0000000000000849~smarcb1ini1-loss-in-epithelioid-schwannoma-a); [PMID 22082606](https://pubmed.ncbi.nlm.nih.gov/22082606/)).
5. **Developmental timing determines which tumour forms.** In mouse models, "Smarcb1 loss in early NC [neural crest] is necessary to initiate tumorigenesis" → rhabdoid tumours; later-stage inactivation is not tumorigenic on its own, and for schwannomas "biallelic loss of Smarcb1 … is dispensable and Nf2 loss is necessary" ([Vitte et al., *Nat Commun* 2017;8:300; PMID 28824165; DOI 10.1038/s41467-017-00346-5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5563506/)). The human-genetics review states the same principle: "The tumour phenotype associated with germline SMARCB1 PVs is determined by the nature and location of the SMARCB1 mutation and the timing of SMARCB1 inactivation in specific progenitor cells" ([PMID 40794298](https://pmc.ncbi.nlm.nih.gov/articles/PMC12343709/)).

> **Caution on Branch B:** the two most fully reported MPNSTs arising in SMARCB1-related schwannomatosis showed *epithelioid* morphology **but loss of H3K27me3** — "Both cases demonstrated loss of H3K27me3 expression" — and one was S100-negative ([Khalilullah et al., *J Neurosurg Case Lessons* 2026;11(11):CASE25610; PMID 41871414; PMCID PMC12990907](https://pmc.ncbi.nlm.nih.gov/articles/PMC12990907/)). This is **discordant** with the sporadic EMPNST immunophenotype and suggests germline-SMARCB1 MPNSTs may not all be true EMPNST in the WHO sense. Flagging this as an unresolved point in the literature.

### 6.2 Mechanism detail by category

- **Molecular pathways:** BAF/SWI/SNF chromatin remodelling ↔ PRC2/EZH2 Polycomb repression antagonism is the central axis. "SMARCB1 deletion promotes tumorigenesis primarily through disruption of polycomb repressive complex (PRC) antagonism." Super-enhancer–driven transcriptional programmes are the downstream effector arm. Canonical oncogenic signalling cascades (Wnt, MAPK, mTOR, PI3K-AKT) have **not** been specifically implicated in EMPNST in any source I retrieved. *(Note: in canine MPNST, non-canonical WNT and SHH pathway activation distinguish molecular clusters — §14 — but these are conventional, not epithelioid, tumours.)*
- **Cellular processes:** differentiation block, cell-cycle dysregulation, impaired chromatin-templated transcription. `GO:0006338 (chromatin remodeling)`, `GO:0045815 (transcription initiation-coupled chromatin remodeling)`, `GO:0140751 (histone octamer slider activity)`.
- **Protein dysfunction:** complete loss of the SMARCB1 protein (UniProt Q12824) from the nucleus — a **loss-of-function, not misfolding or aggregation** mechanism. The diagnostic correlate is complete absence of nuclear INI1/BAF47 immunostaining with retained staining in internal-control stromal, endothelial and inflammatory cells.
- **Metabolic changes:** **no data** for EMPNST.
- **Immune system involvement:** no autoimmunity or immunodeficiency. SMARCB1-deficient tumours are, however, unexpectedly immune-engaged: "SMARCB1-deficient pediatric MRT and RMC have been reported to be immunogenic, despite their very simple genome and low tumor mutational burden," and in 30 paediatric SMARCB1-loss samples, "47% of samples were positive for PD-L1 expression" ([Ngo & Postel-Vinay, *Biomedicines* 2022;10:650; PMCID PMC8945563; DOI 10.3390/biomedicines10030650](https://pmc.ncbi.nlm.nih.gov/articles/PMC8945563/)). One EMPNST case report described "inflammatory infiltration" as a feature ([*Pathol Res Pract* 2005; see ScienceDirect S0344033805000373](https://www.sciencedirect.com/science/article/abs/pii/S0344033805000373)). EMPNST-specific immune profiling: **none found.**
- **Tissue damage mechanisms:** direct destructive/compressive growth, coagulative necrosis (20% of tumours), nerve-fascicle infiltration, and in advanced cases bone erosion (vertebral body erosion documented) ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/); [PMCID PMC12990907](https://pmc.ncbi.nlm.nih.gov/articles/PMC12990907/)). Oxidative stress, ischaemia and fibrosis are not described as mechanisms here.
- **Biochemical abnormalities:** none — no enzyme deficiency, receptor or ion-channel defect. The defect is a structural subunit loss from a multiprotein chromatin complex.
- **Molecular profiling:** transcriptomic, proteomic, metabolomic, lipidomic and single-cell/spatial datasets **specific to EMPNST are not available** — I found none in GEO-adjacent searches. The only omics-scale EMPNST data are (a) targeted DNA sequencing of 34 tumours ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/)) and (b) small numbers of epithelioid cases embedded in MPNST methylation studies ([PMID 32666581](https://pmc.ncbi.nlm.nih.gov/articles/PMC8432159/); [PMID 33479225](https://pmc.ncbi.nlm.nih.gov/articles/PMC7819999/)).
- **Functional genomics screens:** no EMPNST-specific CRISPR/RNAi screen was identified. SMARCB1-deficient rhabdoid models provide the surrogate evidence that residual SWI/SNF activity is itself a dependency: "inhibition of residual SWI/SNF activity is an attractive therapeutic target for the treatment of rhabdoid tumor."

---

## 7. Anatomical Structures Affected

### Organ level

- **Primary system:** peripheral nervous system — `UBERON:0000010 (peripheral nervous system)`; `UBERON:0001021 (nerve)`.
- **Primary sites:** EMPNST "predominantly arose in the lower extremities, with 32% superficial, whereas conventional MPNSTs were mostly truncal" ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/)). Jo & Fletcher: lower extremity **48%**, trunk **25%** ([PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/)). Documented individual sites include ulnar nerve at the elbow, medial cutaneous nerve of forearm, ankle, palm, thigh/gracilis, paraspinal/psoas, lumbosacral nerve root (L5/S1), intramedullary thoracic spine, and trigeminal nerve.
- **Depth distribution (n=63):** 5 dermal, 38 subcutaneous, 15 subfascial, 5 visceral ([PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/)). This superficial predilection is a defining epidemiologic feature.
- **Secondary organ involvement:** lung (dominant metastatic site; pulmonary metastasis and pleural disease both documented), lymph nodes rarely, bone by direct erosion ([PMCID PMC12990907](https://pmc.ncbi.nlm.nih.gov/articles/PMC12990907/)).
- **Body systems involved:** nervous (peripheral), integumentary/soft tissue, musculoskeletal; respiratory secondarily via metastasis.

### Tissue and cell level

- Tissues: nerve sheath (connective/neuroectodermal), dermis and hypodermis — `UBERON:0002072 (hypodermis)`, `UBERON:0002190 (subcutaneous adipose tissue)`, `UBERON:0011818 (superficial fascia)`, `UBERON:0002199 (integument)`.
- Cell of origin: Schwann-cell lineage — `CL:0002573 (Schwann cell)`, with `CL:0002375 (Schwann cell precursor)` implicated as the actual transforming compartment in the mouse genetics ([PMID 28824165](https://pmc.ncbi.nlm.nih.gov/articles/PMC5563506/); [PMID 40794298](https://pmc.ncbi.nlm.nih.gov/articles/PMC12343709/)). Related: `CL:0000218 (myelinating Schwann cell)`, `CL:0002376 (non-myelinating Schwann cell)`. Retention of S-100 and SOX10 in essentially all EMPNSTs supports Schwann-cell differentiation despite epithelioid morphology ([PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/)).

### Subcellular level

- **Nucleus / chromatin** is the compartment where the disease mechanism plays out: `GO:0016514 (SWI/SNF complex)`, `GO:0070603 (SWI/SNF superfamily-type complex)`. The diagnostic abnormality is the **absence of nuclear** SMARCB1/INI1 protein. No mitochondrial, ER or lysosomal involvement.

### Localization and lateralization

EMPNST is a **solitary, unilateral** lesion in the overwhelming majority of cases. Multifocality arises only in the germline-predisposition setting (multiple schwannomas with one transformed lesion). No systematic lateralization data exist.

---

## 8. Temporal Development

### Onset

- **Age:** wide, adult-predominant. Median **45 years, range 6–84** (n=78) ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/)); median **44 years, range 6–80** (n=63) ([PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/)). Paediatric cases occur — the youngest well-documented EMPNST is a 3-year-old ([PMCID PMC10248439](https://pmc.ncbi.nlm.nih.gov/articles/PMC10248439/)). Not congenital.
- **Onset pattern:** subacute to insidious — a slowly or moderately enlarging mass, often present weeks to months before diagnosis (e.g. 3-month history of limping; 1.5-year history of thoracic pain in reported cases). Superficial location means many are small at presentation: **median size 3.0 cm (range 0.4–20 cm)** ([PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/)) — markedly smaller than conventional MPNST, which is "often large (>5 cm) at diagnosis."

### Progression

- **Staging:** AJCC soft-tissue sarcoma staging (site-specific) applies; FNCLCC grade is used in practice (all gradable MPNSTs in the schwannomatosis series were "Fédération Nationale des Centres de Lutte Contre le Cancer grade 3" — [PMID 41237389](https://pubmed.ncbi.nlm.nih.gov/41237389/)). **EMPNST-specific staging does not exist**; the Richman et al. risk score (below) is the first entity-specific stratifier.
- **EMPNST-specific risk model:** "A risk score integrating tumor size > 5 cm, mitoses > 7 of 10 high-power fields, and necrosis predicted poor outcomes (HR, 4.1; 95% CI, 1.4-12)" ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/)).
- **Rate:** variable, and on average **slower than conventional MPNST** — "EMPNST demonstrated longer median progression-free survival (34 vs 19 months, P value for global difference of survival curves = .35)" ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/)). Note the P value: the difference did not reach statistical significance in that comparison. Individual cases can be rapidly progressive, including after subtotal resection.
- **Course pattern:** progressive, not episodic or relapsing-remitting. Duration is determined by treatment success: cure after complete excision in a substantial fraction, versus relentless progression once metastatic.

### Patterns

- **Remission:** treatment-induced only, via complete surgical excision. **No spontaneous remission** has been reported. In the 2015 series, 22 of 31 followed patients were alive with no evidence of disease ([PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/)).
- **Critical intervention window:** the period before metastatic dissemination, when a margin-negative resection is achievable. Case-level evidence underlines this: "Two patients who underwent partial resection had metastases after surgery, while one of the five patients who underwent complete surgical resection alone had no distant metastases and a good prognosis" ([PMCID PMC10248439](https://pmc.ncbi.nlm.nih.gov/articles/PMC10248439/)). In predisposed patients, the window for detecting malignant transformation is signalled by "rapidly enlarging lesions or new neurological symptoms" ([PMCID PMC12990907](https://pmc.ncbi.nlm.nih.gov/articles/PMC12990907/)).

---

## 9. Inheritance and Population

### Epidemiology

**EMPNST-specific incidence and prevalence figures do not exist.** EMPNST is not separately enumerated in SEER or national registries, and no population-based study of this variant was found. What can be stated:

- **Proportion of MPNSTs that are epithelioid:** commonly cited as ~5%; one review gives a wider range — EMPNST "is a rare histological subtype of malignant peripheral nerve sheath tumour (MPNST), accounting for 5% to 17% of MPNSTs," and separately "approximately 5% of all cases" ([Acharya et al., *BMJ Case Rep* 2023;16:e256900; PMID 38000811](https://pmc.ncbi.nlm.nih.gov/articles/PMC10679999/)).
- **Parent-entity incidence (MPNST):** approximately **1 per 100,000 person-years** in the general population, variously reported as ~0.1/100,000 or 1.46/1,000,000 in adults and 0.56/1,000,000 in children; MPNST represents ~2–10% of soft-tissue sarcomas ([Orphanet ORPHA:3148](https://www.orpha.net/en/disease/detail/3148); [Lee et al., *Target Oncol* 2024; PMID 38954182](https://pubmed.ncbi.nlm.nih.gov/38954182/)). Applying the 5% figure yields a crude order-of-magnitude estimate of **~0.05 per 100,000 per year** for EMPNST — this is my arithmetic, not a published figure, and should be labelled as such.
- **SMARCB1-related schwannomatosis prevalence** (relevant predisposition denominator): "1 in 1.1 million individuals," which is "8.4–18.4 times less frequent than NF2-related SWN" ([PMID 40794298](https://pmc.ncbi.nlm.nih.gov/articles/PMC12343709/)).

### For the genetic (germline) subset

- **Inheritance pattern:** **autosomal dominant** with tumour-level two-hit (indeed four-hit) somatic mechanism. GeneReviews describes SMARCB1- and LZTR1-related schwannomatosis as "Autosomal dominant inheritance with reduced penetrance; approximately 30% of LZTR1 cases involve de novo variants" ([Dhamija, Plotkin, Gomes, Babovic-Vuksanovic. *LZTR1- and SMARCB1-Related Schwannomatosis*, GeneReviews, updated 2025; PMID 29517885](https://www.ncbi.nlm.nih.gov/books/NBK487394/)).
- **Penetrance:** for SMARCB1-related schwannomatosis, "Penetrance … is most likely 100%," though hard to verify precisely "since diagnosis typically occurs after age 30" ([PMID 40794298](https://pmc.ncbi.nlm.nih.gov/articles/PMC12343709/)). **Penetrance of EMPNST specifically in germline SMARCB1 carriers is very low and unquantified** — only four SMARCB1-SWN individuals with MPNST were identified in a literature review.
- **Expressivity:** highly variable — the same gene produces schwannomatosis, rhabdoid tumour predisposition, or Coffin–Siris syndrome depending on variant class and location, and within families "the parent who carried the SMARCB1 PV had schwannomatosis whereas their offspring had MRT" ([PMID 40794298](https://pmc.ncbi.nlm.nih.gov/articles/PMC12343709/)).
- **Genetic anticipation:** not a repeat-expansion disorder; **no anticipation described.**
- **Germline mosaicism:** documented in some familial RTPS1 families, "though in most of these families, mosaicism cannot account for the lack of penetrance." Somatic mosaicism is "expected but not systematically quantified" ([PMID 40794298](https://pmc.ncbi.nlm.nih.gov/articles/PMC12343709/)). Relevant corollary: 57% of clinically diagnosed non-NF2 schwannomatosis patients without LZTR1/SMARCB1 variants actually have **mosaic NF2-related schwannomatosis** — a diagnostic trap.
- **Founder effects / consanguinity / carrier frequency:** **no founder variants reported**; consanguinity plays no role (dominant); carrier frequency is not estimable and essentially negligible given gnomAD constraint.

### Population demographics

- **Sex ratio:** approximately **1:1**. 41 F : 37 M (ratio 0.90 M:F) in the 2026 cohort ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/)); 33 M : 30 F (1.10 M:F) in the 2015 cohort ([PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/)). Epithelioid schwannoma similarly 32 M : 33 F ([PMID 28368924](https://www.ovid.com/jnls/ajsp/abstract/10.1097/pas.0000000000000849~smarcb1ini1-loss-in-epithelioid-schwannoma-a)).
- **Age distribution:** broad unimodal distribution centred in the fifth decade, with a long paediatric tail.
- **Ethnic/geographic variation:** **no data.** No study has examined ancestry-specific incidence, and no geographic clustering or variant-specific geographic distribution is known.

---

## 10. Diagnostics

### Biopsy and pathology — the diagnostic foundation

EMPNST is a **histopathologic diagnosis**. There is no blood test, serum biomarker, or imaging finding that establishes it.

**Histomorphology.** "A relatively uniform but clearly atypical population of epithelioid cells" with a "multilobular growth pattern"; marked cytologic atypia in 87%; mitoses 1–46/10 HPF (median 5) ([PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/)). Prominent nucleoli in 64%, correlating strongly with SMARCB1 loss (*P* < .001) ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/)). Necrosis in 20%.

**Immunohistochemistry panel:**

| Marker | Expected result in EMPNST | Evidence |
|---|---|---|
| S-100 protein | **Positive in 100%**; strong and diffuse in 87% (55/63) | [PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/) |
| SOX10 | Positive (strong) | [Mito et al., *Cancer Cytopathol* 2018; PMID 29385322](https://acsjournals.onlinelibrary.wiley.com/doi/full/10.1002/cncy.21960) |
| SMARCB1 / INI1 / BAF47 | **Lost (complete nuclear loss) in 67–81%** | 67% (35/52) [PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/); 81% [PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/) |
| H3K27me3 | **Retained** (key discriminator) | [PMID 26645727](https://pubmed.ncbi.nlm.nih.gov/26645727/); [PMID 32666581](https://pmc.ncbi.nlm.nih.gov/articles/PMC8432159/) |
| Melanocytic markers (HMB-45, Melan-A, MITF) | **Negative** | [PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/) |
| Cytokeratins (AE1/AE3), EMA | **Negative** (vs epithelioid sarcoma/carcinoma) | SOX10/keratin dual-stain literature |
| CD31, ERG | **Negative** (vs epithelioid angiosarcoma) | as above |
| CD34 | Negative (vs epithelioid sarcoma, often CD34+) | as above |

**Cytology/FNA.** EMPNST appears in the described cytomorphologic spectrum of SMARCB1-deficient soft-tissue neoplasms, with "plump, epithelioid cells with abundant eosinophilic cytoplasm" ([Mito et al., *Am J Clin Pathol* 2021;156:229; DOI 10.1093/ajcp/aqaa223](https://academic.oup.com/ajcp/article/156/2/229/6145292)). SOX10/keratin dual-colour IHC is "an effective, sensitive, and specific test to distinguish between melanoma, sarcoma, and carcinoma" on small specimens ([PMID 29385322](https://acsjournals.onlinelibrary.wiley.com/doi/full/10.1002/cncy.21960)).

### Imaging

- **MRI** (modality of choice): a documented EMPNST showed T1 hypointensity with peripheral hyperintensity; heterogeneous T2 hyperintensity with central hypointensity suggesting necrosis/haemorrhage; peripheral gadolinium enhancement, along a named cutaneous nerve ([Applied Radiology EMPNST case report](https://www.appliedradiology.com/articles/epithelioid-malignant-peripheral-nerve-sheath-tumor)). In the spinal paediatric case, MRI showed mixed iso-/hyperintense signal, 4.2 × 3.0 × 2.1 cm, dumbbell configuration through the L5/S1 foramen ([PMCID PMC10248439](https://pmc.ncbi.nlm.nih.gov/articles/PMC10248439/)).
- **Diffusion-weighted MRI (ADC)** appears valuable for detecting malignant transformation: in two schwannomatosis cases, malignancy was accompanied by **low ADC (0.4, down from 1.4 previously)** plus central necrosis, heterogeneous enhancement and bone erosion ([PMCID PMC12990907](https://pmc.ncbi.nlm.nih.gov/articles/PMC12990907/)).
- **FDG-PET/CT:** used for staging and for detecting malignant transformation — "advanced imaging modalities such as FDG-PET and diffusion-weighted MRI" are described as essential in this setting ([PMCID PMC12990907](https://pmc.ncbi.nlm.nih.gov/articles/PMC12990907/)). **Note a guideline conflict:** ERN GENTURIS states that "PET scanning should not be used for diagnosis or surveillance of schwannomas" ([PMID 35361920](https://pmc.ncbi.nlm.nih.gov/articles/PMC9259735/)) — i.e. PET is for the suspicious, changing lesion, not for routine schwannoma surveillance.
- **Ultrasound:** can show a "solid heterogeneous ovoid mass" that is "well circumscribed" with mild posterior acoustic enhancement — explicitly **unable to distinguish malignant from benign** ([Applied Radiology](https://www.appliedradiology.com/articles/epithelioid-malignant-peripheral-nerve-sheath-tumor)).
- **CT:** heterogeneous mass; used for chest staging.

### Laboratory tests, functional tests, electrophysiology

**No specific laboratory test, serum biomarker, metabolite, enzyme assay or LOINC-coded analyte exists for EMPNST.** No functional test (pulmonary, cardiac) is diagnostic. Nerve conduction studies/EMG may document the deficit caused by nerve involvement but are not diagnostic; I found no study of their diagnostic performance in EMPNST.

### Genetic testing

- **Tumour testing (routine, standard of care in practice):** SMARCB1/INI1 immunohistochemistry on the tumour is the frontline molecular test. Targeted DNA sequencing of the tumour confirms SMARCB1 inactivation in 77% and detects 2q35 gain ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/)).
- **Germline testing:** "Germline testing and genetic counseling are advisable, especially in patients with multiple schwannomas or a family history suggestive of a hereditary predisposition, given the potential association with SMARCB1 mutations" ([PMCID PMC12990907](https://pmc.ncbi.nlm.nih.gov/articles/PMC12990907/)).
- **Gene panel composition:** "Current targeted panel testing for people with schwannomas normally includes sequencing of NF2, SMARCB1 and LZTR1" ([ERN GENTURIS / schwannomatosis genetic-testing literature](https://pmc.ncbi.nlm.nih.gov/articles/PMC9259735/)).
- **Blood + tumour testing together:** "Genetic diagnosis and counselling should be guided ideally by both blood and tumour molecular testing" ([PMID 35361920](https://pmc.ncbi.nlm.nih.gov/articles/PMC9259735/)) — necessary because of mosaicism (57% of unexplained non-NF2 schwannomatosis is mosaic NF2).
- **Chromosomal microarray / CMA:** indicated where a 22q deletion is suspected; detected the germline ~3 Mb 22q11.21–q11.23 loss in the paediatric case ([PMCID PMC10248439](https://pmc.ncbi.nlm.nih.gov/articles/PMC10248439/)).
- **WGS/WES:** no established role specific to EMPNST beyond research; **no published utility data for EMPNST.**
- **Karyotyping, FISH, mtDNA testing, repeat-expansion testing:** no established role. (FISH for 22q/SMARCB1 may substitute for CMA in some laboratories but I found no EMPNST-specific validation.)

### Omics-based diagnostics

**DNA methylation profiling** is the only omics modality with demonstrated diagnostic traction, and only partially: epithelioid cases cluster apart from classical high-grade MPNST methylation groups ([PMID 32666581](https://pmc.ncbi.nlm.nih.gov/articles/PMC8432159/)), and the Heidelberg sarcoma classifier assigned 75% of an independent clinical cohort of 426 sarcomas to an established class at a ≥0.9 score cut-off ([PMID 33479225](https://pmc.ncbi.nlm.nih.gov/articles/PMC7819999/)). **RNA-seq, proteomics, metabolomics, epigenomic and liquid-biopsy diagnostics for EMPNST: no data.**

### Clinical criteria and differential diagnosis

There are no DSM/ICD-style criteria; diagnosis follows the WHO 2026 soft-tissue classification definition (characteristic epithelioid morphology + frequent SMARCB1 loss).

**Differential diagnosis** (distinguishing features):

| Mimic | Distinguishing features |
|---|---|
| **Epithelioid sarcoma** (also SMARCB1-deficient) | Keratin/EMA **positive**, CD34 often positive, **S-100/SOX10 negative**; EMPNST is the mirror image |
| **Metastatic / primary malignant melanoma** | HMB-45, Melan-A, MITF **positive**; EMPNST negative for all melanocytic markers despite strong S-100 |
| **Epithelioid schwannoma** (benign) | "High cellularity and marked nuclear atypia, as well as a high mitotic rate and foci of necrosis distinguish epithelioid MPNST from epithelioid schwannoma"; both may lose SMARCB1 (42% vs 67–81%) |
| **Conventional MPNST** | Spindled; patchy/absent S-100; **H3K27me3 lost** in ~69–95%; NF1-associated in a large fraction; SUZ12/EED inactivation |
| **Epithelioid angiosarcoma** | CD31, ERG positive |
| **Carcinoma / myoepithelial carcinoma** | Keratin positive; EMPNST keratin-negative |
| **Malignant melanotic nerve sheath tumour** | Melanin pigment, melanocytic markers, PRKAR1A alterations |

### Screening of asymptomatic individuals

There is **no population screening** for EMPNST and none would be justifiable at this incidence. Screening applies only to germline SMARCB1 carriers — see §13.

---

## 11. Outcome / Prognosis

### Survival and mortality

**EMPNST-specific outcome data come from two series and are, notably, better than for conventional MPNST:**

- **Richman et al. 2026 (n=78; 34 with follow-up, median 43 months, range 0–225):** "9 developed local recurrence, 15 metastases, and 10 died of disease." Versus conventional MPNST, "EMPNST demonstrated longer median progression-free survival (34 vs 19 months, P value for global difference of survival curves = .35); overall survival was not reached in EMPNST (vs 85 months in conventional MPNST, P value for global difference of survival curves = .16)" ([PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/)). **Important caveat:** neither survival comparison reached statistical significance.
- **Jo & Fletcher 2015 (n=63; 31 with follow-up):** 22 alive with no evidence of disease, 9 local recurrences, 5 distant metastases, 4 dead of disease (disease-specific mortality 4/31 = 13%). Conclusion: "comparatively low risk for recurrence and metastasis, irrespective of tumor depth" ([PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/)).

**No 5-year or 10-year survival rate has been published for EMPNST**, and SEER-derived EMPNST survival does not exist. For context, conventional MPNST 5-year OS is 16–26% in NF1-associated disease and 42–55% in sporadic disease, with median OS of 5–8 years in localised disease and only "20–30% of the patients will survive two years post-diagnosis" once metastatic ([Seres et al. 2024; PMID 39409887](https://pmc.ncbi.nlm.nih.gov/articles/PMC11475700/)). EMPNST would be expected to sit at or above the favourable end of that range, but this has not been directly measured.

### Morbidity and function

- Functional morbidity is driven by nerve sacrifice at resection and by tumour site: motor deficits, sensory loss, claw deformity, gait impairment. Up to 5–10% of MPNSTs overall require amputation ([PMID 39409887](https://pmc.ncbi.nlm.nih.gov/articles/PMC11475700/)). A documented EMPNST patient regained S3 sensation and improved grip after nerve transfers ([PMID 38000811](https://pmc.ncbi.nlm.nih.gov/articles/PMC10679999/)).
- **No GBD, ICF or disability-registry data exist for EMPNST**, and **no EQ-5D/SF-36/PROMIS measurements have been published** for this entity.

### Complications

Local recurrence (26–29%), distant metastasis predominantly to lung (16–44% depending on series), pleural metastasis, surgical nerve deficit, wound and radiation toxicity, and — in germline carriers — additional primary tumours.

### Recovery potential

Complete margin-negative resection is compatible with long-term disease-free survival (the majority outcome in the 2015 series). Partial resection predicts metastasis in the spinal-MPNST literature review ([PMCID PMC10248439](https://pmc.ncbi.nlm.nih.gov/articles/PMC10248439/)). Recurrence after apparently curative surgery still occurs: "recurrence and metastasis may occur, reflecting the tumor's aggressive biology" ([PMCID PMC12990907](https://pmc.ncbi.nlm.nih.gov/articles/PMC12990907/)).

### Prognostic factors and biomarkers

| Factor | Effect | Evidence |
|---|---|---|
| **Tumour size** (>5 cm) | Independently adverse — **HR 5.2 (95% CI 1.5–17.7)** | [PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/) |
| **Mitotic rate** (per unit increase; threshold >7/10 HPF) | Independently adverse — **HR 1.1 (95% CI 1.01–1.2)** | [PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/) |
| **Necrosis** | Component of the composite risk score | [PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/) |
| **Composite risk score** (size >5 cm + mitoses >7/10 HPF + necrosis) | **HR 4.1 (95% CI 1.4–12)** | [PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/) |
| **Tumour depth** | **Not prognostic** — "comparatively low risk … irrespective of tumor depth" | [PMID 25602794](https://pubmed.ncbi.nlm.nih.gov/25602794/) |
| **Margin status (R0)** | Adverse if positive (MPNST generally) — "Positive surgical margins have been repeatedly reported as associated with worse local control and overall survival rates" | [PMID 39409887](https://pmc.ncbi.nlm.nih.gov/articles/PMC11475700/) |
| **SMARCB1 loss itself** | **Not shown to be prognostic** within EMPNST; it is diagnostic, correlating with prominent nucleoli | [PMID 41881192](https://pubmed.ncbi.nlm.nih.gov/41881192/) |

**No validated circulating or molecular prognostic biomarker exists for EMPNST.**

---

## 12. Treatment

> **Framing:** There is **no EMPNST-specific treatment guideline and no EMPNST-specific prospective trial.** Management follows soft-tissue sarcoma/MPNST principles, with SMARCB1 loss raising a targeted-therapy question that, as of this writing, has no available answer (see the tazemetostat withdrawal below).

### 12.1 Surgery — the only curative modality

- **Wide local excision with negative margins** — `NCIT:C94441 (Wide Local Excision)`. "Complete R0 resection with at least 2 cm margins in all directions is recommended" ([PMID 39409887](https://pmc.ncbi.nlm.nih.gov/articles/PMC11475700/)). In documented EMPNST cases, wide resection with 4 cm margins plus distal nerve transfers achieved recurrence-free survival at 12 months ([PMID 38000811](https://pmc.ncbi.nlm.nih.gov/articles/PMC10679999/)); en bloc resection with negative margins was used in both germline-SMARCB1 MPNST cases ([PMCID PMC12990907](https://pmc.ncbi.nlm.nih.gov/articles/PMC12990907/)).
- Completeness matters more than extent of adjuvant therapy: "Radical resection appears superior for preventing metastasis and improving prognosis compared to incomplete resection" ([PMCID PMC10248439](https://pmc.ncbi.nlm.nih.gov/articles/PMC10248439/)).
- Limb preservation with adjuvant RT "preserves functionality without compromising oncology" ([PMID 39409887](https://pmc.ncbi.nlm.nih.gov/articles/PMC11475700/)).
- **Metastasectomy** for oligometastatic disease: pulmonary segmentectomy plus adjuvant RT was used successfully in a SMARCB1-SWN patient ([PMCID PMC12990907](https://pmc.ncbi.nlm.nih.gov/articles/PMC12990907/)).

### 12.2 Radiotherapy

`NCIT:C15313 (Radiation Therapy)`; `NCIT:C15751 (External Beam Radiation Therapy)`; `NCIT:C16135 (Intensity-Modulated Radiation Therapy)`; `NCIT:C66897 (Proton Beam Radiation Therapy)`.

- Indicated for large (>5 cm), high-grade tumours and R1 resections; "RT timing (pre- vs. post-operative) does not appear to significantly impact the local control"; standard dose exceeds 50 Gy EBRT; "5-year local control was 88% in patients treated with brachytherapy and 51% in those treated with external beams" ([PMID 39409887](https://pmc.ncbi.nlm.nih.gov/articles/PMC11475700/)). Doses of 50 Gy neoadjuvant and 60 Gy adjuvant were used in reported SMARCB1-associated cases ([PMCID PMC12990907](https://pmc.ncbi.nlm.nih.gov/articles/PMC12990907/)).
- **Important caution in germline SMARCB1 carriers:** "Radiotherapy should only be considered in growing schwannomas that cannot be treated surgically" ([PMID 35361920](https://pmc.ncbi.nlm.nih.gov/articles/PMC9259735/)).

### 12.3 Chemotherapy

- **Anthracycline ± ifosfamide** is the backbone: "Most studies have used as preferred systemic chemotherapy ifosfamide in association with an anthracycline—usually doxorubicin" — `CHEBI:28748 (doxorubicin)`, `CHEBI:31522 (Doxorubicin hydrochloride)`, `CHEBI:5864 (ifosfamide)`.
- **Metastatic disease:** anthracycline-based first-line response rates 20–60%; adding ifosfamide gives no survival advantage — "median OS 8.8 months in single agent doxorubicin versus 11.5 months in doxorubicin + ifosfamide." Second-line ORR is "around 10–15%" ([PMID 39409887](https://pmc.ncbi.nlm.nih.gov/articles/PMC11475700/)). A separate guideline summary gives first-line anthracycline RR 21%, PFS 17 weeks, OS 48 weeks.
- **Adjuvant chemotherapy is not routinely recommended** by any guideline, though the Brunello data in high-risk STS including MPNST showed "median DFS 29.6 months vs. 7.8 months" and "median OS 67 months vs. 33.7 months" ([PMID 39409887](https://pmc.ncbi.nlm.nih.gov/articles/PMC11475700/)).
- Paediatric EMPNST has been treated with multi-agent regimens (vincristine/cyclophosphamide/doxorubicin/ifosfamide/etoposide) plus RT ([PMCID PMC10248439](https://pmc.ncbi.nlm.nih.gov/articles/PMC10248439/)).

### 12.4 Targeted therapy — EZH2 inhibition, and a major 2026 development

`NCIT:C156804 (EZH2 Inhibitor)`; `NCIT:C107506 (Tazemetostat)`; `NCIT:C166954 (Tazemetostat Hydrobromide)`; `CHEBI:231598 (tazemetostat)`; `CHEBI:757766 (tazemetostat hydrobromide)`.

**Rationale:** SMARCB1 loss produces unopposed EZH2 activity, making EZH2 a synthetic-lethal-style target in SMARCB1-deficient tumours.

**Evidence base:**
- Tazemetostat in INI1/SMARCB1-negative **epithelioid sarcoma** (NCT02601950): ORR **15%**, median OS **19.0 months**, 26% disease control at 32 weeks; one complete response durable to 24.4 months; median time to response 3.9 months. This supported FDA accelerated approval for metastatic/locally advanced epithelioid sarcoma ineligible for complete resection ([Gounder et al., *Lancet Oncol* 2020;21:1423; PMID 33035459](https://pubmed.ncbi.nlm.nih.gov/33035459/)).
- The full basket readout (n=129, five cohorts, 28 sites, 8 countries) reported modest activity: rhabdoid tumours ORR 9%, synovial sarcoma 0%, INI1-negative solid tumours 9%, renal medullary carcinoma 0%, poorly differentiated chordoma 6%; grade ≥3 treatment-related AEs in 10%; "No deaths due to treatment-related adverse events occurred." **No MPNST or nerve sheath tumour patients were enrolled.** The authors concluded tazemetostat "showed preliminary antitumor activity, with favorable tolerability" but underscored "the need for combination strategies when EZH2 signaling is not the sole disease driver" ([Gounder et al., *Nat Commun* 2026; PMID 41882006; PMCID PMC13396634; DOI 10.1038/s41467-026-69708-2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13396634)).

> **⚠️ Critical current status — tazemetostat has been withdrawn worldwide.** On **9 March 2026**, Ipsen "voluntarily withdraw[s] Tazverik (tazemetostat) in all indications from all Ipsen markets," including epithelioid sarcoma and follicular lymphoma, following IDMC advice based on secondary haematologic malignancies in the Phase Ib/III SYMPHONY-1 trial. As of 6 March 2026, **18/318 (5.7%)** patients on tazemetostat + lenalidomide/rituximab had developed haematologic second malignancies (mostly MDS and AML) versus none in the control arm; treatment was stopped for all SYMPHONY-1 patients ([Ipsen company announcement, 9 Mar 2026](https://live.euronext.com/en/products/equities/company-news/2026-03-09-ipsen-voluntarily-withdraws-tazverikr-tazemetostat); [Medscape](https://www.medscape.com/viewarticle/tazemetostat-pulled-market-over-secondary-cancer-risk-2026a10007bu); [Targeted Oncology](https://www.targetedonc.com/view/tazemetostat-withdrawn-from-all-trials-and-markets-due-to-safety-concerns)). **Any treatment algorithm for SMARCB1-deficient tumours written before March 2026 that recommends tazemetostat is now out of date.** This leaves EMPNST with no available SMARCB1-directed targeted agent.

**Other SWI/SNF-directed agents** — both terminated: CFT8634 (BRD9 degrader) in SMARCB1-perturbed cancers ([NCT05355753](https://clinicaltrials.gov/study/NCT05355753), terminated) and FHD-609 (BRD9 degrader) in SMARCB1-loss tumours ([NCT04965753](https://clinicaltrials.gov/study/NCT04965753), terminated).

### 12.5 Immunotherapy

Rationale: SMARCB1-deficient tumours show immune infiltration and PD-L1 positivity (47% of 30 paediatric SMARCB1-loss samples), and "Responses to immune checkpoint inhibitors have been reported in some SMARCB1-deficient diseases" ([PMCID PMC8945563](https://pmc.ncbi.nlm.nih.gov/articles/PMC8945563/)). For MPNST generally, "Only a few individual case studies have been reported" of complete response to PD-1/PD-L1 blockade in PD-L1-positive cases ([PMID 39409887](https://pmc.ncbi.nlm.nih.gov/articles/PMC11475700/)). **No EMPNST-specific immunotherapy data exist.**

### 12.6 Gene, cell and RNA-based therapy

**None.** No gene therapy, CRISPR, gene-replacement, CAR-T, stem-cell or RNA-based (ASO/siRNA/mRNA) therapy has been developed or trialled for EMPNST or for SMARCB1-deficient sarcoma. Restoring a lost chromatin-complex subunit is not currently tractable; the field targets downstream dependencies instead.

### 12.7 Pharmacogenomics

**No EMPNST- or SMARCB1-specific pharmacogenomic guidance exists.** No CPIC guideline or FDA PGx-biomarker label applies specifically. (Standard CPIC/DPYD-type considerations for the cytotoxics used are generic, not disease-specific.)

### 12.8 Supportive care and rehabilitation

- Neuropathic pain management is central, particularly in the schwannomatosis context: "drugs such as tricyclic antidepressants and gabapentinoids should be used first line," with chronic opioids discouraged ([PMID 35361920](https://pmc.ncbi.nlm.nih.gov/articles/PMC9259735/)).
- Post-resection rehabilitation, nerve transfer/reconstruction and orthotics restore function after nerve sacrifice ([PMID 38000811](https://pmc.ncbi.nlm.nih.gov/articles/PMC10679999/)).

### 12.9 Experimental treatments in trials (ClinicalTrials.gov, retrieved via the v2 API)

| NCT | Title (abbrev.) | Phase | Status | Relevance |
|---|---|---|---|---|
| [NCT04917042](https://clinicaltrials.gov/study/NCT04917042) | Tazemetostat in recurrent/refractory/metastatic **MPNST** | 2 | Active, not recruiting (n=10) | The only MPNST-specific EZH2i trial; eligibility does **not** require epithelioid histology or SMARCB1 loss. Status is now complicated by the global tazemetostat withdrawal. |
| [NCT05286801](https://clinicaltrials.gov/study/NCT05286801) | Tiragolumab + atezolizumab in **SMARCB1/SMARCA4-deficient** tumours | 1/2 | Active, not recruiting | Anti-TIGIT + anti-PD-L1 in the relevant molecular class |
| [NCT06444880](https://clinicaltrials.gov/study/NCT06444880) | Ubamatamab ± cemiplimab in MUC16-expressing **SMARCB1-deficient** malignancies | 2 | Recruiting (from Oct 2024) | MUC16×CD3 bispecific |
| [NCT05407441](https://clinicaltrials.gov/study/NCT05407441) | Tazemetostat + nivolumab/ipilimumab in INI1-negative/SMARCA4-deficient tumours | 1/2 | Active, not recruiting | EZH2i + dual checkpoint blockade combination |
| [NCT03155620](https://clinicaltrials.gov/study/NCT03155620) | NCI-COG Pediatric MATCH (genotype-directed) | 2 | Active, not recruiting | Includes a tazemetostat arm for SWI/SNF/EZH2 alterations |
| [NCT06239272](https://clinicaltrials.gov/study/NCT06239272) | NRSTS2021 risk-adapted non-rhabdomyosarcoma STS | 1/2 | Recruiting | Covers 40+ NRSTS subtypes incl. MPNST |

### 12.10 Treatment algorithm (synthesis)

1. **Biopsy with full IHC panel** (S-100, SOX10, SMARCB1/INI1, H3K27me3, keratins, melanocytic markers) → establish EMPNST.
2. **Stage** with local MRI (+ DWI/ADC) and chest CT; FDG-PET for equivocal or changing lesions.
3. **Localised disease → wide local excision aiming at R0** with ≥2 cm margins, limb-sparing where possible, with nerve reconstruction.
4. **Add radiotherapy** for size >5 cm, high grade, or R1 margins (pre- or post-operative; >50 Gy).
5. **Neoadjuvant chemo/RT** if R0 is not achievable up front.
6. **Metastatic/unresectable → anthracycline-based chemotherapy**; consider metastasectomy for oligometastatic disease.
7. **Molecularly directed options:** enrol on a SMARCB1-deficient-tumour trial — EZH2 monotherapy is no longer an option outside trials following the March 2026 withdrawal.
8. **Germline evaluation:** offer SMARCB1/NF2/LZTR1 germline testing and genetic counselling, particularly with multiple schwannomas, young age, or family history.
9. **Multidisciplinary sarcoma-centre care** throughout ([PMID 39409887](https://pmc.ncbi.nlm.nih.gov/articles/PMC11475700/)).

---

## 13. Prevention

### Primary prevention

**Not possible for sporadic EMPNST** — the initiating event is a somatic mutation with no identified modifiable cause. The one actionable measure is **avoidance of therapeutic irradiation in people with germline SMARCB1 variants**: "Radiotherapy is likely to increase the risk of malignant transformation in people with schwannomatosis. Radiotherapy should only be considered in growing schwannomas that cannot be treated surgically" ([PMID 35361920](https://pmc.ncbi.nlm.nih.gov/articles/PMC9259735/)).

### Secondary prevention (early detection)

- **In germline SMARCB1 carriers:** baseline "brain and spine MRI, and whole-body MRI" is recommended ([PMID 35361920](https://pmc.ncbi.nlm.nih.gov/articles/PMC9259735/)). GeneReviews recommends "surveillance with brain/spine MRI every 2-3 years starting at age 12" for LZTR1-/SMARCB1-related schwannomatosis ([PMID 29517885](https://www.ncbi.nlm.nih.gov/books/NBK487394/)).
- **Trigger for malignancy work-up:** "A changing tumour, in someone with SMARCB1 germline pathogenic variant, especially one causing functional impairment, should prompt exclusion of malignant transformation" ([PMID 35361920](https://pmc.ncbi.nlm.nih.gov/articles/PMC9259735/)). Echoed clinically: "MPNST should be suspected in anyone with rapidly growing tumours and/or functional loss especially with SMARCB1-related schwannomatosis," with FDG-PET considered in addition to MRI for symptomatic, rapidly changing lesions in SMARCB1-SWN "due to the increased risk of MPNST."
- *Note the internal tension:* ERN GENTURIS advises against PET for routine schwannoma surveillance while endorsing it for suspicious lesions — the distinction is surveillance versus characterisation.
- **No population-based screening programme exists or is warranted** for EMPNST.

### Tertiary prevention

Margin-negative resection, adjuvant radiotherapy for high-risk features, and structured post-treatment surveillance for local recurrence and pulmonary metastasis. I did not retrieve an EMPNST-specific surveillance interval recommendation; sarcoma-standard imaging follow-up applies.

### Genetic screening and counselling

- **Cascade testing** of first-degree relatives is appropriate once a germline SMARCB1 pathogenic variant is identified (autosomal dominant, essentially complete penetrance for schwannomatosis in SMARCB1-SWN — [PMID 40794298](https://pmc.ncbi.nlm.nih.gov/articles/PMC12343709/)).
- **Reproductive counselling** must address the variant-class issue specifically: a parent's hypomorphic SMARCB1 variant causing adult schwannomatosis can transmit and present in the child as a lethal infant rhabdoid tumour — documented in four families where "the parent who carried the SMARCB1 PV had schwannomatosis whereas their offspring had MRT" ([PMID 40794298](https://pmc.ncbi.nlm.nih.gov/articles/PMC12343709/)). This is a counselling point of real consequence.
- **Prenatal/PGT:** technically available for a known familial variant; I found no EMPNST-specific or SMARCB1-SWN-specific guideline statement on PGT, so this is noted as an option rather than a recommendation.

### Immunization, behavioural, public health and environmental interventions

**Not applicable** — EMPNST has no infectious, behavioural, or environmental aetiology amenable to vaccination, health education, sanitation, vector control or exposure reduction. No prophylactic medication exists.

---

## 14. Other Species / Natural Disease

**There is no reported naturally occurring epithelioid MPNST in any non-human species.** What exists is comparative data on nerve sheath tumours and on SMARCB1 orthologues.

### Taxonomy and orthologous genes

- Human **SMARCB1**: NCBI Gene ID **6598** (`HGNC:11103`), 22q11.23 ([NCBI Datasets gene API](https://api.ncbi.nlm.nih.gov/datasets/v2alpha/gene/symbol/SMARCB1/taxon/human)). *I did not retrieve orthologue Gene IDs for mouse, rat, dog or zebrafish in this session and therefore do not state them.* Functional mouse orthologue work (Smarcb1) is cited below.
- **Bos taurus** (taurine cattle), NCBI Taxon **9913** — the one species with a defined hereditary nerve sheath tumour syndrome ([OMIA:001963-9913](https://omia.org/OMIA001963/9913/)).

### Natural disease in other species

**Bovine schwannomatosis / peripheral nerve sheath tumours** — `MONDO:1010953 (schwannomatosis, cattle)`; parent `MONDO:1010217 (schwannomatosis, non-human animal)`.

From OMIA ([OMIA:001963-9913](https://omia.org/OMIA001963/9913/)):
- Species: *Bos taurus*, NCBI taxon 9913; breed documented: **Holstein** (black and white)
- Inheritance: **multifactorial**; single-gene basis unknown
- Candidate region: **BTA27 near 20.9 Mb (UMD3 assembly)**
- Key reference: Grossi et al. (2014), GWAS in Danish Holstein cattle, 28 affected vs 28 unaffected, BovineSNP50 BeadChip, 40,962 informative SNPs ([Grossi et al., *Acta Vet Scand* 2014;56:85; PMCID PMC4269924](https://actavetscand.biomedcentral.com/articles/10.1186/s13028-014-0085-8))

Clinical/pathologic profile: bovine PNSTs are "among the three most common neoplasms in cattle," usually clinically silent and found at slaughter in older cows, with involvement of "the brachial nerve plexus (21), intercostal nerves (21), mediastinal nerves (16), the heart (9), spinal nerve roots (2), and in lymph nodes (1)." The "gross and histological characteristics of bovine PNSTs are comparable to PNSTs in humans (schwannomatosis)."

> **Note:** the bovine syndrome is a **schwannomatosis analogue, not an EMPNST analogue** — the candidate locus is on BTA27, not a SMARCB1 orthologue region, and the tumours are benign. Comparative value is for the predisposition phenotype, not for the malignant epithelioid variant.

### Canine MPNST — a spontaneous comparative model

A 2026 study established that human MPNST molecular subgroups are conserved in dogs. RNA-seq of 20 laser-capture-microdissected canine MPNSTs identified two clusters: C1 (≈ human G2) with "non-canonical WNT pathway, Schwann cell–like features and marked macrophage infiltration," and C2 (≈ human G1) with "SHH pathway activation." Relevantly, C2 showed "significantly higher expression of S100B, SMARCB1 and EGFR, suggesting more precursor-like cell characteristics." The authors argue dogs "offer a unique opportunity to assess novel anti-cancer treatments in naturally occurring disease contexts" ([Ech-Cherif et al., *Neoplasia* 2026;101368; PMID 42732649; PMCID PMC13587806; DOI 10.1016/j.neo.2026.101368](https://pmc.ncbi.nlm.nih.gov/articles/PMC13587806/)). **These are conventional canine MPNSTs; no canine epithelioid MPNST with SMARCB1 loss has been reported.**

### Comparative pathology and evolutionary conservation

SMARCB1 is a core, deeply conserved subunit of the SWI/SNF complex (the yeast orthologue SNF5/Snr1 gives the gene its alias set). The functional conservation is demonstrated by the fact that mouse Smarcb1 inactivation recapitulates the human tumour spectrum in a developmental-timing-dependent way (§15). I did not retrieve HomoloGene/OrthoMCL/Alliance records in this session and so do not quote conservation statistics.

### Transmission

**No zoonotic potential and no cross-species transmissibility** — EMPNST is a non-transmissible somatic-genetic neoplasm.

---

## 15. Model Organisms

> **Headline limitation: there is no animal or cellular model of epithelioid MPNST specifically.** Every model below is a model of SMARCB1 loss or of conventional MPNST, used as a proxy.

### Genetically engineered mouse models (mammalian, in vivo)

The definitive study is Vitte et al. ([*Nat Commun* 2017;8:300; PMID 28824165; DOI 10.1038/s41467-017-00346-5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5563506/)):

| Cre line | Timing / lineage | Genotype | Phenotype |
|---|---|---|---|
| P0-CreB / P0-CreC | E9.5, neural crest cells | `Smarcb1^flox/flox` | ~65% develop aggressive **rhabdoid tumours**, "median survival of 3.2 months"; olfactory nerves 91%, trigeminal nerves 51%, meninges 14% |
| DHH-Cre | E12.5, Schwann cell precursors | `Smarcb1^flox/flox` | Progressive hindlimb paralysis; "no tumors were found in cranial nerves, peripheral nerves, or dorsal root ganglions" |
| mGFAP-Cre | E13.5, immature Schwann cells/astrocytes | `Smarcb1^flox/flox` | Neurological deficits, **no tumours** |
| mGFAP-Cre | E13.5 | `Smarcb1^flox/flox; Nf2^flox/flox` | **Schwannomas** — the first mouse model with the same gene mutations as human schwannomatosis |
| P0-CreC | E9.5 | `Nf2^flox/flox` | Schwannoma control model |

Key conclusions: "Smarcb1 loss in early NC is necessary to initiate tumorigenesis" for rhabdoid tumours, while for schwannomas "biallelic loss of Smarcb1 loss is dispensable and Nf2 loss is necessary."

- **Model type:** conditional (floxed) knockout, lineage- and stage-restricted by Cre driver.
- **Phenotype recapitulation:** excellent for rhabdoid tumour and for schwannoma in the SMARCB1+NF2 setting; it directly validates the four-hit/three-step human model.
- **Limitations:** **no mouse develops EMPNST.** The models capture either the benign precursor (schwannoma) or the extreme malignant end (rhabdoid tumour), but not the malignant epithelioid nerve sheath phenotype. They also use complete LoF alleles rather than the hypomorphic variants typical of human SMARCB1-related schwannomatosis.

A conference report also describes "conditional inactivation of SMARCB1 in P0 permissive mouse cells generates rhabdoid tumors in the peripheral nervous system and in the brain" ([*Neuro-Oncology* 2015;17(suppl 3):iii31, abstract PM-02](https://academic.oup.com/neuro-oncology/article-abstract/17/suppl_3/iii31/1042170)).

### MPNST patient-derived models

A precision-medicine platform generated "six PDOX mouse models and three cell lines" from six tumours clinically diagnosed as MPNST, with three matched in vitro–in vivo pairs. Only two were confirmed classic MPNSTs; the rest were reclassified (melanoma, NTRK-rearranged spindle cell neoplasm, unclassifiable, atypical MPNST with active PRC2). **Epithelioid MPNST was not among the entities characterised**, and SMARCB1 status was not reported, though one tumour carried "a truncating mutation in *SMARCA4* (in one allele)" ([Ferrer et al./Serra group, *Mol Oncol* 2023; PMID 37798904; PMCID PMC10994238; DOI 10.1002/1878-0261.13534](https://pmc.ncbi.nlm.nih.gov/articles/PMC10994238/)). This paper's main lesson is cautionary: a substantial fraction of tumours called "MPNST" clinically are something else on molecular review.

### In vitro / cellular models of SMARCB1 loss

INI1-deficient PDX models with matched cell lines have been established and characterised "genomically, epigenomically, transcriptomically, and histologically, with confirmation of homozygous SMARCB1 deletion" — but these derive from epithelioid sarcoma and rhabdoid tumour, not EMPNST. Epigenetic-combination work in SMARCB1-deficient sarcoma uses these systems ([biorxiv preprints on PGBD5-dependent DNA damage and on overcoming EZH2i resistance; see PMCID PMC12520684](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12520684/)).

### Induced, invertebrate and other models

- **Induced models** (drug/surgical/environmental): none for EMPNST.
- **Invertebrate models** (*Drosophila* Snr1, *C. elegans*): the SWI/SNF orthologues are studied for chromatin biology but **no EMPNST model exists**.
- **Zebrafish, rat, organoid, iPSC models:** none identified for EMPNST.

### Research applications and gaps

Available models support study of: SWI/SNF–PRC2 antagonism, EZH2-inhibitor pharmacology and resistance, developmental-timing determinants of SMARCB1-driven tumour type, and schwannoma formation genetics. **They do not support** study of the epithelioid phenotype itself, of 2q35/XRCC5 gain, of why EMPNST retains S-100/SOX10 and H3K27me3, or of why EMPNST behaves less aggressively than conventional MPNST. **Building an EMPNST-faithful model is an open gap.**

### Resources

MGI (mouse), OMIA (`OMIA:001963` schwannomatosis), Cellosaurus/ATCC (SMARCB1-deficient lines), IMSR/EMMA/MMRRC (for the floxed Smarcb1 and Nf2 alleles and the P0-Cre/DHH-Cre/mGFAP-Cre drivers described above).

---

## Summary of Ontology Term Suggestions

| Domain | Terms |
|---|---|
| **Disease (MONDO)** | `MONDO:0004540 (epithelioid malignant peripheral nerve sheath tumor)`; `MONDO:0017827 (malignant peripheral nerve sheath tumor)`; `MONDO:0008075 (schwannomatosis)`; `MONDO:0024517 (SMARCB1-related schwannomatosis)`; `MONDO:0007039 (NF2-related schwannomatosis)`; `MONDO:0014299 (LZTR1-related schwannomatosis)`; `MONDO:1030016 (22q-related schwannomatosis)`; `MONDO:0859764 (mosaic NF2-related schwannomatosis)`; `MONDO:0859765 (mosaic schwannomatosis)`; `MONDO:1060263 (SMARCB1-related tumor predisposition)`; `MONDO:0012252 (rhabdoid tumor predisposition syndrome 1)`; `MONDO:0013224 (rhabdoid tumor predisposition syndrome 2)`; `MONDO:0016473 (familial rhabdoid tumor)`; `MONDO:0020560 (atypical teratoid rhabdoid tumor)`; `MONDO:1010217 (schwannomatosis, non-human animal)`; `MONDO:1010953 (schwannomatosis, cattle)` |
| **Phenotype (HPO)** | `HP:0100697 (Malignant peripheral nerve sheath tumor)`; `HP:0100008 (Schwannoma)`; `HP:0001067 (Neurofibroma)`; `HP:0030448 (Soft tissue sarcoma)`; `HP:0100242 (Sarcoma)`; `HP:0001482 (Subcutaneous nodule)` |
| **Gene (HGNC)** | `HGNC:11103 (SMARCB1)` |
| **Biological process / component (GO)** | `GO:0016514 (SWI/SNF complex)`; `GO:0070603 (SWI/SNF superfamily-type complex)`; `GO:0006338 (chromatin remodeling)`; `GO:0140658 (ATP-dependent chromatin remodeler activity)`; `GO:0140751 (histone octamer slider activity)`; `GO:0045815 (transcription initiation-coupled chromatin remodeling)` |
| **Cell type (CL)** | `CL:0002573 (Schwann cell)`; `CL:0002375 (Schwann cell precursor)`; `CL:0000218 (myelinating Schwann cell)`; `CL:0002376 (non-myelinating Schwann cell)` |
| **Anatomy (UBERON)** | `UBERON:0000010 (peripheral nervous system)`; `UBERON:0001021 (nerve)`; `UBERON:0002072 (hypodermis)`; `UBERON:0002190 (subcutaneous adipose tissue)`; `UBERON:0011818 (superficial fascia)`; `UBERON:0002199 (integument)` |
| **Chemicals (CHEBI)** | `CHEBI:28748 (doxorubicin)`; `CHEBI:31522 (Doxorubicin hydrochloride)`; `CHEBI:5864 (ifosfamide)`; `CHEBI:231598 (tazemetostat)`; `CHEBI:757766 (tazemetostat hydrobromide)` |
| **Interventions (NCIT)** | `NCIT:C94441 (Wide Local Excision)`; `NCIT:C15313 (Radiation Therapy)`; `NCIT:C15751 (External Beam Radiation Therapy)`; `NCIT:C16135 (Intensity-Modulated Radiation Therapy)`; `NCIT:C66897 (Proton Beam Radiation Therapy)`; `NCIT:C156804 (EZH2 Inhibitor)`; `NCIT:C107506 (Tazemetostat)`; `NCIT:C166954 (Tazemetostat Hydrobromide)` |
| **Disease (NCIT)** | `NCIT:C6561 (Epithelioid Malignant Peripheral Nerve Sheath Tumor)`; `NCIT:C172625 (Epithelioid Malignant Peripheral Nerve Sheath Tumor of the Skin)`; `NCIT:C162724 (Recurrent Epithelioid Malignant Peripheral Nerve Sheath Tumor)`; `NCIT:C162725 (Refractory Epithelioid Malignant Peripheral Nerve Sheath Tumor)` |
| **Taxon** | `NCBITaxon:9913 (Bos taurus)` |

---

## Explicit Evidence Gaps

The following were searched for and **not found**; they should be recorded as absent rather than inferred:

1. EMPNST-specific incidence/prevalence from any population registry (SEER included).
2. EMPNST-specific 5-year or 10-year survival rates.
3. Any quality-of-life instrument data (EQ-5D, SF-36, PROMIS) in EMPNST.
4. Transcriptomic, proteomic, metabolomic, lipidomic, single-cell or spatial datasets for EMPNST.
5. Functional genomics (CRISPR/RNAi) screens in EMPNST models.
6. Any animal or cell-line model of EMPNST (as distinct from SMARCB1-deficient rhabdoid/epithelioid sarcoma or conventional MPNST models).
7. Any prospective clinical trial enrolling EMPNST as a defined cohort.
8. Lifestyle, dietary, occupational or toxicological risk-factor studies.
9. Protective genetic or environmental factors.
10. Demonstrated functional consequence of the 2q35/XRCC5 gain found in 59% of EMPNSTs.
11. Ancestry- or geography-specific epidemiology.
12. OMIM number for rhabdoid tumour predisposition syndrome 1 (not retrieved in this session).
13. Direct verification of ICD-O code 9542/3 from a parseable primary ICD-O-3 table.

---

## Principal Sources

**Defining clinicopathologic series**
- Richman LP, Michaels PD, Nief C, Jo VY, Hariri DJ, Nielsen GP, Dong F, Mazzola E, Hornick JL, Schaefer IM. Defining Prognostic Markers and Clinical Outcomes in Epithelioid Malignant Peripheral Nerve Sheath Tumor. *Mod Pathol*. 2026;39(5):100993. PMID 41881192. DOI 10.1016/j.modpat.2026.100993. https://pubmed.ncbi.nlm.nih.gov/41881192/
- Jo VY, Fletcher CDM. Epithelioid malignant peripheral nerve sheath tumor: clinicopathologic analysis of 63 cases. *Am J Surg Pathol*. 2015;39(5):673-682. PMID 25602794. DOI 10.1097/PAS.0000000000000379. https://pubmed.ncbi.nlm.nih.gov/25602794/
- Jo VY, Fletcher CDM. SMARCB1/INI1 Loss in Epithelioid Schwannoma. *Am J Surg Pathol*. 2017. PMID 28368924. DOI 10.1097/PAS.0000000000000849. https://www.ovid.com/jnls/ajsp/abstract/10.1097/pas.0000000000000849~smarcb1ini1-loss-in-epithelioid-schwannoma-a

**Diagnostic markers**
- Prieto-Granada CN, Wiesner T, Messina JL, Jungbluth AA, Chi P, Antonescu CR. Loss of H3K27me3 Expression Is a Highly Sensitive Marker for Sporadic and Radiation-induced MPNST. *Am J Surg Pathol*. 2016;40(4):479-489. PMID 26645727. https://pubmed.ncbi.nlm.nih.gov/26645727/
- Lyskjær I, Lindsay D, Tirabosco R, et al. H3K27me3 expression and methylation status in histological variants of malignant peripheral nerve sheath tumours. *J Pathol*. 2020;252(2):151-164. PMID 32666581. DOI 10.1002/path.5507. https://pmc.ncbi.nlm.nih.gov/articles/PMC8432159/
- Koelsche C, Schrimpf D, Stichel D, et al. Sarcoma classification by DNA methylation profiling. *Nat Commun*. 2021;12:498. PMID 33479225. https://pmc.ncbi.nlm.nih.gov/articles/PMC7819999/
- Mito JK, et al. SOX10/keratin dual-color immunohistochemistry. *Cancer Cytopathol*. 2018. PMID 29385322. https://acsjournals.onlinelibrary.wiley.com/doi/full/10.1002/cncy.21960

**Germline SMARCB1 / mechanism**
- Kehrer-Sawatzki H, Cooper DN. SMARCB1-related schwannomatosis and other SMARCB1-associated phenotypes. *Fam Cancer*. 2025;24:64. PMID 40794298. PMCID PMC12343709. DOI 10.1007/s10689-025-00486-4. https://pmc.ncbi.nlm.nih.gov/articles/PMC12343709/
- Vitte J, et al. Timing of Smarcb1 and Nf2 inactivation determines schwannoma versus rhabdoid tumor development. *Nat Commun*. 2017;8:300. PMID 28824165. https://pmc.ncbi.nlm.nih.gov/articles/PMC5563506/
- Carter JM, O'Hara C, Dundas G, et al. Epithelioid MPNST arising in a schwannoma, in "neuroblastoma-like" schwannomatosis with a novel germline SMARCB1 mutation. *Am J Surg Pathol*. 2012;36(1):154-160. PMID 22082606. https://pubmed.ncbi.nlm.nih.gov/22082606/
- Dhamija R, Plotkin S, Gomes A, Babovic-Vuksanovic D. LZTR1- and SMARCB1-Related Schwannomatosis. *GeneReviews*. Updated 2025. PMID 29517885. https://www.ncbi.nlm.nih.gov/books/NBK487394/

**Clinical management / guidelines**
- Seres R, Hameed H, McCabe MG, Russell D, Lee ATJ. The Multimodality Management of Malignant Peripheral Nerve Sheath Tumours. *Cancers*. 2024;16(19):3266. PMID 39409887. https://pmc.ncbi.nlm.nih.gov/articles/PMC11475700/
- Evans DG, et al. ERN GENTURIS clinical practice guidelines … schwannomatosis. *Eur J Hum Genet*. 2022;30(7):812-817. PMID 35361920. https://pmc.ncbi.nlm.nih.gov/articles/PMC9259735/
- Porche K, Hayford KM, Gui C, Suppiah S, Spinner RJ. MPNSTs in schwannomatosis: a case series. *J Neurosurg*. 2026. PMID 41237389. https://pubmed.ncbi.nlm.nih.gov/41237389/
- Khalilullah T, Yang X, Yao J, et al. MPNSTs arising in SMARCB1-associated schwannomatosis: illustrative cases. *J Neurosurg Case Lessons*. 2026;11(11):CASE25610. PMID 41871414. https://pmc.ncbi.nlm.nih.gov/articles/PMC12990907/

**Therapeutics**
- Gounder M, Schöffski P, et al. Tazemetostat in advanced epithelioid sarcoma with loss of INI1/SMARCB1: phase 2 basket study. *Lancet Oncol*. 2020;21(11):1423-1432. PMID 33035459. https://pubmed.ncbi.nlm.nih.gov/33035459/
- Gounder M, et al. Tazemetostat in solid tumors harboring SWI/SNF alterations: a phase II basket study. *Nat Commun*. 2026. PMID 41882006. PMCID PMC13396634. https://pmc.ncbi.nlm.nih.gov/articles/PMC13396634
- Ipsen. Voluntary withdrawal of Tazverik (tazemetostat), 9 March 2026. https://live.euronext.com/en/products/equities/company-news/2026-03-09-ipsen-voluntarily-withdraws-tazverikr-tazemetostat
- Ngo C, Postel-Vinay S. Immunotherapy for SMARCB1-Deficient Sarcomas. *Biomedicines*. 2022;10(3):650. PMCID PMC8945563. https://pmc.ncbi.nlm.nih.gov/articles/PMC8945563/

**Case-level EMPNST**
- Qi J, et al. A sporadic pediatric spinal dumbbell-shaped EMPNST with a novel germline SMARCB1 mutation. *Front Neurol*. 2023;14:1178651. PMID 37305741. https://pmc.ncbi.nlm.nih.gov/articles/PMC10248439/
- Acharya AM, Bhat AK, Pai GM, Bansal E. EMPNST of the ulnar nerve around the elbow. *BMJ Case Rep*. 2023;16(11):e256900. PMID 38000811. https://pmc.ncbi.nlm.nih.gov/articles/PMC10679999/

**Comparative / veterinary**
- Ech-Cherif H, Bancroft S, Fuchs D, et al. Molecular subgroups of human MPNST are conserved in canines. *Neoplasia*. 2026;101368. PMID 42732649. https://pmc.ncbi.nlm.nih.gov/articles/PMC13587806/
- Grossi et al. A hereditary disposition for bovine peripheral nerve sheath tumors in Danish Holstein cattle. *Acta Vet Scand*. 2014;56:85. https://actavetscand.biomedcentral.com/articles/10.1186/s13028-014-0085-8
- OMIA:001963-9913, Schwannomatosis in *Bos taurus*. https://omia.org/OMIA001963/9913/

**Databases queried directly**
- EBI Ontology Lookup Service (OLS4) — MONDO, NCIT, HPO, CL, UBERON, GO, ChEBI. https://www.ebi.ac.uk/ols4/
- HGNC REST. https://rest.genenames.org/fetch/symbol/SMARCB1
- NCBI Datasets Gene API; NCBI E-utilities (ClinVar count). https://eutils.ncbi.nlm.nih.gov/
- gnomAD GraphQL API (SMARCB1 constraint). https://gnomad.broadinstitute.org/
- Orphadata rd-cross-referencing API (ORPHA:3148). https://api.orphadata.com/rd-cross-referencing/orphacodes/3148?lang=en
- ClinicalTrials.gov API v2. https://clinicaltrials.gov/
- Europe PMC REST API. https://www.ebi.ac.uk/europepmc/webservices/rest/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 56 |
| Resolved | 56 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 82 |
| Quoted claims found in source | 26 |
| Quoted claims **not** found in source | 56 |
| Quoted claims with nothing to check against | 3 |
| References weighed for topical relevance | 56 |
| On topic | 31 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

54 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:41820009` *(abstract only)*: "Mutations in *NF1*, *CDKN2A*/*CDKN2B*, or PRC2 are uncommon in this subtype"
  - Text part not found as substring: 'Mutations in *NF1*, *CDKN2A*/*CDKN2B*, or PRC2 are uncommon in this subtype' (note: only abstract available for PMID:41820009, full text may contain this excerpt)
- `DOI:10.4132/jptm.2026.01.09` *(abstract only)*: "Mutations in *NF1*, *CDKN2A*/*CDKN2B*, or PRC2 are uncommon in this subtype"
  - Text part not found as substring: 'Mutations in *NF1*, *CDKN2A*/*CDKN2B*, or PRC2 are uncommon in this subtype' (note: only abstract available for DOI:10.4132/jptm.2026.01.09, full text may contain this excerpt)
- `PMC:PMC13144765` *(abstract only)*: "Mutations in *NF1*, *CDKN2A*/*CDKN2B*, or PRC2 are uncommon in this subtype"
  - Text part not found as substring: 'Mutations in *NF1*, *CDKN2A*/*CDKN2B*, or PRC2 are uncommon in this subtype' (note: only abstract available for PMID:41820009, full text may contain this excerpt)
- `PMID:35361920` *(abstract only)*: "Radiotherapy is likely to increase the risk of malignant transformation in people with schwannomatosis"
  - closest text in source: "Malignant-Peripheral-Nerve-Sheath-Tumour-MPNST should be suspected in anyone with rapidly growing tumours and/or functional loss especially with SMARCB1-related schwannomatosis"
- `PMC:PMC9259735` *(abstract only)*: "Radiotherapy is likely to increase the risk of malignant transformation in people with schwannomatosis"
  - closest text in source: "Malignant-Peripheral-Nerve-Sheath-Tumour-MPNST should be suspected in anyone with rapidly growing tumours and/or functional loss especially with SMARCB1-related schwannomatosis"
- `PMID:40794298` *(abstract only)*: "a deletion of the 22q region encompassing the LZTR1/SMARCB1/NF2 genes"
  - closest text in source: "However, the loss of the wild-type SMARCB1 allele is insufficient for schwannoma growth which appears to be dependent upon concomitant somatic NF2 PVs in patients with SMARCB1-related schwannomatosis according to the four-hit/three-step model of tumorigenesis"
- `PMC:PMC12343709` *(abstract only)*: "a deletion of the 22q region encompassing the LZTR1/SMARCB1/NF2 genes"
  - closest text in source: "However, the loss of the wild-type SMARCB1 allele is insufficient for schwannoma growth which appears to be dependent upon concomitant somatic NF2 PVs in patients with SMARCB1-related schwannomatosis according to the four-hit/three-step model of tumorigenesis"
- `PMID:41820009` *(abstract only)*: "are uncommon in this subtype"
  - Text part not found as substring: 'are uncommon in this subtype' (note: only abstract available for PMID:41820009, full text may contain this excerpt)
- `PMC:PMC13144765` *(abstract only)*: "are uncommon in this subtype"
  - Text part not found as substring: 'are uncommon in this subtype' (note: only abstract available for PMID:41820009, full text may contain this excerpt)
- `PMC:PMC13510317` *(abstract only)*: "SMARCB1 loss leads to the unopposed, constitutive, oncogenic activation of EZH2"
  - closest text in source: "Loss of nuclear expression of SMARCB1 protein occurs in the vast majority of cases"
- `PMID:41820009` *(abstract only)*: "Mutations in *NF1*, *CDKN2A*/*CDKN2B*, or PRC2 are uncommon in this subtype"
  - Text part not found as substring: 'Mutations in *NF1*, *CDKN2A*/*CDKN2B*, or PRC2 are uncommon in this subtype' (note: only abstract available for PMID:41820009, full text may contain this excerpt)
- `PMC:PMC13144765` *(abstract only)*: "Mutations in *NF1*, *CDKN2A*/*CDKN2B*, or PRC2 are uncommon in this subtype"
  - Text part not found as substring: 'Mutations in *NF1*, *CDKN2A*/*CDKN2B*, or PRC2 are uncommon in this subtype' (note: only abstract available for PMID:41820009, full text may contain this excerpt)
- `PMID:28824165`: "biallelic loss of Smarcb1 … is dispensable and Nf2 loss is necessary"
  - closest text in source: "The mGFAP-Cre;Smarcb1 flox/flox ;Nf2 flox/flox mouse model demonstrates that biallelic loss of Smarcb1 loss is dispensable and Nf2 loss is necessary for schwannoma development41, as in mGFAP-Cre;Nf2 flox/flox mice"
- `DOI:10.1038/s41467-017-00346-5` *(abstract only)*: "biallelic loss of Smarcb1 … is dispensable and Nf2 loss is necessary"
  - closest text in source: "Smarcb1 loss in early neural crest was necessary to initiate tumorigenesis in the cranial nerves and meninges with typical histological features and molecular profiles of human rhabdoid tumors"
- `PMC:PMC5563506`: "biallelic loss of Smarcb1 … is dispensable and Nf2 loss is necessary"
  - closest text in source: "The mGFAP-Cre;Smarcb1 flox/flox ;Nf2 flox/flox mouse model demonstrates that biallelic loss of Smarcb1 loss is dispensable and Nf2 loss is necessary for schwannoma development41, as in mGFAP-Cre;Nf2 flox/flox mice"
- `DOI:10.3390/biomedicines10030650` *(abstract only)*: "47% of samples were positive for PD-L1 expression"
  - Text part not found as substring: '47% of samples were positive for PD-L1 expression' (note: only abstract available for DOI:10.3390/biomedicines10030650, full text may contain this excerpt)
- `PMC:PMC8945563` *(abstract only)*: "47% of samples were positive for PD-L1 expression"
  - Text part not found as substring: '47% of samples were positive for PD-L1 expression' (note: only abstract available for PMID:35327458, full text may contain this excerpt)
- `PMID:38000811` *(abstract only)*: "approximately 5% of all cases"
  - Text part not found as substring: 'approximately 5% of all cases' (note: only abstract available for PMID:38000811, full text may contain this excerpt)
- `PMC:PMC10679999` *(abstract only)*: "approximately 5% of all cases"
  - Text part not found as substring: 'approximately 5% of all cases' (note: only abstract available for PMID:38000811, full text may contain this excerpt)
- `PMID:40794298` *(abstract only)*: "8.4–18.4 times less frequent than NF2-related SWN"
  - closest text in source: "However, the loss of the wild-type SMARCB1 allele is insufficient for schwannoma growth which appears to be dependent upon concomitant somatic NF2 PVs in patients with SMARCB1-related schwannomatosis according to the four-hit/three-step model of tumorigenesis"
- `PMC:PMC12343709` *(abstract only)*: "8.4–18.4 times less frequent than NF2-related SWN"
  - closest text in source: "However, the loss of the wild-type SMARCB1 allele is insufficient for schwannoma growth which appears to be dependent upon concomitant somatic NF2 PVs in patients with SMARCB1-related schwannomatosis according to the four-hit/three-step model of tumorigenesis"
- `PMID:29517885` *(abstract only)*: "Autosomal dominant inheritance with reduced penetrance; approximately 30% of LZTR1 cases involve de novo variants"
  - closest text in source: "GENETIC COUNSELING: LZTR1- and SMARCB1-related schwannomatosis are inherited in an autosomal dominant manner with reduced penetrance"
- `PMID:40794298` *(abstract only)*: "since diagnosis typically occurs after age 30"
  - closest text in source: "RTPS1 is characterized by the occurrence of highly malignant atypical teratoid rhabdoid tumours (AT/RT) affecting mostly infants, whereas SMARCB1-related schwannomatosis is generally diagnosed after the age of 30 and is characterized by benign schwannomas"
- `PMC:PMC12343709` *(abstract only)*: "since diagnosis typically occurs after age 30"
  - closest text in source: "RTPS1 is characterized by the occurrence of highly malignant atypical teratoid rhabdoid tumours (AT/RT) affecting mostly infants, whereas SMARCB1-related schwannomatosis is generally diagnosed after the age of 30 and is characterized by benign schwannomas"
- `PMID:40794298` *(abstract only)*: "the parent who carried the SMARCB1 PV had schwannomatosis whereas their offspring had MRT"
  - closest text in source: "RTPS1 is characterized by the occurrence of highly malignant atypical teratoid rhabdoid tumours (AT/RT) affecting mostly infants, whereas SMARCB1-related schwannomatosis is generally diagnosed after the age of 30 and is characterized by benign schwannomas"
- `PMC:PMC12343709` *(abstract only)*: "the parent who carried the SMARCB1 PV had schwannomatosis whereas their offspring had MRT"
  - closest text in source: "RTPS1 is characterized by the occurrence of highly malignant atypical teratoid rhabdoid tumours (AT/RT) affecting mostly infants, whereas SMARCB1-related schwannomatosis is generally diagnosed after the age of 30 and is characterized by benign schwannomas"
- `PMID:40794298` *(abstract only)*: "expected but not systematically quantified"
  - Text part not found as substring: 'expected but not systematically quantified' (note: only abstract available for PMID:40794298, full text may contain this excerpt)
- `PMC:PMC12343709` *(abstract only)*: "expected but not systematically quantified"
  - Text part not found as substring: 'expected but not systematically quantified' (note: only abstract available for PMID:40794298, full text may contain this excerpt)
- `DOI:10.1093/ajcp/aqaa223` *(abstract only)*: "plump, epithelioid cells with abundant eosinophilic cytoplasm"
  - closest text in source: "Results Evaluation of FNA (n = 4), effusion (n = 4), and TP (n = 3) in nine adult and two pediatric patients demonstrated cellular samples (n = 11), epithelioid cells with rhabdoid morphology (n = 9), eccentrically located nuclei with prominent nucleoli (n = 7), and cytoplasmic bodies (n = 4); two patients were diagnosed on FNA with cell block"
- `PMID:35361920` *(abstract only)*: "PET scanning should not be used for diagnosis or surveillance of schwannomas"
  - closest text in source: "Craniospinal MRI is generally recommended from symptomatic diagnosis or from age 12-14 if molecularly confirmed in asymptomatic individuals whose relative has schwannomas"
- `PMC:PMC9259735` *(abstract only)*: "PET scanning should not be used for diagnosis or surveillance of schwannomas"
  - closest text in source: "Craniospinal MRI is generally recommended from symptomatic diagnosis or from age 12-14 if molecularly confirmed in asymptomatic individuals whose relative has schwannomas"
- `PMC:PMC12990907` *(abstract only)*: "Germline testing and genetic counseling are advisable, especially in patients with multiple schwannomas or a family history suggestive of a hereditary predisposition, given the potential association with SMARCB1 mutations"
  - closest text in source: "BACKGROUND: Schwannomatosis is a rare tumor predisposition syndrome characterized by benign peripheral nerve sheath tumors in the absence of bilateral vestibular schwannomas"
- `PMC:PMC9259735` *(abstract only)*: "Current targeted panel testing for people with schwannomas normally includes sequencing of NF2, SMARCB1 and LZTR1"
  - closest text in source: "Two definitive genes (SMARCB1/LZTR1) have been identified on chromosome 22q centromeric to NF2 that cause schwannoma development by a 3-event, 4-hit mechanism leading to complete inactivation of each gene plus NF2"
- `PMID:39409887` *(abstract only)*: "Complete R0 resection with at least 2 cm margins in all directions is recommended"
  - Text part not found as substring: 'Complete R0 resection with at least 2 cm margins in all directions is recommended' (note: only abstract available for PMID:39409887, full text may contain this excerpt)
- `PMC:PMC11475700` *(abstract only)*: "Complete R0 resection with at least 2 cm margins in all directions is recommended"
  - Text part not found as substring: 'Complete R0 resection with at least 2 cm margins in all directions is recommended' (note: only abstract available for PMID:39409887, full text may contain this excerpt)
- `PMC:PMC10248439` *(abstract only)*: "Radical resection appears superior for preventing metastasis and improving prognosis compared to incomplete resection"
  - closest text in source: "Two patients who underwent partial resection had metastases after surgery, while one of the five patients who underwent complete surgical resection alone had no distant metastases and a good prognosis, indicating that radical resection is more likely to be effective in inhibiting distant metastasis and improving the prognosis."
- `PMID:39409887` *(abstract only)*: "preserves functionality without compromising oncology"
  - Text part not found as substring: 'preserves functionality without compromising oncology' (note: only abstract available for PMID:39409887, full text may contain this excerpt)
- `PMC:PMC11475700` *(abstract only)*: "preserves functionality without compromising oncology"
  - Text part not found as substring: 'preserves functionality without compromising oncology' (note: only abstract available for PMID:39409887, full text may contain this excerpt)
- `PMID:39409887` *(abstract only)*: "5-year local control was 88% in patients treated with brachytherapy and 51% in those treated with external beams"
  - closest text in source: "The aim of multimodality approaches is to optimize both local and systemic control while keeping to a minimum acute and late treatment morbidity"
- `PMC:PMC11475700` *(abstract only)*: "5-year local control was 88% in patients treated with brachytherapy and 51% in those treated with external beams"
  - closest text in source: "The aim of multimodality approaches is to optimize both local and systemic control while keeping to a minimum acute and late treatment morbidity"
- `PMID:35361920` *(abstract only)*: "Radiotherapy should only be considered in growing schwannomas that cannot be treated surgically"
  - closest text in source: "Schwannomatosis is a tumour predisposition syndrome leading to development of multiple benign nerve-sheath non-intra-cutaneous schwannomas that infrequently affect the vestibulocochlear nerves"
- `PMC:PMC9259735` *(abstract only)*: "Radiotherapy should only be considered in growing schwannomas that cannot be treated surgically"
  - closest text in source: "Schwannomatosis is a tumour predisposition syndrome leading to development of multiple benign nerve-sheath non-intra-cutaneous schwannomas that infrequently affect the vestibulocochlear nerves"
- `PMID:39409887` *(abstract only)*: "median OS 67 months vs. 33.7 months"
  - Text part not found as substring: 'median OS 67 months vs. 33.7 months' (note: only abstract available for PMID:39409887, full text may contain this excerpt)
- `PMC:PMC11475700` *(abstract only)*: "median OS 67 months vs. 33.7 months"
  - Text part not found as substring: 'median OS 67 months vs. 33.7 months' (note: only abstract available for PMID:39409887, full text may contain this excerpt)
- `PMC:PMC8945563` *(abstract only)*: "Responses to immune checkpoint inhibitors have been reported in some SMARCB1-deficient diseases"
  - closest text in source: "Responses to immune checkpoint inhibitors have further been reported in some SMARCB1-deficient diseases"
- `PMID:35361920` *(abstract only)*: "Radiotherapy is likely to increase the risk of malignant transformation in people with schwannomatosis. Radiotherapy should only be considered in growing schwannomas that cannot be treated surgically"
  - closest text in source: "Malignant-Peripheral-Nerve-Sheath-Tumour-MPNST should be suspected in anyone with rapidly growing tumours and/or functional loss especially with SMARCB1-related schwannomatosis"
- `PMC:PMC9259735` *(abstract only)*: "Radiotherapy is likely to increase the risk of malignant transformation in people with schwannomatosis. Radiotherapy should only be considered in growing schwannomas that cannot be treated surgically"
  - closest text in source: "Malignant-Peripheral-Nerve-Sheath-Tumour-MPNST should be suspected in anyone with rapidly growing tumours and/or functional loss especially with SMARCB1-related schwannomatosis"
- `PMID:35361920` *(abstract only)*: "A changing tumour, in someone with SMARCB1 germline pathogenic variant, especially one causing functional impairment, should prompt exclusion of malignant transformation"
  - closest text in source: "Malignant-Peripheral-Nerve-Sheath-Tumour-MPNST should be suspected in anyone with rapidly growing tumours and/or functional loss especially with SMARCB1-related schwannomatosis"
- `PMC:PMC9259735` *(abstract only)*: "A changing tumour, in someone with SMARCB1 germline pathogenic variant, especially one causing functional impairment, should prompt exclusion of malignant transformation"
  - closest text in source: "Malignant-Peripheral-Nerve-Sheath-Tumour-MPNST should be suspected in anyone with rapidly growing tumours and/or functional loss especially with SMARCB1-related schwannomatosis"
- `PMID:40794298` *(abstract only)*: "the parent who carried the SMARCB1 PV had schwannomatosis whereas their offspring had MRT"
  - closest text in source: "RTPS1 is characterized by the occurrence of highly malignant atypical teratoid rhabdoid tumours (AT/RT) affecting mostly infants, whereas SMARCB1-related schwannomatosis is generally diagnosed after the age of 30 and is characterized by benign schwannomas"
- `PMC:PMC12343709` *(abstract only)*: "the parent who carried the SMARCB1 PV had schwannomatosis whereas their offspring had MRT"
  - closest text in source: "RTPS1 is characterized by the occurrence of highly malignant atypical teratoid rhabdoid tumours (AT/RT) affecting mostly infants, whereas SMARCB1-related schwannomatosis is generally diagnosed after the age of 30 and is characterized by benign schwannomas"
- `PMID:42732649` *(abstract only)*: "offer a unique opportunity to assess novel anti-cancer treatments in naturally occurring disease contexts"
  - closest text in source: "Given their higher incidence and biological similarities to human disease, canine MPNSTs represent a promising comparative model to investigate molecular subtypes and evaluate novel therapeutic strategies"
- `PMC:PMC13587806` *(abstract only)*: "offer a unique opportunity to assess novel anti-cancer treatments in naturally occurring disease contexts"
  - closest text in source: "Given their higher incidence and biological similarities to human disease, canine MPNSTs represent a promising comparative model to investigate molecular subtypes and evaluate novel therapeutic strategies"
- `PMID:37798904` *(abstract only)*: "a truncating mutation in *SMARCA4* (in one allele)"
  - closest text in source: "Tumors were reclassified after these analyses: three remained as MPNSTs (two being classic MPNSTs), one was a melanoma, another was a neurotrophic tyrosine receptor kinase (NTRK)-rearranged spindle cell neoplasm, and, finally, the last was an unclassifiable tumor bearing neurofibromin-2 (NF2) inactivation, a neuroblastoma RAS viral oncogene homolog (NRAS) oncogenic mutation, and a SWI/SNF-related matrix-associated actin-dependent regulator of chromatin (SMARCA4) heterozygous truncated variant"
- `DOI:10.1002/1878-0261.13534` *(abstract only)*: "a truncating mutation in *SMARCA4* (in one allele)"
  - closest text in source: "Tumors were reclassified after these analyses: three remained as MPNSTs (two being classic MPNSTs), one was a melanoma, another was a neurotrophic tyrosine receptor kinase ( NTRK )‐rearranged spindle cell neoplasm, and, finally, the last was an unclassifiable tumor bearing neurofibromin‐2 ( NF2 ) inactivation, a neuroblastoma RAS viral oncogene homolog ( NRAS ) oncogenic mutation, and a SWI/SNF‐related matrix‐associated actin‐dependent regulator of chromatin ( SMARCA4 ) heterozygous truncated variant"
- `PMC:PMC10994238` *(abstract only)*: "a truncating mutation in *SMARCA4* (in one allele)"
  - closest text in source: "Tumors were reclassified after these analyses: three remained as MPNSTs (two being classic MPNSTs), one was a melanoma, another was a neurotrophic tyrosine receptor kinase (NTRK)-rearranged spindle cell neoplasm, and, finally, the last was an unclassifiable tumor bearing neurofibromin-2 (NF2) inactivation, a neuroblastoma RAS viral oncogene homolog (NRAS) oncogenic mutation, and a SWI/SNF-related matrix-associated actin-dependent regulator of chromatin (SMARCA4) heterozygous truncated variant"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1016/j.modpat.2026.100993`: "is recognized as a distinct entity in the 2026 World Health Organization classification, defined by characteristic morphology and frequent SMARCB1 (INI1) loss, which differentiates it from conventional MPNST"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1038/s41467-026-69708-2`: "the need for combination strategies when EZH2 signaling is not the sole disease driver"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1016/j.neo.2026.101368`: "offer a unique opportunity to assess novel anti-cancer treatments in naturally occurring disease contexts"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 62 |
| Resolved | 56 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 42 |
| Terms named correctly | 42 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:11103` - called "HGNC ID", "SMARCB1"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:8353` (1 mention), reported as "Disease Ontology"
- `GARD:0024055` (1 mention), reported as "GARD"
- `ORPHA:3148` (4 mentions), reported as "Orphadata rd-cross-referencing API"
- `Ku70:Ku80` (1 mention)
- `OMIA:001963` (4 mentions)

56 of 62 terms resolved to a current term; the rest could not be looked up either way.