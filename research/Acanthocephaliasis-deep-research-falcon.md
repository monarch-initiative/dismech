---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-14T17:49:33.069311'
end_time: '2026-12-14T17:57:24.613981'
duration_seconds: 471.54
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Acanthocephaliasis
  mondo_id: MONDO:0000295
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Acanthocephala caused disease or disorder; Acanthocephala disease or disorder;
    Acanthocephala infectious disease; disease caused by Acanthocephala; disease due
    to Acanthocephala; infection by Acanthocephala; infection by thorny-headed worm
provider_config:
  trajectory_id: 532460a2-b51b-49fe-a582-bda1b3c621eb
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 532460a2-b51b-49fe-a582-bda1b3c621eb
trajectory_id: 532460a2-b51b-49fe-a582-bda1b3c621eb
answer_status: successful
citation_count: 57
reference_validation:
  total_references: 17
  verified: 17
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 17
  on_topic: 4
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
  path: Acanthocephaliasis-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Acanthocephaliasis-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000040 I have found both Figure 2 and Figure
    3 as requested. Figure 2 displays unstained eggs of Moniliformis moniliformis,
    measuring appr'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Acanthocephaliasis
- **MONDO ID:** MONDO:0000295 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Acanthocephala caused disease or disorder; Acanthocephala disease or disorder; Acanthocephala infectious disease; disease caused by Acanthocephala; disease due to Acanthocephala; infection by Acanthocephala; infection by thorny-headed worm
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Acanthocephaliasis** covering all of the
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

# Acanthocephaliasis: disease-characteristics research report

**Disease identity and causal gene.** Acanthocephaliasis (**MONDO:0000295**, identifier supplied for this entry) is infection by an acanthocephalan, or thorny-headed worm. **Causal human gene: none recorded or established.** This is an acquired, multispecies parasitic infection, not a Mendelian disorder. Parasite genes used for identification must not be entered as human causal genes. Confirmed human infections include *Moniliformis moniliformis*, *Macracanthorhynchus ingens* and *Bolbosoma nipponicum*; other acanthocephalans have been reported less often. The evidence below distinguishes individual human cases, animal observations and research proposals. (lotfy2020neglectedrarehuman pages 1-2, li2023characterizationofthe pages 1-2, sahar2006achildwith pages 1-2, yamamoto2018mimickingsmallintestinal pages 1-2, chancey2020patentmacracanthorhynchusingens pages 1-1)

## 1. Disease information and identifiers

The defining feature of these obligately parasitic worms is an eversible, hook-bearing **proboscis** used to anchor to host tissue. Many human infections involve the small intestine; humans are usually accidental hosts. Relevant alternative names are **acanthocephalan infection**, **infection by thorny-headed worm** and **acanthocephalan disease**. *Moniliformiasis* denotes infection specifically with *Moniliformis*, not every form of acanthocephaliasis. (lotfy2020neglectedrarehuman pages 1-2, mathison2018asystematicoverview pages 29-30)

**Knowledge-base identifiers:** MONDO:0000295 is the supplied disease identifier. No disease-specific OMIM entry or causal-gene entry was supplied or established by the retrieved literature. An Orphanet identifier, exact ICD-10/ICD-11 assignment and MeSH accession were **not verified**; assigning a broad intestinal-parasite code as though it were a confirmed disease-specific code would be misleading. This report synthesizes published patient-level case reports and aggregated disease-level reviews; it does **not** describe a linked EHR cohort or an individual patient's record. (lotfy2020neglectedrarehuman pages 1-2, mathison2018asystematicoverview pages 29-30)

## 2. Etiology, risk and protective factors

**Infectious cause.** Definitive vertebrate hosts shed eggs containing an acanthor. An arthropod ingests the egg; development proceeds through acanthella to the infective **cystacanth**. Eating the infected arthropod transmits terrestrial species. For example, *M. moniliformis* commonly cycles through rodents and cockroaches or beetles; *M. hirudinaceus* through suids and beetles; and *M. ingens* through raccoons and millipedes. Some cycles also involve a vertebrate paratenic host. These are species-dependent routes, not direct person-to-person transmission. (lotfy2020neglectedrarehuman pages 1-2, mathison2018asystematicoverview pages 29-30, chancey2020patentmacracanthorhynchusingens pages 1-1)

For marine species, crustaceans are intermediate hosts, fish may carry juvenile *Bolbosoma* or *Corynosoma* as paratenic hosts, and marine mammals are definitive hosts. **Not every acanthocephalan found in fish is a human pathogen:** worms that mature in the fish intestine must not automatically be designated zoonotic. The documented Japanese *B. nipponicum* patient had eaten sashimi days before detection, supporting—but not proving for that particular meal—the foodborne route. (buchmann2024fishacanthocephalansas pages 1-3, buchmann2024fishacanthocephalansas pages 3-5, yamamoto2018mimickingsmallintestinal pages 1-2)

**Exposure risks:** ingestion of infected insects, particularly by young children who mouth arthropods; consumption of raw or inadequately treated fish carrying zoonotic juvenile stages; and ecological proximity to infected definitive and intermediate hosts. A 20-month-old patient was repeatedly seen eating cockroaches, whereas the 17-month-old Ohio patient's family reported arthropods in her mouth. Neither residence near pigs nor eating pork **alone** establishes infection: the relevant infective stage is ordinarily in an arthropod or paratenic host. (sahar2006achildwith pages 1-2, chancey2020patentmacracanthorhynchusingens pages 1-1, lotfy2020neglectedrarehuman pages 2-3)

**Protection:** prevent ingestion of potentially infected arthropods and appropriately heat-treat or freeze fish intended to be eaten raw, following applicable food-safety requirements. The European Food Safety Authority's **2024** assessment identifies heating and freezing as the most effective established parasite-inactivation methods for fishery products; its conclusions address fish parasites broadly rather than providing an acanthocephalan-specific clinical efficacy trial. Neither smoking, alcohol, exercise, a specific nutrient nor a toxin has an established disease-specific association in the retrieved human literature. **No protective or susceptibility human allele, gene–environment interaction or validated host-genetic risk model is established.** (koutsoumanis2024re‐evaluationofcertain pages 1-3, yamamoto2018mimickingsmallintestinal pages 1-2)

## 3. Phenotypes and functional impact

