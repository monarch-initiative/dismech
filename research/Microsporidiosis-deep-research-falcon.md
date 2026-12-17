---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T17:39:28.380152'
end_time: '2026-12-14T17:47:15.552744'
duration_seconds: 467.17
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Microsporidiosis
  mondo_id: MONDO:0005846
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Microsporidia caused disease or disorder; Microsporidia disease or disorder;
    Microsporidia infection; Microsporidia infectious disease; infection by Microspora
provider_config:
  trajectory_id: df9897f6-d9fc-4733-b36f-4e6fff680a03
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: df9897f6-d9fc-4733-b36f-4e6fff680a03
trajectory_id: df9897f6-d9fc-4733-b36f-4e6fff680a03
answer_status: successful
citation_count: 54
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 14
  on_topic: 3
  off_topic: 1
  off_topic_references:
  - DOI:10.1371/journal.pbio.3002533
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 1
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0005846
    reported_labels:
    - microsporidiosis; identifier supplied in the disease specification
    ontology_label: microsporidiosis
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Microsporidiosis-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Microsporidiosis-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000043 I have provided two cropped figures illustrating
    both the clinical appearance and histopathology of microsporidial stromal keratiti'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Microsporidiosis
- **MONDO ID:** MONDO:0005846 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Microsporidia caused disease or disorder; Microsporidia disease or disorder; Microsporidia infection; Microsporidia infectious disease; infection by Microspora
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Microsporidiosis** covering all of the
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

# Microsporidiosis: disease-characteristics research report

**Scope and identity.** Microsporidiosis, MONDO:0005846 (microsporidiosis; identifier supplied in the disease specification), is an **infectious disease, not a single-gene Mendelian disorder**. Its **human causal gene: none identified or applicable**; the causes are intracellular, fungus-related microsporidian organisms, principally *Enterocytozoon bieneusi* in intestinal disease and several *Encephalitozoon* species, with *Vittaforma corneae* also implicated in ocular disease. Parasite genes involved in invasion or drug susceptibility must not be entered as inherited human causal genes. This is an aggregated disease-level account, not a patient-level electronic health record. (wang2024globalprevalenceand pages 1-2, motro2023metagenomicsequencingfor pages 1-2, garrouste2024fumagillinshortagehow pages 1-2)

**Evidence and annotation conventions.** The quantitative anchors below come primarily from human studies published in 2023–2024; a small number of 2025 mechanistic studies identify subsequent developments. DOI links are supplied where verified in retrieved publications. **PMIDs, formal OMIM/Orphanet/ICD/MeSH crosswalks, and most requested ontology identifiers could not be independently verified in the retrieved material; none are invented.** Terms without a verified CURIE are given as *annotation candidates*, not as confirmed ontology mappings. Frequencies describe the specified study populations, not all people with microsporidiosis. (wang2024globalprevalenceand pages 1-2, garrouste2024fumagillinshortagehow pages 1-2, saksurakan2024microsporidialstromalkeratitis pages 1-2)

## 1. Disease information

Microsporidia form environmentally persistent spores and reproduce inside host cells. Human infection ranges from asymptomatic intestinal carriage or transient diarrhea to chronic wasting diarrhea in immunosuppressed patients, superficial keratoconjunctivitis in otherwise healthy people, deep stromal keratitis, and uncommon disseminated infection. Distinguish the organism, *E. bieneusi*, from the broader **disease** microsporidiosis; an *E. bieneusi*-only estimate cannot describe infections caused by all microsporidia. Synonyms in the supplied disease specification include **microsporidia infection**, **microsporidia infectious disease**, **microsporidia disease or disorder**, **microsporidia-caused disease or disorder**, and **infection by Microspora**. An OMIM number or monogenic causal-gene entry is not established here; Orphanet, ICD-10/ICD-11 and MeSH identifiers were not verified and should remain unassigned pending database lookup. (wang2024globalprevalenceand pages 1-2, motro2023metagenomicsequencingfor pages 1-2, garrouste2024fumagillinshortagehow pages 1-2)

## 2. Etiology, risk and protection

**Infectious cause and exposure.** Ingestion of contaminated water or food and fecal–oral exposure are important for intestinal infection; contaminated freshwater is implicated in ocular outbreaks. Human and animal shedding can contaminate shared environments. In a 2023 investigation of an Israeli keratoconjunctivitis outbreak associated with swimming in the Sea of Galilee, clinical metagenomics identified *V. corneae* and targeted PCR also detected it in exposure-site sludge. This supports an environmental link, although a single environmental detection does not establish every individual's transmission event. (wang2024globalprevalenceand pages 1-2, motro2023metagenomicsequencingfor pages 1-2)

**Susceptibility.** Advanced HIV-related immune dysfunction, transplantation and immunosuppressive treatment increase the likelihood of clinically important or persistent infection; exposure alone can cause ocular disease in immunocompetent people. A 2024 transplant study comprised 154 *E. bieneusi*-infected solid-organ recipients. A 2025 report identified four infected patients receiving monoclonal-antibody-associated treatment for autoimmune disease, including one without intestinal symptoms. A 2024 corneal series found preceding ocular trauma in 5/21 patients (23.8%); this is a history within a case series, **not** a population-level trauma risk ratio. Rural residence and animal contact are possible exposure indicators, but confounding and differences in diagnostic sampling limit causal attribution. (wang2024globalprevalenceand pages 1-2, kechaou2025microsporidiosisinpatients pages 6-11, kechaou2025microsporidiosisinpatients pages 1-6, saksurakan2024microsporidialstromalkeratitis pages 1-1, motro2023metagenomicsequencingfor pages 1-2)

**Protective factors and gene–environment interaction.** Immune competence and effective HIV treatment are clinically important in controlling opportunistic disease; cautious hygiene, safe water, avoidance of contaminated water reaching contact lenses or injured eyes, and exposure reduction are plausible prevention measures. No reproducible **human** protective variant, susceptibility locus, variant-by-exposure effect, hereditary modifier, or genotype-guided risk score was established in the sources examined. Immune state modifies the effect of infectious exposure, but this is **host-state–environment interaction**, not proof of a particular human gene–environment interaction. (kechaou2025microsporidiosisinpatients pages 1-6, motro2023metagenomicsequencingfor pages 1-2, garrouste2024fumagillinshortagehow pages 1-2)

