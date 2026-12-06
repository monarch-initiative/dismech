---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5
cached: false
start_time: '2026-12-05T09:22:30.066127'
end_time: '2026-12-05T09:29:37.445259'
duration_seconds: 427.38
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Intellectual Developmental Disorder With or Without Peripheral Neuropathy
  mondo_id: MONDO:0859240
  category: Mendelian
  causal_genes: NUDT2
  omim_id: OMIM:619844
  synonyms: IDDPN; Intellectual disability-peripheral neuropathy-corpus callosum abnormalities
    syndrome due to nudix hydrolase 2 deficiency; NUDT2-related intellectual disability;
    NUDT2-related disorder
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
  - claude-fable-5-2
  - claude-haiku-5-5
  web_search_requests: 2
  num_turns: 13
  total_cost_usd: 2.2612910299999998
  session_id: 0c76c2e9-817c-4dab-aeec-5e1120dd0f87
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 92
  retrieval_calls: 90
  assistant_text_blocks: 2
citation_count: 16
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 13
  quotes_valid: 11
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:38243213
  - PMID:32494729
  relevance_assessed: 18
  on_topic: 7
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 31
  verified: 25
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 9
  labels_matching: 1
  labels_mismatched: 5
  mislabelled_terms:
  - term_id: MONDO:0859240
    reported_labels:
    - MONDO
    ontology_label: intellectual developmental disorder with or without peripheral
      neuropathy
  - term_id: HP:0001263
    reported_labels:
    - Sign
    ontology_label: Global developmental delay
  - term_id: HP:0001252
    reported_labels:
    - Sign
    ontology_label: Hypotonia
  - term_id: HP:0002033
    reported_labels:
    - Sign
    ontology_label: Poor suck
  - term_id: HP:0001518
    reported_labels:
    - Sign
    ontology_label: Small for gestational age
  labels_variant: 3
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  - RGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Intellectual Developmental Disorder With or Without Peripheral Neuropathy
- **MONDO ID:** MONDO:0859240 (if available)
- **Causal gene(s):** NUDT2
- **OMIM:** OMIM:619844
- **Synonyms:** IDDPN; Intellectual disability-peripheral neuropathy-corpus callosum abnormalities syndrome due to nudix hydrolase 2 deficiency; NUDT2-related intellectual disability; NUDT2-related disorder
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Intellectual Developmental Disorder With or Without Peripheral Neuropathy** covering all of the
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

Core sources are in hand (Husain 2024, database identifiers, mouse data); now retrieving the three earlier case reports and ClinVar variants that were blocked on the first pass.

# Intellectual Developmental Disorder With or Without Peripheral Neuropathy (IDDPN; NUDT2-related disorder): Disease Characteristics Report

**Scope and caveats.** This report covers MONDO:0859240 / OMIM:619844, the autosomal recessive disorder caused by biallelic variants in **NUDT2**.

- **Sources read.** Full texts: Diaz 2020, Bi 2024, and most of Husain 2024. Abstract only: Yavuz 2018 and Anazi 2017. Databases: MedGen, Monarch, HGNC, UniProt, ClinVar, PanelApp, ClinGen, MGI, IMPC, Alliance, ClinicalTrials.gov.
- **Sources that could not be read.** OMIM, the Orphanet disease page, the HPO site, gnomAD and OMIA were blocked or failed. Husain 2024's Supplementary Table 2 (per-patient data) was not fetched.
- **Reliability of Husain 2024 figures.** Its variant table, the percentage frequencies and the functional results came from a machine-extracted summary of the latter part of the article. They are marked "(extracted, not verbatim)" and should be checked against the paper before curation.
- **Ontology IDs.** HPO and GO IDs are given only where retrieved from Monarch or UniProt. Other suggested terms (CL, UBERON, NCIT, CHEBI, extra HPO/GO) are given by label only, and their IDs need lookup.

---

## 1. Disease Information

**Overview.** IDDPN is an ultra-rare autosomal recessive neurodevelopmental disorder caused by biallelic loss-of-function variants in **NUDT2** (nudix hydrolase 2; HGNC:8049; 9p13.3). NUDT2 encodes an Ap4A hydrolase that also has mRNA-decapping activity.

