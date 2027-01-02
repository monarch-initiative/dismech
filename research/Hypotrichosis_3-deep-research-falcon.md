---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-31T15:32:46.691793'
end_time: '2026-12-31T15:38:13.807642'
duration_seconds: 327.12
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypotrichosis 3
  mondo_id: MONDO:0013514
  category: Mendelian
  causal_genes: KRT74
  omim_id: OMIM:613981
  synonyms: HTSS2; HYPT3; KRT74 hypotrichosis; hypotrichosis caused by mutation in
    KRT74; hypotrichosis simplex of the scalp 2; hypotrichosis type 3
provider_config:
  trajectory_id: 5a433442-0324-437b-8e3b-2a1112fd2f36
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 5a433442-0324-437b-8e3b-2a1112fd2f36
trajectory_id: 5a433442-0324-437b-8e3b-2a1112fd2f36
answer_status: successful
citation_count: 19
reference_validation:
  total_references: 8
  verified: 8
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 0
  quotes_valid: 0
  quotes_not_checkable: 3
  relevance_assessed: 8
  on_topic: 1
  validator_version: 0.8.0
term_validation:
  total_terms: 4
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 2
  not_configured: 2
  not_configured_terms:
  - OMIM:613981
  - OAR3:133
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Hypotrichosis_3-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Hypotrichosis_3-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: "## Context ID: pqac-00000042 Figure 3 panels A\u2013F show the localization\
    \ of wild-type (Wt) versus p.Asn148Lys mutant (Mut) K74 keratin intermediate filaments\
    \ in c"
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypotrichosis 3
- **MONDO ID:** MONDO:0013514 (if available)
- **Causal gene(s):** KRT74
- **OMIM:** OMIM:613981
- **Synonyms:** HTSS2; HYPT3; KRT74 hypotrichosis; hypotrichosis caused by mutation in KRT74; hypotrichosis simplex of the scalp 2; hypotrichosis type 3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypotrichosis 3** covering all of the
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

# Hypotrichosis 3: disease-characteristics research report

**Disease identity and scope.** Hypotrichosis 3, designated here **MONDO:0013514 (hypotrichosis 3)** and **OMIM:613981**, is the rare, predominantly scalp-limited, autosomal-dominant hair disorder associated with **KRT74**, which encodes keratin 74. The defining molecular report describes congenital woolly, slow-growing scalp hair in a Pakistani family with heterozygous KRT74 p.Asn148Lys. “Hypotrichosis” in the disease name should not be interpreted as universal scalp baldness: affected members of that family had *normal hair density*. This report concerns that dominant phenotype, not similarly named **CDSN-related hypotrichosis simplex of the scalp 1** or the distinct recessive KRT74 hair-and-nail disorder. (shimomura2010autosomaldominantwoollyhair pages 1-3, rayinda2023familialhypotrichosissimplex pages 1-2, raykova2014autosomalrecessivetransmission pages 4-5)

