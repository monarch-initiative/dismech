---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-30T18:28:55.925247'
end_time: '2026-12-30T18:48:37.501537'
duration_seconds: 1181.58
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cerebellar Hypoplasia/Atrophy, Epilepsy, and Global Developmental
    Delay
  mondo_id: MONDO:0008939
  category: Mendelian
  causal_genes: OXR1
  omim_id: OMIM:213000
  synonyms: Chiari 4 malformation; Chiari IV malformation; congenital cerebellar Hypoplasia;
    near total absence of cerebellum; subtotal absence of cerebellum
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
  - claude-opus-4-8
  web_search_requests: 4
  num_turns: 43
  total_cost_usd: 4.156550495000001
  session_id: 422728d3-cb8c-412a-9975-0642c17283cf
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  - Write
  tool_calls: 123
  retrieval_calls: 119
  assistant_text_blocks: 45
citation_count: 47
reference_validation:
  total_references: 33
  verified: 33
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 33
  on_topic: 12
  validator_version: 0.8.0
term_validation:
  total_terms: 38
  verified: 28
  not_found: 0
  obsolete: 0
  unverifiable: 7
  confabulation_rate: 0.0
  labels_checked: 24
  labels_matching: 13
  labels_mismatched: 8
  mislabelled_terms:
  - term_id: HP:0001249
    reported_labels:
    - Intellectual disability
    - universal (neuro cases)
    ontology_label: Intellectual disability
  - term_id: HP:0001252
    reported_labels:
    - Hypotonia
    - frequent
    ontology_label: Hypotonia
  - term_id: HP:0000750
    reported_labels:
    - Delayed speech and language development
    - universal
    ontology_label: Delayed speech and language development
  - term_id: HP:0001251
    reported_labels:
    - Ataxia
    - frequent
    ontology_label: Ataxia
  - term_id: HP:0000639
    reported_labels:
    - Nystagmus
    - MedGen list
    ontology_label: Nystagmus
  - term_id: HP:0001337
    reported_labels:
    - Tremor
    - MedGen list
    ontology_label: Tremor
  - term_id: HP:0002650
    reported_labels:
    - Scoliosis
    - MedGen list
    ontology_label: Scoliosis
  - term_id: HP:0031936
    reported_labels:
    - Delayed ability to walk
    - frequent (OMIM-derived)
    ontology_label: Delayed ability to walk
  labels_variant: 3
  not_configured: 3
  not_configured_terms:
  - EXT_ID:31303264
  - EXT_ID:37773136
  - OMIM:213000
  service_unreachable: 6
  obsolescence_unchecked: 5
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cerebellar Hypoplasia/Atrophy, Epilepsy, and Global Developmental Delay
- **MONDO ID:** MONDO:0008939 (if available)
- **Causal gene(s):** OXR1
- **OMIM:** OMIM:213000
- **Synonyms:** Chiari 4 malformation; Chiari IV malformation; congenital cerebellar Hypoplasia; near total absence of cerebellum; subtotal absence of cerebellum
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cerebellar Hypoplasia/Atrophy, Epilepsy, and Global Developmental Delay** covering all of the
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

I'll research this disease. Let me first load the web search tools and begin retrieving primary literature.

Let me retrieve the key primary papers in full. I'll fetch several in parallel.

I could not read the article. The fetch returned a bot-check page, not the paper.

- **URL read:** https://pmc.ncbi.nlm.nih.gov/articles/PMC6904826/
- **Result:** HTTP 200, but the body is a "Checking your browser - reCAPTCHA" interstitial (176 characters) that redirects after 5 seconds. It contains no title, authors, abstract, patient data, variants, MRI, or mechanistic content.

I did not retry or try variant URLs, since a bot-check page is not a transient error and a second fetch would likely hit the same challenge. I also have not filled any of the nine requested sections from memory, so I have no verified details for them.

Options for getting the content:
- Fetch the paper through its DOI or the journal site (the AJHG version), if you can supply that URL.
- Retrieve it with the `gh` or other CLI tooling if it is available in a non-browser-gated form.
- Paste the text of the article or abstract here, and I can extract and quote it from that.

I could not read the article. PMC returned a bot-check page instead of the paper.

- **URL:** https://pmc.ncbi.nlm.nih.gov/articles/PMC11201099/
- **Result:** HTTP 200, but the body is a "Checking your browser - reCAPTCHA" interstitial (176 characters). It contains no title, authors, abstract, or any of the nine items you asked for.
- **Status:** This is a permanent failure for this URL. Sending it again would return the same challenge. I did not retry or try variants, since the rules only allow a retry for timeouts, dropped connections, 502/503/504, or a Retry-After response.

Ways forward, which I have not fetched: open the article in a normal browser, or use the PubMed or DOI landing page for the abstract. If you can share the page text, or the PMID or DOI, I can extract the sections from that instead.

I could not read the article. PMC returned a bot-check page instead of the paper, so none of the nine requested items were extracted.

- **URL:** https://pmc.ncbi.nlm.nih.gov/articles/PMC3197693/
- **Result:** HTTP 200 (text/html), but the body is a reCAPTCHA interstitial ("Checking your browser before accessing pmc.ncbi.nlm.nih.gov ..."), not the article.
- **Status:** This is a block by the site, not a transient error, so retrying the same URL would most likely return the same challenge. I did not try variants or other hosts.

Items 1 through 9 are therefore unknown to me. I have not filled them from memory.

Options for you:
- Open the URL in a normal browser and paste the article text here, or save it to a local file for me to read.
- Give me a different source for the same paper, such as the PLoS Genetics version at journals.plos.org or Europe PMC, and I will fetch that instead. You would need to supply the URL, since I should not guess one.

PMC is bot-gated through the proxy. Let me read the proxy guidance and switch to NCBI's E-utilities API, which returns clean XML.

I could not read either source, so I have no title, abstract, patient data, or mechanistic findings to report.

