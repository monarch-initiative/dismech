---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-12T09:06:31.284115'
end_time: '2026-12-12T09:15:06.596535'
duration_seconds: 515.31
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Renal Hypouricemia 2
  mondo_id: MONDO:0012793
  category: Mendelian
  causal_genes: SLC2A9
  omim_id: OMIM:612076
  synonyms: hypouricemia, renal, type 2; uric acid concentration, serum, QTL 2
provider_config:
  trajectory_id: a6338ce6-3834-41ec-880f-4ad7ba46f77e
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: a6338ce6-3834-41ec-880f-4ad7ba46f77e
trajectory_id: a6338ce6-3834-41ec-880f-4ad7ba46f77e
answer_status: successful
citation_count: 59
reference_validation:
  total_references: 21
  verified: 21
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 21
  on_topic: 8
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 3
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 2
artifacts:
- filename: artifact-00.md
  path: Renal_Hypouricemia_2-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Renal_Hypouricemia_2-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000033 The requested visual content was found
    on page 3 of the document. - **Figure 1** presents the diagnostic clinical algorithm
    for ren'
- filename: image-2.png
  path: Renal_Hypouricemia_2-deep-research-falcon_artifacts/image-2.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000042 I have cropped Figure 1A, which shows
    the pedigree of SLC2A9 p.G216R segregation in two affected brothers (represented
    by black squ'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Renal Hypouricemia 2
- **MONDO ID:** MONDO:0012793 (if available)
- **Causal gene(s):** SLC2A9
- **OMIM:** OMIM:612076
- **Synonyms:** hypouricemia, renal, type 2; uric acid concentration, serum, QTL 2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Renal Hypouricemia 2** covering all of the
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

# Disease-characteristics report: Renal hypouricemia 2

**Renal hypouricemia type 2 (RHUC2) is caused by germline variants in *SLC2A9*, which encodes the urate transporter GLUT9.** Its defining defect is impaired renal urate reabsorption: serum urate is persistently low despite disproportionately high urinary urate excretion. Most affected people have no symptoms, but exercise-associated acute kidney injury (AKI) and urinary stones are important, variably expressed complications. This report concerns **MONDO:0012793 (hypouricemia, renal, 2)** and **OMIM 612076**, *not* the similarly named *SLC22A12*-associated type 1 disorder. The gene–disease association is independently indexed by Open Targets. (OpenTargets Search: -SLC2A9, auberson2018slc2a9(glut9)mediates pages 1-2, yoon2021characterizationofa pages 1-2, matsuo2008mutationsinglucose pages 1-2)

**Evidence scope.** Statements below distinguish patient observations from cell and animal experiments and from mechanistic hypotheses. The Japanese clinical guideline addresses *renal hypouricemia overall*, not RHUC2 exclusively. Reported prevalence and complication percentages therefore must **not** be entered as RHUC2-specific estimates. Published cases and disease-level resources are aggregated evidence, not an individual-patient electronic-health-record extract. (nakayama2019clinicalpracticeguideline pages 1-2, nakayama2019clinicalpracticeguideline pages 2-4)

## 1. Disease information and identifiers

* **Disease identity:** MONDO:0012793 (hypouricemia, renal, 2); OMIM **612076**. *SLC2A9* is the disease gene; its gene OMIM identifier is **606142**, as stated in the original discovery paper. Synonyms include *renal hypouricemia type 2*, *RHUC2*, *familial/hereditary renal hypouricemia type 2*, and *hypouricemia, renal, 2*. The supplied phrase *uric acid concentration, serum, QTL 2* describes a related quantitative serum-urate trait, **not** an interchangeable clinical diagnosis. A 2018 article prints “OMIM #612067,” inconsistent with the original and later sources’ **612076**; use **612076**. (OpenTargets Search: -SLC2A9, ruiz2018humanmutationsin pages 1-2, auberson2018slc2a9(glut9)mediates pages 1-2, yoon2021characterizationofa pages 1-2, matsuo2008mutationsinglucose pages 1-2)
* **Classification and coding:** A Mendelian renal tubular transport disorder. The retrieved evidence does not verify an RHUC2-specific Orphanet, ICD-10, ICD-11 or MeSH identifier; do not assign a neighboring hypouricemia code without checking its exact scope. *MONDO:0012793 (hypouricemia, renal, 2)* is the verified ontology entry. (OpenTargets Search: -SLC2A9, nakayama2019clinicalpracticeguideline pages 1-2)

## 2. Etiology, risk and protective factors

**Causal factor.** Pathogenic *SLC2A9* loss of urate-transport function is sufficient to cause RHUC2. Two severely affected brothers in a 2024 pedigree were homozygous for an *SLC2A9* variant, whereas their parents were unaffected heterozygotes; the original human study also documented milder hypouricemia in **heterozygotes**. Thus severe biallelic disease and milder monoallelic expression can coexist; a simple assertion of either universally recessive or universally dominant inheritance would be misleading. (quinlivan2024raisedckand pages 5-10, quinlivan2024raisedckand media 98ed9836, matsuo2008mutationsinglucose pages 1-2, matsuo2008mutationsinglucose pages 4-5)

**Risk of *complications*, not of acquiring the mutation.** Vigorous exercise, especially anaerobic exertion, and inadequate hydration are clinically important triggers of AKI; a 2024 RHUC2 case developed recurrent attacks even with relatively low-intensity activity. Acidic, concentrated urine favors uric-acid precipitation. Consanguinity increases the chance of a child inheriting two copies of a familial allele, as illustrated by affected siblings of first-cousin parents. These exposures do not cause the underlying germline disorder. A 2024 series also documents elevated creatine kinase (CK) with exertion, but does not establish that primary muscle disease is a necessary component of RHUC2. (paladugu2024renalhypouricemiatype pages 1-2, paladugu2024renalhypouricemiatype pages 2-4, quinlivan2024raisedckand pages 1-5, quinlivan2024raisedckand pages 5-10, quinlivan2024raisedckand pages 10-13, khandelwal2025structuralbasisof pages 1-2)

**Protection and interaction.** Adequate fluids and avoiding an individually recognized exercise trigger are reasonable complication-prevention measures, not genetically protective factors or proven cures. The clinically supported gene–environment interaction is *SLC2A9* dysfunction plus exertion/dehydration → higher risk of an AKI episode; the size of that interaction has not been quantified for RHUC2. No validated protective modifier allele, toxin-specific causal interaction, or RHUC2-specific nutritional intervention was established by the retrieved studies. Population studies of common *SLC2A9* variants and dietary protein address **urate concentration**, not proven protection against Mendelian RHUC2. (quinlivan2024raisedckand pages 10-13, nakayama2019clinicalpracticeguideline pages 2-4, ruiz2018humanmutationsin pages 2-3)

## 3. Phenotypes and functional impact

| Phenotype; type | Onset, severity and course | Frequency and daily-life impact |
|---|---|---|
| Persistently low serum urate; **laboratory finding** | Inherited trait detectable before symptoms; often ≤2.0 mg/dL, sometimes 2.1–3.0 mg/dL in milder cases. Usually stable between intercurrent events. | Defining biochemical feature rather than a symptom. Its apparent value may **rise during AKI**, so retest after recovery. (nakayama2019clinicalpracticeguideline pages 2-4, wang2019idiopathicrenalhypouricemia pages 1-2) |
| Inappropriately increased fractional urate excretion (FEUA); **laboratory finding** | Lifelong transport abnormality; values can be extreme with biallelic variants: 95% in an asymptomatic donor, 120% in an affected man, or 200% in a published severe case. | Defining renal-wasting feature; **no reliable RHUC2-wide frequency distribution**. (paladugu2024renalhypouricemiatype pages 2-4, sulaiman2024donorderivedhereditaryrenal pages 1-2, wang2019idiopathicrenalhypouricemia pages 1-2) |
| Exercise-associated AKI; **episodic clinical complication** | Described in adolescence and adulthood; severity ranges from reversible creatinine elevation to dialysis-requiring AKI. Recurrent attacks occur. | Not universal: the 2024 donor had no attacks despite profound hypouricemia. Severe episodes interrupt exercise, work or school and may require hospitalization. (quinlivan2024raisedckand pages 1-5, sulaiman2024donorderivedhereditaryrenal pages 1-2, gao2024unmaskingthesilent pages 1-2, wang2019idiopathicrenalhypouricemia pages 1-2) |
| Loin/flank or abdominal pain, nausea, vomiting, fatigue; **symptoms accompanying AKI** | Acute, generally following exertion; variable among patients and episodes. | Can limit physical activity and require emergency assessment; no validated per-symptom RHUC2 percentage or standardized quality-of-life score. (paladugu2024renalhypouricemiatype pages 1-2, quinlivan2024raisedckand pages 1-5, quinlivan2024raisedckand pages 10-13) |
| Hematuria, oliguria, elevated creatinine and sometimes CK; **clinical/laboratory signs during attacks** | Episodic and variable. Markedly raised CK was documented in some, but not all, attacks. | Severe oliguria/AKI may necessitate dialysis. CK elevation must not be treated as proof that rhabdomyolysis causes every RHUC2 attack. (paladugu2024renalhypouricemiatype pages 2-4, quinlivan2024raisedckand pages 5-10, quinlivan2024raisedckand pages 10-13, gao2024unmaskingthesilent pages 1-2) |
| Urinary calculi or medullary calcinosis; **structural complication** | Can arise after prolonged urate wasting; may also be absent, including in severe biochemical disease. | Stones may cause pain, obstruction or recurrent care; one 2024 series observed bilateral medullary calcinosis. The *composition* of calcification or any stone should be confirmed rather than assumed. (quinlivan2024raisedckand pages 5-10, sulaiman2024donorderivedhereditaryrenal pages 1-2, nakayama2019clinicalpracticeguideline pages 2-4) |

**HPO annotation:** The concepts to map are hypouricemia, increased urinary urate excretion, exercise-induced AKI, nephrolithiasis, hematuria, flank pain and vomiting. Exact **HP CURIEs were not verified** in the accessible ontology sources and are deliberately withheld rather than guessed. General renal-hypouricemia complication estimates—for example **6.5–24.1%** for exercise-associated AKI quoted by a 2024 pilot study—do not establish RHUC2 phenotype frequencies. No RHUC2-specific EQ-5D, SF-36 or PROMIS measurements were located. (nakayama2019clinicalpracticeguideline pages 2-4, sugihara2024annualchangein pages 1-2)

## 4. Genetic and molecular findings

The 2008 discovery study identified heterozygous *SLC2A9* **c.1138C>T (p.Arg380Trp)** and **c.592C>T (p.Arg198Cys)**; both impaired urate uptake in expressed GLUT9 isoforms. A mother and son carrying p.Arg380Trp had serum urate **1.5 and 2.7 mg/dL** and FEUA **15.7% and 14.6%**, respectively; an unrelated woman carrying p.Arg198Cys had serum urate **2.1 mg/dL**. Neither variant was detected among **260 control chromosomes** in that study. Coexpression did not demonstrate a dominant-negative effect; reduced gene dosage is plausible but not proven as the universal explanation for heterozygous phenotypes. (matsuo2008mutationsinglucose pages 1-2, matsuo2008mutationsinglucose pages 2-4, matsuo2008mutationsinglucose pages 4-5)

Published biallelic examples include **c.857G>A (p.Trp286Ter)** in a man with serum urate **21 µmol/L** after recovery and FEUA **200%**, and 2024 cases carrying homozygous or reported compound-heterozygous alleles. The 2024 transplant donor had **p.Arg380Trp**, called pathogenic by that report, together with **p.Ile335Asn**, explicitly a **variant of uncertain significance (VUS)**; the same VUS occurs in another 2024 case. It should **not** be promoted to “pathogenic” solely because a symptomatic patient carries it. These studies did not establish a reliable, ancestry-specific RHUC2 carrier frequency or a comprehensive ClinVar/ACMG classification for every named variant. (paladugu2024renalhypouricemiatype pages 2-4, paladugu2024renalhypouricemiatype pages 4-6, sulaiman2024donorderivedhereditaryrenal pages 1-2, wang2019idiopathicrenalhypouricemia pages 1-2)

**Variant harmonization is necessary before database entry:** a 2024 paper labels *SLC2A9* **c.646G>A** as **p.Gly212Arg**, whereas another labels **c.646G>A** as **p.Gly216Arg** on a stated transcript; isoform-specific protein numbering and/or a reporting inconsistency must be checked against a versioned reference sequence. The latter paper’s printed **“c.224T>T; p.Leu75Arg”** is internally inconsistent; retain the protein-level observation provisionally and do not normalize that nucleotide change without independent verification. A 2018 functional comparison found poor expression of some variants and defective transport despite retained surface expression for others; p.Asn333Ser showed reduced apparent urate affinity. In 2025, urate-bound and apo human GLUT9 cryo-EM structures provided additional structural evidence for the transport site, **not** a new RHUC2 therapy. (paladugu2024renalhypouricemiatype pages 4-6, ruiz2018humanmutationsin pages 1-2, quinlivan2024raisedckand pages 5-10, khandelwal2025structuralbasisof pages 1-2, khandelwal2025structuralbasisof pages 2-3)

**Evidence table.** The following comparison distinguishes patients from the 2024 organoid experiment and retains study-specific variant uncertainty. (wu2024slc2a9rs16890979reduces pages 1-2, sulaiman2024donorderivedhereditaryrenal pages 1-2, matsuo2008mutationsinglucose pages 1-2)

| Study/year and DOI | Genotype/variant notation and uncertainty | Measured serum urate and FEUA | Observed clinical outcome and evidence boundary |
|---|---|---|---|
| Matsuo et al., 2008 — [DOI](https://doi.org/10.1016/j.ajhg.2008.11.001) | Heterozygous `c.1138C>T (p.Arg380Trp; R380W)` in a mother and son; heterozygous `c.592C>T (p.Arg198Cys; R198C)` in an unrelated woman. Mutants had markedly reduced urate transport in *Xenopus* oocytes; coexpression experiments argued against a dominant-negative effect and suggested, but did not prove, haploinsufficiency. (matsuo2008mutationsinglucose pages 1-2, matsuo2008mutationsinglucose pages 2-4, matsuo2008mutationsinglucose pages 4-5) | R380W mother: SUA 1.5 mg/dL, FEUA 15.7%; son: SUA 2.7 mg/dL, FEUA 14.6%. R198C woman: SUA 2.1 mg/dL; FEUA not reported in the cited passage. (matsuo2008mutationsinglucose pages 2-4) | **Clinical observation:** renal hypouricemia segregated with R380W in the family; no `SLC22A12` mutation was found. The passages do not document AKI or stones in these three individuals. **Extrapolation boundary:** functional loss was demonstrated in oocytes, not patient renal tissue. (matsuo2008mutationsinglucose pages 2-4, matsuo2008mutationsinglucose pages 4-5) |
| Wang et al., 2019 — [DOI](https://doi.org/10.3892/mmr.2019.10726) | Homozygous `c.857G>A (p.Trp286Ter; W286X)`; relatives carrying the variant heterozygously were clinically asymptomatic. The report described it as a candidate pathogenic RHUC2 mutation requiring further functional investigation. (wang2019idiopathicrenalhypouricemia pages 1-2) | SUA 21 µmol/L after recovery; FEUA 200%. SUA was 265 µmol/L during severe AKI, illustrating that AKI can temporarily mask baseline hypouricemia. (wang2019idiopathicrenalhypouricemia pages 1-2) | **Clinical observation:** 35-year-old man developed exercise-induced AKI with creatinine 11.86 mg/dL and required hemodialysis for two weeks; renal ultrasound detected no stones. **Extrapolation boundary:** this was a single case, and variant-specific transport dysfunction was not functionally demonstrated in the report. (wang2019idiopathicrenalhypouricemia pages 1-2) |
| Quinlivan et al., 2024 — [DOI](https://doi.org/10.1016/j.nmd.2023.11.012) | Three men with biallelic variants. Two affected brothers were homozygous for `c.646G>A`, reported on `NM_020041` as `p.Gly216Arg (G216R)`; unaffected parents were heterozygous. A third man had a homozygous pathogenic variant reported as `p.Leu75Arg`; the paper’s displayed `c.224T>T` notation is internally inconsistent and should not be reused without transcript-level verification. (quinlivan2024raisedckand pages 5-10) | Baseline SUA was undetectable, <12 µmol/L, in all three; one brother had SUA 17 µmol/L during stage 3 AKI. FEUA was not provided in the cited passages. (quinlivan2024raisedckand pages 1-5, quinlivan2024raisedckand pages 5-10) | **Clinical observation:** recurrent exercise-associated AKI, myalgia, vomiting, hematuria or dark urine, and raised CK; one patient had bilateral medullary calcinosis. **Extrapolation boundary:** raised CK/rhabdomyolysis accompanied some attacks, but its mechanistic relationship to RHUC2 remains unresolved. (quinlivan2024raisedckand pages 5-10, quinlivan2024raisedckand pages 10-13) |
| Paladugu & Vukkadala, 2024 — [DOI](https://doi.org/10.3389/fneph.2024.1463913) | Reported compound heterozygous `c.646G>A (p.Gly212Arg)` and `c.1004T>A (p.Ile335Asn)`. `p.Ile335Asn` was classified as a VUS and reported at 0.036% in South Asians; functional or segregation confirmation was unavailable because relatives declined testing. The `c.646G>A` protein label differs from Quinlivan’s `p.Gly216Arg`, reflecting differing transcript/isoform conventions or a nomenclature inconsistency; transcript-specific HGVS validation is required. (paladugu2024renalhypouricemiatype pages 2-4, paladugu2024renalhypouricemiatype pages 4-6, quinlivan2024raisedckand pages 5-10) | SUA 0.3 mg/dL; FEUA 120%. (paladugu2024renalhypouricemiatype pages 2-4) | **Clinical observation:** a 30-year-old man had recurrent, usually self-resolving AKI with nausea, weakness and occasional hematuria, including attacks after low-intensity exercise; biopsy and imaging showed no stones or major structural injury. **Extrapolation boundary:** because one allele remained a VUS and phase/segregation were not established in relatives, the molecular diagnosis is supportive rather than fully resolved. (paladugu2024renalhypouricemiatype pages 1-2, paladugu2024renalhypouricemiatype pages 2-4, paladugu2024renalhypouricemiatype pages 4-6) |
| Sulaiman et al., 2024 — [DOI](https://doi.org/10.1016/j.ekir.2024.04.040) | Kidney donor had compound heterozygous `c.1138C>T (p.Arg380Trp)`, classified pathogenic, and `c.1004T>A (p.Ile335Asn)`, classified VUS. The combined effect was proposed—but not functionally established—to explain unusually severe hypouricemia. (sulaiman2024donorderivedhereditaryrenal pages 1-2) | Donor before transplant: SUA 0.3 mg/dL, FEUA 95%. Recipient after transplant: SUA 0.6 mg/dL, FEUA 38%; donor follow-up SUA 0.4 mg/dL. (sulaiman2024donorderivedhereditaryrenal pages 1-2) | **Clinical observation:** donor-derived renal urate wasting appeared in the recipient; donor and recipient retained normal renal function at three months without EIAKI or nephrolithiasis. **Extrapolation boundary:** short follow-up and a VUS preclude firm conclusions about long-term transplant risk or the contribution of each allele. (sulaiman2024donorderivedhereditaryrenal pages 1-2) |
| Wu et al., 2024 — [DOI](https://doi.org/10.3389/fcell.2023.1268226) — **in vitro; not a patient study** | CRISPR-engineered human embryonic-stem-cell kidney organoids carrying heterozygous or homozygous `rs16890979` (`p.Val253Ile` under the long-isoform convention); SLC2A9 overexpression and knockdown organoids served as controls. This common SNP is not established here as a Mendelian RHUC2-causing allele. (wu2024slc2a9rs16890979reduces pages 1-2, ruiz2018humanmutationsin pages 2-3, wu2024slc2a9rs16890979reduces pages 3-5) | No patient SUA or FEUA values; organoid urate absorption was measured after exposure to urate-containing medium. (wu2024slc2a9rs16890979reduces pages 1-2, wu2024slc2a9rs16890979reduces pages 3-5) | **Experimental observation:** mutant organoids had reduced urate absorption despite normal SLC2A9 expression and distribution; overexpression increased and knockdown decreased absorption. **Extrapolation boundary:** the model supports an effect on transporter function but does not establish clinical RHUC2 penetrance, severity or outcomes. (wu2024slc2a9rs16890979reduces pages 1-2) |


*Table: Primary clinical and functional evidence linking SLC2A9 variants to renal hypouricemia type 2, with measured urate phenotypes and explicit uncertainty. The final row is an organoid experiment and is separated conceptually from patient evidence.*

**Other genetic layers:** These are reported germline sequence disorders, not established somatic diseases. Common *SLC2A9* serum-urate QTL alleles must not be assumed to cause Mendelian RHUC2; the common **rs16890979** organoid variant is an experimental transport modifier, not an established high-penetrance RHUC2 allele. No RHUC2-specific epigenetic mechanism, recurrent aneuploidy, characteristic pathogenic translocation, validated severity-modifier gene, anticipation or germline mosaicism was established in the examined evidence. (wu2024slc2a9rs16890979reduces pages 1-2, ruiz2018humanmutationsin pages 2-3, matsuo2008mutationsinglucose pages 1-2)

## 5. Environmental, lifestyle and infectious considerations

The most actionable non-genetic factors concern **attack precipitation**: physical exertion, dehydration and potentially concentrated/acidic urine. Medication review is important because uricosuric drugs can **mimic** or exacerbate a urate-wasting biochemical profile, while urate-production inhibitors can produce hypouricemia by a different mechanism. Urinary stones warrant measured urine pH and evaluation of stone composition. There is no demonstrated infectious organism, radiation exposure, occupational toxin or smoking-related causal mechanism for *SLC2A9* RHUC2. Infection can coexist with an AKI episode without being its proven cause, as in the clinical history of one 2024 patient. (paladugu2024renalhypouricemiatype pages 1-2, preitner2009glut9isa pages 2-3, nakayama2019clinicalpracticeguideline pages 2-4)

## 6. Mechanism and pathophysiology

**Ordered causal chain—demonstrated links and explicitly labeled inferences:**

1. **Germline *SLC2A9* dysfunction leads to reduced GLUT9 urate transport**; this is supported by patient genetics and heterologous transport experiments. (matsuo2008mutationsinglucose pages 1-2, matsuo2008mutationsinglucose pages 4-5)
2. **Reduced transport in renal tubular epithelial cells leads to impaired return of filtered urate to blood**, most clearly through the basolateral reabsorptive route; human isoforms and localization require careful interpretation. (auberson2018slc2a9(glut9)mediates pages 1-2, khandelwal2025structuralbasisof pages 1-2, matsuo2008mutationsinglucose pages 1-2)
3. **Impaired reabsorption results in high FEUA and low circulating urate**; the result is observed in human patients and reproduced for urinary urate wasting in a renal *Slc2a9*-deletion mouse. (paladugu2024renalhypouricemiatype pages 2-4, auberson2018slc2a9(glut9)mediates pages 1-2, sulaiman2024donorderivedhereditaryrenal pages 1-2)
4. **Branch A: Greater urinary urate burden, particularly in acidic or concentrated urine, can lead to urate precipitation and stones**; precipitation was demonstrated in whole-body knockout mice, but is **not established as the mechanism of every human AKI episode**. (preitner2009glut9isa pages 1-2, preitner2009glut9isa pages 2-3, nakayama2019clinicalpracticeguideline pages 2-4)
5. **Branch B: Exertion and/or dehydration can lead to an AKI episode in susceptible people**; proposed intervening steps include renal vasoconstriction/ischemia, altered oxidant balance and tubular injury. The exact path from transport loss to human exertional AKI is **inferred and unresolved**, not a proven universal oxidative-stress cascade. (paladugu2024renalhypouricemiatype pages 1-2, quinlivan2024raisedckand pages 10-13, gao2024unmaskingthesilent pages 1-2, nakayama2019clinicalpracticeguideline pages 2-4)
6. **Severe AKI leads to increased serum creatinine and sometimes dialysis, then often results in renal recovery**; **inference:** reduced filtration during the episode can temporarily obscure baseline hypouricemia, making post-recovery testing important. (quinlivan2024raisedckand pages 10-13, gao2024unmaskingthesilent pages 1-2, wang2019idiopathicrenalhypouricemia pages 1-2)

**Mechanistic detail.** The upstream pathway is **purine catabolism → circulating urate → glomerular filtration and renal tubular urate reabsorption**. URAT1 participates in luminal uptake; GLUT9 provides an especially important route for urate return toward blood. The 2008 study proposed apical and basolateral roles for different human GLUT9 isoforms, partly from polarized-cell localization; later structural work particularly emphasizes basolateral GLUT9a. Do not present apical localization in every human proximal-tubule cell as fully resolved. *SLC2A9* encodes a transporter, **not** a deficient urate-synthesizing enzyme. No disease-specific Wnt, MAPK, mTOR or PI3K–AKT driver pathway has been established. Inflammatory cells and fibrosis occur downstream in some **mouse urate-nephropathy models**, not as defining immune pathology in human RHUC2. (preitner2009glut9isa pages 1-2, khandelwal2025structuralbasisof pages 1-2, matsuo2008mutationsinglucose pages 1-2, matsuo2008mutationsinglucose pages 5-7)

The 2024 gene-edited human kidney organoid study found reduced urate uptake with rs16890979 despite apparently preserved GLUT9 expression/localization; knockdown reduced and overexpression increased uptake. Its reported epithelial–mesenchymal changes followed experimental urate exposure and **cannot** be assigned as a proven RHUC2-patient lesion. A 2025 structure resolved apo and urate-bound human GLUT9 at approximately **3.3 Å and 4.1 Å**, respectively; residues including **Asn333** interact with urate. These are *in-vitro/structural* mechanistic findings, not disease-specific patient transcriptomic or proteomic biomarkers. (wu2024slc2a9rs16890979reduces pages 1-2, khandelwal2025structuralbasisof pages 1-2, khandelwal2025structuralbasisof pages 2-3)

**Annotation targets, pending identifier verification:** urate transmembrane transport and renal urate reabsorption for GO biological processes; plasma membrane, apical membrane and basolateral membrane for GO cellular components; kidney proximal-tubule epithelial cell for CL. No exact **GO** or **CL** CURIE for these labels was verified from an authoritative ontology record in the available tools, so none is asserted. (wu2024slc2a9rs16890979reduces pages 1-2, khandelwal2025structuralbasisof pages 1-2)

## 7. Affected anatomy

The **kidney**, particularly renal tubular epithelium and proximal-tubule urate transport, is the primary functional site. Secondary sites are the urinary collecting system when stones occur and the renal parenchyma during AKI. The **plasma membrane** and its blood-facing/lumen-facing domains are the relevant subcellular compartments, rather than a primary nuclear, mitochondrial or lysosomal lesion. GLUT9 also participates in liver and intestinal urate handling, but those expressions must not be equated with demonstrated primary hepatic or intestinal disease in RHUC2 patients. A reported patient had **bilateral** medullary calcinosis; there is no obligatory left/right predilection. Exact UBERON and GO cellular-component CURIEs require independent verification before insertion. (auberson2018slc2a9(glut9)mediates pages 1-2, quinlivan2024raisedckand pages 5-10, preitner2009glut9isa pages 1-2, khandelwal2025structuralbasisof pages 1-2)

## 8. Temporal development

The biochemical transport defect is inherited and may be present throughout life; **clinical onset is variable**, from asymptomatic childhood detection to adolescent/adult exercise-triggered attacks. Documented presentations include a **17-year-old** with severe recurrent AKI, three young adult men with exertional episodes, and an asymptomatic **29-year-old** transplant donor with profound urate wasting. AKI is acute and can recur; the underlying urate-handling abnormality persists after recovery. There is **no validated RHUC2 staging system** or reliable genotype-specific median onset or progression rate. Short-term recovery cannot establish lifetime freedom from stones, further AKI or CKD. (quinlivan2024raisedckand pages 1-5, sulaiman2024donorderivedhereditaryrenal pages 1-2, gao2024unmaskingthesilent pages 1-2, nakayama2019clinicalpracticeguideline pages 2-4)

## 9. Inheritance and population characteristics

The 2019 guideline estimated **all renal hypouricemia**, predominantly type 1 in relevant populations, at approximately **0.2% of Japanese males and 0.4% of Japanese females**; **neither figure is RHUC2 prevalence**. Similarly, the original screen’s **200/21,260 (0.94%)** with serum urate ≤3.0 mg/dL was an initial *low-urate screen*, not 200 genetically confirmed RHUC2 cases. RHUC2-specific incidence, prevalence per 100,000, carrier frequency and sex ratio are not established. Reports span several ancestries; a pathogenic *SLC22A12* founder frequency must not be assigned to *SLC2A9*. (nakayama2019clinicalpracticeguideline pages 1-2, matsuo2008mutationsinglucose pages 1-2, windpessl2016anovelhomozygous pages 1-2)

Biallelic *SLC2A9* variants commonly produce the most profound phenotypes, while single alleles can show milder hypouricemia or no symptoms; **penetrance is incomplete or quantitatively variable** and cannot be assigned a robust percentage. The 2008 affected mother–son family supports monoallelic expression, while 2024 unaffected carrier parents and the 2019 asymptomatic heterozygous relatives illustrate variability. The three affected men in the 2024 series are **not** evidence for a population-wide male predominance: ascertainment through exertional AKI may select active young men. No anticipation or confirmed germline mosaicism was identified. (quinlivan2024raisedckand pages 5-10, quinlivan2024raisedckand pages 10-13, matsuo2008mutationsinglucose pages 1-2, matsuo2008mutationsinglucose pages 2-4, wang2019idiopathicrenalhypouricemia pages 1-2)

## 10. Diagnosis and differential diagnosis

**Guideline-based clinical route:** (i) repeat serum urate after recovery from any AKI; (ii) obtain paired serum and urine urate **and creatinine** to calculate **FEUA = 100 × (urine urate × serum creatinine)/(serum urate × urine creatinine)**; (iii) establish inappropriately increased urate clearance and exclude acquired or underproduction causes; and (iv) use *SLC2A9* sequencing to specify **type 2** when the molecular diagnosis matters. The guideline calls for persistent serum urate **≤2.0 mg/dL (120 µmol/L)**, increased FEUA and/or urate clearance, and exclusion of alternative causes; **2.1–3.0 mg/dL can still merit repeat evaluation** when suspicion is strong. It lists reference FEUA **8.3% (5.5–11.1%)**. A frequently used FEUA >10% screen is therefore useful but not by itself a sufficient formal diagnosis. The source’s Figure 1 and Table 1 directly show the clinical decision path. (nakayama2019clinicalpracticeguideline pages 2-4, nakayama2019clinicalpracticeguideline media 7a89429c, nakayama2019clinicalpracticeguideline media 7c2bc234, yoon2021characterizationofa pages 1-2)

**Testing modalities.** A targeted *SLC2A9*/*SLC22A12* panel or *SLC2A9* single-gene test is usually more directly informative than indiscriminate genome-wide testing; exome or genome sequencing is useful in atypical, unresolved, or broader inherited-kidney-disease evaluations and was used in published cases. Establish allele phase, examine relatives where feasible, use a **versioned transcript** to report each variant, and distinguish pathogenic/likely pathogenic findings from VUS. Blood/urine biochemistry demonstrates the mechanism; molecular findings distinguish RHUC2 from type 1. Conventional chromosome karyotyping, FISH, repeat-expansion and mitochondrial testing are **not routine tests for an isolated suspected *SLC2A9* transporter disorder**. Targeted RNA analysis may help investigate a suspected splice effect, but no validated RHUC2 transcriptomic, proteomic, lipidomic, metabolomic or liquid-biopsy clinical assay was identified. (paladugu2024renalhypouricemiatype pages 1-2, paladugu2024renalhypouricemiatype pages 2-4, paladugu2024renalhypouricemiatype pages 4-6, quinlivan2024raisedckand pages 5-10, nakayama2019clinicalpracticeguideline pages 2-4)

**When complications occur:** assess serial creatinine/electrolytes, urinalysis, urine pH, CK when rhabdomyolysis is suspected, and renal ultrasonography; CT may help evaluate stones or alternative pathology. Biopsy is **not diagnostic by itself**: a 2024 genetically evaluated patient had essentially unremarkable renal histology despite recurrent AKI, whereas another reported case had mild tubular injury. Consider other causes of exertional AKI, including rhabdomyolysis and volume depletion. Differentiate RHUC2 from *SLC22A12*-RHUC1 by genotype; from **XDH/MOCOS xanthinuria** by *low* urinary urate in underproduction; and from Fanconi syndrome, SIADH, pregnancy, liver disease and uricosuric-drug effects by their additional clinical/biochemical findings. Cascade biochemical/genetic evaluation of relatives is reasonable; population/newborn screening is not established. (paladugu2024renalhypouricemiatype pages 2-4, gao2024unmaskingthesilent pages 1-2, nakayama2019clinicalpracticeguideline pages 2-4, windpessl2016anovelhomozygous pages 1-2, wang2019idiopathicrenalhypouricemia pages 1-2)

## 11. Outcome and prognosis

Many patients remain asymptomatic, whereas some experience recurrent hospitalization, nephrolithiasis or severe AKI, occasionally requiring temporary dialysis. A 2019 homozygous case required dialysis for **two weeks** and recovered to creatinine **1.20 mg/dL** at later follow-up. A 2024 donor and recipient both had normal function at **three months** despite substantial post-transplant urate wasting; these observations do not establish long-term safety. A 2024 retrospective pilot followed **13 renal-hypouricemia patients** and, for an analyzed subset of seven, found mean eGFR decline **−1.09 ± 1.11 versus −1.09 ± 1.92 mL/min/1.73 m²/year** in **31 controls** (*p*=0.996). Its genetic comparison concerned **URAT1**, so the result **cannot be used as an RHUC2 survival or CKD-risk estimate**. No defensible RHUC2-specific survival, mortality, lifetime CKD-risk or validated quality-of-life statistic is available from the examined evidence. (sulaiman2024donorderivedhereditaryrenal pages 1-2, sugihara2024annualchangein pages 1-2, wang2019idiopathicrenalhypouricemia pages 1-2)

## 12. Treatment and current implementation

**Current clinical approach:** educate affected individuals about their exertional AKI risk, maintain adequate hydration around exercise, limit activities that have triggered attacks, and promptly assess pain, vomiting, dark urine or oliguria after exertion. Treat established AKI according to severity with fluid and electrolyte assessment, supportive care and, if clinically necessary, renal replacement therapy; evaluate stones separately, including hydration and clinician-supervised urinary alkalinization with citrate where indicated. Urine-pH management should be tailored to stone chemistry and patient status. These are complication-directed approaches; **none repairs GLUT9 transport**. (quinlivan2024raisedckand pages 10-13, gao2024unmaskingthesilent pages 1-2, nakayama2019clinicalpracticeguideline pages 2-4, wang2019idiopathicrenalhypouricemia pages 1-2)

**Drugs require particular caution.** The 2019 guideline states: **“It is not yet possible to make a hard-and-fast rule”** for prophylactic xanthine-oxidoreductase inhibitors; decisions should balance potential benefit and harm, particularly for athletes or patients with prior attacks. Allopurinol reduces urate production and may reduce filtered urate load and oxidant production, but convincing RHUC2 trial evidence is absent; the 2024 RHUC2 case report discussed it but did **not** prescribe it. A 2023 report described **16 attack-free months on febuxostat** in an athlete with ***SLC22A12*-associated RHUC1**, **not RHUC2**. Neither observation establishes an RHUC2 treatment-response rate or supports routine use in asymptomatic carriers. Allopurinol safety considerations and renal dosing remain standard prescribing issues; no RHUC2-specific pharmacogenomic dosing rule was demonstrated. (paladugu2024renalhypouricemiatype pages 2-4, nakayama2019clinicalpracticeguideline pages 2-4, aizawa2023possibleuseof pages 1-2)

Gene replacement/editing, RNA therapy, cell therapy, immunotherapy and RHUC2-specific targeted drugs have **no demonstrated clinical implementation** in the retrieved evidence. The 2024 CRISPR kidney organoids and 2025 structure are research platforms, not administered therapies. A retrieved rare-kidney-disease registry, **NCT06065852**, is observational and should not be presented as an RHUC2 drug trial; the other retrieved urate-related trials target **hyperuricemia**, the opposite biochemical state. Exact **NCIT** intervention CURIEs and **CHEBI** chemical CURIEs for allopurinol, febuxostat, citrate or urate were not verified and are withheld pending ontology lookup. (wu2024slc2a9rs16890979reduces pages 1-2, nakayama2019clinicalpracticeguideline pages 2-4, khandelwal2025structuralbasisof pages 1-2)

## 13. Prevention and counseling

**Primary prevention of inherited RHUC2** is not possible through vaccination or environmental control. Genetic counseling should explain that a person with two pathogenic alleles can have severe disease, while a heterozygous relative may have mild hypouricemia or no symptoms; reproductive and cascade testing depend on the actual familial variants and molecular classification. **Secondary prevention** consists of recognizing unexpectedly low serum urate and elevated FEUA, including repeat testing after AKI. **Tertiary prevention** focuses on hydration, individualized exercise precautions, early AKI assessment and stone management. There is no applicable infectious-disease vaccine, proven population screening program, or routinely recommended RHUC2-specific drug prophylaxis. (quinlivan2024raisedckand pages 5-10, quinlivan2024raisedckand pages 10-13, sulaiman2024donorderivedhereditaryrenal pages 1-2, nakayama2019clinicalpracticeguideline pages 2-4, wang2019idiopathicrenalhypouricemia pages 1-2)

## 14. Naturally occurring disease in another species

**Dalmatian dogs** have a naturally occurring, recessively inherited *SLC2A9*-associated **hyperuricosuria with relative hyperuricemia**, linked to canine **G616T/p.Cys188Phe** and associated promoter variation; urate-rich urinary calculi make it a veterinary concern. This provides strong comparative evidence for conserved urate transport but is **not an exact human RHUC2 phenocopy**, because hepatic urate uptake and species-specific urate degradation alter circulating levels. The dog study observed the same mutant combination in hyperuricosuric dogs of several other breeds; their breed identifiers were not verified. The relevant species are human, dog, mouse and the experimental frog *Xenopus laevis*; **NCBITaxon CURIEs were not independently verified**. RHUC2 is genetic and **not transmissible or zoonotic**. (ruiz2018humanmutationsin pages 1-2, preitner2009glut9isa pages 1-2, bannasch2008mutationsinthe pages 1-2)

## 15. Models, applications and limitations

* **Whole-body *Slc2a9*-knockout mouse:** increased urinary urate and severe urate-precipitation nephropathy, but **hyperuricemia**, unlike typical human RHUC2. Whole-body deletion combines renal and hepatic effects, so it is particularly useful for transport biology and crystal-related injury, not a one-to-one model of human serum urate. (preitner2009glut9isa pages 1-2, preitner2009glut9isa pages 2-3)
* **Inducible kidney-targeted *Slc2a9*-knockout mouse:** markedly increased urinary urate excretion and FEUA, with **no significant plasma-urate difference or spontaneous stones** in the reported experiment. This isolates the renal-transport contribution more closely, although the study documented some unintended liver recombination and mice retain functional uricase. (auberson2018slc2a9(glut9)mediates pages 1-2, auberson2018slc2a9(glut9)mediates pages 3-5)
* **Liver-specific knockout mouse:** hyperuricemia and hyperuricosuria without the same nephropathy in the initial model, highlighting the liver’s confounding role in systemic knockout experiments. (preitner2009glut9isa pages 1-2)
* ***Xenopus* oocytes:** patient-associated GLUT9 proteins can be compared directly by radiolabeled urate flux and surface-expression measurements; the system lacks a human nephron and cannot measure clinical penetrance. (ruiz2018humanmutationsin pages 1-2, ruiz2018humanmutationsin pages 4-7, matsuo2008mutationsinglucose pages 1-2)
* **2024 CRISPR-edited human kidney organoids:** rs16890979 decreased urate absorption; overexpression and knockdown controls changed absorption in the predicted directions. This demonstrates a functional research application, **not** that this common allele by itself causes severe Mendelian RHUC2. (wu2024slc2a9rs16890979reduces pages 1-2, wu2024slc2a9rs16890979reduces pages 3-5)

**Exact abstract quotations for evidence capture.** Matsuo and colleagues (2008; **PMID 19026395**) reported: “The oocyte expression study revealed that both GLUT9 isoforms showed high urate transport activities, whereas the mutated GLUT9 isoforms markedly reduced them.” The 2024 three-patient series stated: “In all three men, genetic studies confirmed homozygous mutations in SLC2A9.” The 2024 organoid abstract reported: “reduced absorption of UA by the kidney organoids with rs16890979 mutants was observed.” These quotes respectively support **human genetics plus in-vitro mechanism**, **human clinical segregation**, and **an experimental model**; they should not be collapsed into one evidence type. The bibliographic evidence also identifies Dinour et al. (2010), **PMID 19926891**, as a foundational homozygous-*SLC2A9* report; its retrieved full-text attachment was an unrelated media kit, so unverified patient-level results from that paper have intentionally not been quoted. (wu2024slc2a9rs16890979reduces pages 1-2, quinlivan2024raisedckand pages 1-5, zhu2018multiplemembranetransporters pages 12-13, matsuo2008mutationsinglucose pages 1-2)

### Source URLs and dates

* Matsuo et al., **12 December 2008**, *American Journal of Human Genetics*: https://doi.org/10.1016/j.ajhg.2008.11.001; **PMID 19026395**. (zhu2018multiplemembranetransporters pages 12-13, matsuo2008mutationsinglucose pages 1-2)
* Dinour et al., **January 2010**, *Journal of the American Society of Nephrology*: https://doi.org/10.1681/ASN.2009040406; **PMID 19926891**; bibliographic corroboration only here. (zhu2018multiplemembranetransporters pages 12-13)
* Nakayama et al., guideline published online **19 February 2019**, *Human Cell*: https://doi.org/10.1007/s13577-019-00239-3. (nakayama2019clinicalpracticeguideline pages 1-2, nakayama2019clinicalpracticeguideline pages 2-4)
* Wu et al., **10 January 2024**, *Frontiers in Cell and Developmental Biology*: https://doi.org/10.3389/fcell.2023.1268226. (wu2024slc2a9rs16890979reduces pages 1-2)
* Sulaiman et al., **June 2024**, *Kidney International Reports*: https://doi.org/10.1016/j.ekir.2024.04.040. (sulaiman2024donorderivedhereditaryrenal pages 1-2)
* Quinlivan et al., **January 2024**, *Neuromuscular Disorders*: https://doi.org/10.1016/j.nmd.2023.11.012. (quinlivan2024raisedckand pages 1-5)
* Paladugu and Vukkadala, **3 October 2024**, *Frontiers in Nephrology*: https://doi.org/10.3389/fneph.2024.1463913. (paladugu2024renalhypouricemiatype pages 1-2)
* Khandelwal et al., **12 February 2025**, *PNAS*: https://doi.org/10.1073/pnas.2418282122; included as a later structural advance, not a 2023–2024 clinical result. (khandelwal2025structuralbasisof pages 1-2)

**Knowledge-base curation priority:** verify HGNC, HP, GO, CL, UBERON, CHEBI, NCIT and NCBITaxon identifiers directly in their respective ontology releases before attaching CURIEs; do not infer them from familiar labels. In particular, harmonize versioned *SLC2A9* transcripts, retain VUS labels, separate RHUC2 from RHUC1 prevalence/treatment evidence, and keep model-derived stone/oxidative mechanisms distinct from demonstrated human disease. (OpenTargets Search: -SLC2A9, paladugu2024renalhypouricemiatype pages 4-6, nakayama2019clinicalpracticeguideline pages 2-4, khandelwal2025structuralbasisof pages 1-2, quinlivan2024raisedckand pages 5-10)

References

1. (OpenTargets Search: -SLC2A9): Open Targets Query (-SLC2A9, 5 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

2. (auberson2018slc2a9(glut9)mediates pages 1-2): Muriel Auberson, Sophie Stadelmann, Candice Stoudmann, Klaus Seuwen, Robert Koesters, Bernard Thorens, and Olivier Bonny. Slc2a9 (glut9) mediates urate reabsorption in the mouse kidney. Pflugers Archiv, 470:1739-1751, Aug 2018. URL: https://doi.org/10.1007/s00424-018-2190-4, doi:10.1007/s00424-018-2190-4. This article has 69 citations.

3. (yoon2021characterizationofa pages 1-2): Jaeho Yoon, Raul Cachau, Victor A. David, Mary Thompson, Wooram Jung, Sun-Ha Jee, Ira O. Daar, Cheryl A. Winkler, and Sung-Kweon Cho. Characterization of a compound heterozygous slc2a9 mutation that causes hypouricemia. Biomedicines, 9:1172, Sep 2021. URL: https://doi.org/10.3390/biomedicines9091172, doi:10.3390/biomedicines9091172. This article has 6 citations.

4. (matsuo2008mutationsinglucose pages 1-2): Hirotaka Matsuo, Toshinori Chiba, Shushi Nagamori, Akiyoshi Nakayama, Hideharu Domoto, Kanokporn Phetdee, Pattama Wiriyasermkul, Yuichi Kikuchi, Takashi Oda, Junichiro Nishiyama, Takahiro Nakamura, Yuji Morimoto, Keiko Kamakura, Yutaka Sakurai, Shigeaki Nonoyama, Yoshikatsu Kanai, and Nariyoshi Shinomiya. Mutations in glucose transporter 9 gene slc2a9 cause renal hypouricemia. American journal of human genetics, 83 6:744-51, Dec 2008. URL: https://doi.org/10.1016/j.ajhg.2008.11.001, doi:10.1016/j.ajhg.2008.11.001. This article has 491 citations and is from a highest quality peer-reviewed journal.

5. (nakayama2019clinicalpracticeguideline pages 1-2): Akiyoshi Nakayama, Hirotaka Matsuo, Akira Ohtahara, Kazuhide Ogino, Masayuki Hakoda, Toshihiro Hamada, Makoto Hosoyamada, Satoshi Yamaguchi, Ichiro Hisatome, Kimiyoshi Ichida, and Nariyoshi Shinomiya. Clinical practice guideline for renal hypouricemia (1st edition). Human Cell, 32:83-87, Feb 2019. URL: https://doi.org/10.1007/s13577-019-00239-3, doi:10.1007/s13577-019-00239-3. This article has 92 citations and is from a peer-reviewed journal.

6. (nakayama2019clinicalpracticeguideline pages 2-4): Akiyoshi Nakayama, Hirotaka Matsuo, Akira Ohtahara, Kazuhide Ogino, Masayuki Hakoda, Toshihiro Hamada, Makoto Hosoyamada, Satoshi Yamaguchi, Ichiro Hisatome, Kimiyoshi Ichida, and Nariyoshi Shinomiya. Clinical practice guideline for renal hypouricemia (1st edition). Human Cell, 32:83-87, Feb 2019. URL: https://doi.org/10.1007/s13577-019-00239-3, doi:10.1007/s13577-019-00239-3. This article has 92 citations and is from a peer-reviewed journal.

7. (ruiz2018humanmutationsin pages 1-2): Anne Ruiz, Ivan Gautschi, Laurent Schild, and Olivier Bonny. Human mutations in slc2a9 (glut9) affect transport capacity for urate. Frontiers in Physiology, Jun 2018. URL: https://doi.org/10.3389/fphys.2018.00476, doi:10.3389/fphys.2018.00476. This article has 102 citations.

8. (quinlivan2024raisedckand pages 5-10): Ros Quinlivan, Elaine Murphy, Shpresa Pula, Alexandra Pain, Henrietta Brain, Grace Scopes, Frenki Gjika, Naim Ahmadouk, Andreea Manole, and Henry Houlden. Raised ck and acute kidney injury following intense exercise in three patients with a history of exercise intolerance due to homozygous mutations in slc2a9. Neuromuscular Disorders, 34:49-53, Jan 2024. URL: https://doi.org/10.1016/j.nmd.2023.11.012, doi:10.1016/j.nmd.2023.11.012. This article has 4 citations and is from a peer-reviewed journal.

9. (quinlivan2024raisedckand media 98ed9836): Ros Quinlivan, Elaine Murphy, Shpresa Pula, Alexandra Pain, Henrietta Brain, Grace Scopes, Frenki Gjika, Naim Ahmadouk, Andreea Manole, and Henry Houlden. Raised ck and acute kidney injury following intense exercise in three patients with a history of exercise intolerance due to homozygous mutations in slc2a9. Neuromuscular Disorders, 34:49-53, Jan 2024. URL: https://doi.org/10.1016/j.nmd.2023.11.012, doi:10.1016/j.nmd.2023.11.012. This article has 4 citations and is from a peer-reviewed journal.

10. (matsuo2008mutationsinglucose pages 4-5): Hirotaka Matsuo, Toshinori Chiba, Shushi Nagamori, Akiyoshi Nakayama, Hideharu Domoto, Kanokporn Phetdee, Pattama Wiriyasermkul, Yuichi Kikuchi, Takashi Oda, Junichiro Nishiyama, Takahiro Nakamura, Yuji Morimoto, Keiko Kamakura, Yutaka Sakurai, Shigeaki Nonoyama, Yoshikatsu Kanai, and Nariyoshi Shinomiya. Mutations in glucose transporter 9 gene slc2a9 cause renal hypouricemia. American journal of human genetics, 83 6:744-51, Dec 2008. URL: https://doi.org/10.1016/j.ajhg.2008.11.001, doi:10.1016/j.ajhg.2008.11.001. This article has 491 citations and is from a highest quality peer-reviewed journal.

11. (paladugu2024renalhypouricemiatype pages 1-2): Niranjana Rekha Paladugu and Muralinath Vukkadala. Renal hypouricemia type 2 with slc2a9 compound heterozygous variants: a case report of recurrent acute kidney injury triggered by low-intensity exercise. Frontiers in Nephrology, Oct 2024. URL: https://doi.org/10.3389/fneph.2024.1463913, doi:10.3389/fneph.2024.1463913. This article has 4 citations.

12. (paladugu2024renalhypouricemiatype pages 2-4): Niranjana Rekha Paladugu and Muralinath Vukkadala. Renal hypouricemia type 2 with slc2a9 compound heterozygous variants: a case report of recurrent acute kidney injury triggered by low-intensity exercise. Frontiers in Nephrology, Oct 2024. URL: https://doi.org/10.3389/fneph.2024.1463913, doi:10.3389/fneph.2024.1463913. This article has 4 citations.

13. (quinlivan2024raisedckand pages 1-5): Ros Quinlivan, Elaine Murphy, Shpresa Pula, Alexandra Pain, Henrietta Brain, Grace Scopes, Frenki Gjika, Naim Ahmadouk, Andreea Manole, and Henry Houlden. Raised ck and acute kidney injury following intense exercise in three patients with a history of exercise intolerance due to homozygous mutations in slc2a9. Neuromuscular Disorders, 34:49-53, Jan 2024. URL: https://doi.org/10.1016/j.nmd.2023.11.012, doi:10.1016/j.nmd.2023.11.012. This article has 4 citations and is from a peer-reviewed journal.

14. (quinlivan2024raisedckand pages 10-13): Ros Quinlivan, Elaine Murphy, Shpresa Pula, Alexandra Pain, Henrietta Brain, Grace Scopes, Frenki Gjika, Naim Ahmadouk, Andreea Manole, and Henry Houlden. Raised ck and acute kidney injury following intense exercise in three patients with a history of exercise intolerance due to homozygous mutations in slc2a9. Neuromuscular Disorders, 34:49-53, Jan 2024. URL: https://doi.org/10.1016/j.nmd.2023.11.012, doi:10.1016/j.nmd.2023.11.012. This article has 4 citations and is from a peer-reviewed journal.

15. (khandelwal2025structuralbasisof pages 1-2): Nitesh Kumar Khandelwal, Meghna Gupta, Paras Kumar, Sree Ganesh Balasubramani, Ignacia Echeverria, and Robert M. Stroud. Structural basis of disease mutation and substrate recognition by the human slc2a9 transporter. Proceedings of the National Academy of Sciences of the United States of America, Feb 2025. URL: https://doi.org/10.1073/pnas.2418282122, doi:10.1073/pnas.2418282122. This article has 8 citations and is from a highest quality peer-reviewed journal.

16. (ruiz2018humanmutationsin pages 2-3): Anne Ruiz, Ivan Gautschi, Laurent Schild, and Olivier Bonny. Human mutations in slc2a9 (glut9) affect transport capacity for urate. Frontiers in Physiology, Jun 2018. URL: https://doi.org/10.3389/fphys.2018.00476, doi:10.3389/fphys.2018.00476. This article has 102 citations.

17. (wang2019idiopathicrenalhypouricemia pages 1-2): Cuiyu Wang, Jin Wang, Song-Bai Liu, Xinhua Liang, Yifan Song, Lin Feng, Lanxin Zhong, and Xiaohua Guo. Idiopathic renal hypouricemia: a case report and literature review. Molecular Medicine Reports, 20:5118-5124, Oct 2019. URL: https://doi.org/10.3892/mmr.2019.10726, doi:10.3892/mmr.2019.10726. This article has 31 citations and is from a peer-reviewed journal.

18. (sulaiman2024donorderivedhereditaryrenal pages 1-2): Shabna Sulaiman, Satish Balan, K.N. Gopika, Benil Hafeeq, Raja Ramachandran, Feroz Aziz, M. Nisha, Ranjit Narayanan, Jyotish Gopinathan, Arvind Krishnakumar, and Shafeeque Rahman. Donor-derived hereditary renal hypouricemia. Jun 2024. URL: https://doi.org/10.1016/j.ekir.2024.04.040, doi:10.1016/j.ekir.2024.04.040. This article has 2 citations and is from a peer-reviewed journal.

19. (gao2024unmaskingthesilent pages 1-2): Yuan Gao, Lu Xu, Mingming Wei, Xiaohan Qu, Tongtong Pan, and Xinjian Li. Unmasking the silent culprit: recurrent exercise-induced acute kidney injury in a chinese adolescent with renal hypouricemia. Renal Failure, Aug 2024. URL: https://doi.org/10.1080/0886022x.2024.2373271, doi:10.1080/0886022x.2024.2373271. This article has 3 citations and is from a peer-reviewed journal.

20. (sugihara2024annualchangein pages 1-2): Shinobu Sugihara, Yasutaka Yamamoto, Kei Teramoto, Toshiro Hamada, Satoshi Miyazaki, Kazuhide Ogino, Masanari Kuwabara, Akira Ohtahara, Einosuke Mizuta, Kimiyoshi Ichida, Yusuke Endo, Hiroyuki Minato, Haruaki Ninomiya, Masahiko Kato, Kazuhiro Yamamoto, and Ichiro Hisatome. Annual change in egfr in renal hypouricemia: a retrospective pilot study. Clinical and Experimental Nephrology, 29:173-181, Oct 2024. URL: https://doi.org/10.1007/s10157-024-02558-8, doi:10.1007/s10157-024-02558-8. This article has 4 citations and is from a peer-reviewed journal.

21. (matsuo2008mutationsinglucose pages 2-4): Hirotaka Matsuo, Toshinori Chiba, Shushi Nagamori, Akiyoshi Nakayama, Hideharu Domoto, Kanokporn Phetdee, Pattama Wiriyasermkul, Yuichi Kikuchi, Takashi Oda, Junichiro Nishiyama, Takahiro Nakamura, Yuji Morimoto, Keiko Kamakura, Yutaka Sakurai, Shigeaki Nonoyama, Yoshikatsu Kanai, and Nariyoshi Shinomiya. Mutations in glucose transporter 9 gene slc2a9 cause renal hypouricemia. American journal of human genetics, 83 6:744-51, Dec 2008. URL: https://doi.org/10.1016/j.ajhg.2008.11.001, doi:10.1016/j.ajhg.2008.11.001. This article has 491 citations and is from a highest quality peer-reviewed journal.

22. (paladugu2024renalhypouricemiatype pages 4-6): Niranjana Rekha Paladugu and Muralinath Vukkadala. Renal hypouricemia type 2 with slc2a9 compound heterozygous variants: a case report of recurrent acute kidney injury triggered by low-intensity exercise. Frontiers in Nephrology, Oct 2024. URL: https://doi.org/10.3389/fneph.2024.1463913, doi:10.3389/fneph.2024.1463913. This article has 4 citations.

23. (khandelwal2025structuralbasisof pages 2-3): Nitesh Kumar Khandelwal, Meghna Gupta, Paras Kumar, Sree Ganesh Balasubramani, Ignacia Echeverria, and Robert M. Stroud. Structural basis of disease mutation and substrate recognition by the human slc2a9 transporter. Proceedings of the National Academy of Sciences of the United States of America, Feb 2025. URL: https://doi.org/10.1073/pnas.2418282122, doi:10.1073/pnas.2418282122. This article has 8 citations and is from a highest quality peer-reviewed journal.

24. (wu2024slc2a9rs16890979reduces pages 1-2): Shouhai Wu, Chuang Li, Yizhen Li, Junyi Liu, Cuiping Rong, Hongfei Pei, Xiong Li, Xiang Zeng, and Wei Mao. Slc2a9 rs16890979 reduces uric acid absorption by kidney organoids. Frontiers in Cell and Developmental Biology, Jan 2024. URL: https://doi.org/10.3389/fcell.2023.1268226, doi:10.3389/fcell.2023.1268226. This article has 22 citations.

25. (wu2024slc2a9rs16890979reduces pages 3-5): Shouhai Wu, Chuang Li, Yizhen Li, Junyi Liu, Cuiping Rong, Hongfei Pei, Xiong Li, Xiang Zeng, and Wei Mao. Slc2a9 rs16890979 reduces uric acid absorption by kidney organoids. Frontiers in Cell and Developmental Biology, Jan 2024. URL: https://doi.org/10.3389/fcell.2023.1268226, doi:10.3389/fcell.2023.1268226. This article has 22 citations.

26. (preitner2009glut9isa pages 2-3): Frédéric Preitner, Olivier Bonny, Alexandra Laverrière, Samuel Rotman, Dmitri Firsov, Anabela Da Costa, Salima Metref, and Bernard Thorens. Glut9 is a major regulator of urate homeostasis and its genetic inactivation induces hyperuricosuria and urate nephropathy. Proceedings of the National Academy of Sciences, 106:15501-15506, Sep 2009. URL: https://doi.org/10.1073/pnas.0904411106, doi:10.1073/pnas.0904411106. This article has 380 citations and is from a highest quality peer-reviewed journal.

27. (preitner2009glut9isa pages 1-2): Frédéric Preitner, Olivier Bonny, Alexandra Laverrière, Samuel Rotman, Dmitri Firsov, Anabela Da Costa, Salima Metref, and Bernard Thorens. Glut9 is a major regulator of urate homeostasis and its genetic inactivation induces hyperuricosuria and urate nephropathy. Proceedings of the National Academy of Sciences, 106:15501-15506, Sep 2009. URL: https://doi.org/10.1073/pnas.0904411106, doi:10.1073/pnas.0904411106. This article has 380 citations and is from a highest quality peer-reviewed journal.

28. (matsuo2008mutationsinglucose pages 5-7): Hirotaka Matsuo, Toshinori Chiba, Shushi Nagamori, Akiyoshi Nakayama, Hideharu Domoto, Kanokporn Phetdee, Pattama Wiriyasermkul, Yuichi Kikuchi, Takashi Oda, Junichiro Nishiyama, Takahiro Nakamura, Yuji Morimoto, Keiko Kamakura, Yutaka Sakurai, Shigeaki Nonoyama, Yoshikatsu Kanai, and Nariyoshi Shinomiya. Mutations in glucose transporter 9 gene slc2a9 cause renal hypouricemia. American journal of human genetics, 83 6:744-51, Dec 2008. URL: https://doi.org/10.1016/j.ajhg.2008.11.001, doi:10.1016/j.ajhg.2008.11.001. This article has 491 citations and is from a highest quality peer-reviewed journal.

29. (windpessl2016anovelhomozygous pages 1-2): Martin Windpessl, Marco Ritelli, Manfred Wallner, and Marina Colombi. A novel homozygous slc2a9 mutation associated with renal-induced hypouricemia. American Journal of Nephrology, 43:245-250, Apr 2016. URL: https://doi.org/10.1159/000445845, doi:10.1159/000445845. This article has 44 citations and is from a peer-reviewed journal.

30. (nakayama2019clinicalpracticeguideline media 7a89429c): Akiyoshi Nakayama, Hirotaka Matsuo, Akira Ohtahara, Kazuhide Ogino, Masayuki Hakoda, Toshihiro Hamada, Makoto Hosoyamada, Satoshi Yamaguchi, Ichiro Hisatome, Kimiyoshi Ichida, and Nariyoshi Shinomiya. Clinical practice guideline for renal hypouricemia (1st edition). Human Cell, 32:83-87, Feb 2019. URL: https://doi.org/10.1007/s13577-019-00239-3, doi:10.1007/s13577-019-00239-3. This article has 92 citations and is from a peer-reviewed journal.

31. (nakayama2019clinicalpracticeguideline media 7c2bc234): Akiyoshi Nakayama, Hirotaka Matsuo, Akira Ohtahara, Kazuhide Ogino, Masayuki Hakoda, Toshihiro Hamada, Makoto Hosoyamada, Satoshi Yamaguchi, Ichiro Hisatome, Kimiyoshi Ichida, and Nariyoshi Shinomiya. Clinical practice guideline for renal hypouricemia (1st edition). Human Cell, 32:83-87, Feb 2019. URL: https://doi.org/10.1007/s13577-019-00239-3, doi:10.1007/s13577-019-00239-3. This article has 92 citations and is from a peer-reviewed journal.

32. (aizawa2023possibleuseof pages 1-2): Chiharu Aizawa, Masahiro Okabe, Daisuke Takahashi, Makoto Sagasaki, Mao Watanabe, Toshinari Fujimoto, Yuuki Yoshioka, Ai Katsuma, Ai Kimura, Daisuke Miyamoto, Nana Sato, Ken Okamoto, Kimiyoshi Ichida, Yoichi Miyazaki, and Takashi Yokoo. Possible use of non-purine selective xanthine oxidoreductase inhibitors for prevention of exercise-induced acute kidney injury associated with renal hypouricemia. Internal Medicine, 62:2725-2730, Sep 2023. URL: https://doi.org/10.2169/internalmedicine.0678-22, doi:10.2169/internalmedicine.0678-22. This article has 6 citations and is from a peer-reviewed journal.

33. (bannasch2008mutationsinthe pages 1-2): Danika Bannasch, Noa Safra, Amy Young, Nili Karmi, R. S. Schaible, and G. V. Ling. Mutations in the slc2a9 gene cause hyperuricosuria and hyperuricemia in the dog. PLoS Genetics, 4:e1000246, Nov 2008. URL: https://doi.org/10.1371/journal.pgen.1000246, doi:10.1371/journal.pgen.1000246. This article has 216 citations and is from a domain leading peer-reviewed journal.

34. (auberson2018slc2a9(glut9)mediates pages 3-5): Muriel Auberson, Sophie Stadelmann, Candice Stoudmann, Klaus Seuwen, Robert Koesters, Bernard Thorens, and Olivier Bonny. Slc2a9 (glut9) mediates urate reabsorption in the mouse kidney. Pflugers Archiv, 470:1739-1751, Aug 2018. URL: https://doi.org/10.1007/s00424-018-2190-4, doi:10.1007/s00424-018-2190-4. This article has 69 citations.

35. (ruiz2018humanmutationsin pages 4-7): Anne Ruiz, Ivan Gautschi, Laurent Schild, and Olivier Bonny. Human mutations in slc2a9 (glut9) affect transport capacity for urate. Frontiers in Physiology, Jun 2018. URL: https://doi.org/10.3389/fphys.2018.00476, doi:10.3389/fphys.2018.00476. This article has 102 citations.

36. (zhu2018multiplemembranetransporters pages 12-13): Weifeng Zhu, Yan Deng, and Xiaodong Zhou. Multiple membrane transporters and some immune regulatory genes are major genetic factors to gout. The Open Rheumatology Journal, 12:94-113, Jul 2018. URL: https://doi.org/10.2174/1874312901812010094, doi:10.2174/1874312901812010094. This article has 35 citations.

## Artifacts

- [Edison artifact artifact-00](Renal_Hypouricemia_2-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000033 The requested visual content was found on page 3 of the document. - **Figure 1** presents the diagnostic clinical algorithm for ren](Renal_Hypouricemia_2-deep-research-falcon_artifacts/image-1.png)
![## Context ID: pqac-00000042 I have cropped Figure 1A, which shows the pedigree of SLC2A9 p.G216R segregation in two affected brothers (represented by black squ](Renal_Hypouricemia_2-deep-research-falcon_artifacts/image-2.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 21 |
| On topic | 8 |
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
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.