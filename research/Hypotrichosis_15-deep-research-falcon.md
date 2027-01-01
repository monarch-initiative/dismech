---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-31T15:32:46.575962'
end_time: '2026-12-31T15:36:50.631385'
duration_seconds: 244.06
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypotrichosis 15
  mondo_id: MONDO:0859341
  category: Mendelian
  causal_genes: C3orf52
  omim_id: OMIM:620177
  synonyms: not recorded
provider_config:
  trajectory_id: 0de3a6b5-3357-466e-8da5-e934ae935b2e
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 0de3a6b5-3357-466e-8da5-e934ae935b2e
trajectory_id: 0de3a6b5-3357-466e-8da5-e934ae935b2e
answer_status: successful
citation_count: 12
reference_validation:
  total_references: 7
  verified: 7
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 7
  on_topic: 3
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
  - OMIM:620177
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Hypotrichosis_15-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Hypotrichosis_15-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000017 Figure 1 from the document includes (b)
    a patient photograph showing sparse scalp hair (hypotrichosis), (c) scalp histopathology
    de'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypotrichosis 15
- **MONDO ID:** MONDO:0859341 (if available)
- **Causal gene(s):** C3orf52
- **OMIM:** OMIM:620177
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypotrichosis 15** covering all of the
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

# Hypotrichosis 15: disease-characteristics research report

**Hypotrichosis 15 is a rare, nonsyndromic, autosomal-recessive hair disorder caused by biallelic loss-of-function variants in *C3orf52*.** Its defining published presentation is localized sparse scalp hair, sometimes accompanied by sparse eyebrows and eyelashes. The disease-specific human evidence remains small: the original investigation described **four affected people in two families**. Throughout this report, observations in those families are distinguished from findings in cultured cells and from research on other genes that can cause superficially similar hair disorders. (OpenTargets Search: Hypotrichosis 15-C3orf52, malki2020lossoffunctionvariantsin pages 1-2, malki2020lossoffunctionvariantsin pages 3-5)

The following table summarizes the principal observations and their limits before the individual disease characteristics are discussed.

