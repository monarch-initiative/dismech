---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T20:11:18.027497'
end_time: '2026-12-22T20:20:57.861987'
duration_seconds: 579.83
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cataract 23
  mondo_id: MONDO:0012489
  category: Mendelian
  causal_genes: CRYBA4
  omim_id: OMIM:610425
  synonyms: cataract type 23; CRYBA4 early-onset non-syndromic cataract; CTRCT23;
    early-onset non-syndromic cataract caused by mutation in CRYBA4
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
  - claude-opus-5-6
  web_search_requests: 14
  num_turns: 28
  total_cost_usd: 2.2060077800000006
  session_id: dff93178-9a93-4c17-ac7e-7571c0b47c90
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 215
  retrieval_calls: 213
  assistant_text_blocks: 8
citation_count: 82
reference_validation:
  total_references: 109
  verified: 105
  not_found: 4
  unverifiable: 0
  confabulation_rate: 0.037
  quotes_checked: 10
  quotes_valid: 9
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:26851658
  relevance_assessed: 105
  on_topic: 68
  unresolved_references:
  - DOI:10.1038/s41598-017-01182-9
  - DOI:10.3390/genes17050490
  - DOI:10.1371/journal.pone.0227859
  - DOI:10.3980/j.issn.2222-3959.2011.04.20
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 59
  verified: 50
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 47
  labels_matching: 43
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: HP:0007971
    reported_labels:
    - Microcornea
    ontology_label: Lamellar cataract
  - term_id: HP:0000482
    reported_labels:
    - Lamellar cataract
    - Microcornea
    ontology_label: Microcornea
  - term_id: HP:0000501
    reported_labels:
    - Glaucoma, mainly after surgery
    ontology_label: Glaucoma
  labels_variant: 1
  not_configured: 8
  not_configured_terms:
  - DOID:0110271
  - GARD:0024869
  - MEDGEN:814342
  - OMIM:610425
  - UMLS:C3808012
  - MIM:610425
  - MGI:102716
  - MGI:7447409
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cataract 23
- **MONDO ID:** MONDO:0012489 (if available)
- **Causal gene(s):** CRYBA4
- **OMIM:** OMIM:610425
- **Synonyms:** cataract type 23; CRYBA4 early-onset non-syndromic cataract; CTRCT23; early-onset non-syndromic cataract caused by mutation in CRYBA4
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cataract 23** covering all of the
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

Shell downloads need approval that can't be given in this run, so I'll use web search and the page-fetch tool instead.

## CRYBA4 PubMed search: report

**Search result:** The PubMed results page for `CRYBA4` (size=100) loaded (HTTP 200) and shows 73 results on one page. The page text was cut at about 39,900 of 68,500 characters. Items 1–42 were read from the page text. Items 43–73 come from a model-extracted summary of the rest of the page, so treat those rows as unverified unless marked "fetched." The eutils fallback was not needed.

**Caveat on wording:** The eutils efetch output came back through a summarizing fetch tool, and the source is non-preapproved. Quotes below are copied from that returned text, each under 125 characters. Titles are paraphrased rather than copied. Check exact wording against PubMed before citing.

### 1. All 73 PMIDs from the search (title paraphrased; journal and year as listed)

