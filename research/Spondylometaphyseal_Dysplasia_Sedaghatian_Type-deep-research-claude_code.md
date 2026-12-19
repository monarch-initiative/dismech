---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T00:38:52.999101'
end_time: '2026-12-04T00:42:14.004631'
duration_seconds: 201.01
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Spondylometaphyseal Dysplasia, Sedaghatian Type
  mondo_id: MONDO:0009593
  category: Mendelian
  causal_genes: GPX4
  omim_id: OMIM:250220
  synonyms: SSMD; SMDS; Sedaghatian-type spondylometaphyseal dysplasia; Lethal metaphyseal
    chondrodysplasia, Sedaghatian type; GPX4-related spondylometaphyseal dysplasia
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
  web_search_requests: 9
  num_turns: 12
  total_cost_usd: 0.8048191250000001
  session_id: fd47f265-8621-44d7-8e29-027116673b10
  stop_reason: end_turn
  tool_calls: 14
  retrieval_calls: 14
  assistant_text_blocks: 1
citation_count: 17
reference_validation:
  total_references: 23
  verified: 22
  not_found: 0
  unverifiable: 1
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 6
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:34688299
  - PMC:PMC8542321
  - PMID:40325618
  relevance_assessed: 22
  on_topic: 8
  off_topic: 3
  off_topic_references:
  - PMID:1501958
  - PMID:12687672
  - PMID:16892303
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 65
  verified: 61
  not_found: 1
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.016
  labels_checked: 12
  labels_matching: 0
  labels_mismatched: 10
  mislabelled_terms:
  - term_id: MONDO:0009593
    reported_labels:
    - given in the request
    ontology_label: spondylometaphyseal dysplasia, Sedaghatian type
  - term_id: HP:0000926
    reported_labels:
    - Core
    ontology_label: Platyspondyly
  - term_id: HP:0002079
    reported_labels:
    - Core (OMIM)
    ontology_label: Hypoplasia of the corpus callosum
  - term_id: HP:0001321
    reported_labels:
    - Core (OMIM)
    ontology_label: Cerebellar hypoplasia
  - term_id: HP:0008568
    reported_labels:
    - verify
    ontology_label: Vestibular areflexia
  - term_id: HP:0002650
    reported_labels:
    - Survivors
    ontology_label: Scoliosis
  - term_id: HP:0001276
    reported_labels:
    - Survivors
    ontology_label: Hypertonia
  - term_id: CL:0000138
    reported_labels:
    - inferred
    ontology_label: chondrocyte
  - term_id: CL:0000121
    reported_labels:
    - mouse evidence for cerebellar neuron loss
    ontology_label: Purkinje cell
  - term_id: CL:0000746
    reported_labels:
    - inferred
    ontology_label: cardiac muscle cell
  labels_variant: 2
  unresolved_terms:
  - HP:0008790
  unresolvable_prefixes:
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Spondylometaphyseal Dysplasia, Sedaghatian Type
- **MONDO ID:** MONDO:0009593 (if available)
- **Causal gene(s):** GPX4
- **OMIM:** OMIM:250220
- **Synonyms:** SSMD; SMDS; Sedaghatian-type spondylometaphyseal dysplasia; Lethal metaphyseal chondrodysplasia, Sedaghatian type; GPX4-related spondylometaphyseal dysplasia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Spondylometaphyseal Dysplasia, Sedaghatian Type** covering all of the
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

I've collected enough sources and am writing the report now.

# Spondylometaphyseal Dysplasia, Sedaghatian Type (SSMD; MONDO:0009593; OMIM #250220): Research Report

**Scope.** This report covers the GPX4-associated disease with MONDO:0009593 and OMIM #250220. The causal gene is **GPX4** (glutathione peroxidase 4, a selenoprotein). Most PubMed and journal pages blocked automated fetching in this session. Claims therefore rest on: search-result abstracts and excerpts; a partial full-text read of the 2021 *Orphanet J Rare Dis* roadmap review (PMID 34688299); and listings from Orphanet, NORD and MedGen. Where a fact could not be retrieved, the section says so. The case-report PMIDs listed in §1 came from the reference list of PMID 34688299, as passed on by a summarizing fetch agent; I did not open them individually.

---

## 1. Disease Information

