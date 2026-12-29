---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T17:39:59.690829'
end_time: '2026-12-14T17:51:34.213104'
duration_seconds: 694.52
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Recurrent Pregnancy Loss
  mondo_id: MONDO:0006774
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: recurrent miscarriage; habitual abortion; RPL
provider_config:
  trajectory_id: 10870950-3216-4cdc-9edb-4f101dcd5240
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 10870950-3216-4cdc-9edb-4f101dcd5240
trajectory_id: 10870950-3216-4cdc-9edb-4f101dcd5240
answer_status: successful
citation_count: 76
reference_validation:
  total_references: 24
  verified: 24
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 24
  on_topic: 11
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Recurrent_Pregnancy_Loss-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Recurrent_Pregnancy_Loss-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000077 As requested, here are Table I and Table
    II from the ESHRE guideline, which provide a comparison between the 2017 and 2022
    recommen'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Recurrent Pregnancy Loss
- **MONDO ID:** MONDO:0006774 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** recurrent miscarriage; habitual abortion; RPL
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Recurrent Pregnancy Loss** covering all of the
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

# Recurrent pregnancy loss: disease-characteristics research report

**Identity and scope.** Recurrent pregnancy loss (RPL; recurrent miscarriage, habitual abortion) is a heterogeneous reproductive condition, **not a Mendelian disease with one causal gene**. Its initiating causes may reside in the embryo, either parent, the uterus, or a maternal systemic condition. The requested identifier is **MONDO:0006774, supplied by the query but not independently cross-validated here**; no causal-gene or OMIM identifier was supplied, and neither should be inferred from a similarly named disorder. The 2023 ESHRE guideline defines RPL as **two or more pregnancy losses**, excluding ectopic and molar pregnancies; the 2023 RCOG guideline uses **three or more first-trimester miscarriages**, while permitting investigation after two when a pathological pattern is suspected. These are definitions of a *history across pregnancies*, not a diagnosis made from a single bleeding episode. (atik2023eshreguidelinerecurrent pages 2-3, regan2023recurrentmiscarriagegreen‐topguideline pages 1-2)

**Evidence and coding conventions.** Figures below describe specified research cohorts, not universal phenotype frequencies. Guideline recommendations, human observational associations, randomized clinical outcomes, and mouse or cell-culture experiments are distinguished. The supplied MONDO identifier cannot establish an OMIM, Orphanet, ICD-10/ICD-11 or MeSH cross-reference; none is asserted. Likewise, precise HP, GO, CL, UBERON, HGNC, CHEBI and NCIT CURIE–label pairs were not independently verified with an ontology lookup and are intentionally **not fabricated**. Descriptive candidate terms for subsequent ontology curation are given without identifiers. Unless indicated otherwise, these are *aggregated disease-level findings*, not access to an individual’s EHR. (atik2023eshreguidelinerecurrent pages 1-2, atik2023eshreguidelinerecurrent pages 2-3)

## 1. Disease information and epidemiology

ESHRE estimates that RPL affects about **1–2% of couples** under its definition. Reported frequencies vary greatly with the number and type of losses counted and the sampled population: in a 2023 Nigerian cross-sectional sample of **378 already-pregnant hospital attendees**, 58/378 (**15.34%**) reported at least two prior losses, versus 20/378 (**5.29%**) meeting a three-consecutive-loss criterion. **These are not community prevalence estimates**. There is no well-established population incidence per 100,000 person-years; the relevant denominators are women or couples with pregnancy exposure, not all inhabitants or all pregnancies. Some cases remain unexplained after conventional work-up, but published unexplained fractions depend on the investigation performed. ESHRE’s abstract states that “the absence of a unified definition of RPL is one of the most critical consequences of the limited scientific evidence in the field.” (atik2023eshreguidelinerecurrent pages 1-2, atik2023eshreguidelinerecurrent pages 2-3, eleje2023prevalenceandassociated pages 1-2)

*Key resources:* ESHRE, “ESHRE guideline: recurrent pregnancy loss: an update in 2022,” published **2023**, https://doi.org/10.1093/hropen/hoad002; RCOG, *Green-top Guideline No. 17*, **2023**, https://doi.org/10.1111/1471-0528.17515; Eleje and colleagues, **February 2023**, https://doi.org/10.3389/frph.2023.1049711. PubMed links can be resolved by searching these DOIs; **PMID numbers were not verified** in the available records and are not guessed. (atik2023eshreguidelinerecurrent pages 1-2, regan2023recurrentmiscarriagegreen‐topguideline pages 1-2, eleje2023prevalenceandassociated pages 1-2)

## 2. Etiology: causal and protective factors

**Embryonic genetics and parental chromosomes.** Meiotic chromosome errors, including autosomal trisomy, monosomy X and polyploidy, can make an individual conceptus nonviable; a parent with a balanced rearrangement can produce an embryo with an unbalanced chromosome complement. In a **2024 RPL-specific** retrospective series, among **225 women** with consecutively analyzed losses, 74 (**33%**) had repeatedly normal cytogenetic findings, 71 (**32%**) alternated between normal and abnormal findings, and 80 (**35%**) had repeatedly abnormal findings. Repeatedly abnormal does **not** mean the *same* abnormality: 69/80 women had numerical changes involving different chromosomes. A separate 2024 study of **1,220 miscarriage tissues, not exclusively RPL**, found abnormal chromosomal microarray results in 684 (**56.07%**), including aneuploidy in **555/684 abnormal samples**; using that result as an RPL prevalence would be erroneous. In a cohort of **213 RPL couples**, 16/426 tested parents (**3.8% of individuals**) had an abnormal karyotype, but only four individuals (**0.94% of the full sample**) were abnormal in an unselected stratum, supporting targeted assessment. (diadamo2024patternsofcytogenomic pages 6-7, diadamo2024patternsofcytogenomic pages 1-2, xu2024applicationofchromosomal pages 1-2, popescuhobeanu2024thevalueof pages 1-2)

**Maternal anatomy, autoimmunity and endocrine disease.** Congenital uterine shape abnormalities, cavity-distorting lesions and adenomyosis merit evaluation; their presence alone does not prove causation. Among **442 highly selected** women with previously unexplained first-trimester RPL, 3D ultrasonography identified partial septa in **7% or 14%**, depending on the classification, adenomyosis in **23%**, and intracavitary type 0–2 myomas and polyps in **4% each**; without non-RPL controls, the study could not estimate attributable risk. Antiphospholipid syndrome (APS) is the clearest treatable acquired immune category. In **165 referred women** in a 2024 French study, **24 (14.5%)** met older Sydney APS criteria but **two (1.2%)** met the newer 2023 ACR/EULAR *classification* criteria: classification rules must not be mistaken for an interchangeable clinical diagnostic test. Assess thyroid dysfunction; thyroid-antibody positivity in a person with normal thyroid function does not itself establish a treatable cause. Routine inherited-thrombophilia attribution to first-trimester RPL is weak. (busnelli2024theimportanceof pages 1-2, mercier2024prevalenceofantiphospholipid pages 1-2, regan2023recurrentmiscarriagegreen‐topguideline pages 1-2, atik2023eshreguidelinerecurrent pages 3-4)

**Age, lifestyle, environment and infection.** Increasing maternal age is a particularly important risk factor and accompanies higher embryonic aneuploidy; consider paternal age and both partners’ smoking, weight, alcohol and exercise patterns. RCOG advises a maternal BMI of **19–25 kg/m²**, smoking cessation, limiting alcohol and caffeine below **200 mg/day**; these are prudent guideline measures, **not trial-proven RPL cures**. High-dose toxicants, occupational exposures and air pollution warrant exposure histories when clinically relevant, but no specific chemical, radiation dose or gene-by-pollutant interaction has been established as a routine RPL diagnostic biomarker in the examined evidence. Acute infection can cause pregnancy loss, whereas **routine infection screening** for otherwise unexplained RPL is not recommended by RCOG. ESHRE cautions that stress has **not** been shown to be a direct cause of pregnancy loss: psychological distress should not be assigned blame for miscarriage. (atik2023eshreguidelinerecurrent pages 2-3, atik2023eshreguidelinerecurrent pages 3-4, regan2023recurrentmiscarriagegreen‐topguideline pages 1-2)

**Genetic susceptibility and protection: a notable 2024 advance.** A Japanese-ancestry genome-wide association study of **1,728 unexplained-RPL cases and 24,315 female controls** identified a 6p21 signal: **rs9263738**, risk-allele frequency **0.871**, odds ratio **1.51** (95% CI **1.33–1.72**). A population-specific haplotype containing **HLA-C*12:02, HLA-B*52:01 and HLA-DRB1*15:02** was associated with *lower* odds, **0.65** (95% CI **0.57–0.75**), haplotype frequency **0.108**. Rare **CDH11** predicted loss-of-function variation was associated with increased odds, **3.29** (95% CI **1.78–5.76**). These are **susceptibility/protective associations**, not a clinically validated monogenic RPL diagnosis, a proven causal allele, or a generalizable protection estimate outside the population studied. The abstract describes “a population-specific common long-range haplotype with a protective effect.” No protective response to a particular diet, supplement or individual gene–environment combination has been quantified sufficiently to prescribe it as an RPL-specific intervention. Sonehara and colleagues, **July 2024**, https://doi.org/10.1038/s41467-024-49993-5. (sonehara2024commonandrare pages 1-2)