MedGen (OMIM-sourced) defines it as an "autosomal recessive neurologic disorder characterized by global developmental delay with mildly impaired intellectual development apparent from infancy or early childhood." It adds hypotonia, delayed walking with unsteady gait and frequent falls, a progressive length-dependent sensorimotor peripheral neuropathy in some patients, and possible dysarthria and subtle dysmorphism ([MedGen C5676969](https://www.ncbi.nlm.nih.gov/medgen/C5676969)).

The largest cohort describes "a recessive neurological disorder in 18 children and young adults from 10 independent families" that is "typified by intellectual disability, motor developmental delay and gait disturbance." It adds: "In some patients peripheral neuropathy, corpus callosum abnormalities and progressive basal ganglia deposits were present." (Husain et al., Brain 2024;147(4):1197-1205, PMID 38141063, [PMC10994549](https://pmc.ncbi.nlm.nih.gov/articles/PMC10994549/)).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0859240 | [Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0859240) |
| OMIM (phenotype) | 619844 | MedGen, UniProt |
| OMIM (gene) | 602852 | [HGNC](https://rest.genenames.org/fetch/symbol/NUDT2) |
| Orphanet | ORPHA:694937 | [OLS4/ORDO](https://www.ebi.ac.uk/ols4/api/search?q=nudix%20hydrolase%202%20deficiency&ontology=ordo,mondo), MedGen |
| UMLS / MedGen | C5676969 / UID 1807523 | MedGen |
| UniProt disease | DI-06400 | [UniProt P50583](https://rest.uniprot.org/uniprotkb/P50583.json) |
| ICD-10 / ICD-11 / MeSH | Not retrieved | Orphanet page blocked; no specific code found |

**Synonyms**
- IDDPN (MedGen, UniProt).
- "Intellectual disability-peripheral neuropathy-corpus callosum abnormalities syndrome due to nudix hydrolase 2 deficiency" (Orphanet label).
- "NUDT2-related Developmental Disorder" (DDG2P, via PanelApp).
- "NUDT2-related condition" / "NUDT2-associated condition" (ClinVar trait names).

**Data provenance.** All knowledge comes from aggregated case reports and small series (individual-patient clinical and exome/genome data), then curated into OMIM, Orphanet and HPO. No registry, EHR-cohort or natural-history data exist.

**Published patients**

| Report | Patients / families | Genotype | PMID |
|---|---|---|---|
| Anazi et al., Mol Psychiatry 2017 | 2 siblings (per Diaz Table 1); NUDT2 listed among 32 "potential candidates" | hom. p.Arg12* | 27431290 |
| Yavuz et al., Clin Genet 2018 | 5 patients, 3 unrelated Saudi families (family count per Diaz Table 1) | hom. p.Arg12* | 30059600 |
| Diaz et al., Ann Clin Transl Neurol 2020 | 3 patients, 2 families (Mexican descent; Cajun descent) | hom. c.186del p.Ala63Glnfs*3 | 33058507 |
| Maddirevula et al. (cited in Bi's table) | 1 patient | hom. p.Ala63Glnfs*3 | Not retrieved |
| Bi et al., BMC Pediatr 2024 | 1 Chinese girl | compound het. p.Arg12* / p.Ile65Arg | 38243213 |
| Husain et al., Brain 2024 | 18 patients, 10 families (13 patients from 9 new families) | hom. p.Arg12*, p.Glu58Asp, p.Ala63Glnfs*3, p.Glu137del | 38141063 |

Counts overlap: Husain's families F1 and F2 "were previously reported". Roughly 25 to 30 individuals are published in total.

---

## 2. Etiology

**Causal factor.** The cause is purely genetic: biallelic germline NUDT2 variants. Husain et al. state: "We show that these NUDT2 variants lead to a marked loss of enzymatic activity" (PMID 38141063).

**Genetic risk factors**
- Homozygosity or compound heterozygosity for NUDT2 loss-of-function alleles.
- Parental consanguinity, for the Saudi founder allele p.Arg12*. Bi et al. note "Most cases were in consanguine families of Saudi Arabian origin (7 cases, 64%)" (PMID 38243213).
- Heterozygous carriers (parents) are asymptomatic (Diaz 2020; Bi 2024).
- No susceptibility loci or GWAS associations are relevant.

**Environmental risk factors.** None are known.

**Protective factors.** No genetic or environmental protective factors are known.

**Gene-environment interactions.** None are documented. One speculative link exists: NUDT2 degrades viral 5'-triphosphate RNA, and "its ablation in cells increases growth of PPP-RNA viruses, suggesting an involvement in antiviral immunity" (Laudenbach et al., Nat Commun 2021, PMID 34824277; in vitro). No patient data show altered infection susceptibility.

---

## 3. Phenotypes

Quantitative frequencies are limited. Monarch/HPO annotations carry no frequency qualifiers.

**Core neurodevelopmental features (onset in infancy; non-progressive or slowly evolving)**

| Phenotype | Type | HPO term | Frequency and detail | Evidence |
|---|---|---|---|---|
| Global developmental delay | Sign | HP:0001263 | Core feature; onset "within the first 18 months of life" | PMID 38141063; 33058507 |
| Motor delay / delayed walking | Sign | HP:0001270; HP:0031936 | Core; walking at 2 to 3 years (Diaz cases: 3 y, 2.5 y, 2 y; Bi case: 2 y 4 mo) | PMID 33058507; 38243213 |
| Hypotonia | Sign | HP:0001252 | Common; neonatal or infantile | PMID 38141063 |
| Intellectual disability, mild to borderline | Sign | HP:0006889 (borderline); suggest "Intellectual disability, mild" | Core; FSIQ 60 (Diaz case 1); FSIQ 71, VIQ 84, PIQ 63 (Bi) | PMID 33058507; 38243213 |
| Speech delay / dysarthria | Sign | HP:0000750; suggest "Dysarthria" | Frequent; intelligible speech only by age 6 in Diaz case 1 | PMID 33058507 |
| Unsteady gait / frequent falls | Symptom/sign | HP:0002317; HP:0002359 | Core ("gait disturbance") | PMID 38141063 |
| Poor suck | Sign | HP:0002033 | Reported in the Saudi p.Arg12* patients (secondhand via Diaz Table 1) | PMID 30059600 |
| Small for gestational age / low birth weight | Sign | HP:0001518 | Reported in p.Arg12* patients (secondhand) | PMID 30059600 |
| Microcephaly | Sign | Suggest "Microcephaly" | Reported in Yavuz patients (secondhand); frequency unknown | PMID 30059600 |
| ADHD / behavioural issues | Behavioural | Suggest "Attention deficit hyperactivity disorder" | 1 case (Bi); "behavioral issues" in Diaz case 1 | PMID 38243213; 33058507 |

**Peripheral nerve features (later onset; progressive)**

| Phenotype | HPO (label) | Frequency and detail | Evidence |
|---|---|---|---|
| Sensorimotor polyneuropathy, length-dependent, axonal with or without demyelinating features | Suggest "Sensorimotor neuropathy", "Axonal degeneration/regeneration", "Decreased motor nerve conduction velocity" | 3/3 in Diaz; about 71% in Husain (extracted, not verbatim) | PMID 33058507; 38141063 |
| Distal muscle weakness and atrophy | Suggest "Distal muscle weakness", "Distal amyotrophy" | Muscle weakness about 78% in Husain (extracted, not verbatim) | PMID 38141063 |
| Areflexia / hyporeflexia | Suggest "Areflexia" | 3/3 in Diaz | PMID 33058507 |
| Distal sensory loss (pinprick, vibration, proprioception) | Suggest "Distal sensory impairment" | Diaz cases 1 and 2 | PMID 33058507 |
| Steppage gait; intention tremor | Suggest "Steppage gait", "Intention tremor" | Diaz cases 1 to 3 | PMID 33058507 |

Diaz case 1 had "severe length-dependent sensorimotor polyneuropathy with both demyelinating and axonal features" with upper-limb velocities of 28 to 34 m/s. Cases 2 and 3 had axonal patterns (41 to 44 m/s and 40s to 50s m/s). Sural nerve biopsy showed "large and small myelinated fiber loss consistent with a chronic neuropathy", and muscle biopsy showed mild denervation atrophy.

**Neuroimaging features**

| Phenotype | HPO | Frequency | Evidence |
|---|---|---|---|
| Thin / hypoplastic corpus callosum or partial agenesis | HP:0033725 | 9 of 13 imaged (69%) in Husain; also the Bi case and 1 Yavuz patient | PMID 38141063; 38243213 |
| Delayed myelination | Suggest "Delayed CNS myelination" | 2/13 | PMID 38141063 |
| Progressive bilateral globus pallidus susceptibility signal (iron or other paramagnetic deposition) | HP:0002454 (Eye of the tiger anomaly of globus pallidus) | 4 siblings from 2 families; absent on early scans, worse in older siblings; iron and copper studies normal | PMID 38141063 |
| Occipital midline malformation with dysgyria | — | 1/13 | PMID 38141063 |

Brain MRI can be normal (Diaz cases 1 and 3).

**Dysmorphic features (subtle, no recognisable gestalt)**
- Present in 13 of 18 in Husain.
- HPO-annotated: wide nasal bridge (HP:0000431), synophrys (HP:0000664), retrognathia (HP:0000278), low anterior hairline (HP:0000294).
- Diaz also reports bitemporal narrowing, midface hypoplasia, bilateral ptosis, high-arched palate, exotropia and upslanting palpebral fissures.

**Laboratory abnormalities.** There are no routine laboratory abnormalities. Elevated intracellular Ap4A was shown in patient fibroblasts in a research setting only (Husain; extracted, not verbatim).

**Quality-of-life impact.** No formal QoL studies exist. Reported functional impact:
- Need for assistance with daily activities in a 23-year-old (Diaz case 1).
- Worsening gait and falls in adolescence.
- Learning support needs from mild intellectual disability.
- Reduced speech intelligibility.

---

## 4. Genetic / Molecular Information

**Gene.** NUDT2 (HGNC:8049; NCBI Gene 318; Ensembl ENSG00000164978; UniProt P50583; 147 aa; EC 3.6.1.17). MANE Select transcript is NM_001161.5. Previous symbol APAH1 (HGNC). Constraint metrics shown on the ClinGen gene page: pLI 0, LOEUF 1.28. This is consistent with tolerated heterozygous loss of function and a recessive mechanism.

**Reported disease variants (all germline)**

| Variant (NM_001161.5) | Type | ClinVar | Population frequency (as reported) | Notes |
|---|---|---|---|---|
| c.34C>T p.Arg12* (rs148119952) | Nonsense | VCV001686822, Likely pathogenic | gnomAD v3.1.2 about 6.6e-6 (Husain; extracted, not verbatim) | Saudi Arab founder variant; UniProt VAR_087119 |
| c.186del p.Ala63Glnfs*3 | Frameshift, last exon | VCV000689658, Pathogenic/Likely pathogenic, multiple submitters (11 submissions) | gnomAD v2.1.1 about 1.15e-4 (Husain; extracted, not verbatim); 0.02% non-Finnish European and 0.0086% Latino (Diaz) | Most common allele; European, North African, Mexican, Cajun families |
| c.174G>T p.Glu58Asp | Missense | VCV002446368, Likely pathogenic | about 2.0e-5 (extracted, not verbatim) | Stable protein, catalytically impaired |
| c.410_412del p.Glu137del | In-frame deletion | VCV002506450 (as c.407AAG[1]), Uncertain significance | about 8.1e-6 (extracted, not verbatim) | Low expression; lost activity in Husain |
| c.194T>G p.Ile65Arg (rs765777597) | Missense | Not in ClinVar | Absent from gnomAD (Bi) | VUS by authors (PM2, PP3); in trans with p.Arg12*; computational evidence only |

**Points of disagreement and nuance**
- **p.Arg12* frequency.** Bi et al. report it as absent from gnomAD with a 1000 Genomes frequency of 0.0024. This conflicts with the gnomAD figure in Husain.
- **p.Arg12* and exon 1.** Yavuz et al. noted that "variation databases list many truncating heterozygous variants for this small 2-exon gene" and proposed that "loss-of-function mediated pathogenicity may be confined to bi-allelic truncating variants in exon 1" (PMID 30059600). Later reports of the last-exon frameshift and of missense/in-frame variants overturned this.
- **p.Ala63Glnfs*3 mechanism.** Diaz et al. hypothesised a toxic effect: "We hypothesize that the truncated protein produced has a toxic cellular effect in peripheral nerves." Husain et al. instead found no NUDT2 protein in fibroblasts carrying this variant (extracted, not verbatim), which supports loss of function.

**ClinVar landscape** ([query](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=NUDT2%5Bgene%5D+AND+single_gene%5Bprop%5D&retmax=200&retmode=json)). There are 31 single-gene NUDT2 records: 3 P/LP, 18 VUS, 7 benign/likely benign and 3 unclassified. Two further nonsense variants (p.Trp94*, p.Gln140*) are currently VUS.

**Gene-disease validity**
- ClinGen: no published curation.
- GenCC (as summarised on the ClinGen page): Definitive 1, Strong 2, Limited 1, Supportive 1.
- PanelApp: rated green on the Intellectual disability, DDG2P, Fetal anomalies and Hereditary neuropathy or pain disorder panels. Mode is biallelic, and the neuropathy panel carries a founder-effect tag ([PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/NUDT2/?format=json)).

**Functional consequence.** Loss of function. No dominant-negative or gain-of-function evidence exists.

**Somatic variants, modifier genes, epigenetics, chromosomal abnormalities.** No data and not applicable. Large 9p copy-number variants in ClinVar encompass NUDT2 but are not this disorder.

---

## 5. Environmental Information

No environmental, lifestyle or infectious factors are implicated. The disorder is monogenic.

---

## 6. Mechanism / Pathophysiology

**Causal chain**

1. **Biallelic NUDT2 variants** (nonsense, frameshift, missense, in-frame deletion) lead to absent protein (p.Arg12*, p.Ala63Glnfs*3) or catalytically defective or poorly expressed protein (p.Glu58Asp, p.Glu137del). *Demonstrated in patient fibroblasts and with recombinant protein; details extracted, not verbatim* (PMID 38141063).
2. **Loss of NUDT2 enzymatic activity** results in two biochemical defects:
   - **2a. Loss of Ap4A hydrolysis**, which leads to intracellular Ap4A accumulation. *Demonstrated:* NUDT2 knockout in KBM-7 cells caused "a 175-fold increase in intracellular Ap4A" (Marriott et al., PLoS One 2016, PMID 27144453). Elevated Ap4A was also seen in patient p.Glu58Asp fibroblasts (extracted, not verbatim).
   - **2b. Loss of mRNA decapping**, which leads to failure to remove 5' caps from a subset of transcripts. *Demonstrated in vitro:* mouse Nudix proteins including Nudt2 "have varying degrees of decapping activity in vitro on both monomethylated and unmethylated capped RNAs" (Song et al., RNA 2013, PMID 23353937), and "both mammalian Nudt2 and Nudt16 hydrolyze FAD-capped RNAs in vitro" (Sharma et al., NAR 2020, PMID 32432673).
3. **Defective decapping leads to increased stability of target mRNAs and an altered transcriptome**, including up-regulation of host-response and interferon-responsive genes. *Demonstrated in patient fibroblasts.* About 602 transcripts were up-regulated, and validated transcripts had longer half-lives (extracted, not verbatim).
4. **Branch attribution.** Adding back an Ap4A hydrolase that lacks decapping activity (Arabidopsis AtN26) lowered Ap4A. Per the abstract, these experiments implicated loss of decapping (branch 2b), not Ap4A accumulation (2a), as the disease-relevant defect. *Demonstrated in patient cells.*
5. **Transcriptome dysregulation in neurons and glia** is presumed to lead to impaired brain development (corpus callosum hypoplasia, delayed myelination) and impaired maintenance of long peripheral axons and their myelin. *Inferred; there is no neuronal, iPSC or animal evidence.* The authors propose "a common mechanism leading to damage of both the central and peripheral nervous systems" (extracted, not verbatim).
6. **Clinical outcome.**
   - CNS branch: early hypotonia, global developmental delay and mild intellectual disability (static).
   - PNS branch: length-dependent axonal with or without demyelinating sensorimotor neuropathy with distal weakness and gait decline (progressive).
   - Basal ganglia branch: age-dependent globus pallidus paramagnetic deposition (progressive; mechanism unknown).

**Additional mechanistic context (not shown in patients)**
- **Innate immunity.** "RNA:DNA hybrids stimulate LysRS-dependent production of diadenosine tetraphosphate (Ap<sub>4</sub>A)", which attenuates STING signalling (Guerra et al., Sci Adv 2020, PMID 32494729).
- **Viral RNA processing.** NUDT2 "trims viral PPP-RNA into monophosphorylated (P)-RNA" (PMID 34824277).
- **Ap4A signalling.** Ap4A hydrolase "is responsible for Ap(4)A degradation following the immunological activation of mast cells" (Carmi-Levy et al., MCB 2008, PMID 18644867).
- These offer plausible routes to the interferon signature. Whether inflammation contributes to tissue damage is unproven.

**Molecular profiling.** The only disease-specific omics dataset is fibroblast RNA-seq with mRNA half-life assays (Husain). The KBM-7 knockout transcriptome showed down-regulated immune-response genes (PMID 27144453); it comes from a leukaemia cell line and runs in the opposite direction to the patient fibroblast signature. No proteomic, metabolomic, lipidomic, single-cell, spatial or CRISPR-screen data exist for the disease.

**Suggested ontology terms**
- **GO (from UniProt P50583):** GO:0004081 bis(5'-nucleosyl)-tetraphosphatase (asymmetrical) activity; GO:0006139 nucleobase-containing compound metabolic process; GO:0034599 cellular response to oxidative stress; GO:0006915 apoptotic process.
- **GO (labels only, IDs to verify):** mRNA decapping / "deadenylation-independent decapping of nuclear-transcribed mRNA"; "mRNA catabolic process"; "RNA decapping"; "type I interferon-mediated signaling pathway"; "P-body" (cellular component).
- **CL (labels only):** neuron; peripheral (sensory and motor) neuron; Schwann cell; oligodendrocyte; fibroblast (experimental system).
- **CHEBI (label only):** P1,P4-bis(5'-adenosyl) tetraphosphate (Ap4A).

---

## 7. Anatomical Structures Affected

**Organ level**
- Primary: the central nervous system (cerebrum, corpus callosum, globus pallidus, white matter) and the peripheral nervous system (long sensory and motor nerves).
- Secondary: skeletal muscle (denervation atrophy, distal lower limbs) and craniofacial structures (minor dysmorphism).
- Growth: low birth weight and microcephaly in some.
- No consistent cardiac, renal, hepatic or immune involvement is reported.

**Tissue and cell level.** The likely affected cells are neurons, myelinating glia, and peripheral axons and their Schwann cells. This is inferred from the phenotype and the sural biopsy (myelinated fibre loss); no cell-type-specific data exist.

**Subcellular level.** Husain localised NUDT2 to P-body-like cytoplasmic foci, with aberrant structures for p.Glu137del (extracted, not verbatim). UniProt's only cellular-component annotation is GO:0005759 mitochondrial matrix (TAS, Reactome).

**Localisation.** Involvement is bilateral and symmetric: length-dependent distal limbs (legs more than arms) and bilateral globus pallidus.

**UBERON suggestions (labels only):** corpus callosum; globus pallidus; sural nerve; peripheral nerve; skeletal muscle of hindlimb.

---

## 8. Temporal Development

- **Onset.** Infantile, with an insidious course. Husain reports "symptom onset within the first 18 months of life". Some features are congenital or neonatal (hypotonia, poor suck, small for gestational age).
- **Neurodevelopmental course.** Delayed milestones with eventual acquisition of walking and speech. Cognitive impairment appears static and mild.
- **Neuropathy.** It emerges in later childhood or adolescence and is progressive. Diaz case 1 had worsening gait and falls in adolescence, and Diaz Table 1 marks all three cases as progressive. Age-dependent penetrance of the neuropathy is likely, since younger patients may not yet manifest it.
- **Basal ganglia deposits.** These appear after early childhood and increase with age (Husain).
- **Duration.** Chronic and lifelong, with no remissions.
- **Critical periods.** None are defined. Early childhood is the practical window for developmental therapy. Nerve conduction surveillance from school age is reasonable; this is an inference, not a guideline.

---

## 9. Inheritance and Population

- **Inheritance.** Autosomal recessive (HP:0000007; Monarch, OMIM via MedGen).
- **Penetrance.** PanelApp lists penetrance as "Complete" for the neurodevelopmental phenotype. The neuropathy is variable and age-dependent ("with or without").
- **Expressivity.** Variable, including within the same genotype. Neuropathy, corpus callosum anomalies and basal ganglia deposits each occur in subsets.
- **Prevalence and incidence.** Unknown. Fewer than about 30 published individuals implies well under 1 per 1,000,000. Orphanet's figure was not retrievable.
- **Founder and recurrent alleles.**
  - p.Arg12* is a Saudi Arab founder variant (Yavuz title: "A founder nonsense variant in NUDT2 causes a recessive neurodevelopmental disorder in Saudi Arab children").
  - p.Ala63Glnfs*3 is seen in European, North African, Mexican-descent and Cajun families. Diaz: "The variant presented here does not appear to be a founder mutation." Husain describes it as likely recurrent, with no shared haplotype (extracted, not verbatim).
- **Consanguinity.** Frequent in the Saudi families and in a subset of Husain families. The exact count is uncertain in my extraction.
- **Carrier frequency.** Not formally estimated. The p.Ala63Glnfs*3 allele frequency of about 0.02% in non-Finnish Europeans (Diaz) implies roughly 1 in 2,500 carriers for that allele; this is my calculation.
- **Anticipation and germline mosaicism.** Not applicable and not reported.
- **Sex ratio.** Both sexes are affected. Among 11 earlier patients tabulated by Bi: 6 female, 4 male, 1 not stated.
- **Age distribution.** Patients were aged 3 to 21 years at last assessment (Husain) and up to 23 years (Diaz).
- **Geography.** Saudi Arabia, Europe, North Africa, USA (Mexican and Cajun descent), China.

---

## 10. Diagnostics

**Genetic testing (the diagnostic standard)**
- Exome or genome sequencing has made every reported diagnosis.
- The Diaz patients had negative chromosomal microarray, Fragile X testing, PMP22 dosage/Cx32 testing and an 83-gene hereditary neuropathy panel before exome/genome sequencing found the cause.
- NUDT2 is now on PanelApp intellectual disability, DDG2P, fetal anomalies and hereditary neuropathy panels, so panels containing NUDT2 or virtual-panel exome/genome analysis are appropriate.
- Single-gene or targeted testing suits cascade testing and founder populations.
- CMA, karyotype and FISH do not detect the reported sequence variants; mitochondrial DNA and repeat-expansion testing have no role.
- Interpretation pitfall: p.Glu137del and p.Ile65Arg remain VUS in ClinVar or by authors, and heterozygous truncating variants are common in population databases.

**Electrophysiology.** Nerve conduction studies and EMG show a length-dependent sensorimotor polyneuropathy that is axonal or mixed axonal and demyelinating. Findings include absent sural responses and reduced lower-limb motor amplitudes. EEG was normal where done (Diaz case 1; Bi).

**Imaging.** Brain MRI may be normal or show thin/hypoplastic corpus callosum, delayed myelination and, in older patients, globus pallidus susceptibility signal on SWI. Spine MRI was normal (Diaz).

**Biopsy.** Not required. Sural nerve showed chronic loss of large and small myelinated fibres, and muscle showed mild denervation atrophy (Diaz case 1).

**Laboratory and biomarkers.** There is no clinical biomarker. Iron and copper studies were normal despite pallidal deposits. Research assays include fibroblast Ap4A level, NUDT2 immunoblot and an RNA-seq interferon signature (Husain).

**Clinical criteria.** There are no formal criteria. Diagnosis rests on a compatible phenotype plus biallelic pathogenic NUDT2 variants.

**Differential diagnosis** (my synthesis from the phenotype, apart from the Diaz workup items):
- Other syndromic intellectual disability with neuropathy, hereditary motor-sensory neuropathies (CMT), and leukodystrophies with neuropathy. Krabbe disease, metachromatic leukodystrophy and X-ALD were excluded in Diaz case 1; Friedreich ataxia was excluded in case 3.
- NBIA disorders, when pallidal iron signal is present.
- Other mRNA-decapping disorders such as DCPS-related disease.

**Screening.** No newborn screening exists. Carrier and cascade testing of relatives is appropriate once familial variants are known.

---

## 11. Outcome / Prognosis

- **Survival.** No disease-related deaths were identified in the material read. Patients are reported alive into the third decade (oldest 23 years). Life expectancy is unknown.
- **Morbidity.**
  - Mild intellectual disability or borderline intelligence.
  - Dysarthria.
  - Progressive distal weakness with gait impairment and falls.
  - Partial dependence in daily activities in the oldest described patient (Diaz case 1).
- **Complications.** Falls, and possible foot deformity and mobility loss from neuropathy. The clinical significance of pallidal deposits (for example, a later movement disorder) is unknown.
- **Recovery potential.** Developmental milestones are attained late. The neuropathy does not remit.
- **Prognostic factors.** No genotype-phenotype correlation is established. Neuropathy occurs with truncating and other genotypes and appears age-related. Bi et al. speculate that p.Ile65Arg may sit toward "milder phenotypes".
- **Prognostic biomarkers and QoL instruments.** No data.

---

## 12. Treatment

No disease-modifying therapy exists, and ClinicalTrials.gov returns zero studies for NUDT2 ([query](https://clinicaltrials.gov/api/v2/studies?query.term=NUDT2)). The published reports contain no treatment data beyond one rehabilitation admission (Bi 2024). The recommendations below are generic standard-of-care inferences, not evidence from IDDPN studies.

| Modality | Content | Suggested NCIT label (IDs to verify) |
|---|---|---|
| Rehabilitation | Physiotherapy, occupational therapy, speech and language therapy | Physical Therapy; Occupational Therapy; Speech Therapy |
| Educational and behavioural | Special education support; standard ADHD management where present | Special Education; Behavioral Intervention |
| Neuropathy care | Ankle-foot orthoses, fall prevention, podiatry; orthopaedic surgery for foot deformity if needed | Orthotic Device; Supportive Care |
| Surveillance | Periodic neurological examination and nerve conduction studies; MRI with SWI if new movement signs | Nerve Conduction Study; Magnetic Resonance Imaging |
| Genetic counselling | For family | Genetic Counseling |

- **Gene, RNA and cell therapy; targeted therapy; immunotherapy.** None are in development.
- **Pharmacogenomics.** No data.
- **Avoiding neurotoxic drugs.** This is a general precaution in hereditary neuropathy with no IDDPN-specific evidence.
- **Experimental rationale (speculative).** Guerra et al. proposed "LysRS and Ap<sub>4</sub>A as pharmacological targets to control STING signaling" (PMID 32494729). However, Husain's add-back data point to decapping, not Ap4A, as the relevant defect, so Ap4A-lowering strategies lack support.

---

## 13. Prevention

- **Primary prevention.** Genetic counselling for a 25% recurrence risk; carrier testing of relatives; prenatal diagnosis or preimplantation genetic testing. IDDPN appears on the UK HFEA list of PGT-M conditions ([HFEA](https://www.hfea.gov.uk/pgt-m-conditions/intellectual-developmental-disorder-with-or-without-peripheral-neuropathy-iddpn); search result only, page not opened). Premarital or expanded carrier screening is relevant where the Saudi founder allele circulates.
- **Secondary prevention.** Early exome/genome sequencing in infants with hypotonia and developmental delay; early developmental intervention; neuropathy surveillance.
- **Tertiary prevention.** Orthotics, physiotherapy and fall prevention.
- **Immunisation, behavioural, public-health and prophylactic measures.** Not applicable.

---

## 14. Other Species / Natural Disease

- **Natural disease.** No naturally occurring NUDT2 disease in animals was identified. The OMIA query failed, so this is unconfirmed. A rabbit GWAS reported a teat-number SNP "close to the NUDT2 gene" (PMID 33428230); this is a trait association, not a disease.
- **Zoonosis and transmission.** Not applicable.
- **Conservation.** The Nudix Ap4A hydrolase is conserved from invertebrates to mammals, with no yeast ortholog returned by the Alliance. A plant Nudix hydrolase (Arabidopsis AtN26) was used as an Ap4A-hydrolysing tool in Husain's rescue experiments.

**Orthologs** ([Alliance](https://www.alliancegenome.org/gene/HGNC:8049); NCBI Gene)

| Species | Gene | Identifiers |
|---|---|---|
| *Mus musculus* | Nudt2 | MGI:1913651; NCBI Gene 66401 |
| *Rattus norvegicus* | Nudt2 | RGD:1303023; NCBI Gene 297998 |
| *Danio rerio* | nudt2 | ZFIN:ZDB-GENE-040718-7; NCBI Gene 436595 |
| *Xenopus tropicalis* | nudt2 | XB-GENE-1008721; NCBI Gene 448765 |
| *Drosophila melanogaster* | Datp | FBgn0287788 |
| *Caenorhabditis elegans* | ndx-4 | WBGene00003581 |
| Dog / cattle / pig | NUDT2 | NCBI Gene 474746 / 768044 / 397577 |

NCBI Taxon IDs were not retrieved in this session.

---

## 15. Model Organisms

No published animal model recapitulates IDDPN. Available systems are listed below.

| Model | Type | Findings | Recapitulation and limits | Source |
|---|---|---|---|---|
| Patient-derived fibroblasts (SV40-immortalised) | Human cellular | Absent or defective NUDT2; elevated Ap4A; stabilised transcripts; interferon/host-response signature; rescue experiments | Demonstrates the molecular defect; not a neural cell type | PMID 38141063 |
| NUDT2-knockout KBM-7 cells | Human cell-line knockout | "175-fold increase in intracellular Ap4A"; down-regulated immune-response genes | Leukaemia line; transcriptome direction differs from patient fibroblasts | PMID 27144453 |
| Nudt2 em1(IMPC)Mbp mouse (MGI:8314971; C57BL/6NCrl) | Constitutive knockout | Homozygotes: preweaning lethality with incomplete penetrance (MP:0011110); male infertility (MP:0001925) | No neurological phenotype recorded as significant; lethality and infertility are not human features | [IMPC](https://www.mousephenotype.org/data/genes/MGI:1913651) |
| Nudt2 fl/fl; CD11c-cre mouse | Conditional knockout (dendritic cells) | Ap4A regulates dendritic-cell motility and antigen presentation | Immune-focused; no nervous-system data | Shu et al., iScience 2019, PMID 31254530 |
| Recombinant NUDT2 enzyme assays | In vitro | Ap4A hydrolysis; m7G-, FAD- and dpCoA-cap decapping; PPP-RNA trimming | Biochemical only | PMID 23353937; 32432673; 34824277 |

- **Other resources.** MGI lists 22 Nudt2 alleles (17 gene-trap, 2 targeted, 2 endonuclease-mediated, 1 chemically induced) and 20 strains or lines in IMSR ([MGI:1913651](https://www.informatics.jax.org/marker/MGI:1913651)).
- **Zebrafish and Drosophila.** A PubMed search found no nudt2 disease models.
- **Gaps.** There is no neuron-specific or Schwann-cell-specific knockout, no iPSC-derived neuron or organoid model, and no aged-mouse nerve conduction or brain-iron phenotyping.

---

## Key Evidence Items (exact abstract quotes)

| PMID | Evidence type | Quote |
|---|---|---|
| 38141063 | Human clinical + in vitro | "We characterized a recessive neurological disorder in 18 children and young adults from 10 independent families" |
| 38141063 | Human clinical | "In some patients peripheral neuropathy, corpus callosum abnormalities and progressive basal ganglia deposits were present." |
| 38141063 | In vitro | "We show that these NUDT2 variants lead to a marked loss of enzymatic activity" |
| 33058507 | Human clinical | "A homozygous frameshift variant c.186delA (p.A63Qfs*3) in the NUDT2 gene was identified in cases 1 and 2 from one family" |
| 30059600 | Human clinical | "We identified the homozygous p.Arg12* variant in 5 patients with neurodevelopmental delay" |
| 38243213 | Human clinical | "This is the first patient with ID due to compound heterozygous variants in NUDT2 and p.I65R is a novel missense variant." |
| 27144453 | In vitro (cell knockout) | "causing a 175-fold increase in intracellular Ap4A" |
| 32432673 | In vitro | "both mammalian Nudt2 and Nudt16 hydrolyze FAD-capped RNAs in vitro" |
| 34824277 | In vitro | "Here we show that the Nudix hydrolase 2 (NUDT2) trims viral PPP-RNA into monophosphorylated (P)-RNA" |

## Sources

- Husain RA, Jiao X, et al. Brain 2024;147(4):1197-1205. PMID 38141063. https://pmc.ncbi.nlm.nih.gov/articles/PMC10994549/
- Diaz F, et al. Ann Clin Transl Neurol 2020;7(11):2320-2325. PMID 33058507. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7664258/fullTextXML
- Bi B, et al. BMC Pediatr 2024;24(1):60. PMID 38243213. https://bmcpediatr.biomedcentral.com/articles/10.1186/s12887-024-04542-3
- Yavuz H, et al. Clin Genet 2018;94(3-4):393-395. PMID 30059600. doi:10.1111/cge.13386
- Anazi S, et al. Mol Psychiatry 2017;22(4):615-624. PMID 27431290. doi:10.1038/mp.2016.113
- Marriott AS, et al. PLoS One 2016;11(5):e0154674. PMID 27144453
- Song MG, Bail S, Kiledjian M. RNA 2013;19(3):390-399. PMID 23353937
- Sharma S, et al. Nucleic Acids Res 2020;48(12):6788-6798. PMID 32432673
- Laudenbach BT, et al. Nat Commun 2021;12(1):6918. PMID 34824277
- Guerra J, et al. Sci Adv 2020;6(21):eaax3333. PMID 32494729
- Carmi-Levy I, et al. Mol Cell Biol 2008;28(18):5777-5784. PMID 18644867
- Shu S, et al. iScience 2019;16:524-534. PMID 31254530
- MedGen: https://www.ncbi.nlm.nih.gov/medgen/C5676969
- Monarch: https://api.monarchinitiative.org/v3/api/entity/MONDO:0859240
- HGNC: https://rest.genenames.org/fetch/symbol/NUDT2
- UniProt: https://rest.uniprot.org/uniprotkb/P50583.json
- ClinVar: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=NUDT2%5Bgene%5D+AND+single_gene%5Bprop%5D&retmax=200&retmode=json
- PanelApp: https://panelapp.genomicsengland.co.uk/api/v1/genes/NUDT2/?format=json
- ClinGen: https://search.clinicalgenome.org/kb/genes/HGNC:8049
- MGI: https://www.informatics.jax.org/marker/MGI:1913651
- IMPC: https://www.mousephenotype.org/data/genes/MGI:1913651
- Alliance: https://www.alliancegenome.org/gene/HGNC:8049
- ClinicalTrials.gov: https://clinicaltrials.gov/api/v2/studies?query.term=NUDT2
- HFEA: https://www.hfea.gov.uk/pgt-m-conditions/intellectual-developmental-disorder-with-or-without-peripheral-neuropathy-iddpn

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 13 |
| Quoted claims found in source | 11 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 18 |
| On topic | 7 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:38243213` *(abstract only)*: "Most cases were in consanguine families of Saudi Arabian origin (7 cases, 64%)"
  - Text part not found as substring: 'Most cases were in consanguine families of Saudi Arabian origin (7 cases, 64%)' (note: only abstract available for PMID:38243213, full text may contain this excerpt)
- `PMID:32494729` *(abstract only)*: "LysRS and Ap<sub>4</sub>A as pharmacological targets to control STING signaling"
  - closest text in source: "Thus, altogether, we establish LysRS and Ap4A as pharmacological targets to control STING signaling and treat inflammatory diseases."

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 31 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Terms whose name was checked | 9 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 5 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0859240` (5 mentions) - the report calls it "MONDO"; MONDO calls it **intellectual developmental disorder with or without peripheral neuropathy**
- `HP:0001263` (1 mention) - the report calls it "Sign"; HP calls it **Global developmental delay**
- `HP:0001252` (1 mention) - the report calls it "Sign"; HP calls it **Hypotonia**
- `HP:0002033` (1 mention) - the report calls it "Sign"; HP calls it **Poor suck**
- `HP:0001518` (1 mention) - the report calls it "Sign"; HP calls it **Small for gestational age**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0006889` (1 mention) - the report calls it "borderline"; HP calls it **Borderline intellectual disability**, and lists "Mental retardation, borderline" among its other names
- `HP:0033725` (1 mention) - the report calls it "Thin / hypoplastic corpus callosum or partial agenesis"; HP calls it **Thin corpus callosum**
- `HP:0000431` (1 mention) - the report calls it "HPO-annotated: wide nasal bridge"; HP calls it **Wide nasal bridge**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`, `RGD`.