Clinical expression is **variable**: infection may be incidentally detected or may cause substantial intestinal disease. The following are **suggested HPO concept labels for curation**, not verified disease-specific HPO mappings or population frequencies:

- **Worm passage in stool**—observable clinical sign; recurrent over approximately two months in the Saudi toddler, and adult-worm passage with eggs in the Ohio toddler. Consider the nearest HPO concept for a parasitic stool finding, with manual terminology review. Neither child had an established population-frequency denominator. (sahar2006achildwith pages 1-2, chancey2020patentmacracanthorhynchusingens pages 1-1)
- **Decreased appetite** and **pruritus** (specifically perianal itching)—symptoms in the Saudi patient; transient or persistent during the reported course, without documented growth impairment. Suggested HPO labels: *Poor appetite* and *Pruritus*. (sahar2006achildwith pages 1-2)
- **Abdominal pain**, sometimes an acute abdomen; **diarrhea**, **vomiting**, **nausea**, **fever**, **weight loss** or **bloody stool**—reported manifestations across different parasites and case literature, **not** universal features. Suggested HPO labels: *Abdominal pain*, *Diarrhea*, *Vomiting*, *Nausea*, *Fever*, *Weight loss* and *Hematochezia*. Severe pain can prevent ordinary activity and prompt hospitalization or surgery; no disease-specific quality-of-life score was located. (mathison2018asystematicoverview pages 29-30, lotfy2020neglectedrarehuman pages 2-3)
- **Intestinal ulceration, obstruction or perforation; peritonitis**—uncommon but important clinical/pathological complications; suggested HPO concept labels *Intestinal ulcer*, *Intestinal obstruction*, *Intestinal perforation* and *Peritonitis*, subject to ontology confirmation. Earlier *Bolbosoma* cases presented with acute abdomen, whereas complete removal of an incidentally found jejunal worm in 2018 left only a small erosion. (buchmann2024fishacanthocephalansas pages 3-5, yamamoto2018mimickingsmallintestinal pages 1-2, lotfy2020neglectedrarehuman pages 2-3)
- **Eosinophilia/leukocytosis**—possible laboratory abnormalities, **not required** for diagnosis. The Saudi child had no eosinophils on differential, and the asymptomatic Japanese patient had no eosinophilia. Suggested HPO labels *Eosinophilia* and *Leukocytosis* only when actually observed in the relevant patient. Perianal redness is an observed physical sign in the Saudi case. (mathison2018asystematicoverview pages 29-30, sahar2006achildwith pages 1-2, yamamoto2018mimickingsmallintestinal pages 1-2)

There are **no defensible percentages of affected humans for individual phenotypes**, standardized severity grades, measured EQ-5D/SF-36 outcomes, or established behavioral or neuropsychiatric disease phenotype. Apparent behavioral changes in infected **cockroaches** concern the intermediate host, not human patients. (tosic2024firstrecordof pages 1-4, lotfy2020neglectedrarehuman pages 2-3)

The following comparison anchors the disease entry in actual case-level evidence rather than transferring animal prevalence estimates to humans. (sahar2006achildwith pages 1-2, yamamoto2018mimickingsmallintestinal pages 1-2, chancey2020patentmacracanthorhynchusingens pages 1-1, sgroi2021comparativeimmunologymicrobiology pages 1-2)