## 3. Phenotypes and quality-of-life impact

The **defining clinical phenotype** is *repeated spontaneous pregnancy loss during reproductive adulthood*. A loss may present with early-pregnancy vaginal bleeding, pelvic pain/cramping, passage of tissue, or a nonviable intrauterine pregnancy detected on ultrasound without preceding symptoms. These manifestations are **episodic within separate pregnancies**; their severity ranges from minimal bleeding to significant hemorrhage, but the retrieved RPL-specific cohorts do not provide reliable percentages for each symptom. A positive pregnancy test followed by no persisting pregnancy, ultrasound evidence of embryonic demise, and cytogenetic abnormalities of products of conception are **clinical/laboratory findings**, not simultaneous requirements of all RPL definitions. Organ-system manifestations depend on the particular underlying cause; no defining dysmorphism, behavioral syndrome or fixed progressive physical deficit is established. Descriptive HPO-curation candidates are *recurrent miscarriage/pregnancy loss*, *vaginal bleeding in pregnancy*, *abdominal pain*, *abnormal uterine morphology* and *fetal aneuploidy*; assign specific HP IDs only after term-level verification. (atik2023eshreguidelinerecurrent pages 2-3, regan2023recurrentmiscarriagegreen‐topguideline pages 1-2, diadamo2024patternsofcytogenomic pages 1-2, busnelli2024theimportanceof pages 1-2)

**Psychosocial manifestations** may include grief, anxiety, depressive symptoms, fear in a subsequent pregnancy and impacts on relationships and daily functioning. These are possible outcomes, **not obligatory signs or proof of a psychological cause**. ESHRE emphasizes listening skills and individualized supportive care for women and partners; dedicated clinics may provide continuity and early-pregnancy monitoring. No single RPL-wide prevalence or universally applicable EQ-5D/SF-36 score for these outcomes was established in the evidence gathered. Candidate concepts for annotation are *anxiety*, *depressed mood* and *impaired quality of life*, without unverified HP identifiers. (atik2023eshreguidelinerecurrent pages 1-2, atik2023eshreguidelinerecurrent pages 2-3, regan2023recurrentmiscarriagegreen‐topguideline pages 1-2)

**Phenotype modifiers and denominators.** The 2024 ultrasound series was restricted to ages **25–42** and therefore must not define population-wide age of onset. Its anatomical findings were observed in selected participants, not all people with RPL. The 2024 French series’ APS fraction is *criterion-dependent*, and an ANA-positive laboratory result was **not prognostic** in a 1,021-woman unexplained-RPL cohort. These are explanatory or associated phenotypes rather than defining clinical signs. (busnelli2024theimportanceof pages 1-2, mercier2024prevalenceofantiphospholipid pages 1-2, yoshihara2024associationbetweenantinuclear pages 1-2)

## 4. Genetic and molecular information

**There is no single RPL causal gene, characteristic variant, OMIM disease-gene relationship, mode of inheritance, penetrance, carrier frequency or founder mutation for this clinical umbrella.** Classify findings at the appropriate level: (i) a *maternal susceptibility association* such as the HLA haplotype or predicted **CDH11** loss of function; (ii) a *constitutional parental chromosome rearrangement* increasing the chance of an unbalanced conception; or (iii) a *pathogenic genotype in an individual embryo*, which may explain that embryo’s loss without constituting a maternal RPL gene. Do not label a GWAS SNP “pathogenic” under ACMG/AMP criteria or give an unverified gnomAD frequency, HGNC number or OMIM gene number. Rearrangements are germline/constitutional when parental; most conceptus aneuploidies arise during gametogenesis or early development rather than being maternal somatic mutations. Somatic cancer-variant resources, repeat-expansion screens and mitochondrial sequencing are **not routine RPL investigations**. (sonehara2024commonandrare pages 1-2, diadamo2024patternsofcytogenomic pages 6-7, popescuhobeanu2024thevalueof pages 1-2, regan2023recurrentmiscarriagegreen‐topguideline pages 1-2)

The **later, not 2023–24**, genomic literature illustrates this distinction. Whole-genome analysis of **1,007 pregnancy-loss fetal specimens** with **934 parental specimens** (**467 trios**) found chromosome abnormalities in approximately half of the study set and estimated that a pathogenic *fetal* small-sequence-variant genotype causes approximately **one loss per 136 pregnancies**; this is **not an RPL-specific incidence**. A **2026** study of **118 families selected for recurrent euploid losses** found pathogenic/likely pathogenic variants in **18 families (15.3%)**, across **17 genes**, with parental germline mosaicism observed for **FGFR2** and **PORCN** in two families. Such findings can represent fetal developmental diseases with distinct inheritance, not newly established universal maternal RPL genes. Arnadottir and colleagues, **May 2025**, https://doi.org/10.1038/s41586-025-09031-w; Aminbeidokhti and colleagues, **November 2026**, https://doi.org/10.1186/s13073-026-01817-5. (aminbeidokhti2026geneticvariantsin pages 1-2, arnadottir2025sequencediversitylost pages 1-2)

**Epigenetics and molecular profiling.** Human endometrial cell studies identify divergent decidual programs marked by **DIO2** and **SCARA5**, oxidative-stress responses, senescence and changes in progesterone responsiveness; marker expression is **not equivalent to a clinically classified pathogenic germline variant**. A 2024 bioinformatic study implicated expression of ER-stress-related **TMEM33, QRICH1, MBTPS2, ERN1 and BAK1** in recurrent spontaneous abortion; this is association-based, without validated diagnostic thresholds or proof that any one gene initiates RPL. DNA-methylation, miRNA, proteomic, metabolomic and lipidomic candidate profiles are research-stage; no omics assay from the retrieved studies is an accepted stand-alone diagnostic test. (lucas2020recurrentpregnancyloss pages 1-2, lucas2020recurrentpregnancyloss pages 3-4, tang2024exploringtherole pages 1-2)

## 5. Environmental and lifestyle information

Record both partners’ medication, smoking, alcohol, weight, age and possible workplace or household exposures, and address correctable risks alongside evaluation of endocrine or systemic disease. The direct RPL-specific effect size for changing an exposure is usually **not established**; counseling should distinguish a plausible protective practice from proven prevention of recurrence. Routine microbiome profiling or pathogen panels are unsupported in otherwise unexplained RPL; suspected symptomatic infection is investigated on its own clinical merits. No infectious species, NCBI taxon or chemical CHEBI term is assigned as a universal etiologic agent. (atik2023eshreguidelinerecurrent pages 2-3, atik2023eshreguidelinerecurrent pages 3-4, regan2023recurrentmiscarriagegreen‐topguideline pages 1-2)

## 6. Mechanism and pathophysiology

**Ordered, branching causal chain—each conception can follow a different branch:**

1. **Initiation:** Increasing oocyte age and meiotic error, a parental balanced rearrangement, or a lethal embryonic genotype **leads to** chromosomally or developmentally compromised conceptuses (**embryo-intrinsic branch**). Maternal APS antibodies, a relevant uterine lesion or impaired endometrial adaptation **lead to** distinct maternal–placental vulnerabilities (**maternal branch**). Assignment of any one branch to a patient requires testing. (diadamo2024patternsofcytogenomic pages 6-7, xu2024applicationofchromosomal pages 1-2, busnelli2024theimportanceof pages 1-2, regan2023recurrentmiscarriagegreen‐topguideline pages 1-2)
2. **Embryo-intrinsic branch:** Embryonic aneuploidy or an unbalanced structural genome **leads to** abnormal developmental gene dosage or failed development, which **results in** pregnancy demise. For an individual abnormal sample this is biologically established; whether future losses share that cause **cannot be inferred** without testing them. (diadamo2024patternsofcytogenomic pages 6-7, diadamo2024patternsofcytogenomic pages 1-2, xu2024applicationofchromosomal pages 1-2)
3. **Uterine/decidual branch:** Inadequate or abnormal progesterone-responsive differentiation of endometrial stromal cells **leads to** an altered decidual-cell versus senescent-cell balance. In cultured human cells this differentiation and its progesterone resistance are experimentally described; the step from a premorbid patient biopsy to an individual later miscarriage **remains inferred**. (lucas2020recurrentpregnancyloss pages 1-2, lucas2020recurrentpregnancyloss pages 3-4)
4. **Decidual–immune branch:** Persistent senescence and inflammatory signaling **lead to** disturbed stromal–immune communication and potentially impaired trophoblast support. A **2024 induced mouse model** showed IL-17/TNF-associated stromal signatures and reduced NK-cell **Spp1**, with partial restoration after mesenchymal-stem-cell treatment; extending that rescue to human live births **is inferred, not demonstrated**. (jin2024decipheringdecidualdeficiencies pages 1-2)
5. **Parallel APS branch:** Persistent pathogenic antiphospholipid antibodies **lead to** placental inflammatory/thrombotic injury and compromised pregnancy support; a treatable APS-associated clinical subgroup is supported by guideline assessment and the differential evidence for aspirin plus heparin. The mechanism should **not** be extended to every person with inherited thrombophilia or unexplained RPL. (regan2023recurrentmiscarriagegreen‐topguideline pages 1-2, quenbUnknownyearcoomarasam.ongpg pages 1-3, regan2023recurrentmiscarriagegreen‐topguideline pages 14-14)
6. **Tissue-level convergence:** Impaired embryonic viability and/or failed endometrial–trophoblast support **results in** pregnancy nonviability and spontaneous loss. Repetition in **separate pregnancies** **results in** the RPL clinical phenotype; the downstream grief and uncertainty may **lead to** impaired quality of life, without implying they initiated the loss. (atik2023eshreguidelinerecurrent pages 2-3, diadamo2024patternsofcytogenomic pages 6-7, lucas2020recurrentpregnancyloss pages 1-2)

