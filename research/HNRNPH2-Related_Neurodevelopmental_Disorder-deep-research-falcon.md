---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T11:22:38.982722'
end_time: '2026-12-14T11:28:51.964961'
duration_seconds: 373.0
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: HNRNPH2-Related Neurodevelopmental Disorder
  mondo_id: MONDO:0010512
  category: Mendelian
  causal_genes: HNRNPH2
  omim_id: OMIM:300986
  synonyms: MRXSB; intellectual developmental disorder, X-linked, syndromic, Bain
    type, X-linked dominant; mental retardation, X-linked, syndromic, Bain type
provider_config:
  trajectory_id: 9441be40-a149-46b2-9ccd-1472899f7335
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 9441be40-a149-46b2-9ccd-1472899f7335
trajectory_id: 9441be40-a149-46b2-9ccd-1472899f7335
answer_status: successful
citation_count: 52
reference_validation:
  total_references: 11
  verified: 10
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.091
  quotes_checked: 2
  quotes_valid: 2
  quotes_not_checkable: 3
  relevance_assessed: 10
  on_topic: 5
  unresolved_references:
  - DOI:10.1016/j.ajhg.2016.06.028
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 2
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: HNRNPH2-Related_Neurodevelopmental_Disorder-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: HNRNPH2-Related_Neurodevelopmental_Disorder-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000023 Figure 3 from the document shows remarkable
    brain MRIs. Panels A and C (sagittal T1-weighted images) show the vertical configuratio'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** HNRNPH2-Related Neurodevelopmental Disorder
- **MONDO ID:** MONDO:0010512 (if available)
- **Causal gene(s):** HNRNPH2
- **OMIM:** OMIM:300986
- **Synonyms:** MRXSB; intellectual developmental disorder, X-linked, syndromic, Bain type, X-linked dominant; mental retardation, X-linked, syndromic, Bain type
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **HNRNPH2-Related Neurodevelopmental Disorder** covering all of the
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

# HNRNPH2-related neurodevelopmental disorder: disease-characteristics report

**HNRNPH2 is the causal gene** for this rare, X-linked Mendelian neurodevelopmental disorder, also called *intellectual developmental disorder, X-linked, syndromic, Bain type* or **MRXSB**. The defining molecular diagnosis is a pathogenic or likely pathogenic germline **HNRNPH2** variant, not merely the presence of intellectual disability, autism, or a Rett-like presentation. Its manifestations principally involve development, speech, movement, and adaptive function, with variable epilepsy, feeding, skeletal, visual, and behavioral problems. The first report identified six affected females by exome sequencing; affected males have subsequently been established, overturning the original suggestion that the condition was necessarily lethal in males. (bain2016variantsinhnrnph2 pages 1-2, kreienkamp2022variantspecificeffectsdefine pages 1-2, bain2021detailedclinicaland pages 1-2)

**Evidence and scope.** The strongest human evidence here comprises the 2016 discovery series; a 2021, 33-person clinical series; a 2022, eight-male variant study; a 2023, 26-person caregiver survey; and a prospective adaptive-function study published online in 2023 and in a 2024 volume. Several cohorts draw from the same natural-history program and **must not be added together as independent case counts**. Experimental results are distinguished below from established clinical findings. (bain2016variantsinhnrnph2 pages 1-2, bain2021detailedclinicaland pages 1-2, kreienkamp2022variantspecificeffectsdefine pages 4-5, gonzalez2023rettlikephenotypesin pages 4-6, davis2024aprospectivelongitudinal pages 1-2)

## 1. Disease information and identifiers

The disease identifier supplied for this entry is **MONDO:0010512**; the disease is **OMIM 300986**, whereas **OMIM 300610 denotes the HNRNPH2 gene**. Published synonyms include *Bain type of X-linked syndromic intellectual developmental disorder* and *HNRNPH2-related neurodevelopmental disorder*. The gene lies at **Xq22.1**; the clinical series uses transcript **NM_019597.4**. Open Targets independently associates HNRNPH2 with X-linked syndromic intellectual disability, but that broad association is not a substitute for the disease-specific identifier. An exact disease-specific Orphanet, ICD-10/ICD-11, or MeSH identifier was **not verified** and should not be assigned by inference. These findings come from aggregated case series, caregiver questionnaires, medical-record review, and research registries—not a population-representative EHR incidence study. (kreienkamp2022variantspecificeffectsdefine pages 1-2, davis2024aprospectivelongitudinal pages 1-2, bain2021detailedclinicaland pages 2-4, NCT03492060 chunk 1, OpenTargets Search: intellectual disability-HNRNPH2)

## 2. Etiology: causes, risk, protection, and environment

**Established cause:** germline, usually de novo pathogenic HNRNPH2 variation. Many severe reported alleles are missense substitutions in or next to the protein’s nuclear-localization sequence; other pathogenic alleles affect RNA-recognition motifs or truncate the protein. Variant identity, X-linked dosage, and possibly the pattern of X-chromosome inactivation influence expression. Maternally transmitted alleles, including transmission from a mosaic mother, have been described; consequently, an unaffected parent does not automatically exclude familial recurrence. HNRNPH1 is an experimentally supported *functional compensator*, not an established human protective genotype or validated clinical modifier. No reproducible environmental exposure, infectious cause, diet, lifestyle factor, protective allele, or quantified gene–environment interaction has been established for **causing or preventing this molecular disorder**. Intercurrent illness preceded transient loss of skills in six caregivers’ reports, but this is not evidence that illness causes the genetic disease. (bain2016variantsinhnrnph2 pages 1-2, kreienkamp2022variantspecificeffectsdefine pages 5-6, bain2021detailedclinicaland pages 6-8, korff2023amurinemodel pages 1-2, korff2026preclinicalevaluationof pages 1-4)

## 3. Phenotypes and impact on daily life

Onset is generally recognized in infancy through delayed milestones, hypotonia, feeding difficulty, or abnormal growth; severity and particular combinations vary. The figures below are **ascertainment-dependent cohort frequencies**, not population prevalence. The 2021 cohort included 33 people aged 2–38 years, 29 female and four male; its detailed medical-history summary covered 32 after one loss to follow-up. An independent eight-male series reported motor delay in **7/8**, intellectual disability in **6/8**, hypotonia in **5/8**, and substantial variation in speech and behavior. (bain2021detailedclinicaland pages 2-4, bain2021detailedclinicaland pages 6-8, kreienkamp2022variantspecificeffectsdefine pages 4-5)

The following primary-study summary distinguishes the three frequently cited but potentially overlapping clinical samples. (bain2021detailedclinicaland pages 6-8, bain2021detailedclinicaland pages 8-10, gonzalez2023rettlikephenotypesin pages 4-6, gonzalez2023rettlikephenotypesin pages 6-7, davis2024aprospectivelongitudinal pages 1-2)

