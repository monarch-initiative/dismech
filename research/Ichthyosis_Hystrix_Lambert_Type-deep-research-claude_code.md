---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-09T17:56:46.642004'
end_time: '2026-12-09T18:02:24.140535'
duration_seconds: 337.5
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Ichthyosis Hystrix Lambert Type
  mondo_id: MONDO:0007809
  category: Mendelian
  causal_genes: KRT10
  omim_id: OMIM:146600
  synonyms: ichthyosis, Lambert type; ichthyosis hystrix gravior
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
  num_turns: 1
  total_cost_usd: 1.50390347
  session_id: a987eb22-d590-4a2b-bfdf-2226a25ed765
  stop_reason: end_turn
  tool_calls: 125
  retrieval_calls: 125
  assistant_text_blocks: 12
citation_count: 17
reference_validation:
  total_references: 18
  verified: 17
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.056
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:20798280
  relevance_assessed: 17
  on_topic: 9
  unresolved_references:
  - PMC:PMC2120736
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 74
  verified: 68
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 63
  labels_matching: 54
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: HP:0000989
    reported_labels:
    - Pruritus
    - Not documented for IHL in retrieved sources:** pruritus
    ontology_label: Pruritus
  - term_id: GO:0005730
    reported_labels:
    - nucleolus
    - nucleolus; relevant to the ichthyosis with confetti comparison
    ontology_label: nucleolus
  - term_id: MONDO:0007808
    reported_labels:
    - ichthyosis hystrix of Curth-Macklin
    - KRT1
    ontology_label: ichthyosis hystrix of Curth-Macklin
  labels_variant: 6
  not_configured: 4
  not_configured_terms:
  - ORPHA:79504
  - MGI:96685
  - MGI:2180882
  - MGI:3056582
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Ichthyosis Hystrix Lambert Type
- **MONDO ID:** MONDO:0007809 (if available)
- **Causal gene(s):** KRT10
- **OMIM:** OMIM:146600
- **Synonyms:** ichthyosis, Lambert type; ichthyosis hystrix gravior
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Ichthyosis Hystrix Lambert Type** covering all of the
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

I'm still gathering sources. Next I'm looking up the KRT10 reports that define this type (Wang et al. 2007 and 2016).

Two lookups are running now: one reads the case-report full texts, the other gets ontology IDs. Meanwhile I'm searching for animal models, treatment, and variant data.

I'll run the exact-match OLS4 searches in parallel, starting with the primary HP terms and the first GO terms.

I'm waiting for the full-text and ontology lookups to finish before I write the report.

The primary HP, GO terms all resolved. Next I'll run the HP fallbacks, the CL/UBERON/CHEBI/NCIT/NCBITaxon terms, and the HGNC lookups.

I'm still waiting on the two lookups: the full texts of the key KRT10 papers and the ontology IDs. I'll write the report once both are in.

I'm waiting on the two background lookups: the full-text extraction and the ontology IDs. I'll write the report when they come back.

Most terms resolved on exact match. Seven queries returned nothing exact, so I'll run the non-exact fallback for those, as the instructions specify.

I could not read any of the three full texts. Europe PMC returned errors for two of them and timed out on the third, so I have no variant, clinical, or histology facts to report.

- **A) PMC10114500 (Knight et al. 2023, KRT10 ichthyosis hystrix):** HTTP 500 Internal Server Error. A 500 is a permanent failure, so sending this URL again would fail the same way. Nothing was read.
- **B) PMC3085938 (Choate et al. 2010, ichthyosis with confetti):** HTTP 500 Internal Server Error. Same result as A, and the same caveat applies.
- **C) PMC5918167 (Terrinoni et al. 2018, PLoS One):** timed out ("No data for 30s") on two attempts. I retried once because a timeout is retryable, and it failed again. The site or network did not answer, so further retries in this session are unlikely to help.

Nothing from these pages is in this report. For the variant nomenclature, you would need the articles themselves, for example through the PMC or journal pages, or a later attempt at the Europe PMC endpoints. I did not try those alternate URLs because they were not among the ones you gave me.

I'm still waiting on the ontology ID lookup. The report will follow once it returns.

All requested lookups are done. Every ID below appeared in an OLS4 or HGNC response. Where a query had no exact match, I used the best non-exact hit and marked it in the Note column.

**HP (ontology=hp)**

