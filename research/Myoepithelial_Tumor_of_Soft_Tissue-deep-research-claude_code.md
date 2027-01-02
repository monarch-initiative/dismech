---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-30T04:11:46.925990'
end_time: '2026-12-30T04:30:50.664714'
duration_seconds: 1143.74
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Myoepithelial Tumor of Soft Tissue
  mondo_id: ''
  category: Neoplasm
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
  web_search_requests: 5
  num_turns: 84
  total_cost_usd: 6.2092625
  session_id: d30d8935-8338-4adb-8caa-17e00c59a8c2
  stop_reason: end_turn
  tool_calls: 83
  retrieval_calls: 83
  assistant_text_blocks: 2
citation_count: 13
reference_validation:
  total_references: 81
  verified: 81
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 97
  quotes_valid: 46
  quotes_unsupported: 51
  unsupported_quote_references:
  - PMID:42114359
  - PMID:12960802
  - PMID:36577525
  - DOI:10.1101/mcs.a006227
  - PMID:31950472
  - PMID:23588365
  - PMID:41907598
  - PMID:41342886
  - PMID:28947952
  - PMID:36934861
  - PMID:27010880
  - PMID:31697442
  - PMID:41834073
  - DOI:10.1111/odi.70293
  - PMID:38679636
  - PMID:25253093
  - PMID:37852042
  - PMID:31276988
  - PMID:36425390
  - PMID:43019243
  - PMID:35224892
  - PMID:18043035
  - PMID:31879796
  - DOI:10.1007/s12032-019-1335-4
  quotes_not_checkable: 6
  relevance_assessed: 81
  on_topic: 65
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 61
  verified: 44
  not_found: 0
  obsolete: 0
  unverifiable: 16
  confabulation_rate: 0.0
  labels_checked: 26
  labels_matching: 26
  not_configured: 1
  not_configured_terms:
  - ORPHA:3394
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Myoepithelial Tumor of Soft Tissue
- **MONDO ID:**  (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Neoplasm

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Myoepithelial Tumor of Soft Tissue** covering all of the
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

I'll research this disease now, starting with identifier lookups and literature searches.

# Myoepithelial Tumor of Soft Tissue — Comprehensive Disease Research Report

**Compiled:** 30 December 2026 | **Category:** Neoplasm (somatic/sporadic; not a Mendelian disorder)

---

## Interpretive note and scope statement (read first)

The research template supplied no MONDO ID, no causal gene, and no OMIA/OMIM entry for this disease, which is consistent with the biology: **myoepithelial tumour of soft tissue is a sporadic somatic neoplasm, not an inherited Mendelian disease.** There is therefore no germline "causal gene." The driver lesions are **somatic gene fusions and somatic deletions**, and the genes that define the entity's molecular subgroups are:

- **EWSR1** (HGNC:3508) — the single most commonly rearranged gene, and the one I will treat as the "index gene" for this entry
- **FUS** (HGNC:4010) — a minority FET-family alternative to EWSR1
- **PLAG1** (HGNC:9045) — defines the superficial/adnexal, ductal-differentiated subgroup
- **SMARCB1** (HGNC:11103) — biallelic somatic inactivation in a fusion-negative malignant subset

Fusion partners retrieved in this session: **POU5F1** (HGNC:9221), **PBX1** (HGNC:8632), **PBX3** (HGNC:8634), **ZNF444** (HGNC:16052), **KLF17** (HGNC:18830), **KLF15** (HGNC:14536), **ATF1** (HGNC:783), **LIFR** (HGNC:6597), **E2F1** (HGNC:3113)/**SRF** (HGNC:11291), and the comparator gene **HMGA2** (HGNC:5009). (HGNC IDs retrieved from the HGNC REST service, https://rest.genenames.org.)

A second scope caveat that runs through the whole report: the term "myoepithelial tumour of soft tissue" is currently **unstable**. A 2026 multi-institutional methylation study and its companion review argue that the FET-rearranged malignant tumours are epigenetically unrelated to true (PLAG1-driven, salivary-analogue) myoepithelial tumours and "are best classified as sarcomas rather than carcinomas" (Michal et al., *Clin Cancer Res* 2026, PMID 41342886; Michal & Dermawan, *Semin Diagn Pathol* 2026, PMID 42114359). I report both the classical (WHO 2020) framework and this emerging revision, flagging which is which.

---

## 1. Disease Information

### 1.1 Overview

Soft tissue myoepithelial neoplasms are tumours showing **myoepithelial differentiation** that arise in soft tissue, bone and skin, and are divided into **benign** (myoepithelioma; mixed tumour) and **malignant** (myoepithelial carcinoma) categories (Jo VY, *Head Neck Pathol* 2020;14(1):121–131, PMID 31950472, DOI 10.1007/s12105-019-01109-y; full text https://pmc.ncbi.nlm.nih.gov/articles/PMC7021888/).

The entity entered the WHO classification of soft tissue tumours in **2002** and comprises **"less than 1% of soft tissue tumors"** (Mahdi et al., *J Med Case Rep* 2014, PMID 25253093, https://pmc.ncbi.nlm.nih.gov/articles/PMC4181467/).

The defining feature separating benign from malignant in **soft tissue** is **cytologic atypia** — explicitly different from the salivary gland, where malignancy is defined by capsular/infiltrative invasion (Jo 2020, PMID 31950472). Hornick & Fletcher established this: tumours with benign cytomorphology or mild atypia are myoepithelioma/mixed tumour; those with "moderate to severe atypia (high-grade)… were classified as myoepithelial carcinoma (epithelioid or spindled cells with vesicular or coarse chromatin, prominent, often large nucleoli, or nuclear pleomorphism) or malignant mixed tumour" (*Am J Surg Pathol* 2003;27(9):1183–96, PMID 12960802, DOI 10.1097/00000478-200309000-00001).

### 1.2 Key identifiers

| Resource | Identifier | Notes |
|---|---|---|
| MONDO | `MONDO:0002380 (myoepithelial tumor)` | "A benign or malignant tumor characterized by the presence of cells that show myoepithelial differentiation." Exact synonyms: myoepithelial neoplasm, myoepithelioma; narrow synonym: benign myoepithelioma. (EBI OLS4, ontology MONDO) |
| MONDO | `MONDO:0003158 (malignant myoepithelioma)` | **This is the closest MONDO term to the malignant soft tissue entity** — its *related synonyms* explicitly include "soft tissue myoepithelial carcinoma" and "myoepithelioma carcinoma"; exact synonyms include "myoepithelial carcinoma" (EBI OLS4) |
| MONDO | `MONDO:0006351 (parachordoma)` | "A rare, usually benign myoepithelial tumor characterized by the presence of epithelioid, often vacuolated neoplastic cells"; historically a soft tissue myoepithelioma variant (EBI OLS4) |
| MONDO (parents) | `MONDO:0006424 (soft tissue neoplasm)`, `MONDO:0024637 (malignant soft tissue neoplasm)`, `MONDO:0044335 (benign soft tissue neoplasm)` | (EBI OLS4) |
| NCIT | `NCIT:C40392 (Myoepithelial Tumor)` | "A benign or malignant tumor characterized by the presence of cells that show myoepithelial differentiation. Based on its morphologic features, it is classified as benign or malignant." (EBI OLS4; NCI EVS) |
| NCIT | `NCIT:C189001 (Childhood Myoepithelial Tumor)` | Synonyms retrieved from NCI EVS API: "Childhood Myoepithelial Tumor of Soft Tissue", "Pediatric Myoepithelial Tumor", "Pediatric Myoepithelial Tumor of Soft Tissue" |
| NCIT | C7596 — "Malignant Myoepithelioma" | Retrieved only as an EVS Explore result title (https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C7596); the full concept record returned HTTP 504 in this session, so I did not verify its definition |
| ICD-O-3 | **8982/0** myoepithelioma (benign); **8982/3** malignant myoepithelioma / myoepithelial carcinoma | Confirmed against ICD-O-3 / WHO classification listings retrieved via web search (SEER ICD-O-3 site/histology validation list, https://seer.cancer.gov/icd-o-3/sitetype.icdo3.20220429.pdf; Pathology Outlines WHO classification page) |
| WHO (5th ed., 2020) | Soft tissue and bone tumours — **"tumours of uncertain differentiation"** | Retrieved via web search of WHO 5th edition classification listings |
| OMIM | **Not applicable** — no OMIM phenotype entry; not a Mendelian disease |
| Orphanet | **Not retrieved.** Targeted searching did not surface an ORPHA number specific to soft tissue myoepithelial carcinoma. Broader entries exist (soft tissue sarcoma ORPHA:3394, prevalence 1–5/10,000; rare soft tissue tumor https://www.orpha.net/en/disease/detail/71209), but these are not this entity. **I could not confirm a dedicated Orphanet code and will not assert one.** |
| ICD-10 | Site-coded under C49 (malignant) / D21 (benign) connective and soft tissue. **I was unable to retrieve an authoritative ICD-10 or ICD-11 mapping specific to 8982/x in this session** and flag this as a gap. |
| MeSH | **Not retrieved specifically** for the soft tissue entity (MeSH "Myoepithelioma" exists but I did not fetch its UI in this session; I therefore do not state one). |

### 1.3 Synonyms and alternative names

Retrieved from MONDO/NCIT records (EBI OLS4) and the primary literature:

- Myoepithelioma of soft tissue; soft tissue myoepithelioma
- Myoepithelial carcinoma of soft tissue; malignant myoepithelioma; malignant myoepithelial tumour (MONDO:0003158 synonym set; Hornick & Fletcher 2003, PMID 12960802; Wang et al. 2022, PMID 35224892)
- Mixed tumour of soft tissue; malignant mixed tumour (Hornick & Fletcher 2003, PMID 12960802)
- Chondroid syringoma (cutaneous mixed tumour, apocrine and eccrine types) (Jo 2020, PMID 31950472)
- Cutaneous syncytial myoepithelioma (CSM) — distinctive benign variant (Jo et al., *Am J Surg Pathol* 2013, PMID 23588365)
- Parachordoma (historical; `MONDO:0006351`)
- "MET" — myoepithelial tumour, the abbreviation used in the 2026 molecular-classification literature (PMID 41342886; PMID 42114359)
- "MECA"/"MEC" — myoepithelial carcinoma (PMID 41834073; PMID 35224892)

### 1.4 Nature of the evidence base

**Aggregated, specialist-referral case series — not EHR or population phenotype data.** The foundational cohorts are consultation-file series from a small number of sarcoma referral centres (Hornick & Fletcher 2003, n=101, PMID 12960802; Gleason & Fletcher 2007, n=29 paediatric, PMID 18043035; Antonescu et al. 2010, n=66 molecular, PMID 20815032). The only population-registry data retrieved is a SEER analysis of *myoepithelial carcinoma at all anatomic sites* (Zhang X et al., *Transl Cancer Res* 2017;6(2):441–449, DOI 10.21037/tcr.2017.04.15, https://tcr.amegroups.org/article/view/13158/html), and one large individual-patient-data meta-analysis of 691 patients from 340 publications (Giridhar et al., *Radiother Oncol* 2019, PMID 31276988). This matters for interpretation: **recurrence/metastasis rates from referral series are almost certainly inflated by selection toward difficult and aggressive cases.**

---

## 2. Etiology

### 2.1 Disease causal factors

**Primary cause: somatic genetic alteration.** Three mutually near-exclusive driver classes have been established:

1. **FET-family gene fusion** (EWSR1 ≫ FUS) to a transcription-factor partner — present in **~45–50%** of soft tissue/bone/skin myoepithelial tumours. "EWSR1 gene rearrangement was detected in 45% of the cases" among 66 tumours (Antonescu et al., *Genes Chromosomes Cancer* 2010;49(12):1114–24, PMID 20815032, DOI 10.1002/gcc.20819). Jo 2020 reports "nearly 50%" (PMID 31950472).
2. **PLAG1 rearrangement** — in **37%** of EWSR1/FUS-negative tumours, essentially restricted to lesions with tubuloductal differentiation (Antonescu et al., *Genes Chromosomes Cancer* 2013;52(7):675–82, PMID 23630011, DOI 10.1002/gcc.22063).
3. **SMARCB1 (INI1) biallelic inactivation** — in a fusion-negative malignant subset. Schaefer & Hornick state SMARCB1 loss in "myoepithelial carcinoma (10–40%)" (*Semin Diagn Pathol* 2021, PMID 32646614, DOI 10.1053/j.semdp.2020.05.005).

A residual subset has **no identifiable recurrent driver** (Michal & Dermawan 2026, PMID 42114359: "Additional complexity arises from SMARCB1-deficient, fusion-negative tumors and a small subset lacking identifiable recurrent drivers").

**Tumour mutational burden is low and there are no cooperating driver mutations.** Whole-genome and whole-exome sequencing of two myoepithelial carcinomas found that "both tumors displayed low tumor mutation burdens, and no targetable alterations in cancer genes were detected… The lack of additional driver mutations in these tumors supports the hypothesis that these alterations are the key molecular events in MEC evolution" (Cyrta et al., *Cold Spring Harb Mol Case Stud* 2022, PMID 36577525, DOI 10.1101/mcs.a006227). In the vulvar myoepithelioma-like variant, "tumor mutational burden was relatively low, ranging from 1.35 to 4.33" (Chen et al., *Diagn Pathol* 2025, PMID 40188333).

### 2.2 Risk factors

**Genetic risk factors:** None established. No germline predisposition gene, susceptibility locus, GWAS signal, or modifier gene has been reported for soft tissue myoepithelial tumours in any source I retrieved. The one theoretically relevant germline context is **rhabdoid tumour predisposition syndrome** (germline SMARCB1), described by Pawel as "familial occurrence of these tumors (the rhabdoid tumor predisposition syndrome)" in a review that lists myoepithelial carcinomas among tumours "with variable loss of SMARCB1 expression" (*Pediatr Dev Pathol* 2018, PMID 29280680, DOI 10.1177/1093526617749671). **However, a targeted PubMed search for germline SMARCB1 / rhabdoid tumour predisposition syndrome specifically in myoepithelial tumours returned zero results**, so I cannot assert that myoepithelial carcinoma is part of that syndrome's tumour spectrum.

**Environmental risk factors:** None identified. No toxin, radiation, occupational, infectious, dietary, or lifestyle risk factor has been linked to this tumour in any retrieved source. Searches of the treatment/epidemiology literature produced no such associations.

**Demographic associations (descriptive, not causal):**
- *Age:* bimodal in effect — peak incidence third through fifth decades, with ~20% of cases paediatric and those "predominantly myoepithelial carcinomas" (Jo 2020, PMID 31950472). Age <25 years was "a significant predictor of worse progression-free survival" on multivariate analysis of 185 pooled fusion-positive cases (PMID 41342886).
- *Sex:* essentially equal. Hornick & Fletcher: 53 male, 48 female of 101 (PMID 12960802). SEER (all sites): 45.1% male, 54.9% female, "no significant difference" (Zhang 2017). Chamberlain's adult soft tissue MEC series: 12 male, 12 female (PMID 31879796).
- *Race/ethnicity:* SEER found "no significant differences among racial groups" (75% white, reflecting the denominator) (Zhang 2017).
- *Family history:* no data retrieved.

### 2.3 Protective factors

**None identified — genetic or environmental.** No protective variant, modifier allele, dietary, or lifestyle factor has been described. This is expected for a rare fusion-driven sarcoma with no known exposure etiology. No gnomAD/GWAS Catalog signal is applicable because the drivers are somatic.

### 2.4 Gene–environment interactions

**None reported.** No gene–environment interaction data exists for this entity in CTD, PheGenI, or the primary literature as retrieved. Given a somatic-fusion etiology with no known exposure, this section is best recorded as "not applicable / no data."

---

## 3. Phenotypes

This is a localised neoplasm; its "phenotype" is a mass plus the consequences of local growth and metastasis, rather than a multi-system syndromic profile. HPO coverage is therefore coarse.

### 3.1 Core presenting phenotype

| Phenotype | Type | Frequency | Onset | Severity | Progression | Suggested ontology term |
|---|---|---|---|---|---|---|
| Painless, slow-growing palpable soft tissue mass | Clinical sign / physical manifestation | Typical presentation | Any age (newborn–83 y) | Mild at presentation | Progressive (growth) | `HP:6000840 (Localized soft-tissue swelling on extremity)`; `HP:0030448 (Soft tissue sarcoma)` for the malignant form |
| Pain / local mass effect | Symptom | In larger lesions; "Pain and local mass effects may occur with larger lesions, which are more likely to be malignant" (Jo 2020, PMID 31950472) | Later | Mild–moderate | Progressive | — (no specific HPO term retrieved) |
| Cutaneous/subcutaneous nodule or polypoid papule | Physical manifestation | Characteristic of cutaneous variants; CSM presents as "polypoid or papular lesions on extremities, measuring 0.3–2.7 cm" (Jo et al. 2013, PMID 23588365) | Median age 39 y for CSM | Mild | Stable/slow | `HP:0008069 (Neoplasm of the skin)` |
| Malignant soft tissue neoplasm (myoepithelial carcinoma) | Clinical sign | 40/101 (40%) of the Hornick–Fletcher cohort were cytologically malignant (PMID 12960802) | Any; disproportionately paediatric | Severe | Progressive | `HP:0030448 (Soft tissue sarcoma)`; `HP:0100242 (Sarcoma)` |
| Pulmonary metastasis | Clinical sign | Lung is a named metastatic site (Jo 2020, PMID 31950472); documented e.g. in the EWSR1–VGLL1 case with "pulmonary metastases" (Komatsu et al. 2020, PMID 31697442) | Post-diagnosis | Severe | Progressive | `HP:0100526 (Neoplasm of the lung)` |
| Rapid enlargement | Symptom | Reported in individual cases, e.g. a 6.5 cm forearm mass "enlarging over the past 3 months" (Wang et al. 2022, PMID 35224892) | Variable | Moderate–severe | Progressive | — |
| Fever of unknown origin (paraneoplastic, exceptional) | Symptom | Single case report: "Benign myoepithelioma presenting as fever of unknown origin" (*Front Oncol* 2026, PMID 41907598) | — | — | — | — |

### 3.2 Size and site as phenotype characteristics

From Jo 2020 (PMID 31950472):
- Benign soft tissue myoepithelial tumours: **0.7–12 cm (mean 3.8 cm)**
- Dermal lesions: **0.5–2.5 cm (mean 0.7 cm)**
- Myoepithelial carcinomas: **1.3–20 cm (mean ~5.3 cm)**

From Hornick & Fletcher 2003 (PMID 12960802): overall range **0.7–20 cm (mean 4.7 cm)**; 54 of 101 in subcutis, 37 in deep soft tissue.

### 3.3 Onset and severity

- **Age of onset:** full lifespan. Hornick & Fletcher: "mean age 38 years; range 3–83 years" (PMID 12960802). Gleason & Fletcher paediatric series: "age at diagnosis ranged from newborn to 17 years (median, 9 y)" (PMID 18043035). The 2026 methylation study links genotype to age: "EWSR1::KLF15 METs affected predominantly young children (<5 years)… PLAG1-rearranged tumors were predominantly benign, arising in older adults and located in the skin" (PMID 41342886).
- **Severity: bimodal and genotype-linked.** Benign myoepithelioma/mixed tumour is a surgically curable lesion; myoepithelial carcinoma carries 13–43% disease-related mortality (Jo 2020, PMID 31950472).
- **Progression:** progressive growth; the malignant form is progressive with metastatic dissemination. No episodic, relapsing-remitting, or fluctuating course applies.

### 3.4 Quality of life impact

**No disease-specific QoL data (EQ-5D, SF-36, PROMIS) was retrieved for soft tissue myoepithelial tumours.** This is a genuine evidence gap and should be recorded as such in the knowledge base. Functional impact must be inferred from site and treatment: extremity/limb-girdle tumours requiring wide excision or amputation carry the functional burden of limb sarcoma surgery, and pulmonary/osseous metastatic disease carries the burden of advanced sarcoma. I will not quote numbers that do not exist.

---

## 4. Genetic / Molecular Information

### 4.1 Causal genes — somatic, not germline

| Gene | HGNC ID | Role | Frequency | Key evidence |
|---|---|---|---|---|
| **EWSR1** | HGNC:3508 | 5′ fusion partner (FET family); transcriptional activation domain donor | ~45–50% of all soft tissue/bone/skin METs | Antonescu 2010, PMID 20815032 |
| **FUS** | HGNC:4010 | Alternative FET 5′ partner | **6/66 (9%)** of EWSR1-negative METs | Huang et al., *Genes Chromosomes Cancer* 2015, PMID 25706482 |
| **PLAG1** | HGNC:9045 | Rearranged (promoter swap) transcription factor | **13/35 (37%)** of EWSR1/FUS-negative METs; 3/9 skin (33%), 10/26 soft tissue (38%) | Antonescu 2013, PMID 23630011 |
| **SMARCB1** | HGNC:11103 | SWI/SNF core subunit; tumour suppressor, biallelic inactivation | **10–40%** of myoepithelial carcinomas | Schaefer & Hornick 2021, PMID 32646614 |

### 4.2 Fusion partner catalogue (retrieved this session)

**EWSR1/FUS-rearranged group:**

| Fusion | Frequency / context | Evidence |
|---|---|---|
| `EWSR1::POU5F1` (POU5F1 HGNC:9221) | Up to 16% of cases; "a EWSR1-POU5F1 fusion was identified in a pediatric soft tissue tumor by 3′RACE and subsequently confirmed in four additional soft tissue tumors in children and young adults"; associated with **deep extremity soft tissue, young patients, nested epithelioid cells with clear cytoplasm** | Antonescu 2010, PMID 20815032; Jo 2020, PMID 31950472 |
| `EWSR1::PBX1` (PBX1 HGNC:8632) | Up to 16%; 5 cases in the 2010 series; **deceptively bland spindle cells with prominent sclerotic stroma** | Antonescu 2010, PMID 20815032; Jo 2020, PMID 31950472 |
| `EWSR1::PBX3` (PBX3 HGNC:8634) | **13/13 cases of cutaneous syncytial myoepithelioma**; identical breakpoints "fusing exon 8 of EWSR1 to exon 5 of PBX3" in all 8 RNA-seq-successful cases | Jo et al., *Am J Surg Pathol* 2019;43(10):1349–54, PMID 31135487, DOI 10.1097/PAS.0000000000001286 |
| `EWSR1::ZNF444` (ZNF444 HGNC:16052) | t(19;22)(q13;q12); first described in a myoepithelial carcinoma lung metastasis with karyotype 43~47,XX,add(1)(p34)x2,add(3)(q27)x2,del(12)(q22),+add(18)(p11)x2,del(22)(q11),+r | Brandal et al., *Genes Chromosomes Cancer* 2009;48(12):1051–6, PMID 19760602, DOI 10.1002/gcc.20706 |
| `FUS::KLF17` / `EWSR1::KLF17` (KLF17 HGNC:18830) | FUS-KLF17 in 4 cases (two-thirds of FUS-rearranged); KLF17 rearrangement in **1/16 (6.3%)** EWSR1-positive cases; "KLF17-related ME tumors affected younger patients and often exhibited trabecular growth in a myxohyaline stroma, but this genotype did not correlate with a malignant phenotype" | Huang et al. 2015, PMID 25706482 |
| `EWSR1::KLF15` (KLF15 HGNC:14536) | Defines a subgroup "predominantly young children (<5 years)"; tends to malignant histology; median disease-specific survival 45 months | Michal et al. 2026, PMID 41342886; also Cyrta 2022, PMID 36577525; Kashyap 2026, PMID 41834073 |
| `EWSR1::VGLL1` | Novel single case: deep thigh malignant MET with pulmonary metastases; "exon 9 of EWSR1 and exon 2 of VGLL1, producing a chimeric protein with EWSR1's transcriptional activation domain and complete VGLL1 protein" | Komatsu et al., *Genes Chromosomes Cancer* 2020, PMID 31697442, DOI 10.1002/gcc.22823 |
| `SS18::POU5F1` (non-FET) | Included in the 2026 methylation cohort; **shortest median disease-specific survival (31 months)** | Michal et al. 2026, PMID 41342886 |
| `EWSR1::CREB1` | Reported in a high-grade myoepithelial carcinoma (*Int J Surg Pathol* 2026, PMID 42599271 — title/journal retrieved via PubMed esummary; abstract not fetched) |

**PLAG1-rearranged group (superficial/adnexal, ductal):**

| Fusion | Context | Evidence |
|---|---|---|
| `LIFR::PLAG1` (LIFR HGNC:6597) | "A LIFR-PLAG1 fusion was detected by RACE and then confirmed by FISH in one soft tissue ME tumor with tubular formation" | Antonescu 2013, PMID 23630011 |
| `TRPS1::PLAG1` | First report in primary cutaneous myoepithelial carcinoma (occipital, 56-year-old) | Gillis et al., *J Cutan Pathol* 2026, PMID 41239844, DOI 10.1111/cup.70010 |
| `HMGA2` rearrangement (HGNC:5009) | **Absent** from soft tissue METs: "No structural HMGA2 abnormalities were detected in any of the 22 ME lesions tested" — in contrast to salivary pleomorphic adenoma | Antonescu 2013, PMID 23630011 |

**Other / rare fusions:**
- `SRF::E2F1` (SRF HGNC:11291; E2F1 HGNC:3113): identified by RNA-seq in 2 of 5 soft tissue myoepitheliomas; "the fusion maintained coding frame, producing a chimeric protein combining SRF's DNA-binding domain with E2F1's trans-activation domain. Ectopic expression showed functional activity affecting tumor growth" (Urbini et al., *Oncotarget* 2017, PMID 28947952, DOI 10.18632/oncotarget.17958). Notably, one of the two also carried FUS-KLF17.
- `ASCC2::GGNBP2`: novel, in the SMARCB1-deleted case from WGS (Cyrta 2022, PMID 36577525).
- `IRF2BP2::CDX1`: reported in a myoepithelial tumour (*Cureus* 2025, PMID 40978976 — title/journal retrieved; abstract not fetched).

**Boundary entities that must not be conflated** (important for a curated KB):
- `EPS15::KLF17` / `EPS15L1::KLF17` sarcomas are **MUC4-positive and epigenetically "separate from EWSR1::KLF15-rearranged soft tissue myoepithelial tumor"** (Malik et al., *Am J Surg Pathol* 2026, PMID 41775633, DOI 10.1097/PAS.0000000000002520).
- `EWSR1::PBX1` also occurs in extraenteric malignant gastrointestinal neuroectodermal tumour: "The EWSR1::PBX1-positive tumor… [was] negative for myoepithelial markers" (Ulici et al., *Mod Pathol* 2023, PMID 36934861).
- `EWSR1::ATF1` (ATF1 HGNC:783) defines hyalinizing clear cell carcinoma of salivary gland, not soft tissue MET: "An EWSR1 rearrangement was identified in 18 of 22 HCCCs (82%)" with no POU5F1/PBX1/ZNF444 breaks (Antonescu et al. 2011, PMID 21484932).
- Ectomesenchymal chondromyxoid tumour of tongue: 3/11 (27.3%) EWSR1-rearranged, PLAG1 negative — "genetically linked to soft tissue myoepithelial neoplasms" (Argyris et al., *Histopathology* 2016, PMID 27010880).

### 4.3 Variant classification, type and origin

- **Somatic vs germline: somatic.** All drivers listed above are somatic structural variants in tumour tissue. No germline pathogenic variants are implicated.
- **Variant class:** **balanced reciprocal translocations / gene fusions** (EWSR1, FUS, PLAG1, SRF partners), and **homozygous or heterozygous deletions** (SMARCB1). "The SMARCB1 FISH revealed homozygous or heterozygous deletions in three and one case, respectively" among SMARCB1-deleted tumours including a myoepithelial carcinoma (Huang et al. 2016, PMID 27218413). Jo 2020 states that "among EWSR1 non-rearranged myoepithelial carcinomas: 60% showing SMARCB1 loss [are] characterized by homozygous deletions" (PMID 31950472).
- **Functional consequence:**
  - *Fusions:* **gain of function / neomorphic transcription factor.** The EWSR1 (or FUS) N-terminal transcriptional activation domain is fused to the partner's DNA-binding domain, creating an aberrant transcriptional activator (explicit in Komatsu 2020, PMID 31697442, and in the SRF-E2F1 architecture, PMID 28947952).
  - *SMARCB1:* **loss of function** of a tumour suppressor and SWI/SNF core subunit — "a tumor-suppressor gene located on chromosome 22q11.2. Its gene product is ubiquitously expressed in nuclei of all normal tissues" (Bishop, Antonescu & Westra, *Am J Surg Pathol* 2014, PMID 25007146).
- **ACMG/AMP classification:** Not applicable. These are somatic oncogenic drivers; they are classified under somatic-variant frameworks (AMP/ASCO/CAP, OncoKB-style), not ACMG germline criteria. No ClinVar germline classification exists for them in this disease context.
- **Population allele frequency (gnomAD, 1000 Genomes):** Not applicable — somatic fusions have no population allele frequency.

### 4.4 Modifier genes

**None identified.** No modifier gene has been reported. The closest functional analogue is the observation that **fusion subtype itself** modifies clinical behaviour: "median disease-specific survival was shortest in SS18::POU5F1 (31 months), EWSR1::PBX3 (38 months), and EWSR1::KLF15 (45 months) METs" (PMID 41342886).

### 4.5 Epigenetic information

This is the **most important recent development** for this entity.

- **Genome-wide DNA methylation profiling** of 52 fusion-positive skin, soft tissue and bone METs: "DNA methylation profiling revealed that FET-rearranged METs were epigenetically related to SS18::POU5F1 METs and FET::NFATC2 sarcomas but entirely distinct from PLAG1-rearranged adnexal and salivary METs." Conclusion: "FET-rearranged METs are epigenetically unrelated to cutaneous and salivary gland METs, and their malignant counterparts are best classified as sarcomas rather than carcinomas" (Michal et al., *Clin Cancer Res* 2026, PMID 41342886, DOI 10.1158/1078-0432.CCR-25-2426).
- **Methylation separates MET mimics:** EPS15/EPS15L1::KLF17 sarcomas show "distinct epigenetic clustering, separate from EWSR1::KLF15-rearranged soft tissue myoepithelial tumor, sclerosing epithelioid fibrosarcoma, low-grade fibromyxoid sarcoma" (PMID 41775633).
- **Chromatin-remodeller inactivation as the epigenetic lesion in the SMARCB1 subgroup:** SMARCB1 is "a member of the SWItch/Sucrose Non-Fermentable (SWI/SNF) chromatin remodeling complex, involved in the epigenetic regulation of gene transcription" (Pawel 2018, PMID 29280680), and "its biologic functions, in part, antagonize the polycomb repressive complex 2" (Schaefer & Hornick 2021, PMID 32646614).
- Relevant GO terms: `GO:0006338 (chromatin remodeling)`, `GO:0070603 (SWI/SNF superfamily-type complex)`, `GO:0140658 (ATP-dependent chromatin remodeler activity)`, `GO:0035098 (ESC/E(Z) complex)` [= PRC2].
- **No ENCODE / Roadmap / DiseaseMeth entry specific to this tumour was retrieved.** Histone-modification and chromatin-accessibility maps for myoepithelial tumours do not appear to exist in those resources.

### 4.6 Chromosomal abnormalities

- **t(19;22)(q13;q12)** — EWSR1-ZNF444 (Brandal 2009, PMID 19760602); the published karyotype of that case is given in §4.2.
- **22q11–12 deletions** — SMARCB1 deletions that may extend to encompass the EWSR1 locus. This creates a documented diagnostic pitfall: "in the context of 22q11-12 regional alterations present in SMARCB1-deleted tumors, simultaneous EWSR1 involvement may be misinterpreted as equivalent to EWSR1 rearrangement" (Huang et al. 2016, PMID 27218413). Jo 2020 similarly notes that SMARCB1 loss "may also reflect functional loss on chromosome 22q11.2 secondary to EWSR1 rearrangement" (PMID 31950472).
- **Chromoplexy** — WGS revealed "a complex genomic event involving mainly Chromosomes 17 and 22" consistent with chromoplexy in a SMARCB1-deleted MEC, invisible to exome sequencing (Cyrta 2022, PMID 36577525).
- **Copy-number burden correlates with grade:** "Histologic features were correlated with the degree of genome-wide copy-number variation" (PMID 41342886).
- **CDKN2A** (HGNC:1787) co-deletion reported alongside SMARCB1 loss in one MEC (Wang et al. 2022, PMID 35224892).

---

## 5. Environmental Information

- **Environmental factors:** None known. No toxin, radiation, pollution or occupational exposure has been associated with soft tissue myoepithelial tumours in any source retrieved (CTD/TOXNET-type associations were not found in PubMed searching).
- **Lifestyle factors:** None known. No smoking, diet, alcohol, or physical activity association retrieved.
- **Infectious agents:** None. Notably, in the one setting where a virus was explicitly tested in a related differential, "the SMARCB1-deficient carcinomas did not harbor human papillomavirus or NUT-1 alterations" (Bishop 2014, PMID 25007146). No viral etiology is proposed for soft tissue METs.

**Assessment for the knowledge base:** record this section as *no established environmental contribution*. The tumour is best modelled as a stochastic somatic-translocation event.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

**Branch A — FET-fusion pathway (~45–50% of cases; EWSR1 ≫ FUS)**

1. A **somatic balanced translocation** juxtaposes the 5′ portion of *EWSR1* (22q12) — or less often *FUS* (16p11) — with the 3′ portion of a transcription-factor gene (*POU5F1*, *PBX1*, *PBX3*, *KLF15*, *KLF17*, *ZNF444*, *VGLL1*). **Demonstrated**: PMID 20815032; 19760602; 25706482; 31135487; 31697442.
2. The rearrangement **results in** an in-frame chimeric transcript. **Demonstrated** at nucleotide resolution for *EWSR1* exon 8–*PBX3* exon 5 (PMID 31135487) and *EWSR1* exon 9–*VGLL1* exon 2 (PMID 31697442).
3. Translation **produces** a neomorphic fusion protein pairing the **FET N-terminal transcriptional activation domain** with the **partner's DNA-binding/transactivation module** — "a chimeric protein with EWSR1's transcriptional activation domain and complete VGLL1 protein" (PMID 31697442); the SRF-E2F1 analogue combines "SRF's DNA-binding domain with E2F1's trans-activation domain" (PMID 28947952).
4. The fusion protein **acts as** an aberrant transcription factor that **drives** a distinctive genome-wide transcriptional and epigenetic programme. **Demonstrated at the epigenome level**: fusion subgroups form discrete DNA-methylation clusters, and FET-rearranged METs cluster with FET::NFATC2 sarcomas rather than with salivary/adnexal myoepithelial tumours (PMID 41342886). *The intermediate step — which specific target genes the fusion activates — is **inferred**, not demonstrated, for most partners; functional data exist only for SRF-E2F1, where "ectopic expression showed functional activity affecting tumor growth" (PMID 28947952).*
5. This programme **results in** a mesenchymal cell adopting a **myoepithelial-like phenotype** — co-expression of epithelial (keratin/EMA) and S100/GFAP/SOX10/calponin markers (PMID 12960802; PMID 31950472). *Whether the cell of origin is a true myoepithelial cell or a mesenchymal cell forced into a myoepithelial-like state is **unresolved**; the 2026 epigenetic data argue for the latter in FET-rearranged cases (PMID 41342886).*
6. Clonal expansion **leads to** a multinodular/lobulated mass with chondromyxoid, hyalinised or collagenous stroma in subcutaneous or deep soft tissue (PMID 12960802).
7. Where the transcriptional programme additionally **produces** moderate-to-severe nuclear atypia and genomic instability (measured as copy-number burden, PMID 41342886), the lesion **behaves as** a sarcoma: infiltration, recurrence, and haematogenous metastasis to lung, liver, lymph node, bone, brain and soft tissue (PMID 31950472).

**Branch B — PLAG1 pathway (superficial/adnexal, ductal-differentiated; ~37% of fusion-negative cases)**

1. A somatic rearrangement **places** *PLAG1* under a heterologous promoter (e.g. *LIFR*, PMID 23630011; *TRPS1*, PMID 41239844).
2. This **results in** PLAG1 transcriptional upregulation — the same mechanism that drives salivary pleomorphic adenoma (PMID 23630011) — detectable by **PLAG1 immunohistochemistry (58–100% positive in mixed tumours, negative in soft tissue myoepitheliomas)** (PMID 31950472).
3. PLAG1 overexpression **drives** a bilineal programme generating **both** ductal/epithelial and myoepithelial components — the defining tubuloductal differentiation: "all except one showed abundant tubulo-ductal differentiation" (PMID 23630011).
4. The result **is** a benign, slow-growing cutaneous/superficial mixed tumour (chondroid syringoma) or myoepithelioma; "PLAG1-rearranged tumors were predominantly benign, arising in older adults and located in the skin" (PMID 41342886).
5. This branch is **epigenetically separate** from branch A and is the branch that genuinely represents a salivary-gland analogue (PMID 41342886; PMID 42114359).

**Branch C — SMARCB1 loss pathway (10–40% of myoepithelial carcinomas, largely fusion-negative)**

1. **Biallelic somatic inactivation of *SMARCB1*** (22q11.2), usually by homozygous deletion, sometimes within a larger complex rearrangement (chromoplexy involving chr17/chr22) — **demonstrated** by FISH, IHC and WGS (PMID 27218413; PMID 36577525; PMID 35224892).
2. Loss of the SMARCB1 subunit **results in** a defective **SWI/SNF chromatin-remodelling complex** `GO:0070603 (SWI/SNF superfamily-type complex)`, which normally "orchestrates chromatin compaction and accessibility for gene transcription in an ATP-dependent manner" (PMID 32646614).
3. Because "its biologic functions, in part, antagonize the polycomb repressive complex 2" `GO:0035098 (ESC/E(Z) complex)`, SMARCB1 loss **leads to** unopposed **EZH2** activity: "When INI1 loses its regulatory function, EZH2 activity is de-regulated, allowing EZH2 to play a driving, oncogenic role" (Italiano, *J Hematol Oncol* 2020, PMID 32264965, DOI 10.1186/s13045-020-00868-4). *This step is demonstrated in epithelioid sarcoma and extrapolated — i.e. **inferred** — to the SMARCB1-deficient myoepithelial carcinoma subset.*
4. Dysregulated H3K27 methylation **results in** aberrant repression of differentiation/tumour-suppressor programmes `GO:0006338 (chromatin remodeling)` and **leads to** a high-grade, often **rhabdoid** cytomorphology — "a propensity for rhabdoid cytomorphology" shared across INI1-deficient tumours (Hollmann & Hornick, *Am J Surg Pathol* 2011, PMID 21934399), documented in myoepithelial carcinoma specifically by Thway et al. (PMID 24993038) and Wang et al. (PMID 35224892).
5. This **produces** an aggressive carcinoma/sarcoma with early metastasis, and simultaneously **creates** a therapeutic vulnerability to EZH2 inhibition (PMID 32264965) — the actionable endpoint of this branch.

**Convergence.** All three branches converge on a tumour with the **myoepithelial immunophenotype** (keratin/EMA + S100/GFAP/SOX10 + calponin/SMA) in a chondromyxoid or hyalinised stroma. The 2026 framework argues this convergence is **phenotypic, not ontogenetic** — METs "represent a biologically heterogeneous family rather than a single disease entity" (PMID 42114359).

### 6.2 Molecular pathways

- **Aberrant transcription-factor signalling** is the core pathway. Partners span developmental TF families: POU (POU5F1/OCT4, a pluripotency factor), PBX homeodomain (PBX1/PBX3), Krüppel-like zinc fingers (KLF15/KLF17), C2H2 zinc fingers (ZNF444), the TEAD co-activator VGLL1, and PLAG1 itself.
- **Chromatin remodelling / Polycomb axis** — SWI/SNF ↔ PRC2/EZH2 (PMID 32646614; PMID 32264965).
- **Cell-cycle entry** — implicated by the `SRF::E2F1` fusion, which places E2F1's transactivation function under SRF DNA-binding control (PMID 28947952), and by `CDKN2A` co-deletion in one case (PMID 35224892).
- **IGF signalling** — "Both fusion positive and fusion negative MECA over-express IGF1R… Further exploration of IGF1R as a therapeutic target in MECA is warranted" (Kashyap et al., *Oral Dis* 2026, PMID 41834073, DOI 10.1111/odi.70293).
- **No KEGG/Reactome/WikiPathways entry specific to myoepithelial tumour was retrieved**; the pathways above are assembled from primary literature.

### 6.3 Cellular processes, protein dysfunction, and other mechanism categories

- **Cellular processes:** transcriptional dysregulation; cell-cycle dysregulation (E2F1, CDKN2A); epigenetic silencing; aberrant/arrested differentiation. Proliferation indices vary enormously — mitoses "ranged from 0 to 68 per 10 high power fields (mean, 4.7)" (PMID 12960802). Ki-67 10–35% in the vulvar variant (PMID 40188333).
- **Protein dysfunction:** *gain of function* via chimeric transcription factors; *loss of function* via SMARCB1 deletion. There is no evidence of misfolding or aggregation. **No PDB structure or AlphaFold model of any MET fusion protein was retrieved**, and no structural study exists for these chimeras in this tumour.
- **Metabolic changes:** **no data.** No metabolomic or metabolic-reprogramming study of soft tissue myoepithelial tumours was retrieved (searches of Metabolomics Workbench/HMDB-indexed literature returned nothing specific).
- **Immune system involvement:** **no data retrieved.** No immune-microenvironment, TIL, or checkpoint-expression study specific to this entity was found. The low TMB reported (PMID 36577525; PMID 40188333) argues *a priori* against high neoantigen load, but this is inference, not evidence.
- **Tissue damage mechanisms:** local destruction by infiltrative growth — "Approximately 70% showed infiltration beyond tumor borders" (Aiba et al., *Skeletal Radiol* 2024, PMID 38679636); soft tissue masses "classified as well-defined (16.7%), focally invasive (58.3%), or diffusely invasive (25%)." Tumour necrosis occurs in high-grade lesions (14/29 paediatric cases, PMID 18043035) and "hemorrhagic necrosis" is an imaging correlate (PMID 36425390).
- **Biochemical abnormalities:** none — no enzyme deficiency, receptor defect or channelopathy is involved.

### 6.4 Molecular profiling

- **Transcriptomics:** RNA-seq of 27 MECA patients: "Our Principal Component Analysis… categorized MECA tumors among other sarcomas vs. salivary carcinomas, with closest relatedness to salivary Adenoid Cystic Carcinoma… Despite sharing a chromosomal translocation partner (the EWSR1 gene) with sarcomas, MECA are most related to other salivary carcinomas." Data deposited in the **EGA repository** (Kashyap 2026, PMID 41834073). **Note this directly contradicts the methylation-based conclusion of PMID 41342886** — an open controversy that the knowledge base should record as unresolved rather than adjudicate.
- **Epigenomics:** see §4.5 — the 52-case, 185-pooled-case methylation study (PMID 41342886) is the single most informative molecular dataset for this entity.
- **Genomics:** WES + WGS of 2 cases, low TMB, no targetable point mutations, chromoplexy (PMID 36577525).
- **Proteomics:** **no proteomic study retrieved** (no PRIDE/ProteomeXchange dataset identified for this tumour).
- **Metabolomics / lipidomics:** **none retrieved.**
- **Single-cell and spatial transcriptomics:** **none retrieved** for soft tissue myoepithelial tumours.
- **Functional genomics screens (CRISPR/RNAi, DepMap):** **none retrieved** specific to MET; no MET cell line appears in the retrieved literature.

### 6.5 Suggested ontology terms for mechanism

- Biological process: `GO:0006338 (chromatin remodeling)`
- Molecular function/complex: `GO:0140658 (ATP-dependent chromatin remodeler activity)`, `GO:0070603 (SWI/SNF superfamily-type complex)`, `GO:0035098 (ESC/E(Z) complex)`
- Cell types implicated by phenotype: `CL:0000185 (myoepithelial cell)`; by analogy with the salivary/adnexal branch, `CL:0020066 (myoepithelial cell of salivary gland)`, `CL:1000417 (myoepithelial cell of sweat gland)`, `CL:0002324 (basal-myoepithelial cell of mammary gland)`. **Caveat: the cell of origin in deep soft tissue is unknown** — no true myoepithelial cells exist in extremity soft tissue, which is precisely why the FET-fusion tumours are now argued to be sarcomas with a myoepithelial-like phenotype (PMID 41342886; PMID 42114359).

---

## 7. Anatomical Structures Affected

### 7.1 Organ / regional level

**Primary sites** (Hornick & Fletcher, n=101, PMID 12960802):

| Site | n | % |
|---|---|---|
| Lower limbs | 41 | 41% |
| Upper limbs | 35 | 35% |
| Head and neck | 15 | 15% |
| Trunk | 10 | 10% |

Depth: 54 subcutis, 37 deep soft tissue, 10 unstated (PMID 12960802). The secondary review of this series records "~67% on extremities (38% lower, 27% upper); 16% head/neck; 13% trunk; 6% visceral… approximately 60% subcutaneous, 40% deep soft tissue" (Mahdi 2014, PMID 25253093).

Jo 2020 adds: "Most common locations: subcutaneous tissues of extremities and proximal limb girdles, with lower limbs more frequently affected… Cutaneous lesions confined to dermis, most common in limbs, trunk, and head/neck" (PMID 31950472).

**Paediatric site distribution** (Gleason & Fletcher, n=29, PMID 18043035): "Sites included extremities (14 cases), trunk (6 cases), viscera (5 cases: 3 mediastinal, 1 retroperitoneal, and 1 intracardiac), and head/neck (4 cases)."

**Unusual/visceral primary sites documented in the retrieved literature:** lung/thorax (8 cases, including 4/8 in large airways — Leduc et al., *Am J Surg Pathol* 2016, PMID 26645726); bone (13 of 33 in Aiba 2023, PMID 37852042; 4 of 22 in Aiba 2024, PMID 38679636); nasal cavity (PMID 36425390); orbit (*BMC Cancer* 2025, PMID 40597912); uterine corpus with EWSR1::ZNF444 (*Virchows Arch* 2026, PMID 40890356); vulvar region (myoepithelioma-like tumour, PMID 40188333; PMID 42052495); rib (PMID 41836252); fibula (PMID 40421281).

**Secondary (metastatic) organ involvement:** "Metastatic sites: lung, liver, lymph node, bone, brain, soft tissue" (Jo 2020, PMID 31950472). Lymph node metastasis documented in a cutaneous myoepithelioma (PMID 14745720).

**Body systems:** musculoskeletal/integumentary primarily; respiratory, cardiovascular (intracardiac, PMID 18043035), genitourinary (bladder, uterus) and CNS (brain metastases) secondarily.

### 7.2 Tissue and cell level

- **Tissues affected:** connective/soft tissue, subcutaneous adipose tissue, dermis, skeletal-muscle-adjacent deep soft tissue, bone, and glandular stroma. UBERON terms: `UBERON:0034929 (external soft tissue zone)`, `UBERON:0002190 (subcutaneous adipose tissue)`, `UBERON:0002072 (hypodermis)`, `UBERON:0011818 (superficial fascia)`, `UBERON:0002101 (limb)`, `UBERON:0001466 (pedal digit)`, `UBERON:0002389 (manual digit)`.
- **Cell populations:** neoplastic cells show myoepithelial differentiation — "Spindled, ovoid, or epithelioid tumor cells… occasional plasmacytoid 'hyaline' cells with eccentrically placed nuclei" (Jo 2020, PMID 31950472). Cell Ontology: `CL:0000185 (myoepithelial cell)` as the phenotypic reference (with the origin caveat in §6.5).
- **Heterologous differentiation:** "Up to 15% of cases show heterologous differentiation (most commonly chondroosseous)" (PMID 31950472). Hornick & Fletcher: "Cartilage was present in 6 cases, 6 contained bone, and 4 others contained both" (PMID 12960802). One cutaneous tumour "exhibited extensive adipocytic differentiation" (PMID 14745720).

### 7.3 Subcellular level

- **Nucleus** — the compartment where both mechanisms act: fusion transcription factors and the SWI/SNF/PRC2 chromatin machinery (PMID 32646614). SMARCB1 "gene product is ubiquitously expressed in **nuclei** of all normal tissues" (PMID 25007146), and loss is scored as absent **nuclear** staining.
- **Cytoplasm** — site of the characteristic rhabdoid "perinuclear spherical inclusions" (intermediate-filament whorls) in rhabdoid-variant tumours (PMID 29280680; PMID 24993038), and of the "intracytoplasmic inclusions" described cytologically (PMID 35224892).
- No mitochondrial, ER, lysosomal or peroxisomal compartment involvement is implicated.

### 7.4 Localization and lateralization

**Unilateral and focal/solitary** in essentially all reported cases — this is a solitary soft tissue mass, not a bilateral or symmetric process. No lateralisation preference was reported in any retrieved series.

---

## 8. Temporal Development

### 8.1 Onset

- **Age:** congenital through geriatric. "newborn to 17 years (median, 9 y)" in the paediatric series (PMID 18043035); "mean age 38 years; range 3–83 years" overall (PMID 12960802); median 49.6 years in an adult soft tissue MEC series (PMID 31879796); median 56 years across 691 pooled myoepithelial carcinomas of all sites (PMID 31276988).
- **Genotype-specific onset:** "EWSR1::KLF15 METs affected predominantly young children (<5 years)"; "PLAG1-rearranged tumors were predominantly benign, arising in older adults" (PMID 41342886). KLF17-related tumours "affected younger patients" (PMID 25706482).
- **Onset pattern:** **insidious/chronic.** Symptom duration before diagnosis ranged from "2 weeks to 20 years" (Hornick & Fletcher series as summarised in PMID 25253093). Acute presentation is not characteristic.

### 8.2 Progression

- **Staging:** there is **no entity-specific staging system.** Malignant cases are staged as soft tissue sarcoma (AJCC); the ICCR Soft Tissue Sarcoma reporting guide applies. The clinically meaningful stratification retrieved is **localised vs metastatic**: "Five-year overall survival was 62.6% for localized tumors versus 12.5% for metastatic cases" (Aiba et al., *Eur J Cancer* 2023, PMID 37852042, DOI 10.1016/j.ejca.2023.113353).
- **Grading:** "Graded subjectively as low, intermediate, or high based on nuclear atypia degree" — but with the critical caveat that **"Cytologic atypia is the only known predictor of aggressive behavior"**, while "histologic grade, high mitotic rates, and necrosis do not appear to affect prognosis" in soft tissue METs (Jo 2020, PMID 31950472). *Note the tension with thoracic METs, where "poor prognosis was significantly correlated with metastases (P=0.003), necrosis (P=0.027), and ≥5 mitoses/2 mm²/10 high-power field (P=0.005)" (PMID 26645726), and with the 691-patient pooled analysis where "larger tumors and elevated mitotic indices correlated with worse survival" (PMID 31276988). The knowledge base should record this as site- and cohort-dependent.*
- **Progression rate:** variable. Benign lesions grow slowly over years; malignant lesions progress rapidly — paediatric patients who died did so "at a median interval of 9 months after diagnosis" (PMID 18043035).
- **Course pattern:** **progressive**, with relapse after resection. Late recurrence is possible even in related entities ("one showed late metastases at 5 and 11 years" in the KLF17-fusion sarcoma cohort, PMID 41775633).
- **Duration:** benign lesions are cured by complete excision; malignant disease is lifelong/lethal in a substantial fraction.

### 8.3 Patterns

- **Remission:** treatment-induced only. "Overall, six patients are alive in first complete remission with a median follow-up of 2.5 years (0.9–5.1 years)" after IFO/CDDP/VP-16 plus radiotherapy in children (Bisogno et al., *Pediatr Blood Cancer* 2014, PMID 24136896, DOI 10.1002/pbc.24818). **No spontaneous remission is reported.**
- **Malignant transformation of benign lesions:** "Malignant transformation and metastasis of apparently benign tumors not appreciably described in primary soft tissue myoepithelial neoplasms" (Jo 2020, PMID 31950472). This differs sharply from the salivary gland, where "at least 50% of salivary myoepithelial carcinomas arise from preexisting pleomorphic adenoma"; in soft tissue, "nearly all soft tissue myoepithelial carcinomas arise de novo" (PMID 31950472).
- **Critical period for intervention:** **the initial resection.** Complete R0 excision at first operation is the only intervention consistently associated with better outcome ("R0 resection associated with improved outcomes", PMID 31276988). Jo 2020 notes "Recurrence increased with incomplete resection" for benign lesions.

---

## 9. Inheritance and Population

### 9.1 Epidemiology

| Measure | Value | Source |
|---|---|---|
| Proportion of all soft tissue tumours | **<1%** | Mahdi 2014, PMID 25253093 |
| Incidence, myoepithelial carcinoma, **all sites**, SEER 1973–2012 | **0.013 per 100,000 person-years** (n=368) | Zhang X et al., *Transl Cancer Res* 2017;6(2):441–449, DOI 10.21037/tcr.2017.04.15 |
| Site ranking (SEER, all sites) | oral cavity/pharynx > breast > soft tissue (incl. heart) > respiratory system > skin | Zhang 2017 |
| Trend | Male incidence rose significantly 2000–2012 (annual percentage change **10.8%**, P<0.05); female incidence stable | Zhang 2017 |
| Prevalence | **Not retrieved** — no prevalence estimate exists for this entity | — |

**Important caveat:** the SEER figure covers myoepithelial carcinoma at *all* anatomic sites and is dominated by head/neck disease; it is **not** an incidence rate for soft tissue myoepithelial tumours specifically, and benign myoepitheliomas are not captured by cancer registries at all. No registry-based incidence for soft tissue myoepithelioma exists in the sources retrieved.

### 9.2 Genetic etiology parameters

All of the following are **not applicable** to this somatic neoplasm, and the knowledge base should record them as such rather than leave them blank:

- **Inheritance pattern:** not applicable — sporadic somatic disease; no Mendelian inheritance.
- **Penetrance / expressivity / anticipation:** not applicable.
- **Germline mosaicism:** not applicable; no reports.
- **Founder effects:** none reported.
- **Consanguinity:** no role reported.
- **Carrier frequency:** not applicable.

### 9.3 Population demographics

- **Sex ratio:** approximately **1:1**. 53M:48F (PMID 12960802); 15 girls:14 boys in children (PMID 18043035); 12M:12F (PMID 31879796); SEER 45.1% M / 54.9% F with "no significant difference" (Zhang 2017). *Mahdi's secondary summary cites a 1.4:1 male predominance (PMID 25253093), which is not what the primary Hornick–Fletcher counts show; I favour the primary data.* One exception: cutaneous syncytial myoepithelioma shows male predominance — "predominantly affecting men (27 of 38)" (PMID 23588365), as did Hornick & Fletcher's cutaneous series (11 male, 3 female, PMID 14745720).
- **Ethnicity/ancestry:** no disparity detected — "75% white; no significant differences among racial groups" (Zhang 2017).
- **Geographic distribution:** no endemic or regional clustering reported. Case series come from the USA, UK, Italy, Czech Republic, Japan, China and Brazil without evident geographic skew.
- **Geographic distribution of specific variants:** none reported.
- **Age distribution:** peak third–fifth decades, with ~20% paediatric (PMID 31950472); SEER (all sites): "median age 72 years; mean 52.2 years; 95.9% adults, 4.1% children/adolescents", and "Children preferentially showed soft tissue involvement; adults showed head/neck predominance" (Zhang 2017).

---

## 10. Diagnostics

### 10.1 Clinical tests

**Laboratory tests and circulating biomarkers:** **There are none.** No blood, urine, enzyme, or circulating biomarker test exists for this tumour. Of note, in a nasal myoepithelial carcinoma, "squamous cell carcinoma antigen was normal" (PMID 36425390) — serum markers are uninformative. No FDA-qualified biomarker exists. No liquid-biopsy application has been reported.

**Imaging:**
- MRI/CT findings: soft tissue masses "classified as well-defined (16.7%), focally invasive (58.3%), or diffusely invasive (25%)"; bone lesions "exhibited varied lytic patterns" (Aiba et al., *Skeletal Radiol* 2024, PMID 38679636, DOI 10.1007/s00256-024-04693-5).
- Gross/imaging correlate: "tan/white or yellow with gelatinous, firm, fleshy, gritty, or calcified cut surface"; malignant variants "may show hemorrhage and necrosis" (PMID 31950472).
- A nasal case showed "a lobulated soft tissue mass with central necrosis and hemorrhage" with "moderate, inhomogeneous tracer uptake" on PET; the authors propose "hemorrhagic necrosis and intense enhancement values may be potential markers" (PMID 36425390).
- PET pitfall: a myoepithelioma has been reported "Mimicking Metastasis on PSMA PET/CT" (*Clin Nucl Med* 2027, PMID 43019243 — title retrieved from PubMed esummary; abstract not fetched).
- A dedicated imaging–histology–prognosis study is registered as **NCT06244420**, "Malignant Myoepithelioma of Bone and Soft Tissues: Diagnostic Imaging and Histology in Relation to Prognosis" (status COMPLETED, start 10 Jan 2024; ClinicalTrials.gov API).

**Functional tests / electrophysiology:** not applicable.

**Biopsy, histopathology and immunohistochemistry — the diagnostic cornerstone.**

Core histology (Jo 2020, PMID 31950472): multinodular/lobulated architecture with "variably myxoid, chondroid, or hyalinized stroma"; reticular, trabecular, nested and solid growth; "well-circumscribed but unencapsulated" with infiltrative growth common even in benign lesions.

Immunoprofile — **the diagnostic signature is co-expression of epithelial markers with S100/GFAP/SOX10**. Primary frequencies from Hornick & Fletcher (n=101, PMID 12960802), verbatim: "90 of 97 (93%) expressed keratins (most often AE1/AE3 or PAN-K), 84 of 97 (87%) S-100 protein, 44 of 51 (86%) calponin, 52 of 83 (63%) epithelial membrane antigen, 40 of 87 (46%) glial fibrillary acidic protein, 27 of 75 (36%) smooth muscle actin, 15 of 66 (23%) p63, and 7 of 51 (14%) desmin."

Review-level ranges (Jo 2020, PMID 31950472): keratin 93–100%; S100 72–100%; EMA 19–79%; GFAP 27–54%; **SOX10 80% in myoepitheliomas but only 30% in myoepithelial carcinomas**; p63 23–70% (myoepithelioma) vs 7–40% (carcinoma); calponin 90%; SMA 34–64%; desmin 0–20%. **PLAG1 IHC 58–100% positive in mixed tumours, negative in soft tissue myoepitheliomas** — a useful surrogate for PLAG1 rearrangement.

Variant immunophenotype: cutaneous syncytial myoepithelioma is "consistently positive for EMA and S-100 but negative for keratin (rare staining in up to 12%)" (PMID 31950472).

Paediatric immunoprofile (PMID 18043035): "CAM5.2 in 17 of 18 (94%), AE1/AE3 in 15 of 20 (75%), and PAN-K in 14 of 21 (67%), and EMA was positive in 19 of 29 cases (66%)… S100 in 21 of 29 (72%) and GFAP in 15 of 28 (54%)."

**SMARCB1/INI1 IHC:** loss in 2/22 (9%) of myoepithelial carcinomas in Hornick's large comparative study (PMID 19033866); 10–40% in the updated review (PMID 32646614). Interpretation requires care — see the EWSR1 FISH pitfall (PMID 27218413).

**Claudin-4** is a useful adjunct to separate true carcinoma from sarcoma: "All other soft tissue tumors were negative for claudin-4, with the exception of two myoepithelial carcinomas" (Schaefer et al., *Mod Pathol* 2017, PMID 28084340).

**NKX2-2** caution: "1 myoepithelioma, and 1 myoepithelial carcinoma" were NKX2-2 positive — relevant when excluding Ewing sarcoma (Hung et al., *Mod Pathol* 2016, PMID 26847175).

**Cytology/FNA:** unreliable alone. "Cytologic diagnosis of this entity is challenging due to its rarity and heterogeneous morphology… Recognition of the biphasic cell population in a myxoid background and a battery of immunohistochemical stains are crucial for accurate diagnosis" (Wang et al., *Diagn Cytopathol* 2022, PMID 35224892).

### 10.2 Genetic testing

**Recommended approach (somatic tumour testing, not germline):**

1. **FISH break-apart for EWSR1** — first-line; detects ~45–50% of cases (PMID 20815032). Interpretation caveat: complex/unbalanced patterns in SMARCB1-deleted tumours may mimic rearrangement — "A detailed clinicopathologic correlation and supplementing the EWSR1 FISH assay with complementary methodology is mandatory for correct diagnosis" (PMID 27218413).
2. **FISH for FUS if EWSR1-negative** — "FUS FISH analysis is recommended in EWSR1-negative lesions in which a ME diagnosis is suspected" (PMID 25706482).
3. **FISH for PLAG1** if the lesion is superficial and/or ductal — 37% yield in EWSR1/FUS-negative cases (PMID 23630011). PLAG1 IHC is a reasonable screen.
4. **SMARCB1 IHC ± FISH** for high-grade/rhabdoid tumours (PMID 19033866; PMID 27218413).
5. **Targeted RNA sequencing / whole-transcriptome sequencing** — now the highest-yield single test, since it identifies the specific partner (which carries prognostic weight) and detects novel fusions. Used successfully in PMID 31135487, 41775633, 41239844, 36577525.
6. **DNA methylation profiling** — emerging as a classification tool that resolves MET subgroups and separates mimics (PMID 41342886; PMID 41775633). Not yet standard of care.

**Modalities that are NOT useful here:**
- **WES/WGS:** research-grade. WGS adds structural-variant detection invisible to WES ("the presence of complex structural variant patterns, invisible to WES, highlights the novel biological insights that can be gained through the application of WGS to rare cancers", PMID 36577525) but is not a routine diagnostic.
- **Chromosomal microarray / karyotyping:** largely historical; karyotyping discovered the original t(19;22) (PMID 19760602) but is not used diagnostically now.
- **Mitochondrial DNA testing, repeat-expansion testing, carrier screening, germline gene panels:** **not applicable.**

### 10.3 Omics-based diagnostics

- **RNA-seq / transcriptomics:** diagnostic (fusion detection) — see above. Research-level expression data from 27 patients deposited in EGA (PMID 41834073).
- **Epigenomics:** methylation classification, research → emerging clinical (PMID 41342886).
- **Proteomics, metabolomics, liquid biopsy:** **no diagnostic application reported** for this entity.

### 10.4 Clinical criteria and differential diagnosis

**Diagnostic criteria:** there is no formal criteria set (no DSM/society algorithm). Diagnosis is **morphologic + immunophenotypic + molecular**, per the WHO classification. The key diagnostic principle for head and neck lesions: a soft tissue myoepithelioma/mixed tumour diagnosis should not be made "before excluding the possibility of a primary or recurrent salivary tumor" (PMID 31950472).

**Differential diagnosis** (all from Jo 2020, PMID 31950472, unless noted):

| Mimic | Distinguishing features |
|---|---|
| Extraskeletal myxoid chondrosarcoma `MONDO:0012825` | Keratin/GFAP/p63 negative; rare S100/EMA; **NR4A3** fusions (EWSR1::NR4A3) |
| Ossifying fibromyxoid tumour | S100+, desmin+ (~50%), peripheral lamellar bone shell; **PHF1** rearrangements incl. PHF1-TFE3 |
| Proximal-type epithelioid sarcoma | Keratin/EMA+, S100/GFAP/SOX10 negative, ~50% CD34+; SMARCB1 loss by homozygous deletion in >90% (PMID 19033866) |
| Metastatic carcinoma / melanoma | Melanoma HMB-45/Melan-A+, keratin/EMA negative; claudin-4 supports carcinoma (PMID 28084340) |
| SMARCB1-deficient sinonasal carcinoma | Keratin+, S100/SOX10 negative; SMARCB1 definitionally lost (PMID 25007146) |
| NUT carcinoma | Diffuse speckled nuclear NUT; NUTM1 rearrangement |
| Chondromyxoid fibroma (bone) | S100+, keratin/EMA/GFAP negative; metaphyseal |
| Chordoma | Keratin/EMA/S100+ but **brachyury**-positive |
| Extrarenal malignant rhabdoid tumour | SMARCB1 loss; "identification of EWSR1 rearrangement favors myoepithelial carcinoma" |
| Round cell sarcomas (paediatric) | Ewing (CD99 membranous, NKX2-2, EWSR1::FLI1 — but note NKX2-2 is imperfectly specific, PMID 26847175); alveolar RMS (desmin/myogenin, FOXO1); poorly differentiated synovial sarcoma (TLE1, SS18); CIC-rearranged sarcoma (WT1/ETV4, CIC) |
| Sclerosing epithelioid fibrosarcoma | MUC4 strongly positive (78%), FUS rearrangement in 38% of MUC4+ SEF; "focal reactivity in… 1 myoepithelial carcinoma" is the only MUC4 overlap (Doyle et al., *Am J Surg Pathol* 2012, PMID 22982887) |
| EPS15/EPS15L1::KLF17 sarcoma | Diffuse strong MUC4 (5/5); distinct methylation cluster (PMID 41775633) |
| Myoepithelioma-like tumour of the vulvar region (MELTVR) | SMARCB1-negative **and** S100/keratin/SMA/desmin negative; SMARCB1 copy-number deletion; no EWSR1/NR4A3/FUS fusion (Chen et al. 2025, PMID 40188333) |
| Extraenteric malignant GI neuroectodermal tumour | S100/SOX10+ but myoepithelial-marker negative despite possible EWSR1::PBX1 (PMID 36934861) |

### 10.5 Screening

**No screening is applicable or recommended.** There is no newborn screening, carrier screening, cascade testing, or population screening programme for this tumour, and no asymptomatic high-risk group has been defined. Record as "not applicable."

---

## 11. Outcome / Prognosis

### 11.1 Survival and mortality

**Benign myoepithelioma / mixed tumour:**
- Local recurrence **6/33 (18%)**, metastasis **0** (Hornick & Fletcher, mean follow-up 36 months, range 4–168; PMID 12960802). "No clinical or histologic features correlated with recurrence."
- Jo 2020 concurs: "Overall recurrence risk: 18%… Distant metastasis: exceptionally rare" (PMID 31950472).
- Cutaneous myoepithelioma: 3/8 (38%) recurred and 1 (13%) metastasised to lymph nodes; "The case that resulted in recurrence and metastasis had the highest mitotic rate (6 per 10 HPFs) of the cytologically benign tumors" (PMID 14745720).
- Cutaneous **syncytial** myoepithelioma is essentially benign: "only one patient experienced local recurrence among 21 with follow-up data" (PMID 23588365).

**Myoepithelial carcinoma (adult soft tissue):**
- Hornick & Fletcher (n=31 with follow-up, mean 50 months): "13 recurred locally (42%) and 10 metastasized (32%); so far, 4 patients have died of metastatic tumor" (PMID 12960802).
- Jo 2020 review ranges: "Recurrence rates: up to 42%. Distant metastases: up to 52%… Disease-related mortality: 13–43%" (PMID 31950472).
- Aiba 2023 (n=33 soft tissue + bone): "wide [margins] in 28 with 10/28 who recurred (35.7%)"; metastases developed in **60%** of initially localised cases; **5-year OS 62.6% (localised) vs 12.5% (metastatic)** (PMID 37852042).
- Aiba 2024 (n=22): local recurrence 36.3%; distant metastasis 50% (PMID 38679636).
- Chamberlain 2019 (n=24 adult soft tissue MEC): "40–45% of tumours recur" despite optimal management (PMID 31879796).
- Pooled IPD across all sites (n=691): "Median PFS and OS of entire cohort was 48 months (95% CI: 30–65 months) and 167 months" (Giridhar 2019, PMID 31276988) — this long OS reflects the predominance of indolent salivary cases and should **not** be applied to soft tissue disease.

**Paediatric myoepithelial carcinoma — the worst-prognosis group:**
- "Clinical follow-up in 23 cases revealed that 9 patients had local recurrences (53% of the 17 patients who underwent complete excision with negative margins); 12 (52%) developed metastases; and 10 (43%) have died of disease so far, at a median interval of 9 months after diagnosis… myoepithelial carcinoma seems to be disproportionately common among children and often has an aggressive clinical course" (Gleason & Fletcher, PMID 18043035).
- Genotype-specific disease-specific survival from the 185-case pooled analysis: **SS18::POU5F1 31 months; EWSR1::PBX3 38 months; EWSR1::KLF15 45 months** (median DSS) (PMID 41342886).

**Thoracic myoepithelial tumours** behave somewhat better: among 8 cases "Metastases occurred in 2 cases, and no patients died of disease" (PMID 26645726).

### 11.2 Morbidity, disability and quality of life

- Morbidity derives from the mass, from wide local excision (limb function), from radiotherapy, and from metastatic disease.
- **No disability outcome data, ICF coding, or validated QoL measurement (EQ-5D/SF-36/PROMIS) exists for this entity in any retrieved source.** This is a genuine, reportable gap.

### 11.3 Complications

- Local recurrence (18% benign; 36–42% malignant; 53% in children even after R0).
- Distant metastasis to lung, liver, lymph node, bone, brain and soft tissue (PMID 31950472).
- Local destruction / infiltration beyond radiologic borders in ~70% (PMID 38679636).
- Death from metastatic disease.

### 11.4 Recovery potential

Complete excision is curative for benign lesions — "soft tissue and cutaneous myoepitheliomas and mixed tumors follow benign clinical course with complete resection" (PMID 31950472). For malignant disease, recovery depends on R0 resection and absence of metastases at presentation; untreated or metastatic disease is not recoverable (12.5% 5-year OS, PMID 37852042).

### 11.5 Prognostic factors and biomarkers

| Factor | Direction | Evidence |
|---|---|---|
| **Moderate–severe cytologic atypia** | Worse — the defining malignancy criterion | PMID 12960802; "the only known predictor of aggressive behavior" PMID 31950472 |
| **Metastasis at presentation** | Worse (5-y OS 12.5% vs 62.6%) | PMID 37852042 |
| **Age <25 years** | Worse PFS on multivariate analysis | PMID 41342886 |
| **Paediatric age** | Worse; 43% died at median 9 months | PMID 18043035 |
| **Fusion subtype** (SS18::POU5F1, EWSR1::PBX3, EWSR1::KLF15) | Worse DSS | PMID 41342886 |
| **Genome-wide copy-number burden** | Correlates with malignant histology | PMID 41342886 |
| **R0 resection** | Better | PMID 31276988 |
| **Larger tumour size; higher mitotic index** | Worse (pooled all-site analysis) | PMID 31276988 |
| **Necrosis; ≥5 mitoses/2 mm²** | Worse — **in thoracic METs specifically** (P=0.027, P=0.005) | PMID 26645726 |
| **Histologic grade / mitotic rate / margin status** | **Not prognostic in soft tissue METs** per the review — "Risk of recurrence and metastasis appears irrespective of histologic grade or margin status" | PMID 31950472 |

*The last two rows are in direct conflict; this is an unresolved point in the literature and should be flagged as such in the knowledge base rather than harmonised.*

**No validated prognostic molecular biomarker is in clinical use.** No FDA-qualified biomarker exists.

---

## 12. Treatment

### 12.1 Surgical and interventional — the mainstay

**Complete surgical resection with negative margins is the standard of care for localised disease** (`NCIT:C94441 (Wide Local Excision)`). "Complete surgical resection represents the standard treatment for localized disease, yet '40–45% of tumours recur' despite optimal management" (Chamberlain et al., *Med Oncol* 2019;37(2):13, PMID 31879796, DOI 10.1007/s12032-019-1335-4). In Aiba 2023, 32 of 33 patients underwent primary resection, with wide margins in 28 (PMID 37852042).

### 12.2 Radiotherapy

`NCIT:C15313 (Radiation Therapy)`. Evidence is observational. In the 691-patient pooled analysis, "Adjuvant radiation reduced loco-regional recurrence, while chemotherapy and radiation showed neutral survival effects in multivariate analysis" (Giridhar et al., *Radiother Oncol* 2019, PMID 31276988, DOI 10.1016/j.radonc.2019.06.017). All seven children in the TREP protocol received radiotherapy (PMID 24136896).

### 12.3 Pharmacotherapy (cytotoxic chemotherapy)

**Activity is limited in adults and better in children, but all evidence is from small retrospective series. There is no randomised trial in this disease.**

| Regimen | Outcome | Source |
|---|---|---|
| **Doxorubicin** `NCIT:C456` `CHEBI:28748` | "A partial response was documented in one patient treated with doxorubicin"; "median progression-free survival for first-line chemotherapy was 9.3 months" (n=9 treated of 24) | Chamberlain 2019, PMID 31879796 |
| **Cisplatin + doxorubicin** `NCIT:C376` `CHEBI:27899` + `NCIT:C456` | "objective response in 5/6 patients with a median 4-month duration" | Aiba 2023, PMID 37852042 |
| **Ifosfamide + cisplatin + etoposide** `NCIT:C564` + `NCIT:C376` | Paediatric TREP protocol: of 4 evaluable, "two achieved partial remission, one minor response, one stable disease"; "six patients are alive in first complete remission with a median follow-up of 2.5 years" (n=7) | Bisogno 2014, PMID 24136896 |
| Related multi-agent regimen concept | `NCIT:C9600 (Cisplatin/Doxorubicin/Ifosfamide Regimen)` | NCI Thesaurus via EBI OLS4 |

**Overall assessment from the adult literature:** "myoepithelial carcinomas frequently recur following complete resection, with conventional chemotherapy showing limited activity" (PMID 31879796).

**Pharmacogenomics:** **no PharmGKB/CPIC guideline or FDA PGx biomarker is specific to this disease.** Standard anthracycline/platinum/ifosfamide pharmacogenetics apply generically but no disease-specific data was retrieved.

### 12.4 Targeted and advanced therapeutics

- **EZH2 inhibition (tazemetostat)** `NCIT:C107506 (Tazemetostat)` — biologically rationalised for the **SMARCB1-deficient subset**. "Tazemetostat, a specific EZH2 inhibitor, has just been approved for patients with advanced epithelioid sarcoma and represents a new therapeutic option in this devastating disease" (Italiano, *J Hematol Oncol* 2020, PMID 32264965). **Critical caveat: this approval is for epithelioid sarcoma, not myoepithelial carcinoma. I retrieved no trial or series reporting tazemetostat efficacy in soft tissue myoepithelial carcinoma.** An expanded-access programme (NCT03874455, "Tazemetostat Expanded Access Program for Adults With Solid Tumors", status NO LONGER AVAILABLE) listed rhabdoid tumours and other INI1-negative entities (ClinicalTrials.gov).
- **SMARCB1-perturbed cancer degrader:** **NCT05355753**, "A Study to Assess the Safety and Tolerability of CFT8634 in Locally Advanced or Metastatic SMARCB1-Perturbed Cancers" — Phase 1, soft tissue sarcoma/synovial sarcoma, started 25 March 2022, **status TERMINATED** (ClinicalTrials.gov).
- **IGF1R** — nominated as a candidate target: "Both fusion positive and fusion negative MECA over-express IGF1R… Further exploration of IGF1R as a therapeutic target in MECA is warranted" (Kashyap 2026, PMID 41834073). **Preclinical/hypothesis-generating only; no trial.**
- **Gene therapy, cell therapy (CAR-T), RNA-based therapy, immunotherapy:** **none reported for this disease.** No checkpoint-inhibitor data was retrieved. Given low TMB (PMID 36577525), an immunotherapy rationale is weak but untested.
- **Imatinib** (NCT00045669) was studied in salivary gland cancer broadly, not this entity (ClinicalTrials.gov).

### 12.5 Open and relevant trials (ClinicalTrials.gov, retrieved via API)

| NCT | Title | Status | Phase | Relevance |
|---|---|---|---|---|
| **NCT06239272** | NRSTS2021 — risk-adapted study with maintenance pazopanib (also surgery, proton RT, ifosfamide, doxorubicin, selinexor) | **RECRUITING** (start 27 Mar 2024) | 1/2 | Non-rhabdomyosarcoma soft tissue sarcoma umbrella; most plausible enrolment route for paediatric/young-adult cases |
| **NCT06244420** | Malignant Myoepithelioma of Bone and Soft Tissues: Diagnostic Imaging and Histology in Relation to Prognosis | COMPLETED (start 10 Jan 2024) | N/A | **The only disease-specific study retrieved** |
| NCT05355753 | CFT8634 in SMARCB1-perturbed cancers | TERMINATED | 1 | SMARCB1-deficient subset |
| NCT03874455 | Tazemetostat expanded access | NO LONGER AVAILABLE | — | SMARCB1-deficient subset |

### 12.6 Supportive care and rehabilitation

**No disease-specific supportive-care or rehabilitation literature was retrieved.** Management follows general soft tissue sarcoma principles (post-resection limb rehabilitation, pain control, surveillance imaging). I decline to cite specific protocols that I did not retrieve.

### 12.7 Treatment algorithm (synthesised from retrieved evidence)

1. **Core biopsy** with full IHC panel (keratin cocktail, EMA, S100, GFAP, SOX10, calponin, SMA, p63, desmin, SMARCB1) → **molecular confirmation** (EWSR1/FUS/PLAG1 FISH and/or targeted RNA-seq).
2. **Benign (myoepithelioma / mixed tumour):** complete excision with clear margins; clinical surveillance for the ~18% recurrence risk (PMID 12960802).
3. **Malignant, localised:** wide local excision aiming for R0 (PMID 31276988) ± adjuvant radiotherapy to reduce locoregional recurrence (PMID 31276988).
4. **Malignant, paediatric:** multimodal therapy — consider the TREP approach (ifosfamide/cisplatin/etoposide + radiotherapy), which produced 6/7 in first CR (PMID 24136896); enrolment on a cooperative-group NRSTS protocol such as NCT06239272.
5. **Advanced/metastatic adult:** anthracycline-based chemotherapy (doxorubicin, or cisplatin + doxorubicin), accepting modest activity (median first-line PFS 9.3 months, PMID 31879796; 5/6 objective responses to cisplatin+doxorubicin, PMID 37852042).
6. **SMARCB1-deficient tumours:** consider clinical trial of EZH2-directed or SWI/SNF-synthetic-lethal therapy — mechanistic rationale only (PMID 32264965).
7. **Personalised medicine:** fusion-partner identification now carries prognostic information (PMID 41342886) and should be obtained where feasible; no fusion-directed therapy yet exists.

---

## 13. Prevention

**This section is largely "not applicable," and should be recorded as such rather than populated speculatively.**

- **Primary prevention:** **None possible.** No modifiable risk factor, exposure, infectious agent, or behaviour has been identified (see §2.2, §5). No vaccine is applicable.
- **Immunization:** not applicable — no infectious etiology (and HPV was explicitly absent in the related SMARCB1-deficient carcinoma series, PMID 25007146).
- **Secondary prevention / screening:** **No population or targeted screening programme exists or is recommended.** The tumour is too rare (<1% of soft tissue tumours, PMID 25253093; 0.013/100,000 person-years for myoepithelial carcinoma at all sites, Zhang 2017) for screening to be plausible.
- **Genetic screening, PGD, prenatal testing, cascade testing:** **not applicable** — somatic disease with no known germline predisposition.
- **Risk stratification:** applies only *after* diagnosis — see §11.5 (cytologic atypia, metastasis at presentation, age <25, fusion subtype, copy-number burden).
- **Tertiary prevention (preventing complications in diagnosed patients):** the only evidence-supported measures are (a) achieving **R0 resection at the first operation** — "R0 resection associated with improved outcomes" (PMID 31276988) and "Recurrence increased with incomplete resection" (PMID 31950472); (b) **adjuvant radiotherapy to reduce locoregional recurrence** (PMID 31276988); (c) structured surveillance for recurrence and metastasis, given that 50–60% of initially localised malignant cases eventually metastasise (PMID 37852042; PMID 38679636) and late metastasis is possible.
- **Behavioural interventions, public-health interventions, environmental interventions, prophylaxis:** none applicable.
- **Genetic counselling:** not indicated for sporadic cases. The only circumstance that could warrant a germline SMARCB1 discussion is a very young child with a SMARCB1-deficient tumour, by analogy with rhabdoid tumour predisposition syndrome (PMID 29280680) — but **I found no published germline SMARCB1 case in myoepithelial carcinoma**, so this is a cautious inference, not a recommendation supported by data.

---

## 14. Other Species / Natural Disease

### 14.1 Taxonomy and breed

**No naturally occurring animal counterpart of *soft tissue* myoepithelial tumour was identified.** Targeted searching of OMIA-indexed and veterinary literature returned nothing for soft tissue METs in animals. *(NCBITaxon CURIEs are omitted because I did not retrieve them in this session; species are named in plain text.)*

What does exist is **canine mammary myoepithelial neoplasia** — a different anatomic and biological context (mammary gland, where myoepithelial cells are native), of limited but real comparative value:

- **Canine spindle cell mammary tumour (CSCMT):** prevalence 1% of all canine mammary tumours; after IHC reclassification, "malignant myoepithelioma (64%), carcinoma and malignant myoepithelioma (19%)". Critically, "The diagnosis based on the HE-stained section differed from the diagnosis after IHC in 75% of the malignant cases," and these tumours showed "low metastatic potential and high survival rate (8% tumor-related mortality)" (Alonso-Diez et al., *Vet Pathol* 2019;56(4):526–535, PMID 30857503, DOI 10.1177/0300985819829522).
- **Prognostic contrast:** in a 229-dog cohort, "carcinoma and malignant myoepithelioma had a more than 10-fold higher risk of tumor-related death" relative to benign subtypes (Rasotto et al., *Vet Pathol* 2017, PMID 28355108, DOI 10.1177/0300985817698208).
- **Breed:** no breed predisposition data retrieved; **no VBO identifier applicable.**

### 14.2 Orthologous genes

Human–canine orthologues exist for all the driver genes (EWSR1, FUS, PLAG1, SMARCB1). **However, I did not retrieve NCBI Gene IDs for the non-human orthologues in this session and therefore do not list them.** No study has examined EWSR1/FUS/PLAG1 fusions or SMARCB1 status in animal myoepithelial tumours in any source I found — this is a clear comparative-genomics gap.

### 14.3 Comparative biology

- **Convergent:** the myoepithelial immunophenotype is conserved — the canine CMT-1 cell line was "immune-positive to vimentin, α-SMA, p63 and negative to E-cadherin (E-cad), indicating CMT-1 cells were myoepithelial cells" (Chen et al., *BMC Vet Res* 2023, PMID 36717813, DOI 10.1186/s12917-023-03573-9), matching the human calponin/SMA/p63 profile.
- **Divergent:** canine malignant myoepitheliomas are **mammary** in origin and clinically **indolent** (8% tumour-related mortality, PMID 30857503), whereas human soft tissue myoepithelial carcinoma is extramammary and aggressive (13–43% mortality, PMID 31950472). The canine disease is therefore **not** a good natural model of the human soft tissue entity.
- **Evolutionary conservation of mechanism:** no data. The driver fusions are human-specific findings; no orthologous rearrangement has been described in any animal.

### 14.4 Transmission

**Not applicable** — zoonotic potential and cross-species susceptibility are irrelevant for a non-transmissible somatic neoplasm.

---

## 15. Model Organisms

**This is the single largest evidence gap for this disease, and I want to be explicit about it.**

### 15.1 Genetically engineered models

**No mouse, rat, zebrafish, Drosophila or C. elegans model of soft tissue myoepithelial tumour was identified.** A targeted PubMed search combining the defining fusions (`EWSR1-POU5F1`, `EWSR1-PBX1`) with mouse/model/cell line/xenograft terms returned **zero results**. No knockout, knock-in, transgenic, conditional or humanised model of any MET fusion was retrieved. MGI/IMPC/KOMP/IMSR entries for a MET model were not found.

Adjacent models that exist but do **not** model this disease: *Smarcb1*-deficient mouse models underpin the malignant rhabdoid tumour literature (the context in which SMARCB1 biology was established, PMID 29280680), but no publication applies them to myoepithelial tumour specifically in anything I retrieved.

### 15.2 Cellular and in vitro systems

- **No human myoepithelial-tumour cell line or PDX was identified** in this session. Searching for "myoepithelial carcinoma patient-derived xenograft OR cell line model sarcoma" surfaced no MET-specific model. No Cellosaurus/ATCC entry was confirmed.
- **The only relevant engineered in vitro work retrieved** is the SRF-E2F1 overexpression experiment: "Ectopic expression showed functional activity affecting tumor growth" (Urbini et al. 2017, PMID 28947952) — a heterologous-cell functional assay, not a disease model.
- **The only established myoepithelial tumour cell line retrieved is canine and mammary:** CMT-1, a "HER2-enriched canine mammary cancerous myoepithelial cell line," cultured >50 passages, doubling time 26.67 h, chromosome number 31–64, tumorigenic in mice ("Inoculation of CMT-1 cells induced a complex HER2-enriched mammary tumor with metastasis in mice") (Chen et al. 2023, PMID 36717813). Its applicability to human soft tissue MET is **low** — different site, different driver biology (HER2-enriched, no MET fusion reported).

### 15.3 Phenotype recapitulation and limitations

Cannot be assessed: with no model of the human disease, there is nothing to score for recapitulation. The practical consequence — worth recording in the knowledge base — is that **every mechanistic claim in §6 beyond the fusion architecture itself rests on descriptive human tumour data (FISH, RNA-seq, methylation, IHC), not on experimental perturbation.** This is why the fusion→target-gene step in the causal chain is marked as inferred.

### 15.4 Research applications and resources

- **Primary research resource available:** the 27-patient MECA exome and RNA-seq dataset, "available… through the EGA Repository" (Kashyap et al. 2026, PMID 41834073).
- **Methylation reference cohort:** 52 fusion-positive cases profiled, 185 pooled clinicopathologic cases (Michal et al. 2026, PMID 41342886).
- **Model organism databases (MGI, RGD, ZFIN, FlyBase, WormBase, IMSR, EMMA, MMRRC):** no MET-relevant entries retrieved.
- **Highest-value next step for the field (my assessment, not a retrieved claim):** a conditional fusion-expressing mouse model, or a panel of fusion-positive PDXs, would be required to test whether EZH2 or IGF1R inhibition has real activity in this disease.

---

## Consolidated ontology term suggestions

| Concept | Term |
|---|---|
| Disease (umbrella) | `MONDO:0002380 (myoepithelial tumor)` |
| Disease (malignant; closest to soft tissue myoepithelial carcinoma) | `MONDO:0003158 (malignant myoepithelioma)` |
| Disease (historical variant) | `MONDO:0006351 (parachordoma)` |
| Disease (parents) | `MONDO:0006424 (soft tissue neoplasm)`, `MONDO:0024637 (malignant soft tissue neoplasm)`, `MONDO:0044335 (benign soft tissue neoplasm)` |
| Differential | `MONDO:0012825 (extraskeletal myxoid chondrosarcoma)` |
| Phenotype | `HP:0030448 (Soft tissue sarcoma)`, `HP:0100242 (Sarcoma)`, `HP:0008069 (Neoplasm of the skin)`, `HP:6000840 (Localized soft-tissue swelling on extremity)`, `HP:0100526 (Neoplasm of the lung)` |
| Phenotype (differentials) | `HP:0012254 (Ewing sarcoma)`, `HP:0012570 (Synovial sarcoma)`, `HP:0100697 (Malignant peripheral nerve sheath tumor)`, `HP:0012218 (Alveolar soft part sarcoma)`, `HP:0100244 (Fibrosarcoma)`, `HP:0002669 (Osteosarcoma)` |
| Cell type | `CL:0000185 (myoepithelial cell)`, `CL:0020066 (myoepithelial cell of salivary gland)`, `CL:1000417 (myoepithelial cell of sweat gland)`, `CL:0002324 (basal-myoepithelial cell of mammary gland)` |
| Anatomy | `UBERON:0034929 (external soft tissue zone)`, `UBERON:0002190 (subcutaneous adipose tissue)`, `UBERON:0002072 (hypodermis)`, `UBERON:0011818 (superficial fascia)`, `UBERON:0002101 (limb)`, `UBERON:0001466 (pedal digit)`, `UBERON:0002389 (manual digit)` |
| Process / complex | `GO:0006338 (chromatin remodeling)`, `GO:0140658 (ATP-dependent chromatin remodeler activity)`, `GO:0070603 (SWI/SNF superfamily-type complex)`, `GO:0035098 (ESC/E(Z) complex)` |
| Genes | `HGNC:3508 (EWSR1)`, `HGNC:4010 (FUS)`, `HGNC:9045 (PLAG1)`, `HGNC:11103 (SMARCB1)`, `HGNC:9221 (POU5F1)`, `HGNC:8632 (PBX1)`, `HGNC:8634 (PBX3)`, `HGNC:16052 (ZNF444)`, `HGNC:18830 (KLF17)`, `HGNC:14536 (KLF15)`, `HGNC:783 (ATF1)`, `HGNC:6597 (LIFR)`, `HGNC:5009 (HMGA2)`, `HGNC:11291 (SRF)`, `HGNC:3113 (E2F1)`, `HGNC:1787 (CDKN2A)` |
| Interventions | `NCIT:C94441 (Wide Local Excision)`, `NCIT:C15313 (Radiation Therapy)`, `NCIT:C456 (Doxorubicin)`, `NCIT:C564 (Ifosfamide)`, `NCIT:C376 (Cisplatin)`, `NCIT:C9600 (Cisplatin/Doxorubicin/Ifosfamide Regimen)`, `NCIT:C107506 (Tazemetostat)` |
| Chemical entities | `CHEBI:28748 (doxorubicin)`, `CHEBI:27899 (cisplatin)` |
| Disease (NCIT) | `NCIT:C40392 (Myoepithelial Tumor)`, `NCIT:C189001 (Childhood Myoepithelial Tumor)` |

---

## Explicit evidence gaps (for knowledge-base curation)

The following were searched for and **not found**; they should be recorded as absent rather than left ambiguous:

1. A dedicated **Orphanet ORPHA code**, **ICD-11 code**, and **MeSH UI** for the soft tissue entity.
2. Any **germline predisposition** gene, GWAS locus, or modifier gene.
3. Any **environmental, lifestyle, infectious, or occupational** risk factor, protective factor, or gene–environment interaction.
4. Any **quality-of-life, disability, or patient-reported-outcome** measurement.
5. Any **proteomic, metabolomic, lipidomic, single-cell, or spatial-transcriptomic** study.
6. Any **functional genomics screen (CRISPR/RNAi, DepMap)** or disease-specific cell line.
7. Any **animal model** — genetically engineered, induced, or naturally occurring — of soft tissue myoepithelial tumour.
8. Any **randomised clinical trial**, and any **efficacy data for tazemetostat or IGF1R inhibition** in this specific disease.
9. A **population-based incidence rate for soft tissue myoepithelial tumours specifically** (the SEER figure is all-site myoepithelial carcinoma and excludes benign lesions).

Two **active controversies** should also be carried into the entry rather than resolved: (i) whether histologic grade/mitotic rate/margin status carry prognostic weight (PMID 31950472 says no for soft tissue; PMID 26645726 and PMID 31276988 say yes in their cohorts); and (ii) whether FET-rearranged tumours are sarcomas (methylation evidence, PMID 41342886) or carcinomas related to salivary adenoid cystic carcinoma (expression evidence, PMID 41834073).

---

## Sources

- [Soft Tissue Special Issue: Myoepithelial Neoplasms of Soft Tissue — Jo VY, Head Neck Pathol 2020 (PMID 31950472)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7021888/)
- [PubMed E-utilities (abstracts for all cited PMIDs)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/)
- [Combined myoepithelial carcinoma and myoepithelioma in soft tissue — Mahdi et al., PMID 25253093](https://pmc.ncbi.nlm.nih.gov/articles/PMC4181467/)
- [Incidence patterns for myoepithelial carcinoma: a SEER study — Zhang et al., Transl Cancer Res 2017](https://tcr.amegroups.org/article/view/13158/html)
- [EBI Ontology Lookup Service (OLS4) — MONDO, HP, CL, UBERON, GO, NCIT, CHEBI](https://www.ebi.ac.uk/ols4/)
- [HGNC REST service](https://rest.genenames.org/)
- [NCI EVS Explore API — NCIT concepts](https://evsexplore.semantics.cancer.gov/evsexplore/concept/ncit/C7596)
- [ClinicalTrials.gov API v2](https://clinicaltrials.gov/api/v2/studies)
- [Monarch Initiative — MONDO:0002380](https://monarchinitiative.org/MONDO:0002380)
- [SEER ICD-O-3 Site/Histology Validation List](https://seer.cancer.gov/icd-o-3/sitetype.icdo3.20220429.pdf)
- [Pathology Outlines — WHO classification of soft tissue tumours](https://www.pathologyoutlines.com/topic/softtissuewhoclassification.html)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 81 |
| Resolved | 81 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 97 |
| Quoted claims found in source | 46 |
| Quoted claims **not** found in source | 51 |
| Quoted claims with nothing to check against | 6 |
| References weighed for topical relevance | 81 |
| On topic | 65 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:42114359` *(abstract only)*: "are best classified as sarcomas rather than carcinomas"
  - closest text in source: "We propose a molecularly informed classification framework that improves diagnostic precision, clarifies terminology - particularly distinguishing PLAG1-rearranged cutaneous salivary-gland analogs from fusion-associated soft tissue/bone sarcomas with myoepithelial-like phenotype - and lays a foundation for refined prognostic stratification and future therapeutic studies."
- `PMID:12960802` *(abstract only)*: "moderate to severe atypia (high-grade)… were classified as myoepithelial carcinoma (epithelioid or spindled cells with vesicular or coarse chromatin, prominent, often large nucleoli, or nuclear pleomorphism) or malignant mixed tumour"
  - closest text in source: "Tumors with benign cytomorphology or mild cytologic atypia (low-grade) were classified as myoepithelioma or mixed tumor, whereas tumors with moderate to severe atypia (high-grade) were classified as myoepithelial carcinoma (epithelioid or spindled cells with vesicular or coarse chromatin, prominent, often large nucleoli, or nuclear pleomorphism) or malignant mixed tumor (cytologically malignant cartilage or bone)"
- `PMID:36577525` *(abstract only)*: "both tumors displayed low tumor mutation burdens, and no targetable alterations in cancer genes were detected… The lack of additional driver mutations in these tumors supports the hypothesis that these alterations are the key molecular events in MEC evolution"
  - closest text in source: "The lack of additional driver mutations in these tumors supports the hypothesis that these alterations are the key molecular events in MEC evolution"
- `DOI:10.1101/mcs.a006227` *(abstract only)*: "both tumors displayed low tumor mutation burdens, and no targetable alterations in cancer genes were detected… The lack of additional driver mutations in these tumors supports the hypothesis that these alterations are the key molecular events in MEC evolution"
  - closest text in source: "The lack of additional driver mutations in these tumors supports the hypothesis that these alterations are the key molecular events in MEC evolution"
- `PMID:31950472` *(abstract only)*: "predominantly myoepithelial carcinomas"
  - Text part not found as substring: 'predominantly myoepithelial carcinomas' (note: only abstract available for PMID:31950472, full text may contain this excerpt)
- `PMID:31950472` *(abstract only)*: "Pain and local mass effects may occur with larger lesions, which are more likely to be malignant"
  - Text part not found as substring: 'Pain and local mass effects may occur with larger lesions, which are more likely to be malignant' (note: only abstract available for PMID:31950472, full text may contain this excerpt)
- `PMID:23588365` *(abstract only)*: "polypoid or papular lesions on extremities, measuring 0.3–2.7 cm"
  - closest text in source: "Primary anatomic sites were the upper extremity (11, including 2 on the hand), upper limb girdle (3), lower extremity (14; 3 on the foot), back (6), face (2), chest (1), and buttock (1); the typical presentation was as either a polypoid or papular lesion"
- `PMID:41907598` *(abstract only)*: "Benign myoepithelioma presenting as fever of unknown origin"
  - closest text in source: "The etiology of fever of unknown origin (FUO) is complex and diverse, with benign neoplasms remaining a rarely reported cause"
- `PMID:41342886` *(abstract only)*: "EWSR1::KLF15 METs affected predominantly young children (<5 years)… PLAG1-rearranged tumors were predominantly benign, arising in older adults and located in the skin"
  - closest text in source: "Specifically, EWSR1::KLF15 METs affected predominantly young children (<5 years); EWSR1::PBX1/PBX3 METs were enriched in skin/bone; and EWSR1/FUS::POU5F1, SS18::POU5F1, and EWSR1::KLF15 METs tended to display malignant histology"
- `PMID:28947952` *(abstract only)*: "the fusion maintained coding frame, producing a chimeric protein combining SRF's DNA-binding domain with E2F1's trans-activation domain. Ectopic expression showed functional activity affecting tumor growth"
  - closest text in source: "SRF-E2F1 maintained the coding frame, thus leading to the translation of a chimeric protein containing the DNA-binding domain of SRF and the trans-activation domain of E2F1"
- `PMID:36934861` *(abstract only)*: "The EWSR1::PBX1-positive tumor… [was] negative for myoepithelial markers"
  - closest text in source: "The EWSR1::PBX1-positive tumor was similar to other cases, including osteoclast-like giant cells, and negative for myoepithelial markers"
- `PMID:27010880` *(abstract only)*: "genetically linked to soft tissue myoepithelial neoplasms"
  - closest text in source: "EWS RNA-binding protein 1 gene (EWSR1) rearrangement is found in 45% of cutaneous, soft tissue and bone myoepithelial neoplasms, and pleomorphic adenoma gene 1 (PLAG1) aberrations are found in 37% of EWSR1-negative soft tissue myoepitheliomas"
- `PMID:31950472` *(abstract only)*: "among EWSR1 non-rearranged myoepithelial carcinomas: 60% showing SMARCB1 loss [are] characterized by homozygous deletions"
  - closest text in source: "Primary myoepithelial neoplasms of soft tissue have been shown to be related to their salivary gland counterparts, with which they often share morphologic, immunophenotypic, and molecular genetic features, such as the presence of PLAG1 rearrangement in both soft tissue mixed tumor and salivary pleomorphic adenoma"
- `PMID:31950472` *(abstract only)*: "may also reflect functional loss on chromosome 22q11.2 secondary to EWSR1 rearrangement"
  - closest text in source: "Primary myoepithelial neoplasms of soft tissue have been shown to be related to their salivary gland counterparts, with which they often share morphologic, immunophenotypic, and molecular genetic features, such as the presence of PLAG1 rearrangement in both soft tissue mixed tumor and salivary pleomorphic adenoma"
- `PMID:31697442` *(abstract only)*: "a chimeric protein with EWSR1's transcriptional activation domain and complete VGLL1 protein"
  - closest text in source: "Next-generation RNA sequencing identified a novel fusion transcript, in which the in-frame junctional reads contained exon 9 of EWSR1 and exon 2 of VGLL1, resulting in the formation of a putative chimeric protein with the N-terminal transcriptional activation domain of EWSR1 and C-terminal full length of the VGLL1 protein"
- `PMID:28947952` *(abstract only)*: "SRF's DNA-binding domain with E2F1's trans-activation domain"
  - closest text in source: "SRF-E2F1 maintained the coding frame, thus leading to the translation of a chimeric protein containing the DNA-binding domain of SRF and the trans-activation domain of E2F1"
- `PMID:28947952` *(abstract only)*: "ectopic expression showed functional activity affecting tumor growth"
  - closest text in source: "Moreover, ectopical expression of SRF-E2F1 demonstrated that the chimeric transcript is functionally active and could affect tumor growth"
- `PMID:41834073` *(abstract only)*: "Both fusion positive and fusion negative MECA over-express IGF1R… Further exploration of IGF1R as a therapeutic target in MECA is warranted"
  - closest text in source: "Further exploration of IGF1R as a therapeutic target in MECA is warranted"
- `DOI:10.1111/odi.70293` *(abstract only)*: "Both fusion positive and fusion negative MECA over-express IGF1R… Further exploration of IGF1R as a therapeutic target in MECA is warranted"
  - closest text in source: "Further exploration of IGF1R as a therapeutic target in MECA is warranted"
- `PMID:38679636` *(abstract only)*: "Approximately 70% showed infiltration beyond tumor borders"
  - closest text in source: "Extracapsular/extraskeletal infiltration into the surrounding tissues was assessed in 20 patients, with 14 of them (70%) showing infiltration beyond the tumor border"
- `PMID:25253093` *(abstract only)*: "~67% on extremities (38% lower, 27% upper); 16% head/neck; 13% trunk; 6% visceral… approximately 60% subcutaneous, 40% deep soft tissue"
  - closest text in source: "CASE PRESENTATION: We report a case of myoepithelial carcinoma combined with myoepithelioma occurring in the soft tissue of the right forearm of an 84-year-old Arabian man"
- `PMID:31950472` *(abstract only)*: "Most common locations: subcutaneous tissues of extremities and proximal limb girdles, with lower limbs more frequently affected… Cutaneous lesions confined to dermis, most common in limbs, trunk, and head/neck"
  - closest text in source: "This review provides an overview of the current understanding of the clinicopathologic and molecular features of soft tissue myoepithelial neoplasms, including discussion of the similarities and differences between soft tissue and salivary counterparts and relevant diagnostic issues specific to head and neck pathology practice."
- `PMID:31950472` *(abstract only)*: "Metastatic sites: lung, liver, lymph node, bone, brain, soft tissue"
  - closest text in source: "Primary myoepithelial neoplasms of soft tissue have been shown to be related to their salivary gland counterparts, with which they often share morphologic, immunophenotypic, and molecular genetic features, such as the presence of PLAG1 rearrangement in both soft tissue mixed tumor and salivary pleomorphic adenoma"
- `PMID:31950472` *(abstract only)*: "Spindled, ovoid, or epithelioid tumor cells… occasional plasmacytoid 'hyaline' cells with eccentrically placed nuclei"
  - closest text in source: "Primary myoepithelial neoplasms of soft tissue have been shown to be related to their salivary gland counterparts, with which they often share morphologic, immunophenotypic, and molecular genetic features, such as the presence of PLAG1 rearrangement in both soft tissue mixed tumor and salivary pleomorphic adenoma"
- `PMID:31950472` *(abstract only)*: "Up to 15% of cases show heterologous differentiation (most commonly chondroosseous)"
  - Text part not found as substring: 'Up to 15% of cases show heterologous differentiation (most commonly chondroosseous)' (note: only abstract available for PMID:31950472, full text may contain this excerpt)
- `PMID:37852042` *(abstract only)*: "Five-year overall survival was 62.6% for localized tumors versus 12.5% for metastatic cases"
  - closest text in source: "Five-year overall survival rate was 62.6% in patients with localised tumours and 12.5% in those metastatic at diagnosis"
- `PMID:31276988` *(abstract only)*: "larger tumors and elevated mitotic indices correlated with worse survival"
  - closest text in source: "Median PFS and OS were significantly worse for patients with tumour size >5 cm compared to smaller tumours and for patients with a mitotic index >10/10 high power field (hpf) compared to lower mitotic index"
- `PMID:31950472` *(abstract only)*: "Malignant transformation and metastasis of apparently benign tumors not appreciably described in primary soft tissue myoepithelial neoplasms"
  - closest text in source: "Primary myoepithelial neoplasms of soft tissue have been shown to be related to their salivary gland counterparts, with which they often share morphologic, immunophenotypic, and molecular genetic features, such as the presence of PLAG1 rearrangement in both soft tissue mixed tumor and salivary pleomorphic adenoma"
- `PMID:31950472` *(abstract only)*: "nearly all soft tissue myoepithelial carcinomas arise de novo"
  - closest text in source: "This review provides an overview of the current understanding of the clinicopathologic and molecular features of soft tissue myoepithelial neoplasms, including discussion of the similarities and differences between soft tissue and salivary counterparts and relevant diagnostic issues specific to head and neck pathology practice."
- `PMID:23588365` *(abstract only)*: "predominantly affecting men (27 of 38)"
  - closest text in source: "In summary, cutaneous syncytial myoepithelioma is a morphologically distinct variant that more frequently affects men, occurs over a wide age range, and usually presents on the extremities"
- `PMID:36425390` *(abstract only)*: "squamous cell carcinoma antigen was normal"
  - closest text in source: "The patient presented with continuous nasal congestion and heavy head and had no elevated level of squamous cell carcinoma-related antigen"
- `PMID:38679636` *(abstract only)*: "exhibited varied lytic patterns"
  - Text part not found as substring: 'exhibited varied lytic patterns' (note: only abstract available for PMID:38679636, full text may contain this excerpt)
- `PMID:31950472` *(abstract only)*: "may show hemorrhage and necrosis"
  - Text part not found as substring: 'may show hemorrhage and necrosis' (note: only abstract available for PMID:31950472, full text may contain this excerpt)
- `PMID:43019243` *(abstract only)*: "Mimicking Metastasis on PSMA PET/CT"
  - closest text in source: "We describe an incidental focus of increased PSMA uptake in the region of the distal phalanx of the great toe in a patient undergoing PSMA PET/CT for initial staging of prostate cancer"
- `PMID:31950472` *(abstract only)*: "consistently positive for EMA and S-100 but negative for keratin (rare staining in up to 12%)"
  - Text part not found as substring: 'consistently positive for EMA and S-100 but negative for keratin (rare staining in up to 12%)' (note: only abstract available for PMID:31950472, full text may contain this excerpt)
- `PMID:35224892` *(abstract only)*: "Cytologic diagnosis of this entity is challenging due to its rarity and heterogeneous morphology… Recognition of the biphasic cell population in a myxoid background and a battery of immunohistochemical stains are crucial for accurate diagnosis"
  - closest text in source: "Recognition of the biphasic cell population in a myxoid background and a battery of immunohistochemical stains are crucial for accurate diagnosis."
- `PMID:31950472` *(abstract only)*: "before excluding the possibility of a primary or recurrent salivary tumor"
  - closest text in source: "Primary myoepithelial neoplasms of soft tissue have been shown to be related to their salivary gland counterparts, with which they often share morphologic, immunophenotypic, and molecular genetic features, such as the presence of PLAG1 rearrangement in both soft tissue mixed tumor and salivary pleomorphic adenoma"
- `PMID:31950472` *(abstract only)*: "Overall recurrence risk: 18%… Distant metastasis: exceptionally rare"
  - Text part not found as substring: 'Overall recurrence risk: 18%… Distant metastasis: exceptionally rare' (note: only abstract available for PMID:31950472, full text may contain this excerpt)
- `PMID:23588365` *(abstract only)*: "only one patient experienced local recurrence among 21 with follow-up data"
  - closest text in source: "One patient with a positive deep margin developed a local recurrence 51 months after initial biopsy"
- `PMID:31950472` *(abstract only)*: "Recurrence rates: up to 42%. Distant metastases: up to 52%… Disease-related mortality: 13–43%"
  - closest text in source: "Primary myoepithelial neoplasms of soft tissue have been shown to be related to their salivary gland counterparts, with which they often share morphologic, immunophenotypic, and molecular genetic features, such as the presence of PLAG1 rearrangement in both soft tissue mixed tumor and salivary pleomorphic adenoma"
- `PMID:18043035` *(abstract only)*: "Clinical follow-up in 23 cases revealed that 9 patients had local recurrences (53% of the 17 patients who underwent complete excision with negative margins); 12 (52%) developed metastases; and 10 (43%) have died of disease so far, at a median interval of 9 months after diagnosis… myoepithelial carcinoma seems to be disproportionately common among children and often has an aggressive clinical course"
  - closest text in source: "Clinical follow-up in 23 cases revealed that 9 patients had local recurrences (53% of the 17 patients who underwent complete excision with negative margins); 12 (52%) developed metastases; and 10 (43%) have died of disease so far, at a median interval of 9 months after diagnosis"
- `PMID:31950472` *(abstract only)*: "soft tissue and cutaneous myoepitheliomas and mixed tumors follow benign clinical course with complete resection"
  - closest text in source: "Primary myoepithelial neoplasms of soft tissue have been shown to be related to their salivary gland counterparts, with which they often share morphologic, immunophenotypic, and molecular genetic features, such as the presence of PLAG1 rearrangement in both soft tissue mixed tumor and salivary pleomorphic adenoma"
- `PMID:31879796` *(abstract only)*: "Complete surgical resection represents the standard treatment for localized disease, yet '40–45% of tumours recur' despite optimal management"
  - closest text in source: "The mainstay of management of localised disease is complete surgical resection"
- `DOI:10.1007/s12032-019-1335-4` *(abstract only)*: "Complete surgical resection represents the standard treatment for localized disease, yet '40–45% of tumours recur' despite optimal management"
  - closest text in source: "The mainstay of management of localised disease is complete surgical resection"
- `PMID:31276988` *(abstract only)*: "Adjuvant radiation reduced loco-regional recurrence, while chemotherapy and radiation showed neutral survival effects in multivariate analysis"
  - closest text in source: "Adjuvant radiation and chemotherapy both were associated with negative impact on survival in univariate analysis"
- `PMID:31879796` *(abstract only)*: "myoepithelial carcinomas frequently recur following complete resection, with conventional chemotherapy showing limited activity"
  - closest text in source: "Myoepithelial carcinoma frequently recurs after complete surgical resection"
- `PMID:41834073` *(abstract only)*: "Both fusion positive and fusion negative MECA over-express IGF1R… Further exploration of IGF1R as a therapeutic target in MECA is warranted"
  - closest text in source: "Further exploration of IGF1R as a therapeutic target in MECA is warranted"
- `PMID:31276988` *(abstract only)*: "R0 resection associated with improved outcomes"
  - closest text in source: "In univariate analysis A R0 resection was associated with significantly better PFS and OS"
- `PMID:31950472` *(abstract only)*: "Recurrence increased with incomplete resection"
  - Text part not found as substring: 'Recurrence increased with incomplete resection' (note: only abstract available for PMID:31950472, full text may contain this excerpt)
- `PMID:28947952` *(abstract only)*: "Ectopic expression showed functional activity affecting tumor growth"
  - closest text in source: "Moreover, ectopical expression of SRF-E2F1 demonstrated that the chimeric transcript is functionally active and could affect tumor growth"
- `PMID:41834073` *(abstract only)*: "available… through the EGA Repository"
  - closest text in source: "We also make available the 27 patients' next generation DNA exome and RNA sequencing through the EGA Repository."

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1097/00000478-200309000-00001`: "moderate to severe atypia (high-grade)… were classified as myoepithelial carcinoma (epithelioid or spindled cells with vesicular or coarse chromatin, prominent, often large nucleoli, or nuclear pleomorphism) or malignant mixed tumour"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1053/j.semdp.2020.05.005`: "myoepithelial carcinoma (10–40%)"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.18632/oncotarget.17958`: "the fusion maintained coding frame, producing a chimeric protein combining SRF's DNA-binding domain with E2F1's trans-activation domain. Ectopic expression showed functional activity affecting tumor growth"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1016/j.ejca.2023.113353`: "Five-year overall survival was 62.6% for localized tumors versus 12.5% for metastatic cases"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1007/s00256-024-04693-5`: "exhibited varied lytic patterns"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1016/j.radonc.2019.06.017`: "Adjuvant radiation reduced loco-regional recurrence, while chemotherapy and radiation showed neutral survival effects in multivariate analysis"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 61 |
| Resolved | 44 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 16 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 26 |
| Terms named correctly | 26 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:5009` - called "HMGA2", "HMGA2` rearrangement"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:3394` (1 mention)

44 of 61 terms resolved to a current term; the rest could not be looked up either way.