| Primary cohort | Phenotype or outcome | Frequency / result | Denominator and caveat | DOI / evidence |
|---|---|---:|---|---|
| Bain et al., 2021 | Developmental delay or intellectual disability | 100% | 33-person cohort; detailed medical-history summary available for 32 | [10.1212/NXG.0000000000000551](https://doi.org/10.1212/NXG.0000000000000551) (bain2021detailedclinicaland pages 2-4, bain2021detailedclinicaland pages 6-8) |
| Bain et al., 2021 | Hypotonia | 97% | Cohort-reported frequency | [10.1212/NXG.0000000000000551](https://doi.org/10.1212/NXG.0000000000000551) (bain2021detailedclinicaland pages 6-8) |
| Bain et al., 2021 | Nonverbal or minimally verbal | 76% | Cohort-reported frequency | [10.1212/NXG.0000000000000551](https://doi.org/10.1212/NXG.0000000000000551) (bain2021detailedclinicaland pages 6-8) |
| Bain et al., 2021 | Clinical seizures | 42% | Seizure semiology varied; three additional participants had abnormal EEGs without clinical seizures | [10.1212/NXG.0000000000000551](https://doi.org/10.1212/NXG.0000000000000551) (bain2021detailedclinicaland pages 6-8) |
| Bain et al., 2021 | Any feeding concern | 97% | Cohort-reported frequency | [10.1212/NXG.0000000000000551](https://doi.org/10.1212/NXG.0000000000000551) (bain2021detailedclinicaland pages 8-10) |
| Bain et al., 2021 | Chronic constipation | 60% | Cohort-reported frequency | [10.1212/NXG.0000000000000551](https://doi.org/10.1212/NXG.0000000000000551) (bain2021detailedclinicaland pages 8-10) |
| Bain et al., 2021 | Any orthopedic issue | 75% | Included scoliosis, hip dysplasia and other abnormalities | [10.1212/NXG.0000000000000551](https://doi.org/10.1212/NXG.0000000000000551) (bain2021detailedclinicaland pages 8-10) |
| Bain et al., 2021 | Scoliosis | 33% | Cohort-reported frequency | [10.1212/NXG.0000000000000551](https://doi.org/10.1212/NXG.0000000000000551) (bain2021detailedclinicaland pages 8-10) |
| Bain et al., 2021 | Clinical autism-spectrum disorder diagnosis | 34% | Broader category encompassing ASD, PDD, atypical Rett syndrome and related diagnoses totaled 47% | [10.1212/NXG.0000000000000551](https://doi.org/10.1212/NXG.0000000000000551) (bain2021detailedclinicaland pages 8-10) |
| Bain et al., 2021 | Microcephaly | 30% | Defined as occipitofrontal circumference more than 2 SD below the mean; mostly acquired | [10.1212/NXG.0000000000000551](https://doi.org/10.1212/NXG.0000000000000551) (bain2021detailedclinicaland pages 6-8) |
| Davis et al., 2024 | Adaptive function below the 5th percentile | 91% | PEDI-CAT cohort, n=35; VABS-III completed by 25. Verbal and ambulatory participants scored significantly higher across PEDI-CAT domains, but verbal/ambulatory proportions were not reported in the verified extract | [10.1007/s41252-023-00346-1](https://doi.org/10.1007/s41252-023-00346-1) (davis2024aprospectivelongitudinal pages 1-2) |
| Gonzalez et al., 2023 | Gait abnormalities | 21/26 (81%) | Caregiver survey of 26 individuals | [10.3390/genes14061154](https://doi.org/10.3390/genes14061154) (gonzalez2023rettlikephenotypesin pages 4-6) |
| Gonzalez et al., 2023 | Hand stereotypies | 18/26 (69%) | Caregiver survey | [10.3390/genes14061154](https://doi.org/10.3390/genes14061154) (gonzalez2023rettlikephenotypesin pages 4-6) |
| Gonzalez et al., 2023 | Regression followed by recovery or stabilization | 17/26 (65%) | Caregiver-reported; the three participants previously diagnosed clinically with atypical Rett syndrome did not report regression | [10.3390/genes14061154](https://doi.org/10.3390/genes14061154) (gonzalez2023rettlikephenotypesin pages 6-7) |
| Gonzalez et al., 2023 | Comorbid seizures | 14/26 (54%) | Caregiver-reported | [10.3390/genes14061154](https://doi.org/10.3390/genes14061154) (gonzalez2023rettlikephenotypesin pages 6-7) |
| Gonzalez et al., 2023 | Met survey-defined criteria for potential atypical Rett syndrome | 12/26 (46%) | Four had ≥3 major plus ≥5 supportive criteria and eight had ≥2 major plus ≥5 supportive criteria; interpretation requires caution because regression is required clinically and was absent in the three previously diagnosed participants | [10.3390/genes14061154](https://doi.org/10.3390/genes14061154) (gonzalez2023rettlikephenotypesin pages 4-6, gonzalez2023rettlikephenotypesin pages 6-7) |


*Table: Verified phenotype frequencies from three primary HNRNPH2-related neurodevelopmental disorder cohorts. Denominators and the important limitation surrounding survey-derived atypical Rett classification are shown explicitly.*

**Clinical categories.** Developmental delay/intellectual disability, limited speech, poor coordination, and impaired gait are functional manifestations, often requiring substantial assistance with communication, mobility, and self-care. Hypotonia, microcephaly, scoliosis, hip dysplasia, and dysmorphic features are examination findings. Seizures and behavioral symptoms—including autism-spectrum diagnoses, anxiety, sensory disturbances, stereotypies, and sleep problems—are variable; constipation, swallowing difficulty, and poor weight gain impose additional daily-care burdens. In the 2021 series, **34% had an ASD diagnosis**, **42% clinical seizures**, **60% constipation**, **75% an orthopedic issue**, and **13% used a gastrostomy tube**. No validated disease-specific EQ-5D, SF-36, or survival-adjusted quality-of-life estimate was identified. (bain2021detailedclinicaland pages 6-8, bain2021detailedclinicaland pages 8-10)

The adaptive-function study identified **67** people carrying known pathogenic/likely pathogenic variants, but only **35** completed PEDI-CAT assessment and **25** of those completed VABS-III. Ninety-one percent were below the fifth percentile on the reported adaptive measures. Verbal and ambulatory individuals functioned better across PEDI-CAT domains; this is an association, not evidence that their underlying disorder is absent. Its authors explicitly caution that normative scores may conceal clinically meaningful variability. (davis2024aprospectivelongitudinal pages 1-2)

**Rett-like presentations require care in interpretation.** Among 26 caregiver respondents, gait abnormalities occurred in **21/26**, hand stereotypies in **18/26**, and regression followed by recovery or stabilization in **17/26**. Twelve had enough survey-reported major/supportive features for *potential* atypical Rett classification, but the three who had previously received a clinician’s atypical Rett diagnosis did **not** report the regression required for that diagnosis. These are phenotype-overlap data, not proof that the disorders are identical. (gonzalez2023rettlikephenotypesin pages 4-6, gonzalez2023rettlikephenotypesin pages 6-7)

**Ontology mapping:** the verified Open Targets record supplies **HP:0001249 (Intellectual disability)** as a broad phenotype association; its description also identifies **MONDO:0020119 (X-linked syndromic intellectual disability)** as a *broader* category, not a replacement for the supplied disease identifier **MONDO:0010512**. Other desirable phenotype concepts include global developmental delay, hypotonia, absent or severely impaired speech, seizures, gait abnormality, constipation, scoliosis, microcephaly, and hand stereotypies. Their **HP CURIEs and labels have not been independently looked up here**, so none are fabricated. (OpenTargets Search: intellectual disability-HNRNPH2, bain2021detailedclinicaland pages 6-8, bain2021detailedclinicaland pages 8-10, gonzalez2023rettlikephenotypesin pages 4-6)

## 4. Genetics and molecular classification

The principal alleles in the 2021 series were **p.Arg206Trp (18 people)** and **p.Arg206Gly (five people)** among 11 de novo missense variants; its reported variants were absent from the gnomAD dataset assessed by the authors. **Population absence supports rarity, not pathogenicity on its own.** The eight-male study identified **p.Arg29Cys, p.Arg114Trp, p.Arg188Ter, p.Arg199Ter, p.Asn307Ilefs*10, and p.Ala371Cysfs*24**; its Table 1 assigned individual pathogenic or likely pathogenic ACMG/AMP classifications. The authors found p.Arg29Cys once among **183,449** gnomAD v2.1.1 alleles, while the premature-termination variants they evaluated were absent from that dataset. These are *study-specific historical database observations*, not updated 2026 allele frequencies. (bain2021detailedclinicaland pages 2-4, kreienkamp2022variantspecificeffectsdefine pages 5-6, kreienkamp2022variantspecificeffectsdefine pages 4-5)

Variants in the nuclear-localization sequence, including p.Arg206Gln and p.Pro209Leu, impaired nucleocytoplasmic localization in cell experiments. The p.Arg114Trp second RNA-recognition-motif variant instead reduced interactions with components of the large assembly of splicing regulators, notably DDX5. The male study cautions that premature-stop variants in the gene’s single coding exon may escape nonsense-mediated decay; therefore, **all truncations should not automatically be equated with ordinary haploinsufficiency**. Functional class, tissue effects, and pathogenicity must be evaluated allele by allele. The evidence is for constitutional/germline disease, not a somatic cancer syndrome; no disease-specific recurrent aneuploidy, structural rearrangement, diagnostic methylation signature, or established epigenetic lesion was verified. Skewed X inactivation is a plausible expression modifier, rather than an established diagnostic methylation assay. (kreienkamp2022variantspecificeffectsdefine pages 5-6, kreienkamp2022variantspecificeffectsdefine pages 9-11, korff2026preclinicalevaluationof pages 1-4)

## 5. Environmental information

No toxin, radiation exposure, smoking, alcohol use, nutritional pattern, occupational exposure, or pathogen has been shown to initiate HNRNPH2-related disease. Prenatal decreased fetal movement and intrauterine growth restriction were reported in subsets of the 2021 cohort, but are observations potentially *downstream of the genotype*, not established environmental causes. Common infections or other illnesses can still affect an affected person’s health and functioning; reported temporary regression during illness does not establish a disease-specific environmental interaction. No vaccine or chemical prophylaxis for the genotype is known. (bain2021detailedclinicaland pages 5-6, bain2021detailedclinicaland pages 6-8, bain2016variantsinhnrnph2 pages 1-2)

## 6. Mechanism and pathophysiology

**Ordered causal chain; the last clinical links are partly inferred:**

1. A pathogenic germline **HNRNPH2** allele **leads to** an altered RNA-binding/shuttling protein; common severe alleles alter its proline–tyrosine nuclear-localization region, while p.Arg114Trp affects an RNA-recognition motif. (korff2023amurinemodel pages 1-2, kreienkamp2022variantspecificeffectsdefine pages 1-2)
2. **Nuclear-localization branch:** sequence changes **lead to** reduced binding to the nuclear-import receptor karyopherin-β2 and **result in** modest cytoplasmic HNRNPH2 redistribution; cultured-cell experiments additionally show stress-granule association. These are demonstrated molecular/cellular findings, **not proof that stress granules cause symptoms in human brain**. (korff2023amurinemodel pages 1-2)
3. **RNA-processing branch:** p.Arg114Trp **leads to** weaker interaction with splicing-regulator components and **results in** abnormal transcript levels and alternative splicing in patient fibroblasts; whether each affected fibroblast transcript is pathogenic in neurons **remains inferred**. (kreienkamp2022variantspecificeffectsdefine pages 9-11)
4. **Compensation branch:** complete experimental Hnrnph2 loss **leads to** increased Hnrnph1 expression and comparatively mild knockout-mouse phenotypes, whereas R206W/P209L knock-in alleles **fail to induce** that response and **result in** disease-like mouse phenotypes. Toxic mutant activity versus complex loss of normal activity without compensation **remains unresolved**. (korff2023amurinemodel pages 1-2, korff2023amurinemodel pages 15-16)
5. Altered RNA regulation and cellular localization **lead to**, or are associated with, impaired dendritic arborization in cultured mutant mouse cortical neurons and **result in** impaired motor/cognitive performance and audiogenic-seizure susceptibility in knock-in mice; attributing particular human symptoms to these precise cellular changes is **an inference**. (korff2023amurinemodel pages 6-8, korff2023amurinemodel pages 1-2)
6. Disturbed neurodevelopment and neural function **result in** the observed human developmental, language, movement, adaptive, and sometimes epileptic manifestations; the intermediate causal neural circuits remain incompletely mapped. (bain2021detailedclinicaland pages 1-2, davis2024aprospectivelongitudinal pages 1-2)

**Molecular profiling.** In p.Arg114Trp patient dermal fibroblasts versus four controls, RNA sequencing identified **89 upregulated and 130 downregulated RNAs** and reported extensive differential alternative-splicing events. This is a fibroblast experiment with a small donor sample, not a validated patient diagnostic signature. Experimental neuronal and mouse transcriptomic work further implicates HNRNPH1 compensation and changes in neuronal-expression programs. There is no demonstrated HNRNPH2-specific primary Wnt, MAPK, mTOR, or PI3K–AKT cascade, enzyme deficiency, lipidomic/metabolomic fingerprint, immune deficiency, or inflammatory tissue-destructive mechanism. In the 2023 mouse study, GFAP/IBA1 histology did **not** show evident neuroinflammation and the examined myelination markers did **not** establish widespread demyelination. A few historical patient muscle-biopsy or respiratory-chain abnormalities should not be generalized into a primary mitochondrial mechanism. (kreienkamp2022variantspecificeffectsdefine pages 9-11, korff2023amurinemodela pages 23-26, korff2023amurinemodel pages 6-8, bain2021detailedclinicaland pages 6-8)

**Candidate annotations, without invented IDs:** biological processes—RNA binding and processing, alternative pre-mRNA splicing, protein nuclear import, dendrite development, and synaptic function; cellular components—nucleus and, for redistributed variants, cytoplasm/stress granules; implicated experimental cell classes—cortical neurons and human induced-pluripotent-stem-cell-derived neurons. Exact **GO** and **CL** CURIE/label pairs were not independently verified and are therefore intentionally omitted. (korff2023amurinemodel pages 1-2, korff2023amurinemodel pages 6-8, korff2026preclinicalevaluationof pages 22-25)

## 7. Anatomical structures affected

The **central nervous system** is the principal functional site: developmental, motor, language, behavioral, and seizure phenotypes implicate distributed brain networks rather than a single proven lesion. Reported MRI findings in individual patients include an unusual or thin corpus callosum, delayed myelination, decreased cerebellar volume, and, in one male, tegmental-tract restricted diffusion. Inspection of **Figure 3** of the primary clinical article confirms examples of splenial/posterior callosal configuration and delayed internal-capsule myelination; these images illustrate *individual cases*, not a universal radiological criterion. No disease-specific lateralization pattern is established. (bain2021detailedclinicaland pages 6-8, bain2021detailedclinicaland media e916b6ab)

Secondary clinically affected structures include skeletal muscle/motor apparatus, spine and hips, gastrointestinal tract and feeding/swallowing structures, and visual pathways. Cell-level experimental evidence directly involves cortical-neuron dendritic arbors, while histological work has not established a universally damaged cortical cell class. Within cells, the nucleus and redistributed cytoplasmic protein are the most strongly supported localizations. Specific **UBERON**, **CL**, and **GO cellular-component** identifiers were not looked up and are not assigned. (korff2023amurinemodel pages 6-8, bain2021detailedclinicaland pages 6-8, bain2021detailedclinicaland pages 8-10, korff2023amurinemodel pages 1-2)

## 8. Temporal development

The disorder usually becomes apparent **during infancy or early childhood**, often through delayed development, feeding problems, or hypotonia; the human presentation is lifelong and heterogeneous rather than an acute infection-like illness. In 2021, most caregivers recalled developmental concerns **before 12 months**; speech, when attained, was reported between **one and five years**. Reported seizures can begin much later: the cohort’s mean first-seizure age was **8.7 years**, and one individual had a first seizure at **34 years**. Regression was reported in some individuals, sometimes with subsequent recovery, but a universal progressive or stereotyped Rett-like sequence has **not** been demonstrated. (bain2021detailedclinicaland pages 6-8, gonzalez2023rettlikephenotypesin pages 6-7)

A small prospective follow-up found **no significant PEDI-CAT change over three years**; follow-up sample sizes dwindled from **16 at one year**, to **three at two years**, and **two at three years**. This cannot establish lifelong stability, absence of late complications, or a disease-stage classification. No validated treatment window, remission schedule, or age-specific hazard model exists. (davis2024aprospectivelongitudinal pages 1-2)

## 9. Inheritance and population

Inheritance is **X-linked**. De novo missense variants predominate among the initially described severe cases, but viable affected hemizygous males, inherited maternal alleles, and maternal mosaicism are documented. Clinical expressivity is substantially variable and allele-specific. The presence of a reportedly unaffected transmitting parent makes it inappropriate to claim complete penetrance for every allele; robust age- and sex-stratified penetrance, carrier frequency, founder effect, genetic anticipation, and consanguinity estimates have not been established. Likewise, the **29:4 female:male ratio** in the 2021 referral cohort is not a population sex ratio. (bain2016variantsinhnrnph2 pages 1-2, bain2021detailedclinicaland pages 2-4, kreienkamp2022variantspecificeffectsdefine pages 5-6, korff2026preclinicalevaluationof pages 1-4)

Neither a defensible cases-per-100,000 **prevalence** nor annual **incidence** was found. The 2023 Rett-like survey had **23 females and three males**, aged **3–42 years**, but its demographic composition reflects recruitment and survey response, not geographic or ethnic susceptibility. No credible population-specific variant-geography estimate was found. (gonzalez2023rettlikephenotypesin pages 4-6)

## 10. Diagnostics

**Confirmatory test:** clinical-grade sequencing showing a pathogenic/likely pathogenic HNRNPH2 variant interpreted against phenotype, segregation/de novo status, variant-specific evidence, and ACMG/AMP criteria. Most cases in the 2021 series were recognized using **clinical exome sequencing**; genome sequencing or an appropriately configured neurodevelopmental/epilepsy gene panel can interrogate the same gene, provided coverage and variant-class sensitivity are checked. Targeted familial testing is appropriate after an allele is known; evaluate both parents and consider mosaicism. A variant of uncertain significance must not be treated as automatically diagnostic. Exome/genome analysis is especially valuable because Rett-like or nonspecific developmental presentations have many possible genetic etiologies. (bain2021detailedclinicaland pages 2-4, kreienkamp2022variantspecificeffectsdefine pages 5-6, gonzalez2023rettlikephenotypesin pages 4-6, bain2016variantsinhnrnph2 pages 1-2)

**Complementary, not confirmatory, assessments** depend on manifestations: neurodevelopmental and speech/communication evaluation; EEG for suspected seizures; brain MRI where clinically indicated; swallowing, nutrition and growth review; ophthalmological and orthopedic examinations; and standardized PEDI-CAT/Vineland assessments for function. EEG abnormalities can occur without reported clinical seizures, and MRI findings are heterogeneous. Muscle biopsy, respiratory-chain testing, and metabolic screens have not yielded a reproducible diagnostic signature. Chromosomal microarray may be useful in an undiagnosed developmental-disorder workup but does not replace sequence analysis for the documented missense disorder; karyotype, FISH, mitochondrial-genome assays, and repeat-expansion testing have no established **HNRNPH2-specific** diagnostic role. RNA sequencing of patient fibroblasts is research-level functional evidence, not a validated standalone diagnostic test; similarly, no clinical proteomic, metabolomic, methylomic, or liquid-biopsy assay was found. (bain2021detailedclinicaland pages 6-8, bain2021detailedclinicaland pages 8-10, bain2021detailedclinicaland media e916b6ab, kreienkamp2022variantspecificeffectsdefine pages 9-11, davis2024aprospectivelongitudinal pages 1-2)

**Differential:** particularly MECP2-related Rett syndrome and other genetic causes of developmental delay, epilepsy, autism, or Rett-like symptoms. A clinical Rett label should not obscure molecular investigation of HNRNPH2; survey-derived Rett criteria alone are insufficient to identify the genotype. No separate universally validated HNRNPH2-specific clinical scoring system was identified. (gonzalez2023rettlikephenotypesin pages 3-4, gonzalez2023rettlikephenotypesin pages 4-6, gonzalez2023rettlikephenotypesin pages 6-7)

## 11. Outcome and prognosis

Long-term morbidity is dominated by impaired communication, mobility, daily living, feeding, skeletal problems, and—in a subset—epilepsy. In the 2021 series one participant died during sleep at **23 years** without autopsy, and the authors noted rare early stroke and premature death; the 2023 caregiver survey included two deceased individuals, at **12 and 36 years**. Neither cohort can provide a reliable disease-specific mortality rate or life expectancy. No validated prognostic biomarker, five-/ten-year survival estimate, or predicted recovery probability has been established. Adaptive function remained broadly low in the measured cohort, but individual capacities and medical complications differ considerably. (bain2021detailedclinicaland pages 2-4, bain2021detailedclinicaland pages 1-2, gonzalez2023rettlikephenotypesin pages 4-6, davis2024aprospectivelongitudinal pages 1-2)

## 12. Treatment and real-world implementation

**Current clinical approach is individualized supportive care; there is no established disease-modifying HNRNPH2 therapy.** Clinical implementation includes speech-language intervention and augmentative communication when appropriate; physical and occupational therapy and mobility/orthotic support; assessment and treatment of epilepsy, feeding/swallowing difficulties and constipation; orthopedic monitoring and intervention for hip/spinal disease; and management of sleep, behavioral, vision, and nutritional concerns. In the clinical cohort, **94%** had received physical therapy and **90%** occupational therapy; some underwent orthopedic surgery or gastrostomy placement. Nine of the 14 participants reported to have seizures had taken antiseizure medication; levetiracetam and valproic acid were reported to provide good control in some, but these small observational reports **do not establish a genotype-specific response rate or comparative efficacy**. Medication cessation for inefficacy or adverse effects was also reported. (bain2021detailedclinicaland pages 6-8, bain2021detailedclinicaland pages 8-10, korff2026preclinicalevaluationof pages 1-4)

**Experimental treatment, not established patient benefit:** the 2023 mouse-model authors proposed reducing mutant HNRNPH2 as one possible strategy. A later experiment described in a **November 2025 preprint**, with a **2026 peer-reviewed publication record**, tested non-allele-specific gapmer antisense oligonucleotides in mice. Neonatal dosing improved molecular abnormalities, audiogenic seizures, and some motor/cognitive measures; juvenile dosing improved seizures, whereas **survival, body weight, and hydrocephalus did not improve**. A human-specific research ASO increased compensatory HNRNPH1 expression in cultured human neurons. This is preclinical proof of concept and does **not** supply human efficacy, an approved prescription, a treatment response rate in patients, or evidence supporting routine ASO use. (korff2026preclinicalevaluationof pages 1-4, korff2026preclinicalevaluationof pages 22-25)

**Research infrastructure:** [NCT03492060](https://clinicaltrials.gov/study/NCT03492060) is a Columbia University **observational** longitudinal natural-history registry, initially posted **10 April 2018** and last updated in the retrieved record **27 October 2025**. [NCT01238250](https://clinicaltrials.gov/study/NCT01238250), Simons Searchlight, is another **observational** rare-genetics registry including HNRNPH2. Their large advertised enrollment targets concern many genes, **not numbers treated for HNRNPH2**. No verified disease-specific interventional trial identifier or human ASO outcome was available in the retrieved trial records; an experimental trial mentioned in a later research discussion was not independently confirmed by an NCT record here. Specific **NCIT** intervention identifiers were not verified and should not be invented. (NCT03492060 chunk 1, NCT01238250 chunk 1, korff2026preclinicalevaluationof pages 29-32)

## 13. Prevention and counseling

**Primary prevention by changing diet, exposures, vaccination, or medication is not established** for a de novo or inherited pathogenic genotype. Reproductive genetic counseling should explain X-linked transmission, variant-specific uncertainty, potential parental mosaicism, and the fact that clinically unaffected relatives may merit molecular assessment when a familial allele is known. Once the familial variant is established, targeted prenatal or preimplantation genetic testing can be discussed according to patient preferences and local clinical practice; these are reproductive options, not cures. **Secondary/tertiary prevention** consists of early molecular identification, developmental supports, and surveillance for treatable seizures, feeding problems, visual impairment, and orthopedic complications. No HNRNPH2-specific population newborn-screening program, vaccine, or preventive drug was identified. (kreienkamp2022variantspecificeffectsdefine pages 5-6, bain2021detailedclinicaland pages 2-4, bain2021detailedclinicaland pages 6-8, bain2021detailedclinicaland pages 8-10)

## 14. Other species and natural disease

The demonstrated naturally occurring clinical disorder is **human**. Mouse Hnrnph2 is an experimentally studied ortholog; the 2023 report states that the human and mouse proteins are **99% identical**, with a conserved relevant nuclear-localization sequence. That supports comparative modeling but **does not demonstrate** spontaneous disease in laboratory mice, companion animals, livestock, or wildlife. No verified veterinary breed association, natural nonhuman disease series, cross-species transmissibility, or zoonotic potential exists for this inherited disorder. Specific **NCBITaxon**, breed, and nonhuman gene identifiers were not independently looked up and are omitted. (korff2023amurinemodel pages 4-5, korff2023amurinemodel pages 1-2)

## 15. Model organisms and research applications

The best-characterized **in-vivo genetic models** are mouse **R206W and P209L knock-ins** and two independent **Hnrnph2 knockouts**. Knock-ins reproduce selected human-relevant findings—small size, craniofacial differences, impaired motor and cognitive tests, audiogenic-seizure susceptibility, and reduced survival of some hemizygous males. In the 2023 study, **fewer than 15% of P209L hemizygous male mice survived to eight weeks**; this is a *mouse-genotype-specific result and must not be projected onto affected human males*. Knockouts were substantially less affected and upregulated Hnrnph1. Cultured mutant cortical neurons showed reduced dendritic branching/length, while cell-transfection systems demonstrated altered nuclear import. Human patient fibroblasts and induced-pluripotent-stem-cell-derived neurons provide complementary RNA-processing and therapeutic-target models. (korff2023amurinemodel pages 4-5, korff2023amurinemodel pages 6-8, korff2023amurinemodel pages 1-2, kreienkamp2022variantspecificeffectsdefine pages 9-11, korff2026preclinicalevaluationof pages 22-25)

These systems are useful for testing variant-specific localization, RNA splicing, HNRNPH1 compensation, neural-development phenotypes, and research ASOs. Limitations include species- and sex-specific dosage, the greater severity of particular mouse alleles, cultured cells’ incomplete representation of human brain development, and unresolved translation of seizure or molecular rescue to lasting patient benefit. No well-validated naturally affected nonhuman strain, zebrafish/fly model recapitulation, or clinical organoid biomarker was established by the verified primary evidence assembled here. (korff2023amurinemodel pages 1-2, korff2023amurinemodel pages 6-8, korff2026preclinicalevaluationof pages 1-4)

### Primary-source quotations, dates, and links

- **Discovery—Bain et al., *American Journal of Human Genetics*, 1 September 2016:** “Via whole-exome sequencing, we identified six females from independent families with a common neurodevelopmental phenotype.” [DOI:10.1016/j.ajhg.2016.06.028](https://doi.org/10.1016/j.ajhg.2016.06.028). The paper’s original speculation about male nonviability was superseded by subsequent male cases. (bain2016variantsinhnrnph2 pages 1-2, kreienkamp2022variantspecificeffectsdefine pages 1-2)
- **Clinical cohort—Bain et al., *Neurology: Genetics*, February 2021:** “We expand our clinical characterization of HNRNPH2-related disorders to include 33 individuals, aged 2–38 years.” [DOI:10.1212/NXG.0000000000000551](https://doi.org/10.1212/NXG.0000000000000551). (bain2021detailedclinicaland pages 1-2)
- **Male alleles—Kreienkamp et al., *Human Genetics*, online December 2021; volume dated 2022:** “We present eight male individuals, including a pair of monozygotic twins.” [DOI:10.1007/s00439-021-02412-x](https://doi.org/10.1007/s00439-021-02412-x). (kreienkamp2022variantspecificeffectsdefine pages 1-2)
- **Mouse mechanism—Korff et al., *Journal of Clinical Investigation*, 17 July 2023:** “KO mice had upregulated expression of Hnrnph1, a paralog of Hnrnph2, whereas knockin mice failed to upregulate Hnrnph1.” [DOI:10.1172/JCI160309](https://doi.org/10.1172/JCI160309). (korff2023amurinemodel pages 1-2)
- **Longitudinal assessment—Davis et al., online 7 August 2023, *Advances in Neurodevelopmental Disorders* 2024;8:445–456:** “There was no significant change in PEDI-CAT scores over 3 years,” subject to very small later follow-up samples. [DOI:10.1007/s41252-023-00346-1](https://doi.org/10.1007/s41252-023-00346-1). (davis2024aprospectivelongitudinal pages 1-2)
- **Rett-like survey—Gonzalez et al., *Genes*, May 2023:** the abstract reports that “12 individuals could meet the diagnostic clinical criteria for atypical RTT Syndrome,” a statement requiring the regression caveat discussed above. [DOI:10.3390/genes14061154](https://doi.org/10.3390/genes14061154). (gonzalez2023rettlikephenotypesin pages 4-6, gonzalez2023rettlikephenotypesin pages 6-7)
- **Therapeutic update—Korff et al., preprint posted 5 November 2025; subsequent *Science Translational Medicine* publication listed April 2026:** the preprint states, “These findings provide preclinical proof of concept for HNRNPH2 ASO therapy.” [Preprint DOI:10.1101/2025.11.04.686541](https://doi.org/10.1101/2025.11.04.686541); [publication DOI:10.1126/scitranslmed.adx3491](https://doi.org/10.1126/scitranslmed.adx3491). The supplied accessible full-text extract is labeled **preprint**, so detailed statements above are characterized as preclinical rather than confirmed patient outcomes. (korff2026preclinicalevaluationof pages 1-4)

**Identifier and evidence limitations.** The accessible records supplied reliable DOIs and publication metadata but did not independently verify article **PMIDs**, exact disease-specific Orphanet/ICD codes, HGNC numerical identifier, or exact labels/IDs for additional HP, GO, CL, UBERON, CHEBI, and NCIT terms. Rather than supply possibly wrong knowledge-base CURIEs or PMID numbers, this report cites the verified original articles by persistent DOI and the retrieved evidence identifiers. No established disease-specific chemical exposure or therapeutic molecule warrants a CHEBI annotation from these sources. (bain2016variantsinhnrnph2 pages 1-2, bain2021detailedclinicaland pages 2-4, korff2023amurinemodel pages 1-2, NCT03492060 chunk 1)

References

1. (bain2016variantsinhnrnph2 pages 1-2): Jennifer M. Bain, Megan T. Cho, Aida Telegrafi, Ashley Wilson, Susan Brooks, Christina Botti, Gordon Gowans, Leigh Anne Autullo, Vidya Krishnamurthy, Marcia C. Willing, Tomi L. Toler, Bruria Ben-Zev, Orly Elpeleg, Yufeng Shen, Kyle Retterer, Kristin G. Monaghan, and Wendy K. Chung. Variants in hnrnph2 on the x chromosome are associated with a neurodevelopmental disorder in females. American journal of human genetics, 99 3:728-734, Sep 2016. URL: https://doi.org/10.1016/j.ajhg.2016.06.028, doi:10.1016/j.ajhg.2016.06.028. This article has 96 citations and is from a highest quality peer-reviewed journal.

2. (kreienkamp2022variantspecificeffectsdefine pages 1-2): Hans-Jürgen Kreienkamp, Matias Wagner, Heike Weigand, Allyn McConkie-Rossell, Marie McDonald, Boris Keren, Cyril Mignot, Julie Gauthier, Jean-François Soucy, Jacques L. Michaud, Meghan Dumas, Rosemarie Smith, Ulrike Löbel, Maja Hempel, Christian Kubisch, Jonas Denecke, Philippe M. Campeau, Jennifer M. Bain, and Davor Lessel. Variant-specific effects define the phenotypic spectrum of hnrnph2-associated neurodevelopmental disorders in males. Human Genetics, 141:257-272, Dec 2021. URL: https://doi.org/10.1007/s00439-021-02412-x, doi:10.1007/s00439-021-02412-x. This article has 33 citations and is from a peer-reviewed journal.

3. (bain2021detailedclinicaland pages 1-2): Jennifer M. Bain, Olivia Thornburg, Cheryl Pan, Donnielle Rome-Martin, Lia Boyle, Xiao Fan, Orrin Devinsky, Richard Frye, Silke Hamp, Cynthia G. Keator, Nicole M. LaMarca, Alexis B.R. Maddocks, Marcos Madruga-Garrido, Karen Y. Niederhoffer, Francesca Novara, Angela Peron, Elizabeth Poole-Di Salvo, Rachel Salazar, Steven A. Skinner, Gabriela Soares, Sylvie Goldman, and Wendy K. Chung. Detailed clinical and psychological phenotype of the x-linked <i>hnrnph2</i> -related neurodevelopmental disorder. Neurology Genetics, Feb 2021. URL: https://doi.org/10.1212/nxg.0000000000000551, doi:10.1212/nxg.0000000000000551. This article has 42 citations.

4. (kreienkamp2022variantspecificeffectsdefine pages 4-5): Hans-Jürgen Kreienkamp, Matias Wagner, Heike Weigand, Allyn McConkie-Rossell, Marie McDonald, Boris Keren, Cyril Mignot, Julie Gauthier, Jean-François Soucy, Jacques L. Michaud, Meghan Dumas, Rosemarie Smith, Ulrike Löbel, Maja Hempel, Christian Kubisch, Jonas Denecke, Philippe M. Campeau, Jennifer M. Bain, and Davor Lessel. Variant-specific effects define the phenotypic spectrum of hnrnph2-associated neurodevelopmental disorders in males. Human Genetics, 141:257-272, Dec 2021. URL: https://doi.org/10.1007/s00439-021-02412-x, doi:10.1007/s00439-021-02412-x. This article has 33 citations and is from a peer-reviewed journal.

5. (gonzalez2023rettlikephenotypesin pages 4-6): Joseph Nicho Gonzalez, Sylvie Goldman, Melissa T. Carter, and Jennifer M. Bain. Rett-like phenotypes in hnrnph2-related neurodevelopmental disorder. Genes, 14:1154, May 2023. URL: https://doi.org/10.3390/genes14061154, doi:10.3390/genes14061154. This article has 5 citations.

6. (davis2024aprospectivelongitudinal pages 1-2): Thomas J. Davis, Rachel Salazar, Sarah Beenders, Amelia Boehme, Nicole M. LaMarca, and Jennifer M. Bain. A prospective, longitudinal study of caregiver-reported adaptive skills and function of individuals with hnrnph2-related neurodevelopmental disorder. Advances in Neurodevelopmental Disorders, 8:445-456, Aug 2023. URL: https://doi.org/10.1007/s41252-023-00346-1, doi:10.1007/s41252-023-00346-1. This article has 4 citations and is from a peer-reviewed journal.

7. (bain2021detailedclinicaland pages 2-4): Jennifer M. Bain, Olivia Thornburg, Cheryl Pan, Donnielle Rome-Martin, Lia Boyle, Xiao Fan, Orrin Devinsky, Richard Frye, Silke Hamp, Cynthia G. Keator, Nicole M. LaMarca, Alexis B.R. Maddocks, Marcos Madruga-Garrido, Karen Y. Niederhoffer, Francesca Novara, Angela Peron, Elizabeth Poole-Di Salvo, Rachel Salazar, Steven A. Skinner, Gabriela Soares, Sylvie Goldman, and Wendy K. Chung. Detailed clinical and psychological phenotype of the x-linked <i>hnrnph2</i> -related neurodevelopmental disorder. Neurology Genetics, Feb 2021. URL: https://doi.org/10.1212/nxg.0000000000000551, doi:10.1212/nxg.0000000000000551. This article has 42 citations.

8. (NCT03492060 chunk 1):  Longitudinal Study of Neurogenetic Disorders. Columbia University. 2018. ClinicalTrials.gov Identifier: NCT03492060

9. (OpenTargets Search: intellectual disability-HNRNPH2): Open Targets Query (intellectual disability-HNRNPH2, 5 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

10. (kreienkamp2022variantspecificeffectsdefine pages 5-6): Hans-Jürgen Kreienkamp, Matias Wagner, Heike Weigand, Allyn McConkie-Rossell, Marie McDonald, Boris Keren, Cyril Mignot, Julie Gauthier, Jean-François Soucy, Jacques L. Michaud, Meghan Dumas, Rosemarie Smith, Ulrike Löbel, Maja Hempel, Christian Kubisch, Jonas Denecke, Philippe M. Campeau, Jennifer M. Bain, and Davor Lessel. Variant-specific effects define the phenotypic spectrum of hnrnph2-associated neurodevelopmental disorders in males. Human Genetics, 141:257-272, Dec 2021. URL: https://doi.org/10.1007/s00439-021-02412-x, doi:10.1007/s00439-021-02412-x. This article has 33 citations and is from a peer-reviewed journal.

11. (bain2021detailedclinicaland pages 6-8): Jennifer M. Bain, Olivia Thornburg, Cheryl Pan, Donnielle Rome-Martin, Lia Boyle, Xiao Fan, Orrin Devinsky, Richard Frye, Silke Hamp, Cynthia G. Keator, Nicole M. LaMarca, Alexis B.R. Maddocks, Marcos Madruga-Garrido, Karen Y. Niederhoffer, Francesca Novara, Angela Peron, Elizabeth Poole-Di Salvo, Rachel Salazar, Steven A. Skinner, Gabriela Soares, Sylvie Goldman, and Wendy K. Chung. Detailed clinical and psychological phenotype of the x-linked <i>hnrnph2</i> -related neurodevelopmental disorder. Neurology Genetics, Feb 2021. URL: https://doi.org/10.1212/nxg.0000000000000551, doi:10.1212/nxg.0000000000000551. This article has 42 citations.

12. (korff2023amurinemodel pages 1-2): Ane Korff, Xiaojing Yang, Kevin O’Donovan, Abner Gonzalez, Brett J.W. Teubner, Haruko Nakamura, James Messing, Fen Yang, Alexandre F. Carisey, Yong-Dong Wang, Tushar Patni, Heather Sheppard, Stanislav S. Zakharenko, Yuh Min Chook, J. Paul Taylor, and Hong Joo Kim. A murine model of hnrnph2-related neurodevelopmental disorder reveals a mechanism for genetic compensation by hnrnph1. The Journal of Clinical Investigation, Jul 2023. URL: https://doi.org/10.1172/jci160309, doi:10.1172/jci160309. This article has 28 citations.

13. (korff2026preclinicalevaluationof pages 1-4): Ane Korff, Xiaojing Yang, Ozan Ozdemir, Ananya Samanta, Yong-Dong Wang, Tushar Patni, Alfonso J. Lavado, Anoop Murthy Kavirayani, Joseph Ochaba, Berit Powers, C. Frank Bennett, Hong Joo Kim, and J. Paul Taylor. Preclinical evaluation of antisense oligonucleotide therapy in a mouse model of <i>hnrnph2</i> -related neurodevelopmental disorder. Science Translational Medicine, 18:eadx3491, Apr 2026. URL: https://doi.org/10.1126/scitranslmed.adx3491, doi:10.1126/scitranslmed.adx3491. This article has 4 citations and is from a highest quality peer-reviewed journal.

14. (bain2021detailedclinicaland pages 8-10): Jennifer M. Bain, Olivia Thornburg, Cheryl Pan, Donnielle Rome-Martin, Lia Boyle, Xiao Fan, Orrin Devinsky, Richard Frye, Silke Hamp, Cynthia G. Keator, Nicole M. LaMarca, Alexis B.R. Maddocks, Marcos Madruga-Garrido, Karen Y. Niederhoffer, Francesca Novara, Angela Peron, Elizabeth Poole-Di Salvo, Rachel Salazar, Steven A. Skinner, Gabriela Soares, Sylvie Goldman, and Wendy K. Chung. Detailed clinical and psychological phenotype of the x-linked <i>hnrnph2</i> -related neurodevelopmental disorder. Neurology Genetics, Feb 2021. URL: https://doi.org/10.1212/nxg.0000000000000551, doi:10.1212/nxg.0000000000000551. This article has 42 citations.

15. (gonzalez2023rettlikephenotypesin pages 6-7): Joseph Nicho Gonzalez, Sylvie Goldman, Melissa T. Carter, and Jennifer M. Bain. Rett-like phenotypes in hnrnph2-related neurodevelopmental disorder. Genes, 14:1154, May 2023. URL: https://doi.org/10.3390/genes14061154, doi:10.3390/genes14061154. This article has 5 citations.

16. (kreienkamp2022variantspecificeffectsdefine pages 9-11): Hans-Jürgen Kreienkamp, Matias Wagner, Heike Weigand, Allyn McConkie-Rossell, Marie McDonald, Boris Keren, Cyril Mignot, Julie Gauthier, Jean-François Soucy, Jacques L. Michaud, Meghan Dumas, Rosemarie Smith, Ulrike Löbel, Maja Hempel, Christian Kubisch, Jonas Denecke, Philippe M. Campeau, Jennifer M. Bain, and Davor Lessel. Variant-specific effects define the phenotypic spectrum of hnrnph2-associated neurodevelopmental disorders in males. Human Genetics, 141:257-272, Dec 2021. URL: https://doi.org/10.1007/s00439-021-02412-x, doi:10.1007/s00439-021-02412-x. This article has 33 citations and is from a peer-reviewed journal.

17. (bain2021detailedclinicaland pages 5-6): Jennifer M. Bain, Olivia Thornburg, Cheryl Pan, Donnielle Rome-Martin, Lia Boyle, Xiao Fan, Orrin Devinsky, Richard Frye, Silke Hamp, Cynthia G. Keator, Nicole M. LaMarca, Alexis B.R. Maddocks, Marcos Madruga-Garrido, Karen Y. Niederhoffer, Francesca Novara, Angela Peron, Elizabeth Poole-Di Salvo, Rachel Salazar, Steven A. Skinner, Gabriela Soares, Sylvie Goldman, and Wendy K. Chung. Detailed clinical and psychological phenotype of the x-linked <i>hnrnph2</i> -related neurodevelopmental disorder. Neurology Genetics, Feb 2021. URL: https://doi.org/10.1212/nxg.0000000000000551, doi:10.1212/nxg.0000000000000551. This article has 42 citations.

18. (korff2023amurinemodel pages 15-16): Ane Korff, Xiaojing Yang, Kevin O’Donovan, Abner Gonzalez, Brett J.W. Teubner, Haruko Nakamura, James Messing, Fen Yang, Alexandre F. Carisey, Yong-Dong Wang, Tushar Patni, Heather Sheppard, Stanislav S. Zakharenko, Yuh Min Chook, J. Paul Taylor, and Hong Joo Kim. A murine model of hnrnph2-related neurodevelopmental disorder reveals a mechanism for genetic compensation by hnrnph1. The Journal of Clinical Investigation, Jul 2023. URL: https://doi.org/10.1172/jci160309, doi:10.1172/jci160309. This article has 28 citations.

19. (korff2023amurinemodel pages 6-8): Ane Korff, Xiaojing Yang, Kevin O’Donovan, Abner Gonzalez, Brett J.W. Teubner, Haruko Nakamura, James Messing, Fen Yang, Alexandre F. Carisey, Yong-Dong Wang, Tushar Patni, Heather Sheppard, Stanislav S. Zakharenko, Yuh Min Chook, J. Paul Taylor, and Hong Joo Kim. A murine model of hnrnph2-related neurodevelopmental disorder reveals a mechanism for genetic compensation by hnrnph1. The Journal of Clinical Investigation, Jul 2023. URL: https://doi.org/10.1172/jci160309, doi:10.1172/jci160309. This article has 28 citations.

20. (korff2023amurinemodela pages 23-26): Ane Korff, Xiaojing Yang, Kevin O’Donovan, Abner Gonzalez, Brett J. W. Teubner, Haruko Nakamura, James Messing, Fen Yang, Alex Carisey, Yong-Dong Wang, Tushar Patni, Heather Tillman, Stanislav S. Zakharenko, Yuh Min Chook, J. Paul Taylor, and Hong Joo Kim. A murine model of hnrnph2-related neurodevelopmental disorder recapitulates clinical features of human disease and reveals a mechanism for genetic compensation of hnrnph2. bioRxiv, Mar 2023. URL: https://doi.org/10.1101/2022.03.17.484791, doi:10.1101/2022.03.17.484791. This article has 2 citations.

21. (korff2026preclinicalevaluationof pages 22-25): Ane Korff, Xiaojing Yang, Ozan Ozdemir, Ananya Samanta, Yong-Dong Wang, Tushar Patni, Alfonso J. Lavado, Anoop Murthy Kavirayani, Joseph Ochaba, Berit Powers, C. Frank Bennett, Hong Joo Kim, and J. Paul Taylor. Preclinical evaluation of antisense oligonucleotide therapy in a mouse model of <i>hnrnph2</i> -related neurodevelopmental disorder. Science Translational Medicine, 18:eadx3491, Apr 2026. URL: https://doi.org/10.1126/scitranslmed.adx3491, doi:10.1126/scitranslmed.adx3491. This article has 4 citations and is from a highest quality peer-reviewed journal.

22. (bain2021detailedclinicaland media e916b6ab): Jennifer M. Bain, Olivia Thornburg, Cheryl Pan, Donnielle Rome-Martin, Lia Boyle, Xiao Fan, Orrin Devinsky, Richard Frye, Silke Hamp, Cynthia G. Keator, Nicole M. LaMarca, Alexis B.R. Maddocks, Marcos Madruga-Garrido, Karen Y. Niederhoffer, Francesca Novara, Angela Peron, Elizabeth Poole-Di Salvo, Rachel Salazar, Steven A. Skinner, Gabriela Soares, Sylvie Goldman, and Wendy K. Chung. Detailed clinical and psychological phenotype of the x-linked <i>hnrnph2</i> -related neurodevelopmental disorder. Neurology Genetics, Feb 2021. URL: https://doi.org/10.1212/nxg.0000000000000551, doi:10.1212/nxg.0000000000000551. This article has 42 citations.

23. (gonzalez2023rettlikephenotypesin pages 3-4): Joseph Nicho Gonzalez, Sylvie Goldman, Melissa T. Carter, and Jennifer M. Bain. Rett-like phenotypes in hnrnph2-related neurodevelopmental disorder. Genes, 14:1154, May 2023. URL: https://doi.org/10.3390/genes14061154, doi:10.3390/genes14061154. This article has 5 citations.

24. (NCT01238250 chunk 1):  Online Study of People Who Have Genetic Changes and Features of Autism: Simons Searchlight. Simons Searchlight. 2010. ClinicalTrials.gov Identifier: NCT01238250

25. (korff2026preclinicalevaluationof pages 29-32): Ane Korff, Xiaojing Yang, Ozan Ozdemir, Ananya Samanta, Yong-Dong Wang, Tushar Patni, Alfonso J. Lavado, Anoop Murthy Kavirayani, Joseph Ochaba, Berit Powers, C. Frank Bennett, Hong Joo Kim, and J. Paul Taylor. Preclinical evaluation of antisense oligonucleotide therapy in a mouse model of <i>hnrnph2</i> -related neurodevelopmental disorder. Science Translational Medicine, 18:eadx3491, Apr 2026. URL: https://doi.org/10.1126/scitranslmed.adx3491, doi:10.1126/scitranslmed.adx3491. This article has 4 citations and is from a highest quality peer-reviewed journal.

26. (korff2023amurinemodel pages 4-5): Ane Korff, Xiaojing Yang, Kevin O’Donovan, Abner Gonzalez, Brett J.W. Teubner, Haruko Nakamura, James Messing, Fen Yang, Alexandre F. Carisey, Yong-Dong Wang, Tushar Patni, Heather Sheppard, Stanislav S. Zakharenko, Yuh Min Chook, J. Paul Taylor, and Hong Joo Kim. A murine model of hnrnph2-related neurodevelopmental disorder reveals a mechanism for genetic compensation by hnrnph1. The Journal of Clinical Investigation, Jul 2023. URL: https://doi.org/10.1172/jci160309, doi:10.1172/jci160309. This article has 28 citations.

## Artifacts

- [Edison artifact artifact-00](HNRNPH2-Related_Neurodevelopmental_Disorder-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000023 Figure 3 from the document shows remarkable brain MRIs. Panels A and C (sagittal T1-weighted images) show the vertical configuratio](HNRNPH2-Related_Neurodevelopmental_Disorder-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 3 |
| References weighed for topical relevance | 10 |
| On topic | 5 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.ajhg.2016.06.028` (7 mentions) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1016/j.ajhg.2016.06.028`: "Via whole-exome sequencing, we identified six females from independent families with a common neurodevelopmental phenotype."
  - Reference did not resolve, so the quote could not be checked
- `DOI:10.1212/NXG.0000000000000551`: "We expand our clinical characterization of HNRNPH2-related disorders to include 33 individuals, aged 2–38 years."
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1172/JCI160309`: "KO mice had upregulated expression of Hnrnph1, a paralog of Hnrnph2, whereas knockin mice failed to upregulate Hnrnph1."
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 2 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.