| Query | CURIE | Exact label | Note |
|---|---|---|---|
| Hyperkeratosis | HP:0000962 | Hyperkeratosis | |
| Ichthyosis | HP:0008064 | Ichthyosis | |
| Verrucous hyperkeratosis | none exact | | Non-exact top hit: HP:0031288 "Cobblestone-like hyperkeratosis". Approximate only. |
| Verrucous skin lesion | none exact | | Not tried non-exact. |
| Orthokeratosis | HP:0040162 | Orthokeratosis | "Orthokeratotic hyperkeratosis" not queried, since the primary resolved. |
| Abnormal blistering of the skin | HP:0008066 | Abnormal blistering of the skin | |
| Palmoplantar keratoderma | HP:0000982 | Palmoplantar keratoderma | |
| Autosomal dominant inheritance | HP:0000006 | Autosomal dominant inheritance | |
| Childhood onset | HP:0011463 | Childhood onset | |
| Infantile onset | HP:0003593 | Infantile onset | |
| Hyperkeratotic papules | HP:0045059 | Hyperkeratotic papule | Exact query empty. Non-exact top hit, singular label. |
| Pruritus | HP:0000989 | Pruritus | |
| Fissured skin | HP:0031057 | Skin fissure | Exact query empty. Non-exact top hit. |
| Unusual skin odor / Abnormal body odor | none | | No hits either way. |
| Recurrent skin infections | HP:0001581 | Recurrent skin infections | |
| Binucleated keratinocytes | none | | No exact hit. Skipped per instructions. |
| Hypohidrosis | HP:0000966 | Hypohidrosis | |
| Erythroderma | HP:0001019 | Erythroderma | |

**GO (ontology=go)**

| Query | CURIE | Exact label |
|---|---|---|
| keratinization | GO:0031424 | keratinization |
| keratinocyte differentiation | GO:0030216 | keratinocyte differentiation |
| intermediate filament cytoskeleton organization | GO:0045104 | intermediate filament cytoskeleton organization |
| intermediate filament | GO:0005882 | intermediate filament |
| keratin filament | GO:0045095 | keratin filament |
| nucleolus | GO:0005730 | nucleolus |
| perinuclear region of cytoplasm | GO:0048471 | perinuclear region of cytoplasm |
| cornified envelope | GO:0001533 | cornified envelope |
| epidermis development | GO:0008544 | epidermis development |
| establishment of skin barrier | GO:0061436 | establishment of skin barrier |
| structural constituent of skin epidermis | GO:0030280 | structural constituent of skin epidermis |

**CL (ontology=cl)**

| Query | CURIE | Exact label |
|---|---|---|
| keratinocyte | CL:0000312 | keratinocyte |
| epidermal cell | CL:0000362 | epidermal cell |
| spinous cell | CL:4052060 | spinous cell |
| granular cell of epidermis | CL:0002189 | granular cell of epidermis |
| basal cell of epidermis | CL:0002187 | basal cell of epidermis |
| corneocyte | CL:0002153 | corneocyte |

**UBERON (ontology=uberon)**

| Query | CURIE | Exact label | Note |
|---|---|---|---|
| skin of body | UBERON:0002097 | skin of body | |
| epidermis | UBERON:0001003 | skin epidermis | No term has the exact label "epidermis". UBERON:0001003 is the closest. UBERON:0007376 "outer epithelium" has "epidermis" as an exact synonym. |
| stratum spinosum of epidermis | UBERON:0002026 | stratum spinosum of epidermis | |
| stratum granulosum of epidermis | UBERON:0002069 | stratum granulosum of epidermis | |
| stratum corneum of epidermis | UBERON:0002027 | stratum corneum of epidermis | |
| skin of palm | UBERON:0013777 | skin of palm of manus | Exact query empty. Non-exact top hit. |
| skin of sole | UBERON:0013778 | skin of sole of pes | Exact query empty. Non-exact top hit. |
| face | UBERON:0001456 | face | |
| skin of trunk | UBERON:0001085 | skin of trunk | |
| limb skin | UBERON:0001419 | skin of limb | Exact synonym "limb skin". |

**CHEBI (ontology=chebi)**

| Query | CURIE | Exact label | Note |
|---|---|---|---|
| acitretin | CHEBI:50172 | acitretin | |
| urea | CHEBI:16199 | urea | |
| salicylic acid | CHEBI:16914 | salicylic acid | |
| lactic acid | CHEBI:749277 | lactic acid | "Lactic acid" is also a synonym of CHEBI:28358 (rac-lactic acid) and CHEBI:78320. Choose deliberately. |
| tazarotene | CHEBI:32184 | tazarotene | |
| calcipotriol | CHEBI:50749 | calcipotriol | |
| petrolatum | CHEBI:753513 | petrolatum | |

**NCIT (ontology=ncit)**

| Query | CURIE | Exact label | Note |
|---|---|---|---|
| Acitretin | NCIT:C985 | Acitretin | |
| Emollient | NCIT:C176632 | Emollient Excipient | "Emollient" is an exact synonym, not the label. |
| Keratolytic Agent | none exact | | Non-exact top hit: NCIT:C125002 "Topical Trichloroacetic Acid". Weak match, not a true equivalent. |
| Retinoid | NCIT:C68299 | Retinoid | |
| Genetic Testing | NCIT:C15709 | Genetic Testing | |
| Genetic Counseling | NCIT:C15240 | Genetic Counseling | |
| Skin Biopsy | NCIT:C51692 | Skin Biopsy | |
| Electron Microscopy | NCIT:C16854 | Electron Microscopy | |

