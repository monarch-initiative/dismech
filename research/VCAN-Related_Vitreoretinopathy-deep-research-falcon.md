---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-16T18:48:26.790743'
end_time: '2026-12-16T18:56:01.464280'
duration_seconds: 454.67
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: VCAN-Related Vitreoretinopathy
  mondo_id: MONDO:0007740
  category: Mendelian
  causal_genes: VCAN
  omim_id: OMIM:143200
  synonyms: Wagner syndrome; dominant hyaloideoretinal dystrophy of Wagner; vitreoretinal
    degeneration, Wagner type
provider_config:
  trajectory_id: d027b4c7-68ca-4e7c-952f-654d44b33bbd
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: d027b4c7-68ca-4e7c-952f-654d44b33bbd
trajectory_id: d027b4c7-68ca-4e7c-952f-654d44b33bbd
answer_status: successful
citation_count: 30
reference_validation:
  total_references: 10
  verified: 10
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 10
  on_topic: 5
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  not_configured: 2
  not_configured_terms:
  - OMIM:143200
  - OMIM:118661
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: VCAN-Related_Vitreoretinopathy-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: VCAN-Related_Vitreoretinopathy-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000038 As requested, here is a tightly cropped
    image of Figure 1B, which illustrates the VCAN exon 8 deletion and the various
    versican iso'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** VCAN-Related Vitreoretinopathy
- **MONDO ID:** MONDO:0007740 (if available)
- **Causal gene(s):** VCAN
- **OMIM:** OMIM:143200
- **Synonyms:** Wagner syndrome; dominant hyaloideoretinal dystrophy of Wagner; vitreoretinal degeneration, Wagner type
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **VCAN-Related Vitreoretinopathy** covering all of the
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

# VCAN-related vitreoretinopathy: disease-characteristics research report

**VCAN is the causal gene** for the predominantly autosomal-dominant disorder discussed here: VCAN-related vitreoretinopathy, commonly called Wagner syndrome. Pathogenic variants disrupt production of versican, an extracellular-matrix proteoglycan important to the vitreous and retina. The defining clinical pattern is an optically empty or liquefied vitreous with avascular veils, accompanied variably by retinal traction, chorioretinal atrophy, cataract, retinal dysfunction and potentially sight-threatening retinal detachment. This report concerns **VCAN disease, not a similarly presenting COL2A1-related Stickler syndrome or FEVR**. (li2020identificationofnovel pages 1-3, araujo2018wagnersyndromeanatomic pages 1-2, ghoraba2025hereditaryvitreoretinopathiesmolecular pages 3-5)

**Evidence convention.** The cited human studies comprise affected-family examinations, retrospective clinical records and molecular assays—not a population registry or an individual-patient electronic-health-record extract. Percentages from these selected families are *within-study observations*, not general-population phenotype frequencies. Dates below distinguish online publication from journal-issue year where relevant. No PubMed identifier was established from the retrieved records; DOI links are supplied rather than assigning unverified PMIDs. (szeligowski2024multimodalevaluationand pages 2-5, araujo2018wagnersyndromeanatomic pages 1-2, zhong2022anovelsplicing pages 2-4)

## 1. Disease information and identifiers

The supplied disease identifier is **MONDO:0007740 (VCAN-related vitreoretinopathy)**; the disease is **OMIM:143200**, whereas *VCAN* is **OMIM:118661**. Reported names include Wagner syndrome, Wagner vitreoretinal degeneration, dominant hyaloideoretinal dystrophy of Wagner and vitreoretinal degeneration, Wagner type. The more severe “erosive vitreoretinopathy” has been described as an allelic VCAN phenotype rather than automatically a separate causal-gene disorder. An exact Orphanet identifier, disease-specific MeSH heading, or exact ICD-10/ICD-11 mapping could not be verified from the retrieved disease studies; broad eye-disease codes should not be represented as specific disease identifiers. (zhong2022anovelsplicing pages 1-2, ghoraba2025hereditaryvitreoretinopathiesmolecular pages 3-5, ghoraba2025hereditaryvitreoretinopathiesmolecular pages 5-6, tang2019vcancanonicalsplicesite pages 1-2)

The following studies anchor the quantitative claims and show their denominators and limitations. (szeligowski2024multimodalevaluationand pages 2-5, borella2024wagnersyndromenovel pages 1-3, matczynska2024wholeexomeanalysisfor pages 1-2, araujo2018wagnersyndromeanatomic pages 1-2)

