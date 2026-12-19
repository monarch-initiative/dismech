---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-16T18:48:48.249150'
end_time: '2026-12-16T18:56:18.805819'
duration_seconds: 450.56
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: COG5-Congenital Disorder of Glycosylation
  mondo_id: MONDO:0013325
  category: Mendelian
  causal_genes: COG5
  omim_id: OMIM:613612
  synonyms: CDG syndrome type III; CDG-III; CDG2I; COG5-CDG; carbohydrate deficient
    glycoprotein syndrome type III; congenital disorder of glycosylation type 2i;
    congenital disorder of glycosylation type III
provider_config:
  trajectory_id: 077b0fd6-1214-41ea-bab4-fc4b3393409a
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 077b0fd6-1214-41ea-bab4-fc4b3393409a
trajectory_id: 077b0fd6-1214-41ea-bab4-fc4b3393409a
answer_status: successful
citation_count: 36
reference_validation:
  total_references: 16
  verified: 16
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 16
  on_topic: 5
  off_topic: 1
  off_topic_references:
  - DOI:10.1242/bio.018275
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  not_configured: 1
  not_configured_terms:
  - OMIM:613612
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: COG5-Congenital_Disorder_of_Glycosylation-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: COG5-Congenital_Disorder_of_Glycosylation-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000032 The requested Table 1, "Clinical features
    of COG5-CDG patients," was found on page 3 of the document. The cropped image
    includes al'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** COG5-Congenital Disorder of Glycosylation
- **MONDO ID:** MONDO:0013325 (if available)
- **Causal gene(s):** COG5
- **OMIM:** OMIM:613612
- **Synonyms:** CDG syndrome type III; CDG-III; CDG2I; COG5-CDG; carbohydrate deficient glycoprotein syndrome type III; congenital disorder of glycosylation type 2i; congenital disorder of glycosylation type III
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **COG5-Congenital Disorder of Glycosylation** covering all of the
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

# COG5-congenital disorder of glycosylation: disease-characteristics report

**Scope and evidence standard, updated through 16 December 2026.** COG5-congenital disorder of glycosylation (COG5-CDG) is an exceptionally rare, usually autosomal-recessive disorder caused by **biallelic germline variants in COG5**, which encodes subunit 5 of the conserved oligomeric Golgi (COG) trafficking complex. Its primary established defect is abnormal Golgi recycling and glycan processing, rather than deficiency of a single glycosyltransferase. The report distinguishes observations in affected people, experiments in their cells, animal models, and mechanistic hypotheses; a phenotype reported in another COG disorder is not automatically a COG5-CDG phenotype. (OpenTargets Search: COG5-congenital disorder of glycosylation-COG5, paesoldburda2009deficiencyincog5 pages 1-2, rymen2012cog5cdgexpandingthe pages 6-9)

### 1. Disease information and identifiers

The matched disease is **MONDO:0013325 (COG5-congenital disorder of glycosylation)**, with the user-specified **OMIM:613612** and causal gene **COG5**. Historical designations include *COG5-CDG*, *CDG-IIi*, *congenital disorder of glycosylation type IIi*, and, in some records, *CDG type III/CDG-III* and *carbohydrate-deficient glycoprotein syndrome type III*. Historical type labels are inconsistent: the molecularly specific name **COG5-CDG** should govern case inclusion. Open Targets associates MONDO:0013325 principally with COG5; its additional DUS4L association is database evidence, **not** proof that DUS4L causes this COG5-defined syndrome. A subtype-specific Orphanet number, ICD-10/ICD-11 code and MeSH descriptor were **not independently verified**; the CDG-family MeSH descriptor displayed in the trial registry does not establish one for this subtype. The underlying clinical evidence is published cases and selected case series, **not an individual-level EHR extract or population registry**. (OpenTargets Search: COG5-congenital disorder of glycosylation-COG5, rymen2012cog5cdgexpandingthe pages 1-2, NCT02955264 chunk 1)

**Ontology policy.** The verified disease CURIE is MONDO:0013325 (COG5-congenital disorder of glycosylation). Gene, phenotype, process, cell and anatomy *labels* are suggested below, but HGNC, HP, GO, CL, UBERON, CHEBI, NCBITaxon and NCIT **numeric CURIEs are intentionally omitted**: their precise identifier–label pairs could not be independently verified with the available tools. This prevents guessed ontology annotations from entering the knowledge base. (OpenTargets Search: COG5-congenital disorder of glycosylation-COG5)

### 2. Etiology, risks, protection and environment

**Established cause:** inherited COG5 variants affecting both alleles; documented classes include splice-altering intronic and exonic changes, missense, nonsense, frameshift and small insertion/deletion alleles. The original patient carried homozygous **c.1669-15T>C**, which caused exon 15–16 skipping and markedly reduced full-length COG5. Restoration of normal trafficking by wild-type COG5 expression in her fibroblasts provides unusually direct causal evidence. In one selected series, consanguinity occurred in several families and increased the likelihood of homozygosity; it is a reproductive risk factor, not an independent mechanism of disease. (paesoldburda2009deficiencyincog5 pages 1-2, paesoldburda2009deficiencyincog5 pages 3-4, rymen2012cog5cdgexpandingthe pages 2-3)

**Not established:** a COG5-CDG-specific susceptibility locus, validated human modifier gene, protective allele, penetrance estimate, environmental cause, dietary or lifestyle preventive factor, or quantified gene–environment interaction. Infection can complicate disease—for example, urosepsis in a child with neurogenic bladder—but does not cause the Mendelian defect. Experimental COG/copper interactions suggest that metal homeostasis *could* modify downstream injury; they do **not** establish dietary copper exposure as a COG5-CDG risk factor or justify copper manipulation in patients. (rymen2012cog5cdgexpandingthe pages 3-6, comstra2017theinteractomeof pages 1-2, zhou2026cog5deficiencydisrupts pages 9-11)

### 3. Phenotypes and functional impact

**Selected human-series frequencies.** Rymen and colleagues summarized seven distinct people: the original index patient and six additional clinically affected patients; one of the six had already appeared in Fung and colleagues’ report. The three siblings in family 1 are separate individuals, although DNA was unavailable for sibling P1.3. These fractions describe **this ascertainment-biased case series only**, not disease-wide probabilities. Its table conflicts with its narrative on whether patient P2 had microcephaly; both readings must be retained. The cropped original clinical table is available as visual evidence. (rymen2012cog5cdgexpandingthe pages 1-2, rymen2012cog5cdgexpandingthe pages 3-6, rymen2012cog5cdgexpandingthe media 38ed7d83)