**Overview.** SSMD is an ultra-rare autosomal recessive skeletal dysplasia. It is usually lethal in newborns.
- The 2021 review describes "a shared pattern of skeletal anomalies, central nervous system malformations, hypotonia, cardiac arrhythmias, and early mortality due to respiratory failure" ([Cheff et al. 2021, PMID 34688299](https://pmc.ncbi.nlm.nih.gov/articles/PMC8542321/)).
- The abstract states: "Extremely rare progressive diseases like Sedaghatian-type Spondylometaphyseal Dysplasia (SSMD) can be neonatally lethal" (PMID 34688299).
- NORD/GARD calls it a neonatal lethal form of spondylometaphyseal dysplasia ([NORD](https://rarediseases.org/mondo-disease/spondylometaphyseal-dysplasia-sedaghatian-type/)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0009593 (given in the request) |
| OMIM | #250220 ([MedGen 340816](https://https.ncbi.nlm.nih.gov/medgen/340816)) |
| Orphanet | ORPHA:93317 ([PhenoDis mirror of Orphanet data](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7282); [Rare Hematology News](https://rarehematologynews.com/?p=5621)) |
| MedGen | 340816 |
| ICD-10 / ICD-11 / MeSH | Not retrieved in this session. These were not verified; check Orphanet, which generally maps rare skeletal dysplasias to ICD-10 Q77.x. |

**Synonyms.** SSMD; SMDS; Sedaghatian-type spondylometaphyseal dysplasia; lethal metaphyseal chondrodysplasia, Sedaghatian type; GPX4-related spondylometaphyseal dysplasia. Advocacy literature also uses the broader umbrella term "GPX4-related disorders" (PMID 34688299).

**Source of evidence.** Everything here comes from aggregated case reports and small case series. There are no registries or EHR cohorts. The literature includes:
- **Original description:** Sedaghatian 1980 (PMID 7211944).
- **Clinical case reports:** Opitz 1987 (PMID 3565474), Campbell 1992 (PMID 1501958), Peeden 1992 (PMID 1481828), Elçioglu & Hall 1998 (PMID 9556300), Kerr 2000 (PMID 10955475), Koutouby 2000 (PMID 10678656), Foulds 2003 (PMID 12687672), English 2006 (PMID 16892303), Mahendran 2007 (PMID 18097914), Aygun 2012 (PMID 22529034).
- **Molecular reports:** Smith 2014 (PMID 24706940) and Fedida 2020 (PMID 32827718).

---

## 2. Etiology

**Causal factors.** SSMD is caused by biallelic loss-of-function variants in GPX4, which is inherited in an autosomal recessive pattern.
- Smith et al. 2014 sequenced the exomes of a child and her parents and found two rare GPX4 variants. A second family carried a truncating variant. The study concluded that the truncating GPX4 variants in two families support "the pathogenic role of mutated GPX4 in this very rare disease" ([PMID 24706940](https://pubmed.ncbi.nlm.nih.gov/24706940/); [JMG blog summary](https://blogs.bmj.com/jmg/2014/04/04/mutations-in-the-enzyme-glutathione-peroxidase-4-cause-sedaghatian-type-spondylometaphyseal-dysplasia/)).
- The 2021 review states that "no cases of SSMD have been reported with sequencing data that are not caused by homozygous mutations" in GPX4. Compound heterozygotes are in fact documented (Smith 2014; individual 22 in Cheff 2021), so this statement should be read as "biallelic."

**Genetic risk factors.**
- Being an offspring of two heterozygous carriers.
- Parental consanguinity, which is implied by the many homozygous genotypes, such as the sibling pair in Fedida 2020 and the three R152H homozygotes.
- No susceptibility loci or GWAS signals exist.

**Environmental risk factors.** None are known. The disease is monogenic.

**Protective factors.** No genetic modifiers or protective variants are known. Selenium status is a plausible modifier, because GPX4 is a selenoprotein. Selenium rescued R152H activity in vitro ([Liu et al. 2022, PMID 34931062](https://www.nature.com/articles/s41589-021-00915-2)), but there is no human protective evidence.

**Gene–environment interaction.** None has been demonstrated in humans. Mechanistically, the phenotype should depend on the cellular balance of oxidizable polyunsaturated fatty acid (PUFA) phospholipids, iron, and antioxidants such as vitamin E. This is inferred from ferroptosis biology, below.

---

## 3. Phenotypes

The review of 21 published cases plus 4 unpublished individuals (PMID 34688299) does not tabulate frequencies, and its Table 1 could not be parsed reliably. The frequencies below are qualitative. "Core" means the feature is listed in the OMIM/MedGen definition or the review's summary of features.

| Phenotype | Type | Onset | Frequency (qualitative) | Suggested HPO |
|---|---|---|---|---|
| Metaphyseal cupping/flaring and irregularity | Radiological sign | Congenital | Core | HP:0003021 Metaphyseal widening; HP:0003025 Metaphyseal irregularity |
| Platyspondyly | Radiological sign | Congenital | Core | HP:0000926 |
| Rhizomelic limb shortening | Physical | Congenital | Core | HP:0008905 Rhizomelia |
| Flared iliac wings; lacy iliac crests | Radiological sign | Congenital | Core | HP:0002869 Flared iliac wings; HP:0008790 Lacy iliac crest (verify term ID) |
| Short stature / short limbs | Physical | Congenital | Core | HP:0004322; HP:0009826 |
| Cardiac arrhythmia, conduction defects, complete heart block; structural anomalies | Clinical sign | Neonatal | Frequent ([MedGen](https://https.ncbi.nlm.nih.gov/medgen/340816)) | HP:0011675 Arrhythmia; HP:0001709 Third degree AV block |
| Hypogenesis of corpus callosum | CNS malformation | Congenital | Core (OMIM) | HP:0002079 |
| Cerebellar hypoplasia | CNS malformation | Congenital | Core (OMIM) | HP:0001321 |
| Simplified gyral/sulcal pattern | CNS malformation | Congenital | Reported | HP:0009879 Simplified gyral pattern |
| Hypotonia (severe) | Neurological sign | Neonatal | Core | HP:0001252; HP:0001319 Neonatal hypotonia |
| Respiratory distress/failure | Clinical | Neonatal | Main cause of death | HP:0002098; HP:0002878 Respiratory failure |
| Seizures (intractable in oldest survivor, from age 3) | Neurological | Childhood | Survivors | HP:0001250; HP:0002133 |
| Global developmental delay (profound; unable to sit or walk) | Neurodevelopmental | Infancy | All survivors | HP:0001263; HP:0012736 |
| Auditory neuropathy | Sensory | Infancy | Survivors | HP:0008568 (verify) |
| Cortical visual impairment; optic nerve hypoplasia | Sensory | Infancy | Survivors | HP:0100704; HP:0000609 |
| Scoliosis | Skeletal | Childhood | Survivors | HP:0002650 |
| Hypertonia (later) | Neurological | Childhood | Survivors | HP:0001276 |
| Dysphagia / feeding difficulties | Clinical | Infancy | Survivors | HP:0002015; HP:0011968 |

Sources: [Cheff et al. 2021 (PMID 34688299)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8542321/) and MedGen/OMIM.

**Severity and progression.**
- Typically very severe, with early lethality.
- In survivors the disease is described as progressive. Hypotonia evolves into hypertonia, and epilepsy develops later.

**Quality-of-life impact.** No formal QoL instruments (EQ-5D, SF-36) have been applied. Survivors "cannot sit or walk, have persistent feeding difficulties," and are at high risk of premature death from cardiovascular, cerebrovascular, neuromuscular or renal complications (PMID 34688299). Every domain is affected, and care needs are total.

---

## 4. Genetic / Molecular Information

**Causal gene.** GPX4 (HGNC:4556; OMIM *138322; chromosome 19p13.3). The HGNC and OMIM gene IDs are given from standard nomenclature and were not re-retrieved here.
- GPX4 is a selenocysteine-containing phospholipid hydroperoxide glutathione peroxidase.
- The review figure numbers the catalytic selenocysteine as Sec46 in the mature or cytosolic numbering. The text also cites position 73 of 197, which reflects a different isoform numbering (PMID 34688299). In mice, the catalytic residue is U46 (Sec46).

**Reported pathogenic variants** (from Cheff 2021, Table 2, and primary reports)

| Variant | Type | Zygosity | Effect | Source |
|---|---|---|---|---|
| c.587+5G>A | Splice (donor region) | Compound heterozygous (maternal) | Removes part of exon 4, then frameshift and truncation | Smith 2014, PMID 24706940 |
| c.588-8_588-4del | Splice (acceptor region), de novo | Compound heterozygous | Exon 5 skipping, then frameshift; listed in ClinVar ([RCV000128832](https://ncbi.nlm.nih.gov/clinvar/RCV000128832)) | Smith 2014 |
| c.381C>A p.(Tyr127*) | Nonsense | Both parents heterozygous; child's DNA was not available | Truncation | Smith 2014 |
| c.153_160del p.(His52fs*1) | Frameshift | Homozygous in 2 siblings | Truncation; both siblings died as neonates | Fedida 2020, PMID 32827718 |
| c.441dup p.(Gly148Argfs) + c.413C>G p.(Pro138Arg) | Frameshift + missense | Compound heterozygous | LoF + hypomorph (inferred) | Cheff 2021 |
| c.647G>A p.(Arg152His) (NM_001039848.2) | Missense | Homozygous in 3 patients, all survivors | Hypomorph | Cheff 2021; Liu 2022 |

**ACMG classification.** ClinVar lists at least c.588-8_588-4del (RCV000128832) and another record (RCV001844185). Their individual ACMG assertions were not retrieved.

**Allele frequencies.** gnomAD frequencies were not retrieved. These variants are expected to be ultra-rare or absent.

**Germline vs somatic.** All causal variants are germline. One (c.588-8_588-4del) arose de novo (Smith 2014).

**Functional consequence.** Loss of function.
- Truncating alleles are expected to be null. The finding of survivors homozygous for R152H suggests a genotype–phenotype gradient: biallelic null alleles cause neonatal death, while hypomorphic missense alleles allow survival with a progressive neurological disease. This gradient is inferred from small numbers.
- **R152H, view 1 (Liu et al. 2022, PMID 34931062).** Structural and fibroblast studies showed that the substitution destabilizes a loop near the active site and causes "a substantial loss of enzymatic function," while the variant protein "resists degradation" ([Nature Chem Biol](https://www.nature.com/articles/s41589-021-00915-2)).
- **R152H, view 2 (Lorenz, Wahida, Conrad et al., *Cell* 2025, PMID 41349546).** R152H disrupts a "fin-loop-like" structure that anchors GPX4 into the membrane, leaving catalytic activity largely intact. This impairs neuroprotection from ferroptosis ([PubMed 41349546](https://pubmed.ncbi.nlm.nih.gov/41349546/); [TUM press release, 5 Dec 2025](https://www.tum.de/en/news-and-events/all-news/press-releases/details/defective-enzyme-causes-nerve-cells-to-die)).
- The two views partly disagree on whether R152H mainly reduces intrinsic activity or mainly disrupts membrane engagement. A knowledge-base entry should record both.

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported. No CNVs or deletions of 19p13.3 have been reported as causing SSMD.

---

## 5. Environmental Information

There are no known environmental, lifestyle or infectious causes, so this section does not apply. The only nutritional factor with mechanistic relevance is selenium, a cofactor for GPX4 synthesis (in vitro evidence only, PMID 34931062).

---

## 6. Mechanism / Pathophysiology

**Causal chain**

1. Biallelic GPX4 variants, either truncating/splice-null or hypomorphic missense such as R152H, **lead to** loss or severe reduction of GPX4 function. This is demonstrated in vitro by the splicing assays in PMID 24706940 and the fibroblast and enzyme studies in PMID 34931062.
2. Loss of GPX4 **results in** failure to reduce phospholipid hydroperoxides to the corresponding alcohols. Normally this reaction uses glutathione (GSH) as reductant (PMID 34688299). This is established biochemistry.
3. The result is **accumulation of lipid peroxides in membranes**. "Loss of GPX4 results in higher peroxidation levels of lipids in the cell membrane, triggering ferroptosis" (PMID 34688299).
4. Lipid peroxidation **leads to ferroptosis**, an iron-dependent, non-apoptotic regulated cell death. This is demonstrated in cells and mice, including patient iPSC-derived neurons and organoids (PMID 41349546).
5. The process then branches by tissue:
   - **5a. Growth-plate chondrocytes and skeleton:** cell loss or dysfunction in chondrocytes **leads to** disordered endochondral ossification, which causes metaphyseal and vertebral dysplasia. This step is *inferred*. I retrieved no chondrocyte histopathology or chondrocyte-specific mouse data.
   - **5b. Neurons in cortex and cerebellum:** ferroptotic neuronal loss and neuroinflammation **lead to** CNS malformations, progressive neurodegeneration, seizures and developmental delay. In mice, neuron-specific R152H expression or lifespan Gpx4 deletion caused loss of cortical and cerebellar neurons with progressive neuroinflammation (PMID 41349546). This is demonstrated in mouse and iPSC models.
   - **5c. Heart:** cardiomyocyte or conduction-system injury **leads to** arrhythmia and heart block. This is *inferred*; the supporting point is that conditional Gpx4 knockout in mouse heart causes embryonic death (per search excerpt of mouse literature).
   - **5d. Respiratory failure,** which likely combines a small thorax, hypotonia and CNS dysfunction, **results in** neonatal death. This combination is inferred.
6. The severity gradient follows residual GPX4 function: null/null genotypes cause neonatal lethality, while hypomorphic missense genotypes cause survival with progressive neurodevelopmental disease. This is inferred.

**Mechanism checklist**

- **Pathways:** glutathione metabolism and selenocompound metabolism (KEGG); the ferroptosis pathway (KEGG hsa04216); Reactome "Detoxification of reactive oxygen species."
- **Cellular processes and GO terms:**
  - GO:0097707 ferroptosis
  - GO:0006979 response to oxidative stress
  - GO:0051258 / lipid oxidation (GO:0034440)
  - GO:0006749 glutathione metabolic process
  - GO:0001503 ossification / GO:0003413 chondrocyte differentiation involved in endochondral bone morphogenesis (inferred)
  - GO:0007420 brain development
  - GO:0070301 cellular response to hydrogen peroxide
- **Molecular function:** GO:0047066 phospholipid-hydroperoxide glutathione peroxidase activity; GO:0004602 glutathione peroxidase activity.
- **Protein dysfunction:**
  - Truncation, leading to absence of protein (nonsense-mediated decay is likely).
  - R152H: active-site loop destabilization (PMID 34931062) or disruption of the membrane-anchoring fin loop (PMID 41349546), with altered degradation.
- **Metabolic and biochemical:** accumulation of oxidized PUFA-containing phospholipids. The likely species are arachidonoyl/adrenoyl-phosphatidylethanolamine hydroperoxides; this is inferred from ferroptosis literature and was not measured in patients here. Relevant CHEBI entities: selenocysteine (CHEBI:16633), glutathione (CHEBI:16856), phospholipid hydroperoxides, α-tocopherol (CHEBI:18145), selenium (CHEBI:27568).
- **Immune involvement:** progressive neuroinflammation in mouse brain (PMID 41349546). No systemic immune phenotype is reported.
- **Molecular profiling:** neuroproteomics of affected mouse brains showed Alzheimer's-like protein signatures (PMID 41349546). No patient transcriptomic, metabolomic or lipidomic datasets were found.
- **Cell types (CL):**
  - Chondrocyte CL:0000138 (inferred)
  - Cortical neuron CL:0010012
  - Cerebellar neurons, e.g. Purkinje cell CL:0000121 (mouse evidence for cerebellar neuron loss)
  - Cardiac muscle cell CL:0000746 (inferred)
  - Fibroblast CL:0000057 and lymphoblast (patient-derived research cells)

---

## 7. Anatomical Structures Affected

- **Primary organs:**
  - Skeleton: vertebrae (UBERON:0002412), metaphyses of long bones (UBERON:0001437 epiphysis/metaphysis region; verify), growth plate (UBERON:0002516 epiphyseal plate), ilium (UBERON:0001273).
  - Brain: corpus callosum (UBERON:0002336), cerebellum (UBERON:0002037), cerebral cortex (UBERON:0000956).
  - Heart and its conduction system (UBERON:0000948; UBERON:0002350).
- **Secondary organs:** lungs and respiratory system (respiratory failure), optic nerve (UBERON:0000941), auditory pathway, and kidney (listed among causes of premature death in survivors).
- **Subcellular:** GPX4 exists in cytosolic, mitochondrial and nuclear isoforms. Relevant GO cellular components are cytosol (GO:0005829), mitochondrion (GO:0005739) and plasma/cellular membrane (GO:0016020). Membrane association is central to the R152H mechanism (PMID 41349546).
- **Lateralization:** bilateral and symmetric (systemic skeletal dysplasia).

---

## 8. Temporal Development

- **Onset:** congenital/prenatal. Orphanet lists neonatal/infancy onset ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7282)).
- **Course in classic cases:** death in the first days to weeks. The original Sedaghatian brothers died in the first week (PMID 34688299). Respiratory distress is the main cause, and "the majority of patients die in the first few days after birth" (search excerpt of review literature).
- **Course in survivors:** progressive. Hypotonia evolves into hypertonia, and intractable seizures began at age 3 in the oldest child. Of four living children (median age 31 months at writing), one has since died (PMID 34688299).
- **Remission:** none reported.
- **Critical periods:** the prenatal and neonatal window, and early childhood neurodegeneration. In theory, the early-childhood period is the window for ferroptosis-inhibitor therapy (mouse evidence, PMID 41349546).

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (OMIM; Orphanet; Fedida 2020, where parents were heterozygous carriers).
- **Prevalence:** fewer than 1 in 1,000,000. Orphanet lists it as a case count; the mirrored entry reads "Prevalence: 9 cases [Orphanet]" ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7282)). The 2021 review counted 21 published cases plus 4 unpublished individuals (PMID 34688299).
- **Incidence and carrier frequency:** not available.
- **Penetrance and expressivity:** penetrance appears complete for biallelic null genotypes. Expressivity is variable and depends on genotype: null genotypes are lethal, while R152H allows survival.
- **Anticipation and mosaicism:** none reported. One de novo allele has been described (Smith 2014), which has implications for recurrence-risk counseling.
- **Founder effects:** the recurrent homozygous R152H in three patients raises the question of a founder allele, but the ancestry was not retrieved.
- **Consanguinity:** likely relevant given the homozygous genotypes; specific pedigrees were not verified.
- **Sex ratio:** both sexes are affected. Among individuals 18–25 in Table 2 there are 5 males and 3 females, consistent with autosomal recessive inheritance.
- **Geographic distribution:** reported worldwide (Iran in the original report, Europe, North America and Israel). This is inferred from the authors' affiliations and has not been quantified.

---

## 10. Diagnostics

- **Imaging:**
  - Skeletal survey or prenatal ultrasound: platyspondyly, metaphyseal cupping/irregularity, rhizomelia, flared iliac wings with lacy iliac crests.
  - Brain MRI: hypogenesis of the corpus callosum, cerebellar hypoplasia, simplified gyral pattern.
  - ECG and Holter: conduction block and arrhythmia.
- **Laboratory and biomarkers:** no validated clinical biomarker exists.
  - Research assays include GPX4 activity in patient fibroblasts or lymphoblasts and ferroptosis sensitivity (PMID 34931062; PMID 40325618, [Liu et al. 2025, ACS Chem Biol](https://pubmed.ncbi.nlm.nih.gov/40325618/)).
  - Lipid peroxidation probes such as C11-BODIPY are research tools only.
- **Genetic testing:**
  - Exome sequencing established the gene (PMID 24706940).
  - Exome sequencing on archived **neonatal dried blood spots** made a posthumous diagnosis possible in deceased siblings (Fedida 2020, PMID 32827718).
  - Skeletal dysplasia gene panels should include GPX4.
  - Splice-region variants such as c.587+5G>A and c.588-8_588-4del need RNA or minigene studies to confirm their effect.
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant, except to exclude differential diagnoses.
- **Differential diagnosis** (not retrieved from a formal source; standard skeletal-dysplasia differentials):
  - Other spondylometaphyseal dysplasias
  - Thanatophoric dysplasia (FGFR3)
  - Achondrogenesis/hypochondrogenesis
  - Metaphyseal chondrodysplasias
  - Lethal congenital heart block of maternal autoimmune origin (anti-Ro), as a differential for the cardiac phenotype
- **Screening:** no newborn screening exists. Carrier and prenatal testing are possible once the familial variants are known.

---

## 11. Outcome / Prognosis

- **Survival:** most patients die in the neonatal period from respiratory failure. Ages at death in the review table include 1–4 days and occasional infants surviving to about 161–244 days. A few children with hypomorphic genotypes were alive at 2, 6 and 11 years (PMID 34688299; table partly illegible). No 5- or 10-year survival statistics exist.
- **Morbidity in survivors:**
  - Profound global developmental delay
  - Inability to sit or walk
  - Feeding dependence
  - Intractable epilepsy
  - Cortical visual impairment and auditory neuropathy
  - Scoliosis
- **Complications:** risk of premature death from cardiovascular, cerebrovascular, neuromuscular or renal complications (PMID 34688299).
- **Prognostic factors:** genotype class (truncating vs. hypomorphic missense) appears to be the main determinant. This is inferred.

---

## 12. Treatment

**Standard of care.** There is no approved therapy. "Currently, there are no specific treatments for these GPX4-related diseases, except for physical and occupational therapies" (PMID 34688299).

**Supportive care**
- Respiratory support/ventilation: NCIT "Mechanical Ventilation."
- Cardiac pacing for heart block: NCIT "Cardiac Pacemaker" (inferred from the conduction phenotype).
- Anticonvulsants: NCIT "Anticonvulsant Agent."
- Gastrostomy/nutritional support.
- Physical and occupational therapy (PMID 34688299).

**Off-label and repurposed agents used in living patients** (Cheff 2021, Table 3; no outcome data, only anecdotal reports of "improvements")

| Agent | Use | Rationale |
|---|---|---|
| Vitamin E (α-tocopherol) | 2 of 4 patients | Lipophilic radical-trapping antioxidant |
| N-acetylcysteine | 2 of 4 patients | GSH precursor |
| Coenzyme Q10 | 2 of 4 patients | FSP1/CoQ10 ferroptosis-suppressor axis |
| Selenium | 1 of 4 patients | GPX4 cofactor |
| RT001 (deuterated linoleic acid ethyl ester) | 2 of 4 patients, expanded access | Makes PUFAs resistant to peroxidation |
| L-methionine, dimethyl fumarate | Pending or under evaluation | — |

The supporting quote: "A few of the SSMD patients have begun courses of treatment using these drugs and some have even reported improvements, albeit anecdotally" (PMID 34688299). The doses I received (vitamin E 15 mg twice daily, NAC 300 mg three times daily, CoQ10 50 mg twice daily, selenium 75 µg daily) came from a summarized portion of that paper and should be checked against the source.

**Preclinical and precision approaches**
- Selenium supplementation, selective antioxidants and a deuterated PUFA compensated for R152H in patient cells (PMID 34931062).
- High-throughput screening produced small-molecule allosteric activators that "selectively restored the enzyme activity of GPX4R152H and specifically increased the viability of fibroblast and lymphoblast cells from an SSMD patient" ([PMID 40325618](https://pubmed.ncbi.nlm.nih.gov/40325618/)).
- Ferroptosis inhibitors (radical-trapping antioxidants, e.g. liproxstatin-1 class) slowed neurodegeneration in mice. The authors describe this as proof of principle (PMID 41349546).

**Advanced therapies.** No gene, cell or RNA therapy trials were found. AAV gene replacement has been discussed as a roadmap goal by the CureGPX4 community (PMID 34688299). No NCT trial was identified in this session.

**Pharmacogenomics:** not applicable.

**Suggested NCIT terms:** Vitamin E; Acetylcysteine; Ubidecarenone; Selenium; Physical Therapy; Occupational Therapy; Supportive Care; Gene Therapy (investigational).

---

## 13. Prevention

- **Primary prevention:** not applicable beyond reproductive options.
- **Genetic counseling:**
  - Recurrence risk is 25% per pregnancy for carrier couples.
  - Paternity, and the parental origin of each variant, should be confirmed, because de novo alleles occur (Smith 2014).
- **Prenatal and preimplantation testing:** possible once the familial variants are known. Ultrasound may detect a short-limbed skeletal dysplasia.
- **Diagnosing deceased probands:** testing stored newborn dried blood spots allows diagnosis and cascade counseling (PMID 32827718).
- **Tertiary prevention:** cardiac rhythm monitoring and pacing, seizure control, respiratory and nutritional support.
- **Vaccination, public-health and environmental measures:** not applicable.

---

## 14. Other Species / Natural Disease

- No naturally occurring GPX4 skeletal dysplasia in animals was found; an OMIA search was not performed or retrievable here.
- **Orthologs:** mouse Gpx4 (MGI:104767; NCBI Gene 625249) and zebrafish gpx4a/gpx4b. These IDs are from standard nomenclature and were not re-verified here.
- GPX4 and its catalytic selenocysteine are highly conserved across vertebrates.
- **Zoonotic potential:** none.

---

## 15. Model Organisms

| Model | Phenotype | Recapitulation | Source |
|---|---|---|---|
| Gpx4⁻/⁻ constitutive knockout mouse | Embryonic death by about E7.5, lacking normal structural compartmentalization; heterozygotes are radiosensitive | Shows that GPX4 is essential; too severe to model the skeletal phenotype | Yant et al. 2003 ([Free Radic Biol Med, doi 10.1016/S0891-5849(02)01360-6](https://dx.doi.org/10.1016/S0891-5849(02)01360-6); PMID 12566075) |
| Gpx4 U46S catalytic-dead knock-in | Homozygous lethal at E7.5; heterozygous males subfertile; not rescued by Alox15 deletion ("lack of catalytic activity is the major reason for the embryonic lethality") | Mechanistic | Search excerpt ([PMC4900515](https://pmc.ncbi.nlm.nih.gov/articles/PMC4900515)); also Ingold et al. 2015 — PMID not verified |
| Tissue-conditional Gpx4 knockouts (heart, liver, spermatocytes, neurons) | Heart knockout gives embryonic death; liver knockout gives neonatal death; spermatocyte knockout gives infertility; neuronal knockout gives neurodegeneration | Supports the cardiac and CNS components | Search excerpts; reference PMIDs 19417079, 17603929, 26400084, 28212525, 25402683 were cited in the 2021 review and not individually verified |
| Lifespan Gpx4 deletion, and neuron-specific GPX4 R152H mice | Loss of cortical and cerebellar neurons, progressive neuroinflammation, Alzheimer-like proteomic changes; slowed by ferroptosis inhibitors | Good match for the neurodegenerative phenotype of survivors; skeletal phenotype not modeled | Lorenz et al., *Cell* 2025, PMID 41349546 |
| Patient iPSC-derived cortical neurons and forebrain organoids (R152H) | Increased vulnerability to ferroptosis, rescued by inhibitors | Human cellular model | PMID 41349546 |
| Patient fibroblasts and lymphoblasts (R152H) | Reduced GPX4 activity; rescue by selenium, antioxidants, deuterated PUFA and small-molecule activators | Platform for drug screening | PMID 34931062; PMID 40325618 |
| Available strain | Gpx4 conditional (floxed) mouse, JAX Stock #027964 | Resource | PMID 34688299 |

**Limitations.**
- No model reproducing the chondrodysplasia, such as a chondrocyte-specific Gpx4 knockout, was found in this session.
- Neuron-restricted R152H expression does not capture the systemic disease.
- Mouse and human differ in GPX4 dosage tolerance.

---

### Key Evidence Summary (PMIDs)
- **24706940:** Smith et al. 2014, *J Med Genet*. GPX4 identified as the causal gene.
- **32827718:** Fedida et al. 2020. Homozygous c.153_160del found by exome sequencing of dried blood spots.
- **34688299:** Cheff et al. 2021, *Orphanet J Rare Dis*. Review of 21 cases plus 4 new individuals; therapy roadmap.
- **34931062:** Liu et al. 2022, *Nat Chem Biol*. R152H characterization and rescue strategies.
- **40325618:** Liu et al. 2025, *ACS Chem Biol*. Selective small-molecule activator of GPX4 R152H.
- **41349546:** Lorenz et al. 2025, *Cell*. Fin-loop membrane anchoring; R152H neurodegeneration models.
- **12566075:** Yant et al. 2003. Gpx4 knockout is embryonic lethal.

### Gaps
I could not retrieve the following:
- ICD-10/11 and MeSH codes
- gnomAD frequencies
- ClinVar classifications
- Per-feature phenotype frequencies
- Growth-plate histopathology
- Any registered clinical trial (NCT)

These should be curated directly from those databases before the knowledge-base entry is finalized.

### Sources
- [PubMed 24706940 – Smith et al. 2014](https://pubmed.ncbi.nlm.nih.gov/24706940/)
- [JMG blog on Smith 2014](https://blogs.bmj.com/jmg/2014/04/04/mutations-in-the-enzyme-glutathione-peroxidase-4-cause-sedaghatian-type-spondylometaphyseal-dysplasia/)
- [Cheff et al. 2021, PMC8542321](https://pmc.ncbi.nlm.nih.gov/articles/PMC8542321/)
- [PubMed 32827718 – Fedida 2020](https://pubmed.ncbi.nlm.nih.gov/32827718/)
- [Liu et al. 2022, Nature Chem Biol](https://www.nature.com/articles/s41589-021-00915-2)
- [PMC8712418](https://pmc.ncbi.nlm.nih.gov/articles/PMC8712418)
- [PubMed 40325618 – Liu 2025](https://pubmed.ncbi.nlm.nih.gov/40325618/)
- [PubMed 41349546 – Lorenz 2025 Cell](https://pubmed.ncbi.nlm.nih.gov/41349546/)
- [TUM press release](https://www.tum.de/en/news-and-events/all-news/press-releases/details/defective-enzyme-causes-nerve-cells-to-die)
- [MedGen 340816](https://https.ncbi.nlm.nih.gov/medgen/340816)
- [ClinVar RCV000128832](https://ncbi.nlm.nih.gov/clinvar/RCV000128832)
- [ClinVar RCV001844185](https://ncbi.nlm.nih.gov/clinvar/RCV001844185)
- [PhenoDis/Orphanet mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7282)
- [NORD](https://rarediseases.org/mondo-disease/spondylometaphyseal-dysplasia-sedaghatian-type/)
- [Rare Hematology News](https://rarehematologynews.com/?p=5621)
- [Yant 2003](https://dx.doi.org/10.1016/S0891-5849(02)01360-6)
- [PMC4900515](https://pmc.ncbi.nlm.nih.gov/articles/PMC4900515)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 23 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 1 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 22 |
| On topic | 8 |
| Off topic | 3 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:34688299`: "a shared pattern of skeletal anomalies, central nervous system malformations, hypotonia, cardiac arrhythmias, and early mortality due to respiratory failure"
  - closest text in source: "Since then, 21 individuals are noted in literature who share a characteristic pattern of skeletal anomalies, central nervous system malformations, hypotonia, cardia arrhythmias, and early mortality due to respiratory failure [ 2– 14 ]"
- `PMC:PMC8542321`: "a shared pattern of skeletal anomalies, central nervous system malformations, hypotonia, cardiac arrhythmias, and early mortality due to respiratory failure"
  - closest text in source: "Since then, 21 individuals are noted in literature who share a characteristic pattern of skeletal anomalies, central nervous system malformations, hypotonia, cardia arrhythmias, and early mortality due to respiratory failure [ 2– 14 ]"
- `PMID:40325618` *(abstract only)*: "selectively restored the enzyme activity of GPX4R152H and specifically increased the viability of fibroblast and lymphoblast cells from an SSMD patient"
  - closest text in source: "The most promising compounds selectively restored the enzyme activity of GPX4R152H and specifically increased the viability of fibroblast and lymphoblast cells developed from an SSMD patient with the homozygous R152H variation but not control cells from a healthy parent or HEK293T cells undergoing ferroptosis induced by a wild-type GPX4 inhibitor"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:1501958` (1 mention) - Platyspondylic lethal osteochondrodysplasia: Shiraz type with radiological-pathological correlation.
  - shared terms: none
- `PMID:12687672` (1 mention) - A female case of Sedaghatian type spondylometaphyseal dysplasia.
  - shared terms: dysplasia
- `PMID:16892303` (1 mention) - Sedaghatian spondylometaphyseal dysplasia with pachygyria and absence of the corpus callosum.
  - shared terms: dysplasia

Weighed against this report's own most characteristic terms: `gpx4`, `r152h`, `disease`, `patient`, `neonatal`, `phenotype`, `respiratory`, `death`, `dysplasia`, `gene`, `smith`, `skeletal`, `cheff`, `cardiac`, `survivor`, `cell`, `fedida`, `inferred`, `ferroptosis`, `cause`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 65 |
| Resolved | 61 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 12 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 10 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0009593` (3 mentions) - the report calls it "given in the request"; MONDO calls it **spondylometaphyseal dysplasia, Sedaghatian type**
- `HP:0000926` (1 mention) - the report calls it "Core"; HP calls it **Platyspondyly**
- `HP:0002079` (1 mention) - the report calls it "Core (OMIM)"; HP calls it **Hypoplasia of the corpus callosum**
- `HP:0001321` (1 mention) - the report calls it "Core (OMIM)"; HP calls it **Cerebellar hypoplasia**
- `HP:0008568` (1 mention) - the report calls it "verify"; HP calls it **Vestibular areflexia**
- `HP:0002650` (1 mention) - the report calls it "Survivors"; HP calls it **Scoliosis**
- `HP:0001276` (1 mention) - the report calls it "Survivors"; HP calls it **Hypertonia**
- `CL:0000138` (1 mention) - the report calls it "inferred"; CL calls it **chondrocyte**
- `CL:0000121` (1 mention) - the report calls it "mouse evidence for cerebellar neuron loss"; CL calls it **Purkinje cell**
- `CL:0000746` (1 mention) - the report calls it "inferred"; CL calls it **cardiac muscle cell**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `HP:0008790` (1 mention) - HP does not contain this term

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0002412` (1 mention) - the report calls it "Skeleton: vertebrae"; UBERON calls it **vertebra**, and lists "vertebrae" among its other names
- `UBERON:0002336` (1 mention) - the report calls it "Brain: corpus callosum"; UBERON calls it **corpus callosum**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `MGI`.