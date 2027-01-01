---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-25T17:14:41.662954'
end_time: '2026-12-25T17:18:55.436022'
duration_seconds: 253.77
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cataract 38
  mondo_id: MONDO:0013859
  category: Mendelian
  causal_genes: AGK
  omim_id: OMIM:614691
  synonyms: AGK early-onset non-syndromic cataract; CATC5; CTRCT38; cataract 38, autosomal
    recessive; cataract type 38; early-onset non-syndromic cataract caused by mutation
    in AGK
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
  num_turns: 14
  total_cost_usd: 0.9845985549999998
  session_id: 31306589-1085-41c5-9d06-6d068ef71d06
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 55
  retrieval_calls: 52
  assistant_text_blocks: 4
citation_count: 21
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 3
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:22415731
  - PMID:41695748
  relevance_assessed: 14
  on_topic: 12
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 35
  verified: 28
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 27
  labels_matching: 1
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: UBERON:0000965
    reported_labels:
    - lens (uberon, exact)
    - lens of camera-type eye
    ontology_label: lens of camera-type eye
  - term_id: HP:0000501
    reported_labels:
    - glaucoma (hp, exact)
    - Glaucoma; for example aphakic glaucoma
    ontology_label: Glaucoma
  labels_variant: 24
  not_configured: 6
  not_configured_terms:
  - EXT_ID:22415731
  - MIM:614691
  - PubMed:22415731
  - EXT_ID:42026151
  - DOID:0110245
  - OMIM:614691
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cataract 38
- **MONDO ID:** MONDO:0013859 (if available)
- **Causal gene(s):** AGK
- **OMIM:** OMIM:614691
- **Synonyms:** AGK early-onset non-syndromic cataract; CATC5; CTRCT38; cataract 38, autosomal recessive; cataract type 38; early-onset non-syndromic cataract caused by mutation in AGK
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cataract 38** covering all of the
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

I've confirmed the disease's identity (AGK, a single consanguineous Saudi family, PMID 22415731). Next I'm looking up variant details, animal models and ontology terms.

I could not give the full abstracts verbatim. The source is non-preapproved, so quotes are capped at 125 characters. Below are short verbatim quotes with paraphrase for the rest. Europe PMC's response was also cut off after about 39,800 of 47,800 characters, so the last record (PMID 22284826) comes only from the model-extracted summary of that tail.

**A. Europe PMC abstracts (6 hits, HTTP 200)**

- **PMID 41695748.** "Case Report: Sengers syndrome caused by a novel 7.6 kb AGK deletion misdiagnosed as isolated congenital cataract." Gong X, Liu Y, Liang H. *Front Pediatr* 2026;14:1714952 (epub 2026-01-30). Abstract, paraphrased: a 4-month-old girl with congenital cataracts, hypertrophic cardiomyopathy and lactic acidosis. Exome sequencing found a heterozygous CRYBA2 variant and one heterozygous AGK nonsense variant, "c.409C>T, p.Arg137*". Copy-number analysis found a 7.6 kb heterozygous deletion, which with the nonsense variant gave compound heterozygosity. The CRYBA2 variant was reclassified as incidental, and breakpoint analysis indicated a non-Alu mechanism.

- **PMID 37354892.** "Sengers syndrome and AGK-related disorders - Minireview of phenotypic variability and clinical outcomes in molecularly confirmed cases." Wu CW et al. *Mol Genet Metab* 2023;139(3):107626. Abstract, paraphrased: a systematic review of molecularly confirmed biallelic AGK cases. Reported frequencies were cataracts 98%, cardiomyopathy 88%, lactic acidosis 88% (adjusted) and skeletal myopathy 74% (adjusted). Homozygous nonsense variants were associated with higher infant mortality (p = 0.005). Quote: "biallelic AGK pathogenic variants have also been identified in a familial case of non-syndromic isolated cataract".

- **PMID 28712726.** "Sengers Syndrome-Associated Mitochondrial Acylglycerol Kinase Is a Subunit of the Human TIM22 Protein Import Complex." Kang Y et al. *Mol Cell* 2017;67(3):457-470.e5. Abstract, paraphrased: AGK was identified as a subunit of the mitochondrial TIM22 import complex. Quote: "AGK functions in a kinase-independent manner to maintain the integrity of the TIM22 complex". Patient cells and tissues show a destabilized TIM22 complex, and AGK-deficient cells show TCA cycle perturbations.

- **PMID 25208612.** "Sengers syndrome: six novel AGK mutations in seven new families and review of the phenotypic and mutational spectrum of 29 patients." Haghighi A et al. *Orphanet J Rare Dis* 2014;9:119. Abstract, paraphrased: seven new families, with eight disease alleles of which six were novel. Novel variants include homozygous "c.523_524delAT (p.Ile175Tyrfs*2)", "c.424-1G > A (splice site)", "c.409C > T (p.Arg137*)" and "c.877 + 3G > T (splice site)". Compound heterozygous variants were "c.871C > T (p.Gln291*)" and "c.1035dup (p.Ile346Tyrfs*39)".

- **PMID 22415731.** "Identification of a truncation mutation of acylglycerol kinase (AGK) gene in a novel autosomal recessive cataract locus." Aldahmesh MA, Khan AO, Mohamed JY, Alghamdi MH, Alkuraya FS. *Hum Mutat* 2012;33(6):960-962. Abstract, paraphrased: a multiplex consanguineous family with isolated congenital cataract, linked to a novel locus on 7q33-q36.1. Exome sequencing "revealed a splice-site mutation in AGK", and the authors confirm it "led to aberrant splicing and predicted premature truncation". This corrects my earlier report, where I said this abstract was unavailable.