| Finding | Reported fraction from table | Caveat |
|---|---:|---|
| Delayed motor development | 7/7 | Present at varying severity in all seven patients. (rymen2012cog5cdgexpandingthe media 38ed7d83, rymen2012cog5cdgexpandingthe pages 2-3) |
| Delayed speech development | 7/7 | Present at varying severity in all seven patients. (rymen2012cog5cdgexpandingthe media 38ed7d83, rymen2012cog5cdgexpandingthe pages 2-3) |
| Intellectual disability | 7/7 | Table uses “mental retardation,” ranging from mild to severe. (rymen2012cog5cdgexpandingthe media 38ed7d83, rymen2012cog5cdgexpandingthe pages 2-3) |
| Hypotonia | 7/7 | Present at varying severity in all seven patients. (rymen2012cog5cdgexpandingthe media 38ed7d83, rymen2012cog5cdgexpandingthe pages 2-3) |
| Microcephaly | 5/7 per table | The narrative describes P2 as having non-progressive microcephaly, conflicting with the table’s negative entry; therefore 6/7 is clinically suggested but not used as the table-derived fraction. (rymen2012cog5cdgexpandingthe pages 3-6, rymen2012cog5cdgexpandingthe media 38ed7d83) |
| Short stature | 5/7 | Reported in P1.1, P1.2, P1.3, P3, and P4. (rymen2012cog5cdgexpandingthe media 38ed7d83, rymen2012cog5cdgexpandingthe pages 2-3) |
| Liver involvement | 2/7 | Reported in P2 and P3. (rymen2012cog5cdgexpandingthe pages 3-6, rymen2012cog5cdgexpandingthe media 38ed7d83) |
| Deafness | 2/7 | Reported in P3 and P4. (rymen2012cog5cdgexpandingthe pages 3-6, rymen2012cog5cdgexpandingthe media 38ed7d83) |
| Blindness | 2/7 | Reported in P3 and P4; narratives specify cortical blindness. (rymen2012cog5cdgexpandingthe pages 3-6, rymen2012cog5cdgexpandingthe media 38ed7d83) |
| Neurogenic bladder | 2/7 | Reported in P3 and P4. (rymen2012cog5cdgexpandingthe pages 3-6, rymen2012cog5cdgexpandingthe media 38ed7d83) |
| Convulsions | 1/7 | Reported only in P4. (rymen2012cog5cdgexpandingthe media 38ed7d83, rymen2012cog5cdgexpandingthe pages 2-3) |
| Cerebral or cerebellar atrophy | 2/6 assessed | Present in the index patient and P3; P1.2 was not assessed. (paesoldburda2009deficiencyincog5 pages 2-3, rymen2012cog5cdgexpandingthe media 38ed7d83) |
| Cohort interpretation | Not population prevalence | Selected seven-patient series: original index plus P1.1, P1.2, P1.3, P2, P3, and P4. P2 overlaps Fung et al. 2012; P1.3 was clinically counted but not genotyped because DNA was unavailable. Source: Rymen et al., 2012, https://doi.org/10.1186/1750-1172-7-94. (rymen2012cog5cdgexpandingthe pages 3-6, rymen2012cog5cdgexpandingthe pages 2-3) |


*Table: Auditable phenotype counts from the seven distinct patients summarized by Rymen et al. The table flags the microcephaly discrepancy and important cohort-overlap and genotyping limitations.*

**Clinical signs and age/course.** Developmental and speech delay and low muscle tone generally become evident in infancy or childhood, although the initial published patient was assessed at age eight and diagnosed biochemically at 12. Disability ranges from modest motor/language delay and relatively independent life to absent speech, severe intellectual disability, wheelchair dependence and inability to feed or dress independently. Later complications documented in particular people include seizures, spastic quadriplegia, scoliosis, sensorineural deafness, cortical blindness, bladder dysfunction, contractures and liver disease. These features are variable, not universal. Suggested HPO labels, pending identifier verification, are *global developmental delay*, *delayed speech and language development*, *intellectual disability*, *muscular hypotonia*, *microcephaly*, *short stature*, *ataxia*, *seizure*, *cerebral atrophy*, *cerebellar atrophy*, *sensorineural hearing impairment*, *cortical visual impairment*, *neurogenic bladder* and *hepatic dysfunction*. (rymen2012cog5cdgexpandingthe pages 2-3, rymen2012cog5cdgexpandingthe pages 3-6, paesoldburda2009deficiencyincog5 pages 2-3, rymen2012cog5cdgexpandingthe media 38ed7d83)

**Laboratory and physical findings.** In the original series, serum transferrin showed a type-II isoelectric-focusing pattern; mass spectrometry implicated predominantly reduced terminal sialylation, with milder hypogalactosylation in some individuals. O-linked apolipoprotein C-III glycans were also undersialylated in the first patient. Hepatic involvement can include elevated aminotransferases, cholestasis, hepatosplenomegaly, cirrhosis or portal hypertension; these are case-specific observations. The Fung patient’s alpha-fetoprotein fell from **4,178 ng/mL at nine months to 72 ng/mL at 16 months**, an individual trajectory, not an established diagnostic cutoff. A later Taiwanese patient had a **negative transferrin IEF** despite subsequent genomic diagnosis; normal screening therefore does not exclude COG5-related disease. (fung2012cog5cdgwitha pages 2-4, rymen2012cog5cdgexpandingthe pages 3-6, paesoldburda2009deficiencyincog5 pages 1-2, wang2024novelmutationof pages 3-4)

**Recent phenotype expansion.** A 2023 prenatal case reported hydrocephaly, spinal and skeletal abnormalities and other ultrasound findings in a fetus with homozygous COG5 **c.95T>G (p.Met32Arg)**; no functional glycosylation confirmation was reported in the excerpt. A 2024 Taiwanese girl had developmental delay, hypotonia, liver cirrhosis and optic-tract abnormalities but reportedly maintained near-normal peer social participation at school. A separate 2020 family associated COG5 variants with early severe retinal degeneration, microcephaly and skeletal dysplasia; three affected siblings were legally blind. Ophthalmic and skeletal findings therefore warrant ascertainment, but their frequencies cannot be inferred from these families. No validated COG5-specific EQ-5D, SF-36, PROMIS score, or phenotype-by-phenotype quality-of-life estimate was found. (buyukdogan2023thefirstcongenital pages 1-3, wang2024novelmutationof pages 1-3, wang2024novelmutationof pages 3-4, tabbarah2020cog5variantslead pages 2-3)

### 4. Genetic and molecular annotation

The gene symbol is **COG5**, approved name *component of oligomeric golgi complex 5*; Open Targets gives Ensembl gene **ENSG00000164597**. **COG7 is an interacting protein, not an alternative causal gene for this MONDO entry.** In patient fibroblasts from the 2012 series, COG5 steady-state abundance was **0–25%** of control and interacting COG7 **0–13%**, with observed association between subunit abundance and clinical severity in this small sample. These percentages are protein measurements, not allele frequencies. (OpenTargets Search: COG5-congenital disorder of glycosylation-COG5, rymen2012cog5cdgexpandingthe pages 6-9)

**Illustrative, source-reported genotypes**—not an exhaustive or uniformly reclassified ClinVar list—include the original homozygous splice variant c.1669-15T>C; family-1 homozygous **c.2518G>T (p.Glu840Ter)**; patient-3 **c.189delG (p.Cys64ValfsTer6)** and **c.2338_2340dupATT (p.Ile780dup)**; and patient-4 homozygous **c.1780G>T (p.Val594Phe)**, reported to alter exon-16 splicing. Yin and colleagues reported maternally/paternally inherited **c.330delT (p.Val111LeufsTer22)** and **c.2324C>T (p.Pro775Leu)** in a severely affected boy; their frameshift’s loss-of-function consequence was predicted rather than assayed in that patient. In the 2025 Chinese cohort, patient P14, **not** the separately reported COG6 patient P15, had **c.1039C>T (p.Gln347Ter)** and **c.928+3A>G**; an HEK293T minigene assay supported exon-8 skipping by the latter. (rymen2012cog5cdgexpandingthe pages 3-6, yin2019novelcompoundheterozygous pages 4-5, zhao2025clinicalandgenetic pages 9-10, zhao2025clinicalandgenetic pages 11-14)

