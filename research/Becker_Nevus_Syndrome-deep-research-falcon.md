---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T13:28:07.248319'
end_time: '2026-12-14T13:36:01.583191'
duration_seconds: 474.33
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Becker Nevus Syndrome
  mondo_id: MONDO:0011500
  category: Genetic
  causal_genes: ACTB
  omim_id: OMIM:604919
  synonyms: pigmentary hairy epidermal nevus
provider_config:
  trajectory_id: 2a063906-4733-45c5-a74f-f45d97679c46
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 2a063906-4733-45c5-a74f-f45d97679c46
trajectory_id: 2a063906-4733-45c5-a74f-f45d97679c46
answer_status: successful
citation_count: 62
reference_validation:
  total_references: 16
  verified: 15
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.062
  relevance_assessed: 15
  on_topic: 0
  unresolved_references:
  - DOI:10.1091/mbc.e11-06-0582
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 11
  verified: 7
  not_found: 1
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.125
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0011500
    reported_labels:
    - Knowledge-base identifiers
    ontology_label: Becker nevus syndrome
  unresolved_terms:
  - HP:0001253
  unresolvable_prefixes:
  - OMIM
  - Taxon
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Becker_Nevus_Syndrome-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Becker_Nevus_Syndrome-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000017 Figure 1 displays a hyperpigmented patch
    on the left hemithorax along with significant hypoplasia of the left breast in
    a 17-year-o'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Becker Nevus Syndrome
- **MONDO ID:** MONDO:0011500 (if available)
- **Causal gene(s):** ACTB
- **OMIM:** OMIM:604919
- **Synonyms:** pigmentary hairy epidermal nevus
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Becker Nevus Syndrome** covering all of the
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

# Becker nevus syndrome: disease-characteristics report

**Becker nevus syndrome (BNS; MONDO:0011500; OMIM:604919) is an ACTB-associated, predominantly postzygotic mosaic disorder** in which a Becker nevus occurs with a developmental abnormality—most often ipsilateral breast, areolar, or nipple hypoplasia, but sometimes a muscle, skeletal, or subcutaneous-tissue defect. **ACTB**, the causal gene specified for this entry, encodes β-actin. An *isolated Becker nevus* is not synonymous with the syndrome: studies of ordinary nevi provide useful mechanistic and treatment evidence, but their percentages must not be presented as BNS frequencies. Molecular confirmation has been reported in only a small number of syndromic cases. (OpenTargets Search: Becker nevus syndrome-ACTB, ramspacher2022becker’snaevussyndrome pages 1-2, schafer2017beckernaevussyndrome pages 1-2)