| Source/type and date | Host/parasite | Exact findings | Interpretation/limitation |
|---|---|---|---|
| Saudi clinical case, July–August 2006; DOI: [10.5144/0256-4947.2006.321](https://doi.org/10.5144/0256-4947.2006.321) | 20-month-old girl; *Moniliformis moniliformis* | Recurrent worm passage, perianal pruritus and poor appetite; no eosinophilia. Adult female measured 133 × 2 mm; eggs measured 100 × 65 µm and had three envelopes and internal hooks. Mebendazole 100 mg twice daily for 3 days was repeated one week later; stool examinations at 2, 4 and 6 weeks were negative. (sahar2006achildwith pages 1-2) | Single case supporting morphological diagnosis and a reported treatment outcome—not an efficacy rate. |
| Japanese clinical case, May 2018; DOI: [10.1053/j.gastro.2017.08.020](https://doi.org/10.1053/j.gastro.2017.08.020) | 37-year-old man; *Bolbosoma nipponicum* | An asymptomatic 20-mm worm was discovered during double-balloon enteroscopy and removed from the jejunum. Histology showed a cephalic bulb, proboscis receptacle and cuticular spines; parasite ITS1 sequence had greater than 99% homology with *B. nipponicum*. (yamamoto2018mimickingsmallintestinal pages 1-2) | Single incidental infection; illustrates possible under-recognition and the utility of endoscopic removal plus molecular identification. |
| Ohio clinical case, published December 2020 in a 2021 issue; DOI: [10.1093/ofid/ofaa641](https://doi.org/10.1093/ofid/ofaa641) | 17-month-old girl; *Macracanthorhynchus ingens* | Asymptomatic patent infection with stool eggs and a 12.5-cm adult female. Parasite COX1 sequence showed 99% homology with the reference. Pyrantel pamoate 11 mg/kg base was given twice, 2 weeks apart; stool was egg-negative about 4 weeks later. (chancey2020patentmacracanthorhynchusingens pages 1-2, chancey2020patentmacracanthorhynchusingens pages 1-1) | One of four confirmed published pediatric cases summarized by the authors; repeat testing or adult recovery is needed to exclude spurious egg passage. |
| Italian veterinary primary study, online December 4, 2023; 2024 volume; DOI: [10.1016/j.cimid.2023.102110](https://doi.org/10.1016/j.cimid.2023.102110) | One wild boar; 24 adult *Macracanthorhynchus hirudinaceus* | Fourteen females and ten males were attached in the small intestine. Severe granulomatous enteritis included necrosis, eosinophilic and neutrophilic granulocytes, epithelioid macrophages, activated fibroblasts and invading proboscides; cox1 supported identification. (sgroi2021comparativeimmunologymicrobiology pages 1-2, sgroi2021comparativeimmunologymicrobiology pages 2-4) | Direct animal-host histopathology—not human mechanistic or prevalence evidence. |
| Serbian veterinary short communication, 2024; DOI: [10.5937/KgJSci2401163T](https://doi.org/10.5937/KgJSci2401163T) | Three *Apodemus* mice; *M. moniliformis* | Adults were identified morphologically in one *A. agrarius* and two *A. flavicollis*; one measured male was 47.75 × 1.2 mm. (tosic2024firstrecordof pages 1-4) | First Serbian record in these mouse species. The total number sampled was not reported in the extracted passage, so prevalence cannot be calculated; no humans were studied. |
| Indonesian veterinary primary study, February 2024; DOI: [10.13057/biodiv/d250210](https://doi.org/10.13057/biodiv/d250210) | 51 wild-caught Javan spitting cobras; morphologically identified acanthocephalans | Animal infection prevalence was 47.05%; 56 parasites were recovered—11 from muscle, 28 from viscera and 17 from subcutaneous tissue. (edila2024acomprehensivestudy pages 1-2) | **Animal prevalence only**; specimens were not molecularly identified as a named zoonotic species, and the study provides no human prevalence or transmission estimate. |
| Parasite mitogenomics study, online November 13, 2023; 2024 volume; DOI: [10.1017/S0031182023001099](https://doi.org/10.1017/S0031182023001099) | Parasite material; *B. nipponicum* and *Corynosoma villosum* | Complete mitochondrial genomes measured 14,296 bp and 14,241 bp, respectively; each contained 36 genes and two non-coding regions. Twelve mitochondrial protein-coding genes supported a sister relationship between the genera. (li2023characterizationofthe pages 1-2) | Parasite-identification and phylogenetic markers—not human causal genes, susceptibility loci, validated patient biomarkers or clinically proven treatment targets. |


*Table: Selected case-level and primary-study evidence distinguishing confirmed human infections from animal surveillance and parasite-genomics findings. Animal prevalence and parasite genes must not be interpreted as human prevalence or host genetic causation.*

## 4. Genetic and molecular information

**Human causal genes, HGNC annotations, OMIM gene IDs, pathogenic variants, ACMG classifications, allele frequencies, somatic/germline distinctions, modifier alleles, chromosomal anomalies, epigenetic lesions and inheritance:** **not applicable as established causes** of this acquired infection. A lack of a known association should not be converted into a claim that human immunity can never affect susceptibility. No clinically validated host-genetic modifier, pharmacogenomic marker, transcriptomic signature, proteomic diagnostic or disease-specific methylation signature was found in the examined evidence. (lotfy2020neglectedrarehuman pages 1-2, li2023characterizationofthe pages 1-2, schmidt2022identificationofantiparasitic pages 1-2)

**Parasite molecular identification is a different field.** In the Ohio case, sequencing approximately 580 bases of parasite mitochondrial **COX-I/cox1** gave **99% homology** to an *M. ingens* reference, resolving an initial stool-egg identification of *M. hirudinaceus*. In Japan, sequencing parasite **ITS1** from an endoscopic specimen gave **>99% homology** to *B. nipponicum*. These are parasite taxonomic markers, not pathogenic variants in the child's or adult's genome. (yamamoto2018mimickingsmallintestinal pages 1-2, chancey2020patentmacracanthorhynchusingens pages 1-2, chancey2020patentmacracanthorhynchusingens pages 1-1)

**Recent research:** Li and colleagues, first published online **13 November 2023** in a 2024 *Parasitology* volume, described mitochondrial genomes of *B. nipponicum* (**14,296 bp**) and *Corynosoma villosum* (**14,241 bp**), each with **36 genes** and two noncoding regions. Twelve parasite mitochondrial protein-coding genes informed phylogeny. This creates reference data for species identification; it does not establish a human molecular mechanism or a clinically validated assay. DOI: https://doi.org/10.1017/S0031182023001099. (li2023characterizationofthe pages 1-2)

## 5. Environmental and infectious-agent information

Risk is shaped chiefly by **food handling, arthropod ingestion and host ecology**, rather than a documented pollutant-induced human mechanism. Relevant taxa include *M. moniliformis*, *M. ingens*, *M. hirudinaceus*, *B. nipponicum* and reported *Corynosoma* species; identifications made only to genus must remain genus-level. A 2023 specialist opinion describes acanthocephalans' capacity to accumulate contaminants as a potential **environmental-biomonitoring application**, not proof that pollutants cause human acanthocephaliasis. DOI: https://doi.org/10.1051/parasite/2023026; published **22 June 2023**. (lotfy2020neglectedrarehuman pages 1-2, li2023characterizationofthe pages 1-2, perrotminnot2023hookingthescientific pages 1-2)

## 6. Mechanism and pathophysiology

**Ordered causal chain—human disease unless marked otherwise:** (lotfy2020neglectedrarehuman pages 1-2, mathison2018asystematicoverview pages 29-30, yamamoto2018mimickingsmallintestinal pages 1-2, chancey2020patentmacracanthorhynchusingens pages 1-1, sgroi2021comparativeimmunologymicrobiology pages 2-4)

1. **Ingestion** of a cystacanth-bearing arthropod or infected paratenic host **leads to** a viable acanthocephalan reaching the intestinal tract. The vehicle depends on parasite species. (lotfy2020neglectedrarehuman pages 1-2, mathison2018asystematicoverview pages 29-30, yamamoto2018mimickingsmallintestinal pages 1-2)
2. **Release of the juvenile and extension of its hook-bearing proboscis lead to** attachment to small-intestinal mucosa; attachment is directly documented endoscopically in the Japanese case. (yamamoto2018mimickingsmallintestinal pages 1-2)
3. **Proboscis insertion leads to** local erosion or ulceration; **branch A:** superficial attachment **results in** little or no clinical disturbance, as in the 2018 Japanese patient. **Branch B:** deeper penetration **leads to** tissue injury and local inflammation. Specific immune-cell composition at human lesions is incompletely characterized; extrapolation from infected boars is **inferred**, not directly demonstrated in people. (yamamoto2018mimickingsmallintestinal pages 1-2, sgroi2021comparativeimmunologymicrobiology pages 2-4, mowlavi2006veryhighlyprevalent pages 2-4)
4. **Deep injury and host inflammation can lead to** granulomatous enteritis, pain and, in severe reports, obstruction, bleeding, perforation or peritonitis. In one naturally infected Italian boar, **24 *M. hirudinaceus*** and invading proboscides coincided with necrotizing granulomas containing eosinophils, neutrophils, epithelioid macrophages and activated fibroblasts; analogous cellular details in humans remain **inferred**. (buchmann2024fishacanthocephalansas pages 3-5, yamamoto2018mimickingsmallintestinal pages 1-2, sgroi2021comparativeimmunologymicrobiology pages 1-2, sgroi2021comparativeimmunologymicrobiology pages 2-4)
5. **Branch C:** survival and sexual maturation in a permissive accidental human host **can result in** passage of adults and/or eggs; confirmed worm-plus-egg passage occurred in the Saudi and Ohio children. **Branch D:** absent maturation, or tissue-embedded infection, **can result in** negative or uninformative stool testing; this diagnostic consequence is an inference from parasite biology and reported cases, not a quantified test-sensitivity estimate. (sahar2006achildwith pages 1-2, yamamoto2018mimickingsmallintestinal pages 1-2, chancey2020patentmacracanthorhynchusingens pages 1-2)

The **upstream** process is exposure and attachment; epithelial injury and inflammation are **downstream**, followed by symptoms or complications. Wild-boar pathology directly documents villus destruction, epithelial erosion, edema, necrosis, lymphocytes, eosinophils and occasional full-wall penetration, but does not establish their frequencies in humans. The parasite lacks a digestive tract and takes up nutrients through its body wall; that observation is parasite biology, **not** a demonstrated host metabolic deficiency. There is no verified disease-specific human Wnt/MAPK/mTOR/PI3K-AKT pathway, defective human protein, oxidative-stress biomarker, host epigenetic alteration, single-cell atlas, spatial transcriptomic dataset, CRISPR screen or integrated human multi-omic mechanism to annotate. (lotfy2020neglectedrarehuman pages 1-2, schmidt2022identificationofantiparasitic pages 1-2, sgroi2021comparativeimmunologymicrobiology pages 2-4, mowlavi2006veryhighlyprevalent pages 2-4)

**Candidate ontological labels—not validated disease annotations:** GO biological processes *inflammatory response*, *wound healing* and *response to parasitic organism*; GO cellular components *plasma membrane* and *extracellular region* for the attachment interface; CL cell labels *intestinal epithelial cell*, *eosinophil*, *neutrophil*, *macrophage*, *fibroblast* and *lymphocyte*. The immune-cell list is supported **directly in boar tissue**, not comprehensively mapped in infected human tissue. Numerical GO/CL accession IDs were not verified and should be assigned only after ontology lookup. (yamamoto2018mimickingsmallintestinal pages 1-2, sgroi2021comparativeimmunologymicrobiology pages 2-4, mowlavi2006veryhighlyprevalent pages 2-4)

## 7. Anatomy and localization

The principal human organ is the **small intestine**, including documented **jejunum** and **ileum** involvement; the mucosa, lamina propria, submucosa, muscular wall and occasionally serosa or peritoneal cavity can become relevant as penetration deepens. Ectopic human reports are exceptional and must not be generalized into a common multisystem phenotype. The 2018 patient's jejunal lesion was about **20 mm** as a worm-like endoscopic object, not a measured 20-mm ulcer. No characteristic right/left lateralization is established. Suggested UBERON labels for curator validation are *small intestine*, *jejunum*, *ileum*, *intestinal mucosa* and *peritoneal cavity*; exact accession numbers and cell-compartment-level disease associations were not verified. (yamamoto2018mimickingsmallintestinal pages 1-2, lotfy2020neglectedrarehuman pages 2-3, mowlavi2006veryhighlyprevalent pages 2-4)

## 8. Temporal development

There is **no genetically fixed age of onset**: documented patients include a 17-month-old Ohio child, a 20-month-old Saudi child and a 37-year-old Japanese adult. Symptoms can be absent, prolonged worm passage can occur over months, or a complicated lesion can present acutely. In the Saudi case, repeated passage preceded assessment by approximately two months, the first treatment produced only temporary clearance, and post-retreatment stool checks were negative at **2, 4 and 6 weeks**. The Ohio child had negative stool testing about **four weeks after completing treatment**. These are observations in individuals, **not** a validated incubation-period distribution, stage system, remission rate or lifelong disease course. (sahar2006achildwith pages 1-2, yamamoto2018mimickingsmallintestinal pages 1-2, chancey2020patentmacracanthorhynchusingens pages 1-2, chancey2020patentmacracanthorhynchusingens pages 1-1)

## 9. Inheritance and population epidemiology

**Inheritance, penetrance, anticipation, mosaicism, founder effects, consanguinity, carrier frequency and variant geography:** not applicable to a confirmed non-Mendelian infectious cause. Available human reports are sparse and geographically scattered; a 2020 review described sporadic occurrence outside particular reported Chinese foci. Young children's arthropod-mouthing behavior helps explain several US pediatric cases, but **neither a global incidence/prevalence per 100,000 nor a reliable sex ratio or age-specific risk estimate is established**. The Ohio authors summarized **four published confirmed *M. ingens* pediatric cases**, a case-report count rather than a population numerator with surveillance denominator. (lotfy2020neglectedrarehuman pages 1-2, chancey2020patentmacracanthorhynchusingens pages 2-3, chancey2020patentmacracanthorhynchusingens pages 1-1)

Animal statistics **must not be copied into human epidemiology**: a 2006 Iranian investigation detected *M. hirudinaceus* worms in **32/50 wild boars (64%)**; a February **2024** Indonesian survey recorded acanthocephalans in **47.05% of 51 wild-caught cobras**. The latter did not molecularly establish a human-infective parasite species. A Serbian **2024** report found adult *M. moniliformis* in **three individual *Apodemus* mice**, but its extracted account supplies no overall rodent-sampling denominator for calculating prevalence. (tosic2024firstrecordof pages 1-4, edila2024acomprehensivestudy pages 1-2, mowlavi2006veryhighlyprevalent pages 2-4)

## 10. Diagnosis

**Practical approach.** Obtain exposure history and examine any passed worm or repeated stool samples for eggs; assess abdominal symptoms and complications. Preserve suitable worm material for expert morphological analysis and, where feasible, molecular species confirmation. Stool findings alone can be misleading: eggs may be absent and environmentally ingested eggs might pass **spuriously**. In the Ohio patient, the initial egg report named *M. hirudinaceus*; proboscis/hook morphology and parasite **cox1** sequencing established *M. ingens*. Expert parasitology consultation is warranted for ambiguous samples. (sahar2006achildwith pages 1-2, chancey2020patentmacracanthorhynchusingens pages 1-2, chancey2020patentmacracanthorhynchusingens pages 2-3, chancey2020patentmacracanthorhynchusingens pages 1-1)

**Microscopy and pathology.** The Saudi specimen was a **133-mm** beaded/pseudosegmented adult female, with approximately **100 × 65-µm eggs** having three envelopes and internal hooks; examination revealed a retracted, hook-bearing proboscis. The primary paper's cropped **Figure 2** shows the characteristic egg, and **Figure 3** the proboscis. The Ohio case had textured embryonated eggs averaging **91.1 × 50.1 µm**, a **12.5-cm** adult female, and a **583-µm-wide** proboscis. Distinguish these findings from *Ascaris* and other helminths by examining hooks and internal anatomy; *Macracanthorhynchus* eggs alone do not reliably separate *M. ingens* from *M. hirudinaceus*. (mathison2018asystematicoverview pages 29-30, sahar2006achildwith pages 1-2, chancey2020patentmacracanthorhynchusingens pages 1-1, sahar2006achildwith media 05c40f2b, sahar2006achildwith media cd903bf5)

**Endoscopy and molecular confirmation.** In the Japanese adult, double-balloon enteroscopy found a firmly attached **20-mm** jejunal worm, which was removed; histology plus parasite ITS1 sequencing established *B. nipponicum*. Imaging or urgent surgical assessment becomes pertinent **when clinically indicated** for suspected obstruction, perforation or peritonitis, not as routine tests for asymptomatic patients. No validated routine human acanthocephalan serology, established circulating biomarker, genomic screening test, WES/WGS indication, karyotype/CMA/FISH indication, or RNA/proteomic/metabolomic diagnostic is established in the cited material. There is no population-based or newborn screening program. The differential includes other intestinal helminths, anisakiasis after raw fish, and non-parasitic causes of an acute abdomen. (tosic2024firstrecordof pages 4-5, buchmann2024fishacanthocephalansas pages 3-5, yamamoto2018mimickingsmallintestinal pages 1-2, tosic2024firstrecordof pages 1-4)

## 11. Outcomes and prognosis

Complete resolution was documented after **two** three-day mebendazole courses in the Saudi patient; Ohio stool examinations were negative following pyrantel, and the endoscopically treated Japanese patient had an unremarkable course. Conversely, published cases and reviews document potentially serious ulceration, bowel obstruction or perforation and peritonitis. **No reliable overall cure, recurrence, mortality, five-year survival, life-expectancy, disability or quality-of-life estimate is available.** Lesion depth and timely recognition are clinically plausible determinants of outcome, not validated prognostic-model variables. (buchmann2024fishacanthocephalansas pages 3-5, mathison2018asystematicoverview pages 29-30, sahar2006achildwith pages 1-2, yamamoto2018mimickingsmallintestinal pages 1-2, chancey2020patentmacracanthorhynchusingens pages 1-2)

## 12. Treatment and implementation

**Reported, not trial-validated options:**

- **Mebendazole**: the Saudi child received **100 mg twice daily for three days**, repeated one week later after initial recurrence; follow-up stool samples became negative. Earlier pediatric *M. ingens* cases were also reported as treated with mebendazole. This cannot establish a species-independent optimal regimen. Suggested NCIT intervention label: *mebendazole treatment*, accession unverified. (sahar2006achildwith pages 1-2, chancey2020patentmacracanthorhynchusingens pages 2-3)
- **Pyrantel pamoate**: the Ohio patient received **11 mg/kg pyrantel base**, two doses separated by two weeks, with subsequent egg-negative stool specimens; earlier cases were treated with pyrantel. A 2024 marine-parasite review reports symptom improvement after pyrantel in a *Corynosoma* case, but controlled efficacy and adverse-event rates are unavailable. Suggested NCIT label: *pyrantel pamoate treatment*, accession unverified. (chancey2020patentmacracanthorhynchusingens pages 1-2, chancey2020patentmacracanthorhynchusingens pages 2-3, buchmann2024fishacanthocephalansas pages 5-6)
- **Other agents:** reviews mention albendazole, ivermectin, niclosamide or piperazine in particular settings or historical reports. They are **not** interchangeable evidence-backed first-line recommendations for every acanthocephalan species, and reviewed sources do not provide reliable comparative efficacy, optimal-dose or toxicity estimates for this disease. Chemical suggestions should not be misrepresented as proven targeted therapies. (mathison2018asystematicoverview pages 29-30, chancey2020patentmacracanthorhynchusingens pages 2-3, lotfy2020neglectedrarehuman pages 3-5)
- **Endoscopic removal** can be definitive for an accessible attached worm, as in the Japanese case. **Urgent surgical management** is indicated by clinical findings such as perforation, obstruction or peritonitis, not by a positive stool test alone. Symptom control, hydration/nutrition when needed and post-treatment parasitological reassessment are reasonable clinical measures; there is no disease-specific rehabilitation protocol. Suggested NCIT intervention labels: *endoscopic removal* and *surgical repair*, IDs unverified. (buchmann2024fishacanthocephalansas pages 3-5, sahar2006achildwith pages 1-2, yamamoto2018mimickingsmallintestinal pages 1-2, chancey2020patentmacracanthorhynchusingens pages 1-2)

**Experimental work:** a **2022** fish-parasite multi-omics study computationally nominated **11 parasite protein targets** and compounds including tadalafil, pranazepide, piketoprofen, heliomycin and derquantel. These are **virtual-screening candidates for fish acanthocephalans**, not treatments tested or recommended for human acanthocephaliasis. No acanthocephaliasis-specific gene, cell, RNA or immunotherapy, approved vaccine, pharmacogenomic regimen or relevant interventional clinical trial was established. A registry search's apparent hit **NCT06711861** is an observational study of bacterial ***Streptobacillus moniliformis*** rat-bite fever—not parasitic ***Moniliformis moniliformis***—and must be excluded. (schmidt2022identificationofantiparasitic pages 1-2, NCT06711861 chunk 1)

## 13. Prevention

**Primary:** avoid swallowing potentially infected insects; reduce opportunities for toddlers to ingest cockroaches or millipedes; use safe fish-handling practices and appropriate heating or freezing for fish eaten raw. In food production, improving animal husbandry and reducing arthropod access to contaminated host feces address the life cycle **in principle**, rather than constituting a tested human-control program. EFSA's **April 2024** opinion supports heat and freezing for fish parasites generally, while cautioning that evidence for other processing approaches varies by parasite and product. **No acanthocephaliasis vaccine or established medication prophylaxis** was identified. (lotfy2020neglectedrarehuman pages 1-2, sahar2006achildwith pages 1-2, koutsoumanis2024re‐evaluationofcertain pages 1-3, lotfy2020neglectedrarehuman pages 3-5)

**Secondary:** consider targeted examination of symptomatic exposed persons or passed worms and repeat stool assessment after treatment when appropriate; **no recommended population-wide screening or genetic carrier screening** was found. **Tertiary:** promptly investigate severe abdominal pain, bleeding or peritoneal signs to limit complications. Genetic counseling, prenatal testing and preimplantation testing have no disease-specific role. (sahar2006achildwith pages 1-2, yamamoto2018mimickingsmallintestinal pages 1-2, chancey2020patentmacracanthorhynchusingens pages 1-2, chancey2020patentmacracanthorhynchusingens pages 2-3)

## 14. Other species, natural disease and transmission

Natural vertebrate hosts differ by parasite. Rats and other rodents are prominent hosts of *M. moniliformis*; raccoons are important hosts of *M. ingens*; pigs and wild boars host *M. hirudinaceus*; seals and whales maintain certain *Corynosoma* and *Bolbosoma* cycles. In **2024**, Italian researchers documented **24 adult *M. hirudinaceus*** and granulomatous enteritis in one wild boar; Serbian researchers documented *M. moniliformis* in one *Apodemus agrarius* and two *A. flavicollis*; and a Turkish study identified *Pachysentis* in preserved material from one red fox. Finding *Pachysentis* in a fox does **not** establish that species as a cause of human infection. These studies have veterinary and One Health relevance, not human prevalence denominators. (ozturk2024acanthocephalaspeciesof pages 1-2, buchmann2024fishacanthocephalansas pages 3-5, tosic2024firstrecordof pages 1-4, sgroi2021comparativeimmunologymicrobiology pages 1-2)

Suggested host taxonomy labels for database **verification** are *Homo sapiens*, *Sus scrofa*, *Rattus norvegicus*, *Procyon lotor*, *Vulpes vulpes*, *Apodemus agrarius*, *A. flavicollis* and, where discussing the Indonesian animal survey, *Naja sputatrix*. Exact NCBI Taxonomy accessions and breed/VBO accessions were not verified; no breed-specific predisposition or host orthologous causal gene is implicated. Zoonosis requires an infective stage and a viable exposure route, not simply proximity to an infected vertebrate. (lotfy2020neglectedrarehuman pages 1-2, edila2024acomprehensivestudy pages 1-2, tosic2024firstrecordof pages 1-4, sgroi2021comparativeimmunologymicrobiology pages 1-2)

## 15. Model organisms and research gaps

Naturally infected rodents and suids permit study of life cycles and attachment-associated intestinal pathology. The **2006** Iranian wild-boar study found intestinal worms in **32/50 animals**, including deep proboscis penetration, epithelial damage and eosinophil-rich inflammation; the **2024** Italian boar study documented granulomatous enteritis in one animal. Three fish-infecting acanthocephalan species and their fish hosts were used in a computational multi-omics target-discovery workflow. These are **ecological, natural-infection or computational models**, not validated genetic mouse models of a human monogenic condition. They reproduce aspects of parasite biology or host injury, but do not establish the human frequency, drug response or immune-cell composition of any phenotype. No disease-specific knockout, knock-in, humanized mouse, organoid or iPSC model was verified. (schmidt2022identificationofantiparasitic pages 1-2, sgroi2021comparativeimmunologymicrobiology pages 1-2, mowlavi2006veryhighlyprevalent pages 2-4)

**Knowledge-base curation priorities:** record parasite species and certainty of identification; distinguish patent intestinal infection from incidental attachment or uncertain/spurious egg passage; preserve case-level ages and observed negatives; flag animal-only statistics; and leave unverified ontology accession numbers, PMIDs, ICD codes, treatment response rates and human prevalence blank rather than inventing them. The cited accessible sources supply **DOIs and publication dates**, but their retrieved text did **not** reliably supply PMIDs; DOI links below are therefore the verifiable publication links. (li2023characterizationofthe pages 1-2, chancey2020patentmacracanthorhynchusingens pages 1-2, chancey2020patentmacracanthorhynchusingens pages 1-1, mathison2018asystematicoverview pages 29-30)

### Exact quotations from accessible abstracts and reports

- **Human case, Ohio, published December 2020 / 2021 issue:** “We report an asymptomatic 17-month-old who passed eggs and an adult *Macracanthorhynchus ingens* worm, indicating parasite maturation and reproduction.” DOI: https://doi.org/10.1093/ofid/ofaa641. (chancey2020patentmacracanthorhynchusingens pages 1-1)
- **Human case, Saudi Arabia, July–August 2006, abstract:** “The child completely recovered with two courses of mebendazole, 3 days each, administered one week apart.” DOI: https://doi.org/10.5144/0256-4947.2006.321. (sahar2006achildwith pages 1-2)
- **Human case, Japan, May 2018, case text:** “His clinical course was unremarkable despite the presence of the parasite.” This followed endoscopic removal and molecular identification of *B. nipponicum*. DOI: https://doi.org/10.1053/j.gastro.2017.08.020. (yamamoto2018mimickingsmallintestinal pages 1-2)
- **Animal primary study, online 4 December 2023 / 2024 volume, abstract:** “The boar’s intestine displayed granulomatous enteritis due to 24 helminths (14 females, 10 males).” DOI: https://doi.org/10.1016/j.cimid.2023.102110. This quote concerns a **boar, not a patient**. (sgroi2021comparativeimmunologymicrobiology pages 1-2)
- **Authoritative food-safety opinion, adopted 13 March 2024:** “Freezing and heating continue to be the most efficient methods to kill parasites in fishery products.” DOI: https://doi.org/10.2903/j.efsa.2024.8719. The opinion addresses fish-borne parasites collectively. (koutsoumanis2024re‐evaluationofcertain pages 1-3)

References

1. (lotfy2020neglectedrarehuman pages 1-2): Wael Lotfy. Neglected rare human parasitic infections: part iii: acanthocephaliasis. ArXiv, pages 0-0, Dec 2020. URL: https://doi.org/10.21608/puj.2020.47335.1090, doi:10.21608/puj.2020.47335.1090. This article has 9 citations.

2. (li2023characterizationofthe pages 1-2): Dai-Xuan Li, Rui-Jia Yang, Hui-Xia Chen, T. Kuzmina, T. Spraker, and Liang Li. Characterization of the complete mitochondrial genomes of the zoonotic parasites bolbosoma nipponicum and corynosoma villosum (acanthocephala: polymorphida) and the molecular phylogeny of the order polymorphida. Parasitology, 151:45-57, Nov 2023. URL: https://doi.org/10.1017/s0031182023001099, doi:10.1017/s0031182023001099. This article has 15 citations and is from a peer-reviewed journal.

3. (sahar2006achildwith pages 1-2): Makki M. Sahar, Tariq A. Madani, Ibrahim Z. Al Mohsen, and Edna L. Almodovar. A child with an acanthocephalan infection. Annals of Saudi Medicine, 26:321-324, Jul 2006. URL: https://doi.org/10.5144/0256-4947.2006.321, doi:10.5144/0256-4947.2006.321. This article has 24 citations and is from a peer-reviewed journal.

4. (yamamoto2018mimickingsmallintestinal pages 1-2): Shuji Yamamoto, Minoru Yamada, and Kazuyoshi Matsumura. Mimicking small intestinal anisakiasis. Gastroenterology, 154:e9-e10, May 2018. URL: https://doi.org/10.1053/j.gastro.2017.08.020, doi:10.1053/j.gastro.2017.08.020. This article has 5 citations and is from a highest quality peer-reviewed journal.

5. (chancey2020patentmacracanthorhynchusingens pages 1-1): Rebecca J Chancey, Sarah G H Sapp, Mark Fox, Henry S Bishop, MacKevin Ndubuisi, Marcos de Almeida, Susan P Montgomery, and Blaise Congeni. Patent macracanthorhynchus ingens infection in a 17-month-old child, ohio. Open forum infectious diseases, 8 2:ofaa641, Dec 2020. URL: https://doi.org/10.1093/ofid/ofaa641, doi:10.1093/ofid/ofaa641. This article has 8 citations and is from a peer-reviewed journal.

6. (mathison2018asystematicoverview pages 29-30): Blaine A Mathison and Bobbi S Pritt. A systematic overview of zoonotic helminth infections in north america. Laboratory Medicine, 49:e61–e93, Jul 2018. URL: https://doi.org/10.1093/labmed/lmy029, doi:10.1093/labmed/lmy029. This article has 39 citations.

7. (buchmann2024fishacanthocephalansas pages 1-3): Kurt Buchmann and A. M. Karami. Fish acanthocephalans as potential human pathogens. Current Clinical Microbiology Reports, 11:99-106, Mar 2024. URL: https://doi.org/10.1007/s40588-024-00226-9, doi:10.1007/s40588-024-00226-9. This article has 12 citations.

8. (buchmann2024fishacanthocephalansas pages 3-5): Kurt Buchmann and A. M. Karami. Fish acanthocephalans as potential human pathogens. Current Clinical Microbiology Reports, 11:99-106, Mar 2024. URL: https://doi.org/10.1007/s40588-024-00226-9, doi:10.1007/s40588-024-00226-9. This article has 12 citations.

9. (lotfy2020neglectedrarehuman pages 2-3): Wael Lotfy. Neglected rare human parasitic infections: part iii: acanthocephaliasis. ArXiv, pages 0-0, Dec 2020. URL: https://doi.org/10.21608/puj.2020.47335.1090, doi:10.21608/puj.2020.47335.1090. This article has 9 citations.

10. (koutsoumanis2024re‐evaluationofcertain pages 1-3): Konstantinos Koutsoumanis, Ana Allende, Avelino Alvarez‐Ordóñez, Sara Bover‐Cid, Marianne Chemaly, Alessandra De Cesare, Lieve Herman, Friederike Hilbert, Roland Lindqvist, Maarten Nauta, Romolo Nonno, Luisa Peixe, Giuseppe Ru, Marion Simmons, Panagiotis Skandamis, Elisabetta Suffredini, Kurt Buchmann, Mercedes Careche, Arne Levsen, Simonetta Mattiucci, Ivona Mladineo, Maria João Santos, Rubén Barcia‐Cruz, Alesandro Broglia, Kateryna Chuzhakina, Sonagnon Martin Goudjihounde, Beatriz Guerra, Winy Messens, Irene Muñoz Guajardo, and Declan Bolton. Re‐evaluation of certain aspects of the efsa scientific opinion of april 2010 on risk assessment of parasites in fishery products, based on new scientific data. part 1: tors1–3. EFSA Journal, Apr 2024. URL: https://doi.org/10.2903/j.efsa.2024.8719, doi:10.2903/j.efsa.2024.8719. This article has 68 citations and is from a peer-reviewed journal.

11. (tosic2024firstrecordof pages 1-4): Božana Tošić, Borislav Čabrilo, Milan Miljević, Marija Rajičić, Branka Bajić, Ivana Budinski, and Olivera Bjelić-Čabrilo. First record of moniliformis moniliformis (bremser, 1811) (moniliformida: moniliformidae) in mice of the genus apodemus kaup, 1829 (rodentia: muridae) in serbia. Kragujevac Journal of Science, 46:163-167, Jan 2024. URL: https://doi.org/10.5937/kgjsci2401163t, doi:10.5937/kgjsci2401163t. This article has 0 citations.

12. (sgroi2021comparativeimmunologymicrobiology pages 1-2): G Sgroi, N D'Alessio, and A Varcasia. Comparative immunology, microbiology and infectious diseases. Unknown journal, 2021.

13. (chancey2020patentmacracanthorhynchusingens pages 1-2): Rebecca J Chancey, Sarah G H Sapp, Mark Fox, Henry S Bishop, MacKevin Ndubuisi, Marcos de Almeida, Susan P Montgomery, and Blaise Congeni. Patent macracanthorhynchus ingens infection in a 17-month-old child, ohio. Open forum infectious diseases, 8 2:ofaa641, Dec 2020. URL: https://doi.org/10.1093/ofid/ofaa641, doi:10.1093/ofid/ofaa641. This article has 8 citations and is from a peer-reviewed journal.

14. (sgroi2021comparativeimmunologymicrobiology pages 2-4): G Sgroi, N D'Alessio, and A Varcasia. Comparative immunology, microbiology and infectious diseases. Unknown journal, 2021.

15. (edila2024acomprehensivestudy pages 1-2): RYANKA EDILA, MUSTOFA HELMI EFFENDI, LUCIA TRI SUWANTI, HYUCK-KEUN KWON, ADITYA YUDHANA, APRIL HARI WARDHANA, and ANISA ALHADA. A comprehensive study on the occurrence rate and morphology characteristics of the acanthocephalan parasite in javan spitting cobra (naja sputatrix) in sidoarjo, indonesia. Biodiversitas Journal of Biological Diversity, Feb 2024. URL: https://doi.org/10.13057/biodiv/d250210, doi:10.13057/biodiv/d250210. This article has 2 citations.

16. (schmidt2022identificationofantiparasitic pages 1-2): Hanno Schmidt, Katharina Mauer, Manuel Glaser, Bahram Sayyaf Dezfuli, Sören Lukas Hellmann, Ana Lúcia Silva Gomes, Falk Butter, Rebecca C. Wade, Thomas Hankeln, and Holger Herlyn. Identification of antiparasitic drug targets using a multi-omics workflow in the acanthocephalan model. BMC Genomics, Sep 2022. URL: https://doi.org/10.1186/s12864-022-08882-1, doi:10.1186/s12864-022-08882-1. This article has 11 citations and is from a peer-reviewed journal.

17. (perrotminnot2023hookingthescientific pages 1-2): Marie-Jeanne Perrot-Minnot, Camille-Sophie Cozzarolo, Omar Amin, Daniel Barčák, Alexandre Bauer, Vlatka Filipović Marijić, Martín García-Varela, Jesús Servando Hernández-Orts, T.T. Yen Le, Milen Nachev, Martina Orosová, Thierry Rigaud, Sara Šariri, Rémi Wattier, Florian Reyda, and Bernd Sures. Hooking the scientific community on thorny-headed worms: interesting and exciting facts, knowledge gaps and perspectives for research directions on acanthocephala. Parasite, Jun 2023. URL: https://doi.org/10.1051/parasite/2023026, doi:10.1051/parasite/2023026. This article has 55 citations and is from a peer-reviewed journal.

18. (mowlavi2006veryhighlyprevalent pages 2-4): G. Mowlavi, J. Massoud, I. Mobedi, Shahram Solaymani-Mohammadi, Mohammad Gharagozlou, and Santiago Mas-Coma. Very highly prevalent macracanthorhynchus hirudinaceus infection of wild boar sus scrofa in khuzestan province, south-western iran. Helminthologia, 43:86-91, Jun 2006. URL: https://doi.org/10.2478/s11687-006-0017-x, doi:10.2478/s11687-006-0017-x. This article has 38 citations and is from a peer-reviewed journal.

19. (chancey2020patentmacracanthorhynchusingens pages 2-3): Rebecca J Chancey, Sarah G H Sapp, Mark Fox, Henry S Bishop, MacKevin Ndubuisi, Marcos de Almeida, Susan P Montgomery, and Blaise Congeni. Patent macracanthorhynchus ingens infection in a 17-month-old child, ohio. Open forum infectious diseases, 8 2:ofaa641, Dec 2020. URL: https://doi.org/10.1093/ofid/ofaa641, doi:10.1093/ofid/ofaa641. This article has 8 citations and is from a peer-reviewed journal.

20. (sahar2006achildwith media 05c40f2b): Makki M. Sahar, Tariq A. Madani, Ibrahim Z. Al Mohsen, and Edna L. Almodovar. A child with an acanthocephalan infection. Annals of Saudi Medicine, 26:321-324, Jul 2006. URL: https://doi.org/10.5144/0256-4947.2006.321, doi:10.5144/0256-4947.2006.321. This article has 24 citations and is from a peer-reviewed journal.

21. (sahar2006achildwith media cd903bf5): Makki M. Sahar, Tariq A. Madani, Ibrahim Z. Al Mohsen, and Edna L. Almodovar. A child with an acanthocephalan infection. Annals of Saudi Medicine, 26:321-324, Jul 2006. URL: https://doi.org/10.5144/0256-4947.2006.321, doi:10.5144/0256-4947.2006.321. This article has 24 citations and is from a peer-reviewed journal.

22. (tosic2024firstrecordof pages 4-5): Božana Tošić, Borislav Čabrilo, Milan Miljević, Marija Rajičić, Branka Bajić, Ivana Budinski, and Olivera Bjelić-Čabrilo. First record of moniliformis moniliformis (bremser, 1811) (moniliformida: moniliformidae) in mice of the genus apodemus kaup, 1829 (rodentia: muridae) in serbia. Kragujevac Journal of Science, 46:163-167, Jan 2024. URL: https://doi.org/10.5937/kgjsci2401163t, doi:10.5937/kgjsci2401163t. This article has 0 citations.

23. (buchmann2024fishacanthocephalansas pages 5-6): Kurt Buchmann and A. M. Karami. Fish acanthocephalans as potential human pathogens. Current Clinical Microbiology Reports, 11:99-106, Mar 2024. URL: https://doi.org/10.1007/s40588-024-00226-9, doi:10.1007/s40588-024-00226-9. This article has 12 citations.

24. (lotfy2020neglectedrarehuman pages 3-5): Wael Lotfy. Neglected rare human parasitic infections: part iii: acanthocephaliasis. ArXiv, pages 0-0, Dec 2020. URL: https://doi.org/10.21608/puj.2020.47335.1090, doi:10.21608/puj.2020.47335.1090. This article has 9 citations.

25. (NCT06711861 chunk 1):  Multicenter Retrospective Study on Streptobacillus Moniliformis Infections in France. University Hospital, Strasbourg, France. 2024. ClinicalTrials.gov Identifier: NCT06711861

26. (ozturk2024acanthocephalaspeciesof pages 1-2): Mehmet Öztürk and Şinasi Umur. Acanthocephala species of mammals in türkiye and a new species record from foxes. Turkiye parazitolojii dergisi, 48 1:66-71, Mar 2024. URL: https://doi.org/10.4274/tpd.galenos.2023.92063, doi:10.4274/tpd.galenos.2023.92063. This article has 1 citations.

## Artifacts

- [Edison artifact artifact-00](Acanthocephaliasis-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000040 I have found both Figure 2 and Figure 3 as requested. Figure 2 displays unstained eggs of Moniliformis moniliformis, measuring appr](Acanthocephaliasis-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 17 |
| On topic | 4 |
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