| # | PMID | Journal, year | Topic (paraphrase) | Scope |
|---|---|---|---|---|
| 1 | 29683234 | Oral Dis 2019 | Oestrogen and Cryba4 in masticatory tendon | Out |
| 2 | 30646012 | Invest Ophthalmol Vis Sci 2019 | Cryba4–Crybb1 transcription in mouse lens fibers | In |
| 3 | 22792142 | PLoS One 2012 | CRYBA4 SNP and high myopia | Out (myopia) |
| 4 | 29263643 | Clin Ophthalmol 2017 | CRYBA4 rs2009066 and high myopia, Japanese | Out (myopia) |
| 5 | 16960806 | Am J Hum Genet 2006 | CRYBA4 as cataract gene, with microphthalmia | In |
| 6 | 35840783 | Int Ophthalmol 2023 | CRYBA4 p.Gly24Val, congenital cataract | In |
| 7 | 39354039 | Sci Rep 2024 | Sex differences in diabetic retinopathy (mouse retina) | Out |
| 8 | 28272538 | Eur J Hum Genet 2017 | CRYBB1–CRYBA4 duplication, cataract | In |
| 9 | 41151778 | Br J Ophthalmol 2026 | Genetic associations of high myopia (review) | Out |
| 10 | 20577656 | Mol Vis 2010 | CRYBA4 G64W, cataract and microcornea | In |
| 11 | 7904212 | Hum Mol Genet 1993 | PstI polymorphism at CRYBA4 (no abstract) | Minor |
| 12 | 31254514 | Exp Eye Res 2019 | Biochemistry of CRYBA4 G64W | In |
| 13 | 31555371 | Exp Ther Med 2019 | Novel ADCC mutations, six Chinese families | In |
| 14 | 18162101 | Anim Genet 2008 | Canine beta-crystallin SNPs, Dachshund cataract (no abstract) | Animal |
| 15 | 41823501 | Invest Ophthalmol Vis Sci 2026 | βA4 mutants, structural stability | In |
| 16 | 1424806 | Cytogenet Cell Genet 1992 | Human chromosomal localization of CRYBA4 | Minor |
| 17 | 31935276 | PLoS One 2020 | In silico analysis of CRYBA4 nsSNPs | In |
| 18 | 19007775 | Exp Eye Res 2009 | Crystallin genetics review | In (review) |
| 19 | 42194952 | Genes (Basel) 2026 | Congenital cataract in Myodes rufocanus, transcriptome | Animal |
| 20 | 29914532 | Orphanet J Rare Dis 2018 | Pediatric cataract, 39 Chinese families | In |
| 21 | 28418495 | Invest Ophthalmol Vis Sci 2017 | Pakistani autosomal recessive cataract | In |
| 22 | 31479653 | Exp Eye Res 2019 | SRA01/04 human lens cell line | In |
| 23 | 33594837 | Mol Genet Genomic Med 2021 | Six beta-crystallin mutations, Chinese families | In |
| 24 | 37048143 | Cells 2023 | Celf1 knockout mouse lens transcriptome | Animal |
| 25 | 37056152 | Neural Regen Res 2023 | Srgap2 and retinal ganglion cells (retina) | Out |
| 26 | 39994538 | BMC Ophthalmol 2025 | Nineteen Chinese congenital cataract families | In |
| 27 | 35412582 | Invest Ophthalmol Vis Sci 2022 | Crystallin expression in embryonic chicken lens | Animal |
| 28 | 36368116 | Theriogenology 2023 | Yak epididymis transcriptome | Out |
| 29 | 28418495 | (see #21) | — | — |
| 30 | 31479653 | (see #22) | — | — |
| 31 | 33594837 | (see #23) | — | — |
| 32 | 29914532 | (see #20) | — | — |
| 33 | 42195049 | Genes (Basel) 2026 | Lens gene expression in European seabass embryos | Animal |
| 34 | 24319337 | Mol Vis 2013 | Congenital cataract variants, Indian cohort | In |
| 35 | 35246225 | Epigenetics Chromatin 2022 | DNA methylation in lens differentiation | In |
| 36 | 17460281 | Invest Ophthalmol Vis Sci 2007 | Homozygous CRYBB1 deletion; CRYBA4 screened | In |
| 37 | 22669729 | Mol Cell Biochem 2012 | CRYGD mutation, aculeiform cataract; CRYBA4 screened | In (negative) |
| 38 | 22553694 | Int J Ophthalmol 2011 | Congenital cataract epidemiology and genetics (review) | In (review) |
| 39 | 20450675 | Zhonghua Yan Ke Za Zhi 2010 | Pathogenic genes in congenital cataract (review, Chinese) | In (review) |
| 40 | 22204637 | BMC Med Genet 2011 | Targeted sequencing in anophthalmia/microphthalmia | In |
| 41 | 29461140 | Ophthalmic Genet 2018 | Ocular developmental genes, 52 A/M patients | In |
| 42 | 30340470 | BMC Med Genet 2018 | CRYAA mutation; CRYBA4 among seven screened genes (not fetched) | Minor |
| 43 | 21866213 | Mol Vis 2011 | 12 genes, Chinese cataract families (fetched) | In (screened) |
| 44 | 25064449 | Mol Cell Biochem 2014 | MAF cataract variants (not fetched) | Out |
| 45 | 18587492 | Mol Vis 2008 | 10 crystallin genes, Indian pediatric cataract (fetched) | In (screened) |
| 46 | 12360425 | Am J Hum Genet 2002 | CRYBB1 nonsense, cataract (summary) | Out |
| 47 | 34304179 | Indian J Ophthalmol 2021 | Intronic crystallin SNPs incl. CRYBA4 (fetched) | In |
| 48 | 31136738 | Dev Biol 2019 | Lens chromatin accessibility, mouse (fetched) | Animal |
| 49 | 36237482 | Breast Cancer (Dove) 2022 | IGF2BP2 in breast cancer (summary) | Out |
| 50 | 28592682 | Biochem J 2017 | βA4 Cys5 crosslinking (fetched) | In |
| 51 | 7789995 | Genomics 1995 | Mouse Cryba4 mapping (fetched) | Animal (minor) |
| 52 | 20057906 | Mol Vis 2009 | 10 genes, microphthalmia/coloboma (fetched) | In (screened) |
| 53 | 28450710 | Sci Rep 2017 | Targeted exome, 27 Chinese families (fetched) | In |
| 54 | 21686328 | Mol Vis 2011 | Six genes, cataract and microcornea (fetched) | In (screened) |
| 55 | 27326458 | PLoS One 2016 | CRYBB3 common ancestral mutation (summary) | Out |
| 56 | 42091610 | Ophthalmic Genet 2026 | Gene-disease curation, crystallin genes (fetched) | In |
| 57 | 18432316 | Mol Vis 2008 | CRYBB1 nonsense (summary) | Out |
| 58 | 22312185 | Mol Vis 2012 | CRYBB2 missense (summary) | Out |
| 59 | 26310487 | Int J Mol Med 2015 | Glaucoma cohort, ASD/microphthalmia genes (fetched) | In (glaucoma population) |
| 60 | 17234267 | Ophthalmology 2007 | CRYBB2 gene conversion (summary) | Out |
| 61 | 19526372 | Hum Genet 2009 | Tunisian posterior microphthalmia, 2q37.1 (summary) | Out |
| 62 | 24265016 | Invest Ophthalmol Vis Sci 2013 | MSC neuroprotection, retina (summary) | Out |
| 63 | 12907158 | Exp Eye Res 2003 | Modified beta-crystallins, incl. βA4 (fetched) | In |
| 64 | 7669732 | Genes Chromosomes Cancer 1995 | Rhabdoid tumor t(11;22) (summary) | Out |
| 65 | 18449377 | Mol Vis 2008 | CRYBB2 nonsense (summary) | Out |
| 66 | 41344185 | J Hazard Mater 2026 | Imidacloprid, zebrafish (summary) | Out |
| 67 | 15914629 | Invest Ophthalmol Vis Sci 2005 | CRYBB3 mutations (summary) | Out |
| 68 | 8999933 | J Biol Chem 1997 | βA3, βB3, βA4 sequence analysis (fetched) | In |
| 69 | 7504514 | Genes Chromosomes Cancer 1993 | Beta-crystallin region, chr22 (summary) | Out |
| 70 | 19262743 | Mol Vis 2009 | CRYGS mutation (summary) | Out |
| 71 | 30659945 | Gene 2019 | MAF missense, nuclear cataract (summary) | Out |
| 72 | 11736808 | Anim Genet 2001 | Chr22 genes mapped to bovine chr5/17 (summary; may include CRYBA4, not fetched) | Unverified |
| 73 | 20423916 | J Hered 2010 | Feline microsatellites and cataract candidate genes (summary; not fetched) | Unverified |

### 2. Relevant papers with citation, DOI, and verbatim abstract fragments

Quotes are verbatim as returned by eutils (each under 125 characters).

**Cataract and microphthalmia (human)**

- **PMID 16960806.** Billingsley G, et al. *Am J Hum Genet.* 2006;79(4):702-9. DOI 10.1086/507712. Large Indian ADCC family; microphthalmia cohort of 32 patients.
  - "The c.317T-->C sequence change is predicted to replace the highly conserved hydrophobic amino acid phenylalanine94" (verbatim)
  - "We identified a c.242T-->C (Leu69Pro) sequence change in exon 4 in one patient" (verbatim)
  - "This is the first report linking mutations in CRYBA4 to cataractogenesis and microphthalmia." (verbatim)
- **PMID 35840783.** Zhang X, et al. *Int Ophthalmol.* 2023;43(1):43-50. DOI 10.1007/s10792-022-02386-3. Five-generation Chinese family.
  - "A missense variant c. 71 G > T (p. Gly24Val) in the CRYBA4 gene" (verbatim)
  - "The Gly24Val mutation in CRYBA4 inhibited its binding with CRYBB1." (verbatim)
- **PMID 28272538.** Siggs OM, et al. *Eur J Hum Genet.* 2017;25(6):711-718. DOI 10.1038/ejhg.2017.33. One pedigree (family size not stated).
  - "No rare single nucleotide variants or short indels were identified by exome sequencing" (verbatim)
  - "the duplicated CRYBB1 product predicted to create a gain of function allele" (verbatim)
- **PMID 20577656.** Zhou G, et al. *Mol Vis.* 2010;16:1019-24. PMCID PMC2890555. No DOI in record. Cataract and microcornea.
  - "a c.225G>T sequence change that led to an amino acid substitution G64W" (verbatim)
  - "this nucleotide substitution was not detected in the other individuals" (verbatim)
- **PMID 31555371.** Wang Z, et al. *Exp Ther Med.* 2019;18(4):2701-2710. DOI 10.3892/etm.2019.7865. Six ADCC families, 27 patients, 103 members.
  - "Mutations in RPGRIP1 (c.2669G>A) and CRYBA4 (c.26C>T) were predicted to be benign" (verbatim)
  - "other mutations in EPHA2, PAX6, MYH9, CRYBA4 (c.169T>C) and WFS1 were determined to be pathogenic" (verbatim)
- **PMID 33594837.** Yu Y, et al. *Mol Genet Genomic Med.* 2021;9(3):e1617. DOI 10.1002/mgg3.1617. Six families.
  - "A total of 53 participants (23 affected and 30 unaffected) from six unrelated Chinese families were recruited." (verbatim)
  - "CRYBA4 p.M14K and one splice mutation CRYBB3 c.75+1 G>A" (verbatim)
- **PMID 28418495.** Chen J, et al. *Invest Ophthalmol Vis Sci.* 2017;58(4):2207-2217. DOI 10.1167/iovs.17-21469. Pakistani arCC; CRYBA4 variant not named in abstract.
  - "in EPHA2, FOXE3, FYCO1, TDRD7, MIP, GALK1, and CRYBA4" (verbatim)
- **PMID 29914532.** Li J, et al. *Orphanet J Rare Dis.* 2018;13:94. DOI 10.1186/s13023-018-0828-0. 39 families.
  - "23 cases were found to harbor putative pathogenic variants in 15 genes" (verbatim)
- **PMID 28450710.** Zhai Y, et al. *Sci Rep.* 2017;7:1219. DOI 10.1038/s41598-017-01182-9. 27 families.
  - "Mutations were also found in rarely reported genes including CRYBA4, CRYBA2, BFSP1, VIM, HSF4, and EZR." (verbatim)
- **PMID 39994538.** Sun HS, et al. *BMC Ophthalmol.* 2025;25(1):94. DOI 10.1186/s12886-025-03920-4. 19 families.
  - "Variants in various genes were identified, including GJA3, CRYGD, CRYBA4" (verbatim)
- **PMID 31523120.** Zhuang J, et al. *Mol Vis.* 2019;25:427-437. PMCID PMC6707615. 42 families. CRYBA4 screened; no CRYBA4 variant named in abstract.
  - "Forty-two unrelated families with non-syndromic congenital cataracts were enrolled in this study." (verbatim)
- **PMID 24319337.** Kumar M, et al. *Mol Vis.* 2013;19:2436-50. PMCID PMC3850972. 100 congenital cataract cases.
  - "CRYBA4:p.Y67N, CRYBB1:p.D85N, CRYBB1:p.E75K, CRYBB1:p.E155K, and GJA3:p.M1V" (verbatim)
- **PMID 17460281.** Cohen D, et al. *Invest Ophthalmol Vis Sci.* 2007;48(5):2208-13. DOI 10.1167/iovs.06-1019. Two Bedouin families. Negative for CRYBA4.
  - "No mutations were found in CRYBA4." (verbatim)
- **PMID 22669729.** Vanita V, Singh D. *Mol Cell Biochem.* 2012;368:167-72. DOI 10.1007/s11010-012-1355-2. CRYBA4 screened, negative.
  - "a proline to threonine substitution at codon 23 (p.Pro23Thr) in CRYGD" (verbatim, CRYGD; CRYBA4 not reported as mutated)
- **PMID 22204637.** Jimenez NL, et al. *BMC Med Genet.* 2011;12:172. DOI 10.1186/1471-2350-12-172. 15 A/M patients.
  - "p.Glu42Lys in CRYBA4, p.Val201Met in FOXE3 and p.Asp291Asn in VSX2" (verbatim) — the abstract calls these "likely to be non-pathogenic."
- **PMID 29461140.** Vidya NG, et al. *Ophthalmic Genet.* 2018;39(3):344-352. DOI 10.1080/13816810.2018.1436184. 52 A/M patients. No CRYBA4 variant reported in abstract.
  - "Polymerase chain reaction (PCR) was carried out for 15 genes including BMP4, CRYBA4" (verbatim)
- **PMID 34304179.** Nair V, et al. *Indian J Ophthalmol.* 2021;69(8):2064-2070. DOI 10.4103/ijo.IJO_3062_20. 141 cases, 107 controls.
  - "The A-C-T haplotype (rs2071861, rs5752083, and rs5996863) was found to be a significant risk factor" (verbatim)
- **PMID 42091610.** Ing A, et al. *Ophthalmic Genet.* 2026;47(6):554-559. DOI 10.1080/13816810.2026.2664227.
  - "four genes have Limited support (CRYBA2, CRYBA4, CRYBB3 and CRYGB)" (verbatim)
- **PMID 26310487.** Huang X, et al. *Int J Mol Med.* 2015;36(4):1111-7. DOI 10.3892/ijmm.2015.2325. Glaucoma cohort (257 patients), not a cataract cohort.
  - "2 in CRYBA4" appears in the list of 27 potentially pathogenic variants (verbatim fragment; full line in source)
- **PMID 20057906.** Zhang X, et al. *Mol Vis.* 2009;15:2911-8. PMCID PMC2802294. 32 microphthalmia/coloboma patients. No CRYBA4 variant reported.
  - "including BMP4, VSX2, CRYBA4, GDF6, OTX2, RAX, SIX3, SIX6, SOX2, and LRP6" (verbatim)
- **PMID 18587492.** Devi RR, et al. *Mol Vis.* 2008;14:1157-70. PMCID PMC2435160. 60 families. No CRYBA4 mutation reported.
  - "CRYAA, CRYAB, CRYBA1, CRYBA4, CRYBB1, CRYBB2, CRYBB3, CRYGC, CRYGD, and CRYGS" (verbatim, screened genes)
- **PMID 21866213 and 21686328** (Sun W et al., *Mol Vis* 2011). CRYBA4 was screened in both; neither abstract reports a CRYBA4 variant.

**Animal lens and other animal models**

- **PMID 30646012.** Limi S, et al. *Invest Ophthalmol Vis Sci.* 2019;60(1):234-244. DOI 10.1167/iovs.18-25921. Mouse lens.
  - "two highly expressed lens crystallin genes, Cryba4 and Crybb1, can be simultaneously transcribed" (verbatim)
  - "The gene pairs coexpressed during lens development showed significant enrichment in human "cataract" phenotype." (verbatim)
- **PMID 37048143.** Siddam AD, et al. *Cells.* 2023;12(7):1070. DOI 10.3390/cells12071070. Mouse Celf1 cKO lens.
  - "known cataract-linked genes (e.g., Cryab, Cryba2, Cryba4, Crybb1, Crybb2" (verbatim)
- **PMID 42194952.** Wang M, et al. *Genes (Basel).* 2026;17(5):495. DOI 10.3390/genes17050490? No: DOI 10.3390/genes17050495. Myodes rufocanus congenital cataract model.
  - "downregulation of crystallin genes (CRYBB2, CRYBA4, CRYGS) known to be associated with congenital cataract" (verbatim)
- **PMID 35412582.** Ma Z, et al. *Invest Ophthalmol Vis Sci.* 2022;63(4):8. DOI 10.1167/iovs.63.4.8. Embryonic chicken lens.
  - "Highly expressed crystallin genes fell into three coordinately expressed groups with R2 ≥ 0.93" (verbatim); CRYBA4 is in one of the groups.
- **PMID 42195049.** Tsipourlianos A, et al. *Genes (Basel).* 2026;17(5):590. DOI 10.3390/genes17050590. European seabass embryos.
  - "the induction of crybb1l3 and cryba4" (verbatim)
- **PMID 18162101.** Müller C, Distl O. *Anim Genet.* 2008;39(1):87-8. DOI 10.1111/j.1365-2052.2007.01680.x. Canine. No abstract in record.
- **PMID 31136738.** Disatham J, et al. *Dev Biol.* 2019;453(1):86-104. DOI 10.1016/j.ydbio.2019.04.020. Mouse lens chromatin accessibility.
  - "lens transparency (CRYBB1, CRYBA4)" (verbatim)
- **PMID 7789995.** Hulsebos TJ, et al. *Genomics.* 1995;25(2):574-6. DOI 10.1016/0888-7543(95)80062-q. Mouse Cryba4 mapped to central mouse chr5 by interspecific backcross.

**βA4-crystallin biophysics and biochemistry**

- **PMID 41823501.** Lin X, et al. *Invest Ophthalmol Vis Sci.* 2026;67(3):29. DOI 10.1167/iovs.67.3.29.
  - "four cataract-associated βA4-crystallin mutants (βA4-Y67N, βA4-L69P, βA4-F94S, and βA4-G147V)" (verbatim)
  - "core mutations (βA4-L69P/βA4-F94S) induce severe aggregation and disrupt interactions with βB1- and βB2-crystallin" (verbatim)
  - "the inter-motif mutation (βA4-G147V) reduces protein flexibility" (verbatim)
- **PMID 31254514.** Li W, et al. *Exp Eye Res.* 2019;186:107712. DOI 10.1016/j.exer.2019.107712.
  - "G64W mutation leads to protein misfolding, decreases protein stability" (verbatim)
  - "blocks its interaction with CRYBB1 but maintains its interaction with CRYAA" (verbatim)
- **PMID 28592682.** Friedrich MG, et al. *Biochem J.* 2017;474(14):2475-2487. DOI 10.1042/BCJ20170268.
  - "Foremost among them was Cys5 in βA4 crystallin." (verbatim)
  - "In the lens, the most abundant cross-link involved Cys5 of βA4 crystallin attached via a thioether bond to glutathione." (verbatim)
- **PMID 8999933.** Lampi KJ, et al. *J Biol Chem.* 1997;272(4):2268-75. DOI 10.1074/jbc.272.4.2268.
  - "The primary structures of human betaA1, betaA3, betaA4, and betaB3-crystallin subunits were predicted" (verbatim)
- **PMID 12907158.** Zhang Z, et al. *Exp Eye Res.* 2003;77(3):259-72. DOI 10.1016/s0014-4835(03)00159-3.
  - "truncation of betaA3, betaB1 and betaA4" (verbatim)

**In silico and reviews**

- **PMID 31935276.** Wang Z, et al. *PLoS One.* 2020;15(1):e0227859. DOI 10.1371/journal.pone.0227859.
  - "All 157 CRYBA4 nsSNPs were analyzed." (verbatim)
  - "Forty-four CRYBA4 high-risk pathogenic nsSNPs" (verbatim fragment)
- **PMID 19007775.** Graw J. *Exp Eye Res.* 2009;88(2):173-89. DOI 10.1016/j.exer.2008.10.011. Review.
  - "duplets (Cryba4-Crybb1 and Crybb2-Crybb3)" (verbatim)
- **PMID 22553694.** Yi J, et al. *Int J Ophthalmol.* 2011;4(4):422-32. DOI 10.3980/j.issn.2222-3959.2011.04.20. Review; lists CRYBA4 among congenital cataract genes.
- **PMID 20450675.** Wang KJ, et al. *Zhonghua Yan Ke Za Zhi.* 2010;46(3):280-4. Review (Chinese); lists CRYBA4 among ten crystallin genes.

**Lens cell model and expression**

- **PMID 31479653.** Weatherbee BAT, et al. *Exp Eye Res.* 2019;188:107787. DOI 10.1016/j.exer.2019.107787.
  - "SRA01/04 cells do not exhibit robust expression of several genes known to be important to lens biology" (verbatim)
- **PMID 35246225.** Disatham J, et al. *Epigenetics Chromatin.* 2022;15:8. DOI 10.1186/s13072-022-00440-z. Species not stated in abstract.
  - "These include lens crystallins (CRYBA4, CRYBB1, CRYGN, CRYBB2)" (verbatim)

### 3. Excluded

- **Myopia (CRYBA4 is studied):** 22792142, 29263643, 41151778.
- **Non-lens tissue:** 29683234 (tendon), 39354039 (mouse retina), 37056152 (mouse retina), 36368116 (yak epididymis), 35307764 (colorectal cancer), 30820959 (renal carcinoma), 24265016, 41344185, 36237482.
- **Gene-specific papers about other crystallins:** items 46, 55, 57, 58, 60, 65, 67, 70, 71, plus 44.

### 4. What could not be fetched

- **Items 43–73 on the search page:** Read only from the model-extracted summary, not verbatim. Fetched and checked: 43, 45, 47, 48, 50–54, 56, 59, 63, 68. Not fetched: 44, 46, 49, 55, 57, 58, 60–62, 64–67, 69–73. For these, CRYBA4 relevance comes from the summary alone. Items 72 and 73 may include CRYBA4 but are unverified.
- **Item 42 (PMID 30340470):** Its first verbatim lines were cut off in the page text, and it was not fetched via eutils. It is listed as "CRYBA4 among seven screened genes."
- **No abstract in the record:** 7904212 and 18162101. 1424806 and 7789995 have abstracts that mention CRYBA4 mapping only.
- **Efetch was not blocked.** All three batch calls returned HTTP 200. Records for 17460281, 22669729, and 18587492 were read, but their CRYBA4 content is screening or negative findings only.

The literature pass is back. While the database pass finishes, I'll fetch the key full texts, ontology terms and treatment evidence.

## Failures

- **OMIM 610425 and 123631:** HTTP 403 on both. Sending these again would fail the same way, so I did not retry. Phenotype text, clinical features, allelic variants and animal model for these entries are unknown to me.
- **NCBI Gene 1413 (item 7):** HTTP 200, but the body was a reCAPTCHA interstitial with no gene data. No summary is available.
- **Monarch web page (monarchinitiative.org/MONDO:0012489):** returned only the title "Monarch Initiative". The API endpoint below worked.
- **ClinVar esummary:** both batches were truncated, and I could read the tails only in part. Records marked `*` below have their fields from a model-extracted summary of the response, not verbatim text. The 766809 classification was never visible.

## 1. MONDO:0012489

Read: the OLS4 search, the OLS4 terms endpoint, and the Monarch v3 API (all three returned data); the Monarch web page did not.

- Label: cataract 23
- Definition (quoted): "Any early-onset non-syndromic cataract in which the cause of the disease is a mutation in the CRYBA4 gene."
- Exact synonyms: cataract type 23; CRYBA4 early-onset non-syndromic cataract; CTRCT23; cataract 23; early-onset non-syndromic cataract caused by mutation in CRYBA4
- Xrefs: DOID:0110271; GARD:0024869; MEDGEN:814342; OMIM:610425; UMLS:C3808012
- Parent: MONDO:0011060 (early-onset non-syndromic cataract)
- Causal gene: HGNC:2396 (CRYBA4); inheritance HP:0000006 (autosomal dominant), as listed by Monarch
- Phenotypes listed by Monarch: HP:0007971 (Microcornea), HP:0000482 (Lamellar cataract), HP:0100018 (Nuclear cataract)

## 2. UniProt P53673 (CRBA4_HUMAN, reviewed, 196 aa)

- Function: the protein is a dominant structural component of the vertebrate eye lens. Quoted: "Crystallins are the dominant structural components of the vertebrate eye lens."
- Subunit: homo/heterodimers or higher-order complexes, with oligomer stability via the N-terminal arms (by similarity).
- Domains: four beta/gamma-crystallin "Greek key" motifs at 12–51, 52–98, 105–146 and 147–195. N-terminal arm 2–11; connecting peptide 99–104.
- Disease: CTRCT23 [MIM:610425], a zonular (lamellar) cataract. Sources are PubMed 16960806 and 20577656.
- Natural variants:
  - V36M (dbSNP rs35520672): a polymorphism, not linked to disease in this entry.
  - G64W: CTRCT23 (rs1114167427).
  - L69P: CTRCT23, with cataract and bilateral microphthalmia (rs74315487).
  - T84M (rs4277): a polymorphism.
  - F94S: CTRCT23 (rs74315486).
- PDB: 3LWK (X-ray, 1.70 Å, chain A residues 8–196)
- GO terms:
  - GO:0042802 identical protein binding (IPI)
  - GO:0005212 structural constituent of eye lens (IBA)
  - GO:0043010 camera-type eye development (IMP)
  - GO:0002088 lens development in camera-type eye (IBA)
  - GO:0007601 visual perception (IMP)
- Other cross-references: RefSeq NP_001877.1 / NM_001886.3; Ensembl ENSG00000196431; MIM 123631 (gene) and 610425 (phenotype).

## 3. HGNC (HGNC:2396)

- Symbol: CRYBA4 (approved); name: crystallin beta A4; locus group: protein-coding gene
- Location: 22q12.1
- Entrez Gene: 1413
- Ensembl: ENSG00000196431
- MGI: MGI:102716
- OMIM: 123631
- UniProt: P53673
- MANE Select: ENST00000354760.4 / NM_001886.3

## 4. Mouse ortholog (MGI:102716)

Verified: MGI:102716 is Cryba4 (crystallin, beta A4).

- Mouse NCBI Gene ID: 12959
- Location: Chr5 (GRCm39) 112394359–112400384, minus strand
- Alleles: 15 total in "All Mutations and Alleles" (chemically induced 1, endonuclease-mediated 2, gene trapped 8, radiation induced 1, targeted 3). Two genomic mutations involve Cryba4.
- Phenotypes: 1 phenotype from 1 allele in 1 genetic background; 14 phenotype references
- Human disease link: cataract 23 (DOID:0110271; OMIM:610425)
- The individual allele symbols and names, and which phenotype category is recorded, are not in the extracted text.

## 5. ClinVar, CRYBA4[gene] AND single_gene[prop]

- The esearch returned 114 IDs (Count 114; retmax 300). The gene term alone matches 279 records.
- Classification counts:
  - Uncertain significance: 47
  - Benign: 22
  - Likely benign: 29
  - Benign/Likely benign: 5
  - Pathogenic: 3
  - Likely pathogenic: 3
  - Conflicting classifications: 4
  - Not visible (766809): 1

Key: SS = criteria provided, single submitter; MS = criteria provided, multiple submitters, no conflicts; CC = conflicting; NAC = no assertion criteria. Condition: C23 = Cataract 23; NP = not provided; NS = not specified; IGD = Inborn genetic diseases. AF = allele frequency (source value); "none" means the record has no allele_freq. `*` = summary-derived.

| uid | Accession | Variant | Classification | Review | Condition | AF |
|---|---|---|---|---|---|---|
| 4999784 | VCV004999784.1 | c.464_465delinsAT (p.Pro155His) | Uncertain | SS 2025/02/13 | CRYBA4-related disorder | none |
| 4947293 | VCV004947293.1 | c.443+1G>A | Uncertain | SS 2023/12/18 | NP | 1000G 0.00020 (A) |
| 4947292 | VCV004947292.1 | c.330C>T (p.Phe110=) | Likely benign | SS 2024/11/18 | NS | none |
| 4947291 | VCV004947291.1 | c.215G>A (p.Gly72Asp) | Uncertain | SS 2024/06/12 | NP | none |
| 4869434 | VCV004869434.1 | c.302A>C (p.Asn101Thr) | Uncertain | SS 2026/03/19 | IGD | none |
| 4847004 | VCV004847004.1 | c.386T>C (p.Leu129Pro) | Uncertain | SS 2025/06/11 | C23 | none |
| 4823346 | VCV004823346.5 | c.300+6T>A | Uncertain | SS 2026/02/01 | NP | none |
| 4810247 | VCV004810247.1 | c.217G>A (p.Glu73Lys) | Uncertain | SS 2025/02/06 | C23 | none |
| 4796487 | VCV004796487.1 | c.220T>C (p.Tyr74His) | Pathogenic | SS 2025/10/05 | Early-onset non-syndromic cataract | none |
| 4754762 | VCV004754762.1 | c.77G>A (p.Arg26Gln) | Likely benign | SS 2025/06/06 | C23 | none |
| 4744032* | VCV004744032.1 | c.279C>T (p.Ser93=) | Likely benign | SS 2026/01/24 | not visible | none visible |
| 4730944* | VCV004730944 | c.284G>C (p.Arg95Pro) | Uncertain | SS 2025/11/18 | C23 | none |
| 4717055* | VCV004717055 | c.129T>C (p.Thr43=) | Likely benign | SS 2025/10/14 | C23 | none |
| 4714941* | VCV004714941 | c.236C>A (p.Ala79Asp) | Uncertain | SS 2025/03/12 | C23 | none |
| 4712076* | VCV004712076 | c.579_580delinsTT (p.Arg193_Ile194delinsSerPhe) | Uncertain | SS 2025/07/04 | C23 | none |
| 4529754* | VCV004529754 | c.68A>C (p.Gln23Pro) | Uncertain | SS 2025/05/13 | NP | none |
| 4234586* | VCV004234586 | c.85T>C (p.Phe29Leu) | Uncertain | MS 2025/07/14 | NP; IGD | none |
| 4234585* | VCV004234585 | c.262G>A (p.Ala88Thr) | Uncertain | SS 2025/08/31 | IGD | none |
| 4007152* | VCV004007152 | c.292G>T (p.Ala98Ser) | Uncertain | SS 2025/04/14 | IGD | none |
| 4007150* | VCV004007150 | c.74G>A (p.Arg25Gln) | Uncertain | SS 2025/03/28 | IGD | none |
| 4007149* | VCV004007149 | c.244G>A (p.Gly82Ser) | Uncertain | SS 2025/04/18 | IGD | none |
| 3911514* | VCV003911514 | c.551C>T (p.Pro184Leu) | Likely benign | SS 2025/02/16 | NS | none |
| 3836563* | VCV003836563 | c.55G>A (p.Glu19Lys) | Uncertain | SS 2025/01/03 | IGD | none |
| 3716033* | VCV003716033 | c.472C>A (p.Arg158=) | Likely benign | SS 2024/04/25 | C23 | none |
| 3715282* | VCV003715282 | c.219A>C (p.Glu73Asp) | Uncertain | SS 2024/11/06 | C23 | none |
| 3704651* | VCV003704651 | c.158C>T (p.Ala53Val) | Uncertain | SS 2024/09/16 | C23 | none |
| 3667958* | VCV003667958 | c.331G>A (p.Glu111Lys) | Uncertain | SS 2025/08/11 | C23 | none |
| 3393668* | VCV003393668 | c.190G>C (p.Gly64Arg) | Uncertain | SS 2024/07/03 | NP | none |
| 3381932* | VCV003381932 | c.169T>C (p.Phe57Leu) | Uncertain | SS (date placeholder) | C23 | none |
| 3347582* | VCV003347582 | c.475G>A (p.Gly159Arg) | Uncertain | NAC 2024/06/25 | CRYBA4-related disorder | none |
| 3269654* | VCV003269654 | c.448G>A (p.Val150Ile) | Uncertain | SS 2024/03/18 | IGD | none |
| 3077708* | VCV003077708 | c.31C>A (p.Pro11Thr) | Uncertain | SS 2023/10/17 | IGD | none |
| 3077707* | VCV003077707 | c.319C>G (p.Leu107Val) | Uncertain | SS 2024/01/04 | IGD | gnomAD exomes 0.00000 |
| 3019176* | VCV003019176 | c.504C>G (p.His168Gln) | Uncertain | SS 2023/06/06 | C23 | TOPMed 0.00000; gnomAD 0.00001 |
| 2919001* | VCV002919001 | c.384C>T (p.Ser128=) | Likely benign | SS 2024/02/23 | C23 | gnomAD exomes 0.00001; TOPMed 0.00003 |
| 2910324* | VCV002910324 | c.258C>T (p.Tyr86=) | Likely benign | SS 2023/03/28 | not visible | gnomAD exomes 0.00000 |
| 2892141 | VCV002892141.3 | c.40-11del | Benign | SS 2025/06/03 | C23 | none |
| 2865997 | VCV002865997.3 | c.60C>T (p.Asp20=) | Likely benign | SS 2023/10/29 | C23 | TOPMed 0.00005; gnomAD 0.00006; ExAC 0.00007; gnomAD exomes 0.00007; ESP 0.00008 |
| 2863146 | VCV002863146.3 | c.211C>T (p.Arg71Ter) | Uncertain | SS 2023/07/26 | C23 | ExAC 0.00004; ESP 0.00008; gnomAD 0.00008; TOPMed 0.00036; 1000G 0.00040 (T) |
| 2847247 | VCV002847247.3 | c.300+1del | Uncertain | SS 2023/03/18 | C23 | gnomAD exomes 0.00000 |
| 2776090 | VCV002776090.3 | c.345C>T (p.Phe115=) | Benign | SS 2023/02/26 | C23 | gnomAD 0.00066; TOPMed 0.00075; ESP 0.00115; 1000G 0.00020 (T) |
| 2747308 | VCV002747308.4 | c.510C>T (p.Ser170=) | Likely benign | MS 2025/04/19 | C23; NS | gnomAD 0.00001; ExAC 0.00002; gnomAD exomes 0.00002; TOPMed 0.00003; 1000G 0.00020 (T) |
| 2706094 | VCV002706094.3 | c.90G>A (p.Thr30=) | Likely benign | SS 2024/09/06 | C23 | gnomAD 0.00001; gnomAD exomes 0.00002; TOPMed 0.00002; ExAC 0.00004 |
| 2697293 | VCV002697293.3 | c.27G>A (p.Ala9=) | Likely benign | SS 2023/11/15 | C23 | gnomAD 0.00002; TOPMed 0.00002; gnomAD exomes 0.00003; ExAC 0.00004 |
| 2414161* | VCV002414161 | c.159-21_159-20inv | Likely benign | SS 2021/12/23 | C23 | none |
| 2377228* | VCV002377228 | c.89C>T (p.Thr30Met) | Conflicting | CC 2023/06/24 | IGD; C23 | ExAC 0.00006; gnomAD exomes 0.00006; ESP 0.00015; gnomAD 0.00026; TOPMed 0.00031 |
| 2371567* | VCV002371567 | c.85T>A (p.Phe29Ile) | Uncertain | SS 2021/07/06 | IGD | gnomAD 0.00010; ESP 0.00015 |
| 2169242* | VCV002169242 | c.318G>A (p.Arg106=) | Likely benign | SS 2025/10/29 | C23 | ExAC 0.00001; gnomAD exomes 0.00002; gnomAD 0.00015; TOPMed 0.00028 |
| 2079033* | VCV002079033 | c.40-11T>C | Likely benign | SS 2023/07/17 | C23 | TOPMed 0.00005; gnomAD 0.00004 |
| 2077967* | VCV002077967 | c.540C>A (p.Gly180=) | Likely benign | SS 2022/09/27 | C23 | TOPMed 0.00000; gnomAD exomes 0.00000 |
| 2040983* | VCV002040983 | c.34T>A (p.Trp12Arg) | Uncertain | SS 2022/04/24 | C23 | gnomAD exomes 0.00001; ExAC 0.00002; TOPMed 0.00002 |
| 2020622* | VCV002020622 | c.169T>A (p.Phe57Ile) | Uncertain | SS 2022/07/30 | C23 | none |
| 2013236* | VCV002013236 | c.442G>T (p.Ala148Ser) | Uncertain | SS 2023/08/04 | C23 | none |
| 1994922* | VCV001994922 | c.108G>A (p.Val36=) | Likely benign | MS 2026/11/01 | C23; NP | gnomAD 0.00004; gnomAD exomes 0.00004; TOPMed 0.00004; ExAC 0.00007 |
| 1801179* | VCV001801179 | c.284G>A (p.Arg95Gln) | Uncertain | SS 2022/05/26 | NP | gnomAD 0.00001; ExAC 0.00003 |
| 1477377* | VCV001477377 | c.148del (p.Val49_Leu50insTer) | Conflicting | CC 2025/12/01 | C23; CRYBA4-related disorder | none |
| 1399289* | VCV001399289 | c.300+2T>C | Uncertain | SS 2022/01/15 | C23 | ExAC 0.00003; gnomAD 0.00003; gnomAD exomes 0.00005; TOPMed 0.00005; ESP 0.00008 |
| 1343240 | VCV001343240.3 | c.277T>C (p.Ser93Pro) | Likely pathogenic | SS 2021/08/11 | C23 | none |
| 1328690 | VCV001328690.3 | c.325A>G (p.Ile109Val) | Uncertain | MS 2024/10/16 | NP; IGD | gnomAD exomes 0.00000, 0.00001; gnomAD 0.00003, 0.00004; TOPMed 0.00003; ESP 0.00008 |
| 1313722 | VCV001313722.2 | c.521A>G (p.Lys174Arg) | Uncertain | SS 2020/12/02 | NP | gnomAD exomes 0.00000, 0.00001; ExAC 0.00001; gnomAD 0.00001; TOPMed 0.00001 |
| 1281925 | VCV001281925.2 | c.39+166T>C | Benign | MS 2018/09/05 | NP | gnomAD 0.04351, 0.04493; TOPMed 0.03819; 1000G 0.06190 (C) |
| 1257711 | VCV001257711.3 | c.158+182A>T | Benign | MS 2018/09/05 | NP | gnomAD 0.04340, 0.04486; TOPMed 0.03804; 1000G 0.06150 (T) |
| 1245680 | VCV001245680.2 | c.300+295dup | Benign | SS 2019/11/06 | NP | none |
| 1239656 | VCV001239656.4 | c.158+58C>T | Benign | MS 2018/09/05 | NP | TOPMed 0.02594; gnomAD 0.03189, 0.03402; gnomAD exomes 0.03528; 1000G 0.05012 (T) |
| 1238656 | VCV001238656.4 | c.158+171C>T | Benign | MS 2018/07/31 | NP | gnomAD 0.03246, 0.03449; TOPMed 0.03698; 1000G 0.04413 (T) |
| 1235868* | VCV001235868.4 | c.159-36C>T | Benign | MS 2018/09/05 | NP | gnomAD exomes 0.04573, 0.06019; ESP 0.05398; TOPMed 0.05751; ExAC 0.05910; gnomAD 0.06355, 0.06427; 1000G 0.07388 (T) |
| 1231985* | VCV001231985 | c.159-87C>T | Benign | MS 2018/09/05 | NP | gnomAD exomes 0.04255; TOPMed 0.05756; gnomAD 0.06362, 0.06433; 1000G 0.07408 (T) |
| 1221976* | VCV001221976 | c.300+295del | Benign | SS 2019/05/14 | NP | none |
| 1221696* | VCV001221696 | c.40-44G>A | Benign | MS 2018/09/05 | NP | ESP 0.03489; 1000G 0.06170 (A) |
| 1218276* | VCV001218276 | c.-12-40G>A | Likely benign | SS 2019/02/05 | NP | gnomAD exomes 0.00110; gnomAD 0.01094, 0.01161; ESP 0.01223; TOPMed 0.01225; 1000G 0.01178 (A) |
| 1214797* | VCV001214797 | c.444-64C>G | Likely benign | SS 2019/04/24 | NP | 1000G 0.00879 (G) |
| 1190622* | VCV001190622 | c.300+271G>A | Likely benign | SS 2018/11/10 | NP | TOPMed 0.01955; gnomAD 0.01965, 0.02040; 1000G 0.01278 (A) |
| 1188177* | VCV001188177 | NC_000022.11:g.26630711G>A | Likely benign | SS 2020/01/10 | NP | gnomAD exomes 0.00042; gnomAD 0.00335, 0.00352; TOPMed 0.00377; 1000G 0.00399 (A) |
| 1186349* | VCV001186349 | c.158+198A>G | Likely benign | MS 2018/06/28 | NP | TOPMed 0.00209; gnomAD 0.00291, 0.00297; 1000G 0.00280 (G) |
| 1181728* | VCV001181728 | c.40-156G>A | Benign | SS 2018/09/05 | NP | TOPMed 0.03819; gnomAD 0.04355, 0.04500; 1000G 0.06170 (A) |
| 1140147* | VCV001140147 | c.81C>T (p.His27=) | Likely benign | SS 2020/01/03 | C23 | TOPMed 0.00000; ExAC 0.00001; gnomAD 0.00001; gnomAD exomes 0.00001; ESP 0.00008 |
| 1027167* | VCV001027167 | c.26C>T (p.Ala9Val) | Uncertain | SS 2024/04/29 | C23 | gnomAD 0.00003, 0.00005; TOPMed 0.00005; ExAC 0.00009; 1000G 0.00040 (T) |
| 1024884* | VCV001024884 | c.214G>A (p.Gly72Ser) | Uncertain | SS 2020/01/25 | C23 | none |
| 965311* | VCV000965311 | c.198_200del (p.Gln66_Tyr67delinsHis) | Likely pathogenic | SS 2020/04/08 | C23 | none |
| 964315* | VCV000964315 | c.169T>G (p.Phe57Val) | Uncertain | MS 2022/03/08 | C23; NP | none |
| 962636* | VCV000962636 | c.136T>C (p.Ser46Pro) | Uncertain | SS 2020/02/17 | C23 | none |
| 947630* | VCV000947630 | c.464C>T (p.Pro155Leu) | Uncertain | SS 2019/06/19 | C23 | gnomAD exomes 0.00000, 0.00001; TOPMed 0.00000; ExAC 0.00001; gnomAD 0.00001 |
| 934986* | VCV000934986 | c.575G>C (p.Arg192Pro) | Uncertain | SS 2024/04/13 | C23 | TOPMed 0.00001 |
| 856281* | VCV000856281 | c.262G>T (p.Ala88Ser) | Conflicting | CC 2024/12/24 | C23; IGD | TOPMed 0.00001; ExAC 0.00002; gnomAD 0.00002 |
| 798145* | VCV000798145 | c.158+1G>A | Likely benign | SS 2022/08/30 | C23 | gnomAD 0.00004, 0.00005; gnomAD exomes 0.00005; ExAC 0.00002; TOPMed 0.00006 |
| 767515* | VCV000767515 | c.40-5C>T | Benign | SS 2019/12/31 | C23 | gnomAD 0.00003; TOPMed 0.00009 |
| 767345* | VCV000767345 | c.105C>T (p.Ser35=) | Likely benign | SS 2018/08/16 | NP | gnomAD 0.00001; TOPMed 0.00001 |
| 766809* | VCV000766809 | c.290C>T (p.Ala97Val) | not visible | not visible | not visible | gnomAD 0.00015; gnomAD exomes 0.00016 (partial) |
| 744680 | VCV000744680.3 | c.243C>T (p.Gly81=) | Likely benign | SS 2018/04/24 | NP | gnomAD 0.00001; ExAC 0.00002; TOPMed 0.00002 |
| 738143 | VCV000738143.7 | c.40-7G>T | Likely benign | SS 2021/08/17 | C23 | gnomAD 0.00001; ExAC 0.00001; gnomAD exomes 0.00004; TOPMed 0.00004 |
| 737219 | VCV000737219.3 | c.443+7G>A | Likely benign | SS 2018/01/09 | NP | gnomAD 0.00001; TOPMed 0.00002; 1000G 0.00020 (T) |
| 732871 | VCV000732871.5 | c.61G>A (p.Gly21Ser) | Conflicting | CC 2025/08/22 | IGD; C23 | TOPMed 0.00005; gnomAD 0.00007, 0.00013; gnomAD exomes 0.00011, 0.00020; ExAC 0.00026; 1000G 0.00080 (A) |
| 702551 | VCV000702551.4 | c.420G>A (p.Gly140=) | Likely benign | SS 2025/04/05 | C23 | gnomAD exomes 0.00001, 0.00004; ExAC 0.00003; TOPMed 0.00004; gnomAD 0.00005, 0.00006 |
| 702372 | VCV000702372.35 | c.465G>A (p.Pro155=) | Benign/Likely benign | MS 2025/11/06 | NP; NS; C23 | gnomAD 0.00111; gnomAD exomes 0.00130; ExAC 0.00131; TOPMed 0.00141; ESP 0.00146; 1000G 0.00080 (A) |
| 702288 | VCV000702288.15 | c.216C>T (p.Gly72=) | Benign/Likely benign | MS 2025/10/29 | C23; NS; NP | ExAC 0.00127; gnomAD exomes 0.00150, 0.00259; gnomAD 0.00176, 0.00179; TOPMed 0.00192; ESP 0.00208; 1000G 0.00100 (T) |
| 677231* | VCV000677231.2 | c.159-44G>A | Benign | MS 2018/06/19 | NP | gnomAD 0.14871, 0.15438; gnomAD exomes 0.15196, 0.18103; ESP 0.13755; TOPMed 0.15494; ExAC 0.17971; 1000G 0.20627 |
| 677163* | VCV000677163.2 | c.40-70C>T | Benign | MS 2018/06/19 | NP | gnomAD 0.32606, 0.33303; TOPMed 0.33849; 1000G 0.35004 |
| 674008* | VCV000674008.2 | c.443+110C>T | Benign | MS 2018/06/19 | NP | gnomAD exomes 0.16065; gnomAD 0.21168, 0.21283; TOPMed 0.22246; 1000G 0.27216 |
| 667637* | VCV000667637.2 | c.159-256A>G | Benign | MS 2018/06/19 | NP | gnomAD 0.27253, 0.27485; TOPMed 0.27726; 1000G 0.34525 |
| 661895* | VCV000661895.9 | c.227G>C (p.Ser76Thr) | Uncertain | SS 2024/10/23 | C23 | gnomAD 0.00001; gnomAD exomes 0.00001, 0.00006; TOPMed 0.00001; ExAC 0.00007 |
| 658406* | VCV000658406.12 | c.65T>C (p.Phe22Ser) | Uncertain | MS 2025/10/23 | CRYBA4-related disorder; IGD; C23 | none |
| 566141* | VCV000566141.9 | c.352A>G (p.Lys118Glu) | Uncertain | SS 2017/07/14 | C23 | gnomAD 0.00001; gnomAD exomes 0.00001; TOPMed 0.00000 |
| 474086* | VCV000474086.16 | c.324A>T (p.Thr108=) | Benign/Likely benign | MS 2026/01/12 | NP; C23 | ESP 0.00038; gnomAD exomes 0.00140, 0.00616; gnomAD 0.00206, 0.00225; ExAC 0.00466; TOPMed 0.00503; 1000G 0.00619 |
| 474085* | VCV000474085.20 | c.307C>T (p.Arg103Cys) | Benign/Likely benign | MS 2025/06/13 | NP; C23 | gnomAD 0.00265; TOPMed 0.00277; ESP 0.00331; 1000G 0.00419 |
| 427575* | VCV000427575.2 | c.190G>T (p.Gly64Trp) | Pathogenic | NAC 2017/10/20 | C23 | none |
| 392942* | VCV000392942.4 | c.137C>A (p.Ser46Tyr) | Uncertain | SS 2020/10/27 | NP | none |
| 258489* | VCV000258489.12 | c.444-18G>A | Benign | MS 2026/01/19 | NP; C23; NS | ESP 0.02253; TOPMed 0.02577; gnomAD 0.03174, 0.03380; gnomAD exomes 0.03370, 0.04498; ExAC 0.04387; 1000G 0.04812 |
| 258488* | VCV000258488.12 | c.300+3A>G | Benign | MS 2026/01/19 | C23; NS; NP | gnomAD exomes 0.04666, 0.06051; ESP 0.05428; TOPMed 0.05764; ExAC 0.05933; gnomAD 0.06378, 0.06447; 1000G 0.07408 |
| 258487* | VCV000258487.16 | c.171T>C (p.Phe57=) | Benign | MS 2026/02/02 | C23; NP; NS | gnomAD exomes 0.85659, 0.89592; ESP 0.87337; gnomAD 0.88601, 0.88829; TOPMed 0.88870; ExAC 0.89265; 1000G 0.07628 |
| 258486* | VCV000258486.14 | c.159-20A>G | Benign | MS 2026/02/02 | NS; C23; NP | gnomAD exomes 0.49492, 0.51270; ExAC 0.51492; TOPMed 0.56959; ESP 0.57127; gnomAD 0.57470, 0.57999; 1000G 0.41174 |
| 258485* | VCV000258485.15 | c.106G>A (p.Val36Met) | Benign | MS 2026/01/19 | C23; NS; NP | TOPMed 0.01393; gnomAD 0.01675, 0.01724; ExAC 0.01733; gnomAD exomes 0.01739, 0.02141; ESP 0.01938; 1000G 0.00899 |
| 217347* | VCV000217347.50 | c.40-1G>C | Benign/Likely benign | MS 2026/02/01 | NP; C23 | ExAC 0.00323; gnomAD exomes 0.00334, 0.00556; TOPMed 0.00356; gnomAD 0.00358, 0.00362; ESP 0.00400; 1000G 0.00180 |
| 16947* | VCV000016947.2 | c.206T>C (p.Leu69Pro) | Likely pathogenic | SS 2024/11/18 | CRYBA4-related disorders | none |
| 16946* | VCV000016946.1 | c.281T>C (p.Phe94Ser) | Pathogenic | NAC 2006/10/01 | C23 | none |

## URLs read

- https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0012489&ontology=mondo
- https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012489
- https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0012489
- https://rest.uniprot.org/uniprotkb/P53673.txt
- https://rest.genenames.org/fetch/symbol/CRYBA4
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&retmax=300&term=CRYBA4[gene]+AND+single_gene[prop]
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi (two ID batches of 57, read in part with offsets)
- https://www.informatics.jax.org/marker/MGI:102716

Failed: the OMIM entries (403), the NCBI Gene 1413 page (reCAPTCHA), and the Monarch web page (no data).

The PubMed and PMC web pages show bot checks. NCBI's E-utilities and Europe PMC are the documented routes for automated access, so I'll read the full texts and remaining abstracts through those.

Three of the nine full-text records failed with HTTP 500 (items 1, 4 and 9), and I did not retry them because 500 is not a retryable status. Sending those URLs again will fail the same way. Item 9 has only the PubMed abstract. Quotes are under 125 characters. Where a fact comes from the page's model-generated summary rather than verbatim text, I say so.

**1. PMC1592554 (Billingsley 2006): failed.** `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1592554/fullTextXML` returned HTTP 500, so nothing from the article is available. Two secondary mentions in other papers:
- Zhou (PMC2890555) attributes c.317T>C and c.242T>C to Billingsley, in "a large Indian family with an autosomal dominant cataract phenotype."
- Kumar (PMC3850972, Table 4) lists CRYBA4 c.206T>C p.L69P, AD, India, cataract phenotype "? (Microphthalmia)." This does not match the variants Zhou attributes to Billingsley, so treat it as unverified.

**2. PMC2890555 (Zhou 2010, Mol Vis 16:1019, G64W): read verbatim.**
- Phenotype: "congenital nuclear cataract and microcornea" in affected members.
- Family: three generations, 15 members; nine took part (two affected males, seven unaffected).
- Ages: vision decrease "before two years old." Proband is a 7-year-old boy. Father's age is not given.
- Surgery: proband had "a cataract extraction in another hospital." Both affected members had "operations for bilateral congenital cataract" (Figure 1 caption).
- Corneal diameter: 9.5 mm in both affected. Unaffected members 11.5 to 11.8 mm (Table 1).
- Axial length: proband 23.4 (OD) and 24.2 (OS) mm; father 24.6 and 25.2 mm.
- Visual acuity and nystagmus: not reported in the text I read.
- Controls: 100 normal controls (54 male, 46 female, ages 2 to 42). The variant was "not detected in the healthy members of this family or in any of the normal control subjects."
- Check: the paper gives c.225G>T for G64W. Codon 64 spans c.190 to 192 in standard CDS numbering, and Kumar's Table 4 lists c.190G>T. The c.225 label looks inconsistent. This is my own arithmetic, not a source statement.

**3. PMC3850972 (Kumar 2013, Mol Vis 19:2436, p.Y67N): read verbatim.**
- Phenotype: "CRYBA4:p.Y67N was found in two cases affected with bilateral nuclear cataract." Sex and ages are not given.
- Inheritance: not stated for Y67N. The cohort is described as "All cases enrolled were sporadic," so no pedigree is reported.
- Predictions (Table 2, column order PolyPhen/SIFT/MutationTaster): 3.084 / 0.00 / DC. The text says "Computational assessment showed CRYBA4:p.Y67N was pathogenic."
- Controls: "None of the variations (CRYBA4:p.T84A, CRYBA4:p.Y67N) were found in the controls."
- Modelling (from the model summary, not verbatim): the mutation "does not affect the conformation" of the region, and the authors infer increased flexibility.
- Parental testing (from the model summary, not verbatim): not addressed.

**4. PMC6755416 (Wang 2019, CRYBA4 c.169T>C F57L): failed.** HTTP 500, so no phenotype or family size is available.

**5. PMID 39994538, PMCID PMC11853334 (Sun 2025, BMC Ophthalmol 25:94): read verbatim (Tables 1 and 2).**
- Variant: CRYBA4 c.464C>T, p.P155L, family 3, novel.
- Phenotype (Table 1, family 3 proband): "Embryonic nuclear cataract." Age of onset listed as "35y." "L Lensectomy + IOL/41y." Corneal diameter 11.5 (R) and 11.4 (L) mm at 41 years. Axial length 22.99 mm each eye. Also "BL Shallow Anterior Chamber" and "BL Ciliary Body Cyst." Cataract laterality is not stated beyond the left-eye surgery.
- ACMG (Table 2): "VUS (PM1 + PM2 + PP3)." Also CADD 26.5, REVEL 0.79, AlphaMissense 0.68, gnomAD4 exome 5.5e-6.
- Inheritance: "N/K" in Table 2. Parental data not obtained (from the model summary, not verbatim).

**6. PMID 28450710, PMCID PMC5430819 (Zhai 2017, Sci Rep 7:1219): read verbatim.**
- Variant: CRYBA4 c.26C>T, p.A9V, heterozygous missense, family 1, novel.
- Phenotype: male, age 38 at examination, "Anterior polar cataract." Laterality, surgery and onset are not stated.
- Segregation: "Our results confirmed that this mutation is cosegregated with congenital cataracts within the family." The paper describes a dominant pattern. Family size is in the pedigree image, which I did not read.
- Controls: 0/100.
- Predictions: SIFT 0.66, PolyPhen-2 0. The paper's own thresholds are SIFT below 0.05 and PolyPhen-2 above 0.75, so these scores do not call it damaging. The classification rests on cosegregation.

**7. PMID 28418495, PMCID PMC5397132 (Chen 2017, IOVS 58:2207): read verbatim.**
- Variant: homozygous c.440G>T, p.(Gly147Val), CRYBA4 exon 5, family 60038, "a novel homozygous" change.
- Inheritance: autosomal recessive.
- Phenotype: cataract type, laterality and ages are not in the text I read. The family data are in Table 3 and the pedigree in Figure 2. Both are images that I could not read.
- Controls: the paper uses 96 control individuals in its pathogenicity criteria. The family-specific control result is not in the text I read.

**8. PMID 33594837, PMCID PMC8104166 (Yu 2021, Mol Genet Genomic Med 9:e1617): read verbatim.**
- Variant: CRYBA4 c.41T>A, p.M14K, family 5. Described as "a congenital snow-like cataract family."
- Family size: "two affected and two unaffected individuals."
- Phenotype: proband II:1 has "bilateral snowflake-like opacities in lens cortex." Mother I:2 has a "milder but similar cataract phenotype."
- Ages, surgery and visual acuity for family 5: not stated in the text I read.
- Inheritance: all families had "autosomal dominant mode of inheritance." The variant showed "complete co-segregation" with disease.
- Controls: "not detected in 100 normal controls."

**9. PMID 28272538, PMCID PMC5477362 (Siggs 2017, Eur J Hum Genet 25:711): full text failed.** HTTP 500. The abstract from the PubMed search record is all I have.
- Phenotype: "autosomal dominant isolated congenital cataract," with a pedigree linked to chromosome 22.
- Mechanism: copy-number analysis "revealed a duplication spanning both CRYBB1 and CRYBA4." Per the abstract, "the CRYBA4 duplication was complete" while the CRYBB1 duplication was not.
- Duplication size and CRYBA4 copy number: not in the abstract. Not obtained.

**Notes on reliability.** The model summaries of the Zhou and Sun full texts were wrong about content that was present in the verbatim text, so I relied on the verbatim text there.

**URLs read**
- `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2890555/fullTextXML`
- `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3850972/fullTextXML` (offset 0 and 39914)
- `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11853334/fullTextXML`
- `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5430819/fullTextXML`
- `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5397132/fullTextXML`
- `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8104166/fullTextXML`
- Search records (for PMCIDs and the item 9 abstract): `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:<PMID>&format=json&resultType=core` for PMIDs 39994538, 28450710, 28418495, 33594837 and 28272538

**Failed (HTTP 500):** `PMC1592554/fullTextXML`, `PMC6755416/fullTextXML`, `PMC5477362/fullTextXML`.

# Cataract 23 (CTRCT23; MONDO:0012489; OMIM 610425): Disease Characteristics Report

**Summary.** Cataract 23 is a rare, early-onset, usually non-syndromic Mendelian cataract. It is caused by germline variants in **CRYBA4** (HGNC:2396, 22q12.1), which encodes the lens structural protein βA4-crystallin. Inheritance is typically autosomal dominant. Most reported variants are missense. The best-studied ones destabilise the protein, promote aggregation, or disrupt pairing with βB-crystallin partners. Some patients also have microcornea or microphthalmia.

**Points to weigh before populating the knowledge base**
- **Few families are published, and curators disagree on evidence strength.** GenCC submissions for the dominant disease range from Moderate to Definitive ([GenCC](https://thegencc.org/genes/HGNC:2396)). A 2026 curation of 13 crystallin genes rated CRYBA4 only "Limited" ([PMID 42091610](https://pubmed.ncbi.nlm.nih.gov/42091610/)). ClinGen has not published a curation ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:2396)).
- **Several published "causal" variants are weak.** p.Ala9Val and p.Pro155Leu are examples (section 4).
- **Much evidence is borrowed.** Treatment, prognosis and epidemiology data come from congenital cataract generally and are labelled as such.

**Scope and source limits**
- OMIM refused automated access, so OMIM content was not read directly.
- Only abstracts were available for the founding paper (PMID 16960806), the F57L family paper (PMID 31555371) and the duplication paper (PMID 28272538).
- Quotes were retrieved through a fetch tool as short fragments. Check them against PubMed before storing them as exact-match evidence.

---

## 1. Disease Information

**Overview.** MONDO defines the disease as "Any early-onset non-syndromic cataract in which the cause of the disease is a mutation in the CRYBA4 gene" ([OLS/MONDO](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012489)). UniProt describes it as a zonular (lamellar) cataract ([UniProt P53673](https://rest.uniprot.org/uniprotkb/P53673.txt)).

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0012489 (cataract 23) | [OLS](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0012489&ontology=mondo) |
| MONDO parent | MONDO:0011060 (early-onset non-syndromic cataract) | same |
| OMIM | 610425 (phenotype); 123631 (gene) | [UniProt](https://rest.uniprot.org/uniprotkb/P53673.txt) |
| Disease Ontology | DOID:0110271 | [DO](https://disease-ontology.org/term/DOID:0110271) |
| ICD-10-CM | Q12.0 | [DO](https://disease-ontology.org/term/DOID:0110271) |
| UMLS / MedGen / GARD | C3808012 / 814342 / 0024869 | OLS record above |
| Orphanet (broader entities linked to CRYBA4) | 1377, cataract-microcornea syndrome; 441452, early-onset lamellar cataract | [GenCC](https://thegencc.org/genes/HGNC:2396) |
| ICD-11, MeSH | No disease-specific code retrieved | – |

**Synonyms:** cataract type 23; CTRCT23; CRYBA4 early-onset non-syndromic cataract; early-onset non-syndromic cataract caused by mutation in CRYBA4; lamellar cataract 23 (OLS and DO records above).

**Type of information.** The identifiers come from aggregated resources. The clinical detail comes from individual families and small sequencing cohorts, not from EHR data.

---

## 2. Etiology

**Causal factor (human genetic evidence).** The founding study mapped dominant cataract in a large Indian family to chromosome 22, with "maximum LOD score of 3.20" at marker D22S1167. It found an exon 4 variant "that segregated with the disease status." The authors called it "the first report linking mutations in CRYBA4 to cataractogenesis and microphthalmia" ([PMID 16960806](https://pubmed.ncbi.nlm.nih.gov/16960806/), 2006).

**Genetic risk factors**
- The main risk factor is a heterozygous pathogenic CRYBA4 variant, or an affected parent.
- One family had a homozygous variant with recessive inheritance (section 4).
- Common variation may also matter for paediatric cataract more broadly. In an Indian study of 141 cases and 107 controls, "The A-C-T haplotype (rs2071861, rs5752083, and rs5996863) was found to be a significant risk factor" ([PMID 34304179](https://pubmed.ncbi.nlm.nih.gov/34304179/), 2021). This is association evidence and does not establish CTRCT23.

**Environmental risk, protective factors and gene–environment interaction.** I found no CTRCT23-specific evidence for any of these. A review of cataract genetics proposes that severe mutations cause congenital cataract directly, while milder variants increase susceptibility to environmental stress and contribute to age-related cataract ([PMC6791712](https://pmc.ncbi.nlm.nih.gov/articles/PMC6791712); PMID 31525139, 2019). Whether this applies to mild CRYBA4 alleles is untested.

---

## 3. Phenotypes

Reliable percentages cannot be calculated from so few families. The counts below are per report.

| Phenotype | HPO term | Evidence in CRYBA4 cases |
|---|---|---|
| Early-onset cataract, usually bilateral | HP:0000519 (Developmental cataract) | Core feature |
| Lamellar/zonular cataract | HP:0007971 (Lamellar cataract); HP:0010920 (Zonular cataract) | Disease-level description ([UniProt](https://rest.uniprot.org/uniprotkb/P53673.txt)) |
| Nuclear cataract | HP:0100018 (Nuclear cataract) | Both affected members of the G64W family ([PMC2890555](https://pmc.ncbi.nlm.nih.gov/articles/PMC2890555)); two sporadic Y67N cases, bilateral ([PMC3850972](https://pmc.ncbi.nlm.nih.gov/articles/PMC3850972)) |
| Snowflake-like cortical opacities | No exact term identified | M14K family: "bilateral snowflake-like opacities in lens cortex" in the proband, milder in the mother ([PMID 33594837](https://pubmed.ncbi.nlm.nih.gov/33594837/)) |
| Anterior polar cataract | HP:0001134 (Anterior polar cataract) | One family with A9V, a doubtful variant ([PMID 28450710](https://pubmed.ncbi.nlm.nih.gov/28450710/)) |
| Microcornea | HP:0000482 (Microcornea) | 2/2 affected with G64W: corneal diameter 9.5 mm versus 11.5–11.8 mm in unaffected relatives ([PMC2890555](https://pmc.ncbi.nlm.nih.gov/articles/PMC2890555)) |
| Microphthalmia | HP:0000568 (Microphthalmia) | One patient with L69P, from a screen of 32 microphthalmia patients ([PMID 16960806](https://pubmed.ncbi.nlm.nih.gov/16960806/)); bilateral per [UniProt](https://rest.uniprot.org/uniprotkb/P53673.txt) |
| Reduced vision | HP:0007663 (Reduced visual acuity); HP:0000505 (Visual impairment) | G64W: vision decline "before two years old" ([PMC2890555](https://pmc.ncbi.nlm.nih.gov/articles/PMC2890555)) |

**Characteristics**
- **Onset:** congenital to early childhood. HP:0003577 (Congenital onset) and HP:0003593 (Infantile onset) are reasonable annotations.
- **Severity:** variable. Both G64W patients needed bilateral surgery. In the M14K family, mother and child differed in severity.
- **Progression:** no natural-history data were found.
- **Axial length:** eyes in the G64W family were not short (23.4–25.2 mm). The small cornea there is therefore not explained by a small eye ([PMC2890555](https://pmc.ncbi.nlm.nih.gov/articles/PMC2890555)).

**Secondary features.** These are expected from congenital cataract generally and are not documented as CRYBA4-specific: HP:0000646 (Amblyopia), HP:0000639 (Nystagmus), HP:0000486 (Strabismus), HP:0000501 (Glaucoma, mainly after surgery) and HP:0000555 (Leukocoria).

**Quality of life (congenital cataract generally)**
- In 41 children assessed at least 6 years after diagnosis, mean PedsQL self-report was 75.85 (SD 15.56). Psychosocial scores (72.93) were lower than physical scores (80.76) ([PMID 17244652](https://pubmed.ncbi.nlm.nih.gov/17244652/), 2007).
- A study of 72 children treated for cataract concluded that it has a marked long-term impact on functional vision and quality of life ([PMID 28128793](https://pubmed.ncbi.nlm.nih.gov/28128793/), 2017).

---

## 4. Genetic/Molecular Information

**Gene.** CRYBA4, crystallin beta A4: HGNC:2396; NCBI Gene 1413; Ensembl ENSG00000196431; OMIM 123631; MANE transcript NM_001886.3 ([HGNC](https://rest.genenames.org/fetch/symbol/CRYBA4)).

**Protein.** βA4-crystallin has 196 residues and four Greek-key motifs. A crystal structure exists (PDB 3LWK, 1.70 Å) ([UniProt P53673](https://rest.uniprot.org/uniprotkb/P53673.txt)).

### Published disease-associated variants

Numbering follows NM_001886.3. Early papers used an older cDNA numbering offset: F94S was c.317T>C, L69P was c.242T>C and G64W was c.225G>T.

| Variant | Family/patient evidence | Functional evidence | ClinVar | Assessment |
|---|---|---|---|---|
| c.281T>C, p.Phe94Ser | Large Indian dominant family, linkage plus segregation ([16960806](https://pubmed.ncbi.nlm.nih.gov/16960806/)) | Severe aggregation ([41823501](https://pubmed.ncbi.nlm.nih.gov/41823501/)) | Pathogenic, no assertion criteria ([16946](https://www.ncbi.nlm.nih.gov/clinvar/variation/16946/)) | Strong |
| c.206T>C, p.Leu69Pro | One microphthalmia patient ([16960806](https://pubmed.ncbi.nlm.nih.gov/16960806/)) | Severe aggregation ([41823501](https://pubmed.ncbi.nlm.nih.gov/41823501/)) | Likely pathogenic ([16947](https://www.ncbi.nlm.nih.gov/clinvar/variation/16947/)) | Good function, single case |
| c.190G>T, p.Gly64Trp | Chinese father and son; absent in 7 unaffected relatives and 100 controls ([20577656](https://pubmed.ncbi.nlm.nih.gov/20577656/)) | Misfolding, loss of CRYBB1 binding ([31254514](https://pubmed.ncbi.nlm.nih.gov/31254514/)) | Pathogenic, no assertion criteria ([427575](https://www.ncbi.nlm.nih.gov/clinvar/variation/427575/)) | Good |
| c.71G>T, p.Gly24Val | Five-generation Chinese family, co-segregating ([35840783](https://pubmed.ncbi.nlm.nih.gov/35840783/)) | Reduced CRYBB1 binding | Not seen in the ClinVar set retrieved | Good |
| c.41T>A, p.Met14Lys | 2 affected, 2 unaffected; absent in 100 controls ([33594837](https://pubmed.ncbi.nlm.nih.gov/33594837/)) | None found | Not seen | Limited |
| c.169T>C, p.Phe57Leu | One of six Chinese families ([31555371](https://pubmed.ncbi.nlm.nih.gov/31555371/)) | Predicted pathogenic only | Uncertain ([3381932](https://www.ncbi.nlm.nih.gov/clinvar/variation/3381932/)) | Limited |
| p.Tyr67Asn | Two sporadic Indian cases, absent in controls ([24319337](https://pubmed.ncbi.nlm.nih.gov/24319337/)) | Mild disruption only ([41823501](https://pubmed.ncbi.nlm.nih.gov/41823501/)) | Not seen | Limited |
| c.440G>T, p.Gly147Val, **homozygous** | One Pakistani recessive family ([28418495](https://pubmed.ncbi.nlm.nih.gov/28418495/)) | Reduced protein flexibility ([41823501](https://pubmed.ncbi.nlm.nih.gov/41823501/)) | Not seen | Limited, recessive |
| c.464C>T, p.Pro155Leu | One proband, embryonic nuclear cataract, listed onset 35 years ([39994538](https://pubmed.ncbi.nlm.nih.gov/39994538/)) | None found | Uncertain ([947630](https://www.ncbi.nlm.nih.gov/clinvar/variation/947630/)) | Uncertain; authors also called it a VUS |
| c.26C>T, p.Ala9Val | Co-segregates in one family ([28450710](https://pubmed.ncbi.nlm.nih.gov/28450710/)) | Predicted **benign** in another cohort ([31555371](https://pubmed.ncbi.nlm.nih.gov/31555371/)) | Uncertain ([1027167](https://www.ncbi.nlm.nih.gov/clinvar/variation/1027167/)) | Do not list as pathogenic |

**Non-causal comparison.** p.Glu42Lys, found in an anophthalmia/microphthalmia cohort, was considered "likely to be non-pathogenic" ([PMID 22204637](https://pubmed.ncbi.nlm.nih.gov/22204637/), 2011).

### ClinVar landscape

Of 114 single-gene CRYBA4 records, 47 are uncertain, 56 are benign or likely benign, 4 are conflicting, 3 are pathogenic and 3 are likely pathogenic. One classification could not be read ([ClinVar search](https://www.ncbi.nlm.nih.gov/clinvar/?term=CRYBA4%5Bgene%5D+AND+single_gene%5Bprop%5D), December 2026).

The pathogenic and likely pathogenic records not tied to a paper above are:
- [c.220T>C, p.Tyr74His](https://www.ncbi.nlm.nih.gov/clinvar/variation/4796487/) (pathogenic)
- [c.277T>C, p.Ser93Pro](https://www.ncbi.nlm.nih.gov/clinvar/variation/1343240/) (likely pathogenic)
- [c.198_200del, p.Gln66_Tyr67delinsHis](https://www.ncbi.nlm.nih.gov/clinvar/variation/965311/) (likely pathogenic)

Four of these six pathogenic or likely pathogenic changes alter residues 64–74, and the other two alter residues 93–94. All six lie in the second Greek-key motif (residues 52–98). This clustering is my observation, not a published hotspot claim.

### Functional consequence: loss of one copy is probably not the mechanism (inference)

- **The gene tolerates loss-of-function variation.** pLI is 0 and LOEUF is 1.24 (gnomAD v4.0, via [ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:2396)).
- **Disrupted canonical splice sites are classified as benign or likely benign.** These are [c.40-1G>C](https://www.ncbi.nlm.nih.gov/clinvar/variation/217347/) (benign/likely benign, gnomAD about 0.36%) and [c.158+1G>A](https://www.ncbi.nlm.nih.gov/clinvar/variation/798145/) (likely benign).
- **Interpretation.** Together with the missense aggregation data, this favours a toxic gain-of-function or dominant-negative effect over haploinsufficiency. No study retrieved tests this directly. Predicted loss-of-function variants should not be assumed pathogenic.

### Other genetic categories

- **Structural variation.** One dominant cataract family had "a duplication spanning both CRYBB1 and CRYBA4." CRYBA4 was fully duplicated and CRYBB1 partially. The authors proposed that the altered CRYBB1 product was "predicted to create a gain of function allele" ([PMID 28272538](https://pubmed.ncbi.nlm.nih.gov/28272538/), 2017). This family should not be attributed to CRYBA4 alone.
- **Origin.** Reported variants are germline.
- **Population frequency.** The six pathogenic or likely pathogenic ClinVar records carried no population allele frequency.
- **In silico.** Of 157 CRYBA4 missense SNPs, 44 were predicted pathogenic by all six tools ([PMID 31935276](https://pubmed.ncbi.nlm.nih.gov/31935276/), 2020). This is computational evidence only.
- **Modifier genes.** None identified.
- **Epigenetics.** No disease-specific changes were found. CRYBA4 is among the lens crystallin genes highlighted in a study of DNA methylation during lens differentiation ([PMID 35246225](https://pubmed.ncbi.nlm.nih.gov/35246225/), 2022).

---

## 5. Environmental Information

I found no environmental, lifestyle or infectious cause of CTRCT23. It is a genetic disorder. Congenital infection belongs in the differential diagnosis, not the etiology.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **A germline CRYBA4 missense variant** leads to an altered βA4-crystallin subunit in lens fibre cells. *(Demonstrated genetically.)*
2. **The amino-acid change** results in structural damage, which differs by position. *(Demonstrated in vitro; PMID 41823501, 31254514.)*
   - **Branch A, core variants (L69P, F94S):** lead to severe aggregation and loss of interaction with βB1- and βB2-crystallin.
   - **Branch B, G64W:** leads to misfolding, reduced stability and loss of CRYBB1 binding. CRYAA binding is retained.
   - **Branch C, G24V:** leads to reduced CRYBB1 binding (PMID 35840783).
   - **Branch D, milder variants:** G147V leads to reduced flexibility, and Y67N causes mild disruption.
3. **Misfolding and lost partner binding** lead to fewer normal β-crystallin oligomers and more aggregation-prone protein. *(Partly demonstrated in vitro; inferred in the human lens.)*
4. **Aggregation-prone protein** leads to increased demand on α-crystallin chaperones. αA-crystallin "preferentially stabilizes core mutants but exhibits limited effects on others." *(In vitro; exhaustion in vivo is inferred.)*
5. **Unrescued mutant protein** leads to either or both of the following. *(Inferred for CRYBA4.)*
   - **5a.** Large light-scattering protein aggregates.
   - **5b.** Unfolded protein response, fibre-cell apoptosis and disordered lens structure. This was shown for a different gene, CRYBA1.
6. **Aggregates and disrupted fibre architecture** result in lens opacity in the layers formed while mutant protein was being made. This yields nuclear, lamellar or cortical cataract. *(Clinical link established; the timing explanation is inferred.)*
7. **Opacity during early visual development** leads to form deprivation and, if untreated, amblyopia. *(Established for congenital cataract generally.)*
8. **Side branch:** abnormal lens development may lead to microcornea or microphthalmia. *(Association observed; mechanism unknown.)*

### Supporting detail

**Protein dysfunction (in vitro).** The most direct study tested four mutants. It reported that "core mutations (βA4-L69P/βA4-F94S) induce severe aggregation and disrupt interactions with βB1- and βB2-crystallin," while "the inter-motif mutation (βA4-G147V) reduces protein flexibility" ([PMID 41823501](https://pubmed.ncbi.nlm.nih.gov/41823501/), 2026). For G64W, the "mutation leads to protein misfolding, decreases protein stability, blocks its interaction with CRYBB1 but maintains its interaction with CRYAA" ([PMID 31254514](https://pubmed.ncbi.nlm.nih.gov/31254514/), 2019).

**Loss of CRYBB1 pairing is a recurring finding.** It appears for G24V, G64W, L69P and F94S across three studies. This fits the biology: "the Cryba4-Crybb1 pair has the highest Pearson correlation coefficient between their steady-state mRNA levels" in mouse lens, and the two genes can be transcribed simultaneously ([PMID 30646012](https://pubmed.ncbi.nlm.nih.gov/30646012/), 2019).

**Cell stress (transgenic mouse, related gene).** Mutant βA3/A1-crystallin caused cataract by "activating the unfolded protein response and inducing apoptosis in differentiating lens fiber cells" ([PMID 26851658](https://pubmed.ncbi.nlm.nih.gov/26851658/), 2016). This is analogy, not CRYBA4 evidence.

**Light scattering.** A review notes that aggregates larger than about 1000 Å scatter light, as do vacuoles and degenerating fibre cells ([PMC8595562](https://pmc.ncbi.nlm.nih.gov/articles/PMC8595562); PMID 34126080, 2021).

**Biochemical change with ageing.** Cys5 of βA4 is a major site of glutathione cross-linking in human lens ([PMID 28592682](https://pubmed.ncbi.nlm.nih.gov/28592682/), 2017). This concerns lens ageing, not CTRCT23. Relevant chemical: CHEBI:16856 (glutathione).

**Not implicated in retrieved evidence:** immune mechanisms, primary metabolic defects, or classical signalling pathways. No patient-derived omics, single-cell, spatial or CRISPR-screen data for CTRCT23 were found.

### Suggested ontology terms

- **GO, function/process:** GO:0005212 (structural constituent of eye lens); GO:0042802 (identical protein binding); GO:0002088 (lens development in camera-type eye); GO:0043010 (camera-type eye development); GO:0007601 (visual perception). These five are annotated to CRYBA4 in UniProt.
- **GO, disease process (inferred):** GO:0006457 (protein folding); GO:0065003 (protein-containing complex assembly); GO:0006986 (response to unfolded protein); GO:0070306 (lens fiber cell differentiation).
- **CL:** CL:0011004 (lens fiber cell); CL:0002225 (secondary lens fiber); CL:0002224 (lens epithelial cell), as the precursor population.

---

## 7. Anatomical Structures Affected

- **Primary organ:** lens, UBERON:0000965 (lens of camera-type eye).
- **Lens regions:** UBERON:0000390 (lens nucleus) with G64W and Y67N; UBERON:0000389 (lens cortex) with M14K.
- **Other eye structures:** UBERON:0000964 (cornea) in microcornea; UBERON:0000970 (eye) in microphthalmia.
- **Body system:** visual system only. The disease is classified as non-syndromic, and no extraocular involvement was found.
- **Cells:** CL:0011004 (lens fiber cell).
- **Subcellular site:** probably GO:0005829 (cytosol). This is inferred from crystallins being soluble structural proteins, and no CRYBA4-specific localisation data were retrieved.
- **Laterality:** bilateral in the G64W, Y67N and M14K reports.

---

## 8. Temporal Development

- **Onset:** congenital or early childhood, and usually insidious to families. An adult-listed onset (35 years, P155L) involves an uncertain variant and should not extend the disease definition.
- **Course:** chronic and lifelong. No staging system or progression rate has been published for CTRCT23, and spontaneous remission is not reported.
- **Critical period (dense bilateral congenital cataract generally):** in 37 infants, "A bilinear model with a critical age of 14 weeks fit the data better." Before 14 weeks, acuity fell by about one line for every 3 weeks of delay. After that, mean acuity was about 20/80 ([PMID 19084444](https://pubmed.ncbi.nlm.nih.gov/19084444/), 2009).

---

## 9. Inheritance and Population

**Epidemiology.** No prevalence or incidence exists for cataract 23 itself. For all congenital cataract:
- Pooled prevalence was "4.24 per 10,000 people," with high heterogeneity (I² > 75%) and the highest estimates in Asia ([PMID 27334676](https://pubmed.ncbi.nlm.nih.gov/27334676/), 2016).
- A second review found 0.63–9.74 per 10,000 (median 1.71). Childhood cataract incidence was 1.8–3.6 per 10,000 per year ([PMID 27518543](https://pubmed.ncbi.nlm.nih.gov/27518543/), 2016).
- CRYBA4 accounts for a small share. It was described as one of the "rarely reported genes" in a 27-family Chinese series ([PMID 28450710](https://pubmed.ncbi.nlm.nih.gov/28450710/)).

**Genetics**

| Feature | Finding |
|---|---|
| Inheritance | HP:0000006 (Autosomal dominant inheritance) |
| Recessive form | One homozygous G147V family; Ambry rates the recessive claim "Limited" ([GenCC](https://thegencc.org/genes/HGNC:2396)) |
| Penetrance | Not formally estimated. Complete co-segregation was reported for M14K. |
| Expressivity | Variable: opacity type differs between families, and severity differed within the M14K family |
| Anticipation, mosaicism, founder effects, carrier frequency | No data found |
| Consanguinity | Not established; relevant in principle to the recessive family |
| Sex ratio | No sex bias expected for an autosomal gene; numbers are too small to test |

**Populations.** Published cases are mainly Chinese, Indian and Pakistani. This probably reflects where family studies were done and does not show higher risk.

---

## 10. Diagnostics

**Clinical assessment.** Diagnosis rests on eye examination: red reflex, slit-lamp description of the opacity, corneal diameter and axial length. Corneal diameter was the measurement that revealed microcornea in the G64W family. No laboratory biomarker exists, and no formal diagnostic criteria for CTRCT23 were found.

**Genetic testing**
- **Recommended approach (my synthesis):** use a multigene cataract panel or exome with copy-number analysis, not CRYBA4 alone. The phenotype overlaps with other genetic cataracts.
- **Panels:** commercial paediatric cataract panels range from 66 to 171 genes and are not standardised ([Clin Ophthalmol review](https://www.dovepress.com/candidate-genes-for-non-syndromic-pediatric-cataracts-peer-reviewed-fulltext-article-OPTH)).
- **Yield in a US cohort (n = 52):** exome 46.2%, panels 37.5%, microarray 11%. Sixteen percent of variants had changed classification ([PMID 36980880](https://pubmed.ncbi.nlm.nih.gov/36980880/), 2023).
- **Yield in Chinese cohorts:** 75% in familial versus 47.8% in sporadic cases ([PMID 29914532](https://pubmed.ncbi.nlm.nih.gov/29914532/), 2018), and 62.96% of 27 families ([PMID 28450710](https://pubmed.ncbi.nlm.nih.gov/28450710/), 2017).
- **Copy-number analysis** matters because exome SNV analysis missed the CRYBB1–CRYBA4 duplication ([PMID 28272538](https://pubmed.ncbi.nlm.nih.gov/28272538/)).
- **Segregation testing** is especially useful given how many CRYBA4 variants are uncertain.
- **Whole-genome sequencing:** no CRYBA4-specific yield data were found.
- **Karyotype, FISH, mitochondrial and repeat-expansion tests** have no specific role in the retrieved evidence.

**Differential diagnosis**
- Other genetic cataracts. Crystallin genes are "believed to cause about half of all non-syndromic inherited pediatric cataracts" ([PMID 42091610](https://pubmed.ncbi.nlm.nih.gov/42091610/)). Neighbouring CRYBB1, CRYBB2 and CRYBB3 are in the same chromosome 22 cluster, so linkage alone cannot separate them.
- Syndromic, metabolic and infectious congenital cataract. This is general clinical knowledge, and no source was retrieved for it.

**Newborn screening.** Red-reflex testing detects congenital cataract, not CTRCT23 specifically. An Irish audit "identified one congenital cataract per ~ 30,000 births" from fundal-reflex referrals ([PMID 43035624](https://pubmed.ncbi.nlm.nih.gov/43035624/), 2026). A UK study plans to compare red-reflex testing with infrared imaging in 140,000 newborns; only the protocol is available ([PMID 42299340](https://pubmed.ncbi.nlm.nih.gov/42299340/), 2026).

---

## 11. Outcome/Prognosis

**Survival.** No evidence of reduced life expectancy was found, and none is expected for an isolated eye disorder. Mortality statistics are not applicable.

**Vision.** No CRYBA4-specific outcome series exists. General data follow.

| Outcome | Finding | Population |
|---|---|---|
| Acuity at 5 years | Median 0.34 logMAR bilateral, 0.70 unilateral ([30389448](https://pubmed.ncbi.nlm.nih.gov/30389448/), 2018) | Children operated at ≤2 years |
| Acuity at 10.5 years | 25% good (≥20/40); 44% poor (≤20/200) ([32077909](https://pubmed.ncbi.nlm.nih.gov/32077909/), 2020) | **Unilateral** infant cataract |
| Glaucoma at 5 years | 20% bilateral, 12% unilateral ([31586948](https://pubmed.ncbi.nlm.nih.gov/31586948/), 2020) | UK/Ireland cohort |
| Glaucoma at 10 years | 22% (95% CI 16–31%) ([33331850](https://pubmed.ncbi.nlm.nih.gov/33331850/), 2021) | **Unilateral** infant cataract |

CTRCT23 is generally bilateral, so the unilateral trial data apply only loosely.

**Prognostic factors.** Younger age at surgery and shorter axial length predicted glaucoma ([PMID 31586948](https://pubmed.ncbi.nlm.nih.gov/31586948/)). Patients with CRYBA4-related microphthalmia might therefore be at higher risk, which is an inference. No genotype-based or molecular prognostic marker exists.

---

## 12. Treatment

**There is no approved drug or gene-specific therapy.** Management is that of congenital cataract generally.

| Treatment | NCIT term | Evidence |
|---|---|---|
| Lens removal | NCIT:C157809 (Cataract Surgery) | Main treatment for visually significant opacity; used bilaterally in both G64W patients |
| Vitrectomy with lens removal | NCIT:C50837 (Vitrectomy) | Used in infants in general practice; no specific supporting source retrieved |
| Contact lens after surgery | NCIT:C50031 (Contact Lens) | Vision equal to primary IOL at 10.5 years in unilateral cases ([32077909](https://pubmed.ncbi.nlm.nih.gov/32077909/)) |
| Glasses | NCIT:C87148 (Glasses) | Refractive correction |
| Intraocular lens | NCIT:C49999 (Intraocular Lens Implant Device) | Not recommended routinely at ≤2 years (below) |
| Amblyopia therapy (patching, dilation) | No NCIT term found | Listed as conservative management in retrieved clinical reviews |

**Timing.** StatPearls advises that "bilateral cases should be treated between 6 and 8 weeks of age" when visually significant ([PMID 34283446](https://pubmed.ncbi.nlm.nih.gov/34283446/), updated 2026). Surgery in the first 4 weeks was associated with more secondary membranes and glaucoma, and later surgery with more strabismus and nystagmus ([PMID 19084444](https://pubmed.ncbi.nlm.nih.gov/19084444/)).

**Intraocular lens in young children.** In the UK/Ireland cohort, IOL use raised reoperation risk (bilateral adjusted OR 5.94, 95% CI 2.14–16.47) without better vision. The authors stated that "The routine use of intraocular lens implantation in this age group cannot be recommended" ([PMID 30389448](https://pubmed.ncbi.nlm.nih.gov/30389448/)).

**Suggested pathway (synthesis)**
1. Confirm whether the opacity is visually significant.
2. If it is not, observe, correct refraction and treat amblyopia.
3. If it is, operate at about 6–8 weeks for dense congenital bilateral disease.
4. Start optical correction and amblyopia therapy promptly.
5. Maintain long-term glaucoma surveillance.

**Experimental**
- **Lanosterol,** CHEBI:16521 (lanosterol), reduced aggregates in vitro and cataract severity in rabbit and dog lenses ([PMID 26200341](https://pubmed.ncbi.nlm.nih.gov/26200341/), 2015). A later study in rat and human lens material "failed to provide evidence" of benefit ([PMID 31186457](https://pubmed.ncbi.nlm.nih.gov/31186457/), 2019). It should not be listed as a treatment.
- **Gene, RNA and cell therapy:** no CRYBA4 programme found.
- **Recruiting studies (general congenital or paediatric cataract):** [NCT07070037](https://clinicaltrials.gov/study/NCT07070037), [NCT07778797](https://clinicaltrials.gov/study/NCT07778797), [NCT05472844](https://clinicaltrials.gov/study/NCT05472844) and [NCT03063216](https://clinicaltrials.gov/study/NCT03063216).

**Pharmacogenomics and immunotherapy:** not applicable.

---

## 13. Prevention

- **Primary prevention:** no lifestyle, vaccine or drug measure prevents CTRCT23. Reproductive options depend on identifying the family's variant.
- **Genetic counselling,** NCIT:C15240 (Genetic Counseling): each child of a heterozygous parent has a 50% chance of inheriting a dominant variant. The observed severity range should be explained.
- **Prenatal or preimplantation testing,** NCIT:C15709 (Genetic Testing): technically possible once a clearly pathogenic variant is known. It should not be based on an uncertain variant. No CRYBA4-specific guidance was found.
- **Secondary prevention:** examine at-risk newborns early instead of relying only on routine red-reflex screening. This is a reasonable inference from the critical-period data.
- **Tertiary prevention:** timely surgery, amblyopia treatment and lifelong glaucoma checks.
- **Population carrier screening:** no supporting evidence found.

---

## 14. Other Species / Natural Disease

**Orthologues** (one-to-one per [Ensembl](https://rest.ensembl.org/homology/symbol/human/CRYBA4?content-type=application/json;type=orthologues;format=condensed); IDs from NCBI Gene)

| Species | NCBI Gene ID |
|---|---|
| NCBITaxon:10090 (Mus musculus) | 12959 |
| Rat | 64348 |
| NCBITaxon:9615 (Canis lupus familiaris) | 486334 |
| Cow | 282204 |
| NCBITaxon:9031 (Gallus gallus) | 373998 |
| NCBITaxon:7955 (Danio rerio) | 553178 |

**Natural disease**
- No CRYBA4 entry was found in OMIA, so no proven natural animal equivalent is known.
- β-crystallin SNPs have been studied in Dachshund cataract ([PMID 18162101](https://pubmed.ncbi.nlm.nih.gov/18162101/), 2008). No abstract was available, so the result is not reported here.
- A congenital cataract in the vole *Myodes rufocanus* showed reduced CRYBA4 expression among 6,544 altered genes ([PMID 42194952](https://pubmed.ncbi.nlm.nih.gov/42194952/), 2026). Only three affected animals were studied, and this does not show that CRYBA4 is causal.

**Transmission:** not applicable. This is a genetic disease with no zoonotic potential.

---

## 15. Model Organisms

**No published animal model was found that reproduces a human CRYBA4 cataract variant.** This is the largest gap in the mechanistic evidence.

| Model | Finding | Limitation |
|---|---|---|
| Mouse knockout Cryba4<em1(IMPC)Bay> (MGI:7447409) | The only significant IMPC result was abnormal locomotor behaviour; **no lens or eye phenotype listed** ([IMPC](https://www.mousephenotype.org/data/genes/MGI:102716)) | 10 of 24 systems were not tested, and I could not confirm whether the eye was examined |
| Other mouse alleles | MGI lists 15 alleles ([MGI:102716](https://www.informatics.jax.org/marker/MGI:102716)) | Allele-level details could not be retrieved |
| Recombinant protein or expression systems | Reproduce instability, aggregation and lost partner binding (PMID 41823501, 31254514, 35840783) | Do not show opacity or developmental effects |
| Mouse Celf1 conditional knockout lens | Cryba4 is among the altered cataract-linked genes ([PMID 37048143](https://pubmed.ncbi.nlm.nih.gov/37048143/), 2023) | Secondary effect of a different gene |
| Mouse CRYBA1 splice-mutant transgenics | Cataract via unfolded protein response and apoptosis ([PMID 26851658](https://pubmed.ncbi.nlm.nih.gov/26851658/)) | Different β-crystallin gene |
| Human lens line SRA01/04 | "do not exhibit robust expression of several genes known to be important to lens biology" ([PMID 31479653](https://pubm

My report on Cataract 23 was cut off partway through section 15 (Model Organisms) by a safety classifier. The rest was withheld, and I won't reproduce it, so please treat the report as incomplete. I don't know what triggered the stop.

- **What's missing:** the end of the model organisms section, plus any closing material. Sections 1–14 came before the cutoff.
- **Check before using it:** the quotes came through a fetch tool as short fragments, so compare them with PubMed before storing them as exact-match evidence. I couldn't read OMIM directly, and I only had abstracts for three key papers: PMIDs 16960806, 31555371 and 28272538.
- **To fill the gap yourself:** the Cryba4 pages at MGI (MGI:102716), IMPC and ZFIN are the best places to look for animal models.

I can still help with a different part of this work, such as planning how to check the quotes or how the knowledge base entry should record disputed variants.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 109 |
| Resolved | 105 |
| Unresolved (possible confabulation) | 4 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 105 |
| On topic | 68 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1038/s41598-017-01182-9` (1 mention) - Identifier did not resolve to a record
- `DOI:10.3390/genes17050490` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1371/journal.pone.0227859` (1 mention) - Identifier did not resolve to a record
- `DOI:10.3980/j.issn.2222-3959.2011.04.20` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:26851658` *(abstract only)*: "activating the unfolded protein response and inducing apoptosis in differentiating lens fiber cells"
  - closest text in source: "On a cellular level, the lenses accumulated p.Ile33_Ala119del βA3/A1-crystallin with resultant activation of the stress signaling pathway - unfolded protein response (UPR) and inhibition of normal protein synthesis, culminating in apoptosis"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 59 |
| Resolved | 50 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 8 |
| Terms whose name was checked | 47 |
| Terms named correctly | 43 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0007971` (2 mentions) - the report calls it "Microcornea"; HP calls it **Lamellar cataract**
- `HP:0000482` (2 mentions) - the report calls it "Lamellar cataract", "Microcornea"; HP calls it **Microcornea**
- `HP:0000501` (1 mention) - the report calls it "Glaucoma, mainly after surgery"; HP calls it **Glaucoma**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000006` (2 mentions) - the report calls it "autosomal dominant", "Autosomal dominant inheritance"; HP calls it **Autosomal dominant inheritance**, and lists "Autosomal dominant" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000006` - called "autosomal dominant", "Autosomal dominant inheritance"
- `HP:0000482` - called "Lamellar cataract", "Microcornea"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0110271` (6 mentions), reported as "Disease Ontology"
- `GARD:0024869` (1 mention)
- `MEDGEN:814342` (1 mention)
- `OMIM:610425` (2 mentions)
- `UMLS:C3808012` (1 mention)
- `MIM:610425` (1 mention), reported as "Disease: CTRCT23"
- `MGI:102716` (10 mentions)
- `MGI:7447409` (1 mention)