**Variant-interpretation cautions.** Published papers use different reference transcripts: a clinically discussed five-base deletion/insertion appears as **c.556_560delAGTAAinsCT** in one paper but **NM_001161520.2:c.463_467delAGTAAinsCT** in a 2024 paper. Another 2012 report describes a different paternal missense allele from the later series’ patient-P2 genotype; these should **not** be silently merged into a single phased variant record. The Taiwanese patient had three reported changes but **two inherited haplotypes**—maternal deletion/insertion and paternal start-loss **c.2T>G** plus **c.1826T>C**—rather than three independent disease alleles. The report calls the latter variant uncertain/benign and quotes **2.66%**, illustrating why population frequency, transcript, phase and laboratory classification require rechecking in ClinVar/gnomAD before depositing an allele-level assertion. In contrast, the original splice variant was absent among **200 tested control alleles**, of which **50** were ancestry-region matched; this is not a contemporary global-frequency estimate. (fung2012cog5cdgwitha pages 2-4, rymen2012cog5cdgexpandingthe pages 3-6, wang2024novelmutationof pages 3-4, paesoldburda2009deficiencyincog5 pages 3-4)

The 2024 Tunisian study investigated a **p.Leu100Phe** substitution and reported disruption of COG5–COG7 subcomplex formation in primary dermal fibroblasts; its supplementary material reports an allele frequency of **0.0008** in gnomAD v4.1.0. A later literature table labels a Tunisian allele c.298C>T, but the precise nucleotide/protein/transcript correspondence and quoted frequency must be verified from the original record before merging annotations. ACMG codes reported in the supplementary material are study-specific evidence, not a substitute for independent current variant curation. No disease-specific, validated modifier, epigenetic signature, recurrent chromosomal rearrangement or somatic origin has been established. (khabou2024characterizationofa pages 5-10, zhou2026cog5deficiencydisrupts pages 11-13)

### 5. Environmental, lifestyle and infectious information

This is **not an infectious or exposure-induced disorder**. No COG5-CDG-specific association with pollution, radiation, occupations, alcohol, smoking, exercise or a preventive diet was demonstrated in the retrieved human studies. Fever without a defined infectious focus in one 2024 case and infection secondary to neurogenic bladder are clinical observations, not demonstrated etiologic exposures. The copper findings discussed below concern **experimental intracellular handling**, not evidence that dietary copper causes COG5-CDG. (rymen2012cog5cdgexpandingthe pages 3-6, wang2024novelmutationof pages 1-3, zhou2026cog5deficiencydisrupts pages 9-11)

### 6. Mechanism and pathophysiology

**Ordered causal chain; experimental status specified at each branch:** 

1. **Biallelic pathogenic COG5 changes lead to reduced or dysfunctional COG5 protein**; exon skipping, reduced protein and functional rescue are demonstrated in original patient fibroblasts. (paesoldburda2009deficiencyincog5 pages 1-2, paesoldburda2009deficiencyincog5 pages 3-4)
2. **COG5 dysfunction leads to destabilization of interacting COG subunits and impaired Golgi trafficking**; low COG7 and delayed brefeldin-A-induced Golgi-to-ER redistribution are demonstrated in patient fibroblasts, although the exact in-vivo traffic route cannot be inferred from a drug-challenge assay alone. (rymen2012cog5cdgexpandingthe pages 6-9, paesoldburda2009deficiencyincog5 pages 3-4)
3. **Impaired maintenance of Golgi processing machinery leads to incomplete terminal glycan processing**; disrupted enzyme localization is the established COG-complex model, while undersialylated N- and O-glycans are directly demonstrated in patient serum. A secondary branch leads to reduced galactosylation in some cases. (rymen2012cog5cdgexpandingthe pages 1-2, rymen2012cog5cdgexpandingthe pages 3-6, paesoldburda2009deficiencyincog5 pages 1-2)
4. **Altered glycoprotein/glycolipid processing leads to impaired cellular or developmental function**—the specific affected downstream substrates that cause each human phenotype remain largely **inferred**. A 2020 single-COG5-sample plasma glycomic study found stronger reduction of **α2,3-** than **α2,6-sialylation**, supporting a more granular biochemical signature, not a validated universal diagnostic threshold. (ederveen2020dissectingtotalplasma pages 1-3, ederveen2020dissectingtotalplasma pages 3-6)
5. **Neural, retinal, hepatic and other organ dysfunction results in the observed developmental delay, visual impairment, liver pathology and variable multisystem disease**; patient phenotype is demonstrated, but the preceding organ-specific molecular links are not fully established. (rymen2012cog5cdgexpandingthe pages 3-6, wang2024novelmutationof pages 1-3, tabbarah2020cog5variantslead pages 2-3)
6. **Additional candidate branch:** COG5 dysfunction **may lead to** ER-stress/PERK signaling, DNA damage and retinal degeneration. Variant-expressing cultured cells and murine retinal experiments support this pathway, but its necessity for all COG5-CDG patients is **not demonstrated**. (tabbarah2020cog5variantslead pages 2-3)
7. **Additional candidate branch:** COG5 deficiency **may lead to** disturbed ATP7A/cellular copper regulation, iron–sulfur/respiratory-complex defects and neurological injury. Peer-reviewed 2026 work found elevated copper, reduced complex I and ATP, and rescue of cellular respiratory-complex abundance by restored COG5 or a copper chelator; these results do **not** establish clinical chelation efficacy. An earlier, different COG-null cell system reported **decreased** cellular copper: direction is model-dependent and must not be flattened into one universal disease biomarker. (zhou2026cog5deficiencydisrupts pages 9-11, comstra2017theinteractomeof pages 1-2)
8. **Developmental, preliminary branch:** COG5 loss **may lead to** altered Golgi organization, neural glycosphingolipid maturation and Notch-related progenitor behavior, which **may result in** abnormal cortical development. This comes from patient-derived brain organoids and single-cell transcriptomics in an **October 2026 bioRxiv preprint not certified by peer review**, not an established human-patient causal chain. (polenghi2026cog5mediatedgolgiorganization pages 1-4)

**Upstream versus downstream annotation.** Upstream: COG5 protein/COG complex, Golgi tethering and retrograde traffic. Intermediate: glycosyltransferase positioning, N/O glycan terminal processing and possibly neural lipid-glycan maturation. Downstream: altered protein function, ER stress, cell/tissue dysfunction and organ phenotypes. Suggested GO *labels* for later identifier mapping are *retrograde vesicle-mediated transport, Golgi to endoplasmic reticulum*, *intra-Golgi vesicle-mediated transport*, *protein glycosylation*, *protein N-linked glycosylation*, *protein O-linked glycosylation*, *sialylation*, *Golgi organization* and *response to endoplasmic reticulum stress*. Notch signaling is preliminary organoid evidence, **not** a substitute for the demonstrated Golgi mechanism; no COG5-CDG-specific Wnt, MAPK, mTOR or PI3K–AKT cascade, systematic epigenome, spatial transcriptome, or validated disease-wide proteomic/metabolomic/lipidomic signature was identified. (paesoldburda2009deficiencyincog5 pages 1-2, rymen2012cog5cdgexpandingthe pages 6-9, polenghi2026cog5mediatedgolgiorganization pages 1-4)

### 7. Anatomical structures and cell types