- **PMID 22284826.** "Lack of the mitochondrial protein acylglycerol kinase causes Sengers syndrome." Mayr JA et al. Journal and year come from the summary only: *Am J Hum Genet*, 2012, volume 90, issue 2, pages 314-320. Per the summary, exome sequencing of a Sengers patient found two nonsense mutations in AGK, and loss-of-function AGK mutations were found in eight more families. AGK loss reduced the adenine nucleotide translocator in muscle mitochondria. This abstract is from the summary, not verbatim text.

**B. Europe PMC mouse search (hitCount 488; first 25 shown)**

1. 42026151: Oocyte-specific acylglycerol kinase loss leads to infertility in mice via mitochondrial dysfunction.
2. 42212382: Acylglycerol kinase contributes to cell proliferation by activating NF-κB signaling pathway in pancreatic cancer.
3. 42794697: Mitochondrial Quality Control in Inherited Mitochondrial Cardiomyopathy: Convergent Pathobiology and a Testable Therapeutic Framework.
4. 42391447: Acylglycerol Kinase Sensitizes Glioblastoma to Temozolomide via Limiting Mitochondrial Damage Related Cellular Senescence.
5. 43140178: Astrocytic but not microglial antigen presentation shapes protective immunity to Toxoplasma gondii in the brain.
6. 42699080: Reduced R-loop abundance at proinflammatory loci: a shared epigenetic mechanism in inflammatory and metabolic diseases.
7. 40556660: Mitochondrial DNA depletion syndrome and its cardiac complication.
8. 42509824: Secretion Patterns of Leptin: A Key Component in the Regulation of Energy Homeostasis and Its Therapeutic Applications.
9. 42247428: Neutrophil extracellular traps in the animal model of adenine-induced chronic kidney disease.
10. 39816692: Acylglycerol kinase inhibits macrophage anti-tumor activity via limiting mtDNA release and cGAS-STING-type I IFN response.
11. 41897408: Palmitoylation in Renal Physiology and Pathology.
12. 41914023: Hyperosmotic stress induces PARP1-mediated HPF1-dependent mono(ADP-ribosyl)ation.
13. 43022772: Beyond brown adipose tissue: Avian thermogenesis without UCP1 - mechanisms, evidence gaps and implications for metabolic health and sustainable poultry production.
14. 41961104: The hidden players: LncRNA-Encoded micropeptides in cancer hallmarks.
15. 40101691: Glycerophospholipids: Roles in Cell Trafficking and Associated Inborn Errors.
16. 42255241: The role of lysophosphatidic acid metabolism in castration-resistant prostate cancer progression.
17. 43098962: ZDHHC7 facilitates gastric signet ring cell carcinoma oxaliplatin resistance and peritoneal metastasis by enhancing the S-palmitoylation of MYH9.
18. 42210736: The role of protein palmitoylation in disease pathogenesis and therapeutic innovation.
19. 39178855: Mitochondrial membrane lipids in the regulation of bioenergetic flux.
20. 41511407: Development of Antibody-Drug Conjugates Targeting L1CAM to Treat Metastatic Cancer.
21. 43054747: Antigen availability as a determinant of GPC3-directed CAR-T therapy in hepatocellular carcinoma.
22. 42361171: PMVK drives hepatocarcinogenesis via SP1 phosphorylation-mediated lipid metabolic reprogramming.
23. 41155727: The Emerging Role of the Cancerous Inhibitor of Protein Phosphatase 2A in Pulmonary Diseases.
24. 41887543: Microglia promote vascular remodeling in a mouse model of chronic stress.
25. 38643150: AZGP1 in POMC neurons modulates energy homeostasis and metabolism through leptin-mediated STAT3 phosphorylation.

Most hits are broad matches on "mouse" or "deficient". Only 42026151 is clearly an AGK knockout mouse study from its title. The others need checking before being treated as mouse models.

**C. OLS4 top hits (all HTTP 200 unless noted)**

| # | Query | Top hit obo_id | Label |
|---|---|---|---|
| 1 | congenital cataract (hp, exact) | HP:0000519 | Developmental cataract (exact synonym "Congenital cataract") |
| 2 | autosomal recessive inheritance (hp, exact) | HP:0000007 | Autosomal recessive inheritance |
| 3 | lens (uberon, exact) | UBERON:0000965 | lens of camera-type eye |
| 4 | lens fiber cell (cl) | CL:0011004 | lens fiber cell |
| 5 | lens epithelial cell (cl) | CL:0002224 | lens epithelial cell |
| 6 | protein insertion into mitochondrial inner membrane (go, exact) | GO:0045039 | protein insertion into mitochondrial inner membrane |
| 7 | TIM22 mitochondrial import inner membrane insertion complex (go) | GO:0042721 | TIM22 mitochondrial import inner membrane insertion complex |
| 8 | lens development in camera-type eye (go, exact) | GO:0002088 | lens development in camera-type eye |
| 9 | lipid kinase activity (go, exact) | GO:0001727 | lipid kinase activity |
| 10 | phosphatidic acid (chebi, exact) | CHEBI:16337 | phosphatidic acid |
| 11 | cataract extraction (ncit) | none | numFound 0 |
| 12 | intraocular lens (ncit) | NCIT:C49999 | Intraocular Lens Implant Device |
| 13 | Sengers syndrome (mondo) | MONDO:0008922 | Sengers syndrome |
| 14 | Homo sapiens (ncbitaxon, exact) | NCBITaxon:9606 | Homo sapiens |
| 15 | Mus musculus (ncbitaxon, exact) | NCBITaxon:10090 | Mus musculus |
| 16 | hypertrophic cardiomyopathy (hp, exact) | HP:0001639 | Hypertrophic cardiomyopathy |
| 17 | nystagmus (hp, exact) | HP:0000639 | Nystagmus |
| 18 | strabismus (hp, exact) | HP:0000486 | Strabismus |
| 19 | mitochondrial inner membrane (go, exact) | GO:0005743 | mitochondrial inner membrane |
| 20 | amblyopia (hp, exact) | HP:0000646 | Amblyopia |
| 21 | lactic acidosis (hp, exact) | HP:0003128 | Lactic acidosis |
| 22 | Cardiolipin (chebi, exact) | CHEBI:28494 | cardiolipin |
| 23 | lysophosphatidic acid (chebi, exact) | CHEBI:132742 | lysophosphatidic acid (second hit CHEBI:16975, "1-acyl-sn-glycerol 3-phosphate") |
| 24 | monoacylglycerol (chebi, exact) | CHEBI:17408 | monoacylglycerol |
| 25 | diacylglycerol kinase activity (go, exact) | GO:0004143 | ATP-dependent diacylglycerol kinase activity (no exact-label hit; "diacylglycerol kinase activity" is a broad synonym of it) |
| 26 | glaucoma (hp, exact) | HP:0000501 | Glaucoma |
| 27 | aphakia (hp, exact) | HP:6001302 | Aphakia |