**Evidence convention.** “Observed” below means reported in an affected human family; “experimental” denotes cultured-cell or animal measurements; “inferred” identifies a proposed step not directly established in affected human follicles. The principal human and cell-functional study was published online **25 March 2010** and in print **9 April 2010**: [Shimomura et al., *American Journal of Human Genetics*, DOI:10.1016/j.ajhg.2010.02.025](https://doi.org/10.1016/j.ajhg.2010.02.025). Recent studies inform interpretation but do not replace this disease-specific primary evidence. (shimomura2010autosomaldominantwoollyhair pages 1-3, shimomura2010autosomaldominantwoollyhair pages 5-6)

The following table separates the disease-causing human allele from an allelic recessive disorder and a sheep wool trait. (shimomura2010autosomaldominantwoollyhair pages 1-3, raykova2014autosomalrecessivetransmission pages 2-4, liang2024twomutationsat pages 1-2)

| Evidence class/date | Genotype/system | Observed finding | Interpretation/boundary |
|---|---|---|---|
| Human family, 2010 | Pakistani autosomal-dominant kindred; heterozygous **KRT74 c.444C>G (p.Asn148Lys)** | Congenital diffuse woolly scalp hair that was coarse, dry, lusterless, tightly curled, slow-growing, and limited to a few inches despite normal density; eyebrows, eyelashes, beard, nails, teeth, and sweating were normal. The variant cosegregated with disease and was absent from 200 population-matched controls. (shimomura2010autosomaldominantwoollyhair pages 1-3, shimomura2010autosomaldominantwoollyhair pages 3-5) | Foundational evidence for KRT74-related hypotrichosis 3/autosomal-dominant woolly hair; evidence derives from one reported family, so penetrance and population-level frequency remain uncertain. |
| Cell-functional study, 2010 | Wild-type or p.Asn148Lys K74 expressed in PtK2 and MCF-10A epithelial cells | Wild-type K74 formed cytoplasmic keratin-filament networks with endogenous K18 or K14; mutant K74 accumulated around the nucleus with collapsed/aggregated endogenous filaments. (shimomura2010autosomaldominantwoollyhair pages 3-5, shimomura2010autosomaldominantwoollyhair media a2f43072) | Supports a **dominant-negative** intermediate-filament defect, but this was an ectopic cultured-cell assay rather than direct demonstration in an affected human follicle in vivo. |
| Human family, 2014 | Consanguineous Pakistani family; homozygous **KRT74 c.821T>C (p.Phe274Ser)** | Four affected siblings had congenital sparse, brittle scalp/eyebrow/eyelash hair plus spoon-shaped dystrophic nails, distal onycholysis, and mild micronychia. Historical EVS frequency was approximately **0.0002** (2/13,006 alleles), with no homozygotes reported. (raykova2014autosomalrecessivetransmission pages 1-2, raykova2014autosomalrecessivetransmission pages 2-4) | Autosomal-recessive pure hair-and-nail ectodermal dysplasia—an allelic but **distinct disease**, not dominant hypotrichosis 3. Loss of KRT74 staining supported loss of function. (raykova2014autosomalrecessivetransmission pages 4-5) |
| Comparative/functional sheep study, 2024 | Ovine **KRT74 p.His123Asn** (H123N; OAR3:133,486,008) | The fine-wool-associated allele was strongly enriched in fine/semi-fine sheep; cellular and ovine-skin studies linked it to increased KRT74 networks, enlarged Huxley-layer cells, a thicker Huxley layer, and finer fibers. (liang2024twomutationsat pages 1-2, liang2024twomutationsat pages 6-9, liang2024twomutationsat pages 9-10) | Strengthens comparative evidence that KRT74-dependent Huxley-layer architecture shapes fibers, but this is a livestock trait allele—not a human hypotrichosis allele or therapeutic model. |


*Table: Key human, cellular, and comparative evidence for KRT74-associated hair phenotypes, with explicit separation of dominant hypotrichosis 3 from recessive hair-and-nail disease and ovine wool biology.*

## 1. Disease information

**Definition and identifiers.** This is a Mendelian disorder of hair texture and attainable scalp-hair length. The identifiers supplied for the requested entity are MONDO:0013514 (hypotrichosis 3) and OMIM:613981; the causal-gene article also describes the presentation as *autosomal-dominant woolly hair* and uses OMIM **194300** for that clinical phenotype. “Hypotrichosis simplex of the scalp 2,” “HTSS2,” “HYPT3,” “KRT74-related hypotrichosis,” and “hypotrichosis type 3” are useful search synonyms, but a synonym alone does not establish that an individual has the KRT74 genotype. The available primary evidence is **family-level research**, not individual electronic-health-record data or a population registry. A disease-specific Orphanet, ICD-10/ICD-11 or MeSH identifier was not verified; the MeSH term *hypotrichosis simplex* appearing in an unrelated trial record is broader than this molecularly specified disease. (shimomura2010autosomaldominantwoollyhair pages 1-3, raykova2014autosomalrecessivetransmission pages 4-5, NCT03492866 chunk 1)

## 2. Etiology, risk, protection and gene–environment interaction

**Established cause and genetic risk.** The original dominant family carried germline **KRT74 c.444C>G, p.Asn148Lys**, a missense substitution in the protein’s highly conserved helix-initiation motif. It cosegregated with affected relatives and was absent from **200 population-matched controls, or 400 control chromosomes**. This is case-control and functional support for pathogenicity, *not* a modern gnomAD allele-frequency estimate or a retrieved ClinVar/ClinGen classification. A parent carrying a confirmed dominant disease-associated allele establishes a family-history risk; recurrence counseling should be based on the actual familial variant and phenotype. No disease-specific susceptibility loci, protective alleles, modifier genes or validated environmental risk/protective factors were established in the retrieved human literature. (shimomura2010autosomaldominantwoollyhair pages 1-3, shimomura2010autosomaldominantwoollyhair pages 3-5)

**Important allelic distinction.** Homozygous KRT74 **c.821T>C, p.Phe274Ser** instead segregated with *autosomal-recessive pure hair-and-nail ectodermal dysplasia* in four affected siblings of another consanguineous Pakistani family. Its reported historical Exome Variant Server frequency was approximately **0.0002 (2/13,006 alleles)**; this figure refers to **p.Phe274Ser, not p.Asn148Lys**, and should not be reused as its current gnomAD frequency. The unaffected heterozygous relatives in that family support variant-dependent differences between recessive and dominant KRT74 phenotypes. (raykova2014autosomalrecessivetransmission pages 1-2, raykova2014autosomalrecessivetransmission pages 2-4)

**Environment.** No toxicant, dietary deficiency, infection, smoking exposure, occupational exposure or reproducible gene–environment interaction has been shown to *cause* this congenital KRT74 condition. Gentle handling may reduce additional breakage of fragile hair, but is not genetic primary prevention. A 2025 report of an acquired autoimmune alopecia in a KRT74-variant carrier raises questions about additional modifiers; its unaffected carrier relatives do not identify an environmental trigger or establish a mechanism for hypotrichosis 3. (so2025paediatrichypotrichosisa pages 8-9, tan2025casereporta pages 2-3)

## 3. Phenotypes

In the **2010 dominant family**, multiple affected relatives showed the phenotype **from birth**. Clinical signs were diffuse, tightly curled/woolly scalp hair described as coarse, dry and lusterless, with **normal scalp-hair density**, slow growth and a maximum length of only **a few inches**. Hair microscopy demonstrated dystrophic anagen hairs, shaft twisting, knots and tapered distal ends. Eyebrows, eyelashes and beard hair appeared normal; teeth, nails and sweating were normal, and palmoplantar hyperkeratosis and keratosis pilaris were absent. The paper does **not** report a denominator permitting defensible per-feature percentages across all affected people with KRT74-related disease. (shimomura2010autosomaldominantwoollyhair pages 1-3)

**Age, severity and course.** The original presentation was congenital, persistent and conspicuous in texture/length, without documented systemic impairment. Available observations do not establish standardized mild/moderate/severe grades, a characteristic progression rate, remission, life-stage transitions or incidence of severe alopecia for this genotype. For database capture, record congenital woolly/tightly curled scalp hair; restricted hair length/slow growth; and microscopic shaft abnormalities as **qualitative observed findings**. Record *normal density*, normal nails and preserved non-scalp hair as observations in this family, not universal exclusion criteria. Do not transfer eyebrow/eyelash loss and nail dystrophy from the recessive p.Phe274Ser family into this dominant disease. Psychosocial concern from visible hair differences is plausible and general pediatric-hypotrichosis literature recommends addressing it, but no KRT74-specific EQ-5D, SF-36 or phenotype-specific quality-of-life score was found. (shimomura2010autosomaldominantwoollyhair pages 1-3, raykova2014autosomalrecessivetransmission pages 1-2, so2025paediatrichypotrichosisa pages 8-9)

**Ontology annotation.** The requested disease identifier is MONDO:0013514 (hypotrichosis 3), as provided in the question. Appropriate *concepts* to map in a separately verified ontology lookup are woolly hair, abnormal hair-shaft morphology and short scalp hair; **no HP identifier/label pair was verified**, so numerical HP CURIEs and phenotype frequencies are intentionally not fabricated. (shimomura2010autosomaldominantwoollyhair pages 1-3)

## 4. Genetic and molecular information

**Gene and protein.** KRT74 is a chromosome-12 type-II epithelial keratin gene; the original linkage interval was **12q12–q14.1**, within the type-II keratin cluster containing KRT71–KRT74. K74 is expressed in the **Huxley layer of the follicular inner root sheath**. The original paper identifies KRT74’s gene OMIM entry as **608248**, distinct from disease OMIM:613981. The genomic association resource retrieved KRT74 as **ENSG00000170484** but supplied no variant-level evidence; no HGNC identifier/official ontology label was independently checked for CURIE annotation. (shimomura2010autosomaldominantwoollyhair pages 1-3, shimomura2010autosomaldominantwoollyhair pages 5-6, OpenTargets Search: hypotrichosis-KRT74)

**Variant classes and interpretation.** The disease-defining allele **p.Asn148Lys** is heterozygous, germline/inherited in a dominant pedigree and missense; perinuclear collapse of filaments after mutant expression supports a **probable dominant-negative** action rather than an experimentally proven complete loss of protein in patient follicles. The *different*, homozygous recessive **p.Phe274Ser** is a coil-1B missense allele with absent K74 immunostaining in one affected patient’s follicle, suggesting loss of protein expression. A **2025** single-patient report described heterozygous **c.59C>A, p.Ser20Ter** in alopecia totalis, but his mother and brother carried it **without alopecia**; an in-silico “disease-causing” prediction does not establish it as an additional causative allele for the 2010 congenital phenotype. Current ClinVar/ACMG classifications, present-day gnomAD frequencies, copy-number changes, somatic involvement and confirmed modifier variants were not verified. (shimomura2010autosomaldominantwoollyhair pages 3-5, raykova2014autosomalrecessivetransmission pages 2-4, tan2025casereporta pages 2-3)

**Unestablished molecular categories.** No disease-specific methylation/histone alteration, large chromosomal rearrangement, enzyme deficiency, metabolic signature, pharmacogenomic marker, or validated susceptibility GWAS locus was identified. Coexpression of K74 with LPAR6 is **not** evidence that KRT74 itself is a lysophosphatidic-acid receptor or that a particular signaling cascade is mutated in these patients. (shimomura2010autosomaldominantwoollyhair pages 3-5)

## 5. Environmental information

The established lesion is inherited keratin dysfunction. The source studies do not identify a causative pollutant, radiation exposure, pathogen, diet or lifestyle factor, and the condition is **not infectious or zoonotically transmitted**. Hair care can alter *secondary mechanical damage* and appearance without changing the germline lesion. No specific CHEBI chemical identifier can be assigned to a causal environmental agent on this evidence. (shimomura2010autosomaldominantwoollyhair pages 1-3, so2025paediatrichypotrichosisa pages 8-9)

## 6. Mechanism and pathophysiology

**Ordered causal chain—dominant p.Asn148Lys, with evidentiary boundaries:**

1. **Inherited heterozygous KRT74 c.444C>G leads to p.Asn148Lys** within the conserved keratin helix-initiation motif. **Observed in the human family.** (shimomura2010autosomaldominantwoollyhair pages 1-3, shimomura2010autosomaldominantwoollyhair pages 3-5)
2. **Altered K74 leads to disruption of cytoplasmic keratin intermediate filaments**, with mutant K74 and endogenous keratins redistributed around the nucleus. **Experimentally demonstrated after ectopic expression in PtK2 and MCF-10A cells; not measured directly in affected human Huxley cells.** (shimomura2010autosomaldominantwoollyhair pages 3-5, shimomura2010autosomaldominantwoollyhair media a2f43072)
3. **Filament disruption is inferred to impair mechanical organization of the Huxley layer of the hair-follicle inner root sheath**, where normal human K74 localizes; the inner root sheath supports and molds the growing shaft. **Inference from localization, cell experiments and follicle anatomy.** (shimomura2010autosomaldominantwoollyhair pages 3-5, shimomura2010autosomaldominantwoollyhair pages 5-6, shimomura2010autosomaldominantwoollyhair media a2f43072)
4. **Altered shaft support is inferred to lead to abnormal fiber shape and attainable length**, producing congenital tightly curled, slow-growing, short scalp hair. **The hair phenotype is observed; this intervening physical causal step was not directly demonstrated in the family.** (shimomura2010autosomaldominantwoollyhair pages 1-3, shimomura2010autosomaldominantwoollyhair pages 5-6)
5. **Branch—separate allelic disorder:** homozygous **p.Phe274Ser leads to markedly reduced detectable K74 in affected follicles** and is associated with congenital hair-and-nail dysplasia. **Observed human immunostaining and segregation; impaired dimerization is proposed, not directly proven for that allele.** This branch is *not* the diagnostic causal chain for dominant hypotrichosis 3. (raykova2014autosomalrecessivetransmission pages 2-4, raykova2014autosomalrecessivetransmission pages 4-5)

**Upstream versus downstream.** Keratin sequence and filament architecture are the supported upstream molecular processes; altered follicular shaft molding and hair morphology are downstream. Wild-type K74 colocalized with LPAR6 in Huxley cells, and the authors **hypothesized** a relationship to the LIPH–LPAR6 hair-growth pathway. There is no direct demonstration that Wnt, MAPK, PI3K–AKT, mTOR, Notch or JAK–STAT mediates the original KRT74 phenotype. No disease-specific immune infiltrate, oxidative stress, fibrosis, apoptosis, biochemical deficiency, human transcriptomic/proteomic/metabolomic/lipidomic signature, single-cell atlas, spatial transcriptomic dataset or CRISPR screening result was established in the retrieved primary study. Cultured-cell expression is functional evidence, not patient single-cell profiling. (shimomura2010autosomaldominantwoollyhair pages 3-5, shimomura2010autosomaldominantwoollyhair pages 5-6)

**Visual evidence.** Cropped **Figure 3** from the 2010 paper directly juxtaposes wild-type keratin-filament networks and mutant perinuclear filament collapse; its separate panels show normal human Huxley-layer K74 localization. It supports steps 2 and 3’s *localization premise*, not direct observation of filament collapse in affected patient follicles. (shimomura2010autosomaldominantwoollyhair media a2f43072)

**Ontology concepts for subsequent verification:** keratin intermediate-filament organization/assembly and hair-follicle morphogenesis (GO biological-process concepts); intermediate filament/cytoskeleton (GO cellular-component concepts); Huxley-layer follicular epithelial cells or keratinocytes (CL concepts). The sheep study explicitly names **GO:0005882 (intermediate filament)** in an independent wool-expression analysis; this describes a compartment, **not** a verified disease-specific biological-process annotation. Other GO and CL CURIEs are withheld pending identifier-and-label verification. (shimomura2010autosomaldominantwoollyhair pages 3-5, liang2024twomutationsat pages 1-2)

## 7. Anatomical structures affected

The primary site is the **scalp hair follicle**, particularly its **inner-root-sheath Huxley layer**, with the emerging scalp hair shaft as the visible affected structure. The cytoplasmic keratin-filament network is the implicated subcellular structure. Although KRT74 was also detected in normal human follicular tissue and mouse nail structures, **nail disease was absent in the original dominant family** and is not a necessary manifestation of this entity. The human family provides no evidence of primary cardiovascular, neurologic, endocrine or other internal-organ involvement; assessment for such findings matters chiefly to exclude syndromic woolly-hair diagnoses. Involvement was described as **diffuse across the scalp**, not unilateral. Scalp, hair follicle, Huxley layer and hair shaft are suggested UBERON mapping concepts; specific UBERON and CL CURIEs were not verified and are therefore omitted. (shimomura2010autosomaldominantwoollyhair pages 1-3, shimomura2010autosomaldominantwoollyhair pages 5-6, raykova2014autosomalrecessivetransmission pages 4-5)

## 8. Temporal development

The reported affected family members exhibited characteristic hair **at birth**; hair subsequently grew slowly and stopped at a short length. This supports a chronic congenital course in that family, but it does not demonstrate a uniform progression from childhood to complete baldness. There is no validated disease-stage classification, age-specific hazard, known remission rate or established treatment window for this particular genotype. Importing progression data from CDSN-related scalp hypotrichosis or other hypotrichosis subtypes would be misleading. (shimomura2010autosomaldominantwoollyhair pages 1-3, rayinda2023familialhypotrichosissimplex pages 1-2, NCT03492866 chunk 1)

## 9. Inheritance and population

**Inheritance:** autosomal dominant for the original p.Asn148Lys pedigree; the sequence variant fully cosegregated with the phenotype in the relatives studied, but **population-wide penetrance and expressivity cannot be calculated from one pedigree**. Standard Mendelian counseling gives an affected heterozygous parent a **1-in-2 probability of transmitting that allele per pregnancy**, which is not a measured probability of any particular severity. No anticipation, germline mosaicism, founder effect, protective modifier, overall carrier frequency or population-specific sex ratio was established. Distinct homozygous p.Phe274Ser disease segregated recessively in a consanguineous family; consanguinity in that family must not be described as a requirement for dominant hypotrichosis 3. (shimomura2010autosomaldominantwoollyhair pages 1-3, raykova2014autosomalrecessivetransmission pages 2-4)

**Epidemiology:** the founding molecular report is a Pakistani family, not a prevalence survey. Neither prevalence/incidence per 100,000 nor a reliable ethnic or geographic risk gradient is available from these studies. The **200 controls** tested for p.Asn148Lys are variant-negative comparison individuals, **not** a disease-incidence denominator. The original authors noted that familiar background hair textures could affect visual recognition of unusual woolly hair, a possibility rather than a quantified ancestry effect. (shimomura2010autosomaldominantwoollyhair pages 1-3, shimomura2010autosomaldominantwoollyhair pages 3-5)

## 10. Diagnostics

**Phenotype-first evaluation.** Document congenital versus acquired onset, affected scalp and non-scalp sites, shaft texture, attainable length and family history; examine skin, nails, teeth, sweating and, if otherwise clinically indicated, systemic findings. Inspect scalp and shafts with **trichoscopy and light microscopy**; the actual KRT74 family’s plucked hairs showed dystrophic anagen hairs, twists, knots and tapering. Hair-pull testing can address competing active-shedding or loose-anagen diagnoses, but a specific KRT74 hair-pull threshold has not been validated. Scalp biopsy is generally of **limited routine use** for an otherwise characteristic chronic congenital hypotrichosis and may be reserved for uncertain or acquired/scarring presentations. No KRT74-specific serum, urine, imaging or electrophysiological biomarker is established. (shimomura2010autosomaldominantwoollyhair pages 1-3, so2025paediatrichypotrichosisa pages 1-2)

**Molecular confirmation.** Sequence **KRT74**, assess the allele with variant-interpretation standards, and test available relatives for segregation. A phenotype-appropriate inherited-hair-disorder panel can consider **KRT71, KRT74, CDSN, LIPH and LPAR6**, among other genes selected by clinical findings; exome sequencing is reasonable when phenotype/pedigree or panel results are inconclusive. The founding investigators used linkage followed by **KRT71–KRT74 sequencing**; a 2023 *different-gene* family illustrates exome sequencing plus panel prioritization and Sanger segregation. Whole-genome sequencing can be a follow-up for unresolved cases but has no demonstrated incremental yield specifically for hypotrichosis 3. Routine chromosomal microarray, karyotype, FISH, mitochondrial testing, repeat-expansion assays, liquid biopsy and diagnostic omics have no established role for the reported single-nucleotide KRT74 lesion. There are no retrieved formal disease-specific clinical diagnostic criteria or newborn/population-screening program. (shimomura2010autosomaldominantwoollyhair pages 1-3, rayinda2023familialhypotrichosissimplex pages 1-2, so2025paediatrichypotrichosisa pages 1-2)

**Differential diagnosis.** Distinguish **CDSN/HTSS1** (which can show initially normal hair followed by progressive fine/short hair and follicular miniaturization), **KRT71-related woolly hair**, recessive **LIPH/LPAR6** forms, loose- or short-anagen syndromes and hair-shaft disorders. Nail, dental, sweating, skin or systemic abnormalities warrant evaluation for syndromic ectodermal dysplasia or other syndromes rather than assuming isolated hypotrichosis 3. Acquired alopecia areata is an especially important alternative if normal hair was previously present. (rayinda2023familialhypotrichosissimplex pages 1-2, so2025paediatrichypotrichosisa pages 8-9, xie2025diagnosisandtreatment pages 2-4)

## 11. Outcomes and prognosis

The available dominant-family report suggests a prominent **cosmetic and potential psychosocial** burden from persistent unusual, length-limited scalp hair, while documented teeth, nails and sweating were normal. Disease-specific life expectancy, 5-/10-year survival, mortality, disability, standardized quality-of-life change, complication probabilities, spontaneous recovery rates and prognostic biomarkers have **not** been measured. No conclusion of shortened survival, organ failure, inevitable baldness or treatment-induced recovery is supported. The broader pediatric-hypotrichosis review notes that families may benefit from cosmetic and psychosocial support, but this is not a measured KRT74-specific outcome. (shimomura2010autosomaldominantwoollyhair pages 1-3, so2025paediatrichypotrichosisa pages 8-9)

## 12. Treatment and real-world applications

**Current care:** establish the precise molecular diagnosis, minimize traumatic hair handling when fragility is present, and offer patient-preferred hairstyle adaptations, wigs or other camouflage plus psychosocial support. These are general pediatric inherited-hair-care measures; **no controlled KRT74-specific efficacy or adverse-event rate** is available. No disease-modifying pharmacotherapy, established KRT74 pharmacogenomic algorithm, gene/cell/RNA therapy, immunotherapy, surgery or transplant strategy was identified for the congenital dominant phenotype. A review describes possible minoxidil or biotin use in *some other* hypotrichoses, but cannot support prescribing them as proven treatments for p.Asn148Lys. Disease-specific NCIT intervention identifiers were not verified; none are assigned. (so2025paediatrichypotrichosisa pages 8-9, shimomura2010autosomaldominantwoollyhair pages 1-3)

**Avoid treatment misattribution.** Trial [NCT03492866](https://clinicaltrials.gov/study/NCT03492866), first posted **10 April 2018**, proposed topical gentamicin for **heterozygous nonsense *CDSN*** hypotrichosis, not KRT74; its record lists estimated enrollment **8** and unknown current status, not evidence of efficacy in this disease. In a **22 July 2025** [single case report](https://doi.org/10.3389/fmed.2025.1574656), an 8-year-old KRT74 p.Ser20Ter carrier with **autoimmune alopecia totalis** regrew hair after **baricitinib 2 mg/day**, with visible improvement at one month and continued improvement at eight months. Increased scalp JAK1/STAT1 phosphorylation and T-cell infiltration were reported, but carrier relatives did **not** have alopecia. This is an acquired immune-alopecia observation, **not evidence that JAK inhibition corrects congenital KRT74 filament dysfunction or treats OMIM:613981**. (NCT03492866 chunk 1, tan2025casereporta pages 1-2, tan2025casereporta pages 2-3)

## 13. Prevention

There is **no established environmental primary prevention or vaccine** for an inherited KRT74 variant. For an identified family, clinically appropriate genetic counseling and **cascade testing of consenting relatives** can clarify inheritance and reproductive options; targeted prenatal or preimplantation testing is technically contingent on a *confirmed familial pathogenic variant* and individual counseling, not a validated routine program for this disease. Early recognition can prevent a mistaken syndromic or acquired-alopecia diagnosis. Gentle hair care and psychosocial support are tertiary measures aimed at secondary damage and well-being, **not prevention of the mutation**. Population newborn/carrier screening, medication prophylaxis and public-health vector or infection interventions are not established. (shimomura2010autosomaldominantwoollyhair pages 1-3, so2025paediatrichypotrichosisa pages 1-2, so2025paediatrichypotrichosisa pages 8-9)

## 14. Other species and naturally occurring disease

Normal-mammal hair architecture offers comparative evidence, but no retrieved animal case establishes the **same human p.Asn148Lys disease**. A **2024** sheep study, [Liang et al., *Journal of Advanced Research* 57:1–13; available online 1 May 2023](https://doi.org/10.1016/j.jare.2023.04.012), linked an **ovine KRT74 p.His123Asn** allele—not human p.Asn148Lys—to finer wool. It analyzed **140 whole genomes, 385 genotyped sheep and nine skin transcriptomes**; fine-mapping compared **250 fine/semi-fine** with **198 coarse-wool sheep**. The reported KRT74 association was **P=1.02×10⁻⁶⁷**, and functional assays implicated enlarged ovine Huxley-layer cells and thicker sheath architecture. Its **EDAR** upstream allele related separately to follicle density; both are livestock-trait candidate markers, not evidence that EDAR modifies the human disease. Association and ovine cell/tissue experiments suggest potential wool-breeding use, **not an implemented human diagnostic or treatment**. Species are human and sheep; mouse and cultured cells are discussed below. NCBITaxon, breed/VBO and animal NCBI-Gene CURIEs were not independently verified and are omitted. (liang2024twomutationsat pages 1-2, liang2024twomutationsat pages 6-9)

## 15. Model organisms and experimental systems

**Direct human-allele model:** transfected PtK2 kidney epithelial and MCF-10A breast epithelial cells expressing human K74 p.Asn148Lys produced the abnormal perinuclear keratin network, whereas wild-type K74 integrated with endogenous K18 or K14. This recapitulates **filament disorganization**, not the complete human hair-follicle phenotype; neither cell line is a patient-derived Huxley cell. (shimomura2010autosomaldominantwoollyhair pages 3-5, shimomura2010autosomaldominantwoollyhair media a2f43072)

**Comparative mammalian work:** wild-type mouse nail matrix, bed and hyponychium stained for K74, supporting an ortholog’s anatomical expression but **not constituting a mutant Krt74 mouse model**. Importantly, the 2010 **Caracul-like 4** wavy-coat mouse carried **Krt71 p.Glu440Lys**, *not* a Krt74 mutation. A separate **2023 CRISPR Krt71-knockout** mouse developed curly hair and shed its coat at **3–5 weeks**; it is a useful related-inner-root-sheath model but cannot be cited as experimental replication of KRT74 hypotrichosis 3. The 2024 sheep p.His123Asn finding supports conservation of KRT74-associated follicle architecture without reproducing the human allele or its phenotype. No human p.Asn148Lys knock-in, disease-specific organoid/iPSC line, rescue experiment or animal treatment study was verified. (shimomura2010autosomaldominantwoollyhair pages 3-5, raykova2014autosomalrecessivetransmission pages 2-4, zhang2023developmentofwoolly pages 1-2, liang2024twomutationsat pages 1-2)

### Exact abstract excerpts and evidence provenance

- **Human pedigree plus in-vitro experiment, 2010:** “We discovered a heterozygous mutation, p.Asn148Lys, within the helix initiation motif of the keratin 74 (KRT74) gene in all affected family members.” The same abstract states that mutant K74 “results in disruption of keratin intermediate filament formation in cultured cells, most likely in a dominant-negative manner.” [DOI:10.1016/j.ajhg.2010.02.025](https://doi.org/10.1016/j.ajhg.2010.02.025), published online **25 March 2010**. A PMID was not verified in the retrieved record and is therefore not supplied. (shimomura2010autosomaldominantwoollyhair pages 1-3)
- **Different, recessive human allelic disorder, 2014:** “Whole exome sequencing of affected individuals revealed homozygosity for a rare c.821T>C variant (p.Phe274Ser) in the KRT74 gene that segregates AR PHNED in the family.” [DOI:10.1371/journal.pone.0093607](https://doi.org/10.1371/journal.pone.0093607), published **8 April 2014**; PMID not verified. (raykova2014autosomalrecessivetransmission pages 1-2)
- **Comparative sheep genomic/functional evidence, 2024:** “Cellular over-expression and ovine skin section staining assays confirmed that C-KRT74 activated the KRT74 protein and specifically enlarged cell size at the Huxley’s layer of the inner root sheath (P < 0.01).” [DOI:10.1016/j.jare.2023.04.012](https://doi.org/10.1016/j.jare.2023.04.012), online **1 May 2023**, journal volume dated **2024**; PMID not verified. (liang2024twomutationsat pages 1-2)

**Knowledge-base cautions:** Do not populate exact HP/GO/CL/UBERON/CHEBI/NCIT identifiers that have not been independently verified; do not turn observations from one family into population frequencies; and do not merge the dominant KRT74 phenotype, the homozygous KRT74 nail-and-hair disorder, CDSN-related HTSS1, KRT71 mouse models or acquired autoimmune alopecia into one condition. (shimomura2010autosomaldominantwoollyhair pages 1-3, raykova2014autosomalrecessivetransmission pages 2-4, rayinda2023familialhypotrichosissimplex pages 1-2, zhang2023developmentofwoolly pages 1-2, tan2025casereporta pages 2-3)

References

1. (shimomura2010autosomaldominantwoollyhair pages 1-3): Yutaka Shimomura, Muhammad Wajid, Lynn Petukhova, Mazen Kurban, and Angela M. Christiano. Autosomal-dominant woolly hair resulting from disruption of keratin 74 (krt74), a potential determinant of human hair texture. American journal of human genetics, 86 4:632-8, Apr 2010. URL: https://doi.org/10.1016/j.ajhg.2010.02.025, doi:10.1016/j.ajhg.2010.02.025. This article has 149 citations and is from a highest quality peer-reviewed journal.

2. (rayinda2023familialhypotrichosissimplex pages 1-2): Tuntas Rayinda, Sheila M McSweeney, Nikolina Lalagianni, Lu Liu, Alyson Guy, David Fenton, Catherine M Stefanato, Nick Dand, John A McGrath, and Christos Tziotzios. Familial hypotrichosis simplex of the scalp associated with a novel heterozygous nonsense variant in cdsn. Clinical and experimental dermatology, 48:579-583, Mar 2023. URL: https://doi.org/10.1093/ced/llad067, doi:10.1093/ced/llad067. This article has 2 citations and is from a peer-reviewed journal.

3. (raykova2014autosomalrecessivetransmission pages 4-5): Doroteya Raykova, Joakim Klar, Aysha Azhar, Tahir Naeem Khan, Naveed Altaf Malik, Muhammad Iqbal, Muhammad Tariq, Shahid Mahmood Baig, and Niklas Dahl. Autosomal recessive transmission of a rare krt74 variant causes hair and nail ectodermal dysplasia: allelism with dominant woolly hair/hypotrichosis. PLoS ONE, 9:e93607, Apr 2014. URL: https://doi.org/10.1371/journal.pone.0093607, doi:10.1371/journal.pone.0093607. This article has 20 citations and is from a peer-reviewed journal.

4. (shimomura2010autosomaldominantwoollyhair pages 5-6): Yutaka Shimomura, Muhammad Wajid, Lynn Petukhova, Mazen Kurban, and Angela M. Christiano. Autosomal-dominant woolly hair resulting from disruption of keratin 74 (krt74), a potential determinant of human hair texture. American journal of human genetics, 86 4:632-8, Apr 2010. URL: https://doi.org/10.1016/j.ajhg.2010.02.025, doi:10.1016/j.ajhg.2010.02.025. This article has 149 citations and is from a highest quality peer-reviewed journal.

5. (raykova2014autosomalrecessivetransmission pages 2-4): Doroteya Raykova, Joakim Klar, Aysha Azhar, Tahir Naeem Khan, Naveed Altaf Malik, Muhammad Iqbal, Muhammad Tariq, Shahid Mahmood Baig, and Niklas Dahl. Autosomal recessive transmission of a rare krt74 variant causes hair and nail ectodermal dysplasia: allelism with dominant woolly hair/hypotrichosis. PLoS ONE, 9:e93607, Apr 2014. URL: https://doi.org/10.1371/journal.pone.0093607, doi:10.1371/journal.pone.0093607. This article has 20 citations and is from a peer-reviewed journal.

6. (liang2024twomutationsat pages 1-2): Benmeng Liang, Tianyou Bai, Yuhetian Zhao, Jiangang Han, Xiaohong He, Yabin Pu, Chunxin Wang, Wujun Liu, Qing Ma, Kechuan Tian, Wenxin Zheng, Nan Liu, Jianfeng Liu, Yuehui Ma, and Lin Jiang. Two mutations at krt74 and edar synergistically drive the fine-wool production in chinese sheep. Mar 2024. URL: https://doi.org/10.1016/j.jare.2023.04.012, doi:10.1016/j.jare.2023.04.012. This article has 15 citations and is from a peer-reviewed journal.

7. (shimomura2010autosomaldominantwoollyhair pages 3-5): Yutaka Shimomura, Muhammad Wajid, Lynn Petukhova, Mazen Kurban, and Angela M. Christiano. Autosomal-dominant woolly hair resulting from disruption of keratin 74 (krt74), a potential determinant of human hair texture. American journal of human genetics, 86 4:632-8, Apr 2010. URL: https://doi.org/10.1016/j.ajhg.2010.02.025, doi:10.1016/j.ajhg.2010.02.025. This article has 149 citations and is from a highest quality peer-reviewed journal.

8. (shimomura2010autosomaldominantwoollyhair media a2f43072): Yutaka Shimomura, Muhammad Wajid, Lynn Petukhova, Mazen Kurban, and Angela M. Christiano. Autosomal-dominant woolly hair resulting from disruption of keratin 74 (krt74), a potential determinant of human hair texture. American journal of human genetics, 86 4:632-8, Apr 2010. URL: https://doi.org/10.1016/j.ajhg.2010.02.025, doi:10.1016/j.ajhg.2010.02.025. This article has 149 citations and is from a highest quality peer-reviewed journal.

9. (raykova2014autosomalrecessivetransmission pages 1-2): Doroteya Raykova, Joakim Klar, Aysha Azhar, Tahir Naeem Khan, Naveed Altaf Malik, Muhammad Iqbal, Muhammad Tariq, Shahid Mahmood Baig, and Niklas Dahl. Autosomal recessive transmission of a rare krt74 variant causes hair and nail ectodermal dysplasia: allelism with dominant woolly hair/hypotrichosis. PLoS ONE, 9:e93607, Apr 2014. URL: https://doi.org/10.1371/journal.pone.0093607, doi:10.1371/journal.pone.0093607. This article has 20 citations and is from a peer-reviewed journal.

10. (liang2024twomutationsat pages 6-9): Benmeng Liang, Tianyou Bai, Yuhetian Zhao, Jiangang Han, Xiaohong He, Yabin Pu, Chunxin Wang, Wujun Liu, Qing Ma, Kechuan Tian, Wenxin Zheng, Nan Liu, Jianfeng Liu, Yuehui Ma, and Lin Jiang. Two mutations at krt74 and edar synergistically drive the fine-wool production in chinese sheep. Mar 2024. URL: https://doi.org/10.1016/j.jare.2023.04.012, doi:10.1016/j.jare.2023.04.012. This article has 15 citations and is from a peer-reviewed journal.

11. (liang2024twomutationsat pages 9-10): Benmeng Liang, Tianyou Bai, Yuhetian Zhao, Jiangang Han, Xiaohong He, Yabin Pu, Chunxin Wang, Wujun Liu, Qing Ma, Kechuan Tian, Wenxin Zheng, Nan Liu, Jianfeng Liu, Yuehui Ma, and Lin Jiang. Two mutations at krt74 and edar synergistically drive the fine-wool production in chinese sheep. Mar 2024. URL: https://doi.org/10.1016/j.jare.2023.04.012, doi:10.1016/j.jare.2023.04.012. This article has 15 citations and is from a peer-reviewed journal.

12. (NCT03492866 chunk 1):  Efficacy of Topical Gentamycin for Hereditary Hypotrichosis Simplex Caused by Nonsense Mutations in CDSN. Tel-Aviv Sourasky Medical Center. 2018. ClinicalTrials.gov Identifier: NCT03492866

13. (so2025paediatrichypotrichosisa pages 8-9): Neda So, Leona Yip, and David Orchard. Paediatric hypotrichosis: a clinical and algorithmic approach to diagnosis. The Australasian Journal of Dermatology, 66:e109-e119, Feb 2025. URL: https://doi.org/10.1111/ajd.14429, doi:10.1111/ajd.14429. This article has 4 citations.

14. (tan2025casereporta pages 2-3): Yidong Tan, Jinxiang Yang, Xuanyi Chen, Yihang Shen, Zhengping Wu, Weinan Zhou, Zhirong Yao, Jingjun Zhao, and Jianying Liang. Case report: a novel krt74 variant in an eight-year-old boy with alopecia totalis successfully treated with baricitinib. Frontiers in Medicine, Jul 2025. URL: https://doi.org/10.3389/fmed.2025.1574656, doi:10.3389/fmed.2025.1574656. This article has 0 citations.

15. (OpenTargets Search: hypotrichosis-KRT74): Open Targets Query (hypotrichosis-KRT74, 2 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

16. (so2025paediatrichypotrichosisa pages 1-2): Neda So, Leona Yip, and David Orchard. Paediatric hypotrichosis: a clinical and algorithmic approach to diagnosis. The Australasian Journal of Dermatology, 66:e109-e119, Feb 2025. URL: https://doi.org/10.1111/ajd.14429, doi:10.1111/ajd.14429. This article has 4 citations.

17. (xie2025diagnosisandtreatment pages 2-4): Ying Xie, Sha Luo, Yumei Yang, Xin Zou, Shu-Ying Lv, Meijiao Du, Yong-Long Xu, Xiao-Juan Song, Changjie Qi, Nuo Li, and Ding-Quan Yang. Diagnosis and treatment of isolated autosomal recessive woolly hair/hypotrichosis. Frontiers in Medicine, Dec 2025. URL: https://doi.org/10.3389/fmed.2025.1605851, doi:10.3389/fmed.2025.1605851. This article has 0 citations.

18. (tan2025casereporta pages 1-2): Yidong Tan, Jinxiang Yang, Xuanyi Chen, Yihang Shen, Zhengping Wu, Weinan Zhou, Zhirong Yao, Jingjun Zhao, and Jianying Liang. Case report: a novel krt74 variant in an eight-year-old boy with alopecia totalis successfully treated with baricitinib. Frontiers in Medicine, Jul 2025. URL: https://doi.org/10.3389/fmed.2025.1574656, doi:10.3389/fmed.2025.1574656. This article has 0 citations.

19. (zhang2023developmentofwoolly pages 1-2): Tao Zhang, Hongwu Yao, He-Jun Wang, and Ting-Ting Sui. Development of woolly hair and hairlessness in a crispr−engineered mutant mouse model with krt71 mutations. Cells, 12:1781, Jul 2023. URL: https://doi.org/10.3390/cells12131781, doi:10.3390/cells12131781. This article has 7 citations.

## Artifacts

- [Edison artifact artifact-00](Hypotrichosis_3-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000042 Figure 3 panels A–F show the localization of wild-type (Wt) versus p.Asn148Lys mutant (Mut) K74 keratin intermediate filaments in c](Hypotrichosis_3-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 0 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 3 |
| References weighed for topical relevance | 8 |
| On topic | 1 |
| Off topic | 0 |

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1016/j.ajhg.2010.02.025`: "results in disruption of keratin intermediate filament formation in cultured cells, most likely in a dominant-negative manner."
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1371/journal.pone.0093607`: "Whole exome sequencing of affected individuals revealed homozygosity for a rare c.821T>C variant (p.Phe274Ser) in the KRT74 gene that segregates AR PHNED in the family."
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1016/j.jare.2023.04.012`: "Cellular over-expression and ovine skin section staining assays confirmed that C-KRT74 activated the KRT74 protein and specifically enlarged cell size at the Huxley’s layer of the inner root sheath (P < 0.01)."
  - Reference resolved but exposes no abstract or full text to search

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 4 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 2 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:613981` (4 mentions)
- `OAR3:133` (1 mention)

2 of 4 terms resolved to a current term; the rest could not be looked up either way.