**Human observations:** central nervous system—cerebellum, cerebral white matter, cerebral cortex/brain and sometimes brainstem; peripheral nerves in one reported patient; liver and biliary system; retina, optic pathway and other visual structures; musculoskeletal system; and lower urinary tract/bladder in severe presentations. These are not necessarily equally affected in every genotype. There is no established characteristic unilateral disease pattern; reported abnormalities include diffuse or bilateral findings. **Experimentally sampled cells** are dermal fibroblasts, cultured amniocytes in a confounded dual-genotype fetus, lymphocytes in one 2026 patient and, provisionally, organoid neural progenitors. Suggested cell-type labels for later CL mapping are *fibroblast*, *hepatocyte*, *neuron*, *photoreceptor cell*, *apical radial glial cell* and *spermatocyte*; hepatocyte and radial-glial involvement should not be represented as directly histologically proven across patients. Suggested anatomical labels for later UBERON mapping are *brain*, *cerebellum*, *brainstem*, *retina*, *liver*, *urinary bladder* and *testis* (the last is an experimental fly tissue). Subcellular focus: **Golgi apparatus**, with traffic to the **endoplasmic reticulum**; mitochondria are implicated experimentally in a later mechanistic branch. (rymen2012cog5cdgexpandingthe pages 3-6, paesoldburda2009deficiencyincog5 pages 2-3, tabbarah2020cog5variantslead pages 2-3, zhou2026cog5deficiencydisrupts pages 9-11, polenghi2026cog5mediatedgolgiorganization pages 1-4, farkas2003thedrosophilacog5 pages 1-2)

### 8. Temporal development

Onset is congenital at the molecular level, and manifestations can be detected **prenatally** or first recognized in infancy/childhood. There is **no validated stage classification**. Courses range from developmental gains with persistent disability to progressive microcephaly, cerebral/cerebellar atrophy, regression or other deterioration. Examples span the original patient’s improvement by age 14, a mildly affected liver/neuropathy patient still followed at nine years, and adults aged 19 and 28 years in the 2012 family; a severely affected boy’s condition declined by age three. These examples do not establish a typical lifespan, time-to-regression estimate, remission rate or uniform critical treatment window. The disorder is lifelong genetically; apparent functional improvement is **not molecular remission**. (fung2012cog5cdgwitha pages 2-4, rymen2012cog5cdgexpandingthe pages 2-3, rymen2012cog5cdgexpandingthe pages 3-6, rymen2012cog5cdgexpandingthe pages 6-9, paesoldburda2009deficiencyincog5 pages 2-3)

### 9. Inheritance and population epidemiology

Inheritance is **autosomal recessive**: homozygous or phased compound-heterozygous alleles are described, including parental segregation in families. The clinically presumed third Moroccan sibling lacked DNA confirmation. Published patients occur in families of Iraqi, Moroccan, Chinese, Italian, Belgian, Tunisian and Taiwanese backgrounds, among others; this demonstrates broad ascertainment, **not ethnic predisposition or founder effects**. There is no defensible COG5-specific incidence, population prevalence per 100,000, carrier frequency, sex ratio, penetrance, anticipation or germline-mosaicism rate in the retrieved evidence. Neither a small clinical series nor a referral-center sequencing cohort supplies a population denominator; the 2025 cohort’s **one COG5 case among 20 diagnosed CDG patients** must not be reported as general-population prevalence. For two confirmed carrier parents, the standard Mendelian **25% affected / 50% carrier / 25% noncarrier chance per pregnancy** follows from autosomal-recessive segregation, conditional on both parents carrying the relevant alleles; this is a counseling calculation, not a measured population statistic. (rymen2012cog5cdgexpandingthe pages 2-3, rymen2012cog5cdgexpandingthe pages 3-6, buyukdogan2023thefirstcongenital pages 1-3, zhao2025clinicalandgenetic pages 9-10, zhao2025clinicalandgenetic pages 2-4)

### 10. Diagnosis and differential diagnosis

**Practical sequence:** (i) recognize unexplained neurodevelopmental impairment, hypotonia and/or multisystem findings; (ii) obtain **serum transferrin glycoform testing**, preferably with mass-spectrometric structural follow-up, and consider **apolipoprotein C-III** for O-glycosylation; (iii) use a glycosylation-disorder gene panel or exome/genome analysis including **COG5**, with segregation and transcript-aware variant interpretation; (iv) when variants remain uncertain, use patient-cell COG5/COG7 immunoblotting, splicing assays, glycomics and/or specialist functional trafficking assays where available. A **normal transferrin screen does not rule out disease**. WES diagnosed some patients and a fetus; WGS established the 2024 Taiwanese diagnosis after nondiagnostic earlier investigations and can detect otherwise missed noncoding alleles in selected cases. A 2026 sibling report specifically attributed a diagnosis to WGS following negative panel-based exome testing, although the deep-intronic allele’s predicted splice effect should not be confused with demonstrated experimental validation. (rymen2012cog5cdgexpandingthe pages 3-6, paesoldburda2009deficiencyincog5 pages 1-2, wang2024novelmutationof pages 3-4, buyukdogan2023thefirstcongenital pages 1-3, ederveen2020dissectingtotalplasma pages 1-3, paesoldburda2009deficiencyincog5 pages 3-4, zhao2025clinicalandgenetic pages 11-14)

**Phenotype-directed assessment:** developmental and neurological examination, MRI when indicated, ophthalmology/retinal testing, hearing testing, growth and feeding evaluation, liver chemistries and imaging, bladder/renal assessment when clinically indicated, and EEG for suspected seizures. Case-specific findings include delayed myelination or atrophy on MRI, cirrhosis on liver biopsy, retinal electrophysiologic impairment and peripheral neuropathy. No validated COG5-specific enzyme assay, imaging criterion, EEG pattern or definitive histopathologic criterion exists. Karyotyping, chromosomal microarray, FISH, mitochondrial-DNA analysis and repeat-expansion testing do not directly establish a biallelic COG5 sequence diagnosis; use them for alternate suspected diagnoses. Differential diagnosis includes other **COG1/COG6/COG7/COG8** disorders, other CDG-II causes and clinically similar neurodevelopmental/hepatic/retinal disorders; molecular identification distinguishes the gene-defined subtypes. Do not assign fetal lethality solely to COG5 from the 2020 two-fetus report: both fetuses also had a **homozygous likely pathogenic ALG3 truncating variant**, while their COG5 missense allele was a **VUS**. (ferrer2020fetalglycosylationdefect pages 1-6, rymen2012cog5cdgexpandingthe pages 3-6, wang2024novelmutationof pages 3-4, ferrer2020fetalglycosylationdefect pages 10-15, tabbarah2020cog5variantslead pages 2-3)

**Screening:** no verified universal newborn COG5-CDG screening program was identified. Known-family cascade testing, carrier testing and variant-directed prenatal or preimplantation testing are reasonable genetic-service applications **after the familial genotype has been confirmed**; prenatal ultrasound findings alone are not diagnostic. Research-only multi-omics should not be represented as a validated subtype-specific clinical assay. (ferrer2020fetalglycosylationdefect pages 1-6, buyukdogan2023thefirstcongenital pages 1-3, polenghi2026cog5mediatedgolgiorganization pages 1-4)

### 11. Prognosis and outcome

Prognosis is **highly heterogeneous**. Published follow-up documents survival into the late twenties for some affected people but substantial lifelong dependence in others; retinal impairment can be profound and liver disease can become cirrhotic. A case-series association between lower COG5/COG7 protein and greater severity is **hypothesis-generating**, not a calibrated prognostic test. No valid COG5-specific 5-/10-year survival, attributable mortality, life expectancy, standardized disability distribution or genotype-based prediction model was found. The prenatal **ALG3-plus-COG5** deaths cannot be counted as unconfounded COG5-specific mortality. No disease-specific recovery rate or patient-reported outcome distribution has been established. (rymen2012cog5cdgexpandingthe pages 2-3, ferrer2020fetalglycosylationdefect pages 1-6, rymen2012cog5cdgexpandingthe pages 3-6, ferrer2020fetalglycosylationdefect pages 10-15, rymen2012cog5cdgexpandingthe pages 6-9)

### 12. Treatment, interventions and trials