| Study (publication date; DOI) | Design and denominator | Molecular finding | Clinically relevant quantitative result | Limitation |
|---|---|---|---|---|
| Szeligowski et al., *Genes* 15:1178 (6 Sep 2024); [10.3390/genes15091178](https://doi.org/10.3390/genes15091178) | Retrospective case series; 3 affected relatives | Heterozygous VCAN exon 8 deletion, Chr5 (GRCh38):g.83535238-83543238del | Retinal detachment in 1/3; redetachment one month after initial repair required repeat vitrectomy and heavy silicone oil (szeligowski2024multimodalevaluationand pages 2-5) | Single family; only 5 months’ follow-up after repeat surgery; cannot estimate population risk |
| Borella et al., *American Journal of Ophthalmology Case Reports* 34:102061 (18 Apr 2024); [10.1016/j.ajoc.2024.102061](https://doi.org/10.1016/j.ajoc.2024.102061) | Prophylactic-treatment case report; n=1 | VCAN NM_004385.5:c.4004-12_4004-6delins17; ACMG/AMP likely pathogenic, class 4 | Both retinas remained flat without detachment or tear 2.5 years after bilateral encircling bands plus focal laser (borella2024wagnersyndromenovel pages 1-3, borella2024wagnersyndromenovel pages 3-4) | No untreated comparator; one patient; procedure-related myopia, cataract and other risks require longer follow-up |
| Matczyńska et al., *Genes* 15:1011 (1 Aug 2024); [10.3390/genes15081011](https://doi.org/10.3390/genes15081011) | Selected Polish inherited-retinal-disease WES cohort; VCAN finding in 2 patients | Pathogenic splice-acceptor variant VCAN NM_004385.5:c.4004-2A>G | Overall selected-cohort WES diagnostic yield was 64.9%; VCAN variant occurred in 2 patients (matczynska2024wholeexomeanalysisfor pages 1-2, matczynska2024wholeexomeanalysisfor pages 7-9) | The 64.9% figure is the whole IRD-cohort yield, not a Wagner-syndrome testing yield |
| Zhong et al., *Molecular Genetics & Genomic Medicine* 11:e2083 (online 9 Nov 2022; issue 2023); [10.1002/mgg3.2083](https://doi.org/10.1002/mgg3.2083) | Three-generation family study; 4 affected relatives | Heterozygous VCAN c.4004-4_c.4004-3delinsCA; RT-PCR demonstrated a cryptic acceptor and loss of the first 39 bp of exon 8 | Retinal detachment in 4/4, with onset varying from infancy to childhood; all had vitreous opacity/strands (zhong2022anovelsplicing pages 4-6, zhong2022anovelsplicing pages 6-8, zhong2022anovelsplicing pages 2-4) | One family; ascertainment after an initial FEVR diagnosis; no quantitative RT-PCR |
| Li et al., *Genes* 11:992 (25 Aug 2020); [10.3390/genes11090992](https://doi.org/10.3390/genes11090992) | Six affected individuals from 3 unrelated Chinese families | Three heterozygous CNVs involving an exon 8 boundary or exons 8–9; abnormal V0–V3 transcript balance | CNVs represented 6/26 historically reported molecularly characterized families (23.1%); 2/6 study patients had bilateral detachment at age 6 (li2020identificationofnovel pages 3-5, li2020identificationofnovel pages 5-9) | The 6/26 estimate is literature-family ascertainment, not population prevalence; blood RNA may not represent retina |
| Araújo et al., *Graefe’s Archive for Clinical and Experimental Ophthalmology* 256:163–171 (online 25 Oct 2017; issue 2018); [10.1007/s00417-017-3800-0](https://doi.org/10.1007/s00417-017-3800-0) | Family study; 9 clinically examined among 28 reportedly affected relatives | Heterozygous VCAN c.4004-1G>A splice-acceptor variant | Retinal detachment in 5/9 examined; 4 occurred at ages 5–15 years; prophylactic buckling patients remained detachment-free over 1–2 years (araujo2018wagnersyndromeanatomic pages 1-2, araujo2018wagnersyndromeanatomic pages 2-4, araujo2018wagnersyndromeanatomic pages 4-7) | Large single pedigree with non-random examination; frequencies are not unbiased population estimates |


*Table: Compact comparison of six informative human studies spanning recent clinical management, molecular diagnosis, transcript effects, structural variants, and family natural history. Denominators and limitations prevent case-series proportions from being mistaken for population estimates.*

## 2. Etiology, risk, protection and gene–environment interactions

**Established cause:** inherited, usually heterozygous germline *VCAN* splice-region variants or deletions affecting exon 8. Familial segregation and patient-derived RNA assays support causality. Family history therefore identifies people at increased genetic risk; for an affected heterozygous parent, standard autosomal-dominant segregation implies a **50% transmission probability per pregnancy**, although the child's eventual ocular severity cannot be predicted from that probability. An unusual report of two brothers homozygous for a *VCAN* p.His2665Leu missense variant described premature tooth loss and early vitreoretinal findings; it should **not** redefine the usual dominant, exon-8-associated Wagner phenotype. (brezin2011anewvcanversican pages 5-6, bigoni2019homozygousrecessiveversican pages 1-2, zhong2022anovelsplicing pages 2-4)

**Other risks and protective factors:** age affects accumulated retinal damage, while abnormal peripheral vitreoretinal adhesions, retinal holes and prior or familial detachment inform *complication* risk. In one affected father, detachment followed a crush injury, but this observation does not establish ocular trauma as a gene–environment interaction or disease cause. No validated protective allele, modifier gene, environmental trigger, diet, supplement, smoking association, occupational exposure or proven lifestyle intervention specific to VCAN disease was identified. Different detachment ages within one four-person family suggest possible modifiers, but the authors did not identify them. No infectious cause or vaccine-preventable pathway is implicated. (zhong2022anovelsplicing pages 2-4, zhong2022anovelsplicing pages 6-8, araujo2018wagnersyndromeanatomic pages 2-4)

## 3. Phenotypes and functional consequences

**Phenotype annotations below are descriptive suggestions, not verified HP CURIE assignments.** No requested HPO numeric identifiers or labels were retrieved from an HPO record, so inventing HP codes would make the knowledge-base entry less reliable.

| Phenotype; type and suggested HPO-search label | Onset, trajectory and observed frequency | Functional significance |
|---|---|---|
| Optically empty vitreous, syneresis, avascular vitreous strands/veils; **clinical signs** | Characteristic findings, detectable in childhood. All **4/4** affected relatives in a Chinese family had vitreous opacity/strands; vitreous abnormalities occurred in the three affected members of a 2024 family. | May be asymptomatic initially; abnormal adhesions can exert traction and complicate surgery. (zhong2022anovelsplicing pages 1-2, szeligowski2024multimodalevaluationand pages 5-7, szeligowski2024multimodalevaluationand pages 2-5) |
| Peripheral pigmentation and progressive chorioretinal/outer-retinal atrophy; **imaging and fundus signs** | Variable, often progressive. A 2024 family reported early white-without-pressure-like interface changes in the youngest child and pigmented atrophy in older relatives; progression across these *different people* is an inference, not measured within-person conversion. | Visual-field constriction, night-vision difficulties and irreversible loss of retinal function can result. (szeligowski2024multimodalevaluationand pages 5-7, araujo2018wagnersyndromeanatomic pages 1-2) |
| Myopia and early/presenile cataract; **refractive sign and lens opacity** | Myopia may occur in childhood; cataract may develop later but was already present in a 3-year-old in one family. Degree of myopia varies from absent to high. | Reduced corrected or uncorrected acuity; cataract can be surgically addressed without correcting underlying retinal disease. (zhong2022anovelsplicing pages 6-8, li2020identificationofnovel pages 3-5, szeligowski2024multimodalevaluationand pages 2-5) |
| Retinal traction, retinoschisis, ectopic or hypoplastic fovea, retinal-vessel dragging; **structural signs** | Avascular bands with traction and retinoschisis preceded detachment by approximately five years in a 12-year-old; vessel nasalisation was visible in all three affected members of the 2024 family, including the youngest. | Can impair central vision and increase risk of detachment; the frequency in that family is not a population estimate. (szeligowski2024multimodalevaluationand pages 2-5, szeligowski2024multimodalevaluationand pages 5-7) |
| Tractional and/or rhegmatogenous retinal detachment; **sight-threatening complication** | In a Portuguese pedigree, **5/9 examined** had detachment, **4** at ages **5–15**; in a separate Chinese family **4/4** had detachment. These highly selected families cannot establish a pooled penetrance. | Sudden or profound visual loss, repeated operations and permanent monocular or bilateral disability are possible. (araujo2018wagnersyndromeanatomic pages 1-2, zhong2022anovelsplicing pages 1-2, zhong2022anovelsplicing pages 2-4) |
| Rod/cone electroretinographic deficits, impaired dark adaptation, visual-field loss and sometimes nyctalopia; **functional-test abnormalities and symptoms** | ERG abnormalities were documented in **both tested** members of the 2024 family, and **4 tested** Portuguese relatives had rod–cone dysfunction. Conversely, none of four affected Chinese relatives complained of nyctalopia: a symptom's absence does not establish normal retinal function. | Difficulties with low-light vision, orientation and field-dependent activities; formal disease-specific quality-of-life scores were not found. (szeligowski2024multimodalevaluationand pages 5-7, araujo2018wagnersyndromeanatomic pages 4-7, zhong2022anovelsplicing pages 8-9) |
| Glaucoma, uveitis or exudative vascular abnormalities; **less consistently reported ocular complications** | Described in individual families, not established as universal features. Postoperative inflammation and anterior synechiae may have competing explanations. | Additional threat to sight and additional examination or treatment needs. (brezin2011anewvcanversican pages 5-6, rothschild2013afamilywith pages 2-4, zhong2022anovelsplicing pages 8-9) |

The Portuguese investigators' abstract states: **“Retinal detachment was observed in 5 of the examined subjects. Four of them occurred between the ages of 5 and 15 years.”** The Chinese investigators' abstract states: **“All four patients presented vitreous syneresis and bilateral retinal detachment occurring at different ages.”** These direct quotations exemplify why the denominator and ascertainment must accompany phenotype frequencies. (araujo2018wagnersyndromeanatomic pages 1-2, zhong2022anovelsplicing pages 1-2)

## 4. Genetic and molecular information

*VCAN*, formerly **CSPG2**, maps to chromosome **5q14** in the 2022 report and encodes extracellular versican. Its large alternatively spliced exons **7 and 8** encode glycosaminoglycan-attachment regions: V0 includes both; V1 includes exon 8; V2 lacks exon 8; and V3 lacks both. Some literature additionally describes V4. Splice-site variants clustered around the intron-7 acceptor and intron-8 donor, as well as heterozygous exon-8 deletions, are established disease-variant classes. A verified HGNC numeric identifier was unavailable in the retrieved materials. (zhong2022anovelsplicing pages 1-2, zhong2022anovelsplicing pages 2-4, szeligowski2024multimodalevaluationand pages 7-9, islam2020versicanadynamic pages 2-4)

**Representative germline findings and evidence strength:**

* **NM_004385.5:c.4004-2A>G**, a canonical splice-acceptor variant, was classified *pathogenic* in a 2024 Polish sequencing study; its table lists **two patients**, dbSNP **rs80356555** and ClinVar **17494**, but gives no gnomAD allele frequency for that row. It was also investigated in a separate three-relative human and biochemical study. The Polish cohort's **64.9%** sequencing yield refers to *all selected inherited retinal diseases*, **not** to Wagner syndrome. (matczynska2024wholeexomeanalysisfor pages 1-2, matczynska2024wholeexomeanalysisfor pages 7-9, tang2019vcancanonicalsplicesite pages 1-2)
* **c.4004-1G>A**, heterozygous, was identified in the clinically characterized Portuguese family. **c.4004-2A>T** segregated with disease in **10 affected** French relatives and was absent from six unaffected relatives and 100 unrelated controls; RNA work demonstrated use of a cryptic acceptor **39 nucleotides into exon 8**, deleting **13 amino acids** from part of the GAG-β region in one product. (araujo2018wagnersyndromeanatomic pages 1-2, brezin2011anewvcanversican pages 5-6)
* **c.4004-4_c.4004-3delinsCA** segregated in four Chinese relatives. It was initially judged **uncertain** by the authors' ACMG assessment, *before* their lymphocyte RT-PCR demonstrated abnormal exon-8 processing and a **39-bp-shortened** product. The experiment supports a splice effect but does not itself supply a subsequently validated ClinVar reclassification or a retinal-tissue assay. (zhong2022anovelsplicing pages 2-4, zhong2022anovelsplicing pages 8-9)
* **NM_004385.5:c.4004-12_4004-6delins17** was reported in 2024 in a child and affected father as **likely pathogenic, class 4**; the article reports absence from gnomAD v4 and a **SpliceAI acceptor-loss score of 0.96**, but RNA confirmation was not performed. Computational evidence must not be described as demonstrated exon skipping. (borella2024wagnersyndromenovel pages 1-3, borella2024wagnersyndromenovel pages 3-4)
* **Structural variants matter:** a 2024 family carried heterozygous **Chr5(GRCh38):g.83535238-83543238del**, encompassing exon 8. A 2020 study identified approximately **3.4-kb**, **12.7-kb** and **12.3-kb** heterozygous deletions in three families, the latter two extending into exon 9. In its historical, publication-selected compilation, **6/26 families (23.1%)** had CNVs—not a population allele or carrier frequency. (szeligowski2024multimodalevaluationand pages 2-5, li2020identificationofnovel pages 5-9, li2020identificationofnovel pages 9-10)

No established somatic mechanism, large chromosomal rearrangement beyond reported intragenic deletions, repeat expansion, mitochondrial cause, validated severity-modifying gene, protective variant or disease-specific epigenetic lesion was found. Evidence favors **altered splice-isoform dosage** rather than a universally demonstrated simple gain-of-function or dominant-negative protein mechanism; larger deletions can produce broader transcript deficiency. An individual variant's classification should be checked against the current clinical laboratory interpretation rather than transferred from a different allele. (li2020identificationofnovel pages 5-9, szeligowski2024multimodalevaluationand pages 7-9, zhong2022anovelsplicing pages 2-4)

## 5. Environmental and lifestyle information

The established initiating lesion is inherited *VCAN* variation, not exposure or infection. Injury can precipitate an ocular event in an already affected individual, as illustrated by one childhood crush-injury case, but no controlled study quantifies trauma, smoking, diet, exercise, alcohol, occupational agents or pollutants as VCAN-specific risk or protective factors. Likewise, neither a pathogen nor a disease-specific gene–environment interaction has been demonstrated. Distinguish general eye-safety advice from evidence that it changes Wagner syndrome penetrance. (zhong2022anovelsplicing pages 2-4, zhong2022anovelsplicing pages 6-8)

## 6. Mechanism and pathophysiology

**Ordered causal chain, with evidential qualifications:**

1. A heterozygous germline *VCAN* exon-8 splice-region variant or deletion **leads to** abnormal processing or loss of exon-8-containing transcripts; this is directly shown by patient-derived RT-PCR for several alleles and by genomic deletion testing for others. (zhong2022anovelsplicing pages 2-4, brezin2011anewvcanversican pages 5-6, szeligowski2024multimodalevaluationand pages 2-5)
2. Altered transcript processing **leads to** depletion of exon-8-containing versican V0/V1 and, in some families, a relative increase of V2/V3; **branch:** deletions extending through exon 9 **lead to** reductions across measured isoforms instead. These patterns were measured in blood-derived cells, **not directly in affected human vitreous**. (li2020identificationofnovel pages 5-9, zhong2022anovelsplicing pages 8-9)
3. The change in glycosaminoglycan-bearing extracellular versican **is inferred to lead to** less normally organized, hydrated vitreous matrix and abnormal vitreoretinal adhesion, **resulting in** early liquefaction, optically empty vitreous and avascular membranes. The proposed ocular-matrix transition is biologically plausible, but the precise affected human-eye protein composition has not been proven for each allele. (ghoraba2025hereditaryvitreoretinopathiesmolecular pages 3-5, szeligowski2024multimodalevaluationand pages 7-9, tang2019vcancanonicalsplicesite pages 1-2)
4. Abnormal membrane adhesion and contraction **lead to** retinal traction and retinoschisis, with a **branch to** tractional and/or break-associated rhegmatogenous detachment; surgery in a 2024 patient directly revealed strong **360-degree** adhesion that prevented separation of the posterior hyaloid beyond the mid-periphery. (szeligowski2024multimodalevaluationand pages 2-5, araujo2018wagnersyndromeanatomic pages 2-4)
5. **Parallel, partly inferred branch:** altered developmental or retinal extracellular matrix **may lead to** foveal abnormalities and retinal dysfunction, while progressive retinal/chorioretinal injury **results in** atrophy, reduced ERG responses, impaired visual fields and vision loss. The exact cell-autonomous versus traction-mediated contribution remains unresolved. (szeligowski2024multimodalevaluationand pages 5-7, araujo2018wagnersyndromeanatomic pages 4-7, szeligowski2024multimodalevaluationand pages 7-9)
6. **Allele-specific mechanistic branch:** deletion of the 13-amino-acid region corresponding to residues **1335–1347** **removes** a peptide site cleavable by MMP-2 and MMP-9 *in vitro*; changed cleavage of full-length versican in patients **is inferred to contribute to** abnormal matrix remodeling, rather than directly established in affected eyes. (tang2019vcancanonicalsplicesite pages 1-2, tang2019vcancanonicalsplicesite pages 7-8)

**Molecular detail and source types.** The 2020 three-family qPCR study directly measured increased V2/V3 and decreased V0/V1 in its exon-8-boundary-deletion family (**V2/V3 p < 0.0001; V0/V1 p = 0.0003**); its exon-8-plus-9 deletion families instead showed generally reduced measured V0–V3. The 2022/2023 family study demonstrated a cryptic exon-8 acceptor by sequencing lymphocyte RT-PCR products, **but explicitly did not perform quantitative RT-PCR**. Such blood-based findings are transcript evidence, not retina-specific quantitative expression profiles. (li2020identificationofnovel pages 5-9, zhong2022anovelsplicing pages 2-4, zhong2022anovelsplicing pages 8-9)

Tang and colleagues combined **human clinical observations and eye histopathology** with **computational protein-network analysis** and **in-vitro FRET peptide proteolysis**: their abstract says the deleted region **“corresponded to a putative MMP cleavage site, validated using fluorescence resonance energy transfer (FRET)-based proteolysis assays.”** The peptide was cleaved by recombinant MMP-2 and MMP-9; this does not by itself establish reduced full-length protein cleavage in living patients or make metalloproteinase inhibition a treatment. (tang2019vcancanonicalsplicesite pages 1-2, tang2019vcancanonicalsplicesite pages 7-8)

The relevant process concepts for subsequent *verified* GO annotation are alternative RNA splicing, extracellular-matrix organization, glycosaminoglycan-related matrix assembly, vitreoretinal adhesion and retinal development; the relevant compartment is **extracellular matrix**, rather than a demonstrated primary mitochondrial, lysosomal or nuclear lesion. Retina and vitreous are implicated, but specific producing cell types have not been causally assigned from the family studies. Proteomic detection of VCAN across human ocular tissues and mouse retinal-expression mapping support localization, not a proven pathogenic cell lineage. No VCAN-specific Wnt, MAPK, mTOR or PI3K–AKT cascade, metabolic signature, immune pathway, single-cell disease atlas, spatial transcriptomic map, integrated multi-omics signature or CRISPR-screen mechanism was established. Uveitis in some families does not make autoimmunity a general initiating mechanism. Exact **GO and CL CURIEs were not independently verified** and are intentionally omitted. (tang2019vcancanonicalsplicesite pages 7-8, szeligowski2024multimodalevaluationand pages 5-7, brezin2011anewvcanversican pages 8-9)

**Visual evidence:** the original study's cropped **Figure 1B** depicts the family's exon-8 deletion against the V0–V4 versican transcript structures; it helps distinguish demonstrated genomic loss from hypotheses about protein function. (szeligowski2024multimodalevaluationand media 49324f72, szeligowski2024multimodalevaluationand pages 2-5)

## 7. Anatomical structures affected

The **eye** is the principal affected organ, especially the vitreous gel, vitreous cortex/posterior hyaloid, vitreoretinal interface, peripheral retina, macula/fovea, photoreceptor-containing retinal layers, retinal pigment epithelium/chorioretinal region and lens. Retinal vascular dragging or peripheral nonperfusion and, less consistently, iris/anterior-chamber inflammation or glaucoma are reported. Disease commonly affects **both eyes**, although severity and timing may be asymmetric: the 2024 mother had unequal ERG abnormalities, and her daughter's detachment was right-sided. No systemic organ involvement is characteristic of the usual dominant Wagner syndrome. Precise **UBERON**, **CL** and subcellular **GO Cellular Component** identifiers were not verified; anatomy and retinal cell involvement should be mapped against ontology releases before import. (szeligowski2024multimodalevaluationand pages 2-5, szeligowski2024multimodalevaluationand pages 5-7, ghoraba2025hereditaryvitreoretinopathiesmolecular pages 3-5, tang2019vcancanonicalsplicesite pages 7-8)

## 8. Temporal development

The genetic lesion is present from conception; clinically detectable vitreous abnormalities can appear in **early childhood**, even when symptomatic presentation is delayed until adolescence. A youngest affected member in the 2024 family had peripheral interface changes and vessel dragging by approximately age **2–3**; a different family documented tractional detachment by approximately **age 1**. The course is **lifelong and variable**: vitreous anomalies and retinal traction may precede detachment, whereas peripheral atrophy and field/ERG impairment can progress over years. Cataract and retinal detachment add episodic, treatable complications to an otherwise chronic condition. These observations do not constitute a validated stage classification, population progression rate or predictable time-to-detachment model. No spontaneous genetic remission has been documented. (szeligowski2024multimodalevaluationand pages 5-7, zhong2022anovelsplicing pages 2-4, araujo2018wagnersyndromeanatomic pages 1-2)

## 9. Inheritance and population

The usual inheritance is **autosomal dominant**, with near-complete penetrance reported for the Portuguese pedigree, but **variable expressivity** within and between families. Neither complete age-specific penetrance nor a genotype-specific risk curve is established. The Portuguese authors cite prevalence **below 1 per 1,000,000**—equivalently below **0.1 per 100,000**—as a *rare-disease estimate*, not a newly measured population survey; robust incidence data were not found. Reported families from Europe, China and Japan establish geographic occurrence but not ethnic susceptibility or founder enrichment. There are no reliable population carrier-frequency, male:female-ratio, germline-mosaicism, anticipation or consanguinity estimates for the dominant condition. The consanguineous homozygous missense family represents a separate rare observation rather than evidence that consanguinity drives the usual disorder. (araujo2018wagnersyndromeanatomic pages 1-2, zhong2022anovelsplicing pages 1-2, bigoni2019homozygousrecessiveversican pages 1-2)

**Do not conflate ascertainment with penetrance:** retinal detachment in **5/9 examined** Portuguese relatives, **4/4** Chinese relatives and **1/3** members of a 2024 family is a set of selected-family observations, not an overall retinal-detachment probability. (araujo2018wagnersyndromeanatomic pages 1-2, zhong2022anovelsplicing pages 1-2, szeligowski2024multimodalevaluationand pages 2-5)

## 10. Diagnostics and screening

**Clinical recognition:** obtain a multigeneration family history and bilateral dilated retinal examination, documenting vitreous veils, peripheral atrophy, traction and retinal breaks. Widefield fundus photography, fundus autofluorescence and optical coherence tomography—including scans through suspicious peripheral adhesions and the fovea—characterize retinal architecture; B-scan ultrasonography can assist when cataract or other media opacity prevents a fundus view. Measure refraction, best-corrected acuity and intraocular pressure; visual fields, full-field/multifocal electroretinography and dark adaptation help quantify retinal dysfunction. These are observed diagnostic practices, not validated standalone disease-specific test cutoffs or a formal Wagner scoring criterion. (szeligowski2024multimodalevaluationand pages 2-5, zhong2022anovelsplicing pages 2-4, araujo2018wagnersyndromeanatomic pages 2-4)

**Molecular confirmation:** use a vitreoretinopathy/inherited-retinal-disease panel that assesses *VCAN* exon-8-flanking splice sequences **and copy number**, with other phenotype-appropriate genes when the diagnosis is uncertain. Whole-exome sequencing can identify small splice-region variants, but conventional sequence-only analysis missed all three structural-variant families in one report; add read-depth/CNV analysis, targeted deletion testing or whole-genome sequencing when suspicion persists. Whole-genome sequencing plus an NHS retinal-disorders panel detected the 2024 family's exon-8 deletion. Segregation testing and, for plausible noncanonical splice variants, patient-derived RNA assays can strengthen interpretation; peripheral-blood RNA is an imperfect surrogate for retina. Karyotype, FISH, mitochondrial-DNA testing and repeat-expansion testing are not routine first-line investigations for a typical VCAN phenotype; chromosomal microarray is not a substitute for locus-appropriate small-variant plus deletion analysis. No validated serum metabolite, proteomic liquid-biopsy or disease-specific epigenomic diagnostic was found. (li2020identificationofnovel pages 5-9, szeligowski2024multimodalevaluationand pages 2-5, zhong2022anovelsplicing pages 2-4)

**Differential diagnosis:** distinguish collagen-associated **Stickler syndrome**, including ocular-only presentations, using vitreous phenotype, family/systemic assessment and *COL2A1/COL11A1*-appropriate molecular testing; absence of hearing, palate or joint findings **alone** does not exclude ocular-only Stickler. FEVR can share peripheral nonperfusion, vessel dragging and detachment: one four-relative VCAN family was initially diagnosed with FEVR, and an earlier French family was investigated for *FZD4, LRP5, NDP* and *TSPAN12* before VCAN-related disease was established. Erosive vitreoretinopathy may be within the VCAN spectrum, not automatically a different-gene diagnosis. Cascade **ocular examination and targeted family-variant testing** are appropriate once a causal allele is established; newborn population screening is not established. (araujo2018wagnersyndromeanatomic pages 2-4, zhong2022anovelsplicing pages 2-4, brezin2011anewvcanversican pages 5-6, ghoraba2025hereditaryvitreoretinopathiesmolecular pages 5-6)

## 11. Outcomes and prognosis

The major measurable burden is **visual morbidity**, not documented shortened survival. Visual outcome depends on detachment, residual retinal function, progressive atrophy and cataract. In the Portuguese family, visual acuity ranged from **no light perception to 9/10**; relatives with previous detachment had acuity ranging from **no light perception to 3/10**, and some with preserved central acuity nevertheless had markedly constricted fields. In one 2024 patient, acuity after repeat detachment repair improved from **6/24 at presentation to 6/18 at five months**, while the retina remained attached under heavy silicone oil; long-term stability was unknown. Blindness occurred in **3/10** affected members of an unusually severely affected French family, with **five** having lost vision in one eye; this is not a general prognosis. No disease-specific life-expectancy, mortality, EQ-5D, SF-36, PROMIS, validated prognostic-biomarker or recovery-rate estimate was found. (araujo2018wagnersyndromeanatomic pages 2-4, szeligowski2024multimodalevaluationand pages 2-5, brezin2011anewvcanversican pages 5-6)

## 12. Treatment and real-world implementation

**Current care addresses complications; it does not correct the VCAN lesion.** Refractive correction and low-vision support can address functional needs; cataract extraction may improve vision when lens opacity contributes, although retinal damage limits potential benefit. Laser retinopexy is used for selected retinal tears or holes. Established detachment can require scleral buckling or encircling band, pars plana vitrectomy, endolaser and gas or silicone-oil tamponade according to anatomy and surgeon assessment. Strong vitreoretinal adhesion can make posterior-hyaloid separation difficult and lead to recurrent tractional–rhegmatogenous detachment. The 2024 series documents initial encircling-band/vitrectomy/gas repair, redetachment **one month later**, and repeat vitrectomy with heavy silicone oil. These are observational implementations, not comparative efficacy estimates. (szeligowski2024multimodalevaluationand pages 2-5, szeligowski2024multimodalevaluationand pages 7-9, borella2024wagnersyndromenovel pages 3-4)

**Prophylactic intervention remains individualized and unproven at population level.** A Portuguese family reported prophylactic scleral buckling for high-risk peripheral traction, with no detected detachments over **1–2 years** in those monitored; its design cannot determine how many detachments were prevented. A 2024 case report combined bilateral silicone encircling bands with focal temporal laser in a high-risk **9-year-old**; both retinas remained attached at **2.5 years**, but acuity declined from **20/25 initially to 20/40** and a cataract began developing. The authors identify surgical risks including induced myopia, cataract and family burden; this single case cannot establish net benefit. The 2025 specialty review states that no standardized prophylactic regimen has been established for Wagner syndrome. Evidence for prophylaxis in *Stickler syndrome* must not be transferred as a demonstrated treatment effect in VCAN disease. (araujo2018wagnersyndromeanatomic pages 2-4, borella2024wagnersyndromenovel pages 1-3, borella2024wagnersyndromenovel pages 3-4, ghoraba2025hereditaryvitreoretinopathiesmolecular pages 3-5)

No **VCAN-specific approved pharmacotherapy**, established pharmacogenomic rule, gene replacement/editing, antisense or other RNA therapy, cell therapy, targeted molecular drug, immunotherapy or disease-specific randomized trial was identified in the searched literature and clinical-trial records. Thus there is no justified VCAN-specific treatment-response rate or NCT identifier to report. Anti-inflammatory or glaucoma therapy, if needed, would address the separately diagnosed ocular complication rather than the inherited etiology. Suggested intervention concepts for later *NCIT lookup* are retinal-detachment repair, pars plana vitrectomy, scleral buckling, retinal laser photocoagulation, cataract extraction and low-vision rehabilitation; **NCIT identifiers were not verified**, so none are assigned. No disease-specific CHEBI drug annotation is warranted. (ghoraba2025hereditaryvitreoretinopathiesmolecular pages 3-5, szeligowski2024multimodalevaluationand pages 7-9, brezin2011anewvcanversican pages 8-9)

## 13. Prevention

**Primary:** there is no proven environmental or vaccine-based measure that prevents an inherited pathogenic *VCAN* allele from causing disease. Offer genetic counseling about dominant transmission and, when a familial pathogenic variant is established, discuss reproductive options such as prenatal or preimplantation testing according to individual preferences and available services—not as population screening. **Secondary:** examine and, where appropriate, genetically test at-risk relatives, including asymptomatic children; monitor high-risk retinal adhesions and promptly assess new flashes, floaters, a visual curtain or vision loss. **Tertiary:** treat documented retinal breaks or detachment and address cataract, glaucoma and reduced functional vision. Prophylactic buckling/laser is an individualized specialist decision because comparative evidence in Wagner syndrome is lacking. No disease-specific chemoprophylaxis, infectious prophylaxis or immunization applies. (araujo2018wagnersyndromeanatomic pages 4-7, borella2024wagnersyndromenovel pages 3-4, ghoraba2025hereditaryvitreoretinopathiesmolecular pages 3-5)

## 14. Other species and natural disease

*VCAN/Vcan* biology is studied in vertebrates, but the retrieved evidence did **not** establish a spontaneously occurring, molecularly confirmed counterpart of **human VCAN Wagner syndrome** in a companion-animal breed or wildlife population. Consequently, no breed/VBO identifier, veterinary prevalence, animal-specific causal variant or zoonotic transmission should be asserted. This is a noninfectious hereditary disorder; **zoonosis is not applicable**. Numeric **NCBITaxon** and orthologous NCBI Gene IDs were not independently checked. (szeligowski2024multimodalevaluationand pages 9-9, islam2020versicanadynamic pages 2-4)

## 15. Model organisms and experimental systems

**Mouse, mechanistic rather than fully validated disease model:** a cited **2022 conference abstract** reports that deficiency of versican's **GAG-α domain** causes retinal rosettes and detachment in the mouse eye; the 2024 authors also summarize abnormal outer retinal layers and detachment in murine *Vcan* models. Crucially, GAG-α/exon-7 deficiency is **not the same molecular lesion** as the typical human exon-8/GAG-β splice defect, and a conference abstract is weaker evidence than a fully characterized, peer-reviewed Wagner knock-in model. Other mouse retinal-degeneration models in a 2022 expression atlas show retinal versican distribution or changes but model **other genes**, not VCAN Wagner syndrome. Human patient lymphocytes supplied experimentally confirmed splicing assays, while recombinant MMP/FRET substrates tested one possible protein-processing consequence *in vitro*. No validated disease-specific zebrafish, patient-derived retinal organoid, iPSC rescue, targeted *VCAN* knock-in or treatment-screening model was established in the retrieved sources. Appropriate future model validation would compare human-relevant exon-8 splicing, vitreous structure, retinal traction, retinal electrophysiology and age-dependent detachment—not retinal rosettes alone. (szeligowski2024multimodalevaluationand pages 9-9, szeligowski2024multimodalevaluationand pages 5-7, zhong2022anovelsplicing pages 2-4, tang2019vcancanonicalsplicesite pages 1-2)

### Knowledge-base annotation boundary

Only the **user-specified MONDO:0007740 (VCAN-related vitreoretinopathy)** is supplied here as a disease ontology CURIE; its label is taken from the supplied target, not an independently queried MONDO release. Exact **HP, GO, CL, UBERON, CHEBI, NCIT, HGNC and NCBITaxon** identifiers and labels could not be verified from retrieved ontology records. The named phenotypes, processes, anatomical sites, cell-type candidates, interventions and model organisms above are therefore **mapping candidates, not fabricated CURIE assignments**. The high-priority evidence items for database import are the exact variant/transcript findings, family-specific denominators, clinical imaging and ERG observations, and explicit limitations of cross-tissue RNA or single-case prophylaxis. (zhong2022anovelsplicing pages 2-4, li2020identificationofnovel pages 5-9, szeligowski2024multimodalevaluationand media 49324f72, borella2024wagnersyndromenovel pages 3-4)

References

1. (li2020identificationofnovel pages 1-3): Songshan Li, Mengke Li, Limei Sun, Xiujuan Zhao, Ting Zhang, Li Huang, Sijian Huang, Chonglin Chen, Zhirong Wang, and Xiaoyan Ding. Identification of novel copy number variations of vcan gene in three chinese families with wagner disease. Genes, 11:992, Aug 2020. URL: https://doi.org/10.3390/genes11090992, doi:10.3390/genes11090992. This article has 8 citations.

2. (araujo2018wagnersyndromeanatomic pages 1-2): Joana R. Araújo, João Tavares-Ferreira, Sérgio Estrela-Silva, Paulo Rocha, Elisete Brandão, Pedro Alves Faria, Fernando Falcão-Reis, and Amândio Rocha-Sousa. Wagner syndrome: anatomic, functional and genetic characterization of a portuguese family. Graefe's Archive for Clinical and Experimental Ophthalmology, 256:163-171, Oct 2017. URL: https://doi.org/10.1007/s00417-017-3800-0, doi:10.1007/s00417-017-3800-0. This article has 25 citations.

3. (ghoraba2025hereditaryvitreoretinopathiesmolecular pages 3-5): Hashem H. Ghoraba, Jonathan Sears, and Elias I. Traboulsi. Hereditary vitreoretinopathies: molecular diagnosis, clinical presentation and management. Clinical & Experimental Ophthalmology, 53:281-291, Jan 2025. URL: https://doi.org/10.1111/ceo.14494, doi:10.1111/ceo.14494. This article has 14 citations and is from a peer-reviewed journal.

4. (szeligowski2024multimodalevaluationand pages 2-5): Tomasz Szeligowski, Jasmina Cehajic-Kapetanovic, Shabnam Raji, Ravi Purohit, Hoda Amin, Chetan K. Patel, and Kanmin Xue. Multimodal evaluation and management of wagner syndrome—three patients from an affected family. Genes, 15:1178, Sep 2024. URL: https://doi.org/10.3390/genes15091178, doi:10.3390/genes15091178. This article has 6 citations.

5. (zhong2022anovelsplicing pages 2-4): J. Zhong, Jie-Feng Shi, Xiaotian Zhang, K. Xu, Xiao-hui Zhang, Yue Xie, and Yang Li. A novel splicing variant of vcan identified in a chinese family initially diagnosed with familial exudative vitreoretinopathy. Molecular Genetics & Genomic Medicine, Nov 2022. URL: https://doi.org/10.1002/mgg3.2083, doi:10.1002/mgg3.2083. This article has 6 citations and is from a peer-reviewed journal.

6. (zhong2022anovelsplicing pages 1-2): J. Zhong, Jie-Feng Shi, Xiaotian Zhang, K. Xu, Xiao-hui Zhang, Yue Xie, and Yang Li. A novel splicing variant of vcan identified in a chinese family initially diagnosed with familial exudative vitreoretinopathy. Molecular Genetics & Genomic Medicine, Nov 2022. URL: https://doi.org/10.1002/mgg3.2083, doi:10.1002/mgg3.2083. This article has 6 citations and is from a peer-reviewed journal.

7. (ghoraba2025hereditaryvitreoretinopathiesmolecular pages 5-6): Hashem H. Ghoraba, Jonathan Sears, and Elias I. Traboulsi. Hereditary vitreoretinopathies: molecular diagnosis, clinical presentation and management. Clinical & Experimental Ophthalmology, 53:281-291, Jan 2025. URL: https://doi.org/10.1111/ceo.14494, doi:10.1111/ceo.14494. This article has 14 citations and is from a peer-reviewed journal.

8. (tang2019vcancanonicalsplicesite pages 1-2): Peter H. Tang, Gabriel Velez, Stephen H. Tsang, Alexander G. Bassuk, and Vinit B. Mahajan. <i>vcan</i>canonical splice site mutation is associated with vitreoretinal degeneration and disrupts an mmp proteolytic site. Jan 2019. URL: https://doi.org/10.1167/iovs.18-25624, doi:10.1167/iovs.18-25624. This article has 29 citations.

9. (borella2024wagnersyndromenovel pages 1-3): Ysé Borella, Claire-Marie Dhaenens, Olivier Grunewald, and Georges Caputo. Wagner syndrome: novel vcan variant and prophylactic management with encircling band and retinopexy. Jun 2024. URL: https://doi.org/10.1016/j.ajoc.2024.102061, doi:10.1016/j.ajoc.2024.102061. This article has 12 citations.

10. (matczynska2024wholeexomeanalysisfor pages 1-2): Ewa Matczyńska, Robert Szymańczak, Katarzyna Stradomska, Przemysław Łyszkiewicz, Maria Jędrzejowska, Karolina Kamińska, Marta Beć-Gajowniczek, Ewa Suchecka, Marek Zagulski, Marta Wiącek, Edward Wylęgała, Anna Machalińska, Małgorzata Mossakowska, Monika Puzianowska-Kuźnicka, Sławomir Teper, and Anna Boguszewska-Chachulska. Whole-exome analysis for polish caucasian patients with retinal dystrophies and the creation of a reference genomic database for the polish population. Genes, 15:1011, Aug 2024. URL: https://doi.org/10.3390/genes15081011, doi:10.3390/genes15081011. This article has 4 citations.

11. (borella2024wagnersyndromenovel pages 3-4): Ysé Borella, Claire-Marie Dhaenens, Olivier Grunewald, and Georges Caputo. Wagner syndrome: novel vcan variant and prophylactic management with encircling band and retinopexy. Jun 2024. URL: https://doi.org/10.1016/j.ajoc.2024.102061, doi:10.1016/j.ajoc.2024.102061. This article has 12 citations.

12. (matczynska2024wholeexomeanalysisfor pages 7-9): Ewa Matczyńska, Robert Szymańczak, Katarzyna Stradomska, Przemysław Łyszkiewicz, Maria Jędrzejowska, Karolina Kamińska, Marta Beć-Gajowniczek, Ewa Suchecka, Marek Zagulski, Marta Wiącek, Edward Wylęgała, Anna Machalińska, Małgorzata Mossakowska, Monika Puzianowska-Kuźnicka, Sławomir Teper, and Anna Boguszewska-Chachulska. Whole-exome analysis for polish caucasian patients with retinal dystrophies and the creation of a reference genomic database for the polish population. Genes, 15:1011, Aug 2024. URL: https://doi.org/10.3390/genes15081011, doi:10.3390/genes15081011. This article has 4 citations.

13. (zhong2022anovelsplicing pages 4-6): J. Zhong, Jie-Feng Shi, Xiaotian Zhang, K. Xu, Xiao-hui Zhang, Yue Xie, and Yang Li. A novel splicing variant of vcan identified in a chinese family initially diagnosed with familial exudative vitreoretinopathy. Molecular Genetics & Genomic Medicine, Nov 2022. URL: https://doi.org/10.1002/mgg3.2083, doi:10.1002/mgg3.2083. This article has 6 citations and is from a peer-reviewed journal.

14. (zhong2022anovelsplicing pages 6-8): J. Zhong, Jie-Feng Shi, Xiaotian Zhang, K. Xu, Xiao-hui Zhang, Yue Xie, and Yang Li. A novel splicing variant of vcan identified in a chinese family initially diagnosed with familial exudative vitreoretinopathy. Molecular Genetics & Genomic Medicine, Nov 2022. URL: https://doi.org/10.1002/mgg3.2083, doi:10.1002/mgg3.2083. This article has 6 citations and is from a peer-reviewed journal.

15. (li2020identificationofnovel pages 3-5): Songshan Li, Mengke Li, Limei Sun, Xiujuan Zhao, Ting Zhang, Li Huang, Sijian Huang, Chonglin Chen, Zhirong Wang, and Xiaoyan Ding. Identification of novel copy number variations of vcan gene in three chinese families with wagner disease. Genes, 11:992, Aug 2020. URL: https://doi.org/10.3390/genes11090992, doi:10.3390/genes11090992. This article has 8 citations.

16. (li2020identificationofnovel pages 5-9): Songshan Li, Mengke Li, Limei Sun, Xiujuan Zhao, Ting Zhang, Li Huang, Sijian Huang, Chonglin Chen, Zhirong Wang, and Xiaoyan Ding. Identification of novel copy number variations of vcan gene in three chinese families with wagner disease. Genes, 11:992, Aug 2020. URL: https://doi.org/10.3390/genes11090992, doi:10.3390/genes11090992. This article has 8 citations.

17. (araujo2018wagnersyndromeanatomic pages 2-4): Joana R. Araújo, João Tavares-Ferreira, Sérgio Estrela-Silva, Paulo Rocha, Elisete Brandão, Pedro Alves Faria, Fernando Falcão-Reis, and Amândio Rocha-Sousa. Wagner syndrome: anatomic, functional and genetic characterization of a portuguese family. Graefe's Archive for Clinical and Experimental Ophthalmology, 256:163-171, Oct 2017. URL: https://doi.org/10.1007/s00417-017-3800-0, doi:10.1007/s00417-017-3800-0. This article has 25 citations.

18. (araujo2018wagnersyndromeanatomic pages 4-7): Joana R. Araújo, João Tavares-Ferreira, Sérgio Estrela-Silva, Paulo Rocha, Elisete Brandão, Pedro Alves Faria, Fernando Falcão-Reis, and Amândio Rocha-Sousa. Wagner syndrome: anatomic, functional and genetic characterization of a portuguese family. Graefe's Archive for Clinical and Experimental Ophthalmology, 256:163-171, Oct 2017. URL: https://doi.org/10.1007/s00417-017-3800-0, doi:10.1007/s00417-017-3800-0. This article has 25 citations.

19. (brezin2011anewvcanversican pages 5-6): AP Brézin, B Nedelec, A Barjol, and PR Rothschild. A new vcan/versican splice acceptor site mutation in a french wagner family associated with vascular and inflammatory ocular features. Unknown journal, 2011.

20. (bigoni2019homozygousrecessiveversican pages 1-2): Stefania Bigoni, Marcella Neri, Chiara Scotton, Roberto Farina, Patrizia Sabatelli, Chongyi Jiang, Jianguo Zhang, Maria Sofia Falzarano, Rachele Rossi, Davide Ognibene, Rita Selvatici, Francesca Gualandi, Dieter Bosshardt, Paolo Perri, Claudio Campa, Francesco Brancati, Marco Salvatore, Maria Chiara De Stefano, Domenica Taruscio, Leonardo Trombelli, Mingyan Fang, and Alessandra Ferlini. Homozygous recessive versican missense variation is associated with early teeth loss in a pakistani family. Frontiers in Genetics, Jan 2019. URL: https://doi.org/10.3389/fgene.2018.00723, doi:10.3389/fgene.2018.00723. This article has 6 citations and is from a peer-reviewed journal.

21. (szeligowski2024multimodalevaluationand pages 5-7): Tomasz Szeligowski, Jasmina Cehajic-Kapetanovic, Shabnam Raji, Ravi Purohit, Hoda Amin, Chetan K. Patel, and Kanmin Xue. Multimodal evaluation and management of wagner syndrome—three patients from an affected family. Genes, 15:1178, Sep 2024. URL: https://doi.org/10.3390/genes15091178, doi:10.3390/genes15091178. This article has 6 citations.

22. (zhong2022anovelsplicing pages 8-9): J. Zhong, Jie-Feng Shi, Xiaotian Zhang, K. Xu, Xiao-hui Zhang, Yue Xie, and Yang Li. A novel splicing variant of vcan identified in a chinese family initially diagnosed with familial exudative vitreoretinopathy. Molecular Genetics & Genomic Medicine, Nov 2022. URL: https://doi.org/10.1002/mgg3.2083, doi:10.1002/mgg3.2083. This article has 6 citations and is from a peer-reviewed journal.

23. (rothschild2013afamilywith pages 2-4): PR Rothschild, AP Brézin, and B Nedelec. A family with wagner syndrome with uveitis and a new versican mutation. Unknown journal, 2013.

24. (szeligowski2024multimodalevaluationand pages 7-9): Tomasz Szeligowski, Jasmina Cehajic-Kapetanovic, Shabnam Raji, Ravi Purohit, Hoda Amin, Chetan K. Patel, and Kanmin Xue. Multimodal evaluation and management of wagner syndrome—three patients from an affected family. Genes, 15:1178, Sep 2024. URL: https://doi.org/10.3390/genes15091178, doi:10.3390/genes15091178. This article has 6 citations.

25. (islam2020versicanadynamic pages 2-4): Shamima Islam and Hideto Watanabe. Versican: a dynamic regulator of the extracellular matrix. Journal of Histochemistry & Cytochemistry, 68:763-775, Sep 2020. URL: https://doi.org/10.1369/0022155420953922, doi:10.1369/0022155420953922. This article has 130 citations and is from a peer-reviewed journal.

26. (li2020identificationofnovel pages 9-10): Songshan Li, Mengke Li, Limei Sun, Xiujuan Zhao, Ting Zhang, Li Huang, Sijian Huang, Chonglin Chen, Zhirong Wang, and Xiaoyan Ding. Identification of novel copy number variations of vcan gene in three chinese families with wagner disease. Genes, 11:992, Aug 2020. URL: https://doi.org/10.3390/genes11090992, doi:10.3390/genes11090992. This article has 8 citations.

27. (tang2019vcancanonicalsplicesite pages 7-8): Peter H. Tang, Gabriel Velez, Stephen H. Tsang, Alexander G. Bassuk, and Vinit B. Mahajan. <i>vcan</i>canonical splice site mutation is associated with vitreoretinal degeneration and disrupts an mmp proteolytic site. Jan 2019. URL: https://doi.org/10.1167/iovs.18-25624, doi:10.1167/iovs.18-25624. This article has 29 citations.

28. (brezin2011anewvcanversican pages 8-9): AP Brézin, B Nedelec, A Barjol, and PR Rothschild. A new vcan/versican splice acceptor site mutation in a french wagner family associated with vascular and inflammatory ocular features. Unknown journal, 2011.

29. (szeligowski2024multimodalevaluationand media 49324f72): Tomasz Szeligowski, Jasmina Cehajic-Kapetanovic, Shabnam Raji, Ravi Purohit, Hoda Amin, Chetan K. Patel, and Kanmin Xue. Multimodal evaluation and management of wagner syndrome—three patients from an affected family. Genes, 15:1178, Sep 2024. URL: https://doi.org/10.3390/genes15091178, doi:10.3390/genes15091178. This article has 6 citations.

30. (szeligowski2024multimodalevaluationand pages 9-9): Tomasz Szeligowski, Jasmina Cehajic-Kapetanovic, Shabnam Raji, Ravi Purohit, Hoda Amin, Chetan K. Patel, and Kanmin Xue. Multimodal evaluation and management of wagner syndrome—three patients from an affected family. Genes, 15:1178, Sep 2024. URL: https://doi.org/10.3390/genes15091178, doi:10.3390/genes15091178. This article has 6 citations.

## Artifacts

- [Edison artifact artifact-00](VCAN-Related_Vitreoretinopathy-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000038 As requested, here is a tightly cropped image of Figure 1B, which illustrates the VCAN exon 8 deletion and the various versican iso](VCAN-Related_Vitreoretinopathy-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 10 |
| On topic | 5 |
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
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:143200` (1 mention)
- `OMIM:118661` (1 mention)

1 of 3 terms resolved to a current term; the rest could not be looked up either way.