The "lens opacity" query was skipped as instructed.

**URLs read:**
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:22415731%20OR%20EXT_ID:41695748%20OR%20EXT_ID:37354892%20OR%20EXT_ID:25208612%20OR%20EXT_ID:22284826%20OR%20EXT_ID:28712726&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(%22acylglycerol%20kinase%22%20OR%20Agk)%20AND%20(knockout%20OR%20deficient)%20AND%20(mice%20OR%20mouse)&resultType=lite&format=json&pageSize=25
- The 27 OLS4 search URLs listed in your request (all HTTP 200)

**1. Aldahmesh et al. 2012 (PMID 22415731) HGVS variant: not found**

Each source was tried in the order you gave, and none names the HGVS variant.

- **ClinVar** (https://www.ncbi.nlm.nih.gov/clinvar/?term=AGK%5Bgene%5D+cataract): HTTP 200, but the response was a reCAPTCHA "Checking your browser" page with no records. I did not retry.
- **Europe PMC search** (`"AGK" AND "isolated cataract"`, 15 hits): no abstract gives a c. or p. name for the Aldahmesh variant. The abstract of 22415731 itself says only "a splice-site mutation in AGK" and gives no HGVS. Other papers in the hits are 41695748, 37354892, 42359092 (CRYGD), 38927721, 40868138 (Nance-Horan), 36161833, and 27878435, 28611546, 37180497. None names the Aldahmesh variant.
- **UniProt entry page** (https://www.uniprot.org/uniprotkb/Q53H12/entry): the page returned a "fallback message" with no content.
- **UniProt .txt** (https://rest.uniprot.org/uniprotkb/Q53H12.txt): the Cataract 38 entry has no variant. The DISEASE line reads: "Cataract 38 (CTRCT38) [MIM:614691]: An opacification of the crystalline lens of the eye becoming evident at birth." Its only evidence is PubMed:22415731, and it says "The disease is caused by variants affecting the gene represented in this entry." The FT VARIANT lines are only truncations for MTDPS10 (Missing 137-422, 291-422 and 327-422), which come from other papers. None is linked to the cataract.

Possible next step, not tried: the full text of 22415731 (DOI 10.1002/humu.22071), which is not open access.

Variants that appear in other AGK papers and are not the Aldahmesh variant: 25208612 lists the splice variants c.424-1G > A and c.877 + 3G > T, but those are for MTDPS10 families. 39824030 names c.221+1dup, and 34948281 names c.518+1G>A. Neither is linked to isolated cataract.

**UniProt function and location (AGK_HUMAN, Q53H12, reviewed, 422 aa, entry version 170)**

- CC FUNCTION, paraphrased: a lipid kinase that phosphorylates monoacylglycerol and diacylglycerol to lysophosphatidic acid and phosphatidic acid. Independently of its lipid kinase activity, it is a component of the TIM22 complex, which imports metabolite carriers such as ANT1/SLC25A4 into mitochondria.
- CC SUBCELLULAR LOCATION: "Mitochondrion inner membrane". Also listed: "Mitochondrion intermembrane space". Peripheral membrane protein. Note: "Localizes in the mitochondrion intermembrane space, where it associates with the inner membrane".

**2. Europe PMC mouse and lens search, and PMID 42026151**

The search returned 134 hits. The verbatim portion covered about 39,800 of 119,333 characters, and the rest is a model summary that does not match the verbatim records. The list below was verified only where the verbatim text is visible.

Verified records, in order:
- 42026151: Oocyte-specific acylglycerol kinase loss leads to infertility in mice via mitochondrial dysfunction.
- 42391447: Acylglycerol Kinase Sensitizes Glioblastoma to Temozolomide via Limiting Mitochondrial Damage Related Cellular Senescence. Cell experiments and TCGA analysis; no animal model in the abstract.
- 38927721: Through the Cat-Map Gateway: A Brief History of Cataract Genetics (Genes 2024). A review.
- 40556660: Mitochondrial DNA depletion syndrome and its cardiac complication (Front Cardiovasc Med 2025). A review.
- 39816692: Acylglycerol kinase inhibits macrophage anti-tumor activity via limiting mtDNA release and cGAS-STING-type I IFN response (Theranostics 2025).

Summary-only records, not verified against verbatim text: 41870299, 40101691, 43045776 (col9a1b zebrafish), 40022150 (TIMM29, Drosophila), 42908879, 36891866 (Emory mouse mutant, hereditary cataract, G3 2023), 38872485, 39594457, 41400317, and PPR1053568.

Agk-deficient animal papers:
- **42026151** (Commun Biol 2026;9(1):866, published 2026-04-23). Mice with oocyte-specific Agk disruption. Ovarian atrophy with arrest of early secondary follicles and female sterility. Mitochondrial defects, reduced OXPHOS gene expression. No lens or cataract phenotype. Verbatim quotes: "Ablation of Agk in oocytes causes ovarian atrophy characterized by the arrest of early secondary follicles" and "AGK plays an essential role in oocyte development and folliculogenesis by maintaining mitochondrial function."
- **39816692** (Theranostics 2025;15(4):1304-1319). Macrophage-specific Agk-deficient mice in B16 and LLC tumor models. Reduced tumor growth, more CD8+ Tpex cells, and cGAS-STING/type I IFN activation. No lens or cataract phenotype. Verbatim quote: "Targeting AGK in TAMs may represent a novel strategy to enhance anti-tumoral activity."
- 36891866 (Emory mouse mutant, hereditary cataract) is the only record that could fit a lens phenotype. Its summary does not say whether the mutant is Agk. It needs checking.

Within the verbatim text, no Agk-deficient animal with a lens or cataract phenotype was confirmed.

**PMID 42026151 abstract (Europe PMC, full text in PMC13316015, CC BY-NC-ND)**

Title as above. Authors: Lu T, Li Y, Guo F, Tang C, Zhu S, Dong J, Zhang P, Wang N, Li W, Zhou Y. Journal: Commun Biol, volume 9, issue 1, article 866, 2026 (electronic 2026-04-23). The abstract, paraphrased: AGK localizes to the mitochondrial membrane. Oocyte-specific Agk knockout mice are sterile, with ovarian atrophy and impaired mitochondrial membrane potential, mtDNA copy number, ATP synthesis and ROS balance. Single-cell RNA-seq showed downregulated OXPHOS genes. The authors propose AGK as a diagnostic marker and therapeutic target for female infertility.

**URLs read:**
- https://www.ncbi.nlm.nih.gov/clinvar/?term=AGK%5Bgene%5D+cataract (reCAPTCHA page)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22AGK%22%20AND%20%22isolated%20cataract%22&resultType=core&format=json&pageSize=10
- https://www.uniprot.org/uniprotkb/Q53H12/entry (fallback message)
- https://rest.uniprot.org/uniprotkb/Q53H12.txt
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(%22acylglycerol%20kinase%22%20OR%20AGK)%20AND%20(cataract%20OR%20lens)%20AND%20(mice%20OR%20mouse%20OR%20zebrafish)&resultType=core&format=json&pageSize=15
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42026151&resultType=core&format=json

# Cataract 38 (CTRCT38; MONDO:0013859): AGK-related early-onset non-syndromic cataract. Research report

**How I read the request and how far the evidence goes.** This report covers MONDO:0013859 (cataract 38), OMIM 614691. The causal gene is ***AGK*** (acylglycerol kinase; HGNC:21869 (AGK)). The entity rests on one published family: Aldahmesh et al. 2012, *Hum Mutat* 33:960–962, PMID 22415731. Many template fields have no published data for this disease, and I say so where that applies. Some evidence comes from the allelic disorder Sengers syndrome (MONDO:0008922 (Sengers syndrome)). I use it only as context and label it each time.

**Retrieval limits:** OMIM returned HTTP 403, ClinVar returned a CAPTCHA, and the full text of PMID 22415731 is paywalled. As a result **I could not retrieve the exact HGVS name of the cataract-38 splice variant**. I did not reconstruct it from memory.

---

## 1. Disease information

- **Overview.** Cataract 38 is an autosomal recessive congenital cataract caused by biallelic *AGK* variants. MONDO defines it as "Any early-onset non-syndromic cataract in which the cause of the disease is a mutation in the AGK gene" ([MedGen C3553494](https://www.ncbi.nlm.nih.gov/medgen/C3553494)).
  - The original abstract: "In a multiplex consanguineous family with isolated congenital cataract, we identified a novel autosomal recessive cataract locus on 7q33-q36.1. Exome sequencing revealed a splice-site mutation in AGK, encoding acylglycerol kinase, which we confirm led to aberrant splicing and predicted premature truncation" (PMID 22415731; [PubMed](https://www.pubmed.gov/22415731/)).
  - The UniProt disease note reads: "Cataract 38 (CTRCT38) [MIM:614691]: An opacification of the crystalline lens of the eye becoming evident at birth" ([UniProt Q53H12](https://rest.uniprot.org/uniprotkb/Q53H12.txt)).
- **Identifiers:**
  - MONDO:0013859 (cataract 38)
  - OMIM 614691; the *AGK* gene entry is OMIM 610345 ([MedGen](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/medgen/C3553494/index.html))
  - MedGen C3553494 (UID 766408)
  - DOID:0110245 ([Disease Ontology](https://disease-ontology.org/term/DOID:0110245))
  - I did not retrieve an Orphanet code, an ICD-10/11 code or a MeSH heading specific to this disease. In practice it would fall under the general congenital cataract codes, but I have not verified those codes.
- **Synonyms:** CTRCT38; CATC5 (autosomal recessive congenital cataract 5); cataract 38, autosomal recessive; AGK early-onset non-syndromic cataract ([OLS/MONDO](https://www.ebi.ac.uk/ols4/); [Arizona Hereditary Ocular Diseases](https://disorders.eyes.arizona.edu/node/1974)).
- **Source of the data:** individual-patient case data from one family (three siblings), aggregated in OMIM, MONDO, UniProt and MedGen. There are no EHR or registry data.

## 2. Etiology

- **Cause:** a germline, biallelic (homozygous) splice-site loss-of-function variant in *AGK*. It causes aberrant splicing and predicted premature truncation (PMID 22415731).
- **Genetic risk factors:**
  - Consanguinity. The parents were second cousins ([Arizona](https://disorders.eyes.arizona.edu/node/1974)).
  - No susceptibility loci, GWAS signals or modifier genes have been reported.
- **Environmental risk factors:** none reported. This is a monogenic disorder.
- **Protective factors and gene–environment interactions:** none reported.

## 3. Phenotypes

| Phenotype | HPO term | Type | Onset | Frequency | Notes / source |
|---|---|---|---|---|---|
| Congenital (developmental) cataract, bilateral in all reported cases as far as described | HP:0000519 (Developmental cataract), with exact synonym "Congenital cataract" | Clinical sign | Congenital ("evident at birth") | 3/3 affected siblings | The lens opacities were "not further characterized" ([Arizona](https://disorders.eyes.arizona.edu/node/1974); PMID 22415731) |
| Absence of systemic disease (cardiac, skeletal muscle) | — (negative finding) | — | — | 0/3 | "Thorough systemic evaluation found no evidence of cardiac and skeletal muscle disease" ([OMIM summary via MedGen](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/medgen/C3553494/index.html)); "There are no systemic abnormalities" ([Arizona](https://disorders.eyes.arizona.edu/node/1974)) |

- **Expected secondary visual complications of untreated or treated congenital cataract.** These were *not reported* for this family, so they are listed only as candidate annotations: HP:0000646 (Amblyopia), HP:0000639 (Nystagmus), HP:0000486 (Strabismus), HP:6001302 (Aphakia; after surgery) and HP:0000501 (Glaucoma; for example aphakic glaucoma). No frequency, severity or quality-of-life data exist for CTRCT38.
- **Feature to monitor.** Sengers syndrome causes congenital cataract (about 98%), cardiomyopathy (88%), lactic acidosis (88%, adjusted) and skeletal myopathy (74%, adjusted) (Wu et al. 2023, PMID 37354892). Before calling a case non-syndromic, check for HP:0001639 (Hypertrophic cardiomyopathy) and HP:0003128 (Lactic acidosis).

## 4. Genetic and molecular information

- **Causal gene:** *AGK*, HGNC:21869 (AGK), OMIM 610345, chromosome 7q34. The linkage interval was 7q33–q36.1 ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C3553494); PMID 22415731). UniProt Q53H12 describes a 422-amino-acid protein ([UniProt](https://rest.uniprot.org/uniprotkb/Q53H12.txt)).
- **Protein function (UniProt, paraphrased):**
  - It is a lipid kinase that phosphorylates monoacylglycerol and diacylglycerol to lysophosphatidic acid and phosphatidic acid.
  - Independently of that kinase activity, it is a component of the TIM22 complex, which imports metabolite carriers such as ANT1/SLC25A4 into mitochondria.
  - It localises to the mitochondrial intermembrane space and associates with the inner membrane.
- **Pathogenic variant(s):**
  - One homozygous splice-site variant. The authors showed that it causes aberrant splicing and predicted premature truncation, so it is a loss-of-function variant (PMID 22415731).
  - **I could not retrieve its HGVS name, its ClinVar classification or its gnomAD frequency.**
  - UniProt lists no variant feature for CTRCT38.
  - The variant is germline.
- **Allelic disorder.** Sengers syndrome (OMIM 212350; MONDO:0008922 (Sengers syndrome)) is caused by biallelic *AGK* loss-of-function variants, mostly nonsense, frameshift and splice variants. Examples:
  - c.409C>T (p.Arg137*), c.424-1G>A, c.877+3G>T, c.523_524delAT and c.1035dup (Haghighi et al. 2014, PMID 25208612)
  - c.518+1G>A (PMID 34948281)
  - c.221+1dup (PMID 39824030)
  - The first nonsense variants were reported by Mayr et al. 2012 (PMID 22284826; [PMC3276657](https://pmc.ncbi.nlm.nih.gov/articles/PMC3276657)).
- **Genotype–phenotype.** Homozygous nonsense variants are associated with higher infant mortality in Sengers syndrome (p = 0.005; PMID 37354892). Why the cataract-38 splice allele spares the heart and muscle has not been explained. A plausible but unproven explanation is a hypomorphic splice allele that leaves some normal transcript.
- **Modifier genes, epigenetics, chromosomal abnormalities:** none reported for CTRCT38.
  - A 7.6 kb *AGK* deletion was found in trans with p.Arg137* in a child first misdiagnosed with isolated congenital cataract. Exome copy-number analysis was needed to find it (Gong et al. 2026, PMID 41695748).

## 5. Environmental information

There are no known environmental, lifestyle or infectious contributors. This section does not apply.

## 6. Mechanism and pathophysiology

**Causal chain** (steps 1–2 are shown in humans; steps 3–5 are inferred):

1. A homozygous *AGK* splice-site variant **leads to** aberrant pre-mRNA splicing, shown on patient material (PMID 22415731).
2. Aberrant splicing **results in** a predicted premature stop codon and loss of full-length AGK. This is predicted; the protein level was not reported in the abstract (PMID 22415731).
3. Loss of AGK **leads to** two possible defects. This is inferred by analogy with Sengers syndrome and has not been shown in lens tissue:
   - **3a.** Loss of the kinase-*independent* scaffold role in the TIM22 complex (GO:0042721 (TIM22 mitochondrial import inner membrane insertion complex)). This destabilises the complex and impairs GO:0045039 (protein insertion into mitochondrial inner membrane) for carrier proteins such as ANT. Kang et al. 2017 state that "AGK functions in a kinase-independent manner to maintain the integrity of the TIM22 complex", and that patient cells show a destabilised TIM22 complex (PMID 28712726). Mayr et al. found reduced adenine nucleotide translocator in patient muscle (PMID 22284826).
   - **3b.** Loss of lipid kinase activity (GO:0001727 (lipid kinase activity)). This reduces production of CHEBI:16337 (phosphatidic acid) and CHEBI:132742 (lysophosphatidic acid) from CHEBI:17408 (monoacylglycerol) and diacylglycerol ([UniProt](https://rest.uniprot.org/uniprotkb/Q53H12.txt)). Downstream, this could alter mitochondrial membrane phospholipids such as CHEBI:28494 (cardiolipin); that link is speculative.
4. In the lens, defect 3a and/or 3b **is hypothesised to** disturb lens fibre differentiation or lens lipid composition (GO:0002088 (lens development in camera-type eye)). The original authors left both options open: "it remains to be seen if the mechanism involves perturbation of lenticular lipid composition or aberrant signaling during lens morphogenesis" (PMID 22415731). This step is unproven.
5. The result **is** congenital lens opacity, HP:0000519 (Developmental cataract), in UBERON:0000965 (lens of camera-type eye).
   - **Branch (allelic):** where AGK loss is more severe or affects more tissues, the same chain extends to the heart and skeletal muscle, causing Sengers syndrome (PMID 37354892).

- **Cell types:** CL:0011004 (lens fiber cell) and CL:0002224 (lens epithelial cell). These are inferred; no lens-specific study exists.
- **Subcellular compartment:** GO:0005743 (mitochondrial inner membrane).
- **Immune, epigenetic and omics data (transcriptomic, proteomic, single-cell, CRISPR screens):** none for CTRCT38.

## 7. Anatomical structures affected

- **Organ:** eye, specifically UBERON:0000965 (lens of camera-type eye). There is no secondary organ involvement; systemic evaluation was normal.
- **Cells:** lens fibre and lens epithelial cells (CL terms above; inferred).
- **Subcellular:** mitochondrial inner membrane and intermembrane space (UniProt).
- **Laterality:** the cataract is described as congenital in all three siblings. Bilaterality is typical of recessive congenital cataract, but I could not confirm it from the retrieved text.

## 8. Temporal development

- **Onset:** congenital ("evident at birth"; UniProt).
- **Progression, stages and course:** not described. The disease is presumably lifelong until surgery.
- **Critical period:** for any visually significant congenital cataract, the infant visual-development period matters because of amblyopia risk. This is general paediatric ophthalmology knowledge; I retrieved no CTRCT38-specific source for it.

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Prevalence:** unknown. Only one family has been reported.
- **Population:** a consanguineous Saudi Arabian family of one sister and two brothers, whose parents were second cousins ([OMIM summary via search](https://www.informatics.jax.org/disease/OMIM:614691); [Arizona](https://disorders.eyes.arizona.edu/node/1974)).
- **Penetrance:** complete within the family (3/3 homozygotes affected).
- **Expressivity:** consistent (isolated cataract).
- **Not reported:** anticipation, mosaicism, founder effect, carrier frequency and sex ratio.
- **Population context:** recessive inheritance and homozygosity linked to consanguinity are common in Saudi paediatric cataract cohorts ([J Clin Med 2026](https://www.mdpi.com/2077-0383/15/6/2420)). That cohort's abstract did not mention *AGK*.

## 10. Diagnostics

- **Clinical:** slit-lamp examination and red-reflex testing find the cataract. Systemic work-up is essential to exclude Sengers syndrome: echocardiography for cardiomyopathy, serum lactate, and assessment for myopathy.
- **Genetic testing:**
  - Use a congenital cataract gene panel that includes *AGK*. Genomics England PanelApp lists *AGK* on its "Structural eye disease" panel ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/509/gene/AGK/)).
  - Alternatively, use exome or genome sequencing; the original diagnosis came from exome sequencing (PMID 22415731).
  - Copy-number analysis is important. A 7.6 kb *AGK* deletion would have been missed by sequence analysis alone, and the patient was first misdiagnosed with "isolated congenital cataract" (PMID 41695748).
  - For novel splice variants, RNA studies can confirm the effect, as Aldahmesh et al. did.
- **Differential diagnosis:**
  - Sengers syndrome (*AGK*; cataract plus hypertrophic cardiomyopathy, lactic acidosis and myopathy)
  - Other monogenic congenital cataracts (crystallins, connexins and others)
  - Metabolic, infectious and syndromic causes
- **Screening:** there is no population screening. Cascade testing of relatives is possible.

## 11. Outcome and prognosis

- Survival should be normal, since there is no systemic disease. This is inferred; there are no long-term data.
- Prognosis depends on the timing and success of cataract surgery and amblyopia management. I have no CTRCT38-specific outcome data.
- The prognosis contrasts sharply with Sengers syndrome, which carries high infant mortality, especially with homozygous nonsense variants (PMID 37354892).
- Over time, any child labelled CTRCT38 should be re-checked for cardiac or metabolic involvement.

## 12. Treatment

- **Surgery:** "Cataract surgery may be indicated if the opacities are visually significant" ([Arizona](https://disorders.eyes.arizona.edu/node/1974)). This is typically lens extraction with optical rehabilitation, using NCIT:C49999 (Intraocular Lens Implant Device) or aphakic correction. OLS returned no NCIT hit for "cataract extraction".
- **Rehabilitation:** amblyopia therapy and refractive correction. This is standard care with no disease-specific source.
- **Not available:** pharmacotherapy, pharmacogenomics, gene, cell or RNA therapy, and clinical trials. I found no AGK-targeted trials.

## 13. Prevention

- **Primary prevention:** genetic counselling for consanguineous families. Carrier testing of relatives and prenatal or preimplantation testing are options once the familial variant is known.
- **Secondary prevention:** neonatal red-reflex screening and early surgery.
- **Tertiary prevention:** surveillance for amblyopia and postoperative glaucoma, and for systemic signs of Sengers syndrome.
- **Not applicable:** vaccines and environmental measures.

## 14. Other species and natural disease

- No naturally occurring *AGK*-related cataract has been reported in animals. OMIA was not queried successfully, and nothing was found in searches.
- Taxa relevant to orthology: NCBITaxon:9606 (Homo sapiens) and NCBITaxon:10090 (Mus musculus). I did not retrieve the NCBI Gene ID for mouse *Agk*.

## 15. Model organisms

- **No lens or cataract model of *AGK* deficiency was found.**
- Conditional *Agk* mouse knockouts exist, but none reports a lens phenotype:
  - **Oocyte-specific knockout:** causes female infertility through mitochondrial dysfunction. "Ablation of Agk in oocytes causes ovarian atrophy characterized by the arrest of early secondary follicles" (Lu et al. 2026, *Commun Biol*, PMID 42026151).
  - **Macrophage-specific knockout:** boosts cGAS-STING-driven anti-tumour immunity (PMID 39816692).
- **In vitro:** AGK-deficient human cells and Sengers patient fibroblasts show TIM22 complex destabilisation (PMID 28712726).
- **Gap:** a lens-specific *Agk* knockout, or zebrafish *agk* morphants or mutants, would be needed to test the mechanism in section 6.

---

### Key evidence items

| PMID | Evidence type | Quote / finding |
|---|---|---|
| 22415731 | Human, one family | "Exome sequencing revealed a splice-site mutation in AGK… which we confirm led to aberrant splicing and predicted premature truncation." |
| 37354892 | Human, systematic review | "biallelic AGK pathogenic variants have also been identified in a familial case of non-syndromic isolated cataract"; cataract in 98% of Sengers cases |
| 28712726 | In vitro / patient cells | "AGK functions in a kinase-independent manner to maintain the integrity of the TIM22 complex" |
| 22284826 | Human / patient muscle | *AGK* loss-of-function causes Sengers syndrome; reduced adenine nucleotide translocator |
| 25208612 | Human | Spectrum of *AGK* variants in 29 Sengers patients |
| 41695748 | Human case | *AGK* deletion plus p.Arg137*: Sengers syndrome misdiagnosed as isolated congenital cataract |
| 42026151 | Mouse | Oocyte-specific *Agk* loss causes infertility; no lens data |

**Sources:**
- [PubMed 22415731](https://www.pubmed.gov/22415731/)
- [Arizona Hereditary Ocular Diseases – CATC5](https://disorders.eyes.arizona.edu/node/1974)
- [MedGen C3553494](https://www.ncbi.nlm.nih.gov/medgen/C3553494)
- [MGI OMIM:614691](https://www.informatics.jax.org/disease/OMIM:614691)
- [Disease Ontology DOID:0110245](https://disease-ontology.org/term/DOID:0110245)
- [UniProt Q53H12](https://rest.uniprot.org/uniprotkb/Q53H12.txt)
- [PanelApp AGK](https://panelapp.genomicsengland.co.uk/panels/509/gene/AGK/)
- [Mayr 2012, PMC3276657](https://pmc.ncbi.nlm.nih.gov/articles/PMC3276657)
- [Kang 2017, PubMed 28712726](https://www.pubmed.gov/28712726/)
- [Sengers review, PMC4167147](https://pmc.ncbi.nlm.nih.gov/articles/PMC4167147)
- [Europe PMC REST](https://www.ebi.ac.uk/europepmc/) (abstracts for PMIDs 37354892, 41695748, 25208612, 42026151, 39816692)
- [EBI OLS4](https://www.ebi.ac.uk/ols4/) (ontology IDs)
- [Saudi paediatric cataract cohort, J Clin Med](https://www.mdpi.com/2077-0383/15/6/2420)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 14 |
| On topic | 12 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:22415731` *(abstract only)*: "not further characterized"
  - Text part not found as substring: 'not further characterized' (note: only abstract available for PMID:22415731, full text may contain this excerpt)
- `PMID:41695748`: "isolated congenital cataract"
  - Text part not found as substring: 'isolated congenital cataract'

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 35 |
| Resolved | 28 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 27 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 24 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `UBERON:0000965` (3 mentions) - the report calls it "lens (uberon, exact)", "lens of camera-type eye"; UBERON calls it **lens of camera-type eye**
- `HP:0000501` (2 mentions) - the report calls it "glaucoma (hp, exact)", "Glaucoma; for example aphakic glaucoma"; HP calls it **Glaucoma**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000519` (3 mentions) - the report calls it "congenital cataract (hp, exact)", "Developmental cataract"; HP calls it **Developmental cataract**, and lists "Congenital cataract" among its other names
- `HP:0000007` (2 mentions) - the report calls it "autosomal recessive inheritance (hp, exact)", "Autosomal recessive inheritance"; HP calls it **Autosomal recessive inheritance**
- `CL:0011004` (2 mentions) - the report calls it "lens fiber cell (cl)", "lens fiber cell"; CL calls it **lens fiber cell**
- `CL:0002224` (2 mentions) - the report calls it "lens epithelial cell (cl)", "lens epithelial cell"; CL calls it **lens epithelial cell**
- `GO:0045039` (2 mentions) - the report calls it "protein insertion into mitochondrial inner membrane (go, exact)", "protein insertion into mitochondrial inner membrane"; GO calls it **protein insertion into mitochondrial inner membrane**
- `GO:0042721` (2 mentions) - the report calls it "TIM22 mitochondrial import inner membrane insertion complex (go)", "TIM22 mitochondrial import inner membrane insertion complex"; GO calls it **TIM22 mitochondrial import inner membrane insertion complex**
- `GO:0002088` (2 mentions) - the report calls it "lens development in camera-type eye (go, exact)", "lens development in camera-type eye"; GO calls it **lens development in camera-type eye**
- `GO:0001727` (2 mentions) - the report calls it "lipid kinase activity (go, exact)", "lipid kinase activity"; GO calls it **lipid kinase activity**
- `CHEBI:16337` (2 mentions) - the report calls it "phosphatidic acid (chebi, exact)", "phosphatidic acid"; CHEBI calls it **phosphatidic acid**
- `NCIT:C49999` (2 mentions) - the report calls it "intraocular lens (ncit)", "Intraocular Lens Implant Device"; NCIT calls it **Intraocular Lens Implant Device**, and lists "Intraocular Lens" among its other names
- `MONDO:0008922` (3 mentions) - the report calls it "Sengers syndrome (mondo)", "Sengers syndrome"; MONDO calls it **Sengers syndrome**
- `NCBITaxon:9606` (2 mentions) - the report calls it "Homo sapiens (ncbitaxon, exact)", "Homo sapiens"; NCBITaxon calls it **Homo sapiens**
- `NCBITaxon:10090` (2 mentions) - the report calls it "Mus musculus (ncbitaxon, exact)", "Mus musculus"; NCBITaxon calls it **Mus musculus**
- `HP:0001639` (2 mentions) - the report calls it "hypertrophic cardiomyopathy (hp, exact)", "Hypertrophic cardiomyopathy"; HP calls it **Hypertrophic cardiomyopathy**
- `HP:0000639` (2 mentions) - the report calls it "nystagmus (hp, exact)", "Nystagmus"; HP calls it **Nystagmus**
- `HP:0000486` (2 mentions) - the report calls it "strabismus (hp, exact)", "Strabismus"; HP calls it **Strabismus**
- `GO:0005743` (2 mentions) - the report calls it "mitochondrial inner membrane (go, exact)", "mitochondrial inner membrane"; GO calls it **mitochondrial inner membrane**
- `HP:0000646` (2 mentions) - the report calls it "amblyopia (hp, exact)", "Amblyopia"; HP calls it **Amblyopia**
- `HP:0003128` (2 mentions) - the report calls it "lactic acidosis (hp, exact)", "Lactic acidosis"; HP calls it **Lactic acidosis**
- `CHEBI:28494` (2 mentions) - the report calls it "Cardiolipin (chebi, exact)", "cardiolipin"; CHEBI calls it **cardiolipin**
- `CHEBI:132742` (2 mentions) - the report calls it "lysophosphatidic acid (chebi, exact)", "lysophosphatidic acid"; CHEBI calls it **lysophosphatidic acid**
- `CHEBI:17408` (2 mentions) - the report calls it "monoacylglycerol (chebi, exact)", "monoacylglycerol"; CHEBI calls it **monoacylglycerol**
- `GO:0004143` (1 mention) - the report calls it "diacylglycerol kinase activity (go, exact)"; GO calls it **ATP-dependent diacylglycerol kinase activity**, and lists "diacylglycerol kinase activity (ATP)" among its other names
- `HP:6001302` (2 mentions) - the report calls it "aphakia (hp, exact)", "Aphakia; after surgery"; HP calls it **Aphakia**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000519` - called "congenital cataract (hp, exact)", "Developmental cataract"
- `HP:0000007` - called "autosomal recessive inheritance (hp, exact)", "Autosomal recessive inheritance"
- `UBERON:0000965` - called "lens (uberon, exact)", "lens of camera-type eye"
- `CL:0011004` - called "lens fiber cell (cl)", "lens fiber cell"
- `CL:0002224` - called "lens epithelial cell (cl)", "lens epithelial cell"
- `GO:0045039` - called "protein insertion into mitochondrial inner membrane (go, exact)", "protein insertion into mitochondrial inner membrane"
- `GO:0042721` - called "TIM22 mitochondrial import inner membrane insertion complex (go)", "TIM22 mitochondrial import inner membrane insertion complex"
- `GO:0002088` - called "lens development in camera-type eye (go, exact)", "lens development in camera-type eye"
- `GO:0001727` - called "lipid kinase activity (go, exact)", "lipid kinase activity"
- `CHEBI:16337` - called "phosphatidic acid (chebi, exact)", "phosphatidic acid"
- `NCIT:C49999` - called "intraocular lens (ncit)", "Intraocular Lens Implant Device"
- `MONDO:0008922` - called "Sengers syndrome (mondo)", "Sengers syndrome"
- `NCBITaxon:9606` - called "Homo sapiens (ncbitaxon, exact)", "Homo sapiens"
- `NCBITaxon:10090` - called "Mus musculus (ncbitaxon, exact)", "Mus musculus"
- `HP:0001639` - called "hypertrophic cardiomyopathy (hp, exact)", "Hypertrophic cardiomyopathy"
- `HP:0000639` - called "nystagmus (hp, exact)", "Nystagmus"
- `HP:0000486` - called "strabismus (hp, exact)", "Strabismus"
- `GO:0005743` - called "mitochondrial inner membrane (go, exact)", "mitochondrial inner membrane"
- `HP:0000646` - called "amblyopia (hp, exact)", "Amblyopia"
- `HP:0003128` - called "lactic acidosis (hp, exact)", "Lactic acidosis"
- `CHEBI:28494` - called "Cardiolipin (chebi, exact)", "cardiolipin"
- `CHEBI:132742` - called "lysophosphatidic acid (chebi, exact)", "lysophosphatidic acid"
- `CHEBI:17408` - called "monoacylglycerol (chebi, exact)", "monoacylglycerol"
- `HP:0000501` - called "glaucoma (hp, exact)", "Glaucoma; for example aphakic glaucoma"
- `HP:6001302` - called "aphakia (hp, exact)", "Aphakia; after surgery"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:22415731` (2 mentions)
- `MIM:614691` (2 mentions)
- `PubMed:22415731` (1 mention)
- `EXT_ID:42026151` (2 mentions)
- `DOID:0110245` (5 mentions)
- `OMIM:614691` (4 mentions)