**No disease-modifying COG5-CDG treatment, approved gene therapy or genotype-guided pharmacotherapy was substantiated.** Care is individualized and supportive: developmental/physical/occupational/speech therapy for motor and communication limitations; nutrition and feeding support; seizure treatment when needed; audiology and visual rehabilitation; liver follow-up; orthopedic evaluation for contractures/scoliosis; and urological management for neurogenic bladder. Actual published interventions include a **gastrostomy** and **cystostomy** in a severely affected child, intermittent catheterization and antibiotic prophylaxis after urosepsis in another, surgery for finger contractures, and **ursodeoxycholic acid** for an individual Taiwanese patient with cirrhosis and subsequently improved liver enzymes. These case observations do **not** quantify treatment effect, adverse-event rates or efficacy attributable to COG5 correction. Candidate NCIT intervention labels for later identifier mapping include *physical therapy*, *occupational therapy*, *speech therapy*, *gastrostomy*, *urinary catheterization*, *genetic counseling* and *supportive care*; numeric NCIT codes were not verified. (fung2012cog5cdgwitha pages 2-4, rymen2012cog5cdgexpandingthe pages 3-6, wang2024novelmutationof pages 3-4)

**Trial distinction:** broad-CDG natural-history protocols **NCT04199000** (target enrollment 500, recruiting in its retrieved registry record) and **NCT02089789** (target 200, recruiting) may help characterize rare subtypes, but their registries do not report COG5-specific results. **NCT02955264**, an eight-person oral-galactose study, and **NCT04198987**, an observational 20-person sugar-supplementation study, list *CDG generally*, not evidence of benefit in COG5-CDG. In particular, the former excluded developmental delay/intellectual disability, which limits relevance to many affected COG5 patients. Do not transfer response rates from PMM2-, PGM1- or SLC35A2-CDG trials to this subtype. Likewise, cellular rescue by gene expression or copper chelation is **preclinical**, not an established indication for gene replacement, dietary monosaccharides or chelators. Suggested CHEBI *labels* for later verified mapping are *D-galactose*, *copper* and *ursodeoxycholic acid*; no numeric chemical identifier has been verified. (zhou2026cog5deficiencydisrupts pages 9-11, NCT04199000 chunk 1, NCT02955264 chunk 1, NCT02089789 chunk 1, NCT04198987 chunk 1)

### 13. Prevention

**Primary prevention of an affected person through lifestyle or vaccination is not established** for inherited COG5-CDG. Reproductive counseling for confirmed carriers, family cascade testing and optional prenatal/preimplantation diagnosis can inform reproductive choices but should not be described as prevention of the causal mutation in an existing individual. Secondary prevention means prompt recognition, molecular confirmation and early symptom-directed assessment; tertiary prevention includes feeding support, developmental therapies, organ surveillance and infection prevention tailored to documented bladder dysfunction. Routine immunization follows general clinical recommendations rather than a COG5-specific vaccine strategy. No validated population risk score, environmental prophylaxis or universal newborn screen was identified. (rymen2012cog5cdgexpandingthe pages 3-6, buyukdogan2023thefirstcongenital pages 1-3, NCT04199000 chunk 1, NCT02089789 chunk 1)

### 14. Other species and naturally occurring disease

COG5-related Golgi machinery is evolutionarily conserved; an orthologous protein is characterized in **Drosophila melanogaster**, where the gene is called *four way stop* (*fws*), and homologues are discussed in yeast and other model taxa. These establish **comparative biology**, not verified naturally occurring veterinary COG5-CDG in a specific animal breed. No OMIA-confirmed companion-animal phenotype, breed, cross-species transmission, zoonosis or veterinary incidence was established; infection and zoonosis are inapplicable to a germline Mendelian condition. Species-level NCBITaxon and animal NCBI Gene CURIEs are withheld pending lookup. (farkas2003thedrosophilacog5 pages 4-6, farkas2003thedrosophilacog5 pages 1-2)

### 15. Models, advanced technologies and limits

**Direct COG5 models:** cultured patient fibroblasts reproduce reduced protein, impaired brefeldin-A trafficking and correction by wild-type COG5; the 2024 Tunisian study links a patient missense allele to loss of the COG5–COG7 subcomplex. The 2025 minigene assay tests a particular splice allele, not the whole disease phenotype. In flies, *fws* loss-of-function males are **viable but sterile**, with failed spermatocyte cytokinesis, defective spermatid elongation and disrupted Golgi-derived acroblast; a genomic/GFP-*fws* construct rescued mutant male sterility and cellular defects. A 2016 study further investigated acroblast and acrosome disruption. Fly male infertility **must not** be entered as a documented human COG5-CDG outcome. A fly **Cog7** neuromotor/glycomic/Rab1-rescue model is related COG biology but **not a COG5 model**. (paesoldburda2009deficiencyincog5 pages 1-2, rymen2012cog5cdgexpandingthe pages 6-9, farkas2003thedrosophilacog5 pages 6-8, fari2016theroleof pages 1-2, farkas2003thedrosophilacog5 pages 1-2, zhao2025clinicalandgenetic pages 11-14)

**Recent exploratory systems:** the October 2026, **non-peer-reviewed** brain-organoid study applied patient-derived fibroblasts, N-glycomics, glycolipidomics and single-cell transcriptomics and reported altered apical progenitor fate, reduced basal progenitors and impaired neural glycosphingolipid maturation despite little plasma glycoprotein abnormality in its studied setting. A separate **peer-reviewed March 2026** COG5-deficient-cell/patient-lymphocyte study reported copper-sensitive respiratory dysfunction and a Leigh-like patient; it also complicates any assumption that every COG5-associated presentation is explained solely by serum protein hyposialylation. Neither model establishes a routine organoid test or clinical treatment. A disease-specific mouse or zebrafish knock-in with independently verified human phenotype recapitulation was not documented in the retrieved primary evidence. (zhou2026cog5deficiencydisrupts pages 9-11, polenghi2026cog5mediatedgolgiorganization pages 1-4, comstra2017theinteractomeof pages 1-2)

### Primary-evidence quotations and source links

* **First functional proof, Paesold-Burda et al., published online 18 August 2009:** “This trafficking delay could be restored to normal values by expressing a wild-type COG5 cDNA in the patient cells.” *Human Molecular Genetics* 18:4350–4356. DOI: https://doi.org/10.1093/hmg/ddp389. PMID was not independently verified. (paesoldburda2009deficiencyincog5 pages 1-2)
* **Phenotypic spectrum, Rymen et al., published 10 December 2012:** “We identified five new patients with proven COG5 deficiency” and phenotypes “ranging from mild to very severe.” *Orphanet Journal of Rare Diseases* 7:94. DOI: https://doi.org/10.1186/1750-1172-7-94. **Interpretation:** its detailed table additionally includes a clinically affected, ungenotyped sibling, giving six additional individuals in the seven-person clinical table; the earlier Fung patient is duplicated across publications. PMID was not independently verified. (rymen2012cog5cdgexpandingthe pages 1-2, rymen2012cog5cdgexpandingthe pages 3-6, rymen2012cog5cdgexpandingthe pages 9-10)
* **Prenatal report, Buyukdogan et al., published online 13 January 2023:** prenatal testing at 24 weeks identified multiple anomalies and homozygous COG5 c.95T>G. *Molecular Syndromology* 14:181–183. DOI: https://doi.org/10.1159/000527221. Its assertion that homozygous COG5 patients had “never been seen before” conflicts with documented homozygous 2009/2012 patients and **must not** be propagated as a verified first. PMID not independently verified. (buyukdogan2023thefirstcongenital pages 1-3, paesoldburda2009deficiencyincog5 pages 3-4, rymen2012cog5cdgexpandingthe pages 3-6)
* **Recent diagnostic experience, Wang et al., accepted 10 March 2024, June 2024 issue:** “a serum transferrin isoelectric focusing (IEF) test was performed, but it reported a negative result,” before WGS identified COG5 haplotypes. *Molecular Genetics and Metabolism Reports* 39:101072. DOI: https://doi.org/10.1016/j.ymgmr.2024.101072. PMID not independently verified. (wang2024novelmutationof pages 1-3, wang2024novelmutationof pages 3-4)
* **2024 interaction study, Khabou et al., July 2024 online bibliographic record:** the studied p.Leu100Phe COG5 protein “abrogates the formation of the COG5-COG7 subcomplex” in patient dermal fibroblasts. *Journal of Human Genetics* 69:591–597. DOI: https://doi.org/10.1038/s10038-024-01273-2. The retrieved excerpt contains supplementary material rather than a fully checked abstract; quote attribution is limited accordingly. PMID not independently verified. (khabou2024characterizationofa pages 5-10)
* **COG5-specific model, Farkas et al., January 2003:** “animals lacking fws function were viable, although males were sterile.” *Molecular Biology of the Cell* 14:190–200. DOI: https://doi.org/10.1091/mbc.e02-06-0343. PMID not independently verified. (farkas2003thedrosophilacog5 pages 1-2)