**HGNC**

I went straight to the REST API and did not check whether OLS has an hgnc ontology.

| Symbol | HGNC ID | Approved name |
|---|---|---|
| KRT10 | HGNC:6413 | keratin 10 |
| KRT1 | HGNC:6412 | keratin 1 |

**NCBITaxon (ontology=ncbitaxon)**

| Query | CURIE | Exact label |
|---|---|---|
| Homo sapiens | NCBITaxon:9606 | Homo sapiens |
| Mus musculus | NCBITaxon:10090 | Mus musculus |
| Canis lupus familiaris | NCBITaxon:9615 | Canis lupus familiaris |
| Bos taurus | NCBITaxon:9913 | Bos taurus |

**URLs read**

All are under https://www.ebi.ac.uk/ols4/api/search with the query parameters shown above. Each query used `exact=true`, with a non-exact retry where that returned nothing. The HGNC records came from:
- https://rest.genenames.org/fetch/symbol/KRT10
- https://rest.genenames.org/fetch/symbol/KRT1

# Ichthyosis Hystrix, Lambert Type (IHL; MONDO:0007809; OMIM #146600): research report

**Scope.** This report covers the disease with identifiers MONDO:0007809 (Mondo label "ichthyosis histrix, Lambert type") and OMIM #146600, whose proposed causal gene is ***KRT10*** (keratin 10, HGNC:6413; OMIM *148080; chromosome 17q21.2).

**Main caveats**
- **The gene–disease link rests on one family.** OMIM supports the KRT10 link with a single heterozygous missense variant (p.Leu435Pro; allelic variant 148080.0026) in one Chinese family (Wang et al. 2016, PMID 27212473). OMIM marks the link as provisional ("?").
- **An earlier study of the same kind of family found nothing in KRT10.** Wang et al. 2010 (PMID 20605767) sequenced KRT10 in a three-generation IHL family and reported no pathogenic mutation.
- **Some key sources could not be read.** The full OMIM entry, Orphanet, and several full-text articles were blocked by bot protection or server errors. Claims drawn from them are taken from search snippets or database cross-references and are marked as such.
- **Direct quotes are limited to short fragments.** Where I could not get the verbatim abstract, I paraphrase and do not put text in quotation marks.

---

## 1. Disease information