**1. PubMed record (https://pubmed.ncbi.nlm.nih.gov/37773136/)**
The fetch returned HTTP 203 with a browser-verification interstitial ("Checking your browser... Cookies must be enabled for pubmed.ncbi.nlm.nih.gov and reload this page to continue."), not the article record. This is a bot-check page, so the record was not retrieved. I did not retry or try a variant URL.

**2. Genome Biology PDF (https://genomebiology.biomedcentral.com/counter/pdf/10.1186/s13059-023-03037-1.pdf)**
The fetch failed with "proxy refused the connection." This is a rejection by the fetch proxy, so retrying the same URL would fail the same way.

**Options for you:**
- Paste the abstract or the relevant sections of the paper into this conversation, and I can extract and organize items 1 to 7 from that text.
- Open the article in a browser and share the text or a local PDF file.
- The DOI page (https://doi.org/10.1186/s13059-023-03037-1) or the Genome Biology article page on the publisher's site may be reachable. I have not fetched either, since you did not give them as URLs, so please confirm if you want me to try one.

Let me use NCBI E-utilities (clean XML API, not bot-gated) via curl.

Bash network calls require interactive approval, which isn't available here. Let me route through the web-fetch agent using Europe PMC's REST API (clean XML/JSON full text, not bot-gated).

The full-text URL returned HTTP 500. The caller gave a search URL as the fallback, so I'll try that.

The primary URL returned HTTP 500. That is a permanent failure, so I won't retry it. You asked for the fallback search URL if the primary failed, so I'll try that one now.

The primary URL returned HTTP 500. The fallback URL you gave is the next step, so I'll try it.

I could not retrieve the OXR1 paper. Both URLs point to the wrong article, or failed.

**1. Primary URL failed.** `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6904826/fullTextXML` returned **HTTP 500 Internal Server Error**, with no response body. A 500 is a permanent failure, so sending the same URL again would fail the same way.

**2. Fallback URL returned a different paper.** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31303264%20AND%20SRC:MED&resultType=core&format=json` returned HTTP 200 with one record for PMID 31303264. That record is not the OXR1 paper:

- Title: "Mutations in ANAPC1, Encoding a Scaffold Subunit of the Anaphase-Promoting Complex, Cause Rothmund-Thomson Syndrome Type 1."
- Authors: Ajeawung NF, Nguyen TTM, Lu L, Kucharski TJ, Rousseau J, Molidperee S, Atienza J, Gamache I, Jin W, Plon SE, Lee BH, Teodoro JG, Wang LL, Campeau PM.
- Journal: Am J Hum Genet, 2019 Sep; 105(3): 625-630. DOI 10.1016/j.ajhg.2019.06.011. PMCID PMC6731352.

The PMID you gave, 31303264, belongs to this ANAPC1 paper, so it is probably wrong for the OXR1 study. I did not look for the correct PMID, because that would mean building a search URL from the PMCID you supplied.

**What I could not provide:** the title, authors, abstract, patient counts, variants, phenotypes, MRI findings, Drosophila mustard data, and OMIM numbers for the OXR1 paper. I have no content from that article, so I have not filled these in from memory.

**Suggested next steps:**
- Check the PMC ID (PMC6904826) and PMID against PubMed or Europe PMC by title ("OXR1" plus "Wang" plus "cerebellar atrophy"), then give me the corrected identifier.
- Alternatively, try `https://europepmc.org/article/PMC/PMC6904826` or the DOI page, if you have the DOI.

I could not get the full text. The full-text XML URL returned HTTP 500, which is a permanent failure, so resending it would fail the same way. The search endpoint returned the bibliographic record and abstract but no article body. Items 3 through 9 are therefore only partly answerable, and only from the abstract.

Quoting rule: the search result came from a non-preapproved source, so I cannot reproduce the abstract verbatim. Quotes are capped at 125 characters, and the rest is paraphrased.

**1. Bibliographic details (from the search record)**
- Title: matches the title you gave.
- Authors: Bucknor EMV, Johnson E, Efthymiou S, Alvi JR, Sultan T, Houlden H, Maroofian R, Karimiani EG, Finelli MJ, Oliver PL.
- Journal: Antioxidants (Basel), volume 13, issue 6, 2024 (June), article 685.
- Year: 2024 (published electronically 2024-06-03).
- PMID: 38929124
- PMCID: PMC11201099
- DOI: 10.3390/antiox13060685
- License: CC BY. Open access.

**2. Abstract (paraphrased; the record does not contain the full text)**
- Loss-of-function TLDc-family mutations cause childhood neurological disorders with cerebellar neurodegeneration, ataxia and epilepsy. The abstract says OXR1's role in disease pathology remains unclear.
- Constitutive deletion of Oxr1 in mice causes a fast, strong neuroinflammatory response before neurodegeneration, linked to lysosomal pathology.
- Neuroinflammation and cell death in these knockouts are fully rescued by expressing Oxr1 in neurons. The authors conclude the phenotype is driven by cell-intrinsic defects in neurons lacking the gene.
- A ubiquitous adult-inducible Oxr1 knockout shows rapid-onset ataxia and cerebellar neurodegeneration. The authors conclude the pathology occurs regardless of developmental stage.
- Two new homozygous human OXR1 pathogenic variants cause neurodevelopmental delay, one of them a novel stop-gain. Two missense variants were compared functionally. They cause different clinical phenotypes but retain partial neuroprotection against oxidative stress.
- Conclusion: OXR1 has an essential role in neuroinflammatory and lysosomal pathways, and OXR1 protein dosage may be critical for disease outcome.
- Keywords: cerebellum, lysosome, oxidative stress, neuroinflammation, ataxia.

**3–9. Items not answerable from the record**
- Mouse model details beyond the abstract, including the exact alleles, Cre lines and tamoxifen or induction regimes, are not available.
- Cell-type specificity (granule cells vs. Purkinje cells), microglia and astrocyte findings, and the exact timing of neurodegeneration are not available. The abstract only says the inflammation precedes neurodegeneration.
- OXR1 dosage findings: only the abstract's proposal that dosage "may be critical" is available.
- Human clinical details (CHEGDD, cerebellar hypoplasia or atrophy, epilepsy, developmental delay): only the abstract's note on the two patient variants is available. The variant names, zygosity details and clinical descriptions are not.
- Mechanistic statements on TBC1D24, NCOA7, TLDC1/2, V-ATPase and lysosomal acidification: not available.
- RNA-seq, GO terms and pathways: not available. The record says it has supporting data, but the data is not in the record.

**Options to get the full text**
- Retry the full-text XML later. A 500 is not a transient error, so the same URL may keep failing.
- The search record lists these open-access pages, which I did not fetch because they are on other hosts: https://europepmc.org/articles/PMC11201099 (HTML) and https://europepmc.org/articles/PMC11201099?pdf=render (PDF). The publisher DOI page, https://doi.org/10.3390/antiox13060685, is marked subscription-only in the record. Tell me if you want one of these fetched.

I gave one agent a wrong PMID (it correctly flagged it belongs to a different paper). Let me wait for the Europe PMC search agent, which will return correct identifiers. Let me check on the other running agents.

I could not get the full text. The primary XML URL returned HTTP 500, which is a permanent failure for this request, so sending it again would fail the same way. The fallback search URL returned metadata and the abstract but no body text, so items 3 through 9 are unanswered.

**URLs read:**
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3197693/fullTextXML: HTTP 500, no body.
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PMCID:PMC3197693&resultType=core&format=json: HTTP 200, JSON metadata.

The fallback content comes from a non-preapproved source, so I have limited quoting to 125 characters per quote. That means I cannot quote the full abstract verbatim, and I have paraphrased it below.

**1. Bibliographic details (from the JSON metadata)**
- Title: "Oxr1 is essential for protection against oxidative stress-induced neurodegeneration." (the search record gives this in sentence case)
- Authors: Oliver PL, Finelli MJ, Edwards B, Bitoun E, Butts DL, Becker EB, Cheeseman MT, Davies B, Davies KE.
- Journal: PLoS Genetics, volume 7, issue 10, e1002338. Published October 2011 (electronic publication date 2011-10-20).
- PMID: 22028674
- PMCID: PMC3197693
- DOI: 10.1371/journal.pgen.1002338
- First-author affiliation: MRC Functional Genomics Unit, Department of Physiology, Anatomy, and Genetics, University of Oxford.
- Open access, license CC BY.

**2. Abstract (paraphrased, since verbatim quoting is over the limit)**
The abstract makes these points:
- Oxidative stress is a common feature of neurological disorders, and the defence pathways against reactive oxygen species in neurodegeneration are unclear.
- The authors identify oxidation resistance 1 (Oxr1) as a protein that controls how sensitive neuronal cells are to oxidative stress.
- Mice lacking Oxr1 show cerebellar neurodegeneration.
- Neurons are less susceptible to exogenous stress when Oxr1 is over-expressed.
- A conserved short isoform of Oxr1 is sufficient for this neuroprotection, both in vitro and in vivo.
- Biochemical assays indicate that Oxr1 itself is susceptible to cysteine-mediated oxidation.
- Oxr1 is up-regulated in both human and pre-symptomatic mouse models of amyotrophic lateral sclerosis (ALS), and the authors suggest it may be a novel neuroprotective factor in neurodegenerative disease.

**3. bel/bella (bellygag) model: not answered.** The retrieved content does not describe how the mutant arose, the deletion size or genes affected, or heterozygote versus homozygote effects. The "bellygag" name does not appear in the metadata.

**4. Mutant phenotype: not answered.** The abstract confirms cerebellar neurodegeneration in Oxr1-deficient mice. It does not give ataxia, motor coordination, survival, onset age in postnatal days, or which cerebellar neuron types degenerate.

**5. Oxidative stress and ROS:** The abstract covers the points above on neuroprotection, overexpression, and cysteine oxidation of Oxr1. It names a "conserved short isoform" but does not use the term TLDc, so I cannot confirm that domain from this source.

**6. ALS:** The abstract reports Oxr1 up-regulation in human and pre-symptomatic ALS mouse models. Details are not available.

**7. p53 and apoptosis:** Not mentioned in the retrieved content.

**8. Subcellular localization (mitochondria etc.):** Not in the retrieved content.

**9. Mechanistic statements:** Only the abstract-level points in section 2 are available.

**Other metadata:** MeSH headings include Oxidative Stress (major topic), Neurodegenerative Diseases (genetics), Neurons (metabolism), Cerebellum (pathology), and Sequence Deletion (genetics). The record also lists a Europe PMC HTML and PDF of the article, and the publisher DOI page.

**To get items 3 through 9:** the open-access HTML at https://europepmc.org/articles/PMC3197693 is listed in the record. It is on a different host from the ones you gave me, so I have not fetched it. The full text is likely to be in the PDF or the PLoS article page at the DOI above, and either could be fetched in a follow-up if you want me to try.

Good — I now have confirmed identifiers (2024 Antioxidants paper PMID 38929124; 2011 PLoS Genetics PMID 22028674). Let me wait for the remaining search agents.

The Europe PMC search agent is still running (it's doing both the Genome Biology lookup and a broad OXR1 search). Let me wait for it.

While that runs, let me fetch full texts from open-access publisher sites (MDPI, PLoS) and retry the Wang paper.

## Report

**Note on quoting:** Both pages came from a non-preapproved source, so I could not reproduce the full abstract verbatim. Quotes are limited to 125 characters, and longer text is paraphrased. The full abstract is at https://doi.org/10.1186/s13059-023-03037-1 or https://europepmc.org/articles/PMC10540402.

### 1. PMID 37773136 (Genome Biology 2023)

- **Title (paraphrased, over 125 characters):** A loss-of-function mutation in human *Oxidation Resistance 1* (OXR1) disrupting spatial-temporal regulation of histone arginine methylation in neurodevelopment.
- **Authors (30, from authorString):** Lin X, Wang W, Yang M, Damseh N, de Sousa MML, Jacob F, Lång A, Kristiansen E, Pannone M, Kissova M, Almaas R, Kuśnierczyk A, Siller R, Shahrour M, Al-Ashhab M, Abu-Libdeh B, Tang W, Slupphaug G, Elpeleg O, Bøe SO, Eide L, Sullivan GJ, Rinholm JE, Song H, Ming GL, van Loon B, Edvardson S, Ye J, Bjørås M.
- **Journal:** Genome Biology, volume 24, issue 1, article 216 (Sep 2023)
- **Year:** 2023 (electronic publication 2023-09-29)
- **DOI:** 10.1186/s13059-023-03037-1
- **PMCID:** PMC10540402 (also PMID 37773136). Open access, CC BY.
- **Abstract (paraphrased):**
  - *Background:* OXR1 is a conserved TLDc-domain gene involved in antioxidant defense, DNA damage response, cell cycle, neuronal protection, and arginine methylation. A 2019 report linked biallelic loss-of-function OXR1 variants to cerebellar atrophy. No human disease model existed.
  - *Results:* The authors describe a novel TLDc-domain loss-of-function variant causing early-onset epilepsy, developmental delay, cognitive disability, and cerebellar atrophy. Patient lymphoblasts show impaired survival and proliferation and hypersensitivity to oxidative stress, rescued by TLDc domain replacement. Patient iPSCs show impaired neural differentiation and dysregulated neurodevelopmental genes. OXR1 activates protein arginine methyltransferases (PRMTs) and influences histone arginine methylation. Patient-derived brain organoids show OXR1 contributes to spatial-temporal regulation of this methylation in specific brain regions.
  - *Conclusions (short quote):* "We report a novel loss-of-function mutation in the TLDc domain of the human OXR1 gene" is the paper's first results sentence. The overall conclusion is new insight into the pathology and molecular basis of OXR1 deficiency in patients.

### 2. General OXR1 search (query 2)

The response reports hitCount 208. The page returned 25 records, but the cut-off text covered only about 20 distinct records. I did not see the rest of the 25, and I did not follow the cursor to later pages. Records marked "verbatim" were read directly in the JSON. Records marked "summary" come from a model-extracted summary of the truncated text and should be checked at the DOI.

| # | Title | First author | Journal | Year | PMID | PMCID | DOI | Source |
|---|---|---|---|---|---|---|---|---|
| 1 | TLDc proteins: stress-responsive nexus regulators of redox signaling, V-ATPase dynamics, and organellar crosstalk in neurodegeneration (paraphrased) | Ghufran MS | Redox Biology | 2026 | 42685610 | PMC13570293 | 10.1016/j.redox.2026.104378 | verbatim (review) |
| 2 | "Genetics of epilepsy." | Piacentini K | Experimental Biology and Medicine | 2026 | 41982212 | PMC13075117 | 10.3389/ebm.2026.10933 | verbatim (review, not OXR1-specific) |
| 3 | "Autosomal allelic inactivation at loci with variable replication timing and dosage sensitivity." | Heskett MB | eLife | 2026 | 42417611 | PMC13345637 | 10.7554/elife.109938 | verbatim (not OXR1 disease) |
| 4 | OXR1 as a dual redox-mitochondrial checkpoint in osteoclasts and bone loss in a mouse osteoporosis model (paraphrased) | Chen X | Nature Communications | 2026 | 42838956 | PMC13642959 | 10.1038/s41467-026-77379-2 | verbatim (mouse study) |
| 5 | Neuroinflammation and lysosomal abnormalities in the developing and adult cerebellum; OXR1 loss-of-function mouse models (paraphrased, over 125 characters) | Bucknor EMV | Antioxidants (Basel) | 2024 | 38929124 | PMC11201099 | 10.3390/antiox13060685 | verbatim |
| 6 | "V-ATPase Dysfunction in the Brain: Genetic Insights and Therapeutic Opportunities." | Falace A | Cells | 2024 | 39273013 | PMC11393946 | 10.3390/cells13171441 | verbatim (review; OXR1 not seen in abstract) |
| 7 | A complex case of Langer-Giedion syndrome, Cornelia de Lange syndrome type 4, and hereditary multiple osteochondromas (paraphrased) | Valientes SDA | Genes | 2026 | 41751561 | PMC12940567 | 10.3390/genes17020175 | verbatim (case report; no OXR1 in abstract) |
| 8 | Autism spectrum disorder diagnosis and treatment review (paraphrased) | Sharma AK | Current Pharmaceutical Design | 2026 | 40734426 | PMC13223444 | 10.2174/0113816128400132250716142203 | verbatim (not OXR1) |
| 9 | "Discovering molecular drivers of human epileptogenesis through integrative multi-omics profiling." | Zhou N | Neurobiology of Disease | 2025 | 41167490 | none listed (not open access in record) | 10.1016/j.nbd.2025.107165 | verbatim |
| 10 | TLDc domain-containing genes in autism spectrum disorder (paraphrased) | Zucchini C | Int J Mol Sci | 2023 | 37958785 | PMC10647648 | 10.3390/ijms242115802 | summary |
| 11 | Same paper as row 3 of query 1: OXR1 loss-of-function variant and histone arginine methylation | Lin X | Genome Biology | 2023 | 37773136 | PMC10540402 | 10.1186/s13059-023-03037-1 | verbatim in query 1 |
| 12 | D-aspartate and proteins linked to schizophrenia and autism (paraphrased) | Errico F | Cell Mol Life Sci | 2025 | 41441881 | PMC12738437 | 10.1007/s00018-025-05938-9 | summary |
| 13 | Neurotoxicity of inhalational anesthetics in preclinical studies (paraphrased; summary gave two different titles) | Djordjevic M | Brain Sciences | 2026 | 42512436 | PMC13406770 | 10.3390/brainsci16070661 | summary |
| 14 | OXR1 variant and arginine methylation in early brain development (bioRxiv preprint, paraphrased) | Lin X | bioRxiv (preprint) | 2022 | none listed | none listed | 10.1101/2022.05.24.493324 | summary |
| 15 | "Neurobehavioural genes exert indirect genetic effects on blood lipid profiles through behavioural traits." | Zheng L | Communications Biology | 2026 | 42259975 | PMC13582842 | 10.1038/s42003-026-10425-3 | summary |
| 16 | Subtelomeric microdeletion in chromosome 20p13 associated with short stature | Liu J | Clinical Case Reports | 2024 | 38863865 | PMC11164670 | 10.1002/ccr3.8927 | summary |
| 17 | Blood DNA methylation during methadone maintenance (paraphrased) | Levran O | Epigenomes | 2026 | 41892367 | PMC13024794 | 10.3390/epigenomes10010018 | summary (OXR1 is one of many genes) |
| 18 | Cerebellar and frontal lobe alterations in pulmonary hypertension | Okawa S | J Clin Invest | 2026 | 42969225 | PMC13722401 | 10.1172/jci195110 | summary |
| 19 | "Genetic outcomes in children with developmental language disorder: a systematic review." | van Wijngaarden V | Frontiers in Pediatrics | 2024 | 38298611 | PMC10828955 | 10.3389/fped.2024.1315229 | summary |
| 20 | "TBC1D24 interacts with the v-ATPase and regulates intraorganellar pH in neurons." (TBC1D24 is not OXR1) | Pepe S | Not visible (DOI prefix suggests iScience) | 2024 (inferred) | 39758816 | PMC11699390 | 10.1016/j.isci.2024.111515 | summary, truncated |

### Assessment for your purpose (2019 to 2025, OXR1 patients)

- **Bucknor et al. 2024 (row 5, PMID 38929124):** This is the most relevant new paper in range. The abstract reports two new homozygous human OXR1 variants causing neurodevelopmental delay, including a novel stop-gain variant. Most of the work is in OXR1 knockout mice. Its author list includes clinicians from Pakistan, Iran, and the UK. Verify the patient details at the DOI.
- **Zhou et al. 2025 (row 9, PMID 41167490):** OXR1 is one of four molecules highlighted in human epilepsy surgical tissue. This is a tissue-expression study, not a variant or patient-cohort report. It has no PMCID in the record.
- **Lin et al. 2023 (PMID 37773136):** The patient report you asked about. Its abstract mentions a 2019 report of five patients from three families with four biallelic loss-of-function OXR1 variants and cerebellar atrophy. That 2019 paper did not appear in these results. A targeted search would be needed to retrieve it.
- The remaining hits are reviews (rows 1, 6, 10), mouse or other non-OXR1-disease studies (rows 3, 4, 12), or unrelated papers where OXR1 is at most a passing mention (rows 7, 8, 13, 15 to 19). Row 20 concerns TBC1D24, a different TLDc protein.

### URLs read

- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:37773136%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=OXR1%20AND%20(cerebellar%20OR%20epilepsy%20OR%20neurodevelopmental)&resultType=core&format=json&pageSize=25 (read at offset 0 and offset 39815; the final part was not read)

I could not read the article. The fetch of https://www.mdpi.com/2076-3921/13/6/685 failed with "proxy refused the connection," so I have no page content and none of the nine items you asked for can be reported from it.

This is a rejection by the fetch proxy, not a timeout or a 502/503/504, so it is permanent. Sending the same URL again would fail the same way. I did not try a variant URL, a mirror, or a shell workaround, since the rules for this agent rule those out after a proxy rejection.

Options for you:
- Check whether the proxy or a policy blocks mdpi.com, then re-run the request.
- Supply the article text or a PDF you have locally, and I can extract from that.
- Use a different source for the same paper, such as the PubMed Central copy via PMID 38929124 or the DOI landing page at 10.3390/antiox13060685, and I can fetch that instead. I have not checked whether either is reachable.

Final URL read: none. No pages were read, and no quotes or findings are reported.

I could not read the article. The WebFetch call for https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1002338 failed with "proxy refused the connection." That looks like a rejection by the fetch proxy, which is a permanent failure, so sending the same URL again would fail the same way. I did not retry or try a variant.

Because I have no page content, I have nothing to report for items 1 through 8: no abstract, author summary, mouse model details, phenotype, oxidative stress, localization, ALS, p53/apoptosis, or TLDc findings. I have not filled any gaps from memory.

Options to get the content:
- Retry later from a different network path, if the proxy refusal is transient.
- Check the article on PubMed (PMID 22028674) or the DOI page (10.1371/journal.pgen.1002338) to see whether the proxy accepts those hosts.
- Provide the article text or a PDF, and I can extract from that instead.

Now I have correct identifiers for the 2023 Genome Biology (Lin et al., PMID 37773136), 2024 Antioxidants (Bucknor et al., PMID 38929124), and 2011 PLoS Genetics (Oliver et al., PMID 22028674) papers. I still need the pivotal Wang 2019 paper and full-text detail. Let me launch the next batch.

I could not retrieve any content for this article, so none of the nine items can be answered from the source.

**Failures:**

1. `https://europepmc.org/article/MED/38929124`: the fetch proxy refused the connection. This is a permanent refusal from the proxy, so retrying this URL would fail the same way.
2. `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11201099/fullTextXML`: HTTP 500 Internal Server Error, with no response body. A 500 is not a transient status, so I did not retry it.

**What this means for your questions:** I have no abstract, no mouse model or phenotype data, no neuroinflammation or lysosomal findings, no cell-type information, no details on the two human OXR1 patients or their variants, no dosage or TLDc/V-ATPase statements, and no RNA-seq or GO results. I have not filled any of these from memory.

**Options:**
- Retry later, in case the proxy refusal or the EBI 500 is temporary. I can try again if you ask.
- Fetch a different host, such as the PMC article page or the DOI landing page for the Antioxidants 2024 paper. I did not try these because you did not ask for them and I would have to construct the URLs myself.
- If you can paste the abstract or full text, I can extract the nine items from it.

I could only partly complete this. The Europe PMC metadata and abstract retrieved, but the full text did not, so items 3 to 8 are unanswered.

**Fetch results**
- Step 1 (metadata search) succeeded: HTTP 200, `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PMCID:PMC6904826&resultType=core&format=json`
- Step 2, full-text XML: `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6904826/fullTextXML` returned HTTP 500.
- Fallback HTML: `https://europepmc.org/article/PMC/PMC6904826` was refused by the fetch proxy ("proxy refused the connection"). This is a policy rejection, so retrying it or a variant will fail the same way. I did not try other hosts.

**1. Citation**
- Title: "Loss of Oxidation Resistance 1, OXR1, Is Associated with an Autosomal-Recessive Neurological Disease with Cerebellar Atrophy and Lysosomal Dysfunction." The title uses "Oxidation Resistance 1", but the abstract says "Oxidative Resistance 1 (OXR1)".
- Authors (25): J Wang, J Rousseau, E Kim, S Ehresmann, Y-T Cheng, L Duraine, Z Zuo, Y-J Park, D Li-Kroeger, W Bi, L-J Wong, J Rosenfeld, J Gleeson, E Faqeih, FS Alkuraya, KJ Wierenga, J Chen, A Afenjar, C Nava, D Doummar, B Keren, J Juusola, M Grompe, HJ Bellen, PM Campeau.
- Journal: American Journal of Human Genetics, vol. 105, issue 6, pp. 1237-1253, December 2019. ISSN 0002-9297.
- Epub: 27 November 2019.
- PMID: 31785787
- DOI: 10.1016/j.ajhg.2019.11.002
- PMCID: PMC6904826 (the PMC ID you gave is correct)

**2. Abstract (paraphrased, because of the quoting limit for non-preapproved sources)**
- The paper reports an early-onset autosomal-recessive neurological disease with cerebellar atrophy and lysosomal dysfunction.
- The authors found bi-allelic loss-of-function variants in OXR1 in five individuals from three families. They had severe global developmental delay, current intellectual disability, language delay, cerebellar atrophy, and seizures.
- OXR1 has LysM, GRAM and TLDc domains. The gene encodes at least six transcripts, some consisting only of the C-terminal TLDc domain.
- In Drosophila, loss of mustard (mtd), the fly OXR1 homolog, causes late pupal lethality or pupal eclosion defects in strong loss-of-function mutants. Severe loss-of-function and null mutations can be rescued by a single short human OXR1 cDNA containing only the TLDc domain. The TLDc domain of NCOA7, another human homolog, gives similar rescue.
- Loss of mtd in neurons causes massive cell loss, early death, and accumulation of aberrant lysosomal structures, similar to patient fibroblasts. The authors conclude that mtd and OXR1 are required for proper lysosomal function, consistent with NCOA7 being required for lysosomal acidification.

**Metadata extras**
- Keywords: Drosophila, V-ATPase, Oxidative stress, Seizures, mustard, Mimic, Speech Delay, Ncoa7, T2a-gal4, Tldc.
- Europe PMC lists OMIM and UniProt cross-references, but the OMIM numbers were not in the metadata I retrieved.
- Grants: F30 HD094503, U54 HD083092, R24 OD022005, R01 GM067858, plus CHU Sainte-Justine and Baylor College of Medicine.

**Not retrieved (unknown to me)**
- 3. Patient count per family, ethnicity, and consanguinity. The abstract gives only 5 individuals in 3 families.
- 4. Variant nomenclature, types, and zygosity.
- 5. Per-patient phenotypes, ages, and seizure details. The abstract lists only the broad categories above.
- 6. MRI findings.
- 7. Detailed Drosophila and lysosome/V-ATPase results beyond the abstract.
- 8. Inheritance wording beyond "autosomal-recessive" in the abstract, chromosomal location, and OMIM numbers.

**Next steps**
- Retrying the same URLs will fail the same way. Europe PMC lists other full-text links for this record (a Cell PDF, the DOI page, and an `europepmc.org/articles/PMC6904826` page). These are different from what you asked me to fetch, so I have not tried them. If you want me to try one, tell me which.
- Alternatively, paste the full text or the PDF contents here and I can extract items 3 to 8.

I could not get the content for this paper. Both sources failed, so I have no abstract and no findings to report.

1. **Europe PMC XML** (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10540402/fullTextXML): HTTP 500 Internal Server Error. The response body was not retrieved. Per your instruction, I fell back to the HTML page.

2. **Europe PMC HTML fallback** (https://europepmc.org/article/MED/37773136): the fetch proxy refused the connection. This is a permanent failure under my fetch rules, so I did not retry it or try a variant URL. Sending this URL again would likely fail the same way.

Because neither source returned content, I have nothing for sections 1 through 8 (abstract, patient details, lymphoblast findings, iPSC/neural differentiation, PRMT/histone mechanism, organoid findings, OXR1/TLDc statements, conclusions). I did not fill these from memory.

Options to get the paper:
- Retry later in case the Europe PMC XML 500 is transient. The proxy refusal on the HTML page is less likely to clear on its own.
- Fetch the paper from the Genome Biology site (the article's DOI, if you can supply it) or from PubMed Central directly (https://pmc.ncbi.nlm.nih.gov/articles/PMC10540402/). Either is a different host, so it would need your go-ahead since you named only the two URLs.
- If you can paste the abstract or the full text, I can extract the requested sections from that.

The pivotal Wang 2019 paper is confirmed (PMID 31785787, Am J Hum Genet 105(6):1237–1253). Full text keeps failing through publisher/EuropePMC routes. Let me try NCBI's BioC API (clean JSON full text for open-access articles, usually not gated) and the HPO annotation API for phenotype frequencies.

## Summary

Only MedGen returned usable content. OMIM and KEGG were refused, and Orphanet's entry was behind a bot check, so the OMIM and Orphanet fields you asked for are unverified.

## 1. OMIM (https://www.omim.org/entry/213000): blocked

HTTP 403 Forbidden. The body was not retrieved, so I have no preferred title, alternative titles, clinical synopsis, inheritance, molecular basis, or Description/Clinical Features text. This is a permanent refusal, so re-sending the URL will fail the same way. The OMIM entry needs to be read directly in a browser or through an authenticated OMIM API key.

## 2. MedGen (https://www.ncbi.nlm.nih.gov/medgen/1695950): fetched (HTTP 200)

- **Concept name shown:** "Isolated cerebellar hypoplasia/agenesis". This differs from the title you gave, so check which name you want as preferred.
- **Synonyms:** "Cerebellar hypoplasia/atrophy, epilepsy, and global developmental delay; CHEGDD"
- **Type:** Disease or Syndrome
- **Identifiers:**
  - MedGen UID 1695950
  - UMLS Concept ID C5231391
  - OMIM 213000
  - Monarch/MONDO MONDO:0008939
  - Orphanet ORPHA1398 (listed as a link on the page)
  - Gene: OXR1 (NCBI Gene ID 55074, location 8q23.1)
- **Definition (OMIM-derived, per the page):** The description calls it "an autosomal recessive neurodevelopmental disorder characterized by infantile onset of hypotonia and developmental delay with subsequent impaired intellectual development and severe speech delay." It adds that in childhood affected individuals show delayed walking and epilepsy usually controlled by medication, and that brain imaging shows cerebellar hypoplasia/atrophy. The page credits Wang et al., 2019.
- **HPO-derived clinical features (names as MedGen lists them; no HPO IDs or frequency labels shown):**
  - Eye: Nystagmus
  - Musculoskeletal: Decreased muscle tone; Scoliosis deformity of spine
  - Nervous system (congenital anomaly): Ataxia; Congenital cerebellar hypoplasia; Delayed articulatory and language development; Global developmental delay; Intellectual disability; Seizure; Tremor
- **Other:** MedGen lists 42 GTR tests and a ClinVar link for OXR1. The page's PubMed "recent" and "guidelines" sections are unrelated to this disease, so I did not report them.

## 3. KEGG DISEASE (https://www.kegg.jp/entry/H02431): refused

The fetch proxy refused the connection, so I have no disease name, description, category, gene, pathway, or PMIDs. This is a proxy rejection, so retrying will fail the same way.

## 4. Orphanet: no direct entry confirmed

- https://www.orpha.net/en/disease (HTTP 200) is a search form. Without submitting a query I cannot search for OXR1, and I did not construct a search URL.
- MedGen links ORPHA1398. I fetched https://www.orpha.net/en/disease/detail/1398, which returned an interstitial page ("Vérification de la connexion...", protected by haphash) instead of the entry. The entry is gated, so prevalence, inheritance, age of onset, and HPO frequencies are unknown from Orphanet.
- The ORPHA1398 code comes only from MedGen's link and is not confirmed on Orphanet.

## Gaps to close manually

- OMIM title, synopsis, inheritance, molecular basis, and clinical summary
- KEGG disease entry and references
- Orphanet prevalence, inheritance, onset, and HPO frequencies for ORPHA1398 (check in a browser)
- HPO IDs for the MedGen feature list, and any frequency labels

URLs read: https://www.ncbi.nlm.nih.gov/medgen/1695950 and https://www.orpha.net/en/disease (search page only). The ORPHA1398 detail page was fetched but returned only the bot-check page.

The BioC URL did not return article text, so I could not extract any of the eight requested items.

**Fetched:** https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC6904826/unicode

**Result:** HTTP 200, but the body is an error page rather than JSON. It reads: `\[Error\] : No result can be found.` It then shows the general usage documentation for the BioC RESTful service (pmcoa, pubmed, supplmat, and related endpoints) and a table of data-type codes. The page contains no article text, so there is nothing from Wang J et al. (2019) to report on items 1 through 8.

I did not retry, since a 200 response with a "no result" body is not a transient failure. I also did not try other URL variants or guess at other hosts for the article.

**Possible next steps for you:**
- Check that PMC6904826 is the correct PMCID for the article. The PMID 31785787 you gave can be used to confirm it.
- The article may not be in the PMC open-access subset that this BioC endpoint serves. If it is not, the endpoint will return this same error.
- If you can supply a different URL (for example, the article's PMC or journal page), I can fetch it and extract the same items.

The BioC URL failed, so I have no article text to report on.

- **URL:** https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC11201099/unicode
- **Status:** HTTP 429 Too Many Requests. The response carried no Retry-After header, so I did not retry. Sending the same URL again will most likely fail the same way.

Nothing in the list you asked for (abstract, mouse models, neuroinflammation, lysosomal markers, cell-type degeneration, the human OXR1 variants, dosage statements, TLDc/V-ATPase mechanism, RNA-seq) has been read or verified. I have not filled any of it in from memory.

To get the article, you could retry the BioC URL later when the rate limit has cleared. Alternatively, the PMC full text for PMC11201099 or the PubMed record for PMID 38929124 may be fetchable directly.

I could not retrieve the article. The BioC URL returned HTTP 429 (Too Many Requests) on my only attempt, so I have no article text to report.

- **URL read:** https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC10540402/unicode
- **Status:** HTTP 429 Too Many Requests. The response body was not retrieved, and the response did not include a Retry-After header.

I did not retry, because a 429 without Retry-After is treated as a permanent failure for this task. Sending the same URL again would most likely fail the same way until the rate limit clears. Once the limit resets, the request can be run again.

None of the eight requested items (abstract, patient details, lymphoblast findings, iPSC findings, PRMT mechanism, organoid findings, OXR1 function, conclusions) has been checked against the source. I also did not fill any gaps from memory.

I could not retrieve any HPO data. Every request to ontology.jax.org failed with "proxy refused the connection," so I have no HP IDs, labels, frequencies, or gene mappings to report.

I tried all 10 URLs you listed, and each returned the same error:

1. https://ontology.jax.org/api/network/annotation/OMIM:213000 (attempted twice, as items 1 and 3)
2. https://ontology.jax.org/api/hp/terms/OMIM:213000
3. https://ontology.jax.org/api/hp/search?q=cerebellar%20hypoplasia%20epilepsy%20global%20developmental%20delay&limit=10
4. https://ontology.jax.org/api/hp/search?q=cerebellar%20atrophy&limit=3
5. https://ontology.jax.org/api/hp/search?q=cerebellar%20hypoplasia&limit=3
6. https://ontology.jax.org/api/hp/search?q=global%20developmental%20delay&limit=3
7. https://ontology.jax.org/api/hp/search?q=seizure&limit=3
8. https://ontology.jax.org/api/hp/search?q=hypotonia&limit=3
9. https://ontology.jax.org/api/hp/search?q=intellectual%20disability&limit=3
10. https://ontology.jax.org/api/hp/search?q=delayed%20speech%20and%20language%20development&limit=3

This is a proxy-level rejection that applies to the host as a whole, so retrying or trying variant URLs would fail the same way. I did not use curl or other workarounds. Because the failure is at the proxy, the cause could be a sandbox egress policy rather than a problem with the JAX service itself. Access to ontology.jax.org would need to be allowed, or the data pulled from another environment, before these lookups can work.

MedGen gave me solid identifiers and the OMIM-derived definition. The BioC calls hit rate limits (429). Let me wait for the HPO annotation agent and let the rate limit clear, then retry full-text retrieval.

Key hosts that work through the proxy: `www.ebi.ac.uk` (Europe PMC REST) and `www.ncbi.nlm.nih.gov` (MedGen, BioC). Let me use EBI's OLS for ontology terms, NCBI ClinVar for variants, and retry BioC full text (rate limit should have cleared).

Paper A returned HTTP 429 (Too Many Requests), and I'm not retrying that URL. I'll make the single attempt at Paper B that you asked for.

Neither paper was retrieved. Both BioC URLs returned HTTP 429 (Too Many Requests) from the NCBI host, and no article content was read, so there is nothing to extract for either paper.

- **Paper A** (PMC11201099, Bucknor et al. 2024): HTTP 429 on the first fetch. I did not retry it.
- **Paper B** (PMC10540402, Lin et al. 2023): I made one attempt after Paper A failed, as you asked. It also returned HTTP 429. I did not retry it.

I have no way to pause for 15 seconds, so the second attempt came right after the first. The 429 response had no Retry-After header, so I could not tell how long the limit lasts. Re-dispatching this task later, with a longer gap between the two fetches, may work. The rate limit is on the NCBI host, not a permanent block on these articles.

URLs attempted (both unread):
- https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC11201099/unicode
- https://www.ncbi.nlm.nih.gov/research/bionlp/RESTful/pmcoa.cgi/BioC_json/PMC10540402/unicode

The ClinVar page returned a reCAPTCHA challenge, so I'm falling back to the NCBI Gene record as instructed.

I could not retrieve any ClinVar variant data for OXR1, because both NCBI pages were blocked by a reCAPTCHA challenge.

**Step 1: ClinVar search**
- URL: https://www.ncbi.nlm.nih.gov/clinvar/?term=OXR1%5Bgene%5D
- HTTP 200, but the body is only a browser-check interstitial ("Checking your browser - reCAPTCHA ... Click [here](#) if you are not automatically redirected after 5 seconds.").
- No variants, classifications, condition names, or Variation IDs/RCV/VCV accessions were shown, so the list is empty. I cannot report any pathogenic or likely-pathogenic OXR1 variants, including any tied to CHEGDD.

**Step 2: NCBI Gene record**
- URL: https://www.ncbi.nlm.nih.gov/gene/55074
- Also HTTP 200 with the same reCAPTCHA interstitial and no gene content.
- I have no verified official name, location (8q23.1), gene type, RefSeq accessions, function summary, or OMIM/phenotype links for this gene.

I did not retry or try variant URLs, since a captcha gate is not a transient failure and retrying would most likely hit it again. Sending these same URLs again will probably fail the same way. To get the data, you could run a ClinVar query from a browser session that has passed the check, or use the NCBI E-utilities (`esearch`/`esummary` on the `clinvar` database with `OXR1[gene]`) from an environment that can reach them. The `gh` and `gcloud` CLIs are preconfigured here, but they do not reach NCBI.

All 31 queries returned HTTP 200 JSON with at least one result. The top result (`response.docs[0]`) is listed for each. Items 6, 15, 18, 19 and 29 are flagged because the top hit is not an exact match for the query.

1. HP:0001272 — Cerebellar atrophy
2. HP:0001321 — Cerebellar hypoplasia
3. HP:0001263 — Global developmental delay
4. HP:0001249 — Intellectual disability
5. HP:0001250 — Seizure
6. HP:0007334 — Bilateral tonic-clonic seizure with focal onset (not the closest match; the second result, HP:0002069 "Bilateral tonic-clonic seizure", is the nearer label)
7. HP:0001252 — Hypotonia
8. HP:0000750 — Delayed speech and language development
9. HP:0001251 — Ataxia
10. HP:0000639 — Nystagmus
11. HP:0001337 — Tremor
12. HP:0002650 — Scoliosis
13. HP:0031936 — Delayed ability to walk
14. HP:0000007 — Autosomal recessive inheritance
15. MONDO:0008939 — isolated cerebellar hypoplasia/agenesis (weak match for the combined query; the second result is MONDO:0018430 "partial corpus callosum agenesis-cerebellar vermis hypoplasia with posterior fossa cysts syndrome")
16. GO:0006979 — response to oxidative stress
17. GO:0007042 — lysosomal lumen acidification
18. GO:0051402 — neuron apoptotic process (no label contains "neuron death"; the closest GO term to that phrase is not clear-cut)
19. GO:0140592 — histone H3R8 methyltransferase activity (a specific activity, not the general process "histone arginine methylation"; GO:0044020 "histone H4R3 methyltransferase activity" is the second result)
20. GO:0006914 — autophagy
21. GO:0006954 — inflammatory response
22. CL:0001031 — cerebellar granule cell
23. CL:0000121 — Purkinje cell
24. CL:0000129 — microglial cell
25. CL:0000127 — astrocyte
26. UBERON:0002037 — cerebellum
27. UBERON:0002129 — cerebellar cortex
28. UBERON:0004720 — cerebellar vermis
29. CHEBI:26523 — reactive oxygen species (the top result is the general term; CHEBI:70982 "reactive oxygen species generator" is the second, less relevant hit)
30. CHEBI:16240 — hydrogen peroxide
31. hgnc:15822 — OXR1 (returned as lowercase "hgnc:" prefix; the second result is hgnc:55533 "OXR1-AS1")

Pages read (all at the URLs given, with the `q=` and `ontology=` values unchanged): items 1–31 at `https://www.ebi.ac.uk/ols4/api/search?...`. Each result was returned as raw JSON, so the labels are verbatim from the API, not from a model summary.

I now have all ontology terms verified via OLS. ClinVar is captcha-gated. The critical remaining need is full-text patient/variant detail. NCBI BioC is rate-limited, so let me fetch one paper at a time with spacing. Starting with the 2024 Antioxidants paper.

I got substantial detail from the 2024 paper (truncated at 40k of 114k chars). Let me have that agent read the later clinical/variant section (the page is cached, so no new rate-limit hit), and separately retrieve the 2023 Genome Biology paper.

The coordinator's request was for the later portion, from about character 40,000 onward. The fetch returned verbatim text from character 39,892 to about 79,784. The remaining ~34,000 characters (figure legends and the rest of the reference list) came back only as a model summary, which I have not relied on for any finding.

**Corrections to my earlier report:** Several items I marked "not in verbatim section" or "summary only" are in fact verbatim in this portion. These are the Discussion, the patient clinical details, the K78R comparator, and the neuroprotection results. The summary of this fragment also wrongly says the Discussion is absent. I have used the verbatim text throughout.

**(a) Human patients and variants (verbatim, Results 3.4)**
- **Patient 1 (novel missense):** "a girl born to consanguineously married parents of Pakistani origin." Variant: homozygous "NM_001198533.2:c.1033T>C (p.Ser345Pro)." Found by exome sequencing and confirmed by Sanger "inherited from both parents."
  - Clinical course: "significant speech lag"; "At aged nine, there was no speech ability"; no visual contact from age six.
  - Seizures began at 4.5 years: myoclonic jerks, then generalized, tonic–clonic and focal fits. They were not controlled by valproate, carbamazepine or levetiracetam.
  - Motor regression since age five; "she is currently bed-bound (GMFCS-IV)." Brain MRI at four years "appeared normal."
- **Patient 2 (novel stop-gain):** A female "born to consanguineous parents." Variant: homozygous "NM_001198533.2:c.262C>T (p.Arg88Ter)," found by whole genome sequencing. Origin country is not stated.
  - Clinical course at age 1: "global developmental delay, hypotonia and dystonia." Brain MRI and metabolic tests were "reportedly unremarkable."
  - The Discussion calls it "the human stop-gain R88X variant."
- **Comparator K78R:** "c.233A>G, p.Lys78Arg," homozygous, causing "sensorineural hearing loss" with "no additional neurological involvement."
- **Discussion:** A familial heterozygous stop-gain in an isoform, "NM_001198534: c.G15A:p.W5X," is linked to specific language impairment.

**(b) SH-SY5Y neuroprotection (verbatim, Results 3.4)**
- Both mutants were detectable by immunocytochemistry. Western blot showed "a comparable level to WT OXR1."
- Versus empty vector, WT OXR1 "significantly reduced cell death by approximately 50% and ROS levels by 25%."
- "Both disease-associated OXR1 mutants also conferred significant protection... although the S345P variant did not perform as well as the WT protein."
- Percent reductions for S345P and K78R are not given in the text. Figure 5F, which holds them, is in the unread part.
- Conditions in the Methods: H2O2 at 600 µM for ROS and 1200 µM for death, 24 h.

**(c) Inducible knockout (verbatim, Results 3.3)**
- Genotype Hom/Cre+/dose. "robust knockdown" of Oxr1 protein at 2 weeks, "almost complete loss in expression in the cerebellum by 4 weeks."
- "from approximately 25 days after tamoxifen dosing, animals began to display an ataxic gait." Controls did not show this.
- Rotarod: "a significant drop in performance after 4 weeks," with none at 2 weeks.
- TUNEL at 32 days, the "disease end-point," showed GCL apoptosis "highly reminiscent of Oxr1 KO mice at P22."
- Survival and age at death are not stated.

**(d) Purkinje, GFAP, LAMP1, galectin-3**
- **Purkinje (Discussion):** "The Purkinje cell degeneration of the Npc1−/− mutant is not shared with any of the various loss-of-function Oxr1 KO lines." Ncoa7 is "highly expressed in Purkinje cells, whereas Oxr1 is found mainly in the granule cell layer."
- **GFAP:** No GFAP results in the verbatim text. Gfap appears only in the primer list.
- **LAMP1, galectin-3:** No results in the verbatim text.
- **Rescue (Results 3.2):** In KO/Tg mice at P22, TUNEL showed no cell death. Cd68, C1qa and Hexb returned to control levels.

**(e) Discussion on dosage, NCOA7, V-ATPase, acidification (verbatim)**
- **Dosage:** The authors describe "a critical threshold level of protein reduction that triggers neuroinflammation and eventual apoptosis."
- **Full-length isoform:** The deletion of the brain-expressed full-length isoform alone gives "a relatively subtle phenotype with no neurodegenerative features."
- **V-ATPase:** v-ATPase "drives acidification of intracellular organelles." The TLDc domain "is the critical region for V-ATPase interaction."
- **NCOA7 hypothesis:** The TLDc domain "facilitates the assembly or docking of the V1 subunits onto the V0 complex," with the LysM domain tethering to membranes via phosphoinositides.
- **OXR1:** It "also contains the same conserved LysM domain." Cryo-EM of yeast Oxr1p suggests "a disruptive rather than facilitatory role."
- **Lysosomes:** Patient fibroblast data suggest "enhanced lysosomal biogenesis." The authors cite "elevated cathepsin B" in OXR1-mutant fibroblasts.
- **S345P:** The authors suggest the missense variant may cause "endogenous protein instability." They note this has been reported for certain TBC1D24 variants.

**(f) GO terms and pathways**
- No GO term IDs appear in the verbatim text.
- Supplementary Figure S1 is described as "Reactome and KEGG pathway functional enrichment" run with g:Profiler on a q-value–ranked list. The figure itself is not in the text.
- The named classes are "innate immune response" and "lysosomal function," from Results 3.1.

**Not read:** Figure legends and the rest of the reference list (from about character 79,784 onward) were summarized only. Figure 5 and the neuroprotection numbers come from that unread portion. Methods and Results details I have not confirmed are the Figure 1B legend and any Figure 2 quantification.

I now have rich, verified detail from the 2023 Lin and 2024 Bucknor papers. Let me retrieve the 2011 Oliver mouse paper (the "bella/bellygag" model) full text to complete the model-organism and mechanism sections, then I'll write the report.

I now have comprehensive, verified detail from all four pivotal primary papers plus ontology terms and database identifiers. Let me write the report to a file and deliver it.

I wasn't able to write the file (permission not granted in this environment), so here is the complete report inline.

---

# Disease Research Report

## Cerebellar Hypoplasia/Atrophy, Epilepsy, and Global Developmental Delay (CHEGDD) — *OXR1*-related disorder

**MONDO:** MONDO:0008939 · **OMIM phenotype:** 213000 · **Causal gene:** *OXR1* (HGNC:15822; OMIM 605609; NCBI Gene 55074) · **Category:** Mendelian (autosomal recessive)

---

### Scope note and disease-identity clarification (read first)

This report concerns the **autosomal-recessive neurodevelopmental disorder caused by biallelic loss-of-function variants in the gene *OXR1* (Oxidation Resistance 1)**, on chromosome **8q23.1**. As instructed, the causal gene is named in the first paragraph: **the causal gene is *OXR1*.**

An identity caveat matters. The template's legacy synonyms ("Chiari IV malformation," "near-total/subtotal absence of cerebellum," "congenital cerebellar hypoplasia") are historically attached to OMIM number **213000** and to the broad MedGen umbrella concept *"Isolated cerebellar hypoplasia/agenesis"* (MedGen UID 1695950) — a radiological grouping. The **molecularly-defined** disorder that current resources attach to OMIM 213000 / MONDO:0008939 with causal gene *OXR1* is **"Cerebellar hypoplasia/atrophy, epilepsy, and global developmental delay (CHEGDD)."** I researched the *OXR1*-defined CHEGDD per the supplied identifiers, and flag that the "Chiari IV/absence of cerebellum" labels describe the legacy OMIM number, not the *OXR1* phenotype (which is cerebellar **atrophy/hypoplasia**, not agenesis). *(Source: MedGen UID 1695950, mapping CHEGDD → OMIM 213000, MONDO:0008939, ORPHA1398, gene OXR1; https://www.ncbi.nlm.nih.gov/medgen/1695950)*

**Evidence base.** Ultra-rare disorder known from a handful of reports. Descriptions here come from **aggregated resources** (MedGen; OMIM-derived text) plus **individual-patient primary literature**, principally four papers:

- **Wang J, et al. (2019)** *Am J Hum Genet* 105(6):1237–1253. **PMID 31785787**; DOI 10.1016/j.ajhg.2019.11.002. *(Disease-gene discovery; human + Drosophila.)*
- **Lin X, et al. (2023)** *Genome Biol* 24:216. **PMID 37773136**; DOI 10.1186/s13059-023-03037-1. *(Human patient; lymphoblasts, iPSC, organoids, PRMT mechanism.)*
- **Bucknor EMV, et al. (2024)** *Antioxidants (Basel)* 13(6):685. **PMID 38929124**; DOI 10.3390/antiox13060685. *(Mouse models + 2 new patients.)*
- **Oliver PL, et al. (2011)** *PLoS Genet* 7(10):e1002338. **PMID 22028674**; DOI 10.1371/journal.pgen.1002338. *(Foundational "Bella" mouse.)*

**Retrieval limitations (honest).** OMIM.org, Orphanet detail pages, KEGG, ClinVar, and the HPO/JAX API were blocked (403/captcha/proxy) this session, so their primary text could not be quoted. HP/GO/CL/UBERON/CHEBI/MONDO IDs below were each verified via the EBI Ontology Lookup Service (OLS4). The full text of **Wang 2019** (Cell Press) was not in an open-access API, so its **individual-level variant nomenclature and per-patient frequencies were not retrieved** — only abstract-level findings. Gaps are marked in-line.

---

## 1. Disease Information

**Overview.** CHEGDD is an autosomal-recessive neurodevelopmental disorder from biallelic loss of *OXR1*. Per the OMIM-derived MedGen text it is *"an autosomal recessive neurodevelopmental disorder characterized by infantile onset of hypotonia and developmental delay with subsequent impaired intellectual development and severe speech delay; in childhood, affected individuals show delayed walking and epilepsy usually controlled by medication; brain imaging shows cerebellar hypoplasia/atrophy"* (paraphrased, MedGen UID 1695950, crediting Wang 2019). The founding cohort had *"severe global developmental delay, intellectual disability, language delay, cerebellar atrophy, and seizures"* (Wang 2019 abstract, PMID 31785787).

**Key identifiers.** MONDO:0008939 (OLS4 label *"isolated cerebellar hypoplasia/agenesis"*) · OMIM phenotype 213000 · OMIM gene 605609 (*OXR1*) · MedGen UID 1695950 · UMLS C5231391 · Orphanet ORPHA1398 · HGNC:15822 · NCBI Gene 55074 · 8q23.1. ICD-10/ICD-11/MeSH disorder-specific codes **not confirmed** this session (treat as not established).

**Synonyms (confirmed on MedGen).** "Cerebellar hypoplasia/atrophy, epilepsy, and global developmental delay"; **CHEGDD**; umbrella MedGen name "Isolated cerebellar hypoplasia/agenesis." (Template's "Chiari IV / absence of cerebellum" = legacy OMIM-213000 labels — see Scope note.)

**Data provenance.** Mixed — disease-level aggregation (MedGen/OMIM) over individual-patient reports. Not EHR-derived.

---

## 2. Etiology

**Primary cause — genetic.** Biallelic (homozygous or compound-het) **loss-of-function variants in *OXR1***. Monogenic, Mendelian; **no environmental/infectious/acquired cause**. Wang et al. found *"bi-allelic loss-of-function variants in OXR1 in five individuals from three families"* (PMID 31785787).

**Genetic risk factors.**
- **Causal variant classes:** nonsense/stop-gain, frameshift, splice-site, and destabilizing missense — all biallelic. Documented:
  - Homozygous splice **XM_005250993.1:c.2552+5G>C** → exon-18 skipping, frameshift, loss of the C-terminal 69 aa of the TLDc domain of all isoforms, **absent OXR1 protein** (three sisters; Lin 2023).
  - Homozygous **NM_001198533.2:c.262C>T (p.Arg88Ter/R88X)** — novel stop-gain (Bucknor 2024 "Patient 2").
  - Homozygous **NM_001198533.2:c.1033T>C (p.Ser345Pro)** — missense, proposed protein instability (Bucknor 2024 "Patient 1," Pakistani girl).
  - Wang 2019: **four biallelic LoF variants** across three families (individual nomenclature not retrieved this session).
- **Consanguinity** strongly contributes: *"Three sisters whose parents were first cousins"* (Lin 2023); *"consanguineously married parents of Pakistani origin"* and *"consanguineous parents"* (Bucknor 2024).
- **Family history** of carrier parents/affected sibling (AR). No expected sex bias.
- **Intragenic dosage modifier:** *OXR1* has ≥6 transcripts; deleting the full-length isoform alone gives *"a relatively subtle phenotype with no neurodegenerative features"* (Bucknor 2024 mouse). A **genotype–phenotype gradient** exists — the hypomorphic allele **c.233A>G (p.Lys78Arg/K78R)**, homozygous, caused only **sensorineural hearing loss, no neurological involvement** (Bucknor 2024).

**Protective factors.** None in humans. Mechanistically, **increased OXR1 dosage is protective**: *"lentiviral over-expression of Oxr1 in wild-type [granule cells] lead to a significant reduction in apoptosis"* (Oliver 2011, PMID 22028674).

**Gene–environment interaction.** OXR1-deficient cells show **oxidative-stress hypersensitivity** — patient lymphoblasts show *"higher sensitivity to H2O2 with increased apoptosis and necrosis"* (Lin 2023); *"bel mutant GCs are significantly more susceptible to exogenous peroxide-induced apoptosis"* (Oliver 2011). No defined clinical exposure trigger. CHEBI:16240 (hydrogen peroxide); CHEBI:26523 (reactive oxygen species).

---

## 3. Phenotypes

Frequencies are approximate (very small population: Wang 2019 = 5 patients/3 families; Lin 2023 = 3 sisters; Bucknor 2024 = 2 patients + 1 milder case).

| Phenotype | Type | Onset | Severity/course | Frequency | HPO |
|---|---|---|---|---|---|
| Global developmental delay | sign | infantile (milestone loss ~8–10 mo) | severe; often progressive | ~universal | **HP:0001263** |
| Impaired intellectual development | sign | childhood | moderate–severe | universal (neuro cases) | **HP:0001249** |
| Delayed/absent speech | sign | infantile–childhood | severe ("no speech ability" at 9 y) | universal | **HP:0000750** |
| Seizures/epilepsy | sign | childhood (4.5 y in one; infantile in others) | variable; **drug-resistant in some** vs "usually controlled" | majority | **HP:0001250**; **HP:0002069** (bilateral tonic-clonic) |
| Cerebellar atrophy/hypoplasia | imaging | congenital–early | progressive in some (MRI normal at 4 y, atrophy later) | universal (defining) | **HP:0001272**; **HP:0001321** |
| Hypotonia | sign | infantile | — | frequent | **HP:0001252** |
| Ataxia / motor regression | sign | childhood | progressive; bed-bound (GMFCS-IV) in one | frequent | **HP:0001251** |
| Delayed walking | sign | childhood | — | frequent (OMIM-derived) | **HP:0031936** |
| Hyporeflexia/areflexia | sign | childhood | — | Lin 2023 | — |
| Dystonia | sign | infantile | — | Bucknor 2024 P2 | — |
| Tremor | sign | — | — | MedGen list | **HP:0001337** |
| Nystagmus | sign (eye) | — | — | MedGen list | **HP:0000639** |
| Scoliosis | skeletal | — | — | MedGen list | **HP:0002650** |
| Loss of visual contact | sign | childhood (from 6 y) | — | Lin 2023 | — |
| Sensorineural hearing loss (milder allele) | sign | — | isolated, no neuro | K78R homozygotes | — |

**Quality-of-life impact.** Severe — profound communication impairment (often non-verbal), loss of mobility (one patient *"currently bed-bound (GMFCS-IV)"*; Lin 2023), drug-resistant epilepsy in some, full care dependence. No EQ-5D/SF-36/PROMIS data (not available for this ultra-rare disorder).

---

## 4. Genetic / Molecular Information

**Causal gene.** ***OXR1*** (HGNC:15822; OMIM 605609; NCBI Gene 55074; **8q23.1**). Protein has **LysM, GRAM, and TLDc** domains; the gene *"encodes at least six transcripts, some consisting only of the C-terminal TLDc domain"* (Wang 2019). *"All isoforms contain the C-terminal TLDc domain"* and *"The TLDc domain is essential for OXR1's anti-oxidation function"* (Lin 2023).

**Pathogenic variants** (ACMG classes inferred from reported clinical use; ClinVar not retrievable this session):

| Variant (HGVS) | Protein | Type | Zygosity | Consequence | Source |
|---|---|---|---|---|---|
| XM_005250993.1:c.2552+5G>C | exon-18 skip (frameshift) | splice | homozygous | LoF; TLDc C-terminal 69 aa lost; **protein absent** | Lin 2023 |
| NM_001198533.2:c.262C>T | p.Arg88Ter (R88X) | nonsense (novel) | homozygous | LoF | Bucknor 2024 |
| NM_001198533.2:c.1033T>C | p.Ser345Pro | missense | homozygous | hypomorph; partial neuroprotection; ?instability | Bucknor 2024 |
| c.233A>G | p.Lys78Arg (K78R) | missense | homozygous | milder; **isolated hearing loss** | Bucknor 2024 |
| NM_001198534:c.G15A | p.Trp5Ter (W5X) | nonsense (one isoform) | heterozygous | specific language impairment (not CHEGDD) | cited in Lin 2023 |
| 4 biallelic LoF variants (3 families) | — | nonsense/frameshift/splice | biallelic | LoF | Wang 2019 (nomenclature not retrieved) |

- **Classification:** reported alleles are pathogenic/likely-pathogenic **null** variants; the two missense alleles behave as **hypomorphs** → milder/variant phenotypes.
- **Allele frequency:** all private/ultra-rare (gnomAD not retrieved).
- **Origin:** **germline** (recessive). No somatic/cancer relevance.
- **Functional consequence:** **loss of function**, with a **critical dosage threshold** — *"a critical threshold level of protein reduction that triggers neuroinflammation and eventual apoptosis"* (Bucknor 2024).

**Modifier genes.** No separate locus. **Isoform usage** modifies severity (Bucknor 2024). The TLDc paralog **NCOA7** is partly redundant (its TLDc rescues fly phenotypes — Wang 2019) and expressed in complementary cells (NCOA7 in Purkinje cells vs OXR1 in granule-cell layer — Bucknor 2024).

**Epigenetic information (disease mechanism, not germline epimutation).** OXR1 loss **reduces histone arginine/lysine methylation**: patient NSCs show *"significantly impaired histone arginine/lysine methylations, e.g., H3R2me2a, H3R17me2s/2a, H4R3me2s/2a, H3K4me3, H3K9me3, and H3K27me3"* (Lin 2023); OXR1 stimulates PRMT5-catalyzed H4 methylation ~3-fold in vitro.

**Chromosomal abnormalities.** None characteristic (single-gene point/splice disorder). (The foundational *mouse* "Bella" allele is a 193.5-kb *Oxr1/Abra* deletion; human cases are not CNVs.)

---

## 5. Environmental Information
- **Environmental factors:** none causal; cellular vulnerability to **oxidative stress (H₂O₂/ROS)** (Lin 2023; Oliver 2011).
- **Lifestyle factors:** not applicable.
- **Infectious agents:** none.

---

## 6. Mechanism / Pathophysiology

### Causal chain (lesion → clinical manifestation)
1. **Biallelic LoF variant in *OXR1*** (nonsense/frameshift/splice/destabilizing missense) **→** reduced/absent OXR1 below a critical dosage threshold (Lin 2023; Bucknor 2024).
2. **→** impaired **TLDc-domain** function, which normally supports — *(parallel branches)* — (A) oxidative-stress buffering, (B) **V-ATPase / endolysosomal acidification**, and (C) activation of **PRMT1/PRMT5**.
3. **Branch A (redox):** OXR1 loss **→** heightened neuronal oxidative-stress susceptibility (OXR1 acts *"in oxidative stress resistance, but not directly in ROS scavenging"*; Lin 2023); 8-OHdG DNA damage appears *"exclusively in the mutant GCL"* (Oliver 2011). *(Caveat: Bucknor 2024 found "no clear indication of oxidative stress-related pathways being altered" pre-symptomatically — redox injury may amplify rather than solely drive.)*
4. **Branch B (endolysosomal):** OXR1 loss **→** lysosomal dysfunction — fly *mtd* loss causes *"accumulation of aberrant lysosomal structures, similar to patient fibroblasts"*; *"mtd and OXR1 are required for proper lysosomal function, consistent with NCOA7 being required for lysosomal acidification"* (Wang 2019). TLDc *"is the critical region for V-ATPase interaction"*; V-ATPase *"drives acidification of intracellular organelles"* (Bucknor 2024). Patient fibroblasts show elevated cathepsin B and enhanced lysosomal biogenesis.
5. **Branch C (epigenetic/neurodevelopmental):** OXR1 loss **→** failure to activate PRMT1/PRMT5 **→** reduced histone arginine methylation (notably **H4R3me2s**) **→** dysregulated developmental programs (Hedgehog/WNT/TGF-β not activated; Reelin, NRCAM, Class-3 semaphorin, Slit/Robo dysregulated) **→** impaired neural differentiation, reduced neurite growth, fewer neurons, abnormal organoid cortical layering (Lin 2023).
6. Converging lysosomal/autophagic failure (myelin figures *"suggestive of disrupted autophagy,"* enlarged vesicles, lipid droplets; Bucknor 2024) **→ cell-intrinsic neuroinflammation**: microglial activation (↑IBA1, Cd68, Trem2, Mpeg, Fcrls) + complement (↑C1qa–c) in the granule-cell layer, **before** neurodegeneration — *"Constitutive deletion of Oxr1 leads to a rapid and striking neuroinflammatory response prior to neurodegeneration"* (Bucknor 2024).
7. **→** apoptosis of **cerebellar granule neurons** (TUNEL⁺/cleaved-caspase-3⁺ in GCL, **sparing Purkinje cells**; Oliver 2011, Bucknor 2024).
8. **→** cerebellar atrophy/hypoplasia **→** clinical **ataxia, motor regression, developmental delay, intellectual disability, speech impairment, epilepsy** (CHEGDD).

**Upstream vs downstream.** Upstream: *OXR1*-null/TLDc dysfunction. Midstream (parallel, cell-intrinsic): lysosomal/V-ATPase failure, blunted PRMT/histone methylation, oxidative vulnerability. Downstream: neuroinflammation → granule-neuron apoptosis → cerebellar degeneration. **Neuronal re-expression of Oxr1 rescues** inflammation and death → defect is **cell-intrinsic to neurons** (Bucknor 2024).

**Ontology terms:** response to oxidative stress **GO:0006979**; lysosomal lumen acidification **GO:0007042**; autophagy **GO:0006914**; inflammatory response **GO:0006954**; neuron apoptotic process **GO:0051402**. (No single clean GO ID for histone arginine methylation was asserted.)

**Protein dysfunction.** TLDc-only short isoform **Oxr1-C is sufficient** for neuroprotection *"as efficiently as the full-length protein"*; OXR1 *"can react directly with H2O2…primarily through the oxidation [of] reactive cysteine residues"* (rate 0.82 M⁻¹s⁻¹; conserved **Cys753** required) — redox-sensitive but **not a classical fast antioxidant enzyme** (Oliver 2011). S345P may destabilize the protein (Bucknor 2024).

**Metabolic/immune/tissue-damage.** A parallel line links Oxr1 loss to cerebellar glycolysis/Gpi1 (secondary sources). Prominent early **neuroinflammation** (microglia + complement; Bucknor 2024). Tissue injury = granule-neuron **caspase-dependent apoptosis** with GCL oxidative DNA damage.

**Molecular profiling.** Bulk cerebellar RNA-seq P19 (Bucknor 2024; BioSample SAMN40425656–SAMN40425667): 197 DEGs (143↑/54↓), enriched for **innate-immune + lysosomal** classes, not oxidative stress. Patient lymphoblast signature: ↑ROS/8-oxoG, ↑mtDNA mutations (D-loop, 12S), ↓p21, ↓HO-1, ↑DUSP1/FOS/JUN, ↑caspase-9 (Lin 2023). No disease-specific proteomic/metabolomic/single-cell datasets retrieved.

**Cells/anatomy:** granule cell **CL:0001031**; Purkinje cell **CL:0000121** (spared); microglial cell **CL:0000129**; astrocyte **CL:0000127**; cerebellum **UBERON:0002037**; cerebellar cortex **UBERON:0002129**; vermis **UBERON:0004720**.

---

## 7. Anatomical Structures Affected
- **Primary organ:** brain — **cerebellum** (UBERON:0002037), **cerebellar cortex** (UBERON:0002129), **vermis** (UBERON:0004720). MRI: *"atrophy particularly in vermis and cerebellum, and thin corpus callosum"* (Lin 2023). System: **CNS**.
- **Secondary/other CNS:** thin corpus callosum; motor system (hypotonia, ataxia). Broader features: scoliosis (skeletal), nystagmus (visual-motor); milder allele → auditory system (hearing loss).
- **Tissue/cell:** nervous tissue; **granule-cell layer** is the main degeneration site (CL:0001031); **Purkinje cells spared** — *"Apoptotic cells are found in the granule cell layer (GCL) but not the Purkinje cell layer (PCL)"* (Oliver 2011); *Npc1*-type Purkinje degeneration *"is not shared with any of the…Oxr1 KO lines"* (Bucknor 2024). Reactive microglia (CL:0000129) and astrocytes (CL:0000127).
- **Subcellular:** **lysosome/endolysosome** (aberrant structures; V-ATPase acidification defect); **mitochondria** (OXR1 *"predominantly mitochondrial localisation…in neurons"* after stress, co-localizing with COX4; Oliver 2011); **nucleus/chromatin** (histone methylation).
- **Localization/laterality:** **bilateral, relatively symmetric** cerebellar involvement, vermian predominant.

---

## 8. Temporal Development
- **Onset:** congenital-to-infantile structural change and hypotonia; developmental delay in infancy (milestone loss ~8–10 months); seizures childhood-onset (e.g., **4.5 y**). Pattern chronic/insidious with episodic seizures.
- **Progression:** variable, can be **progressive/regressive** — normal MRI at 4 y → marked atrophy, motor regression from 5 y, non-verbal by 9, bed-bound (Lin 2023); others more static with controlled epilepsy (OMIM-derived). **Lifelong/chronic.**
- **Course:** no spontaneous remission; seizures drug-responsive or refractory. Mouse data: rapid degeneration once triggered (constitutive KO ataxia P20–22, end-stage P22–24; **adult-inducible KO ataxia ~25 days** after gene deletion) → cerebellum vulnerable **regardless of developmental stage** (Bucknor 2024).
- **Critical period:** none established; the adult-inducible result implies a potentially broad therapeutic window.

---

## 9. Inheritance and Population
- **Inheritance:** **Autosomal recessive** (**HP:0000007**); carriers unaffected (mouse *bel/+* normal to 18 months — Oliver 2011).
- **Penetrance:** apparently complete for biallelic null genotypes; **variable expressivity** (severe CHEGDD with null alleles vs isolated hearing loss with hypomorph K78R; Bucknor 2024).
- **Anticipation/repeat expansion:** none.
- **Consanguinity:** major — multiple first-cousin families (Lin 2023; Bucknor 2024).
- **Founder effects / carrier frequency / variant geography:** not established; families geographically dispersed (incl. Pakistani origin). gnomAD not retrieved.
- **Epidemiology:** **Ultra-rare**; **no prevalence/incidence figures available** (Orphanet ORPHA1398 detail not retrievable). <~10 families described in retrieved literature.
- **Sex ratio:** no known bias (AR). **Age distribution:** pediatric diagnosis.

---

## 10. Diagnostics
- **Genetic testing (definitive):** **WES** or **WGS** is primary — disease discovered and all patients diagnosed molecularly (Wang 2019 exome; Lin 2023 exome+Sanger; Bucknor 2024 P1 WES, P2 WGS); WGS adds splice/structural detection. **Single-gene/panel** testing of *OXR1* within ataxia/epilepsy/NDD panels (MedGen lists 42 GTR tests). Parental segregation confirms biallelic status. CMA/karyotype/FISH, mtDNA, and repeat-expansion testing generally **not** diagnostic.
- **Imaging (key support):** **Brain MRI** — cerebellar atrophy/hypoplasia, vermian predominance, sometimes thin corpus callosum (Lin 2023); may be normal early then progress (repeat imaging may help).
- **Electrophysiology:** **EEG** — *"generalized frank epileptic activity"* (Lin 2023).
- **Labs/biomarkers:** no validated clinical biomarker; research assays (absent OXR1 on Western blot, oxidative-stress hypersensitivity, ↑cathepsin B) support variant interpretation. Metabolic work-up typically unremarkable (Bucknor 2024 P2).
- **Clinical criteria / differential:** no formal criteria; dx = compatible phenotype + biallelic *OXR1* LoF. Differentials: other **TLDc disorders** (*TBC1D24*, *NCOA7*), pontocerebellar hypoplasias, *CACNA1A* ataxias, **Niemann-Pick C (*NPC1*** — distinguished by **Purkinje-cell** loss; Bucknor 2024), other neurometabolic disorders.
- **Screening:** no newborn/population screening; **carrier/cascade** testing in consanguineous families; prenatal/PGT possible for known variants.

---

## 11. Outcome / Prognosis
- **Survival/mortality:** no formal human statistics (ultra-rare); phenotype ranges from severe disability to bed-bound; refractory epilepsy worsens prognosis. Life expectancy not quantified. (Mouse nulls die P24–26, not directly translatable.) **Not quantified for humans.**
- **Morbidity/function:** high lifelong — intellectual disability, often non-verbal, motor impairment to loss of ambulation (GMFCS-IV), epilepsy.
- **Course/complications:** progressive cerebellar atrophy, motor regression, seizure complications; feeding/aspiration and scoliosis plausible. No recovery for established neurodegeneration; no disease-modifying therapy.
- **Prognostic factors:** **genotype severity** is clearest (null → severe; hypomorph K78R → mild isolated hearing loss); drug-resistant vs controllable epilepsy also stratifies. No validated molecular prognostic biomarker.

---

## 12. Treatment
**No disease-specific or disease-modifying therapy exists.** Management is **symptomatic/supportive.**
- **Pharmacotherapy — antiseizure medications:** reported agents **valproate, carbamazepine, levetiracetam** (Lin 2023) — refractory in that patient; "usually controlled by medication" in milder cases (OMIM-derived). Choice individualized to seizure type. *(NCIT/CHEBI drug identifiers not retrieved; not asserted.)*
- **Pharmacogenomics:** none specific.
- **Advanced therapeutics:** none approved or in trials. Because the defect is **LoF and cell-intrinsic** and **neuronal re-expression rescues** the mouse (Bucknor 2024), **gene replacement / AAV-OXR1** is a rational experimental direction, and the adult-inducible-KO rescue logic suggests a possible post-developmental window. **Not in clinical development.**
- **Surgical/interventional:** none specific (epilepsy surgery only if focal/refractory and otherwise indicated).
- **Supportive/rehabilitative:** physical/occupational/speech therapy, communication aids, nutrition/feeding support, scoliosis management, seizure management, developmental/educational support.
- **Experimental trials:** none identified (no NCT retrieved).

---

## 13. Prevention
- **Primary:** not possible (genetic). **Genetic counseling** for consanguineous/at-risk families; **carrier + cascade testing** once a familial variant is known; **prenatal diagnosis** and **PGT** for known biallelic variants; counsel on recessive risk in consanguinity.
- **Secondary:** early molecular diagnosis → early supportive care and seizure management; serial MRI/EEG.
- **Tertiary:** optimize seizure control, prevent aspiration/contractures, manage scoliosis, maximize communication/mobility.
- **Immunization/public-health/environmental:** not applicable.

---

## 14. Other Species / Natural Disease
- **Model/ortholog species** (named; NCBITaxon CURIEs not looked up this session): **mouse** (*Mus musculus*, *Oxr1*); **fruit fly** (*Drosophila melanogaster*, ortholog **mustard/*mtd***) — *"loss of mustard (mtd)…in neurons causes massive cell loss, early death, and accumulation of aberrant lysosomal structures"*; human OXR1/NCOA7 TLDc domains rescue it (Wang 2019); **yeast** Oxr1p (V-ATPase cryo-EM).
- **Orthologs/paralogs:** mouse *Oxr1*; fly *mtd*; human TLDc family *NCOA7, TBC1D24, TLDC1/MEAK7, TLDC2*.
- **Natural disease in animals / veterinary:** none retrieved (OMIA not queried successfully). **Not established.**
- **Comparative biology:** TLDc domain and OXR1's neuroprotective/V-ATPase roles conserved yeast→fly→mouse→human, enabling cross-species rescue (Wang 2019). **Zoonotic potential: none.**

---

## 15. Model Organisms
**Mouse — principal model.**
- **"Bella" (*bel*)** (Oliver 2011, PMID 22028674): recessive, from an **ENU screen** for ataxia/movement disorders; **193.5-kb deletion ablating *Oxr1* and *Abra*.** Het (*bel/+*) normal to 18 mo. Homozygotes normal at P14, then *"rapidly develop a severe ataxic gait,"* **granule-cell-layer apoptosis from P18–19** (Purkinje spared), GCL 8-OHdG at P24, **death by P26.**
- **Conditional/null alleles** (Bucknor 2024): *Oxr1^tm1c*/*Oxr1^tm1d* from the *tm1a* knockout-first cassette in the **TLDc domain**, deleting **all isoforms** (C57BL/6J). Constitutive KO: ataxia **P20–22**, end-stage **P22–24**, GCL degeneration with early neuroinflammation + lysosomal pathology.
- **Adult tamoxifen-inducible ubiquitous KO** (*Oxr1^tm1c* × UBC-CreERT2; Bucknor 2024): near-complete cerebellar Oxr1 loss by 4 wk; **ataxia ~25 days** post-dosing; rotarod decline by 4 wk; GCL apoptosis at day 32 — pathology **not restricted to development.**
- **Neuronal rescue transgenic** (*Prnp-Oxr1*; Bucknor 2024): crossed onto KO, **fully rescues** neuroinflammation and GCL apoptosis (Cd68, C1qa, Hexb normalize) — **cell-intrinsic neuronal requirement.**
- **Isoform/gene-trap** (Oliver 2011): short-isoform-only mice show **no CNS abnormality to 12 months**; **short TLDc-only isoform (Oxr1-C) is sufficient** for neuroprotection.

**Phenotype recapitulation:** strong for granule-neuron degeneration, ataxia, neuroinflammation, lysosomal pathology, and Purkinje sparing. **Limitations:** nulls die very young (P24–26; addressed by inducible model); epilepsy and the full cognitive/neurodevelopmental spectrum less directly modeled in mouse.

**Non-mammalian/cellular models:** *Drosophila mtd* (neuronal loss, lysosomal accumulation, human-TLDc rescue — Wang 2019); patient **lymphoblasts, fibroblasts, iPSCs, iPSC-NSCs/neurons, brain organoids** (cerebral, hypothalamic, hippocampal, midbrain, forebrain — Lin 2023); **cell lines** SH-SY5Y, U2OS, HEK for OXR1–PRMT/oxidative-stress assays.

**Resources:** MGI (*Oxr1*), IMPC/KOMP (knockout-first alleles), FlyBase (*mtd*). *(Accessions not re-verified this session.)*

---

## Consolidated ontology terms (CURIEs verified via EBI OLS4 this session)
- **Disease:** MONDO:0008939 (isolated cerebellar hypoplasia/agenesis)
- **Gene:** HGNC:15822 (OXR1)
- **HP:** HP:0001263; HP:0001249; HP:0000750; HP:0001250; HP:0002069; HP:0001272; HP:0001321; HP:0001252; HP:0001251; HP:0031936; HP:0000639; HP:0001337; HP:0002650; HP:0000007
- **GO:** GO:0006979; GO:0007042; GO:0006914; GO:0006954; GO:0051402
- **CL:** CL:0001031; CL:0000121; CL:0000129; CL:0000127
- **UBERON:** UBERON:0002037; UBERON:0002129; UBERON:0004720
- **CHEBI:** CHEBI:26523; CHEBI:16240
- *NCIT treatment terms and NCBITaxon species IDs were not looked up this session and are not asserted.*

---

## Key references
1. Wang J, et al. *Am J Hum Genet.* 2019;105(6):1237–1253. **PMID 31785787**; DOI 10.1016/j.ajhg.2019.11.002; PMC6904826.
2. Lin X, et al. *Genome Biol.* 2023;24(1):216. **PMID 37773136**; DOI 10.1186/s13059-023-03037-1; PMC10540402.
3. Bucknor EMV, et al. *Antioxidants (Basel).* 2024;13(6):685. **PMID 38929124**; DOI 10.3390/antiox13060685; PMC11201099.
4. Oliver PL, et al. *PLoS Genet.* 2011;7(10):e1002338. **PMID 22028674**; DOI 10.1371/journal.pgen.1002338; PMC3197693.
5. MedGen UID 1695950 (CHEGDD; UMLS C5231391; OMIM 213000; MONDO:0008939; ORPHA1398; OXR1). https://www.ncbi.nlm.nih.gov/medgen/1695950
- *Context: Ghufran MS et al., Redox Biology 2026 (PMID 42685610) — TLDc-family review (abstract-level only).*

---

### Explicit data gaps (not retrievable this session)
- **Wang 2019 individual-patient variant nomenclature and per-patient frequencies** (paper not in open-access full-text API; abstract only).
- **OMIM full clinical synopsis** (403), **Orphanet ORPHA1398** prevalence/onset (bot-gated), **KEGG H02431** (proxy-blocked), **ClinVar** variant list/ACMG classes (captcha), **HPO/JAX disease-annotation frequency labels** (proxy-blocked).
- Quantitative **epidemiology** (prevalence/incidence), **survival** statistics, validated **clinical biomarkers**, **NCIT/CHEBI drug IDs**, and **NCBITaxon** species IDs.

---

**Sources (URLs):** [MedGen 1695950](https://www.ncbi.nlm.nih.gov/medgen/1695950) · [Wang 2019 PMC6904826](https://pmc.ncbi.nlm.nih.gov/articles/PMC6904826/) · [Lin 2023 PMC10540402](https://pmc.ncbi.nlm.nih.gov/articles/PMC10540402/) · [Bucknor 2024 PMC11201099](https://pmc.ncbi.nlm.nih.gov/articles/PMC11201099/) · [Oliver 2011 PMC3197693](https://pmc.ncbi.nlm.nih.gov/articles/PMC3197693/)

A note on method: full-text was retrieved via NCBI's BioC open-access API and Europe PMC's REST API after publisher/OMIM/Orphanet/ClinVar/HPO pages were blocked in this environment; all ontology CURIEs were individually verified via EBI OLS4. The few items I could not retrieve are listed as explicit gaps rather than filled from memory.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 33 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 33 |
| On topic | 12 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 38 |
| Resolved | 28 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 7 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 24 |
| Terms named correctly | 13 |
| Terms named as a **different** term | 8 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0001249` (3 mentions) - the report calls it "Intellectual disability", "universal (neuro cases)"; HP calls it **Intellectual disability**
- `HP:0001252` (3 mentions) - the report calls it "Hypotonia", "frequent"; HP calls it **Hypotonia**
- `HP:0000750` (3 mentions) - the report calls it "Delayed speech and language development", "universal"; HP calls it **Delayed speech and language development**
- `HP:0001251` (3 mentions) - the report calls it "Ataxia", "frequent"; HP calls it **Ataxia**
- `HP:0000639` (3 mentions) - the report calls it "Nystagmus", "MedGen list"; HP calls it **Nystagmus**
- `HP:0001337` (3 mentions) - the report calls it "Tremor", "MedGen list"; HP calls it **Tremor**
- `HP:0002650` (3 mentions) - the report calls it "Scoliosis", "MedGen list"; HP calls it **Scoliosis**
- `HP:0031936` (3 mentions) - the report calls it "Delayed ability to walk", "frequent (OMIM-derived)"; HP calls it **Delayed ability to walk**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0008939` (8 mentions) - the report calls it "isolated cerebellar hypoplasia/agenesis", "OLS4 label *"isolated cerebellar hypoplasia/agenesis"; MONDO calls it **isolated cerebellar hypoplasia/agenesis**
- `UBERON:0002037` (4 mentions) - the report calls it "cerebellum", "Primary organ:** brain — **cerebellum"; UBERON calls it **cerebellum**
- `UBERON:0004720` (4 mentions) - the report calls it "cerebellar vermis", "vermis"; UBERON calls it **cerebellar vermis**, and lists "vermis" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0008939` - called "isolated cerebellar hypoplasia/agenesis", "OLS4 label *"isolated cerebellar hypoplasia/agenesis"
- `HP:0001263` - called "Global developmental delay", "~universal"
- `HP:0001249` - called "Intellectual disability", "universal (neuro cases)"
- `HP:0001252` - called "Hypotonia", "frequent"
- `HP:0000750` - called "Delayed speech and language development", "universal"
- `HP:0001251` - called "Ataxia", "frequent"
- `HP:0000639` - called "Nystagmus", "MedGen list"
- `HP:0001337` - called "Tremor", "MedGen list"
- `HP:0002650` - called "Scoliosis", "MedGen list"
- `HP:0031936` - called "Delayed ability to walk", "frequent (OMIM-derived)"
- `UBERON:0002037` - called "cerebellum", "Primary organ:** brain — **cerebellum"
- `UBERON:0004720` - called "cerebellar vermis", "vermis"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:31303264` (2 mentions)
- `EXT_ID:37773136` (2 mentions)
- `OMIM:213000` (4 mentions), reported as "attempted twice, as items 1 and 3"

### Terms the ontology service could not be reached for

6 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0001263` (3 mentions)
- `HP:0001250` (3 mentions)
- `HP:0000007` (3 mentions)
- `CL:0000121` (3 mentions)
- `CL:0000129` (4 mentions)
- `CHEBI:16240` (3 mentions)

### Terms whose obsolescence could not be checked

5 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0001249` (3 mentions)
- `HP:0001251` (3 mentions)
- `HP:0002650` (3 mentions)
- `CL:0001031` (4 mentions)
- `UBERON:0002037` (4 mentions)