| Evidence type | Exact observation | Interpretation/limit | Source PMID and DOI |
|---|---|---|---|
| Human genetics and cohort | Four affected individuals from two families carried homozygous nonsense variants in **C3ORF52**. Family 1 comprised two siblings of healthy, unrelated Hispanic parents with isolated scalp hypotrichosis and **NM_024616.2:c.492T>A (p.Tyr164Ter)**. Family 2 comprised two siblings of healthy, first-cousin Arab Muslim parents with scalp, eyebrow, and eyelash involvement and **c.34G>T (p.Glu12Ter)**; both variants cosegregated with disease. (malki2020lossoffunctionvariantsin pages 3-5) | Foundational human evidence, but only four patients from two families; penetrance, full phenotypic range, and genotype–phenotype correlations cannot be estimated reliably. | Malki et al., *Genetics in Medicine* (2020); PMID: **32336749**; DOI: [10.1038/s41436-020-0794-5](https://doi.org/10.1038/s41436-020-0794-5) |
| Population frequency | **c.492T>A (p.Tyr164Ter)** was present heterozygously in **1/119,840** gnomAD individuals; **c.34G>T (p.Glu12Ter)** was absent from the public population databases examined. (malki2020lossoffunctionvariantsin pages 3-5) | Both are exceptionally rare and consistent with recessive disease. The reported denominator reflects the database release queried in 2020 and is not a current carrier-frequency estimate. | Malki et al. (2020); PMID: **32336749**; DOI: [10.1038/s41436-020-0794-5](https://doi.org/10.1038/s41436-020-0794-5) |
| Clinical phenotype | Scalp hypotrichosis occurred in **4/4 (100%)** reported patients; isolated scalp disease occurred in Family 1 (**2/4 overall**), whereas scalp, eyebrow, and eyelash involvement occurred in Family 2 (**2/4 overall**). (malki2020lossoffunctionvariantsin pages 3-5) | Frequencies are descriptive fractions from the discovery cohort, not population estimates. Detailed onset, progression, body-hair findings, and standardized quality-of-life measurements were not available in the retrieved evidence. | Malki et al. (2020); PMID: **32336749**; DOI: [10.1038/s41436-020-0794-5](https://doi.org/10.1038/s41436-020-0794-5) |
| Histopathology | One affected scalp biopsy showed **reduced hair-follicle density**, predominance of **vellus follicles**, and **no inflammation or fibrosis**. (malki2020lossoffunctionvariantsin pages 3-5) | Supports a non-scarring, follicular-development/growth abnormality, but the observation derives from a single biopsy and cannot establish universal pathology. | Malki et al. (2020); PMID: **32336749**; DOI: [10.1038/s41436-020-0794-5](https://doi.org/10.1038/s41436-020-0794-5) |
| Tissue expression and protein interaction | C3ORF52 and lipase H (**LIPH**) partially colocalized in the hair-follicle inner root sheath; wild-type C3ORF52 associated with LIPH by coimmunoprecipitation, whereas interaction was not detected with the p.Tyr164Ter construct. (malki2020lossoffunctionvariantsin pages 5-7) | Direct cellular evidence that C3ORF52 supports the LIPH pathway; coimmunoprecipitation and colocalization do not alone define the interaction interface or in-vivo stoichiometry. | Malki et al. (2020); PMID: **32336749**; DOI: [10.1038/s41436-020-0794-5](https://doi.org/10.1038/s41436-020-0794-5) |
| Variant protein localization | Wild-type C3ORF52 localized to the plasma membrane. The p.Tyr164Ter protein predominantly colocalized with the endoplasmic-reticulum marker PDI, while p.Glu12Ter protein was undetectable. Patient RNA and immunostaining were markedly reduced. (malki2020lossoffunctionvariantsin pages 5-7) | Supports loss of function through absent protein or defective trafficking. Reduced RNA is compatible with nonsense-mediated decay, but NMD was not directly demonstrated with an inhibition or transcript-stability assay. | Malki et al. (2020); PMID: **32336749**; DOI: [10.1038/s41436-020-0794-5](https://doi.org/10.1038/s41436-020-0794-5) |
| Lipid-signaling function | Mutant C3ORF52 markedly impaired LIPH-mediated lysophosphatidic-acid (**LPA**) biosynthesis; loss of C3ORF52 membrane expression prevented normal LPA production. (malki2020lossoffunctionvariantsin pages 7-8) | Functional cell-based evidence places C3ORF52 upstream of LPA production. The complete PA→LPA→LPAR6 sequence was not experimentally tested at every step in affected human follicles. | Malki et al. (2020); PMID: **32336749**; DOI: [10.1038/s41436-020-0794-5](https://doi.org/10.1038/s41436-020-0794-5) |
| Downstream signaling | Variant C3ORF52 caused a dramatic reduction in keratinocyte **TGF-α release**. The proposed model is C3ORF52-supported LIPH conversion of phosphatidic acid to LPA, followed by LPAR6 signaling and TGF-α/EGFR-dependent hair-follicle morphogenesis. (malki2020lossoffunctionvariantsin pages 7-8) | Reduced TGF-α release was experimentally observed, but LPAR6 activation and every intervening causal link were not directly demonstrated in this study; the full pathway is therefore partly inferred. | Malki et al. (2020); PMID: **32336749**; DOI: [10.1038/s41436-020-0794-5](https://doi.org/10.1038/s41436-020-0794-5) |
| 2023 expert review | A 2023 review classified biallelic loss-of-function **C3orf52** variants among autosomal-recessive woolly-hair disorders and concluded that C3orf52, PA-PLA1α/LIPH, and LPA6/LPAR6 are coexpressed in the inner root sheath and function in a shared lipid-mediator pathway important for inner-root-sheath development and human hair growth. (shimomura2025molecularbasisof pages 2-4) | Authoritative mechanistic synthesis, not a new C3ORF52 patient cohort. Mouse evidence for downstream EGFR and inner-root-sheath keratin regulation concerns the broader PA-PLA1α/LPA/LPA6 pathway and should not be misreported as a C3orf52-specific animal model. | Shimomura, *Keio Journal of Medicine* (published online July 2023); DOI: [10.2302/kjm.2023-0007-IR](https://doi.org/10.2302/kjm.2023-0007-IR) |


*Table: Disease-specific evidence for hypotrichosis 15, separating the four-patient human discovery cohort from cellular functional studies and subsequent expert synthesis. Limitations are explicit to prevent extrapolation from related LIPH-associated disorders.*

## 1. Disease information and identifiers

The verified disease–gene association is **MONDO:0859341 (hypotrichosis 15)**–*C3orf52*; the requested disease catalogue identifier is **OMIM:620177**. The gene is also represented as Ensembl **ENSG00000114529**. “Localized autosomal recessive hypotrichosis” is the descriptive name used by the primary investigators; broader reviews sometimes place *C3orf52* within autosomal-recessive woolly-hair/hypotrichosis, but their discussions of generalized woolly hair should **not** be assumed to describe hypotrichosis 15. The reviewed 2025 article explicitly distinguishes localized *C3orf52*-associated hypotrichosis from generalized woolly hair. No reliably verified disease-specific Orphanet, ICD-10, ICD-11, or MeSH identifier, or additional formal synonym, was available in the retrieved material; these fields should remain unfilled rather than be assigned a code for generic alopecia. This report synthesizes published **aggregated disease-level literature and four reported patients**, not individual electronic health records. (OpenTargets Search: Hypotrichosis 15-C3orf52, malki2020lossoffunctionvariantsin pages 1-2, xie2025diagnosisandtreatment pages 1-2)

## 2. Etiology, risk, protection, and environment

**Established cause:** homozygous, protein-truncating *C3orf52* variants segregated with disease in the two reported families. This supports an autosomal-recessive Mendelian cause, rather than an infectious, toxic, lifestyle-associated, or autoimmune cause. Family history and the presence of two pathogenic alleles are the actionable genetic risk factors; consanguinity increases the chance that relatives inherit the same rare recessive allele but is **not** required, because one reported family had unrelated parents. No disease-specific susceptibility loci, modifier alleles, protective variants, environmental protective factors, or demonstrated gene–environment interactions were identified. Routine avoidance of hair trauma might help preserve fragile hair, but has not been tested as prevention of this genotype-defined disease. (malki2020lossoffunctionvariantsin pages 1-2, malki2020lossoffunctionvariantsin pages 3-5)

## 3. Phenotypes

**Human clinical signs.** Sparse scalp hair was reported in **4/4** affected individuals; **2/4** had scalp involvement without reported eyebrow or eyelash involvement, and **2/4** had scalp, eyebrow, and eyelash involvement. These fractions describe **the discovery families only**, not population frequencies. The investigators describe localized autosomal-recessive hypotrichosis more generally as short, sparse, fragile hair susceptible to breakage, but the retrieved case descriptions do not establish the frequency of each shaft characteristic specifically among these four *C3orf52*-affected individuals. Exact ages at first symptom and assessment, degree of severity, natural history, body-hair involvement, behavioral findings, and per-phenotype quality-of-life scores were not established. The broader hereditary-hair literature notes that hair loss can markedly affect well-being, but no *C3orf52*-specific EQ-5D, SF-36, or other validated score was found. Suggested **concepts for later HPO mapping** are scalp hypotrichosis, sparse eyebrow hair, sparse eyelashes, and abnormal follicular density; **no unverified HP identifier is assigned**. (malki2020lossoffunctionvariantsin pages 1-2, malki2020lossoffunctionvariantsin pages 3-5, shimomura2025molecularbasisof pages 2-4)

**Tissue finding.** A scalp biopsy from **one** affected individual showed fewer follicles, predominance of vellus follicles, and **no inflammation or fibrosis**. This is evidence for a non-scarring follicular abnormality in that sample, not proof that every patient has the same histology. The original paper’s **Figure 1** shows the affected scalp, histopathology, pedigree, and variant positions. (malki2020lossoffunctionvariantsin pages 3-5, malki2020lossoffunctionvariantsin media ddf028d7)

## 4. Genetic and molecular information

The primary study reported two **germline, homozygous nonsense** variants, using transcript **NM_024616.2**: **c.492T>A (p.Tyr164Ter)** in the family with two affected children of unrelated Hispanic parents, and **c.34G>T (p.Glu12Ter)** in the family with two affected children of first-cousin Arab Muslim parents. Both segregated with the phenotype. In the population datasets consulted by the authors, c.492T>A occurred **heterozygously in 1/119,840 individuals**, whereas c.34G>T was absent. These are historical observations from the original analysis, **not** verified current gnomAD frequencies or disease carrier-rate estimates. The paper’s segregation and functional experiments support pathogenic loss of function; an independent, current variant-by-variant ClinVar/ClinGen ACMG classification was not verified here and must not be invented. No disease-specific somatic variant, pathogenic chromosomal rearrangement, modifier gene, epigenetic alteration, or founder allele has been demonstrated. (malki2020lossoffunctionvariantsin pages 3-5, malki2020lossoffunctionvariantsin pages 5-7)

At the protein level, the original report describes a **217-amino-acid C3ORF52 protein** enriched in skin and the follicular inner root sheath. Patient RNA and protein staining were substantially reduced. In expression experiments, p.Glu12Ter protein was undetectable; p.Tyr164Ter showed defective cell-surface localization and increased colocalization with an endoplasmic-reticulum marker. Reduced RNA is **consistent with**, but is not itself a direct demonstration of, nonsense-mediated decay. No separate HGNC identifier was verified for annotation. (malki2020lossoffunctionvariantsin pages 3-5, malki2020lossoffunctionvariantsin pages 5-7)

## 5. Environmental, lifestyle, and infectious information

No pollutant, toxin, radiation exposure, occupational exposure, diet, smoking pattern, medication exposure, or pathogen has been shown to initiate *C3orf52*-associated hypotrichosis. No infectious transmission or zoonotic mechanism applies to the reported inherited condition. These are **evidence gaps**, not proof that external factors can never influence hair appearance or breakage. (malki2020lossoffunctionvariantsin pages 1-2, malki2020lossoffunctionvariantsin pages 3-5)

## 6. Mechanism and pathophysiology

**Ordered causal chain** — “observed” refers to the original human or cell experiments; “inferred” marks an untested disease-specific link:

1. **Biallelic *C3orf52* nonsense variants lead to** markedly reduced C3ORF52 RNA/protein in affected tissue; the p.Glu12Ter construct yields undetectable protein, while p.Tyr164Ter yields defective membrane localization. **Observed**; the specific contribution of nonsense-mediated decay remains inferred. (malki2020lossoffunctionvariantsin pages 3-5, malki2020lossoffunctionvariantsin pages 5-7)
2. **Loss or mislocalization of functional C3ORF52 leads to** impaired association with, and support of, lipase H/*LIPH* in the follicular inner root sheath. Wild-type interaction and loss of detectable interaction for p.Tyr164Ter were **observed in cellular experiments**; the complete interaction dynamics inside affected follicles remain inferred. (malki2020lossoffunctionvariantsin pages 5-7, shimomura2025molecularbasisof pages 2-4)
3. **Impaired lipase-H support leads to** reduced conversion of phosphatidic acid into the signaling lipid lysophosphatidic acid (**LPA**). Reduced LIPH-dependent LPA production with mutant C3ORF52 was **observed in vitro**; its magnitude in patients’ follicles was not measured. (malki2020lossoffunctionvariantsin pages 1-2, malki2020lossoffunctionvariantsin pages 7-8)
4. **Reduced LPA is proposed to lead to** less signaling through the LPA receptor LPAR6/LPA6 and, downstream, altered epidermal-growth-factor-receptor signaling and inner-root-sheath keratin regulation. This receptor-to-keratin segment is a **pathway inference for this disease**: relevant downstream hair-follicle evidence discussed in the 2023 review includes mouse work on the broader LIPH–LPA–LPA6 pathway, **not a *C3orf52* knockout phenotype**. (malki2020lossoffunctionvariantsin pages 1-2, shimomura2025molecularbasisof pages 2-4)
5. **A downstream branch results in** reduced keratinocyte TGF-α release with variant C3ORF52, **observed in vitro**; whether all of this reduction is mediated specifically through LPAR6 was **not established**. (malki2020lossoffunctionvariantsin pages 7-8)
6. **Disrupted follicular signaling is proposed to lead to** reduced normal follicle/hair-shaft development and **results in** predominantly vellus follicles, fewer scalp follicles in one biopsy, and clinically sparse scalp hair, sometimes with sparse brows and lashes. The histological and clinical endpoints are **observed**; the complete biochemical-to-human-phenotype sequence is **inferred**. (malki2020lossoffunctionvariantsin pages 3-5, malki2020lossoffunctionvariantsin pages 7-8)

Thus, the most directly supported molecular relationship is **C3ORF52–LIPH–LPA**, with cellular evidence for altered TGF-α secretion. The biological process centers on inner-root-sheath epithelial cells and lipid-mediator-dependent follicular development, **not** on established inflammation, oxidative damage, immune deficiency, or scarring. Endoplasmic-reticulum retention is relevant to the truncated construct; no disease-specific metabolic signature beyond altered LPA production, epigenetic program, transcriptomic/proteomic/metabolomic/lipidomic patient profile, single-cell atlas, spatial transcriptomic study, or CRISPR screen was identified. Candidate concepts for later GO/CL/CHEBI mapping include phospholipid metabolism, hair-follicle morphogenesis, inner-root-sheath keratinocyte, phosphatidic acid, and lysophosphatidic acid; their numerical ontology identifiers were **not verified**, so none is assigned. (malki2020lossoffunctionvariantsin pages 1-2, malki2020lossoffunctionvariantsin pages 5-7, malki2020lossoffunctionvariantsin pages 7-8, shimomura2025molecularbasisof pages 2-4)

## 7. Anatomical structures affected

**Organ/system:** skin appendages, principally scalp hair follicles; eyebrow and eyelash follicles are also affected in one family. **Tissue/cell:** follicular epithelium, particularly the **inner root sheath**, where C3ORF52 and LIPH were detected. **Subcellular:** functional wild-type protein at the cell surface; the p.Tyr164Ter experimental construct showed abnormal endoplasmic-reticulum colocalization. The scalp involvement was described as localized, but the available evidence does not establish a reproducible left–right asymmetry, specific scalp subregion in every patient, or involvement of other organs. UBERON, CL, and GO cellular-component **concepts** are therefore anatomically useful, but no unverified CURIE is supplied. (malki2020lossoffunctionvariantsin pages 3-5, malki2020lossoffunctionvariantsin pages 5-7, shimomura2025molecularbasisof pages 2-4)

## 8. Temporal development

The primary article characterizes this family of disorders as early-onset inherited hypotrichosis, but **exact onset ages and a patient-level longitudinal course for these four individuals were not established in the retrieved evidence**. The broader woolly-hair syndrome is commonly described as congenital or beginning in infancy; its stated progression must **not** be transferred automatically to this localized *C3orf52* condition. No validated disease stages, annual progression rate, duration-to-remission, spontaneous-remission probability, or time-limited therapeutic window was identified. (malki2020lossoffunctionvariantsin pages 1-2, malki2020lossoffunctionvariantsin pages 3-5, xie2025diagnosisandtreatment pages 1-2)

## 9. Inheritance and population

Segregation in affected siblings with clinically healthy parents supports **autosomal-recessive inheritance**. First-cousin parentage occurred in one family; unrelated parentage in the other. The families were described as Hispanic and Arab Muslim, respectively, but **two families cannot establish ethnic enrichment, founder effects, or a geographic distribution**. The small cohort cannot determine sex ratio, age distribution, penetrance, expressivity beyond the observed difference in hair distribution, germline mosaicism, anticipation, carrier frequency, prevalence per 100,000, or incidence per year. In particular, the **1/119,840** observation for one heterozygous variant is **not** an estimate of overall disease prevalence. (malki2020lossoffunctionvariantsin pages 3-5)

## 10. Diagnostics and differential diagnosis

A reasonable **clinical-to-molecular workflow**, based on how the original families were investigated, is: document the distribution and character of scalp, eyebrow, and eyelash hair; record family history and consanguinity; assess other ectodermal or systemic signs; and perform sequencing that **includes *C3orf52*** when inherited localized hypotrichosis is suspected. The discovery study used exome/direct sequencing and segregation analysis. A targeted familial-variant assay may be practical once a pathogenic family allele is known. A broad inherited-hair-disorder panel, exome sequencing, or genome sequencing can be considered when the genetic diagnosis is unknown, provided *C3orf52* and relevant variant classes are adequately covered. This is a **reasoned testing approach**, not a verified *C3orf52*-specific society guideline or a demonstrated comparison of panel, WES, and WGS diagnostic yields. (malki2020lossoffunctionvariantsin pages 1-2, malki2020lossoffunctionvariantsin pages 3-5, doolan2023areviewof pages 2-3)

**Supportive examinations:** scalp examination and, when clinically warranted, biopsy can identify sparse/vellus follicles and help distinguish scarring or inflammatory alopecia; biopsy is **not molecularly specific**. No disease-specific blood/urine assay, circulating biomarker, required radiographic or electrophysiologic study, omics-based clinical test, formal diagnostic criteria, or validated newborn-screening program was identified. Karyotyping, FISH, mitochondrial testing, and repeat-expansion assays have no established routine role for the reported single-gene nonsense-variant mechanism; copy-number analysis might be considered only if the clinical/genetic investigation specifically warrants it. The differential includes localized alopecias and inherited hypotrichoses associated with **DSG4, LIPH, LPAR6, KRT25** and other hair genes; generalized woolly hair or syndromic extracutaneous features should prompt evaluation for another diagnosis rather than automatic assignment to hypotrichosis 15. The original affected biopsy showed neither inflammation nor fibrosis. (malki2020lossoffunctionvariantsin pages 1-2, malki2020lossoffunctionvariantsin pages 3-5, xie2025diagnosisandtreatment pages 1-2, shimomura2025molecularbasisof pages 2-4)

## 11. Outcome and prognosis

No disease-specific estimates of life expectancy, 5-/10-year survival, attributable mortality, disability, standardized quality of life, recovery rate, or prognostic biomarker were available. The reported phenotype centers on hair; the available cases do **not** establish progressive internal-organ disease. The absence of documented systemic complications in this tiny cohort should not be treated as a quantified lifetime risk. Potential cosmetic and psychosocial burden deserves attention, but no *C3orf52*-specific functional outcome study was identified. (malki2020lossoffunctionvariantsin pages 1-2, malki2020lossoffunctionvariantsin pages 3-5, shimomura2025molecularbasisof pages 2-4)

## 12. Treatment and real-world implementation

**No proven disease-modifying treatment or *C3orf52*-specific treatment-response rate was found.** Real-world implementation presently consists chiefly of clinical assessment, molecular diagnosis, family counseling, and individualized cosmetic or psychosocial support. Hair prostheses, gentle hair care, and dermatology follow-up are **reasonable supportive considerations**, not interventions validated in these four patients. No *C3orf52*-specific pharmacotherapy, surgery, gene/cell/RNA therapy, targeted pathway rescue, immunotherapy, treatment algorithm, pharmacogenomic rule, or attributable adverse-event series was identified. Searches of ClinicalTrials.gov for *C3orf52* and “hypotrichosis 15” returned **no relevant registered trial or NCT identifier** in the retrieved results; a negative search is not proof that no study can ever exist. Reviews discussing minoxidil, gentamicin, regenerative approaches, or botanicals address broader autosomal-recessive woolly hair, **not demonstrated benefit for *C3orf52* hypotrichosis**. A 2025 minoxidil observation concerned an explicitly ***LIPH*-variant patient**, not this disease. Accordingly, no disease-specific NCIT treatment code can be justified from an evaluated intervention. (xie2025diagnosisandtreatment pages 9-9, xie2025autosomalrecessivewoolly pages 2-5, xie2025diagnosisandtreatment pages 1-2)

## 13. Prevention and counseling

Because the established cause is inherited biallelic variation, no vaccination, sanitation measure, infectious prophylaxis, diet, or exposure modification is known to prevent the genetic disorder. **Primary prevention in an at-risk family** is a reproductive-counseling question: once both familial alleles are confirmed, counseling can discuss recurrence risk and available carrier, prenatal, or preimplantation options under local clinical standards; none was specifically evaluated for these families. For two confirmed heterozygous parents of an autosomal-recessive condition, the **Mendelian expectation is 25% affected per pregnancy**, assuming both variants are pathogenic and ordinary segregation. **Secondary prevention** means timely recognition and targeted family testing rather than an established population newborn screen. **Tertiary care** focuses on avoiding unnecessary treatments for an incorrect diagnosis and addressing practical or psychosocial effects; no genotype-specific prophylactic medication is established. (malki2020lossoffunctionvariantsin pages 3-5)

## 14. Other species and naturally occurring disease

The established natural disease is in **humans**. The 2023 review discusses **mouse** evidence for signaling downstream of the broader LIPH–LPA–LPAR6 axis, but it does **not** establish naturally occurring *C3orf52*-associated hypotrichosis in a veterinary species. No verified companion-animal breed, VBO breed identifier, animal ortholog NCBI Gene number, comparative case series, or cross-species transmission risk was available. Taxon and breed CURIEs are left unassigned pending verification; a germline human hypotrichosis has no demonstrated zoonotic route. (malki2020lossoffunctionvariantsin pages 3-5, shimomura2025molecularbasisof pages 2-4)

## 15. Model organisms and experimental systems

**Documented disease-relevant models are cellular:** engineered cells expressing wild-type or truncated C3ORF52 were used to examine membrane localization, lipase-H association/activity, and LPA production; keratinocyte experiments assessed TGF-α release. These systems establish biochemical plausibility but do not reproduce the complete human hair-follicle phenotype or natural history. The cited mouse findings concern the **shared lipid-mediator pathway**, not a verified *C3orf52* knockout, knock-in, humanized mouse, or naturally diseased strain. No disease-specific zebrafish, invertebrate, iPSC, hair-follicle organoid, or independently characterized genetic animal model was established in the sources reviewed. Consequently, the degree of animal-model phenotypic recapitulation and model-based therapeutic efficacy cannot be reported. (malki2020lossoffunctionvariantsin pages 5-7, malki2020lossoffunctionvariantsin pages 7-8, shimomura2025molecularbasisof pages 2-4)

## Evidence provenance, recent research, and annotation limits

The **primary clinical and mechanistic source** is Malki *et al.*, “Loss-of-function variants in C3ORF52 result in localized autosomal recessive hypotrichosis,” *Genetics in Medicine* **22:1227–1234**, **July 2020**, **PMID: 32336749**, DOI/URL: **https://doi.org/10.1038/s41436-020-0794-5**. The 2023 expert synthesis is Shimomura, “Molecular Basis of Hereditary Hair Diseases,” *Keio Journal of Medicine*, **published online July 2023**, https://doi.org/10.2302/kjm.2023-0007-ir; a second 2023 review is Doolan *et al.*, *British Journal of Dermatology* **189:154–160**, https://doi.org/10.1093/bjd/ljad102. A later broader review, Xie *et al.*, **5 December 2025**, https://doi.org/10.3389/fmed.2025.1605851, provides context but **not** a newly verified *C3orf52* cohort. The retrieved 2023–2024 literature did not supply a new disease-specific case series or treatment trial. (malki2020lossoffunctionvariantsin pages 1-2, xie2025diagnosisandtreatment pages 1-2, shimomura2025molecularbasisof pages 2-4, doolan2023areviewof pages 2-3, doolan2023areviewof pages 6-7)

Two **exact short passages** available in the retrieved review text illustrate the evidence boundary: the 2023 expert review says, “**In vitro studies in cultured cells have shown that C3orf52 protein is expressed at the cell membrane and supports the function of PA-PLA1α**”; the 2025 review states, “**Localized autosomal recessive hypotrichosis (LAH) differs from ARWH by focal alopecia**.” These are **review quotations**, not invented quotations from the 2020 primary abstract. The primary abstract’s finding is summarized above rather than placed in quotation marks because its exact wording could not be independently checked with the available text-reading tool. (xie2025diagnosisandtreatment pages 1-2, shimomura2025molecularbasisof pages 2-4)

**Ontology policy:** the directly verified disease annotation is **MONDO:0859341 (hypotrichosis 15)**. Although the report supplies clear concepts for HPO, GO, CL, UBERON, CHEBI, HGNC, and NCIT mapping, their exact identifiers and labels were **not looked up successfully in an ontology source** during this research. Assigning remembered codes would risk erroneous knowledge-base entries; leave those fields pending identifier-level validation. Likewise, OMIM:620177, PMID:32336749, and the HGVS variant strings are important identifiers but are **not** represented as invented ontology CURIEs. (OpenTargets Search: Hypotrichosis 15-C3orf52, malki2020lossoffunctionvariantsin pages 3-5, shimomura2025molecularbasisof pages 2-4)

References

1. (OpenTargets Search: Hypotrichosis 15-C3orf52): Open Targets Query (Hypotrichosis 15-C3orf52, 1 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

2. (malki2020lossoffunctionvariantsin pages 1-2): Liron Malki, Ofer Sarig, Nicole Cesarato, Janan Mohamad, Talia Canter, Sari Assaf, Mor Pavlovsky, Dan Vodo, Yossi Anis, Ofer Bihari, Kiril Malovitski, Andrea Gat, Holger Thiele, Bethany E. Perez White, Liat Samuelov, Arti Nanda, Amy S. Paller, Regina C. Betz, and Eli Sprecher. Loss-of-function variants in c3orf52 result in localized autosomal recessive hypotrichosis. Genetics in Medicine, 22:1227-1234, Jul 2020. URL: https://doi.org/10.1038/s41436-020-0794-5, doi:10.1038/s41436-020-0794-5. This article has 23 citations and is from a highest quality peer-reviewed journal.

3. (malki2020lossoffunctionvariantsin pages 3-5): Liron Malki, Ofer Sarig, Nicole Cesarato, Janan Mohamad, Talia Canter, Sari Assaf, Mor Pavlovsky, Dan Vodo, Yossi Anis, Ofer Bihari, Kiril Malovitski, Andrea Gat, Holger Thiele, Bethany E. Perez White, Liat Samuelov, Arti Nanda, Amy S. Paller, Regina C. Betz, and Eli Sprecher. Loss-of-function variants in c3orf52 result in localized autosomal recessive hypotrichosis. Genetics in Medicine, 22:1227-1234, Jul 2020. URL: https://doi.org/10.1038/s41436-020-0794-5, doi:10.1038/s41436-020-0794-5. This article has 23 citations and is from a highest quality peer-reviewed journal.

4. (malki2020lossoffunctionvariantsin pages 5-7): Liron Malki, Ofer Sarig, Nicole Cesarato, Janan Mohamad, Talia Canter, Sari Assaf, Mor Pavlovsky, Dan Vodo, Yossi Anis, Ofer Bihari, Kiril Malovitski, Andrea Gat, Holger Thiele, Bethany E. Perez White, Liat Samuelov, Arti Nanda, Amy S. Paller, Regina C. Betz, and Eli Sprecher. Loss-of-function variants in c3orf52 result in localized autosomal recessive hypotrichosis. Genetics in Medicine, 22:1227-1234, Jul 2020. URL: https://doi.org/10.1038/s41436-020-0794-5, doi:10.1038/s41436-020-0794-5. This article has 23 citations and is from a highest quality peer-reviewed journal.

5. (malki2020lossoffunctionvariantsin pages 7-8): Liron Malki, Ofer Sarig, Nicole Cesarato, Janan Mohamad, Talia Canter, Sari Assaf, Mor Pavlovsky, Dan Vodo, Yossi Anis, Ofer Bihari, Kiril Malovitski, Andrea Gat, Holger Thiele, Bethany E. Perez White, Liat Samuelov, Arti Nanda, Amy S. Paller, Regina C. Betz, and Eli Sprecher. Loss-of-function variants in c3orf52 result in localized autosomal recessive hypotrichosis. Genetics in Medicine, 22:1227-1234, Jul 2020. URL: https://doi.org/10.1038/s41436-020-0794-5, doi:10.1038/s41436-020-0794-5. This article has 23 citations and is from a highest quality peer-reviewed journal.

6. (shimomura2025molecularbasisof pages 2-4): Yutaka Shimomura. Molecular basis of hereditary hair diseases. The Keio journal of medicine, Jul 2023. URL: https://doi.org/10.2302/kjm.2023-0007-ir, doi:10.2302/kjm.2023-0007-ir. This article has 2 citations.

7. (xie2025diagnosisandtreatment pages 1-2): Ying Xie, Sha Luo, Yumei Yang, Xin Zou, Shu-Ying Lv, Meijiao Du, Yong-Long Xu, Xiao-Juan Song, Changjie Qi, Nuo Li, and Ding-Quan Yang. Diagnosis and treatment of isolated autosomal recessive woolly hair/hypotrichosis. Frontiers in Medicine, Dec 2025. URL: https://doi.org/10.3389/fmed.2025.1605851, doi:10.3389/fmed.2025.1605851. This article has 0 citations.

8. (malki2020lossoffunctionvariantsin media ddf028d7): Liron Malki, Ofer Sarig, Nicole Cesarato, Janan Mohamad, Talia Canter, Sari Assaf, Mor Pavlovsky, Dan Vodo, Yossi Anis, Ofer Bihari, Kiril Malovitski, Andrea Gat, Holger Thiele, Bethany E. Perez White, Liat Samuelov, Arti Nanda, Amy S. Paller, Regina C. Betz, and Eli Sprecher. Loss-of-function variants in c3orf52 result in localized autosomal recessive hypotrichosis. Genetics in Medicine, 22:1227-1234, Jul 2020. URL: https://doi.org/10.1038/s41436-020-0794-5, doi:10.1038/s41436-020-0794-5. This article has 23 citations and is from a highest quality peer-reviewed journal.

9. (doolan2023areviewof pages 2-3): Brent J Doolan, Tuntas Rayinda, Frank P Chiu, John A McGrath, and Alexandros Onoufriadis. A review of genotrichoses and hair pathology associated with inherited skin diseases. The British journal of dermatology, 189:154-160, Mar 2023. URL: https://doi.org/10.1093/bjd/ljad102, doi:10.1093/bjd/ljad102. This article has 14 citations.

10. (xie2025diagnosisandtreatment pages 9-9): Ying Xie, Sha Luo, Yumei Yang, Xin Zou, Shu-Ying Lv, Meijiao Du, Yong-Long Xu, Xiao-Juan Song, Changjie Qi, Nuo Li, and Ding-Quan Yang. Diagnosis and treatment of isolated autosomal recessive woolly hair/hypotrichosis. Frontiers in Medicine, Dec 2025. URL: https://doi.org/10.3389/fmed.2025.1605851, doi:10.3389/fmed.2025.1605851. This article has 0 citations.

11. (xie2025autosomalrecessivewoolly pages 2-5): Ying Xie, Sha Luo, Yumei Yang, Xin Zou, Shuying Lv, Meijiao Du, Yonglong Xu, Xiaojuan Song, Changjie Qi, Nuo Li, and Dingquan Yang. Autosomal recessive woolly hair/hypotrichosis caused by liph mutations: a case report. Frontiers in Medicine, Jul 2025. URL: https://doi.org/10.3389/fmed.2025.1563299, doi:10.3389/fmed.2025.1563299. This article has 1 citations.

12. (doolan2023areviewof pages 6-7): Brent J Doolan, Tuntas Rayinda, Frank P Chiu, John A McGrath, and Alexandros Onoufriadis. A review of genotrichoses and hair pathology associated with inherited skin diseases. The British journal of dermatology, 189:154-160, Mar 2023. URL: https://doi.org/10.1093/bjd/ljad102, doi:10.1093/bjd/ljad102. This article has 14 citations.

## Artifacts

- [Edison artifact artifact-00](Hypotrichosis_15-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000017 Figure 1 from the document includes (b) a patient photograph showing sparse scalp hair (hypotrichosis), (c) scalp histopathology de](Hypotrichosis_15-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 7 |
| On topic | 3 |
| Off topic | 0 |

All extracted references resolved successfully.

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

- `OMIM:620177` (2 mentions)

1 of 2 terms resolved to a current term; the rest could not be looked up either way.