**Cell types, locations and molecular detail.** Upstream cell populations include oocytes and embryonic/trophoblast cells; at the maternal–fetal interface, relevant populations are endometrial/decidual stromal cells, uterine NK cells, macrophages and T cells. In cultured human stromal cells, initial stress precedes either differentiated decidual cells or senescent decidual cells; the latter can acquire an inflammatory, matrix-remodeling secretory program and reduced responsiveness to continued progesterone/cAMP differentiation signals. The 2024 mouse single-cell study identified **14 decidual clusters**, with affected stromal **Str_1** signatures, IL-17/TNF signaling and altered NK communication; WJ-derived mesenchymal stem cells changed these readouts, but did **not** establish a human treatment. A **2025 human spatial-transcriptomic** study of **six healthy and four RPL sections** observed reduced growth-supporting dNK1 and dM2 macrophage populations in the implantation zone, more CD8-positive cytotoxic cells and nominated nuclear transcription factor **FOSL2** in IL-15-responsive NK-cell regulation. This small, cross-sectional study identifies spatial associations, not prospective causality. Lucas and colleagues, **January 2020**, https://doi.org/10.1038/s42003-020-0763-1; Jin and colleagues, **July 2024**, https://doi.org/10.1186/s13287-024-03854-6; Sha and colleagues, **October 2025**, https://doi.org/10.1093/gpbjnl/qzaf080. (lucas2020recurrentpregnancyloss pages 1-2, sha2025spatialtranscriptomicsof pages 1-3, jin2024decipheringdecidualdeficiencies pages 1-2)

The evidence also raises **oxidative stress, ER protein-homeostasis responses, glycolytic demand and chromatin/transcriptional regulation**, but does not justify a universal Wnt, PI3K–AKT, mTOR or MAPK causal cascade for all RPL. An endometrial expression analysis proposed ER-stress–immune associations, **without perturbational proof**. Suggested *concepts* for subsequent GO/CL curation include *meiotic chromosome segregation*, *decidualization*, *cellular senescence*, *inflammatory response*, *immune tolerance*, *trophoblast differentiation*, *uterine NK cell*, *decidual stromal cell* and *macrophage*. Exact GO and CL IDs, and protein-localization assertions beyond the described ER/nuclear findings, remain unverified. (lucas2020recurrentpregnancyloss pages 1-2, sha2025spatialtranscriptomicsof pages 1-3, jin2024decipheringdecidualdeficiencies pages 1-2, tang2024exploringtherole pages 1-2)

## 7. Anatomical structures affected

The clinically relevant primary structures are the **uterine endometrium and decidua, uterine cavity, embryo and early placental/trophoblast tissues**. Uterine shape and myometrial adenomyosis may be contributory in a subset; APS and some endocrine diseases are systemic comorbidities rather than identical uterine lesions. At tissue level, implantation-zone immune–stromal relationships and glandular/secretory decidual architecture have been described by spatial profiling. At subcellular level, experimental observations implicate **chromosomes/nucleus**, and an exploratory transcriptomic analysis implicates the **endoplasmic reticulum**; mitochondrial or other organelle involvement must not be generalized to every case. Uterine laterality is **not** a characteristic property of RPL. Candidate UBERON/GO-cellular-component concepts include uterus, endometrium, decidua, placenta, nucleus and endoplasmic reticulum; no unverified IDs are assigned. (sha2025spatialtranscriptomicsof pages 1-3, tang2024exploringtherole pages 1-2, busnelli2024theimportanceof pages 1-2)

## 8. Temporal development

RPL becomes recognizable **during reproductive life after the requisite number of documented losses**, not at birth. A particular miscarriage may unfold over hours or days, while the *RPL history* develops across months or years and is **episodic**, not an inexorably progressive disease with conventional cancer-like stages. Risk and management change with maternal age, complete pregnancy history and the mechanism of each loss. The periods surrounding **conception, decidualization, early placentation and early bleeding in a subsequent pregnancy** are clinically important: progesterone’s subgroup signal concerns treatment **when bleeding occurs**, not indiscriminate prophylaxis for all RPL. After a subsequent live birth, the past RPL history remains pertinent for counseling, but that birth does not establish permanent biological remission. (atik2023eshreguidelinerecurrent pages 2-3, atik2023eshreguidelinerecurrent pages 3-4, atik2023eshreguidelinerecurrent pages 4-5, regan2023recurrentmiscarriagegreen‐topguideline pages 1-2)

## 9. Inheritance and population

Overall RPL is **multifactorial**, and susceptibility can involve combinations of maternal genotype, embryonic genotype, age and non-genetic conditions. Constitutional balanced rearrangements can segregate within a family; fetal pathogenic variants can have autosomal dominant, recessive, X-linked or mosaic transmission **according to the separate fetal disease**, not according to an RPL-wide inheritance rule. The Japanese HLA protective haplotype has a reported **10.8% frequency in that study’s setting**; its cross-population frequency or protective effect cannot be assumed. There is no validated RPL-wide penetrance, anticipation, consanguinity coefficient, germline-mosaicism frequency or carrier-screening prevalence. Germline mosaicism is documented in **selected 2026 euploid-RPL families**, not demonstrated as a general rate. “Female affected” describes the pregnant patient ascertained, whereas a male partner’s chromosomes, age and exposures can contribute; a conventional male:female disease sex ratio is not meaningful. The Nigerian estimate above reflects clinic sampling and definitions, not an endemic region. (sonehara2024commonandrare pages 1-2, popescuhobeanu2024thevalueof pages 1-2, eleje2023prevalenceandassociated pages 1-2, aminbeidokhti2026geneticvariantsin pages 1-2)

## 10. Diagnostics and differential diagnosis

**Clinical pathway.** (1) Document each conception, timing and method of loss confirmation, distinguish primary versus secondary loss, and review complete reproductive and both partners’ histories. Exclude or separately evaluate **ectopic and molar pregnancies**, which are outside ESHRE’s RPL definition. (2) Review age, medications, smoking, weight, endocrine disease, thrombotic history and symptoms of uterine pathology; arrange supportive care. (3) Assess **uterine anatomy, preferably by 3D transvaginal ultrasound**; ESHRE’s 2022 update also allows **2D ultrasound to assess adenomyosis**. Reserve hysteroscopy, saline-infusion studies or MRI for selected diagnostic questions. (4) Offer appropriate **APS laboratory assessment**, particularly lupus anticoagulant and anticardiolipin antibodies, with anti-β2-glycoprotein-I antibodies as part of a complete APS evaluation; persistent positives require appropriately timed **repeat confirmation**, rather than treatment based on a single low-titer result. Obtain thyroid function and TPO antibodies per RCOG; assess diabetes or other endocrine disease when history or findings indicate. (5) Discuss products-of-conception cytogenetics and its limitations: RCOG recommends it from the **third and subsequent miscarriage** and after any **second-trimester miscarriage**; parental karyotype is especially useful after an **unbalanced structural finding** or when usable tissue is unavailable. Chromosomal microarray evaluates copy-number change but does not characterize a balanced parental rearrangement, and sample interpretation requires attention to maternal-cell contamination and mosaicism. A genetic counselor can integrate parental and conceptus results. (atik2023eshreguidelinerecurrent pages 2-3, atik2023eshreguidelinerecurrent pages 3-4, regan2023recurrentmiscarriagegreen‐topguideline pages 1-2, xu2024applicationofchromosomal pages 1-2, xu2024applicationofchromosomal pages 7-9, regan2023recurrentmiscarriagegreen‐topguideline pages 11-12)

