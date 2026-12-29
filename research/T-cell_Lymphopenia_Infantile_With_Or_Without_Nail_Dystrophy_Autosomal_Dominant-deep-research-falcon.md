---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-12T09:06:58.568988'
end_time: '2026-12-12T09:14:44.077285'
duration_seconds: 465.51
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: T-cell Lymphopenia, Infantile, With or Without Nail Dystrophy, Autosomal
    Dominant
  mondo_id: MONDO:0032928
  category: Genetic
  causal_genes: FOXN1
  omim_id: OMIM:618806
  synonyms: FOXN1 haploinsufficiency; heterozygous FOXN1 deficiency; TLIND
provider_config:
  trajectory_id: f23c0f15-9a21-4b46-b0b4-99da4c4f62f8
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: f23c0f15-9a21-4b46-b0b4-99da4c4f62f8
trajectory_id: f23c0f15-9a21-4b46-b0b4-99da4c4f62f8
answer_status: successful
citation_count: 72
reference_validation:
  total_references: 16
  verified: 16
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 16
  on_topic: 9
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  not_configured: 2
  not_configured_terms:
  - OMIM:618806
  - OMIM:601705
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: T-cell_Lymphopenia_Infantile_With_Or_Without_Nail_Dystrophy_Autosomal_Dominant-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: T-cell_Lymphopenia_Infantile_With_Or_Without_Nail_Dystrophy_Autosomal_Dominant-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000042 The requested panels D-H from Figure
    2 show age-dependent T cell counts in individuals with heterozygous FOXN1 variants.
    Specifical'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** T-cell Lymphopenia, Infantile, With or Without Nail Dystrophy, Autosomal Dominant
- **MONDO ID:** MONDO:0032928 (if available)
- **Causal gene(s):** FOXN1
- **OMIM:** OMIM:618806
- **Synonyms:** FOXN1 haploinsufficiency; heterozygous FOXN1 deficiency; TLIND
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **T-cell Lymphopenia, Infantile, With or Without Nail Dystrophy, Autosomal Dominant** covering all of the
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

# Disease-characteristics report: autosomal-dominant FOXN1-associated infantile T-cell lymphopenia

**The causal gene is FOXN1.** T-cell lymphopenia, infantile, with or without nail dystrophy, autosomal dominant—also called *FOXN1 haploinsufficiency*, *heterozygous FOXN1 deficiency*, or *TLIND*—is an inborn error of thymic epithelial development associated with pathogenic **monoallelic** FOXN1 variants. It typically presents with low newborn-screening T-cell receptor excision circles (TRECs), reduced circulating T cells, particularly CD8⁺ and naïve T cells, and sometimes subtle nail dystrophy. Severity ranges from clinically well carriers to profound infantile lymphopenia; improvement with age is common but **not assured**. This entry concerns the user-specified **MONDO:0032928** and **OMIM:618806**, *not* biallelic FOXN1-related nude/severe combined immunodeficiency (SCID; OMIM:601705). (bosticardo2019heterozygousfoxn1variants pages 1-2, bosticardo2019heterozygousfoxn1variants pages 6-9, mustillo2023clinicalpracticeguidelines pages 4-5, pasternak2024utilizationofnextgeneration pages 1-2, martinsen2026casereportstriking pages 1-2)

**Evidence and terminology note.** The evidence below consists mainly of published, aggregated disease cohorts, retrospectively abstracted clinical records, individual case reports, mouse experiments, and cell-line assays—not access to individual electronic health records. **MONDO:0032928 was supplied in the question**, rather than independently checked against a live ontology record. No disease-specific Orphanet, ICD-10/ICD-11, or MeSH identifier, or independently verified HP, GO, CL, UBERON, CHEBI, NCIT, HGNC, or NCBITaxon identifier, could be established with the available retrieval tools. Accordingly, no unverified ontology CURIE is assigned; candidate *labels* for later ontology matching are specified without fabricated identifiers. Published sample proportions are ascertainment-dependent, not population prevalence. (bosticardo2019heterozygousfoxn1variants pages 1-2, giardino2021expandingthenude pages 1-2, pasternak2024utilizationofnextgeneration pages 1-2)

The following primary-study comparison provides the principal numerical evidence. The severe kindred reported by Giardino and colleagues overlaps an earlier series and must not be counted twice. (bosticardo2019heterozygousfoxn1variants pages 3-4, giardino2021expandingthenude pages 1-2, giardino2021expandingthenude pages 5-6)