## 3. Phenotypes and functional impact

| Phenotype and type | Onset, course and severity | Evidence and annotation candidate |
|---|---|---|
| Watery diarrhea, abdominal pain; symptoms | Acute or persistent; chronic and potentially severe during immunosuppression | In a four-patient autoimmune-treatment report, three had diarrhea and abdominal pain. Candidate HPO concepts: diarrhea, abdominal pain; exact CURIEs unverified. (kechaou2025microsporidiosisinpatients pages 6-11, kechaou2025microsporidiosisinpatients pages 1-6) |
| Malabsorption, weight loss/wasting, dehydration; signs or complications | Usually downstream of prolonged intestinal illness; can impair nutrition and daily activities | Persistent diarrhea and wasting are described in immunocompromised patients. **HP:0001824 (Weight loss)** is an independently observed HPO term, proposed only when weight loss is actually documented. Other concept IDs unverified. (parasitologiemycologieUnknownyearfumagillinshortagehow pages 2-4, wang2024globalprevalenceand pages 1-2) |
| Redness, pain, photophobia, foreign-body sensation, tearing, superficial punctate lesions; ocular symptoms/signs | Epithelial keratoconjunctivitis may be acute, sometimes unilateral and non-purulent; vision may be temporarily impaired | Clinical manifestations and a case-based course are documented in an ocular outbreak and later case series; candidate HPO concepts: conjunctival hyperemia, photophobia, keratitis, reduced visual acuity, without unverified identifiers. (sun2025microsporidiakeratoconjunctivitisidentified pages 1-2, motro2023metagenomicsequencingfor pages 1-2, saksurakan2024microsporidialstromalkeratitis pages 1-2) |
| Deep grey-white stromal infiltration; corneal sign | Often insidious and refractory; 21-case series: median symptomatic duration **9 months**, characteristic multifocal grey-white lesions **66.7%** | Stromal disease is more destructive than superficial epithelial infection. Candidate HPO concept: keratitis, stromal subtype if validated. The study's cropped clinical and histopathology panels show the infiltration and stained spores. (saksurakan2024microsporidialstromalkeratitis pages 1-1, saksurakan2024microsporidialstromalkeratitis pages 1-2, saksurakan2024microsporidialstromalkeratitis media b9f8da14, saksurakan2024microsporidialstromalkeratitis media 11572b9b) |
| Positive stool or corneal spore staining/PCR; laboratory finding | Can occur without symptoms; result requires clinical correlation | An asymptomatic patient was identified in an immunosuppressed case series; organism detection alone need not establish that it caused every symptom. (kechaou2025microsporidiosisinpatients pages 6-11, kechaou2025microsporidiosisinpatients pages 1-6, gomezromano2024moleculardetectionof pages 1-2) |

No defensible all-patient symptom-frequency table, formal EQ-5D/SF-36 results, characteristic behavioral syndrome, or universal age-of-onset distribution was located. Direct functional consequences include impaired hydration and nutrition in chronic intestinal disease and impaired vision in ocular disease; assigning a numerical quality-of-life decrement would be unsupported. (parasitologiemycologieUnknownyearfumagillinshortagehow pages 2-4, saksurakan2024microsporidialstromalkeratitis pages 1-1, motro2023metagenomicsequencingfor pages 1-2)

## 4. Genetic and molecular information

**Human genetics:** no established pathogenic human variant or HGNC causal gene; therefore ACMG pathogenicity classification, gnomAD carrier frequency, germline-versus-somatic origin, penetrance, founder mutation, chromosomal abnormality, and gene therapy for this disease are not applicable as disease-defining fields. Genotyping the **pathogen** is different: internal-transcribed-spacer sequencing distinguishes *E. bieneusi* lineages; the 2024 meta-analysis identified **69 genotypes in humans** across included studies. A 2024 child-transplant report identified *E. bieneusi* **genotype D in stool and liver**, supporting dissemination. Neither observation identifies an inherited variant in the patient. (mena2024enterocytozoonbieneusiinfection pages 1-2, wang2024globalprevalenceand pages 1-2)

**Parasite molecules as mechanistic—not human causal—annotations:** polar-tube proteins mediate entry; parasite nucleotide transporters support dependence on host resources; parasite β-tubulin and methionine aminopeptidase are treatment-relevant targets. Proposed parasite protein annotations require species-specific sequence and identifier confirmation before importing as HGNC records: HGNC applies to human genes, not parasite orthologs. Human epigenetic disease-defining marks and validated clinical transcriptomic, proteomic, metabolomic, or lipidomic biomarkers have not been established. (sharma2024ultrastructuralinsightsinto pages 1-2, fayet2024newinsightsinto pages 14-14, shen2024transcriptomicchangesin pages 1-2)

## 5. Environmental and lifestyle information

Potential exposures include fecally contaminated drinking or recreational water, animal-associated feces, environmental material reaching the ocular surface, eye trauma and contact-lens practices; the evidence is strongest for **specific sampled settings**, not every proposed route worldwide. A Spanish study found *E. bieneusi* DNA in **14/205 human diarrhea samples** and about **5/164 animal samples**, including dog and pig samples. Detection in animal stool documents possible environmental sources but does **not** prove animal-to-human transmission. No specific toxin, radiation exposure, smoking association, alcohol effect or protective diet was substantiated. (gomezromano2024moleculardetectionof pages 1-2, motro2023metagenomicsequencingfor pages 1-2, gomezromano2024moleculardetectionof pages 4-5)

## 6. Mechanism and pathophysiology

**Ordered causal chain; branches are explicitly distinguished.**