**Tests not automatically indicated.** There is no diagnostic single-gene panel, universal WES/WGS test, approved plasma-miRNA/proteomic/metabolomic or liquid-biopsy RPL assay, validated epigenetic test, or routine role for FISH, mitochondrial testing or repeat-expansion analysis absent a specific indication. A highly selected euploid-loss family may merit trio sequencing or specialist assessment, **not blanket population testing**. RCOG advises against routine HLA/cytokine/NK testing, infection screening and sperm-DNA testing outside research; ESHRE allows sperm-DNA fragmentation testing to be *considered* diagnostically but stresses assay uncertainty. Routine MTHFR testing and inherited-thrombophilia screening for otherwise unexplained first-trimester RPL should be avoided. Thus, recommendations **differ** on sperm testing rather than forming one unanimous standard. Clinical alternatives to review include a sporadic aneuploid miscarriage, ectopic or molar pregnancy, uterine structural disease, APS, overt thyroid disease and losses due to a specific fetal genetic condition. No newborn, universal asymptomatic-population or cascade **RPL screening program** is established; targeted family testing follows a demonstrated rearrangement or separate Mendelian disorder. (atik2023eshreguidelinerecurrent pages 2-3, atik2023eshreguidelinerecurrent pages 3-4, regan2023recurrentmiscarriagegreen‐topguideline pages 1-2, xu2024applicationofchromosomal pages 7-9, aminbeidokhti2026geneticvariantsin pages 1-2)

## 11. Outcomes and prognosis

The relevant endpoints are **subsequent pregnancy and live birth**, not five-year survival or shortened life expectancy: RPL is not a fatal childhood disease. A **2024** retrospective Japanese cohort of **1,021 women with unexplained RPL** reported subsequent live births in **256/353 (72.5%)** ANA-positive versus **489/668 (73.2%)** ANA-negative women, OR **0.97** (95% CI **0.72–1.29**); ANA testing did not predict success. A separate French referral cohort observed **87/108 (81%)** live births among those who became pregnant again; neither rate estimates an untreated, population-wide success probability. These results support realistic counseling that another live birth is often possible despite past losses, while age and the entire sequence of losses and births remain key prognostic inputs. (atik2023eshreguidelinerecurrent pages 3-4, yoshihara2024associationbetweenantinuclear pages 1-2, mercier2024prevalenceofantiphospholipid pages 1-2)

In a **2024 British Columbia population registry** of **184,241 people who already had two live births**, **12,321** had an RPL history. Adjusted first-to-second-birth intervals were **3.05 years** for primary RPL, **4.34 years** for secondary RPL and **3.20 years** without RPL. Primary RPL was associated with more gestational diabetes, hypertensive pregnancy disorders, preterm birth and multiple gestations and a lower chance of a second live birth in a separate follow-up analysis. **Selection of those who already had two births makes these intervals inappropriate as an individual’s predicted time to first live birth.** Cho and colleagues, **February 2024**, https://doi.org/10.1093/humrep/deae029. Maternal mental-health morbidity, pregnancy uncertainty and additional obstetric care are important functional outcomes; a single validated prognostic molecular biomarker has not been established. (cho2024ahistoryof pages 4-6, cho2024ahistoryof pages 1-2)

## 12. Treatment and implementation

**Treat the identified cause, avoid empirical escalation.** Confirmed obstetric APS is the main setting for **low-dose aspirin plus heparin** from a positive pregnancy test, continuing as indicated through at least **34 weeks** under specialist care. Antiplatelet and anticoagulant therapy entail maternal bleeding, injection burden and heparin adverse-effect considerations. Neither **unexplained RPL** nor a positive **inherited-thrombophilia** test alone justifies heparin to increase live births. Treat clinically established thyroid dysfunction, but **do not give levothyroxine solely because a euthyroid patient is TPO-antibody positive**. Offer dedicated-clinic emotional support and shared decisions about pregnancy follow-up. NCIT intervention concepts to verify before coding are *aspirin therapy*, *heparin therapy*, *progesterone therapy*, *levothyroxine therapy*, *genetic counseling*, *supportive care*, *hysteroscopic septum resection* and *intravenous immunoglobulin therapy*; unverified NCIT IDs are omitted. (atik2023eshreguidelinerecurrent pages 3-4, regan2023recurrentmiscarriagegreen‐topguideline pages 1-2, regan2023recurrentmiscarriagegreen‐topguideline pages 14-14, atik2022eshreguidelinerecurrent media 0f5f9a9c, atik2022eshreguidelinerecurrent media 6c870c07)

The following comparison prevents evidence from one etiological subgroup being extrapolated to another. ESHRE’s examined Tables I–II explicitly separate *considered* subgroup treatments from interventions unsupported for general use. (atik2022eshreguidelinerecurrent media 0f5f9a9c, atik2022eshreguidelinerecurrent media 6c870c07)