**Evidence convention.** “Human—BNS” below denotes clinically defined syndromic cases; “human—BN” denotes isolated or predominantly isolated Becker nevus; “model” denotes experimental systems. Findings labeled *inferred* are hypotheses rather than established steps in BNS pathogenesis. This synthesis concerns published cases and aggregated disease resources, **not individual electronic-health-record data**. The identifier and gene association are corroborated by [Open Targets](https://platform.opentargets.org/), which maps MONDO:0011500 to ACTB/ENSG00000075624. (OpenTargets Search: Becker nevus syndrome-ACTB, dai2021actbmutationsanalysis pages 1-2)

The following comparison makes the source populations and their limitations explicit. (dai2021actbmutationsanalysis pages 2-5, ramspacher2022becker’snaevussyndrome pages 1-2, alajlan2023efficacyofnon‐ablative pages 1-2, schafer2017beckernaevussyndrome pages 1-2)

| Study date and identifier | Population or source type | Finding with exact denominator | Applicability and limitation |
| --- | --- | --- | --- |
| Cai et al., 2017; PMID 28347698; DOI 10.1016/j.jid.2017.03.017 | Primary lesional-tissue genetic study of 13 isolated Becker nevus cases and 1 Becker nevus syndrome case | Somatic **ACTB p.Arg147Cys** occurred in 11 of 13 isolated cases and the 1 syndromic case; **p.Arg147Ser** occurred in the remaining 2 of 13 isolated cases. (ramspacher2022becker’snaevussyndrome pages 1-2) | Foundational ACTB evidence, but only one participant had the syndrome. Isolated-nevus proportions are not syndrome frequencies, and tissue-restricted mosaicism may be missed in blood or bulk tissue. |
| Schäfer et al., 2017; DOI 10.2340/00015555-2589 | Clinical report and literature compilation covering 73 previously reported syndrome cases | Reported anomalies included ipsilateral breast, areola, or nipple hypoplasia in 39 cases; scoliosis in 26; supernumerary nipples in 13; upper-extremity asymmetry in 13; and lower-extremity asymmetry in 9. (schafer2017beckernaevussyndrome pages 1-2, schafer2017beckernaevussyndrome pages 3-4) | Counts are literature-report counts rather than unbiased prevalence estimates. Overlapping abnormalities, publication bias, female ascertainment through conspicuous breast hypoplasia, and changing definitions prevent reliable frequency estimates. |
| Sheng et al., 2018; DOI 10.2340/00015555-2986 | Human tissue study of 20 patients with isolated Becker nevus, comprising 17 males and 3 females, plus 10 healthy controls | Immunohistochemistry, RT-PCR, and Western blot showed increased androgen-, estrogen-alpha/beta-, and progesterone-receptor expression in lesional versus perilesional and control skin. Androgen-receptor overexpression involved pilosebaceous glands. (sheng2018overexpressionofandrogen pages 1-2) | Supports hormone responsiveness of the cutaneous nevus. It did not examine syndromic developmental anomalies or establish that receptor overexpression is downstream of ACTB mosaicism. |
| Dai et al., 2021; DOI 10.3390/biomedicines9121879 | Primary Chinese lesional-tissue cohort of 19 isolated Becker nevus cases and 1 syndrome case | ACTB hotspot variants were detected in 15 of 20 overall: **p.Arg147Cys in 14 of 20** and **p.Arg147Ser in 1 of 20**. The single syndrome case was mutation-negative. Among the 19 isolated cases, 12 had hypertrichosis. (dai2021actbmutationsanalysis pages 1-2, dai2021actbmutationsanalysis pages 2-5, dai2021actbmutationsanalysis pages 5-7) | Shows incomplete hotspot detection and possible tissue or genetic heterogeneity. The 12-of-19 hypertrichosis rate applies only to isolated nevus. Enrichment and Sanger methods could miss low-variant-allele-fraction variants in unsampled lineages. |
| Ramspacher et al., 2022; DOI 10.2340/actadv.v102.1141 | Single molecularly confirmed syndrome case in a 17-year-old girl with ipsilateral breast aplasia or severe hypoplasia | Deep sequencing of whole lesional skin at a mean depth of 4,560 reads detected mosaic **ACTB NM_001101.3:c.439C>T, p.Arg147Cys** at a **4% variant allele fraction**. (ramspacher2022becker’snaevussyndrome pages 1-2) | Direct confirmation of low-level ACTB mosaicism in the syndrome, but the evidence is one case without histopathology or a reported blood result and cannot estimate penetrance or phenotype frequency. |
| Liu et al., 2023; DOI 10.1155/2023/8651702 | Retrospective laser-treatment cohort of 49 patients with isolated Becker nevus | The 755-nm alexandrite picosecond and Q-switched 694-nm ruby groups had relatively better cosmetic scores. Session number correlated with pigment-clearance and GAIS scores, both at p less than 0.001, but overall efficacy was considered unsatisfactory. (liu2023aretrospectiveanalysis pages 1-2) | Evidence concerns cosmetic treatment of nevus pigmentation, not systemic syndrome manifestations. The study was retrospective and nonrandomized, used uneven treatment groups, and lacked genotype stratification. |
| Alajlan and Alsuwaidan, 2023; DOI 10.1002/lsm.23670 | Retrospective 1927-nm fractional-thulium-laser series of 21 patients with Becker nevus | **13 of 21** achieved 51–75% or greater than 75% physician-rated lightening, while **8 of 21** had 50% or less lightening. Partial recurrence and transient adjacent hypopigmentation were principal adverse effects; 1 of 21 worsened. (alajlan2023efficacyofnon‐ablative pages 1-2) | Small uncontrolled photographic study of ordinary Becker nevus. It supports possible pigment improvement but does not address syndromic developmental defects or long-term disease modification. |
| Hamraoui et al., 2024; DOI 10.52768/2766-7820/3022 | Single clinically diagnosed pediatric syndrome report without molecular testing | One 10-year-old with a congenital lumbosacral hypertrichotic lesion had operated spina bifida; MRI showed type-I diastematomyelia, a fibrous septum, hydromyelia at L1–L2, tethered lower cord, sacral dysraphism, and a dural mega-sac. (hamraoui2024beckernevusassociated pages 1-2, hamraoui2024beckernevusassociated pages 2-2) | Shows that spinal dysraphism can co-occur with the clinical phenotype, but no ACTB testing was reported. A single case cannot establish causality or frequency, and congenital smooth-muscle hamartoma remains an important differential diagnosis. |


*Table: This table separates evidence for Becker nevus syndrome from findings derived only from isolated Becker nevus. Exact denominators and limitations prevent isolated-nevus rates from being misapplied to the syndrome.*

## 1. Disease information and identifiers

BNS is a **segmental epidermal-nevus syndrome**, diagnosed clinically by the combination of a characteristic nevus and an associated developmental anomaly. The nevus is generally an irregular, tan-to-brown, unilateral patch or plaque; excess terminal hair is common but **not required**. In a molecularly confirmed BNS case, the patch was non-hairy and only subtly pigmented. Alternative names in the literature include *Becker’s naevus syndrome* and *pigmented/pigmentary hairy epidermal nevus syndrome*. “Becker melanosis,” “Becker pigmentary hamartoma,” and “pigmentary hairy epidermal nevus” are principally names for the **skin lesion**, not proof of systemic BNS. (dai2021actbmutationsanalysis pages 1-2, ramspacher2022becker’snaevussyndrome pages 1-2, zhong2019lasersforbecker’s pages 1-3, schafer2017beckernaevussyndrome pages 1-2)

**Knowledge-base identifiers:** [MONDO:0011500](https://monarchinitiative.org/disease/MONDO:0011500); [OMIM:604919](https://omim.org/entry/604919); causal gene [ACTB](https://www.ncbi.nlm.nih.gov/gene/60), also represented by Ensembl ENSG00000075624. A verified BNS-specific Orphanet number, MeSH descriptor, or exact ICD-10/ICD-11 code was **not established from the retrieved primary sources**; do not substitute a generic pigmentation-disorder code or an isolated-nevus identifier without checking the relevant terminology release. (OpenTargets Search: Becker nevus syndrome-ACTB, NCT01083498 chunk 1)

## 2. Etiology, risk, protection, and gene–environment interaction

**Established genetic cause:** postzygotic **ACTB missense mosaicism**, especially the recurrent codon-147 substitution **NM_001101.3:c.439C>T, p.Arg147Cys**. Cai and colleagues’ 2017 primary study, [PMID:28347698](https://pubmed.ncbi.nlm.nih.gov/28347698/), [DOI:10.1016/j.jid.2017.03.017](https://doi.org/10.1016/j.jid.2017.03.017), identified p.Arg147Cys in **one BNS case** and **11 of 13 isolated-BN cases**; p.Arg147Ser occurred in the other two isolated-BN cases. A subsequent BNS case had p.Arg147Cys at only **4% variant-allele fraction (VAF)** in lesional skin. These observations establish an ACTB-associated BNS subgroup, not that every clinically defined case is ACTB-positive. (ramspacher2022becker’snaevussyndrome pages 1-2)

**Risk and modifiers:** the principal risk event is an early embryonic somatic mutation in a relevant lineage. Timing, affected lineages, and mosaic fraction are plausible modifiers of lesion extent and extracutaneous involvement, but their effects have not been quantitatively established for BNS. A 2021 series found no detected ACTB variant in its one syndromic patient, even after sequencing ACTB coding exons from sampled arrector-pili muscle; negative sampling therefore does not establish absence of mosaicism elsewhere or exclude genetic heterogeneity. Puberty-associated sex-hormone signaling plausibly modifies *visibility and hair growth*: in **20 human BN patients**, androgen, estrogen, and progesterone receptors were increased in lesional versus comparison skin. This receptor study did not test whether ACTB directly causes the receptor changes. (dai2021actbmutationsanalysis pages 2-5, ramspacher2022becker’snaevussyndrome pages 1-2, sheng2018overexpressionofandrogen pages 1-2)

A historical familial/paradominant model was proposed from rare familial reports, but the common molecular observation is **postzygotic rather than conventionally inherited** disease. No validated founder allele, susceptibility locus, protective variant, dietary or lifestyle protective factor, quantified parental recurrence risk, or demonstrated ACTB–toxin interaction was identified. Sun exposure has sometimes been mentioned before a nevus becomes noticeable; it is **not an established cause of BNS**. Ordinary puberty is a potential modifier of expression, not an avoidable environmental cause. (ramspacher2022becker’snaevussyndrome pages 1-2, schafer2017beckernaevussyndrome pages 1-2, sheng2018overexpressionofandrogen pages 1-2)

## 3. Phenotypes and quality of life

The table describes **clinical signs unless otherwise stated**. HPO labels are *mapping suggestions*, not claims that a given code has been validated for this syndrome; frequencies are deliberately qualified by source population. (ramspacher2022becker’snaevussyndrome pages 1-2, schafer2017beckernaevussyndrome pages 1-2, schafer2017beckernaevussyndrome pages 3-4)

| Manifestation; suggested HPO concept | Onset and course; severity | Frequency and impact |
|---|---|---|
| Segmental hyperpigmented patch or plaque; **HP:0000953** (hyperpigmentation of the skin), plus a nevus-specific term after ontology verification | May be apparent at birth or childhood; commonly darkens or becomes conspicuous around puberty; persistent; appearance varies from subtle to extensive | **Defining cutaneous finding in clinical BNS**. Visible lesions can cause cosmetic distress; no BNS-specific quality-of-life scale was identified. (ramspacher2022becker’snaevussyndrome pages 1-2, schafer2017beckernaevussyndrome pages 1-2, cosendey2010beckernevussyndrome. pages 1-3) |
| Localized hypertrichosis; **HP:0000998** (hypertrichosis), subject to exact HPO-term verification | Often develops or intensifies during adolescence; may be absent | **Not obligatory:** absent in the ACTB-positive 17-year-old BNS case. **12/19 (63.2%)** in Dai et al. concerns *non-syndromic BN*, not BNS. (dai2021actbmutationsanalysis pages 2-5, ramspacher2022becker’snaevussyndrome pages 1-2) |
| Ipsilateral breast/areolar/nipple hypoplasia or aplasia; suggested **HP:0003187** (breast hypoplasia; verify code), or precise nipple/areola terms | Developmental asymmetry often becomes especially evident at puberty; can be severe | Most frequently reported accompanying BNS anomaly: **39 cases** in Schäfer et al.’s literature compilation, not a population prevalence. May cause substantial body-image concern. Ultrasound documented a hypoplastic mammary bud in a 2022 molecularly confirmed case. (ramspacher2022becker’snaevussyndrome pages 1-2, schafer2017beckernaevussyndrome pages 1-2, schafer2017beckernaevussyndrome pages 3-4) |
| Scoliosis, vertebral anomaly, or spinal dysraphism; **HP:0002650** (scoliosis), **HP:0001253** (spina bifida; verify exact subtype) | Developmental; clinical consequences vary with the specific defect | **26 reports of scoliosis** and **five of spina bifida occulta** in the 2017 compilation. A separate **2024 clinically diagnosed, ungenotyped case** had operated spina bifida and MRI-defined diastematomyelia/hydromyelia. Mobility and neurologic impact must be assessed individually. (hamraoui2024beckernevusassociated pages 1-2, schafer2017beckernaevussyndrome pages 3-4) |
| Regional muscle, limb, or adipose-tissue asymmetry; suggested **HP:0001508** (failure to thrive is *not* an appropriate substitute); use exact anatomy-specific hypoplasia/asymmetry HPO terms after verification | Developmental, sometimes increasingly apparent with growth | Reported upper-extremity asymmetry in **13** and lower-extremity asymmetry in **nine** cases in the 2017 literature compilation. A 42-year-old woman had MRI-confirmed ipsilateral thigh fat hypoplasia and gluteal fat enlargement without muscle or bone involvement. Function depends on the affected structure. (schafer2017beckernaevussyndrome pages 1-2, schafer2017beckernaevussyndrome pages 2-3, schafer2017beckernaevussyndrome pages 3-4) |
| Supernumerary nipple; suggested **HP:0002558** (polythelia; verify) | Congenital; generally a physical finding rather than functional disability | **13 literature reports** in the 2017 compilation. (schafer2017beckernaevussyndrome pages 3-4) |
| Developmental or cardiac involvement; map specific findings individually rather than assigning generic terms | Variable, **exceptional or incompletely substantiated** | Mentioned in some clinical descriptions, but neither reliable BNS-specific rates nor a uniform neurologic/cardiac syndrome was established. A 2017 clinical review specifically excluded one unusually multisystem case as questionable. (ramspacher2022becker’snaevussyndrome pages 1-2, schafer2017beckernaevussyndrome pages 2-3) |

The report totals **overlap**; they are not mutually exclusive, systematically ascertained prevalence estimates. Histologic findings are addressed under diagnostics. A 2024 two-case dermoscopy report concerns **ordinary BN**, not BNS: irregular pigment network, perifollicular/furrow hypopigmentation, and increased terminal hairs were documented. [Published August 14, 2024; DOI:10.25259/CSDM_108_2024](https://doi.org/10.25259/CSDM_108_2024). (gaurav2024dermoscopyofbecker’s pages 1-2, schafer2017beckernaevussyndrome pages 3-4)

## 4. Genetic and molecular characteristics

**Gene and variant annotation.** ACTB encodes cytoplasmic β-actin; [Cai et al., 2017, PMID:28347698](https://pubmed.ncbi.nlm.nih.gov/28347698/) supports the somatic codon-147 association. The recurrent BNS finding is **c.439C>T/p.Arg147Cys**, a heterozygous *somatic missense* change in sampled tissue. **c.439C>A/p.Arg147Ser** is documented in isolated BN, but should **not automatically be annotated as independently demonstrated in BNS**. The 2022 patient’s whole-skin VAF of **4%**, with mean sequencing depth **4,560 reads**, is a within-lesion measurement, not a germline population frequency. No trustworthy gnomAD frequency or variant-specific ClinVar/ACMG classification was verified here; report those fields as **unverified**, rather than inventing “pathogenic,” a numerical population frequency, or a universal gain-of-function assignment. [Ramspacher et al., accepted August 16, 2022](https://doi.org/10.2340/actadv.v102.1141). (dai2021actbmutationsanalysis pages 2-5, ramspacher2022becker’snaevussyndrome pages 1-2)

**Cellular distribution and functional qualification.** Dai et al. detected ACTB hotspot changes in **15/20 BN/BNS participants overall**: 14 p.Arg147Cys and one p.Arg147Ser. **The single BNS patient was negative.** An enriched assay detected a mutation in tissue remaining after arrector-pili-muscle removal in a BN lesion; fibroblasts were suggested as a possible lineage, **not genetically demonstrated as the mutant lineage in that experiment**. β-Actin is integral to actin polymer dynamics, migration, growth, and gene-expression regulation; mouse *Actb* deletion demonstrates these general biological functions, but does not prove the precise biochemical effect of p.Arg147Cys in human BNS. [Dai et al., published December 10, 2021](https://doi.org/10.3390/biomedicines9121879); [Bunnell et al., 2011](https://doi.org/10.1091/mbc.e11-06-0582). (dai2021actbmutationsanalysis pages 1-2, dai2021actbmutationsanalysis pages 2-5, dai2021actbmutationsanalysis pages 5-7, bunnell2011βactinspecificallycontrols pages 1-2)

**Related, distinct ACTB phenotypes:** constitutional ACTB variants can cause other actinopathies, including Baraitser–Winter cerebrofrontofacial syndrome; postzygotic variants also occur in congenital smooth-muscle hamartomas. They are **not interchangeable with codon-147 mosaic BNS**. A [2024 medRxiv preprint, posted August 21](https://doi.org/10.1101/2024.08.21.24310320), analyzed **290 people with various ACTB/ACTG1 variants** and experimental models, principally to classify broader actinopathies. It is not a 290-person BNS cohort, was not peer reviewed in the retrieved version, and its findings on constitutional variants should not be assigned to BNS. No validated BNS modifier gene, disease-specific epigenetic lesion, recurrent chromosomal abnormality, or population allele frequency was found. (castillon2026novelpostzygoticvariants pages 1-2, donato2024genomicandbiological pages 4-8)

## 5. Environmental and lifestyle information

The available human studies support a **developmental somatic-genetic** condition, with pubertal sex-hormone responsiveness of the skin as a plausible expression modifier. No infectious agent, zoonotic exposure, occupational toxin, smoking/alcohol/diet association, or environmental exposure that independently initiates BNS has been established. Sun avoidance used after cosmetic laser treatment is intended to limit treatment-related pigmentary change; it does **not prevent the embryonic ACTB event**. (ramspacher2022becker’snaevussyndrome pages 1-2, liu2023aretrospectiveanalysis pages 1-2, sheng2018overexpressionofandrogen pages 1-2)

## 6. Mechanism and pathophysiology

**Ordered causal chain—observations versus inference:** (dai2021actbmutationsanalysis pages 2-5, ramspacher2022becker’snaevussyndrome pages 1-2, bunnell2011βactinspecificallycontrols pages 1-2, sheng2018overexpressionofandrogen pages 1-2)

1. An early **postzygotic ACTB missense mutation** **leads to** a geographically restricted population of mutant cells; mosaic p.Arg147Cys is **demonstrated** in BNS lesional skin. (ramspacher2022becker’snaevussyndrome pages 1-2)
2. Mosaic β-actin alteration **may lead to** abnormal cytoskeletal dynamics and developmental cell behavior; this *variant-specific BNS step is inferred* from β-actin biology, not demonstrated by a BNS knock-in model. (ramspacher2022becker’snaevussyndrome pages 1-2, bunnell2011βactinspecificallycontrols pages 1-2)
3. Mutant cells in dermal/pilar-associated tissue **may lead to** altered interactions with follicles and epidermis, potentially through **Hedgehog signaling**; the exact lineage, Hedgehog dependence, and non-cell-autonomous route in **BNS remain inferred**. ACTB-positive ordinary-BN tissue has been found outside microdissected arrector-pili muscle. (ramspacher2022becker’snaevussyndrome pages 1-2, dai2021actbmutationsanalysis pages 5-7)
4. **Cutaneous branch:** altered regional tissue development **results in** epidermal thickening/basal pigmentation, smooth-muscle and follicular changes, and a Becker nevus; pubertal hormone-receptor-associated responsiveness **may lead to** greater hair growth or pigmentation, but the receptor change has not been causally connected to ACTB. (dai2021actbmutationsanalysis pages 5-7, sheng2018overexpressionofandrogen pages 1-2)
5. **Extracutaneous branch:** an earlier or more widely distributed mutant lineage **may lead to** ipsilateral breast, adipose, muscle, or skeletal developmental asymmetry; *developmental timing and lineage distribution as the explanation are inferred*, whereas coexistence of the abnormalities and lesional ACTB mosaicism is documented in individual patients. (ramspacher2022becker’snaevussyndrome pages 1-2, schafer2017beckernaevussyndrome pages 1-2)

**Upstream versus downstream.** ACTB mosaicism is upstream; actin-dependent cell behavior and tissue-patterning effects are proposed intermediates; pigment, hair, and structural asymmetry are downstream. In a **human—BN** receptor study of 20 patients, lesional epidermis overexpressed androgen, estrogen-α/β, and progesterone receptors; the hormone-receptor signal is an observed association, **not a validated causal pathway from ACTB in BNS**. In **model—mouse and primary-cell** experiments, whole-body *Actb* loss caused early embryonic lethality, impaired embryonic-fibroblast growth and migration, altered G-/F-actin balance, and reduced T-cell migration; these findings describe β-actin function, not a syndrome-specific inflammatory or immunodeficiency phenotype. No BNS-specific metabolic signature, biochemical enzyme deficiency, oxidative injury mechanism, or convincing immune-driven mechanism has been demonstrated. (bunnell2011βactinspecificallycontrols pages 1-2, sheng2018overexpressionofandrogen pages 1-2)

**Suggested mechanistic ontology annotations:** GO biological processes *actin filament organization*, *cell migration*, *cell proliferation*, *hair follicle development*, and *pigmentation*; GO cellular components *actin cytoskeleton*, *actin filament*, and *cell cortex*. These are mechanistic annotation **candidates**; verify exact GO accessions before loading. Candidate Cell Ontology populations are dermal fibroblasts, arrector-pili **smooth-muscle cells**, epidermal keratinocytes, follicular epithelial cells, and melanocytes. Their roles differ: smooth-muscle/dermal involvement has direct tissue evidence in BN, whereas a **mutated melanocyte lineage in BNS has not been demonstrated**. No BNS-specific single-cell, spatial-transcriptomic, proteomic, metabolomic, lipidomic, methylomic, or CRISPR-screen signature was established. (dai2021actbmutationsanalysis pages 2-5, ramspacher2022becker’snaevussyndrome pages 1-2, donato2024genomicandbiological pages 4-8, dai2021actbmutationsanalysis pages 5-7)

## 7. Affected anatomy

**Primary organ:** skin—epidermis, dermis, hair follicles, pilosebaceous apparatus, and arrector-pili smooth muscle. **Potentially associated tissues:** ipsilateral mammary gland/areola/nipple, pectoral or limb muscle, subcutaneous adipose tissue, vertebrae and other skeletal structures; spinal cord involvement requires case-specific confirmation rather than universal inclusion. **Localization:** most often one shoulder, scapular or pectoral region, upper trunk, or upper arm; documented lower-body and occasionally atypical distributions prevent an upper-body-only definition. Suggest UBERON concepts *skin of body*, *epidermis*, *dermis*, *hair follicle*, *mammary gland*, *subcutaneous adipose tissue*, *vertebral column*, and *spinal cord*; verify exact accessions and map the affected side in the patient record. Suggested GO cellular compartments are *actin cytoskeleton* and *cell cortex*, not an inferred mitochondrial or lysosomal defect. **Figure 1** in the 2022 molecularly confirmed case visually documents the left chest patch and marked **left** breast hypoplasia. (ramspacher2022becker’snaevussyndrome pages 1-2, ramspacher2022becker’snaevussyndrome media a23a569e, schafer2017beckernaevussyndrome pages 1-2, schafer2017beckernaevussyndrome pages 3-4)

## 8. Temporal development

The underlying mutation is postzygotic and developmental. The cutaneous lesion may be recognized at birth or in childhood; it frequently becomes darker or hairier around puberty. Breast asymmetry can become especially evident with adolescent breast development. This is generally a **persistent developmental phenotype**, not a relapsing infection or a staged malignancy. A 2010 BNS report described a lesion present from birth that extended and became hairier in adolescence; a 2017 adult case described changing regional fat asymmetry. Robust BNS longitudinal rates of progression, spontaneous remission, and intervention-critical windows have not been established. (ramspacher2022becker’snaevussyndrome pages 1-2, schafer2017beckernaevussyndrome pages 1-2, cosendey2010beckernevussyndrome. pages 1-3)

## 9. Inheritance and population

**Epidemiology must separate BN from BNS.** Published estimates of **0.52%** and approximately **0.25–2%** refer to *Becker nevi*, not the syndrome. The BNS literature was characterized as roughly **50 published cases** in a 2022 report; a 2017 review counted **73 previously published reports**, illustrating different review dates/search criteria rather than a usable population denominator. **No credible BNS prevalence per 100,000 or annual incidence** could be computed. Among 19 *isolated-BN* patients in Dai et al., the sex ratio was **14 male:5 female**. A BNS clinical review instead noted a possible **1.5:1 female predominance among published cases**, strongly susceptible to detection bias because breast hypoplasia is more evident in women. Neither figure establishes population sex risk for molecularly confirmed BNS. (dai2021actbmutationsanalysis pages 1-2, dai2021actbmutationsanalysis pages 2-5, ramspacher2022becker’snaevussyndrome pages 1-2, schafer2017beckernaevussyndrome pages 1-2)

Somatic mosaicism is the strongest supported inheritance annotation: **usually sporadic/non-Mendelian**, with no established BNS-specific penetrance, carrier frequency, anticipation, founder effect, ancestry or geographical predilection, consanguinity association, or germline-mosaicism recurrence estimate. Historical familial cases prompted a paradominant hypothesis; they do not justify assigning ordinary autosomal-dominant transmission to most ACTB-confirmed cases. (ramspacher2022becker’snaevussyndrome pages 1-2, schafer2017beckernaevussyndrome pages 1-2)

## 10. Diagnostics and differential diagnosis

**Clinical approach:** inspect the entire skin and document distribution, pigmentation, hair, and any asymmetry; examine breasts, nipple/areola, trunk, limbs, and spine for accompanying developmental findings. A nevus **alone** does not establish BNS. Dermoscopy can help document a pigment network and follicles; if morphology is uncertain, biopsy can show basal epidermal hyperpigmentation, acanthosis, elongated/fused rete ridges, and variable dermal smooth-muscle/arrector-pili proliferation. These are characteristic **BN findings**, not a unique BNS histologic test. Histology was **not performed** in the 2022 molecularly confirmed BNS patient. (dai2021actbmutationsanalysis pages 2-5, ramspacher2022becker’snaevussyndrome pages 1-2, gaurav2024dermoscopyofbecker’s pages 1-2, schafer2017beckernaevussyndrome pages 1-2)

**Molecular approach:** for a clinically persuasive or diagnostically uncertain case, sequence **ACTB in affected skin**, ideally with validated high-depth, low-VAF detection and confirmatory testing. Consider comparison with unaffected skin and blood to characterize mosaicism. A routine blood-only germline panel, ordinary-depth exome/WGS, or conventional Sanger sequencing can miss a lesion with approximately **4% skin VAF**; broader mosaic-disorder sequencing may be appropriate if ACTB analysis is negative and findings are atypical. These are evidence-informed testing considerations, **not a retrieved society-issued BNS testing guideline**. There is no demonstrated routine role for karyotype, CMA, FISH, mitochondrial testing, repeat-expansion testing, RNA sequencing, proteomics, metabolomics, epigenetic profiling, or liquid biopsy in otherwise characteristic BNS. (dai2021actbmutationsanalysis pages 2-5, ramspacher2022becker’snaevussyndrome pages 1-2)

**Assess the associated defect selectively:** breast ultrasound can document a hypoplastic mammary bud, spine radiography can evaluate clinical scoliosis, and MRI can characterize disproportionate soft tissue or suspected spinal dysraphism. The 2024 spinal case had MRI evidence of split cord, hydromyelia, and tethering; this does **not** mandate MRI for every nevus. Blood counts, sex-hormone tests, EEG, EMG, and echocardiography are not established universal BNS biomarkers or screening tests; order them for relevant clinical findings. (ramspacher2022becker’snaevussyndrome pages 1-2, hamraoui2024beckernevusassociated pages 1-2, schafer2017beckernaevussyndrome pages 1-2, cosendey2010beckernevussyndrome. pages 1-3)

**Differential:** isolated BN lacks an associated congenital/developmental defect; congenital smooth-muscle hamartoma can present as an early hairy plaque with more prominent dermal smooth-muscle bundles; café-au-lait macule, congenital melanocytic nevus, and speckled lentiginous nevus have different clinical/histologic patterns. A syndromic unilateral chest/breast anomaly also merits assessment for alternative causes, including pectoral-muscle deficiency, rather than attributing every asymmetry to ACTB. The 2024 dermoscopy authors specifically caution about overlap with smooth-muscle hamartoma. (gaurav2024dermoscopyofbecker’s pages 1-2, schafer2017beckernaevussyndrome pages 1-2)

## 11. Outcomes and prognosis

The cutaneous nevus is generally described as **benign and persistent**. Cosmetic visibility, breast asymmetry, and other structural defects may impair well-being; scoliosis or a spinal-cord anomaly can carry separate functional consequences. The 2024 spina-bifida association should not be treated as the expected prognosis for every ACTB-confirmed BNS case. **No BNS-specific survival curve, standardized life expectancy, mortality rate, validated EQ-5D/SF-36 score, prognostic molecular biomarker, or quantified malignancy risk** was found. Greater cutaneous area was associated with ACTB mutation *detection* in a small isolated-BN series; it is not a validated predictor of BNS disability. (ramspacher2022becker’snaevussyndrome pages 1-2, dai2021actbmutationsanalysis pages 5-7, hamraoui2024beckernevusassociated pages 1-2, schafer2017beckernaevussyndrome pages 1-2)

## 12. Treatment and current implementations

**Treatment is phenotype-directed; none is proven to reverse the ACTB developmental mosaicism.** A practical sequence is: confirm the clinical syndrome and assess associated defects; discuss observation versus cosmetic treatment for a bothersome nevus; offer relevant orthopedic, neurologic, breast/plastic-surgery, or psychosocial care; monitor according to the actual abnormality. Suggested NCIT interventions—*laser therapy*, *hair removal*, *reconstructive surgery*, *physical therapy*, and *genetic counseling*—are **concept-level suggestions; exact NCIT codes require terminology verification**. (ramspacher2022becker’snaevussyndrome pages 1-2, liu2023aretrospectiveanalysis pages 1-2, hamraoui2024beckernevusassociated pages 1-2, schafer2017beckernaevussyndrome pages 1-2)

- **Pigment-directed lasers, largely human—BN evidence.** In a [2023 retrospective study of 49 BN patients](https://doi.org/10.1155/2023/8651702), 755-nm picosecond alexandrite and Q-switched 694-nm ruby achieved relatively better cosmetic scores than several alternatives, but the authors judged results inconsistent and generally unsatisfactory; this was **not a BNS-specific treatment study**. A separate [2023 series of 21 BN patients](https://doi.org/10.1002/lsm.23670) found **13/21** reached at least **51% physician-rated lightening** after 1927-nm fractional thulium treatment, while **8/21** did not; partial recurrence, transient adjacent hypopigmentation, and one worsening lesion were reported. Risks of pigmentary change, recurrence, and uncertain long-term benefit must be discussed. (alajlan2023efficacyofnon‐ablative pages 1-2, liu2023aretrospectiveanalysis pages 1-2)
- **Hair reduction and structural care.** Laser hair removal may address unwanted hypertrichosis, but does not correct breast aplasia or scoliosis. The [2024 clinical spinal case](https://doi.org/10.52768/2766-7820/3022) reported only slight improvement after two Nd:YAG sessions; its congenital spinal defect was managed separately. Assessment for reconstructive options and physiotherapy depends on age, preferences, and functional findings; no syndrome-wide outcome rate was identified. (hamraoui2024beckernevusassociated pages 1-2, hamraoui2024beckernevusassociated pages 2-2)
- **Antiandrogens/topicals:** case literature discusses spironolactone for breast hypoplasia and topical flutamide for BN pigment. Receptor overexpression supplies a rationale, **not controlled proof of efficacy or safety for ACTB-confirmed BNS**; use is not an established genotype-guided algorithm. Other topical bleaching combinations have appeared in laser protocols, not as validated disease-modifying drugs. Suggested ChEBI drug concepts include *spironolactone*, *flutamide*, and *hydroquinone*; verify their identifiers and formulations before entry. (NCT01083498 chunk 1, hamraoui2024beckernevusassociated pages 2-2, sheng2018overexpressionofandrogen pages 1-2, cosendey2010beckernevussyndrome. pages 1-3)

[ClinicalTrials.gov NCT01083498](https://clinicaltrials.gov/study/NCT01083498), first posted **March 9, 2010**, is a completed, randomized split-lesion **11-participant isolated-BN** study of ablative fractional laser versus control regions; it **does not establish a BNS treatment or systemic benefit**. No syndrome-specific approved ACTB-targeted drug, pharmacogenomic rule, gene/cell/RNA therapy, immunotherapy, or verified active BNS interventional trial emerged from the retrieved evidence. (NCT01083498 chunk 1)

## 13. Prevention and counseling

**Primary prevention:** there is no demonstrated intervention that prevents the sporadic postzygotic ACTB mutation; vaccination, diet, toxin avoidance, and antimicrobial prophylaxis are not BNS-specific strategies. **Secondary/tertiary prevention:** recognize a nevus accompanied by breast or musculoskeletal asymmetry, identify the structural defect early, and address functional or psychosocial complications. Sun protection is sensible around pigment-directed laser treatment to reduce post-inflammatory complications, **not prevention of BNS itself**. Because most molecularly documented cases are mosaic, ordinary recessive-carrier or dominant-family cascade screening and routine population/newborn screening are not established. Genetic counseling should explain the difference between a somatic skin variant and a demonstrable germline variant, while acknowledging that recurrence risk cannot be precisely quantified from these cases. (ramspacher2022becker’snaevussyndrome pages 1-2, NCT01083498 chunk 1, liu2023aretrospectiveanalysis pages 1-2, schafer2017beckernaevussyndrome pages 1-2)

## 14. Other species and naturally occurring disease

The confirmed clinical entity is described in **humans (*Homo sapiens*, NCBI Taxon:9606)**. β-Actin is evolutionarily conserved and mouse *Actb* permits comparative functional study, but **no independently substantiated spontaneous canine, feline, equine, or other veterinary BNS phenotype; breed/VBO association; zoonotic transmission; or cross-species infection** was found. No veterinary prevalence or animal-variant geography should be inferred from conservation of ACTB. (donato2024genomicandbiological pages 4-8, bunnell2011βactinspecificallycontrols pages 1-2)

## 15. Model organisms and experimental systems

The clearest available **model—mouse/cell** experiment is whole-body *Actb* knockout in *Mus musculus* (**NCBI Taxon:10090**) with primary mouse embryonic fibroblasts and conditional deletion in T cells. It establishes that β-actin is needed for embryonic viability and normal cell growth/migration, but an organism-wide loss-of-function knockout **does not recreate a focal p.Arg147Cys-positive Becker nevus plus ipsilateral developmental defect**. ACTB/ACTG1 patient-cell, iPSC, neuronal, and mouse experiments described in the **August 2024 non-peer-reviewed actinopathy preprint** study broader, mainly constitutional disorders; they are not validated BNS-specific skin models. No verified BNS codon-147 mosaic knock-in mouse, zebrafish, organoid, Drosophila model, or disease-specific functional screen was identified. Suitable future research would compare affected and unaffected tissue at single-cell resolution and test whether the candidate mutant dermal lineages causally alter follicular, pigmentary, and mammary development; **this is a proposal, not a reported implementation**. (donato2024genomicandbiological pages 4-8, bunnell2011βactinspecificallycontrols pages 1-2)

**Source-linked exact quotations and evidentiary limits.** The [2021 human—BN primary-study abstract](https://doi.org/10.3390/biomedicines9121879) states: “more than 20% of the patients were negative for ACTB mutations, suggesting a possible genetic heterogeneity in Becker’s nevus.” This refers to the sampled BN/BNS cohort and assay, not proof that 20% of molecularly characterized BNS is ACTB-independent. The [2017 human—BNS clinical-report abstract](https://doi.org/10.2340/00015555-2589) states: “In the majority of cases, abnormalities exclusively consist of ipsilateral hypoplasia of the breast, areola and/or nipple in addition to the naevus.” The [2018 human—BN receptor-study abstract](https://doi.org/10.2340/00015555-2986) concludes that receptor overexpression “might be implicated in the pathogenesis of Becker’s naevus.” The [2023 human—BN laser-study abstract](https://doi.org/10.1155/2023/8651702) cautions that “the efficacy of various lasers for BN is not satisfactory.” These quotations preserve each paper’s **actual study population** and level of certainty. (dai2021actbmutationsanalysis pages 1-2, liu2023aretrospectiveanalysis pages 1-2, schafer2017beckernaevussyndrome pages 1-2, sheng2018overexpressionofandrogen pages 1-2)

References

1. (OpenTargets Search: Becker nevus syndrome-ACTB): Open Targets Query (Becker nevus syndrome-ACTB, 2 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

2. (ramspacher2022becker’snaevussyndrome pages 1-2): Jeanne Ramspacher, Virginie Carmignac, Pierre Vabres, and Juliette Mazereeuw-Hautier. Becker’s naevus syndrome with breast aplasia due to postzygotic mutation of actb. Acta Dermato-Venereologica, 102:adv00806, Oct 2022. URL: https://doi.org/10.2340/actadv.v102.1141, doi:10.2340/actadv.v102.1141. This article has 2 citations and is from a domain leading peer-reviewed journal.

3. (schafer2017beckernaevussyndrome pages 1-2): K. Schäfer, B. Bauer, J. Donhauser, A. Kerstan, and H. Hamm. Becker naevus syndrome of the lower body: one case and review of the literature. Acta dermato-venereologica, 97 4:499-504, Apr 2017. URL: https://doi.org/10.2340/00015555-2589, doi:10.2340/00015555-2589. This article has 11 citations and is from a domain leading peer-reviewed journal.

4. (dai2021actbmutationsanalysis pages 1-2): Shangzhi Dai, Huijun Wang, and Zhimiao Lin. Actb mutations analysis and genotype–phenotype correlation in becker’s nevus. Biomedicines, 9:1879, Dec 2021. URL: https://doi.org/10.3390/biomedicines9121879, doi:10.3390/biomedicines9121879. This article has 8 citations.

5. (dai2021actbmutationsanalysis pages 2-5): Shangzhi Dai, Huijun Wang, and Zhimiao Lin. Actb mutations analysis and genotype–phenotype correlation in becker’s nevus. Biomedicines, 9:1879, Dec 2021. URL: https://doi.org/10.3390/biomedicines9121879, doi:10.3390/biomedicines9121879. This article has 8 citations.

6. (alajlan2023efficacyofnon‐ablative pages 1-2): Abdulmajeed M Alajlan and Sami Alsuwaidan. Efficacy of non‐ablative 1927‐nm fractional thulium fiber laser for the treatment of becker's nevus: intra‐ and interobserver agreement study. Lasers in Surgery and Medicine, 55:547-554, Apr 2023. URL: https://doi.org/10.1002/lsm.23670, doi:10.1002/lsm.23670. This article has 9 citations and is from a peer-reviewed journal.

7. (schafer2017beckernaevussyndrome pages 3-4): K. Schäfer, B. Bauer, J. Donhauser, A. Kerstan, and H. Hamm. Becker naevus syndrome of the lower body: one case and review of the literature. Acta dermato-venereologica, 97 4:499-504, Apr 2017. URL: https://doi.org/10.2340/00015555-2589, doi:10.2340/00015555-2589. This article has 11 citations and is from a domain leading peer-reviewed journal.

8. (sheng2018overexpressionofandrogen pages 1-2): P. Sheng, Yun-long Cheng, Chuan-chuan Cai, Ya-Yun Wu, G. Shi, Ying Zhou, and Yiming Fan. Overexpression of androgen, oestrogen and progesterone receptors in skin lesions of becker's naevus. Acta dermato-venereologica, 98 9:867-872, Oct 2018. URL: https://doi.org/10.2340/00015555-2986, doi:10.2340/00015555-2986. This article has 11 citations and is from a domain leading peer-reviewed journal.

9. (dai2021actbmutationsanalysis pages 5-7): Shangzhi Dai, Huijun Wang, and Zhimiao Lin. Actb mutations analysis and genotype–phenotype correlation in becker’s nevus. Biomedicines, 9:1879, Dec 2021. URL: https://doi.org/10.3390/biomedicines9121879, doi:10.3390/biomedicines9121879. This article has 8 citations.

10. (liu2023aretrospectiveanalysis pages 1-2): Xing Liu, Gaorong Jia, Xiangdong Gong, Hui Ding, Qiuju Wu, Lifang Guo, Rong Zeng, Mengli Zhang, Hedan Yang, Fumin Fang, Huiying Zheng, Yin Yang, Yiping Ge, and Tong Lin. A retrospective analysis of the efficacy and safety of q-switched and picosecond lasers for treating becker’s nevus. Dermatologic Therapy, Mar 2023. URL: https://doi.org/10.1155/2023/8651702, doi:10.1155/2023/8651702. This article has 2 citations and is from a peer-reviewed journal.

11. (hamraoui2024beckernevusassociated pages 1-2): H Hamraoui, H Baybay, M Soughi, and S Elloudi. Becker nevus associated with spina bifida. Journal of Clinical Images and Medical Case Reports, May 2024. URL: https://doi.org/10.52768/2766-7820/3022, doi:10.52768/2766-7820/3022. This article has 0 citations.

12. (hamraoui2024beckernevusassociated pages 2-2): H Hamraoui, H Baybay, M Soughi, and S Elloudi. Becker nevus associated with spina bifida. Journal of Clinical Images and Medical Case Reports, May 2024. URL: https://doi.org/10.52768/2766-7820/3022, doi:10.52768/2766-7820/3022. This article has 0 citations.

13. (zhong2019lasersforbecker’s pages 1-3): Yiping Zhong, Bin Yang, Lining Huang, Peter M. Elias, and Mao-Qiang Man. Lasers for becker’s nevus. Lasers in Medical Science, pages 1-9, Feb 2019. URL: https://doi.org/10.1007/s10103-019-02734-3, doi:10.1007/s10103-019-02734-3. This article has 32 citations and is from a peer-reviewed journal.

14. (NCT01083498 chunk 1):  Fractional Laser as Treatment Option for Various Pigment Disorders. Netherlands Institute for Pigment Disorders. 2009. ClinicalTrials.gov Identifier: NCT01083498

15. (cosendey2010beckernevussyndrome. pages 1-3): Fabiane Eiras Cosendey, Nayibe Solano Martinez, Gabriela Alice Bernhard, Maria Fernada Reis Gavazzoni Dias, and David Rubem Azulay. Becker nevus syndrome. Anais brasileiros de dermatologia, 85 3:379-84, Jun 2010. URL: https://doi.org/10.1590/s0365-05962010000300015, doi:10.1590/s0365-05962010000300015. This article has 39 citations and is from a peer-reviewed journal.

16. (schafer2017beckernaevussyndrome pages 2-3): K. Schäfer, B. Bauer, J. Donhauser, A. Kerstan, and H. Hamm. Becker naevus syndrome of the lower body: one case and review of the literature. Acta dermato-venereologica, 97 4:499-504, Apr 2017. URL: https://doi.org/10.2340/00015555-2589, doi:10.2340/00015555-2589. This article has 11 citations and is from a domain leading peer-reviewed journal.

17. (gaurav2024dermoscopyofbecker’s pages 1-2): Vishal Gaurav, Amar Bahadur, Hemant Tyagi, Tanvi Dev, Deepika Yadav, and Krishna Deb Barman. Dermoscopy of becker’s nevus in two cases. Cosmoderma, 4:103, Aug 2024. URL: https://doi.org/10.25259/csdm\_108\_2024, doi:10.25259/csdm\_108\_2024. This article has 3 citations.

18. (bunnell2011βactinspecificallycontrols pages 1-2): Tina M. Bunnell, Brandon J. Burbach, Yoji Shimizu, and James M. Ervasti. Β-actin specifically controls cell growth, migration, and the g-actin pool. Molecular Biology of the Cell, 22:4047-4058, Nov 2011. URL: https://doi.org/10.1091/mbc.e11-06-0582, doi:10.1091/mbc.e11-06-0582. This article has 499 citations and is from a domain leading peer-reviewed journal.

19. (castillon2026novelpostzygoticvariants pages 1-2): Estella Castillon, Paul Rollier, Didier Bessis, Laurent Pasquier, Caroline Racine, Alexis Praga, Pierre Vabres, Bertille Bonniaud, Paul Kuentz, and Laurence Faivre. Novel postzygotic variants associated with hypomelanosis of ito expand the <scp>actb</scp> ‐related neurocutaneous disease spectrum. Clinical Genetics, 110(3):369-373, May 2026. URL: https://doi.org/10.1111/cge.70188, doi:10.1111/cge.70188. This article has 0 citations and is from a peer-reviewed journal.

20. (donato2024genomicandbiological pages 4-8): Nataliya Di Donato, Andrew Thom, Andreas Rump, Johannes N. Greve, Marcus Kropp, Juan Cadiñanos, Salvatore Calabro, Sara Cathey, Brian Chung, Heidi Cope, Maria Costales, Sara Cuvertino, Philine Dinkel, Kalliopi Erripi, Andrew E. Fry, Livia Garavelli, Kaomei Guan, Sabine Hoffjan, Wibke G. Janzarik, Matti Koenig, Insa Kreimer, Karolina Kuenzel, Grazia Mancini, Purificacion Marin-Reina, Andrea Meinhardt, Indra Niehaus, Daniela Pilz, Ivana Ricca, Fernando Santos Simarro, Evelin Schrock, Anja Marquardt, Manuel H. Taft, Kamer Tezcan, Sofia Thunström, Judith Verhagen, Alain Verloes, Bernd Wollnik, Peter Krawitz, Tzung-Chien Hsieh, Leo Zeef, Michael Seifert, Michael Heide, Catherine B. Lawrence, Neil Roberts, Dietmar Manstein, Adrian S. Woolf, and Siddharth Banka. Genomic and biological panoramas of non-muscle actinopathies. MedRxiv, Aug 2024. URL: https://doi.org/10.1101/2024.08.21.24310320, doi:10.1101/2024.08.21.24310320. This article has 4 citations.

21. (ramspacher2022becker’snaevussyndrome media a23a569e): Jeanne Ramspacher, Virginie Carmignac, Pierre Vabres, and Juliette Mazereeuw-Hautier. Becker’s naevus syndrome with breast aplasia due to postzygotic mutation of actb. Acta Dermato-Venereologica, 102:adv00806, Oct 2022. URL: https://doi.org/10.2340/actadv.v102.1141, doi:10.2340/actadv.v102.1141. This article has 2 citations and is from a domain leading peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Becker_Nevus_Syndrome-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000017 Figure 1 displays a hyperpigmented patch on the left hemithorax along with significant hypoplasia of the left breast in a 17-year-o](Becker_Nevus_Syndrome-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 15 |
| On topic | 0 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1091/mbc.e11-06-0582` (5 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 11 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0011500` (6 mentions) - the report calls it "Knowledge-base identifiers"; MONDO calls it **Becker nevus syndrome**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `HP:0001253` (1 mention) - HP does not contain this term

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `Taxon`.