| Study | Ascertainment / sample | Quantitative clinical and immunological findings | Interpretation / limitations |
|---|---|---|---|
| **Bosticardo et al. (2019)**. [DOI: 10.1016/j.ajhg.2019.07.014](https://doi.org/10.1016/j.ajhg.2019.07.014) | 25 pediatric heterozygotes: 21 found through low-TREC newborn screening and 4 through lymphopenia or clinical presentation; 22 adult heterozygotes, including 5 parents and 17 carriers of p.Arg255*. | Infections in **18/25 children (72%)**; nail dystrophy in **10/25 children (40%)** and **15/22 adults (68.2%)**; absent or reduced thymic shadow in **10/13** imaged children. Three children underwent HSCT; two remained T-cell lymphopenic despite engraftment, and one died after transplant. CD4 counts tended to improve with age, whereas CD8 and naïve-CD8 lymphopenia often persisted. (bosticardo2019heterozygousfoxn1variants pages 4-5, bosticardo2019heterozygousfoxn1variants pages 5-6, bosticardo2019heterozygousfoxn1variants pages 6-9) | Foundational disease cohort supporting FOXN1 dosage sensitivity. Variants were predominantly predicted loss-of-function, but selected C-terminal alleles could have dominant-negative effects. Clinically ascertained severe cases and newborn-screened cases were combined, so frequencies may not represent population penetrance. |
| **Giardino et al. (2021)**. [DOI: 10.1007/s10875-021-00967-y](https://doi.org/10.1007/s10875-021-00967-y) | International series of 18 FOXN1-deficient patients, including **5 heterozygotes from one family** carrying p.Pro465Argfs*82. | Four of five heterozygotes had alopecia limited to the eyebrows; all five had nail dystrophy. The family included severe early CID, infections, autoimmunity, and EBV-associated lymphoma. (giardino2021expandingthenude pages 2-5, giardino2021expandingthenude pages 5-6) | The five heterozygotes substantially overlap the severe family reported by Bosticardo et al.; these samples must **not** be added as an independent cohort. Authors proposed allele-specific negative dominance or an additional undetected variant. |
| **Rota et al. (2021)**. [DOI: 10.1126/sciadv.abj9247](https://doi.org/10.1126/sciadv.abj9247) | **Three heterozygous relatives from one kindred** with c.1370delA, p.His457Profs*93, designated Δ550 FOXN1; supported by engineered human TECs and an orthologous knock-in mouse model. | Heterozygotes had athymia and severe lymphopenia; the index case lacked TRECs and had restricted TCR diversity. Mutant FOXN1 retained regulatory-site occupancy but lacked transcriptional activity, interfered with wild-type multimers, and reduced wild-type nuclear condensates. (rota2021foxn1formshigherorder pages 1-2, rota2021foxn1formshigherorder pages 2-3, rota2021foxn1formshigherorder pages 4-5) | Demonstrates an allele-specific **dominant-negative** mechanism distinct from ordinary haploinsufficiency. This unusually severe kindred should not define the typical course of OMIM 618806. |
| **Pasternak et al. (2024)**. [DOI: 10.1016/j.jacig.2024.100267](https://doi.org/10.1016/j.jacig.2024.100267) | Five children detected by low-TREC newborn screening; median follow-up **6.5 years**. Variants were p.Ala283Val, p.Arg320Trp, c.927+1G>C, p.Asn349Ilefs*201, and de novo p.Gln489Argfs*61. | All five initially had CD3 lymphopenia; **3/5** remained low or borderline-low at last follow-up. Initially reduced PHA responses in three normalized from approximately 10 months. **0/5 children and 0/available parents had nail dystrophy or alopecia.** One child had recurrent respiratory infections; the other four were clinically well apart from eczema in two. (pasternak2024utilizationofnextgeneration pages 1-2, pasternak2024utilizationofnextgeneration pages 3-4, pasternak2024utilizationofnextgeneration pages 4-5, pasternak2024utilizationofnextgeneration pages 8-9) | WES or WGS excluded alternative major variants and supported conservative management, even in one SCID-like infant. The cohort was small, and incomplete penetrance was evident because several variants were inherited from clinically well parents. |
| **Voss et al. (2024)**. [DOI: 10.4049/immunohorizons.2400006](https://doi.org/10.4049/immunohorizons.2400006) | Fraternal twins and their father carrying c.1205del, p.Pro402Leufs*148. | At younger than 1 month, the boy had **86 CD3 cells/µL** and undetectable TRECs; the girl had **514 CD3 cells/µL** and **4,081 TRECs per 10⁶ T cells**. Their father had **1,176 CD3 cells/µL**, only 22% naïve CD4 and 48% naïve CD8 cells, and nail dystrophy. Both twins remained lymphopenic at 23 months. (voss2024peripheraltcell pages 1-2, voss2024peripheraltcell pages 3-5) | Deep immune profiling found depleted naïve compartments and abnormal CCR7 expression. Cell-line assays showed target-specific loss and interference with wild-type FOXN1, suggesting a mechanism more complex than uniform haploinsufficiency; only one family was studied. |
| **Duintjer et al. (2026)**. [DOI: 10.70962/jhi.20250205](https://doi.org/10.70962/jhi.20250205) | Six heterozygous FOXN1 cases among 130 newborn referrals during 6.5 years of Dutch TREC screening. | Only **1/6** reportedly experienced recurrent infections. Three normalized T-cell counts after age one; one remained on antibacterial prophylaxis because CD4 counts stayed below 400/µL. No nail dystrophy was observed. Five documented MMR vaccinations were tolerated; three varicella infections required no treatment and caused no complications. (duintjer2026managingnonscidt pages 5-6, duintjer2026managingnonscidt pages 3-4, duintjer2026managingnonscidt pages 1-2) | Population-screen follow-up supports incomplete penetrance and generally conservative management. The six-of-130 figure is a proportion among screen-positive referrals, not birth prevalence, and individual follow-up was heterogeneous. |
| **Marakhonov et al. (2026)**. [DOI: 10.3389/fimmu.2026.1742811](https://doi.org/10.3389/fimmu.2026.1742811) | Nationwide Russian TREC/KREC screening of approximately 2.3 million newborns identified **7 newborns** with heterozygous FOXN1 variants. | All seven had syndromic combined-immunodeficiency phenotypes; **4/7** variants were inherited from an apparently healthy parent, **1/7** was de novo, and segregation was unavailable in two families. (marakhonov2026first2yearexperience pages 6-9) | The observed count is a **screen-detection rate**, not a validated disease incidence: case definition, variant pathogenicity, ascertainment thresholds, and penetrance constrain interpretation. |
| **Martinsen et al. (2026)**. [DOI: 10.3389/fimmu.2026.1885561](https://doi.org/10.3389/fimmu.2026.1885561) | Index infant plus affected relatives across a four-generation family carrying c.1391delC, p.Pro464Leufs*86. | Index infant: absent TRECs; CD3 **22**, CD4 **19**, and CD8 **3 cells/µL** at one week; dystrophic toenails and nonvisualized thymus. Counts rose but remained subnormal and fluctuated through age five; autoimmune hyperthyroidism developed. Relatives ranged from nail dystrophy alone to recurrent infections, autoimmune cytopenias, a CVID-like phenotype, and lymphoma. (martinsen2026casereportstriking pages 1-2, martinsen2026casereportstriking pages 2-3, martinsen2026casereportstriking pages 3-4) | Demonstrates striking intrafamilial variability and possible dominant-negative behavior, but functional validation of that mechanism was not performed. A single family cannot establish complication rates or malignancy risk. |


*Table: Primary human studies defining the clinical spectrum, immunophenotype, natural history, and allele-specific mechanisms of heterozygous FOXN1 deficiency. Overlapping cohorts and screening-derived counts are identified to prevent inflated case totals or unsupported incidence estimates.*

## 1. Disease information

FOXN1 is a forkhead-family transcription factor required for maturation and maintenance of thymic epithelial cells (TECs), which provide the nonhematopoietic environment for T-cell production and selection. The dominant condition is best described as **FOXN1-associated thymic developmental deficiency with variable infantile T-cell lymphopenia**, rather than assuming that every low-TREC infant has classical hematopoietic SCID or complete athymia. The OMIM and MONDO disease identifiers above identify the intended phenotype; neither an Orphanet number nor a specific billing-code equivalent was verified. The first defining multicenter investigation assessed **25 children**, including **21 detected by newborn screening**, and **22 adult heterozygotes**. (bosticardo2019heterozygousfoxn1variants pages 1-2, bosticardo2019heterozygousfoxn1variants pages 4-5, mustillo2023clinicalpracticeguidelines pages 4-5)

## 2. Etiology, risks, protection, and gene–environment interactions

**Established initiating factor:** a pathogenic germline FOXN1 variant affecting one allele, inherited in an autosomal-dominant family or arising de novo. Examples include heterozygous frameshift, nonsense, donor-splice, and functionally relevant missense variants. Reduced effective FOXN1 activity is an experimentally supported mechanism; selected C-terminal variants instead interfere with wild-type protein and act **dominant negatively**. Thus, “haploinsufficiency” is useful for many cases but is not a universal molecular explanation. The 2024 five-child study documented a de novo p.Gln489Argfs*61 variant alongside variants inherited from parents who were clinically well, demonstrating incomplete or variable clinical penetrance. (bosticardo2019heterozygousfoxn1variants pages 4-5, rota2021foxn1formshigherorder pages 2-3, rota2021foxn1formshigherorder pages 4-5, pasternak2024utilizationofnextgeneration pages 5-7, pasternak2024utilizationofnextgeneration pages 8-9)

**Risk modifiers:** family history and the particular allele matter, but a validated variant-specific severity model is lacking. In a 2026 Russian newborn-screening series, **four of seven** FOXN1 variants were inherited from apparently healthy parents, one arose de novo, and parental information was unavailable for two. In a separate 2026 Norwegian family, relatives with the same allele ranged from mild nail findings to persistent immune abnormalities. These findings suggest additional genetic or environmental modifiers; **none has been established as a reproducible FOXN1-disease modifier**. The rare p.Arg255* allele was studied in 17 adults from Acerno, Italy, but this observation alone does not establish a population-wide founder frequency. Consanguinity primarily increases the possibility of **biallelic**, rather than the target autosomal-dominant, FOXN1 disease. (bosticardo2019heterozygousfoxn1variants pages 1-2, pasternak2024utilizationofnextgeneration pages 8-9, marakhonov2026first2yearexperience pages 6-9, martinsen2026casereportstriking pages 2-3, martinsen2026casereportstriking pages 3-4)

**Non-genetic factors:** respiratory and opportunistic pathogens can produce clinically important complications *after* lymphopenia develops; they do **not** cause the inherited FOXN1 lesion. Prematurity, maternal medication exposure, and other causes of low TRECs are differential diagnoses or confounders, not demonstrated causes of FOXN1 deficiency. Maternal diabetes, retinoid exposure, and alcohol are recognized considerations in *other* thymic-development defects, but no FOXN1-specific gene–environment interaction or exposure-dependent penetrance has been demonstrated. No protective allele, diet, exercise program, smoking modification, chemical exposure, or validated preventive nutrient for the genetic disorder was identified. Reducing infection exposure and adjusting vaccines are **complication prevention**, not prevention of inheriting disease. (mustillo2023clinicalpracticeguidelines pages 5-7, pasternak2024utilizationofnextgeneration pages 8-9, soomann2025naturalhistoryof pages 1-2, marakhonov2026first2yearexperience pages 4-6)

## 3. Phenotypes and quality-of-life consequences

The most useful phenotype descriptions are **laboratory T-cell lymphopenia**, **low TRECs/reduced recent thymic emigrants**, **reduced naïve T cells**, **CD8⁺ lymphopenia**, **thymic hypoplasia or reduced radiographic shadow**, **nail dystrophy**, **recurrent respiratory infection**, and, less consistently, **eczema**, **alopecia or thin hair**, **immune dysregulation**, and **infection-associated complications**. These are proposed labels for future HPO mapping, *not* independently verified HP codes. Age at recognition is usually neonatal if TREC screening is available; mildly affected relatives may first be recognized in adulthood. (bosticardo2019heterozygousfoxn1variants pages 1-2, bosticardo2019heterozygousfoxn1variants pages 4-5, bosticardo2019heterozygousfoxn1variants pages 6-9, pasternak2024utilizationofnextgeneration pages 3-4, martinsen2026casereportstriking pages 2-3)

| Phenotype and type | Frequency, timing, and course in directly studied heterozygotes | Functional impact and interpretation |
|---|---|---|
| **Low TRECs and reduced CD3⁺, CD4⁺, CD8⁺/naïve T cells**; laboratory abnormality | Defining features in screened infants: 21/25 children in the 2019 series entered via low-TREC screening; all five children in the 2024 longitudinal cohort initially had low CD3⁺ counts. CD4⁺ counts often rise with age; CD8⁺ and naïve-CD8⁺ deficits can persist into adulthood. These are selected samples, **not penetrance estimates**. (bosticardo2019heterozygousfoxn1variants pages 4-5, bosticardo2019heterozygousfoxn1variants pages 6-9, pasternak2024utilizationofnextgeneration pages 1-2, pasternak2024utilizationofnextgeneration pages 3-4) | Variable infection-related burden and need for repeated laboratory review; a low TREC is a screen for impaired thymic output, **not a FOXN1-specific diagnostic test**. (mustillo2023clinicalpracticeguidelines pages 8-10, mustillo2023clinicalpracticeguidelines pages 10-12) |
| **Absent or reduced thymic shadow**; imaging sign | **10/13** imaged children in the 2019 series had an absent or reduced shadow; three had a normal-sized shadow. A nonvisualized thymus does **not**, by itself, prove complete athymia. (bosticardo2019heterozygousfoxn1variants pages 4-5, mustillo2023clinicalpracticeguidelines pages 4-5) | Severe neonatal findings prompt urgent differentiation of SCID, thymic hypoplasia, and congenital athymia. (mustillo2023clinicalpracticeguidelines pages 8-10, mustillo2023clinicalpracticeguidelines pages 10-12) |
| **Nail dystrophy**, often subtle/toenail-predominant; physical sign | **10/25 children (40%)** and **15/22 adults (68.2%)** in the 2019 cohort; **0/5 children** in the 2024 series. A severely affected family is enriched for nail findings, so its proportion should not be generalized. (bosticardo2019heterozygousfoxn1variants pages 4-5, bosticardo2019heterozygousfoxn1variants pages 9-11, pasternak2024utilizationofnextgeneration pages 3-4, giardino2021expandingthenude pages 5-6) | Usually a diagnostic clue rather than a quantified disability; nail-specific quality-of-life scores are unavailable. (bosticardo2019heterozygousfoxn1variants pages 9-11) |
| **Recurrent or clinically significant infection**; symptom/complication | Reported in **18/25 children (72%)** in the clinically enriched 2019 series; five had pneumonia, two prolonged norovirus diarrhea, and five recurrent severe infections. Only **one of five** children in the 2024 series had recurrent infections; in the 2026 Dutch FOXN1 screen cohort, **one of six** reportedly had recurrent infections. (bosticardo2019heterozygousfoxn1variants pages 4-5, pasternak2024utilizationofnextgeneration pages 3-4, duintjer2026managingnonscidt pages 5-6) | Can entail hospitalization, missed school, antimicrobial therapy, and—in profound cases—protective isolation; these outcomes were **not** measured with standardized FOXN1-specific quality-of-life instruments. (pasternak2024utilizationofnextgeneration pages 3-4, martinsen2026casereportstriking pages 2-3) |
| **Eczema/skin changes and hair changes**; physical signs | Eczema/atopic skin findings occurred in **7/25 children** and **5/22 adults** in 2019; thin hair occurred in two children. **No child in that cohort had alopecia universalis**. Two of five 2024 children had mild eczema without alopecia. (bosticardo2019heterozygousfoxn1variants pages 4-5, pasternak2024utilizationofnextgeneration pages 3-4) | Variable; complete congenital alopecia is more characteristic of biallelic nude SCID. (bosticardo2019heterozygousfoxn1variants pages 1-2, giardino2021expandingthenude pages 1-2) |
| **Autoimmunity, immune cytopenias, EBV-associated lymphoma**; uncommon complications | One child in the 2019 series had severe thrombocytopenia, and one developed EBV-positive diffuse large B-cell lymphoma. The 2026 Norwegian family reported autoimmune thyroid disease, autoimmune cytopenias, and lymphoma in different relatives. **Lifetime probabilities and causal cancer risk remain unknown.** (bosticardo2019heterozygousfoxn1variants pages 4-5, giardino2021expandingthenude pages 5-6, martinsen2026casereportstriking pages 3-4) | Potentially major morbidity, but affected kindreds and individual cases cannot establish that all FOXN1 heterozygotes require cancer surveillance beyond clinically indicated care. (bosticardo2019heterozygousfoxn1variants pages 4-5, martinsen2026casereportstriking pages 3-4) |

One especially important counterexample to an invariably transient course is a 2026 index patient whose CD3⁺ count was **22 cells/µL at one week**, **436 cells/µL at 18 months**, and **337 cells/µL at five years**, with intervening fluctuation and autoimmune hyperthyroidism. The detailed serial measurements support individual follow-up rather than discharge solely because counts initially rise. (martinsen2026casereportstriking pages 1-2, martinsen2026casereportstriking pages 2-3, martinsen2026casereportstriking pages 3-4)

## 4. Genetic and molecular information

**Gene/protein:** FOXN1, a nuclear forkhead DNA-binding transcription factor. The retrieved 2024 study describes a **648-amino-acid** protein with a forkhead DNA-binding region and C-terminal transactivation region. FOXN1 recognizes the **GACGC** DNA motif; p.Arg320Trp disrupts a residue involved in motif recognition. Germline variants predominate in the reported hereditary disorder; somatic FOXN1 alterations are **not** an established cause of this congenital phenotype. A verified HGNC CURIE, gene OMIM identifier, and ClinVar record-by-record assertion were not obtained, so none is asserted. (giardino2021expandingthenude pages 2-5, rota2021foxn1formshigherorder pages 1-2, pasternak2024utilizationofnextgeneration pages 5-7, pasternak2024utilizationofnextgeneration pages 8-9)

**Human examples, using the transcript reported in each source:** p.Arg255* (c.763C>T), p.Arg320Trp (c.958C>T), c.927+1G>C affecting a donor splice site, p.Pro402Leufs*148 (c.1205del), and p.Gln489Argfs*61 (c.1465del). The five 2024 patients also carried p.Ala283Val (c.848C>T) and p.Asn349Ilefs*201 (c.1046del). The 2026 Norwegian family carried **NM_003593.2:c.1391delC, p.(Pro464Leufs*86)**. Confirm transcript accession, genome build, segregation, and independently reviewed classification before depositing any of these as unequivocally pathogenic in a clinical variant database: the 2024 twins’ c.1205del was initially reported as a **variant of uncertain significance**, then functionally investigated, while p.Ala283Val was supported partly by computational predictions. A low population frequency is supporting evidence, **not** sufficient on its own for ACMG/AMP pathogenicity. (bosticardo2019heterozygousfoxn1variants pages 2-3, bosticardo2019heterozygousfoxn1variants pages 3-4, voss2024peripheraltcell pages 1-2, pasternak2024utilizationofnextgeneration pages 5-7, pasternak2024utilizationofnextgeneration pages 8-9, martinsen2026casereportstriking pages 2-3)

In the 2019 cohort, **20 distinct variants** were tabulated across children and adults: **13 frameshift, four missense, two nonsense, and one splice-site** variants. Seventeen were absent from the then-consulted gnomAD/1000 Genomes datasets; three had extremely low reported minor-allele frequencies, with the tabulated **p.Arg320Trp ≈3.19 × 10⁻⁵** and **p.Arg255* ≈3.98 × 10⁻⁶** in gnomAD v2.1.1. These are historical database values, not verified contemporary ancestry-specific frequencies. Several alleles may produce a stable truncated protein instead of simple nonsense-mediated decay; **p.His457Profs*93** in the 2021 dominant-negative family is an experimentally characterized example. No established modifying locus, FOXN1-specific disease methylation signature, pathogenic epigenetic mechanism, or recurrent large-scale FOXN1-containing chromosomal rearrangement was verified. (bosticardo2019heterozygousfoxn1variants pages 3-4, bosticardo2019heterozygousfoxn1variants pages 4-5, bosticardo2019heterozygousfoxn1variants pages 9-11, rota2021foxn1formshigherorder pages 2-3, rota2021foxn1formshigherorder pages 4-5)

## 5. Environmental and infectious information

This is **not an infectious, toxic, occupational, radiation-induced, or lifestyle-caused disease**. Pathogens observed in affected children include respiratory viruses such as rhinovirus and respiratory syncytial virus, influenza, norovirus, cytomegalovirus, and Epstein–Barr virus; their role is as infections or potential complications in hosts with variable immune impairment, **not as causal agents of the FOXN1 genotype**. Infection frequency is strongly influenced by ascertainment and precautions taken after an abnormal newborn screen. There are no disease-specific data linking smoking, diet, alcohol, exercise, environmental pollutants, or nutrient levels to penetrance or demonstrating an exposure that protects against inheritance. (bosticardo2019heterozygousfoxn1variants pages 3-4, bosticardo2019heterozygousfoxn1variants pages 4-5, pasternak2024utilizationofnextgeneration pages 3-4, pasternak2024utilizationofnextgeneration pages 7-8)

## 6. Mechanism and pathophysiology

**Ordered causal chain; evidence type and inferential steps are explicit:**

1. A pathogenic **heterozygous FOXN1 lesion** **leads to** reduced effective transcription-factor activity in developing or postnatal TECs (**human genetics plus mouse/cell-line experiments**). For a subset of C-terminal alleles, preserved mutant protein **instead leads to** competitive inhibition of wild-type FOXN1 in DNA-associated nuclear condensates (**allele-specific cell and mouse evidence**). (bosticardo2019heterozygousfoxn1variants pages 1-2, rota2021foxn1formshigherorder pages 2-3, rota2021foxn1formshigherorder pages 4-5, voss2024peripheraltcell pages 5-7)
2. Altered FOXN1 activity **leads to** decreased expression of TEC developmental, progenitor-recruitment, and thymocyte-selection targets and **results in** delayed TEC maturation; the strongest gene-expression and TEC-subset demonstration is in **Foxn1-mutant mice**, not patient thymus biopsies. (bosticardo2019heterozygousfoxn1variants pages 1-2, bosticardo2019heterozygousfoxn1variants pages 6-9, bosticardo2019heterozygousfoxn1variants pages 9-11)
3. **Branch A—production:** defective TEC signaling **leads to** reduced early thymic progenitor representation and thymopoiesis, which **results in** low TRECs and reduced circulating naïve CD4⁺ and CD8⁺ T cells. Mouse ETP reduction and human T-cell/TREC abnormalities are observed; the full cross-species causal bridge is **inferred**. (bosticardo2019heterozygousfoxn1variants pages 1-2, bosticardo2019heterozygousfoxn1variants pages 6-9, mustillo2023clinicalpracticeguidelines pages 8-10)
4. **Branch B—selection/tolerance:** altered cortical and medullary TEC differentiation **leads to** disturbed thymocyte selection in specific experimental mouse models; the suggested downstream contribution to human autoimmunity is **inferred, not established for ordinary FOXN1 haploinsufficiency**. (rota2021foxn1formshigherorder pages 2-3, rota2021foxn1formshigherorder pages 3-4, rota2021foxn1formshigherorder pages 4-5, martinsen2026casereportstriking pages 3-4)
5. Reduced or altered peripheral T-cell compartments **result in** variable clinical susceptibility to infection and occasionally immune dysregulation. Residual thymic function and possible peripheral homeostatic expansion **lead to** improvement of total CD4⁺ numbers in many carriers, while CD8⁺/naïve-cell abnormalities can persist; the relative contribution of these two recovery processes remains **inferred**. **Branch C:** FOXN1 dysfunction in skin/nail epithelium **leads to** variable nail dystrophy, without obligate alopecia. (bosticardo2019heterozygousfoxn1variants pages 4-5, bosticardo2019heterozygousfoxn1variants pages 6-9, bosticardo2019heterozygousfoxn1variants pages 9-11, voss2024peripheraltcell pages 1-2, pasternak2024utilizationofnextgeneration pages 3-4)

**Mechanistic detail and profiling.** FOXN1-regulated mouse TEC transcripts examined experimentally were **Ccl25, Cxcl12, Dll4, Scf/Kitlg, Psmb11, Prss16, and Cd83**. The CCL25/CXCL12 chemokine and SCF/KITLG axis concerns progenitor recruitment/support; DLL4 supplies Notch-associated T-lineage instruction; PSMB11, PRSS16, and CD83 contribute to TEC-dependent thymocyte selection. In heterozygous nude mice, early thymic progenitors were markedly depleted in the first approximately three postnatal weeks and mature medullary TECs reduced. These observations are stronger than any claim for a specific Wnt, MAPK, PI3K–AKT, mTOR, mitochondrial, or metabolic pathway lesion in *human TLIND*; none of those was demonstrated as its primary defect. (bosticardo2019heterozygousfoxn1variants pages 1-2, bosticardo2019heterozygousfoxn1variants pages 6-9, bosticardo2019heterozygousfoxn1variants pages 9-11, schorpp2023foxn1isnot pages 1-2)

The **2021 human/engineered-cell/mouse** dominant-negative study identified c.1370delA, p.His457Profs*93, called Δ550 FOXN1, in **three related heterozygotes** with athymia and severe lymphopenia. The mutant occupied regulatory DNA but was transcriptionally ineffective, reduced wild-type FOXN1-driven reporter output and nuclear-condensate formation, and changed TEC-subtype composition in an orthologous **Δ505 mouse**; single-cell mouse TEC profiling showed depletion of mature/post-AIRE medullary subsets. This is persuasive for **that allele**, not proof that every FOXN1 variant acts this way. Separately, the **2024 twin-family** study observed allele- and target-specific effects of c.1205del on **PSMB9, PSMB11, and CD83** in transfected **293T cells**, and altered CCR7 and naïve/memory phenotypes in patient blood; CCR7 causation and the behavior of an authentic patient thymus remain unresolved. (rota2021foxn1formshigherorder pages 2-3, rota2021foxn1formshigherorder pages 3-4, rota2021foxn1formshigherorder pages 4-5, voss2024peripheraltcell pages 3-5, voss2024peripheraltcell pages 5-7)

**Scope of molecular technologies:** single-cell TEC transcriptomics and RNA sequencing were applied to the 2021 engineered/mouse dominant-negative models; mass cytometry was applied to the 2024 twins and their father. Thymic epithelial organoids reported in 2024 support in-vitro T-cell development but were **not validated as diagnostic or treatment systems for this FOXN1 cohort**. No FOXN1-TLIND-specific patient spatial atlas, clinical metabolomic/lipidomic/proteomic signature, therapeutic CRISPR screen, or validated methylation assay was established. Candidate GO process labels for later verification are *thymus development*, *thymic epithelial cell differentiation*, *T-cell differentiation*, *T-cell selection*, and *chemokine-mediated signaling*; candidate cellular-compartment label is *nucleus*. Candidate CL cell labels are *thymic epithelial cell*, *cortical thymic epithelial cell*, *medullary thymic epithelial cell*, *early thymic progenitor*, and *naïve T cell*. **No GO or CL identifiers are assigned without lookup.** (bosticardo2019heterozygousfoxn1variants pages 6-9, rota2021foxn1formshigherorder pages 2-3, rota2021foxn1formshigherorder pages 4-5, voss2024peripheraltcell pages 3-5, hubscher2024thymicepithelialorganoids pages 1-3)

## 7. Anatomical structures affected

The **primary organ is the thymus**, especially cortical and medullary epithelium; its relevant sites include the developing pharyngeal-pouch thymic primordium and postnatal mediastinal thymus. **Skin, nail-forming epithelium, and occasionally hair follicles** form the second direct FOXN1-associated epithelial compartment. Peripheral blood and lymphoid tissues exhibit downstream altered T-cell abundance and composition; lung, airways, gastrointestinal tract, and other organs may be affected **secondarily by infection**, not by a demonstrated primary structural lesion of TLIND. In a 2019 imaging subset, the thymic shadow was reduced or absent in 10/13 children. Neither a characteristic unilateral/bilateral pattern nor a diagnostic tissue-biopsy finding was established. Candidate UBERON labels for later verification: *thymus*, *thymus cortex*, *thymus medulla*, *nail*, *skin*, and *hair follicle*. Candidate GO cellular-compartment label: *nucleus* for FOXN1. No corresponding numerical ontology identifiers were verified. (bosticardo2019heterozygousfoxn1variants pages 1-2, bosticardo2019heterozygousfoxn1variants pages 4-5, mustillo2023clinicalpracticeguidelines pages 4-5, rota2021foxn1formshigherorder pages 1-2, rota2021foxn1formshigherorder pages 2-3)

## 8. Temporal development and natural history

The thymic developmental lesion begins **prenatally**, with immunological abnormalities often identifiable on newborn screening. Childhood manifestations may remain clinically silent or progress to infections; **there is no validated early/intermediate/end-stage system**. In the defining series, CD4⁺ lymphopenia usually became less pronounced after approximately two years, whereas CD8⁺ lymphopenia frequently persisted; the reviewed age-stratified **Figure 2D–H** shows the CD3, CD4, CD8, and naïve-cell trajectories supporting that distinction. The 2024 cohort had **median follow-up 6.5 years**, and **three of five** children still had low/borderline-low total T-cell counts at last assessment, despite recovery of initial low PHA responses by around ten months. The 2026 family demonstrates fluctuations and ongoing low counts at age five. Improvement is therefore **variable, not guaranteed remission**; no lifelong prospective natural-history registry specific to TLIND was verified. The period from birth until severe SCID or athymia is excluded is a critical window for infection precautions and treatment decisions. (bosticardo2019heterozygousfoxn1variants pages 6-9, pasternak2024utilizationofnextgeneration pages 1-2, pasternak2024utilizationofnextgeneration pages 4-5, bosticardo2019heterozygousfoxn1variants media 859321e5, martinsen2026casereportstriking pages 2-3, martinsen2026casereportstriking pages 3-4)

## 9. Inheritance, penetrance, and population

Inheritance is **autosomal dominant** for the specified monoallelic phenotype. A parent carrying a causal germline allele has a **50% transmission probability per pregnancy**, but transmitting an allele is not equivalent to predicting neonatal severity: clinically well parents and variably affected relatives demonstrate incomplete or age-dependent clinical expression. Exact age-specific **penetrance**, expressivity distribution, carrier frequency, sex ratio, ancestry-specific risk, founder effect, anticipation, and germline-mosaicism frequency are **unknown**. A separate biallelic FOXN1 condition can occur when both alleles are pathogenic and should be specifically considered when the phenotype is extremely severe. (bosticardo2019heterozygousfoxn1variants pages 2-3, pasternak2024utilizationofnextgeneration pages 1-2, pasternak2024utilizationofnextgeneration pages 5-7, pasternak2024utilizationofnextgeneration pages 8-9, martinsen2026casereportstriking pages 2-3)

No validated **population prevalence or annual incidence** of **OMIM:618806** was established. In 2026, a Russian screening study reported **seven** neonates with heterozygous FOXN1 variants among approximately **2.3 million** screened births, and a Dutch follow-up reported **six FOXN1 cases among 130 screen-positive referrals**. The former is an observed screening count subject to assay thresholds, pathogenicity interpretation, and incomplete penetrance; the latter is a *referral-group proportion*, **not** a live-birth denominator. Neither should be presented as the true genetic disease prevalence. Reported families originated from multiple regions, but no reliable worldwide geographic distribution can be inferred. (duintjer2026managingnonscidt pages 5-6, marakhonov2026first2yearexperience pages 6-9, duintjer2026managingnonscidt pages 1-2)

## 10. Diagnostics

**Practical sequence:** (1) Review newborn dried-blood-spot **TREC** screening; an abnormal result indicates reduced new-T-cell production, not a molecular diagnosis. (2) Promptly obtain complete blood count and **age-adjusted** flow cytometry for CD3⁺, CD4⁺, CD8⁺, CD19⁺, and CD16⁺/CD56⁺ populations, plus naïve/memory subsets and, when available, recent thymic emigrants such as CD4⁺CD45RA⁺CD31⁺ cells. (3) Evaluate immunoglobulins, vaccine-specific antibodies when age-appropriate, and clinically indicated T-cell function/TCR repertoire; interpret PHA carefully when the absolute T-cell count is very low. (4) Examine **toenails as well as fingernails**, hair and skin, family immune history, and any available thymic imaging. (5) Confirm and phase an appropriately classified FOXN1 variant, consider a second allele and other immune-disease causes, and repeat immune assessment as the child develops. Neither chest imaging nor TREC level alone can distinguish severe hypoplasia from athymia. (bosticardo2019heterozygousfoxn1variants pages 4-5, bosticardo2019heterozygousfoxn1variants pages 9-11, mustillo2023clinicalpracticeguidelines pages 7-8, mustillo2023clinicalpracticeguidelines pages 8-10, mustillo2023clinicalpracticeguidelines pages 10-12, pasternak2024utilizationofnextgeneration pages 3-4, pasternak2024utilizationofnextgeneration pages 5-7)

A **primary-immunodeficiency gene panel including FOXN1** or focused FOXN1 sequencing is appropriate when the phenotype fits; **WES/WGS** can identify an unexpected second allele or another cause if findings are very severe or a panel is unrevealing. In the 2024 five-child study, broader sequencing influenced a decision **not** to perform urgent transplantation in a SCID-like infant with a single FOXN1 allele who subsequently improved. Copy-number analysis/CMA is useful for suspected **22q11.2 deletion or other chromosomal alternatives**, rather than being a required test to diagnose an ordinary FOXN1 single-nucleotide variant. Karyotype, FISH, mitochondrial DNA and repeat-expansion tests, RNA-seq, metabolomics, liquid biopsy, and epigenomic testing are **not routine diagnostic tests for this defined FOXN1 phenotype**; FISH may help identify a suspected *alternative* 22q11.2 deletion. Detailed functional studies are research tools for uncertain alleles. (mustillo2023clinicalpracticeguidelines pages 4-5, pasternak2024utilizationofnextgeneration pages 4-5, pasternak2024utilizationofnextgeneration pages 5-7, pasternak2024utilizationofnextgeneration pages 8-9, scott2021anovelsplice pages 1-2)

**Differential:** biallelic FOXN1 nude SCID; hematopoietic-intrinsic SCID, including causes that also present T⁻B⁺NK⁺; 22q11.2/TBX1-related thymic deficiency; CHD7-associated CHARGE; FOXI3- or PAX1-associated thymic disorders; and secondary or transient lymphopenia related, for example, to prematurity or maternal exposures. Profoundly low naïve T cells on repeated tests and failure of recovery raise concern for **congenital athymia**, irrespective of whether a thymic shadow is seen. The 2023 expert guidance principally addresses 22q11.2 deletion and other thymic-development disorders: apply its thresholds to FOXN1 **with specialist interpretation**, rather than representing them as FOXN1-specific validated diagnostic criteria. No exclusive TLIND diagnostic-score system was identified. (mustillo2023clinicalpracticeguidelines pages 4-5, mustillo2023clinicalpracticeguidelines pages 8-10, mustillo2023clinicalpracticeguidelines pages 10-12, soomann2025naturalhistoryof pages 1-2)

## 11. Outcomes and prognosis

The dominant disorder has **no validated five-/ten-year survival rate, life-expectancy estimate, disease-specific mortality rate, disability score, or EQ-5D/SF-36 estimate**. Prognosis depends substantially on the **actual T-cell/naïve-cell deficit, infection history, functional testing, and whether a functioning thymic niche remains**, rather than genotype or an initial TREC result alone. In 2019, **two** severely lymphopenic children remained T-cell lymphopenic despite hematopoietic stem-cell engraftment, and a **third** child died of transplant-related complications; these events are important clinical warnings, **not** a general mortality estimate for all monoallelic carriers. Published immune-dysregulation and EBV-lymphoma cases establish that complications can occur but do not quantify their incidence or establish a screening schedule. A Swiss **mixed-etiology**, non-SCID T-cell-lymphopenia study found that infants with initially very low CD4⁺ counts recovered poorly, but its cohort-wide statistics should **not** be relabeled as FOXN1-specific prognostic rates. (bosticardo2019heterozygousfoxn1variants pages 4-5, bosticardo2019heterozygousfoxn1variants pages 5-6, bosticardo2019heterozygousfoxn1variants pages 6-9, soomann2025naturalhistoryof pages 1-2, martinsen2026casereportstriking pages 3-4)

## 12. Treatment and current implementation

**Typical approach—individualized observation:** For a confirmed monoallelic FOXN1 case with evidence of residual thymic output and improving immunity, the published 2024 clinical series and 2023 thymic-development guidance support **serial examination and immune phenotyping**, not automatic transplantation. Follow-up intensity should track the severity of CD3/CD4/CD8 and naïve-cell deficits, infection history, and vaccine decisions; there is no FOXN1-specific universally validated treatment algorithm. In the 2024 study, a severely affected newborn initially received immunoglobulin and *Pneumocystis* prophylaxis while urgent HSCT was evaluated, but transplantation was deferred after extensive genetic review and immune improvement. Suggested NCIT labels for future verified lookup are *observation*, *immunoglobulin replacement therapy*, *antimicrobial prophylaxis*, *hematopoietic stem cell transplantation*, and *thymus transplantation*; **NCIT codes were not verified**. (mustillo2023clinicalpracticeguidelines pages 4-5, pasternak2024utilizationofnextgeneration pages 3-4, pasternak2024utilizationofnextgeneration pages 4-5, pasternak2024utilizationofnextgeneration pages 5-7)

**Supportive treatment for profound impairment:** An immunologist may use exposure reduction, prompt infection treatment, immunoglobulin replacement if indicated by immune function or infection burden, and pathogen-specific antimicrobial prophylaxis. In the 2026 Norwegian case with an initial CD3 count of 22/µL, clinicians initially used trimethoprim/sulfamethoxazole, acyclovir, fluconazole, immunoglobulin, and home protective isolation, then reassessed over years; these are **case-specific decisions**, not evidence that all heterozygotes require the regimen. The same report used carbimazole for the child’s autoimmune hyperthyroidism, treating a complication rather than reversing FOXN1 deficiency. There is no established FOXN1-specific pharmacogenomic dosing rule. Candidate chemical labels for later CHEBI lookup include *trimethoprim*, *sulfamethoxazole*, *acyclovir*, and *fluconazole*, with **no unverified codes assigned**. (martinsen2026casereportstriking pages 2-3, martinsen2026casereportstriking pages 3-4, mustillo2023clinicalpracticeguidelines pages 16-17)

**Intervention when true athymia is demonstrated:** Cultured donor **thymic tissue implantation** supplies the missing stromal niche and is a specialist option for **confirmed congenital athymia**, particularly relevant to biallelic FOXN1 nude SCID, **not routine therapy for monoallelic TLIND**. A primary report of **two biallelic FOXN1** cases found functional T-cell reconstitution after implantation; **PMID:20978268**, published January 2011, https://doi.org/10.1182/blood-2010-06-292490. RETHYMIC is followed in the congenital-athymia registry **[NCT05329935](https://clinicaltrials.gov/study/NCT05329935)**; DiGeorge/athymia transplantation **[NCT01220531](https://clinicaltrials.gov/study/NCT01220531)** enrolled patients with **complete DiGeorge anomaly**, not an unselected heterozygous FOXN1 trial. The 2023 guidance reports **76/105 survival (72%)** across a **mixed-etiology athymia implant** experience; **do not apply this response rate to TLIND**. HSCT cannot reliably correct a primary thymic-stromal defect: the early FOXN1 series documented persistent lymphopenia after engraftment in two patients. Serious infections before thymic engraftment and immune dysregulation after implant are relevant potential harms in athymic populations. (bosticardo2019heterozygousfoxn1variants pages 5-6, NCT01220531 chunk 1, markert2011firstuseof pages 1-3, mustillo2023clinicalpracticeguidelines pages 17-19)

No disease-specific approved FOXN1 gene-editing, viral gene-replacement, RNA-based, targeted small-molecule, or CAR-T intervention, rehabilitation protocol, or FOXN1-specific prospective drug-response trial was identified. A **2024 thymic epithelial organoid** system recapitulated aspects of thymopoiesis *in vitro*; that is a research platform, **not an available clinical FOXN1 treatment**. (NCT05329935 chunk 1, hubscher2024thymicepithelialorganoids pages 1-3)

## 13. Prevention and counseling

**Primary prevention of a de novo or inherited pathogenic allele is not achievable through lifestyle changes.** For an established familial variant, genetic counseling can explain autosomal-dominant transmission, variable expression, the risk of more severe biallelic disease if both parental contributions are relevant, and the possibilities of targeted prenatal or preimplantation testing according to family preference. Test at-risk relatives by targeted variant analysis **with clinical immunology interpretation**; a well-appearing carrier parent does not establish that an affected infant will remain well. Newborn TREC screening and timely confirmatory testing are **secondary prevention** of delayed recognition and infection. (bosticardo2019heterozygousfoxn1variants pages 1-2, pasternak2024utilizationofnextgeneration pages 1-2, pasternak2024utilizationofnextgeneration pages 8-9, martinsen2026casereportstriking pages 2-3)

**Tertiary prevention:** use clinically appropriate infection precautions and review vaccines according to measured immune competence. Inactivated immunizations generally follow routine recommendations for thymic-development disorders, subject to specialist assessment when immunoglobulin is being given. **Do not give live vaccines to a profoundly lymphopenic infant before specialist evaluation.** The **2023 expert consensus for 22q11.2 deletion and related thymic-development defects**, *not FOXN1-specific trial evidence*, recommends consideration of MMR/varicella when **CD4 ≥400/µL, CD8 ≥200/µL, naïve CD4 cells predominate over memory cells**, and **protective tetanus IgG** is documented at least three weeks after the third DTaP dose; rotavirus decisions occur before the tetanus measurement is available. Individualized decisions may differ, especially with impaired recent thymic emigrants or a suspected SCID phenotype. In the 2024 FOXN1 cohort, **four** children received age-appropriate vaccines, including live vaccines, without reported complications, whereas the profoundly impaired fifth child still avoided live vaccines; the 2026 Dutch study documented well-tolerated MMR in **five** screen-referred patients, a mixed group that should not be treated as five FOXN1-specific vaccine outcomes. Household vaccination and infection-risk counseling are appropriate based on immune status. (pasternak2024utilizationofnextgeneration pages 4-5, mustillo2023clinicalpracticeguidelines pages 13-15, mustillo2023clinicalpracticeguidelines pages 15-16, duintjer2026managingnonscidt pages 5-6)

## 14. Other species and naturally occurring disease

The mammalian **Foxn1** nude phenotype in mice is a naturally occurring comparative example: homozygous deficiency produces hairlessness and athymia with marked immune deficiency; heterozygous mice help model gene dosage but show **less profound neonatal lymphopenia than affected human heterozygotes**. A naturally occurring **heterozygous FOXN1 disorder in a specified veterinary breed** was not established, so no VBO or veterinary prevalence is assigned. There is **no zoonotic transmission**: FOXN1 deficiency is an inherited condition, although affected animals may be susceptible to ordinary infections. No NCBITaxon or nonhuman gene identifier was independently verified; relevant species names for future lookup are *Homo sapiens*, *Mus musculus*, and *Danio rerio*. (bosticardo2019heterozygousfoxn1variants pages 1-2, bosticardo2019heterozygousfoxn1variants pages 2-3, bosticardo2019heterozygousfoxn1variants pages 9-11, markert2011firstuseof pages 1-3, schorpp2023foxn1isnot pages 1-2)

Comparative evidence has an important boundary: a **2023 zebrafish foxn1-deletion experiment** retained reduced but robust thymic lymphopoiesis, plausibly because the paralogue **foxn4** remains active in teleost thymus; therefore a zebrafish knockout does **not** reproduce the mammalian absolute dependence on FOXN1. This is evolutionary/model-organism evidence, not evidence of a naturally occurring dominant fish disease. (schorpp2023foxn1isnot pages 1-2)

## 15. Models, applications, and limitations

**Natural/experimental mice:** heterozygous *Foxn1* nude mice versus wild-type littermates directly tested dosage-sensitive thymic effects, reduced early thymic progenitors, delayed medullary TEC maturation, and reduced TEC target-gene expression. The **Foxn1lacZ** reduced-expression model showed that postnatal thymic maintenance is sensitive to FOXN1 dosage, particularly in mature medullary TECs. **Knock-in mice** carrying a mouse orthologue of the severe human Δ550 allele, called **Δ505 in mice**, tested allele-specific dominant-negative effects and allowed single-cell TEC profiling. Limitations are species differences in severity, allele-specific effects, and the fact that severe dominant-negative athymia does not represent all haploinsufficient human cases. These systems are suitable for studying epithelial differentiation, thymocyte selection, progenitor recruitment, and possible regenerative strategies. (bosticardo2019heterozygousfoxn1variants pages 1-2, bosticardo2019heterozygousfoxn1variants pages 6-9, bosticardo2019heterozygousfoxn1variants pages 9-11, rota2021foxn1formshigherorder pages 2-3, rota2021foxn1formshigherorder pages 3-4, rota2021foxn1formshigherorder pages 4-5, chen2009foxn1isrequired pages 1-2)

**Cell systems:** transfected human **4D6 TECs** tested FOXN1 reporter activity, chromatin binding, and nuclear condensates; transfected **293T cells** tested c.1205del target-specific transcription and promoter occupancy. A 2024 **thymic epithelial organoid** platform supported T-cell development after reaggregation with progenitors. These are useful for variant functional studies and future drug/repair exploration, but neither reporter assays nor organoids reproduce an entire patient’s systemic infection susceptibility or provide an established diagnostic cutoff. The **2023 zebrafish knockout** is useful for understanding evolutionary compensation, rather than directly predicting human clinical severity. Research resources for later model identification include MGI and ZFIN; no validated strain or model accession was retrieved. (rota2021foxn1formshigherorder pages 2-3, rota2021foxn1formshigherorder pages 4-5, voss2024peripheraltcell pages 5-7, schorpp2023foxn1isnot pages 1-2, hubscher2024thymicepithelialorganoids pages 1-3)

### Verbatim abstract evidence and source links

- **Human disease and mouse dosage, September 2019:** Bosticardo *et al.*, *American Journal of Human Genetics*, https://doi.org/10.1016/j.ajhg.2019.07.014: “**These observations establish a FOXN1 gene dosage effect on thymic function and identify FOXN1 haploinsufficiency as an important genetic determinant of T cell lymphopenia at birth.**” (bosticardo2019heterozygousfoxn1variants pages 1-2)
- **Recent longitudinal human data, online April 23, 2024; August 2024 issue:** Pasternak *et al.*, *JACI: Global*, https://doi.org/10.1016/j.jacig.2024.100267: “**In 3 of 5 cases, T lymphocyte counts remain low/borderline low.**” (pasternak2024utilizationofnextgeneration pages 1-2)
- **Allele-specific human/experimental mechanism, December 3, 2021:** Rota *et al.*, *Science Advances*, https://doi.org/10.1126/sciadv.abj9247: “**This mutant is transcriptionally inactive and acts as a dominant negative factor displacing wild-type FOXN1 from condensates and causing athymia and severe lymphopenia in heterozygotes.**” (rota2021foxn1formshigherorder pages 1-2)
- **Clinical variability, published November 24, 2026:** Martinsen *et al.*, *Frontiers in Immunology*, https://doi.org/10.3389/fimmu.2026.1885561: “**Gradual improvement in T-cell numbers was observed during the first two years of life, but counts remained consistently below normal and exhibited significant fluctuation over time.**” (martinsen2026casereportstriking pages 1-2)
- **Direct treatment evidence in a different, biallelic disorder, January 13, 2011:** Markert *et al.*, *Blood*, **PMID:20978268**, https://doi.org/10.1182/blood-2010-06-292490: “**Thymus transplantation led to T-cell reconstitution and function in these FOXN1 deficient infants.**” **These two infants had nude/SCID; this quote does not establish an intervention benefit in typical monoallelic TLIND.** (markert2011firstuseof pages 1-3)

References

1. (bosticardo2019heterozygousfoxn1variants pages 1-2): Marita Bosticardo, Yasuhiro Yamazaki, Jennifer Cowan, Giuliana Giardino, Cristina Corsino, Giulia Scalia, Rosaria Prencipe, Melanie Ruffner, David A. Hill, Inga Sakovich, Irma Yemialyanava, Jonathan S. Tam, Nurcicek Padem, Melissa E. Elder, John W. Sleasman, Elena Perez, Hana Niebur, Christine M. Seroogy, Svetlana Sharapova, Jennifer Gebbia, Gary Ira Kleiner, Jane Peake, Jordan K. Abbott, Erwin W. Gelfand, Elena Crestani, Catherine Biggs, Manish J. Butte, Nicholas Hartog, Anthony Hayward, Karin Chen, Jennifer Heimall, Filiz Seeborg, Lisa M. Bartnikas, Megan A. Cooper, Claudio Pignata, Avinash Bhandoola, and Luigi D. Notarangelo. Heterozygous foxn1 variants cause low trecs and severe t cell lymphopenia, revealing a crucial role of foxn1 in supporting early thymopoiesis. American journal of human genetics, 105:549-561, Sep 2019. URL: https://doi.org/10.1016/j.ajhg.2019.07.014, doi:10.1016/j.ajhg.2019.07.014. This article has 98 citations and is from a highest quality peer-reviewed journal.

2. (bosticardo2019heterozygousfoxn1variants pages 6-9): Marita Bosticardo, Yasuhiro Yamazaki, Jennifer Cowan, Giuliana Giardino, Cristina Corsino, Giulia Scalia, Rosaria Prencipe, Melanie Ruffner, David A. Hill, Inga Sakovich, Irma Yemialyanava, Jonathan S. Tam, Nurcicek Padem, Melissa E. Elder, John W. Sleasman, Elena Perez, Hana Niebur, Christine M. Seroogy, Svetlana Sharapova, Jennifer Gebbia, Gary Ira Kleiner, Jane Peake, Jordan K. Abbott, Erwin W. Gelfand, Elena Crestani, Catherine Biggs, Manish J. Butte, Nicholas Hartog, Anthony Hayward, Karin Chen, Jennifer Heimall, Filiz Seeborg, Lisa M. Bartnikas, Megan A. Cooper, Claudio Pignata, Avinash Bhandoola, and Luigi D. Notarangelo. Heterozygous foxn1 variants cause low trecs and severe t cell lymphopenia, revealing a crucial role of foxn1 in supporting early thymopoiesis. American journal of human genetics, 105:549-561, Sep 2019. URL: https://doi.org/10.1016/j.ajhg.2019.07.014, doi:10.1016/j.ajhg.2019.07.014. This article has 98 citations and is from a highest quality peer-reviewed journal.

3. (mustillo2023clinicalpracticeguidelines pages 4-5): Peter J. Mustillo, Kathleen E. Sullivan, Ivan K. Chinn, Luigi D. Notarangelo, Elie Haddad, E. Graham Davies, Maria Teresa de la Morena, Nicholas Hartog, Joyce E. Yu, Vivian P. Hernandez-Trujillo, Winnie Ip, Jose Franco, Eleonora Gambineri, Scott E. Hickey, Elizabeth Varga, and M. Louise Markert. Clinical practice guidelines for the immunological management of chromosome 22q11.2 deletion syndrome and other defects in thymic development. Journal of Clinical Immunology, 43:247-270, Jan 2023. URL: https://doi.org/10.1007/s10875-022-01418-y, doi:10.1007/s10875-022-01418-y. This article has 75 citations and is from a domain leading peer-reviewed journal.

4. (pasternak2024utilizationofnextgeneration pages 1-2): Yehonatan Pasternak, Linda Vong, Daniele Merico, Laura Abrego Fuentes, Ori Scott, Marina Sham, Meghan Fraser, Abby Watts-Dickens, Jessica Willett Pachul, Vy H.D. Kim, Christian R. Marshall, Stephen Scherer, and Chaim M. Roifman. Utilization of next-generation sequencing to define the role of heterozygous foxn1 variants in immunodeficiency. Journal of Allergy and Clinical Immunology: Global, 3:100267, Aug 2024. URL: https://doi.org/10.1016/j.jacig.2024.100267, doi:10.1016/j.jacig.2024.100267. This article has 5 citations.

5. (martinsen2026casereportstriking pages 1-2): Karen Helene Bronken Martinsen, Torstein Øverland, Janne Maren Strand, Asbjørg Stray-Pedersen, and Hans Christian Erichsen Landsverk. Case report: striking phenotypic variation in a family with heterozygous foxn1-deficiency. implications for treatment and management. Frontiers in Immunology, Nov 2026. URL: https://doi.org/10.3389/fimmu.2026.1885561, doi:10.3389/fimmu.2026.1885561. This article has 0 citations and is from a peer-reviewed journal.

6. (giardino2021expandingthenude pages 1-2): Giuliana Giardino, Svetlana O. Sharapova, Peter Ciznar, Fatima Dhalla, Luca Maragliano, Akella Radha Rama Devi, Candan Islamoglu, Aydan Ikinciogullari, Sule Haskologlu, Figen Dogu, Rima Hanna-Wakim, Ghassan Dbaibo, Janet Chou, Emilia Cirillo, Carla Borzacchiello, Alexandra Y. Kreins, Austen Worth, Ioanna A. Rota, José G. Marques, Muge Sayitoglu, Sinem Firtina, Moaffaq Mahdi, Raif Geha, Bénédicte Neven, Ana E. Sousa, Fabio Benfenati, Georg A. Hollander, E. Graham Davies, and Claudio Pignata. Expanding the nude scid/cid phenotype associated with foxn1 homozygous, compound heterozygous, or heterozygous mutations. Journal of Clinical Immunology, 41:756-768, Jan 2021. URL: https://doi.org/10.1007/s10875-021-00967-y, doi:10.1007/s10875-021-00967-y. This article has 35 citations and is from a domain leading peer-reviewed journal.

7. (bosticardo2019heterozygousfoxn1variants pages 3-4): Marita Bosticardo, Yasuhiro Yamazaki, Jennifer Cowan, Giuliana Giardino, Cristina Corsino, Giulia Scalia, Rosaria Prencipe, Melanie Ruffner, David A. Hill, Inga Sakovich, Irma Yemialyanava, Jonathan S. Tam, Nurcicek Padem, Melissa E. Elder, John W. Sleasman, Elena Perez, Hana Niebur, Christine M. Seroogy, Svetlana Sharapova, Jennifer Gebbia, Gary Ira Kleiner, Jane Peake, Jordan K. Abbott, Erwin W. Gelfand, Elena Crestani, Catherine Biggs, Manish J. Butte, Nicholas Hartog, Anthony Hayward, Karin Chen, Jennifer Heimall, Filiz Seeborg, Lisa M. Bartnikas, Megan A. Cooper, Claudio Pignata, Avinash Bhandoola, and Luigi D. Notarangelo. Heterozygous foxn1 variants cause low trecs and severe t cell lymphopenia, revealing a crucial role of foxn1 in supporting early thymopoiesis. American journal of human genetics, 105:549-561, Sep 2019. URL: https://doi.org/10.1016/j.ajhg.2019.07.014, doi:10.1016/j.ajhg.2019.07.014. This article has 98 citations and is from a highest quality peer-reviewed journal.

8. (giardino2021expandingthenude pages 5-6): Giuliana Giardino, Svetlana O. Sharapova, Peter Ciznar, Fatima Dhalla, Luca Maragliano, Akella Radha Rama Devi, Candan Islamoglu, Aydan Ikinciogullari, Sule Haskologlu, Figen Dogu, Rima Hanna-Wakim, Ghassan Dbaibo, Janet Chou, Emilia Cirillo, Carla Borzacchiello, Alexandra Y. Kreins, Austen Worth, Ioanna A. Rota, José G. Marques, Muge Sayitoglu, Sinem Firtina, Moaffaq Mahdi, Raif Geha, Bénédicte Neven, Ana E. Sousa, Fabio Benfenati, Georg A. Hollander, E. Graham Davies, and Claudio Pignata. Expanding the nude scid/cid phenotype associated with foxn1 homozygous, compound heterozygous, or heterozygous mutations. Journal of Clinical Immunology, 41:756-768, Jan 2021. URL: https://doi.org/10.1007/s10875-021-00967-y, doi:10.1007/s10875-021-00967-y. This article has 35 citations and is from a domain leading peer-reviewed journal.

9. (bosticardo2019heterozygousfoxn1variants pages 4-5): Marita Bosticardo, Yasuhiro Yamazaki, Jennifer Cowan, Giuliana Giardino, Cristina Corsino, Giulia Scalia, Rosaria Prencipe, Melanie Ruffner, David A. Hill, Inga Sakovich, Irma Yemialyanava, Jonathan S. Tam, Nurcicek Padem, Melissa E. Elder, John W. Sleasman, Elena Perez, Hana Niebur, Christine M. Seroogy, Svetlana Sharapova, Jennifer Gebbia, Gary Ira Kleiner, Jane Peake, Jordan K. Abbott, Erwin W. Gelfand, Elena Crestani, Catherine Biggs, Manish J. Butte, Nicholas Hartog, Anthony Hayward, Karin Chen, Jennifer Heimall, Filiz Seeborg, Lisa M. Bartnikas, Megan A. Cooper, Claudio Pignata, Avinash Bhandoola, and Luigi D. Notarangelo. Heterozygous foxn1 variants cause low trecs and severe t cell lymphopenia, revealing a crucial role of foxn1 in supporting early thymopoiesis. American journal of human genetics, 105:549-561, Sep 2019. URL: https://doi.org/10.1016/j.ajhg.2019.07.014, doi:10.1016/j.ajhg.2019.07.014. This article has 98 citations and is from a highest quality peer-reviewed journal.

10. (bosticardo2019heterozygousfoxn1variants pages 5-6): Marita Bosticardo, Yasuhiro Yamazaki, Jennifer Cowan, Giuliana Giardino, Cristina Corsino, Giulia Scalia, Rosaria Prencipe, Melanie Ruffner, David A. Hill, Inga Sakovich, Irma Yemialyanava, Jonathan S. Tam, Nurcicek Padem, Melissa E. Elder, John W. Sleasman, Elena Perez, Hana Niebur, Christine M. Seroogy, Svetlana Sharapova, Jennifer Gebbia, Gary Ira Kleiner, Jane Peake, Jordan K. Abbott, Erwin W. Gelfand, Elena Crestani, Catherine Biggs, Manish J. Butte, Nicholas Hartog, Anthony Hayward, Karin Chen, Jennifer Heimall, Filiz Seeborg, Lisa M. Bartnikas, Megan A. Cooper, Claudio Pignata, Avinash Bhandoola, and Luigi D. Notarangelo. Heterozygous foxn1 variants cause low trecs and severe t cell lymphopenia, revealing a crucial role of foxn1 in supporting early thymopoiesis. American journal of human genetics, 105:549-561, Sep 2019. URL: https://doi.org/10.1016/j.ajhg.2019.07.014, doi:10.1016/j.ajhg.2019.07.014. This article has 98 citations and is from a highest quality peer-reviewed journal.

11. (giardino2021expandingthenude pages 2-5): Giuliana Giardino, Svetlana O. Sharapova, Peter Ciznar, Fatima Dhalla, Luca Maragliano, Akella Radha Rama Devi, Candan Islamoglu, Aydan Ikinciogullari, Sule Haskologlu, Figen Dogu, Rima Hanna-Wakim, Ghassan Dbaibo, Janet Chou, Emilia Cirillo, Carla Borzacchiello, Alexandra Y. Kreins, Austen Worth, Ioanna A. Rota, José G. Marques, Muge Sayitoglu, Sinem Firtina, Moaffaq Mahdi, Raif Geha, Bénédicte Neven, Ana E. Sousa, Fabio Benfenati, Georg A. Hollander, E. Graham Davies, and Claudio Pignata. Expanding the nude scid/cid phenotype associated with foxn1 homozygous, compound heterozygous, or heterozygous mutations. Journal of Clinical Immunology, 41:756-768, Jan 2021. URL: https://doi.org/10.1007/s10875-021-00967-y, doi:10.1007/s10875-021-00967-y. This article has 35 citations and is from a domain leading peer-reviewed journal.

12. (rota2021foxn1formshigherorder pages 1-2): Ioanna A. Rota, Adam E. Handel, Stefano Maio, Fabian Klein, Fatima Dhalla, Mary E. Deadman, Stanley Cheuk, Joseph A. Newman, Yale S. Michaels, Saulius Zuklys, Nicolas Prevot, Philip Hublitz, Philip D. Charles, Athina Soragia Gkazi, Eleni Adamopoulou, Waseem Qasim, Edward Graham Davies, Imelda Hanson, Alistair T. Pagnamenta, Carme Camps, Helene M. Dreau, Andrea White, Kieran James, Roman Fischer, Opher Gileadi, Jenny C. Taylor, Tudor Fulga, B. Christoffer Lagerholm, Graham Anderson, Erdinc Sezgin, and Georg A. Holländer. Foxn1 forms higher-order nuclear condensates displaced by mutations causing immunodeficiency. Science Advances, Dec 2021. URL: https://doi.org/10.1126/sciadv.abj9247, doi:10.1126/sciadv.abj9247. This article has 28 citations and is from a highest quality peer-reviewed journal.

13. (rota2021foxn1formshigherorder pages 2-3): Ioanna A. Rota, Adam E. Handel, Stefano Maio, Fabian Klein, Fatima Dhalla, Mary E. Deadman, Stanley Cheuk, Joseph A. Newman, Yale S. Michaels, Saulius Zuklys, Nicolas Prevot, Philip Hublitz, Philip D. Charles, Athina Soragia Gkazi, Eleni Adamopoulou, Waseem Qasim, Edward Graham Davies, Imelda Hanson, Alistair T. Pagnamenta, Carme Camps, Helene M. Dreau, Andrea White, Kieran James, Roman Fischer, Opher Gileadi, Jenny C. Taylor, Tudor Fulga, B. Christoffer Lagerholm, Graham Anderson, Erdinc Sezgin, and Georg A. Holländer. Foxn1 forms higher-order nuclear condensates displaced by mutations causing immunodeficiency. Science Advances, Dec 2021. URL: https://doi.org/10.1126/sciadv.abj9247, doi:10.1126/sciadv.abj9247. This article has 28 citations and is from a highest quality peer-reviewed journal.

14. (rota2021foxn1formshigherorder pages 4-5): Ioanna A. Rota, Adam E. Handel, Stefano Maio, Fabian Klein, Fatima Dhalla, Mary E. Deadman, Stanley Cheuk, Joseph A. Newman, Yale S. Michaels, Saulius Zuklys, Nicolas Prevot, Philip Hublitz, Philip D. Charles, Athina Soragia Gkazi, Eleni Adamopoulou, Waseem Qasim, Edward Graham Davies, Imelda Hanson, Alistair T. Pagnamenta, Carme Camps, Helene M. Dreau, Andrea White, Kieran James, Roman Fischer, Opher Gileadi, Jenny C. Taylor, Tudor Fulga, B. Christoffer Lagerholm, Graham Anderson, Erdinc Sezgin, and Georg A. Holländer. Foxn1 forms higher-order nuclear condensates displaced by mutations causing immunodeficiency. Science Advances, Dec 2021. URL: https://doi.org/10.1126/sciadv.abj9247, doi:10.1126/sciadv.abj9247. This article has 28 citations and is from a highest quality peer-reviewed journal.

15. (pasternak2024utilizationofnextgeneration pages 3-4): Yehonatan Pasternak, Linda Vong, Daniele Merico, Laura Abrego Fuentes, Ori Scott, Marina Sham, Meghan Fraser, Abby Watts-Dickens, Jessica Willett Pachul, Vy H.D. Kim, Christian R. Marshall, Stephen Scherer, and Chaim M. Roifman. Utilization of next-generation sequencing to define the role of heterozygous foxn1 variants in immunodeficiency. Journal of Allergy and Clinical Immunology: Global, 3:100267, Aug 2024. URL: https://doi.org/10.1016/j.jacig.2024.100267, doi:10.1016/j.jacig.2024.100267. This article has 5 citations.

16. (pasternak2024utilizationofnextgeneration pages 4-5): Yehonatan Pasternak, Linda Vong, Daniele Merico, Laura Abrego Fuentes, Ori Scott, Marina Sham, Meghan Fraser, Abby Watts-Dickens, Jessica Willett Pachul, Vy H.D. Kim, Christian R. Marshall, Stephen Scherer, and Chaim M. Roifman. Utilization of next-generation sequencing to define the role of heterozygous foxn1 variants in immunodeficiency. Journal of Allergy and Clinical Immunology: Global, 3:100267, Aug 2024. URL: https://doi.org/10.1016/j.jacig.2024.100267, doi:10.1016/j.jacig.2024.100267. This article has 5 citations.

17. (pasternak2024utilizationofnextgeneration pages 8-9): Yehonatan Pasternak, Linda Vong, Daniele Merico, Laura Abrego Fuentes, Ori Scott, Marina Sham, Meghan Fraser, Abby Watts-Dickens, Jessica Willett Pachul, Vy H.D. Kim, Christian R. Marshall, Stephen Scherer, and Chaim M. Roifman. Utilization of next-generation sequencing to define the role of heterozygous foxn1 variants in immunodeficiency. Journal of Allergy and Clinical Immunology: Global, 3:100267, Aug 2024. URL: https://doi.org/10.1016/j.jacig.2024.100267, doi:10.1016/j.jacig.2024.100267. This article has 5 citations.

18. (voss2024peripheraltcell pages 1-2): Kelsey Voss, Todd Bartkowiak, Allison E Sewell, Channing Chi, Madelyn D Landis, Samuel Schaefer, Heather H Pua, James A Connelly, Jonathan M Irish, Jeffrey C Rathmell, and Saara Kaviany. Peripheral t cell development and immunophenotyping of twins with heterozygous foxn1 mutations. ImmunoHorizons, 8:492-499, Jul 2024. URL: https://doi.org/10.4049/immunohorizons.2400006, doi:10.4049/immunohorizons.2400006. This article has 1 citations and is from a peer-reviewed journal.

19. (voss2024peripheraltcell pages 3-5): Kelsey Voss, Todd Bartkowiak, Allison E Sewell, Channing Chi, Madelyn D Landis, Samuel Schaefer, Heather H Pua, James A Connelly, Jonathan M Irish, Jeffrey C Rathmell, and Saara Kaviany. Peripheral t cell development and immunophenotyping of twins with heterozygous foxn1 mutations. ImmunoHorizons, 8:492-499, Jul 2024. URL: https://doi.org/10.4049/immunohorizons.2400006, doi:10.4049/immunohorizons.2400006. This article has 1 citations and is from a peer-reviewed journal.

20. (duintjer2026managingnonscidt pages 5-6): Annelotte J. Duintjer, Robbert G.M. Bredius, J. Merlijn van den Berg, Lisette van de Corput, Willem A. Dik, Mariëlle E. van Gijn, Stefanie S. Henriet, Evelien A. Kemper, Taco W. Kuijpers, G. Elizabeth Legger, Joris M. van Montfrans, Liesbeth H. Schölvinck, Clementien L. Vermont, Els Voorhoeve, Gert Weijman, Gijs T.J. van Well, Evelien Zonneveld-Huijssoon, Mirjam van der Burg, and Maartje Blom. Managing non-scid t cell lymphopenia after trec-based newborn screening. Journal of Human Immunity, Feb 2026. URL: https://doi.org/10.70962/jhi.20250205, doi:10.70962/jhi.20250205. This article has 3 citations.

21. (duintjer2026managingnonscidt pages 3-4): Annelotte J. Duintjer, Robbert G.M. Bredius, J. Merlijn van den Berg, Lisette van de Corput, Willem A. Dik, Mariëlle E. van Gijn, Stefanie S. Henriet, Evelien A. Kemper, Taco W. Kuijpers, G. Elizabeth Legger, Joris M. van Montfrans, Liesbeth H. Schölvinck, Clementien L. Vermont, Els Voorhoeve, Gert Weijman, Gijs T.J. van Well, Evelien Zonneveld-Huijssoon, Mirjam van der Burg, and Maartje Blom. Managing non-scid t cell lymphopenia after trec-based newborn screening. Journal of Human Immunity, Feb 2026. URL: https://doi.org/10.70962/jhi.20250205, doi:10.70962/jhi.20250205. This article has 3 citations.

22. (duintjer2026managingnonscidt pages 1-2): Annelotte J. Duintjer, Robbert G.M. Bredius, J. Merlijn van den Berg, Lisette van de Corput, Willem A. Dik, Mariëlle E. van Gijn, Stefanie S. Henriet, Evelien A. Kemper, Taco W. Kuijpers, G. Elizabeth Legger, Joris M. van Montfrans, Liesbeth H. Schölvinck, Clementien L. Vermont, Els Voorhoeve, Gert Weijman, Gijs T.J. van Well, Evelien Zonneveld-Huijssoon, Mirjam van der Burg, and Maartje Blom. Managing non-scid t cell lymphopenia after trec-based newborn screening. Journal of Human Immunity, Feb 2026. URL: https://doi.org/10.70962/jhi.20250205, doi:10.70962/jhi.20250205. This article has 3 citations.

23. (marakhonov2026first2yearexperience pages 6-9): Andrey Marakhonov, Anna Mukhina, Irina Efimova, Natalia Balinova, Maria Ampleeva, Anastasia Bobreshova, Yulia Rodina, Dmitry Pershin, Viktoriia Zabnenkova, Oxana Ryzhkova, Zhanna Markova, Nadezhda Shilova, Ilya Zhanin, Kirill Savostyanov, Svetlana Matulevich, Fanil Bilalov, Alexander Koroteev, Andrey Donnikov, Dmitry Trofimov, Tatyana Bairova, Gulnara Seitova, Sergei Mordanov, Elena Nikolaeva, Zareta Esmurzieva, Elena Skorobogatova, Lyudmila Olkhova, Larisa Vakhonina, Daria Kostenko, Gleb Bronin, Sergey Zimin, Tatiana Bykova, Dmitry Balashov, Rena Zinchenko, Nikolai Grachev, Sergey Voronin, Anna Shcherbina, and Sergey Kutsev. First 2-year experience of nationwide newborn screening for severe forms of t and b cell immunodeficiency: 2.3 million newborns analyzed using trec and krec in russia. Frontiers in Immunology, Feb 2026. URL: https://doi.org/10.3389/fimmu.2026.1742811, doi:10.3389/fimmu.2026.1742811. This article has 11 citations and is from a peer-reviewed journal.

24. (martinsen2026casereportstriking pages 2-3): Karen Helene Bronken Martinsen, Torstein Øverland, Janne Maren Strand, Asbjørg Stray-Pedersen, and Hans Christian Erichsen Landsverk. Case report: striking phenotypic variation in a family with heterozygous foxn1-deficiency. implications for treatment and management. Frontiers in Immunology, Nov 2026. URL: https://doi.org/10.3389/fimmu.2026.1885561, doi:10.3389/fimmu.2026.1885561. This article has 0 citations and is from a peer-reviewed journal.

25. (martinsen2026casereportstriking pages 3-4): Karen Helene Bronken Martinsen, Torstein Øverland, Janne Maren Strand, Asbjørg Stray-Pedersen, and Hans Christian Erichsen Landsverk. Case report: striking phenotypic variation in a family with heterozygous foxn1-deficiency. implications for treatment and management. Frontiers in Immunology, Nov 2026. URL: https://doi.org/10.3389/fimmu.2026.1885561, doi:10.3389/fimmu.2026.1885561. This article has 0 citations and is from a peer-reviewed journal.

26. (pasternak2024utilizationofnextgeneration pages 5-7): Yehonatan Pasternak, Linda Vong, Daniele Merico, Laura Abrego Fuentes, Ori Scott, Marina Sham, Meghan Fraser, Abby Watts-Dickens, Jessica Willett Pachul, Vy H.D. Kim, Christian R. Marshall, Stephen Scherer, and Chaim M. Roifman. Utilization of next-generation sequencing to define the role of heterozygous foxn1 variants in immunodeficiency. Journal of Allergy and Clinical Immunology: Global, 3:100267, Aug 2024. URL: https://doi.org/10.1016/j.jacig.2024.100267, doi:10.1016/j.jacig.2024.100267. This article has 5 citations.

27. (mustillo2023clinicalpracticeguidelines pages 5-7): Peter J. Mustillo, Kathleen E. Sullivan, Ivan K. Chinn, Luigi D. Notarangelo, Elie Haddad, E. Graham Davies, Maria Teresa de la Morena, Nicholas Hartog, Joyce E. Yu, Vivian P. Hernandez-Trujillo, Winnie Ip, Jose Franco, Eleonora Gambineri, Scott E. Hickey, Elizabeth Varga, and M. Louise Markert. Clinical practice guidelines for the immunological management of chromosome 22q11.2 deletion syndrome and other defects in thymic development. Journal of Clinical Immunology, 43:247-270, Jan 2023. URL: https://doi.org/10.1007/s10875-022-01418-y, doi:10.1007/s10875-022-01418-y. This article has 75 citations and is from a domain leading peer-reviewed journal.

28. (soomann2025naturalhistoryof pages 1-2): Maarja Soomann, Seraina Prader, Philipp K. A. Agyeman, Geraldine Blanchard-Rohner, Michael Buettcher, Christian R. Kahlert, Nicole Ritz, Aikaterini Theodoropoulou, Jana Pachlopnik Schmid, and Johannes Trück. Natural history of swiss infants with non-scid t-cell lymphopenia detected by newborn screening: a cohort study. Journal of Clinical Immunology, Nov 2025. URL: https://doi.org/10.1007/s10875-025-01945-4, doi:10.1007/s10875-025-01945-4. This article has 6 citations and is from a domain leading peer-reviewed journal.

29. (marakhonov2026first2yearexperience pages 4-6): Andrey Marakhonov, Anna Mukhina, Irina Efimova, Natalia Balinova, Maria Ampleeva, Anastasia Bobreshova, Yulia Rodina, Dmitry Pershin, Viktoriia Zabnenkova, Oxana Ryzhkova, Zhanna Markova, Nadezhda Shilova, Ilya Zhanin, Kirill Savostyanov, Svetlana Matulevich, Fanil Bilalov, Alexander Koroteev, Andrey Donnikov, Dmitry Trofimov, Tatyana Bairova, Gulnara Seitova, Sergei Mordanov, Elena Nikolaeva, Zareta Esmurzieva, Elena Skorobogatova, Lyudmila Olkhova, Larisa Vakhonina, Daria Kostenko, Gleb Bronin, Sergey Zimin, Tatiana Bykova, Dmitry Balashov, Rena Zinchenko, Nikolai Grachev, Sergey Voronin, Anna Shcherbina, and Sergey Kutsev. First 2-year experience of nationwide newborn screening for severe forms of t and b cell immunodeficiency: 2.3 million newborns analyzed using trec and krec in russia. Frontiers in Immunology, Feb 2026. URL: https://doi.org/10.3389/fimmu.2026.1742811, doi:10.3389/fimmu.2026.1742811. This article has 11 citations and is from a peer-reviewed journal.

30. (mustillo2023clinicalpracticeguidelines pages 8-10): Peter J. Mustillo, Kathleen E. Sullivan, Ivan K. Chinn, Luigi D. Notarangelo, Elie Haddad, E. Graham Davies, Maria Teresa de la Morena, Nicholas Hartog, Joyce E. Yu, Vivian P. Hernandez-Trujillo, Winnie Ip, Jose Franco, Eleonora Gambineri, Scott E. Hickey, Elizabeth Varga, and M. Louise Markert. Clinical practice guidelines for the immunological management of chromosome 22q11.2 deletion syndrome and other defects in thymic development. Journal of Clinical Immunology, 43:247-270, Jan 2023. URL: https://doi.org/10.1007/s10875-022-01418-y, doi:10.1007/s10875-022-01418-y. This article has 75 citations and is from a domain leading peer-reviewed journal.

31. (mustillo2023clinicalpracticeguidelines pages 10-12): Peter J. Mustillo, Kathleen E. Sullivan, Ivan K. Chinn, Luigi D. Notarangelo, Elie Haddad, E. Graham Davies, Maria Teresa de la Morena, Nicholas Hartog, Joyce E. Yu, Vivian P. Hernandez-Trujillo, Winnie Ip, Jose Franco, Eleonora Gambineri, Scott E. Hickey, Elizabeth Varga, and M. Louise Markert. Clinical practice guidelines for the immunological management of chromosome 22q11.2 deletion syndrome and other defects in thymic development. Journal of Clinical Immunology, 43:247-270, Jan 2023. URL: https://doi.org/10.1007/s10875-022-01418-y, doi:10.1007/s10875-022-01418-y. This article has 75 citations and is from a domain leading peer-reviewed journal.

32. (bosticardo2019heterozygousfoxn1variants pages 9-11): Marita Bosticardo, Yasuhiro Yamazaki, Jennifer Cowan, Giuliana Giardino, Cristina Corsino, Giulia Scalia, Rosaria Prencipe, Melanie Ruffner, David A. Hill, Inga Sakovich, Irma Yemialyanava, Jonathan S. Tam, Nurcicek Padem, Melissa E. Elder, John W. Sleasman, Elena Perez, Hana Niebur, Christine M. Seroogy, Svetlana Sharapova, Jennifer Gebbia, Gary Ira Kleiner, Jane Peake, Jordan K. Abbott, Erwin W. Gelfand, Elena Crestani, Catherine Biggs, Manish J. Butte, Nicholas Hartog, Anthony Hayward, Karin Chen, Jennifer Heimall, Filiz Seeborg, Lisa M. Bartnikas, Megan A. Cooper, Claudio Pignata, Avinash Bhandoola, and Luigi D. Notarangelo. Heterozygous foxn1 variants cause low trecs and severe t cell lymphopenia, revealing a crucial role of foxn1 in supporting early thymopoiesis. American journal of human genetics, 105:549-561, Sep 2019. URL: https://doi.org/10.1016/j.ajhg.2019.07.014, doi:10.1016/j.ajhg.2019.07.014. This article has 98 citations and is from a highest quality peer-reviewed journal.

33. (bosticardo2019heterozygousfoxn1variants pages 2-3): Marita Bosticardo, Yasuhiro Yamazaki, Jennifer Cowan, Giuliana Giardino, Cristina Corsino, Giulia Scalia, Rosaria Prencipe, Melanie Ruffner, David A. Hill, Inga Sakovich, Irma Yemialyanava, Jonathan S. Tam, Nurcicek Padem, Melissa E. Elder, John W. Sleasman, Elena Perez, Hana Niebur, Christine M. Seroogy, Svetlana Sharapova, Jennifer Gebbia, Gary Ira Kleiner, Jane Peake, Jordan K. Abbott, Erwin W. Gelfand, Elena Crestani, Catherine Biggs, Manish J. Butte, Nicholas Hartog, Anthony Hayward, Karin Chen, Jennifer Heimall, Filiz Seeborg, Lisa M. Bartnikas, Megan A. Cooper, Claudio Pignata, Avinash Bhandoola, and Luigi D. Notarangelo. Heterozygous foxn1 variants cause low trecs and severe t cell lymphopenia, revealing a crucial role of foxn1 in supporting early thymopoiesis. American journal of human genetics, 105:549-561, Sep 2019. URL: https://doi.org/10.1016/j.ajhg.2019.07.014, doi:10.1016/j.ajhg.2019.07.014. This article has 98 citations and is from a highest quality peer-reviewed journal.

34. (pasternak2024utilizationofnextgeneration pages 7-8): Yehonatan Pasternak, Linda Vong, Daniele Merico, Laura Abrego Fuentes, Ori Scott, Marina Sham, Meghan Fraser, Abby Watts-Dickens, Jessica Willett Pachul, Vy H.D. Kim, Christian R. Marshall, Stephen Scherer, and Chaim M. Roifman. Utilization of next-generation sequencing to define the role of heterozygous foxn1 variants in immunodeficiency. Journal of Allergy and Clinical Immunology: Global, 3:100267, Aug 2024. URL: https://doi.org/10.1016/j.jacig.2024.100267, doi:10.1016/j.jacig.2024.100267. This article has 5 citations.

35. (voss2024peripheraltcell pages 5-7): Kelsey Voss, Todd Bartkowiak, Allison E Sewell, Channing Chi, Madelyn D Landis, Samuel Schaefer, Heather H Pua, James A Connelly, Jonathan M Irish, Jeffrey C Rathmell, and Saara Kaviany. Peripheral t cell development and immunophenotyping of twins with heterozygous foxn1 mutations. ImmunoHorizons, 8:492-499, Jul 2024. URL: https://doi.org/10.4049/immunohorizons.2400006, doi:10.4049/immunohorizons.2400006. This article has 1 citations and is from a peer-reviewed journal.

36. (rota2021foxn1formshigherorder pages 3-4): Ioanna A. Rota, Adam E. Handel, Stefano Maio, Fabian Klein, Fatima Dhalla, Mary E. Deadman, Stanley Cheuk, Joseph A. Newman, Yale S. Michaels, Saulius Zuklys, Nicolas Prevot, Philip Hublitz, Philip D. Charles, Athina Soragia Gkazi, Eleni Adamopoulou, Waseem Qasim, Edward Graham Davies, Imelda Hanson, Alistair T. Pagnamenta, Carme Camps, Helene M. Dreau, Andrea White, Kieran James, Roman Fischer, Opher Gileadi, Jenny C. Taylor, Tudor Fulga, B. Christoffer Lagerholm, Graham Anderson, Erdinc Sezgin, and Georg A. Holländer. Foxn1 forms higher-order nuclear condensates displaced by mutations causing immunodeficiency. Science Advances, Dec 2021. URL: https://doi.org/10.1126/sciadv.abj9247, doi:10.1126/sciadv.abj9247. This article has 28 citations and is from a highest quality peer-reviewed journal.

37. (schorpp2023foxn1isnot pages 1-2): Michael Schorpp, Jeremy B. Swann, Isabell Hess, Hsuan‐Ching Ho, Theodore W. Pietsch, and Thomas Boehm. <i>foxn1</i> is not essential for t‐cell development in teleosts. European Journal of Immunology, Sep 2023. URL: https://doi.org/10.1002/eji.202350725, doi:10.1002/eji.202350725. This article has 5 citations and is from a peer-reviewed journal.

38. (hubscher2024thymicepithelialorganoids pages 1-3): Tania Hübscher, L. Francisco Lorenzo-Martín, Thomas Barthlott, Lucie Tillard, Jakob J. Langer, Paul Rouse, C. Clare Blackburn, Georg Holländer, and Matthias P. Lutolf. Thymic epithelial organoids mediate t-cell development. Development, Sep 2024. URL: https://doi.org/10.1242/dev.202853, doi:10.1242/dev.202853. This article has 26 citations and is from a domain leading peer-reviewed journal.

39. (bosticardo2019heterozygousfoxn1variants media 859321e5): Marita Bosticardo, Yasuhiro Yamazaki, Jennifer Cowan, Giuliana Giardino, Cristina Corsino, Giulia Scalia, Rosaria Prencipe, Melanie Ruffner, David A. Hill, Inga Sakovich, Irma Yemialyanava, Jonathan S. Tam, Nurcicek Padem, Melissa E. Elder, John W. Sleasman, Elena Perez, Hana Niebur, Christine M. Seroogy, Svetlana Sharapova, Jennifer Gebbia, Gary Ira Kleiner, Jane Peake, Jordan K. Abbott, Erwin W. Gelfand, Elena Crestani, Catherine Biggs, Manish J. Butte, Nicholas Hartog, Anthony Hayward, Karin Chen, Jennifer Heimall, Filiz Seeborg, Lisa M. Bartnikas, Megan A. Cooper, Claudio Pignata, Avinash Bhandoola, and Luigi D. Notarangelo. Heterozygous foxn1 variants cause low trecs and severe t cell lymphopenia, revealing a crucial role of foxn1 in supporting early thymopoiesis. American journal of human genetics, 105:549-561, Sep 2019. URL: https://doi.org/10.1016/j.ajhg.2019.07.014, doi:10.1016/j.ajhg.2019.07.014. This article has 98 citations and is from a highest quality peer-reviewed journal.

40. (mustillo2023clinicalpracticeguidelines pages 7-8): Peter J. Mustillo, Kathleen E. Sullivan, Ivan K. Chinn, Luigi D. Notarangelo, Elie Haddad, E. Graham Davies, Maria Teresa de la Morena, Nicholas Hartog, Joyce E. Yu, Vivian P. Hernandez-Trujillo, Winnie Ip, Jose Franco, Eleonora Gambineri, Scott E. Hickey, Elizabeth Varga, and M. Louise Markert. Clinical practice guidelines for the immunological management of chromosome 22q11.2 deletion syndrome and other defects in thymic development. Journal of Clinical Immunology, 43:247-270, Jan 2023. URL: https://doi.org/10.1007/s10875-022-01418-y, doi:10.1007/s10875-022-01418-y. This article has 75 citations and is from a domain leading peer-reviewed journal.

41. (scott2021anovelsplice pages 1-2): Ori Scott, Jenny Garkaby, Jessica Willett-Pachul, Amarilla B. Mandola, Daniele Merico, and Yehonatan Pasternak. A novel splice site variant in <i>foxn1</i> in a patient with abnormal newborn screening for severe combined immunodeficiency and congenital lymphopenia. LymphoSign Journal, 8:1-4, Mar 2021. URL: https://doi.org/10.14785/lymphosign-2021-0013, doi:10.14785/lymphosign-2021-0013. This article has 6 citations.

42. (mustillo2023clinicalpracticeguidelines pages 16-17): Peter J. Mustillo, Kathleen E. Sullivan, Ivan K. Chinn, Luigi D. Notarangelo, Elie Haddad, E. Graham Davies, Maria Teresa de la Morena, Nicholas Hartog, Joyce E. Yu, Vivian P. Hernandez-Trujillo, Winnie Ip, Jose Franco, Eleonora Gambineri, Scott E. Hickey, Elizabeth Varga, and M. Louise Markert. Clinical practice guidelines for the immunological management of chromosome 22q11.2 deletion syndrome and other defects in thymic development. Journal of Clinical Immunology, 43:247-270, Jan 2023. URL: https://doi.org/10.1007/s10875-022-01418-y, doi:10.1007/s10875-022-01418-y. This article has 75 citations and is from a domain leading peer-reviewed journal.

43. (NCT01220531 chunk 1):  Thymus Transplantation Safety-Efficacy. Sumitomo Pharma Switzerland GmbH. 2010. ClinicalTrials.gov Identifier: NCT01220531

44. (markert2011firstuseof pages 1-3): M. Louise Markert, José G. Marques, Bénédicte Neven, Blythe H. Devlin, Elizabeth A. McCarthy, Ivan K. Chinn, Adriana S. Albuquerque, Susana L. Silva, Claudio Pignata, Geneviève de Saint Basile, Rui M. Victorino, Capucine Picard, Marianne Debre, Nizar Mahlaoui, Alain Fischer, and Ana E. Sousa. First use of thymus transplantation therapy for foxn1 deficiency (nude/scid): a report of 2 cases. Blood, 117 2:688-96, Jan 2011. URL: https://doi.org/10.1182/blood-2010-06-292490, doi:10.1182/blood-2010-06-292490. This article has 140 citations and is from a highest quality peer-reviewed journal.

45. (mustillo2023clinicalpracticeguidelines pages 17-19): Peter J. Mustillo, Kathleen E. Sullivan, Ivan K. Chinn, Luigi D. Notarangelo, Elie Haddad, E. Graham Davies, Maria Teresa de la Morena, Nicholas Hartog, Joyce E. Yu, Vivian P. Hernandez-Trujillo, Winnie Ip, Jose Franco, Eleonora Gambineri, Scott E. Hickey, Elizabeth Varga, and M. Louise Markert. Clinical practice guidelines for the immunological management of chromosome 22q11.2 deletion syndrome and other defects in thymic development. Journal of Clinical Immunology, 43:247-270, Jan 2023. URL: https://doi.org/10.1007/s10875-022-01418-y, doi:10.1007/s10875-022-01418-y. This article has 75 citations and is from a domain leading peer-reviewed journal.

46. (NCT05329935 chunk 1):  Congenital Athymia Patient Registry. Sumitomo Pharma Switzerland GmbH. 2022. ClinicalTrials.gov Identifier: NCT05329935

47. (mustillo2023clinicalpracticeguidelines pages 13-15): Peter J. Mustillo, Kathleen E. Sullivan, Ivan K. Chinn, Luigi D. Notarangelo, Elie Haddad, E. Graham Davies, Maria Teresa de la Morena, Nicholas Hartog, Joyce E. Yu, Vivian P. Hernandez-Trujillo, Winnie Ip, Jose Franco, Eleonora Gambineri, Scott E. Hickey, Elizabeth Varga, and M. Louise Markert. Clinical practice guidelines for the immunological management of chromosome 22q11.2 deletion syndrome and other defects in thymic development. Journal of Clinical Immunology, 43:247-270, Jan 2023. URL: https://doi.org/10.1007/s10875-022-01418-y, doi:10.1007/s10875-022-01418-y. This article has 75 citations and is from a domain leading peer-reviewed journal.

48. (mustillo2023clinicalpracticeguidelines pages 15-16): Peter J. Mustillo, Kathleen E. Sullivan, Ivan K. Chinn, Luigi D. Notarangelo, Elie Haddad, E. Graham Davies, Maria Teresa de la Morena, Nicholas Hartog, Joyce E. Yu, Vivian P. Hernandez-Trujillo, Winnie Ip, Jose Franco, Eleonora Gambineri, Scott E. Hickey, Elizabeth Varga, and M. Louise Markert. Clinical practice guidelines for the immunological management of chromosome 22q11.2 deletion syndrome and other defects in thymic development. Journal of Clinical Immunology, 43:247-270, Jan 2023. URL: https://doi.org/10.1007/s10875-022-01418-y, doi:10.1007/s10875-022-01418-y. This article has 75 citations and is from a domain leading peer-reviewed journal.

49. (chen2009foxn1isrequired pages 1-2): Lizhen Chen, Shiyun Xiao, and Nancy R. Manley. Foxn1 is required to maintain the postnatal thymic microenvironment in a dosage-sensitive manner. Blood, 113 3:567-74, Jan 2009. URL: https://doi.org/10.1182/blood-2008-05-156265, doi:10.1182/blood-2008-05-156265. This article has 287 citations and is from a highest quality peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](T-cell_Lymphopenia_Infantile_With_Or_Without_Nail_Dystrophy_Autosomal_Dominant-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000042 The requested panels D-H from Figure 2 show age-dependent T cell counts in individuals with heterozygous FOXN1 variants. Specifical](T-cell_Lymphopenia_Infantile_With_Or_Without_Nail_Dystrophy_Autosomal_Dominant-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 16 |
| On topic | 9 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 2 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618806` (2 mentions)
- `OMIM:601705` (1 mention)

1 of 3 terms resolved to a current term; the rest could not be looked up either way.