| Phenotype / eligible subgroup | Intervention vs comparator | Numerical live-birth outcome | Evidence and interpretation |
|---|---|---|---|
| Antiphospholipid syndrome (APS)–associated recurrent miscarriage | Low-dose aspirin plus heparin vs aspirin alone or no anticoagulation | Guideline recommends aspirin plus heparin from a positive pregnancy test until at least 34 weeks; no unsupported absolute rate reported here. | **Recommended only for confirmed APS** after benefit–risk discussion; do not extrapolate to unexplained RPL. RCOG Green-top Guideline No. 17 (Regan et al., 2023), [DOI](https://doi.org/10.1111/1471-0528.17515). (regan2023recurrentmiscarriagegreen‐topguideline pages 14-14, regan2023recurrentmiscarriagegreen‐topguideline pages 1-2) |
| Unexplained recurrent miscarriage without current bleeding (PROMISE) | Vaginal micronized progesterone 400 mg twice daily vs placebo | 262/398 (65.8%) vs 271/428 (63.3%); RR 1.04 (95% CI 0.94–1.15). | Multicenter double-blind RCT; **no significant overall benefit**. Coomarasamy et al., 2015, [DOI](https://doi.org/10.1056/NEJMoa1504927). (coomarasamy2015arandomizedtrial pages 1-2) |
| Early-pregnancy bleeding, all participants (PRISM) | Vaginal micronized progesterone 400 mg twice daily vs placebo | 1,513/2,025 (75%) vs 1,459/2,013 (72%); RR 1.03 (95% CI 1.00–1.07), *P*=0.08. | Large multicenter RCT (4,153 randomized); **no statistically significant overall benefit** and no significant adverse-event difference. Coomarasamy et al., 2019/2020, [DOI](https://doi.org/10.3310/hta24330). (coomarasamy2020progesteronetoprevent pages 47-48) |
| Early-pregnancy bleeding plus ≥3 previous miscarriages (prespecified PRISM subgroup) | Vaginal micronized progesterone 400 mg twice daily vs placebo | 72% vs 57%; RR 1.28 (95% CI 1.08–1.51); absolute difference 15 percentage points. | Subgroup evidence supports guideline consideration of progesterone in this specific phenotype; not evidence for universal RPL treatment. (atik2023eshreguidelinerecurrent pages 4-5) |
| RPL with confirmed inherited thrombophilia (ALIFE2) | Low-molecular-weight heparin plus standard care vs standard care | 116/162 (72%) vs 112/158 (71%); adjusted OR 1.08 (95% CI 0.65–1.78); absolute difference 0.7% (95% CI −9.2% to 10.6%). | International open-label RCT; **no live-birth benefit**. Adverse events: 39/164 (24%) vs 37/162 (23%). Routine LMWH and inherited-thrombophilia screening for this purpose are not supported. Quenby et al., 2023. (quenbUnknownyearcoomarasam.ongpg pages 1-3) |
| Unexplained RPL without APS | LMWH alone or with low-dose aspirin vs control | Six RCTs, 1,016 participants; pooled OR 1.01 for live birth. | 2024 systematic review/meta-analysis found **no significant benefit**; moderate-quality evidence. Scarrone et al., 2024, [DOI](https://doi.org/10.1038/s41598-024-62949-5). (scarrone2024lowmolecularweightheparinin pages 1-2) |
| Severe primary unexplained RPL: ≥4 losses and ≥1 euploid loss | IVIG 400 mg/kg/day for 5 days at 4–6 weeks vs placebo | 29/50 (58.0%) vs 17/49 (34.7%); OR 2.60 (95% CI 1.15–5.86). | Small double-blind RCT suggests benefit in a narrowly selected group, especially when begun at 4–5 weeks; **requires replication and safety caution**. Congenital anomalies occurred in 4 IVIG-exposed newborns vs 0 controls (*P*=0.28). Yamada et al., 2022, [DOI](https://doi.org/10.1016/j.eclinm.2022.101527). (yamada2022intravenousimmunoglobulintreatment pages 1-2) |
| Septate uterus with subfertility, pregnancy loss, or preterm-birth history | Hysteroscopic septum resection vs expectant management | 12/39 (31%) vs 14/40 (35%); RR 0.88 (95% CI 0.47–1.65). | Small open-label RCT found **no improvement** in live birth within 12 months; one uterine perforation occurred (1/39). Population was broader than RPL alone, limiting direct applicability. Rikken et al., 2021, [DOI](https://doi.org/10.1093/humrep/deab037). (atik2023eshreguidelinerecurrent pages 4-5) |


*Table: Evidence-based comparison of major recurrent-pregnancy-loss interventions, emphasizing eligible subgroups, live-birth effects, and where treatment is unsupported or remains uncertain.*

**Interpretation of the trial evidence.** In the 2023 ALIFE2 randomized study, live birth was **116/162 (72%)** with low-molecular-weight heparin and **112/158 (71%)** with standard care among women with RPL and inherited thrombophilia: adjusted OR **1.08**, 95% CI **0.65–1.78**. A 2024 meta-analysis of **six RCTs/1,016 participants** similarly found pooled OR **1.01** for heparin in unexplained RPL. PROMISE found **no statistically significant** overall progesterone benefit in unexplained RPL; PRISM found **no statistically significant overall effect** in early-pregnancy bleeding, but a prespecified **≥3 previous losses plus current bleeding** subgroup had live birth of **72% versus 57%**, RR **1.28** (95% CI **1.08–1.51**). RCOG gives **400 mg vaginal micronized progesterone twice daily until 16 weeks** as an example when that clinical phenotype presents. The 2022 IVIG trial’s result for **≥4 unexplained losses** is intriguing (**29/50 versus 17/49 live births**) but should not be generalized: it is one small, narrowly selected study with safety uncertainty. A small septum-resection RCT involving women with **subfertility, loss or prior preterm birth**, rather than only RPL, found **12/39 versus 14/40 live births** and one perforation; RCOG allows carefully selected discussion whereas ESHRE emphasizes the absence of demonstrated benefit. (atik2023eshreguidelinerecurrent pages 4-5, regan2023recurrentmiscarriagegreen‐topguideline pages 1-2, yamada2022intravenousimmunoglobulintreatment pages 1-2, quenbUnknownyearcoomarasam.ongpg pages 1-3, scarrone2024lowmolecularweightheparinin pages 1-2, coomarasamy2015arandomizedtrial pages 1-2, rikken2021septumresectionversus pages 1-2)

**Advanced and investigational approaches.** Routine preimplantation testing for aneuploidy (**PGT-A**) has not been shown to improve cumulative live births in unexplained RPL sufficiently for routine recommendation. No approved RPL-specific gene editing, RNA therapy, cell therapy or immunophenotype-guided monoclonal-antibody regimen was established in the examined literature. The **2024 mouse** WJ-mesenchymal-stem-cell experiment is *not* a clinical efficacy trial. Registered research includes phase-3 hydroxychloroquine **NCT03305263**, with **estimated** enrollment 186 and status **UNKNOWN** (its last verified recruiting status dates to 2020); behavioral support **NCT06182878**, **RECRUITING**, estimated enrollment 60; exercise mechanistic study **NCT06007560**, **ACTIVE_NOT_RECRUITING**, estimated enrollment 30; and prednisone **NCT04558268**, **UNKNOWN**, estimated enrollment 242. A registry entry or obsolete recruitment status is **not evidence of treatment benefit**. https://clinicaltrials.gov/study/NCT03305263; https://clinicaltrials.gov/study/NCT06182878; https://clinicaltrials.gov/study/NCT06007560; https://clinicaltrials.gov/study/NCT04558268. (jin2024decipheringdecidualdeficiencies pages 1-2, NCT05237843 chunk 1, NCT04558268 chunk 1, NCT06007560 chunk 1, NCT06182878 chunk 1, NCT03305263 chunk 1)

## 13. Prevention

**Primary:** advise smoking cessation, avoidance of heavy alcohol, appropriate weight management and standard preconception health care for both partners, while explaining that these measures cannot eliminate embryonic chromosome errors. No RPL-specific immunization or universal prophylactic medicine exists. **Secondary:** timely, compassionate evaluation after qualifying losses can identify uterine disease, APS, endocrine dysfunction or a parental rearrangement; where an actionable condition is found, discuss targeted management and its evidence. **Tertiary:** in subsequent pregnancies, coordinate early assessment, APS treatment if indicated, bleeding-subgroup progesterone consideration, obstetric monitoring and psychological support. If a parental rearrangement or specific fetal Mendelian disorder is documented, offer informed genetic counseling about natural-conception prognosis and available reproductive options; do not present PGT-A as a validated universal preventive measure. (atik2023eshreguidelinerecurrent pages 2-3, regan2023recurrentmiscarriagegreen‐topguideline pages 1-2, diadamo2024patternsofcytogenomic pages 6-7)

## 14. Other species and naturally occurring disease

Spontaneous embryo loss occurs across mammals, but **human RPL is a definition based on a woman’s reproductive history**, not a confirmed single cross-species Mendelian disorder. Veterinary episodes can have different infectious, nutritional or reproductive causes; the examined evidence does not identify a validated naturally occurring animal **breed**, VBO identifier, shared disease-specific ortholog, animal carrier frequency or zoonotic agent responsible for the human RPL category. Do not confuse a mouse mating experimentally selected for high resorption with proof of naturally occurring human-equivalent disease. Taxon IDs and ortholog NCBI Gene IDs remain unverified and are omitted. (jin2024decipheringdecidualdeficiencies pages 1-2)

## 15. Model organisms and experimental resources

A frequently used **induced mouse resorption model** mates female **CBA/J** mice with **DBA/2** males, with another mating serving as a comparison; mouse conceptus resorption is a readout, **not a model of a single human RPL causal gene**. The 2024 Jin and colleagues experiment combined this type of recurrent-abortion model with decidual single-cell RNA-sequencing, spatially resolved in-situ validation and WJ-mesenchymal-stem-cell treatment. It reproduced selected decidual inflammatory and NK/stromal changes and showed restoration of some molecular signatures after intervention. Human primary endometrial stromal cells exposed to decidualization stimuli offer a complementary **in-vitro** system for senescence and progesterone-response experiments. Human decidual spatial profiling can test whether modeled cell states are present in clinical tissue, but usually samples tissue **after** loss or during early pregnancy and cannot alone determine what caused a previous loss. Animal implantation, placentation, immune genetics and trial drug responses are not identical to human pregnancy. MGI and related organism databases are appropriate for a *subsequent verified strain/genotype lookup*, not justification for assigning unverified mouse genetic or ontology identifiers here. (jin2024decipheringdecidualdeficiencies pages 1-2, lucas2020recurrentpregnancyloss pages 1-2, sha2025spatialtranscriptomicsof pages 1-3)

### Exact short source statements useful for evidence annotation

- **Guideline, ESHRE 2023 abstract:** “The guideline development group (GDG) updated 11 existing recommendations ... and added one new recommendation on adenomyosis investigation in women with RPL.” https://doi.org/10.1093/hropen/hoad002. (atik2023eshreguidelinerecurrent pages 1-2)
- **Guideline, RCOG 2023 abstract:** “In this guideline, recurrent miscarriage has been defined as three or more first trimester miscarriages.” https://doi.org/10.1111/1471-0528.17515. (regan2023recurrentmiscarriagegreen‐topguideline pages 1-2)
- **Human genetic association, Sonehara 2024 abstract:** “Our study highlights the importance of reproductive immunology and rare variants in the uRPL etiology.” https://doi.org/10.1038/s41467-024-49993-5. (sonehara2024commonandrare pages 1-2)
- **Human tissue/in-vitro experiment, Lucas 2020 abstract:** “stromal cells first mount an acute stress response before emerging as DC or senescent DC (snDC).” https://doi.org/10.1038/s42003-020-0763-1. (lucas2020recurrentpregnancyloss pages 1-2)
- **Mouse single-cell/intervention, Jin 2024 abstract:** “the IL17 and TNF signaling pathways were enriched for upregulated DEGs of stromal cells in RSA mice.” https://doi.org/10.1186/s13287-024-03854-6. (jin2024decipheringdecidualdeficiencies pages 1-2)
- **Human randomized trial, septum resection, Rikken 2021 abstract:** “Hysteroscopic septum resection does not improve reproductive outcomes in women with a septate uterus.” https://doi.org/10.1093/humrep/deab037. (rikken2021septumresectionversus pages 1-2)

**Knowledge-base limitations:** A phenotype association should carry its **definition, tested population, sample type, numerator/denominator, timing, and evidence type**. Do not import an individual fetus’s genotype as the maternal patient’s causal gene, assume that consecutive losses share aneuploidy, equate an APS classification criterion with clinical diagnosis, or treat experimental immune signatures as validated diagnostic tests. PMID, OMIM/Orphanet/ICD/MeSH mappings and exact ontology CURIE–label pairs require independent database verification before entry. (atik2023eshreguidelinerecurrent pages 1-2, sonehara2024commonandrare pages 1-2, diadamo2024patternsofcytogenomic pages 6-7, mercier2024prevalenceofantiphospholipid pages 1-2, regan2023recurrentmiscarriagegreen‐topguideline pages 1-2)

References

1. (atik2023eshreguidelinerecurrent pages 2-3): Ruth Bender Atik, Ole Bjarne Christiansen, Janine Elson, Astrid Marie Kolte, Sheena Lewis, Saskia Middeldorp, Saria Mcheik, Braulio Peramo, Siobhan Quenby, Henriette Svarre Nielsen, Marie-Louise van der Hoorn, Nathalie Vermeulen, and Mariëtte Goddijn. Eshre guideline: recurrent pregnancy loss: an update in 2022. Human Reproduction Open, Dec 2022. URL: https://doi.org/10.1093/hropen/hoad002, doi:10.1093/hropen/hoad002. This article has 595 citations.

2. (regan2023recurrentmiscarriagegreen‐topguideline pages 1-2): Lesley Regan, Rajendra Rai, Sotirios Saravelos, and Tin‐Chiu Li. Recurrent miscarriagegreen‐top guideline no. 17. BJOG: An International Journal of Obstetrics & Gynaecology, 130:39-e9, Jun 2023. URL: https://doi.org/10.1111/1471-0528.17515, doi:10.1111/1471-0528.17515. This article has 256 citations and is from a domain leading peer-reviewed journal.

3. (atik2023eshreguidelinerecurrent pages 1-2): Ruth Bender Atik, Ole Bjarne Christiansen, Janine Elson, Astrid Marie Kolte, Sheena Lewis, Saskia Middeldorp, Saria Mcheik, Braulio Peramo, Siobhan Quenby, Henriette Svarre Nielsen, Marie-Louise van der Hoorn, Nathalie Vermeulen, and Mariëtte Goddijn. Eshre guideline: recurrent pregnancy loss: an update in 2022. Human Reproduction Open, Dec 2022. URL: https://doi.org/10.1093/hropen/hoad002, doi:10.1093/hropen/hoad002. This article has 595 citations.

4. (eleje2023prevalenceandassociated pages 1-2): George Uchenna Eleje, Emmanuel Onyebuchi Ugwu, Emeka Philip Igbodike, Divinefavour Echezona Malachy, Ekeuda Uchenna Nwankwo, Joseph Odirichukwu Ugboaja, Joseph Ifeanyichukwu Ikechebelu, and Uchenna Ifeanyi Nwagha. Prevalence and associated factors of recurrent pregnancy loss in nigeria according to different national and international criteria (asrm/eshre vs. who/rcog). Frontiers in Reproductive Health, Feb 2023. URL: https://doi.org/10.3389/frph.2023.1049711, doi:10.3389/frph.2023.1049711. This article has 25 citations.

5. (diadamo2024patternsofcytogenomic pages 6-7): Autumn DiAdamo, Hongyan Chai, Mei Ling Chong, Guilin Wang, Jiadi Wen, Yong-Hui Jiang, and Peining Li. Patterns of cytogenomic findings from a case series of recurrent pregnancy loss provide insight into the extent of genetic defects causing miscarriages. Global Medical Genetics, 11:123-131, Jan 2024. URL: https://doi.org/10.1055/s-0044-1785227, doi:10.1055/s-0044-1785227. This article has 4 citations.

6. (diadamo2024patternsofcytogenomic pages 1-2): Autumn DiAdamo, Hongyan Chai, Mei Ling Chong, Guilin Wang, Jiadi Wen, Yong-Hui Jiang, and Peining Li. Patterns of cytogenomic findings from a case series of recurrent pregnancy loss provide insight into the extent of genetic defects causing miscarriages. Global Medical Genetics, 11:123-131, Jan 2024. URL: https://doi.org/10.1055/s-0044-1785227, doi:10.1055/s-0044-1785227. This article has 4 citations.

7. (xu2024applicationofchromosomal pages 1-2): Zhen Xu, Na Liu, Lu Gao, and Dongyi Yu. Application of chromosomal microarray analysis in genetic reasons of miscarriage tissues. The Application of Clinical Genetics, 17:85-93, May 2024. URL: https://doi.org/10.2147/tacg.s461674, doi:10.2147/tacg.s461674. This article has 5 citations.

8. (popescuhobeanu2024thevalueof pages 1-2): Gabriela Popescu-Hobeanu, Simona Serban Sosoi, Mihai Cucu, Ioana Streață, Amelia Dobrescu, Răzvan Pleșea, Anca Lelia Costache, Andreea Iordache, Bianca Petre-Mandache, Ștefania Tudorache, Alexandru Comănescu, Dominic Iliescu, and Florin Burada. The value of parental karyotyping in recurrent pregnancy loss lies in individual risk assessments. Medicina, 60:1778, Oct 2024. URL: https://doi.org/10.3390/medicina60111778, doi:10.3390/medicina60111778. This article has 7 citations.

9. (busnelli2024theimportanceof pages 1-2): Andrea Busnelli, Greta Barbaro, Federica Pozzati, Silvia D’Ippolito, Martina Cristodoro, Elena Nobili, Giovanni Scambia, and Nicoletta Di Simone. The importance of the ‘uterine factor’ in recurrent pregnancy loss: a retrospective cohort study on women screened through 3d transvaginal ultrasound. Human Reproduction, 39:1645-1655, Jul 2024. URL: https://doi.org/10.1093/humrep/deae148, doi:10.1093/humrep/deae148. This article has 26 citations and is from a highest quality peer-reviewed journal.

10. (mercier2024prevalenceofantiphospholipid pages 1-2): Marion Mercier, Alain Lescoat, Morgane Pierre-Jean, Erwan Dumontet, Maela Le Lous, and Nicolas Belhomme. Prevalence of antiphospholipid antibody syndrome among patients with recurrent pregnancy loss: impact of the revised 2023 acr/eular antiphospholipid syndrome criteria. Journal of Clinical Medicine, 13:7698, Dec 2024. URL: https://doi.org/10.3390/jcm13247698, doi:10.3390/jcm13247698. This article has 17 citations.

11. (atik2023eshreguidelinerecurrent pages 3-4): Ruth Bender Atik, Ole Bjarne Christiansen, Janine Elson, Astrid Marie Kolte, Sheena Lewis, Saskia Middeldorp, Saria Mcheik, Braulio Peramo, Siobhan Quenby, Henriette Svarre Nielsen, Marie-Louise van der Hoorn, Nathalie Vermeulen, and Mariëtte Goddijn. Eshre guideline: recurrent pregnancy loss: an update in 2022. Human Reproduction Open, Dec 2022. URL: https://doi.org/10.1093/hropen/hoad002, doi:10.1093/hropen/hoad002. This article has 595 citations.

12. (sonehara2024commonandrare pages 1-2): Kyuto Sonehara, Yoshitaka Yano, Tatsuhiko Naito, Shinobu Goto, Hiroyuki Yoshihara, Takahiro Otani, Fumiko Ozawa, Tamao Kitaori, Yuji Yamanashi, Yoichi Furukawa, Takayuki Morisaki, Yoshinori Murakami, Yoichiro Kamatani, Kaori Muto, Akiko Nagai, Yusuke Nakamura, Wataru Obara, Ken Yamaji, Kazuhisa Takahashi, Satoshi Asai, Yasuo Takahashi, Shinichi Higashiue, Shuzo Kobayashi, Hiroki Yamaguchi, Yasunobu Nagata, Satoshi Wakita, Chikako Nito, Yu-ki Iwasaki, Shigeo Murayama, Kozo Yoshimori, Yoshio Miki, Daisuke Obata, Masahiko Higashiyama, Akihide Masumoto, Yoshinobu Koga, Yukihiro Koretsune, Koichi Matsuda, Takashi Nishiyama, Yukinori Okada, and Mayumi Sugiura-Ogasawara. Common and rare genetic variants predisposing females to unexplained recurrent pregnancy loss. Nature Communications, Jul 2024. URL: https://doi.org/10.1038/s41467-024-49993-5, doi:10.1038/s41467-024-49993-5. This article has 50 citations and is from a highest quality peer-reviewed journal.

13. (yoshihara2024associationbetweenantinuclear pages 1-2): H Yoshihara, S Goto, Tamao Kitaori, and M Sugiura-Ogasawara. Association between antinuclear antibodies and pregnancy prognosis in recurrent pregnancy loss patients. Human Reproduction (Oxford, England), 40:236-243, Dec 2024. URL: https://doi.org/10.1093/humrep/deae280, doi:10.1093/humrep/deae280. This article has 18 citations.

14. (aminbeidokhti2026geneticvariantsin pages 1-2): Mona Aminbeidokhti, Michelle Halstead, Marta Rodriguez-Escriba, Christina G. Tise, Jonathan A. Bernstein, Hakan Cakmak, Elizabeth Pollard, Linda C. Giudice, Katrina Merrion, Gary M. Shaw, Alison Edelman, Maureen Baldwin, David K. Stevenson, Mary Stephenson, Michael P. Snyder, Marina Sirota, Ruth B. Lathi, Svetlana A. Yatsenko, and Aleksandar Rajkovic. Genetic variants in recurrent euploid pregnancy loss. Genome Medicine, Nov 2026. URL: https://doi.org/10.1186/s13073-026-01817-5, doi:10.1186/s13073-026-01817-5. This article has 2 citations and is from a highest quality peer-reviewed journal.

15. (arnadottir2025sequencediversitylost pages 1-2): Gudny A. Arnadottir, Hakon Jonsson, Tanja Schlaikjær Hartwig, Jennifer R. Gruhn, Peter Loof Møller, Arnaldur Gylfason, David Westergaard, Andrew Chi-Ho Chan, Asmundur Oddsson, Lilja Stefansdottir, Louise le Roux, Valgerdur Steinthorsdottir, Kristjan H. Swerford Moore, Sigurgeir Olafsson, Pall I. Olason, Hannes P. Eggertsson, Gísli H. Halldórsson, G. Bragi Walters, Hreinn Stefansson, Sigurjon A. Gudjonsson, Gunnar Palsson, Brynjar O. Jensson, Run Fridriksdottir, Jesper Friis Petersen, Henriette Svarre Nielsen, Tanja Schlaikjær Hartwig, Sofie Bliddal, David Westergaard, Karina Banasik, Maria Christine Krog, Astrid Marie Kolte, Nina la Cour Freiesleben, Sisse Rye Ostrowski, Erik Sørensen, Mille Løhr, Markus J. Herregård, Eva Hoffmann, Jenny Gruhn, Andy Chi Ho Chan, Unnur Þorsteinsdóttir, Kári Stefánsson, Hákon Jónsson, Ólafur Þ. Magnússon, Valgerdur Steinthorsdottir, Louise Ambye, Lone Schmidt, Pia Rørbæk Kamstrup, Mette Nyegaard, Ellen Christine Leth Løkkegaard, Helle Ejdrup Bredkjær, Helene Westring Hvidman, Agnar Helgason, Gudmundur L. Norddahl, Palle Duun Rohde, Jona Saemundsdottir, Olafur Th. Magnusson, Bjarni V. Halldorsson, Sofie Bliddal, Karina Banasik, Daniel F. Gudbjartsson, Mette Nyegaard, Patrick Sulem, Unnur Thorsteinsdottir, Eva R. Hoffmann, Henriette Svarre Nielsen, and Kari Stefansson. Sequence diversity lost in early pregnancy. Nature, 642:672-681, May 2025. URL: https://doi.org/10.1038/s41586-025-09031-w, doi:10.1038/s41586-025-09031-w. This article has 32 citations and is from a highest quality peer-reviewed journal.

16. (lucas2020recurrentpregnancyloss pages 1-2): Emma S Lucas, Pavle Vrljicak, Joanne Muter, Maria M Diniz-da-Costa, Paul J Brighton, Chow-Seng Kong, Julia Lipecki, Katherine Fishwick, Joshua Odendaal, Lauren J. Ewington, Siobhan Quenby, Sascha Ott, and Jan J Brosens. Recurrent pregnancy loss is associated with a pro-senescent decidual response during the peri-implantation window. Communications Biology, Jan 2020. URL: https://doi.org/10.1038/s42003-020-0763-1, doi:10.1038/s42003-020-0763-1. This article has 358 citations and is from a peer-reviewed journal.

17. (lucas2020recurrentpregnancyloss pages 3-4): Emma S Lucas, Pavle Vrljicak, Joanne Muter, Maria M Diniz-da-Costa, Paul J Brighton, Chow-Seng Kong, Julia Lipecki, Katherine Fishwick, Joshua Odendaal, Lauren J. Ewington, Siobhan Quenby, Sascha Ott, and Jan J Brosens. Recurrent pregnancy loss is associated with a pro-senescent decidual response during the peri-implantation window. Communications Biology, Jan 2020. URL: https://doi.org/10.1038/s42003-020-0763-1, doi:10.1038/s42003-020-0763-1. This article has 358 citations and is from a peer-reviewed journal.

18. (tang2024exploringtherole pages 1-2): Tao Tang, Jingyu Fu, Chong Zhang, Xue Wang, Haiming Cao, and Lin Chen. Exploring the role of endoplasmic reticulum stress in recurrent spontaneous abortion: identification of diagnostic biomarkers and immune cell interactions. Heliyon, 10:e38964, Oct 2024. URL: https://doi.org/10.1016/j.heliyon.2024.e38964, doi:10.1016/j.heliyon.2024.e38964. This article has 4 citations.

19. (jin2024decipheringdecidualdeficiencies pages 1-2): Beibei Jin, Xiaoying Ding, Jiamin Dai, Chen Peng, Chunyu Zhu, Qinru Wei, Xinyi Chen, Ronghui Qiang, Xiaoyi Ding, Hongxiang Du, Wenbo Deng, and Xiaoqing Yang. Deciphering decidual deficiencies in recurrent spontaneous abortion and the therapeutic potential of mesenchymal stem cells at single-cell resolution. Stem Cell Research & Therapy, Jul 2024. URL: https://doi.org/10.1186/s13287-024-03854-6, doi:10.1186/s13287-024-03854-6. This article has 17 citations and is from a peer-reviewed journal.

20. (quenbUnknownyearcoomarasam.ongpg pages 1-3): S Quenb, K Booth, and L Hiller. Coomarasam,., ong, pg de, hamul ak, en,… middeldorp, s.(2023). Unknown journal, Unknown year.

21. (regan2023recurrentmiscarriagegreen‐topguideline pages 14-14): Lesley Regan, Rajendra Rai, Sotirios Saravelos, and Tin‐Chiu Li. Recurrent miscarriagegreen‐top guideline no. 17. BJOG: An International Journal of Obstetrics & Gynaecology, 130:39-e9, Jun 2023. URL: https://doi.org/10.1111/1471-0528.17515, doi:10.1111/1471-0528.17515. This article has 256 citations and is from a domain leading peer-reviewed journal.

22. (sha2025spatialtranscriptomicsof pages 1-3): Qing Sha, Qiao-Ni Yu, Kai-Xing Chen, Junyu Wang, Feiyang Wang, Chen Jiang, Yuanzhe Li, Mei-Fang Tang, Yanbing Hou, Ke Liu, Kun Chen, Zongcheng Yang, Shou-Zhen Li, Jingwen Fang, Si-Hui Luo, X. Zheng, Jian-Ping Weng, Kun Qu, and Chuang Guo. Spatial transcriptomics of human decidua identifies molecular signatures in recurrent pregnancy loss. Genomics, Proteomics &amp; Bioinformatics, Oct 2025. URL: https://doi.org/10.1093/gpbjnl/qzaf080, doi:10.1093/gpbjnl/qzaf080. This article has 13 citations and is from a peer-reviewed journal.

23. (atik2023eshreguidelinerecurrent pages 4-5): Ruth Bender Atik, Ole Bjarne Christiansen, Janine Elson, Astrid Marie Kolte, Sheena Lewis, Saskia Middeldorp, Saria Mcheik, Braulio Peramo, Siobhan Quenby, Henriette Svarre Nielsen, Marie-Louise van der Hoorn, Nathalie Vermeulen, and Mariëtte Goddijn. Eshre guideline: recurrent pregnancy loss: an update in 2022. Human Reproduction Open, Dec 2022. URL: https://doi.org/10.1093/hropen/hoad002, doi:10.1093/hropen/hoad002. This article has 595 citations.

24. (xu2024applicationofchromosomal pages 7-9): Zhen Xu, Na Liu, Lu Gao, and Dongyi Yu. Application of chromosomal microarray analysis in genetic reasons of miscarriage tissues. The Application of Clinical Genetics, 17:85-93, May 2024. URL: https://doi.org/10.2147/tacg.s461674, doi:10.2147/tacg.s461674. This article has 5 citations.

25. (regan2023recurrentmiscarriagegreen‐topguideline pages 11-12): Lesley Regan, Rajendra Rai, Sotirios Saravelos, and Tin‐Chiu Li. Recurrent miscarriagegreen‐top guideline no. 17. BJOG: An International Journal of Obstetrics & Gynaecology, 130:39-e9, Jun 2023. URL: https://doi.org/10.1111/1471-0528.17515, doi:10.1111/1471-0528.17515. This article has 256 citations and is from a domain leading peer-reviewed journal.

26. (cho2024ahistoryof pages 4-6): Kristy Cho, Bahi Fayek, Yang (Doris) Liu, Arianne Albert, E Wiesenthal, Sabina Dobrer, Faten F AbdelHafez, Sarka Lisonkova, and Mohamed A Bedaiwy. A history of recurrent pregnancy loss is associated with increased perinatal complications, but not necessarily a longer birth interval: a population study spanning 18 years. Human Reproduction, 39:1105-1116, Feb 2024. URL: https://doi.org/10.1093/humrep/deae029, doi:10.1093/humrep/deae029. This article has 7 citations and is from a highest quality peer-reviewed journal.

27. (cho2024ahistoryof pages 1-2): Kristy Cho, Bahi Fayek, Yang (Doris) Liu, Arianne Albert, E Wiesenthal, Sabina Dobrer, Faten F AbdelHafez, Sarka Lisonkova, and Mohamed A Bedaiwy. A history of recurrent pregnancy loss is associated with increased perinatal complications, but not necessarily a longer birth interval: a population study spanning 18 years. Human Reproduction, 39:1105-1116, Feb 2024. URL: https://doi.org/10.1093/humrep/deae029, doi:10.1093/humrep/deae029. This article has 7 citations and is from a highest quality peer-reviewed journal.

28. (atik2022eshreguidelinerecurrent media 0f5f9a9c): Ruth Bender Atik, Ole Bjarne Christiansen, Janine Elson, Astrid Marie Kolte, Sheena Lewis, Saskia Middeldorp, Saria Mcheik, Braulio Peramo, Siobhan Quenby, Henriette Svarre Nielsen, Marie-Louise van der Hoorn, Nathalie Vermeulen, and Mariëtte Goddijn. Eshre guideline: recurrent pregnancy loss: an update in 2022. Human Reproduction Open, Dec 2022. URL: https://doi.org/10.1093/hropen/hoad002, doi:10.1093/hropen/hoad002. This article has 595 citations.

29. (atik2022eshreguidelinerecurrent media 6c870c07): Ruth Bender Atik, Ole Bjarne Christiansen, Janine Elson, Astrid Marie Kolte, Sheena Lewis, Saskia Middeldorp, Saria Mcheik, Braulio Peramo, Siobhan Quenby, Henriette Svarre Nielsen, Marie-Louise van der Hoorn, Nathalie Vermeulen, and Mariëtte Goddijn. Eshre guideline: recurrent pregnancy loss: an update in 2022. Human Reproduction Open, Dec 2022. URL: https://doi.org/10.1093/hropen/hoad002, doi:10.1093/hropen/hoad002. This article has 595 citations.

30. (coomarasamy2015arandomizedtrial pages 1-2): Arri Coomarasamy, Helen Williams, Ewa Truchanowicz, Paul T. Seed, Rachel Small, Siobhan Quenby, Pratima Gupta, Feroza Dawood, Yvonne E.M. Koot, Ruth Bender Atik, Kitty W.M. Bloemenkamp, Rebecca Brady, Annette L. Briley, Rebecca Cavallaro, Ying C. Cheong, Justin J. Chu, Abey Eapen, Ayman Ewies, Annemieke Hoek, Eugenie M. Kaaijk, Carolien A.M. Koks, Tin-Chiu Li, Marjory MacLean, Ben W. Mol, Judith Moore, Jackie A. Ross, Lisa Sharpe, Jane Stewart, Nirmala Vaithilingam, Roy G. Farquharson, Mark D. Kilby, Yacoub Khalaf, Mariette Goddijn, Lesley Regan, and Rajendra Rai. A randomized trial of progesterone in women with recurrent miscarriages. New England Journal of Medicine, 373:2141-2148, Nov 2015. URL: https://doi.org/10.1056/nejmoa1504927, doi:10.1056/nejmoa1504927. This article has 466 citations and is from a highest quality peer-reviewed journal.

31. (coomarasamy2020progesteronetoprevent pages 47-48): Arri Coomarasamy, Hoda M Harb, Adam J Devall, Versha Cheed, Tracy E Roberts, Ilias Goranitis, Chidubem B Ogwulu, Helen M Williams, Ioannis D Gallos, Abey Eapen, Jane P Daniels, Amna Ahmed, Ruth Bender-Atik, Kalsang Bhatia, Cecilia Bottomley, Jane Brewin, Meenakshi Choudhary, Fiona Crosfill, Shilpa Deb, W Colin Duncan, Andrew Ewer, Kim Hinshaw, Thomas Holland, Feras Izzat, Jemma Johns, Mary-Ann Lumsden, Padma Manda, Jane E Norman, Natalie Nunes, Caroline E Overton, Kathiuska Kriedt, Siobhan Quenby, Sandhya Rao, Jackie Ross, Anupama Shahid, Martyn Underwood, Nirmala Vaithilingham, Linda Watkins, Catherine Wykes, Andrew W Horne, Davor Jurkovic, and Lee J Middleton. Progesterone to prevent miscarriage in women with early pregnancy bleeding: the prism rct. Health technology assessment, 24 33:1-70, Jun 2020. URL: https://doi.org/10.3310/hta24330, doi:10.3310/hta24330. This article has 75 citations and is from a peer-reviewed journal.

32. (scarrone2024lowmolecularweightheparinin pages 1-2): Margherita Scarrone, Noemi Salmeri, Giovanni Buzzaccarini, Valentina Canti, Federica Pasi, Enrico Papaleo, Patrizia Rovere-Querini, Massimo Candiani, Alessandra Alteri, Andrea Busnelli, and Valeria Stella Vanni. Low-molecular-weight heparin in the prevention of unexplained recurrent miscarriage: a systematic review and meta-analysis. Scientific Reports, Jun 2024. URL: https://doi.org/10.1038/s41598-024-62949-5, doi:10.1038/s41598-024-62949-5. This article has 34 citations and is from a peer-reviewed journal.

33. (yamada2022intravenousimmunoglobulintreatment pages 1-2): Hideto Yamada, Masashi Deguchi, Shigeru Saito, Toshiyuki Takeshita, Mari Mitsui, Tsuyoshi Saito, Takeshi Nagamatsu, Koichi Takakuwa, Mikiya Nakatsuka, Satoshi Yoneda, Katsuko Egashira, Masahito Tachibana, Keiichi Matsubara, Ritsuo Honda, Atsushi Fukui, Kanji Tanaka, Kazuo Sengoku, Toshiaki Endo, and Hiroaki Yata. Intravenous immunoglobulin treatment in women with four or more recurrent pregnancy losses: a double-blind, randomised, placebo-controlled trial. eClinicalMedicine, 50:101527, Aug 2022. URL: https://doi.org/10.1016/j.eclinm.2022.101527, doi:10.1016/j.eclinm.2022.101527. This article has 99 citations and is from a peer-reviewed journal.

34. (rikken2021septumresectionversus pages 1-2): J. F. W. Rikken, C. R. Kowalik, M. H. Emanuel, M. Y. Bongers, T. Spinder, F. W. Jansen, A. G. M. G. J. Mulders, R. Padmehr, T. J. Clark, H. A. van Vliet, M. D. Stephenson, F. van der Veen, B. W. J. Mol, M. van Wely, and M. Goddijn. Septum resection versus expectant management in women with a septate uterus: an international multicentre open-label randomized controlled trial. Jul 2021. URL: https://doi.org/10.1097/ogx.0000000000000948, doi:10.1097/ogx.0000000000000948. This article has 241 citations and is from a peer-reviewed journal.

35. (NCT05237843 chunk 1):  Hydroxychloroquine in Unexplained Recurrent Pregnancy Loss. Ain Shams University. 2022. ClinicalTrials.gov Identifier: NCT05237843

36. (NCT04558268 chunk 1):  Low Dose Prednisone Therapy in Women With Recurrent Pregnancy Loss. Soroka University Medical Center. 2020. ClinicalTrials.gov Identifier: NCT04558268

37. (NCT06007560 chunk 1): Tess Meuleman. Aerobe Cycling Training in Women With Unexplained Recurrent Pregnancy Loss. Radboud University Medical Center. 2022. ClinicalTrials.gov Identifier: NCT06007560

38. (NCT06182878 chunk 1):  Tender Loving Care for Recurrent Pregnancy Loss. Walter Reed National Military Medical Center. 2024. ClinicalTrials.gov Identifier: NCT06182878

39. (NCT03305263 chunk 1): Henriette Svarre Nielsen, MD, DMSc. Hydroxychloroquine (HCQ) for Recurrent Pregnancy Loss. Copenhagen University Hospital, Rigshospitalet. 2018. ClinicalTrials.gov Identifier: NCT03305263

## Artifacts

- [Edison artifact artifact-00](Recurrent_Pregnancy_Loss-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000077 As requested, here are Table I and Table II from the ESHRE guideline, which provide a comparison between the 2017 and 2022 recommen](Recurrent_Pregnancy_Loss-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 24 |
| On topic | 11 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 1 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |

Every term resolved, and every label the report gave matched.