1. **Exposure to viable microsporidian spores leads to** ingestion or ocular-surface deposition; species and route determine the initially exposed tissue. (wang2024globalprevalenceand pages 1-2, motro2023metagenomicsequencingfor pages 1-2)
2. **Spore germination leads to** rapid polar-tube extrusion and transfer of the sporoplasm toward or into a host cell. This invasion apparatus was directly visualized in a 2024 *Vairimorpha necatrix* structural study; applying its detailed timings to human pathogens is **inferred**. (sharma2024ultrastructuralinsightsinto pages 1-2, sharma2024ultrastructuralinsightsinto pages 9-10)
3. **Intracellular entry leads to** parasite replication supported by host-derived metabolic resources and, in some species and cell models, altered phagosome handling or apoptosis. Human-macrophage findings concern *Encephalitozoon intestinalis* in vitro, **not** proof that every human-infecting species has the same evasion mechanism. (sharma2024ultrastructuralinsightsinto pages 1-2, jaroenlak2025scrnasequncoversthe pages 1-2)
4. **Intestinal epithelial infection plus inadequate immune control leads to** persistent shedding and epithelial dysfunction; **the proposed link from epithelial injury to malabsorption is partly inferred across species and patients**, while chronic diarrhea and wasting are observed clinically. **Branch A:** strong immunosuppression can lead to persistence and, occasionally, extraintestinal spread, as demonstrated by matched stool-and-liver genotype D detection in a transplanted child. (parasitologiemycologieUnknownyearfumagillinshortagehow pages 2-4, mena2024enterocytozoonbieneusiinfection pages 1-2, wang2024globalprevalenceand pages 1-2)
5. **Alternatively, ocular-surface infection leads to** epithelial inflammation, punctate lesions and painful red eye; **Branch B:** deeper, persistent stromal infection leads to grey-white infiltrates, visual impairment and sometimes a need for corneal surgery. Differences in progression are demonstrated clinically, while the exact species-specific molecular switch toward stromal invasion remains unresolved. (sun2025microsporidiakeratoconjunctivitisidentified pages 1-2, saksurakan2024microsporidialstromalkeratitis pages 1-1, saksurakan2024microsporidialstromalkeratitis pages 1-2)

**Upstream molecular and cellular evidence.** Light microscopy and cryo-electron tomography showed a coiled polar tube transitioning into an extended delivery structure, with ribosomes and other cargo in the tube and a narrower post-delivery state. This is direct **nonhuman parasite experimental** evidence, not human clinical validation of its exact kinetics. A 2025 single-cell experiment using *E. intestinalis* in **human macrophages in vitro** found heterogeneous responses: only a small infected subset showed a transcriptional response, consistent with incomplete immune recognition. These observations provide a stronger human-cell basis for macrophage evasion than extrapolation from insect parasites. (sharma2024ultrastructuralinsightsinto pages 1-2, sharma2024ultrastructuralinsightsinto pages 9-10, jaroenlak2025scrnasequncoversthe pages 1-2)

**Immune and omics branches.** In *E. cuniculi*-infected **mouse** spleen, 2025 single-cell RNA sequencing showed expansion of activated Th1, follicular-helper and effector/proliferating CD8 T-cell populations, with *Ifng*, *Il21*, *Gzma* and *Gzmb* expression. Its intraperitoneal challenge, pooled mouse samples and restricted time points limit direct inference to naturally acquired human intestinal disease. A 2024 **silkworm** dual-transcriptome experiment implicated host phagocytosis, apoptosis, Toll-like receptor, TNF and NF-κB-associated programs and parasite polar-tube/spore-wall-associated expression; these are **comparative-model** findings, not measured human disease pathways. Human spatial-transcriptomic, routine clinical proteomic/metabolomic/lipidomic and disease-specific CRISPR-screen findings were not established here. Suggested, **unmapped** GO-process concepts include host-cell invasion, intracellular transport, phagocytosis, inflammatory response and apoptosis; suggested **unmapped** CL concepts include intestinal epithelial cell, macrophage, corneal epithelial cell and CD8-positive T cell. (jaroenlak2025scrnasequncoversthe pages 1-2, shen2024transcriptomicchangesin pages 1-2, tang2025singlecelltranscriptionalresponses pages 6-7, tang2025singlecelltranscriptionalresponses pages 7-8)

## 7. Anatomical structures

**Primary sites:** intestinal mucosa, especially the small-intestinal epithelial compartment in intestinal presentations; corneal epithelium and conjunctiva in superficial ocular disease; corneal stroma in deep ocular disease. **Secondary sites:** liver in the molecularly confirmed disseminated pediatric case; other systemic sites depend on pathogen and host condition and should not be presumed for each case. Host–parasite interaction involves the host plasma membrane and, in studied macrophage systems, intracellular phagosome/lysosome interfaces; the parasite's polar tube is a **parasite**, not host, compartment. Ocular illness can be unilateral, but a universal laterality or organ distribution is unsupported. Candidate UBERON and CL labels are small intestine, cornea, conjunctiva, enterocyte, corneal epithelial cell and macrophage; exact CURIEs require lookup. (sun2025microsporidiakeratoconjunctivitisidentified pages 1-2, mena2024enterocytozoonbieneusiinfection pages 1-2, jaroenlak2025scrnasequncoversthe pages 1-2, motro2023metagenomicsequencingfor pages 1-2, saksurakan2024microsporidialstromalkeratitis pages 1-2)

## 8. Temporal development

There is **no fixed congenital or adult onset**: infection follows exposure and has been observed in children after transplantation and in older adults with stromal keratitis. Acute epithelial keratoconjunctivitis differs from indolent stromal disease: the latter's median symptom duration was **9 months** in a 2024 Thai surgical cohort. Intestinal infection may resolve or persist according to immune state; relapse after apparent improvement was observed in treated transplant recipients. No validated universal stage classification, defined lifelong natural-history trajectory or reliable incubation-period distribution applies across species and organs. A practical window for intervention is early assessment of persistent diarrhea in immunosuppressed patients or atypical, nonresolving corneal lesions; this is a clinical inference from diagnostic delay and treatability, not a measured threshold. (parasitologiemycologieUnknownyearfumagillinshortagehow pages 2-4, saksurakan2024microsporidialstromalkeratitis pages 1-1, mena2024enterocytozoonbieneusiinfection pages 1-2, motro2023metagenomicsequencingfor pages 1-2)

## 9. Inheritance and population epidemiology

**No Mendelian inheritance:** penetrance, anticipation, germline mosaicism, consanguinity, founder effects and carrier frequency are not disease attributes here. The parasite genotype may vary geographically, but that is pathogen epidemiology. Human age and sex associations vary by sampled setting and must not be interpreted as deterministic susceptibility. (wang2024globalprevalenceand pages 1-2)

The quantitative evidence requires careful denominator interpretation:

| Population / study (year) | Numerator or denominator | Result | Interpretation |
|---|---:|---|---|
| Humans in 75 studies; Wang et al. (2024), [DOI 10.1051/parasite/2024007](https://doi.org/10.1051/parasite/2024007) (wang2024globalprevalenceand pages 1-2) | 2,291 / 31,644 | Pooled *Enterocytozoon bieneusi* positivity: **6.59%**; HIV-infected participants: **11.49%**; participants with diarrhea: **16.45%** | Meta-analysis of study-selected populations; these are prevalence/test-positivity estimates, **not incidence rates**. |
| Human diarrhea samples; Gómez-Romano et al. (2024), [DOI 10.3390/microorganisms12050918](https://doi.org/10.3390/microorganisms12050918) (gomezromano2024moleculardetectionof pages 1-2) | 14 / 205 | *E. bieneusi* detected in **6.82%** | Molecular positivity in submitted diarrhea samples, not general-population prevalence or incidence. |
| Animal stool samples; Gómez-Romano et al. (2024), [DOI 10.3390/microorganisms12050918](https://doi.org/10.3390/microorganisms12050918) (gomezromano2024moleculardetectionof pages 4-5) | ≈5 / 164 | *E. bieneusi* detected in **3.05%** | Animal PCR positivity supports possible reservoir exposure but does **not** prove animal-to-human transmission. |
| Solid-organ transplant recipients with intestinal *E. bieneusi* infection; Garrouste et al. (2024), [DOI 10.3389/ti.2024.13518](https://doi.org/10.3389/ti.2024.13518) (parasitologiemycologieUnknownyearfumagillinshortagehow pages 2-4, garrouste2024fumagillinshortagehow pages 1-2) | 154 total: 64 immunosuppression modification; 54 fumagillin; 36 nitazoxanide | Stool negativity: fumagillin **91.7%**, nitazoxanide **28.6%**; relapse: **6.9% overall**, **14.3% with nitazoxanide** | Nationwide retrospective **observational**, non-randomized comparison; associations should not be interpreted as randomized treatment effects. |
| Patients with microsporidial stromal keratitis; Saksurakan et al. (2024), [DOI 10.1136/bmjophth-2023-001581](https://doi.org/10.1136/bmjophth-2023-001581) (saksurakan2024microsporidialstromalkeratitis pages 1-1, saksurakan2024microsporidialstromalkeratitis pages 1-2) | 21 patients | Median prediagnostic disease duration **9 months**; grey-white anterior-to-mid-stromal lesions with fluffy borders **66.7%**; cure **76.2%** after first surgery and **95.2%** after second surgery | Retrospective surgical case series of chronic stromal disease; outcomes are not directly generalizable to acute epithelial keratoconjunctivitis. |


*Table: Key 2024 epidemiologic, therapeutic, and ocular-disease measurements, with study denominators and interpretation constraints. The table distinguishes sampled positivity from incidence and observational treatment comparisons from randomized evidence.*

The 2024 review's **6.59%** refers to *E. bieneusi* positivity across **75 studies/31,644 tested people**, not worldwide microsporidiosis prevalence and **not** cases per 100,000 population. Included subgroups had **11.49%** positivity among people with HIV, **16.45%** among people presenting with diarrhea and **6.49%** among asymptomatic participants. Sampling design, laboratory methods and setting vary; a representative annual incidence, global case-fatality ratio and population-wide male:female ratio were not established. The report's extrapolation from study positivity to worldwide infected-person totals should not be treated as a measured count. (wang2024globalprevalenceand pages 1-2, wang2024globalprevalenceand pages 6-8)

## 10. Diagnostics and differential diagnosis

**Choose a specimen by organ:** stool for intestinal symptoms; corneal scraping or clinically indicated corneal tissue for eye disease; site-specific material when dissemination is suspected. Modified trichrome, Calcofluor White and tissue stains can reveal spores. A 2024 stromal series found modified-trichrome-positive scrapings in **11/14 (78.6%)** tested cases and Ziehl–Neelsen-positive histology in **17/19 (89.5%)**; these are *within-series detection proportions*, not externally validated test sensitivities. Corneal histopathology and confocal microscopy can add evidence in deep disease; the retrieved cropped images show stromal infiltrates and stained organisms. (saksurakan2024microsporidialstromalkeratitis pages 1-2, mena2024enterocytozoonbieneusiinfection pages 1-2, saksurakan2024microsporidialstromalkeratitis media b9f8da14, saksurakan2024microsporidialstromalkeratitis media 11572b9b)

**Species confirmation:** appropriately validated PCR followed, where necessary, by sequencing can distinguish agents and *E. bieneusi* ITS genotypes; a 2024 human/animal study used multiplex nested PCR and Sanger confirmation. Metagenomic sequencing enabled *V. corneae* detection, construction of a targeted assay and source investigation in the 2023 Israeli outbreak. A negative routine bacterial or fungal culture does not rule out microsporidia. Clinical correlation is essential: stool DNA may be detected in an asymptomatic patient, while diarrhea can have another cause. (kechaou2025microsporidiosisinpatients pages 1-6, gomezromano2024moleculardetectionof pages 1-2, motro2023metagenomicsequencingfor pages 1-2)

**Differential diagnosis:** persistent diarrhea warrants assessment for other infectious and noninfectious causes, including treatment-related diarrhea in transplant recipients; keratoconjunctivitis can resemble bacterial, viral, fungal or amoebic infection. Herpetic stromal keratitis was the preliminary diagnosis in **33.3%** of the 21-patient Thai stromal series. Imaging or functional testing is selected for suspected organ complications rather than serving as a standard pathogen-confirmation assay. Patient WGS/WES, gene panels, chromosomal microarray, karyotyping, human-gene FISH, mitochondrial or repeat-expansion testing and newborn/carrier screening are **not indicated to establish this infectious diagnosis**. Pathogen sequencing is a different, potentially useful test. (saksurakan2024microsporidialstromalkeratitis pages 1-1, motro2023metagenomicsequencingfor pages 1-2, saksurakan2024microsporidialstromalkeratitis pages 1-2)

## 11. Outcome and prognosis

Severity depends strongly on immune state, species and organ. Chronic diarrhea can cause dehydration, nutritional loss and functional impairment; a documented child after hematopoietic transplantation had *E. bieneusi* genotype D detectable in both stool and liver. Superficial ocular disease may recover, whereas stromal disease can threaten sight and require repeated surgery. In the **selected 21-patient surgical series**, cure was **76.2% after first surgery** and **95.2% after second surgery**; these are not all-disease survival probabilities. In the **154-patient observational transplant series**, clinical remission varied from **77.8% to 90.7%** across strategies and relapse occurred in **6.9%** overall. No validated disease-wide five-year survival, life-expectancy, disease-specific mortality or quantitative quality-of-life score was found; reporting one would falsely combine clinically different infections. (parasitologiemycologieUnknownyearfumagillinshortagehow pages 2-4, saksurakan2024microsporidialstromalkeratitis pages 1-2, mena2024enterocytozoonbieneusiinfection pages 1-2)

## 12. Treatment and current applications

**Clinical strategy:** confirm the species and infected site when feasible; correct fluid and nutritional losses; address immune dysfunction; then consider species- and organ-appropriate therapy and follow-up for symptom resolution and organism clearance. In transplant recipients, adjustment of immunosuppression must be balanced against rejection risk. In people with HIV, improving immune function through effective antiretroviral care is central, though these retrieved studies do not establish a uniform species-independent drug algorithm. Candidate NCIT clinical-intervention *labels* for later verified mapping are antiparasitic drug treatment, antiretroviral therapy, immunosuppression reduction and therapeutic keratoplasty; **NCIT identifiers were not verified**. (parasitologiemycologieUnknownyearfumagillinshortagehow pages 2-4, NCT05417815 chunk 1)

**Fumagillin versus nitazoxanide for intestinal *E. bieneusi*.** The 2024 French retrospective series compared **64** recipients managed by changing immunosuppression alone, **54** given fumagillin and **36** given nitazoxanide. Stool negativization was **91.7% with fumagillin** versus **28.6% with nitazoxanide**; relapse was **14.3% in the nitazoxanide group**. Clinical remission across strategies was **77.8%–90.7%**, without a significant between-group difference. **These are nonrandomized comparisons, not proof of a causal treatment effect.** Fumagillin availability is limited by commercial discontinuation and its use by hematologic toxicity, including thrombocytopenia/neutropenia. The authors' abstract states: “only fumagillin has demonstrated efficacy for treatment of this infection” and “Nitazoxanide had limited effectiveness.” The observational study is associated with **NCT05417815**, whose registry entry must not be treated as a randomized trial or an independent efficacy replication. [Garrouste *et al.*, published **12 December 2024**, https://doi.org/10.3389/ti.2024.13518]. (parasitologiemycologieUnknownyearfumagillinshortagehow pages 2-4, garrouste2024fumagillinshortagehow pages 1-2, NCT05417815 chunk 1)

**Albendazole and other agents.** Albendazole is used against susceptible *Encephalitozoon* infections, but **must not be assumed reliably active against *E. bieneusi***; isolated clinical improvement without stool eradication does not establish a cure. A 2024 in-vitro study of silver-containing carbene compounds in *E. intestinalis*-infected HEK-293 cultures found concentration-dependent inhibition; this is **preclinical**, not a recommended therapy. No validated human pharmacogenomic dosing marker, approved gene/RNA/cell therapy, or vaccine was established. An older albendazole interventional study appears as **NCT00002191**; its registry listing alone supplies no response rate. (kechaou2025microsporidiosisinpatients pages 6-11, angitha2026microsporidiosisanemerging pages 11-13, NCT05417815 chunk 1)

**Eye disease.** Superficial keratoconjunctivitis and deep stromal keratitis require different decisions. For refractory stromal disease, all 21 patients in the Thai series underwent surgery: **18 penetrating** and **three anterior lamellar** procedures; its authors concluded, “TPK is the preferred treatment for MSK.” This is a retrospective specialist-center experience, not a rule that all microsporidial eye infections require keratoplasty. Drug-only or topical combinations for superficial disease lack a single established cross-species consensus in the retrieved evidence. [Saksurakan *et al.*, **September 2024**, https://doi.org/10.1136/bmjophth-2023-001581]. (saksurakan2024microsporidialstromalkeratitis pages 1-2)

## 13. Prevention and public health

**Primary prevention:** limit fecal contamination of water and food, promote sanitation and hand hygiene, and use appropriate contact-lens/water precautions; investigate recreational-water exposure during ocular clusters. The 2023 *V. corneae* outbreak illustrates the operational value of linking clinical samples to environmental samples and building a targeted PCR assay. **Secondary prevention:** promptly investigate otherwise unexplained persistent diarrhea in immunosuppressed people and atypical, nonresolving keratitis; use molecular species identification where microscopy is inconclusive. **Tertiary prevention:** manage dehydration and nutrition, restore immune control where possible, monitor stool or corneal disease according to clinical context and assess relapse. These are evidence-informed strategies, **not demonstrated vaccine or population-screening programs**. No validated preventive medication, general-population asymptomatic screening program, genetic carrier screening, or approved immunization was established. (parasitologiemycologieUnknownyearfumagillinshortagehow pages 2-4, gomezromano2024moleculardetectionof pages 1-2, motro2023metagenomicsequencingfor pages 1-2)

## 14. Other species and natural disease

Animal exposure and comparative disease are relevant, but species and pathogen genotype must be separated. In the 2024 Spanish molecular survey, animal samples included dogs, cats, pigs, goats, cows and birds; *E. bieneusi* was detected in approximately **3.05% of 164 animal samples**. A 2025 ocular investigation detected *E. hellem* in clinical material and samples from associated pet parrots, supporting a plausible bird-associated route but not establishing transmission direction by itself. *E. cuniculi* and other microsporidia also occur in animal hosts; human microsporidiosis should not be conflated with every veterinary microsporidian infection, such as silkworm *Nosema bombycis*. Verified NCBITaxon, vertebrate-breed-ontology and animal ortholog-gene identifiers were unavailable from retrieved text, so no species CURIE or breed predisposition is asserted. (sun2025microsporidiakeratoconjunctivitisidentified pages 1-2, shen2024transcriptomicchangesin pages 1-2, gomezromano2024moleculardetectionof pages 4-5, gomezromano2024moleculardetectionof pages 1-2)

## 15. Model systems, applications and limitations

* **Human-cell in-vitro model:** *E. intestinalis* infection of human macrophages combined with 2025 single-cell sequencing resolved parasite-development and heterogeneous host-response states. It tests cell-autonomous immunity, **not** the full human intestinal phenotype. [Jaroenlak *et al.*, **April 2025**, https://doi.org/10.1038/s41467-025-57837-z]. (jaroenlak2025scrnasequncoversthe pages 1-2)
* **Mouse infection model:** *E. cuniculi* challenge followed by splenic T-cell single-cell profiling mapped Th1, Tfh and CD8 responses. It models systemic immunity, but intraperitoneal infection and sampling constraints limit translation to naturally acquired human gut or corneal disease. [Tang *et al.*, **April 2025**, https://doi.org/10.1038/s42003-025-07990-4]. (tang2025singlecelltranscriptionalresponses pages 6-7, tang2025singlecelltranscriptionalresponses pages 7-8)
* **Insect model:** congenitally *N. bombycis*-infected *Bombyx mori* embryos and larvae enabled paired host–parasite transcriptomics across developmental stages. It models vertical transmission and comparative immunity, **not human congenital microsporidiosis**. [Shen *et al.*, **April 2024**, https://doi.org/10.1186/s12864-024-10236-y]. (shen2024transcriptomicchangesin pages 1-2)
* **Structural model:** *V. necatrix* polar-tube germination studied by in-situ cryo-electron tomography identifies candidate conserved invasion mechanics; exact cross-species translation requires testing. [Sharma *et al.*, **February 2024**, https://doi.org/10.1371/journal.pbio.3002533]. (sharma2024ultrastructuralinsightsinto pages 1-2, sharma2024ultrastructuralinsightsinto pages 9-10)

**Knowledge-base entry boundary:** record the disease as pathogen-mediated and annotate the infecting species, organ, immune context, diagnostic method and evidence type separately. Do not populate absent human pathogenic-variant, inheritance, penetrance, universal symptom-frequency or population-incidence fields by analogy with a genetic disorder. The strongest directly applicable recent evidence is human clinical and surveillance data for intestinal or ocular disease; models explain candidate mechanisms but remain species- and system-dependent. (parasitologiemycologieUnknownyearfumagillinshortagehow pages 2-4, sharma2024ultrastructuralinsightsinto pages 1-2, saksurakan2024microsporidialstromalkeratitis pages 1-2, jaroenlak2025scrnasequncoversthe pages 1-2, wang2024globalprevalenceand pages 1-2)

References

1. (wang2024globalprevalenceand pages 1-2): Yanchun Wang, Xiao-Man Li, Xing Yang, Xiang-Yu Wang, Yong-Jie Wei, Yanan Cai, Hong-Li Geng, Xin-Bo Yang, Hai-Long Yu, Hongwei Cao, and Jing Jiang. Global prevalence and risk factors of enterocytozoon bieneusi infection in humans: a systematic review and meta-analysis. Parasite, 31:9, Feb 2024. URL: https://doi.org/10.1051/parasite/2024007, doi:10.1051/parasite/2024007. This article has 49 citations and is from a peer-reviewed journal.

2. (motro2023metagenomicsequencingfor pages 1-2): Yair Motro, Denise Wajnsztajn, Ayelet Michael-Gayego, Shubham Mathur, Roberto BM Marano, Ikram Salah, Chaggai Rosenbluh, Violeta Temper, Jacob Strahilevitz, and Jacob Moran-Gilad. Metagenomic sequencing for investigation of a national keratoconjunctivitis outbreak, israel, 2022. Eurosurveillance, Aug 2023. URL: https://doi.org/10.2807/1560-7917.es.2023.28.31.2300010, doi:10.2807/1560-7917.es.2023.28.31.2300010. This article has 9 citations and is from a domain leading peer-reviewed journal.

3. (garrouste2024fumagillinshortagehow pages 1-2): Cyril Garrouste, Philippe Poirier, Charlotte Uro-Coste, Xavier Iriart, Nassim Kamar, Julie Bonhomme, Eve Calvar, Solène Le Gal, Luca Lanfranco, Brice Autier, Lucien Rakoff, Marie-Fleur Durieux, Clément Danthu, Florent Morio, Clément Deltombe, Alicia Moreno-Sabater, Nacera Ouali, Damien Costa, Dominique Bertrand, Adélaïde Chesnay, Philippe Gatault, Meja Rabodonirina, Emmanuel Morelon, Jérôme Dumortier, Emilie Sitterlé, Anne Scemla, Samia Hamane, Laurène Cachera, Céline Damiani, Coralie Poulain, Coralie L’Ollivier, Valérie Moal, Laurence Delhaes, Hannah Kaminski, Estelle Cateau, Laure Ecotière, Julie Brunet, Sophie Caillard, Stéphane Valot, Claire Tinel, Nicolas Argy, Quentin Raimbourg, Marie Gladys Robert, Johan Noble, Aude Boignard, Françoise Botterel, Marie Matignon, Anne-Pauline Bellanger, Thomas Crépin, Jordan Leroy, Arnaud Lionet, Anne Debourgogne, Muriel Nicolas, Joëlle Claudéon, Maxime Moniot, Céline Lambert, and Céline Nourrisson. Fumagillin shortage: how to treat enterocytozoon bieneusi microsporidiosis in solid organ transplant recipients in 2024? Transplant International, Dec 2024. URL: https://doi.org/10.3389/ti.2024.13518, doi:10.3389/ti.2024.13518. This article has 6 citations and is from a peer-reviewed journal.

4. (saksurakan2024microsporidialstromalkeratitis pages 1-2): Thurdkiat Saksurakan, Vilavun Puangsricharern, Buravej Assavapongpaiboon, Thanachaporn Kittipibul, Urassaya Pattanawong, Vannarut Satitpitakul, Usanee Reinprayoon, Ngamjit Kasetsuwan, Somchai Jongwutiwes, and Wasee Tulvatana. Microsporidial stromal keratitis: treatment outcomes, clinical manifestations, confocal microscopy and histopathology findings: a retrospective observational study. BMJ Open Ophthalmology, 9:e001581, Sep 2024. URL: https://doi.org/10.1136/bmjophth-2023-001581, doi:10.1136/bmjophth-2023-001581. This article has 8 citations and is from a peer-reviewed journal.

5. (kechaou2025microsporidiosisinpatients pages 6-11): Ramzi Kechaou, Denis Magne, Yaye Senghor, Cécile Brin, Karine Louvion, Laurene Parrot, Marjolaine Morgand, Céline Nourrisson, Philippe Poirier, Jeanne Bigot, Christophe Hennequin, and Alicia Moreno-Sabater. Microsporidiosis in patients with autoimmune diseases undergoing monoclonal antibody associated therapy. Mycopathologia, 190 1:12, Jan 2025. URL: https://doi.org/10.1007/s11046-024-00918-2, doi:10.1007/s11046-024-00918-2. This article has 4 citations and is from a peer-reviewed journal.

6. (kechaou2025microsporidiosisinpatients pages 1-6): Ramzi Kechaou, Denis Magne, Yaye Senghor, Cécile Brin, Karine Louvion, Laurene Parrot, Marjolaine Morgand, Céline Nourrisson, Philippe Poirier, Jeanne Bigot, Christophe Hennequin, and Alicia Moreno-Sabater. Microsporidiosis in patients with autoimmune diseases undergoing monoclonal antibody associated therapy. Mycopathologia, 190 1:12, Jan 2025. URL: https://doi.org/10.1007/s11046-024-00918-2, doi:10.1007/s11046-024-00918-2. This article has 4 citations and is from a peer-reviewed journal.

7. (saksurakan2024microsporidialstromalkeratitis pages 1-1): Thurdkiat Saksurakan, Vilavun Puangsricharern, Buravej Assavapongpaiboon, Thanachaporn Kittipibul, Urassaya Pattanawong, Vannarut Satitpitakul, Usanee Reinprayoon, Ngamjit Kasetsuwan, Somchai Jongwutiwes, and Wasee Tulvatana. Microsporidial stromal keratitis: treatment outcomes, clinical manifestations, confocal microscopy and histopathology findings: a retrospective observational study. BMJ Open Ophthalmology, 9:e001581, Sep 2024. URL: https://doi.org/10.1136/bmjophth-2023-001581, doi:10.1136/bmjophth-2023-001581. This article has 8 citations and is from a peer-reviewed journal.

8. (parasitologiemycologieUnknownyearfumagillinshortagehow pages 2-4): CHU Parasitologie-Mycologie and CHU de Néphrologie. Fumagillin shortage: how to treat. Unknown journal, Unknown year.

9. (sun2025microsporidiakeratoconjunctivitisidentified pages 1-2): Zhengze Sun, Pei Zhang, Yingyu Li, Canxuan Zhang, Yi-Yun Liu, Bai-Kai Ma, Qian-Qian Lan, and H. Qi. Microsporidia keratoconjunctivitis identified as an emerging zoonotic threat from pet parrots: clinical and metagenomic next-generation sequencing evidence. Virulence, Dec 2025. URL: https://doi.org/10.1080/21505594.2025.2605385, doi:10.1080/21505594.2025.2605385. This article has 4 citations and is from a peer-reviewed journal.

10. (saksurakan2024microsporidialstromalkeratitis media b9f8da14): Thurdkiat Saksurakan, Vilavun Puangsricharern, Buravej Assavapongpaiboon, Thanachaporn Kittipibul, Urassaya Pattanawong, Vannarut Satitpitakul, Usanee Reinprayoon, Ngamjit Kasetsuwan, Somchai Jongwutiwes, and Wasee Tulvatana. Microsporidial stromal keratitis: treatment outcomes, clinical manifestations, confocal microscopy and histopathology findings: a retrospective observational study. BMJ Open Ophthalmology, 9:e001581, Sep 2024. URL: https://doi.org/10.1136/bmjophth-2023-001581, doi:10.1136/bmjophth-2023-001581. This article has 8 citations and is from a peer-reviewed journal.

11. (saksurakan2024microsporidialstromalkeratitis media 11572b9b): Thurdkiat Saksurakan, Vilavun Puangsricharern, Buravej Assavapongpaiboon, Thanachaporn Kittipibul, Urassaya Pattanawong, Vannarut Satitpitakul, Usanee Reinprayoon, Ngamjit Kasetsuwan, Somchai Jongwutiwes, and Wasee Tulvatana. Microsporidial stromal keratitis: treatment outcomes, clinical manifestations, confocal microscopy and histopathology findings: a retrospective observational study. BMJ Open Ophthalmology, 9:e001581, Sep 2024. URL: https://doi.org/10.1136/bmjophth-2023-001581, doi:10.1136/bmjophth-2023-001581. This article has 8 citations and is from a peer-reviewed journal.

12. (gomezromano2024moleculardetectionof pages 1-2): María Teresa Gómez-Romano, Manuel Antonio Rodríguez-Iglesias, and Fátima Galán-Sánchez. Molecular detection of cryptosporidium spp. and microsporidia in human and animal stool samples. Microorganisms, 12:918, Apr 2024. URL: https://doi.org/10.3390/microorganisms12050918, doi:10.3390/microorganisms12050918. This article has 2 citations.

13. (mena2024enterocytozoonbieneusiinfection pages 1-2): Cristian Javier Mena, Magalí Pérez Garófalo, Juliana Perazzo, Carolina Epelbaum, Gonzalo Castro, Paola Sicilia, Andrés Barnes, Lorena Guasconi, Verónica L. Burstein, Ignacio Beccacece, Mariel A. Almeida, Laura Cervi, Monica Santin, and Laura S. Chiapello. Enterocytozoon bieneusi infection after hematopoietic stem cell transplant in child, argentina. Emerging Infectious Diseases, 30:613-616, Mar 2024. URL: https://doi.org/10.3201/eid3003.231580, doi:10.3201/eid3003.231580. This article has 7 citations and is from a domain leading peer-reviewed journal.

14. (sharma2024ultrastructuralinsightsinto pages 1-2): Himanshu Sharma, Nathan Jespersen, Kai Ehrenbolger, Lars-Anders Carlson, and Jonas Barandun. Ultrastructural insights into the microsporidian infection apparatus reveal the kinetics and morphological transitions of polar tube and cargo during host cell invasion. Feb 2024. URL: https://doi.org/10.1371/journal.pbio.3002533, doi:10.1371/journal.pbio.3002533. This article has 18 citations and is from a highest quality peer-reviewed journal.

15. (fayet2024newinsightsinto pages 14-14): Maurine Fayet, Mengxian Long, Bing Han, Abdel Belkorchia, Frédéric Delbac, and Valerie Polonais. New insights into microsporidia polar tube function and invasion mechanism. Journal of Eukaryotic Microbiology, Jul 2024. URL: https://doi.org/10.1111/jeu.13043, doi:10.1111/jeu.13043. This article has 15 citations and is from a peer-reviewed journal.

16. (shen2024transcriptomicchangesin pages 1-2): Zigang Shen, Zhuojun Ke, Qiong Yang, Samson Teweldeberhan Ghebremichael, Tangxin Li, Tian Li, Jie Chen, Xianzhi Meng, Heng Xiang, Chunfeng Li, Zeyang Zhou, Guoqing Pan, and Ping Chen. Transcriptomic changes in the microsporidia proliferation and host responses in congenitally infected embryos and larvae. BMC Genomics, Apr 2024. URL: https://doi.org/10.1186/s12864-024-10236-y, doi:10.1186/s12864-024-10236-y. This article has 5 citations and is from a peer-reviewed journal.

17. (gomezromano2024moleculardetectionof pages 4-5): María Teresa Gómez-Romano, Manuel Antonio Rodríguez-Iglesias, and Fátima Galán-Sánchez. Molecular detection of cryptosporidium spp. and microsporidia in human and animal stool samples. Microorganisms, 12:918, Apr 2024. URL: https://doi.org/10.3390/microorganisms12050918, doi:10.3390/microorganisms12050918. This article has 2 citations.

18. (sharma2024ultrastructuralinsightsinto pages 9-10): Himanshu Sharma, Nathan Jespersen, Kai Ehrenbolger, Lars-Anders Carlson, and Jonas Barandun. Ultrastructural insights into the microsporidian infection apparatus reveal the kinetics and morphological transitions of polar tube and cargo during host cell invasion. Feb 2024. URL: https://doi.org/10.1371/journal.pbio.3002533, doi:10.1371/journal.pbio.3002533. This article has 18 citations and is from a highest quality peer-reviewed journal.

19. (jaroenlak2025scrnasequncoversthe pages 1-2): Pattana Jaroenlak, Kacie L. McCarty, Bo Xia, Cherry Lam, Erin E. Zwack, Nadia L. Almasri, Joseph Sudar, Maelle Aubry, Itai Yanai, Gira Bhabha, and Damian C. Ekiert. Scrna-seq uncovers the transcriptional dynamics of encephalitozoon intestinalis parasites in human macrophages. Nature Communications, Apr 2025. URL: https://doi.org/10.1038/s41467-025-57837-z, doi:10.1038/s41467-025-57837-z. This article has 10 citations and is from a highest quality peer-reviewed journal.

20. (tang2025singlecelltranscriptionalresponses pages 6-7): Yunlin Tang, Lu Cao, Jiangyan Jin, Tangxin Li, Yebo Chen, Yishan Lu, Tian Li, Louis M. Weiss, Guoqing Pan, Jialing Bao, and Zeyang Zhou. Single-cell transcriptional responses of t cells during microsporidia infection. Communications Biology, Apr 2025. URL: https://doi.org/10.1038/s42003-025-07990-4, doi:10.1038/s42003-025-07990-4. This article has 9 citations and is from a peer-reviewed journal.

21. (tang2025singlecelltranscriptionalresponses pages 7-8): Yunlin Tang, Lu Cao, Jiangyan Jin, Tangxin Li, Yebo Chen, Yishan Lu, Tian Li, Louis M. Weiss, Guoqing Pan, Jialing Bao, and Zeyang Zhou. Single-cell transcriptional responses of t cells during microsporidia infection. Communications Biology, Apr 2025. URL: https://doi.org/10.1038/s42003-025-07990-4, doi:10.1038/s42003-025-07990-4. This article has 9 citations and is from a peer-reviewed journal.

22. (wang2024globalprevalenceand pages 6-8): Yanchun Wang, Xiao-Man Li, Xing Yang, Xiang-Yu Wang, Yong-Jie Wei, Yanan Cai, Hong-Li Geng, Xin-Bo Yang, Hai-Long Yu, Hongwei Cao, and Jing Jiang. Global prevalence and risk factors of enterocytozoon bieneusi infection in humans: a systematic review and meta-analysis. Parasite, 31:9, Feb 2024. URL: https://doi.org/10.1051/parasite/2024007, doi:10.1051/parasite/2024007. This article has 49 citations and is from a peer-reviewed journal.

23. (NCT05417815 chunk 1):  Interest of Nitazoxanide Treatment of Enterocytozoon Bieneusi Intestinal Microsporidiosis. University Hospital, Clermont-Ferrand. 2022. ClinicalTrials.gov Identifier: NCT05417815

24. (angitha2026microsporidiosisanemerging pages 11-13): K P Angitha, Nishant Verma, and Bijay Ranjan Mirdha. Microsporidiosis: an emerging opportunistic parasitic infection. Tropical Parasitology, 16(1):3-19, Jan 2026. URL: https://doi.org/10.4103/tp.tp\_71\_25, doi:10.4103/tp.tp\_71\_25. This article has 8 citations.

## Artifacts

- [Edison artifact artifact-00](Microsporidiosis-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000043 I have provided two cropped figures illustrating both the clinical appearance and histopathology of microsporidial stromal keratiti](Microsporidiosis-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 14 |
| On topic | 3 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `DOI:10.1371/journal.pbio.3002533` (8 mentions) - Ultrastructural insights into the microsporidian infection apparatus reveal the kinetics and morphological transitions of polar tube and cargo during host cell invasion
  - shared terms: infection

Weighed against this report's own most characteristic terms: `disease`, `human`, `infection`, `bieneusi`, `clinical`, `intestinal`, `patient`, `stromal`, `diarrhea`, `specie`, `ocular`, `stool`, `corneal`, `keratitis`, `parasitologiemycologieunknownyearfumagillinshortagehow`, `keratoconjunctivitis`, `exposure`, `immune`, `parasite`, `established`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 2 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0005846` (1 mention) - the report calls it "microsporidiosis; identifier supplied in the disease specification"; MONDO calls it **microsporidiosis**