**Overview.** IHL is a very rare autosomal dominant keratinizing disorder (a "keratinopathic" ichthyosis).
- Skin is normal at birth. Within a few months, striking spiny ("porcupine-quill"), verrucous hyperkeratotic lesions develop.
- The face, palms and soles are spared, and there is no blistering. Some patients improve markedly in summer.
- Ultrastructure shows binucleated cells and tonofilament "shells" around the nucleus in the upper keratinocytes.
- This summary comes from the OMIM-derived definition on MedGen ([MedGen 98487](https://www.ncbi.nlm.nih.gov/medgen/98487)), citing Penrose & Stern 1958, Wang et al. 2007 and Wang et al. 2016.
- The name comes from the historical Lambert family ("porcupine man", Edward Lambert, shown before the Royal Society in 1731). Between 1731 and 1851, 11 members across 4 generations were affected. Penrose & Stern ([Ann Hum Genet 1958;22:258–283, doi:10.1111/j.1469-1809.1958.tb01421.x](https://pmc.ncbi.nlm.nih.gov/articles/PMC3884936)) rejected the earlier claim of Y-linked inheritance and favoured autosomal dominant inheritance, because females were also affected.

**Identifiers.** Mondo cross-references come from the [OLS4 record for MONDO:0007809](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0007809).

| Resource | ID |
|---|---|
| MONDO | MONDO:0007809 (ichthyosis histrix, Lambert type) |
| OMIM | 146600 |
| Orphanet | ORPHA:79504 ("Ichthyosis hystrix gravior") |
| MeSH | C536087 (supplementary concept) |
| UMLS / MedGen | C0432311 / 98487 |
| SNOMED CT | 254174005 |
| GARD | 0009497 |
| ICD-9 | 757.39 (related) |
| ICD-10 / ICD-11 | Not retrieved; Mondo lists no ICD-10/11 cross-reference |

**Synonyms.**
- From Mondo/MedGen: ichthyosis, Lambert type; ichthyosis hystrix gravior; Lambert type ichthyosis; "porcupine man".
- Related but distinct entities:
  - MONDO:0007808 (ichthyosis hystrix of Curth-Macklin), caused by *KRT1*, OMIM 146590.
  - MONDO:0007239 (epidermolytic ichthyosis); "ichthyosis hystrix Brocq type" is a synonym.
  - MONDO:0018781 (KID syndrome); "ichthyosis hystrix Rheydt type" is a synonym.

**Data source type.** All information comes from aggregated disease-level resources (OMIM, MedGen, Mondo) and from case reports of single families. There is no EHR or registry data.

## 2. Etiology

**Causal factors.**
- **Genetic.** A heterozygous germline *KRT10* missense variant, p.Leu435Pro (L435P), segregated completely with disease in a Chinese family (3 affected across 2 generations, first described in 2007). It was absent from 100 ethnically matched controls.
  - Source: OMIM summary of Wang et al., *Eur J Dermatol* 2016;26(5):493–495, PMID 27212473, doi:10.1684/ejd.2016.2808 ([OMIM 146600](https://omim.org/entry/146600), via search snippet).
  - The 2016 paper has no PubMed abstract. Its title frames the question: *"Ichthyosis hystrix Lambert type and Curth-Macklin type are a single entity with affected (KRT1 mutation) or unaffected (KRT10 mutation) palms and soles?"*
- **Conflicting evidence.** Wang et al. 2010 (*Eur J Dermatol* 20:567–572, PMID 20605767) studied a three-generation family (3 affected, 5 unaffected).
  - Immunostaining showed altered K1, K2 and K10 distribution.
  - Sequencing of *KRT1*, *KRT2*, *KRT10* and plakoglobin found no pathogenic mutation.
  - Linkage excluded the 1q epidermal differentiation complex, 6p (desmoplakin) and 18q (desmosomal cadherins).
  - The authors proposed that other keratin-interacting genes might be responsible (paraphrase of abstract retrieved via Europe PMC).
- **Another KRT10 ichthyosis hystrix family.** Knight et al. 2023 (*JAAD Case Rep* 35:22–24, PMID 37089757) described a father and daughter with ichthyosis hystrix and a heterozygous *KRT10* frameshift, c.1349dupC. It is reported as p.Arg450Profs*124 in the 2B domain region; the snippet wording on its effect on protein length is inconsistent and should be checked in the full text.
  - The father had linear verrucous hyperkeratotic lesions on the legs. The daughter was erythrodermic on day 1 with diffuse desquamation ([JAAD Case Rep full text](https://www.jaadcasereports.org/article/S2352-5126(23)00072-3/fulltext); snippet only).
  - It is unclear whether this family meets OMIM's IHL criteria (neonatal erythroderma is atypical).
- **Environmental, infectious and toxic causes:** none reported.

**Risk factors.**
- Having an affected parent: autosomal dominant inheritance gives a 50% risk to offspring (inferred from the AD pattern).
- No susceptibility loci, GWAS hits or environmental risk factors have been reported.

**Protective factors.**
- No genetic protective factors have been reported. Revertant mosaicism (mitotic recombination on 17q) protects patches of skin in the allelic disorder ichthyosis with confetti ([Choate et al., *Science* 2010, PMID 20798280](https://pubmed.ncbi.nlm.nih.gov/20798280/)). It has **not** been reported in IHL.
- **Environmental:** summer, presumably through warmth and humidity, is associated with spontaneous fading of lesions. Wang et al. 2007, *Br J Dermatol* 156:1027–1031, PMID 17355236, report that lesions faded in summer without treatment.

**Gene–environment interactions.** The only observation is the seasonal (summer) improvement in KRT10-associated IHL (PMID 17355236). Its mechanism has not been studied.

## 3. Phenotypes

| Phenotype | HPO | Onset / course | Frequency | Source |
|---|---|---|---|---|
| Spiny / verrucous hyperkeratosis (porcupine-like) | HP:0000962 (Hyperkeratosis); HP:0045059 (Hyperkeratotic papule) | Within the first months; chronic, with seasonal fluctuation | Universal (defining) | MedGen/OMIM; PMID 17355236 |
| Ichthyosis | HP:0008064 (Ichthyosis) | Infancy | Universal | MedGen |
| Orthokeratotic hyperkeratosis (histology) | HP:0040162 (Orthokeratosis) | n/a | Listed on MedGen as an HPO feature | MedGen |
| Absence of blistering | Negative for HP:0008066 (Abnormal blistering of the skin) | n/a | Characteristic; separates IHL from epidermolytic ichthyosis | MedGen; PMID 17355236 |
| Palms and soles spared | Negative for HP:0000982 (Palmoplantar keratoderma) | n/a | Characteristic; separates IHL from Curth-Macklin type | PMID 17355236 ("The face, palms and soles were unaffected.") |
| Face spared | n/a | n/a | Characteristic | PMID 17355236 |
| Summer improvement | No HPO term identified | Episodic/seasonal | "Some patients" | MedGen; PMID 17355236 |
| Neonatal erythroderma (in the KRT10 frameshift family only) | HP:0001019 (Erythroderma) | Neonatal | 1 case | PMID 37089757 |

- **Onset:** HP:0003593 (Infantile onset).
- **Quality of life:** no QoL studies of IHL exist. The visible, disfiguring hyperkeratosis is expected to affect appearance and psychosocial wellbeing, but this is inferred and has no data behind it.
- **Not documented for IHL in retrieved sources:** pruritus (HP:0000989), fissuring (HP:0031057 (Skin fissure)), recurrent skin infections (HP:0001581) and hypohidrosis (HP:0000966).

## 4. Genetic and molecular information

- **Causal gene:** *KRT10*, HGNC:6413 (keratin 10), OMIM *148080, 17q21.2, NCBI Gene 3858. Reference transcript used in ClinVar: NM_000421.5. It encodes a type I intermediate-filament keratin of suprabasal keratinocytes that pairs with type II keratin 1 (*KRT1*, HGNC:6412).
- **Reported variants:**

| Variant | Type | Origin | Evidence |
|---|---|---|---|
| p.Leu435Pro (OMIM 148080.0026); cDNA not confirmed from source | Missense, toward the C-terminal end of the rod domain (exact position not confirmed) | Germline, familial | Segregation in 1 family; absent in 100 controls (PMID 27212473 via OMIM) |
| c.1349dupC (reported as p.Arg450Profs*124) | Frameshift | Germline, father to daughter | PMID 37089757 |

- **Classification:** I found no ClinVar record of L435P linked to IHL. ClinVar Miner lists nearby *KRT10* variants, such as p.Leu435Arg and p.Leu436Pro, under epidermolytic ichthyosis ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/7239/gene/KRT10)). Under ACMG criteria, L435P would at most reach likely pathogenic on current data (one family, a proline in a helical domain). This is my assessment, not a published classification.
- **Population allele frequency:** gnomAD data could not be retrieved. Such variants are expected to be absent from population databases.
- **Functional consequence:** dominant-negative disruption of the K1/K10 filament network is presumed by analogy with other *KRT10* rod-domain mutations; it has not been shown experimentally for L435P.
- **Allelic disorders of *KRT10*:**
  - Epidermolytic ichthyosis (MONDO:0007239).
  - Ichthyosis with confetti, caused by C-terminal frameshifts producing arginine-rich tails that "redirect keratin 10 from the cytokeratin filament network to the nucleolus" (PMID 20798280).
  - A *KRT10* deletion (p.Glu445_Ile446delinsAsp at the end of the 2B domain) found in a sporadic Curth-Macklin-type patient (Terrinoni et al., *PLoS One* 2018, PMID 29689068).
- **Modifier genes, epigenetics, chromosomal abnormalities:** none reported. In the Wang 2010 family, linkage pointed to 12q and 17q, but no mutation was found (OMIM via snippet; PMID 20605767).

## 5. Environmental information

- No toxic, occupational, lifestyle or infectious causes are known.
- Season/climate is the only known modifier: lesions improve in summer (PMID 17355236).

## 6. Mechanism and pathophysiology

**Causal chain.** Most steps are inferred from general keratinopathy biology and the IHL ultrastructure; little has been demonstrated specifically for IHL.

1. A heterozygous germline *KRT10* variant (L435P missense, or the c.1349dupC frameshift) **leads to** the production of a mutant K10 protein. *(Demonstrated genetically in 1–2 families.)*
2. The mutant K10 is incorporated with wild-type K10 and K1 into suprabasal heterodimers, which **results in** abnormal assembly of the keratin intermediate-filament network through a dominant-negative effect. *(Inferred.)*
3. The disturbed network **leads to** abnormal keratin distribution and filament collapse into perinuclear "tonofilament shells" in the upper spinous and granular layers. *(Demonstrated morphologically: Wang 2007 EM, PMID 17355236; altered K1/K2/K10 staining, PMID 20605767.)*
4. **Branch A:** the shells and binucleation suggest a cytoskeleton-dependent nuclear or cell-division abnormality, possibly reflecting a cytokinesis defect. *(Inferred.)* This differs from **Branch B**, the cytolysis and blistering of epidermolytic ichthyosis, which is **absent** in IHL. This suggests a milder or different mechanical defect. *(Inferred from the phenotype.)*
5. Abnormal terminal differentiation and cornification **result in** compensatory massive orthokeratotic hyperkeratosis. *(Inferred.)*
6. The result is clinically visible spiny, verrucous scales over the trunk and limbs. Sparing of palms and soles is thought to reflect site-specific keratins (e.g., K9 and K1 dominate palmoplantar epidermis, so a K1 defect affects palms and soles while a K10 defect may be compensated). *(Hypothesis framed by Wang et al. 2016's title; not demonstrated.)*
7. Seasonal factors (humidity, temperature) **modulate** the degree of hyperkeratosis. *(Observed; mechanism unknown.)*

**Comparison point.** In the allelic disorder ichthyosis with confetti, arginine-rich frameshift tails drive nuclear and nucleolar mislocalization of K10. Renz et al. 2019 (*J Cell Mol Med* 23:8442–8452, PMID 31638346) found: *"of the various 3′ frameshift variants of KRT10, exclusively arginine-rich C-termini lead to nuclear localization of K10."* Whether the IHL frameshift (c.1349dupC) yields an arginine-rich tail was not verified.

**Ontology suggestions**
- **GO processes:** GO:0031424 (keratinization), GO:0030216 (keratinocyte differentiation), GO:0045104 (intermediate filament cytoskeleton organization), GO:0008544 (epidermis development), GO:0061436 (establishment of skin barrier).
- **GO function:** GO:0030280 (structural constituent of skin epidermis).
- **GO components:** GO:0045095 (keratin filament), GO:0005882 (intermediate filament), GO:0048471 (perinuclear region of cytoplasm), GO:0001533 (cornified envelope), and GO:0005730 (nucleolus; relevant to the ichthyosis with confetti comparison).
- **CL:** CL:0000312 (keratinocyte), CL:4052060 (spinous cell), CL:0002189 (granular cell of epidermis), CL:0002153 (corneocyte).

**Omics, single-cell, metabolic and immune data:** none published for IHL.

## 7. Anatomical structures affected

- **Primary organ:** UBERON:0002097 (skin of body), specifically UBERON:0001003 (skin epidermis).
- **Layers:**
  - UBERON:0002026 (stratum spinosum of epidermis) and UBERON:0002069 (stratum granulosum of epidermis) carry the binucleated cells and shells.
  - UBERON:0002027 (stratum corneum of epidermis) shows the hyperkeratosis.
- **Sites:**
  - Involved: UBERON:0001085 (skin of trunk) and UBERON:0001419 (skin of limb). Legs were involved in PMID 37089757.
  - Spared: UBERON:0001456 (face), UBERON:0013777 (skin of palm of manus) and UBERON:0013778 (skin of sole of pes).
- **Lateralization:** the distribution is generalized and bilateral in familial cases. Linear lesions were noted in one father (PMID 37089757).
- **Secondary organ involvement:** none reported.

## 8. Temporal development

- **Onset:** normal at birth, with lesions appearing within a few months (infantile onset) (MedGen/OMIM).
- **Course:** chronic and lifelong, with seasonal fluctuation (better in summer). There is no staging system and no natural-history study.

## 9. Inheritance and population

- **Inheritance:** autosomal dominant (HP:0000006). This rests on the Lambert pedigree analysis by Penrose & Stern 1958 and on the Chinese families (PMIDs 17355236, 20605767, 27212473).
- **Penetrance:** complete in the reported families (L435P segregated fully). **Expressivity:** variable (seasonal; one frameshift family included neonatal erythroderma).
- **Not reported:** anticipation, germline mosaicism, consanguinity, founder effects and carrier frequency.
- **Prevalence:** unknown. Only a handful of families are reported (English Lambert family, 18th–19th century; Chinese families; one South African family, from a University of Cape Town group). Orphanet data could not be retrieved. For context, a French capture–recapture study estimated the prevalence of all inherited ichthyoses at 13.3 per million.
- **Sex ratio:** both sexes affected; no male predominance (Penrose & Stern).

## 10. Diagnostics

- **Clinical:** the diagnosis is suggested by infantile-onset spiny, verrucous hyperkeratosis with sparing of face, palms and soles and no blistering.
- **Biopsy (NCIT:C51692 (Skin Biopsy)):**
  - Light microscopy shows orthokeratotic hyperkeratosis, plus binucleated cells and "shells" in the granular and upper spinous layers. Epidermolysis is absent.
  - Electron microscopy (NCIT:C16854 (Electron Microscopy)) shows perinuclear tonofilament shells (PMID 17355236).
  - Immunohistochemistry may show altered K1/K10 distribution (PMID 20605767).
- **Genetic testing (NCIT:C15709 (Genetic Testing)):**
  - Recommended route: *KRT10* sequencing or ichthyosis/keratinopathy gene panels (*KRT1*, *KRT10*, *KRT2* and others). GTR lists sequencing, deletion/duplication and targeted-variant tests for this condition (MedGen).
  - Exome or genome sequencing is useful if panel testing is negative, given the unexplained Wang 2010 family. Targeted NGS resolves about 80–90% of ichthyoses overall (Fischer & Bourrat 2020, PMID 32147747): *"To date, mutations in more than 50 genes are known to result in various types of ichthyoses."*
  - Chromosomal microarray, karyotype, FISH, mitochondrial and repeat-expansion testing are not relevant.
- **Differential diagnosis:**

| Condition | Gene | Distinguishing features |
|---|---|---|
| Ichthyosis hystrix Curth-Macklin | *KRT1* (MONDO:0007808) | Severe palmoplantar keratoderma |
| Epidermolytic ichthyosis | *KRT1*/*KRT10* | Neonatal blistering and erythroderma; epidermolytic histology |
| Ichthyosis with confetti | *KRT10*/*KRT1* frameshifts | Erythroderma with confetti-like revertant spots, palmoplantar keratoderma, acral hypertrichosis |
| Epidermolytic epidermal nevus | Somatic *KRT1*/*KRT10* | Blaschko-linear distribution |
| KID syndrome | *GJB2* | Hearing loss, keratitis |
| HID syndrome | — | Hystrix-like ichthyosis with deafness |

- **Screening:** there is no newborn screening. Cascade testing of relatives is possible once the familial variant is known.

## 11. Outcome and prognosis

- No mortality data exist. Life expectancy is presumed normal: the Lambert family members reproduced over 4 generations. This is inferred, not quantified.
- Morbidity is chiefly cosmetic and functional skin burden. Complications such as infection or heat intolerance are not documented in the retrieved sources.
- Partial spontaneous remission occurs seasonally (summer). No prognostic biomarkers exist.

## 12. Treatment

No IHL-specific trials or case series of treatment were retrieved. Management follows general ichthyosis and keratinopathy practice, extrapolated from that literature:

- **Emollients:** NCIT:C176632 (Emollient Excipient), e.g., CHEBI:753513 (petrolatum).
- **Topical keratolytics:** CHEBI:16199 (urea), CHEBI:16914 (salicylic acid), CHEBI:749277 (lactic acid). Use salicylic acid cautiously over large areas.
- **Topical retinoid:** CHEBI:32184 (tazarotene). **Vitamin D analogue:** CHEBI:50749 (calcipotriol). No IHL data exist for either.
- **Systemic retinoid:** acitretin, CHEBI:50172 (acitretin) / NCIT:C985 (Acitretin), class NCIT:C68299 (Retinoid).
  - It is described as the most effective systemic agent for severe ichthyoses. In keratin 1/10 epidermolytic disease it has worked at low doses, e.g., 10–25 mg/day in a *KRT1* mosaic epidermolytic ichthyosis case ([BMJ Case Rep 2020](https://casereports.bmj.com/cgi/doi/10.1136/bcr-2020-240424)).
  - Retinoids down-regulate K1/K10. For that reason, they can worsen fragility in *KRT10* disease, so low doses are advised. Inference.
  - Known class adverse effects include teratogenicity, mucocutaneous dryness, hyperlipidaemia and bone toxicity (not retrieved here).
- **Not available:** pharmacogenomics, gene, cell or RNA therapies, and clinical trials (no NCT records identified).

## 13. Prevention

- **Primary prevention:** not applicable beyond reproductive options.
- **Genetic counselling (NCIT:C15240 (Genetic Counseling)):** each child of an affected parent has a 50% risk. Prenatal or preimplantation testing is feasible once the familial *KRT10* variant is known.
- **Tertiary prevention:** regular emollients and keratolytics; possibly exploit the seasonal benefit with humid environments (inferred).

## 14. Other species and natural disease

- No naturally occurring IHL-equivalent disease was identified; OMIA was not successfully queried.
- *KRT10* orthologues are present in mammals, for example mouse *Krt10* (MGI:96685) in NCBITaxon:10090 (Mus musculus). A comparative-pathology literature for IHL is absent.

## 15. Model organisms

No IHL-specific model exists. The relevant mouse (NCBITaxon:10090) *Krt10* models are:

| Model | Construct | Phenotype |
|---|---|---|
| *Krt10^tm1Tmm^* (Porter et al. 1996) | Exons 3–7 replaced | Homozygotes: extensive skin loss. Heterozygotes: hyperkeratotic scaling, which partially mimics hyperkeratotic K10 disease ([MGI:2180882](https://www.informatics.jax.org/allele/MGI:2180882); [PMC2120736](https://pmc.ncbi.nlm.nih.gov/articles/PMC2120736)) |
| *Krt10^tm2Tmm^* null (Reichelt et al. 2001) | Promoter and exons 1–2 replaced | Mild epidermal phenotype through keratin redundancy; K5/K14 more stable, K1 reduced ([MGI:3056582](https://www.informatics.jax.org/allele/MGI:3056582); [PMC37324](https://pmc.ncbi.nlm.nih.gov/articles/PMC37324)) |
| Adult K10⁻/⁻ epidermis | Same null allele | Basal hyperproliferation and larger cells, without cytolysis (PMID 12077355) |
| Cellular / gene-edited keratinocytes | *KRT10* C-terminal frameshifts | Nuclear K10 mislocalization; relevant to ichthyosis with confetti, not IHL (PMID 31638346) |

**Limitations.**
- No model carries L435P or c.1349dupC.
- Mouse epidermis lacks the human patterns of site-specific (palmoplantar) keratin expression.
- No model reproduces the hystrix morphology or the seasonal variation.

---

## Key references
- Penrose LS, Stern C. Reconsideration of the Lambert pedigree (ichthyosis hystrix gravior). *Ann Hum Genet* 1958;22:258–283. doi:10.1111/j.1469-1809.1958.tb01421.x
- Wang WH et al. Ultrastructural features of ichthyosis hystrix strongly resembling Lambert type. *Br J Dermatol* 2007;156:1027–1031. PMID 17355236
- Wang WH et al. Disturbed keratin expression and distinct genotype of ichthyosis hystrix Lambert type. *Eur J Dermatol* 2010;20:567–572. PMID 20605767
- Wang WH, Zhang L, Li LF, Sun TT. *Eur J Dermatol* 2016;26:493–495. PMID 27212473
- Knight LK et al. *JAAD Case Rep* 2023;35:22–24. PMID 37089757
- Choate KA et al. *Science* 2010;330:94–97. PMID 20798280
- Terrinoni A et al. *PLoS One* 2018;13:e0195792. PMID 29689068
- Renz P et al. *J Cell Mol Med* 2019;23:8442–8452. PMID 31638346
- Fischer J, Bourrat E. *Acta Derm Venereol* 2020;100:adv00096. PMID 32147747
- Databases: [OMIM 146600](https://omim.org/entry/146600) (via snippets), [MedGen 98487](https://www.ncbi.nlm.nih.gov/medgen/98487), [KEGG H00707](https://www.kegg.jp/entry/H00707), [Orphanet 79504](https://www.orpha.net/en/disease/detail/79504) (not readable)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 17 |
| On topic | 9 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMC:PMC2120736` (3 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:20798280`: "redirect keratin 10 from the cytokeratin filament network to the nucleolus"
  - closest text in source: "This allowed us to map and identify disease-causing mutations in the gene encoding keratin 10 (KRT10); all result in frameshifts into the same alternative reading frame, producing an arginine-rich C-terminal peptide that redirects keratin 10 from the cytokeratin filament network to the nucleolus"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 74 |
| Resolved | 68 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 63 |
| Terms named correctly | 54 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0000989` (2 mentions) - the report calls it "Pruritus", "Not documented for IHL in retrieved sources:** pruritus"; HP calls it **Pruritus**
- `GO:0005730` (2 mentions) - the report calls it "nucleolus", "nucleolus; relevant to the ichthyosis with confetti comparison"; GO calls it **nucleolus**
- `MONDO:0007808` (2 mentions) - the report calls it "ichthyosis hystrix of Curth-Macklin", "KRT1"; MONDO calls it **ichthyosis hystrix of Curth-Macklin**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0031057` (2 mentions) - the report calls it "Fissured skin", "Skin fissure"; HP calls it **Skin fissure**, and lists "Cracked skin" among its other names
- `UBERON:0001003` (3 mentions) - the report calls it "epidermis", "skin epidermis"; UBERON calls it **skin epidermis**, and lists "epidermis" among its other names
- `UBERON:0013777` (2 mentions) - the report calls it "skin of palm", "skin of palm of manus"; UBERON calls it **skin of palm of manus**
- `UBERON:0013778` (2 mentions) - the report calls it "skin of sole", "skin of sole of pes"; UBERON calls it **skin of sole of pes**
- `UBERON:0001419` (2 mentions) - the report calls it "limb skin", "skin of limb"; UBERON calls it **skin of limb**, and lists "limb skin" among its other names
- `MONDO:0007809` (6 mentions) - the report calls it "Mondo label "ichthyosis histrix, Lambert type", "ichthyosis histrix, Lambert type"; MONDO calls it **ichthyosis histrix, Lambert type**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000006` - called "Autosomal dominant inheritance", "Inheritance:** autosomal dominant"
- `HP:0000989` - called "Pruritus", "Not documented for IHL in retrieved sources:** pruritus"
- `HP:0031057` - called "Fissured skin", "Skin fissure"
- `GO:0005730` - called "nucleolus", "nucleolus; relevant to the ichthyosis with confetti comparison"
- `UBERON:0001003` - called "epidermis", "skin epidermis"
- `UBERON:0013777` - called "skin of palm", "skin of palm of manus"
- `UBERON:0013778` - called "skin of sole", "skin of sole of pes"
- `UBERON:0001419` - called "limb skin", "skin of limb"
- `NCIT:C176632` - called "Emollient", "Emollient Excipient"
- `HGNC:6413` - called "KRT10", "keratin 10"
- `MONDO:0007809` - called "Mondo label "ichthyosis histrix, Lambert type", "ichthyosis histrix, Lambert type"
- `MONDO:0007808` - called "ichthyosis hystrix of Curth-Macklin", "KRT1"
- `MONDO:0007239` - called "epidermolytic ichthyosis", "Epidermolytic ichthyosis"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:79504` (1 mention), reported as "Ichthyosis hystrix gravior"
- `MGI:96685` (1 mention), reported as "Krt10"
- `MGI:2180882` (3 mentions)
- `MGI:3056582` (3 mentions)