**Knowledge-base curation priority:** retain MONDO:0013325 as the disease anchor; record each patient’s **reference transcript, allele phase, assay and source**, distinguish functional evidence from prediction, link the visual seven-person table without double-counting Fung’s case, and leave unverified ontology/epidemiology fields empty rather than assigning plausible-looking identifiers or rates. (OpenTargets Search: COG5-congenital disorder of glycosylation-COG5, rymen2012cog5cdgexpandingthe pages 3-6, wang2024novelmutationof pages 3-4, rymen2012cog5cdgexpandingthe media 38ed7d83)

References

1. (OpenTargets Search: COG5-congenital disorder of glycosylation-COG5): Open Targets Query (COG5-congenital disorder of glycosylation-COG5, 2 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

2. (paesoldburda2009deficiencyincog5 pages 1-2): Patricie Paesold-Burda, C. Maag, H. Troxler, F. Foulquier, P. Kleinert, Siegrun Schnabel, M. Baumgartner, and T. Hennet. Deficiency in cog5 causes a moderate form of congenital disorders of glycosylation. Human molecular genetics, 18 22:4350-6, Nov 2009. URL: https://doi.org/10.1093/hmg/ddp389, doi:10.1093/hmg/ddp389. This article has 138 citations and is from a domain leading peer-reviewed journal.

3. (rymen2012cog5cdgexpandingthe pages 6-9): Daisy Rymen, Liesbeth Keldermans, Valérie Race, Luc Régal, Nicolas Deconinck, Carlo Dionisi-Vici, Cheuk-wing Fung, Luisa Sturiale, Claire Rosnoblet, François Foulquier, Gert Matthijs, and Jaak Jaeken. Cog5-cdg: expanding the clinical spectrum. Orphanet Journal of Rare Diseases, 7:94-94, Dec 2012. URL: https://doi.org/10.1186/1750-1172-7-94, doi:10.1186/1750-1172-7-94. This article has 59 citations and is from a peer-reviewed journal.

4. (rymen2012cog5cdgexpandingthe pages 1-2): Daisy Rymen, Liesbeth Keldermans, Valérie Race, Luc Régal, Nicolas Deconinck, Carlo Dionisi-Vici, Cheuk-wing Fung, Luisa Sturiale, Claire Rosnoblet, François Foulquier, Gert Matthijs, and Jaak Jaeken. Cog5-cdg: expanding the clinical spectrum. Orphanet Journal of Rare Diseases, 7:94-94, Dec 2012. URL: https://doi.org/10.1186/1750-1172-7-94, doi:10.1186/1750-1172-7-94. This article has 59 citations and is from a peer-reviewed journal.

5. (NCT02955264 chunk 1):  Using D-Galactose as a Food Supplement in Congenital Disorders of Glycosylation. Tulane University. 2014. ClinicalTrials.gov Identifier: NCT02955264

6. (paesoldburda2009deficiencyincog5 pages 3-4): Patricie Paesold-Burda, C. Maag, H. Troxler, F. Foulquier, P. Kleinert, Siegrun Schnabel, M. Baumgartner, and T. Hennet. Deficiency in cog5 causes a moderate form of congenital disorders of glycosylation. Human molecular genetics, 18 22:4350-6, Nov 2009. URL: https://doi.org/10.1093/hmg/ddp389, doi:10.1093/hmg/ddp389. This article has 138 citations and is from a domain leading peer-reviewed journal.

7. (rymen2012cog5cdgexpandingthe pages 2-3): Daisy Rymen, Liesbeth Keldermans, Valérie Race, Luc Régal, Nicolas Deconinck, Carlo Dionisi-Vici, Cheuk-wing Fung, Luisa Sturiale, Claire Rosnoblet, François Foulquier, Gert Matthijs, and Jaak Jaeken. Cog5-cdg: expanding the clinical spectrum. Orphanet Journal of Rare Diseases, 7:94-94, Dec 2012. URL: https://doi.org/10.1186/1750-1172-7-94, doi:10.1186/1750-1172-7-94. This article has 59 citations and is from a peer-reviewed journal.

8. (rymen2012cog5cdgexpandingthe pages 3-6): Daisy Rymen, Liesbeth Keldermans, Valérie Race, Luc Régal, Nicolas Deconinck, Carlo Dionisi-Vici, Cheuk-wing Fung, Luisa Sturiale, Claire Rosnoblet, François Foulquier, Gert Matthijs, and Jaak Jaeken. Cog5-cdg: expanding the clinical spectrum. Orphanet Journal of Rare Diseases, 7:94-94, Dec 2012. URL: https://doi.org/10.1186/1750-1172-7-94, doi:10.1186/1750-1172-7-94. This article has 59 citations and is from a peer-reviewed journal.

9. (comstra2017theinteractomeof pages 1-2): Heather S Comstra, Jacob McArthy, Samantha Rudin-Rush, Cortnie Hartwig, Avanti Gokhale, Stephanie A Zlatic, Jessica B Blackburn, Erica Werner, Michael Petris, Priya D’Souza, Parinya Panuwet, Dana Boyd Barr, Vladimir Lupashin, Alysia Vrailas-Mortimer, and Victor Faundez. The interactome of the copper transporter atp7a belongs to a network of neurodevelopmental and neurodegeneration factors. eLife, Mar 2017. URL: https://doi.org/10.7554/elife.24722, doi:10.7554/elife.24722. This article has 77 citations and is from a domain leading peer-reviewed journal.

10. (zhou2026cog5deficiencydisrupts pages 9-11): Yu-Wei Zhou, Ke-Yi Li, Ruo-Wei Zhu, Xue Ma, Xi Ye, Meng-Qing Mao, Ding Li, Xiao-Fei Zeng, Zhe-Hui Chen, Jingyu Wu, Li Jin, Xiao-Hua Tang, Yan-Lin Yang, Jianxin Lyu, and Xiaoting Lou. Cog5 deficiency disrupts cellular copper homeostasis and underlies the impaired mitochondrial oxphos function. PLOS Genetics, 22:e1012076, Mar 2026. URL: https://doi.org/10.1371/journal.pgen.1012076, doi:10.1371/journal.pgen.1012076. This article has 0 citations and is from a domain leading peer-reviewed journal.

11. (rymen2012cog5cdgexpandingthe media 38ed7d83): Daisy Rymen, Liesbeth Keldermans, Valérie Race, Luc Régal, Nicolas Deconinck, Carlo Dionisi-Vici, Cheuk-wing Fung, Luisa Sturiale, Claire Rosnoblet, François Foulquier, Gert Matthijs, and Jaak Jaeken. Cog5-cdg: expanding the clinical spectrum. Orphanet Journal of Rare Diseases, 7:94-94, Dec 2012. URL: https://doi.org/10.1186/1750-1172-7-94, doi:10.1186/1750-1172-7-94. This article has 59 citations and is from a peer-reviewed journal.

12. (paesoldburda2009deficiencyincog5 pages 2-3): Patricie Paesold-Burda, C. Maag, H. Troxler, F. Foulquier, P. Kleinert, Siegrun Schnabel, M. Baumgartner, and T. Hennet. Deficiency in cog5 causes a moderate form of congenital disorders of glycosylation. Human molecular genetics, 18 22:4350-6, Nov 2009. URL: https://doi.org/10.1093/hmg/ddp389, doi:10.1093/hmg/ddp389. This article has 138 citations and is from a domain leading peer-reviewed journal.

13. (fung2012cog5cdgwitha pages 2-4): C. W. Fung, G. Matthijs, L. Sturiale, D. Garozzo, K. Y. Wong, R. Wong, V. Wong, and J. Jaeken. Cog5-cdg with a mild neurohepatic presentation. JIMD reports, 3:67-70, Jan 2012. URL: https://doi.org/10.1007/8904\_2011\_61, doi:10.1007/8904\_2011\_61. This article has 39 citations and is from a peer-reviewed journal.

14. (wang2024novelmutationof pages 3-4): Yu-Chi Wang, Dau-Ming Niu, Li-Zhen Chen, Yun-Ru Chen, and Chia-Feng Yang. Novel mutation of cog5 in a taiwanese girl with congenital disorders of glycosylation manifesting as developmental delay. Jun 2024. URL: https://doi.org/10.1016/j.ymgmr.2024.101072, doi:10.1016/j.ymgmr.2024.101072. This article has 4 citations.

15. (buyukdogan2023thefirstcongenital pages 1-3): Murat Buyukdogan, Veysel Sabri Hancer, and Ayhan Sucak. The first congenital disorders of glycosylation patient (fetus) with homozygous cog5 c.95t>g variant. Molecular Syndromology, 14:181-184, Jan 2023. URL: https://doi.org/10.1159/000527221, doi:10.1159/000527221. This article has 4 citations and is from a peer-reviewed journal.

16. (wang2024novelmutationof pages 1-3): Yu-Chi Wang, Dau-Ming Niu, Li-Zhen Chen, Yun-Ru Chen, and Chia-Feng Yang. Novel mutation of cog5 in a taiwanese girl with congenital disorders of glycosylation manifesting as developmental delay. Jun 2024. URL: https://doi.org/10.1016/j.ymgmr.2024.101072, doi:10.1016/j.ymgmr.2024.101072. This article has 4 citations.

17. (tabbarah2020cog5variantslead pages 2-3): Sami Tabbarah, Erika Tavares, Jason Charish, Ajoy Vincent, Andrew Paterson, Matteo Di Scipio, Yue Yin, Roberto Mendoza-Londono, Jason Maynes, Elise Heon, and Philippe P. Monnier. Cog5 variants lead to complex early onset retinal degeneration, upregulation of perk and dna damage. Scientific Reports, Dec 2020. URL: https://doi.org/10.1038/s41598-020-77394-3, doi:10.1038/s41598-020-77394-3. This article has 13 citations and is from a peer-reviewed journal.

18. (yin2019novelcompoundheterozygous pages 4-5): Shaowei Yin, Liying Gong, Hao Qiu, Yan Zhao, Yan Zhang, Caixia Liu, Hongkun Jiang, Yan Mao, Ling‑Yin Kong, Bo Liang, and Yuan Lv. Novel compound heterozygous cog5 mutations in a chinese male patient with severe clinical symptoms and type iii congenital disorder of glycosylation: a case report. Experimental and therapeutic medicine, 18 4:2695-2700, Jul 2019. URL: https://doi.org/10.3892/etm.2019.7834, doi:10.3892/etm.2019.7834. This article has 13 citations and is from a peer-reviewed journal.

19. (zhao2025clinicalandgenetic pages 9-10): Pei-Wei Zhao, Li Tan, Qing-Jie Meng, Lei Zhang, Yu-Feng Huang, Xian-Kai Zhang, Yan Hu, Shi-Qiong Zhou, and Xue-Lian He. Clinical and genetic characterization of congenital disorders of glycosylation in 20 chinese patients. Orphanet Journal of Rare Diseases, Dec 2025. URL: https://doi.org/10.1186/s13023-025-04075-7, doi:10.1186/s13023-025-04075-7. This article has 3 citations and is from a peer-reviewed journal.

20. (zhao2025clinicalandgenetic pages 11-14): Pei-Wei Zhao, Li Tan, Qing-Jie Meng, Lei Zhang, Yu-Feng Huang, Xian-Kai Zhang, Yan Hu, Shi-Qiong Zhou, and Xue-Lian He. Clinical and genetic characterization of congenital disorders of glycosylation in 20 chinese patients. Orphanet Journal of Rare Diseases, Dec 2025. URL: https://doi.org/10.1186/s13023-025-04075-7, doi:10.1186/s13023-025-04075-7. This article has 3 citations and is from a peer-reviewed journal.

21. (khabou2024characterizationofa pages 5-10): Boudour Khabou, Umar Bin Mohamad Sahari, Abir ben Issa, Wafa Bouchaala, Emmanuelle Szenker-Ravi, Alvin Yu Jin Ng, Carine Bonnard, Hamdi Mbarek, Islam Zeyaul, Faiza Fakhfakh, Fatma Kammoun, Bruno Reversade, and Chahnez Charfi Triki. Characterization of a missense variant in cog5 in a tunisian patient with cog5-cdg syndrome and insights into the effect of non-synonymous variants on cog5 protein. Journal of Human Genetics, 69:591-597, Jul 2024. URL: https://doi.org/10.1038/s10038-024-01273-2, doi:10.1038/s10038-024-01273-2. This article has 2 citations and is from a peer-reviewed journal.

22. (zhou2026cog5deficiencydisrupts pages 11-13): Yu-Wei Zhou, Ke-Yi Li, Ruo-Wei Zhu, Xue Ma, Xi Ye, Meng-Qing Mao, Ding Li, Xiao-Fei Zeng, Zhe-Hui Chen, Jingyu Wu, Li Jin, Xiao-Hua Tang, Yan-Lin Yang, Jianxin Lyu, and Xiaoting Lou. Cog5 deficiency disrupts cellular copper homeostasis and underlies the impaired mitochondrial oxphos function. PLOS Genetics, 22:e1012076, Mar 2026. URL: https://doi.org/10.1371/journal.pgen.1012076, doi:10.1371/journal.pgen.1012076. This article has 0 citations and is from a domain leading peer-reviewed journal.

23. (ederveen2020dissectingtotalplasma pages 1-3): Agnes L. Hipgrave Ederveen, Noortje de Haan, Melissa Baerenfaenger, Dirk J. Lefeber, and Manfred Wuhrer. Dissecting total plasma and protein-specific glycosylation profiles in congenital disorders of glycosylation. International Journal of Molecular Sciences, 21:7635, Oct 2020. URL: https://doi.org/10.3390/ijms21207635, doi:10.3390/ijms21207635. This article has 32 citations.

24. (ederveen2020dissectingtotalplasma pages 3-6): Agnes L. Hipgrave Ederveen, Noortje de Haan, Melissa Baerenfaenger, Dirk J. Lefeber, and Manfred Wuhrer. Dissecting total plasma and protein-specific glycosylation profiles in congenital disorders of glycosylation. International Journal of Molecular Sciences, 21:7635, Oct 2020. URL: https://doi.org/10.3390/ijms21207635, doi:10.3390/ijms21207635. This article has 32 citations.

25. (polenghi2026cog5mediatedgolgiorganization pages 1-4): Martina Polenghi, Elena Restelli, Andrea Jáñez Pedrayes, Bart Ghesquière, Maura Galimberti, Valentina Rava, Giulia Visani, Salma Amin, Cristina Cheroni, Roberta Bosotti, Sara Terzoli, Ikram Taleb Arrada, Olivier Prodhomme, Fanny Alkar, Magdalena Mezaros, Sandrine Vuillaumier Barrot, Arnaud Bruneel, Peter Witters, Marjolaine Willems, Francois Foulquier, and Elena Taverna. Cog5-mediated golgi organization coordinates neural progenitor fate during human brain development. bioRxiv, Oct 2026. URL: https://doi.org/10.64898/2026.10.27.760061, doi:10.64898/2026.10.27.760061. This article has 1 citations.

26. (farkas2003thedrosophilacog5 pages 1-2): Rebecca M. Farkas, Maria Grazia Giansanti, Maurizio Gatti, and Margaret T. Fuller. The drosophila cog5 homologue is required for cytokinesis, cell elongation, and assembly of specialized golgi architecture during spermatogenesis. Molecular biology of the cell, 14 1:190-200, Jan 2003. URL: https://doi.org/10.1091/mbc.e02-06-0343, doi:10.1091/mbc.e02-06-0343. This article has 139 citations and is from a domain leading peer-reviewed journal.

27. (zhao2025clinicalandgenetic pages 2-4): Pei-Wei Zhao, Li Tan, Qing-Jie Meng, Lei Zhang, Yu-Feng Huang, Xian-Kai Zhang, Yan Hu, Shi-Qiong Zhou, and Xue-Lian He. Clinical and genetic characterization of congenital disorders of glycosylation in 20 chinese patients. Orphanet Journal of Rare Diseases, Dec 2025. URL: https://doi.org/10.1186/s13023-025-04075-7, doi:10.1186/s13023-025-04075-7. This article has 3 citations and is from a peer-reviewed journal.

28. (ferrer2020fetalglycosylationdefect pages 1-6): Alejandro Ferrer, Rodrigo Tzovenos Starosta, Wasantha Ranatunga, Dani Ungar, Tamas Kozicz, Eric Klee, Laura M. Rust, Myra Wick, and Eva Morava. Fetal glycosylation defect due to alg3 and cog5 variants detected via amniocentesis: complex glycosylation defect with embryonic lethal phenotype. Molecular Genetics and Metabolism, 131:424-429, Dec 2020. URL: https://doi.org/10.1016/j.ymgme.2020.11.003, doi:10.1016/j.ymgme.2020.11.003. This article has 22 citations and is from a peer-reviewed journal.

29. (ferrer2020fetalglycosylationdefect pages 10-15): Alejandro Ferrer, Rodrigo Tzovenos Starosta, Wasantha Ranatunga, Dani Ungar, Tamas Kozicz, Eric Klee, Laura M. Rust, Myra Wick, and Eva Morava. Fetal glycosylation defect due to alg3 and cog5 variants detected via amniocentesis: complex glycosylation defect with embryonic lethal phenotype. Molecular Genetics and Metabolism, 131:424-429, Dec 2020. URL: https://doi.org/10.1016/j.ymgme.2020.11.003, doi:10.1016/j.ymgme.2020.11.003. This article has 22 citations and is from a peer-reviewed journal.

30. (NCT04199000 chunk 1): Eva Morava-Kozicz. Clinical and Basic Investigations Into Congenital Disorders of Glycosylation. Icahn School of Medicine at Mount Sinai. 2019. ClinicalTrials.gov Identifier: NCT04199000

31. (NCT02089789 chunk 1):  Clinical and Basic Investigations Into Known and Suspected Congenital Disorders of Glycosylation. National Human Genome Research Institute (NHGRI). 2014. ClinicalTrials.gov Identifier: NCT02089789

32. (NCT04198987 chunk 1): David R. Deyle. Dietary Monosaccharide Supplementation in Patients With Congenital Disorders of Glycosylation. Mayo Clinic. 2018. ClinicalTrials.gov Identifier: NCT04198987

33. (farkas2003thedrosophilacog5 pages 4-6): Rebecca M. Farkas, Maria Grazia Giansanti, Maurizio Gatti, and Margaret T. Fuller. The drosophila cog5 homologue is required for cytokinesis, cell elongation, and assembly of specialized golgi architecture during spermatogenesis. Molecular biology of the cell, 14 1:190-200, Jan 2003. URL: https://doi.org/10.1091/mbc.e02-06-0343, doi:10.1091/mbc.e02-06-0343. This article has 139 citations and is from a domain leading peer-reviewed journal.

34. (farkas2003thedrosophilacog5 pages 6-8): Rebecca M. Farkas, Maria Grazia Giansanti, Maurizio Gatti, and Margaret T. Fuller. The drosophila cog5 homologue is required for cytokinesis, cell elongation, and assembly of specialized golgi architecture during spermatogenesis. Molecular biology of the cell, 14 1:190-200, Jan 2003. URL: https://doi.org/10.1091/mbc.e02-06-0343, doi:10.1091/mbc.e02-06-0343. This article has 139 citations and is from a domain leading peer-reviewed journal.

35. (fari2016theroleof pages 1-2): Karolina Fári, Sándor Takács, D. Ungár, and R. Sinka. The role of acroblast formation during drosophila spermatogenesis. Biology Open, 5:1102-1110, Aug 2016. URL: https://doi.org/10.1242/bio.018275, doi:10.1242/bio.018275. This article has 34 citations and is from a peer-reviewed journal.

36. (rymen2012cog5cdgexpandingthe pages 9-10): Daisy Rymen, Liesbeth Keldermans, Valérie Race, Luc Régal, Nicolas Deconinck, Carlo Dionisi-Vici, Cheuk-wing Fung, Luisa Sturiale, Claire Rosnoblet, François Foulquier, Gert Matthijs, and Jaak Jaeken. Cog5-cdg: expanding the clinical spectrum. Orphanet Journal of Rare Diseases, 7:94-94, Dec 2012. URL: https://doi.org/10.1186/1750-1172-7-94, doi:10.1186/1750-1172-7-94. This article has 59 citations and is from a peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](COG5-Congenital_Disorder_of_Glycosylation-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000032 The requested Table 1, "Clinical features of COG5-CDG patients," was found on page 3 of the document. The cropped image includes al](COG5-Congenital_Disorder_of_Glycosylation-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 16 |
| On topic | 5 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `DOI:10.1242/bio.018275` (4 mentions) - The role of acroblast formation duringDrosophilaspermatogenesis
  - shared terms: phenotype, golgi

Weighed against this report's own most characteristic terms: `cog5`, `patient`, `disease`, `cog5-cdg`, `clinical`, `affected`, `established`, `include`, `disorder`, `verified`, `phenotype`, `developmental`, `liver`, `bladder`, `molecular`, `validated`, `allele`, `variant`, `cog5-specific`, `golgi`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:613612` (1 mention)

1 of 2 terms resolved to a current term; the rest could not be looked up either way.